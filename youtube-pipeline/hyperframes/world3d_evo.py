"""3D "evolution" kit: ONE football ground seen through time (1863 -> today), the same spot changing era by era.

A story is ONE beat with art="w3d_evo":
  shots = [dict(w, era, year, place, p0, p1, l0, l1, night)]   the era index switches the world; "year" counts up in a
          serif year badge top-left (like a history reel), "place" sits under it
  chips = same as the tour kit ("{n}" counters, stamps)
Eras: 0 1863 field + two posts, 1 1878 floodlit (timber gantries, night), 2 1882 crossbar, 3 1888 wooden grandstand,
      4 1891 nets + markings, 5 terraces + pylons, 6 all-seater stands with roofs, 7 same (Premier League),
      8 + big screen (VAR), 9 modern bowl built on screen, lit.
"""
import json
from paycheck2 import T
from world3d import JS_KIT, _times
from world3d_tour import _overlays, TOUR_JS

_S0 = TOUR_JS.index("// ---------- one stadium")
_S1 = TOUR_JS.index("const ST = SITES.map")
STADIUM_JS = TOUR_JS[_S0:_S1]

EVO_JS = r"""
const SHOTS = __SHOTS__, DUR = __DUR__;
const canvas = document.getElementById("__CV__");
const r = new T3.WebGLRenderer({canvas, antialias: true, preserveDrawingBuffer: true});
r.setPixelRatio(1); r.setSize(1080, 1920, false);
r.shadowMap.enabled = true; r.shadowMap.type = T3.PCFSoftShadowMap;
r.toneMapping = T3.ACESFilmicToneMapping; r.toneMappingExposure = 1.0; r.outputColorSpace = T3.SRGBColorSpace;
const sc = new T3.Scene();
const DAY = col(0x9cc4e8), OLD = col(0xb9c3c8), DUSK = col(0x0b1330);
sc.background = DAY.clone(); sc.fog = new T3.Fog(DAY.clone(), 260, 760);
const cam = new T3.PerspectiveCamera(38, 1080 / 1920, .5, 2000);
const hemi = new T3.HemisphereLight(0xd8e8ff, 0x4a5a3a, 1.1); sc.add(hemi);
const sun = new T3.DirectionalLight(0xffe2b8, 2.4); sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048);
const SC = sun.shadow.camera; SC.left = -160; SC.right = 160; SC.top = 160; SC.bottom = -160; SC.near = 1; SC.far = 600; sun.shadow.bias = -.0004; sun.shadow.radius = 4;
sun.position.set(120, 220, 90); sc.add(sun); sc.add(sun.target);
const ground = new T3.Mesh(new T3.PlaneGeometry(3000, 3000), mat(0x6f9a55, {roughness: 1})); ground.rotation.x = -Math.PI / 2; ground.receiveShadow = true; sc.add(ground);
const LAMPS = [];
const G = {}; ["old", "new", "e0", "e1", "wood", "terr", "seat", "screen", "_"].forEach(k => { G[k] = new T3.Group(); sc.add(G[k]); });
const PAR = Object.assign({}, G); PAR._ = sc;
""" + STADIUM_JS + r"""
// ---------- the pitch: a plain muddy field first, a marked pitch from 1891
const OLDP = tex(256, 384, (c, W, H) => { c.fillStyle = "#5f8a45"; c.fillRect(0, 0, W, H);
  for (let i = 0; i < 90; i++) { c.fillStyle = `rgba(110,80,50,${.15 + rnd() * .35})`; c.beginPath(); c.ellipse(rnd() * W, rnd() * H, 6 + rnd() * 26, 4 + rnd() * 16, rnd() * 3, 0, 7); c.fill(); } });
const oldPitch = new T3.Mesh(new T3.PlaneGeometry(58, 88), new T3.MeshStandardMaterial({map: OLDP, roughness: 1})); oldPitch.rotation.x = -Math.PI / 2; oldPitch.position.y = .05; oldPitch.receiveShadow = true; sc.add(oldPitch);
const newPitch = pitch(sc, 0, 0, 54, 84); const newGoals = sc.children.slice(-2); newGoals.forEach(q => q.visible = false);
// our own goals: posts (1863), crossbar (1882), nets (1891)
const NETT = tex(256, 256, (c, W, H) => { c.clearRect(0, 0, W, H); c.strokeStyle = "rgba(255,255,255,.95)"; c.lineWidth = 3;
  for (let k = 0; k <= W; k += 16) { c.beginPath(); c.moveTo(k, 0); c.lineTo(k, H); c.stroke(); c.beginPath(); c.moveTo(0, k); c.lineTo(W, k); c.stroke(); } });
NETT.wrapS = NETT.wrapT = T3.RepeatWrapping; NETT.repeat.set(3, 1.2);
const NETM = new T3.MeshStandardMaterial({map: NETT, transparent: true, alphaTest: .3, side: T3.DoubleSide, roughness: .9});
const posts = [], bars = [], nets = [];
for (const s of [-1, 1]) { const z = s * 40.8;
  for (const px of [-3.7, 3.7]) { const p = new T3.Mesh(new T3.BoxGeometry(.26, 2.6, .26), mat(0xf2efe6)); p.position.set(px, 1.3, z); p.castShadow = true; sc.add(p); posts.push(p); }
  const bar = new T3.Mesh(new T3.BoxGeometry(7.66, .26, .26), mat(0xf2efe6)); bar.position.set(0, 2.44, z); bar.castShadow = true; sc.add(bar); bars.push(bar);
  const net = new T3.Mesh(new T3.BoxGeometry(7.4, 2.4, 2), NETM);
  net.position.set(0, 1.2, z + s * 1.0); sc.add(net); nets.push(net); }
// players + ball
const PL = crowdMesh(sc, 22, [0xffffff]); const ball = new T3.Mesh(new T3.IcosahedronGeometry(.4, 1), mat(0xf4f4f4)); ball.castShadow = true; sc.add(ball);
const KITS = [[0xf2f2f2, 0x1b2a4a], [0xf2f2f2, 0x1b2a4a], [0xb21f2c, 0xf2f2f2], [0xb21f2c, 0x1f3f8f], [0xb21f2c, 0x1f3f8f], [0xc8102e, 0x1f3f8f], [0xc8102e, 0x6cabdd], [0xc8102e, 0x6cabdd], [0xc8102e, 0x6cabdd], [0xc8102e, 0x6cabdd]];
const HOME = []; for (let i = 0; i < 22; i++) { const side = i < 11 ? -1 : 1, k = i % 11; HOME.push([(k % 4 - 1.5) * 11 + (rnd() - .5) * 4, side * (6 + Math.floor(k / 4) * 11 + (rnd() * 4))]); }
let kitEra = -1;
function kits(e, K2) { const key = K2 ? K2.join() : e; if (key === kitEra) return; kitEra = key; const K = K2 || KITS[e]; for (let i = 0; i < 22; i++) PL.body.setColorAt(i, col(K[i < 11 ? 0 : 1])); PL.body.instanceColor.needsUpdate = true; }
// 1863-1891: spectators standing round a rope
const RING = crowdMesh(sc, 420, [0x2b2f38, 0x4a3b2e, 0x1b2430, 0x6b5a44, 0x3a3f4a]);
const RP = []; for (let i = 0; i < RING.n; i++) { const u = rnd(), row = Math.floor(rnd() * 3); let x, z;
  if (i % 2) { x = (i % 4 === 1 ? -1 : 1) * (31 + row * 1.3); z = (u - .5) * 88; } else { z = (i % 4 === 0 ? -1 : 1) * (46.5 + row * 1.3); x = (u - .5) * 60; } RP.push([x, z]); }
const rope = []; for (const [w, d, x, z] of [[.08, 90, -30, 0], [.08, 90, 30, 0], [62, .08, 0, -45.5], [62, .08, 0, 45.5]]) { const m = new T3.Mesh(BOX, mat(0xd9cdb0)); m.scale.set(w || .08, .08, d || .08); m.position.set(x, .9, z); sc.add(m); rope.push(m); }
// 1878: timber gantries with lamps (Bramall Lane used four lamps on wooden towers)
const gant = []; for (const [x, z] of [[-36, -30], [36, -30], [-36, 30], [36, 30]]) { const g2 = new T3.Group(); g2.position.set(x, 0, z);
  const leg = new T3.Mesh(BOX, mat(0x6b4a2e)); leg.scale.set(1.2, 12, 1.2); g2.add(leg);
  for (const yy of [4, 8]) { const x1 = new T3.Mesh(BOX, mat(0x5a3d26)); x1.scale.set(3, .4, .4); x1.position.y = yy; g2.add(x1); }
  const lamp = new T3.Mesh(BOX, new T3.MeshStandardMaterial({color: 0xfff1c8, emissive: 0xffe7a8, emissiveIntensity: 3})); lamp.scale.set(2.2, 1.6, 2.2); lamp.position.y = 12; g2.add(lamp);
  const glow = new T3.Sprite(new T3.SpriteMaterial({map: GLOW, color: 0xffe7b0, transparent: true, opacity: .6, depthWrite: false, blending: T3.AdditiveBlending})); glow.scale.set(12, 12, 1); glow.position.y = 12.8; g2.add(glow);
  const pl = new T3.PointLight(0xffe2a8, 0, 120, 1.4); pl.position.y = 12; g2.add(pl); g2.userData.pl = pl; G.e1.add(g2); gant.push(g2); }
// 1888: a wooden grandstand on one side, open banks elsewhere
const WOODT = seatTex("#6b4a2e", "#7d5a3a", 64, 14, .55);
const wood = [stand(G.wood, -31, 0, 60, 9, 6, Math.PI / 2, WOODT, 0x4a3b2e)];
// terraces: concrete steps on every side, packed with standing fans, pylons in the corners
const TERT = seatTex("#8d8f94", "#7a7d83", 96, 22, .9);
const terr = [stand(G.terr, 0, -45, 64, 16, 11, 0, TERT, 0x6c7686), stand(G.terr, 0, 45, 64, 16, 11, Math.PI, TERT, 0x6c7686, false),
              stand(G.terr, -31, 0, 84, 12, 9, Math.PI / 2, TERT, 0x6c7686), stand(G.terr, 31, 0, 84, 12, 9, -Math.PI / 2, TERT, 0x6c7686, false)];
const pyl = [floodlight(G.terr, -48, -62, 42), floodlight(G.terr, 48, -62, 42), floodlight(G.terr, -48, 62, 42), floodlight(G.terr, 48, 62, 42)];
// all-seater stands with roofs
const SEATT = seatTex("#c8102e", "#a00d24", 96, 22, .25);
const seatS = [stand(G.seat, 0, -45, 64, 18, 14, 0, SEATT, 0xdfe3e8), stand(G.seat, 0, 45, 64, 16, 12, Math.PI, SEATT, 0xdfe3e8),
               stand(G.seat, -31, 0, 84, 14, 12, Math.PI / 2, SEATT, 0xdfe3e8), stand(G.seat, 31, 0, 84, 14, 12, -Math.PI / 2, SEATT, 0xdfe3e8)];
// the big screen (VAR)
const VART = tex(512, 256, (c, W, H) => { c.fillStyle = "#0b0f1a"; c.fillRect(0, 0, W, H); c.strokeStyle = "#35e08a"; c.lineWidth = 10; c.strokeRect(10, 10, W - 20, H - 20);
  c.fillStyle = "#ffffff"; c.textAlign = "center"; c.textBaseline = "middle"; c.font = "900 96px Montserrat, Arial"; c.fillText("VAR", W / 2, 96); c.font = "800 54px Montserrat, Arial"; c.fillStyle = "#35e08a"; c.fillText("CHECKING GOAL", W / 2, 180); });
const scr = board(G.screen, 0, 22, 50, 22, 11, VART, Math.PI); scr.material.emissiveIntensity = .9;
const scrPost = new T3.Mesh(BOX, mat(0x2a2d36)); scrPost.scale.set(1, 17, 1); scrPost.position.set(0, 0, 50.3); G.screen.add(scrPost);
// the modern bowl (built on screen at the end)
const BOWL = stadium({se: 5, a: 60, b: 74, h: 26, crescent: [6, 4], seat: ["#c8102e", "#a00d24"], facade: "glass", city: 0, roofCol: 0xf2f4f6}, 0);
// the town around it: Victorian terraces, later a modern city
for (let k = 0; k < 4; k++) { terrace(0, -92 - k * 18, 30, 0, "old"); terrace(0, 92 + k * 18, 30, 0, "old"); terrace(-84 - k * 16, 0, 24, Math.PI / 2, "old"); terrace(84 + k * 16, 0, 24, Math.PI / 2, "old"); }
for (let i = 0; i < 160; i++) { const a = rnd() * 6.28, rr = 1.45 + rnd() * 1.8, x = Math.cos(a) * 90 * rr, z = Math.sin(a) * 104 * rr;
  put("nb", BOX, WM, x, 0, z, 12 + rnd() * 12, 10 + rnd() * 40, 12 + rnd() * 12, Math.round(rnd() * 3) * .3, [0xd8d0c2, 0xc9bfae, 0x9aa0a8, 0xe4ded2, 0x7f8c99, 0xb7b0a6][i % 6], "new"); }
// banknote bricks, stacked as a pyramid round the centre spot
const NOTE = tex(128, 64, (c, W, H) => { c.fillStyle = "#4f8a5b"; c.fillRect(0, 0, W, H); c.strokeStyle = "#cfe6c8"; c.lineWidth = 4; c.strokeRect(5, 5, W - 10, H - 10);
  c.fillStyle = "#e6f2df"; c.font = "900 34px Montserrat, Arial"; c.textAlign = "center"; c.textBaseline = "middle"; c.fillText("£", W / 2, H / 2 + 1); });
const CASH = new T3.InstancedMesh(new T3.BoxGeometry(1.2, .4, .6), new T3.MeshStandardMaterial({map: NOTE, roughness: .8}), 1500); CASH.castShadow = true; CASH.receiveShadow = true; sc.add(CASH);
CASH.n = 1500; const CP = [], D3 = new T3.Object3D();
{ const P2 = []; for (let L = 0; L < 24; L++) for (let x = -7; x <= 7; x++) for (let z = -9; z <= 9; z++) {
    const rx = Math.abs(x) + L * .3, rz = Math.abs(z) * .8 + L * .3; if (rx > 7.2 || rz > 7.6) continue; P2.push([x * 1.25, .2 + L * .41, z * .64, (L % 2) * .0 + (rnd() - .5) * .06, Math.max(rx, rz) + L * .12 + rnd() * .3]); }
  P2.sort((p, q) => p[4] - q[4]); for (let k = 0; k < CASH.n && k < P2.length; k++) CP.push(P2[k]); CASH.n = CP.length; }
const HASCASH = SHOTS.some(s => s.cash != null);
function cashAt(t) { let v = 0; for (const s of SHOTS) { if (s.cash == null || t < s.t) continue; v = Math.max(v, lerp(v, s.cash, ss((t - s.t) / 1.1))); } return v; }

// ---------- indoor sets, far from the ground: Morley's study (Barnes) and the Freemasons' Tavern (London)
const X0 = -4000, TZ = 400, INL = [], CBOX = new T3.BoxGeometry(1, 1, 1);
function room(x, z, w, d, h, wallT, floorCol) {
  const bx = new T3.Mesh(new T3.BoxGeometry(w, h, d), new T3.MeshStandardMaterial({map: wallT, side: T3.BackSide, roughness: .9})); bx.position.set(x, h / 2, z); sc.add(bx);
  const fl = new T3.Mesh(new T3.PlaneGeometry(w - .1, d - .1), new T3.MeshStandardMaterial({map: PLANK, roughness: .8})); fl.rotation.x = -Math.PI / 2; fl.position.set(x, .02, z); fl.receiveShadow = true; sc.add(fl); }
const PLANK = tex(256, 256, (c, W, H) => { for (let k = 0; k < 8; k++) { c.fillStyle = ["#5a3b22", "#63422a", "#553720", "#6b4a2e"][k % 4]; c.fillRect(0, k * 32, W, 31); c.fillStyle = "rgba(0,0,0,.35)"; c.fillRect(0, k * 32 + 31, W, 1); } });
PLANK.wrapS = PLANK.wrapT = T3.RepeatWrapping; PLANK.repeat.set(4, 4);
const PAPERG = tex(256, 256, (c, W, H) => { c.fillStyle = "#24392e"; c.fillRect(0, 0, W, H); for (let k = 0; k < W; k += 32) { c.fillStyle = "rgba(210,190,120,.16)"; c.fillRect(k, 0, 6, H); } });
PAPERG.wrapS = PAPERG.wrapT = T3.RepeatWrapping; PAPERG.repeat.set(6, 3);
const PANEL = tex(256, 256, (c, W, H) => { c.fillStyle = "#5b2320"; c.fillRect(0, 0, W, H * .45); c.fillStyle = "#4a3020"; c.fillRect(0, H * .45, W, H * .55);
  for (let k = 0; k < W; k += 64) { c.strokeStyle = "rgba(0,0,0,.35)"; c.lineWidth = 4; c.strokeRect(k + 8, H * .5, 48, H * .44); } c.fillStyle = "#c9a45c"; c.fillRect(0, H * .45 - 4, W, 6); });
PANEL.wrapS = T3.RepeatWrapping; PANEL.repeat.set(8, 1);
room(X0, 2, 12, 18, 7, PAPERG); room(X0, TZ, 34, 14, 8, PANEL);
function candle(x, y, z, big) { const c1 = new T3.Mesh(new T3.CylinderGeometry(.07, .08, .5, 10), mat(0xf3ead8)); c1.position.set(x, y + .25, z); sc.add(c1);
  const fl = new T3.Sprite(new T3.SpriteMaterial({map: GLOW, color: 0xffc46a, transparent: true, opacity: .95, depthWrite: false, blending: T3.AdditiveBlending})); fl.scale.set(big ? 1.2 : .7, big ? 1.5 : .9, 1); fl.position.set(x, y + .62, z); sc.add(fl);
  const pl = new T3.PointLight(0xffb561, 0, 16, 1.3); pl.position.set(x, y + .9, z); sc.add(pl); INL.push([pl, big ? 14 : 6]); }
// the study: desk, bookcase, window, Morley writing
const desk = new T3.Mesh(CBOX, mat(0x4a2c18, {roughness: .6})); desk.scale.set(4, .16, 2.2); desk.position.set(X0, 1.5, 0); desk.castShadow = desk.receiveShadow = true; sc.add(desk);
for (const [dx, dz] of [[-1.85, -.95], [1.85, -.95], [-1.85, .95], [1.85, .95]]) { const lg = new T3.Mesh(CBOX, mat(0x3a2212)); lg.scale.set(.16, 1.5, .16); lg.position.set(X0 + dx, .75, dz); sc.add(lg); }
const SPINES = tex(256, 256, (c, W, H) => { c.fillStyle = "#2a1a10"; c.fillRect(0, 0, W, H); for (let r0 = 0; r0 < 4; r0++) { let x = 4; while (x < W - 8) { const w = 8 + rnd() * 10;
  c.fillStyle = ["#6b1f1f", "#1f3a5b", "#2e4a2a", "#6b5a2a", "#3b2a4a"][Math.floor(rnd() * 5)]; c.fillRect(x, r0 * 64 + 8, w, 52); c.fillStyle = "#c9a45c"; c.fillRect(x + 2, r0 * 64 + 20, w - 4, 2); x += w + 1; } } });
const shelf = new T3.Mesh(CBOX, [mat(0x3a2212), mat(0x3a2212), mat(0x3a2212), mat(0x3a2212), new T3.MeshStandardMaterial({map: SPINES}), mat(0x3a2212)]); shelf.scale.set(4.4, 5, .6); shelf.position.set(X0 - 3, 2.5, -6.6); sc.add(shelf);
const win = new T3.Mesh(new T3.PlaneGeometry(2.4, 3), new T3.MeshStandardMaterial({color: 0x1b2a55, emissive: 0x24386e, emissiveIntensity: .8})); win.position.set(X0 + 3, 3.6, -6.95); sc.add(win);
for (const [w2, h2, dx, dy] of [[2.6, .12, 0, 1.5], [2.6, .12, 0, -1.5], [.12, 3.1, -1.25, 0], [.12, 3.1, 1.25, 0], [2.6, .08, 0, 0], [.08, 3.1, 0, 0]]) { const f = new T3.Mesh(CBOX, mat(0xe8e0cc)); f.scale.set(w2, h2, .1); f.position.set(X0 + 3 + dx, 3.6 + dy, -6.9); sc.add(f); }
const SKIN = 0xe2b48c, COAT = 0x1c1f2a, HAIR = 0x4a2e1c;
const morley = new T3.Group(); morley.position.set(X0, 0, -1.55); sc.add(morley);
{ const chair = new T3.Mesh(CBOX, mat(0x5a2a1a)); chair.scale.set(1.3, 2.6, .25); chair.position.set(0, 1.3, -.55); morley.add(chair);
  const torso = new T3.Mesh(new T3.CylinderGeometry(.5, .62, 1.5, 12), mat(COAT)); torso.position.set(0, 1.85, 0); torso.castShadow = true; morley.add(torso);
  const shirt = new T3.Mesh(CBOX, mat(0xf2efe6)); shirt.scale.set(.26, .28, .08); shirt.position.set(0, 2.25, .5); morley.add(shirt);
  const tie = new T3.Mesh(CBOX, mat(0x111111)); tie.scale.set(.34, .1, .12); tie.position.set(0, 2.38, .53); morley.add(tie);
  const head = new T3.Mesh(new T3.SphereGeometry(.38, 20, 16), mat(SKIN)); head.position.set(0, 2.95, .05); head.scale.set(1, 1.12, 1); morley.add(head);
  const hair = new T3.Mesh(new T3.SphereGeometry(.4, 20, 12, 0, Math.PI * 2, 0, 1.2), mat(HAIR)); hair.position.set(0, 3.05, -.02); morley.add(hair);
  for (const sx of [-1, 1]) { const ch = new T3.Mesh(CBOX, mat(HAIR)); ch.scale.set(.16, .5, .32); ch.position.set(sx * .34, 2.78, .1); morley.add(ch);
    const ey = new T3.Mesh(new T3.SphereGeometry(.045, 8, 6), mat(0x1a1a1a)); ey.position.set(sx * .13, 3.0, .39); morley.add(ey);
    const br = new T3.Mesh(CBOX, mat(HAIR)); br.scale.set(.15, .04, .05); br.position.set(sx * .13, 3.1, .39); morley.add(br); }
  const mo = new T3.Mesh(CBOX, mat(HAIR)); mo.scale.set(.3, .07, .08); mo.position.set(0, 2.82, .4); morley.add(mo);
  const arm = new T3.Group(); arm.position.set(.45, 2.35, .1); morley.add(arm); morley.userData.arm = arm;
  const a1 = new T3.Mesh(CBOX, mat(COAT)); a1.scale.set(.24, .24, 1.2); a1.position.set(0, -.35, .55); a1.rotation.x = .5; arm.add(a1);
  const hand = new T3.Mesh(new T3.SphereGeometry(.12, 10, 8), mat(SKIN)); hand.position.set(-.05, -.7, 1.12); arm.add(hand);
  const quill = new T3.Mesh(new T3.ConeGeometry(.05, .8, 6), mat(0xf4f1ea)); quill.position.set(-.05, -.35, 1.2); quill.rotation.x = -.5; arm.add(quill); }
const hat = new T3.Group(); hat.position.set(X0 + 1.7, 1.6, .55); sc.add(hat);
{ const br2 = new T3.Mesh(new T3.CylinderGeometry(.42, .42, .04, 20), mat(0x111111)); hat.add(br2); const cr = new T3.Mesh(new T3.CylinderGeometry(.27, .27, .7, 20), mat(0x151515)); cr.position.y = .36; hat.add(cr); }
candle(X0 + 1.4, 1.58, -.5, 1); const ink = new T3.Mesh(new T3.CylinderGeometry(.12, .14, .22, 10), mat(0x101418)); ink.position.set(X0 + .9, 1.69, .3); sc.add(ink);
// the laws, written on as he speaks
const LC = document.createElement("canvas"); LC.width = 768; LC.height = 1024; const LX = LC.getContext("2d"); const LAWT = new T3.CanvasTexture(LC); LAWT.colorSpace = T3.SRGBColorSpace;
const LAWS = [["900 56px Georgia, serif", "LAWS OF THE GAME"], ["italic 34px Georgia, serif", "The Football Association, 1863"], ["", ""],
  ["italic 36px Georgia, serif", "The maximum length of the ground"], ["italic 36px Georgia, serif", "shall be 200 yards, the maximum"], ["italic 36px Georgia, serif", "breadth shall be 100 yards."], ["", ""],
  ["italic 36px Georgia, serif", "The goals shall be defined by two"], ["italic 36px Georgia, serif", "upright posts, 8 yards apart,"], ["italic 36px Georgia, serif", "without any tape or bar across them."]];
const LTOT = LAWS.reduce((a, l) => a + l[1].length, 0);
let lawN = -1;
function drawLaws(n) { n = Math.round(n); if (n === lawN) return; lawN = n; const c = LX;
  c.fillStyle = "#efe3c4"; c.fillRect(0, 0, 768, 1024); const g = c.createRadialGradient(384, 512, 200, 384, 512, 700); g.addColorStop(0, "rgba(0,0,0,0)"); g.addColorStop(1, "rgba(120,80,30,.35)"); c.fillStyle = g; c.fillRect(0, 0, 768, 1024);
  c.strokeStyle = "rgba(90,60,30,.5)"; c.lineWidth = 3; c.strokeRect(30, 30, 708, 964); c.fillStyle = "#2a1a0e"; c.textAlign = "center"; c.textBaseline = "alphabetic";
  let left = n, y = 130; for (const [f, s] of LAWS) { if (!s) { y += 40; continue; } c.font = f; const k = Math.min(left, s.length); if (k > 0) c.fillText(s.slice(0, k), 384, y); left -= k; y += f.startsWith("900") ? 70 : 60; }
  LAWT.needsUpdate = true; }
drawLaws(0);
const law = new T3.Mesh(new T3.PlaneGeometry(1.1, 1.47), new T3.MeshStandardMaterial({map: LAWT, roughness: .95})); law.rotation.x = -Math.PI / 2; law.position.set(X0 - .1, 1.605, .15); law.receiveShadow = true; sc.add(law);
// the newspaper that started it
const NEWS = tex(512, 700, (c, W, H) => { c.fillStyle = "#ece6d6"; c.fillRect(0, 0, W, H); c.fillStyle = "#151515"; c.textAlign = "center"; c.font = "900 44px Georgia, serif"; c.fillText("BELL'S LIFE", W / 2, 62);
  c.font = "600 22px Georgia, serif"; c.fillText("IN LONDON  ·  1863", W / 2, 94); c.fillRect(24, 108, W - 48, 3); c.font = "900 38px Georgia, serif"; c.fillText("FOOTBALL", W / 2, 162);
  c.fillStyle = "rgba(20,20,20,.55)"; for (let col2 = 0; col2 < 3; col2++) for (let ln = 0; ln < 26; ln++) c.fillRect(30 + col2 * 156, 196 + ln * 18, 130 - (ln % 7 === 6 ? 60 : rnd() * 14), 7); });
const news = new T3.Mesh(new T3.PlaneGeometry(1.5, 2.05), new T3.MeshStandardMaterial({map: NEWS, roughness: .95, side: T3.DoubleSide})); news.rotation.x = -Math.PI / 2; sc.add(news);
// the tavern: a long table, gentlemen in top hats, candles
const tbl = new T3.Mesh(CBOX, mat(0x4a2c18, {roughness: .6})); tbl.scale.set(22, .16, 3); tbl.position.set(X0, 1.4, TZ); tbl.castShadow = tbl.receiveShadow = true; sc.add(tbl);
const cloth = new T3.Mesh(CBOX, mat(0xefe9dc)); cloth.scale.set(22.2, .04, 3.2); cloth.position.set(X0, 1.5, TZ); sc.add(cloth);
const MEN = crowdMesh(sc, 18, [0x1c1f2a, 0x2a2420, 0x232a36, 0x3a2e28]); const HATS = new T3.InstancedMesh(new T3.CylinderGeometry(.26, .26, .62, 14), mat(0x121212), 18); sc.add(HATS);
for (let k = 0; k < 18; k++) { const side = k % 2 ? 1 : -1, x = X0 - 9.5 + Math.floor(k / 2) * 2.35 + (side > 0 ? .5 : 0), z = TZ + side * 2.2;
  MEN.set(k, x, .35, z, 1.15); _m.compose(_v.set(x, .35 + 2.45, z), _q.identity(), _s.set(1, 1, 1)); HATS.setMatrixAt(k, _m); } MEN.done(); HATS.instanceMatrix.needsUpdate = true;
const HEAD = crowdMesh(sc, 1, [0x1c1f2a]); HEAD.set(0, X0 + 12, .35, TZ, 1.2); HEAD.done();
for (let k = 0; k < 7; k++) candle(X0 - 9 + k * 3, 1.52, TZ, 0);
const SIGN = tex(1024, 256, (c, W, H) => { c.fillStyle = "#1a120b"; c.fillRect(0, 0, W, H); c.strokeStyle = "#c9a45c"; c.lineWidth = 10; c.strokeRect(14, 14, W - 28, H - 28);
  c.fillStyle = "#e8c77a"; c.font = "900 96px Georgia, serif"; c.textAlign = "center"; c.textBaseline = "middle"; c.fillText("FREEMASONS' TAVERN", W / 2, H / 2 + 4); });
const sgn = new T3.Mesh(new T3.PlaneGeometry(10, 2.5), new T3.MeshStandardMaterial({map: SIGN, emissive: 0x2a1a0a, roughness: .7})); sgn.position.set(X0, 5.6, TZ - 6.9); sc.add(sgn);
for (let k = 0; k < 4; k++) { const fr = new T3.Mesh(CBOX, mat(0xc9a45c)); fr.scale.set(2.2, 1.6, .1); fr.position.set(X0 - 12 + k * 8 + (k > 1 ? 0 : 0), 4.6, TZ + 6.9); sc.add(fr);
  const pic = new T3.Mesh(new T3.PlaneGeometry(1.9, 1.3), mat([0x3a4a3a, 0x4a3a2a, 0x2a3a4a, 0x4a2a2a][k])); pic.position.set(fr.position.x, 4.6, TZ + 6.84); pic.rotation.y = Math.PI; sc.add(pic); }
// confetti for the Premier League launch
const CONF = new T3.InstancedMesh(new T3.PlaneGeometry(.5, .3), new T3.MeshStandardMaterial({side: T3.DoubleSide, roughness: .6}), 500); sc.add(CONF); CONF.visible = false;
const CF = []; for (let k = 0; k < 500; k++) { CF.push([(rnd() - .5) * 60, 26 + rnd() * 24, (rnd() - .5) * 90, rnd() * 6, 2 + rnd() * 2]); CONF.setColorAt(k, col([0x3d195b, 0x00ff85, 0xffffff, 0xe90052, 0x04f5ff][k % 5])); }
// the VAR screen's verdict
const VART2 = tex(512, 256, (c, W, H) => { c.fillStyle = "#0b0f1a"; c.fillRect(0, 0, W, H); c.strokeStyle = "#35e08a"; c.lineWidth = 10; c.strokeRect(10, 10, W - 20, H - 20);
  c.fillStyle = "#35e08a"; c.textAlign = "center"; c.textBaseline = "middle"; c.font = "900 120px Montserrat, Arial"; c.fillText("GOAL ✓", W / 2, H / 2 + 6); });
// the 1863 tape measure down the touchline
const TAPE = new T3.Mesh(BOX, mat(0xf4f1ea)); TAPE.scale.set(.35, .06, 1); sc.add(TAPE); TAPE.visible = false;
bake(PAR);
// ---------- render
const pv = new T3.Vector3(), lv = new T3.Vector3();
const ES = {}; SHOTS.forEach(s => { if (!(s.era in ES)) ES[s.era] = s.t; });
function shotAt(t) { let i = 0; while (i + 1 < SHOTS.length && t >= SHOTS[i + 1].t) i++; return i; }
function rise(o, f, h) { o.position.y = -h * (1 - f); o.visible = f > 0; }
function render(t) {
  const i = shotAt(t), S = SHOTS[i], tEnd = i + 1 < SHOTS.length ? SHOTS[i + 1].t : DUR + .4, span = Math.max(.5, tEnd - S.t), e = S.era;
  const p = ss((t - S.t) / span) * .9 + .1 * (t - S.t) / span, lt = t - S.t;
  pv.set(lerp(S.p0[0], S.p1[0], p), lerp(S.p0[1], S.p1[1], p), lerp(S.p0[2], S.p1[2], p));
  lv.set(lerp(S.l0[0], S.l1[0], p), lerp(S.l0[1], S.l1[1], p), lerp(S.l0[2], S.l1[2], p));
    const et = t - ES[e];   // time since this era first appeared: builds never restart on a cut
  oldPitch.visible = e < 4; newPitch.visible = e >= 4 && e < 9;
  posts.forEach(q => q.visible = e < 9); bars.forEach(q => { q.visible = e >= 2 && e < 9; q.position.y = e === 2 ? lerp(14, 2.44, ss(et / .9)) : 2.44; });
  nets.forEach(q => { q.visible = e >= 4 && e < 9; q.scale.set(1, e === 4 ? Math.max(.02, ss(et / .8)) : 1, 1); });
  const ringOn = e < 5; RING.body.visible = RING.head.visible = ringOn; rope.forEach(q => q.visible = ringOn);
  if (ringOn) { for (let k = 0; k < RING.n; k++) { const [x, z] = RP[k]; if (e >= 3 && x < -29 && Math.abs(z) < 40) { RING.set(k, 0, -50, 0, .001); continue; }
      RING.set(k, x, Math.abs(Math.sin(t * 3 + k)) * .12 - (Math.hypot(x - pv.x, z - pv.z) < 13 ? 60 : 0), z, 1.2); } RING.done(); }
  G.e1.visible = e === 1; gant.forEach(g2 => g2.userData.pl.intensity = e === 1 ? 260 : 0); 
  G.wood.visible = e === 3 || e === 4; if (G.wood.visible) rise(G.wood, e === 3 ? ss(et / 1.4) : 1, 10);
  G.terr.visible = e === 5; if (e === 5) rise(G.terr, S.grow ? ss(et / 1.6) : 1, 20);
  G.seat.visible = e >= 6 && e < 9; if (e === 6) rise(G.seat, S.grow ? ss(et / 1.6) : 1, 24); else G.seat.position.y = 0;
  G.screen.visible = e === 8; if (e === 8) rise(G.screen, ss(et / 1.0), 30);
  const bp = e >= 9 ? clamp(et / 3.2) : 0; setBuild(BOWL, bp, 1, 1, 0); BOWL.g.visible = e >= 9;
  G.old.visible = e < 6; G.new.visible = e >= 6;
  // players + ball
  kits(Math.min(e, KITS.length - 1), S.kit); const show = e !== 9 || bp > .75;
  PL.body.visible = PL.head.visible = ball.visible = show;
  for (let k = 0; k < 22; k++) { const [hx, hz] = HOME[k], a = t * (1.1 + (k % 5) * .13) + k;
    let px = hx + Math.sin(a) * 5 + Math.sin(t * .4) * 6, pz = hz + Math.cos(a * .8) * 4;
    if (HASCASH) { const d = Math.hypot(px, pz); if (d < 16) { const f = 16 / Math.max(d, .1); px *= f; pz *= f; } }
    { const dx = px - pv.x, dz = pz - pv.z, d = Math.hypot(dx, dz); if (d < 16) { px = pv.x + dx / Math.max(d, .1) * 16; pz = pv.z + dz / Math.max(d, .1) * 16; } }
    PL.set(k, px, Math.abs(Math.sin(a * 3)) * .08, pz, 1.5); } PL.done();
  if (HASCASH) ball.position.set(Math.sin(t * .9) * 20 + 4, ball.position.y, Math.sign(Math.sin(t * .6) + .001) * (18 + Math.abs(Math.sin(t * .6)) * 14));
  ball.position.set(Math.sin(t * .9) * 14, .4 + Math.abs(Math.sin(t * 2.4)) * 1.4, Math.sin(t * .6) * 22);

  // ---- shot actions
  const A = S.act || "";
  // ball + kicker for the goal moments
  function kick(k0, k1, from, to, rest) { const kt = ss((lt - k0) / .6), run = clamp((lt - (k0 - .7)) / .7);
    PL.set(0, lerp(from[0] - 2.4, from[0] - .5, ss(run)), 0, lerp(from[2] - 3, from[2] - .6, ss(run)), 1.5);
    if (lt < k0) ball.position.set(from[0], .4, from[2]);
    else if (lt < k1) { const q = (lt - k0) / (k1 - k0); ball.position.set(lerp(from[0], to[0], q), lerp(.4, to[1], q) + Math.sin(q * Math.PI) * (to[3] || 0), lerp(from[2], to[2], q)); }
    else { const q = clamp((lt - k1) / .7); ball.position.set(lerp(to[0], rest[0], q), Math.max(.4, lerp(to[1], rest[1], q) + Math.sin(q * Math.PI) * 1.2), lerp(to[2], rest[2], q)); } }
  if (A === "hi") kick(.7, 1.6, [-1, 0, 26], [.6, 9, 41, 3], [1, .4, 52]);
  if (A === "bar") kick(1.3, 1.8, [1.2, 0, 27], [.4, 2.5, 40.5, 1], [2.8, .4, 31]);
  if (A === "pen") { kick(1.0, 1.3, [0, 0, 29.8], [2.4, 1.5, 41.3, .3], [2.6, .4, 41.6]); const dv = ss((lt - 1.0) / .4); PL.set(11, -2.2 * dv, .6 * Math.sin(dv * Math.PI), 40.4, 1.5); }
  if (A === "hi" || A === "bar" || A === "pen") for (let k = 1; k < 22; k++) { if (A === "pen" && k === 11) continue; const [hx, hz] = HOME[k], a2 = t * (1.1 + (k % 5) * .13) + k;
    let px = hx + Math.sin(a2) * 5 + Math.sin(t * .4) * 6, pz = hz + Math.cos(a2 * .8) * 4; if (pz > 12) { pz = Math.min(pz, 38); if (Math.abs(px) < 9) px = (px < 0 ? -1 : 1) * (9 + Math.abs(px) * .5); }
    { const dx = px - pv.x, dz = pz - pv.z, d = Math.hypot(dx, dz); if (d < 16) { px = pv.x + dx / Math.max(d, .1) * 16; pz = pv.z + dz / Math.max(d, .1) * 16; } }
    PL.set(k, px, Math.abs(Math.sin(a2 * 3)) * .08 - (Math.hypot(px - pv.x, pz - pv.z) < 17 ? 60 : 0), pz, 1.5); }
  if (A) PL.done();
  const bul = A === "pen" ? Math.sin(clamp((lt - 1.3) / .5) * Math.PI) : 0; nets[1].scale.z = 1 + bul * .6; nets[1].position.z = 41.8 + bul * .6;
  TAPE.visible = A === "long"; if (A === "long") { const q = ss(lt / 2.6); TAPE.scale.z = Math.max(.01, 88 * q); TAPE.position.set(30.3, .1, -44 + 44 * q); }
  // Bramall Lane's lamps come on one at a time
  if (e === 1) gant.forEach((g2, k) => { const on = ss((et - .4 - k * .45) / .3); g2.userData.pl.intensity = 260 * on; g2.children[3].material.emissiveIntensity = 3 * on; g2.children[4].material.opacity = .6 * on; });
  // the VAR verdict
  if (e === 8) scr.material.map = et > 2.2 ? VART2 : VART;
  // confetti when the Premier League starts
  CONF.visible = !!S.conf; if (S.conf) { const ct = et; for (let k = 0; k < 500; k++) { const q = CF[k]; D3.position.set(q[0] + Math.sin(ct + k) * 1.5, q[1] - ct * q[4], q[2]); D3.rotation.set(ct * 3 + q[3], ct * 2 + k, 0); D3.scale.set(1, 1, 1);
      if (D3.position.y < .1) D3.position.y = .1; D3.updateMatrix(); CONF.setMatrixAt(k, D3.matrix); } CONF.instanceMatrix.needsUpdate = true; }
  // indoors: the study and the tavern
  const IN = !!S.indoor; INL.forEach(([pl, v]) => pl.intensity = IN ? v : 0);
  drawLaws(A === "laws" ? ss(lt / Math.max(1, span - .4)) * LTOT : (SHOTS.slice(0, i).some(x => x.act === "laws") ? LTOT : 0));
  morley.userData.arm.rotation.set(Math.sin(t * 7) * .06, Math.sin(t * 3.1) * .12, 0);
  if (A === "paper") { const q = ss(lt / 1.3); news.position.set(X0 - 2.1 + .2 * q, lerp(5, 1.615, q), lerp(1.4, .3, q)); news.rotation.set(-Math.PI / 2 + (1 - q) * .9, 0, (1 - q) * 2.6); }
  else news.position.set(X0 - 1.9, SHOTS.slice(0, i).some(x => x.act === "paper") ? 1.615 : -50, .3);
  if (A === "paper" || news.position.y > 0) news.rotation.set(-Math.PI / 2, 0, A === "paper" ? news.rotation.z : 0);
  // light and sky per era
  const nt = S.night ? 1 : 0, aged = e < 5 ? 1 : 0;
  sc.background.copy(aged ? OLD : DAY).lerp(DUSK, nt); if (IN) sc.background.set(0x140e09); sc.fog.color.copy(sc.background); sc.fog.far = IN ? 3000 : 760;
  hemi.intensity = lerp(1.1, e === 1 ? .35 : .8, nt); sun.intensity = lerp(2.4, e === 1 ? .15 : .9, nt); r.toneMappingExposure = lerp(aged ? .95 : 1.0, 1.3, nt);
  LIGHTS.forEach(g2 => { g2.userData.head.material.emissiveIntensity = nt * 2.5; g2.userData.glow.material.opacity = nt * .95; });
  LAMPS.forEach(m => { if (m) m.material.emissiveIntensity = nt * 1.2; });
  if (IN) { hemi.intensity = .55; sun.intensity = 0; r.toneMappingExposure = 1.15; }
  // the cash pile in the centre circle: grows to each shot's "cash" (0-1) over a second, never shrinks back
  const cw = cashAt(t); let shown = Math.round(cw * CASH.n);
  for (let k = 0; k < CASH.n; k++) { const q = CP[k]; if (k < shown) { D3.position.set(q[0], q[1], q[2]); D3.rotation.set(0, q[3], 0); D3.scale.set(1, 1, 1); }
    else { D3.position.set(0, -40, 0); D3.scale.set(.001, .001, .001); } D3.updateMatrix(); CASH.setMatrixAt(k, D3.matrix); }
  CASH.instanceMatrix.needsUpdate = true; CASH.visible = shown > 0;
  cam.position.copy(pv); cam.lookAt(lv); r.render(sc, cam);
}
const o = {t: 0};
tl.fromTo(o, {t: 0}, {t: DUR + .4, duration: DUR + .4, ease: "none", onUpdate: () => render(o.t)}, 0);
render(0);
"""


