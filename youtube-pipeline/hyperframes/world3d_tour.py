"""3D stadium-tour kit: a row of recognisable stadiums ("sites"), one camera shot per spoken line.

A story is ONE beat with art="w3d_tour":
  sites  = [dict(kind=..., name=...)]  -> built in JS from STADIUMS presets, site i sits at x = i * GAP
  shots  = [dict(w, site, tag, rank, p0, p1, l0, l1, night)]  camera offsets are RELATIVE to the site centre
  acts   = [dict(site, kind="build"|"fill"|"roof", w, dur, to)] world events keyed to words
  chips  = [dict(w, until, html, count=(a, b, dur), stamp, top, size)]  "{n}" in html is the live counter
Overlays (title, year tag, rank badge, chips) all stay above the caption band.
"""
import json
from paycheck2 import T
from paycheck import GOLD
from world3d import JS_KIT, _times

GAP = 1000


def _overlays(cx, b, P, shots, st):
    tags = "".join(f'<div id="{P(f"tg{i}")}" style="position:absolute;right:44px;top:150px;padding:6px 18px;border-radius:12px;background:{GOLD};font:900 38px Montserrat;'
                   f'color:#1a1208;box-shadow:0 8px 24px rgba(0,0,0,.45);opacity:0">{s["tag"]}</div>' for i, s in enumerate(shots) if s.get("tag"))
    ranks = "".join(f'<div id="{P(f"rk{i}")}" style="position:absolute;left:44px;top:120px;font:900 150px Montserrat;line-height:1;color:#fff;'
                    f'text-shadow:0 8px 0 rgba(0,0,0,.35),0 18px 44px rgba(0,0,0,.6);opacity:0"><span style="color:{GOLD};font-size:96px;vertical-align:top">#</span>{s["rank"]}</div>'
                    for i, s in enumerate(shots) if s.get("rank"))
    names = "".join(f'<div id="{P(f"nm{i}")}" style="position:absolute;left:44px;right:44px;top:290px;font:900 {58 if len(s["name"]) <= 18 else 44}px Montserrat;color:#fff;letter-spacing:-.01em;'
                    f'text-shadow:0 5px 0 rgba(0,0,0,.35),0 12px 34px rgba(0,0,0,.6);opacity:0;white-space:nowrap;overflow:hidden">{s["name"]}'
                    f'<div style="font:800 34px Montserrat;color:#e9dcc2;margin-top:6px">{s.get("sub", "")}</div></div>'
                    for i, s in enumerate(shots) if s.get("name"))
    t1, t2 = b["title"]
    title = (f'<div id="{P("ttl")}" style="position:absolute;left:40px;right:40px;top:170px;text-align:center;font:900 {b.get("title_size", 76)}px Montserrat;line-height:1.05;letter-spacing:-.01em;'
             f'text-shadow:0 6px 0 rgba(0,0,0,.35),0 14px 40px rgba(0,0,0,.6)"><div style="color:#f6ecd6">{t1}</div><div style="color:{b.get("title_col", "#e2333f")}">{t2}</div></div>')
    chips = ""
    for i, c in enumerate(b.get("chips", [])):
        inner = c["html"].replace("{n}", f'<span id="{P(f"cn{i}")}">{c["count"][0] if c.get("count") else ""}</span>')
        sty = (f'background:#c8102e;border:5px solid #fff;transform:rotate(-4deg);' if c.get("stamp") else f'background:rgba(8,11,22,.82);border:4px solid {c.get("col", GOLD)};')
        chips += (f'<div id="{P(f"ch{i}")}" style="position:absolute;left:60px;right:60px;top:{c.get("top", 460)}px;text-align:center;opacity:0">'
                  f'<span style="display:inline-block;max-width:100%;box-sizing:border-box;padding:12px 30px;border-radius:22px;{sty}white-space:nowrap;'
                  f'font:900 {c.get("size", 60)}px Montserrat;color:#fff;box-shadow:0 16px 40px rgba(0,0,0,.5)">{inner}</span></div>')
    shade = (f'<div style="position:absolute;left:0;right:0;top:0;height:620px;background:linear-gradient(180deg,rgba(0,0,0,.5),rgba(0,0,0,0))"></div>'
             f'<div style="position:absolute;left:0;right:0;bottom:0;height:700px;background:linear-gradient(0deg,rgba(0,0,0,.5),rgba(0,0,0,0))"></div>'
             f'<div style="position:absolute;inset:0;background:radial-gradient(ellipse at 50% 50%,rgba(0,0,0,0) 55%,rgba(0,0,0,.45))"></div>')
    flash = (f'<div id="{P("fl")}" style="position:absolute;inset:0;background:#fff;opacity:0"></div>'
             f'<div id="{P("rf")}" style="position:absolute;inset:0;background:#c8102e;mix-blend-mode:multiply;opacity:0"></div>')
    html = (f'<canvas id="{P("cv")}" width="1080" height="1920" style="position:absolute;inset:0;width:1080px;height:1920px"></canvas>'
            + shade + title + tags + ranks + names + chips + flash)
    js = ""

    def span(i, key):  # a shot's overlay lasts until the next shot that has the same overlay (or a shot with "clear")
        t_end = next((st[j] for j in range(i + 1, len(shots)) if shots[j].get(key) or shots[j].get("clear")), cx.dur + 1)
        return st[i], t_end
    for key, pre, sc0 in (("tag", "tg", 1.5), ("rank", "rk", 2.2), ("name", "nm", 1.0)):
        for i, s in enumerate(shots):
            if not s.get(key):
                continue
            a, z = span(i, key)
            if key == "name":
                js += (f'tl.set("#{P(f"{pre}{i}")}", {{opacity: 0}}, 0);tl.fromTo("#{P(f"{pre}{i}")}", {{opacity: 0, x: -60}}, {{opacity: 1, x: 0, duration: .3, ease: "power3.out"}}, {a + .12:.2f});'
                       f'tl.to("#{P(f"{pre}{i}")}", {{opacity: 0, duration: .15}}, {z - .15:.2f});')
            else:
                js += (f'tl.set("#{P(f"{pre}{i}")}", {{opacity: 0}}, 0);tl.fromTo("#{P(f"{pre}{i}")}", {{opacity: 0, scale: {sc0}}}, {{opacity: 1, scale: 1, duration: .28, ease: "back.out(2)"}}, {a + .05:.2f});'
                       f'tl.set("#{P(f"{pre}{i}")}", {{opacity: 0}}, {z:.2f});')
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
            c0, c1, dur = c["count"][:3]
            fmt = c["count"][3] if len(c["count"]) > 3 else "int"
            conv = {"int": "Math.round(o.v).toLocaleString('en-GB')", "1": "o.v.toFixed(1)", "2": "o.v.toFixed(2)"}[fmt]
            js += (f'(function(){{ const o = {{v: {c0}}}, el = document.getElementById("{P(f"cn{i}")}"); tl.fromTo(o, {{v: {c0}}}, {{v: {c1}, duration: {dur}, ease: "power2.out", immediateRender: false, '
                   f'onUpdate: () => {{ el.textContent = {conv}; }} }}, {a + .1:.2f}); }})();')
    for w in b.get("red", []):
        t = T(cx, {"w": w}, "w", 1)
        js += (f'tl.fromTo("#{P("rf")}", {{opacity: .75}}, {{opacity: 0, duration: .6, ease: "power2.out", immediateRender: false}}, {t:.2f});'
               f'tl.fromTo("#{P("cv")}", {{x: -14}}, {{x: 0, duration: .4, ease: "elastic.out(1, .3)", immediateRender: false}}, {t:.2f});')
    for t in st[1:]:
        js += f'tl.fromTo("#{P("fl")}", {{opacity: .35}}, {{opacity: 0, duration: .25, ease: "power2.out", immediateRender: false}}, {t:.2f});'
    return html, js


