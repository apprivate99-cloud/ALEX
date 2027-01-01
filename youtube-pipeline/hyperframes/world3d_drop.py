"""3D "drop" kit: a football dropped off the Burj Khalifa (828 m), real drag physics, caught by a keeper at the bottom.

One beat, art="w3d_drop":
  ev    = dict(drop=<word>, land=<word>)   the fall runs between these words; ball time is stretched so it lands on "land"
  shots = [dict(w, mode, ...)]
     mode "abs"    p0/p1/l0/l1 absolute (world metres, tower at the origin, ball falls at x=DX)
     mode "follow" o0/o1 camera offset from the ball, lo look offset
     mode "pov"    the keeper's eyes, looking up at the ball, gloves in shot
     mode "behind" low behind the keeper looking up
     flags: hud (speed/height/time readout), arrows (air vs gravity), ring (marker round the far-away ball), shake
  bars  = dict(w, until, rows=[(label, value, colour)], unit)   comparison bars
  chips = tour-kit chips.
Physics: v(t) = vt*tanh(g t/vt), fall(t) = vt^2/g * ln cosh(g t/vt), vt = 34.7 m/s (~125 km/h, COMSOL estimate), H = 828 m.
"""
import json
from world3d import JS_KIT, _times
from world3d_tour import _overlays
from paycheck2 import T

