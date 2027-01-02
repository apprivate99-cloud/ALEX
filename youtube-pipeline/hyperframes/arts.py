"""Illustration library for story shorts. Every art function is art_<name>(cx, b, P) -> (html, js, cues).

P(name) gives a unique element id. Coordinates are the full 1080x1920 frame.
Picture zone: about y 600-1250, centred on x 540. Full-bleed arts may cover the whole frame.
Times come from the narration: cx.t("word") is when the narrator says that word (scene-local seconds).
"""
from scenes import blur_in, slam, NOTE_CSS, note_html


def T(cx, b, key, default):
    """Scene-local time of the word named by b[key], else `default` seconds."""
    return cx.t(b[key]) if b.get(key) else default


# ------------------------------------------------------------------ primitives
def person(id_, w=340, coat="#22262e", skin="#e7c39c", hat="fedora", hatc="#15171c", band="#b8323f",
           glasses=False, tache=True, tie="#c8323f", hair="#2a1d14"):
    h = w * 460 / 400
    hats = {
        "fedora": f'<ellipse cx="200" cy="168" rx="118" ry="20" fill="{hatc}"/><path d="M122 168 Q126 92 200 92 Q274 92 278 168 Z" fill="{hatc}"/><rect x="124" y="146" width="152" height="18" fill="{band}"/>',
        "bowler": f'<ellipse cx="200" cy="172" rx="100" ry="16" fill="{hatc}"/><path d="M128 172 Q128 92 200 92 Q272 92 272 172 Z" fill="{hatc}"/>',
        "boater": f'<ellipse cx="200" cy="170" rx="128" ry="18" fill="{hatc}"/><rect x="132" y="112" width="136" height="58" rx="8" fill="{hatc}"/><rect x="132" y="140" width="136" height="16" fill="{band}"/>',
        "beret": f'<ellipse cx="188" cy="166" rx="96" ry="36" fill="{hatc}"/><circle cx="186" cy="130" r="9" fill="{hatc}"/>',
        "none": f'<path d="M136 214 Q138 150 200 148 Q262 150 264 214 Q240 180 200 180 Q160 180 136 214 Z" fill="{hair}"/>',
    }
    gl = ('<circle cx="176" cy="232" r="19" fill="none" stroke="#1b1b1b" stroke-width="6"/><circle cx="224" cy="232" r="19" fill="none" stroke="#1b1b1b" stroke-width="6"/>'
          '<path d="M195 232 L205 232" stroke="#1b1b1b" stroke-width="6"/>') if glasses else \
         ('<path d="M162 230 Q176 222 190 230" stroke="#2a1d14" stroke-width="7" fill="none" stroke-linecap="round"/>'
          '<path d="M210 230 Q224 222 238 230" stroke="#2a1d14" stroke-width="7" fill="none" stroke-linecap="round"/>')
    ts = '<path d="M164 266 Q200 250 236 266 Q200 278 164 266 Z" fill="#2a1d14"/>' if tache else '<path d="M178 274 Q200 284 222 274" stroke="#8a4a3a" stroke-width="6" fill="none" stroke-linecap="round"/>'
    return f"""<svg id="{id_}" width="{w}" height="{h:.0f}" viewBox="0 0 400 460">
      <path d="M30 460 Q50 322 200 306 Q350 322 370 460 Z" fill="{coat}"/>
      <path d="M160 312 L200 420 L240 312 Z" fill="#f4efe6"/><path d="M191 330 L200 420 L209 330 Z" fill="{tie}"/>
      <path d="M160 312 L200 420 L150 460 L120 330 Z" fill="rgba(0,0,0,.25)"/><path d="M240 312 L200 420 L250 460 L280 330 Z" fill="rgba(0,0,0,.25)"/>
      <rect x="176" y="270" width="48" height="46" fill="{skin}"/>
      <ellipse cx="200" cy="232" rx="64" ry="74" fill="{skin}"/>
      {gl}{ts}{hats[hat]}
    </svg>"""


def mini(id_, w=110, col="#5f7a9a", skin="#e7c39c"):
    """Small figure for crowds."""
    return f"""<svg id="{id_}" width="{w}" height="{w * 1.3:.0f}" viewBox="0 0 100 130"><circle cx="50" cy="34" r="24" fill="{skin}"/>
      <path d="M8 130 Q12 70 50 66 Q88 70 92 130 Z" fill="{col}"/></svg>"""


def cash_stack(id_, w=300, n=4):
    rows = "".join(f'<rect x="{10 + (k % 2) * 6}" y="{150 - k * 34}" width="270" height="40" rx="6" fill="#7fb07a" stroke="#3f6b3c" stroke-width="5"/>'
                   f'<rect x="120" y="{150 - k * 34}" width="50" height="40" fill="#c94a52"/>' for k in range(n))
    return f'<svg id="{id_}" width="{w}" height="{w * 0.65:.0f}" viewBox="0 0 290 195">{rows}</svg>'


def coupon(id_, w=420, top="INTERNATIONAL", sub="REPLY COUPON", col="#2f6fb0"):
    return f"""<div id="{id_}" style="position:absolute;width:{w}px;height:{w * .62:.0f}px;background:#f3ead7;border-radius:10px;
      box-shadow:0 22px 44px rgba(0,0,0,.45);outline:6px dashed #f3ead7;outline-offset:6px;display:flex;flex-direction:column;align-items:center;justify-content:center;color:{col};text-align:center">
      <div style="font:900 {w * .085:.0f}px 'Montserrat';letter-spacing:.06em">{top}</div>
      <div style="font:900 {w * .11:.0f}px 'Playfair Display'">{sub}</div>
      <div style="margin-top:10px;width:70%;height:6px;background:{col};opacity:.5"></div></div>"""


def newspaper(id_, w, title, headline, red_line="", date=""):
    return f"""<div class="card" id="{id_}" style="width:{w}px;padding:34px 40px">
        <div style="font:900 60px 'Playfair Display';text-align:center;border-bottom:5px double #1d1a16;padding-bottom:8px">{title}</div>
        <div style="font:700 22px 'Montserrat';letter-spacing:.3em;text-align:center;margin:10px 0 16px">{date}</div>
        <div style="font:900 70px 'Playfair Display';line-height:1.02;text-align:center">{headline}{'<br/><span style="color:#d4243c">' + red_line + '</span>' if red_line else ''}</div>
        {''.join('<div style="display:flex;gap:18px;margin-top:16px">' + ''.join('<div style="flex:1;height:10px;background:#bdb3a2;border-radius:5px"></div>' for _ in range(3)) + '</div>' for _ in range(2))}
      </div>"""