TOUR_JS = r"""
const SHOTS = __SHOTS__, ACTS = __ACTS__, SITES = __SITES__, DUR = __DUR__, GAP = __GAP__;
const canvas = document.getElementById("__CV__");
const r = new T3.WebGLRenderer({canvas, antialias: true, preserveDrawingBuffer: true});
r.setPixelRatio(1); r.setSize(1080, 1920, false);
r.shadowMap.enabled = true; r.shadowMap.type = T3.PCFSoftShadowMap;
r.toneMapping = T3.ACESFilmicToneMapping; r.toneMappingExposure = 1.0; r.outputColorSpace = T3.SRGBColorSpace;
const sc = new T3.Scene();
const DAY = col(0x9cc4e8), DUSK = col(0x0b1330);
sc.background = DAY.clone(); sc.fog = new T3.Fog(DAY.clone(), 300, 820);
const cam = new T3.PerspectiveCamera(38, 1080 / 1920, .5, 2000);
const hemi = new T3.HemisphereLight(0xd8e8ff, 0x4a5a3a, 1.1); sc.add(hemi);
const sun = new T3.DirectionalLight(0xffe2b8, 2.4); sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048);
const SC = sun.shadow.camera; SC.left = -160; SC.right = 160; SC.top = 160; SC.bottom = -160; SC.near = 1; SC.far = 600; sun.shadow.bias = -.0004; sun.shadow.radius = 4;
sc.add(sun); sc.add(sun.target);
const ground = new T3.Mesh(new T3.PlaneGeometry(GAP * SITES.length + 3000, 3000), mat(0x6f9a55, {roughness: 1})); ground.rotation.x = -Math.PI / 2;
ground.position.x = GAP * (SITES.length - 1) / 2; ground.receiveShadow = true; sc.add(ground);
const SKY = new T3.Group(); sc.add(SKY);
const LAMPS = [];

// ---------- one stadium, built from a preset. Everything is a strip around a superellipse, triangles ordered by angle,
// so a build can sweep round the bowl with drawRange (no scaling, no flicker).
const NSEG = 160;
function stadium(S, x0) {
  const g = new T3.Group(); g.position.set(x0, 0, 0); if (S.rot) g.rotation.y = S.rot; sc.add(g);
  const E = S.se || 5, TH0 = Math.PI, sp = (v) => Math.sign(v) * Math.pow(Math.abs(v), 2 / E);
  const ring = (a, b, th) => [a * sp(Math.cos(th)), b * sp(Math.sin(th))];
  const k = S.k || 1, A0 = 31 * k + 0, B0 = 46 * k, A1 = (S.a || 58) , B1 = (S.b || 72);
  const HT = (th) => { const c = Math.cos(th), s = Math.sin(th); let h = S.h || 22;
    if (S.crescent) h += (c < 0 ? S.crescent[0] : S.crescent[1]) * Math.pow(Math.abs(c), 1.6);
    if (S.ends) h += S.ends * Math.pow(Math.abs(s), 3);
    return h; };
  function strip(inner, outer, material, uRep, flipV, th0 = 0, th1 = Math.PI * 2) {
    const pos = [], uv = [], idx = [], n = Math.max(4, Math.round(NSEG * (th1 - th0) / (Math.PI * 2)));
    for (let i = 0; i <= n; i++) { const th = TH0 + th0 + i / n * (th1 - th0), P = inner(th), Q = outer(th);
      pos.push(P[0], P[1], P[2], Q[0], Q[1], Q[2]); const u = i / n * uRep; uv.push(u, flipV ? 1 : 0, u, flipV ? 0 : 1); }
    for (let i = 0; i < n; i++) { const a = i * 2; idx.push(a, a + 2, a + 1, a + 1, a + 2, a + 3); }
    const geo = new T3.BufferGeometry(); geo.setAttribute("position", new T3.Float32BufferAttribute(pos, 3)); geo.setAttribute("uv", new T3.Float32BufferAttribute(uv, 2));
    geo.setIndex(idx); geo.computeVertexNormals(); const m = new T3.Mesh(geo, material); m.castShadow = m.receiveShadow = true; g.add(m); m.userData.n = idx.length; return m;
  }
  const at = (a, b, yf) => (th) => { const [x, z] = ring(a, b, th); return [x, typeof yf === "number" ? yf : yf(th), z]; };
  const parts = {g, S, HT, ring};
  parts.pitch = pitch(g, 0, 0, 54, 84); parts.goals = g.children.slice(-2);
  const seatT = seatTex(S.seat[0], S.seat[1], 96, 22, S.people === undefined ? .18 : S.people); seatT.wrapS = T3.RepeatWrapping;
  parts.slab = strip(at(A0 - 1, B0 - 1, .04), at(A1 + 6, B1 + 6, .04), mat(0x9a9ea6, {roughness: 1, side: T3.DoubleSide}), 1);
  parts.conc = strip(at(A0, B0, 1.0), at(A1, B1, HT), mat(S.concrete || 0xb4b8bf, {roughness: 1, side: T3.DoubleSide}), 1);
  parts.seats = strip(at(A0 + .2, B0 + .2, 1.25), at(A1 + .2, B1 + .2, (th) => HT(th) + .25), new T3.MeshStandardMaterial({map: seatT, roughness: .8, side: T3.DoubleSide}), 22);
  parts.back = strip(at(A1, B1, HT), at(A1, B1, 0), mat(S.backCol || 0x2a2d36, {side: T3.DoubleSide}), 1);
  parts.dirt = new T3.Mesh(new T3.PlaneGeometry((A1 + 8) * 2, (B1 + 8) * 2), mat(0x6e5a44, {roughness: 1})); parts.dirt.rotation.x = -Math.PI / 2; parts.dirt.position.y = .03; g.add(parts.dirt);
  // a crowd layer that can sweep in (fill) or sit as a small block (an empty stadium)
  const CT = tex(512, 128, (c, W, H) => { for (let y = 0; y < H; y += 6) for (let x = 0; x < W; x += 5) { if (rnd() < .82) {
      c.fillStyle = S.crowd ? S.crowd[Math.floor(rnd() * S.crowd.length)] : ["#e8c9a8", "#c58f6a", "#f4f4f4", "#2b2f38"][Math.floor(rnd() * 4)]; c.fillRect(x, y, 4, 4); } } });
  CT.wrapS = T3.RepeatWrapping;
  parts.crowd = strip(at(A0 + .4, B0 + .4, 1.45), at(A1 - .2, B1 - .2, (th) => HT(th) + .45), new T3.MeshStandardMaterial({map: CT, transparent: true, alphaTest: .3, roughness: .9, side: T3.DoubleSide}), 22);
  // facade
  const FT = tex(64, 256, (c, W, H) => { const f = S.facade || "clad";
    if (f === "steel") { const gr = c.createLinearGradient(0, 0, 0, H); gr.addColorStop(0, "#e9edf2"); gr.addColorStop(1, "#9aa4b0"); c.fillStyle = gr; c.fillRect(0, 0, W, H);
      c.fillStyle = "rgba(255,255,255,.95)"; for (let y = 8; y < H; y += 26) c.fillRect(0, y, W, 9); c.fillStyle = "rgba(40,50,64,.5)"; for (let y = 18; y < H; y += 26) c.fillRect(0, y, W, 4); }
    else if (f === "colonnade") { c.fillStyle = "#e3d3b0"; c.fillRect(0, 0, W, H); c.fillStyle = "#f7f1e3"; c.fillRect(8, 40, 18, H - 60); c.fillRect(38, 40, 18, H - 60);
      c.fillStyle = "#b9a682"; c.fillRect(0, 0, W, 34); c.fillRect(0, H - 22, W, 22); }
    else if (f === "glass") { c.fillStyle = "#6f8293"; c.fillRect(0, 0, W, H); c.fillStyle = "rgba(220,235,250,.55)"; for (let y = 6; y < H; y += 32) c.fillRect(4, y, W - 8, 24); c.fillStyle = "#e6e9ee"; c.fillRect(0, 0, 5, H); }
    else if (f === "concrete") { c.fillStyle = "#a9a49a"; c.fillRect(0, 0, W, H); c.fillStyle = "rgba(60,55,50,.35)"; for (let y = 0; y < H; y += 64) c.fillRect(0, y, W, 4); c.fillRect(0, 0, 4, H); }
    else { const gr = c.createLinearGradient(0, 0, 0, H); gr.addColorStop(0, "#f4f6f8"); gr.addColorStop(1, "#c9d2dc"); c.fillStyle = gr; c.fillRect(0, 0, W, H);
      c.fillStyle = "rgba(255,255,255,.9)"; c.fillRect(0, 0, 6, H); c.fillStyle = "rgba(120,140,165,.35)"; for (let y = 20; y < H; y += 40) c.fillRect(0, y, W, 3); } });
  FT.wrapS = T3.RepeatWrapping;
  parts.facade = strip(at(A1 + 3, B1 + 3, 0), at(A1 + 3, B1 + 3, (th) => HT(th) + 4.5), new T3.MeshStandardMaterial({map: FT, roughness: .4, metalness: S.facade === "steel" ? .55 : .15, side: T3.DoubleSide}), S.fRep || 70, true);
  // roof ring + front truss
  const RC = S.roofCol || 0xf6f7f9, rIn = S.roofIn || 12;
  parts.roof = S.roof === false ? null : strip(at(A0 + rIn, B0 + rIn, (th) => HT(th) + 3.2), at(A1 + 3.5, B1 + 3.5, (th) => HT(th) + 5.2), mat(RC, {roughness: .5, side: T3.DoubleSide}), 1);
  function tube(a, b, yf, rad, colr) { const pts = []; for (let i = 0; i < NSEG; i++) { const th = TH0 + i / NSEG * Math.PI * 2, [x, z] = ring(a, b, th); pts.push(new T3.Vector3(x, yf(th), z)); }
    const m = new T3.Mesh(new T3.TubeGeometry(new T3.CatmullRomCurve3(pts, true), NSEG * 2, rad, 8, true),
      new T3.MeshStandardMaterial({color: colr || 0xffffff, roughness: .3, metalness: .4, emissive: 0xfff2d8, emissiveIntensity: 0}));
    m.castShadow = true; g.add(m); m.userData.n = m.geometry.index.count; return m; }
  parts.truss = S.roof === false ? null : tube(A0 + rIn, B0 + rIn, (th) => HT(th) + 3.0, 1.0, S.trussCol);
  LAMPS.push(parts.truss);
  // a second (upper) tier - Camp Nou's unfinished third tier sweeps only part of the way round
  if (S.upper) { const U = S.upper, h2 = (th) => HT(th) + U.h;
    parts.upC = strip(at(A1 - 2, B1 - 2, HT), at(A1 + 14, B1 + 14, h2), mat(0xb4b8bf, {roughness: 1, side: T3.DoubleSide}), 1);
    parts.upS = strip(at(A1 - 1.8, B1 - 1.8, (th) => HT(th) + .25), at(A1 + 14.2, B1 + 14.2, (th) => h2(th) + .25), new T3.MeshStandardMaterial({map: seatT, roughness: .8, side: T3.DoubleSide}), 22);
    parts.upB = strip(at(A1 + 14, B1 + 14, h2), at(A1 + 14, B1 + 14, 0), mat(0x6e7178, {side: T3.DoubleSide}), 1); }
  // a "wall" stand on one end (Dortmund's Yellow Wall): steeper, taller, one colour
  if (S.wall) { const Wl = S.wall, WT = seatTex(Wl.col[0], Wl.col[1], 96, 26, .05); WT.wrapS = T3.RepeatWrapping;
    parts.wall = strip(at(A0 + .3, B0 + .3, 1.5), at(A1 + .3, B1 + .3, (th) => HT(th) + Wl.extra), new T3.MeshStandardMaterial({map: WT, roughness: .8, side: T3.DoubleSide}), 8, false, Wl.th[0], Wl.th[1]); }
  // pylons (Dortmund's yellow towers), cranes, an arch (Wembley), city blocks around
  parts.pyl = [];
  if (S.pylons) for (let i = 0; i < 8; i++) { const th = TH0 + (i + .5) / 8 * Math.PI * 2, [x, z] = ring(A1 + 9, B1 + 9, th);
    const p = new T3.Mesh(BOX, mat(S.pylons, {roughness: .5})); p.scale.set(2.2, HT(th) + 16, 2.2); p.position.set(x, 0, z); p.castShadow = true; g.add(p); parts.pyl.push(p); }
  if (S.arch) { const pts = []; for (let i = 0; i <= 40; i++) { const u = i / 40 * 2 - 1; pts.push(new T3.Vector3(u * (A1 + 12), (1 - u * u) * S.arch, -B1 * .42 - (1 - u * u) * 26)); }
    const m = new T3.Mesh(new T3.TubeGeometry(new T3.CatmullRomCurve3(pts), 80, 1.6, 10), new T3.MeshStandardMaterial({color: 0xffffff, roughness: .25, metalness: .3, emissive: 0xffffff, emissiveIntensity: 0}));
    m.castShadow = true; g.add(m); parts.arch = m; m.userData.n = m.geometry.index.count; LAMPS.push(m); }
  if (S.lid) { const lid = strip(at(0, 0, (th) => HT(th) + 5.6), at(A0 + rIn + .5, B0 + rIn + .5, (th) => HT(th) + 3.4), mat(0xdfe4ea, {roughness: .4, metalness: .3, side: T3.DoubleSide}), 1);
    parts.lid = lid; }
  parts.cranes = [];
  if (S.cranes) for (const [cx2, cz2] of S.cranes) { const c = new T3.Group(); c.position.set(cx2, 0, cz2);
    const m1 = new T3.Mesh(BOX, mat(S.craneCol || 0xf2c94c)); m1.scale.set(1.8, 70, 1.8); c.add(m1);
    const jib = new T3.Group(); jib.position.y = 70; c.add(jib);
    const m2 = new T3.Mesh(BOX, mat(S.craneCol || 0xf2c94c)); m2.scale.set(56, 1.5, 1.5); m2.position.set(16, 0, 0); jib.add(m2);
    const cw = new T3.Mesh(BOX, mat(0x5a5f69)); cw.scale.set(5, 3, 3); cw.position.set(-9, -1.5, 0); jib.add(cw);
    const cable = new T3.Mesh(BOX, mat(0x222222)); cable.scale.set(.15, 26, .15); cable.position.set(34, -26, 0); jib.add(cable);
    const load = new T3.Mesh(BOX, mat(0xe6e9ee)); load.scale.set(6, 1, 1.4); load.position.set(34, -27, 0); jib.add(load);
    c.traverse(o => o.castShadow = true); c.userData.jib = jib; g.add(c); parts.cranes.push(c); }
  if (S.weeds) for (let i = 0; i < 90; i++) { const th = rnd() * 6.28, rr = .3 + rnd() * .7, [x, z] = ring(A0 + rr * (A1 - A0), B0 + rr * (B1 - B0), th);
    put("wd" + x0, BALL, WM, x, rr * 18 + .8, z, 1.4 + rnd() * 2, 1 + rnd(), 1.4 + rnd() * 2, rnd() * 3, [0x5c7a3a, 0x6b8a40, 0x4d6b33][i % 3], "_"); }
  if (S.annex) { const an = new T3.Mesh(BOX, mat(S.annex.col || 0xd9dde2, {roughness: .5})); an.scale.set(S.annex.w, S.annex.h, S.annex.d); an.position.set(S.annex.x, 0, S.annex.z);
    an.castShadow = an.receiveShadow = true; g.add(an); parts.annex = an; }
  // the city around it
  const city = S.city === undefined ? 1 : S.city;
  for (let i = 0; i < 160 * city; i++) { const a = rnd() * 6.28, rr = 1.45 + rnd() * 1.9, x = Math.cos(a) * (A1 + 30) * rr, z = Math.sin(a) * (B1 + 30) * rr;
    const h = S.tall ? 8 + rnd() * 34 : 6 + rnd() * 10;
    put("cb", BOX, WM, x0 + x, 0, z, 10 + rnd() * 12, h, 10 + rnd() * 12, Math.round(rnd() * 3) * .3, [0xd8d0c2, 0xc9bfae, 0xb7b0a6, 0xe4ded2, 0x9aa0a8, 0xc77b5a][i % 6], "_"); }
  for (let i = 0; i < 70; i++) { const a = rnd() * 6.28, rr = 1.3 + rnd() * 1.6; tree(x0 + Math.cos(a) * (A1 + 24) * rr, Math.sin(a) * (B1 + 24) * rr, 1 + rnd(), "_"); }
  if (S.hills) for (let i = 0; i < 6; i++) { const h = new T3.Mesh(new T3.IcosahedronGeometry(1, 1), mat(0x5f8f4c)); h.scale.set(140 + rnd() * 80, 40 + rnd() * 30, 90);
    h.position.set(x0 - 330 + i * 130, -8, -300 - rnd() * 60); sc.add(h); }
  parts.BUILD = [["slab", 0, .06], ["conc", .1, .4], ["back", .1, .4], ["seats", .45, .7], ["crowd", .5, .75], ["facade", .5, .78], ["roof", .66, .9], ["truss", .72, .97],
                 ["upC", .3, .55], ["upS", .55, .75], ["upB", .3, .55], ["wall", .5, .72]];
  parts.cols = [];
  for (let i = 0; i < 48; i++) { const th = TH0 + i / 48 * Math.PI * 2, [x, z] = ring(A1 + 3, B1 + 3, th), h = HT(th) + 5;
    const c = new T3.Mesh(BOX, mat(0xe6e9ee, {metalness: .3, roughness: .4})); c.scale.set(1.1, h, 1.1); c.position.set(x, -h - 1, z); c.userData = {h, i}; c.castShadow = true; g.add(c); parts.cols.push(c); }
  return parts;
}
function setBuild(P, bp, fill, upFrac, lidP) {
  const stage = (a, b) => clamp((bp - a) / (b - a));
  for (const [k, a, b] of P.BUILD) { const m = P[k]; if (!m) continue; let f = stage(a, b);
    if (k === "crowd") f = Math.min(f, fill); if (k === "upS") f = Math.min(f, upFrac);
    const n = m.userData.n; m.visible = f > 0; m.geometry.setDrawRange(0, f >= 1 ? n : Math.floor(f * n / 6) * 6); }
  P.cols.forEach(c => { const f = ss(stage(.04 + c.userData.i / 48 * .28, .1 + c.userData.i / 48 * .28)); c.position.y = -c.userData.h - 1 + f * (c.userData.h + 1); c.visible = f > 0 && f < 1 || (bp < .8 && f >= 1); });
  P.pitch.visible = bp > .55; P.dirt.visible = bp < .75; P.goals.forEach(q => q.visible = bp > .7); P.pitch.scale.set(1, Math.max(.02, ss(stage(.55, .75))), 1);
  P.pyl.forEach((p, i) => p.visible = bp > .6 + i * .03);
  if (P.arch) { const f = stage(.8, 1), n = P.arch.userData.n; P.arch.visible = f > 0; P.arch.geometry.setDrawRange(0, f >= 1 ? n : Math.floor(f * n / 6) * 6); }
  if (P.lid) { P.lid.visible = lidP > 0; P.lid.scale.set(Math.max(.01, lidP), 1, Math.max(.01, lidP)); }
  if (P.annex) P.annex.visible = bp > .5;
}
const ST = SITES.map((S, i) => stadium(S, i * GAP));
bake({_: sc});
// ---------- state over time
function actsAt(t, i) {
  const S = SITES[i]; let bp = S.base === undefined ? 1 : S.base, fill = S.fill === undefined ? 1 : S.fill, up = S.upper ? S.upper.frac : 1, lid = S.lidStart || 0;
  for (const A of ACTS) { if (A.site !== i) continue; const p = ss((t - A.t) / (A.dur || 3));
    if (A.kind === "build" && t >= A.t) bp = lerp(A.from === undefined ? 0 : A.from, A.to === undefined ? 1 : A.to, p);
    if (A.kind === "build" && t < A.t && A.pre !== undefined) bp = A.pre;
    if (A.kind === "fill") fill = t < A.t ? fill : lerp(A.from === undefined ? fill : A.from, A.to, p);
    if (A.kind === "up") up = t < A.t ? up : lerp(up, A.to, p);
    if (A.kind === "roof") lid = t < A.t ? lid : lerp(A.from === undefined ? 0 : A.from, A.to === undefined ? 1 : A.to, p); }
  return [bp, fill, up, lid];
}
const pv = new T3.Vector3(), lv = new T3.Vector3();
function shotAt(t) { let i = 0; while (i + 1 < SHOTS.length && t >= SHOTS[i + 1].t) i++; return i; }
function render(t) {
  const i = shotAt(t), S = SHOTS[i], tEnd = i + 1 < SHOTS.length ? SHOTS[i + 1].t : DUR + .4, span = Math.max(.5, tEnd - S.t);
  const p = ss((t - S.t) / span) * .9 + .1 * (t - S.t) / span, ox = S.site * GAP;
  pv.set(ox + lerp(S.p0[0], S.p1[0], p), lerp(S.p0[1], S.p1[1], p), lerp(S.p0[2], S.p1[2], p));
  lv.set(ox + lerp(S.l0[0], S.l1[0], p), lerp(S.l0[1], S.l1[1], p), lerp(S.l0[2], S.l1[2], p));
  ST.forEach((P, k) => { const [bp, fill, up, lid] = actsAt(t, k); setBuild(P, bp, fill, up, lid);
    P.cranes.forEach((c, j) => { c.visible = (SITES[k].craneAlways || bp < .985); c.userData.jib.rotation.y = j * 2 + t * .35 * (j % 2 ? -1 : 1); }); });
  const nt = S.night ? 1 : 0;
  sc.background.copy(DAY).lerp(DUSK, nt); sc.fog.color.copy(sc.background);
  hemi.intensity = lerp(1.1, .8, nt); sun.intensity = lerp(2.4, .9, nt); r.toneMappingExposure = lerp(1.0, 1.3, nt);
  LAMPS.forEach(m => { if (m) m.material.emissiveIntensity = nt * 1.2; });
  sun.position.set(ox + 120, 220, 90); sun.target.position.set(ox, 0, 0); sun.target.updateMatrixWorld();
  cam.position.copy(pv); cam.lookAt(lv); r.render(sc, cam);
}
const o = {t: 0};
tl.fromTo(o, {t: 0}, {t: DUR + .4, duration: DUR + .4, ease: "none", onUpdate: () => render(o.t)}, 0);
render(0);
"""


