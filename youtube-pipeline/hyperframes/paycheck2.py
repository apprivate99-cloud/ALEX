"""Paycheck kit, part 2: 'this man earns X times more than a ___' comparisons.

Two characters (a footballer and a worker) in two worlds, a split-screen hook on frame 0,
a live 'HE'S EARNED' counter running on the global clock, a fill-up clock and a people grid.
"""


def T(cx, b, key, default):
    v = b.get(key)
    if v is None or v == "": return default
    if isinstance(v, (list, tuple)): return cx.t(v[0], v[1])
    return v if isinstance(v, (int, float)) else cx.t(v)
from scenes import shake
from paycheck import GOLD, world, crowd, crowd_js, header, FX
import paycheck as _pc

SKIN, HAIR = "#d8a27c", "#1e140d"
_SSS = "filter:drop-shadow(0 0 4px rgba(255,130,90,.45)) drop-shadow(-4px -3px 0 rgba(190,215,255,.32))"
SKIN_D = SKIN


def person(P, x, y, scale=1.0, shirt="#f2f2f2", shorts="#1b2b52", socks="#f2f2f2", num="", num_col="#1b2b52",
           coat=False, arms_up=False, sid="ps", suit=False, hair=None, skin=None, stache=None):
    """Flat front-facing person. coat=True draws a doctor's white coat + stethoscope over a blue shirt."""
    SKIN = skin or SKIN_D
    armR, armL = (-150, 150) if arms_up else (8, -8)
    numsvg = (f'<text x="110" y="214" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="64" fill="{num_col}">{num}</text>' if num else "")
    coat_svg = ('<path d="M54 126 Q58 118 84 116 L110 170 L136 116 Q162 118 166 126 L170 300 L50 300 Z" fill="#fbfbfb"/>'
                '<path d="M110 170 L110 300" stroke="#d9dde4" stroke-width="3"/>'
                '<path d="M88 122 Q78 170 98 196 Q110 210 122 196 Q142 170 132 122" fill="none" stroke="#3a4250" stroke-width="5"/>'
                '<circle cx="110" cy="204" r="10" fill="#9aa3b2" stroke="#3a4250" stroke-width="4"/>'
                '<rect x="128" y="150" width="26" height="6" rx="3" fill="#4a7bd0"/>') if coat else ""
    sleeve = "#fbfbfb" if coat else shirt
    if suit:  # dark suit: full-length trousers, jacket with lapels, white shirt and tie
        coat_svg = ('<path d="M58 140 Q58 120 84 118 L110 128 L136 118 Q162 120 162 140 L162 262 L58 262 Z" fill="' + suit + '"/>'
                    '<path d="M90 120 L110 128 L130 120 L118 200 L110 206 L102 200 Z" fill="#f4f4f4"/>'
                    '<path d="M104 128 L116 128 L118 190 L110 202 L102 190 Z" fill="#7a1f2b"/>'
                    '<path d="M84 118 L110 206 L96 150 Z M136 118 L110 206 L124 150 Z" fill="rgba(0,0,0,.28)"/>'
                    '<circle cx="110" cy="226" r="4" fill="rgba(255,255,255,.35)"/>')
        sleeve, shorts, socks = suit, suit, suit
    return (f'<svg id="{P(sid)}" width="{300 * scale:.0f}" height="{600 * scale:.0f}" viewBox="0 0 220 440" '
            f'style="position:absolute;left:{x}px;top:{y}px;overflow:visible;{_SSS if FX[0] else ""}">'
            f'<ellipse cx="110" cy="432" rx="80" ry="12" fill="rgba(0,0,0,.35)"/>'
            f'<rect x="74" y="250" width="30" height="150" rx="12" fill="{SKIN if not (coat or suit) else (suit or "#2b3445")}"/>'
            f'<rect x="72" y="330" width="34" height="80" rx="10" fill="{socks if not coat else "#2b3445"}"/><rect x="66" y="400" width="44" height="22" rx="9" fill="#0a0a0a"/>'
            f'<rect x="116" y="250" width="30" height="150" rx="12" fill="{SKIN if not (coat or suit) else (suit or "#2b3445")}"/>'
            f'<rect x="114" y="330" width="34" height="80" rx="10" fill="{socks if not coat else "#2b3445"}"/><rect x="110" y="400" width="44" height="22" rx="9" fill="#0a0a0a"/>'
            f'<rect x="66" y="236" width="88" height="58" rx="14" fill="{shorts if not coat else "#2b3445"}"/>'
            f'<rect x="58" y="120" width="104" height="130" rx="30" fill="{shirt if not coat else "#9cc3ec"}"/>{numsvg if not suit else ""}{coat_svg}'
            f'<g style="transform-origin:66px 136px;transform:rotate({armL}deg)"><rect x="40" y="128" width="28" height="104" rx="14" fill="{sleeve}"/>'
            f'<circle cx="54" cy="238" r="14" fill="{SKIN}"/></g>'
            f'<g style="transform-origin:154px 136px;transform:rotate({armR}deg)"><rect x="152" y="128" width="28" height="104" rx="14" fill="{sleeve}"/>'
            f'<circle cx="166" cy="238" r="14" fill="{SKIN}"/></g>'
            f'<rect x="98" y="96" width="24" height="30" rx="8" fill="#c99270"/>'
            f'<circle cx="110" cy="74" r="40" fill="{SKIN}"/>'
            f'<path d="M70 70 Q70 26 110 26 Q150 26 150 70 Q142 40 110 42 Q80 42 70 70 Z" fill="{hair or HAIR}"/>'
            f'<circle cx="96" cy="78" r="4.5" fill="#1a1a1a"/><circle cx="124" cy="78" r="4.5" fill="#1a1a1a"/>'
            f'<path d="M98 96 Q110 102 122 96" fill="none" stroke="#7a4a35" stroke-width="4" stroke-linecap="round"/>'
            + (f'<path d="M92 92 Q101 84 110 90 Q119 84 128 92 Q122 99 110 95 Q98 99 92 92 Z" fill="{stache}"/>' if stache else '') + '</svg>')


