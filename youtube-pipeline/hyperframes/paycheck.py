"""'How much does a ___ make?' kit, in the flat-illustration paycheck style.

Every scene: a flat illustrated world (sky mood, stadium, pitch, crowd silhouettes), one recurring character,
a header with a small section label, a persistent pay pill and word-timed headline lines.
"""
import math

from football import _q, T
from scenes import shake

GOLD = "#e8b25a"
MOODS = {
    "dusk": ("#232a4a", "#b8612e", "#f0a35c"),
    "day": ("#3c5a8c", "#8fb0d6", "#e9eef7"),
    "night": ("#05070f", "#141b33", "#2a3557"),
    "red": ("#2a0608", "#8a1418", "#d0352f"),
    "tv": ("#0a0c12", "#161a24", "#262c3a"),
}


# ------------------------------------------------------------------ world
FX = [False]   # story key fx=True: premium render layers on the night stadium (set per scene by paycheck6._kit_wrap)


def _r(k, a, b):
    return a + (b - a) * (((k * 9301 + 49297) % 233280) / 233280.0)


def fx_sky(P):
    """HDRI-style night sky: deep gradient, stars, soft cloud banks, warm light spill over the stands."""
    stars = "".join(f'<div style="position:absolute;left:{_r(k, 0, 1080):.0f}px;top:{_r(k + 7, 0, 760):.0f}px;width:{2 + k % 3}px;height:{2 + k % 3}px;border-radius:50%;'
                    f'background:#fff;opacity:{_r(k + 3, .15, .7):.2f}"></div>' for k in range(70))
    clouds = "".join(f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;border-radius:50%;background:rgba(120,135,190,.16);filter:blur(30px)"></div>'
                     for x, y, w, h in ((-120, 120, 640, 140), (520, 60, 700, 160), (180, 380, 760, 120), (-80, 620, 520, 110), (640, 560, 560, 130)))
    return (f'<div style="position:absolute;left:-60px;right:-60px;top:-60px;height:1000px;background:linear-gradient(180deg,#02040c 0%,#091230 38%,#17234d 66%,#3a3866 84%,#5a4568 100%)">'
            f'<div style="position:absolute;inset:0;left:60px">{stars}{clouds}</div></div>'
            f'<div style="position:absolute;left:-60px;right:-60px;top:640px;height:300px;background:radial-gradient(ellipse at 50% 100%,rgba(255,214,160,.28),rgba(255,214,160,0) 70%)"></div>')


def fx_layers(P):
    """Over the stands + pitch: procedural crowd/grass noise, normal-map relief, wet roughness sheen, ambient occlusion,
    floodlight volumetric cones + bloom, planar reflections of the lamps in the wet pitch, then a vignette."""
    f = lambda n: P("fx" + n)
    defs = (f'<svg width="0" height="0" style="position:absolute"><defs>'
            f'<filter id="{f("cr")}" x="0" y="0" width="100%" height="100%"><feTurbulence type="turbulence" baseFrequency=".38" numOctaves="1" seed="11"/>'
            f'<feColorMatrix type="saturate" values="2"/><feComponentTransfer><feFuncA type="linear" slope="0" intercept="1"/></feComponentTransfer></filter>'
            f'<filter id="{f("gr")}" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".85 .3" numOctaves="2" seed="3"/>'
            f'<feColorMatrix values="0 0 0 0 .12  0 0 0 0 .42  0 0 0 0 .1  0 0 0 1.5 -.4"/></filter>'
            f'<filter id="{f("nm")}" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".12 .6" numOctaves="2" seed="5" result="n"/>'
            f'<feDiffuseLighting in="n" surfaceScale="2.5" lighting-color="#fff"><feDistantLight azimuth="250" elevation="55"/></feDiffuseLighting></filter>'
            f'<filter id="{f("rg")}" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".03 .12" numOctaves="2" seed="7" result="n"/>'
            f'<feSpecularLighting in="n" surfaceScale="4" specularConstant="1.1" specularExponent="18" lighting-color="#d8ecff"><fePointLight x="540" y="-300" z="420"/></feSpecularLighting></filter>'
            f'</defs></svg>')
    rect = lambda top, h, fl, op, bl="normal": (f'<svg style="position:absolute;left:-60px;top:{top}px;mix-blend-mode:{bl};opacity:{op}" width="1200" height="{h}">'
                                                f'<rect width="1200" height="{h}" filter="url(#{fl})"/></svg>')
    crowd = rect(906, 274, f("cr"), .28)
    flashes = "".join(f'<div style="position:absolute;left:{_r(k, 0, 1080):.0f}px;top:{_r(k + 5, 915, 1170):.0f}px;width:5px;height:5px;border-radius:50%;background:#fff;'
                      f'box-shadow:0 0 10px 3px rgba(255,255,255,.6);opacity:{_r(k + 1, .4, .95):.2f}"></div>' for k in range(16))
    ao = ('<div style="position:absolute;left:-60px;right:-60px;top:900px;height:70px;background:linear-gradient(180deg,rgba(0,0,0,.7),rgba(0,0,0,0))"></div>'
          '<div style="position:absolute;left:-60px;right:-60px;top:1150px;height:50px;background:linear-gradient(0deg,rgba(0,0,0,.55),rgba(0,0,0,0))"></div>'
          '<div style="position:absolute;left:-60px;right:-60px;top:1200px;height:110px;background:linear-gradient(180deg,rgba(0,0,0,.55),rgba(0,0,0,0))"></div>')
    pitch = (rect(1200, 780, f("gr"), .5) + rect(1200, 780, f("nm"), .22, "multiply") + rect(1200, 780, f("rg"), .2, "screen"))
    refl = "".join(f'<div style="position:absolute;left:{x - 40}px;top:1215px;width:80px;height:560px;background:linear-gradient(180deg,rgba(255,246,220,.55),rgba(255,246,220,0));'
                   f'filter:blur(14px);mix-blend-mode:screen"></div>' for x in (70, 1010))
    cone = lambda pts: (f'<div style="position:absolute;inset:0;filter:blur(16px);mix-blend-mode:screen;opacity:.75"><div style="position:absolute;inset:0;clip-path:polygon({pts});'
                        f'background:linear-gradient(180deg,rgba(255,246,215,.42),rgba(255,246,215,.02))"></div></div>')
    vol = (f'<div id="{P("fxvl")}" style="position:absolute;inset:0">' + cone("30px 575px,110px 575px,700px 1920px,170px 1920px") + cone("970px 575px,1050px 575px,910px 1920px,380px 1920px") + '</div>'
           + "".join(f'<div style="position:absolute;left:{x - 170}px;top:{410}px;width:340px;height:340px;border-radius:50%;background:radial-gradient(circle,rgba(255,250,232,.75),rgba(255,236,200,.18) 30%,rgba(255,236,200,0) 64%);mix-blend-mode:screen"></div>' for x in (70, 1010)))
    grade = ('<div style="position:absolute;inset:-60px;background:linear-gradient(180deg,rgba(0,80,130,.18),rgba(0,0,0,0) 45%,rgba(255,140,60,.10));mix-blend-mode:soft-light"></div>'
             '<div style="position:absolute;inset:-60px;background:radial-gradient(ellipse at 50% 50%,rgba(0,0,0,0) 50%,rgba(0,0,0,.55))"></div>')
    return defs + crowd + flashes + ao + pitch + refl + vol + grade


