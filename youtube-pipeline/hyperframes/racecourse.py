"""Racecourse illustration kit for The Money Game (horse racing episodes).

art_course is one full-frame, configurable shot: sky, grandstand with crowd, striped turf, rail,
birch fences, starting tape, finish post, a waving official, and galloping horses with jockeys
(two leg poses swapped every 0.1 s so they actually gallop). Every value comes from the beat dict
and a seeded hash, so frames are deterministic.

Beat keys (all optional):
  horses      number of runners (default 6)          lanes   rows of depth (default 3)
  x0, x1      start / end x of the pack (px)          spread  horizontal spread of the pack
  fence       x of a birch fence (horses jump it)     tape    x of the starting tape
  tape_snap   word at which the tape snaps            finish  x of the finish post
  stand       draw the grandstand (default True)      grey    0..1 desaturate (ghost shots)
  zoom        (from, to) camera scale                 pan     (from, to) camera x
  pull_up     list of horse indices that slow and fade
  official    x of an official waving a red flag      lead    index of a highlighted horse (gets a label)
  lead_label  text over the highlighted horse         lead_word  word that shows the label
"""
from scenes import blur_in

SILKS = ["#e3263f", "#f3c623", "#2f9e5b", "#3d8bfd", "#ff8a4c", "#a259ff", "#f6f1e7", "#11b5c9", "#ff5fa2", "#8bc34a"]
COATS = ["#2a1a10", "#3b2314", "#4a2b17", "#1c1410", "#5a3a22"]


def h(i, k=0):
    """Seeded 0..1 hash."""
    return (((i + 1) * 2654435761 + k * 40503) % 1000003) / 1000003


def horse_svg(id_, w, silk, coat, cap=None, num=""):
    """A horse and jockey facing right. Two leg groups (#id-a, #id-b) are toggled to gallop."""
    cap = cap or silk
    legs_a = ('<path d="M268 178 L330 246" /><path d="M252 184 L300 258" />'
              '<path d="M112 178 L62 246" /><path d="M132 184 L96 260" />')
    legs_b = ('<path d="M268 178 L252 254" /><path d="M252 184 L232 250" />'
              '<path d="M112 178 L150 250" /><path d="M132 184 L168 256" />')
    hgt = w * 300 / 400
    return f"""<svg id="{id_}" width="{w}" height="{hgt:.0f}" viewBox="0 0 400 300" style="position:absolute;overflow:visible">
      <ellipse cx="200" cy="292" rx="130" ry="10" fill="#000" opacity=".25"/>
      <g fill="none" stroke="{coat}" stroke-width="17" stroke-linecap="round">
        <g id="{id_}-a">{legs_a}</g><g id="{id_}-b" style="visibility:hidden">{legs_b}</g>
      </g>
      <g fill="{coat}">
        <path d="M92 132 Q36 118 22 176 Q58 150 98 152 Z"/>
        <ellipse cx="190" cy="152" rx="106" ry="48"/>
        <path d="M248 118 Q284 58 318 50 L346 70 Q320 92 302 156 Z"/>
        <path d="M316 46 Q352 38 380 70 Q386 84 372 88 L340 82 Q324 76 316 60 Z"/>
        <path d="M322 48 L330 22 L340 46 Z"/>
      </g>
      <path d="M300 66 Q330 74 360 80" stroke="#c9b08a" stroke-width="3" fill="none"/>
      <rect x="160" y="112" width="66" height="34" rx="4" fill="#f4f1ea"/>
      <text x="193" y="138" font-family="Archivo Black" font-size="24" text-anchor="middle" fill="#222">{num}</text>
      <path d="M190 104 L214 128 L200 146" stroke="#f1ede4" stroke-width="15" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
      <ellipse cx="208" cy="84" rx="36" ry="20" transform="rotate(-22 208 84)" fill="{silk}"/>
      <path d="M226 88 L270 106" stroke="{silk}" stroke-width="12" stroke-linecap="round"/>
      <circle cx="240" cy="58" r="16" fill="{cap}"/>
      <path d="M226 54 Q240 40 256 56 L262 60 L240 62 Z" fill="{cap}" opacity=".85"/>
    </svg>"""


