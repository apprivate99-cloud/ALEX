"""Low-poly 3D world kit (Three.js) for long-form football documentary shorts.

One continuous WebGL world rendered from the scene timeline (a GSAP proxy tween), so every frame is a pure
function of time. A story is ONE beat with art="w3d_brighton" (or another builder): a list of camera shots,
each starting on a spoken word, flying between two camera positions; world events (demolition, fans on the
pitch, a bus trip, a stadium rising, night falling) are also keyed to words. HTML overlays on top:
two-tone hook title, a year tag top-right, and small chips/counters, all kept above the caption band.
"""
import json
from paycheck2 import T
from paycheck import GOLD


def _times(cx, b, items, default_step=3.0):
    out = []
    for i, it in enumerate(items):
        w = it.get("w")
        if isinstance(w, (int, float)):
            out.append(float(w))
        elif w is None:
            out.append(0.0 if i == 0 else out[-1] + default_step)
        else:
            out.append(float(T(cx, {"w": w}, "w", (out[-1] + default_step) if out else 0.0)))
    return out


JS_KIT = r"""
const T3 = window.THREE;
const rnd = (() => { let s = 7; return () => (s = (s * 16807) % 2147483647) / 2147483647; })();
const clamp = (x) => x < 0 ? 0 : x > 1 ? 1 : x;
const ss = (x) => { x = clamp(x); return x * x * (3 - 2 * x); };
const ramp = (t, a, b) => ss((t - a) / (b - a));
const lerp = (a, b, p) => a + (b - a) * p;
const col = (h) => new T3.Color(h);
const mat = (c, o = {}) => new T3.MeshStandardMaterial(Object.assign({color: c, flatShading: true, roughness: .85, metalness: 0}, o));
function tex(w, h, draw) { const c = document.createElement("canvas"); c.width = w; c.height = h; draw(c.getContext("2d"), w, h);
  const t = new T3.CanvasTexture(c); t.colorSpace = T3.SRGBColorSpace; t.anisotropy = 4; return t; }
// --- instancing helper: collect (geometry key) -> list of {matrix, colour}, build one InstancedMesh each
const BAG = {};
const _m = new T3.Matrix4(), _q = new T3.Quaternion(), _e = new T3.Euler(), _v = new T3.Vector3(), _s = new T3.Vector3();
function put(key, geo, material, x, y, z, sx, sy, sz, ry, c, group) {
  const k = key + (group ? "@" + group : "");
  if (!BAG[k]) BAG[k] = {geo, material, items: [], group};
  BAG[k].items.push([x, y, z, sx, sy, sz, ry || 0, c]);
}
function bake(parents) {
  for (const k in BAG) {
    const b = BAG[k], n = b.items.length, im = new T3.InstancedMesh(b.geo, b.material, n);
    b.items.forEach((it, i) => { _e.set(0, it[6], 0); _q.setFromEuler(_e); _m.compose(_v.set(it[0], it[1], it[2]), _q, _s.set(it[3], it[4], it[5]));
      im.setMatrixAt(i, _m); im.setColorAt(i, col(it[7] || 0xffffff)); });
    im.castShadow = true; im.receiveShadow = true; im.instanceMatrix.needsUpdate = true;
    (parents[b.group] || parents._).add(im);
  }
}
const BOX = new T3.BoxGeometry(1, 1, 1); BOX.translate(0, .5, 0);
const ROOF = (() => { const s = new T3.Shape(); s.moveTo(-.5, 0); s.lineTo(.5, 0); s.lineTo(0, .5); s.closePath();
  const g = new T3.ExtrudeGeometry(s, {depth: 1, bevelEnabled: false}); g.translate(0, 0, -.5); return g; })();
const CYL = new T3.CylinderGeometry(.5, .5, 1, 8); CYL.translate(0, .5, 0);
const CONE = new T3.ConeGeometry(.5, 1, 7); CONE.translate(0, .5, 0);
const BALL = new T3.IcosahedronGeometry(.5, 0);
const WHITE = mat(0xffffff), WM = mat(0xffffff, {roughness: .6});
const BRICKS = [0x9c4a32, 0xa8553a, 0x8a3f2c, 0xb06a4a, 0x93503a, 0xc0b4a0];
const DOORS = [0x1f6f43, 0x23408e, 0xb21f2c, 0xf2c94c, 0x1e1e1e];
// terraced row along x (rot 0) or z (rot PI/2): n houses, each w wide
function terrace(x0, z0, n, rot, group, w = 4.4, d = 7, h = 6) {
  const cx = Math.cos(rot), sz = Math.sin(rot);
  for (let i = 0; i < n; i++) {
    const u = (i - (n - 1) / 2) * w, x = x0 + u * cx, z = z0 - u * sz, c = BRICKS[(i * 7 + n) % BRICKS.length];
    put("hb", BOX, WM, x, 0, z, w * .98, h, d, rot, c, group);
    put("hr", ROOF, WM, x, h, z, d * 1.05, 2.6 / .5 * .5, w, rot + Math.PI / 2, 0x4a4f5a, group);
    if (i % 2 === 0) put("hc", BOX, WM, x + (w / 2) * cx, h + .6, z - (w / 2) * sz, .9, 2.0, 1.4, rot, 0x7a3a2a, group);
    for (const side of [-1, 1]) {   // windows + door on both faces
      const fx = x + side * (d / 2 + .02) * sz, fz = z + side * (d / 2 + .02) * cx;
      put("hw", BOX, WM, fx - (w * .22) * cx, h * .55, fz + (w * .22) * sz, 1.2, 1.4, .12, rot, 0xdfe7ef, group);
      put("hw", BOX, WM, fx + (w * .22) * cx, h * .55, fz - (w * .22) * sz, 1.2, 1.4, .12, rot, 0xdfe7ef, group);
      put("hw", BOX, WM, fx - (w * .22) * cx, h * .12, fz + (w * .22) * sz, 1.2, 1.2, .12, rot, 0xdfe7ef, group);
      put("hd", BOX, WM, fx + (w * .22) * cx, 0, fz - (w * .22) * sz, 1.0, 2.1, .14, rot, DOORS[(i + (side > 0 ? 2 : 0)) % DOORS.length], group);
    }
  }
}
function tree(x, z, s, group) { put("tt", CYL, WM, x, 0, z, .5 * s, 2 * s, .5 * s, 0, 0x6b4a2e, group);
  put("tc", BALL, WM, x, 2.8 * s, z, 3 * s, 3.2 * s, 3 * s, rnd() * 3, [0x3f7d3a, 0x4d8f3f, 0x35703a][Math.floor(rnd() * 3)], group); }
function road(scene, x, z, w, l, rot) {
  const g = new T3.Mesh(new T3.PlaneGeometry(w, l), mat(0x3a3d44, {roughness: .95})); g.rotation.x = -Math.PI / 2; g.rotation.z = rot || 0;
  g.position.set(x, .03, z); g.receiveShadow = true; scene.add(g);
  const dash = new T3.Mesh(new T3.PlaneGeometry(.3, l), new T3.MeshBasicMaterial({map: tex(8, 256, (c, W, H) => { for (let y = 0; y < H; y += 32) { c.fillStyle = "#f4f4f4"; c.fillRect(0, y, W, 16); } }), transparent: true}));
  dash.material.map.wrapT = T3.RepeatWrapping; dash.material.map.repeat.set(1, l / 12);
  dash.rotation.x = -Math.PI / 2; dash.rotation.z = rot || 0; dash.position.set(x, .05, z); scene.add(dash);
}
function pitchTex(stripes = 12) {
  return tex(512, 768, (c, W, H) => {
    for (let i = 0; i < stripes; i++) { c.fillStyle = i % 2 ? "#3f8f3f" : "#4a9c46"; c.fillRect(0, i * H / stripes, W, H / stripes + 1); }
    c.strokeStyle = "rgba(255,255,255,.92)"; c.lineWidth = 5;
    c.strokeRect(24, 24, W - 48, H - 48); c.beginPath(); c.moveTo(24, H / 2); c.lineTo(W - 24, H / 2); c.stroke();
    c.beginPath(); c.arc(W / 2, H / 2, 62, 0, 7); c.stroke();
    c.strokeRect(W / 2 - 130, 24, 260, 110); c.strokeRect(W / 2 - 130, H - 134, 260, 110);
    c.strokeRect(W / 2 - 55, 24, 110, 40); c.strokeRect(W / 2 - 55, H - 64, 110, 40);
  });
}
function seatTex(a, b, cols = 64, rows = 18, people = .18) {
  const t = tex(512, 256, (c, W, H) => { c.fillStyle = a; c.fillRect(0, 0, W, H);
    for (let r = 0; r < rows; r++) for (let k = 0; k < cols; k++) {
      c.fillStyle = (rnd() < 1 - people) ? (rnd() < .5 ? a : b) : ["#e8c9a8", "#c58f6a", "#f4f4f4"][Math.floor(rnd() * 3)];
      c.fillRect(k * W / cols + 1, r * H / rows + 2, W / cols - 2, H / rows - 4); } });
  return t;
}
// a stand: sloped block of seats facing +z (before rotation), with a roof slab; returns the group
function stand(scene, x, z, w, depth, h, rot, seat, roofCol, roof = true) {
  const g = new T3.Group(); g.position.set(x, 0, z); g.rotation.y = rot;
  // profile: low edge at the front (local z = 0, facing +z), rising to h at the back (local z = -depth)
  const shape = new T3.Shape(); shape.moveTo(0, 0); shape.lineTo(depth, 0); shape.lineTo(depth, h * .12); shape.lineTo(0, h); shape.closePath();
  const geo = new T3.ExtrudeGeometry(shape, {depth: w, bevelEnabled: false}); geo.rotateY(-Math.PI / 2); geo.translate(w / 2, 0, -depth);
  const side = mat(0x2a2d36), top = new T3.MeshStandardMaterial({map: seat, roughness: .8});
  top.map.wrapS = top.map.wrapT = T3.RepeatWrapping; top.map.repeat.set(w / 40, 1);
  const m = new T3.Mesh(geo, [side, top]); m.castShadow = m.receiveShadow = true;
  // ExtrudeGeometry groups: 0 = caps (ends), 1 = sides (incl. the sloped seating face)
  g.add(m);
  if (roof) { const r = new T3.Mesh(new T3.BoxGeometry(w, .6, depth * .9), mat(roofCol)); r.position.set(0, h + 2.6, -depth * .5 + depth * .05);
    r.rotation.x = .06; r.castShadow = true; g.add(r);
    for (let k = -1; k <= 1; k++) { const p = new T3.Mesh(new T3.BoxGeometry(.5, h + 2.6, .5), mat(0x2a2d36)); p.position.set(k * w * .42, (h + 2.6) / 2, -depth + .6); g.add(p); } }
  scene.add(g); return g;
}
function floodlight(scene, x, z, h, group) {
  const g = new T3.Group(); g.position.set(x, 0, z);
  const pole = new T3.Mesh(new T3.CylinderGeometry(.35, .6, h, 6), mat(0x4a4f5a)); pole.position.y = h / 2; g.add(pole);
  const head = new T3.Mesh(new T3.BoxGeometry(4, 2.4, .6), new T3.MeshStandardMaterial({color: 0xffffff, emissive: 0xfff3d0, emissiveIntensity: 0}));
  head.position.y = h + 1; g.add(head); g.userData.head = head;
  const glow = new T3.Sprite(new T3.SpriteMaterial({map: GLOW, color: 0xfff1cc, transparent: true, opacity: 0, depthWrite: false, blending: T3.AdditiveBlending}));
  glow.scale.set(26, 26, 1); glow.position.y = h + 1; g.add(glow); g.userData.glow = glow;
  (group || scene).add(g); LIGHTS.push(g); return g;
}
const GLOW = tex(128, 128, (c, W, H) => { const gr = c.createRadialGradient(64, 64, 0, 64, 64, 64); gr.addColorStop(0, "rgba(255,255,255,1)");
  gr.addColorStop(.25, "rgba(255,240,200,.55)"); gr.addColorStop(1, "rgba(255,240,200,0)"); c.fillStyle = gr; c.fillRect(0, 0, W, H); });
const LIGHTS = [];
function pitch(scene, x, z, w, l, rot) {
  const p = new T3.Mesh(new T3.PlaneGeometry(w, l), new T3.MeshStandardMaterial({map: pitchTex(), roughness: .9}));
  p.rotation.x = -Math.PI / 2; p.rotation.z = rot || 0; p.position.set(x, .06, z); p.receiveShadow = true; scene.add(p);
  for (const s of [-1, 1]) { // goals
    const gg = new T3.Group(); gg.position.set(x, 0, z + s * (l / 2 - 1.2)); gg.rotation.y = rot || 0;
    for (const px of [-3.7, 3.7]) { const post = new T3.Mesh(new T3.BoxGeometry(.24, 2.44, .24), WHITE); post.position.set(px, 1.22, 0); gg.add(post); }
    const bar = new T3.Mesh(new T3.BoxGeometry(7.6, .24, .24), WHITE); bar.position.y = 2.44; gg.add(bar);
    const net = new T3.Mesh(new T3.PlaneGeometry(7.4, 2.4), new T3.MeshStandardMaterial({color: 0xffffff, transparent: true, opacity: .25, side: T3.DoubleSide}));
    net.position.set(0, 1.2, s * 1.6); gg.add(net); scene.add(gg);
  }
  return p;
}
function signTex(lines, bg, fg, w = 512, h = 256, font = 92) {
  return tex(w, h, (c, W, H) => { c.fillStyle = bg; c.fillRect(0, 0, W, H); c.fillStyle = fg; c.textAlign = "center"; c.textBaseline = "middle";
    lines.forEach((ln, i) => { let f = i === 0 ? font : font * .6; c.font = `900 ${f}px Montserrat, Arial`;
      const mw = c.measureText(ln).width; if (mw > W * .86) { f = f * W * .86 / mw; c.font = `900 ${f}px Montserrat, Arial`; }
      c.fillText(ln, W / 2, H / 2 + (i - (lines.length - 1) / 2) * font * .95); }); });
}
function board(scene, x, y, z, w, h, t, rot, group) {
  const m = new T3.Mesh(new T3.PlaneGeometry(w, h), new T3.MeshStandardMaterial({map: t, roughness: .7, side: T3.DoubleSide, emissive: 0xffffff, emissiveMap: t, emissiveIntensity: .25}));
  m.position.set(x, y, z); m.rotation.y = rot || 0; m.castShadow = true; (group || scene).add(m); return m;
}
// people: instanced capsule-ish bodies + heads, matrices updated every frame by the caller
function crowdMesh(scene, n, colours) {
  const body = new T3.InstancedMesh(new T3.CylinderGeometry(.32, .4, 1.3, 6), mat(0xffffff), n);
  const head = new T3.InstancedMesh(new T3.IcosahedronGeometry(.3, 1), mat(0xe2b48c), n);
  for (let i = 0; i < n; i++) body.setColorAt(i, col(colours[i % colours.length]));
  body.castShadow = head.castShadow = true; scene.add(body); scene.add(head);
  return {n, body, head, set(i, x, y, z, s = 1) { _m.compose(_v.set(x, y + .65 * s, z), _q.identity(), _s.set(s, s, s)); body.setMatrixAt(i, _m);
      _m.compose(_v.set(x, y + 1.6 * s, z), _q.identity(), _s.set(s, s, s)); head.setMatrixAt(i, _m); },
    done() { body.instanceMatrix.needsUpdate = head.instanceMatrix.needsUpdate = true; if (body.instanceColor) body.instanceColor.needsUpdate = true; }};
}
"""