def world(P, mood="dusk", stadium=True, pitch=True):
    top, mid, low = MOODS[mood]
    out = [f'<div id="{P("sky")}" style="position:absolute;inset:-60px;background:linear-gradient(180deg,{top} 0%,{mid} 55%,{low} 75%)"></div>']
    fx = FX[0] and mood == "night"
    if fx:
        out.append(fx_sky(P))
    if stadium:
        lights = "".join(f'<div style="position:absolute;left:{x}px;top:{y}px;width:220px;height:220px;border-radius:50%;'
                         f'background:radial-gradient(circle,rgba(255,250,235,.95) 0 7%,rgba(255,230,190,.35) 16%,rgba(255,220,170,0) 60%)"></div>'
                         f'<div style="position:absolute;left:{x + 104}px;top:{y + 110}px;width:12px;height:{560 - y}px;background:#11131c"></div>'
                         for x, y in ((-40, 470), (900, 470)))
        stands = ('<div style="position:absolute;left:-40px;right:-40px;top:780px;height:420px;background:#141826;'
                  'clip-path:polygon(0 30%,100% 30%,100% 100%,0 100%)"></div>'
                  '<div style="position:absolute;left:-40px;right:-40px;top:900px;height:300px;'
                  'background:radial-gradient(circle,rgba(255,255,255,.22) 0 2px,rgba(0,0,0,0) 3px) 0 0/26px 22px,#1b2032"></div>'
                  '<div style="position:absolute;left:-40px;right:-40px;top:880px;height:22px;background:#0d1019"></div>')
        out.append(lights + stands)
    if pitch:
        out.append('<div style="position:absolute;left:-60px;right:-60px;top:1190px;bottom:-60px;'
                   'background:repeating-linear-gradient(90deg,#2f6b3a 0 140px,#2a6234 140px 280px)"></div>'
                   '<div style="position:absolute;left:-60px;right:-60px;top:1190px;height:10px;background:rgba(255,255,255,.75)"></div>'
                   '<div style="position:absolute;left:-60px;right:-60px;top:1190px;bottom:-60px;background:linear-gradient(180deg,rgba(0,0,0,0),rgba(0,0,0,.65))"></div>')
    if fx and stadium and pitch:
        return '<div style="position:absolute;inset:0;filter:contrast(1.08) saturate(1.18)">' + "".join(out) + fx_layers(P) + '</div>'
    return "".join(out)


def crowd(P, y=1260, n=13, raised=(), color="#07080d", seed=3):
    figs = []
    for k in range(n):
        x = -40 + k * 92 + ((k * 37 + seed) % 30)
        h = 210 + ((k * 53 + seed) % 70)
        arm = (f'<div style="position:absolute;left:{58 if k % 2 else -14}px;top:-60px;width:22px;height:110px;border-radius:11px;background:{color};'
               f'transform:rotate({18 if k % 2 else -18}deg)"></div>') if k in raised else ""
        figs.append(f'<div id="{P(f"cr{k}")}" style="position:absolute;left:{x}px;top:{y + 300 - h}px;width:90px;height:{h}px">'
                    f'<div style="position:absolute;left:20px;top:0;width:50px;height:50px;border-radius:50%;background:{color}"></div>'
                    f'<div style="position:absolute;left:0;top:44px;width:90px;bottom:0;border-radius:40px 40px 0 0;background:{color}"></div>{arm}</div>')
    return "".join(figs)


def crowd_js(P, n=13, dur=3.0, amp=10):
    return "".join(f'tl.fromTo("#{P(f"cr{k}")}", {{y: 0}}, {{y: -{amp + (k % 3) * 4}, duration: {.32 + (k % 4) * .05:.2f}, yoyo: true, '
                   f'repeat: {max(int(dur / (.32 + (k % 4) * .05)), 1)}, ease: "sine.inOut"}}, {(k % 5) * .07:.2f});' for k in range(n))


# ------------------------------------------------------------------ the referee
_KIND = ["ref"]
_KIT = [("#c8102e", "#f4f4f4", "10")]


def referee(P, x=390, y=640, scale=1.0, pose="stand", card="#e8343a"):
    """Flat front-facing referee (black kit). pose: stand | whistle | card | run. Returns html; parts have ids for animation.
    When the story sets figure="manager" the same body is drawn as a suited manager (trousers, jacket, shirt and tie)."""
    if _KIND[0] == "manager":
        return _manager(P, x, y, scale, pose)
    if _KIND[0] == "player":
        _KIND[0] = "ref"
        svg = referee(P, x, y, scale, "stand" if pose == "card" else pose)
        _KIND[0] = "player"
        kit, sh, num = _KIT[0]
        svg = (svg.replace('fill="#1b1b1b"', f'fill="{kit}"').replace('fill="#151515"', f'fill="{sh}"')
               .replace('<rect x="72" y="330" width="34" height="80" rx="10" fill="#111"/>', f'<rect x="72" y="330" width="34" height="80" rx="10" fill="{kit}"/>')
               .replace('<rect x="114" y="330" width="34" height="80" rx="10" fill="#111"/>', f'<rect x="114" y="330" width="34" height="80" rx="10" fill="{kit}"/>')
               .replace('<path d="M90 120 L110 146 L130 120" fill="none" stroke="#e8343a" stroke-width="6"/>', '<path d="M90 120 L110 140 L130 120" fill="none" stroke="#fff" stroke-width="7"/>')
               .replace('<rect x="76" y="150" width="20" height="14" rx="3" fill="#2e2e2e"/>', f'<text x="110" y="222" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="58" fill="#fff">{num}</text>')
               .replace('<rect x="96" y="96" width="18" height="10" rx="4" fill="#c9ced8"/>', ''))
        return svg
    armR = {"stand": 8, "whistle": -150, "card": -172, "run": 14}[pose]
    armL = {"stand": -8, "whistle": 8, "card": -8, "run": -14}[pose]
    card_el = (f'<rect x="-14" y="118" width="40" height="58" rx="5" fill="{card}"/>' if pose == "card" else "")
    whistle = ('<rect x="96" y="96" width="18" height="10" rx="4" fill="#c9ced8"/>' if pose == "whistle" else "")
    return (f'<svg id="{P("ref")}" width="{300 * scale:.0f}" height="{600 * scale:.0f}" viewBox="0 0 220 440" '
            f'style="position:absolute;left:{x}px;top:{y}px;overflow:visible">'
            f'<ellipse cx="110" cy="432" rx="80" ry="12" fill="rgba(0,0,0,.35)"/>'
            f'<g id="{P("legL")}" style="transform-origin:90px 260px"><rect x="74" y="250" width="30" height="150" rx="12" fill="#e0b08a"/>'
            f'<rect x="72" y="330" width="34" height="80" rx="10" fill="#111"/><rect x="66" y="400" width="44" height="22" rx="9" fill="#0a0a0a"/></g>'
            f'<g id="{P("legR")}" style="transform-origin:130px 260px"><rect x="116" y="250" width="30" height="150" rx="12" fill="#e0b08a"/>'
            f'<rect x="114" y="330" width="34" height="80" rx="10" fill="#111"/><rect x="110" y="400" width="44" height="22" rx="9" fill="#0a0a0a"/></g>'
            f'<rect x="66" y="236" width="88" height="58" rx="14" fill="#151515"/>'
            f'<rect x="58" y="120" width="104" height="130" rx="30" fill="#1b1b1b"/>'
            f'<path d="M90 120 L110 146 L130 120" fill="none" stroke="#e8343a" stroke-width="6"/>'
            f'<rect x="76" y="150" width="20" height="14" rx="3" fill="#2e2e2e"/>'
            f'<g id="{P("armL")}" style="transform-origin:66px 136px;transform:rotate({armL}deg)"><rect x="40" y="128" width="28" height="104" rx="14" fill="#1b1b1b"/>'
            f'<circle cx="54" cy="238" r="14" fill="#e0b08a"/></g>'
            f'<g id="{P("armR")}" style="transform-origin:154px 136px;transform:rotate({armR}deg)"><rect x="152" y="128" width="28" height="104" rx="14" fill="#1b1b1b"/>'
            f'<circle cx="166" cy="238" r="14" fill="#e0b08a"/><g transform="translate(152 0)">{card_el}</g></g>'
            f'<rect x="98" y="96" width="24" height="30" rx="8" fill="#d9a57e"/>'
            f'<circle cx="110" cy="74" r="40" fill="#e0b08a"/>'
            f'<path d="M72 66 Q74 30 110 30 Q148 30 148 66 Q138 48 110 48 Q84 48 72 66 Z" fill="#2b1d14"/>'
            f'<circle cx="96" cy="78" r="4.5" fill="#1a1a1a"/><circle cx="124" cy="78" r="4.5" fill="#1a1a1a"/>'
            f'<path d="M98 96 Q110 102 122 96" fill="none" stroke="#7a4a35" stroke-width="4" stroke-linecap="round"/>{whistle}</svg>')