def player(P, x, y, scale=1.0, arms_up=False, sid="pl"):
    return person(P, x, y, scale, shirt="#f4f4f4", shorts="#f4f4f4", socks="#f4f4f4", num="7", num_col=GOLD, arms_up=arms_up, sid=sid)


def gp(P, x, y, scale=1.0, sid="gp"):
    return person(P, x, y, scale, coat=True, sid=sid)


def clinic(P, sid="cl", props=True):
    """Cool consulting room: teal wall, window with blinds, desk, green cross sign."""
    return (f'<div id="{P(sid)}" style="position:absolute;inset:-60px;background:linear-gradient(180deg,#1d3d4c 0%,#2f6070 60%,#3f7a88 100%)"></div>'
            + ('' if not props else '<div style="position:absolute;left:80px;top:780px;width:260px;height:300px;border-radius:12px;background:#9fd3e0;border:14px solid #e9eef2;'
            'background-image:repeating-linear-gradient(180deg,rgba(255,255,255,.55) 0 14px,rgba(0,0,0,0) 14px 34px)"></div>'
            '<div style="position:absolute;left:830px;top:800px;width:150px;height:150px;border-radius:24px;background:#f2f6f8;display:flex;align-items:center;justify-content:center">'
            '<div style="position:relative;width:90px;height:90px"><div style="position:absolute;left:30px;top:0;width:30px;height:90px;background:#2fae66"></div>'
            '<div style="position:absolute;left:0;top:30px;width:90px;height:30px;background:#2fae66"></div></div></div>')
            + '<div style="position:absolute;left:-60px;right:-60px;top:1160px;bottom:-60px;background:#c9d3d8"></div>'
            '<div style="position:absolute;left:-60px;right:-60px;top:1160px;bottom:-60px;background:linear-gradient(180deg,rgba(0,0,0,0),rgba(0,0,0,.45))"></div>'
            + ('' if not props else '<div style="position:absolute;left:740px;top:1040px;width:400px;height:40px;border-radius:8px;background:#7a5536"></div>'
            '<div style="position:absolute;left:780px;top:1080px;width:22px;height:180px;background:#5e3f27"></div>'))