def fence_svg(id_, w=300):
    return f"""<svg id="{id_}" width="{w}" height="{w * .55:.0f}" viewBox="0 0 300 165" style="position:absolute;overflow:visible">
      <path d="M8 160 Q4 40 40 30 Q60 6 90 26 Q120 2 150 24 Q180 0 210 24 Q240 4 262 30 Q298 40 292 160 Z" fill="#2f5a2a"/>
      <path d="M20 160 Q18 70 44 58 Q70 40 96 58 Q126 36 152 56 Q182 34 210 56 Q238 40 258 60 Q284 72 280 160 Z" fill="#3f7436" opacity=".9"/>
      <rect x="0" y="150" width="300" height="16" fill="#e9e2cf"/>
    </svg>"""


def official_svg(id_, w=220):
    return f"""<svg id="{id_}" width="{w}" height="{w * 1.8:.0f}" viewBox="0 0 220 396" style="position:absolute;overflow:visible">
      <circle cx="110" cy="70" r="34" fill="#e7c39c"/><path d="M76 60 Q110 20 144 60 Z" fill="#2b2b2b"/>
      <path d="M62 120 Q110 100 158 120 L170 270 L50 270 Z" fill="#26324a"/>
      <path d="M78 290 L72 390 M142 290 L148 390" stroke="#1b2233" stroke-width="26" stroke-linecap="round"/>
      <g id="{id_}-arm"><path d="M150 130 L196 40" stroke="#26324a" stroke-width="24" stroke-linecap="round"/>
        <path d="M196 40 L198 -60" stroke="#ddd" stroke-width="6"/><path d="M198 -60 L280 -40 L198 -12 Z" fill="#e3263f"/></g>
      <path d="M70 130 L30 60" stroke="#26324a" stroke-width="24" stroke-linecap="round"/>
      <path d="M96 86 Q110 98 124 86" stroke="#7a2a2a" stroke-width="6" fill="none"/>
    </svg>"""


def crowd_html(id_, y0, rows=6, cols=46, grey=0):
    dots = []
    for r in range(rows):
        for c in range(cols):
            k = r * cols + c
            col = SILKS[int(h(k, 3) * len(SILKS))] if h(k, 5) > .55 else ["#1f2733", "#3a4252", "#5a5f6a", "#d9d2c3"][int(h(k, 7) * 4)]
            x = c * 24 + (12 if r % 2 else 0) - 10
            dots.append(f'<div style="position:absolute;left:{x}px;top:{y0 + r * 22}px;width:16px;height:18px;border-radius:8px 8px 4px 4px;background:{col}"></div>')
    return f'<div id="{id_}">{"".join(dots)}</div>'