DROP_JS = r"""
const SHOTS = __SHOTS__, DUR = __DUR__, T0 = __T0__, TL = __TL__;
const H = 828, G = 9.81, VT = 34.7, DX = 70;
const FALL = (VT / G) * Math.acosh(Math.exp(H * G / (VT * VT)));   // seconds to reach the ground
const canvas = document.getElementById("__CV__");
const r = new T3.WebGLRenderer({canvas, antialias: true, preserveDrawingBuffer: true, logarithmicDepthBuffer: true});
r.setPixelRatio(1); r.setSize(1080, 1920, false);
r.toneMapping = T3.ACESFilmicToneMapping; r.toneMappingExposure = 1.05; r.outputColorSpace = T3.SRGBColorSpace;
const sc = new T3.Scene();
// ---------- sky dome + sun; the same sky, blurred, is the reflection environment for glass, water and the ball
function skyDome(R) { const g = new T3.SphereGeometry(R, 48, 24), pos = g.attributes.position, cols = [];
  const top = new T3.Color(0x1d5bab), mid = new T3.Color(0x7db0df), hor = new T3.Color(0xe6edf0), gnd = new T3.Color(0xcdb994);
  for (let k = 0; k < pos.count; k++) { const y = pos.getY(k) / R, c = new T3.Color();
    if (y > .22) c.copy(mid).lerp(top, Math.pow((y - .22) / .78, .8)); else if (y > 0) c.copy(hor).lerp(mid, y / .22); else c.copy(hor).lerp(gnd, Math.min(1, -y * 5)); cols.push(c.r, c.g, c.b); }
  g.setAttribute("color", new T3.Float32BufferAttribute(cols, 3)); return new T3.Mesh(g, new T3.MeshBasicMaterial({vertexColors: true, side: T3.BackSide, fog: false, depthWrite: false})); }
const DOME = skyDome(8000); sc.add(DOME);
const SUNDIR = new T3.Vector3(.62, .42, .52).normalize();
const sunDisc = new T3.Sprite(new T3.SpriteMaterial({map: GLOW, color: 0xfff1d6, transparent: true, depthWrite: false, fog: false, blending: T3.AdditiveBlending})); sunDisc.scale.set(1800, 1800, 1); sunDisc.position.copy(SUNDIR).multiplyScalar(8000); sc.add(sunDisc);
{ const es = new T3.Scene(); es.add(skyDome(100)); const sd = new T3.Mesh(new T3.SphereGeometry(7, 16, 8), new T3.MeshBasicMaterial({color: new T3.Color(9, 8.2, 7)})); sd.position.copy(SUNDIR).multiplyScalar(85); es.add(sd);
  const pm = new T3.PMREMGenerator(r); sc.environment = pm.fromScene(es, .015).texture; }
sc.fog = new T3.Fog(0xdfe8ed, 1500, 7800);
const cam = new T3.PerspectiveCamera(40, 1080 / 1920, .1, 9500); sc.add(cam);
sc.add(new T3.HemisphereLight(0xdfeaff, 0xcbb68c, .55));
const sun = new T3.DirectionalLight(0xfff0d8, 2.4); sun.position.copy(SUNDIR).multiplyScalar(1000); sc.add(sun);
function uvs(g, su, sv) { const uv = g.attributes.uv; for (let k = 0; k < uv.count; k++) uv.setXY(k, uv.getX(k) * su, uv.getY(k) * sv); return g; }
// ---------- ground: desert, a city grid of roads and blocks, the lake, the plaza
const SANDT = tex(256, 256, (c, W, Hh) => { c.fillStyle = "#d9c49b"; c.fillRect(0, 0, W, Hh); for (let k = 0; k < 900; k++) { c.fillStyle = `rgba(${150 + rnd() * 60},${120 + rnd() * 40},80,.12)`; c.fillRect(rnd() * W, rnd() * Hh, 3 + rnd() * 9, 2); } });
SANDT.wrapS = SANDT.wrapT = T3.RepeatWrapping; SANDT.repeat.set(60, 60);
const des = new T3.Mesh(new T3.PlaneGeometry(18000, 18000), new T3.MeshStandardMaterial({map: SANDT, roughness: 1})); des.rotation.x = -Math.PI / 2; des.position.y = -.3; sc.add(des);
const GRID = tex(1024, 1024, (c, W, Hh) => { c.fillStyle = "#5d6068"; c.fillRect(0, 0, W, Hh); const B = 128;
  for (let x = 0; x < W; x += B) for (let y = 0; y < Hh; y += B) { c.fillStyle = ["#c9c4b8", "#bfbab0", "#d2cdc1", "#b8b3a8"][(x / B + y / B * 3) % 4]; c.fillRect(x + 12, y + 12, B - 24, B - 24);
    if ((x / B * 7 + y / B * 3) % 5 === 0) { c.fillStyle = "#7f9a6a"; c.fillRect(x + 22, y + 22, B - 44, B - 44); } }
  c.strokeStyle = "rgba(255,255,255,.55)"; c.setLineDash([10, 12]); c.lineWidth = 2; for (let k = 0; k <= W; k += B) { c.beginPath(); c.moveTo(k + 6, 0); c.lineTo(k + 6, Hh); c.stroke(); c.beginPath(); c.moveTo(0, k + 6); c.lineTo(W, k + 6); c.stroke(); } });
GRID.wrapS = GRID.wrapT = T3.RepeatWrapping; GRID.repeat.set(14, 14); GRID.anisotropy = 8;
const cityG = new T3.Mesh(new T3.CircleGeometry(2600, 72), new T3.MeshStandardMaterial({map: GRID, roughness: .95})); cityG.rotation.x = -Math.PI / 2; cityG.position.y = -.15; sc.add(cityG);
const PAVE = tex(1024, 1024, (c, W, Hh) => { c.fillStyle = "#e8e2d6"; c.fillRect(0, 0, W, Hh); c.strokeStyle = "rgba(150,135,110,.35)"; c.lineWidth = 2;
  for (let rr = 40; rr < 720; rr += 36) { c.beginPath(); c.arc(W / 2, Hh / 2, rr, 0, 6.283); c.stroke(); }
  for (let a = 0; a < 96; a++) { c.beginPath(); c.moveTo(W / 2, Hh / 2); c.lineTo(W / 2 + Math.cos(a / 96 * 6.283) * 800, Hh / 2 + Math.sin(a / 96 * 6.283) * 800); c.stroke(); }
  c.fillStyle = "rgba(190,170,140,.35)"; for (let rr = 200; rr < 520; rr += 160) { c.lineWidth = 18; c.strokeStyle = "rgba(196,176,140,.45)"; c.beginPath(); c.arc(W / 2, Hh / 2, rr, 0, 6.283); c.stroke(); } });
const plaza = new T3.Mesh(new T3.CircleGeometry(150, 96), new T3.MeshStandardMaterial({map: PAVE, roughness: .85})); plaza.rotation.x = -Math.PI / 2; plaza.position.y = .03; sc.add(plaza);
const WATER = new T3.MeshStandardMaterial({color: 0x1a4c68, metalness: .95, roughness: .07});
const lakeS = new T3.Shape(); for (let k = 0; k <= 64; k++) { const a = k / 64 * 6.283, rx = 330 + 60 * Math.sin(a * 2), rz = 150 + 30 * Math.cos(a * 3); k ? lakeS.lineTo(Math.cos(a) * rx, Math.sin(a) * rz) : lakeS.moveTo(Math.cos(a) * rx, Math.sin(a) * rz); }
const lake = new T3.Mesh(new T3.ShapeGeometry(lakeS, 24), WATER); lake.rotation.x = -Math.PI / 2; lake.position.set(-60, .08, 330); sc.add(lake);
const rim = new T3.Mesh(new T3.ShapeGeometry(lakeS, 24), mat(0xd9d2c4)); rim.rotation.x = -Math.PI / 2; rim.scale.set(1.06, 1.08, 1); rim.position.set(-60, .05, 330); sc.add(rim);
// palms: tapered trunk + drooping fronds
const PT = new T3.InstancedMesh(new T3.CylinderGeometry(.22, .38, 1, 7).translate(0, .5, 0), mat(0x8a6a48, {roughness: 1}), 220);
const FR = new T3.InstancedMesh(new T3.ConeGeometry(.55, 5.2, 4).translate(0, 2.6, 0).scale(1, 1, .25), mat(0x3f7f3c, {roughness: .9}), 220 * 8);
{ let n = 0, f = 0; const place = (x, z) => { if (n >= 220) return; const h = 8 + rnd() * 5; _m.compose(_v.set(x, 0, z), _q.identity(), _s.set(1, h, 1)); PT.setMatrixAt(n++, _m);
    for (let j = 0; j < 8; j++) { _e.set(1.05 + rnd() * .35, j / 8 * 6.283 + rnd() * .3, 0, "YXZ"); _q.setFromEuler(_e); _m.compose(_v.set(x, h, z), _q, _s.set(1, 1, 1)); FR.setMatrixAt(f++, _m); } };
  for (let k = 0; k < 70; k++) { const a = k / 70 * 6.283; place(Math.cos(a) * 140, Math.sin(a) * 140); }
  for (let k = 0; k < 90; k++) { const a = k / 90 * 6.283; place(-60 + Math.cos(a) * 395, 330 + Math.sin(a) * 185); }
  for (let k = 0; k < 60; k++) place(-600 + k * 20, -170);
  PT.count = n; FR.count = f; sc.add(PT); sc.add(FR); }
// city towers: three facade styles, taller towards Downtown
function winTex(base, glass, cols, rows, fin) { return tex(256, 512, (c, W, Hh) => { c.fillStyle = base; c.fillRect(0, 0, W, Hh); const cw = W / cols, rh = Hh / rows;
  for (let i = 0; i < cols; i++) for (let j = 0; j < rows; j++) { const g = c.createLinearGradient(0, j * rh, 0, (j + 1) * rh); g.addColorStop(0, glass[0]); g.addColorStop(1, glass[1]); c.fillStyle = g; c.fillRect(i * cw + fin, j * rh + fin * .7, cw - fin * 2, rh - fin * 1.6); } }); }
const STY = [[winTex("#c9ced3", ["#6f8fae", "#2f4a66"], 6, 40, 2), .6, .2], [winTex("#d8cdb8", ["#4b5866", "#222a33"], 5, 18, 5), .05, .7], [winTex("#2d3945", ["#7fa5c6", "#3b5978"], 10, 70, 1.2), .75, .12], [winTex("#e9e6df", ["#8aa9c2", "#50708e"], 8, 30, 3), .4, .3]];
const CB = STY.map(([m, me, ro]) => { const im = new T3.InstancedMesh(new T3.BoxGeometry(1, 1, 1).translate(0, .5, 0), new T3.MeshStandardMaterial({map: m, metalness: me, roughness: ro}), 500); im.count = 0; sc.add(im); return im; });
for (let k = 0; k < 1500; k++) { const a = rnd() * 6.283, rr = 190 + Math.pow(rnd(), .85) * 2300, x = Math.cos(a) * rr, z = Math.sin(a) * rr;
  if (Math.hypot((x + 60) / 1.25, z - 330) < 330 || rr < 170) continue; const near = Math.max(0, 1 - (rr - 190) / 900);
  let h = 14 + rnd() * 40; if (rnd() < .45 * near + .05) h = 80 + rnd() * 300 * (.35 + near);
  const s = h > 120 ? (rnd() < .6 ? 2 : 0) : (rnd() < .5 ? 1 : 3), im = CB[s]; if (im.count >= 500) continue;
  const w = 18 + rnd() * 26, d = 18 + rnd() * 26; _e.set(0, Math.round(rnd() * 4) * .785 * (rnd() < .3 ? 1 : 0), 0); _q.setFromEuler(_e);
  _m.compose(_v.set(x, 0, z), _q, _s.set(w, h, d)); im.setMatrixAt(im.count++, _m); im.setColorAt(im.count - 1, new T3.Color().setHSL(.58 + rnd() * .06, .08, .82 + rnd() * .18)); }
CB.forEach(im => { im.instanceMatrix.needsUpdate = true; if (im.instanceColor) im.instanceColor.needsUpdate = true; });
// ---------- the tower: Y plan, three wings stepping back in a spiral, stainless fins over blue-grey glass, then the spire
const FAC = tex(256, 1024, (c, W, Hh) => { for (let x = 0; x < W; x += 32) { const g = c.createLinearGradient(x, 0, x + 32, 0); g.addColorStop(0, "#3c5670"); g.addColorStop(.5, "#6e8ba6"); g.addColorStop(.68, "#3c5670");
    g.addColorStop(.7, "#e9eef2"); g.addColorStop(.85, "#ffffff"); g.addColorStop(1, "#9aa8b5"); c.fillStyle = g; c.fillRect(x, 0, 32, Hh); }
  for (let y = 0; y < Hh; y += 16) { c.fillStyle = "rgba(220,228,235,.55)"; c.fillRect(0, y, W, 2); } });
FAC.wrapS = FAC.wrapT = T3.RepeatWrapping; FAC.anisotropy = 8;
const FM = new T3.MeshStandardMaterial({map: FAC, metalness: .8, roughness: .2, envMapIntensity: 1.3});
const TOWER = new T3.Group(); sc.add(TOWER);
const TIER = 22.5, NT = 26, TOPY = NT * TIER;
const addM = (g, x, y, z, ry) => { const m = new T3.Mesh(g, FM); m.position.set(x, y, z); m.rotation.y = ry || 0; TOWER.add(m); };
for (let k = 0; k < NT; k++) { const y0 = k * TIER, f = k / NT, rc = 17 * (1 - f * .62);
  addM(uvs(new T3.CylinderGeometry(rc, rc, TIER, 6), rc * 6 / 10, TIER / 12), 0, y0 + TIER / 2, 0, .52);
  for (let j = 0; j < 3; j++) { const L = 58 * Math.pow(Math.max(0, 1 - (k * 3 + j) / (NT * 3 + 1)), .85); if (L < 4) continue; const a = j * 2.0944 + .52, w = 24 * (1 - f * .45);
    const ry = -a + Math.PI / 2; addM(uvs(new T3.BoxGeometry(w, TIER, L), L / 10, TIER / 12), Math.cos(a) * L / 2, y0 + TIER / 2, Math.sin(a) * L / 2, ry);
    addM(uvs(new T3.CylinderGeometry(w / 2, w / 2, TIER, 20, 1, false, 0, Math.PI), w * 1.57 / 10, TIER / 12), Math.cos(a) * L, y0 + TIER / 2, Math.sin(a) * L, ry + Math.PI / 2);
    // setback terrace ledge
    const ledge = new T3.Mesh(new T3.BoxGeometry(w + .8, .8, L + .4), mat(0xdfe5ea, {metalness: .6, roughness: .3})); ledge.position.set(Math.cos(a) * L / 2, y0 + TIER, Math.sin(a) * L / 2); ledge.rotation.y = ry; TOWER.add(ledge); } }
addM(uvs(new T3.CylinderGeometry(4.2, 6.2, 60, 12), 3, 5), 0, TOPY + 30, 0);
const SPM = mat(0xe8edf1, {metalness: .9, roughness: .18});
const sp = new T3.Mesh(new T3.CylinderGeometry(.4, 4.2, H - TOPY - 60, 14), SPM); sp.position.y = TOPY + 60 + (H - TOPY - 60) / 2; TOWER.add(sp);
for (let k = 0; k < 6; k++) { const yy = TOPY + 70 + k * 28, rr = 4.2 * (1 - (yy - TOPY - 60) / (H - TOPY - 60)) + .5; const ring = new T3.Mesh(new T3.CylinderGeometry(rr + .6, rr + .6, 1.6, 14), SPM); ring.position.y = yy; TOWER.add(ring); }
const tip = new T3.Mesh(new T3.SphereGeometry(.9, 10, 8), new T3.MeshStandardMaterial({color: 0xff3b30, emissive: 0xff2a1a, emissiveIntensity: 2})); tip.position.y = H + .3; TOWER.add(tip);
const pod = new T3.Mesh(new T3.CylinderGeometry(72, 76, 6, 48), mat(0xd7dde2, {metalness: .3, roughness: .4})); pod.position.y = 3; TOWER.add(pod);
// ---------- the ball: a real truncated-icosahedron pattern (12 black pentagons, 20 white hexagons, seams)
const ballG = new T3.IcosahedronGeometry(1, 28);
{ const P = [], Hx = [], ico = new T3.IcosahedronGeometry(1, 0), ip = ico.attributes.position, seen = [];
  for (let k = 0; k < ip.count; k++) { const v = new T3.Vector3().fromBufferAttribute(ip, k).normalize(); if (!seen.some(q => q.distanceTo(v) < 1e-3)) seen.push(v); }
  seen.forEach(v => P.push(v)); for (let k = 0; k < ip.count; k += 3) Hx.push(new T3.Vector3().fromBufferAttribute(ip, k).add(new T3.Vector3().fromBufferAttribute(ip, k + 1)).add(new T3.Vector3().fromBufferAttribute(ip, k + 2)).normalize());
  const pos = ballG.attributes.position, nor = ballG.attributes.normal, cols = [], v = new T3.Vector3();
  for (let k = 0; k < pos.count; k++) { v.fromBufferAttribute(pos, k).normalize(); nor.setXYZ(k, v.x, v.y, v.z);
    let d1 = 9, d2 = 9, pent = false; for (const q of P) { const d = v.angleTo(q); if (d < d1) { d2 = d1; d1 = d; pent = true; } else if (d < d2) d2 = d; }
    for (const q of Hx) { const d = v.angleTo(q); if (d < d1) { d2 = d1; d1 = d; pent = false; } else if (d < d2) d2 = d; }
    const seam = d2 - d1 < .028; const c = seam ? .28 : pent ? .045 : .93; cols.push(c, c, pent && !seam ? c * 1.05 : c); }
  ballG.setAttribute("color", new T3.Float32BufferAttribute(cols, 3)); }
const ball = new T3.Mesh(ballG, new T3.MeshPhysicalMaterial({vertexColors: true, roughness: .38, clearcoat: .6, clearcoatRoughness: .25})); sc.add(ball);
const TRAIL = new T3.Mesh(new T3.CylinderGeometry(.12, .12, 1, 8), new T3.MeshBasicMaterial({color: 0xff6a2a, transparent: true, opacity: .85, fog: false})); sc.add(TRAIL);
// speed streaks around the ball
const STK = new T3.InstancedMesh(new T3.BoxGeometry(.035, 1, .035), new T3.MeshBasicMaterial({color: 0xffffff, transparent: true, opacity: .35, depthWrite: false}), 90); sc.add(STK);
const SK = []; for (let k = 0; k < 90; k++) { const a = rnd() * 6.283, rr = 2.5 + rnd() * 9; SK.push([Math.cos(a) * rr, rnd() * 40, Math.sin(a) * rr, .6 + rnd() * .8]); }
// ---------- the keeper (capsules, arms up, looking up)
const KX = DX, KZ = 0;
const keeper = new T3.Group(); keeper.position.set(KX, 0, KZ + .9); sc.add(keeper);
{ const SKIN = 0x9c6a4a, KIT = 0x1ea85a, KIT2 = 0x12733c, BLK = 0x16181d;
  const cap = (r, l, c, x, y, z, rx, rz, sx, sz) => { const m = new T3.Mesh(new T3.CapsuleGeometry(r, l, 6, 14), mat(c, {roughness: .6})); m.position.set(x, y, z); m.rotation.set(rx || 0, 0, rz || 0); m.scale.set(sx || 1, 1, sz || 1); keeper.add(m); return m; };
  for (const sx of [-1, 1]) { cap(.085, .34, KIT, sx * .11, .27, 0); cap(.1, .34, SKIN, sx * .11, .68, 0);
    const bt = cap(.07, .16, BLK, sx * .11, .07, .06, 1.5707); cap(.06, .22, KIT, sx * .24, 1.56, 0, 0, sx * -.5);
    cap(.05, .22, SKIN, sx * .2, 1.84, .04, -.2, sx * .35); const gl = cap(.075, .1, 0xf3f4f6, sx * .16, 2.05, .07, -.25, sx * .2, 1.15, .75); cap(.078, .02, 0xff5a1f, sx * .175, 1.98, .06, -.25, sx * .2, 1.15, .8); }
  const sh = new T3.Mesh(new T3.CylinderGeometry(.21, .19, .3, 20), mat(BLK, {roughness: .7})); sh.position.y = .93; keeper.add(sh);
  cap(.21, .3, KIT, 0, 1.33, 0, 0, 0, 1.12, .72); const col2 = new T3.Mesh(new T3.TorusGeometry(.08, .025, 8, 16), mat(KIT2)); col2.rotation.x = 1.57; col2.position.y = 1.6; keeper.add(col2);
  const nk = new T3.Mesh(new T3.CylinderGeometry(.055, .06, .12, 10), mat(SKIN)); nk.position.y = 1.64; keeper.add(nk);
  const hd = new T3.Group(); hd.position.set(0, 1.78, 0); hd.rotation.x = -.55; keeper.add(hd);
  const sk = new T3.Mesh(new T3.SphereGeometry(.115, 24, 18), mat(SKIN, {roughness: .55})); sk.scale.set(1, 1.15, 1.05); hd.add(sk);
  const hr = new T3.Mesh(new T3.SphereGeometry(.122, 24, 14, 0, 6.283, 0, 1.25), mat(0x24170f, {roughness: .9})); hr.position.set(0, .035, -.012); hr.rotation.x = .25; hd.add(hr);
  for (const sx of [-1, 1]) { const ey = new T3.Mesh(new T3.SphereGeometry(.016, 10, 8), mat(0xf4f1ea)); ey.position.set(sx * .042, .018, .1); hd.add(ey);
    const pu = new T3.Mesh(new T3.SphereGeometry(.009, 8, 6), mat(0x1a120c)); pu.position.set(sx * .042, .024, .114); hd.add(pu);
    const br = new T3.Mesh(new T3.BoxGeometry(.04, .009, .012), mat(0x24170f)); br.position.set(sx * .044, .05, .108); br.rotation.z = sx * -.15; hd.add(br); }
  const no = new T3.Mesh(new T3.ConeGeometry(.016, .04, 8), mat(SKIN)); no.rotation.x = 1.57; no.position.set(0, -.012, .125); hd.add(no);
  const mo = new T3.Mesh(new T3.BoxGeometry(.045, .008, .01), mat(0x5a2e22)); mo.position.set(0, -.055, .112); hd.add(mo);
  for (const sx of [-1, 1]) { const ear = new T3.Mesh(new T3.SphereGeometry(.028, 8, 6), mat(SKIN)); ear.position.set(sx * .115, 0, 0); hd.add(ear); } }
const GL = new T3.Group();
// air (up) and gravity (down) arrows
function arrow(c) { const g2 = new T3.Group(); const sh = new T3.Mesh(new T3.CylinderGeometry(.22, .22, 1, 10), new T3.MeshBasicMaterial({color: c})); sh.position.y = .5; g2.add(sh);
  const hd = new T3.Mesh(new T3.ConeGeometry(.6, 1.2, 14), new T3.MeshBasicMaterial({color: c})); g2.add(hd); g2.userData = {sh, hd}; sc.add(g2); return g2; }
const AUP = arrow(0xffffff), ADN = arrow(0xff4b3a);
function setArrow(A, base, dir, len) { A.visible = len > .05; A.position.copy(base); A.rotation.set(dir > 0 ? 0 : Math.PI, 0, 0);
  A.userData.sh.scale.y = len; A.userData.sh.position.y = len / 2; A.userData.hd.position.y = len + .6; }
// ---------- physics + state
function tau(t) { if (t <= T0) return 0; return Math.min(FALL, (t - T0) * FALL / Math.max(1, TL - T0)); }
function fallen(tt) { return (VT * VT / G) * Math.log(Math.cosh(G * tt / VT)); }
function speed(tt) { return VT * Math.tanh(G * tt / VT); }
const HUD = {s: document.getElementById("__P__spd"), h: document.getElementById("__P__hgt"), t: document.getElementById("__P__tim"), box: document.getElementById("__P__hud"),
  ring: document.getElementById("__P__ring"), air: document.getElementById("__P__air"), grv: document.getElementById("__P__grv")};
const BV = new T3.Vector3(), pv = new T3.Vector3(), lv = new T3.Vector3(), pr = new T3.Vector3();
function shotAt(t) { let i = 0; while (i + 1 < SHOTS.length && t >= SHOTS[i + 1].t) i++; return i; }
const L3 = (a, b, p) => [lerp(a[0], b[0], p), lerp(a[1], b[1], p), lerp(a[2], b[2], p)];
function render(t) {
  const i = shotAt(t), S = SHOTS[i], tEnd = i + 1 < SHOTS.length ? SHOTS[i + 1].t : DUR + .4, span = Math.max(.5, tEnd - S.t);
  const p = ss((t - S.t) / span) * .85 + .15 * (t - S.t) / span, lt = t - S.t;
  const tt = tau(t), landed = tt >= FALL - 1e-3, y = landed ? 2.75 : Math.max(2.75, H + 2 - fallen(tt)), v = landed ? 0 : speed(tt);
  BV.set(KX, y, KZ); ball.position.copy(BV); ball.rotation.set(.9 + tt * 1.3, tt * 2.1, .4); ball.scale.setScalar(S.mode === "pov" || S.mode === "behind" || landed ? .11 : (S.big || 1));
  if (landed) ball.position.set(KX, 2.13, KZ + 1.0);
  STK.visible = S.mode === "follow" && v > 4; if (STK.visible) { const L = 1 + 7 * Math.pow(v / VT, 1.5);
    for (let k = 0; k < 90; k++) { const q = SK[k], yy = ((q[1] + tt * v * q[3] * 1.4) % 40) - 20; _m.compose(_v.set(BV.x + q[0], BV.y + yy, BV.z + q[2]), _q.identity(), _s.set(1, L * q[3], 1)); STK.setMatrixAt(k, _m); } STK.instanceMatrix.needsUpdate = true; }
  TRAIL.visible = tt > 0 && !landed && S.mode !== "pov"; if (TRAIL.visible) { const top = H + 2, len = top - y - 1.2; TRAIL.scale.set(S.mode === "abs" ? 6 : 1, len, S.mode === "abs" ? 6 : 1); TRAIL.position.set(KX, y + 1.2 + len / 2, KZ); }
  // camera
  GL.visible = false; keeper.visible = S.mode !== "pov";
  if (S.mode === "follow") { const o = L3(S.o0, S.o1, p), lo = S.lo || [0, 0, 0]; pv.set(BV.x + o[0], BV.y + o[1], BV.z + o[2]); lv.set(BV.x + lo[0], BV.y + lo[1], BV.z + lo[2]); }
  else if (S.mode === "pov") { pv.set(KX, 1.75, KZ + .9); lv.set(BV.x + (S.lx || 0), Math.max(BV.y, 20), BV.z); }
  else if (S.mode === "behind") { const o = L3(S.o0 || [3, 1.2, 6], S.o1 || [2.2, 1.4, 4.5], p); pv.set(KX + o[0], o[1], KZ + o[2]); lv.set(BV.x, Math.max(2.5, Math.min(BV.y, S.ly || 8)), BV.z); }
  else { const a = L3(S.p0, S.p1, p), b = L3(S.l0, S.l1, p); pv.set(a[0], a[1], a[2]); lv.set(b[0], b[1], b[2]); }
  if (S.shake) { const k = Math.max(0, 1 - lt / .6) * S.shake; pv.x += Math.sin(t * 91) * k; pv.y += Math.cos(t * 77) * k; }
  cam.position.copy(pv); DOME.position.copy(pv); cam.lookAt(lv); if (S.mode === "pov") cam.rotateZ(Math.sin(t * .7) * .02);
  cam.fov = S.fov || 40; cam.updateProjectionMatrix(); cam.updateMatrixWorld(true);
  // arrows: gravity constant, air grows with speed squared
  const showA = !!S.arrows && !landed; const base = new T3.Vector3(KX, y, KZ);
  setArrow(ADN, base.clone().add(new T3.Vector3(0, -1.3, 0)), -1, showA ? 5 : 0); setArrow(AUP, base.clone().add(new T3.Vector3(0, 1.3, 0)), 1, showA ? 5 * Math.pow(v / VT, 2) : 0);
  // HUD
  if (HUD.box) { HUD.box.style.opacity = S.hud ? 1 : 0; HUD.s.textContent = Math.round(v * 3.6); HUD.h.textContent = Math.round(Math.max(0, y - 2.75)) + " m"; HUD.t.textContent = tt.toFixed(1) + " s"; }
  if (HUD.air) { const show = showA ? 1 : 0; HUD.air.style.opacity = show; HUD.grv.style.opacity = show; }
  if (HUD.ring) { if (S.ring && !landed) { pr.copy(BV).project(cam); const vis = pr.z < 1; HUD.ring.style.opacity = vis ? 1 : 0;
      HUD.ring.style.transform = `translate(${(pr.x * .5 + .5) * 1080 - 60}px, ${(-pr.y * .5 + .5) * 1920 - 60}px)`; } else HUD.ring.style.opacity = 0; }
  r.render(sc, cam);
}
const o = {t: 0};
tl.fromTo(o, {t: 0}, {t: DUR + .4, duration: DUR + .4, ease: "none", onUpdate: () => render(o.t)}, 0);
render(0);
"""