def frame_painting(id_, w=520):
    h = w * 1.25
    return f"""<svg id="{id_}" width="{w}" height="{h:.0f}" viewBox="0 0 400 500">
      <defs><linearGradient id="{id_}-f" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#e2b866"/><stop offset=".5" stop-color="#8f6424"/><stop offset="1" stop-color="#d9a955"/></linearGradient>
      <radialGradient id="{id_}-b" cx=".45" cy=".4" r=".8"><stop offset="0" stop-color="#4a4a3a"/><stop offset="1" stop-color="#151510"/></radialGradient></defs>
      <rect x="0" y="0" width="400" height="500" rx="10" fill="url(#{id_}-f)"/><rect x="26" y="26" width="348" height="448" fill="#5a3d16"/>
      <rect x="40" y="40" width="320" height="420" fill="url(#{id_}-b)"/>
      <path d="M90 460 Q110 330 200 318 Q290 330 310 460 Z" fill="#c9a24a"/>
      <ellipse cx="205" cy="250" rx="58" ry="72" fill="#e6c9a5"/>
      <path d="M140 250 Q138 160 210 158 Q272 162 268 236 Q250 196 205 196 Q160 200 150 270 Z" fill="#2f5fa8"/>
      <path d="M262 190 Q300 150 282 120 Q252 150 246 186 Z" fill="#e8c35a"/>
      <circle cx="160" cy="292" r="7" fill="#f6f2e6"/>
      <path d="M186 246 Q194 242 202 246" stroke="#3a2a1f" stroke-width="4" fill="none"/><path d="M216 246 Q224 242 232 246" stroke="#3a2a1f" stroke-width="4" fill="none"/>
      <path d="M200 290 Q210 296 222 290" stroke="#a5523f" stroke-width="5" fill="none" stroke-linecap="round"/>
    </svg>"""


def easel(id_, w=420):
    return f"""<svg id="{id_}" width="{w}" height="{w * 1.3:.0f}" viewBox="0 0 400 520">
      <path d="M200 20 L60 520 M200 20 L340 520 M200 20 L200 520" stroke="#7a4b2a" stroke-width="16" stroke-linecap="round"/>
      <rect x="70" y="80" width="260" height="300" fill="#f1e8d6" stroke="#5a3a20" stroke-width="8"/>
      <rect x="60" y="376" width="280" height="18" fill="#5a3a20"/></svg>"""


def tank(id_, w=420, water=0.82, oil_col="#e09a3c", water_col="#3f86c9", cut=True):
    """Oil storage tank. With cut=True a cutaway shows the oil layer on top and water underneath."""
    H, top = 520, 70
    body = H - top - 20
    wy = top + body * (1 - water)
    inner = (f'<rect id="{id_}-oil" x="70" y="{top + 30}" width="260" height="{body - 30}" fill="{oil_col}"/>'
             f'<rect id="{id_}-water" x="70" y="{wy:.0f}" width="260" height="{top + body - wy:.0f}" fill="{water_col}"/>'
             f'<path d="M70 {wy:.0f} Q135 {wy - 10:.0f} 200 {wy:.0f} T330 {wy:.0f}" stroke="#bfe3ff" stroke-width="5" fill="none" id="{id_}-line"/>') if cut else ""
    return f"""<svg id="{id_}" width="{w}" height="{w * H / 400:.0f}" viewBox="0 0 400 {H}">
      <defs><linearGradient id="{id_}-s" x1="0" x2="1"><stop offset="0" stop-color="#6d7a88"/><stop offset=".45" stop-color="#c9d3dc"/><stop offset="1" stop-color="#5b6672"/></linearGradient>
      <clipPath id="{id_}-c"><rect x="70" y="{top + 30}" width="260" height="{body - 30}"/></clipPath></defs>
      <rect x="40" y="{top}" width="320" height="{body}" fill="url(#{id_}-s)"/>
      <ellipse cx="200" cy="{top}" rx="160" ry="34" fill="#dfe6ec"/><ellipse cx="200" cy="{top + body}" rx="160" ry="34" fill="#5b6672"/>
      {''.join(f'<path d="M40 {top + 80 * k} Q200 {top + 80 * k + 34} 360 {top + 80 * k}" stroke="rgba(0,0,0,.18)" stroke-width="4" fill="none"/>' for k in range(1, 6))}
      <g clip-path="url(#{id_}-c)" id="{id_}-cut">{inner}</g>
      {'<rect x="70" y="' + str(top + 30) + '" width="260" height="' + str(body - 30) + '" fill="none" stroke="#2b333b" stroke-width="8" stroke-dasharray="18 12"/>' if cut else ''}
    </svg>"""


def chart(id_, w=760, h=440, pts=((0, .2), (.3, .3), (.55, .25), (.7, .85), (1, .9)), col="#e3263f"):
    path = " ".join(f"{'M' if k == 0 else 'L'}{x * w:.0f} {y * h:.0f}" for k, (x, y) in enumerate(pts))
    grid = "".join(f'<line x1="0" x2="{w}" y1="{h * k / 4:.0f}" y2="{h * k / 4:.0f}" stroke="rgba(255,255,255,.12)" stroke-width="2"/>' for k in range(5))
    return f"""<svg id="{id_}" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{grid}
      <path id="{id_}-ln" d="{path}" fill="none" stroke="{col}" stroke-width="14" stroke-linejoin="round" stroke-linecap="round" pathLength="1" stroke-dasharray="1 1.2" stroke-dashoffset="1.1"/></svg>"""


def bars(id_, w=520, h=640):
    rods = "".join(f'<rect x="{30 + k * (w - 60) / 6:.0f}" y="0" width="22" height="{h}" rx="10" fill="#7d8792"/>' for k in range(7))
    return f'<svg id="{id_}" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><rect x="0" y="40" width="{w}" height="26" fill="#5b6672"/><rect x="0" y="{h - 66}" width="{w}" height="26" fill="#5b6672"/>{rods}</svg>'


def gavel(id_, w=360):
    return f"""<svg id="{id_}" width="{w}" height="{w * .8:.0f}" viewBox="0 0 360 290">
      <g id="{id_}-head"><rect x="40" y="30" width="200" height="90" rx="20" fill="#7a4b2a" transform="rotate(-25 140 75)"/>
      <rect x="160" y="90" width="170" height="26" rx="12" fill="#5a3a20" transform="rotate(-25 140 75)"/></g>
      <rect x="40" y="240" width="280" height="40" rx="12" fill="#5a3a20"/></svg>"""


def officer_cap(id_, w=360):
    return f"""<svg id="{id_}" width="{w}" height="{w * .6:.0f}" viewBox="0 0 360 216">
      <path d="M30 120 Q40 20 180 14 Q320 20 330 120 Z" fill="#9aa39a"/><rect x="40" y="110" width="280" height="40" fill="#3b403b"/>
      <path d="M60 150 Q180 220 300 150 Z" fill="#1d201d"/><path d="M90 128 L270 128" stroke="#c9a24a" stroke-width="8"/></svg>"""


