const test = require('node:test'), assert = require('node:assert');
const P = require('../tracker/plan.js'), D = require('../tracker/data.js');
const me = { sex: 'm', age: 30, height: 180, activity: 1.5, goalLow: 80, goalHigh: 84, training: true };

test('targets add up and change mode at the goal', () => {
  const t = P.targets(me, 90);
  assert.equal(t.mode, 'cut');
  assert.ok(Math.abs(t.p * 4 + t.c * 4 + t.f * 9 - t.kcal) <= 15);
  assert.ok(t.weekly > 0.3 && t.weekly < 0.9);
  assert.equal(P.targets(me, 82).mode, 'hold');
  assert.equal(P.targets(me, 78).mode, 'gain');
});
test('trend needs enough data and measures slope', () => {
  const w = {}; for (let i = 0; i < 15; i++) w[`2026-03-${String(i + 1).padStart(2, '0')}`] = 90 - i * 0.1;
  assert.ok(Math.abs(P.trend(w, '2026-03-15') + 0.7) < 1e-6);
  assert.equal(P.trend({ '2026-03-15': 90 }, '2026-03-15'), null);
  assert.equal(P.advice('cut', -0.7, 90).step, 0);
  assert.equal(P.advice('cut', -1.5, 90).step, 150);
  assert.equal(P.advice('cut', 0.1, 90).step, -150);
});
test('barcodes', () => {
  assert.ok(P.validCode('5000159407236')); assert.ok(!P.validCode('5000159407237')); assert.ok(!P.validCode('123'));
  assert.equal(P.expandUpcE('04252614'), '042100005264');
  assert.equal(P.normalise('042100005264', 'upc_a'), '0042100005264');
});
test('Open Food Facts products', () => {
  const ok = P.fromOFF({ product_name: 'Bar', brands: 'A, B', quantity: '50 g', serving_quantity: '25', product_quantity: 50, nutriments: { energy_100g: 2092, proteins_100g: 10, carbohydrates_100g: '60', fat_100g: 24 } }, '1');
  assert.equal(ok.per[0], 500); assert.ok(ok.complete); assert.ok(!ok.suspect); assert.equal(ok.brand, 'A'); assert.equal(ok.portions.length, 2);
  assert.ok(!P.fromOFF({ product_name: 'X', nutriments: {} }, '1').complete);
  assert.equal(P.fromOFF({ product_name: 'D', quantity: '330 ml' }, '1').unit, 'ml');
  assert.ok(P.fromOFF({ product_name: 'X', nutriments: { 'energy-kcal_100g': 50, proteins_100g: 10, carbohydrates_100g: 60, fat_100g: 24 } }, '1').suspect);
});
test('food table energy agrees with its macros', () => {
  for (const f of D.foods) {
    if (f.id === 'lager') continue; // alcohol
    const [k, p, c, fat, fib] = f.per, e = 4 * p + 4 * c + 9 * fat;
    assert.ok(k >= e * 0.9 - 6 && k <= (e + 2 * fib) * 1.1 + 6, `${f.name}: ${k} vs ${e}`);
  }
});
test('suggested days hit the targets', () => {
  for (const avoid of ['', 'm', 'n', 'd', 'ms']) for (const kcal of [1900, 2400, 2800]) {
    const t = { kcal, p: 170, f: 70 }, best = D.days(t, avoid)[0];
    assert.ok(Math.abs(best.per[0] - kcal) / kcal < 0.1);
  }
});
test('palm oil and traffic lights', () => {
  const l = (tags, n = {}) => P.fromOFF({ product_name: 'X', nutriments: n, ingredients_analysis_tags: tags }, '1').label;
  assert.equal(l(['en:palm-oil']).palm, 'yes'); assert.equal(l(['en:may-contain-palm-oil']).palm, 'maybe');
  assert.equal(l(['en:palm-oil-free']).palm, 'no'); assert.equal(l(['en:palm-oil-content-unknown']).palm, null); assert.equal(l(undefined).palm, null);
  assert.equal(l([], { 'saturated-fat_100g': '8.4' }).sat, 8.4);
  assert.equal(P.light('sat', 8.4, 'g'), 'high'); assert.equal(P.light('sat', 1.5, 'g'), 'low'); assert.equal(P.light('sugar', 10.6, 'ml'), 'medium'); assert.equal(P.light('salt', null, 'g'), null);
});
test('live data quirks', () => {
  const f = P.fromOFF({ product_name: 'Beans', brands: ['xx:ben-jerry s'], product_quantity: 51, serving_quantity: 100, nutriments: { 'energy-kcal_100g': 338, proteins_100g: 4.7, carbohydrates_100g: 12.5, fat_100g: 0.2 } }, '1');
  assert.equal(f.brand, 'Ben-Jerry S'); assert.deepEqual(f.portions, [['Whole pack', 51]]); assert.ok(f.suspect);
  assert.equal(P.searchTerms("Ben & Jerry's: (NOT"), 'ben jerrys not');
});