# ------------------------------------------------------------------ shared overlays
def brand_late(cx, P, t=2.0):
    """The series badge, shown late (frame 0 stays clean). Used with story['brand_late']=True."""
    st = cx.story
    h = (f'<div id="{P("brand")}" style="position:absolute;left:0;right:0;top:214px;text-align:center"><span style="display:inline-flex;align-items:center;gap:12px;'
         f'padding:10px 24px 10px 12px;border-radius:999px;background:rgba(10,12,18,.72);border:3px solid #e8b248;color:#f6ecd4;font:900 26px Montserrat;letter-spacing:.14em">'
         f'<i style="width:34px;height:34px;border-radius:50%;background:radial-gradient(circle at 35% 35%,#ffe08a,#c98a1e);color:#5a3a06;font:900 22px \'Archivo Black\';'
         f'font-style:normal;display:flex;align-items:center;justify-content:center">D</i>DOOLIAN DOLLARS · {st.get("series", "")}</span></div>')
    js = (f'tl.set("#{P("brand")}", {{opacity: 0}}, 0);tl.fromTo("#{P("brand")}", {{opacity: 0, y: -14}}, {{opacity: 1, y: 0, duration: .3}}, {t:.2f});' if t > 0 else "")
    return h, js


def live(cx, P):
    """Bottom live counter: '<name> HAS EARNED £x' since the video started (global clock)."""
    st = cx.story
    rate = st["rate"]
    v0, v1 = rate * cx.start, rate * (cx.start + cx.dur)
    h = (f'<div style="position:absolute;left:0;right:0;top:1500px;text-align:center"><span style="display:inline-flex;align-items:center;gap:14px;padding:10px 26px;'
         f'border-radius:999px;background:rgba(6,10,18,.78);border:3px solid rgba(255,255,255,.18);font:800 30px Montserrat;letter-spacing:.06em;color:rgba(255,255,255,.8)">'
         f'<span style="width:16px;height:16px;border-radius:50%;background:#2fd47a"></span>{st["live_label"]}'
         f'<b id="{P("live")}" style="font:900 40px Montserrat;color:{GOLD};min-width:150px;text-align:left">£{v0:.2f}</b></span></div>')
    js = (f'(function(){{ const o = {{v: {v0:.4f}}}, el = document.querySelector("#{P("live")}"); '
          f'tl.fromTo(o, {{v: {v0:.4f}}}, {{v: {v1:.4f}, duration: {cx.dur:.3f}, ease: "none", onUpdate: () => {{ el.textContent = "£" + o.v.toFixed(2); }} }}, 0); }})();')
    return h, js


def _scene2(cx, b, P, world_html, body_html, body_js, cues):
    h, hj = header(cx, b, P)
    rain, rjs = "", ""
    if FX[0] and cx.story.get("fx_rain", True) and "fxvl" in world_html:
        n = 46
        rain = "".join(f'<div id="{P(f"rn{k}")}" style="position:absolute;left:{_pc._r(k, -80, 1100):.0f}px;top:-80px;width:3px;height:{_pc._r(k + 2, 34, 64):.0f}px;'
                       f'background:linear-gradient(180deg,rgba(220,235,255,0),rgba(220,235,255,.5));transform:rotate(10deg)"></div>' for k in range(n))
        rjs = "".join(f'tl.fromTo("#{P(f"rn{k}")}", {{y: 0}}, {{y: 2100, duration: {_pc._r(k + 9, .55, .9):.2f}, ease: "none", repeat: {int(cx.dur / .55) + 2}}}, {_pc._r(k + 1, 0, .7):.2f});' for k in range(n))
    html = f'<div id="{P("all")}" style="position:absolute;inset:0">{world_html}{rain}{body_html}</div>{h}'
    js = (f'tl.fromTo("#{P("all")}", {{scale: {b.get("z0", 1.0)}}}, {{scale: {b.get("z1", 1.06)}, duration: {cx.dur + .3:.2f}, ease: "none"}}, 0);'
          + body_js + hj + rjs)
    return html, js, cues