# ------------------------------------------------------------------ arts: Charles Ponzi
def art_ponzi_hero(cx, b, P):
    html = f"""
      <div id="{P('sky')}" style="position:absolute;inset:0;background:linear-gradient(180deg,#0e3a2c 0%,#072019 55%,#03100b 100%)"></div>
      <div id="{P('rays')}" style="position:absolute;left:-460px;top:180px;width:2000px;height:2000px;background:repeating-conic-gradient(from 0deg at 50% 50%,rgba(120,230,170,.10) 0deg 8deg,rgba(0,0,0,0) 8deg 18deg)"></div>
      <div id="{P('cash')}" style="position:absolute;left:0;right:0;top:1130px;display:flex;justify-content:center;gap:10px">{cash_stack(P('c1'), 320, 5)}{cash_stack(P('c2'), 320, 6)}{cash_stack(P('c3'), 320, 4)}</div>
      <div id="{P('man')}" style="position:absolute;left:190px;top:600px">{person(P('ms'), 700, coat="#2b2f38", hat="boater", hatc="#d8c08f", band="#20252c")}</div>
    """
    js = (f'tl.fromTo({cx.q(P("rays")[len(cx.sid) + 1:])}, {{rotation: 0}}, {{rotation: 12, duration: {cx.dur:.2f}, ease: "none"}}, 0);'
          f'tl.fromTo({cx.q(P("man")[len(cx.sid) + 1:])}, {{scale: 1.08, y: 20}}, {{scale: 1, y: 0, duration: 1.4, ease: "power3.out"}}, 0);')
    return html, js, []


def art_boston_ad(cx, b, P):
    t50, t45 = T(cx, b, "w50", 1.2), T(cx, b, "w45", 2.0)
    html = f"""
      <div id="{P('ad')}" class="card" style="left:120px;top:560px;width:840px;height:700px;padding:40px;text-align:center;background:#f1e6cc">
        <div style="font:900 34px 'Montserrat';letter-spacing:.3em;color:#7a2a2a">BOSTON · 1920</div>
        <div style="font:900 64px 'Playfair Display';margin-top:14px">INVEST NOW</div>
        <div id="{P('n50')}" style="font:400 260px 'League Gothic';line-height:.9;color:#c8233b;margin-top:10px">50%</div>
        <div style="font:900 48px 'Montserrat'">PROFIT IN</div>
        <div id="{P('n45')}" style="font:400 150px 'League Gothic';line-height:.95;color:#1d1a16">45 DAYS</div>
      </div>
    """
    js = (f'tl.fromTo({cx.q(P("ad")[len(cx.sid) + 1:])}, {{opacity: 0, y: 220, rotation: 6}}, {{opacity: 1, y: 0, rotation: -2, duration: .8, ease: "expo.out"}}, 0.05);'
          f'tl.fromTo({cx.q(P("n50")[len(cx.sid) + 1:])}, {{scale: .4, opacity: 0}}, {{scale: 1, opacity: 1, duration: .45, ease: "back.out(1.8)"}}, {t50:.3f});'
          f'tl.fromTo({cx.q(P("n45")[len(cx.sid) + 1:])}, {{scale: .4, opacity: 0}}, {{scale: 1, opacity: 1, duration: .45, ease: "back.out(1.8)"}}, {t45:.3f});')
    return html, js, [(t50, "pop"), (t45, "pop")]


def art_coupons(cx, b, P):
    ta, ts = T(cx, b, "w_abroad", 1.4), T(cx, b, "w_swap", 2.4)
    html = f"""
      <div class="lbl" id="{P('l1')}" style="top:610px;left:-280px;font-size:44px">ABROAD</div>
      <div class="lbl" id="{P('l2')}" style="top:610px;left:280px;font-size:44px">AMERICA</div>
      <div id="{P('cp')}" style="position:absolute;left:120px;top:720px">{coupon(P('cps'), 360)}</div>
      <div id="{P('arrow')}" style="position:absolute;left:470px;top:820px;font:900 120px 'Archivo Black';color:#7fe0a8">➜</div>
      <div id="{P('cash')}" style="position:absolute;left:640px;top:760px">{cash_stack(P('cs'), 320, 4)}</div>
      <div class="lbl" id="{P('cheap')}" style="top:1010px;left:-280px;font-size:40px;color:#7fe0a8">BUY CHEAP</div>
      <div class="lbl" id="{P('more')}" style="top:1010px;left:280px;font-size:40px;color:#7fe0a8">CASH IN</div>
    """
    q = lambda n: cx.q(P(n)[len(cx.sid) + 1:])
    js = (blur_in(q("cp"), 0.05, .6) + blur_in(q("l1"), 0.1, .4, 10)
          + f'tl.set([{q("arrow")}, {q("cash")}, {q("l2")}, {q("more")}, {q("cheap")}], {{opacity: 0}}, 0);'
          + blur_in(q("cheap"), ta, .4, 10)
          + f'tl.fromTo({q("arrow")}, {{opacity: 0, x: -60}}, {{opacity: 1, x: 0, duration: .4, ease: "expo.out"}}, {ts - 0.2:.3f});'
          + blur_in(q("cash"), ts, .5) + blur_in(q("l2"), ts, .4, 10) + blur_in(q("more"), ts + .1, .4, 10))
    return html, js, [(ts, "coin")]


def art_money_flow(cx, b, P):
    tn = T(cx, b, "w_new", 1.2)
    q = lambda n: cx.q(P(n)[len(cx.sid) + 1:])
    old = "".join(f'<div id="{P(f"o{k}")}" style="position:absolute;left:{330 + k * 160}px;top:600px">{mini(P(f"os{k}"), 120, "#4a6b8a")}</div>' for k in range(3))
    new = "".join(f'<div id="{P(f"n{k}")}" style="position:absolute;left:{150 + k * 160}px;top:1030px">{mini(P(f"ns{k}"), 110, "#3f8a62")}</div>' for k in range(5))
    coins = "".join(f'<div id="{P(f"c{k}")}" class="coin" style="position:absolute;left:{210 + k * 160}px;top:1000px;width:56px;height:56px;border-radius:50%;background:radial-gradient(circle at 35% 35%,#bfeacb,#3f8a62);border:5px solid #2a5e43;font:900 30px Montserrat;color:#103a24;display:flex;align-items:center;justify-content:center">$</div>' for k in range(5))
    html = f"""
      <div class="lbl" id="{P('lo')}" style="top:780px;font-size:40px">OLD INVESTORS</div>
      {old}
      <div id="{P('ar')}" style="position:absolute;left:470px;top:840px;font:900 150px 'Archivo Black';color:#7fe0a8;line-height:1">⬆</div>
      {new}{coins}
      <div class="lbl" id="{P('ln')}" style="top:1200px;font-size:40px">NEW INVESTORS</div>
    """
    js = ("".join(blur_in(q(f"o{k}"), 0.05 + k * .08, .5) for k in range(3)) + blur_in(q("lo"), .2, .4, 10)
          + f'tl.set([{",".join(q(f"n{k}") for k in range(5))}, {q("ln")}, {q("ar")}], {{opacity: 0}}, 0); tl.set(".coin", {{opacity: 0}}, 0);'
          + "".join(blur_in(q(f"n{k}"), tn + k * .07, .5) for k in range(5)) + blur_in(q("ln"), tn + .2, .4, 10)
          + blur_in(q("ar"), tn + .3, .4, 20)
          + "".join(f'tl.fromTo({q(f"c{k}")}, {{opacity: 0, x: 0, y: 0}}, {{opacity: 1, x: {(420 - (210 + k * 160)) * .6:.0f}, y: -330, duration: .9, ease: "power2.inOut"}}, {tn + .5 + k * .1:.3f});'
                    f'tl.to({q(f"c{k}")}, {{opacity: 0, duration: .2}}, {tn + 1.4 + k * .1:.3f});' for k in range(5)))
    return html, js, [(tn + .5, "coin")]