def _manager(P, x, y, scale, pose):
    armR = {"stand": 8, "whistle": -150, "card": -150, "run": 14}[pose]
    armL = {"stand": -8, "whistle": 8, "card": -8, "run": -14}[pose]
    J, T_ = "#1f2a44", "#161d30"
    return (f'<svg id="{P("ref")}" width="{300 * scale:.0f}" height="{600 * scale:.0f}" viewBox="0 0 220 440" '
            f'style="position:absolute;left:{x}px;top:{y}px;overflow:visible">'
            f'<ellipse cx="110" cy="432" rx="80" ry="12" fill="rgba(0,0,0,.35)"/>'
            f'<g id="{P("legL")}" style="transform-origin:90px 260px"><rect x="72" y="240" width="34" height="170" rx="10" fill="{T_}"/>'
            f'<rect x="64" y="400" width="46" height="22" rx="9" fill="#0a0a0a"/></g>'
            f'<g id="{P("legR")}" style="transform-origin:130px 260px"><rect x="114" y="240" width="34" height="170" rx="10" fill="{T_}"/>'
            f'<rect x="110" y="400" width="46" height="22" rx="9" fill="#0a0a0a"/></g>'
            f'<rect x="58" y="120" width="104" height="146" rx="28" fill="{J}"/>'
            f'<path d="M90 120 L110 170 L130 120 Z" fill="#f4f1ea"/><path d="M106 128 L114 128 L117 168 L110 178 L103 168 Z" fill="#c8102e"/>'
            f'<path d="M90 120 L104 176 L82 150 Z M130 120 L116 176 L138 150 Z" fill="#2c3a5c"/>'
            f'<g id="{P("armL")}" style="transform-origin:66px 136px;transform:rotate({armL}deg)"><rect x="40" y="128" width="28" height="104" rx="14" fill="{J}"/>'
            f'<circle cx="54" cy="238" r="14" fill="#e0b08a"/></g>'
            f'<g id="{P("armR")}" style="transform-origin:154px 136px;transform:rotate({armR}deg)"><rect x="152" y="128" width="28" height="104" rx="14" fill="{J}"/>'
            f'<circle cx="166" cy="238" r="14" fill="#e0b08a"/></g>'
            f'<rect x="98" y="96" width="24" height="30" rx="8" fill="#d9a57e"/>'
            f'<circle cx="110" cy="74" r="40" fill="#e0b08a"/>'
            f'<path d="M72 66 Q74 30 110 30 Q148 30 148 66 Q138 48 110 48 Q84 48 72 66 Z" fill="#2b1d14"/>'
            f'<circle cx="96" cy="78" r="4.5" fill="#1a1a1a"/><circle cx="124" cy="78" r="4.5" fill="#1a1a1a"/>'
            f'<path d="M98 96 Q110 102 122 96" fill="none" stroke="#7a4a35" stroke-width="4" stroke-linecap="round"/></svg>')


def tactics_board(P, x, y, w=460, h=330):
    """Green tactics board on a stand with magnets that keep shuffling and an arrow that keeps redrawing."""
    mags = [("#e8343a", .22, .30), ("#e8343a", .22, .70), ("#e8343a", .50, .50), ("#e8343a", .72, .28), ("#e8343a", .72, .72),
            ("#3d7be0", .40, .22), ("#3d7be0", .40, .78), ("#3d7be0", .62, .50)]
    out = [f'<div style="position:absolute;left:{x + w / 2 - 8:.0f}px;top:{y + h}px;width:16px;height:150px;background:#2a2f3d"></div>'
           f'<div style="position:absolute;left:{x + w / 2 - 90:.0f}px;top:{y + h + 140}px;width:180px;height:14px;border-radius:7px;background:#2a2f3d"></div>'
           f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;border-radius:16px;background:#2f8a4a;border:10px solid #e6e8ee;'
           f'box-shadow:0 20px 40px rgba(0,0,0,.5);overflow:hidden">'
           f'<div style="position:absolute;left:50%;top:0;bottom:0;width:4px;margin-left:-2px;background:rgba(255,255,255,.7)"></div>'
           f'<div style="position:absolute;left:50%;top:50%;width:90px;height:90px;margin:-45px;border:4px solid rgba(255,255,255,.7);border-radius:50%"></div>'
           f'<div style="position:absolute;left:0;top:30%;width:60px;height:40%;border:4px solid rgba(255,255,255,.7);border-left:none"></div>'
           f'<div style="position:absolute;right:0;top:30%;width:60px;height:40%;border:4px solid rgba(255,255,255,.7);border-right:none"></div>'
           f'<svg viewBox="0 0 {w} {h}" style="position:absolute;inset:0;width:100%;height:100%"><path id="{P("arr")}" d="M{w*.22:.0f} {h*.7:.0f} Q{w*.45:.0f} {h*.95:.0f} {w*.7:.0f} {h*.45:.0f}" '
           f'fill="none" stroke="#fff59d" stroke-width="7" stroke-linecap="round" stroke-dasharray="400" stroke-dashoffset="400"/>'
           f'<path id="{P("arh")}" d="M{w*.7 - 18:.0f} {h*.45 + 4:.0f} L{w*.7:.0f} {h*.45:.0f} L{w*.7 - 6:.0f} {h*.45 + 20:.0f}" fill="none" stroke="#fff59d" stroke-width="7" stroke-linecap="round"/></svg>']
    for k, (c, fx, fy) in enumerate(mags):
        out.append(f'<div id="{P(f"mg{k}")}" style="position:absolute;left:{w * fx - 17:.0f}px;top:{h * fy - 17:.0f}px;width:34px;height:34px;border-radius:50%;background:{c};'
                   f'border:4px solid #fff;box-shadow:0 4px 8px rgba(0,0,0,.4)"></div>')
    out.append('</div>')
    return "".join(out)


