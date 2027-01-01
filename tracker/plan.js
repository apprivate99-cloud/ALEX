// Pure calculations: no DOM, no storage. Tested by tests/plan.test.js.
(function (root) {
  'use strict';
  const round = (n, step) => Math.round(n / step) * step;
  const clamp = (n, lo, hi) => Math.min(hi, Math.max(lo, n));

  // profile: {sex:'m'|'f', age, height (cm), activity, goalLow, goalHigh, adjust, training (bool)}
  function targets(profile, weight) {
    const goal = (profile.goalLow + profile.goalHigh) / 2;
    // Mifflin-St Jeor resting energy, times an activity factor.
    const bmr = 10 * weight + 6.25 * profile.height - 5 * profile.age + (profile.sex === 'm' ? 5 : -161);
    const tdee = bmr * profile.activity;
    const mode = weight > goal ? 'cut' : weight < profile.goalLow ? 'gain' : 'hold';
    const factor = mode === 'cut' ? 0.82 : mode === 'gain' ? 1.08 : 1;
    const floor = Math.max(profile.sex === 'm' ? 1500 : 1200, 0);
    const kcal = Math.max(floor, round(tdee * factor + (profile.adjust || 0), 10));
    // Protein and fat scale with goal weight, so extra body fat doesn't inflate them.
    const p = round(goal * 2, 5);
    const f = round(goal * 0.8, 5);
    const c = Math.max(0, round((kcal - p * 4 - f * 9) / 4, 5));
    const water = clamp(round(weight * 30, 250), 2000, 3500) + (profile.training ? 500 : 0);
    return {
      kcal, p, c, f, fibre: 30, water, mode, goal,
      tdee: round(tdee, 10), bmr: round(bmr, 10),
      weekly: (tdee - kcal) * 7 / 7700, // kg a week, first estimate
      caffeine: Math.min(400, round(weight * 3, 10)),
    };
  }

  // Least-squares slope of weigh-ins over the last `days` days, in kg a week.
  // Needs 4+ weigh-ins spanning 10+ days, otherwise water swings drown the signal.
  function trend(weights, today, days = 28) {
    const t = d => Date.parse(d + 'T00:00:00Z') / 864e5;
    const pts = Object.entries(weights).map(([d, w]) => [t(d) - t(today), w]).filter(([x]) => x > -days && x <= 0);
    if (pts.length < 4) return null;
    const xs = pts.map(a => a[0]);
    if (Math.max(...xs) - Math.min(...xs) < 10) return null;
    const mx = xs.reduce((a, b) => a + b) / xs.length, my = pts.reduce((a, b) => a + b[1], 0) / pts.length;
    return 7 * pts.reduce((a, [x, y]) => a + (x - mx) * (y - my), 0) / xs.reduce((a, x) => a + (x - mx) ** 2, 0);
  }

  // What to change, given the measured trend.
  function advice(mode, slope, weight) {
    if (slope === null || mode !== 'cut') return null;
    const pct = -slope / weight * 100;
    if (pct > 1) return { step: 150, text: 'You are losing faster than 1% of your weight a week, which puts muscle at risk. Eat a little more.' };
    if (pct < 0.25) return { step: -150, text: 'Your weight is barely moving. First check that oils, drinks and weekends are logged. If they are, eat a little less.' };
    return { step: 0, text: 'You are losing at a good pace for keeping muscle. Change nothing.' };
  }

  // --- barcodes ---
  function checkDigit(body) {
    let sum = 0;
    [...body].reverse().forEach((d, i) => { sum += d * (i % 2 ? 1 : 3); });
    return (10 - sum % 10) % 10;
  }
  const validCode = code => /^(\d{8}|\d{12,14})$/.test(code) && checkDigit(code.slice(0, -1)) === +code.slice(-1);

  // UPC-E is a squeezed UPC-A; databases store the long form.
  function expandUpcE(code) {
    if (!/^[01]\d{7}$/.test(code)) return code;
    const s = code[0], d = code.slice(1, 7), l = d[5], k = code[7];
    const body = l <= '2' ? d.slice(0, 2) + l + '0000' + d.slice(2, 5)
      : l === '3' ? d.slice(0, 3) + '00000' + d.slice(3, 5)
      : l === '4' ? d.slice(0, 4) + '00000' + d[4]
      : d.slice(0, 5) + '0000' + l;
    return s + body + k;
  }
  // 12-digit UPC-A and 13-digit EAN are the same number with a leading zero.
  function normalise(code, format) {
    if (format === 'upc_e') code = expandUpcE(code);
    return code.length === 12 ? '0' + code : code;
  }

  // Turn an Open Food Facts product into our food shape, or null if it has no usable nutrition.
  function fromOFF(prod, code) {
    const n = prod.nutriments || {};
    const num = v => (v === undefined || v === null || v === '' || !isFinite(v) ? null : +v);
    let k = num(n['energy-kcal_100g']);
    if (k === null) { const kj = num(n['energy-kj_100g']) ?? num(n.energy_100g); if (kj !== null) k = kj / 4.184; }
    const p = num(n.proteins_100g), c = num(n.carbohydrates_100g), f = num(n.fat_100g);
    const brands = Array.isArray(prod.brands) ? prod.brands[0] : (prod.brands || '').split(',')[0].trim();
    const food = {
      name: prod.product_name_en || prod.product_name || prod.generic_name || '',
      // The search service returns brands as tags, such as "xx:heinz".
      brand: /^[a-z]{2}:/.test(brands || '') ? brands.slice(3).replace(/(^|[\s-])\p{L}/gu, m => m.toUpperCase()) : brands || '',
      code, unit: /\d\s*(ml|cl|l)\b/i.test(prod.quantity || '') ? 'ml' : 'g', base: 100,
      per: [k, p, c, f, num(n.fiber_100g) || 0], portions: [],
    };
    const serving = num(prod.serving_quantity), pack = num(prod.product_quantity);
    // "Unknown" stays null: a missing ingredients list must never read as palm-oil free.
    const tags = prod.ingredients_analysis_tags || [], has = t => tags.includes('en:' + t);
    food.label = {
      sat: num(n['saturated-fat_100g']), sugar: num(n.sugars_100g), salt: num(n.salt_100g),
      palm: has('palm-oil') ? 'yes' : has('may-contain-palm-oil') ? 'maybe' : has('palm-oil-free') ? 'no' : null,
      ultra: +prod.nova_group === 4,
    };
    // Some listings give 100 g as the serving of a 51 g bar.
    if (serving > 0 && !(pack > 0 && serving > pack)) food.portions.push(['1 serving', serving]);
    if (pack > 0 && pack <= 1500 && pack !== serving) food.portions.push(['Whole pack', pack]);
    food.complete = !!food.name && [k, p, c, f].every(v => v !== null && v >= 0) && k <= 950;
    // Label energy should roughly match the macros; alcohol, polyols and typos break this.
    food.suspect = food.complete && Math.abs(k - (4 * p + 4 * c + 9 * f)) > Math.max(40, k * 0.25);
    return food;
  }

  // The search service reads Lucene syntax, so punctuation and AND/OR/NOT would be errors.
  const searchTerms = q => q.toLowerCase().replace(/['’‘]/g, '').replace(/[^\p{L}\p{N}%]+/gu, ' ').trim();

  // UK front-of-pack traffic lights, per 100 g, or the stricter per 100 ml limits for drinks.
  const LIGHTS = { sat: [1.5, 5], sugar: [5, 22.5], salt: [0.3, 1.5] };
  const LIGHTS_ML = { sat: [0.75, 2.5], sugar: [2.5, 11.25], salt: [0.3, 0.75] };
  function light(key, v, unit) {
    if (v === null || v === undefined) return null;
    const [lo, hi] = (unit === 'ml' ? LIGHTS_ML : LIGHTS)[key];
    return v <= lo ? 'low' : v > hi ? 'high' : 'medium';
  }

  const api = { light, searchTerms, targets, trend, advice, validCode, expandUpcE, normalise, fromOFF, round };
  if (typeof module !== 'undefined') module.exports = api; else root.Plan = api;
})(this);