def art_cash_big(cx, b, P):
    html = f'<div id="{P("cs")}" style="position:absolute;left:0;right:0;top:980px;display:flex;justify-content:center;opacity:.9">{cash_stack(P("c1"), 300, 5)}{cash_stack(P("c2"), 300, 7)}{cash_stack(P("c3"), 300, 4)}</div>'
    return html, blur_in(cx.q(P("cs")[len(cx.sid) + 1:]), 0, .6, 60), []


def art_crash_news(cx, b, P):
    tc = T(cx, b, "w_crash", 1.4)
    q = lambda n: cx.q(P(n)[len(cx.sid) + 1:])
    html = f"""
      <div id="{P('np')}" style="position:absolute;left:130px;top:560px">{newspaper(P('nps'), 820, 'THE BOSTON POST', 'PONZI SCHEME', 'UNDER FIRE', 'AUGUST 1920')}</div>
      <div id="{P('ch')}" style="position:absolute;left:160px;top:640px">{chart(P('chs'), 760, 520, ((0, .1), (.25, .15), (.45, .05), (.6, .2), (.75, .7), (1, 1)))}</div>
    """
    js = (f'tl.fromTo({q("np")}, {{opacity: 0, y: 200, rotation: -6}}, {{opacity: 1, y: 0, rotation: -2, duration: .7, ease: "expo.out"}}, 0.05);'
          f'tl.set({q("ch")}, {{opacity: 0}}, 0);'
          f'tl.to({q("np")}, {{opacity: .25, scale: .94, filter: "blur(6px)", duration: .4, ease: "power2.inOut"}}, {tc - .2:.3f});'
          f'tl.to({q("ch")}, {{opacity: 1, duration: .15}}, {tc - .2:.3f});'
          f'tl.to("#{P("chs")}-ln", {{strokeDashoffset: 0, duration: 1.0, ease: "power2.in"}}, {tc - .2:.3f});')
    return html, js, [(tc + .6, "thud")]


# ------------------------------------------------------------------ arts: Han van Meegeren
def art_painting_hero(cx, b, P):
    q = lambda n: cx.q(P(n)[len(cx.sid) + 1:])
    html = f"""
      <div style="position:absolute;inset:0;background:radial-gradient(90% 60% at 50% 55%,#4a2d1c 0%,#1a0e08 70%,#080403 100%)"></div>
      <div id="{P('spot')}" style="position:absolute;left:40px;top:420px;width:1000px;height:1100px;background:radial-gradient(ellipse at 50% 40%,rgba(255,226,170,.28),rgba(0,0,0,0) 60%)"></div>
      <div id="{P('pt')}" style="position:absolute;left:230px;top:700px">{frame_painting(P('pts'), 620)}</div>
    """
    js = f'tl.fromTo({q("pt")}, {{scale: 1.1}}, {{scale: 1, duration: 1.5, ease: "power3.out"}}, 0);'
    return html, js, []


def art_painter(cx, b, P):
    q = lambda n: cx.q(P(n)[len(cx.sid) + 1:])
    html = f"""
      <div id="{P('es')}" style="position:absolute;left:520px;top:640px">{easel(P('ess'), 400)}</div>
      <div id="{P('pm')}" style="position:absolute;left:110px;top:700px">{person(P('pms'), 440, coat="#3a2f28", hat="none", hair="#8a6a4a", tache=False, tie="#2f5fa8")}</div>
    """
    return html, blur_in(q("es"), 0.05, .6) + blur_in(q("pm"), 0.15, .6, 60), []


def art_gallery(cx, b, P):
    tm = T(cx, b, "w_master", 2.0)
    q = lambda n: cx.q(P(n)[len(cx.sid) + 1:])
    html = f"""
      <div style="position:absolute;left:0;right:0;top:1180px;height:12px;background:#3a2417"></div>
      <div id="{P('p1')}" style="position:absolute;left:330px;top:560px">{frame_painting(P('p1s'), 420)}</div>
      <div id="{P('e1')}" style="position:absolute;left:90px;top:960px">{mini(P('e1s'), 150, "#4a5a6a")}</div>
      <div id="{P('e2')}" style="position:absolute;left:830px;top:960px">{mini(P('e2s'), 150, "#5a4a6a")}</div>
    """
    js = blur_in(q("p1"), 0.05, .6) + blur_in(q("e1"), .4, .5, 60) + blur_in(q("e2"), .5, .5, 60)
    return html, js, []


def art_cap(cx, b, P):
    q = lambda n: cx.q(P(n)[len(cx.sid) + 1:])
    html = f'<div id="{P("cp")}" style="position:absolute;left:330px;top:1000px;opacity:.95">{officer_cap(P("cps"), 420)}</div>'
    return html, blur_in(q("cp"), 0.1, .6, 60), []


def art_jail(cx, b, P):
    q = lambda n: cx.q(P(n)[len(cx.sid) + 1:])
    html = f"""
      <div id="{P('pm')}" style="position:absolute;left:300px;top:640px">{person(P('pms'), 480, coat="#3a2f28", hat="none", hair="#8a6a4a", tache=False, tie="#2f5fa8")}</div>
      <div id="{P('br')}" style="position:absolute;left:280px;top:580px">{bars(P('brs'), 520, 640)}</div>
    """
    js = blur_in(q("pm"), 0.05, .6) + f'tl.fromTo({q("br")}, {{y: -800}}, {{y: 0, duration: .5, ease: "bounce.out"}}, 0.3);'
    return html, js, [(0.75, "thud")]


def art_easel_court(cx, b, P):
    tw = T(cx, b, "w_witness", 1.6)
    q = lambda n: cx.q(P(n)[len(cx.sid) + 1:])
    crowd = "".join(f'<div id="{P(f"w{k}")}" style="position:absolute;left:{120 + k * 190}px;top:1080px">{mini(P(f"ws{k}"), 130, ["#4a5a6a", "#5a4a3a", "#3a4a5a", "#5a3a4a", "#4a4a3a"][k])}</div>' for k in range(5))
    html = f"""
      <div id="{P('es')}" style="position:absolute;left:340px;top:560px">{easel(P('ess'), 400)}</div>
      <svg width="1080" height="1920" style="position:absolute;left:0;top:0"><path id="{P('brush')}" d="M430 700 C470 640 520 760 560 680 S640 760 650 700" fill="none" stroke="#2f5fa8" stroke-width="16" stroke-linecap="round" pathLength="1" stroke-dasharray="1 1.2" stroke-dashoffset="1.1"/></svg>
      {crowd}
    """
    js = (blur_in(q("es"), 0.05, .6) + f'tl.to({q("brush")}, {{strokeDashoffset: 0, duration: 1.2, ease: "power2.inOut"}}, 0.5);'
          + f'tl.set([{",".join(q(f"w{k}") for k in range(5))}], {{opacity: 0}}, 0);'
          + "".join(blur_in(q(f"w{k}"), tw + k * .08, .5, 60) for k in range(5)))
    return html, js, []