def tactics_js(P, dur):
    js = [f'tl.fromTo("#{P("arr")}", {{strokeDashoffset: 400}}, {{strokeDashoffset: 0, duration: .9, ease: "power2.out", repeat: {max(1, int(dur / 1.4))}, repeatDelay: .5}}, .1);']
    moves = [(40, -20), (-30, 30), (50, 10), (-40, -30), (30, 40), (-50, 20), (40, -40), (-30, -20)]
    for k, (dx, dy) in enumerate(moves):
        js.append(f'tl.fromTo("#{P(f"mg{k}")}", {{x: 0, y: 0}}, {{x: {dx}, y: {dy}, duration: {.6 + (k % 3) * .2:.1f}, ease: "sine.inOut", yoyo: true, '
                  f'repeat: {max(1, int(dur / (.6 + (k % 3) * .2)))}}}, {(k % 4) * .1:.1f});')
    return "".join(js)


def idle_js(P, dur):
    """Keeps the figure alive: a gentle bob and a gesturing arm."""
    if _KIND[0] != "manager":
        return ""
    return (f'tl.fromTo("#{P("ref")}", {{y: 0}}, {{y: -10, duration: .55, ease: "sine.inOut", yoyo: true, repeat: {max(1, int(dur / .55))}}}, 0);'
            f'tl.fromTo("#{P("ref")}", {{rotation: -2}}, {{rotation: 2, duration: .7, ease: "sine.inOut", yoyo: true, repeat: {max(1, int(dur / .7))}, transformOrigin: "50% 100%"}}, 0);')


def run_js(P, t0, dur, step=.13):
    js = []
    n = max(int(dur / step), 1)
    for i in range(n):
        a = 16 if i % 2 == 0 else -16
        t = t0 + i * step
        js.append(f'tl.set("#{P("legL")}", {{rotation: {a}, transformOrigin: "50% 0%"}}, {t:.2f});tl.set("#{P("legR")}", {{rotation: {-a}, transformOrigin: "50% 0%"}}, {t:.2f});'
                  f'tl.set("#{P("ref")}", {{y: {-8 if i % 2 else 0}}}, {t:.2f});')
    return "".join(js)


# ------------------------------------------------------------------ header
def header(cx, b, P):
    """Section label + pay pill + headline lines [(text, word|time, colour)]. Lines replace each other unless stack=True."""
    st = cx.story
    out = []
    if b.get("label"):
        out.append(f'<div style="position:absolute;left:0;right:0;top:300px;text-align:center;font:800 26px Montserrat;letter-spacing:.32em;color:rgba(255,255,255,.65)">{b["label"]}</div>')
    if st.get("pay") and not b.get("no_pill"):
        out.append(f'<div style="position:absolute;left:0;right:0;top:340px;text-align:center"><span style="display:inline-block;padding:6px 22px;border-radius:30px;'
                   f'border:3px solid {GOLD};background:rgba(0,0,0,.35);font:800 28px Montserrat;letter-spacing:.08em;color:{GOLD}">{st["pay"]}</span></div>')
    js = []
    lines = b.get("heads", [])
    stack = b.get("stack", False)
    for k, (txt, w, col) in enumerate(lines):
        hid = P(f"hd{k}")
        top = 410 + (k * 96 if stack else 0)
        size = b.get("head_size", 78)
        out.append(f'<div id="{hid}" style="position:absolute;left:40px;right:40px;top:{top}px;text-align:center;font:900 {size}px Montserrat;'
                   f'line-height:1.05;letter-spacing:.01em;text-transform:uppercase;color:{col or "#fff"};text-shadow:0 6px 24px rgba(0,0,0,.55)">{txt}</div>')
        t = (cx.t(w) if isinstance(w, str) else w)
        js.append(f'tl.set("#{hid}", {{opacity: 0}}, 0);tl.fromTo("#{hid}", {{opacity: 0, y: 26, scale: 1.08}}, {{opacity: 1, y: 0, scale: 1, duration: .28, ease: "expo.out"}}, {t:.2f});')
        if not stack and k + 1 < len(lines):
            nxt = lines[k + 1][1]
            tn = cx.t(nxt) if isinstance(nxt, str) else nxt
            js.append(f'tl.to("#{hid}", {{opacity: 0, y: -20, duration: .15}}, {tn - .05:.2f});')
    if st.get("brand_late"):
        from paycheck2 import brand_late
        bh, bj = brand_late(cx, P, b.get("brand_t", 0))
        out.append(bh); js.append(bj)
    if st.get("live_label") and not b.get("no_live"):
        from paycheck2 import live
        lh, lj = live(cx, P)
        out.append(lh); js.append(lj)
    return "".join(out), "".join(js)


def snow(P, dur, n=36):
    html, js = [], []
    for k in range(n):
        x, sz = (k * 137) % 1080, 6 + (k * 7) % 10
        fid = P(f"sn{k}")
        html.append(f'<div id="{fid}" style="position:absolute;left:{x}px;top:-40px;width:{sz}px;height:{sz}px;border-radius:50%;background:rgba(255,255,255,.85)"></div>')
        d = 3.2 + (k % 5) * .6
        js.append(f'tl.fromTo("#{fid}", {{y: {-(k * 211) % 1900}, x: 0}}, {{y: 2000, x: {(-1) ** k * 60}, duration: {d:.1f}, ease: "none", repeat: {max(1, int(dur / d) + 1)}}}, 0);')
    return "".join(html), "".join(js)


def _scene(cx, b, P, body_html, body_js, cues, mood="dusk", stadium=True, pitch=True):
    if cx.story.get("snow"):
        sh, sj = snow(P, cx.dur)
        body_html += sh; body_js += sj
    h, hj = header(cx, b, P)
    html = f'<div id="{P("all")}" style="position:absolute;inset:0">{world(P, mood, stadium, pitch)}{body_html}</div>{h}'
    js = (f'tl.fromTo("#{P("all")}", {{scale: {b.get("z0", 1.0)}}}, {{scale: {b.get("z1", 1.06)}, duration: {cx.dur + .3:.2f}, ease: "none"}}, 0);' + body_js + hj
          + (idle_js(P, cx.dur) if f'id="{P("ref")}"' in body_html and b.get("art") != "pc_run" else ""))
    return html, js, cues