# ------------------------------------------------------------------ scenes
def art_pc_split(cx, b, P):
    """Frame-0 hook: split screen footballer | doctor, then a big multiplier slams in."""
    tm = T(cx, b, "w_mult", .15)
    split = _split(P)
    labels = (f'<div style="position:absolute;left:0;width:540px;top:1262px;text-align:center;font:900 40px Montserrat;color:#fff;text-shadow:0 4px 18px rgba(0,0,0,.9)">{b.get("l_label", "FOOTBALLER")}</div>'
              f'<div style="position:absolute;left:540px;width:540px;top:1262px;text-align:center;font:900 40px Montserrat;color:#fff;text-shadow:0 4px 18px rgba(0,0,0,.9)">{b.get("r_label", "DOCTOR")}</div>')
    mult = (f'<div id="{P("mult")}" style="position:absolute;left:0;right:0;top:330px;text-align:center">'
            f'<div style="font:900 180px Montserrat;line-height:1;letter-spacing:.01em;color:{GOLD};text-shadow:0 10px 40px rgba(0,0,0,.7)">{b["mult"]}</div>'
            f'<div style="display:inline-block;margin-top:10px;padding:10px 28px;border-radius:16px;background:#e8343a;font:900 50px Montserrat;color:#fff">{b["mult_sub"]}</div></div>')
    js = (f'tl.fromTo("#{P("mult")}", {{scale: 1.35}}, {{scale: 1, duration: .3, ease: "back.out(2)"}}, {tm:.2f});'
          + shake(cx, tm + .1, 16) + crowd_js(P, dur=cx.dur))
    return _scene2(cx, b, P, "", split + labels + mult, js, [(0.0, "boom"), (tm + .05, "stamp")])


def art_pc_amount(cx, b, P):
    """Footballer in the stadium, the yearly figure slams in on w_num (header shows question first)."""
    tn = T(cx, b, "w_num", .5)
    num = (f'<div id="{P("n")}" style="position:absolute;left:0;right:0;top:560px;text-align:center;font:900 160px Montserrat;letter-spacing:.01em;color:{GOLD};'
           f'text-shadow:0 8px 30px rgba(0,0,0,.6)">{b["amount"]}</div>'
           f'<div id="{P("sub")}" style="position:absolute;left:0;right:0;top:740px;text-align:center;font:900 56px Montserrat;color:#fff">{b.get("sub", "A YEAR")}</div>')
    body = crowd(P, 1290, raised=(1, 4, 6, 9, 11)) + (person(P, 412, 830, .85, shirt="#1f4fbf", shorts="#1b2340", socks="#1f4fbf") if b.get("kit") == "blue" else player(P, 412, 830, .85))
    js = (f'tl.set("#{P("n")}", {{opacity: 0}}, 0);tl.set("#{P("sub")}", {{opacity: 0}}, 0);'
          f'tl.fromTo("#{P("n")}", {{opacity: 0, scale: 2.2, filter: "blur(18px)"}}, {{opacity: 1, scale: 1, filter: "blur(0px)", duration: .35, ease: "back.out(2)"}}, {tn:.2f});'
          f'tl.to("#{P("sub")}", {{opacity: 1, duration: .25}}, {tn + .4:.2f});' + shake(cx, tn + .1, 12) + crowd_js(P, dur=cx.dur))
    return _scene2(cx, b, P, world(P, "dusk"), num + body, js, [(tn, "boom"), (tn + .05, "coin")])


def art_pc_worker(cx, b, P):
    """The GP in the clinic with their yearly pay as a big figure."""
    tn = T(cx, b, "w_num", .5)
    num = (f'<div id="{P("n")}" style="position:absolute;left:0;right:0;top:520px;text-align:center;font:900 150px Montserrat;color:#fff;'
           f'text-shadow:0 8px 30px rgba(0,0,0,.5)">{b["amount"]}</div>'
           f'<div id="{P("chip")}" style="position:absolute;left:0;right:0;top:690px;text-align:center"><span style="padding:8px 24px;border-radius:14px;background:#2fae66;font:900 44px Montserrat;color:#fff">{b.get("sub", "A YEAR")}</span></div>')
    js = (f'tl.set("#{P("n")}", {{opacity: 0}}, 0);tl.set("#{P("chip")}", {{opacity: 0}}, 0);'
          f'tl.fromTo("#{P("n")}", {{opacity: 0, y: 30}}, {{opacity: 1, y: 0, duration: .35, ease: "expo.out"}}, {tn:.2f});'
          f'tl.to("#{P("chip")}", {{opacity: 1, duration: .25}}, {tn + .3:.2f});')
    return _scene2(cx, b, P, clinic(P), num + gp(P, 390, 790, .95), js, [(tn, "pop")])