def art_gavel(cx, b, P):
    tg = T(cx, b, "w_gavel", 1.0)
    q = lambda n: cx.q(P(n)[len(cx.sid) + 1:])
    html = f'<div id="{P("gv")}" style="position:absolute;left:380px;top:1040px">{gavel(P("gvs"), 320)}</div>'
    js = (blur_in(q("gv"), 0.05, .5, 40)
          + f'tl.fromTo("#{P("gvs")}-head", {{rotation: -30, transformOrigin: "260px 100px"}}, {{rotation: 0, duration: .25, ease: "power4.in"}}, {tg:.3f});')
    return html, js, [(tg + .25, "thud")]


# ------------------------------------------------------------------ arts: salad oil swindle
def art_tank_hero(cx, b, P):
    q = lambda n: cx.q(P(n)[len(cx.sid) + 1:])
    html = f"""
      <div style="position:absolute;inset:0;background:linear-gradient(180deg,#203448 0%,#0d1824 60%,#060b12 100%)"></div>
      <div style="position:absolute;left:0;right:0;top:1500px;bottom:0;background:#0a1018"></div>
      <div id="{P('t2')}" style="position:absolute;left:-120px;top:820px;opacity:.55">{tank(P('t2s'), 380, cut=False)}</div>
      <div id="{P('t3')}" style="position:absolute;left:820px;top:820px;opacity:.55">{tank(P('t3s'), 380, cut=False)}</div>
      <div id="{P('tk')}" style="position:absolute;left:190px;top:640px">{tank(P('tks'), 700, water=.85)}</div>
    """
    js = f'tl.fromTo({q("tk")}, {{scale: 1.08, y: 30}}, {{scale: 1, y: 0, duration: 1.5, ease: "power3.out"}}, 0);'
    return html, js, []


def art_tanks_row(cx, b, P):
    q = lambda n: cx.q(P(n)[len(cx.sid) + 1:])
    tl_ = T(cx, b, "w_loan", 1.5)
    tanks = "".join(f'<div id="{P(f"t{k}")}" style="position:absolute;left:{60 + k * 330}px;top:720px">{tank(P(f"ts{k}"), 300, cut=False)}</div>' for k in range(3))
    html = f"""{tanks}
      <div id="{P('cash')}" style="position:absolute;left:0;right:0;top:1130px;display:flex;justify-content:center;gap:10px">{cash_stack(P('c1'), 260, 4)}{cash_stack(P('c2'), 260, 5)}{cash_stack(P('c3'), 260, 4)}</div>
    """
    js = ("".join(blur_in(q(f"t{k}"), 0.05 + k * .12, .6, 80) for k in range(3))
          + f'tl.set({q("cash")}, {{opacity: 0}}, 0);' + blur_in(q("cash"), tl_, .6, 60))
    return html, js, [(tl_, "coin")]


def art_inspector(cx, b, P):
    q = lambda n: cx.q(P(n)[len(cx.sid) + 1:])
    to = T(cx, b, "w_oil", 2.0)
    html = f"""
      <div id="{P('tk')}" style="position:absolute;left:280px;top:640px">{tank(P('tks'), 520, cut=False)}</div>
      <svg width="1080" height="1920" style="position:absolute;left:0;top:0"><g id="{P('lad')}" stroke="#c9d3dc" stroke-width="10"><path d="M230 690 L230 1290 M300 690 L300 1290"/>
        {''.join(f'<path d="M230 {720 + k * 70} L300 {720 + k * 70}"/>' for k in range(9))}</g></svg>
      <div id="{P('in')}" style="position:absolute;left:150px;top:1060px">{person(P('ins'), 220, coat="#3f4f5f", hat="fedora", hatc="#2b333b", band="#2b333b", tache=False)}</div>
      <div id="{P('ok')}" style="position:absolute;left:470px;top:560px;padding:14px 30px;border-radius:999px;background:#36c47a;color:#062012;font:900 52px 'Montserrat'">OIL ✓</div>
    """
    js = (blur_in(q("tk"), 0.05, .6) + blur_in(q("lad"), .1, .5, 20)
          + f'tl.fromTo({q("in")}, {{x: 0, y: 0}}, {{x: 30, y: -470, duration: 1.4, ease: "power1.inOut"}}, 0.3);'
          + f'tl.set({q("ok")}, {{opacity: 0}}, 0);'
          + f'tl.fromTo({q("ok")}, {{opacity: 0, scale: .5}}, {{opacity: 1, scale: 1, duration: .4, ease: "back.out(2)"}}, {to:.3f});')
    return html, js, [(to, "pop")]


def art_tank_cut(cx, b, P):
    q = lambda n: cx.q(P(n)[len(cx.sid) + 1:])
    tw, to = T(cx, b, "w_water", 1.2), T(cx, b, "w_layer", 2.4)
    html = f"""
      <div id="{P('tk')}" style="position:absolute;left:230px;top:560px">{tank(P('tks'), 620, water=.86)}</div>
      <div id="{P('lw')}" style="position:absolute;left:0;right:0;top:960px;text-align:center;font:900 120px 'Archivo Black';color:#e8f4ff;text-shadow:0 8px 30px rgba(0,0,0,.6)">WATER</div>
      <div id="{P('lo')}" style="position:absolute;left:0;right:0;top:758px;text-align:center;font:900 46px 'Montserrat';color:#1d1206">THIN LAYER OF OIL</div>
    """
    js = (blur_in(q("tk"), 0.05, .6)
          + f'tl.fromTo("#{P("tks")}-water", {{attr: {{y: 600}}}}, {{attr: {{y: 177}}, duration: 1.0, ease: "power2.inOut"}}, {tw - .2:.3f});'
          + f'tl.set([{q("lw")}, {q("lo")}], {{opacity: 0}}, 0);'
          + blur_in(q("lw"), tw + .4, .5) + blur_in(q("lo"), to, .5, 10))
    return html, js, [(tw, "whoosh")]


def art_stock_crash(cx, b, P):
    q = lambda n: cx.q(P(n)[len(cx.sid) + 1:])
    tc = T(cx, b, "w_crash", 1.4)
    html = f"""
      <div class="lbl" style="top:620px;font-size:44px">AMERICAN EXPRESS SHARES</div>
      <div id="{P('ch')}" style="position:absolute;left:160px;top:700px">{chart(P('chs'), 760, 480, ((0, .2), (.3, .12), (.5, .18), (.62, .2), (.8, .85), (1, .9)))}</div>
    """
    js = blur_in(q("ch"), 0.05, .5) + f'tl.to("#{P("chs")}-ln", {{strokeDashoffset: 0, duration: {max(tc - .2, .8):.2f}, ease: "none"}}, 0.0);'
    return html, js, [(tc + .2, "thud")]


