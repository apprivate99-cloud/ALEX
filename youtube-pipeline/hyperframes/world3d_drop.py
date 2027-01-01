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
const SKY = tex(8, 512, (c, W, Hh) => { const g = c.createLinearGradient(0, 0, 0, Hh); g.addColorStop(0, "#2f6fb8"); g.addColorStop(.55, "#8fbde6"); g.addColorStop(1, "#d9e6ee"); c.fillStyle = g; c.fillRect(0, 0, W, Hh); });
sc.background = SKY; sc.fog = new T3.Fog(0xc9dbe8, 900, 5200);
const cam = new T3.PerspectiveCamera(40, 1080 / 1920, .2, 9000); sc.add(cam);
sc.add(new T3.HemisphereLight(0xe8f2ff, 0xc9b48a, 1.35));
const sun = new T3.DirectionalLight(0xfff0d8, 2.6); sun.position.set(600, 900, 400); sc.add(sun);
// ---------- ground: plaza, lake, city, desert
const SAND = mat(0xd8c49a, {roughness: 1}); const des = new T3.Mesh(new T3.PlaneGeometry(14000, 14000), SAND); des.rotation.x = -Math.PI / 2; des.position.y = -.2; sc.add(des);
const CITYG = new T3.Mesh(new T3.CircleGeometry(1900, 64), mat(0xb9b6ae, {roughness: 1})); CITYG.rotation.x = -Math.PI / 2; CITYG.position.y = -.1; sc.add(CITYG);
const PLAZA = tex(512, 512, (c, W, Hh) => { c.fillStyle = "#e9e5dc"; c.fillRect(0, 0, W, Hh); c.strokeStyle = "rgba(120,110,95,.35)"; c.lineWidth = 2;
  for (let k = 0; k <= W; k += 32) { c.beginPath(); c.moveTo(k, 0); c.lineTo(k, Hh); c.stroke(); c.beginPath(); c.moveTo(0, k); c.lineTo(W, k); c.stroke(); } });
PLAZA.wrapS = PLAZA.wrapT = T3.RepeatWrapping; PLAZA.repeat.set(12, 12);
const plaza = new T3.Mesh(new T3.CircleGeometry(230, 64), new T3.MeshStandardMaterial({map: PLAZA, roughness: .9})); plaza.rotation.x = -Math.PI / 2; plaza.position.y = .02; sc.add(plaza);
const lake = new T3.Mesh(new T3.CircleGeometry(170, 48), new T3.MeshStandardMaterial({color: 0x2f7fb0, roughness: .15, metalness: .2})); lake.scale.set(1.6, 1, 1); lake.rotation.x = -Math.PI / 2; lake.position.set(-40, .06, 330); sc.add(lake);
const PALM = []; for (let k = 0; k < 40; k++) { const a = k / 40 * 6.283, x = Math.cos(a) * 200, z = Math.sin(a) * 200;
  put("tr", CYL, mat(0xffffff), x, 0, z, .8, 9, .8, 0, 0x7a5a3a, "_"); put("tl", CONE, mat(0xffffff), x, 8, z, 7, 4, 7, a, 0x3f7a3a, "_"); }
// city blocks, taller towards the tower
const GLASS = [0x9fb4c8, 0x8aa2b8, 0xc8cfd6, 0xb0bcc8, 0x7f96ad, 0xd8d2c4];
for (let k = 0; k < 520; k++) { const a = rnd() * 6.283, rr = 260 + Math.pow(rnd(), .7) * 1500, x = Math.cos(a) * rr, z = Math.sin(a) * rr;
  if (Math.hypot(x + 40, z - 330) < 300) continue; const near = 1 - Math.min(1, (rr - 260) / 1300);
  const h = 15 + rnd() * 60 + (rnd() < .18 ? rnd() * 260 * near + 60 : 0); put("cb", BOX, mat(0xffffff), x, 0, z, 20 + rnd() * 30, h, 20 + rnd() * 30, rnd() * 3, GLASS[k % 6], "_"); }