def art_course(cx, b, P):
    q = lambda n: f'"#{P(n)}"'
    dur = cx.dur + .4
    n, lanes = b.get("horses", 6), b.get("lanes", 3)
    x0, x1, spread = b.get("x0", -300), b.get("x1", 900), b.get("spread", 520)
    horizon = 760
    grey = b.get("grey", 0)
    # ---------- scenery
    sky = (f'<div style="position:absolute;left:0;right:0;top:0;height:{horizon + 40}px;'
           f'background:linear-gradient(180deg,#22364f 0%,#5f7d99 55%,#a9bccb 100%)"></div>')
    clouds = "".join(f'<div style="position:absolute;left:{int(h(i, 11) * 1100) - 150}px;top:{140 + int(h(i, 13) * 300)}px;width:{260 + int(h(i, 17) * 260)}px;'
                     f'height:{60 + int(h(i, 19) * 40)}px;border-radius:60px;background:rgba(255,255,255,{.12 + h(i, 23) * .12:.2f});filter:blur(6px)"></div>' for i in range(6))
    stand = ""
    if b.get("stand", True):
        stand = (f'<div style="position:absolute;left:-40px;width:1160px;top:{horizon - 250}px;height:250px">'
                 f'<div style="position:absolute;left:0;right:0;top:0;height:40px;background:#1a2230;clip-path:polygon(0 100%,4% 0,96% 0,100% 100%)"></div>'
                 f'<div style="position:absolute;left:20px;right:20px;top:40px;bottom:0;background:#2b3442"></div>'
                 + "".join(f'<div style="position:absolute;left:{40 + i * 150}px;top:40px;width:10px;bottom:0;background:#1a2230"></div>' for i in range(8))
                 + crowd_html(P("crowd"), 56, 8, 48) + '</div>')
    turf = (f'<div style="position:absolute;left:-200px;right:-200px;top:{horizon}px;bottom:-200px;'
            f'background:repeating-linear-gradient(100deg,#3d7a3a 0 140px,#357033 140px 280px)"></div>'
            f'<div style="position:absolute;left:-200px;right:-200px;top:{horizon}px;bottom:-200px;background:linear-gradient(180deg,rgba(0,0,0,.25),rgba(0,0,0,0) 30%,rgba(0,0,0,.35))"></div>')
    rail = (f'<div style="position:absolute;left:-200px;right:-200px;top:{horizon + 40}px;height:12px;background:#f4f1ea;box-shadow:0 4px 0 rgba(0,0,0,.2)"></div>'
            + "".join(f'<div style="position:absolute;left:{i * 120 - 60}px;top:{horizon + 40}px;width:10px;height:56px;background:#e6e1d4"></div>' for i in range(11)))
    parts = [sky, clouds, stand, turf, rail]
    js, cues = [], []
    # ---------- props
    fx = b.get("fence")
    if fx is not None:
        parts.append(f'<div style="position:absolute;left:{fx - 150}px;top:1040px">{fence_svg(P("fence"), 320)}</div>')
    tx = b.get("tape")
    if tx is not None:
        parts.append(f'<div id="{P("tapeL")}" style="position:absolute;left:{tx}px;top:900px;width:12px;height:760px;background:#f6f1e7;box-shadow:0 0 0 3px rgba(0,0,0,.15)"></div>')
        if b.get("tape_snap"):
            ts = cx.t(b["tape_snap"])
            js.append(f'tl.to({q("tapeL")}, {{rotation: 80, transformOrigin: "50% 0%", opacity: .0, duration: .35, ease: "power2.in"}}, {ts:.3f});')
            cues.append((ts, "whoosh"))
    fin = b.get("finish")
    if fin is not None:
        parts.append(f'<div style="position:absolute;left:{fin}px;top:640px;width:24px;height:1100px;background:repeating-linear-gradient(180deg,#f6f1e7 0 40px,#c8102e 40px 80px)"></div>'
                     f'<div style="position:absolute;left:{fin - 70}px;top:600px;width:164px;height:70px;border-radius:50%;background:#f6f1e7;border:8px solid #c8102e"></div>')
    # ---------- horses (back lanes first)
    pull = set(b.get("pull_up", []))
    lead = b.get("lead")
    order = sorted(range(n), key=lambda i: i % lanes)
    for i in order:
        lane = i % lanes
        scale = .62 + lane * .2
        w = int(400 * scale)
        y = 900 + lane * 170 + int(h(i, 2) * 40)
        off = -int(h(i, 1) * spread) - (i // lanes) * 60
        hid = P(f"h{i}")
        silk = SILKS[i % len(SILKS)]
        parts.append(f'<div id="{hid}-w" style="position:absolute;left:{x0 + off}px;top:{y}px">'
                     f'{horse_svg(hid, w, silk, COATS[i % len(COATS)], num=str(i + 1))}</div>')
        endx = x1 - x0
        speed = 1 + (h(i, 4) - .5) * .25
        if i in pull:
            js.append(f'tl.fromTo("#{hid}-w", {{x: 0}}, {{x: {endx * .45:.0f}, duration: {dur:.2f}, ease: "power2.out"}}, 0);'
                      f'tl.to("#{hid}-w", {{opacity: .18, duration: .5}}, {dur * .45:.2f});')
        else:
            js.append(f'tl.fromTo("#{hid}-w", {{x: 0}}, {{x: {endx * speed:.0f}, duration: {dur:.2f}, ease: "none"}}, 0);')
        # gallop: swap leg poses + bob
        phase = h(i, 6) * .1
        t = phase
        while t < dur:
            js.append(f'tl.set("#{hid}-a", {{visibility: "hidden"}}, {t:.2f});tl.set("#{hid}-b", {{visibility: "visible"}}, {t:.2f});'
                      f'tl.set("#{hid}-a", {{visibility: "visible"}}, {t + .1:.2f});tl.set("#{hid}-b", {{visibility: "hidden"}}, {t + .1:.2f});')
            t += .2
        js.append(f'tl.fromTo("#{hid}", {{y: 0}}, {{y: -14, duration: .1, ease: "sine.inOut", repeat: {int(dur / .1)}, yoyo: true}}, {phase:.2f});')
        # jump the fence if the horse passes it
        if fx is not None and i not in pull:
            start = x0 + off + w * .5
            if start < fx < start + endx * speed:
                tj = (fx - start) / (endx * speed) * dur
                js.append(f'tl.fromTo("#{hid}", {{rotation: 0}}, {{rotation: -12, duration: .18, ease: "sine.out"}}, {tj - .2:.2f});'
                          f'tl.to("#{hid}", {{rotation: 8, duration: .25, ease: "sine.inOut"}}, {tj:.2f});'
                          f'tl.to("#{hid}", {{rotation: 0, duration: .18}}, {tj + .25:.2f});'
                          f'tl.fromTo("#{hid}-w", {{y: 0}}, {{y: -150, duration: .3, ease: "sine.out", immediateRender: false}}, {tj - .2:.2f});'
                          f'tl.to("#{hid}-w", {{y: 0, duration: .3, ease: "sine.in"}}, {tj + .1:.2f});')
        if lead == i and b.get("lead_label"):
            tl_ = cx.t(b["lead_word"]) if b.get("lead_word") else .3
            parts.append(f'<div id="{hid}-lb" style="position:absolute;left:{x0 + off + w * .3:.0f}px;top:{y - 110}px;'
                         f'background:#c8102e;color:#fff;font:900 44px Montserrat;padding:6px 18px;border-radius:12px;white-space:nowrap">{b["lead_label"]} ↓</div>')
            js.append(f'tl.fromTo("#{hid}-lb", {{x: 0}}, {{x: {endx * speed:.0f}, duration: {dur:.2f}, ease: "none"}}, 0);'
                      f'tl.set("#{hid}-lb", {{opacity: 0}}, 0);tl.to("#{hid}-lb", {{opacity: 1, duration: .25}}, {tl_:.2f});')
    # ---------- official
    ox = b.get("official")
    if ox is not None:
        parts.append(f'<div style="position:absolute;left:{ox}px;top:1150px">{official_svg(P("off"), 260)}</div>')
        for k in range(int(dur / .3)):
            js.append(f'tl.to("#{P("off")}-arm", {{rotation: {14 if k % 2 else -14}, svgOrigin: "150 130", duration: .3, ease: "sine.inOut"}}, {k * .3:.2f});')
    # ---------- camera + grade
    z0, z1 = b.get("zoom", (1.0, 1.08)); p0, p1 = b.get("pan", (0, 0))
    filt = f"grayscale({grey}) brightness({1 - grey * .35:.2f})" if grey else "none"
    world = f'<div id="{P("world")}" style="position:absolute;inset:0;overflow:hidden;filter:{filt}">{"".join(parts)}</div>'
    js.insert(0, f'tl.fromTo({q("world")}, {{scale: {z0}, x: {p0}}}, {{scale: {z1}, x: {p1}, duration: {dur:.2f}, ease: "none"}}, 0);')
    vign = ('<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.55) 0%,rgba(0,0,0,0) 22%,'
            'rgba(0,0,0,0) 60%,rgba(0,0,0,.7) 100%)"></div>')
    return f'<div style="position:absolute;inset:0;overflow:hidden">{world}{vign}</div>', "".join(js), cues


def art_cash_rain(cx, b, P):
    """Banknotes (pound notes) pouring down the full frame."""
    from scenes import NOTE_CSS
    dur = cx.dur + .4
    notes, js = [], []
    for i in range(26):
        x = int(h(i, 31) * 980) - 60; rot = int((h(i, 37) - .5) * 70); d = .9 + h(i, 41) * .8; t0 = h(i, 43) * (dur * .6)
        nid = P(f"n{i}")
        notes.append(f'<div id="{nid}" class="note" style="left:{x}px;top:-180px;transform:none"><span>£50</span><b>POUNDS</b></div>')
        js.append(f'tl.fromTo("#{nid}", {{y: 0, rotation: {rot}}}, {{y: {2200 + int(h(i, 47) * 200)}, rotation: {rot + 160}, duration: {d * 2.2:.2f}, ease: "none"}}, {t0:.2f});')
    css = f'<style>{NOTE_CSS}.note span{{font-size:40px}}</style>'
    return css + "".join(notes), "".join(js), [(0.1, "coin")]