def art_pc_clock(cx, b, P):
    """A clock races to `hhmm` while the worker's whole-year bar fills. b: w_go, hours (float), bar_label."""
    tg = T(cx, b, "w_go", .3)
    hrs = b["hours"]
    dur = b.get("run", 1.8)
    face = (f'<div style="position:absolute;left:290px;top:520px;width:500px;height:500px;border-radius:50%;background:#f4f1ea;border:18px solid #1c2233;'
            f'box-shadow:0 30px 80px rgba(0,0,0,.6)">'
            + "".join(f'<div style="position:absolute;left:239px;top:14px;width:6px;height:36px;background:#1c2233;transform-origin:3px 222px;transform:rotate({k * 30}deg)"></div>' for k in range(12))
            + f'<div id="{P("hh")}" style="position:absolute;left:235px;top:120px;width:14px;height:126px;border-radius:7px;background:#1c2233;transform-origin:7px 122px"></div>'
            f'<div id="{P("mh")}" style="position:absolute;left:237px;top:60px;width:10px;height:186px;border-radius:5px;background:#e8343a;transform-origin:5px 182px"></div>'
            f'<div style="position:absolute;left:224px;top:224px;width:36px;height:36px;border-radius:50%;background:#1c2233"></div></div>')
    dig = (f'<div id="{P("dig")}" style="position:absolute;left:0;right:0;top:1050px;text-align:center;font:900 96px Montserrat;color:{GOLD};'
           f'text-shadow:0 6px 24px rgba(0,0,0,.6)">0h 00m</div>')
    bar = (f'<div style="position:absolute;left:140px;right:140px;top:1170px;height:54px;border-radius:27px;background:rgba(255,255,255,.15);overflow:hidden;border:3px solid rgba(255,255,255,.3)">'
           f'<div id="{P("bar")}" style="width:100%;height:100%;background:linear-gradient(90deg,#2fae66,#6ee7a0);transform-origin:0 50%"></div></div>'
           f'<div style="position:absolute;left:0;right:0;top:1234px;text-align:center;font:800 30px Montserrat;letter-spacing:.06em;color:rgba(255,255,255,.85)">{b["bar_label"]}</div>')
    js = (f'tl.fromTo("#{P("mh")}", {{rotation: 0}}, {{rotation: {hrs * 360:.0f}, duration: {dur}, ease: "power2.inOut"}}, {tg:.2f});'
          f'tl.fromTo("#{P("hh")}", {{rotation: 0}}, {{rotation: {hrs * 30:.0f}, duration: {dur}, ease: "power2.inOut"}}, {tg:.2f});'
          f'tl.fromTo("#{P("bar")}", {{scaleX: 0}}, {{scaleX: 1, duration: {dur}, ease: "power2.inOut"}}, {tg:.2f});'
          f'(function(){{ const o = {{v: 0}}, el = document.querySelector("#{P("dig")}"); '
          f'tl.fromTo(o, {{v: 0}}, {{v: {hrs * 60:.0f}, duration: {dur}, ease: "power2.inOut", onUpdate: () => {{ const m = Math.round(o.v); '
          f'el.textContent = Math.floor(m / 60) + "h " + String(m % 60).padStart(2, "0") + "m"; }} }}, {tg:.2f}); }})();'
          + shake(cx, tg + dur, 10))
    return _scene2(cx, b, P, world(P, "night", stadium=True, pitch=False), face + dig + bar, js, [(tg, "riser"), (tg + dur, "boom")])