bake({_: sc});
// ---------- the tower: a Y plan of three wings that step back in a spiral, then the spire
const FAC = tex(256, 512, (c, W, Hh) => { c.fillStyle = "#a9bccd"; c.fillRect(0, 0, W, Hh);
  for (let y = 0; y < Hh; y += 16) { const g = c.createLinearGradient(0, y, 0, y + 16); g.addColorStop(0, "#c9d7e2"); g.addColorStop(1, "#7f97ad"); c.fillStyle = g; c.fillRect(0, y, W, 13); c.fillStyle = "#e9eef2"; c.fillRect(0, y + 13, W, 3); }
  for (let x = 0; x < W; x += 16) { c.fillStyle = "rgba(235,240,245,.75)"; c.fillRect(x, 0, 2, Hh); } });
FAC.wrapS = FAC.wrapT = T3.RepeatWrapping;
const FM = new T3.MeshStandardMaterial({map: FAC, roughness: .28, metalness: .35, color: 0xf4f8fc});
const TOWER = new T3.Group(); sc.add(TOWER);
const TIER = 39, NT = 15;
for (let k = 0; k < NT; k++) { const y0 = k * TIER;
  const core = new T3.Mesh(new T3.CylinderGeometry(16 - k * .55, 17 - k * .55, TIER, 24, 1), FM); core.position.y = y0 + TIER / 2; core.material.map.repeat.set(4, 2.4); TOWER.add(core);
  for (let j = 0; j < 3; j++) { const L = 52 * (1 - (k + j / 3) / (NT + .5)); if (L < 6) continue; const a = j * 2.0944 + .52, w = 17 - k * .35;
    const wing = new T3.Mesh(new T3.CylinderGeometry(w / 2, w / 2, TIER, 18), FM); const slab = new T3.Mesh(new T3.BoxGeometry(w, TIER, L), FM);
    slab.position.set(Math.cos(a) * L / 2, y0 + TIER / 2, Math.sin(a) * L / 2); slab.rotation.y = -a + Math.PI / 2; TOWER.add(slab);
    wing.position.set(Math.cos(a) * L, y0 + TIER / 2, Math.sin(a) * L); TOWER.add(wing); } }
const spire = new T3.Mesh(new T3.CylinderGeometry(.5, 7, H - NT * TIER, 16), FM); spire.position.y = NT * TIER + (H - NT * TIER) / 2; TOWER.add(spire);
const tip = new T3.Mesh(new T3.SphereGeometry(1.2, 10, 8), new T3.MeshStandardMaterial({color: 0xff3b30, emissive: 0xff2a1a, emissiveIntensity: 2})); tip.position.y = H + .4; TOWER.add(tip);
// ---------- the ball, its trail, the keeper
const BT = tex(512, 256, (c, W, Hh) => { c.fillStyle = "#f7f7f4"; c.fillRect(0, 0, W, Hh); c.fillStyle = "#1c1f26";
  for (let row = 0; row < 5; row++) for (let col2 = 0; col2 < 8; col2++) { const x = (col2 + (row % 2) * .5) * 64 + 16, y = row * 56 + 18, rr = row === 0 || row === 4 ? 14 : 20;
    c.beginPath(); for (let q = 0; q < 5; q++) { const a = q / 5 * 6.283 - 1.57; c.lineTo(x + Math.cos(a) * rr, y + Math.sin(a) * rr); } c.fill(); }
  c.strokeStyle = "rgba(0,0,0,.25)"; c.lineWidth = 2; for (let x = 0; x < W; x += 32) { c.beginPath(); c.moveTo(x, 0); c.lineTo(x + 16, Hh); c.stroke(); } });