def art_buyer(cx, b, P):
    q = lambda n: cx.q(P(n)[len(cx.sid) + 1:])
    tw = T(cx, b, "w_name", 2.0)
    html = f"""
      <div id="{P('ch')}" style="position:absolute;left:160px;top:640px;opacity:.9">{chart(P('chs'), 760, 420, ((0, .2), (.25, .8), (.45, .7), (.7, .35), (1, .02)), "#36c47a")}</div>
      <div id="{P('pm')}" style="position:absolute;left:330px;top:760px">{person(P('pms'), 420, coat="#2f3640", hat="none", hair="#6a5a4a", glasses=True, tache=False, tie="#2f6fb0")}</div>
    """
    js = (blur_in(q("pm"), 0.05, .6, 60) + f'tl.to("#{P("chs")}-ln", {{strokeDashoffset: 0, duration: 1.4, ease: "power2.out"}}, 0.3);')
    return html, js, []


# ------------------------------------------------------------------ real photos
def art_photo(cx, b, P):
    """A real photo with a slow Ken Burns move.
    b: photo (file in hyperframes/photos, listed in story["photos"]), mode "cover" (full-bleed) or "framed"
    (sharp print over a blurred copy, for small portraits), zoom=(from, to), pan=(x0, x1), pany=(y0, y1), pos (object-position),
    dark (0-1 dimming), grade (CSS filter)."""
    src = "assets/" + b["photo"]; z0, z1 = b.get("zoom", (1.04, 1.16)); x0, x1 = b.get("pan", (0, 0)); y0, y1 = b.get("pany", (0, 0))
    grade = b.get("grade", "grayscale(.85) sepia(.25) contrast(1.12) brightness(.95)"); dark = b.get("dark", .2)
    fade = ('<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.65) 0%,rgba(0,0,0,0) 28%,'
            'rgba(0,0,0,0) 58%,rgba(0,0,0,.8) 100%)"></div>')
    if b.get("mode", "cover") == "framed":
        fw = b.get("frame_w", 760)
        inner = (f'<img src="{src}" style="position:absolute;inset:-60px;width:calc(100% + 120px);height:calc(100% + 120px);object-fit:cover;filter:{grade} blur(28px) brightness(.45)"/>'
                 f'<div id="{P("fr")}" style="position:absolute;left:{(1080 - fw) // 2}px;top:{b.get("frame_y", 380)}px;width:{fw}px;padding:18px;background:#efe8da;box-shadow:0 30px 80px rgba(0,0,0,.7)">'
                 f'<img src="{src}" style="display:block;width:100%;filter:{grade}"/></div>')
        mover = P("fr")
    else:
        inner = f'<img id="{P("img")}" src="{src}" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:{b.get("pos", "50% 50%")};filter:{grade}"/>'
        mover = P("img")
    html = (f'<div style="position:absolute;inset:0;overflow:hidden;background:#000">{inner}'
            f'<div style="position:absolute;inset:0;background:rgba(0,0,0,{dark})"></div>{fade}</div>')
    js = (f'tl.fromTo("#{mover}", {{scale: {z0}, x: {x0}, y: {y0}}}, '
          f'{{scale: {z1}, x: {x1}, y: {y1}, duration: {cx.dur + .4:.2f}, ease: "none"}}, 0);')
    return html, js, []


# ------------------------------------------------------------------ 3D (Three.js)
def art_tank3d(cx, b, P):
    """3D steel tank with a cut-away. The camera starts above it (what the inspectors saw: oil on top),
    then swings round and down to the cut-away: mostly water, a thin layer of oil.
    Rendered from the scene timeline (a GSAP proxy tween), so every frame is a pure function of time."""
    tr = T(cx, b, "w_reveal", 0.4)          # camera starts its swing
    cv = P("cv")
    html = f'<canvas id="{cv}" width="1080" height="1920" style="position:absolute;inset:0;width:1080px;height:1920px"></canvas>'
    js = f"""
(function () {{
  const T3 = window.THREE; if (!T3) return;
  const canvas = document.getElementById("{cv}");
  const r = new T3.WebGLRenderer({{canvas, antialias: true, alpha: true, preserveDrawingBuffer: true}});
  r.setPixelRatio(1); r.setSize(1080, 1920, false);
  r.shadowMap.enabled = true; r.shadowMap.type = T3.PCFSoftShadowMap;
  r.toneMapping = T3.ACESFilmicToneMapping; r.toneMappingExposure = 1.05; r.outputColorSpace = T3.SRGBColorSpace;
  const sc = new T3.Scene();
  const cam = new T3.PerspectiveCamera(30, 1080 / 1920, 0.1, 100);
  sc.add(new T3.HemisphereLight(0xbfd6ff, 0x1a1208, 0.9));
  const key = new T3.DirectionalLight(0xffd9a8, 2.6); key.position.set(4, 7, 5); key.castShadow = true;
  key.shadow.mapSize.set(1024, 1024); key.shadow.camera.left = -4; key.shadow.camera.right = 4; key.shadow.camera.top = 4; key.shadow.camera.bottom = -4;
  key.shadow.radius = 6; sc.add(key);
  const rim = new T3.DirectionalLight(0x7fb2ff, 1.6); rim.position.set(-5, 3, -4); sc.add(rim);
  const fill = new T3.PointLight(0xffb070, 6, 10); fill.position.set(2.2, 1.2, 3.2); sc.add(fill);
  // floor with soft shadow
  const floor = new T3.Mesh(new T3.CircleGeometry(6, 64), new T3.ShadowMaterial({{opacity: 0.45}}));
  floor.rotation.x = -Math.PI / 2; floor.receiveShadow = true; sc.add(floor);
  // tank shell with a quarter cut away, facing the final camera
  const R = 1.0, H = 2.4, gap = Math.PI / 2, mid = Math.atan2(2.4, 4.4);
  const steel = new T3.MeshStandardMaterial({{color: 0xc9d1da, metalness: 0.35, roughness: 0.5, side: T3.DoubleSide}});
  const shell = new T3.Mesh(new T3.CylinderGeometry(R, R, H, 96, 1, true, mid + gap / 2, Math.PI * 2 - gap), steel);
  shell.position.y = H / 2; shell.castShadow = true; sc.add(shell);
  const inner = new T3.MeshStandardMaterial({{color: 0x4a525c, metalness: 0.4, roughness: 0.7, side: T3.BackSide}});
  const shellIn = new T3.Mesh(new T3.CylinderGeometry(R * 0.985, R * 0.985, H, 96, 1, true, mid + gap / 2, Math.PI * 2 - gap), inner);
  shellIn.position.y = H / 2; sc.add(shellIn);
  for (let k = 1; k < 5; k++) {{  // weld bands
    const band = new T3.Mesh(new T3.TorusGeometry(R * 1.005, 0.018, 8, 96, Math.PI * 2 - gap), steel);
    band.rotation.x = Math.PI / 2; band.rotation.z = Math.PI / 2 - (mid + gap / 2) - (Math.PI * 2 - gap); band.position.y = H * k / 5; sc.add(band);
  }}
  const rimRing = new T3.Mesh(new T3.TorusGeometry(R * 1.01, 0.035, 10, 96, Math.PI * 2 - gap), steel);
  rimRing.rotation.x = Math.PI / 2; rimRing.rotation.z = Math.PI / 2 - (mid + gap / 2) - (Math.PI * 2 - gap); rimRing.position.y = H; sc.add(rimRing);
  // contents: mostly water, a thin layer of oil on top
  const hw = H * 0.86, ho = H * 0.06;
  const water = new T3.Mesh(new T3.CylinderGeometry(R * 0.97, R * 0.97, hw, 96),
    new T3.MeshStandardMaterial({{color: 0x2f86e0, roughness: 0.4, metalness: 0.0, emissive: 0x0a2a55, emissiveIntensity: 0.6}}));
  water.position.y = hw / 2; sc.add(water);
  const oil = new T3.Mesh(new T3.CylinderGeometry(R * 0.97, R * 0.97, ho, 96),
    new T3.MeshStandardMaterial({{color: 0xf0a63a, roughness: 0.6, metalness: 0.0, emissive: 0x5a3000, emissiveIntensity: 0.7}}));
  oil.position.y = hw + ho / 2; sc.add(oil);
  const ease = (x) => x < 0 ? 0 : x > 1 ? 1 : x * x * (3 - 2 * x);
  function render(t) {{
    // 0..tr: hover above the tank (all you can see is oil); then swing to the cut-away
    const p = ease((t - {tr:.3f}) / 1.6), d = t * 0.03;
    const a0 = mid + 0.9, a1 = mid;              // azimuth: start round the back (no cut visible)
    const az = a0 + (a1 - a0) * p, rad = 0.5 + 10.0 * p + d, y = 7.6 - 3.6 * p;
    cam.position.set(Math.sin(az) * rad, y, Math.cos(az) * rad);
    cam.lookAt(0, 2.2 - 0.85 * p, 0);
    r.render(sc, cam);
  }}
  const o = {{t: 0}};
  tl.fromTo(o, {{t: 0}}, {{t: {cx.dur + .4:.3f}, duration: {cx.dur + .4:.3f}, ease: "none", onUpdate: () => render(o.t)}}, 0);
  render(0);
}})();
"""
    return html, js, [(tr + .3, "whoosh")]


