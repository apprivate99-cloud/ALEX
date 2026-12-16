"""Long-form (16:9, 1920x1080) scene kit for Football Money explainers.

Each scene is lf_<name>(cx, b, P) -> (body_html, js, cues). cx.t("word") = scene-local time the narrator says that word.
Layout: chapter tag top-left (y 60), content y 150-820, captions y ~900, brand bottom-right.
"""
from scenes import shake
from paycheck2 import T

W, H = 1920, 1080
GOLD, SKY, GREEN, RED, INK = "#e8b25a", "#6cabdd", "#2fae66", "#e8343a", "#f4f7ff"
# 2025/26 Premier League clubs as initials in club colours: (initials, background, band, text)
CLUBS = [("AFC", "#ef0107", "#ffffff", "#fff"), ("AVFC", "#670e36", "#95bfe5", "#95bfe5"), ("AFCB", "#da291c", "#000000", "#fff"),
         ("BFC", "#e30613", "#ffffff", "#fff"), ("BHAFC", "#0057b8", "#ffffff", "#fff"), ("BURN", "#6c1d45", "#99d6ea", "#99d6ea"),
         ("CFC", "#034694", "#ffffff", "#fff"), ("CPFC", "#1b458f", "#c4122e", "#fff"), ("EFC", "#003399", "#ffffff", "#fff"),
         ("FFC", "#ffffff", "#000000", "#000"), ("LUFC", "#ffffff", "#ffcd00", "#1d428a"), ("LFC", "#c8102e", "#ffffff", "#fff"),
         ("MCFC", "#6cabdd", "#ffffff", "#1c2c5b"), ("MUFC", "#da291c", "#fbe122", "#fff"), ("NUFC", "#241f20", "#ffffff", "#fff"),
         ("NFFC", "#dd0000", "#ffffff", "#fff"), ("SAFC", "#eb172b", "#ffffff", "#fff"), ("THFC", "#ffffff", "#132257", "#132257"),
         ("WHUFC", "#7a263a", "#1bb1e7", "#1bb1e7"), ("WWFC", "#fdb913", "#231f20", "#231f20")]


def _num_js(P, nid, v0, v1, t, dur, prefix="", suffix="", dec=0):
    return (f'(function(){{ const o = {{v: {v0}}}, el = document.querySelector("#{P(nid)}"); '
            f'tl.fromTo(o, {{v: {v0}}}, {{v: {v1}, duration: {dur}, ease: "power2.out", onUpdate: () => {{ el.textContent = "{prefix}" + '
            f'o.v.toLocaleString("en-GB", {{minimumFractionDigits: {dec}, maximumFractionDigits: {dec}}}) + "{suffix}"; }} }}, {t:.2f}); }})();')


def _pop(sel, t, s=1.3, y=0):
    return (f'tl.set("{sel}", {{opacity: 0}}, 0);tl.fromTo("{sel}", {{opacity: 0, scale: {s}, y: {y}}}, '
            f'{{opacity: 1, scale: 1, y: 0, duration: .32, ease: "back.out(2)"}}, {t:.2f});')


# ------------------------------------------------------------------ scenes
def lf_counter(cx, b, P):
    """Up to 3 big counting figures side by side. items=[(prefix, value, dec, suffix, label, colour, word)]."""
    items = b["items"]
    n = len(items)
    colw = 1600 // n
    out, js, cues = [], [], []
    for k, (pre, v, dec, suf, lab, col, w) in enumerate(items):
        t = T(cx, {"w": w}, "w", .2 + k)
        x = 160 + k * colw
        out.append(f'<div id="{P(f"c{k}")}" style="position:absolute;left:{x}px;width:{colw}px;top:{b.get("y", 350)}px;text-align:center">'
                   f'<div id="{P(f"n{k}")}" style="font:900 {b.get("size", 190 if n == 1 else 150)}px Montserrat;letter-spacing:.01em;line-height:1;color:{col};white-space:nowrap;'
                   f'text-shadow:0 12px 50px rgba(0,0,0,.6)">{pre}0{suf}</div>'
                   f'<div style="margin-top:22px;display:inline-block;padding:8px 26px;border-radius:12px;background:rgba(255,255,255,.1);border:2px solid rgba(255,255,255,.2);'
                   f'font:900 40px Montserrat;letter-spacing:.14em;color:#fff">{lab}</div></div>')
        js.append(_pop(f"#{P(f'c{k}')}", t, 1.15) + _num_js(P, f"n{k}", 0, v, t, 1.1, pre, suf, dec))
        cues.append((t, "riser" if k == 0 else "boom"))
        if n == 2 and k == 1:  # first figure starts centred, slides left to make room for the second
            js.append(f'tl.set("#{P("c0")}", {{x: {colw // 2}}}, 0);tl.to("#{P("c0")}", {{x: 0, duration: .35, ease: "power3.inOut"}}, {t - .3:.2f});')
    if b.get("tag"):
        out.append(f'<div style="position:absolute;left:0;right:0;top:{b.get("y", 350) - 90}px;text-align:center;font:800 32px Montserrat;letter-spacing:.3em;color:rgba(255,255,255,.6)">{b["tag"]}</div>')
    return "".join(out), "".join(js), cues


def lf_title(cx, b, P):
    t = T(cx, b, "w_go", .3)
    l1, l2 = b["lines"]
    html = (f'<div id="{P("t")}" style="position:absolute;left:0;right:0;top:300px;text-align:center">'
            f'<div style="font:900 96px Montserrat;letter-spacing:.02em;color:#fff;white-space:nowrap">{l1}</div>'
            f'<div style="font:900 150px Montserrat;letter-spacing:.02em;line-height:1.05;color:{GOLD};white-space:nowrap;text-shadow:0 12px 50px rgba(0,0,0,.6)">{l2}</div>'
            f'<div id="{P("ln")}" style="margin:24px auto 0;width:520px;height:10px;border-radius:5px;background:{GOLD};transform-origin:50% 50%"></div></div>')
    js = (f'tl.set("#{P("t")}", {{opacity: 0}}, 0);tl.fromTo("#{P("t")}", {{opacity: 0, y: 40, filter: "blur(14px)"}}, {{opacity: 1, y: 0, filter: "blur(0px)", duration: .6, ease: "expo.out"}}, {t:.2f});'
          f'tl.fromTo("#{P("ln")}", {{scaleX: 0}}, {{scaleX: 1, duration: .6, ease: "expo.out"}}, {t + .3:.2f});')
    return html, js, [(t, "whoosh")]