const ball = new T3.Mesh(new T3.SphereGeometry(1, 32, 20), new T3.MeshStandardMaterial({map: BT, roughness: .45})); sc.add(ball);
const TRAIL = new T3.Mesh(new T3.CylinderGeometry(.18, .18, 1, 8), new T3.MeshBasicMaterial({color: 0xff6a2a, transparent: true, opacity: .9})); sc.add(TRAIL);
const KX = DX, KZ = 0;
const keeper = new T3.Group(); keeper.position.set(KX, 0, KZ + .9); sc.add(keeper);
const KIT = 0x1f9d55, SKIN = 0xc98e62;
{ const part = (g, w, h, d, x, y, z, c) => { const m = new T3.Mesh(new T3.BoxGeometry(w, h, d), mat(c)); m.position.set(x, y, z); keeper.add(m); return m; };
  part(null, .28, .9, .3, -.2, .45, 0, 0x1f9d55); part(null, .28, .9, .3, .2, .45, 0, 0x1f9d55);
  part(null, .62, .35, .36, 0, 1.05, 0, 0x16181d); part(null, .7, .72, .42, 0, 1.55, 0, KIT);
  const hd = new T3.Mesh(new T3.SphereGeometry(.2, 16, 12), mat(SKIN)); hd.position.set(0, 2.1, 0); keeper.add(hd);
  const hr = new T3.Mesh(new T3.SphereGeometry(.21, 16, 10, 0, 6.283, 0, 1.3), mat(0x2a1d14)); hr.position.set(0, 2.14, -.02); keeper.add(hr);
  for (const sx of [-1, 1]) { const arm = new T3.Mesh(new T3.BoxGeometry(.18, .75, .2), mat(KIT)); arm.position.set(sx * .45, 2.15, 0); arm.rotation.z = sx * -.25; keeper.add(arm);
    const gl = new T3.Mesh(new T3.BoxGeometry(.26, .3, .16), mat(0xf4f4f4)); gl.position.set(sx * .55, 2.6, 0); keeper.add(gl);
    const gb = new T3.Mesh(new T3.BoxGeometry(.27, .08, .17), mat(0xff5a1f)); gb.position.set(sx * .55, 2.48, 0); keeper.add(gb); } }
// POV gloves fixed to the camera
const GL = new T3.Group(); cam.add(GL); GL.visible = false; GL.scale.setScalar(.5);
for (const sx of [-1, 1]) { const g2 = new T3.Group(); g2.position.set(sx * .2, -.62, -1.5); g2.rotation.set(-.25, sx * -.3, sx * .25); GL.add(g2);
  const GLM = new T3.MeshBasicMaterial({color: 0xeef0f2}); const palm = new T3.Mesh(new T3.BoxGeometry(.2, .24, .07), GLM); g2.add(palm);
  for (let f = 0; f < 4; f++) { const fi = new T3.Mesh(new T3.BoxGeometry(.045, .12, .06), GLM); fi.position.set(-.07 + f * .047, .17, 0); g2.add(fi); }
  const th = new T3.Mesh(new T3.BoxGeometry(.05, .1, .06), GLM); th.position.set(sx * -.13, .02, 0); th.rotation.z = sx * .7; g2.add(th);
  const band = new T3.Mesh(new T3.BoxGeometry(.21, .07, .075), new T3.MeshBasicMaterial({color: 0xff5a1f})); band.position.y = -.13; g2.add(band); }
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
  if (landed) ball.position.set(KX, 2.6, KZ + .95);
  TRAIL.visible = tt > 0 && !landed && S.mode !== "pov"; if (TRAIL.visible) { const top = H + 2, len = top - y - 1.2; TRAIL.scale.set(S.mode === "abs" ? 6 : 1, len, S.mode === "abs" ? 6 : 1); TRAIL.position.set(KX, y + 1.2 + len / 2, KZ); }
  // camera
  GL.visible = false; keeper.visible = S.mode !== "pov";
  if (S.mode === "follow") { const o = L3(S.o0, S.o1, p), lo = S.lo || [0, 0, 0]; pv.set(BV.x + o[0], BV.y + o[1], BV.z + o[2]); lv.set(BV.x + lo[0], BV.y + lo[1], BV.z + lo[2]); }
  else if (S.mode === "pov") { pv.set(KX, 1.75, KZ + .9); lv.set(BV.x + (S.lx || 0), Math.max(BV.y, 20), BV.z); }
  else if (S.mode === "behind") { const o = L3(S.o0 || [3, 1.2, 6], S.o1 || [2.2, 1.4, 4.5], p); pv.set(KX + o[0], o[1], KZ + o[2]); lv.set(BV.x, Math.max(2.5, Math.min(BV.y, S.ly || 8)), BV.z); }
  else { const a = L3(S.p0, S.p1, p), b = L3(S.l0, S.l1, p); pv.set(a[0], a[1], a[2]); lv.set(b[0], b[1], b[2]); }
  if (S.shake) { const k = Math.max(0, 1 - lt / .6) * S.shake; pv.x += Math.sin(t * 91) * k; pv.y += Math.cos(t * 77) * k; }
  cam.position.copy(pv); cam.lookAt(lv); if (S.mode === "pov") cam.rotateZ(Math.sin(t * .7) * .02);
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
