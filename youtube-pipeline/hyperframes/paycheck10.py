"""Paycheck kit, part 10: one-shot money scenes on the night stadium (#33 the £205m goal, #34 one league place)."""
from scenes import shake
from paycheck import GOLD, world
from paycheck2 import T, _scene2
from paycheck6 import striker, _kit_wrap
from paycheck9 import _stage, _rnd, SH

RED, CLARET, AMBER, GRASS, ROYAL, SKY = "#c8102e", "#7a263a", "#c98a14", "#2a9d4b", "#1f4fbf", "#4f9fd8"


def _card(P, cid, x, y, w, h, big, sub, col, size=52):
    return (f'<div id="{P(cid)}" style="position:absolute;left:{x}px;width:{w}px;top:{y}px;height:{h}px;border-radius:18px;background:{col};box-shadow:0 10px 30px rgba(0,0,0,.45);'
            f'display:flex;align-items:center;gap:20px;padding:0 24px;box-sizing:border-box;color:#fff;transform-origin:0 50%">'
            f'<div style="font:900 {size}px Montserrat;white-space:nowrap">{big}</div><div style="font:800 23px Montserrat;letter-spacing:.04em;line-height:1.15">{sub}</div></div>')


def _pop(P, cid, t, sx=True):
    frm = "{opacity: 0, scaleX: .2}" if sx else "{opacity: 0, scale: .4}"
    to = "{opacity: 1, scaleX: 1, duration: .32, ease: \"back.out(2.2)\"}" if sx else "{opacity: 1, scale: 1, duration: .32, ease: \"back.out(2.2)\"}"
    return f'tl.set("#{P(cid)}", {{opacity: 0}}, 0);tl.fromTo("#{P(cid)}", {frm}, {to}, {t:.2f});'