ICONS = {
    "ticket": '<svg width="150" height="150" viewBox="0 0 100 100"><path d="M10 30 H90 V44 A7 7 0 0 0 90 58 V72 H10 V58 A7 7 0 0 0 10 44 Z" fill="{c}"/>'
              '<path d="M62 30 V72" stroke="#0b1020" stroke-width="3" stroke-dasharray="5 4"/><rect x="20" y="42" width="32" height="6" rx="3" fill="#0b1020"/>'
              '<rect x="20" y="54" width="22" height="6" rx="3" fill="#0b1020"/></svg>',
    "shirt": '<svg width="150" height="150" viewBox="0 0 100 100"><path d="M34 12 L50 20 L66 12 L90 26 L80 44 L72 40 V90 H28 V40 L20 44 L10 26 Z" fill="{c}"/>'
             '<rect x="34" y="46" width="32" height="12" rx="3" fill="#0b1020"/></svg>',
    "tv": '<svg width="150" height="150" viewBox="0 0 100 100"><rect x="8" y="20" width="84" height="56" rx="8" fill="{c}"/><rect x="15" y="27" width="70" height="42" rx="4" fill="#0b1020"/>'
          '<path d="M40 50 L58 40 V60 Z" fill="{c}"/><rect x="36" y="80" width="28" height="6" rx="3" fill="{c}"/></svg>',
    "globe": '<svg width="150" height="150" viewBox="0 0 100 100"><circle cx="50" cy="50" r="38" fill="none" stroke="{c}" stroke-width="7"/>'
             '<ellipse cx="50" cy="50" rx="16" ry="38" fill="none" stroke="{c}" stroke-width="5"/><path d="M12 50 H88 M18 32 H82 M18 68 H82" stroke="{c}" stroke-width="5"/></svg>',
    "stadium": '<svg width="150" height="150" viewBox="0 0 100 100"><path d="M8 40 Q50 18 92 40 V74 Q50 88 8 74 Z" fill="{c}"/>'
               '<ellipse cx="50" cy="58" rx="30" ry="12" fill="#2f6b3a"/><path d="M50 46 V70" stroke="#fff" stroke-width="2"/></svg>',
    "cash": '<svg width="150" height="150" viewBox="0 0 100 100"><rect x="8" y="26" width="84" height="48" rx="6" fill="{c}"/>'
            '<circle cx="50" cy="50" r="13" fill="#0b1020"/><text x="50" y="57" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="20" fill="{c}">£</text>'
            '<circle cx="20" cy="50" r="4" fill="#0b1020"/><circle cx="80" cy="50" r="4" fill="#0b1020"/></svg>',
    "rules": '<svg width="150" height="150" viewBox="0 0 100 100"><rect x="20" y="14" width="60" height="78" rx="6" fill="{c}"/><rect x="36" y="8" width="28" height="14" rx="4" fill="{c}" stroke="#0b1020" stroke-width="3"/>'
             '<path d="M30 40 H70 M30 54 H70 M30 68 H56" stroke="#0b1020" stroke-width="6" stroke-linecap="round"/></svg>',
    "boot": '<svg width="150" height="150" viewBox="0 0 100 100"><path d="M30 18 H54 V52 L84 62 Q92 66 90 76 H14 Q10 60 26 52 Z" fill="{c}"/>'
            '<path d="M18 82 H88" stroke="{c}" stroke-width="6" stroke-dasharray="6 8"/></svg>',
}


def lf_pillars(cx, b, P):
    """Three revenue cards pop on their words; `hl` card grows and turns gold on w_hl."""
    out, js, cues = [], [], []
    for k, (icon, title, w) in enumerate(b["cards"]):
        t = T(cx, {"w": w}, "w", .3 + k * .6)
        x = 160 + k * 560
        cid = P(f"k{k}")
        out.append(f'<div id="{cid}" style="position:absolute;left:{x}px;top:230px;width:480px;height:520px;border-radius:32px;background:rgba(255,255,255,.07);'
                   f'border:4px solid rgba(255,255,255,.18);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:26px;box-shadow:0 30px 80px rgba(0,0,0,.45)">'
                   f'{ICONS[icon].format(c="#fff")}<div style="font:900 {b.get("card_size", 56)}px Montserrat;letter-spacing:.06em;line-height:1.15;text-align:center;padding:0 30px;color:#fff">{title}</div></div>')
        js.append(_pop(f"#{cid}", t, .7, 40)); cues.append((t, "pop"))
    if b.get("hl") is not None:
        k = b["hl"]; th = T(cx, b, "w_hl", cx.dur * .8)
        js.append(f'tl.to("#{P(f"k{k}")}", {{scale: 1.1, borderColor: "{GOLD}", backgroundColor: "rgba(232,178,90,.18)", duration: .3, ease: "back.out(2)"}}, {th:.2f});'
                  + "".join(f'tl.to("#{P(f"k{j}")}", {{opacity: .35, duration: .3}}, {th:.2f});' for j in range(len(b["cards"])) if j != k))
        cues.append((th, "boom"))
    return "".join(out), "".join(js), cues


def lf_chapter(cx, b, P):
    t = T(cx, b, "w_go", .15)
    html = (f'<div id="{P("c")}" style="position:absolute;left:0;right:0;top:340px;text-align:center">'
            f'<div style="display:inline-block;padding:10px 30px;border-radius:14px;background:{GOLD};font:900 44px Montserrat;letter-spacing:.24em;color:#1a1208">{b["num"]}</div>'
            f'<div style="margin-top:30px;font:900 {b.get("size", 140)}px Montserrat;letter-spacing:.02em;color:#fff;white-space:nowrap;text-shadow:0 12px 50px rgba(0,0,0,.6)">{b["title"]}</div></div>')
    js = (f'tl.set("#{P("c")}", {{opacity: 0}}, 0);tl.fromTo("#{P("c")}", {{opacity: 0, x: -160}}, {{opacity: 1, x: 0, duration: .5, ease: "expo.out"}}, {t:.2f});')
    return html, js, [(t, "whoosh")]


def lf_stack(cx, b, P):
    """A total bar split into segments that grow in order. segs=[(label, value_text, frac, colour, word)]; hl index fades the others."""
    out = [f'<div style="position:absolute;left:0;right:0;top:280px;text-align:center;font:800 40px Montserrat;letter-spacing:.2em;color:rgba(255,255,255,.75)">{b.get("top", "")}</div>'
           f'<div style="position:absolute;left:160px;right:160px;top:390px;height:170px;border-radius:24px;background:rgba(255,255,255,.08);border:3px solid rgba(255,255,255,.2)"></div>']
    js, cues, x = [], [], 160
    for k, (lab, val, frac, col, w) in enumerate(b["segs"]):
        wd = 1600 * frac
        t = T(cx, {"w": w}, "w", .3 + k * .5)
        sid = P(f"s{k}")
        out.append(f'<div id="{sid}" style="position:absolute;left:{x:.0f}px;top:390px;width:{wd:.0f}px;height:170px;background:{col};transform-origin:0 50%;'
                   f'border-radius:{"24px 0 0 24px" if k == 0 else ("0 24px 24px 0" if k == len(b["segs"]) - 1 else "0")}"></div>'
                   f'<div id="{sid}l" style="position:absolute;left:{x:.0f}px;width:{wd:.0f}px;top:600px;text-align:center">'
                   f'<div style="font:900 72px Montserrat;color:{col};white-space:nowrap">{val}</div>'
                   f'<div style="font:800 34px Montserrat;letter-spacing:.14em;color:#fff;white-space:nowrap">{lab}</div></div>')
        js.append(f'tl.fromTo("#{sid}", {{scaleX: 0}}, {{scaleX: 1, duration: .5, ease: "expo.out"}}, {t:.2f});' + _pop(f"#{sid}l", t + .2, 1.2))
        cues.append((t, "pop")); x += wd
    if b.get("hl") is not None:
        th = T(cx, b, "w_hl", cx.dur * .7)
        for k in range(len(b["segs"])):
            if k != b["hl"]:
                js.append(f'tl.to(["#{P(f"s{k}")}", "#{P(f"s{k}")}l"], {{opacity: .25, duration: .3}}, {th:.2f});')
        js.append(shake(cx, th, 10)); cues.append((th, "boom"))
    return "".join(out), "".join(js), cues