def art_pc_people(cx, b, P):
    """N workers pop in one by one (their yearly pay each), counted against one day of the star."""
    n = b["n"]
    t0 = T(cx, b, "w_go", .3)
    step = b.get("step", .35)
    w = 1080 // n
    figs = "".join(f'<div id="{P(f"f{k}")}" style="position:absolute;left:{k * w + (w - 230) // 2}px;top:760px">{gp(P, 0, 0, .78, sid=f"g{k}")}</div>' for k in range(n))
    count = "".join(f'<div id="{P(f"c{k}")}" style="position:absolute;left:0;right:0;top:540px;text-align:center;font:900 110px Montserrat;color:{GOLD};'
                    f'text-shadow:0 6px 24px rgba(0,0,0,.6)">×{k + 1}</div>' for k in range(n))
    js = "".join(f'tl.set("#{P(f"f{k}")}", {{opacity: 0}}, 0);tl.fromTo("#{P(f"f{k}")}", {{opacity: 0, y: 60, scale: .6}}, {{opacity: 1, y: 0, scale: 1, duration: .3, ease: "back.out(2.2)"}}, {t0 + k * step:.2f});'
                 f'tl.set("#{P(f"c{k}")}", {{opacity: 0}}, 0);tl.set("#{P(f"c{k}")}", {{opacity: 1}}, {t0 + k * step:.2f});'
                 + (f'tl.set("#{P(f"c{k}")}", {{opacity: 0}}, {t0 + (k + 1) * step:.2f});' if k + 1 < n else "") for k in range(n))
    return _scene2(cx, b, P, clinic(P, props=False), figs + count, js, [(t0 + k * step, "pop") for k in range(n)])


def _split(P, mood="dusk"):
    left = (f'<div id="{P("L")}" style="position:absolute;left:0;top:0;width:540px;height:1920px;overflow:hidden">'
            f'<div style="position:absolute;left:-270px;top:0;width:1080px;height:1920px">{world(P, mood)}{crowd(P, 1290, raised=(3, 5, 8))}{player(P, 412, 760, .85, arms_up=True)}</div></div>')
    right = (f'<div id="{P("R")}" style="position:absolute;left:540px;top:0;width:540px;height:1920px;overflow:hidden">'
             f'<div style="position:absolute;left:-270px;top:0;width:1080px;height:1920px">{clinic(P, props=False)}{gp(P, 412, 760, .85)}</div></div>')
    seam = f'<div style="position:absolute;left:532px;top:690px;width:16px;height:1290px;background:#fff;box-shadow:0 0 40px rgba(255,255,255,.7)"></div>'
    return left + right + seam


def art_pc_bars2(cx, b, P):
    """Worker bar tiny, star bar shoots off the top. b: a=(label, display), c=(label, display), w_c."""
    (al, ad), (cl, cd) = b["a"], b["c"]
    tc = T(cx, b, "w_c", cx.dur * .4)
    base = 1180
    bw, fs = b.get("bw", 240), b.get("cd_size", 60)
    bh = base - b.get("bar_top", base - 1500)
    out = (f'<div style="position:absolute;left:110px;right:110px;top:{base}px;height:6px;background:rgba(255,255,255,.4)"></div>'
           f'<div id="{P("ba")}" style="position:absolute;left:200px;top:{base - b.get("a_h", 30)}px;width:240px;height:{b.get("a_h", 30)}px;background:#2fae66;border-radius:10px 10px 0 0;transform-origin:50% 100%"></div>'
           f'<div style="position:absolute;left:140px;width:360px;top:{base - b.get("a_h", 30) - 70}px;text-align:center;font:900 44px Montserrat;color:#fff">{ad}</div>'
           f'<div style="position:absolute;left:140px;width:360px;top:{base + 24}px;text-align:center;font:800 30px Montserrat;letter-spacing:.06em;color:rgba(255,255,255,.75)">{al}</div>'
           f'<div id="{P("bc")}" style="position:absolute;left:{760 - bw // 2}px;top:{base - bh}px;width:{bw}px;height:{bh}px;background:{GOLD};border-radius:10px 10px 0 0;transform-origin:50% 100%"></div>'
           f'<div id="{P("cd")}" style="position:absolute;left:580px;width:360px;top:{b.get("cd_top", 560)}px;text-align:center;font:900 {fs}px Montserrat;color:#1a1208">{cd}</div>'
           f'<div style="position:absolute;left:580px;width:360px;top:{base + 24}px;text-align:center;font:800 30px Montserrat;letter-spacing:.06em;color:rgba(255,255,255,.75)">{cl}</div>')
    js = (f'tl.fromTo("#{P("ba")}", {{scaleY: 0}}, {{scaleY: 1, duration: .4, ease: "expo.out"}}, .1);'
          f'tl.set("#{P("bc")}", {{scaleY: 0}}, 0);tl.to("#{P("bc")}", {{scaleY: 1, duration: .8, ease: "power3.in"}}, {tc:.2f});'
          f'tl.set("#{P("cd")}", {{opacity: 0}}, 0);tl.fromTo("#{P("cd")}", {{opacity: 0, scale: 1.4}}, {{opacity: 1, scale: 1, duration: .3, ease: "back.out(2)"}}, {tc + .7:.2f});'
          + shake(cx, tc + .75, 14))
    cues = [(tc, "riser"), (tc + .75, "boom")]
    if b.get("stamp"):
        txt, w = b["stamp"]
        tsx = T(cx, {"w": w}, "w", cx.dur * .8)
        out += (f'<div id="{P("st")}" style="position:absolute;left:60px;width:460px;top:{b.get("stamp_top", 700)}px;text-align:center"><span style="display:inline-block;padding:12px 26px;'
                f'border-radius:18px;background:#e8343a;color:#fff;font:900 64px Montserrat;line-height:1.05;transform:rotate(-6deg);box-shadow:0 14px 40px rgba(0,0,0,.6)">{txt}</span></div>')
        js += (f'tl.set("#{P("st")}", {{opacity: 0}}, 0);tl.fromTo("#{P("st")}", {{opacity: 0, scale: 1.8}}, {{opacity: 1, scale: 1, duration: .26, ease: "back.out(2)"}}, {tsx:.2f});'
               + shake(cx, tsx + .08, 12))
        cues.append((tsx, "stamp"))
    return _scene2(cx, b, P, world(P, "night", stadium=False, pitch=False), out, js, cues)