# ------------------------------------------------------------------ The Money Game (sport)
def art_recall_flag(cx, b, P):
    """A starter's recall flag that stays furled: it twitches but never waves. Starting tape across the frame."""
    tf = T(cx, b, "w_flag", 1.0)
    html = f"""
      <svg id="{P('svg')}" viewBox="0 0 1080 1100" width="1080" height="1100" style="position:absolute;left:0;top:420px">
        <rect x="0" y="760" width="1080" height="18" fill="#f3efe6"/>
        <rect x="0" y="778" width="1080" height="8" fill="#000" opacity=".25"/>
        <rect x="528" y="170" width="22" height="760" rx="8" fill="#d9d4c8"/>
        <circle cx="539" cy="166" r="20" fill="#e9b949"/>
        <g id="{P('flag')}">
          <path d="M550 196 Q590 200 600 260 Q606 330 590 400 Q575 430 550 436 Z" fill="#e3263f"/>
          <path d="M556 210 Q585 230 588 300" stroke="#8f1424" stroke-width="6" fill="none" opacity=".6"/>
        </g>
        <path id="{P('ghost')}" d="M550 196 L900 210 Q880 330 900 450 L550 436 Z" fill="none" stroke="#e3263f" stroke-width="6" stroke-dasharray="18 14" opacity="0"/>
      </svg>
      <div class="lbl" id="{P('lb')}" style="top:900px;left:600px;right:40px;text-align:left;font-size:36px;line-height:1.3">↑ WHAT SHOULD<br/>HAVE HAPPENED</div>
    """
    js = (blur_in(cx.q(P('svg')[len(cx.sid) + 1:]), 0.05, .5)
          + f'tl.set(["#{P("ghost")}", "#{P("lb")}"], {{opacity: 0}}, 0);'
          + "".join(f'tl.fromTo("#{P("flag")}", {{rotation: 0}}, {{rotation: {r}, svgOrigin: "550 196", duration: .14, ease: "sine.inOut"}}, {tf + k * .14:.3f});'
                    for k, r in enumerate((6, -4, 5, -2, 0)))
          + f'tl.to("#{P("ghost")}", {{opacity: .9, duration: .35}}, {tf + .9:.3f});'
          + f'tl.to("#{P("lb")}", {{opacity: 1, duration: .35}}, {tf + 1.0:.3f});')
    return html, js, [(tf, "whoosh")]


def art_betslip(cx, b, P):
    """A 1993 betting slip: ESHA NESS 50/1, then (optionally) a VOID stamp from callouts."""
    q = lambda n: cx.q(P(n)[len(cx.sid) + 1:])
    html = f"""
      <div id="{P('slip')}" class="card" style="position:absolute;left:190px;top:{b.get('slip_y', 700)}px;width:700px;padding:36px 44px;font-family:Montserrat">
        <div style="font:900 34px Montserrat;letter-spacing:.24em;text-align:center;border-bottom:4px dashed #b9ae9a;padding-bottom:14px">BETTING SLIP</div>
        <div style="display:flex;justify-content:space-between;font:700 30px Montserrat;margin-top:22px"><span>GRAND NATIONAL</span><span>3 APR 1993</span></div>
        <div style="display:flex;justify-content:space-between;align-items:baseline;margin-top:26px">
          <span style="font:900 72px 'Playfair Display'">Esha Ness</span><span style="font:900 64px 'League Gothic';color:#d4243c">50/1</span></div>
        <div style="display:flex;justify-content:space-between;font:700 30px Montserrat;margin-top:18px;color:#6b6152"><span>STAKE £10</span><span>RETURNS £510</span></div>
      </div>"""
    js = f'tl.fromTo({q("slip")}, {{opacity: 0, y: 160, rotation: 6}}, {{opacity: 1, y: 0, rotation: -3, duration: .6, ease: "expo.out"}}, 0.0);'
    return html, js, []