def art_w3d_tour(cx, b, P):
    shots = b["shots"]
    st = _times(cx, b, shots)
    SH = [dict(t=t, site=s.get("site", 0), p0=s["p0"], p1=s.get("p1", s["p0"]), l0=s.get("l0", [0, 4, 0]), l1=s.get("l1", s.get("l0", [0, 4, 0])),
               night=s.get("night", 0)) for t, s in zip(st, shots)]
    acts = [dict(a, t=float(a["w"]) if isinstance(a["w"], (int, float)) else float(T(cx, {"w": a["w"]}, "w", 0))) for a in b.get("acts", [])]
    for a in acts:
        a.pop("w", None)
    html, js = _overlays(cx, b, P, shots, st)
    tour = (TOUR_JS.replace("__SHOTS__", json.dumps(SH)).replace("__ACTS__", json.dumps(acts)).replace("__SITES__", json.dumps(b["sites"]))
            .replace("__DUR__", f"{cx.dur:.3f}").replace("__GAP__", str(GAP)).replace("__CV__", P("cv")))
    js += "(function () {\nif (!window.THREE) return;\n" + JS_KIT + tour + "\n})();\n"
    cues = [(0.0, "boom")] + [(t, "whoosh") for t in st[1:]] + [(a["t"], "thud") for a in acts if a.get("kind") == "build"]
    return html, js, cues