def art_pc_end2(cx, b, P):
    """Loop ending: back to the split screen, YES / NO buttons."""
    tb = T(cx, b, "w_btn", .4)
    btns = (f'<div id="{P("btn")}" style="position:absolute;left:0;right:0;top:560px;display:flex;justify-content:center;gap:40px">'
            f'<div style="padding:22px 56px;border-radius:24px;background:#2fd47a;color:#08130c;font:900 64px Montserrat">YES</div>'
            f'<div style="padding:22px 56px;border-radius:24px;background:#e8343a;color:#fff;font:900 64px Montserrat">NO</div></div>')
    js = (f'tl.set("#{P("btn")}", {{opacity: 0}}, 0);tl.fromTo("#{P("btn")}", {{opacity: 0, scale: .6}}, {{opacity: 1, scale: 1, duration: .35, ease: "back.out(2)"}}, {tb:.2f});'
          + crowd_js(P, dur=cx.dur))
    return _scene2(cx, b, P, "", _split(P) + btns, js, [(tb, "pop")])


def art_pc_bignum(cx, b, P):
    """Giant live counter: what the star has earned since the video started."""
    st = cx.story
    rate = st["rate"]
    v0, v1 = rate * cx.start, rate * (cx.start + cx.dur)
    big = (f'<div style="position:absolute;left:0;right:0;top:560px;text-align:center">'
           f'<div id="{P("big")}" style="font:900 190px Montserrat;letter-spacing:.01em;color:{GOLD};text-shadow:0 10px 40px rgba(0,0,0,.7)">£{v0:.0f}</div>'
           f'<div style="font:900 44px Montserrat;letter-spacing:.1em;color:#fff">{b.get("big_sub", "AND COUNTING")}</div></div>')
    js = (f'(function(){{ const o = {{v: {v0:.4f}}}, el = document.querySelector("#{P("big")}"); '
          f'tl.fromTo(o, {{v: {v0:.4f}}}, {{v: {v1:.4f}, duration: {cx.dur:.3f}, ease: "none", onUpdate: () => {{ el.textContent = "£" + o.v.toFixed(2); }} }}, 0); }})();'
          f'tl.fromTo("#{P("big")}", {{scale: 1.3}}, {{scale: 1, duration: .35, ease: "back.out(2)"}}, 0);')
    body = crowd(P, 1290, raised=(0, 2, 4, 6, 8, 10, 12)) + player(P, 435, 1060, .6)
    return _scene2(cx, b, P, world(P, "night"), body + big, js + crowd_js(P, dur=cx.dur), [(0.02, "coin")])
