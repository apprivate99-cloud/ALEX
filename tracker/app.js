(function () {
  'use strict';
  const $ = (s, el = document) => el.querySelector(s);
  const esc = s => String(s ?? '').replace(/[&<>"']/g, c => '&#' + c.charCodeAt(0) + ';');
  const fmt = (n, d = 0) => Number(n).toLocaleString(undefined, { maximumFractionDigits: d });
  const KEY = 'foodlog.v1', MEALS = ['Breakfast', 'Lunch', 'Dinner', 'Snack'];
  const OFF = 'https://world.openfoodfacts.org', SEARCH = 'https://search.openfoodfacts.org';
  const FIELDS = 'code,product_name,product_name_en,generic_name,brands,quantity,product_quantity,serving_quantity,nutriments,ingredients_analysis_tags,nova_group';
  const ACTIVITY = [[1.2, 'Desk job, little exercise'], [1.375, 'Desk job, 1 to 3 sessions a week'], [1.5, 'Desk job, 3 to 5 sessions a week'], [1.65, 'On your feet, 3 to 5 sessions a week'], [1.8, 'Physical job plus hard training']];
  const AVOID = [['m', 'Meat'], ['s', 'Fish and shellfish'], ['d', 'Dairy'], ['e', 'Eggs'], ['n', 'Nuts'], ['w', 'Gluten'], ['y', 'Soy']];

  // ---------- dates (always local) ----------
  const iso = d => `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`;
  const today = () => iso(new Date());
  const shift = (day, n) => { const d = new Date(day + 'T12:00'); d.setDate(d.getDate() + n); return iso(d); };
  const nice = (day, o = { weekday: 'long', day: 'numeric', month: 'short' }) => day === today() ? 'Today' : day === shift(today(), -1) ? 'Yesterday' : new Date(day + 'T12:00').toLocaleDateString(undefined, o);

  // ---------- storage ----------
  const blank = () => ({ v: 1, profile: null, days: {}, weights: {}, foods: {}, recent: [] });
  let db = blank(), saveFailed = false;
  try { const raw = localStorage.getItem(KEY); if (raw) db = Object.assign(blank(), JSON.parse(raw)); } catch { saveFailed = true; }
  const weightNow = () => { const k = Object.keys(db.weights).sort().pop(); return k ? db.weights[k] : db.profile.weight; };
  const targets = () => Plan.targets(db.profile, weightNow());
  function save() {
    // Remember the day's targets so old days keep the goals they were judged by.
    if (db.profile && db.days[today()]) db.days[today()].t = targets();
    try { localStorage.setItem(KEY, JSON.stringify(db)); } catch { toast('Could not save. Your browser storage is full or switched off.'); }
  }
  const dayRead = d => db.days[d] || { items: [], water: 0, supps: {} };
  const dayEdit = d => db.days[d] ||= { items: [], water: 0, supps: {} };
  const total = items => items.reduce((a, e) => a.map((v, i) => v + e.per[i] * e.q / e.base), [0, 0, 0, 0, 0]);

  // ---------- state ----------
  const TABS = ['today', 'ideas', 'plan', 'weight'];
  let tab = 'today', day = today(), lastToday = today(), slot = 'All', dayIdx = 0, dayList = null, food = null, meal = null, undo = null, toastT;
  const mealByClock = () => { const h = new Date().getHours(); return h < 11 ? 'Breakfast' : h < 15 ? 'Lunch' : h < 17 ? 'Snack' : h < 22 ? 'Dinner' : 'Snack'; };

  // ---------- pieces ----------
  const macline = (per, d = 0) => `<div class="macline num"><span class="p">${fmt(per[1], d)} g protein</span><span class="c">${fmt(per[2], d)} g carbs</span><span class="f">${fmt(per[3], d)} g fat</span></div>`;
  const pct = (a, b) => Math.min(100, Math.max(0, a / b * 100));
  const options = (list, sel) => list.map(([v, l]) => `<option value="${esc(v)}"${String(v) === String(sel) ? ' selected' : ''}>${esc(l)}</option>`).join('');
  const qty = e => e.unit === 'serving' ? `${fmt(e.q, 2)} serving${e.q === 1 ? '' : 's'}` : `${fmt(e.q)} ${esc(e.unit)}`;
  const PALM = { yes: 'Contains palm oil', maybe: 'May contain palm oil', no: 'No palm oil' };
  const palmFlag = l => l?.palm === 'yes' || l?.palm === 'maybe' ? `<span class="palm">${PALM[l.palm]}</span>` : '';
  // Saturates, sugar, salt and palm oil for a scanned product, at the chosen amount.
  function labelBox(f, q) {
    const l = f.label; if (!l) return '';
    const rows = [['sat', 'Saturated fat', db.profile.sex === 'm' ? 30 : 20], ['sugar', 'Sugar'], ['salt', 'Salt']].map(([k, n, max]) => {
      const lv = Plan.light(k, l[k], f.unit);
      return `<li class="row between"><span>${n}${max && lv ? `<br><span class="small soft num">${fmt(l[k] * q / f.base / max * 100)}% of a ${max} g daily limit</span>` : ''}</span>${lv ? `<span class="row num"><b>${fmt(l[k] * q / f.base, 1)} g</b><span class="lv ${lv}">${lv[0].toUpperCase() + lv.slice(1)}</span></span>` : '<span class="soft">Not listed</span>'}</li>`;
    }).join('');
    return `<ul class="list label">${rows}<li class="row between"><span>Palm oil</span>${l.palm ? `<b class="${l.palm === 'no' ? '' : 'palm'}">${{ yes: 'Yes', maybe: 'Possibly', no: 'None listed' }[l.palm]}</b>` : '<span class="soft">Unknown, check the pack</span>'}</li>${l.ultra ? '<li class="row between"><span>Processing</span><b>Ultra-processed</b></li>' : ''}</ul>`;
  }
  const TICK = '<span class="tick"><svg viewBox="0 0 24 24"><path d="M5 12l5 5 9-10"/></svg></span>';

  // ---------- views ----------
  const views = {
    setup() {
      const p = db.profile || {};
      return `<div class="hero"><h1>${db.profile ? 'Your details' : 'Set your targets'}</h1><p>These set your calories, macros and water. They are saved only on this device.</p></div>
      <section><form id="setup" class="grid2" novalidate>
        <label>Weight, kg<input id="f-weight" inputmode="decimal" value="${db.profile ? weightNow() : ''}"></label>
        <label>Height, cm<input id="f-height" inputmode="decimal" value="${p.height || ''}"></label>
        <label>Age<input id="f-age" inputmode="numeric" value="${p.age || ''}"></label>
        <label>Sex<select id="f-sex">${options([['', 'Choose'], ['m', 'Male'], ['f', 'Female']], p.sex || '')}</select></label>
        <p class="span small soft">5 ft 6 is 168 cm, 5 ft 9 is 175, 6 ft is 183, 6 ft 3 is 191.</p>
        <label>Goal weight from, kg<input id="f-low" inputmode="decimal" value="${p.goalLow || ''}"></label>
        <label>to, kg<input id="f-high" inputmode="decimal" value="${p.goalHigh || ''}"></label>
        <label class="span">Typical week<select id="f-activity">${options(ACTIVITY, p.activity || 1.5)}</select></label>
        <fieldset class="span" style="border:0;padding:0;margin:0"><legend style="font-weight:600;font-size:15px;margin-bottom:6px">Leave out of meal ideas</legend>
          <div class="chips wrap">${AVOID.map(([k, l]) => `<button type="button" class="chip" data-act="avoid" data-k="${k}" aria-pressed="${(p.avoid || '').includes(k)}">${l}</button>`).join('')}</div></fieldset>
        <p class="err span" id="setupErr" role="alert"></p>
        <button class="btn go wide span">${db.profile ? 'Save' : 'Work out my targets'}</button>
        ${db.profile ? '<button type="button" class="btn wide span" data-go="plan">Cancel</button>' : '<button type="button" class="btn wide span" data-act="import">Restore a backup</button>'}
      </form>
      <p class="small soft" style="margin-top:16px">For healthy adults. If you are pregnant, take regular medication, or have diabetes, kidney disease or a history of disordered eating, agree targets with a doctor or dietitian first.</p></section>`;
    },

    today() {
      const d = dayRead(day), t = day === today() ? targets() : d.t || targets(), s = total(d.items), left = t.kcal - s[0];
      const glass = 250, n = Math.ceil(t.water / glass);
      const mac = [['Protein', 1, t.p, '--p'], ['Carbs', 2, t.c, '--c'], ['Fat', 3, t.f, '--f']];
      return `<div class="hero"><div class="row daynav"><button data-act="day" data-n="-1" aria-label="Previous day">‹</button><span>${nice(day)}</span><button data-act="day" data-n="1" aria-label="Next day" ${day >= today() ? 'disabled' : ''}>›</button></div>
        <div class="big num">${fmt(Math.abs(left))}</div><h2>${left >= 0 ? 'calories left' : 'calories over'}</h2>
        <div class="meter"><i style="width:${pct(s[0], t.kcal)}%"></i></div>
        <p class="num">${fmt(s[0])} eaten of ${fmt(t.kcal)}</p></div>
      ${saveFailed ? '<section><p class="err">Saved data could not be read. Check that private browsing is off.</p></section>' : ''}
      <section class="macros">${mac.map(([l, i, g, k]) => `<div style="--k:var(${k})"><span class="small">${l}</span><b class="num">${fmt(s[i])} g</b><span class="small soft num">of ${g} g</span><div class="bar"><i style="width:${pct(s[i], g)}%"></i></div></div>`).join('')}</section>
      <section><div class="row between"><h2>Water</h2><span class="num"><b>${fmt(d.water / 1000, 2)}</b> of ${fmt(t.water / 1000, 2)} litres</span></div>
        <div class="glasses" aria-hidden="true">${Array.from({ length: n }, (_, i) => `<i class="${d.water >= (i + 1) * glass ? 'on' : ''}"></i>`).join('')}</div>
        <div class="row"><button class="btn grow" data-act="water" data-n="250">+ 250 ml</button><button class="btn grow" data-act="water" data-n="500">+ 500 ml</button><button class="btn" data-act="water" data-n="-250" aria-label="Remove 250 ml" ${d.water ? '' : 'disabled'}>−</button></div></section>
      ${MEALS.map(m => { const it = d.items.filter(e => e.meal === m); return `<section><div class="mealhead"><h2>${m === 'Snack' ? 'Snacks' : m}</h2><div class="row"><span class="num soft">${it.length ? fmt(total(it)[0]) + ' kcal' : ''}</span><button class="add" data-act="add" data-meal="${m}" aria-label="Add to ${m}">+</button></div></div>
        <ul class="list">${it.map(e => `<li><button class="item" data-act="edit" data-id="${esc(e.id)}"><span class="grow"><strong>${esc(e.name)}</strong><span class="small soft num">${qty(e)}, ${fmt(total([e])[1])} g protein</span>${palmFlag(e.label)}</span><span class="kc num">${fmt(total([e])[0])}</span></button></li>`).join('')}</ul></section>`; }).join('')}`;
    },

    ideas() {
      const t = targets(), d = dayRead(day), s = total(d.items), avoid = db.profile.avoid || '';
      dayList ||= Data.days(t, avoid);
      const plan = dayList.length ? dayList[dayIdx % dayList.length] : null;
      const left = t.kcal - s[0], pLeft = t.p - s[1];
      let list = Data.recipes.filter(r => ![...avoid].some(a => r.flags.includes(a)) && (slot === 'All' || (slot === 'Fits' ? r.per[0] <= left : r.slot === slot)));
      // "Fits what's left": favour protein per calorie when protein is still owed.
      if (slot === 'Fits') list = [...list].sort((a, b) => pLeft > 0 ? b.per[1] / b.per[0] - a.per[1] / a.per[0] : a.per[0] - b.per[0]);
      const gap = plan ? t.kcal - plan.per[0] : 0;
      return `<div class="hero"><h1>A full day that fits your targets</h1>${plan ? `<p class="num">${fmt(plan.per[0])} kcal with ${fmt(plan.per[1])} g protein</p>` : ''}</div>
      <section>${plan ? `<ul class="list">${plan.meals.map(m => recipeRow(m)).join('')}</ul>
        ${gap > 100 ? `<p class="small soft">This is ${fmt(gap)} kcal under target. Have a bigger portion of rice, potatoes or oats to fill it.</p>` : ''}
        <div class="row" style="margin-top:14px"><button class="btn go grow" data-act="logday">Log this day</button><button class="btn grow" data-act="another">Show another</button></div>` : '<p>No full day fits the foods you leave out. Change them in Plan, under Edit details.</p>'}</section>
      <section class="stack"><h2>All meal ideas</h2><div class="chips" role="group" aria-label="Filter meals">${[['All', 'All'], ['Fits', 'Fits what’s left'], ...MEALS.map(m => [m, m === 'Snack' ? 'Snacks' : m])].map(([k, l]) => `<button class="chip" data-act="slot" data-k="${k}" aria-pressed="${slot === k}">${l}</button>`).join('')}</div>
        ${slot === 'Fits' ? `<p class="small soft num">${left > 0 ? `${fmt(left)} kcal and ${fmt(Math.max(0, pLeft))} g protein left. Highest protein first.` : 'You have used today’s calories.'}</p>` : ''}
        <ul class="list">${list.map(recipeRow).join('') || '<li class="item">Nothing here fits. Try another filter.</li>'}</ul>
        ${avoid ? '<p class="small soft">Filtering goes by main ingredients only. If you have an allergy, check every packet.</p>' : ''}</section>`;
    },

    plan() {
      const t = targets(), d = dayRead(today()), p = db.profile, w = weightNow(), sup = supps(t);
      const toGo = w - t.goal, weeks = t.weekly > 0.05 ? [Math.max(1, Math.round((w - p.goalHigh) / t.weekly)), Math.round((w - p.goalLow) / t.weekly)] : null;
      const head = { cut: 'Lose fat, keep and build muscle', hold: 'Hold here and build strength', gain: 'Gain slowly' }[t.mode];
      return `<div class="hero"><h1>${head}</h1><p class="num">${t.mode === 'cut' ? `${fmt(toGo, 1)} kg to the middle of your ${fmt(p.goalLow, 1)} to ${fmt(p.goalHigh, 1)} kg range.${weeks ? w > p.goalHigh ? ` Expect to enter it in about ${weeks[0]} weeks, losing around ${fmt(t.weekly, 1)} kg a week.` : ' You are already inside it.' : ''}` : `Your goal range is ${fmt(p.goalLow, 1)} to ${fmt(p.goalHigh, 1)} kg.`}</p></div>
      <section class="stack"><h2>Eat each day</h2><p class="num"><b style="font-size:34px;font-weight:900">${fmt(t.kcal)}</b> kcal</p>${macline([0, t.p, t.c, t.f])}
        <p class="soft small num">Your body uses roughly ${fmt(t.tdee)} kcal a day.${t.mode === 'cut' ? ` This leaves a gap of ${fmt(t.tdee - t.kcal)}, big enough to lose fat and small enough to keep training well.` : ''} Aim for ${t.fibre} g of fibre too. Log your weight and the Weight tab will tell you when to adjust.</p>
        <button class="btn" data-go="setup">Edit details</button></section>
      <section class="stack"><h2>Drink ${fmt(t.water / 1000, 2)} litres</h2><p>About ${Math.round(t.water / 500)} half-litre bottles. Start with 500 ml on waking, have a glass with each meal, and sip 500 to 750 ml through training.</p>
        <p class="soft small">Tea, coffee and milk count. Have more in heat or if you sweat heavily. Pale yellow urine means you are on track, and there is no benefit in forcing down more.</p></section>
      <section><h2>Supplements</h2><p class="soft small" style="margin-top:4px">Tick off what you take today. Only creatine and enough protein make a clear difference to muscle.</p>
        <ul class="list">${sup.map(x => `<li><button class="check" role="checkbox" aria-checked="${!!d.supps[x.id]}" data-act="supp" data-id="${x.id}">${TICK}<span><strong>${x.name}: ${x.dose}</strong><br><span class="small soft">${x.why}</span></span></button></li>`).join('')}</ul>
        <details><summary>What to skip</summary><ul><li>BCAAs: your protein already contains them.</li><li>Fat burners: mostly caffeine at a high price, sometimes with risky extras.</li><li>Testosterone boosters: no useful effect in healthy people.</li><li>Mass gainers: sugar and calories you don’t need in a fat-loss phase.</li></ul></details>
        <p class="note small" style="margin-top:10px">Check with a pharmacist or doctor first if you take medication or have kidney, liver, heart or blood pressure problems. Creatine can also raise creatinine on a blood test, so mention it.</p></section>
      <section class="stack"><h2>Train to keep the muscle</h2><p>Lift 3 to 4 times a week and work each muscle twice. Build sessions around a squat, a hinge, a press and a row, with 10 to 15 hard sets per muscle a week. Add a rep or a little weight whenever you can.</p><p>Walk 8,000 or more steps a day and sleep 7 to 9 hours.</p></section>
      <section class="stack"><h2>Your data</h2><p class="soft small">Everything is stored on this device only. Save a backup now and then, and before changing phone.</p><div class="row wrap"><button class="btn" data-act="export">Save backup</button><button class="btn" data-act="import">Restore backup</button></div>
        <p class="soft small">Product data comes from <a href="https://world.openfoodfacts.org" target="_blank" rel="noopener" style="color:inherit">Open Food Facts</a>, under the Open Database Licence.</p></section>`;
    },

    weight() {
      const days = Object.keys(db.weights).sort(), w = weightNow(), t = targets(), slope = Plan.trend(db.weights, today()), a = Plan.advice(t.mode, slope, w);
      const week = Array.from({ length: 7 }, (_, i) => shift(today(), -i - 1)).filter(d => db.days[d]?.items.length);
      const avg = week.map(d => total(db.days[d].items)).reduce((x, y) => x.map((v, i) => v + y[i] / week.length), [0, 0, 0, 0, 0]);
      return `<div class="hero"><p>Latest weight</p><div class="big num">${fmt(w, 1)}</div><h2>kg</h2></div>
      <section><form id="weigh" class="row" style="align-items:flex-end" novalidate><label class="grow">Weight, kg<input id="w-kg" inputmode="decimal"></label><label style="flex:1.5">Date<input id="w-date" type="date" max="${today()}" value="${today()}"></label><button class="btn go">Save</button></form><p class="err" id="weighErr" role="alert"></p>
        <p class="soft small" style="margin-top:10px">Weigh yourself in the morning after the toilet, 3 or more times a week. Single days jump by 1 to 2 kg with water and salt.</p></section>
      <section>${days.length > 1 ? `<h2>${slope === null ? 'Your weigh-ins' : Math.abs(slope) < 0.05 ? 'Steady' : `${slope < 0 ? 'Down' : 'Up'} ${fmt(Math.abs(slope), 2)} kg a week`}</h2>${chart(days)}` : '<h2>Your trend will appear here</h2><p class="soft">Log a second weigh-in to start the chart.</p>'}
        ${a ? `<div class="note stack" style="margin-top:12px"><p>${a.text}</p>${a.step && !recentAdjust() ? `<button class="btn go" data-act="adjust" data-n="${a.step}">${a.step > 0 ? 'Add' : 'Cut'} ${Math.abs(a.step)} kcal a day</button>` : a.step ? '<p class="small soft">You changed your target in the last 2 weeks. Give it time to show.</p>' : ''}</div>` : slope === null ? '<p class="soft small" style="margin-top:8px">After 4 weigh-ins over 10 days or more, you’ll see your real rate and whether to change your calories.</p>' : ''}</section>
      <section class="stack"><h2>Last 7 days</h2>${week.length ? `<p class="num">${fmt(avg[0])} kcal a day on average, over ${week.length} logged day${week.length > 1 ? 's' : ''}.</p>${macline(avg)}` : '<p class="soft">Averages appear once you have logged a full day.</p>'}</section>
      ${days.length ? `<section><h2>Weigh-ins</h2><ul class="list">${[...days].reverse().slice(0, 30).map(d => `<li class="row between" style="min-height:50px"><span>${nice(d, { day: 'numeric', month: 'short', year: 'numeric' })}</span><span class="row num"><b>${fmt(db.weights[d], 1)} kg</b><button class="x" data-act="delweight" data-d="${esc(d)}" aria-label="Delete weigh-in">×</button></span></li>`).join('')}</ul></section>` : ''}`;
    },
  };
  const recentAdjust = () => db.profile.adjustedOn && db.profile.adjustedOn > shift(today(), -14);

  function supps(t) {
    return [
      { id: 'creatine', name: 'Creatine monohydrate', dose: '5 g, any time, every day', why: 'The best-proven supplement for strength and muscle. Expect 1 to 2 kg of extra water weight in the first weeks, which isn’t fat.' },
      ...((db.profile.avoid || '').includes('d')
        ? [{ id: 'whey', name: 'Soy or pea protein', dose: '1 scoop, if you need it', why: `An easy way to reach ${t.p} g. Skip it on days when food gets you there.` }]
        : [{ id: 'whey', name: 'Whey protein', dose: '1 scoop, if you need it', why: `An easy way to reach ${t.p} g. Skip it on days when food gets you there.` }]),
      { id: 'vitd', name: 'Vitamin D3', dose: '10 µg (400 IU) a day', why: 'Worth taking in autumn and winter, or all year if you get little sun.' },
      { id: 'omega', name: 'Omega-3', dose: '250 to 500 mg EPA and DHA', why: 'Only if you eat oily fish less than once a week. Choose algae oil if you avoid fish.' },
      { id: 'caffeine', name: 'Caffeine', dose: `up to ${t.caffeine} mg before training`, why: 'Optional. A strong coffee has around 100 mg. Start with that, keep the whole day under 400 mg and stop by early afternoon to protect sleep.' },
    ];
  }
  const recipeRow = r => `<li><button class="item" data-act="recipe" data-i="${Data.recipes.indexOf(r)}"><span class="grow"><strong>${esc(r.name)}</strong><span class="small soft num">${r.slot}, ${r.mins} min, ${fmt(r.per[1])} g protein</span></span><span class="kc num">${fmt(r.per[0])}</span></button></li>`;

  function chart(all) {
    const days = all.slice(-60), W = Math.min(innerWidth, 720) - 36, H = 220, L = 38, B = 24, T = 12, Rr = 12;
    const x0 = Date.parse(days[0]), x1 = Date.parse(days[days.length - 1]), vals = days.map(d => db.weights[d]), g = db.profile;
    const near = Math.max(...vals) - g.goalHigh < 15 && g.goalLow - Math.min(...vals) < 15; // show the goal only if it won't flatten the line
    const lo = Math.floor(Math.min(...vals, ...(near ? [g.goalLow] : [])) - 1), hi = Math.ceil(Math.max(...vals, ...(near ? [g.goalHigh] : [])) + 1);
    const X = d => L + (Date.parse(d) - x0) / (x1 - x0 || 1) * (W - L - Rr), Y = v => T + (hi - v) / (hi - lo) * (H - T - B);
    const step = Math.max(1, Math.ceil((hi - lo) / 5)), ticks = []; for (let v = lo; v <= hi; v += step) ticks.push(v);
    const lab = d => new Date(d + 'T12:00').toLocaleDateString(undefined, { day: 'numeric', month: 'short' });
    return `<svg class="chart" viewBox="0 0 ${W} ${H}" role="img" aria-label="Weight from ${fmt(vals[0], 1)} to ${fmt(vals[vals.length - 1], 1)} kg">
      ${near ? `<rect x="${L}" y="${Y(g.goalHigh)}" width="${W - L - Rr}" height="${Y(g.goalLow) - Y(g.goalHigh)}" fill="var(--yolk)" opacity=".3"/><text x="${L + 8}" y="${Y(g.goalLow) - 7}" style="fill:var(--ink)">Goal</text>` : ''}
      ${ticks.map(v => `<line x1="${L}" x2="${W - Rr}" y1="${Y(v)}" y2="${Y(v)}" stroke="var(--line)"/><text x="${L - 8}" y="${Y(v) + 4}" text-anchor="end">${v}</text>`).join('')}
      <polyline points="${days.map(d => X(d) + ',' + Y(db.weights[d])).join(' ')}" fill="none" stroke="var(--ink)" stroke-width="2.5" stroke-linejoin="round"/>
      ${days.map(d => `<circle cx="${X(d)}" cy="${Y(db.weights[d])}" r="3.5" fill="var(--ink)"/>`).join('')}
      <text x="${L}" y="${H - 4}">${lab(days[0])}</text><text x="${W - Rr}" y="${H - 4}" text-anchor="end">${lab(days[days.length - 1])}</text></svg>`;
  }

  function render(top) {
    if (!db.profile) tab = 'setup';
    $('#view').innerHTML = views[tab]();
    $('#nav').hidden = tab === 'setup';
    document.querySelectorAll('#nav [data-go]').forEach(b => b.dataset.go === tab ? b.setAttribute('aria-current', 'page') : b.removeAttribute('aria-current'));
    if (top) scrollTo(0, 0);
  }
  function toast(msg, fn) {
    clearTimeout(toastT); undo = fn || null;
    $('#toast').innerHTML = `<span>${esc(msg)}</span>${fn ? '<button data-act="undo">Undo</button>' : ''}`;
    // A modal dialog covers the page, so the toast has to live inside it while one is open.
    ($('#sheet').open ? $('#sheet') : document.body).append($('#toast'));
    $('#toast').classList.add('on');
    toastT = setTimeout(() => $('#toast').classList.remove('on'), 5000);
  }

  // ---------- sheets ----------
  const sheet = $('#sheet');
  let token = 0; // ignores lookups that finish after the sheet has moved on
  function open(title, html) {
    Scanner.stop(); token++;
    if (sheet.contains($('#toast'))) document.body.append($('#toast'));
    sheet.innerHTML = `<div class="sheet stack"><div class="row between"><h2 id="sheetTitle">${esc(title)}</h2><button class="x" data-act="close" aria-label="Close">×</button></div>${html}</div>`;
    if (!sheet.open) sheet.showModal();
    sheet.scrollTop = 0;
    return token;
  }
  const close = () => sheet.close();
  sheet.addEventListener('close', () => { Scanner.stop(); token++; if (sheet.contains($('#toast'))) document.body.append($('#toast')); sheet.innerHTML = ''; });
  sheet.addEventListener('click', e => { if (e.target === sheet) close(); });

  async function scanSheet() {
    const mine = open('Scan a barcode', `<div class="cam"><video playsinline muted></video><p id="camMsg" role="status">Starting camera…</p></div>
      <p class="soft small">Hold the barcode flat inside the frame, about 15 cm away.</p>
      <div class="row"><label class="btn filebtn grow">Use a photo<input id="photo" type="file" accept="image/*" capture="environment"></label><button class="btn grow" data-act="add">Search instead</button></div>
      <form id="typed" class="row" style="align-items:flex-end" novalidate><label class="grow">Or type the number<input id="codeIn" inputmode="numeric" autocomplete="off"></label><button class="btn go">Look up</button></form><p class="err" id="scanErr" role="alert"></p>`);
    const fail = e => {
      if (mine !== token) return;
      $('.cam').classList.add('off');
      $('#camMsg').textContent = e.name === 'NotAllowedError' ? 'Camera access is blocked. Allow it in your browser settings, or use a photo or the number below.'
        : e.name === 'NotFoundError' ? 'No camera found. Use a photo or type the number below.' : 'The scanner could not start. Use the number below.';
    };
    try {
      const r = await Scanner.start($('video', sheet), code => mine === token && lookup(code), fail);
      if (!r || mine !== token) return;
      $('#camMsg').textContent = '';
      if (r.torch) {
        const b = document.createElement('button'); let on = false;
        b.className = 'btn torch'; b.textContent = 'Torch';
        b.onclick = () => r.torch(on = !on).catch(() => {});
        $('.cam').append(b);
      }
    } catch (e) { Scanner.stop(); fail(e); }
  }

  async function get(url) {
    const r = await fetch(url, { signal: AbortSignal.timeout(15000) });
    // Unknown barcodes come back as 404 with a normal JSON body.
    if (!r.ok && r.status !== 404) throw new Error(r.status === 429 ? 'busy' : 'http ' + r.status);
    return r.json();
  }
  const why = e => !navigator.onLine ? 'You are offline.' : e.message === 'busy' ? 'The food database is busy. Wait a minute and try again.' : 'The food database did not respond.';

  async function lookup(code) {
    if (db.foods[code]) return foodSheet(db.foods[code]);
    const mine = open('Looking up', `<p class="num">${esc(code)}</p><p class="soft" role="status">Checking Open Food Facts…</p>`);
    try {
      const j = await get(`${OFF}/api/v2/product/${code}.json?fields=${FIELDS}`);
      if (mine !== token) return;
      const f = j.product && j.status !== 0 ? Plan.fromOFF(j.product, code) : null;
      if (f?.complete) { db.foods[code] = f; save(); return foodSheet(f); }
      customSheet({ code, name: f?.name, brand: f?.brand, per: f?.per, unit: f?.unit, label: f?.label }, f ? 'This product is listed without full nutrition. Copy the missing values from the label and it will scan next time.' : 'This product isn’t in the database yet. Copy the values from the label and it will scan next time.');
    } catch (e) {
      if (mine !== token) return;
      open('Couldn’t look that up', `<p>${why(e)}</p><div class="row"><button class="btn go grow" data-act="retry" data-code="${esc(code)}">Try again</button><button class="btn grow" data-act="custom" data-code="${esc(code)}">Enter it myself</button></div>`);
    }
  }

  let found = []; // foods behind the rows currently listed
  const foodRows = list => list.map(f => `<li><button class="item" data-act="pick" data-i="${found.push(f) - 1}"><span class="grow"><strong>${esc(f.name)}</strong><span class="small soft num">${f.brand ? esc(f.brand) + ', ' : ''}${f.unit === 'serving' ? 'per serving' : `per 100 ${esc(f.unit)}`}, ${fmt(f.per[1], 1)} g protein${f.label?.sat != null ? `, ${fmt(f.label.sat, 1)} g saturates` : ''}</span>${palmFlag(f.label)}</span><span class="kc num">${fmt(f.per[0])}</span></button></li>`).join('');
  const own = () => Object.values(db.foods);
  function addSheet(q = '') {
    open(`Add to ${(meal || mealByClock()).toLowerCase()}`, `<div class="row"><button class="btn go grow" data-act="scan">Scan barcode</button><button class="btn grow" data-act="custom">Enter my own</button></div>
      <form id="search" class="row" style="align-items:flex-end" novalidate><label class="grow">Search foods<input id="q" type="search" enterkeyhint="search" autocomplete="off" value="${esc(q)}"></label><button class="btn">Search online</button></form><div id="results"></div>`);
    localResults(q);
  }
  function localResults(q) {
    found = [];
    const words = q.toLowerCase().split(/\s+/).filter(Boolean);
    const seen = new Set(), all = [...db.recent, ...own(), ...Data.foods].filter(f => { const k = f.code || f.name + f.brand; return !seen.has(k) && seen.add(k); });
    const hits = words.length ? all.filter(f => words.every(w => (f.name + ' ' + f.brand).toLowerCase().includes(w))) : db.recent.length ? db.recent : Data.foods;
    $('#results').innerHTML = `<h3>${words.length ? 'Your foods and basics' : db.recent.length ? 'Recent' : 'Basics'}</h3><ul class="list">${foodRows(hits.slice(0, 40)) || '<li class="item soft">No match here. Tap Search online to look up branded products.</li>'}</ul>`;
  }
  async function onlineSearch(q) {
    const mine = token;
    $('#results').innerHTML = '<p class="soft" role="status">Searching Open Food Facts…</p>';
    try {
      const j = await get(`${SEARCH}/search?q=${encodeURIComponent(Plan.searchTerms(q))}&page_size=40&fields=${FIELDS}`);
      if (mine !== token) return;
      const list = (j.hits || []).map(p => Plan.fromOFF(p, Plan.normalise(String(p.code || '')))).filter(f => f.complete)
        .sort((a, b) => a.suspect - b.suspect).slice(0, 25) // doubtful figures go last;
      found = [];
      $('#results').innerHTML = `<h3>Products</h3><ul class="list">${foodRows(list) || '<li class="item soft">No products found. Try fewer words, or scan the barcode.</li>'}</ul>`;
    } catch (e) { if (mine === token) $('#results').innerHTML = `<p class="err">${why(e)} Your own foods and basics still work.</p>`; }
  }

  // Amount picker, for adding and for editing an entry.
  function foodSheet(f, entry) {
    food = { f, entry };
    const q = entry ? entry.q : f.last || f.portions?.[0]?.[1] || (f.unit === 'serving' ? 1 : 100);
    const quick = f.unit === 'serving' ? [['Half', 0.5], ['1', 1], ['1½', 1.5], ['2', 2]] : [...(f.portions || []), ['50 ' + f.unit, 50], ['100 ' + f.unit, 100], ['200 ' + f.unit, 200]];
    open(f.name, `${f.brand ? `<p class="soft">${esc(f.brand)}</p>` : ''}
      ${f.suspect ? '<p class="note small">The calories and macros listed for this product don’t add up. Compare them with the label.</p>' : ''}
      <form id="amount" class="stack" novalidate><div class="grid2"><label>Amount, ${f.unit === 'serving' ? 'servings' : esc(f.unit)}<input id="qty" inputmode="decimal" value="${q}"></label><label>Meal<select id="mealSel">${options(MEALS.map(m => [m, m]), entry ? entry.meal : meal || mealByClock())}</select></label></div>
      <div class="chips wrap">${quick.map(([l, g]) => `<button type="button" class="chip num" data-act="qty" data-n="${g}">${esc(l)}</button>`).join('')}</div>
      <div id="sum"></div><p class="err" id="amtErr" role="alert"></p>
      <button class="btn go wide">${entry ? 'Save' : day === today() ? 'Add' : 'Add to ' + nice(day)}</button>
      ${entry ? '<button type="button" class="btn warn wide" data-act="delete">Delete</button>' : f.code && !entry ? '<button type="button" class="btn wide" data-act="fix">Correct the nutrition</button>' : ''}</form>`);
    sum();
  }
  const num = id => { const v = String($('#' + id)?.value ?? '').trim().replace(',', '.'); return v === '' ? NaN : Number(v); };
  function sum() {
    const q = num('qty'), f = food.f, per = f.per.map(v => v * (q > 0 ? q : 0) / f.base);
    $('#sum').innerHTML = `<p class="num"><b style="font-size:40px;font-weight:900;letter-spacing:-.03em;line-height:1.1">${fmt(per[0])}</b> kcal</p>${macline(per, 1)}${labelBox(f, q > 0 ? q : 0)}`;
  }
  function customSheet(pre = {}, msg = '') {
    food = { f: pre };
    const v = i => pre.per?.[i] ?? '', L = ['Calories, kcal', 'Protein, g', 'Carbs, g', 'Fat, g', 'Fibre, g (optional)'];
    open(pre.code ? 'Enter from the label' : 'Enter a food', `${msg ? `<p class="note">${msg}</p>` : ''}<form id="custom" class="grid2" novalidate><label class="span">Name<input id="c-name" value="${esc(pre.name)}"></label>
      <label class="span">Values are for<select id="c-base">${options([['g', '100 g'], ['ml', '100 ml'], ['serving', '1 serving']], pre.unit || 'g')}</select></label>
      ${L.map((l, i) => `<label>${l}<input id="c-${i}" inputmode="decimal" value="${v(i) === '' ? '' : Plan.round(v(i), .1).toFixed(1).replace(/\.0$/, '')}"></label>`).join('')}
      <p class="err span" id="customErr" role="alert"></p><button class="btn go wide span">Next</button></form>`);
  }
  function recipeSheet(r) {
    const f = { name: r.name, brand: '', unit: 'serving', base: 1, per: r.per, portions: [] };
    food = { f };
    open(r.name, `<p class="num"><b style="font-size:40px;font-weight:900;letter-spacing:-.03em;line-height:1.1">${fmt(r.per[0])}</b> kcal, ready in ${r.mins} min</p>${macline(r.per)}
      <h3>For one</h3><ul class="list">${r.items.map(([id, g]) => `<li class="row between" style="min-height:42px"><span>${esc(Data.byId[id].name)}</span><b class="num">${g} ${id === 'milk' || id === 'coconut' ? 'ml' : 'g'}</b></li>`).join('')}</ul><p>${esc(r.how)}</p>
      <button class="btn go wide" data-act="userecipe" data-slot="${r.slot}">Log this meal</button>`);
  }

  // ---------- logging ----------
  const uid = () => Date.now().toString(36) + Math.random().toString(36).slice(2, 7);
  const entryOf = (f, q, m) => ({ id: uid(), name: f.name, brand: f.brand, code: f.code, unit: f.unit, base: f.base, per: f.per, label: f.label, q, meal: m });
  function remember(f, q) {
    const k = x => x.code || x.name + x.brand;
    db.recent = [{ name: f.name, brand: f.brand || '', code: f.code, unit: f.unit, base: f.base, per: f.per, label: f.label, portions: f.portions || [], last: q }, ...db.recent.filter(x => k(x) !== k(f))].slice(0, 30);
  }

  // ---------- events ----------
  const acts = {
    scan: () => scanSheet(), close, undo() { const fn = undo; $('#toast').classList.remove('on'); undo = null; if (fn) { fn(); save(); render(); } },
    day(b) { const d = shift(day, +b.dataset.n); if (d <= today()) { day = d; render(); } },
    water(b) { const d = dayEdit(day); d.water = Math.max(0, d.water + +b.dataset.n); save(); render(); },
    add(b) { if (b.dataset.meal) meal = b.dataset.meal; addSheet(); },
    edit(b) { const e = dayRead(day).items.find(x => x.id === b.dataset.id); if (e) foodSheet({ ...e, portions: [] }, e); },
    delete() { const d = dayEdit(day), i = d.items.indexOf(food.entry), on = food.entry; if (i < 0) return close(); d.items.splice(i, 1); save(); close(); render(); toast('Deleted', () => d.items.splice(i, 0, on)); },
    qty(b) { $('#qty').value = b.dataset.n; sum(); },
    pick(b) { foodSheet(found[+b.dataset.i]); },
    custom: b => customSheet({ code: b.dataset.code }), retry: b => lookup(b.dataset.code), fix: () => customSheet(food.f),
    recipe: b => recipeSheet(Data.recipes[+b.dataset.i]),
    userecipe(b) { meal = b.dataset.slot; foodSheet(food.f); },
    slot(b) { slot = b.dataset.k; const y = scrollY; render(); scrollTo(0, y); },
    another() { dayIdx++; render(); },
    logday() { const d = dayEdit(day), es = dayList[dayIdx % dayList.length].meals.map(r => entryOf({ name: r.name, brand: '', unit: 'serving', base: 1, per: r.per }, 1, r.slot)); d.items.push(...es); save(); tab = 'today'; render(true); toast('Day logged', () => { d.items = d.items.filter(e => !es.includes(e)); }); },
    supp(b) { const s = dayEdit(today()).supps, id = b.dataset.id; s[id] = !s[id]; save(); b.setAttribute('aria-checked', s[id]); },
    avoid(b) { b.setAttribute('aria-pressed', b.getAttribute('aria-pressed') !== 'true'); },
    adjust(b) { const p = db.profile, old = [p.adjust, p.adjustedOn]; p.adjust = (p.adjust || 0) + +b.dataset.n; p.adjustedOn = today(); dayList = null; save(); render(); toast(`New target: ${fmt(targets().kcal)} kcal`, () => { [p.adjust, p.adjustedOn] = old; dayList = null; }); },
    delweight(b) { const d = b.dataset.d, v = db.weights[d]; delete db.weights[d]; dayList = null; save(); render(); toast('Weigh-in deleted', () => { db.weights[d] = v; dayList = null; }); },
    async export() {
      const file = new File([JSON.stringify(db)], `food-log-${today()}.json`, { type: 'application/json' });
      if (navigator.canShare?.({ files: [file] })) { try { await navigator.share({ files: [file] }); return; } catch (e) { if (e.name === 'AbortError') return; } }
      const a = document.createElement('a'); a.href = URL.createObjectURL(file); a.download = file.name; a.click(); setTimeout(() => URL.revokeObjectURL(a.href), 10000);
    },
    import() {
      const i = document.createElement('input'); i.type = 'file'; i.accept = '.json,application/json';
      i.onchange = async () => {
        try {
          const j = JSON.parse(await i.files[0].text());
          if (j.v !== 1 || !j.profile || !j.days || !j.weights) throw 0;
          const old = db; db = Object.assign(blank(), j); dayList = null; tab = 'today'; save(); render(true); toast('Backup restored', () => { db = old; dayList = null; });
        } catch { toast('That file isn’t a Food log backup.'); }
      };
      i.click();
    },
  };
  document.addEventListener('click', e => {
    const b = e.target.closest('[data-act],[data-go]'); if (!b || b.disabled) return;
    if (b.dataset.go) { tab = b.dataset.go; if (TABS.includes(tab)) day = tab === 'today' ? today() : day; render(true); return; }
    if (b.closest('#nav')) meal = null;
    acts[b.dataset.act]?.(b);
  });
  document.addEventListener('input', e => { if (e.target.id === 'qty') sum(); if (e.target.id === 'q') localResults(e.target.value); });
  document.addEventListener('change', async e => {
    if (e.target.id !== 'photo' || !e.target.files[0]) return;
    const mine = token; $('#scanErr').textContent = '';
    let code = null; try { code = await Scanner.fromFile(e.target.files[0]); } catch { /* handled below */ }
    if (mine !== token) return;
    if (code) lookup(code); else { $('#scanErr').textContent = 'No barcode found in that photo. Try a closer, sharper one.'; e.target.value = ''; }
  });

  const forms = {
    setup() {
      const v = { weight: num('f-weight'), height: num('f-height'), age: num('f-age'), goalLow: num('f-low'), goalHigh: num('f-high') }, sex = $('#f-sex').value;
      const bmi = v.goalLow / (v.height / 100) ** 2;
      const err = !(v.weight >= 35 && v.weight <= 350) ? 'Enter your weight in kg.' : !(v.height >= 120 && v.height <= 230) ? 'Enter your height in cm, for example 175.'
        : !(v.age >= 18 && v.age <= 100) ? 'Enter your age. These targets are only for adults of 18 and over.' : !sex ? 'Choose a sex for the energy formula.'
        : !(v.goalLow >= 35 && v.goalHigh >= v.goalLow && v.goalHigh <= 350) ? 'Enter your goal range, lower number first.' : bmi < 18.5 ? 'That goal is below a healthy weight for your height. Choose a higher one.' : '';
      $('#setupErr').textContent = err; if (err) return;
      const had = db.profile, was = had && weightNow();
      db.profile = { ...had, ...v, sex, activity: +$('#f-activity').value, training: +$('#f-activity').value >= 1.375, avoid: [...document.querySelectorAll('[data-act=avoid][aria-pressed=true]')].map(b => b.dataset.k).join('') };
      if (v.weight !== was) db.weights[today()] = v.weight;
      dayList = null; dayIdx = 0; tab = 'plan'; save(); render(true);
      navigator.storage?.persist?.();
    },
    weigh() {
      const kg = num('w-kg'), d = $('#w-date').value, err = !(kg >= 35 && kg <= 350) ? 'Enter your weight in kg.' : !d || d > today() ? 'Choose a date up to today.' : '';
      $('#weighErr').textContent = err; if (err) return;
      db.weights[d] = Math.round(kg * 10) / 10; dayList = null; save(); render(); toast('Weight saved');
    },
    typed() { const c = $('#codeIn').value.replace(/\D/g, ''), n = Plan.normalise(c); if (Plan.validCode(n)) lookup(n); else $('#scanErr').textContent = 'That number doesn’t look right. Check every digit under the bars.'; },
    search() { const q = $('#q').value.trim(); if (Plan.searchTerms(q)) onlineSearch(q); },
    amount() {
      const q = num('qty'), m = $('#mealSel').value, { f, entry } = food;
      if (!(q > 0 && q <= 10000)) { $('#amtErr').textContent = 'Enter an amount above 0.'; return; }
      if (entry) { entry.q = q; entry.meal = m; } else { dayEdit(day).items.push(entryOf(f, q, m)); remember(f, q); }
      save(); close(); tab = 'today'; render(!entry); toast(entry ? 'Saved' : `${f.name} added`);
    },
    custom() {
      const pre = food.f, name = $('#c-name').value.trim(), unit = $('#c-base').value, per = [0, 1, 2, 3, 4].map(i => num('c-' + i)); if (isNaN(per[4])) per[4] = 0;
      const err = !name ? 'Give it a name.' : per.some(v => !(v >= 0)) ? 'Fill in calories, protein, carbs and fat. Use 0 if there is none.'
        : unit !== 'serving' && (per[0] > 950 || per[1] + per[2] + per[3] > 105) ? 'Those values are too high for 100 g. Did you enter a whole serving?' : '';
      $('#customErr').textContent = err; if (err) return;
      const f = { name, brand: pre.brand || '', code: pre.code, label: unit === pre.unit ? pre.label : undefined, unit, base: unit === 'serving' ? 1 : 100, per, portions: unit === pre.unit ? pre.portions || [] : [], complete: true };
      db.foods[pre.code || 'own:' + name.toLowerCase()] = f; db.recent = db.recent.filter(x => !pre.code || x.code !== pre.code); save(); foodSheet(f);
    },
  };
  document.addEventListener('submit', e => { e.preventDefault(); forms[e.target.id]?.(); });
  document.addEventListener('visibilitychange', () => {
    if (document.hidden) { if ($('video', sheet)) close(); return; }
    // Left open overnight: move on to the new day, unless an older day is being viewed.
    if (lastToday !== today()) { if (day === lastToday) day = today(); lastToday = today(); if (!sheet.open && tab !== 'setup') render(); }
  });
  // Another tab saved: take its version rather than overwrite it later.
  addEventListener('storage', e => { if (e.key === KEY && e.newValue) { try { db = Object.assign(blank(), JSON.parse(e.newValue)); dayList = null; if (!sheet.open && tab !== 'setup') render(); } catch { /* keep ours */ } } });

  render();
  if ('serviceWorker' in navigator) navigator.serviceWorker.register('sw.js').catch(() => {});
})();