def art_field(cx, b, P):
    """Runners as coloured dots on a track. mode 'start': 30 set off and most pull up;
    mode 'finish': 7 run the whole course, the first one highlighted."""
    n = 30 if b.get("mode", "start") == "start" else 7
    cols = ["#e3263f", "#f3c623", "#36c47a", "#4aa3ff", "#ff8a4c", "#c77dff", "#f6f1e7"]
    dots, js = [], []
    top, rows = 640, 10
    for i in range(n):
        r, c = i % rows, i // rows
        y = top + r * 62 if n == 30 else top + i * 88
        x0 = 120 - c * 70
        dots.append(f'<div id="{P(f"d{i}")}" style="position:absolute;left:{x0}px;top:{y}px;width:44px;height:44px;border-radius:50%;'
                    f'background:{cols[i % len(cols)]};box-shadow:0 0 0 5px rgba(0,0,0,.35)"></div>')
        h = ((i * 2654435761) % 1000) / 1000  # seeded spread
        if n == 30:
            stop = 260 + h * 320 if i >= 7 else 880  # 23 pull up, 7 keep going
            dur = 2.6 + h * 1.2
            js.append(f'tl.fromTo("#{P(f"d{i}")}", {{x: 0}}, {{x: {stop:.0f}, duration: {dur:.2f}, ease: "power1.out"}}, {0.2 + h * .3:.2f});')
            if i >= 7:
                js.append(f'tl.to("#{P(f"d{i}")}", {{opacity: .22, duration: .4}}, {0.2 + h * .3 + dur * .7:.2f});')
        else:
            end = 820 - i * 40 - h * 30
            js.append(f'tl.fromTo("#{P(f"d{i}")}", {{x: 0}}, {{x: {end:.0f}, duration: {cx.dur * .8:.2f}, ease: "power1.inOut"}}, 0.1);')
    lines = "".join(f'<div style="position:absolute;left:60px;right:60px;top:{y}px;height:4px;background:rgba(255,255,255,.12)"></div>' for y in (610, 1290))
    finish = '<div style="position:absolute;left:960px;top:600px;width:14px;height:700px;background:repeating-linear-gradient(180deg,#fff 0 28px,#111 28px 56px)"></div>'
    label = ""
    if n == 7:
        tl_ = T(cx, b, "w_first", cx.dur * .7)
        label = f'<div id="{P("lb")}" style="position:absolute;left:700px;top:{640 - 66}px;font:900 40px Montserrat;color:#ff6b78">ESHA NESS ↓</div>'
        js.append(f'tl.fromTo("#{P("lb")}", {{opacity: 0}}, {{opacity: 1, duration: .3}}, {tl_:.2f});')
    return lines + finish + "".join(dots) + label, "".join(js), [(0.2, "whoosh")]


def art_headline(cx, b, P):
    q = lambda n: cx.q(P(n)[len(cx.sid) + 1:])
    html = f'<div id="{P("np")}" style="position:absolute;left:130px;top:{b.get("np_y", 560)}px">{newspaper(P("nps"), 820, b["np_title"], b["np_head"], b.get("np_red", ""), b.get("np_date", ""))}</div>'
    js = f'tl.fromTo({q("np")}, {{opacity: 0, y: 200, rotation: -6, scale: 1.1}}, {{opacity: 1, y: 0, rotation: -2, scale: 1, duration: .6, ease: "expo.out"}}, 0.05);'
    return html, js, [(0.3, "thud")]


from racecourse import art_course, art_cash_rain  # noqa: E402,F401

from football import art_table, art_ticker, art_amort, art_managers, art_trophies, art_rulecard, art_stadium, art_cashwall  # noqa: E402,F401
from football2 import art_ledger, art_rewind, art_shirt, art_bidwar, art_flight, art_contract  # noqa: E402,F401
from wage import art_earned, art_figure, art_unlock  # noqa: E402,F401
from football3 import art_ladder, art_dictionary, art_reveal, art_tickets  # noqa: E402,F401
from paycheck import art_pc_hook, art_pc_ref, art_pc_pay, art_pc_run, art_pc_crowd, art_pc_tv, art_pc_phone, art_pc_bars, art_pc_end, art_pc_top3, art_pc_cal, art_pc_sheet  # noqa: E402,F401
from paycheck2 import art_pc_split, art_pc_amount, art_pc_worker, art_pc_clock, art_pc_people, art_pc_bars2, art_pc_end2, art_pc_bignum  # noqa: E402,F401
from paycheck3 import art_pc_wake, art_pc_sleep, art_pc_week, art_pc_choose  # noqa: E402,F401
from paycheck4 import art_pc_slip, art_pc_climb, art_pc_trophy, art_pc_payout, art_pc_cashout, art_pc_missed, art_pc_table, art_pc_manager, art_pc_odds, art_pc_number  # noqa: E402,F401
from paycheck5 import art_pc_years, art_pc_star, art_pc_office, art_pc_life, art_pc_year  # noqa: E402,F401
from paycheck6 import art_pc_paypacket, art_pc_era, art_pc_stopwatch, art_pc_mill, art_pc_power, art_pc_ballon, art_pc_mudpitch, art_pc_fall, art_pc_tickets, art_pc_contract, art_pc_denied, art_pc_fake  # noqa: E402,F401
from paycheck11 import art_pc_anfield, art_pc_offside, art_pc_warp  # noqa: E402,F401
from paycheck8 import art_pc_ticker, art_pc_timeline, art_pc_career, art_pc_comment, art_pc_pint  # noqa: E402,F401
from paycheck7 import art_pc_richhook, art_pc_owner, art_pc_subcta, art_pc_fund  # noqa: E402,F401
from ucl import art_ucl_grid, art_ucl_rows, art_ucl_card, art_ucl_odds  # noqa: E402,F401
from promo import art_pr_payslip, art_pr_hook, art_pr_big, art_pr_tiles, art_pr_rows, art_pr_chips, art_pr_split, art_pr_lines, art_pr_dates  # noqa: E402,F401
from payslip import art_ps_star, art_ps_slip
from dialogue import art_dl_talk, art_dl_drain, art_dl_stat, art_dl_grid, art_dl_money
from musk import art_rm_vs, art_rm_pay, art_rm_race
from bold import art_bd_shirt, art_bd_tower, art_bd_rate, art_bd_end, art_bd_rank, art_bd_cash, art_bd_cta, art_bd_chart, art_bd_shred, art_bd_paid, art_bd_sold, art_bd_cards, art_bd_ledger, art_bd_collapse, art_bd_years, art_bd_meter
from ml import art_ml_hook, art_ml_rank  # noqa: E402,F401
from paycheck9 import art_v_storm, art_v_atm, art_v_sky, art_v_pages, art_v_phone, art_v_pour, art_v_pie, art_v_spin, art_v_quarter, art_v_pintx, art_v_pintflow, art_v_pintdrain, art_v_race  # noqa: E402,F401
from paycheck10 import art_v_goal, art_v_table, art_v_goal2, art_v_table2, art_v_board, art_v_versus, art_v_level, art_v_bracket, art_v_stack, art_v_fx  # noqa: E402,F401
from world3d import art_w3d_brighton  # noqa: E402,F401
from world3d_tour import art_w3d_tour  # noqa: E402,F401
from world3d_evo import art_w3d_evo  # noqa: E402,F401
from world3d_drop import art_w3d_drop  # noqa: E402,F401