def tile(name, bg, band, col, w=150):
    fs = {3: 46, 4: 33, 5: 28}.get(len(name), 28)
    return (f'<div style="position:relative;width:{w}px;height:{w}px;margin:0 auto;border-radius:20px;background:{bg};overflow:hidden;'
            f'border:3px solid rgba(255,255,255,.35);box-shadow:0 12px 30px rgba(0,0,0,.45)">'
            f'<div style="position:absolute;left:0;right:0;bottom:0;height:22px;background:{band}"></div>'
            f'<div style="position:absolute;left:0;right:0;top:0;bottom:22px;display:flex;align-items:center;justify-content:center;'
            f'font:900 {fs}px Montserrat;letter-spacing:.02em;color:{col};white-space:nowrap">{name}</div></div>')


def lf_grid(cx, b, P):
    """20 club initial tiles (club colours) pop in, each tagged with the same amount; a banner states it at w_banner."""
    t0, step = T(cx, b, "w_go", .2), b.get("step", .07)
    out, js = [], []
    for k, club in enumerate(CLUBS):
        r, c = divmod(k, 10)
        x, y = 132 + c * 168, 180 + r * 240
        sid = P(f"g{k}")
        out.append(f'<div id="{sid}" style="position:absolute;left:{x}px;top:{y}px;width:150px;text-align:center">{tile(*club)}'
                   f'<div id="{sid}a" style="margin-top:6px;font:900 28px Montserrat;color:{GOLD};white-space:nowrap">{b["amount"]}</div></div>')
        js.append(_pop(f"#{sid}", t0 + k * step, .5, 30))
    tb = T(cx, b, "w_banner", cx.dur * .7)
    out.append(f'<div id="{P("bn")}" style="position:absolute;left:0;right:0;top:700px;text-align:center"><span style="display:inline-block;padding:14px 40px;border-radius:18px;'
               f'background:{GOLD};font:900 64px Montserrat;color:#1a1208;white-space:nowrap;box-shadow:0 20px 50px rgba(0,0,0,.5)">{b["banner"]}</span></div>')
    js.append(_pop(f"#{P('bn')}", tb, 1.4) + shake(cx, tb + .05, 10))
    return "".join(out), "".join(js), [(t0, "riser"), (tb, "boom")]


def lf_ladder(cx, b, P):
    """League-table rows with merit money; top and bottom rows highlight on their words."""
    rows = b["rows"]
    out, js, cues = [], [], []
    for k, (pos, amt, col, w) in enumerate(rows):
        y = 170 + k * 104
        rid = P(f"r{k}")
        t = T(cx, {"w": w}, "w", .2 + k * .12) if w else .2 + k * .12
        out.append(f'<div id="{rid}" style="position:absolute;left:460px;width:1000px;top:{y}px;height:88px;border-radius:16px;background:{col or "rgba(255,255,255,.08)"};'
                   f'display:flex;align-items:center;justify-content:space-between;padding:0 40px;box-sizing:border-box;font:900 46px Montserrat;color:#fff;white-space:nowrap">'
                   f'<span>{pos}</span><span>{amt}</span></div>')
        js.append(f'tl.set("#{rid}", {{opacity: 0}}, 0);tl.fromTo("#{rid}", {{opacity: 0, x: -80}}, {{opacity: 1, x: 0, duration: .3, ease: "expo.out"}}, {t:.2f});')
        if col: cues.append((t, "pop"))
    return "".join(out), "".join(js), cues


def _tv_counters(cx, b, P):
    """Tactics-board counters drifting around the TV pitch: home side (team colour) vs away, plus a ball passed between home counters."""
    import random
    rnd = random.Random(11)
    home, away = b.get("home", ("#ef0107", "#ffffff")), b.get("away", ("#1c2c5b", "#6cabdd"))
    seg, n = 1.6, int(cx.dur / 1.6) + 1
    W_, H_ = 760, 480
    out, js, paths = [], [], []
    base = [(150, 120), (150, 360), (300, 240), (420, 110), (420, 370), (560, 240)]
    for side, (fill, ring) in enumerate((home, away)):
        for k, (bx, by) in enumerate(base):
            bx = bx if side == 0 else W_ - bx + rnd.randint(-30, 30)
            pts = [(min(max(bx + rnd.randint(-90, 90), 40), W_ - 40), min(max(by + rnd.randint(-70, 70), 100), H_ - 40)) for _ in range(n + 1)]
            cid = P(f"tc{side}{k}")
            out.append(f'<div id="{cid}" style="position:absolute;left:{pts[0][0] - 18}px;top:{pts[0][1] - 18}px;width:36px;height:36px;border-radius:50%;'
                       f'background:{fill};border:5px solid {ring};box-sizing:border-box;box-shadow:0 4px 10px rgba(0,0,0,.5)"></div>')
            for i in range(1, n + 1):
                js.append(f'tl.to("#{cid}", {{x: {pts[i][0] - pts[0][0]}, y: {pts[i][1] - pts[0][1]}, duration: {seg}, ease: "sine.inOut"}}, {(i - 1) * seg:.2f});')
            if side == 0: paths.append(pts)
    # ball: hops to a different home counter at the end of each segment
    who = [rnd.randrange(len(paths)) for _ in range(n + 1)]
    b0 = paths[who[0]][0]
    out.append(f'<div id="{P("tball")}" style="position:absolute;left:{b0[0] + 10}px;top:{b0[1] + 6}px;width:18px;height:18px;border-radius:50%;background:#fff;'
               f'box-shadow:0 0 0 3px #111,0 3px 8px rgba(0,0,0,.5)"></div>')
    for i in range(1, n + 1):
        q = paths[who[i]][i]
        js.append(f'tl.to("#{P("tball")}", {{x: {q[0] - b0[0]}, y: {q[1] - b0[1]}, duration: {seg * .45:.2f}, ease: "power2.out"}}, {(i - 1) * seg + seg * .55:.2f});')
    return "".join(out), "".join(js)


