// Everyday foods and recipes. Values are typical figures per 100 g; recipe macros are
// calculated from the ingredients, so they can't drift from this table.
(function (root) {
  'use strict';
  // id: [name, kcal, protein, carbs, fat, fibre, portion label, portion g, flags]
  // flags: m meat, s fish/shellfish, d dairy, e egg, n nuts, w gluten, y soy
  const F = {
    chicken: ['Chicken breast, cooked', 165, 31, 0, 3.6, 0, '1 breast', 150, 'm'],
    thigh: ['Chicken thigh, skinless, cooked', 179, 24.8, 0, 8.2, 0, '2 thighs', 160, 'm'],
    turkey: ['Turkey breast mince, raw', 113, 24, 0, 1.9, 0, 'portion', 180, 'm'],
    beef: ['Beef mince 5% fat, raw', 125, 21, 0, 4.5, 0, 'portion', 180, 'm'],
    steak: ['Sirloin steak, lean, raw', 135, 23.5, 0, 4.5, 0, '1 steak', 220, 'm'],
    salmon: ['Salmon fillet, raw', 205, 20, 0, 13.5, 0, '1 fillet', 130, 's'],
    smoked: ['Smoked salmon', 184, 22.8, 0.5, 10, 0, 'half pack', 60, 's'],
    cod: ['Cod fillet, raw', 79, 18, 0, 0.7, 0, '1 fillet', 140, 's'],
    tuna: ['Tuna in spring water, drained', 109, 25, 0, 1, 0, '1 tin', 110, 's'],
    prawns: ['Prawns, cooked', 99, 24, 0.2, 0.3, 0, 'pack', 150, 's'],
    egg: ['Egg', 143, 12.6, 0.7, 9.9, 0, '1 egg', 50, 'e'],
    white: ['Egg white', 52, 10.9, 0.7, 0.2, 0, '100 ml', 100, 'e'],
    greek: ['Greek yoghurt, 0% fat', 54, 10.3, 3, 0, 0, 'bowl', 200, 'd'],
    skyr: ['Skyr, plain', 63, 11, 4, 0.2, 0, 'pot', 150, 'd'],
    cottage: ['Cottage cheese, low fat', 74, 11.5, 3.5, 1.5, 0, 'half tub', 150, 'd'],
    softch: ['Soft cheese, light', 140, 7.5, 5, 10, 0, 'spread', 30, 'd'],
    cheddar: ['Cheddar', 410, 25, 0.1, 34.4, 0, 'matchbox', 30, 'd'],
    feta: ['Feta', 270, 15, 1.5, 22.5, 0, 'portion', 40, 'd'],
    whey: ['Whey protein powder', 398, 80, 6, 6, 0, '1 scoop', 30, 'd'],
    milk: ['Semi-skimmed milk', 50, 3.6, 4.8, 1.8, 0, 'glass', 250, 'd'],
    oats: ['Porridge oats', 374, 11, 60, 8, 9, 'bowl', 50, 'w'],
    rice: ['White rice, cooked', 130, 2.7, 28, 0.3, 0.4, 'portion', 180, ''],
    brown: ['Brown rice, cooked', 123, 2.7, 25.6, 1, 1.6, 'portion', 180, ''],
    pasta: ['Pasta, cooked', 158, 5.8, 31, 0.9, 1.8, 'portion', 200, 'w'],
    noodles: ['Egg noodles, cooked', 138, 4.5, 25, 2, 1.2, 'nest', 150, 'we'],
    potato: ['Potato, raw weight', 77, 2, 17, 0.1, 2.1, '1 medium', 200, ''],
    sweet: ['Sweet potato, raw weight', 86, 1.6, 20, 0.1, 3, '1 medium', 200, ''],
    bread: ['Wholemeal bread', 235, 10, 41, 2.5, 7, '1 slice', 40, 'wy'],
    wrap: ['Wholemeal wrap', 290, 8.5, 47, 6, 6, '1 wrap', 62, 'w'],
    bagel: ['Bagel', 265, 10, 51, 1.6, 2.5, '1 bagel', 85, 'w'],
    lentils: ['Lentils, cooked', 116, 9, 20, 0.4, 8, 'half pouch', 125, ''],
    chickpeas: ['Chickpeas, tinned, drained', 122, 7.2, 16, 2.1, 6, 'half tin', 120, ''],
    kidney: ['Kidney beans, tinned, drained', 107, 7, 15, 0.6, 7, 'half tin', 120, ''],
    baked: ['Baked beans', 81, 4.7, 12.5, 0.4, 4, 'half tin', 200, ''],
    tofu: ['Tofu, firm', 131, 14, 2, 7.5, 1, 'half block', 140, 'y'],
    broccoli: ['Broccoli', 34, 2.8, 4, 0.4, 2.6, 'portion', 100, ''],
    spinach: ['Spinach', 23, 2.9, 1.4, 0.4, 2.2, '2 handfuls', 80, ''],
    pepper: ['Peppers', 28, 1, 5, 0.3, 2, '1 pepper', 150, ''],
    stirveg: ['Stir-fry vegetables', 35, 2, 5.5, 0.4, 2.5, 'half pack', 160, ''],
    salad: ['Mixed salad leaves', 17, 1.2, 2, 0.2, 1.5, 'bowl', 80, ''],
    tomatoes: ['Chopped tomatoes, tinned', 22, 1.1, 4, 0.1, 0.9, 'half tin', 200, ''],
    onion: ['Onion', 38, 1.1, 8, 0.1, 1.7, '1 onion', 120, ''],
    avocado: ['Avocado', 165, 2, 2, 15, 6.7, 'half', 70, ''],
    banana: ['Banana', 90, 1.1, 20.3, 0.3, 2.6, '1 banana', 110, ''],
    apple: ['Apple', 52, 0.3, 12, 0.2, 2.4, '1 apple', 150, ''],
    berries: ['Mixed berries', 43, 0.9, 8, 0.3, 3, 'handful', 100, ''],
    almonds: ['Almonds', 600, 21, 7, 51, 12, 'small handful', 25, 'n'],
    pb: ['Peanut butter', 600, 26, 13, 49, 6, '1 tbsp', 20, 'n'],
    oil: ['Olive oil', 899, 0, 0, 100, 0, '1 tsp', 5, ''],
    honey: ['Honey', 320, 0.3, 80, 0, 0, '1 tsp', 7, ''],
    ricecake: ['Rice cakes', 385, 8, 80, 3, 3, '1 cake', 8, ''],
    choc: ['Dark chocolate, 70%', 580, 8, 36, 43, 11, '2 squares', 20, 'd'],
    hummus: ['Hummus', 285, 7, 11, 22, 5, '2 tbsp', 50, ''],
    coconut: ['Light coconut milk', 70, 0.7, 2, 6.5, 0, 'half tin', 200, ''],
    soysauce: ['Soy sauce', 60, 8, 6, 0, 0, '1 tbsp', 15, 'wy'],
    lager: ['Lager, 4%', 33, 0.3, 2.3, 0, 0, '1 pint', 568, 'w'],
  };
  const R = [
    ['Protein overnight oats', 'Breakfast', 5, [['oats', 70], ['whey', 30], ['milk', 250], ['berries', 100]], 'Stir the oats, whey and milk together. Chill overnight and top with berries.'],
    ['Eggs and spinach on toast', 'Breakfast', 10, [['egg', 150], ['white', 100], ['bread', 80], ['spinach', 80], ['oil', 5]], 'Scramble 3 eggs with the whites, wilt the spinach in the same pan and pile onto 2 slices of toast.'],
    ['Greek yoghurt crunch bowl', 'Breakfast', 3, [['greek', 300], ['berries', 120], ['oats', 30], ['almonds', 15], ['honey', 10]], 'Layer everything in a bowl. Toast the oats first if you have 3 minutes.'],
    ['Smoked salmon bagel', 'Breakfast', 5, [['bagel', 85], ['smoked', 80], ['softch', 40], ['cottage', 100]], 'Toast the bagel, spread with soft cheese and top with salmon. Have the cottage cheese on the side.'],
    ['Beans, eggs and toast', 'Breakfast', 8, [['baked', 200], ['egg', 100], ['white', 100], ['bread', 40]], 'Warm the beans, scramble 2 eggs with the whites and serve on 1 slice of toast.'],
    ['Tofu scramble on toast', 'Breakfast', 10, [['tofu', 200], ['spinach', 80], ['tomatoes', 100], ['bread', 80]], 'Crumble the tofu into a hot pan with turmeric and pepper, add tomatoes and spinach, serve on toast.'],
    ['Chicken burrito bowl', 'Lunch', 15, [['chicken', 160], ['rice', 200], ['kidney', 80], ['pepper', 100], ['avocado', 50]], 'Fry the peppers with cumin and paprika, then build the bowl: rice, beans, chicken, avocado, lime.'],
    ['Tuna jacket potato', 'Lunch', 12, [['potato', 350], ['tuna', 110], ['cottage', 100], ['salad', 80]], 'Microwave the potato for 9 minutes, then fill with tuna mixed into cottage cheese.'],
    ['Chicken salad wraps', 'Lunch', 5, [['wrap', 124], ['chicken', 150], ['greek', 40], ['salad', 80]], 'Mix the yoghurt with garlic and lemon, then fill 2 wraps.'],
    ['Lentil and feta bowl', 'Lunch', 5, [['lentils', 250], ['feta', 50], ['salad', 100], ['pepper', 100], ['greek', 100]], 'Toss ready-cooked lentils with peppers and leaves. Top with feta and lemony yoghurt.'],
    ['Prawn rice salad', 'Lunch', 8, [['prawns', 180], ['brown', 220], ['avocado', 60], ['pepper', 100]], 'Use a rice pouch, cooled. Add prawns, peppers, avocado, lime and chilli.'],
    ['Chickpea and tofu bowl', 'Lunch', 15, [['tofu', 180], ['chickpeas', 120], ['brown', 150], ['spinach', 80]], 'Crisp the tofu cubes in a dry non-stick pan, add chickpeas and curry powder, serve over rice.'],
    ['Beef chilli and rice', 'Dinner', 35, [['beef', 180], ['kidney', 100], ['tomatoes', 200], ['onion', 80], ['rice', 200]], 'Brown the beef and onion, add spices, tomatoes and beans, simmer for 25 minutes. Freezes well.'],
    ['Salmon, potatoes and greens', 'Dinner', 25, [['salmon', 130], ['potato', 300], ['broccoli', 200]], 'Roast the salmon for 12 minutes at 200°C. Boil the potatoes and steam the broccoli.'],
    ['Turkey bolognese', 'Dinner', 25, [['turkey', 180], ['pasta', 220], ['tomatoes', 200], ['onion', 60], ['cheddar', 15]], 'Brown the turkey and onion, add tomatoes and oregano, simmer for 15 minutes, serve over pasta.'],
    ['Prawn stir-fry noodles', 'Dinner', 12, [['prawns', 200], ['noodles', 200], ['stirveg', 250], ['oil', 8], ['soysauce', 20]], 'Fry the veg on high for 3 minutes, add prawns, noodles and soy, toss for 2 minutes.'],
    ['Chicken and spinach curry', 'Dinner', 30, [['thigh', 180], ['coconut', 150], ['tomatoes', 150], ['spinach', 100], ['rice', 180]], 'Simmer curry paste, coconut milk and tomatoes, add chicken until hot through, then stir in the spinach.'],
    ['Steak and sweet potato wedges', 'Dinner', 35, [['steak', 220], ['sweet', 300], ['oil', 8], ['broccoli', 150]], 'Roast the oiled wedges for 30 minutes at 200°C. Sear the steak for 2 to 3 minutes a side and rest it.'],
    ['Cod, chickpea and potato traybake', 'Dinner', 40, [['cod', 250], ['potato', 300], ['chickpeas', 100], ['pepper', 150], ['oil', 10]], 'Roast the potatoes and peppers for 25 minutes at 200°C, add chickpeas and cod for 12 more.'],
    ['Lentil and tofu curry', 'Dinner', 25, [['tofu', 200], ['lentils', 150], ['coconut', 150], ['tomatoes', 200], ['rice', 120]], 'Simmer the lentils with curry paste, tomatoes and coconut milk. Fold in crisped tofu.'],
    ['Banana protein shake', 'Snack', 2, [['whey', 30], ['banana', 110], ['milk', 300]], 'Blend with ice. Good an hour or two either side of training.'],
    ['Cottage cheese rice cakes', 'Snack', 3, [['cottage', 200], ['ricecake', 24]], 'Spread over 3 rice cakes with black pepper and sliced tomato.'],
    ['Skyr and almonds', 'Snack', 1, [['skyr', 200], ['almonds', 20]], 'Add cinnamon or a few berries.'],
    ['Apple and peanut butter', 'Snack', 2, [['apple', 150], ['pb', 25]], 'Slice and dip.'],
    ['Boiled eggs and fruit', 'Snack', 8, [['egg', 100], ['apple', 150]], 'Boil the eggs for 7 minutes. Do six at once for the week.'],
    ['Skyr, banana and honey', 'Snack', 2, [['skyr', 250], ['banana', 110], ['honey', 10]], 'Slice the banana over the skyr and drizzle.'],
    ['Hummus and peppers', 'Snack', 2, [['hummus', 60], ['pepper', 150]], 'Slice and dip.'],
  ];
  const foods = Object.entries(F).map(([id, v]) => ({
    id, name: v[0], brand: '', unit: 'g', base: 100, per: v.slice(1, 6), portions: [[v[6], v[7]]], flags: v[8],
  }));
  const byId = Object.fromEntries(foods.map(f => [f.id, f]));
  const recipes = R.map(([name, slot, mins, items, how]) => {
    const per = [0, 0, 0, 0, 0]; let flags = '';
    for (const [id, g] of items) { byId[id].per.forEach((v, i) => { per[i] += v * g / 100; }); flags += byId[id].flags; }
    return { name, slot, mins, items, how, flags, per: per.map(v => Math.round(v * 10) / 10) };
  });

  // Full days whose total lands close to the targets. Returns the best `keep`, closest first.
  function days(t, avoid = '', keep = 25) {
    const ok = recipes.filter(r => ![...avoid].some(a => r.flags.includes(a)));
    const by = s => ok.filter(r => r.slot === s), sn = by('Snack'), out = [];
    const score = per => Math.abs(per[0] - t.kcal) / t.kcal
      + Math.max(0, t.p - per[1]) / t.p * 1.5 + Math.max(0, per[1] - t.p * 1.25) / t.p * 0.5
      + Math.max(0, per[3] - t.f * 1.15) / t.f * 0.3;
    const snacks = [[]]; // none, or any 1, 2 or 3 different snacks
    sn.forEach((a, i) => { snacks.push([a]); sn.forEach((b, j) => { if (j > i) { snacks.push([a, b]); sn.forEach((c, k) => { if (k > j) snacks.push([a, b, c]); }); } }); });
    for (const b of by('Breakfast')) for (const l of by('Lunch')) for (const d of by('Dinner')) for (const s of snacks) {
      const meals = [b, l, d, ...s], per = [0, 0, 0, 0, 0];
      for (const m of meals) for (let i = 0; i < 5; i++) per[i] += m.per[i];
      out.push({ meals, per, score: score(per) });
    }
    out.sort((a, b) => a.score - b.score);
    // Keep variety: no two suggestions share the same three main meals.
    const seen = new Set();
    return out.filter(o => { const k = o.meals.slice(0, 3).map(m => m.name).join(); return !seen.has(k) && seen.add(k); }).slice(0, keep);
  }
  const api = { foods, byId, recipes, days };
  if (typeof module !== 'undefined') module.exports = api; else root.Data = api;
})(this);