def art_w3d_brighton(cx, b, P):
    """Brighton: the club that sold its own ground (Goldstone 1902-1997), nearly left the Football League (Hereford 1-1),
    played 70 miles away at Gillingham, then 12 years at Withdean's athletics track, then the £93m Amex (2011), and Europe.
    b["shots"]: [dict(w, tag, p0, p1, l0, l1)]; b["ev"]: {name: word|time}; b["chips"]: [dict(w, until, html)]."""
    shots = b["shots"]
    st = _times(cx, b, shots)
    ev = {k: float(v if isinstance(v, (int, float)) else T(cx, {"w": v}, "w", 0)) for k, v in b["ev"].items()}
    SH = [dict(t=t, p0=s["p0"], p1=s["p1"], l0=s["l0"], l1=s.get("l1", s["l0"]), night=s.get("night", 0), bus=s.get("bus", 0), loc=s.get("loc", [0, 0, 0]), fog=s.get("fog")) for t, s in zip(st, shots)]
    cv = P("cv")
    # ---------- HTML overlays
    tags = "".join(f'<div id="{P(f"tg{i}")}" style="position:absolute;right:44px;top:150px;padding:6px 18px;border-radius:12px;background:{GOLD};font:900 38px Montserrat;'
                   f'color:#1a1208;box-shadow:0 8px 24px rgba(0,0,0,.45);opacity:0">{s["tag"]}</div>' for i, s in enumerate(shots) if s.get("tag"))
    t1, t2 = b.get("title", ("THEY SOLD", "THEIR OWN STADIUM"))
    title = (f'<div id="{P("ttl")}" style="position:absolute;left:40px;right:40px;top:170px;text-align:center;font:900 76px Montserrat;line-height:1.05;letter-spacing:-.01em;'
             f'text-shadow:0 6px 0 rgba(0,0,0,.35),0 14px 40px rgba(0,0,0,.6)"><div style="color:#f6ecd6">{t1}</div><div style="color:#e2333f">{t2}</div></div>')
    chips = ""
    for i, c in enumerate(b.get("chips", [])):
        inner = c["html"].replace("{n}", f'<span id="{P(f"cn{i}")}">{c["count"][0] if c.get("count") else ""}</span>')
        sty = (f'background:#c8102e;border:5px solid #fff;transform:rotate(-4deg);' if c.get("stamp") else f'background:rgba(8,11,22,.82);border:4px solid {c.get("col", GOLD)};')
        chips += (f'<div id="{P(f"ch{i}")}" style="position:absolute;left:60px;right:60px;top:{c.get("top", 300)}px;text-align:center;opacity:0">'
                  f'<span style="display:inline-block;max-width:100%;box-sizing:border-box;padding:12px 30px;border-radius:22px;{sty}white-space:nowrap;'
                  f'font:900 {c.get("size", 60)}px Montserrat;color:#fff;box-shadow:0 16px 40px rgba(0,0,0,.5)">{inner}</span></div>')
    shade = (f'<div style="position:absolute;left:0;right:0;top:0;height:520px;background:linear-gradient(180deg,rgba(0,0,0,.45),rgba(0,0,0,0))"></div>'
             f'<div style="position:absolute;left:0;right:0;bottom:0;height:700px;background:linear-gradient(0deg,rgba(0,0,0,.5),rgba(0,0,0,0))"></div>'
             f'<div style="position:absolute;inset:0;background:radial-gradient(ellipse at 50% 50%,rgba(0,0,0,0) 55%,rgba(0,0,0,.45))"></div>')
    flash = (f'<div id="{P("fl")}" style="position:absolute;inset:0;background:#fff;opacity:0"></div>'
             f'<div id="{P("rf")}" style="position:absolute;inset:0;background:#c8102e;mix-blend-mode:multiply;opacity:0"></div>')
    html = (f'<canvas id="{cv}" width="1080" height="1920" style="position:absolute;inset:0;width:1080px;height:1920px"></canvas>'
            + shade + title + tags + chips + flash)
    # ---------- overlay timing
    js = ""
    tag_i = [i for i, s in enumerate(shots) if s.get("tag")]
    for i in tag_i:
        t0 = st[i]; t_end = next((st[j] for j in range(i + 1, len(shots)) if shots[j].get("tag")), cx.dur + 1)
        js += (f'tl.set("#{P(f"tg{i}")}", {{opacity: 0}}, 0);tl.fromTo("#{P(f"tg{i}")}", {{opacity: 0, scale: 1.5}}, {{opacity: 1, scale: 1, duration: .25, ease: "back.out(2)"}}, {t0 + .05:.2f});'
               f'tl.set("#{P(f"tg{i}")}", {{opacity: 0}}, {t_end:.2f});')
    tt_end = st[1] if len(st) > 1 else 3
    js += (f'tl.fromTo("#{P("ttl")}", {{scale: 1.25, opacity: 0}}, {{scale: 1, opacity: 1, duration: .3, ease: "back.out(2)"}}, 0);'
           f'tl.to("#{P("ttl")}", {{opacity: 0, y: -40, duration: .25}}, {tt_end - .2:.2f});')
    for i, c in enumerate(b.get("chips", [])):
        a = float(c["w"]) if isinstance(c["w"], (int, float)) else T(cx, {"w": c["w"]}, "w", 1)
        z = c.get("until")
        z = cx.dur + 1 if z is None else (float(z) if isinstance(z, (int, float)) else T(cx, {"w": z}, "w", a + 2))
        js += (f'tl.set("#{P(f"ch{i}")}", {{opacity: 0}}, 0);tl.fromTo("#{P(f"ch{i}")}", {{opacity: 0, scale: {2.4 if c.get("stamp") else 1.6}}}, {{opacity: 1, scale: 1, duration: .28, ease: "back.out(2)"}}, {a:.2f});'
               f'tl.to("#{P(f"ch{i}")}", {{opacity: 0, duration: .15}}, {z - .15:.2f});')
        if c.get("count"):
            c0, c1, dur = c["count"]
            js += (f'(function(){{ const o = {{v: {c0}}}, el = document.getElementById("{P(f"cn{i}")}"); tl.fromTo(o, {{v: {c0}}}, {{v: {c1}, duration: {dur}, ease: "power2.out", immediateRender: false, '
                   f'onUpdate: () => {{ el.textContent = Math.round(o.v); }} }}, {a + .1:.2f}); }})();')
    for w in b.get("red", []):
        t = T(cx, {"w": w}, "w", 1)
        js += (f'tl.fromTo("#{P("rf")}", {{opacity: .75}}, {{opacity: 0, duration: .6, ease: "power2.out", immediateRender: false}}, {t:.2f});'
               f'tl.fromTo("#{P("cv")}", {{x: -14}}, {{x: 0, duration: .4, ease: "elastic.out(1, .3)", immediateRender: false}}, {t:.2f});')
    for t in st[1:]:
        js += f'tl.fromTo("#{P("fl")}", {{opacity: .35}}, {{opacity: 0, duration: .25, ease: "power2.out", immediateRender: false}}, {t:.2f});'
    # ---------- 3D
    js += "(function () {\nif (!window.THREE) return;\n" + JS_KIT + f"""
const SHOTS = {json.dumps(SH)}, EV = {json.dumps(ev)}, DUR = {cx.dur:.3f};
const canvas = document.getElementById("{cv}");
const r = new T3.WebGLRenderer({{canvas, antialias: true, preserveDrawingBuffer: true}});
r.setPixelRatio(1); r.setSize(1080, 1920, false);
r.shadowMap.enabled = true; r.shadowMap.type = T3.PCFSoftShadowMap;
r.toneMapping = T3.ACESFilmicToneMapping; r.toneMappingExposure = 1.0; r.outputColorSpace = T3.SRGBColorSpace;
const sc = new T3.Scene();
const DAY = col(0x9cc4e8), DUSK = col(0x0b1330);
sc.background = DAY.clone(); sc.fog = new T3.Fog(DAY.clone(), 140, 520);
const cam = new T3.PerspectiveCamera(38, 1080 / 1920, .5, 1500);
const hemi = new T3.HemisphereLight(0xd8e8ff, 0x4a5a3a, 1.1); sc.add(hemi);
const sun = new T3.DirectionalLight(0xffe2b8, 2.4); sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048);
const SC = sun.shadow.camera; SC.left = -110; SC.right = 110; SC.top = 110; SC.bottom = -110; SC.near = 1; SC.far = 500; sun.shadow.bias = -.0004; sun.shadow.radius = 4;
sc.add(sun); sc.add(sun.target);
const ground = new T3.Mesh(new T3.PlaneGeometry(3000, 3000), mat(0x6f9a55, {{roughness: 1}})); ground.rotation.x = -Math.PI / 2; ground.receiveShadow = true; sc.add(ground);
// clouds
for (let k = 0; k < 14; k++) {{ const c = new T3.Mesh(new T3.IcosahedronGeometry(1, 0), mat(0xffffff, {{transparent: true, opacity: .92}}));
  c.scale.set(18 + rnd() * 26, 6 + rnd() * 5, 12 + rnd() * 14); c.position.set(-700 + rnd() * 1400, 170 + rnd() * 60, -900 + rnd() * 500); sc.add(c); }}
const G = {{}}; ["gold", "retail", "here", "gill", "with", "amex", "crane", "_"].forEach(k => {{ G[k] = new T3.Group(); sc.add(G[k]); }});
const PAR = Object.assign({{}}, G); PAR._ = sc;
// ===== GOLDSTONE (origin): old ground in tight terraced streets
const BL = 0x0057b8;
pitch(G.gold, 0, 0, 52, 80);
const gs = [stand(G.gold, 0, -41, 64, 12, 9, 0, seatTex("#0057b8", "#ffffff"), 0x8d97a6),
            stand(G.gold, 0, 41, 64, 10, 6, Math.PI, seatTex("#4a4f5a", "#6b717d"), 0x8d97a6, false),
            stand(G.gold, -27, 0, 76, 9, 7, Math.PI / 2, seatTex("#0057b8", "#ffffff"), 0x6c7686),
            stand(G.gold, 27, 0, 76, 9, 7, -Math.PI / 2, seatTex("#4a4f5a", "#6b717d"), 0x6c7686, false)];
const gl = [floodlight(G.gold, -40, -52, 30), floodlight(G.gold, 40, -52, 30), floodlight(G.gold, -40, 52, 30), floodlight(G.gold, 40, 52, 30)];
// bulldozer + dust for the demolition
const dozer = new T3.Group(); {{ const b1 = new T3.Mesh(BOX, mat(0xf2c94c)); b1.scale.set(5, 3, 7); dozer.add(b1);
  const cab = new T3.Mesh(BOX, mat(0xf2c94c)); cab.scale.set(3.4, 2.4, 3.2); cab.position.set(0, 3, -1); dozer.add(cab);
  const win = new T3.Mesh(BOX, mat(0x1b2430, {{roughness: .2}})); win.scale.set(3.5, 1.4, 3.3); win.position.set(0, 3.6, -1); dozer.add(win);
  const blade = new T3.Mesh(BOX, mat(0x5a5f69)); blade.scale.set(7, 2.6, .5); blade.position.set(0, 0, 4.6); dozer.add(blade);
  for (const s of [-1, 1]) {{ const tr = new T3.Mesh(BOX, mat(0x222222)); tr.scale.set(1.2, 1.4, 7.6); tr.position.set(s * 2.8, 0, 0); dozer.add(tr); }} }}
dozer.traverse(o => o.castShadow = true); dozer.rotation.y = Math.PI; G.gold.add(dozer);
const dust = []; for (let k = 0; k < 40; k++) {{ const d = new T3.Mesh(new T3.IcosahedronGeometry(1, 0), new T3.MeshStandardMaterial({{color: 0xc9b9a0, transparent: true, opacity: 0, flatShading: true}}));
  d.userData = {{x: -30 + rnd() * 60, z: (k % 2 ? -1 : 1) * (40 + rnd() * 10), s: 2 + rnd() * 3, v: .5 + rnd()}}; G.gold.add(d); dust.push(d); }}
const sold = board(G.gold, 0, 17, -50, 22, 9, signTex(["SOLD", "TO DEVELOPERS"], "#ffffff", "#d0202c"), 0);
for (let k = 0; k < 6; k++) {{ terrace(0, -70 - k * 18, 26, 0, "_"); terrace(0, 70 + k * 18, 26, 0, "_"); }}
for (let k = 0; k < 4; k++) {{ terrace(-62 - k * 16, 0, 22, Math.PI / 2, "_"); terrace(62 + k * 16, 0, 22, Math.PI / 2, "_"); }}
road(sc, 0, -61, 8, 260, Math.PI / 2); road(sc, 0, 61, 8, 260, Math.PI / 2); road(sc, -54, 0, 8, 126); road(sc, 54, 0, 8, 126);
// ===== RETAIL PARK (same site, appears later): sheds + car park
const rp = new T3.Group(); G.retail.add(rp);
const park = new T3.Mesh(new T3.PlaneGeometry(110, 80), new T3.MeshStandardMaterial({{map: tex(512, 384, (c, W, H) => {{ c.fillStyle = "#4b4e55"; c.fillRect(0, 0, W, H);
  c.strokeStyle = "#e9e9e9"; c.lineWidth = 3; for (let r0 = 0; r0 < 4; r0++) for (let k = 0; k < 30; k++) {{ c.beginPath(); c.moveTo(k * W / 30, 120 + r0 * 66); c.lineTo(k * W / 30, 150 + r0 * 66); c.stroke(); }} }}), roughness: .95}}));
park.rotation.x = -Math.PI / 2; park.position.set(0, .08, 14); park.receiveShadow = true; rp.add(park);
const SHOPS = [["HOMESTORE", "#e2333f"], ["SPORTS", "#1f4fbf"], ["FOOD", "#2a9d4b"]];
SHOPS.forEach(([n, c], i) => {{ const x = -23 + i * 23;
  const shed = new T3.Mesh(BOX, mat(0xe9e6df)); shed.scale.set(21, 11, 22); shed.position.set(x, 0, -34); shed.castShadow = shed.receiveShadow = true; rp.add(shed);
  const band = new T3.Mesh(BOX, mat(c)); band.scale.set(21.2, 2.2, 22.2); band.position.set(x, 9, -34); rp.add(band);
  board(rp, x, 6, -22.8, 16, 4, signTex([n], "#ffffff", c, 512, 128, 80), 0); }});
for (let k = 0; k < 40; k++) {{ const car = new T3.Mesh(BOX, mat([0xd0202c, 0xf4f4f4, 0x2b2f38, 0x1f4fbf, 0x9aa3b2][k % 5], {{roughness: .5}}));
  car.scale.set(2, 1.4, 4.2); car.position.set(-50 + (k % 20) * 5.2, .1, (k < 20 ? 0 : 26) + 2 * (k % 3 === 0)); car.castShadow = true; rp.add(car); }}
// ===== HEREFORD (x 420): small away ground, a ball and a goal
pitch(G.here, 420, 0, 50, 76);
stand(G.here, 420, -39, 60, 9, 7, 0, seatTex("#ffffff", "#111111"), 0x6c7686);
stand(G.here, 420, 39, 60, 9, 6, Math.PI, seatTex("#0057b8", "#ffffff"), 0x6c7686);
stand(G.here, 394, 0, 72, 8, 5, Math.PI / 2, seatTex("#ffffff", "#111111"), 0x6c7686, false);
stand(G.here, 446, 0, 72, 8, 5, -Math.PI / 2, seatTex("#ffffff", "#111111"), 0x6c7686, false);
const ball = new T3.Mesh(new T3.IcosahedronGeometry(.36, 1), mat(0xffffff)); ball.castShadow = true; G.here.add(ball);
const hnet = new T3.Mesh(new T3.PlaneGeometry(7.4, 2.4, 8, 4), new T3.MeshStandardMaterial({{color: 0xffffff, transparent: true, opacity: .45, side: T3.DoubleSide, wireframe: true}}));
hnet.position.set(420, 1.2, -38.6); G.here.add(hnet);
const conf = []; for (let k = 0; k < 90; k++) {{ const c = new T3.Mesh(new T3.PlaneGeometry(.5, .3), new T3.MeshBasicMaterial({{color: [0x0057b8, 0xffffff, 0xf2c94c][k % 3], side: T3.DoubleSide}}));
  c.userData = {{x: 412 + rnd() * 16, z: -40 + rnd() * 18, d: rnd() * .8, s: 3 + rnd() * 4}}; G.here.add(c); conf.push(c); }}
const kicker = crowdMesh(G.here, 12, [BL, BL, BL, BL, BL, BL, 0xffffff, 0xffffff, 0xffffff, 0xffffff, 0xffffff, 0x2a2a2a]);
// ===== ROAD TO GILLINGHAM (x 0, z 80..980) with a coach + sign
const bus = new T3.Group(); const bb = new T3.Mesh(BOX, mat(0xffffff, {{roughness: .4}})); bb.scale.set(3.2, 3.6, 12); bus.add(bb);
const bs = new T3.Mesh(BOX, mat(BL)); bs.scale.set(3.25, 1.0, 12.05); bs.position.y = .5; bus.add(bs);
const bw = new T3.Mesh(BOX, mat(0x1b2430, {{roughness: .2, metalness: .3}})); bw.scale.set(3.3, 1.3, 10); bw.position.set(0, 2.0, -.6); bus.add(bw);
for (const [wx, wz] of [[-1.7, -4], [1.7, -4], [-1.7, 4], [1.7, 4]]) {{ const wh = new T3.Mesh(new T3.CylinderGeometry(.75, .75, .5, 12), mat(0x1a1a1a));
  wh.rotation.z = Math.PI / 2; wh.position.set(wx, .55, wz); bus.add(wh); }}
bb.position.y = .45; bs.position.y = .95; bw.position.y = 2.45;
bus.traverse(o => o.castShadow = true); sc.add(bus);
road(sc, 0, 560, 9, 760);
const gate = new T3.Mesh(new T3.PlaneGeometry(40, 20), mat(0x4b4e55, {{roughness: .95}})); gate.rotation.x = -Math.PI / 2; gate.position.set(0, .04, 948); gate.receiveShadow = true; sc.add(gate);
// English roadside: green primary-route sign (white text, yellow road number), on posts, on the left verge
const SIGN = tex(1024, 512, (c, W, H) => {{ c.fillStyle = "#ffffff"; c.beginPath(); c.roundRect(0, 0, W, H, 40); c.fill();
  c.fillStyle = "#00703c"; c.beginPath(); c.roundRect(14, 14, W - 28, H - 28, 30); c.fill();
  c.fillStyle = "#ffd200"; c.textAlign = "center"; c.textBaseline = "middle"; c.font = "800 92px Arial";
  c.fillText("(M2)", W / 2, 88);
  c.fillStyle = "#ffffff"; c.beginPath(); c.moveTo(150, 330); c.lineTo(150, 230); c.lineTo(115, 230); c.lineTo(175, 170); c.lineTo(235, 230); c.lineTo(200, 230); c.lineTo(200, 330); c.fill();
  let f = 150; c.font = `700 ${{f}}px Arial`; const mw = c.measureText("Gillingham").width; if (mw > 560) {{ f = f * 560 / mw; c.font = `700 ${{f}}px Arial`; }}
  c.textAlign = "left"; c.fillText("Gillingham", 260, 270); c.font = "700 120px Arial"; c.textAlign = "right"; c.fillText("70", W - 50, 270);
  c.fillStyle = "#ffffff"; c.fillRect(60, 360, W - 120, 6); c.font = "700 80px Arial"; c.textAlign = "center"; c.fillText("Kent", W / 2, 430); }});
board(sc, 17, 9.5, 430, 20, 10, SIGN, Math.PI + .3);
for (const px of [10.5, 23.5]) {{ const post = new T3.Mesh(BOX, mat(0x9aa3b2)); post.scale.set(.5, 4.6, .5); post.position.set(px, 0, 430.25); sc.add(post); }}
const back2 = new T3.Mesh(new T3.PlaneGeometry(20.2, 10.2), mat(0x8a929e)); back2.position.set(17, 9.5, 430.05); sc.add(back2);
for (const ex of [-4.1, 4.1]) {{ const e = new T3.Mesh(new T3.PlaneGeometry(.22, 760), new T3.MeshBasicMaterial({{color: 0xf4f4f4}})); e.rotation.x = -Math.PI / 2; e.position.set(ex, .05, 560); sc.add(e); }}
for (const sd of [-1, 1]) for (let k = 0; k < 38; k++) {{ if (k % 9 === 4) continue; const z = 190 + k * 20;
  put("hg", BOX, WM, sd * 9.5, 0, z, 2.6, 2.4 + rnd() * .8, 19, 0, [0x2f5f2a, 0x356b2e, 0x2a5626][k % 3], "_"); }}
for (let k = 0; k < 18; k++) {{ const z = 200 + k * 40; put("tp", CYL, WM, -12, 0, z, .45, 10, .45, 0, 0x6b4a2e, "_"); put("tx", BOX, WM, -12, 9, z, 2.6, .3, .3, 0, 0x6b4a2e, "_"); }}
const FIELDS = [0x7fa65a, 0x9bb86a, 0x6f9a55, 0xb9b56a, 0x88ad5e];
for (let k = 0; k < 16; k++) for (const sd of [-1, 1]) {{ const f = new T3.Mesh(new T3.PlaneGeometry(70, 46), mat(FIELDS[(k + (sd > 0 ? 2 : 0)) % 5], {{roughness: 1}}));
  f.rotation.x = -Math.PI / 2; f.position.set(sd * 46, .02, 200 + k * 48); f.receiveShadow = true; sc.add(f); }}
for (let k = 0; k < 60; k++) {{ const sd = k % 2 ? 1 : -1, x = sd * (20 + rnd() * 50), z = 200 + rnd() * 700;
  put("sh", BALL, WM, x, .9, z, 1.6, 1.1, 2.2, rnd() * 3, 0xf2f0ea, "_"); put("shh", BOX, WM, x, .9, z + 1.2, .6, .7, .7, 0, 0x2a2a2a, "_"); }}
for (let k = 0; k < 70; k++) tree((k % 2 ? -1 : 1) * (14 + rnd() * 40), 200 + k * 11, .9 + rnd() * .8, "_");
pitch(G.gill, 0, 1010, 52, 80);
stand(G.gill, 0, 1051, 64, 10, 7, Math.PI, seatTex("#1f4fbf", "#ffffff"), 0x8d97a6); stand(G.gill, -27, 1010, 76, 8, 5, Math.PI / 2, seatTex("#1f4fbf", "#ffffff"), 0x8d97a6, false);
stand(G.gill, 27, 1010, 76, 8, 5, -Math.PI / 2, seatTex("#1f4fbf", "#ffffff"), 0x8d97a6, false);
// ===== WITHDEAN (x -420): athletics track, one small stand, open temporary seats, trees
const trk = new T3.Mesh(new T3.PlaneGeometry(86, 130), new T3.MeshStandardMaterial({{map: tex(512, 768, (c, W, H) => {{ c.fillStyle = "#6f9a55"; c.fillRect(0, 0, W, H);
  c.fillStyle = "#b8483a"; c.beginPath(); c.roundRect(10, 10, W - 20, H - 20, 230); c.fill(); c.fillStyle = "#4a9c46"; c.beginPath(); c.roundRect(80, 80, W - 160, H - 160, 170); c.fill();
  c.strokeStyle = "rgba(255,255,255,.7)"; c.lineWidth = 2; for (let k = 1; k < 6; k++) {{ c.beginPath(); c.roundRect(10 + k * 12, 10 + k * 12, W - 20 - k * 24, H - 20 - k * 24, 230 - k * 12); c.stroke(); }}
  c.strokeStyle = "rgba(255,255,255,.9)"; c.lineWidth = 4; c.strokeRect(140, 150, W - 280, H - 300); }}), roughness: .9}}));
trk.rotation.x = -Math.PI / 2; trk.position.set(-420, .07, 0); trk.receiveShadow = true; G.with.add(trk);
stand(G.with, -420, -67, 50, 7, 5, 0, seatTex("#0057b8", "#ffffff"), 0x8d97a6);
stand(G.with, -464, 0, 40, 5, 3, Math.PI / 2, seatTex("#5a6070", "#7a8090"), 0, false);
for (let k = 0; k < 90; k++) {{ const a = rnd() * 6.28, rr = 80 + rnd() * 60; tree(-420 + Math.cos(a) * rr, Math.sin(a) * rr * 1.2, 1 + rnd(), "with"); }}
// ===== AMEX (z -420), modelled on the real Falmer stadium: a rounded bowl of blue seats, a roofline that sweeps up
// over the tall West Stand (and the East), dips over the ends, white tubular trusses on the roof edge, a silver-white
// ribbed facade, and the South Downs behind. It is BUILT on screen in stages (no scaling, so nothing flickers).
const amex = new T3.Group(); amex.position.set(0, 0, -420); G.amex.add(amex);
const amexPitch = pitch(amex, 0, 0, 54, 84);
const amexGoals = amex.children.slice(-2);
const SE = 5, NSEG = 160, TH0 = Math.PI;
const sp = (v) => Math.sign(v) * Math.pow(Math.abs(v), 2 / SE);
const ring = (a, b, th) => [a * sp(Math.cos(th)), b * sp(Math.sin(th))];
const HT = (th) => {{ const c = Math.cos(th); return 17 + (c < 0 ? 15 : 9) * Math.pow(Math.abs(c), 1.6); }};
function strip(inner, outer, material, uRep, flipV) {{
  const pos = [], uv = [], idx = [];
  for (let k = 0; k <= NSEG; k++) {{ const th = TH0 + k / NSEG * Math.PI * 2, A = inner(th), B = outer(th);
    pos.push(A[0], A[1], A[2], B[0], B[1], B[2]); const u = k / NSEG * uRep; uv.push(u, flipV ? 1 : 0, u, flipV ? 0 : 1); }}
  for (let k = 0; k < NSEG; k++) {{ const a = k * 2; idx.push(a, a + 2, a + 1, a + 1, a + 2, a + 3); }}
  const g = new T3.BufferGeometry(); g.setAttribute("position", new T3.Float32BufferAttribute(pos, 3)); g.setAttribute("uv", new T3.Float32BufferAttribute(uv, 2));
  g.setIndex(idx); g.computeVertexNormals(); const m = new T3.Mesh(g, material); m.castShadow = m.receiveShadow = true; amex.add(m); m.userData.n = idx.length; return m;
}}
const at = (a, b, yf) => (th) => {{ const [x, z] = ring(a, b, th); return [x, yf(th), z]; }};
const AS = seatTex("#0057b8", "#0a63c9", 96, 22); AS.wrapS = T3.RepeatWrapping;
const site = new T3.Mesh(new T3.PlaneGeometry(150, 180), mat(0x8a6a4a, {{roughness: 1}})); site.rotation.x = -Math.PI / 2; site.position.y = .025; site.receiveShadow = true; amex.add(site);
const slab = strip(at(30, 45, () => .04), at(64, 78, () => .04), mat(0x9a9ea6, {{roughness: 1, side: T3.DoubleSide}}), 1);
const conc = strip(at(31, 46, () => 1.0), at(58, 72, HT), mat(0xb4b8bf, {{roughness: 1, side: T3.DoubleSide}}), 1);
const seats = strip(at(31.2, 46.2, () => 1.25), at(58.2, 72.2, (th) => HT(th) + .25), new T3.MeshStandardMaterial({{map: AS, roughness: .8, side: T3.DoubleSide}}), 22);
const back = strip(at(58, 72, HT), at(58, 72, () => 0), mat(0x2a2d36, {{side: T3.DoubleSide}}), 1);
const CL = tex(64, 256, (c, W, H) => {{ const g = c.createLinearGradient(0, 0, 0, H); g.addColorStop(0, "#f4f6f8"); g.addColorStop(1, "#c9d2dc"); c.fillStyle = g; c.fillRect(0, 0, W, H);
  c.fillStyle = "rgba(255,255,255,.9)"; c.fillRect(0, 0, 6, H); c.fillStyle = "rgba(120,140,165,.35)"; for (let y = 20; y < H; y += 40) c.fillRect(0, y, W, 3); }});
CL.wrapS = T3.RepeatWrapping;
const facade = strip(at(61, 75, () => 0), at(61, 75, (th) => HT(th) + 4.5), new T3.MeshStandardMaterial({{map: CL, roughness: .35, metalness: .25, side: T3.DoubleSide}}), 70, true);
const roofT = strip(at(40, 55, (th) => HT(th) + 3.2), at(61.5, 75.5, (th) => HT(th) + 5.2), mat(0xf6f7f9, {{roughness: .5, side: T3.DoubleSide}}), 1);
function tube(a, b, yf, r) {{ const pts = []; for (let k = 0; k < NSEG; k++) {{ const th = TH0 + k / NSEG * Math.PI * 2, [x, z] = ring(a, b, th); pts.push(new T3.Vector3(x, yf(th), z)); }}
  const m = new T3.Mesh(new T3.TubeGeometry(new T3.CatmullRomCurve3(pts, true), NSEG * 2, r, 8, true),
    new T3.MeshStandardMaterial({{color: 0xffffff, roughness: .3, metalness: .4, emissive: 0xfff2d8, emissiveIntensity: 0}}));
  m.castShadow = true; amex.add(m); m.userData.n = m.geometry.index.count; return m; }}
const truss1 = tube(40, 55, (th) => HT(th) + 3.0, 1.1), truss2 = tube(61.5, 75.5, (th) => HT(th) + 5.2, .9);
const cols = []; for (let k = 0; k < 48; k++) {{ const th = TH0 + k / 48 * Math.PI * 2, [x, z] = ring(61, 75, th), h = HT(th) + 5;
  const c = new T3.Mesh(BOX, mat(0xe6e9ee, {{metalness: .3, roughness: .4}})); c.scale.set(1.1, h, 1.1); c.position.set(x, -h - 1, z); c.userData = {{h, k}}; c.castShadow = true; amex.add(c); cols.push(c); }}
const BUILD = [slab, conc, seats, back, facade, roofT, truss1, truss2];
const ah = [];
const amexLamp = new T3.PointLight(0xfff2d8, 0, 260, 1.2); amexLamp.position.set(0, 60, -420); sc.add(amexLamp);
for (let k = 0; k < 7; k++) {{ const hill = new T3.Mesh(new T3.IcosahedronGeometry(1, 1), mat(0x5f8f4c)); hill.scale.set(120 + rnd() * 80, 40 + rnd() * 30, 80);
  hill.position.set(-360 + k * 120, -8, -620 - rnd() * 60); hill.receiveShadow = true; sc.add(hill); }}
const cranes = []; for (const [x, z] of [[-78, -20], [80, 30], [0, 98]]) {{ const c = new T3.Group(); c.position.set(x, 0, z - 420);
  const m1 = new T3.Mesh(BOX, mat(0xf2c94c)); m1.scale.set(1.8, 58, 1.8); c.add(m1);
  const jib = new T3.Group(); jib.position.y = 58; c.add(jib);
  const m2 = new T3.Mesh(BOX, mat(0xf2c94c)); m2.scale.set(50, 1.5, 1.5); m2.position.set(14, 0, 0); jib.add(m2);
  const cw = new T3.Mesh(BOX, mat(0x5a5f69)); cw.scale.set(5, 3, 3); cw.position.set(-9, -1.5, 0); jib.add(cw);
  const cab = new T3.Mesh(BOX, mat(0xffffff)); cab.scale.set(3, 3, 3); cab.position.set(2, -3, 0); jib.add(cab);
  const cable = new T3.Mesh(BOX, mat(0x222222)); cable.scale.set(.15, 22, .15); cable.position.set(30, -22, 0); jib.add(cable);
  const load = new T3.Mesh(BOX, mat(0xe6e9ee)); load.scale.set(6, 1, 1.4); load.position.set(30, -23, 0); jib.add(load);
  c.traverse(o => o.castShadow = true); c.userData.jib = jib; sc.add(c); cranes.push(c); }}
// fans for the pitch invasion (Goldstone) and the Amex crowd glow
const inv = crowdMesh(sc, 320, [BL, 0xffffff, BL, 0x2b2f38, 0xd0202c]);
const invA = [], invB = []; for (let i = 0; i < inv.n; i++) {{ const side = i % 2 ? 1 : -1;
  invA.push([-30 + rnd() * 60, 4 + rnd() * 3, side * (44 + rnd() * 5)]); invB.push([-24 + rnd() * 48, 0, side * (2 + rnd() * 34)]); }}
bake(PAR);
// ============ render(t)
const pv = new T3.Vector3(), lv = new T3.Vector3();
function shotAt(t) {{ let i = 0; while (i + 1 < SHOTS.length && t >= SHOTS[i + 1].t) i++; return i; }}
function render(t) {{
  const i = shotAt(t), S = SHOTS[i], tEnd = i + 1 < SHOTS.length ? SHOTS[i + 1].t : DUR + .4, p = ss((t - S.t) / Math.max(.5, tEnd - S.t)) * .92 + .08 * (t - S.t) / Math.max(.5, tEnd - S.t);
  pv.set(lerp(S.p0[0], S.p1[0], p), lerp(S.p0[1], S.p1[1], p), lerp(S.p0[2], S.p1[2], p));
  lv.set(lerp(S.l0[0], S.l1[0], p), lerp(S.l0[1], S.l1[1], p), lerp(S.l0[2], S.l1[2], p));
  // --- events
  const hook = i === 0, sink = hook ? ramp(t, EV.h0, EV.h1) : ramp(t, EV.demolish + .5, EV.demolish + 2.0);
  gs.forEach((g, k) => {{ g.scale.y = Math.max(.001, 1 - sink); g.visible = sink < .999; }});
  gl.forEach(g => {{ g.visible = !hook && sink < .5; }});
  sold.visible = !hook && t >= EV.sold && t < EV.demolish + .5;
  sold.position.y = lerp(46, 17, ss((t - EV.sold) / .35));
  const dz = ramp(t, EV.demolish - .2, EV.demolish + 1.6); dozer.visible = !hook && t > EV.demolish - .3 && t < EV.retail - 1;
  dozer.position.set(lerp(-6, 6, dz), 0, lerp(30, 16, dz));
  dust.forEach(d => {{ const u = d.userData, a = clamp((t - EV.demolish - .5) / 2.2); const on = !hook && a > 0 && a < 1;
    d.visible = on; if (on) {{ d.position.set(u.x, 2 + a * 14 * u.v, u.z); const sc2 = u.s * (0.6 + a * 1.8); d.scale.set(sc2, sc2 * .8, sc2); d.material.opacity = .5 * Math.sin(a * Math.PI); }} }});
  const rise = hook ? ramp(t, EV.h0 + .3, EV.h1 + .4) : ramp(t, EV.retail, EV.retail + .9);
  G.retail.visible = rise > .001; rp.scale.set(1, Math.max(.001, rise), 1); G.gold.visible = rise < .6;
  // pitch invasion
  const ip = ramp(t, EV.invade, EV.invade + 2.2), showInv = !hook && t >= EV.invade - .2 && t < EV.last;
  inv.body.visible = inv.head.visible = showInv;
  if (showInv) {{ for (let k = 0; k < inv.n; k++) {{ const a = invA[k], bq = invB[k], pk = clamp(ip * 1.3 - (k % 7) * .05);
      const hop = Math.abs(Math.sin((t * 9 + k) * 1.3)) * .35 * pk; inv.set(k, lerp(a[0], bq[0], pk), lerp(a[1], 0, pk) + hop, lerp(a[2], bq[2], pk), 1.5); }} inv.done(); }}
  // Hereford: ball goes in at EV.goal
  const gp = clamp((t - EV.goal + .7) / .7);
  ball.position.set(420 + lerp(-6, 1.8, gp), .36 + Math.sin(gp * Math.PI) * 1.6 + gp * .6, lerp(-20, -37.9, gp));
  const bulge = Math.max(0, Math.sin(clamp((t - EV.goal) / .5) * Math.PI)); hnet.position.z = -38.6 - bulge * 1.6; hnet.scale.set(1, 1 + bulge * .15, 1);
  conf.forEach((c, k) => {{ const u = c.userData, a = t - EV.goal - u.d; c.visible = a > 0 && a < 4;
    if (c.visible) {{ c.position.set(u.x + Math.sin(a * 3 + k) * 1.2, Math.max(.1, 16 - a * u.s), u.z); c.rotation.set(a * 5 + k, a * 3, k); }} }});
  for (let k = 0; k < kicker.n; k++) {{ const ang = k / kicker.n * 6.28, cel = clamp((t - EV.goal) / .8);
    kicker.set(k, 420 + (k < 6 ? -8 + k * 2.6 : -10 + (k - 6) * 3.4) + (k < 6 ? Math.sin(t * 6 + k) * .3 * cel : 0), (k < 6 ? Math.abs(Math.sin(t * 8 + k)) * .6 * cel : 0), k < 6 ? -22 - k % 3 : -30 - (k - 6) % 3); }}
  kicker.done();
  // the coach drives to Gillingham
  bus.visible = !!S.bus; bus.position.set(2.2, .2, Math.min(pv.z + 30 + 4 * Math.sin(t * .7), 930));
  // the Amex rises; cranes go once it is built
  const ap = clamp((t - EV.amex) / 4.2), stage = (a, b) => clamp((ap - a) / (b - a));
  const SW = [[0, .08], [.14, .42], [.34, .62], [.14, .42], [.5, .76], [.66, .9], [.72, .95], [.74, .97]];
  BUILD.forEach((m, k) => {{ const f = stage(SW[k][0], SW[k][1]), n = m.userData.n; m.visible = f > 0;
    m.geometry.setDrawRange(0, f >= 1 ? n : Math.floor(f * n / 6) * 6); }});
  cols.forEach(c => {{ const f = ss(stage(.04 + c.userData.k / 48 * .3, .1 + c.userData.k / 48 * .3)); c.position.y = -c.userData.h - 1 + f * (c.userData.h + 1); c.visible = f > 0; }});
  site.visible = ap < .7; amexPitch.visible = ap > .55; amexPitch.scale.set(1, Math.max(.02, ss(stage(.55, .75))), 1); amexGoals.forEach(g => g.visible = ap > .75);
  cranes.forEach((c, k) => {{ c.visible = ap > 0 && ap < .985; c.userData.jib.rotation.y = k * 2 + t * .35 * (k % 2 ? -1 : 1); }});
  // night for Europe
  const nt = ramp(t, EV.night, EV.night + .5) * (S.night ? 1 : 0);
  sc.background.copy(DAY).lerp(DUSK, nt); sc.fog.color.copy(sc.background);
  hemi.intensity = lerp(1.1, .75, nt); sun.intensity = lerp(2.4, .9, nt); r.toneMappingExposure = lerp(1.0, 1.3, nt); amexLamp.intensity = nt * 320; truss1.material.emissiveIntensity = nt * 1.4;
  LIGHTS.forEach(g => {{ g.userData.head.material.emissiveIntensity = nt * 2.5; g.userData.glow.material.opacity = nt * .95; }});
  // shadows follow the shot
  const loc = S.loc; sun.position.set(loc[0] + 90, 160, loc[2] + 70); sun.target.position.set(loc[0], 0, loc[2]); sun.target.updateMatrixWorld();
  sc.fog.near = S.fog ? S.fog[0] : 140; sc.fog.far = S.fog ? S.fog[1] : 520;
  cam.position.copy(pv); cam.lookAt(lv); r.render(sc, cam);
}}
const o = {{t: 0}};
tl.fromTo(o, {{t: 0}}, {{t: {cx.dur + .4:.3f}, duration: {cx.dur + .4:.3f}, ease: "none", onUpdate: () => render(o.t)}}, 0);
render(0);
}})();
"""
    cues = [(0.0, "boom")] + [(t, "whoosh") for t in st[1:]] + [(ev.get("goal", 0), "boom"), (ev.get("demolish", 0), "thud")]
    return html, js, cues