def lf_tv(cx, b, P):
    """A TV screen; a live-match counter ticks to n and the fee total counts up."""
    tg = T(cx, b, "w_go", .3)
    tf = T(cx, b, "w_fee", tg + 1.5)
    counters_html, cjs = _tv_counters(cx, b, P)
    tv = (f'<div style="position:absolute;left:220px;top:190px;width:760px;height:480px;border-radius:30px;background:#0b1020;border:18px solid #2a3142;box-shadow:0 30px 80px rgba(0,0,0,.6);'
          f'overflow:hidden"><div style="position:absolute;inset:0;background:repeating-linear-gradient(90deg,#2f6b3a 0 90px,#2a6234 90px 180px)"></div>'
          f'<div style="position:absolute;left:50%;top:0;bottom:0;width:6px;margin-left:-3px;background:rgba(255,255,255,.7)"></div>'
          f'<div style="position:absolute;left:50%;top:50%;width:150px;height:150px;margin:-75px 0 0 -75px;border-radius:50%;border:6px solid rgba(255,255,255,.7)"></div>'
          + counters_html + f'<div style="position:absolute;left:24px;top:22px;padding:6px 16px;border-radius:8px;background:{RED};font:900 30px Montserrat;color:#fff;letter-spacing:.1em">● LIVE</div></div>'
          f'<div style="position:absolute;left:560px;top:700px;width:80px;height:40px;background:#2a3142"></div>')
    right = (f'<div style="position:absolute;left:1080px;top:230px;width:680px">'
             f'<div style="font:800 36px Montserrat;letter-spacing:.18em;color:rgba(255,255,255,.75)">{b.get("lab1", "LIVE UK TV GAMES")}</div>'
             f'<div id="{P("m")}" style="font:900 170px Montserrat;line-height:1;color:#fff">0</div>'
             f'<div id="{P("fb")}" style="margin-top:40px"><div style="font:800 36px Montserrat;letter-spacing:.18em;color:rgba(255,255,255,.75)">{b.get("lab2", "FACILITY FEES")}</div>'
             f'<div id="{P("f")}" style="font:900 130px Montserrat;line-height:1.05;color:{GOLD};white-space:nowrap">£0M</div></div></div>')
    js = (cjs + _num_js(P, "m", 0, b["matches"], tg, 1.4) + _pop(f"#{P('fb')}", tf, 1.2) + _num_js(P, "f", 0, b["fee"], tf, 1.0, "£", "M", 1))
    return tv + right, js, [(tg, "riser"), (tf, "coin")]


def lf_sum(cx, b, P):
    """Parts listed one by one, then a line and the total counts up. parts=[(label, value, colour, word)]."""
    out, js, cues = [], [], []
    for k, (lab, v, col, w) in enumerate(b["parts"]):
        t = T(cx, {"w": w}, "w", .3 + k * .5)
        rid = P(f"p{k}")
        out.append(f'<div id="{rid}" style="position:absolute;left:360px;width:1200px;top:{220 + k * 120}px;display:flex;justify-content:space-between;align-items:center;'
                   f'font:900 58px Montserrat;color:#fff;white-space:nowrap"><span style="font-size:42px;letter-spacing:.1em;color:rgba(255,255,255,.8)">{"+ " if k else ""}{lab}</span>'
                   f'<span style="color:{col}">£{v}M</span></div>')
        js.append(f'tl.set("#{rid}", {{opacity: 0}}, 0);tl.fromTo("#{rid}", {{opacity: 0, x: 60}}, {{opacity: 1, x: 0, duration: .3, ease: "expo.out"}}, {t:.2f});')
        cues.append((t, "pop"))
    n = len(b["parts"])
    tt = T(cx, b, "w_total", cx.dur * .7)
    y = 220 + n * 120
    out.append(f'<div id="{P("ln")}" style="position:absolute;left:360px;width:1200px;top:{y}px;height:6px;border-radius:3px;background:rgba(255,255,255,.6);transform-origin:0 50%"></div>'
               f'<div id="{P("tb")}" style="position:absolute;left:360px;width:1200px;top:{y + 30}px;display:flex;justify-content:space-between;align-items:center;white-space:nowrap">'
               f'<span style="font:900 52px Montserrat;letter-spacing:.1em;color:#fff">{b.get("total_label", "TOTAL")}</span>'
               f'<span id="{P("tv")}" style="font:900 120px Montserrat;color:{GOLD};text-shadow:0 10px 40px rgba(0,0,0,.6)">£0M</span></div>')
    js.append(f'tl.fromTo("#{P("ln")}", {{scaleX: 0}}, {{scaleX: 1, duration: .4, ease: "expo.out"}}, {tt - .3:.2f});' + _pop(f"#{P('tb')}", tt, 1.1)
              + _num_js(P, "tv", 0, b["total"], tt, 1.0, "£", "M", 1) + shake(cx, tt + 1.0, 10))
    cues += [(tt, "riser"), (tt + 1.0, "boom")]
    return "".join(out), "".join(js), cues