def art_v_goal(cx, b, P):
    """#33 ONE shot: night stadium, scoreboard 'HULL 0-0 BORO' with the clock ticking from 94:2x. A striker in amber is
    already sprinting; the ball is crossed in; on w_goal he volleys it, the net bulges, the score flips to 1-0 and a
    'THIS GOAL IS WORTH' counter slams to £205,000,000. Then cards stack under the goal; the striker celebrates."""
    tg = T(cx, b, "w_goal", 3.0)
    # scoreboard
    sb = (f'<div style="position:absolute;left:190px;width:700px;top:140px;height:120px;border-radius:22px;background:#0b0f1c;border:5px solid #2b3550;'
          f'box-shadow:0 14px 40px rgba(0,0,0,.6);display:flex;align-items:center;justify-content:space-between;padding:0 34px;box-sizing:border-box;font:900 56px Montserrat;color:#fff">'
          f'<span>HULL</span><span><span id="{P("s1")}" style="color:{GOLD}">0</span> – 0</span><span>BORO</span></div>'
          f'<div style="position:absolute;left:0;right:0;top:274px;text-align:center"><span id="{P("clk")}" style="display:inline-block;padding:4px 22px;border-radius:12px;background:#c8102e;'
          f'font:900 40px Montserrat;color:#fff">94:21</span></div>')
    worth = (f'<div style="position:absolute;left:0;right:0;top:350px;text-align:center;font:900 30px Montserrat;letter-spacing:.16em;color:rgba(255,255,255,.85)">{b.get("worth_label", "THIS GOAL IS WORTH")}</div>'
             f'<div style="position:absolute;left:0;right:0;top:388px;text-align:center"><span id="{P("cnt")}" style="display:inline-block;font:900 112px Montserrat;color:{GOLD};{SH}">£0</span></div>')
    # goal frame (front view) + net
    GL, GT, GW, GH = 540, 560, 460, 250
    net = "".join(f'<div style="position:absolute;left:{k * 46}px;top:0;width:2px;height:100%;background:rgba(255,255,255,.35)"></div>' for k in range(1, 10))
    net += "".join(f'<div style="position:absolute;left:0;top:{k * 42}px;width:100%;height:2px;background:rgba(255,255,255,.35)"></div>' for k in range(1, 6))
    goal = (f'<div id="{P("net")}" style="position:absolute;left:{GL}px;top:{GT}px;width:{GW}px;height:{GH}px;background:rgba(255,255,255,.06);transform-origin:50% 50%">{net}</div>'
            f'<div style="position:absolute;left:{GL - 12}px;top:{GT - 12}px;width:{GW + 24}px;height:{GH + 12}px;border:12px solid #f4f4f4;border-bottom:none;border-radius:6px 6px 0 0;box-sizing:border-box"></div>')
    keeper = (f'<div id="{P("gk")}" style="position:absolute;left:{GL + 150}px;top:{GT + 60}px;width:70px;height:170px;transform-origin:50% 100%">'
              '<div style="position:absolute;left:15px;top:0;width:40px;height:40px;border-radius:50%;background:#d9a77f"></div>'
              '<div style="position:absolute;left:5px;top:42px;width:60px;height:76px;border-radius:16px;background:#1a1a1a"></div>'
              '<div style="position:absolute;left:12px;top:118px;width:46px;height:52px;border-radius:8px;background:#e43a3a"></div></div>')
    body = striker(P, 0, 0, .8)
    i0, i1 = body.index('<rect x="116" y="250"'), body.index('<rect x="66" y="236"')
    body = body[:i0] + f'<g id="{P("kl")}">' + body[i0:i1] + '</g>' + body[i1:]
    up = striker(P, 0, 0, .8, arms_up=True, sid="ku")
    hero = (f'<div style="position:absolute;left:60px;top:1196px;width:300px;height:44px;border-radius:50%;background:rgba(0,0,0,.45)"></div>'
            f'<div id="{P("h")}" style="position:absolute;left:70px;top:740px;transform-origin:50% 100%">{body}</div>'
            f'<div id="{P("hu")}" style="position:absolute;left:70px;top:740px;transform-origin:50% 100%">{up}</div>')
    ball = (f'<div id="{P("ball")}" style="position:absolute;left:0;top:0;width:60px;height:60px">'
            '<svg viewBox="0 0 64 64" width="60" height="60"><circle cx="32" cy="32" r="30" fill="#fff" stroke="#1a1a1a" stroke-width="3"/>'
            '<polygon points="32,20 43,28 39,41 25,41 21,28" fill="#1a1a1a"/>'
            '<path d="M32 20 L32 3 M43 28 L59 23 M39 41 L49 56 M25 41 L15 56 M21 28 L5 23" stroke="#1a1a1a" stroke-width="3"/></svg></div>')
    bits = "".join(f'<div id="{P(f"cf{k}")}" style="position:absolute;left:{GL + GW / 2:.0f}px;top:{GT + GH / 2:.0f}px;width:{_rnd(k, 18, 30):.0f}px;height:{_rnd(k + 5, 10, 16):.0f}px;'
                   f'border-radius:3px;background:{(GOLD, "#ffffff", "#f5a12c", "#2a9d4b")[k % 4]}"></div>' for k in range(18))
    CL, CT, CW, CH, CG = 470, 850, 560, 96, 110
    cards = "".join(_card(P, f"c{i}", CL, CT + i * CG, CW, CH, big, sub, col, 48) for i, (big, sub, col, w) in enumerate(b["cards"]))
    js = (f'tl.fromTo("#{P("h")}", {{y: 0, rotation: 5}}, {{y: -12, rotation: 9, duration: .18, ease: "sine.inOut", yoyo: true, repeat: {max(1, int((tg - .2) / .18))}}}, 0);'
          f'tl.set("#{P("hu")}", {{opacity: 0}}, 0);'
          f'tl.fromTo("#{P("gk")}", {{x: -60}}, {{x: 40, duration: {max(.3, tg - .05):.2f}, ease: "sine.inOut"}}, 0);'
          # ball: cross in from top-left, drop to his foot just before the goal word
          f'tl.fromTo("#{P("ball")}", {{x: -80, y: 640, rotation: 0}}, {{x: 300, y: 1120, rotation: 540, duration: {max(.6, tg - .15):.2f}, ease: "power1.inOut"}}, 0);'
          f'tl.fromTo("#{P("kl")}", {{rotation: 0, transformOrigin: "50% 0%"}}, {{rotation: -55, transformOrigin: "50% 0%", duration: .12, ease: "power3.out"}}, {tg - .12:.2f});'
          f'tl.to("#{P("ball")}", {{x: {GL + GW - 110}, y: {GT + 40}, rotation: 1260, duration: .3, ease: "power2.in"}}, {tg - .05:.2f});'
          f'tl.to("#{P("ball")}", {{x: {GL + GW - 130}, y: {GT + GH - 70}, duration: .4, ease: "bounce.out"}}, {tg + .25:.2f});'
          f'tl.to("#{P("gk")}", {{x: -130, rotation: -70, duration: .3, ease: "power2.out"}}, {tg:.2f});'
          f'tl.fromTo("#{P("net")}", {{scale: 1}}, {{scale: 1.12, duration: .12, yoyo: true, repeat: 1, ease: "power2.out"}}, {tg + .22:.2f});'
          f'tl.set("#{P("s1")}", {{textContent: "1"}}, {tg + .25:.2f});tl.fromTo("#{P("s1")}", {{scale: 2.2}}, {{scale: 1, duration: .35, ease: "back.out(2)"}}, {tg + .25:.2f});'
          f'tl.set("#{P("h")}", {{opacity: 0}}, {tg + .3:.2f});tl.set("#{P("hu")}", {{opacity: 1}}, {tg + .3:.2f});'
          f'tl.fromTo("#{P("hu")}", {{y: 0}}, {{y: -40, duration: .25, ease: "power2.out", yoyo: true, repeat: {max(1, int((cx.dur - tg) / .25) - 1)}}}, {tg + .3:.2f});'
          + "".join(f'tl.fromTo("#{P(f"cf{k}")}", {{x: 0, y: 0, rotation: 0, opacity: 0}}, {{x: {_rnd(k, -480, 480):.0f}, y: {_rnd(k + 9, -360, 520):.0f}, rotation: {_rnd(k + 3, -400, 400):.0f}, opacity: 1, duration: .9, ease: "power2.out", immediateRender: false}}, {tg + .25:.2f});'
                    f'tl.to("#{P(f"cf{k}")}", {{opacity: 0, duration: .3}}, {tg + 1.2:.2f});' for k in range(18))
          + shake(cx, tg + .25, 18)
          # clock ticks in real time
          + f'(function(){{ const o = {{v: 21}}, el = document.querySelector("#{P("clk")}"); tl.fromTo(o, {{v: 21}}, {{v: {21 + cx.dur:.1f}, duration: {cx.dur:.2f}, ease: "none", '
            f'onUpdate: () => {{ const s = Math.floor(o.v); el.textContent = (94 + Math.floor(s / 60)) + ":" + String(s % 60).padStart(2, "0"); }} }}, 0); }})();'
          # worth counter: creeps while the ball travels, slams on the goal
          + f'(function(){{ const o = {{v: 0}}, el = document.querySelector("#{P("cnt")}"); const f = () => {{ el.textContent = "\\u00a3" + Math.round(o.v).toLocaleString("en-GB"); }};'
            f'tl.fromTo(o, {{v: 0}}, {{v: 0, duration: .01, onUpdate: f}}, 0);'
            f'tl.to(o, {{v: {b.get("worth", 205000000)}, duration: .6, ease: "power3.out", onUpdate: f}}, {tg + .25:.2f}); }})();'
          + f'tl.fromTo("#{P("cnt")}", {{scale: 1}}, {{scale: 1.18, duration: .15, yoyo: true, repeat: 1}}, {tg + .85:.2f});')
    cues = [(0.0, "riser"), (tg, "boom"), (tg + .25, "stamp")]
    for i, (big, sub, col, w) in enumerate(b["cards"]):
        t = T(cx, {"w": w}, "w", tg + 2 + i * 2)
        js += _pop(P, f"c{i}", t) + shake(cx, t + .1, 5)
        cues.append((t, "pop" if i % 2 else "coin"))
    if b.get("cta"):
        tc = T(cx, {"w": b["cta"][1]}, "w", cx.dur - 2.5)
        cta = (f'<div id="{P("cta")}" style="position:absolute;left:0;right:0;top:1292px;text-align:center"><span style="display:inline-block;padding:8px 26px;border-radius:18px;background:{GOLD};'
               f'font:900 34px Montserrat;color:#1a1208;box-shadow:0 14px 40px rgba(0,0,0,.5)">{b["cta"][0]}</span></div>')
        js += _pop(P, "cta", tc, sx=False)
    else:
        cta = ""
    out = goal + keeper + hero + bits + ball + sb + worth + cards + cta
    return _scene2(cx, b, P, world(P, "night", stadium=True, pitch=True), _stage(P, out), js, cues)