def art_w3d_evo(cx, b, P):
    shots = b["shots"]
    st = _times(cx, b, shots)
    SH = [dict(t=t, era=s["era"], first=s.get("first", 0), p0=s["p0"], p1=s.get("p1", s["p0"]), l0=s.get("l0", [0, 4, 0]),
               l1=s.get("l1", s.get("l0", [0, 4, 0])), night=s.get("night", 0), grow=s.get("grow", 0), cash=s.get("cash"), act=s.get("act"), indoor=s.get("indoor", 0), kit=s.get("kit"), conf=s.get("conf", 0)) for t, s in zip(st, shots)]
    html, js = _overlays(cx, b, P, [dict(s, tag=None, rank=None, name=None) for s in shots], st)
    # serif year badge top-left that rolls from the previous year; place label under it
    yr = (f'<div id="{P("yr")}" style="position:absolute;left:50px;top:130px;font:700 104px Georgia,\'Times New Roman\',serif;color:#f2c14e;'
          f'text-shadow:0 4px 0 rgba(0,0,0,.35),0 12px 34px rgba(0,0,0,.6);letter-spacing:.01em">{shots[0].get("year", "")}</div>'
          )
    html = html.replace('<div id="' + P("fl") + '"', yr + '<div id="' + P("fl") + '"', 1)
    prev = None
    places = [i for i, x in enumerate(shots) if x.get("place")]
    for i in places:
        html = html.replace('<div id="' + P("fl") + '"', f'<div id="{P(f"pl{i}")}" style="position:absolute;left:54px;right:54px;top:250px;font:600 44px Georgia,serif;color:#fff;'
                            f'text-shadow:0 3px 0 rgba(0,0,0,.35),0 10px 28px rgba(0,0,0,.6);white-space:nowrap;opacity:0">{shots[i]["place"]}</div>' + '<div id="' + P("fl") + '"', 1)
        t0 = st[i]; t1 = st[i + 1] if i + 1 < len(st) else cx.dur + 1
        js += (f'tl.set("#{P(f"pl{i}")}", {{opacity: 0}}, 0);tl.fromTo("#{P(f"pl{i}")}", {{opacity: 0, x: -30}}, {{opacity: 1, x: 0, duration: .3, ease: "power3.out"}}, {t0 + .1:.2f});'
               f'tl.set("#{P(f"pl{i}")}", {{opacity: 0}}, {t1:.2f});')
    for i, (t, s) in enumerate(zip(st, shots)):
        y = s.get("year")
        if y is None:
            continue
        a = prev if prev is not None else y
        js += (f'(function(){{ const o = {{v: {a}}}, el = document.getElementById("{P("yr")}");'
               f'tl.fromTo(o, {{v: {a}}}, {{v: {y}, duration: {s.get("roll", .8)}, ease: "power2.out", immediateRender: false, onUpdate: () => {{ el.textContent = Math.round(o.v); }} }}, {t + .05:.2f});'
               f'tl.fromTo(el, {{scale: 1.18}}, {{scale: 1, duration: .3, ease: "back.out(2)", immediateRender: false}}, {t + .05:.2f}); }})();')
        prev = y
    for i, (t, s) in enumerate(zip(st, shots)):
        if not s.get("panel"):
            continue
        t1 = st[i + 1] if i + 1 < len(st) else cx.dur + 1
        items = "".join(f'<div class="{P(f"pi{i}")}" style="font:800 33px Montserrat,sans-serif;color:#fff;padding:7px 0;white-space:nowrap;opacity:0">{x}</div>' for x in s["panel"])
        html = html.replace('<div id="' + P("fl") + '"', f'<div id="{P(f"pn{i}")}" style="position:absolute;left:60px;right:60px;top:{s.get("panel_top", 360)}px;padding:22px 30px;border-radius:22px;'
                            f'background:rgba(8,12,24,.72);border:2px solid rgba(232,178,90,.55);box-shadow:0 18px 50px rgba(0,0,0,.5);display:grid;grid-template-columns:1fr 1fr;column-gap:20px;opacity:0">'
                            f'<div style="grid-column:1/3;font:900 38px Montserrat,sans-serif;color:#f2c14e;margin-bottom:8px">{s.get("panel_title", "")}</div>{items}</div>' + '<div id="' + P("fl") + '"', 1)
        js += (f'tl.set("#{P(f"pn{i}")}", {{opacity: 0}}, 0);tl.fromTo("#{P(f"pn{i}")}", {{opacity: 0, y: 30}}, {{opacity: 1, y: 0, duration: .35, ease: "power3.out"}}, {t + .15:.2f});'
               f'tl.fromTo(".{P(f"pi{i}")}", {{opacity: 0, x: -20}}, {{opacity: 1, x: 0, duration: .25, stagger: {s.get("stagger", .2)}, ease: "power2.out"}}, {t + .4:.2f});'
               f'tl.to("#{P(f"pn{i}")}", {{opacity: 0, duration: .2}}, {t1 - .2:.2f});')
    js += f'tl.set("#{P("yr")}", {{transformOrigin: "0% 50%"}}, 0);'
    evo = EVO_JS.replace("__SHOTS__", json.dumps(SH)).replace("__DUR__", f"{cx.dur:.3f}").replace("__CV__", P("cv"))
    js += "(function () {\nif (!window.THREE) return;\n" + JS_KIT + evo + "\n})();\n"
    cues = [(0.0, "boom")] + [(t, "whoosh") for t in st[1:]]
    return html, js, cues