def lf_bars(cx, b, P):
    """Horizontal ranking bars. rows=[(label, value, text, colour, word)]; label may be a CLUBS initials key (tile shown). title on top."""
    rows = b["rows"]
    vmax = max(r[1] for r in rows)
    clubs = {c[0]: c for c in CLUBS}
    gap, lw = b.get("gap", 108), b.get("lab_w", 330)
    total = len(rows) * gap + (90 if b.get("note") else 0)
    y0 = max(235, 510 - total // 2)
    gx = (W - (lw + 30 + 820 + 260)) // 2
    out = [f'<div style="position:absolute;left:0;right:0;top:{y0 - 85}px;text-align:center;font:800 38px Montserrat;letter-spacing:.2em;color:rgba(255,255,255,.75)">{b.get("title", "")}</div>']
    js, cues = [], []
    for k, (lab, v, txt, col, w) in enumerate(rows):
        y = y0 + k * gap
        t = T(cx, {"w": w}, "w", .3 + k * .35) if w else .3 + k * .35
        rid = P(f"b{k}")
        wd = 820 * v / vmax
        if lab in clubs:
            c = clubs[lab]
            sub = b.get("subs", {}).get(lab, "")
            head = (f'<div style="display:flex;align-items:center;justify-content:flex-end;gap:18px">'
                    f'<span style="font:800 30px Montserrat;letter-spacing:.08em;color:rgba(255,255,255,.8);white-space:nowrap">{sub}</span>'
                    f'<div style="width:84px;height:84px;position:relative"><div style="position:absolute;left:-33px;top:-33px;transform:scale(.56)">{tile(*c)}</div></div></div>')
        else:
            head = f'<div style="text-align:right;font:900 36px Montserrat;letter-spacing:.06em;color:#fff;white-space:nowrap">{lab}</div>'
        out.append(f'<div id="{rid}" style="position:absolute;left:{gx}px;top:{y}px;width:{lw + 1110}px;height:88px">'
                   f'<div style="position:absolute;left:0;width:{lw}px;top:0;height:88px;display:flex;align-items:center;justify-content:flex-end">{head}</div>'
                   f'<div id="{rid}f" style="position:absolute;left:{lw + 30}px;top:8px;width:{wd:.0f}px;height:72px;border-radius:0 14px 14px 0;background:{col};transform-origin:0 50%"></div>'
                   f'<div id="{rid}v" style="position:absolute;left:{lw + 30 + wd + 22:.0f}px;top:0;height:88px;display:flex;align-items:center;font:900 52px Montserrat;color:#fff;white-space:nowrap">{txt}</div></div>')
        js.append(f'tl.set("#{rid}", {{opacity: 0}}, 0);tl.to("#{rid}", {{opacity: 1, duration: .2}}, {t:.2f});'
                  f'tl.fromTo("#{rid}f", {{scaleX: 0}}, {{scaleX: 1, duration: .6, ease: "expo.out"}}, {t:.2f});' + _pop(f"#{rid}v", t + .35, 1.3))
        cues.append((t, "pop"))
    if b.get("note"):
        tn = T(cx, b, "w_note", cx.dur * .75)
        out.append(f'<div id="{P("nt")}" style="position:absolute;left:0;right:0;top:{y0 + len(rows) * gap + 10}px;text-align:center"><span style="display:inline-block;padding:10px 32px;'
                   f'border-radius:14px;background:{b.get("note_col", GOLD)};font:900 46px Montserrat;color:#1a1208;white-space:nowrap">{b["note"]}</span></div>')
        js.append(_pop(f"#{P('nt')}", tn, 1.4) + shake(cx, tn + .05, 8)); cues.append((tn, "boom"))
    return "".join(out), "".join(js), cues


def lf_amort(cx, b, P):
    """A transfer fee card splits into n yearly boxes. fee text, n, per text, w_go (boxes), w_card, note/w_note."""
    n, per = b["n"], b["per"]
    tc = T(cx, b, "w_card", .2)
    tg = T(cx, b, "w_go", tc + .8)
    gap = 20
    bw = min(230, (1600 - gap * (n - 1)) // n)
    x0 = (W - (bw * n + gap * (n - 1))) // 2
    out = [f'<div id="{P("cd")}" style="position:absolute;left:0;right:0;top:150px;text-align:center"><div style="display:inline-block;padding:18px 50px;border-radius:24px;'
           f'background:rgba(255,255,255,.08);border:4px solid {b.get("col", GOLD)}">'
           f'<div style="font:800 34px Montserrat;letter-spacing:.18em;color:rgba(255,255,255,.75);white-space:nowrap">{b.get("label", "TRANSFER FEE")}</div>'
           f'<div style="font:900 120px Montserrat;line-height:1.05;color:{b.get("col", GOLD)};white-space:nowrap">{b["fee"]}</div></div></div>']
    js = [_pop(f"#{P('cd')}", tc, 1.2)]
    cues = [(tc, "coin")]
    for k in range(n):
        bid = P(f"y{k}")
        out.append(f'<div id="{bid}" style="position:absolute;left:{x0 + k * (bw + gap)}px;top:470px;width:{bw}px;height:170px;border-radius:20px;background:rgba(255,255,255,.08);'
                   f'border:3px solid rgba(255,255,255,.25);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:6px">'
                   f'<div style="font:800 26px Montserrat;letter-spacing:.12em;color:rgba(255,255,255,.7);white-space:nowrap">YEAR {k + 1}</div>'
                   f'<div style="font:900 {b.get("per_size", 60)}px Montserrat;color:#fff;white-space:nowrap">{per}</div></div>')
        js.append(_pop(f"#{bid}", tg + k * b.get("step", .18), .6, -60))
    cues.append((tg, "riser"))
    if b.get("note"):
        tn = T(cx, b, "w_note", cx.dur * .75)
        out.append(f'<div id="{P("nt")}" style="position:absolute;left:0;right:0;top:700px;text-align:center"><span style="display:inline-block;padding:12px 36px;border-radius:16px;'
                   f'background:{b.get("note_col", GOLD)};font:900 54px Montserrat;color:#1a1208;white-space:nowrap">{b["note"]}</span></div>')
        js.append(_pop(f"#{P('nt')}", tn, 1.4) + shake(cx, tn + .05, 8)); cues.append((tn, "boom"))
    return "".join(out), "".join(js), cues


def lf_meter(cx, b, P):
    """Squad-cost-ratio style meter (0..vmax %). marks=[(pct, label, colour, above)], fills=[(pct, colour, word)]."""
    vmax = b.get("vmax", 130)
    L, Wd, top = 160, 1600, 520
    X = lambda v: L + Wd * v / vmax
    out = [f'<div style="position:absolute;left:0;right:0;top:200px;text-align:center"><div style="font:900 86px Montserrat;color:#fff;white-space:nowrap">{b["title"]}</div>'
           f'<div style="margin-top:8px;font:800 34px Montserrat;letter-spacing:.16em;color:rgba(255,255,255,.7);white-space:nowrap">{b.get("sub", "")}</div></div>'
           f'<div style="position:absolute;left:{L}px;top:{top}px;width:{Wd}px;height:110px;border-radius:20px;background:rgba(255,255,255,.08);border:3px solid rgba(255,255,255,.25)"></div>'
           f'<div id="{P("fl")}" style="position:absolute;left:{L}px;top:{top}px;width:{Wd}px;height:110px;border-radius:20px;background:{GREEN};transform-origin:0 50%"></div>'
           f'<div id="{P("pv")}" style="position:absolute;left:{L + 30}px;top:{top}px;height:110px;display:flex;align-items:center;font:900 64px Montserrat;color:#fff;white-space:nowrap;'
           f'text-shadow:0 4px 14px rgba(0,0,0,.6)">0%</div>']
    js, cues = [], []
    for k, (v, lab, col, above, w) in enumerate(b["marks"]):
        t = T(cx, {"w": w}, "w", .3 + k * .4) if w else .3 + k * .4
        mid = P(f"m{k}")
        ly = top - 92 if above else top + 130
        out.append(f'<div id="{mid}"><div style="position:absolute;left:{X(v) - 4:.0f}px;top:{top - 20}px;width:8px;height:150px;border-radius:4px;background:{col}"></div>'
                   f'<div style="position:absolute;left:{X(v) - 200:.0f}px;width:400px;top:{ly}px;text-align:center;font:900 34px Montserrat;letter-spacing:.06em;color:{col};white-space:nowrap">{lab}</div></div>')
        js.append(_pop(f"#{mid}", t, 1.3)); cues.append((t, "pop"))
    prev = 0
    js.append(f'tl.set("#{P("fl")}", {{scaleX: 0}}, 0);')
    for k, (v, col, w) in enumerate(b["fills"]):
        t = T(cx, {"w": w}, "w", 1 + k * 2)
        js.append(f'tl.to("#{P("fl")}", {{scaleX: {v / vmax:.4f}, backgroundColor: "{col}", duration: .9, ease: "power2.out"}}, {t:.2f});'
                  + _num_js(P, "pv", prev, v, t, .9, "", "%"))
        if k: js.append(shake(cx, t + .9, 12)); cues.append((t + .9, "boom"))
        cues.append((t, "riser")); prev = v
    return "".join(out), "".join(js), cues


def _statement_box(txt, size, col, bg=None):
    pad = "padding:10px 36px;border-radius:20px;" if bg else ""
    return (f'<div style="display:inline-block;{pad}background:{bg or "none"};font:900 {size}px Montserrat;letter-spacing:.02em;line-height:1.1;'
            f'color:{col};white-space:nowrap;text-shadow:0 10px 40px rgba(0,0,0,.55)">{txt}</div>')


def lf_statement(cx, b, P):
    """1-3 big centred lines, each popping on its word. lines=[(text, colour, word, size, bg)]."""
    lines = b["lines"]
    gap = b.get("gap", 40)
    hs = [l[3] * 1.1 + (20 if l[4] else 0) for l in lines]
    y = 500 - (sum(hs) + gap * (len(lines) - 1)) / 2
    out, js, cues = [], [], []
    for k, (txt, col, w, size, bg) in enumerate(lines):
        t = T(cx, {"w": w}, "w", .2 + k * .6)
        lid = P(f"l{k}")
        out.append(f'<div id="{lid}" style="position:absolute;left:0;right:0;top:{y:.0f}px;text-align:center">{_statement_box(txt, size, col, bg)}</div>')
        js.append(_pop(f"#{lid}", t, 1.25, 20)); cues.append((t, "boom" if bg else "whoosh"))
        if bg: js.append(shake(cx, t + .05, 8))
        y += hs[k] + gap
    return "".join(out), "".join(js), cues


def lf_chips(cx, b, P):
    """Optional title, then pills popping in rows on their words; the `hl` chip is gold, bigger, with a shake. chips=[(text, word)]."""
    chips = b["chips"]
    rows = b.get("rows") or [chips[i:i + 3] for i in range(0, len(chips), 3)]
    hl = b.get("hl")
    n_rows = len(rows) + (1 if b.get("note") else 0)
    y = 500 - (n_rows * 130) / 2 + (40 if b.get("title") else 0)
    out = []
    if b.get("title"):
        out.append(f'<div style="position:absolute;left:0;right:0;top:{y - 100:.0f}px;text-align:center;font:800 40px Montserrat;letter-spacing:.2em;color:rgba(255,255,255,.75)">{b["title"]}</div>')
    js, cues, k = [], [], 0
    for row in rows:
        spans = []
        for txt, w in row:
            t = T(cx, {"w": w}, "w", .3 + k * .5)
            cid = P(f"h{k}")
            big = (txt == hl)
            spans.append(f'<span id="{cid}" style="display:inline-block;margin:0 14px;padding:14px 34px;border-radius:18px;'
                         f'background:{GOLD if big else "rgba(255,255,255,.1)"};border:3px solid {GOLD if big else "rgba(255,255,255,.25)"};'
                         f'font:900 {58 if big else 46}px Montserrat;color:{"#1a1208" if big else "#fff"};white-space:nowrap">{txt}</span>')
            js.append(_pop(f"#{cid}", t, .6, 30)); cues.append((t, "boom" if big else "pop"))
            if big: js.append(shake(cx, t + .05, 10))
            k += 1
        out.append(f'<div style="position:absolute;left:0;right:0;top:{y:.0f}px;text-align:center">{"".join(spans)}</div>')
        y += 130
    if b.get("note"):
        tn = T(cx, b, "w_note", cx.dur * .75)
        out.append(f'<div id="{P("nt")}" style="position:absolute;left:0;right:0;top:{y + 10:.0f}px;text-align:center"><span style="display:inline-block;padding:12px 36px;border-radius:16px;'
                   f'background:{b.get("note_col", GOLD)};font:900 54px Montserrat;color:#1a1208;white-space:nowrap">{b["note"]}</span></div>')
        js.append(_pop(f"#{P('nt')}", tn, 1.4) + shake(cx, tn + .05, 8)); cues.append((tn, "boom"))
    return "".join(out), "".join(js), cues


def lf_deal(cx, b, P):
    """Broadcaster cards (name, games) slide in, an arrow, then the deal total and a note. parts=[(name, sub, colour, word)]."""
    out, js, cues = [], [], []
    for k, (name, sub, col, w) in enumerate(b["parts"]):
        t = T(cx, {"w": w}, "w", .3 + k * .5)
        cid = P(f"d{k}")
        out.append(f'<div id="{cid}" style="position:absolute;left:220px;top:{230 + k * 210}px;width:520px;height:170px;border-radius:26px;background:{col};'
                   f'box-shadow:0 24px 60px rgba(0,0,0,.5);display:flex;flex-direction:column;align-items:center;justify-content:center">'
                   f'<div style="font:900 72px Montserrat;color:#fff;white-space:nowrap">{name}</div>'
                   f'<div style="font:800 34px Montserrat;letter-spacing:.12em;color:rgba(255,255,255,.85);white-space:nowrap">{sub}</div></div>')
        js.append(f'tl.set("#{cid}", {{opacity: 0}}, 0);tl.fromTo("#{cid}", {{opacity: 0, x: -120}}, {{opacity: 1, x: 0, duration: .35, ease: "expo.out"}}, {t:.2f});')
        cues.append((t, "whoosh"))
    tt = T(cx, b, "w_total", 1.5)
    out.append(f'<svg id="{P("ar")}" style="position:absolute;left:790px;top:400px" width="160" height="90" viewBox="0 0 160 90"><path d="M0 35 H110 V10 L160 45 L110 80 V55 H0 Z" fill="{GOLD}"/></svg>'
               f'<div id="{P("tot")}" style="position:absolute;left:1000px;width:720px;top:300px;text-align:center">'
               f'<div style="font:900 190px Montserrat;line-height:1;color:{GOLD};white-space:nowrap;text-shadow:0 12px 50px rgba(0,0,0,.6)">{b["total"]}</div>'
               f'<div style="margin-top:16px;display:inline-block;padding:8px 26px;border-radius:12px;background:rgba(255,255,255,.1);border:2px solid rgba(255,255,255,.2);'
               f'font:900 40px Montserrat;letter-spacing:.14em;color:#fff;white-space:nowrap">{b["total_label"]}</div></div>')
    js.append(_pop(f"#{P('ar')}", tt - .2, .5) + _pop(f"#{P('tot')}", tt, 1.3) + shake(cx, tt + .1, 10)); cues.append((tt, "coin"))
    if b.get("note"):
        tn = T(cx, b, "w_note", cx.dur * .8)
        out.append(f'<div id="{P("nt")}" style="position:absolute;left:1000px;width:720px;top:620px;text-align:center"><span style="display:inline-block;padding:12px 30px;border-radius:16px;'
                   f'background:{GOLD};font:900 44px Montserrat;color:#1a1208;white-space:nowrap">{b["note"]}</span></div>')
        js.append(_pop(f"#{P('nt')}", tn, 1.3)); cues.append((tn, "pop"))
    return "".join(out), "".join(js), cues


def lf_parachute(cx, b, P):
    """A box labelled RELEGATED floats down under a parachute; the payment counts up beside it."""
    tg = T(cx, b, "w_go", .3)
    tn = T(cx, b, "w_num", cx.dur * .55)
    chute = (f'<div id="{P("pc")}" style="position:absolute;left:330px;top:120px;width:460px;height:620px">'
             '<svg width="460" height="360" viewBox="0 0 460 360"><path d="M20 170 Q230 -60 440 170 Q392 140 345 170 Q288 140 230 170 Q172 140 115 170 Q68 140 20 170 Z" fill="#e8343a"/>'
             '<path d="M115 170 Q230 -10 345 170" fill="#ffffff" opacity=".9"/><path d="M230 0 Q205 80 230 170" fill="none" stroke="rgba(0,0,0,.15)" stroke-width="6"/>'
             '<path d="M20 170 L180 330 M115 170 L195 330 M230 170 L230 330 M345 170 L265 330 M440 170 L280 330" stroke="#dfe6f2" stroke-width="4"/></svg>'
             f'<div style="position:absolute;left:150px;top:330px;width:160px;height:120px;border-radius:14px;background:#5b6b8c;border:4px solid #fff;'
             f'display:flex;align-items:center;justify-content:center;font:900 26px Montserrat;color:#fff;letter-spacing:.06em">RELEGATED</div></div>')
    num = (f'<div id="{P("nb")}" style="position:absolute;left:900px;width:760px;top:330px;text-align:center">'
           f'<div id="{P("n")}" style="font:900 190px Montserrat;line-height:1;color:{GREEN};white-space:nowrap;text-shadow:0 12px 50px rgba(0,0,0,.6)">£0M</div>'
           f'<div style="margin-top:20px;display:inline-block;padding:8px 26px;border-radius:12px;background:rgba(255,255,255,.1);border:2px solid rgba(255,255,255,.2);'
           f'font:900 40px Montserrat;letter-spacing:.12em;color:#fff;white-space:nowrap">{b.get("label", "YEAR ONE (REPORTED)")}</div></div>')
    js = (f'tl.set("#{P("pc")}", {{opacity: 0}}, 0);tl.fromTo("#{P("pc")}", {{opacity: 0, y: -500, rotation: -6}}, {{opacity: 1, y: 0, rotation: 0, duration: 1.6, ease: "power2.out"}}, {tg:.2f});'
          f'tl.to("#{P("pc")}", {{rotation: 3, y: 14, duration: 1.4, ease: "sine.inOut", yoyo: true, repeat: {max(1, int(cx.dur / 1.4))}}}, {tg + 1.6:.2f});'
          + _pop(f"#{P('nb')}", tn, 1.2) + _num_js(P, "n", 0, b["value"], tn, 1.0, "£", "M"))
    return chute + num, js, [(tg, "whoosh"), (tn, "coin")]


def _seat(col, w=70):
    return (f'<svg width="{w}" height="{w}" viewBox="0 0 100 100"><rect x="18" y="10" width="64" height="52" rx="12" fill="{col}"/>'
            f'<rect x="10" y="56" width="80" height="18" rx="8" fill="{col}"/><rect x="18" y="74" width="10" height="20" fill="{col}"/><rect x="72" y="74" width="10" height="20" fill="{col}"/></svg>')


def lf_seats(cx, b, P):
    """One gold premium seat = a row of ordinary season tickets popping in."""
    tl_, tr = T(cx, b, "w_left", .3), T(cx, b, "w_right", cx.dur * .6)
    n = b.get("n", 6)
    left = (f'<div id="{P("L")}" style="position:absolute;left:200px;top:250px;width:520px;height:440px;border-radius:30px;background:rgba(232,178,90,.14);border:4px solid {GOLD};'
            f'display:flex;flex-direction:column;align-items:center;justify-content:center;gap:16px">{_seat(GOLD, 220)}'
            f'<div style="font:900 52px Montserrat;color:{GOLD};white-space:nowrap">1 PREMIUM SEAT</div></div>'
            f'<div id="{P("eq")}" style="position:absolute;left:760px;top:400px;width:120px;text-align:center;font:900 130px Montserrat;color:#fff">=</div>')
    seats = "".join(f'<div id="{P(f"s{k}")}" style="display:inline-block;margin:10px">{_seat("#9fb0cf", 130)}</div>' for k in range(n))
    right = (f'<div style="position:absolute;left:920px;top:250px;width:800px;height:440px;border-radius:30px;background:rgba(255,255,255,.06);border:3px solid rgba(255,255,255,.2);'
             f'display:flex;flex-direction:column;align-items:center;justify-content:center">'
             f'<div style="width:620px;text-align:center">{seats}</div>'
             f'<div style="font:900 44px Montserrat;color:#fff;white-space:nowrap">SEVERAL SEASON TICKETS</div></div>')
    js = (_pop(f"#{P('L')}", tl_, 1.2) + _pop(f"#{P('eq')}", tr - .3, 1.5)
          + "".join(_pop(f"#{P(f's{k}')}", tr + k * .12, .4, 20) for k in range(n)))
    return left + right, js, [(tl_, "coin"), (tr, "pop")]


def lf_calendar(cx, b, P):
    """Two calendar pages: 29 JUNE (green tick, this year's accounts) vs 1 JULY (red cross, next year)."""
    out, js, cues = [], [], []
    for k, (day, month, verdict, col, mark, w) in enumerate(b["pages"]):
        t = T(cx, {"w": w}, "w", .4 + k * 1.2)
        cid = P(f"p{k}")
        x = 300 + k * 760
        out.append(f'<div id="{cid}" style="position:absolute;left:{x}px;top:200px;width:560px;text-align:center">'
                   f'<div style="width:420px;margin:0 auto;border-radius:30px;overflow:hidden;background:#f4f6fb;box-shadow:0 30px 70px rgba(0,0,0,.55)">'
                   f'<div style="height:100px;background:{col};font:900 56px Montserrat;letter-spacing:.12em;color:#fff;display:flex;align-items:center;justify-content:center">{month}</div>'
                   f'<div style="font:900 210px Montserrat;line-height:1.15;color:#0b1020">{day}</div></div>'
                   f'<div style="margin-top:28px;display:inline-flex;align-items:center;gap:16px;padding:10px 28px;border-radius:16px;background:{col}">'
                   f'<span style="font:900 52px Montserrat;color:#fff">{mark}</span><span style="font:900 40px Montserrat;color:#fff;white-space:nowrap">{verdict}</span></div></div>')
        js.append(_pop(f"#{cid}", t, .7, 40)); cues.append((t, "pop" if k == 0 else "stamp"))
    return "".join(out), "".join(js), cues


def lf_vbars(cx, b, P):
    """Grouped vertical bars: groups=[(label, [(bar_label, value, colour)], word)]. Shows income crashing while wages stay put."""
    base, hmax = 760, 470
    vmax = max(v for _, bars, _ in b["groups"] for _, v, _ in bars)
    out, js, cues = [], [], []
    gw = 560
    x0 = (W - gw * len(b["groups"]) - 160 * (len(b["groups"]) - 1)) // 2
    for g, (glab, bars, w) in enumerate(b["groups"]):
        t = T(cx, {"w": w}, "w", .4 + g * 1.5)
        gx = x0 + g * (gw + 160)
        out.append(f'<div style="position:absolute;left:{gx}px;width:{gw}px;top:{base + 20}px;text-align:center;font:900 42px Montserrat;letter-spacing:.08em;color:#fff;white-space:nowrap">{glab}</div>'
                   f'<div style="position:absolute;left:{gx}px;width:{gw}px;top:{base}px;height:6px;background:rgba(255,255,255,.5)"></div>')
        for k, (bl, v, col) in enumerate(bars):
            h = hmax * v / vmax
            bid = P(f"v{g}{k}")
            bx = gx + 40 + k * 260
            out.append(f'<div id="{bid}" style="position:absolute;left:{bx}px;top:{base - h:.0f}px;width:220px;height:{h:.0f}px;border-radius:16px 16px 0 0;background:{col};transform-origin:50% 100%"></div>'
                       f'<div id="{bid}l" style="position:absolute;left:{bx - 20}px;width:260px;top:{base - h - 64:.0f}px;text-align:center;font:900 40px Montserrat;color:{col};white-space:nowrap">{bl}</div>')
            js.append(f'tl.fromTo("#{bid}", {{scaleY: 0}}, {{scaleY: 1, duration: .6, ease: "expo.out"}}, {t + k * .25:.2f});' + _pop(f"#{bid}l", t + k * .25 + .4, 1.2))
        cues.append((t, "pop"))
    if b.get("note"):
        tn = T(cx, b, "w_note", cx.dur * .8)
        out.append(f'<div id="{P("nt")}" style="position:absolute;left:0;right:0;top:150px;text-align:center"><span style="display:inline-block;padding:12px 36px;border-radius:16px;'
                   f'background:{RED};font:900 50px Montserrat;color:#fff;white-space:nowrap">{b["note"]}</span></div>')
        js.append(_pop(f"#{P('nt')}", tn, 1.4) + shake(cx, tn + .05, 8)); cues.append((tn, "boom"))
    return "".join(out), "".join(js), cues


def lf_deduct(cx, b, P):
    """Club tiles with red points-deduction stamps underneath. items=[(club_key, stamp, name, word)]."""
    clubs = {c[0]: c for c in CLUBS}
    out, js, cues = [], [], []
    n = len(b["items"])
    for k, (key, stamp, sub, w) in enumerate(b["items"]):
        t = T(cx, {"w": w}, "w", .4 + k)
        x = (W - n * 420 - (n - 1) * 160) // 2 + k * 580
        cid = P(f"c{k}")
        out.append(f'<div id="{cid}" style="position:absolute;left:{x}px;top:170px;width:420px;text-align:center">'
                   f'<div style="transform:scale(2);transform-origin:50% 0;height:310px">{tile(*clubs[key])}</div>'
                   f'<div style="font:900 46px Montserrat;color:#fff;white-space:nowrap">{sub}</div></div>'
                   f'<div id="{cid}s" style="position:absolute;left:{x}px;width:420px;top:610px;text-align:center"><span style="display:inline-block;padding:4px 30px;border:8px solid {RED};border-radius:20px;'
                   f'background:rgba(20,0,0,.75);font:900 100px Montserrat;color:{RED};white-space:nowrap;transform:rotate(-6deg)">{stamp} PTS</span></div>')
        js.append(_pop(f"#{cid}", t - .5, .8, 30) + f'tl.set("#{cid}s", {{opacity: 0}}, 0);tl.fromTo("#{cid}s", {{opacity: 0, scale: 2}}, {{opacity: 1, scale: 1, duration: .22, ease: "back.out(2)"}}, {t:.2f});'
                  + shake(cx, t + .1, 12))
        cues.append((t, "stamp"))
    return "".join(out), "".join(js), cues

SCENES = {k: v for k, v in globals().items() if k.startswith("lf_")}


def compose(cx, b, P, story):
    """Wrap a scene body in the shared 16:9 look: background, slow camera push, chapter tag, brand."""
    body, js, cues = SCENES[b["art"]](cx, b, P)
    tag = b.get("tag_ch", "")
    html = f"""<template>
  <style>
    #root {{ position: absolute; inset: 0; overflow: hidden; font-family: 'Montserrat', sans-serif; color: {INK}; }}
  </style>
  <div id="root" data-composition-id="{cx.sid}" data-width="{W}" data-height="{H}" data-layout-allow-overlap>
    <div style="position:absolute;inset:0;background:radial-gradient(110% 90% at 50% 35%, #16285a 0%, #050914 70%)"></div>
    <div id="{P('glow')}" style="position:absolute;left:460px;top:-200px;width:1000px;height:1000px;border-radius:50%;background:radial-gradient(circle, rgba(108,171,221,.22) 0%, rgba(0,0,0,0) 62%)"></div>
    <div style="position:absolute;inset:0;background:radial-gradient(circle, rgba(255,255,255,.05) 0 2px, rgba(0,0,0,0) 3px) 0 0/44px 44px"></div>
    <div id="{P('cam')}" style="position:absolute;inset:0;transform-origin:960px 480px">{body}</div>
    {f'<div style="position:absolute;left:70px;top:50px;padding:8px 20px;border-radius:10px;border:2px solid {GOLD};font:800 26px Montserrat;letter-spacing:.16em;color:{GOLD}">{tag}</div>' if tag else ''}
    <div style="position:absolute;right:70px;top:54px;font:900 24px Montserrat;letter-spacing:.2em;color:rgba(255,255,255,.5)">DOOLIAN DOLLARS · FOOTBALL MONEY</div>
  </div>
  <script>
    (function () {{
      const tl = gsap.timeline({{ paused: true }});
      tl.fromTo("#{P('cam')}", {{scale: 1}}, {{scale: 1.04, duration: {cx.dur + .3:.2f}, ease: "none"}}, 0);
      tl.fromTo("#{P('glow')}", {{x: -80}}, {{x: 80, duration: {cx.dur:.2f}, ease: "none"}}, 0);
      {js}
      window.__timelines = window.__timelines || {{}};
      window.__timelines["{cx.sid}"] = tl;
    }})();
  </script>
</template>
"""
    return html, cues


def captions_html(groups, total, p):
    divs, js = [], []
    for gi, g in enumerate(groups):
        gid = f"cap-g{gi}"
        divs.append(f'<div id="{gid}" class="grp">' + " ".join(f'<span id="{gid}-w{k}" class="w">{t["text"]}</span>' for k, t in enumerate(g)) + '</div>')
        a, z = max(g[0]["start"], 0.12 if gi == 0 else 0), g[-1]["end"]
        js.append(f'tl.set("#{gid}", {{visibility: "visible", opacity: 1}}, {a:.3f});tl.set("#{gid}", {{opacity: 0, visibility: "hidden"}}, {z:.3f});')
        for k, t in enumerate(g):
            js.append(f'tl.set("#{gid}-w{k}", {{color: "{p["cap_hi"]}"}}, {t["start"]:.3f}); tl.set("#{gid}-w{k}", {{color: "#ffffff"}}, {t["end"]:.3f});')
    return f"""<template>
  <style>
    #root {{ position: absolute; inset: 0; pointer-events: none; }}
    .grp {{ position: absolute; left: 200px; right: 200px; top: 905px; text-align: center; font: 800 52px 'Montserrat', sans-serif; line-height: 1.15; color: #fff;
            -webkit-text-stroke: 10px #0a0a0a; paint-order: stroke fill; text-shadow: 0 6px 18px rgba(0,0,0,.55); opacity: 0; visibility: hidden; }}
    .w {{ display: inline-block; }}
  </style>
  <div id="root" data-composition-id="captions" data-width="{W}" data-height="{H}">{''.join(divs)}</div>
  <script>
    (function () {{
      const tl = gsap.timeline({{ paused: true }});
      {''.join(js)}
      window.__timelines = window.__timelines || {{}};
      window.__timelines["captions"] = tl;
    }})();
  </script>
</template>
"""