# ------------------------------------------------------------------ scenes
def art_pc_hook(cx, b, P):
    """Question + spinning pay counter + referee in the stadium."""
    pal = cx.pal
    tgt = b["amount"]
    board = b.get("board")
    ref = referee(P, 110 if board else 390, 700, 1.0, b.get("pose", "stand"))
    q = (f'<div style="position:absolute;left:40px;right:40px;top:{b.get("q_top", 300)}px;text-align:center;font:900 {b.get("q_size", 52)}px Montserrat;line-height:1.1;color:#fff;'
         f'text-transform:uppercase;text-shadow:0 6px 24px rgba(0,0,0,.6)">{b["question"]}</div>'
         f'<div id="{P("n")}" style="position:absolute;left:0;right:0;top:420px;text-align:center;font:900 150px Montserrat;letter-spacing:.01em;color:{GOLD};'
         f'text-shadow:0 8px 30px rgba(0,0,0,.6)">£0</div>'
         f'<div id="{P("sub")}" style="position:absolute;left:0;right:0;top:590px;text-align:center;font:900 56px Montserrat;color:#fff">{b.get("sub", "A YEAR")}</div>')
    body = (tactics_board(P, 520, 760) if board else "") + crowd(P, 1290, raised=(2, 7, 10)) + ref
    tn = T(cx, b, "w_num", 0)
    cnt = b.get("count", .8)
    js = (f'tl.set("#{P("n")}", {{opacity: 0}}, 0);'
          f'tl.fromTo("#{P("n")}", {{opacity: 0, scale: 2.2, filter: "blur(18px)"}}, {{opacity: 1, scale: 1, filter: "blur(0px)", duration: .35, ease: "back.out(2)"}}, {tn:.2f});'
          f'(function(){{ const o = {{v: {tgt * .4:.0f}}}, el = document.querySelector("#{P("n")}"); '
          f'const f = (v) => "£" + Math.round(v).toLocaleString("en-GB"); el.textContent = f(o.v); '
          f'tl.fromTo(o, {{v: {tgt * .4:.0f}}}, {{v: {tgt}, duration: {cnt}, ease: "power3.out", onUpdate: () => {{ el.textContent = f(o.v); }} }}, {tn:.2f}); }})();'
          f'tl.set("#{P("sub")}", {{opacity: 0}}, 0);tl.fromTo("#{P("sub")}", {{opacity: 0, y: 20}}, {{opacity: 1, y: 0, duration: .25}}, {T(cx, b, "w_sub", tn + cnt):.2f});'
          + shake(cx, tn + .1, 12) + crowd_js(P, dur=cx.dur) + (tactics_js(P, cx.dur) if board else "") + idle_js(P, cx.dur))
    html = f'<div id="{P("all")}" style="position:absolute;inset:0">{world(P, b.get("mood", "dusk"))}{body}</div>{q}'
    js = f'tl.fromTo("#{P("all")}", {{scale: 1}}, {{scale: 1.06, duration: {cx.dur + .3:.2f}, ease: "none"}}, 0);' + js
    return html, js, [(tn, "boom"), (tn + .05, "coin")]


def art_pc_ref(cx, b, P):
    """Referee in the stadium with a pose, optional crowd, optional whistle burst at w_whistle."""
    ref = referee(P, b.get("x", 390), b.get("y", 700), b.get("scale", 1.0), b.get("pose", "stand"))
    body = (crowd(P, 1290, raised=b.get("raised", ())) if b.get("crowd", True) else "") + ref
    js = crowd_js(P, dur=cx.dur) if b.get("crowd", True) else ""
    cues = []
    if b.get("w_whistle"):
        tw = T(cx, b, "w_whistle", .5)
        body += "".join(f'<div id="{P(f"w{k}")}" style="position:absolute;left:{548 + 40 * math.cos(a):.0f}px;top:{790 + 40 * math.sin(a):.0f}px;width:60px;height:10px;'
                        f'border-radius:5px;background:#fff;transform:rotate({math.degrees(a):.0f}deg)"></div>'
                        for k, a in enumerate((-2.4, -1.9, -1.4)))
        js += "".join(f'tl.set("#{P(f"w{k}")}", {{opacity: 0}}, 0);tl.fromTo("#{P(f"w{k}")}", {{opacity: 1, scale: .4}}, {{opacity: 0, scale: 1.6, duration: .5}}, {tw:.2f});' for k in range(3))
        cues.append((tw, "pop"))
    return _scene(cx, b, P, body, js, cues, b.get("mood", "dusk"))


def art_pc_pay(cx, b, P):
    """Pay build-up: stacked bars (basic, match fees) filling to the total. b: parts=[(label, value, word)], total."""
    parts, total = b["parts"], b["total"]
    ref = referee(P, 820, 820, .68, "stand")
    out, js = [], []
    x0, w, base = 120, 300, 1170
    acc = 0
    for k, (lab, val, word) in enumerate(parts):
        h = 560 * val / total
        col = [GOLD, "#f08a4b", "#e85d75"][k % 3]
        bid = P(f"b{k}")
        out.append(f'<div id="{bid}" style="position:absolute;left:{x0}px;top:{base - (acc + h):.0f}px;width:{w}px;height:{h:.0f}px;background:{col};border-radius:{"14px 14px 0 0" if k == len(parts) - 1 else "0"};'
                   f'transform-origin:50% 100%"><div style="position:absolute;left:{w + 20}px;top:{h / 2 - 34:.0f}px;white-space:nowrap;font:900 38px Montserrat;color:#fff">{lab}'
                   f'<div style="font:800 30px Montserrat;color:{col}">£{val:,.0f}</div></div></div>')
        t = cx.t(word) if isinstance(word, str) else word
        js.append(f'tl.set("#{bid}", {{opacity: 0}}, 0);tl.fromTo("#{bid}", {{opacity: 1, scaleY: 0}}, {{opacity: 1, scaleY: 1, duration: .45, ease: "expo.out"}}, {t:.2f});')
        acc += h
    body = "".join(out) + ref
    return _scene(cx, b, P, body, "".join(js), [(cx.t(p[2]) if isinstance(p[2], str) else p[2], "coin") for p in parts], b.get("mood", "dusk"), pitch=True)


def art_pc_run(cx, b, P):
    """Figure running across the pitch with a distance counter. match=True adds a ball at his feet and chasing opponents."""
    ref = referee(P, -260, 720, .9, "run")
    km = b.get("km", 11)
    dist = (f'<div id="{P("km")}" style="position:absolute;left:0;right:0;top:{b.get("km_top", 1150)}px;text-align:center;font:900 120px Montserrat;color:#fff;'
            f'text-shadow:0 6px 24px rgba(0,0,0,.6);{"display:none" if b.get("no_km") else ""}">0.0 KM</div>')
    mover = P("ref")
    extra_js = ""
    if b.get("match"):
        ops = []
        keep = _KIT[0]
        for k, (dx, dy, sc, kit) in enumerate([(290, -40, .78, ("#1d4fa8", "#ffffff", "4")), (560, -10, .74, ("#1d4fa8", "#ffffff", "8")),
                                               (-270, -50, .76, keep[:2] + ("7",))]):
            Q = (lambda kk: (lambda key: P(f"o{kk}{key}")))(k)
            _KIT[0] = kit
            ops.append(referee(Q, -260 + dx, 720 + dy + int(540 * (.9 - sc)), sc, "run"))
            extra_js += run_js(Q, (k + 1) * .06, cx.dur, step=.14 + k * .01)
        _KIT[0] = keep
        ball = (f'<div id="{P("ball")}" style="position:absolute;left:10px;top:1196px;width:62px;height:62px;border-radius:50%;'
                f'background:radial-gradient(circle at 35% 30%,#fff,#d9dde5);border:4px solid #1b1b22;display:flex;align-items:center;justify-content:center;font:900 44px Montserrat">⚽</div>')
        ref = f'<div id="{P("grp")}" style="position:absolute;inset:0">{"".join(ops)}{ref}{ball}</div>'
        mover = P("grp")
        extra_js += (f'tl.fromTo("#{P("ball")}", {{rotation: 0}}, {{rotation: {int(cx.dur * 360)}, duration: {cx.dur:.2f}, ease: "none"}}, 0);'
                     f'tl.fromTo("#{P("ball")}", {{x: 0, y: 0}}, {{x: 40, y: -26, duration: .26, ease: "sine.out", yoyo: true, repeat: {max(1, int(cx.dur / .26))}}}, 0);')
    js = (f'tl.fromTo("#{mover}", {{x: {b.get("x_from", 0)}}}, {{x: {b.get("x_to", 1500)}, duration: {cx.dur:.2f}, ease: "none"}}, 0);' + run_js(P, 0, cx.dur) + extra_js +
          f'(function(){{ const o = {{v: 0}}, el = document.querySelector("#{P("km")}"); '
          f'tl.fromTo(o, {{v: 0}}, {{v: {km}, duration: {max(T(cx, b, "w_km", cx.dur * .5), .5):.2f}, ease: "power2.out", onUpdate: () => {{ el.textContent = o.v.toFixed(1) + " KM"; }} }}, 0); }})();')
    return _scene(cx, b, P, ref + dist, js, [(0.05, "whoosh")], b.get("mood", "day"))


