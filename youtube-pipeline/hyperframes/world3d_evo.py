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
function kits(e) { if (e === kitEra) return; kitEra = e; const K = KITS[e]; for (let i = 0; i < 22; i++) PL.body.setColorAt(i, col(K[i < 11 ? 0 : 1])); PL.body.instanceColor.needsUpdate = true; }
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
      RING.set(k, x, Math.abs(Math.sin(t * 3 + k)) * .12, z, 1.2); } RING.done(); }
  G.e1.visible = e === 1; gant.forEach(g2 => g2.userData.pl.intensity = e === 1 ? 260 : 0);
  G.wood.visible = e === 3 || e === 4; if (G.wood.visible) rise(G.wood, e === 3 ? ss(et / 1.4) : 1, 10);
  G.terr.visible = e === 5; if (e === 5) rise(G.terr, S.grow ? ss(et / 1.6) : 1, 20);
  G.seat.visible = e >= 6 && e < 9; if (e === 6) rise(G.seat, S.grow ? ss(et / 1.6) : 1, 24); else G.seat.position.y = 0;
  G.screen.visible = e === 8; if (e === 8) rise(G.screen, ss(et / 1.0), 30);
  const bp = e >= 9 ? clamp(et / 3.2) : 0; setBuild(BOWL, bp, 1, 1, 0); BOWL.g.visible = e >= 9;
  G.old.visible = e < 6; G.new.visible = e >= 6;
  // players + ball
  kits(Math.min(e, KITS.length - 1)); const show = e !== 9 || bp > .75;
  PL.body.visible = PL.head.visible = ball.visible = show;
  for (let k = 0; k < 22; k++) { const [hx, hz] = HOME[k], a = t * (1.1 + (k % 5) * .13) + k;
    let px = hx + Math.sin(a) * 5 + Math.sin(t * .4) * 6, pz = hz + Math.cos(a * .8) * 4;
    if (HASCASH) { const d = Math.hypot(px, pz); if (d < 16) { const f = 16 / Math.max(d, .1); px *= f; pz *= f; } }
    PL.set(k, px, Math.abs(Math.sin(a * 3)) * .08, pz, 1.5); } PL.done();
  if (HASCASH) ball.position.set(Math.sin(t * .9) * 20 + 4, ball.position.y, Math.sign(Math.sin(t * .6) + .001) * (18 + Math.abs(Math.sin(t * .6)) * 14));
  ball.position.set(Math.sin(t * .9) * 14, .4 + Math.abs(Math.sin(t * 2.4)) * 1.4, Math.sin(t * .6) * 22);
  // light and sky per era
  const nt = S.night ? 1 : 0, aged = e < 5 ? 1 : 0;
  sc.background.copy(aged ? OLD : DAY).lerp(DUSK, nt); sc.fog.color.copy(sc.background);
  hemi.intensity = lerp(1.1, e === 1 ? .35 : .8, nt); sun.intensity = lerp(2.4, e === 1 ? .15 : .9, nt); r.toneMappingExposure = lerp(aged ? .95 : 1.0, 1.3, nt);
  LIGHTS.forEach(g2 => { g2.userData.head.material.emissiveIntensity = nt * 2.5; g2.userData.glow.material.opacity = nt * .95; });
  LAMPS.forEach(m => { if (m) m.material.emissiveIntensity = nt * 1.2; });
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
               l1=s.get("l1", s.get("l0", [0, 4, 0])), night=s.get("night", 0), grow=s.get("grow", 0), cash=s.get("cash")) for t, s in zip(st, shots)]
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
    js += f'tl.set("#{P("yr")}", {{transformOrigin: "0% 50%"}}, 0);'
    evo = EVO_JS.replace("__SHOTS__", json.dumps(SH)).replace("__DUR__", f"{cx.dur:.3f}").replace("__CV__", P("cv"))
    js += "(function () {\nif (!window.THREE) return;\n" + JS_KIT + evo + "\n})();\n"
    cues = [(0.0, "boom")] + [(t, "whoosh") for t in st[1:]]
    return html, js, cues