def art_w3d_drop(cx, b, P):
    shots = b["shots"]
    st = _times(cx, b, shots)
    ev = b.get("ev", {})
    t0 = T(cx, ev, "drop", 3.0); tl_ = T(cx, ev, "land", cx.dur - 6)
    SH = [dict(t=t, mode=s.get("mode", "abs"), p0=s.get("p0", [0, 0, 0]), p1=s.get("p1", s.get("p0", [0, 0, 0])), l0=s.get("l0", [0, 0, 0]),
               l1=s.get("l1", s.get("l0", [0, 0, 0])), o0=s.get("o0", [12, 4, 10]), o1=s.get("o1", s.get("o0", [12, 4, 10])), lo=s.get("lo"),
               hud=s.get("hud", 0), arrows=s.get("arrows", 0), ring=s.get("ring", 0), shake=s.get("shake", 0), fov=s.get("fov"), big=s.get("big"), lx=s.get("lx"), ly=s.get("ly"))
          for t, s in zip(st, shots)]
    html, js = _overlays(cx, b, P, [dict(s, tag=None, rank=None, name=None) for s in shots], st)
    hud = (f'<div id="{P("hud")}" style="position:absolute;left:56px;top:560px;opacity:0;text-shadow:0 6px 0 rgba(0,0,0,.3),0 14px 40px rgba(0,0,0,.55)">'
           f'<div style="font:900 170px Montserrat;color:#fff;line-height:.9;letter-spacing:-.03em"><span id="{P("spd")}">0</span></div>'
           f'<div style="font:900 46px Montserrat;color:#ff7a3c;margin-top:6px">km/h</div>'
           f'<div style="display:flex;gap:34px;margin-top:22px;font:800 38px Montserrat;color:#e8eef5">'
           f'<div><div style="font:700 24px Montserrat;color:#b9c6d4;letter-spacing:.08em">HEIGHT</div><span id="{P("hgt")}">828 m</span></div>'
           f'<div><div style="font:700 24px Montserrat;color:#b9c6d4;letter-spacing:.08em">TIME</div><span id="{P("tim")}">0.0 s</span></div></div></div>'
           f'<div id="{P("ring")}" style="position:absolute;left:0;top:0;width:120px;height:120px;border-radius:50%;border:7px solid #ff7a3c;box-shadow:0 0 24px rgba(255,122,60,.6);opacity:0"></div>'
           f'<div id="{P("air")}" style="position:absolute;right:70px;top:640px;font:900 44px Montserrat;color:#fff;opacity:0;text-shadow:0 4px 14px rgba(0,0,0,.6)">↑ AIR</div>'
           f'<div id="{P("grv")}" style="position:absolute;right:70px;top:1130px;font:900 44px Montserrat;color:#ff6a4a;opacity:0;text-shadow:0 4px 14px rgba(0,0,0,.6)">↓ GRAVITY</div>')
    # comparison bars
    for k, br in enumerate(b.get("bars", [])):
        t0b = T(cx, br, "w", 0); t1b = T(cx, br, "until", cx.dur + 1); mx = max(r_[1] for r_ in br["rows"])
        rows = "".join(f'<div style="margin-top:18px"><div style="font:800 34px Montserrat;color:#fff;display:flex;justify-content:space-between"><span>{lab}</span><span>{val:g} {br.get("unit", "km/h")}</span></div>'
                       f'<div style="height:30px;border-radius:15px;background:rgba(255,255,255,.14);margin-top:8px;overflow:hidden"><div class="{P(f"bar{k}")}" data-w="{val / mx * 100:.1f}" style="height:100%;width:0%;border-radius:15px;background:{c_}"></div></div></div>'
                       for lab, val, c_ in br["rows"])
        hud += (f'<div id="{P(f"bx{k}")}" style="position:absolute;left:60px;right:60px;top:{br.get("top", 560)}px;padding:24px 30px 30px;border-radius:24px;background:rgba(8,12,24,.74);'
                f'border:2px solid rgba(255,122,60,.5);box-shadow:0 18px 50px rgba(0,0,0,.5);opacity:0">{rows}</div>')
        js += (f'tl.set("#{P(f"bx{k}")}", {{opacity: 0}}, 0);tl.fromTo("#{P(f"bx{k}")}", {{opacity: 0, y: 30}}, {{opacity: 1, y: 0, duration: .3, ease: "power3.out"}}, {t0b:.2f});'
               f'document.querySelectorAll(".{P(f"bar{k}")}").forEach((el, j) => tl.fromTo(el, {{width: "0%"}}, {{width: el.dataset.w + "%", duration: .8, ease: "power2.out"}}, {t0b + .2 + .35:.2f} + j * .35));'
               f'tl.to("#{P(f"bx{k}")}", {{opacity: 0, duration: .2}}, {t1b - .2:.2f});')
    html = html.replace('<div id="' + P("fl") + '"', hud + '<div id="' + P("fl") + '"', 1)
    drop = (DROP_JS.replace("__SHOTS__", json.dumps(SH)).replace("__DUR__", f"{cx.dur:.3f}").replace("__CV__", P("cv"))
            .replace("__T0__", f"{t0:.3f}").replace("__TL__", f"{tl_:.3f}").replace('"__P__', '"' + P("")).replace("__P__", P("")))
    js += "(function () {\nif (!window.THREE) return;\n" + JS_KIT + drop + "\n})();\n"
    cues = [(0.0, "boom")] + [(t, "whoosh") for t in st[1:]] + [(tl_, "thud")]
    return html, js, cues