def art_pc_crowd(cx, b, P):
    """Angry crowd filling the frame, referee small and alone."""
    ref = referee(P, 430, 860, .62, b.get("pose", "stand"))
    body = ref + crowd(P, 1180, n=13, raised=tuple(range(0, 13, 2)), seed=7) + crowd(P, 1330, n=13, raised=tuple(range(1, 13, 2)), color="#030305", seed=11)
    js = crowd_js(P, dur=cx.dur, amp=16)
    cues = [(0.05, "boom")]
    spots = [(40, 530, -3), (620, 575, 3), (70, 690, 2), (600, 735, -2)]
    tw = b.get("tweets", [])
    t0 = T(cx, b, "w_tweets", .3)
    gap = max((cx.dur - t0 - .4) / max(len(tw), 1), .25)
    for k, (handle, text) in enumerate(tw):
        x, y, r = spots[k % 4]
        tid = P(f"tw{k}")
        body += (f'<div id="{tid}" style="position:absolute;left:{x}px;top:{y}px;width:420px;padding:14px 18px;border-radius:18px;background:#fff;'
                 f'box-shadow:0 14px 34px rgba(0,0,0,.5);transform:rotate({r}deg);font-family:Montserrat">'
                 f'<div style="display:flex;align-items:center;gap:10px"><div style="width:40px;height:40px;border-radius:50%;background:{["#e8343a", "#3d7be0", "#2fae68", "#f2a33a"][k % 4]}"></div>'
                 f'<div style="font:800 20px Montserrat;color:#111">{handle}</div><div style="margin-left:auto;font:900 24px Montserrat;color:#111">𝕏</div></div>'
                 f'<div style="font:800 30px Montserrat;color:#111;margin-top:6px;line-height:1.15">{text}</div>'
                 f'<div style="font:700 18px Montserrat;color:#888;margin-top:6px">♥ {(k * 7 + 3) % 9 + 1}.{k + 2}K · ↻ {(k * 5 + 2) % 9 + 1}K</div></div>')
        t = t0 + k * gap
        js += (f'tl.set("#{tid}", {{opacity: 0}}, 0);tl.fromTo("#{tid}", {{opacity: 0, scale: .4, y: 40}}, {{opacity: 1, scale: 1, y: 0, duration: .28, ease: "back.out(2)"}}, {t:.2f});'
               f'tl.to("#{tid}", {{y: -8, duration: .5, ease: "sine.inOut", yoyo: true, repeat: {max(1, int((cx.dur - t) / .5))}}}, {t + .3:.2f});')
        cues.append((t, "pop"))
    return _scene(cx, b, P, body, js, cues, b.get("mood", "red"))


def art_pc_tv(cx, b, P):
    """A TV replay of the referee: REPLAY tag, slow-mo scrubber, pundit-style banner."""
    tv = (f'<div style="position:absolute;left:70px;top:640px;width:940px;height:560px;border-radius:26px;background:#0b0d12;border:14px solid #1d212c;'
          f'box-shadow:0 30px 80px rgba(0,0,0,.6);overflow:hidden">'
          f'<div style="position:absolute;inset:0;background:repeating-linear-gradient(90deg,#2f6b3a 0 110px,#2a6234 110px 220px)"></div>'
          f'<div id="{P("tvin")}" style="position:absolute;left:330px;top:40px">{referee(P, 0, 0, .78, "card")}</div>'
          f'<div style="position:absolute;inset:0;background:repeating-linear-gradient(180deg,rgba(255,255,255,.04) 0 2px,rgba(0,0,0,0) 2px 5px)"></div>'
          f'<div style="position:absolute;left:28px;top:24px;display:flex;align-items:center;gap:12px;font:900 34px Montserrat;color:#fff">'
          f'<span id="{P("dot")}" style="width:22px;height:22px;border-radius:50%;background:#e8343a"></span>REPLAY</div>'
          f'<div style="position:absolute;right:28px;top:24px;font:900 34px Montserrat;color:{GOLD}">0.25×</div>'
          f'<div style="position:absolute;left:28px;right:28px;bottom:30px;height:12px;border-radius:6px;background:rgba(255,255,255,.25)">'
          f'<div id="{P("scrub")}" style="width:100%;height:100%;border-radius:6px;background:#e8343a;transform-origin:0 50%"></div></div></div>')
    js = (f'tl.fromTo("#{P("scrub")}", {{scaleX: .05}}, {{scaleX: .9, duration: {cx.dur:.2f}, ease: "none"}}, 0);'
          f'tl.fromTo("#{P("dot")}", {{opacity: 1}}, {{opacity: .2, duration: .3, yoyo: true, repeat: {int(cx.dur / .3)}}}, 0);'
          f'tl.fromTo("#{P("tvin")}", {{scale: 1}}, {{scale: 1.25, duration: {cx.dur:.2f}, ease: "none"}}, 0);')
    return _scene(cx, b, P, tv, js, [(0.05, "whoosh")], b.get("mood", "tv"), stadium=False, pitch=False)


def art_pc_phone(cx, b, P):
    """Night: a phone full of blurred abusive messages, referee silhouette."""
    msgs = "".join(f'<div id="{P(f"m{k}")}" style="margin:14px 18px;padding:18px 22px;border-radius:22px;background:{"#2a2f3d" if k % 2 else "#3a2026"};'
                   f'filter:blur(5px);height:{40 + (k * 17) % 40}px"></div>' for k in range(7))
    phone = (f'<div id="{P("ph")}" style="position:absolute;left:300px;top:660px;width:480px;height:640px;border-radius:56px;background:#0b0d12;border:12px solid #2a2f3d;'
             f'overflow:hidden;box-shadow:0 30px 80px rgba(0,0,0,.7)"><div style="height:40px"></div>{msgs}</div>')
    badge = (f'<div id="{P("bdg")}" style="position:absolute;left:720px;top:630px;width:110px;height:110px;border-radius:50%;background:#e8343a;'
             f'display:flex;align-items:center;justify-content:center;font:900 44px Montserrat;color:#fff">99+</div>')
    js = "".join(f'tl.set("#{P(f"m{k}")}", {{opacity: 0}}, 0);tl.fromTo("#{P(f"m{k}")}", {{opacity: 0, y: 20}}, {{opacity: 1, y: 0, duration: .2}}, {.2 + k * .22:.2f});' for k in range(7))
    js += f'tl.fromTo("#{P("ph")}", {{y: 300, rotation: 4}}, {{y: 0, rotation: -2, duration: .5, ease: "expo.out"}}, 0.02);'
    js += f'tl.set("#{P("bdg")}", {{opacity: 0}}, 0);tl.fromTo("#{P("bdg")}", {{opacity: 0, scale: .3}}, {{opacity: 1, scale: 1, duration: .3, ease: "back.out(2.5)"}}, 1.0);'
    js += shake(cx, 1.05, 10)
    return _scene(cx, b, P, phone + badge, js, [(1.0, "thud")], b.get("mood", "night"), stadium=True, pitch=False)