def art_v_table(cx, b, P):
    """#34 ONE shot: the Premier League merit pyramid. 20 bars (1st = 20 shares ... 20th = 1 share) cascade in from frame 0;
    a gold 'YOUR CLUB' tag sits on 10th. Cues: w_bottom flashes 20th red with its value, w_top crowns 1st, w_up slides your
    club up to 9th and a '+£3.76M' coin flies into the top counter. share = £ millions per place."""
    share = b.get("share", 3.76)
    RT, RH, RG, BL, BW = 470, 30, 40, 170, 560
    rows = ""
    for p in range(1, 21):
        y = RT + (p - 1) * RG
        w = (21 - p) / 20 * BW
        col = "#e8eefc" if p not in (1, 20) else ("#e8b25a" if p == 1 else "#c8102e")
        rows += (f'<div style="position:absolute;left:96px;width:60px;top:{y}px;height:{RH}px;text-align:right;font:900 26px Montserrat;color:rgba(255,255,255,.85);line-height:{RH}px">{p}</div>'
                 f'<div id="{P(f"r{p}")}" style="position:absolute;left:{BL}px;top:{y}px;width:{w:.0f}px;height:{RH}px;border-radius:8px;background:{col};opacity:.9;transform-origin:0 50%"></div>')
    lab = lambda cid, p, txt, col: (f'<div id="{P(cid)}" style="position:absolute;left:{BL + (21 - p) / 20 * BW + 18:.0f}px;top:{RT + (p - 1) * RG - 12}px;height:54px;display:flex;align-items:center">'
                                    f'<span style="padding:4px 18px;border-radius:12px;background:{col};font:900 34px Montserrat;color:#fff;white-space:nowrap">{txt}</span></div>')
    top_lab = lab("l1", 1, f"1ST: £{share * 20:.1f}M", "#b07a1e")
    bot_lab = lab("l20", 20, f"20TH: £{share:.2f}M", RED)
    p0 = b.get("from", 10)
    you = (f'<div id="{P("you")}" style="position:absolute;left:{BL + (21 - p0) / 20 * BW + 18:.0f}px;top:{RT + (p0 - 1) * RG - 12}px;height:54px;display:flex;align-items:center">'
           f'<span style="padding:4px 18px;border-radius:12px;background:{GOLD};font:900 34px Montserrat;color:#1a1208;white-space:nowrap">◀ YOUR CLUB: £<span id="{P("yv")}">{share * (21 - p0):.2f}</span>M</span></div>')
    head = (f'<div style="position:absolute;left:0;right:0;top:150px;text-align:center;font:900 30px Montserrat;letter-spacing:.16em;color:rgba(255,255,255,.85)">{b.get("label", "ONE PLACE HIGHER =")}</div>'
            f'<div style="position:absolute;left:0;right:0;top:190px;text-align:center"><span id="{P("cnt")}" style="display:inline-block;font:900 132px Montserrat;color:{GOLD};{SH}">£{share:.2f}M</span></div>'
            f'<div style="position:absolute;left:0;right:0;top:350px;text-align:center;font:800 26px Montserrat;letter-spacing:.12em;color:rgba(255,255,255,.7)">PREMIER LEAGUE MERIT MONEY · 2025/26</div>')
    coin = (f'<div id="{P("coin")}" style="position:absolute;left:0;top:0;width:120px;height:120px;border-radius:50%;background:radial-gradient(#ffe39a,#e8b25a 60%,#b07a1e);'
            f'border:6px solid #fff3;font:900 30px Montserrat;color:#1a1208;display:flex;align-items:center;justify-content:center">+£{share:.2f}M</div>')
    js = "".join(f'tl.fromTo("#{P(f"r{p}")}", {{scaleX: 0}}, {{scaleX: 1, duration: .35, ease: "power3.out"}}, {(20 - p) * .04:.2f});' for p in range(1, 21))
    tb, tt, tu = T(cx, b, "w_bottom", 3), T(cx, b, "w_top", 5), T(cx, b, "w_up", 8)
    js += f'tl.fromTo("#{P("cnt")}", {{scale: 1}}, {{scale: 1.05, duration: .5, yoyo: true, repeat: {max(1, int(tu / .5) - 2)}, ease: "sine.inOut"}}, 0);'
    js += _pop(P, "you", .85, sx=False)
    js += f'tl.to("#{P("you")}", {{x: 10, duration: .4, yoyo: true, repeat: {int(cx.dur / .4)}, ease: "sine.inOut"}}, 1.2);'
    tb, tt, tu = T(cx, b, "w_bottom", 3), T(cx, b, "w_top", 5), T(cx, b, "w_up", 8)
    js += (_pop(P, "l20", tb, sx=False) + f'tl.fromTo("#{P("r20")}", {{scaleY: 1}}, {{scaleY: 1.6, duration: .15, yoyo: true, repeat: 3}}, {tb:.2f});'
           + _pop(P, "l1", tt, sx=False) + f'tl.fromTo("#{P("r1")}", {{scaleY: 1}}, {{scaleY: 1.6, duration: .15, yoyo: true, repeat: 3}}, {tt:.2f});' + shake(cx, tt + .05, 8)
           + f'tl.to("#{P("you")}", {{top: {RT + (p0 - 2) * RG - 12}, left: {BL + (22 - p0) / 20 * BW + 18:.0f}, duration: .45, ease: "back.out(2)"}}, {tu:.2f});'
           + f'(function(){{ const o = {{v: {share * (21 - p0):.2f}}}, el = document.querySelector("#{P("yv")}"); tl.to(o, {{v: {share * (22 - p0):.2f}, duration: .5, ease: "power2.out", onUpdate: () => {{ el.textContent = o.v.toFixed(2); }} }}, {tu + .1:.2f}); }})();'
           + f'tl.set("#{P("coin")}", {{opacity: 0}}, 0);'
           + f'tl.fromTo("#{P("coin")}", {{opacity: 1, x: {BL + (22 - p0) / 20 * BW + 100:.0f}, y: {RT + (p0 - 2) * RG - 40}, scale: .6}}, {{x: 480, y: 210, scale: 1.1, duration: .5, ease: "power2.in", immediateRender: false}}, {tu + .4:.2f});'
           + f'tl.to("#{P("coin")}", {{opacity: 0, duration: .08}}, {tu + .9:.2f});'
           + f'tl.fromTo("#{P("cnt")}", {{scale: 1.3}}, {{scale: 1, duration: .3, ease: "back.out(2)", immediateRender: false}}, {tu + .9:.2f});' + shake(cx, tu + .9, 12))
    cues = [(0.0, "whoosh"), (tb, "thud"), (tt, "stamp"), (tu, "whoosh"), (tu + .9, "coin")]
    cta = ""
    if b.get("cta"):
        tc = T(cx, {"w": b["cta"][1]}, "w", cx.dur - 2.5)
        cta = (f'<div id="{P("cta")}" style="position:absolute;left:0;right:0;top:1290px;text-align:center"><span style="display:inline-block;padding:8px 26px;border-radius:18px;background:{GOLD};'
               f'font:900 34px Montserrat;color:#1a1208;box-shadow:0 14px 40px rgba(0,0,0,.5)">{b["cta"][0]}</span></div>')
        js += _pop(P, "cta", tc, sx=False)
        cues.append((tc, "pop"))
    out = head + rows + top_lab + bot_lab + you + coin + cta
    return _scene2(cx, b, P, world(P, "night", stadium=False, pitch=False), _stage(P, out), js, cues)


for _n in [n for n in list(globals()) if n.startswith("art_v_")]:
    globals()[_n] = _kit_wrap(globals()[_n])