def art_pc_bars(cx, b, P):
    """Comparison bars: small first bar, second bar shoots off the top. b: a=(label, value, display), c=(label, value, display), w_c."""
    (al, av, ad), (cl, cv, cd) = b["a"], b["c"]
    tc = T(cx, b, "w_c", cx.dur * .4)
    base, maxh = 1180, 640
    ah = 34
    out = [f'<div style="position:absolute;left:110px;right:110px;top:{base}px;height:6px;background:rgba(255,255,255,.4)"></div>',
           f'<div id="{P("ba")}" style="position:absolute;left:200px;top:{base - ah}px;width:240px;height:{ah}px;background:{GOLD};border-radius:10px 10px 0 0;transform-origin:50% 100%"></div>',
           f'<div style="position:absolute;left:140px;width:360px;top:{base - ah - 70}px;text-align:center;font:900 44px Montserrat;color:#fff">{ad}</div>',
           f'<div style="position:absolute;left:140px;width:360px;top:{base + 24}px;text-align:center;font:800 30px Montserrat;letter-spacing:.06em;color:rgba(255,255,255,.75)">{al}</div>',
           f'<div id="{P("bc")}" style="position:absolute;left:640px;top:{base - b.get("cap", 1500)}px;width:240px;height:{b.get("cap", 1500)}px;background:#e85d75;border-radius:10px 10px 0 0;transform-origin:50% 100%"></div>',
           f'<div id="{P("cd")}" style="position:absolute;left:580px;width:360px;top:{base - b.get("cap", maxh + 10) - 72}px;text-align:center;font:900 52px Montserrat;color:#fff;text-shadow:0 4px 20px rgba(0,0,0,.6)">{cd}</div>',
           f'<div style="position:absolute;left:580px;width:360px;top:{base + 24}px;text-align:center;font:800 30px Montserrat;letter-spacing:.06em;color:rgba(255,255,255,.75)">{cl}</div>',
           referee(P, 470, base - 300, .5, "stand")]
    js = (f'tl.fromTo("#{P("ba")}", {{scaleY: 0}}, {{scaleY: 1, duration: .4, ease: "expo.out"}}, .1);'
          f'tl.set("#{P("bc")}", {{scaleY: 0}}, 0);tl.to("#{P("bc")}", {{scaleY: 1, duration: .9, ease: "power3.in"}}, {tc:.2f});'
          f'tl.set("#{P("cd")}", {{opacity: 0}}, 0);tl.fromTo("#{P("cd")}", {{opacity: 0, scale: 1.4}}, {{opacity: 1, scale: 1, duration: .3, ease: "back.out(2)"}}, {tc + .8:.2f});'
          + shake(cx, tc + .85, 14))
    return _scene(cx, b, P, "".join(out), js, [(tc, "riser"), (tc + .85, "boom")], b.get("mood", "night"), stadium=False, pitch=False)


def art_pc_end(cx, b, P):
    """Final question with YES / NO, referee in the stadium (loops back to the hook look)."""
    ref = referee(P, 390, 700, 1.0, b.get("pose", "whistle"))
    btns = (f'<div id="{P("btn")}" style="position:absolute;left:0;right:0;top:560px;display:flex;justify-content:center;gap:40px">'
            f'<div style="padding:22px 56px;border-radius:24px;background:#2fd47a;color:#08130c;font:900 64px Montserrat">YES</div>'
            f'<div style="padding:22px 56px;border-radius:24px;background:#e8343a;color:#fff;font:900 64px Montserrat">NO</div></div>')
    js = (f'tl.set("#{P("btn")}", {{opacity: 0}}, 0);tl.fromTo("#{P("btn")}", {{opacity: 0, scale: .6}}, {{opacity: 1, scale: 1, duration: .35, ease: "back.out(2)"}}, {T(cx, b, "w_btn", .6):.2f});'
          + crowd_js(P, dur=cx.dur))
    return _scene(cx, b, P, crowd(P, 1290, raised=(1, 5, 9)) + ref + btns, js, [(T(cx, b, "w_btn", .6), "pop")], b.get("mood", "dusk"))


def art_pc_top3(cx, b, P):
    """Podium: rows=[(rank, name, club, display, word)] given in reveal order (3rd, 2nd, 1st). Blocks rise on their words."""
    slots = [(710, 160, "#d08a4b"), (70, 230, "#c9ced8"), (390, 300, GOLD)]
    base = 1180
    out, js, cues = [f'<div style="position:absolute;left:60px;right:60px;top:{base}px;height:8px;background:rgba(255,255,255,.5)"></div>'], [], []
    for k, (rank, name, club, disp, w) in enumerate(b["rows"]):
        x, h, col = slots[k] if len(b["rows"]) == 3 else slots[min(k, 2)]
        t = T(cx, {"w": w}, "w", .2 + k)
        bid, lid = P(f"p{k}"), P(f"l{k}")
        out.append(f'<div id="{bid}" style="position:absolute;left:{x}px;top:{base - h}px;width:300px;height:{h}px;border-radius:16px 16px 0 0;background:{col};transform-origin:50% 100%;'
                   f'box-shadow:0 20px 40px rgba(0,0,0,.4)"><div style="position:absolute;left:0;right:0;top:18px;text-align:center;font:900 76px Montserrat;color:rgba(0,0,0,.55)">{rank}</div></div>'
                   f'<div id="{lid}" style="position:absolute;left:{x - 20}px;width:340px;top:{base - h - 165 - (48 if "<br>" in name else 0)}px;text-align:center">'
                   f'<div style="font:900 44px Montserrat;color:#fff;text-shadow:0 4px 18px rgba(0,0,0,.6)">{name}</div>'
                   f'<div style="font:800 24px Montserrat;letter-spacing:.14em;color:rgba(255,255,255,.75)">{club}</div>'
                   f'<div style="font:900 50px Montserrat;color:{GOLD};text-shadow:0 4px 18px rgba(0,0,0,.6)">{disp}</div></div>')
        js.append(f'tl.set("#{bid}", {{scaleY: 0}}, 0);tl.to("#{bid}", {{scaleY: 1, duration: .45, ease: "back.out(1.6)"}}, {t:.2f});'
                  f'tl.set("#{lid}", {{opacity: 0}}, 0);tl.fromTo("#{lid}", {{opacity: 0, y: 30}}, {{opacity: 1, y: 0, duration: .3, ease: "expo.out"}}, {t + .3:.2f});'
                  f'tl.to("#{lid}", {{y: -10, duration: .6, ease: "sine.inOut", yoyo: true, repeat: {max(1, int((cx.dur - t) / .6))}}}, {t + .65:.2f});')
        cues.append((t, "coin"))
        if rank.endswith("1"):
            js.append(shake(cx, t + .4, 12)); cues.append((t + .4, "boom"))
    return _scene(cx, b, P, "".join(out), "".join(js), cues, b.get("mood", "night"), stadium=True, pitch=False)


def _with_figure(fn):
    def run(cx, b, P):
        _KIND[0] = cx.story.get("figure", "ref")
        _KIT[0] = cx.story.get("kit", _KIT[0])
        return fn(cx, b, P)
    run.__name__, run.__doc__ = fn.__name__, fn.__doc__
    return run


for _n in [k for k in list(globals()) if k.startswith("art_pc_")]:
    globals()[_n] = _with_figure(globals()[_n])


def art_pc_cal(cx, b, P):
    """A festive calendar strip of `days` squares; a football lands on each match day on its word (games=[(day, word)])."""
    days = b.get("days", 13)
    cols, size, gap = 5, 160, 22
    x0 = (1080 - (cols * size + (cols - 1) * gap)) // 2
    y0 = b.get("y0", 640)
    out, js, cues = [], [], []
    for d in range(days):
        x, y = x0 + (d % cols) * (size + gap), y0 + (d // cols) * (size + gap)
        out.append(f'<div style="position:absolute;left:{x}px;top:{y}px;width:{size}px;height:{size}px;border-radius:18px;background:#f4f1ea;border:4px solid #1b1b22;overflow:hidden">'
                   f'<div style="height:34px;background:#c8102e;color:#fff;font:900 20px Montserrat;letter-spacing:.14em;line-height:34px;text-align:center">DAY</div>'
                   f'<div style="text-align:center;font:900 64px Montserrat;color:#1b1b22;line-height:110px">{d + 1}</div></div>')
    for k, (day, w) in enumerate(b["games"]):
        d = day - 1
        x, y = x0 + (d % cols) * (size + gap), y0 + (d // cols) * (size + gap)
        t = T(cx, {"w": w}, "w", .2 + k * .5)
        bid = P(f"g{k}")
        out.append(f'<div id="{bid}" style="position:absolute;left:{x + 10}px;top:{y + 10}px;width:{size - 20}px;height:{size - 20}px;border-radius:50%;'
                   f'background:radial-gradient(circle at 35% 30%,#fff,#d9dde5);border:5px solid #1b1b22;display:flex;align-items:center;justify-content:center;'
                   f'font:900 72px Montserrat">⚽</div>')
        js.append(f'tl.set("#{bid}", {{opacity: 0}}, 0);tl.fromTo("#{bid}", {{opacity: 1, y: -500, rotation: -180}}, {{y: 0, rotation: 0, duration: .45, ease: "bounce.out"}}, {t:.2f});'
                  f'tl.to("#{bid}", {{scale: 1.06, duration: .4, yoyo: true, repeat: {max(1, int((cx.dur - t) / .4))}}}, {t + .5:.2f});')
        cues.append((t + .3, "thud"))
    return _scene(cx, b, P, "".join(out), "".join(js), cues, b.get("mood", "night"), stadium=False, pitch=False)


art_pc_cal = _with_figure(art_pc_cal)


def art_pc_sheet(cx, b, P):
    """A schedule sheet on a clipboard: rows=[(time, item, word, style)] tick in on their words; style 'x' is struck out in red."""
    rows = b["rows"]
    top, w = b.get("top", 560), 820
    left = (1080 - w) // 2
    h = 150 + len(rows) * 112
    out = [f'<div id="{P("sh")}" style="position:absolute;left:{left}px;top:{top}px;width:{w}px;height:{h}px">'
           f'<div style="position:absolute;inset:0;border-radius:26px;background:#8a5a32;box-shadow:0 30px 70px rgba(0,0,0,.55)"></div>'
           f'<div style="position:absolute;left:24px;right:24px;top:44px;bottom:24px;border-radius:10px;background:#f7f4ec"></div>'
           f'<div style="position:absolute;left:{w / 2 - 110:.0f}px;top:-18px;width:220px;height:64px;border-radius:14px;background:linear-gradient(180deg,#d9dde5,#9aa1ad);border:4px solid #1b1b22"></div>'
           f'<div style="position:absolute;left:0;right:0;top:66px;text-align:center;font:900 34px Montserrat;letter-spacing:.18em;color:#c8102e">{b.get("title", "25 DEC · SCHEDULE")}</div>']
    js, cues = [], []
    for k, (tm, item, wd, style) in enumerate(rows):
        y = 130 + k * 112
        rid = P(f"r{k}")
        strike = style == "x"
        col = "#c8102e" if strike else "#1b1b22"
        mark = "✗" if strike else "✓"
        out.append(f'<div id="{rid}" style="position:absolute;left:60px;right:60px;top:{y}px;height:96px;border-bottom:3px dashed #d8d2c6;display:flex;align-items:center;gap:26px">'
                   f'<div style="font:900 38px Montserrat;color:#777;width:130px">{tm}</div>'
                   f'<div style="position:relative;font:900 44px Montserrat;color:{col};flex:1">{item}'
                   + (f'<div id="{P(f"st{k}")}" style="position:absolute;left:-6px;right:-6px;top:50%;height:7px;margin-top:-3px;background:#c8102e;transform-origin:0 50%"></div>' if strike else "")
                   + f'</div><div id="{P(f"m{k}")}" style="font:900 52px Montserrat;color:{"#c8102e" if strike else "#1fae68"}">{mark}</div></div>')
        t = T(cx, {"w": wd}, "w", .2 + k * .6)
        js.append(f'tl.set("#{rid}", {{opacity: 0}}, 0);tl.fromTo("#{rid}", {{opacity: 0, x: -40}}, {{opacity: 1, x: 0, duration: .3, ease: "expo.out"}}, {t:.2f});'
                  f'tl.set("#{P(f"m{k}")}", {{opacity: 0}}, 0);tl.fromTo("#{P(f"m{k}")}", {{opacity: 0, scale: 2}}, {{opacity: 1, scale: 1, duration: .25, ease: "back.out(2)"}}, {t + .3:.2f});')
        if strike:
            js.append(f'tl.set("#{P(f"st{k}")}", {{scaleX: 0}}, 0);tl.to("#{P(f"st{k}")}", {{scaleX: 1, duration: .3, ease: "power2.out"}}, {t + .35:.2f});' + shake(cx, t + .6, 10))
        cues.append((t + .3, "thud" if strike else "pop"))
    out.append('</div>')
    js.append(f'tl.fromTo("#{P("sh")}", {{rotation: -1.5, y: 0}}, {{rotation: 1.5, y: -10, duration: 1.1, ease: "sine.inOut", yoyo: true, repeat: {max(1, int(cx.dur / 1.1))}}}, 0);')
    return _scene(cx, b, P, "".join(out), "".join(js), cues, b.get("mood", "night"), stadium=True, pitch=False)


art_pc_sheet = _with_figure(art_pc_sheet)
