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
            f'<div style="font:900 {size}px Montserrat;white-space:nowrap">{big}</div><div style="font:800 26px Montserrat;letter-spacing:.03em;line-height:1.1">{sub}</div></div>')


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



def _bg_goal(P, dur):
    """Night stadium seen from behind the penalty spot: sky, floodlights, a dotted crowd band y 500-900, pitch from the goal line (y 900)."""
    lights = "".join(f'<div id="{P(f"fl{k}")}" style="position:absolute;left:{x}px;top:470px;width:220px;height:220px;border-radius:50%;'
                     f'background:radial-gradient(circle,rgba(255,250,235,.95) 0 7%,rgba(255,230,190,.35) 16%,rgba(255,220,170,0) 60%)"></div>' for k, x in enumerate((-60, 920)))
    return ('<div style="position:absolute;inset:-60px;background:linear-gradient(180deg,#05070f 0%,#141b33 45%,#1b2340 60%)"></div>' + lights
            + '<div style="position:absolute;left:-40px;right:-40px;top:520px;height:380px;background:radial-gradient(circle,rgba(255,255,255,.2) 0 2px,rgba(0,0,0,0) 3px) 0 0/24px 20px,#1b2032"></div>'
            + '<div style="position:absolute;left:-40px;right:-40px;top:500px;height:24px;background:#0d1019"></div>'
            + '<div style="position:absolute;left:-60px;right:-60px;top:900px;bottom:-60px;background:repeating-linear-gradient(90deg,#2f6b3a 0 140px,#2a6234 140px 280px)"></div>'
            + '<div style="position:absolute;left:-60px;right:-60px;top:900px;height:8px;background:rgba(255,255,255,.8)"></div>'
            + '<div style="position:absolute;left:-60px;right:-60px;top:900px;bottom:-60px;background:linear-gradient(180deg,rgba(0,0,0,0) 40%,rgba(0,0,0,.6))"></div>')


def art_v_goal2(cx, b, P):
    """#33 v2 ONE shot. 0-0.35 ball drops onto the striker's foot, 0.4 volley, 0.7 top corner: net bulges + flash + shake, keeper's dive
    lands on the grass, score flips, the worth counter rolls to £205,000,000. Then he knee-slides and fist-pumps on a loop while the
    money cards hang INSIDE the goal mouth one by one (ball + keeper clear first). Clock ticks in real time from clock_from seconds."""
    GL, GT, GW, GH = 120, 560, 840, 340
    tk, tn = .4, .7
    sb = (f'<div style="position:absolute;left:150px;width:780px;top:130px;height:120px;border-radius:22px;background:#0b0f1c;border:5px solid #2b3550;'
          f'box-shadow:0 14px 40px rgba(0,0,0,.6);display:flex;align-items:center;justify-content:space-between;padding:0 36px;box-sizing:border-box;font:900 62px Montserrat;color:#fff">'
          f'<span>{b.get("bug_teams", ("HULL", "BORO"))[0]}</span><span style="display:inline-block;white-space:nowrap"><span style="position:relative;display:inline-block;color:{GOLD}"><span id="{P("s0")}">0</span><span id="{P("s1")}" style="position:absolute;left:0;top:0;opacity:0">1</span></span> – 0</span><span>{b.get("bug_teams", ("HULL", "BORO"))[1]}</span></div>'
          f'<div style="position:absolute;left:0;right:0;top:262px;text-align:center"><span id="{P("clk")}" style="display:inline-block;padding:2px 22px;border-radius:12px;background:#c8102e;'
          f'font:900 44px Montserrat;color:#fff">90+5\'</span></div>')
    worth = (f'<div style="position:absolute;left:0;right:0;top:332px;text-align:center;font:900 38px Montserrat;letter-spacing:.12em;color:#fff">{b.get("worth_label", "THIS GOAL WAS WORTH")}</div>'
             f'<div style="position:absolute;left:0;right:0;top:372px;text-align:center;{"display:none" if b.get("no_worth") else ""}"><span id="{P("cnt")}" style="display:inline-block;font:900 118px Montserrat;color:{GOLD};{SH}">£0</span></div>')
    net = (f'<svg id="{P("net")}" viewBox="0 0 {GW} {GH}" width="{GW}" height="{GH}" style="position:absolute;left:{GL}px;top:{GT}px;overflow:visible">'
           f'<defs><pattern id="{P("np")}" width="34" height="34" patternUnits="userSpaceOnUse"><path d="M0 0 L34 34 M34 0 L0 34" stroke="rgba(255,255,255,.32)" stroke-width="2"/></pattern></defs>'
           f'<rect width="{GW}" height="{GH}" fill="rgba(10,14,28,.55)"/><rect id="{P("npat")}" width="{GW}" height="{GH}" fill="url(#{P("np")})" style="transform-origin:{GW - 140}px 80px"/></svg>'
           f'<div style="position:absolute;left:{GL - 16}px;top:{GT - 16}px;width:{GW + 32}px;height:{GH + 16}px;border:16px solid #f4f4f4;border-bottom:none;border-radius:6px 6px 0 0;box-sizing:border-box;box-shadow:0 0 30px rgba(255,255,255,.15)"></div>'
           f'<div id="{P("flash")}" style="position:absolute;left:{GL}px;top:{GT}px;width:{GW}px;height:{GH}px;background:#fff;opacity:0"></div>')
    keeper = (f'<div id="{P("gk")}" style="position:absolute;left:{GL + 360}px;top:{GT + 120}px;width:96px;height:220px;transform-origin:50% 100%">'
              '<div style="position:absolute;left:22px;top:0;width:52px;height:52px;border-radius:50%;background:#d9a77f"></div>'
              '<div style="position:absolute;left:6px;top:54px;width:84px;height:96px;border-radius:20px;background:#1a1a1a"></div>'
              '<div style="position:absolute;left:-26px;top:60px;width:30px;height:80px;border-radius:15px;background:#1a1a1a;transform:rotate(30deg)"></div>'
              '<div style="position:absolute;left:92px;top:60px;width:30px;height:80px;border-radius:15px;background:#1a1a1a;transform:rotate(-30deg)"></div>'
              '<div style="position:absolute;left:16px;top:150px;width:64px;height:70px;border-radius:10px;background:#e43a3a"></div></div>')
    body = striker(P, 0, 0, .65)
    i0, i1 = body.index('<rect x="116" y="250"'), body.index('<rect x="66" y="236"')
    body = body[:i0] + f'<g id="{P("kl")}">' + body[i0:i1] + '</g>' + body[i1:]
    up = striker(P, 0, 0, .65, arms_up=True, sid="ku")
    HX, HT = 90, 905
    hero = (f'<div id="{P("hs")}" style="position:absolute;left:{HX - 10}px;top:{HT + 360}px;width:240px;height:36px;border-radius:50%;background:rgba(0,0,0,.45)"></div>'
            f'<div id="{P("h")}" style="position:absolute;left:{HX}px;top:{HT}px;transform-origin:50% 100%">{body}</div>'
            f'<div id="{P("hu")}" style="position:absolute;left:{HX}px;top:{HT}px;transform-origin:50% 100%">{up}</div>')
    ballsvg = ('<svg viewBox="0 0 64 64" width="64" height="64"><circle cx="32" cy="32" r="30" fill="#fff" stroke="#1a1a1a" stroke-width="3"/>'
               '<polygon points="32,20 43,28 39,41 25,41 21,28" fill="#1a1a1a"/>'
               '<path d="M32 20 L32 3 M43 28 L59 23 M39 41 L49 56 M25 41 L15 56 M21 28 L5 23" stroke="#1a1a1a" stroke-width="3"/></svg>')
    ghosts = "".join(f'<div id="{P(f"bg{k}")}" style="position:absolute;left:0;top:0;width:64px;height:64px;opacity:0">{ballsvg}</div>' for k in range(3))
    ball = ghosts + f'<div id="{P("ball")}" style="position:absolute;left:0;top:0;width:64px;height:64px">{ballsvg}</div>'
    bits = "".join(f'<div id="{P(f"cf{k}")}" style="position:absolute;left:{GL + GW - 160}px;top:{GT + 80}px;opacity:0;width:{_rnd(k, 18, 30):.0f}px;height:{_rnd(k + 5, 10, 16):.0f}px;'
                   f'border-radius:3px;background:{(GOLD, "#ffffff", "#f5a12c", "#2a9d4b")[k % 4]}"></div>' for k in range(22))
    CW, CH, CG = GW - 60, 70, 80
    cards = "".join(_card(P, f"c{i}", GL + 30, GT + 12 + i * CG, CW, CH, big, sub, col, 46) for i, (big, sub, col, w) in enumerate(b["cards"]))
    # foot at (HX + 0.65*1.364*~132, HT + 0.65*1.364*~411)
    fx, fy = HX + 120, HT + 330
    tx, ty = GL + GW - 170, GT + 40
    kx, ky = GL + 380, GT + 70          # keeper's hands
    tx, ty = GL + 470, GT + 170          # into the empty net
    tk, tn = .75, .95
    run = 300
    sx, sy = fx + run - 20, fy - 50      # spilled ball lands at his feet
    fx0 = fx + run
    js = (f'tl.set("#{P("hu")}", {{opacity: 0}}, 0);'
          f'tl.fromTo("#{P("h")}", {{x: 0}}, {{x: {run}, duration: {tk:.2f}, ease: "power1.in"}}, 0);'
          f'tl.fromTo("#{P("hs")}", {{x: 0}}, {{x: {run}, duration: {tk:.2f}, ease: "power1.in"}}, 0);'
          f'tl.fromTo("#{P("h")}", {{y: 0, rotation: 6}}, {{y: -14, rotation: 10, duration: .12, yoyo: true, repeat: 5, ease: "sine.inOut"}}, 0);'
          # the cross arrives, keeper jumps and spills it
          f'tl.fromTo("#{P("ball")}", {{x: -70, y: 600, rotation: 0, scale: .9}}, {{x: {kx}, y: {ky}, rotation: 360, duration: .32, ease: "power1.out"}}, 0);'
          f'tl.fromTo("#{P("gk")}", {{y: 0, rotation: 0}}, {{y: -46, rotation: -8, duration: .3, ease: "power2.out"}}, 0);'
          f'tl.to("#{P("ball")}", {{x: {sx}, y: {sy}, rotation: 560, scale: 1, duration: .3, ease: "bounce.out"}}, .32);'
          f'tl.to("#{P("gk")}", {{y: 0, rotation: -80, x: -250, duration: .35, ease: "power2.in"}}, .34);'
          f'tl.fromTo("#{P("oops")}", {{opacity: 0, scale: .4}}, {{opacity: 1, scale: 1, duration: .15, ease: "back.out(3)"}}, .36);'
          f'tl.to("#{P("oops")}", {{opacity: 0, duration: .15}}, .9);'
          # tap-in into the empty net
          f'tl.fromTo("#{P("kl")}", {{rotation: 0, transformOrigin: "50% 0%"}}, {{rotation: -50, transformOrigin: "50% 0%", duration: .1, ease: "back.out(3)"}}, {tk - .04:.2f});'
          f'tl.to("#{P("kl")}", {{rotation: 0, duration: .25}}, {tk + .2:.2f});'
          f'tl.to("#{P("ball")}", {{x: {tx}, y: {ty}, scale: .75, rotation: 900, duration: {tn - tk:.2f}, ease: "power2.out"}}, {tk:.2f});'
          + "".join(f'tl.fromTo("#{P(f"bg{k}")}", {{x: {sx}, y: {sy}, opacity: {(.4, .2, .1)[k]}}}, {{x: {tx}, y: {ty}, scale: .75, duration: {tn - tk:.2f}, ease: "power2.out", immediateRender: false}}, {tk + .03 * (k + 1):.2f});'
                    f'tl.to("#{P(f"bg{k}")}", {{opacity: 0, duration: .05}}, {tn + .03 * (k + 1):.2f});' for k in range(3))
          + f'tl.to("#{P("ball")}", {{y: {GT + GH - 66}, duration: .45, ease: "bounce.out"}}, {tn + .05:.2f});'
          f'tl.fromTo("#{P("npat")}", {{scale: 1}}, {{scale: 1.14, duration: .1, ease: "power2.out"}}, {tn:.2f});'
          f'tl.to("#{P("npat")}", {{scale: 1, duration: .6, ease: "elastic.out(1,0.4)"}}, {tn + .1:.2f});'
          f'tl.fromTo("#{P("flash")}", {{opacity: 0}}, {{opacity: .3, duration: .04, yoyo: true, repeat: 1}}, {tn:.2f});'
          f'tl.fromTo("#{P("s1")}", {{scale: 2.2}}, {{scale: 1, duration: .3, ease: "back.out(2)", immediateRender: false}}, {tn + .05:.2f});'
          f'tl.set("#{P("s0")}", {{opacity: 0}}, {tn + .05:.2f});tl.set("#{P("s1")}", {{opacity: 1}}, {tn + .05:.2f});'
          + "".join(f'tl.fromTo("#{P(f"cf{k}")}", {{x: 0, y: 0, rotation: 0, opacity: 0}}, {{x: {_rnd(k, -560, 140):.0f}, y: {_rnd(k + 9, -200, 420):.0f}, rotation: {_rnd(k + 3, -400, 400):.0f}, opacity: 1, duration: .9, ease: "power2.out", immediateRender: false}}, {tn:.2f});'
                    f'tl.to("#{P(f"cf{k}")}", {{opacity: 0, duration: .3}}, {tn + .95:.2f});' for k in range(22))
          + shake(cx, tn, 16)
          + f'(function(){{ const o = {{v: 0}}, el = document.querySelector("#{P("cnt")}"); const f = () => {{ el.textContent = "\\u00a3" + Math.round(o.v).toLocaleString("en-GB") + (o.v >= {b.get("worth", 205000000) * .999:.0f} ? "{b.get("worth_suffix", "")}" : ""); }};'
            f'tl.fromTo(o, {{v: 0}}, {{v: {b.get("worth", 205000000)}, duration: .85, ease: "expo.out", immediateRender: false, onUpdate: f}}, {tn + .05:.2f}); }})();'
          + f'tl.fromTo("#{P("cnt")}", {{scale: 1.15}}, {{scale: 1, duration: .4, ease: "back.out(2)", immediateRender: false}}, {tn + .9:.2f});'
          # celebration: knee slide then fist-pump loop
          f'tl.set("#{P("h")}", {{opacity: 0}}, {tn + .25:.2f});tl.set("#{P("hu")}", {{opacity: 1}}, {tn + .25:.2f});'
          f'tl.fromTo(["#{P("hu")}", "#{P("hs")}"], {{x: {run}}}, {{x: 600, duration: .8, ease: "power2.out", immediateRender: false}}, {tn + .25:.2f});'
          f'tl.fromTo("#{P("hu")}", {{y: 0}}, {{y: -26, duration: .3, ease: "sine.inOut", yoyo: true, repeat: {max(1, int((cx.dur - tn - 1.1) / .3) - 1)}}}, {tn + 1.05:.2f});'
          + "".join(f'tl.fromTo("#{P(f"fl{k}")}", {{opacity: .85}}, {{opacity: 1, duration: 1.5, yoyo: true, repeat: {int(cx.dur / 1.5)}, ease: "sine.inOut"}}, {k * .7:.2f});' for k in range(2)))
    js += f'tl.fromTo("#{P("clk")}", {{scale: 1}}, {{scale: 1.1, duration: .5, yoyo: true, repeat: {int(cx.dur / .5)}, ease: "sine.inOut"}}, 0);'
    cues = [(0.0, "whoosh"), (.34, "thud"), (tk, "thud"), (tn, "boom"), (tn + .05, "stamp")]
    first = None
    for i, (big, sub, col, w) in enumerate(b["cards"]):
        t = T(cx, {"w": w}, "w", 3 + i * 2)
        first = t if first is None else first
        js += (f'tl.set("#{P(f"c{i}")}", {{opacity: 0}}, 0);'
               f'tl.fromTo("#{P(f"c{i}")}", {{opacity: 0, x: -120, scaleX: .4}}, {{opacity: 1, x: 0, scaleX: 1, duration: .4, ease: "back.out(1.8)"}}, {t:.2f});'
               f'tl.to("#{P(f"c{i}")}", {{y: -4, duration: 1, yoyo: true, repeat: {max(1, int((cx.dur - t - .5) / 1) - 1)}, ease: "sine.inOut"}}, {t + .5:.2f});')
        cues.append((t, "pop" if i % 2 else "coin"))
    if first is not None:
        js += f'tl.to(["#{P("ball")}", "#{P("gk")}"], {{opacity: 0, duration: .3}}, {max(tn + 1.2, first - .35):.2f});'
    oops = (f'<div id="{P("oops")}" style="position:absolute;left:{GL + 470}px;top:{GT + 20}px;opacity:0"><span style="display:inline-block;padding:4px 18px;border-radius:12px;background:#c8102e;'
            f'font:900 40px Montserrat;color:#fff;transform:rotate(-6deg)">DROPPED IT!</span></div>')
    out = net + keeper + ball + bits + cards + hero + oops + sb + worth
    return _scene2(cx, b, P, _bg_goal(P, cx.dur), _stage(P, out), js, cues)



def art_v_table2(cx, b, P):
    """#34 v2 ONE shot: a floodlit league-table board (20 rows: numeral, kit badge, pitch-green prize bar = merit shares).
    Two highlighted clubs level on points; their labels change on cue (swap list), a £ bag flies from the lower row to the
    higher one, and the 1st/20th prize callouts pop. labels={pos: [(text, colour, word|time), ...]}, bag=(from, to, word)."""
    share = b.get("share", 3.76)
    RT, RH, RG, BL, BW = 440, 32, 40, 200, 520
    kits = ["#c8102e", "#6cabdd", "#1f4fbf", "#7a263a", "#ffffff", "#2a9d4b", "#f5a12c", "#111111", "#d71920", "#0057b8"]
    hl = b.get("hl", {})
    rows = ('<div style="position:absolute;left:48px;right:48px;top:410px;height:870px;border-radius:24px;background:rgba(8,11,22,.82);'
            'border:4px solid #2b3550;box-shadow:0 24px 60px rgba(0,0,0,.6)"></div>')
    for p_ in range(1, 21):
        y = RT + (p_ - 1) * RG
        w = (21 - p_) / 20 * BW
        k1, k2 = hl.get(p_, (kits[p_ % 10], kits[(p_ * 3 + 1) % 10]))
        bar = GOLD if p_ == 1 else ("#c8102e" if p_ >= 18 else ("#35c065" if p_ in hl else "#2a9d4b"))
        rows += (f'<div id="{P(f"rw{p_}")}" style="position:absolute;left:0;top:{y}px;width:1080px;height:{RH}px;transform-origin:50% 50%">'
                 f'<div style="position:absolute;left:70px;width:56px;top:0;height:{RH}px;text-align:right;font:900 28px Montserrat;color:{"#fff" if p_ in hl else "rgba(255,255,255,.75)"};line-height:{RH}px">{p_}</div>'
                 f'<div style="position:absolute;left:142px;top:1px;width:30px;height:30px;border-radius:50%;background:linear-gradient(90deg,{k1} 50%,{k2} 50%);border:2px solid rgba(255,255,255,.6);box-sizing:border-box"></div>'
                 f'<div id="{P(f"r{p_}")}" style="position:absolute;left:{BL}px;top:3px;width:{w:.0f}px;height:{RH - 6}px;border-radius:7px;background:{bar};transform-origin:0 50%;'
                 f'{"box-shadow:0 0 18px rgba(53,192,101,.7);" if p_ in hl else ""}"></div></div>')
    labs, js, cues = "", "", [(0.0, "whoosh")]
    for p_, seq in b.get("labels", {}).items():
        x = BL + (21 - p_) / 20 * BW + 16
        for j, (txt, col, w) in enumerate(seq):
            cid = f"lb{p_}_{j}"
            labs += (f'<div id="{P(cid)}" style="position:absolute;left:{x:.0f}px;top:{RT + (p_ - 1) * RG - 8}px;height:48px;display:flex;align-items:center">'
                     f'<span style="padding:3px 16px;border-radius:12px;background:{col};font:900 30px Montserrat;color:{"#1a1208" if col == GOLD else "#fff"};white-space:nowrap">{txt}</span></div>')
            t = T(cx, {"w": w}, "w", 1 + j * 3) if not isinstance(w, (int, float)) else w
            js += (f'tl.set("#{P(cid)}", {{opacity: 0}}, 0);tl.fromTo("#{P(cid)}", {{opacity: 0, x: -30}}, {{opacity: 1, x: 0, duration: .3, ease: "back.out(2)"}}, {t:.2f});'
                   + shake(cx, t + .05, 5))
            cues.append((t, "pop"))
            if j + 1 < len(seq):
                w2 = seq[j + 1][2]
                t2 = T(cx, {"w": w2}, "w", t + 3) if not isinstance(w2, (int, float)) else w2
                js += f'tl.to("#{P(cid)}", {{opacity: 0, x: 30, duration: .2}}, {t2 - .2:.2f});'
    head = (f'<div style="position:absolute;left:0;right:0;top:140px;text-align:center;font:900 36px Montserrat;letter-spacing:.12em;color:#fff">{b.get("label", "ONE PLACE HIGHER =")}</div>'
            f'<div style="position:absolute;left:0;right:0;top:182px;text-align:center"><span id="{P("cnt")}" style="display:inline-block;font:900 140px Montserrat;color:{GOLD};{SH}">£{share:.2f}M</span></div>'
            f'<div style="position:absolute;left:0;right:0;top:350px;text-align:center;font:800 28px Montserrat;letter-spacing:.1em;color:rgba(255,255,255,.8)">PREMIER LEAGUE MERIT MONEY · 2025/26</div>')
    js += "".join(f'tl.fromTo("#{P(f"r{p_}")}", {{scaleX: .3}}, {{scaleX: 1, duration: .6, ease: "power3.out"}}, {(20 - p_) * .025:.2f});' for p_ in range(1, 21))
    for p_ in hl:
        js += f'tl.fromTo("#{P(f"rw{p_}")}", {{scale: 1}}, {{scale: 1.03, duration: .45, yoyo: true, repeat: {int(cx.dur / .45)}, ease: "sine.inOut"}}, .7);'
    js += f'tl.fromTo("#{P("cnt")}", {{scale: 1}}, {{scale: 1.05, duration: .5, yoyo: true, repeat: {int(cx.dur / .5)}, ease: "sine.inOut"}}, 0);'
    # a shimmer sweeping down the board every 2.5 s
    shim = f'<div id="{P("sh")}" style="position:absolute;left:52px;right:52px;top:414px;height:60px;background:linear-gradient(180deg,rgba(255,255,255,0),rgba(255,255,255,.08),rgba(255,255,255,0))"></div>'
    js += f'tl.fromTo("#{P("sh")}", {{y: 0}}, {{y: 800, duration: 2.5, ease: "none", repeat: {int(cx.dur / 2.5)}}}, 0);'
    bag = ""
    if b.get("bag"):
        pf, pt, w = b["bag"]
        t = T(cx, {"w": w}, "w", cx.dur * .5)
        x0, y0 = BL + 110, RT + (pf - 1) * RG - 40
        bag = (f'<div id="{P("bag")}" style="position:absolute;left:{x0:.0f}px;top:{y0}px;width:110px;height:110px;border-radius:50% 50% 44% 44%;background:radial-gradient(#ffe39a,#e8b25a 60%,#b07a1e);'
               f'border:5px solid #fff4;font:900 26px Montserrat;color:#1a1208;display:flex;align-items:center;justify-content:center;opacity:0">£{share:.2f}M</div>')
        js += (f'tl.fromTo("#{P("bag")}", {{opacity: 0, scale: .3, x: 0, y: 0}}, {{opacity: 1, scale: 1, duration: .25, ease: "back.out(2)"}}, {t:.2f});'
               f'tl.to("#{P("bag")}", {{x: 0, y: {(pt - pf) * RG - 70}, duration: .5, ease: "power2.inOut"}}, {t + .3:.2f});'
               f'tl.to("#{P("bag")}", {{y: {(pt - pf) * RG}, opacity: 0, scale: .5, duration: .25, ease: "power2.in"}}, {t + .8:.2f});'
               f'tl.fromTo("#{P(f"r{pt}")}", {{scaleY: 1}}, {{scaleY: 1.6, duration: .12, yoyo: true, repeat: 3}}, {t + 1.0:.2f});' + shake(cx, t + 1.0, 10))
        cues += [(t, "whoosh"), (t + 1.0, "coin")]
    return _scene2(cx, b, P, world(P, "night", stadium=True, pitch=True), _stage(P, rows + shim + labs + bag + head), js, cues)



# ------------------------------------------------------------------ multi-scene kit (#33 v3, #34 v3)
def _kick(P, txt, top=160, size=40, col="#fff"):
    """Small kicker line at the top of a scene (y 150-230): never collides with the heads system (y 410)."""
    return (f'<div id="{P("kick")}" style="position:absolute;left:40px;right:40px;top:{top}px;text-align:center;font:900 {size}px Montserrat;letter-spacing:.1em;'
            f'color:{col};text-shadow:0 6px 24px rgba(0,0,0,.6)">{txt}</div>')


def _kick_js(P):
    return f'tl.fromTo("#{P("kick")}", {{opacity: 0, y: -20}}, {{opacity: 1, y: 0, duration: .3, ease: "power3.out"}}, .05);'


def _whip(P):
    import paycheck as _pc
    blur = (f'tl.fromTo("#{P("stage")}", {{filter: "blur(14px)"}}, {{filter: "blur(0px)", duration: .3, ease: "power2.out"}}, 0);'
            f'tl.set("#{P("stage")}", {{filter: "none"}}, .31);') if _pc.FX[0] else ""
    return f'tl.fromTo("#{P("stage")}", {{scale: 1.25, rotation: -3}}, {{scale: 1, rotation: 0, duration: .32, ease: "power3.out"}}, 0);' + blur


def _num(P, cid, end, t, dur=.9, fmt="m", start=0, cur="\\u00a3", suf=""):
    f = {"m": f'"{cur}" + (o.v < 10 ? o.v.toFixed(o.v >= {end} - .001 && {end} == Math.round({end}) ? 0 : 2) : Math.round(o.v)) + "M" + (o.v >= {end} - .001 ? "{suf}" : "")',
         "bn": f'"{cur}" + o.v.toFixed(o.v >= {end} - .001 && {end} == Math.round({end}) ? 0 : 1) + "BN" + (o.v >= {end} - .001 ? "{suf}" : "")', "gbp": '"\\u00a3" + Math.round(o.v).toLocaleString("en-GB")', "int": 'String(Math.round(o.v))'}[fmt]
    return (f'(function(){{ const o = {{v: {start}}}, el = document.querySelector("#{P(cid)}"); tl.fromTo(o, {{v: {start}}}, {{v: {end}, duration: {dur:.2f}, ease: "expo.out", immediateRender: false, '
            f'onUpdate: () => {{ el.textContent = {f}; }} }}, {t:.2f}); }})();')


def art_v_board(cx, b, P):
    """Stadium big screen: kicker line, HOME score-score AWAY, a clock/FT chip; score flips on cue (flip=[(side, val, word)]);
    an optional big stamp/coin under the screen on w_stamp (stamp=(text, colour)). Screen LEDs shimmer, camera pushes in."""
    home, away = b["teams"]
    hs, as_ = b.get("score", (0, 0))
    chip = b.get("clock", "FULL TIME")
    scr = (f'<div id="{P("scr")}" style="position:absolute;left:70px;width:940px;top:540px;height:400px;border-radius:26px;background:#05070d;border:10px solid #232a3d;'
           f'box-shadow:0 0 80px rgba(120,160,255,.18),0 30px 70px rgba(0,0,0,.7);overflow:hidden">'
           f'<div style="position:absolute;inset:0;background:radial-gradient(circle,rgba(255,255,255,.06) 0 2px,rgba(0,0,0,0) 3px) 0 0/12px 12px"></div>'
           f'<div id="{P("led")}" style="position:absolute;left:0;right:0;top:0;height:70px;background:linear-gradient(180deg,rgba(255,255,255,0),rgba(255,255,255,.07),rgba(255,255,255,0))"></div>'
           f'<div style="position:absolute;left:0;right:0;top:36px;text-align:center"><span id="{P("chip")}" style="display:inline-block;padding:4px 24px;border-radius:12px;background:#c8102e;font:900 42px Montserrat;color:#fff">{chip}</span></div>'
           f'<div style="position:absolute;left:20px;width:440px;top:292px;text-align:center;font:900 {b.get("name_size", 54)}px Montserrat;color:#fff;white-space:nowrap">{home}</div>'
           f'<div style="position:absolute;left:460px;width:440px;top:292px;text-align:center;font:900 {b.get("name_size", 54)}px Montserrat;color:#fff;white-space:nowrap">{away}</div>'
           f'<div style="position:absolute;left:0;right:0;top:100px;text-align:center;font:900 170px Montserrat;line-height:1;color:{GOLD};perspective:400px">'
           f'<span id="{P("hs")}" style="display:inline-block">{hs}</span>-<span id="{P("as")}" style="display:inline-block">{as_}</span></div></div>')
    js = _whip(P) + _kick_js(P) + (f'tl.fromTo("#{P("led")}", {{y: -80}}, {{y: 420, duration: 1.6, repeat: {int(cx.dur / 1.6)}, ease: "none"}}, 0);'
                                   f'tl.fromTo("#{P("chip")}", {{opacity: 1}}, {{opacity: .55, duration: .5, yoyo: true, repeat: {int(cx.dur / .5)}, ease: "sine.inOut"}}, .2);'
                                   f'tl.fromTo("#{P("scr")}", {{scale: .97}}, {{scale: 1.02, duration: {cx.dur:.2f}, ease: "none"}}, 0);')
    cues = [(0.0, "whoosh")]
    for side, val, w in b.get("flip", []):
        t = T(cx, {"w": w}, "w", .6)
        sid = "hs" if side == 0 else "as"
        js += (f'tl.set("#{P(sid)}", {{textContent: "{val}"}}, {t:.2f});tl.fromTo("#{P(sid)}", {{rotationX: 90, scale: 1.4}}, {{rotationX: 0, scale: 1, duration: .35, ease: "back.out(2)", immediateRender: false}}, {t:.2f});'
               + shake(cx, t + .05, 10))
        cues.append((t, "boom"))
    st = ""
    if b.get("stamp"):
        txt, col = b["stamp"]
        t = T(cx, b, "w_stamp", .8)
        st = (f'<div id="{P("st")}" style="position:absolute;left:0;right:0;top:1000px;text-align:center"><span style="display:inline-block;padding:10px 34px;border-radius:22px;background:{col};'
              f'border:5px solid rgba(255,255,255,.5);font:900 {b.get("stamp_size", 84)}px Montserrat;color:{"#1a1208" if col == GOLD else "#fff"};box-shadow:0 20px 50px rgba(0,0,0,.6);transform:rotate(-3deg)">{txt}</span></div>')
        js += (f'tl.set("#{P("st")}", {{opacity: 0}}, 0);tl.fromTo("#{P("st")}", {{opacity: 0, scale: 2.4}}, {{opacity: 1, scale: 1, duration: .3, ease: "back.out(2)"}}, {t:.2f});'
               f'tl.to("#{P("st")}", {{scale: 1.05, duration: .45, yoyo: true, repeat: {max(1, int((cx.dur - t) / .45) - 1)}, ease: "sine.inOut"}}, {t + .3:.2f});' + shake(cx, t + .05, 14))
        cues.append((t, "stamp"))
        coins = "".join(f'<div id="{P(f"co{k}")}" style="position:absolute;left:520px;top:1060px;width:46px;height:46px;border-radius:50%;background:radial-gradient(#ffe39a,#e8b25a 60%,#b07a1e);opacity:0"></div>' for k in range(12))
        st += coins
        js += "".join(f'tl.fromTo("#{P(f"co{k}")}", {{x: 0, y: 0, opacity: 1}}, {{x: {_rnd(k, -480, 480):.0f}, y: {_rnd(k + 4, -560, 160):.0f}, opacity: 0, rotation: {_rnd(k, -300, 300):.0f}, duration: 1.0, ease: "power2.out", immediateRender: false}}, {t + .05:.2f});' for k in range(12))
    dt = ""
    if b.get("date"):
        dt = (f'<div id="{P("dt")}" style="position:absolute;left:0;right:0;top:440px;text-align:center"><span style="display:inline-block;padding:6px 26px;border-radius:14px;background:rgba(8,11,22,.85);'
              f'border:3px solid {GOLD};font:900 40px Montserrat;letter-spacing:.08em;color:{GOLD}">{b["date"]}</span></div>')
        js += f'tl.fromTo("#{P("dt")}", {{opacity: 0, y: -20}}, {{opacity: 1, y: 0, duration: .3, ease: "power3.out"}}, .15);'
    return _scene2(cx, b, P, world(P, "night", stadium=True, pitch=True), _stage(P, _kick(P, b.get("kicker", "")) + dt + scr + st), js, cues)


def art_v_versus(cx, b, P):
    """Two fat bars race: rows=[(label, value_text, frac, colour, word)]; each fills on its cue with its number counting up;
    stamp=(text, colour, row_index, word) slams on a row at the end (e.g. 'BEATEN' / '+£3.76M')."""
    rows = b["rows"]
    out, js, cues = _kick(P, b.get("kicker", "")), _whip(P) + _kick_js(P), [(0.0, "whoosh")]
    for i, (lab, val, frac, col, w) in enumerate(rows):
        y = 560 + i * b.get("gap", 300)
        out += (f'<div style="position:absolute;left:80px;right:80px;top:{y}px;font:900 44px Montserrat;color:#fff;text-shadow:0 4px 18px rgba(0,0,0,.7)">{lab}</div>'
                f'<div style="position:absolute;left:80px;width:920px;top:{y + 66}px;height:130px;border-radius:24px;background:rgba(255,255,255,.1);border:4px solid rgba(255,255,255,.35);overflow:hidden">'
                f'<div id="{P(f"b{i}")}" style="height:100%;width:{frac * 100:.0f}%;background:linear-gradient(90deg,{col},{col}cc);transform-origin:0 50%"></div></div>'
                f'<div id="{P(f"v{i}")}" style="position:absolute;left:110px;top:{y + 84}px;font:900 84px Montserrat;color:#fff;text-shadow:0 6px 20px rgba(0,0,0,.5)">{val}</div>')
        t = T(cx, {"w": w}, "w", .3 + i * 1.5) if not isinstance(w, (int, float)) else w
        js += (f'tl.fromTo("#{P(f"b{i}")}", {{scaleX: 0}}, {{scaleX: 1, duration: .9, ease: "power3.out"}}, {t:.2f});'
               f'tl.set("#{P(f"v{i}")}", {{opacity: 0}}, 0);tl.fromTo("#{P(f"v{i}")}", {{opacity: 0, x: -40}}, {{opacity: 1, x: 0, duration: .3, ease: "back.out(2)"}}, {t + .4:.2f});')
        cues += [(t, "whoosh"), (t + .5, "coin")]
    if b.get("stamp"):
        txt, col, ri, w = b["stamp"]
        t = T(cx, {"w": w}, "w", cx.dur - 1.5)
        y = 560 + ri * b.get("gap", 300) + 80
        pos = f"left:0;right:0;text-align:center;top:{y + 150}px" if b.get("stamp_below") else f"right:100px;top:{y}px"
        out += (f'<div id="{P("st")}" style="position:absolute;{pos}"><span style="display:inline-block;padding:8px 26px;border-radius:16px;background:{col};border:5px solid #fff;'
                f'font:900 60px Montserrat;color:{"#1a1208" if col == GOLD else "#fff"};transform:rotate(-6deg);box-shadow:0 14px 40px rgba(0,0,0,.6)">{txt}</span></div>')
        js += f'tl.set("#{P("st")}", {{opacity: 0}}, 0);tl.fromTo("#{P("st")}", {{opacity: 0, scale: 2.6}}, {{opacity: 1, scale: 1, duration: .28, ease: "back.out(2)"}}, {t:.2f});' + shake(cx, t + .05, 14)
        cues.append((t, "stamp"))
    return _scene2(cx, b, P, world(P, "night", stadium=True, pitch=True), _stage(P, out), js, cues)


def _crest(k1, k2, size=170):
    return (f'<div style="width:{size}px;height:{size * 1.15:.0f}px;border-radius:24px 24px 50% 50%;background:linear-gradient(90deg,{k1} 50%,{k2} 50%);'
            f'border:7px solid rgba(255,255,255,.85);box-shadow:0 16px 40px rgba(0,0,0,.55);box-sizing:border-box"></div>')


def art_v_level(cx, b, P):
    """Two club cards side by side (crest in kit colours, name, big stat), a middle sign ('=' / 'vs'); each card has a list
    of chips that replace each other on cue: clubs=[(name, k1, k2, stat, [(chip, colour, word|time)])]."""
    out, js, cues = _kick(P, b.get("kicker", "")), _whip(P) + _kick_js(P), [(0.0, "whoosh")]
    for i, (name, k1, k2, stat, chips) in enumerate(b["clubs"]):
        x = 70 + i * 500
        out += (f'<div id="{P(f"cd{i}")}" style="position:absolute;left:{x}px;width:440px;top:540px;height:560px;border-radius:30px;background:rgba(8,11,22,.85);'
                f'border:5px solid {k1};box-shadow:0 24px 60px rgba(0,0,0,.6);text-align:center">'
                f'<div style="display:flex;justify-content:center;margin-top:40px">{_crest(k1, k2)}</div>'
                f'<div style="font:900 {52 if len(name) <= 9 else 42}px Montserrat;color:#fff;margin-top:26px;white-space:nowrap">{name}</div>'
                f'<div id="{P(f"sv{i}")}" style="font:900 80px Montserrat;color:{GOLD};margin-top:6px">{stat}</div></div>')
        js += (f'tl.fromTo("#{P(f"cd{i}")}", {{x: {-700 if i == 0 else 700}}}, {{x: 0, duration: .45, ease: "power3.out"}}, {.05 + i * .12:.2f});'
               f'tl.to("#{P(f"cd{i}")}", {{y: -10, duration: {.9 + i * .15:.2f}, yoyo: true, repeat: {int(cx.dur / .9)}, ease: "sine.inOut"}}, .6);')
        for j, (txt, col, w) in enumerate(chips):
            cid = f"ch{i}_{j}"
            out += (f'<div id="{P(cid)}" style="position:absolute;left:{x}px;width:440px;top:1130px;text-align:center"><span style="display:inline-block;padding:6px 20px;border-radius:14px;'
                    f'background:{col};font:900 {b.get("chip_size", 38)}px Montserrat;color:#fff;box-shadow:0 10px 30px rgba(0,0,0,.5)">{txt}</span></div>')
            t = T(cx, {"w": w}, "w", .5 + j * 2) if not isinstance(w, (int, float)) else w
            js += f'tl.set("#{P(cid)}", {{opacity: 0}}, 0);tl.fromTo("#{P(cid)}", {{opacity: 0, scale: 1.8}}, {{opacity: 1, scale: 1, duration: .25, ease: "back.out(2)"}}, {t:.2f});' + shake(cx, t + .04, 6)
            cues.append((t, "pop"))
            if j + 1 < len(chips):
                w2 = chips[j + 1][2]
                t2 = T(cx, {"w": w2}, "w", t + 2) if not isinstance(w2, (int, float)) else w2
                js += f'tl.to("#{P(cid)}", {{opacity: 0, duration: .15}}, {t2 - .15:.2f});'
    if b.get("sign"):
        out += (f'<div id="{P("sg")}" style="position:absolute;left:490px;width:100px;top:770px;height:100px;border-radius:50%;background:{GOLD};font:900 56px Montserrat;color:#1a1208;'
                f'display:flex;align-items:center;justify-content:center;box-shadow:0 10px 30px rgba(0,0,0,.6)">{b["sign"]}</div>')
        js += f'tl.fromTo("#{P("sg")}", {{scale: 0, rotation: -180}}, {{scale: 1, rotation: 0, duration: .4, ease: "back.out(2)"}}, .5);'
    return _scene2(cx, b, P, world(P, "night", stadium=True, pitch=True), _stage(P, out), js, cues)


def art_v_bracket(cx, b, P):
    """Play-off path: SEMI-FINAL box (A beat B), a red EXPELLED stamp lands on A (w_out), B slides along the arrow into the FINAL box
    (w_in), then the final result chip (w_res). Kit crests on every team."""
    (an, ak1, ak2), (bn, bk1, bk2), (cn, ck1, ck2) = b["teams"]
    row = lambda cid, n, k1, k2: (f'<div id="{P(cid)}" style="display:flex;align-items:center;gap:22px">{_crest(k1, k2, 70)}'
                                   f'<span style="font:900 48px Montserrat;color:#fff">{n}</span></div>')
    box = lambda cid, y, title, inner: (f'<div id="{P(cid)}" style="position:absolute;left:90px;width:900px;top:{y}px;height:290px;border-radius:26px;background:rgba(8,11,22,.88);'
                                        f'border:5px solid #2b3550;box-shadow:0 24px 60px rgba(0,0,0,.6);padding:26px 40px;box-sizing:border-box">'
                                        f'<div style="font:900 30px Montserrat;letter-spacing:.16em;color:{GOLD}">{title}</div>'
                                        f'<div style="display:flex;flex-direction:column;gap:14px;margin-top:18px">{inner}</div></div>')
    out = (_kick(P, b.get("kicker", "")) + box("bx1", 520, b.get("t1", "SEMI-FINAL"), row("ra", an + " ✓", ak1, ak2) + row("rb", bn, bk1, bk2))
           + f'<div id="{P("ar")}" style="position:absolute;left:520px;top:820px;width:40px;height:90px;background:{GOLD};clip-path:polygon(30% 0,70% 0,70% 60%,100% 60%,50% 100%,0 60%,30% 60%)"></div>'
           + box("bx2", 930, b.get("t2", "WEMBLEY FINAL"), row("rc", cn, ck1, ck2) + f'<div id="{P("slot")}" style="height:70px"></div>')
           + f'<div id="{P("ex")}" style="position:absolute;left:400px;top:610px"><span style="display:inline-block;padding:6px 20px;border:7px solid #c8102e;border-radius:14px;background:rgba(242,232,207,.92);'
             f'font:900 46px Montserrat;color:#c8102e;transform:rotate(-8deg)">{b.get("out_txt", "EXPELLED: SPYING")}</span></div>'
           + f'<div id="{P("mv")}" style="position:absolute;left:130px;top:{520 + 26 + 36 + 18 + 70 + 14}px">{row("rb2", bn, bk1, bk2)}</div>'
           + f'<div id="{P("res")}" style="position:absolute;right:130px;top:1110px"><span style="display:inline-block;padding:6px 22px;border-radius:14px;background:#c8102e;font:900 44px Montserrat;color:#fff">{b.get("res_txt", "LOST 1-0")}</span></div>')
    to, ti, tr = T(cx, b, "w_out", 1.2), T(cx, b, "w_in", 2.4), T(cx, b, "w_res", cx.dur - 1.2)
    js = (_whip(P) + _kick_js(P)
          + f'tl.fromTo("#{P("bx1")}", {{y: -60, opacity: 0}}, {{y: 0, opacity: 1, duration: .35, ease: "power3.out"}}, .05);'
          f'tl.fromTo("#{P("bx2")}", {{y: 60, opacity: 0}}, {{y: 0, opacity: 1, duration: .35, ease: "power3.out"}}, .2);'
          f'tl.fromTo("#{P("ar")}", {{y: -10}}, {{y: 10, duration: .5, yoyo: true, repeat: {int(cx.dur / .5)}, ease: "sine.inOut"}}, 0);'
          f'tl.set("#{P("ex")}", {{opacity: 0}}, 0);tl.fromTo("#{P("ex")}", {{opacity: 0, scale: 2.6}}, {{opacity: 1, scale: 1, duration: .25, ease: "back.out(2)"}}, {to:.2f});'
          f'tl.to("#{P("ra")}", {{opacity: .3, duration: .3}}, {to + .1:.2f});' + shake(cx, to + .05, 14)
          + f'tl.set("#{P("mv")}", {{opacity: 0}}, 0);tl.set("#{P("mv")}", {{opacity: 1}}, {ti:.2f});tl.set("#{P("rb")}", {{opacity: .3}}, {ti:.2f});'
          f'tl.fromTo("#{P("mv")}", {{y: 0}}, {{y: {930 - 520:.0f}, duration: .6, ease: "power3.inOut", immediateRender: false}}, {ti:.2f});'
          f'tl.set("#{P("res")}", {{opacity: 0}}, 0);tl.fromTo("#{P("res")}", {{opacity: 0, scale: 2}}, {{opacity: 1, scale: 1, duration: .25, ease: "back.out(2)"}}, {tr:.2f});' + shake(cx, tr + .05, 8))
    return _scene2(cx, b, P, world(P, "night", stadium=True, pitch=True), _stage(P, out), js, [(0.0, "whoosh"), (to, "stamp"), (ti, "whoosh"), (tr, "thud")])


def art_v_stack(cx, b, P):
    """A tower of £ notes builds up the screen while the counter climbs to `total` (£m); kicker + sub line ('AT LEAST · 3 SEASONS · DELOITTE')."""
    n = b.get("n", 16)
    notes = "".join(f'<div id="{P(f"n{k}")}" style="position:absolute;left:{300 + _rnd(k, -30, 30):.0f}px;top:{1200 - k * 40}px;width:480px;height:70px;border-radius:12px;'
                    f'background:linear-gradient(135deg,#2a9d4b,#146b31);border:4px solid #ffffff44;box-shadow:0 8px 20px rgba(0,0,0,.4);transform:rotate({_rnd(k + 2, -4, 4):.1f}deg);'
                    f'font:900 40px Montserrat;color:#ffffffcc;display:flex;align-items:center;padding-left:24px;box-sizing:border-box">{b.get("cur", "£")}</div>' for k in range(n))
    head = (_kick(P, b.get("kicker", "")) +
            f'<div style="position:absolute;left:0;right:0;top:240px;text-align:center"><span id="{P("cnt")}" style="display:inline-block;font:900 150px Montserrat;color:{GOLD};{SH}">{b.get("cur", "£")}0</span></div>'
            f'<div style="position:absolute;left:0;right:0;top:420px;text-align:center;font:900 34px Montserrat;letter-spacing:.08em;color:#fff">{b.get("sub", "")}</div>')
    tg = T(cx, b, "w_go", .2)
    js = (_whip(P) + _kick_js(P) + _num(P, "cnt", b["total"], tg, dur=max(.8, min(2.2, cx.dur - tg - .5)), fmt=b.get("fmt", "m"), cur=b.get("cur", "\\u00a3"), suf=b.get("suf", ""))
          + "".join(f'tl.fromTo("#{P(f"n{k}")}", {{y: -200, opacity: 0}}, {{y: 0, opacity: 1, duration: .3, ease: "power2.in"}}, {tg + k * .1:.2f});' for k in range(n))
          + shake(cx, tg + n * .1 + .3, 10))
    return _scene2(cx, b, P, world(P, "night", stadium=True, pitch=True), _stage(P, notes + head), js, [(tg, "riser"), (tg + n * .1 + .3, "boom")])



# ------------------------------------------------------------------ #35: a football game goes from flat to real, one effect at a time
def art_v_fx(cx, b, P):
    """Numbered list builds at the top (2 columns); below, a night-match viewport starts flat and gains one effect per cue:
    steps=[(name, word)] in this order: noise, normal, roughness, AO, HDRI sky, soft shadows, reflection, SSS, particles,
    volumetric, motion blur, colour grade. w_cta flips BEFORE/AFTER then shows the question."""
    steps = b["steps"]
    VT, VH, W = 600, 720, 1080
    PT = 330  # pitch top inside the viewport
    fid = lambda n: P("f" + n)
    # ---------- list
    lst = ""
    for i, (name, w) in enumerate(steps):
        col, row = i // 6, i % 6
        lst += (f'<div id="{P(f"li{i}")}" style="position:absolute;left:{34 + col * 496}px;top:{200 + row * 64}px;white-space:nowrap;font:900 39px Montserrat;color:#fff;'
                f'text-shadow:0 4px 14px rgba(0,0,0,.6);transform-origin:0 50%"><span style="display:inline-block;width:{56 if i < 6 else 66}px;color:{GOLD}">{i + 1}</span>{name}</div>')
    # ---------- hero (player doing kick-ups), built in the #31 coordinates then scaled
    body = striker(P, 0, 0, .8)
    i0, i1 = body.index('<rect x="116" y="250"'), body.index('<rect x="66" y="236"')
    body = body[:i0] + f'<g id="{P("kl")}" style="transform-origin:131px 256px">' + body[i0:i1] + '</g>' + body[i1:]
    ballsvg = ('<svg viewBox="0 0 64 64" width="64" height="64"><circle cx="32" cy="32" r="30" fill="#fff" stroke="#1a1a1a" stroke-width="3"/>'
               '<polygon points="32,20 43,28 39,41 25,41 21,28" fill="#1a1a1a"/>'
               '<path d="M32 20 L32 3 M43 28 L59 23 M39 41 L49 56 M25 41 L15 56 M21 28 L5 23" stroke="#1a1a1a" stroke-width="3"/></svg>')
    HX, HY, HS = 400, 270, .74   # hero wrapper position + scale inside the viewport; feet line ~ HY + 456*HS
    feet = HY + 456 * HS
    def hero(inner, hid):
        return f'<div id="{P(hid)}" style="position:absolute;left:{HX}px;top:{HY}px;width:400px;height:520px;transform:scale({HS});transform-origin:0 0">{inner}</div>'
    # soft shadows (step 6) + AO contact (step 4) live in hero space
    ao_hero = f'<div style="position:absolute;left:40px;top:446px;width:200px;height:26px;border-radius:50%;background:rgba(0,0,0,.75);filter:blur(3px)"></div>'
    soft = "".join(f'<div style="position:absolute;left:{120 - 130}px;top:440px;width:260px;height:38px;border-radius:50%;background:rgba(0,0,0,.42);filter:blur(9px);'
                   f'transform:rotate({a}deg) translateX({dx}px);transform-origin:50% 50%"></div>' for a, dx in ((-14, -90), (14, 90), (-4, -40), (6, 50)))
    soft += f'<div id="{P("bs")}" style="position:absolute;left:218px;top:440px;width:70px;height:18px;border-radius:50%;background:rgba(0,0,0,.45);filter:blur(4px)"></div>'
    sss = (f'<div style="position:absolute;left:62px;top:2px;width:120px;height:130px;border-radius:50%;background:radial-gradient(circle,rgba(255,110,70,0) 40%,rgba(255,110,70,.55) 62%,rgba(255,110,70,0) 76%);'
           f'mix-blend-mode:screen;filter:blur(4px)"></div>')
    trail = (f'<div id="{P("trail")}" style="position:absolute;left:226px;top:300px;width:52px;height:150px;border-radius:26px;'
             f'background:linear-gradient(180deg,rgba(255,255,255,0),rgba(255,255,255,.55));filter:blur(5px)"></div>')
    player = f'<div id="{P("h")}" style="position:absolute;left:0;top:0;transform-origin:50% 100%">{body}</div>'
    ball = f'<div id="{P("ball")}" style="position:absolute;left:222px;top:340px;width:64px;height:64px">{ballsvg}</div>'
    # ---------- SVG filters
    defs = (f'<svg width="0" height="0" style="position:absolute"><defs>'
            f'<filter id="{fid("gr")}" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".9 .35" numOctaves="2" seed="3"/>'
            f'<feColorMatrix values="0 0 0 0 .1  0 0 0 0 .35  0 0 0 0 .08  0 0 0 1.4 -.35"/></filter>'
            f'<filter id="{fid("cr")}" x="0" y="0" width="100%" height="100%"><feTurbulence type="turbulence" baseFrequency=".42" numOctaves="1" seed="9"/>'
            f'<feColorMatrix type="saturate" values="2.2"/><feComponentTransfer><feFuncA type="linear" slope="0" intercept=".9"/></feComponentTransfer></filter>'
            f'<filter id="{fid("nm")}" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".06 .35" numOctaves="2" seed="5" result="n"/>'
            f'<feDiffuseLighting in="n" surfaceScale="3" lighting-color="#ffffff"><feDistantLight azimuth="235" elevation="50"/></feDiffuseLighting></filter>'
            f'<filter id="{fid("rg")}" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".02 .06" numOctaves="2" seed="7" result="n"/>'
            f'<feSpecularLighting in="n" surfaceScale="4" specularConstant="1.3" specularExponent="16" lighting-color="#d8ecff"><fePointLight x="540" y="-120" z="260"/></feSpecularLighting></filter>'
            f'</defs></svg>')
    pitch_rect = lambda f, op, blend: (f'<svg style="position:absolute;left:0;top:{PT}px;mix-blend-mode:{blend};opacity:{op}" width="{W}" height="{VH - PT}">'
                                       f'<rect width="{W}" height="{VH - PT}" filter="url(#{f})"/></svg>')
    # ---------- base (flat) world
    sky0 = f'<div style="position:absolute;left:0;top:0;width:{W}px;height:260px;background:#1d2742"></div>'
    stars = "".join(f'<div style="position:absolute;left:{_rnd(k, 10, 1070):.0f}px;top:{_rnd(k + 3, 8, 150):.0f}px;width:3px;height:3px;border-radius:50%;background:#fff;opacity:{_rnd(k + 5, .3, .9):.2f}"></div>' for k in range(40))
    clouds = "".join(f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;border-radius:50%;background:rgba(160,170,210,.18);filter:blur(18px)"></div>'
                     for x, y, w, h in ((80, 40, 360, 70), (560, 20, 420, 80), (330, 110, 300, 50)))
    sky1 = (f'<div id="{P("x4")}" style="position:absolute;left:0;top:0;width:{W}px;height:270px;opacity:0;background:linear-gradient(180deg,#050a1d 0%,#13224a 55%,#41406a 85%,#6b5470 100%)">'
            f'{stars}<div style="position:absolute;left:820px;top:40px;width:70px;height:70px;border-radius:50%;background:#f4efe0;box-shadow:0 0 60px 20px rgba(244,239,224,.35)"></div>{clouds}</div>')
    stand = (f'<div style="position:absolute;left:0;top:160px;width:{W}px;height:{PT - 160}px;background:#2c3345"></div>'
             f'<div style="position:absolute;left:0;top:150px;width:{W}px;height:16px;background:#3b4459"></div>')
    crowd = f'<svg id="{P("x0b")}" style="position:absolute;left:0;top:172px;opacity:0" width="{W}" height="{PT - 182}"><rect width="{W}" height="{PT - 182}" filter="url(#{fid("cr")})"/></svg>'
    pylons = "".join(f'<div style="position:absolute;left:{x - 6}px;top:40px;width:12px;height:130px;background:#4a5268"></div>'
                     f'<div style="position:absolute;left:{x - 44}px;top:22px;width:88px;height:30px;border-radius:5px;background:#f1f1e6"></div>' for x in (120, 960))
    pitch = (f'<div style="position:absolute;left:0;top:{PT}px;width:{W}px;height:{VH - PT}px;background:#3a8a3a"></div>'
             f'<div style="position:absolute;left:0;top:{PT + 14}px;width:{W}px;height:5px;background:#e9efe6"></div>'
             f'<div style="position:absolute;left:330px;top:{PT + 14}px;width:420px;height:150px;border:5px solid #e9efe6;border-top:0;box-sizing:border-box"></div>')
    goal = (f'<div style="position:absolute;left:380px;top:{PT - 110}px;width:320px;height:128px;border:9px solid #f7f7f7;border-bottom:0;box-sizing:border-box;'
            f'background:repeating-linear-gradient(90deg,rgba(255,255,255,.25) 0 2px,transparent 2px 18px),repeating-linear-gradient(0deg,rgba(255,255,255,.25) 0 2px,transparent 2px 18px)"></div>')
    # ---------- effect layers
    x0 = f'<div id="{P("x0")}" style="position:absolute;inset:0;opacity:0">' + pitch_rect(fid("gr"), .9, "normal") + "".join(
        f'<div style="position:absolute;left:0;top:{PT + 20 + k * 70}px;width:{W}px;height:35px;background:rgba(255,255,255,.05)"></div>' for k in range(6)) + '</div>'
    x1 = f'<div id="{P("x1")}" style="position:absolute;inset:0;opacity:0">' + pitch_rect(fid("nm"), .6, "multiply") + '</div>'
    x2 = f'<div id="{P("x2")}" style="position:absolute;inset:0;opacity:0">' + pitch_rect(fid("rg"), .6, "screen") + '</div>'
    x3 = (f'<div id="{P("x3")}" style="position:absolute;inset:0;opacity:0">'
          f'<div style="position:absolute;left:0;top:{PT}px;width:{W}px;height:60px;background:linear-gradient(180deg,rgba(0,0,0,.6),rgba(0,0,0,0))"></div>'
          f'<div style="position:absolute;left:0;top:166px;width:{W}px;height:40px;background:linear-gradient(180deg,rgba(0,0,0,.55),rgba(0,0,0,0))"></div>'
          f'<div style="position:absolute;left:370px;top:{PT - 6}px;width:340px;height:22px;border-radius:50%;background:rgba(0,0,0,.5);filter:blur(5px)"></div></div>')
    x5h = hero(f'<div id="{P("x5")}" style="position:absolute;inset:0;opacity:0">{soft}</div>', "hw5")
    x3h = hero(f'<div id="{P("x3b")}" style="position:absolute;inset:0;opacity:0">{ao_hero}</div>', "hw3")
    refl = (f'<div id="{P("x6")}" style="position:absolute;inset:0;opacity:0">'
            + "".join(f'<div style="position:absolute;left:{x - 30}px;top:{PT + 20}px;width:60px;height:{VH - PT - 40}px;background:linear-gradient(180deg,rgba(255,250,225,.5),rgba(255,250,225,0));'
                      f'filter:blur(10px);mix-blend-mode:screen"></div>' for x in (120, 960))
            + f'<div style="position:absolute;left:{HX}px;top:{feet:.0f}px;width:400px;height:0;transform:scaleY(-1);transform-origin:0 0;opacity:.22;filter:blur(2px)">'
              f'<div style="position:absolute;left:0;top:{-456 * HS:.0f}px;width:400px;height:520px;transform:scale({HS});transform-origin:0 0">{body.replace(P("kl"), P("klr")).replace(P("ks"), P("ksr"))}</div></div>'
            + '</div>')
    x7h = hero(f'<div id="{P("x7")}" style="position:absolute;inset:0;opacity:0">{sss}</div>', "hw7")
    rain = "".join(f'<div id="{P(f"r{k}")}" style="position:absolute;left:{_rnd(k, -40, 1080):.0f}px;top:-60px;width:3px;height:{_rnd(k + 2, 30, 56):.0f}px;'
                   f'background:rgba(220,235,255,.55);transform:rotate(12deg)"></div>' for k in range(55))
    x8 = f'<div id="{P("x8")}" style="position:absolute;inset:0;opacity:0">{rain}</div>'
    cone = lambda pts: (f'<div style="position:absolute;inset:0;filter:blur(9px);mix-blend-mode:screen"><div style="position:absolute;inset:0;clip-path:polygon({pts});'
                        f'background:linear-gradient(180deg,rgba(255,248,215,.5),rgba(255,248,215,.04))"></div></div>')
    x9 = (f'<div id="{P("x9")}" style="position:absolute;inset:0;opacity:0">'
          f'<div id="{P("vl")}" style="position:absolute;inset:0">{cone("80px 30px,160px 30px,760px 700px,260px 700px")}{cone("920px 30px,1000px 30px,820px 700px,320px 700px")}</div>'
          + "".join(f'<div style="position:absolute;left:{x - 90}px;top:-50px;width:180px;height:150px;border-radius:50%;background:radial-gradient(circle,rgba(255,250,225,.9),rgba(255,250,225,0) 65%)"></div>' for x in (120, 960))
          + '</div>')
    x10h = hero(f'<div id="{P("x10")}" style="position:absolute;inset:0;opacity:0">{trail}</div>', "hw10")
    x11 = (f'<div id="{P("x11")}" style="position:absolute;inset:0;opacity:0">'
           f'<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,90,130,.22),rgba(0,0,0,0) 50%,rgba(255,140,60,.14));mix-blend-mode:soft-light"></div>'
           f'<div style="position:absolute;inset:0;background:radial-gradient(ellipse at 50% 55%,rgba(0,0,0,0) 45%,rgba(0,0,0,.6))"></div></div>')
    heroes = x3h + x5h + hero(player + ball, "hw") + x7h + x10h
    vp = (f'<div id="{P("vp")}" style="position:absolute;left:0;top:{VT}px;width:{W}px;height:{VH}px;overflow:hidden;border-top:4px solid rgba(255,255,255,.15);border-bottom:4px solid rgba(255,255,255,.15)">'
          f'<div id="{P("cam")}" style="position:absolute;inset:0;transform-origin:50% 60%">'
          + sky0 + sky1 + stand + crowd + pylons + pitch + x0 + x1 + x2 + x3 + goal + refl + heroes + x8 + x9 + x11
          + f'</div><div id="{P("wipe")}" style="position:absolute;left:-260px;top:0;width:200px;height:{VH}px;background:linear-gradient(90deg,rgba(255,255,255,0),rgba(255,255,255,.35),rgba(255,255,255,0))"></div>'
          f'<div id="{P("tag")}" style="position:absolute;left:24px;top:22px;padding:4px 18px;border-radius:12px;background:rgba(0,0,0,.6);font:900 34px Montserrat;color:#fff;opacity:0"><span id="{P("tg0")}">BEFORE</span></div>'
          f'<div id="{P("tag2")}" style="position:absolute;left:24px;top:22px;padding:4px 18px;border-radius:12px;background:{GOLD};font:900 34px Montserrat;color:#1a1208;opacity:0">AFTER</div></div>')
    cta = (f'<div id="{P("cta")}" style="position:absolute;left:0;right:0;top:250px;text-align:center;font:900 66px Montserrat;line-height:1.15;color:#fff;text-shadow:0 6px 24px rgba(0,0,0,.7)">'
           f'{b.get("title", "12 STEPS TO A<br><span style=color:" + GOLD + ">REAL</span> FOOTBALL GAME")}</div>')
    # ---------- motion
    d = cx.dur
    js = (f'tl.fromTo("#{P("cam")}", {{scale: 1}}, {{scale: 1.08, duration: {d:.2f}, ease: "none"}}, 0);'
          f'tl.fromTo("#{P("kl")}", {{rotation: -38, transformOrigin: "50% 0%"}}, {{rotation: 0, transformOrigin: "50% 0%", duration: .35, ease: "power2.out", yoyo: true, repeat: {int(d / .35)}}}, 0);'
          f'tl.fromTo("#{P("klr")}", {{rotation: -38, transformOrigin: "50% 0%"}}, {{rotation: 0, transformOrigin: "50% 0%", duration: .35, ease: "power2.out", yoyo: true, repeat: {int(d / .35)}}}, 0);'
          f'tl.fromTo(["#{P("ball")}", "#{P("trail")}"], {{y: 0}}, {{y: -230, duration: .35, ease: "power2.out", yoyo: true, repeat: {int(d / .35)}}}, 0);'
          f'tl.fromTo("#{P("ball")}", {{rotation: 0}}, {{rotation: {int(d / .7) * 360}, duration: {d:.2f}, ease: "none"}}, 0);'
          f'tl.fromTo("#{P("bs")}", {{scale: 1, opacity: .9}}, {{scale: .5, opacity: .3, duration: .35, ease: "power2.out", yoyo: true, repeat: {int(d / .35)}}}, 0);'
          f'tl.fromTo("#{P("h")}", {{y: 0, rotation: -2}}, {{y: -6, rotation: 2, duration: .35, ease: "sine.inOut", yoyo: true, repeat: {int(d / .35)}}}, 0);'
          f'tl.fromTo("#{P("vl")}", {{opacity: 1}}, {{opacity: .75, duration: .23, yoyo: true, repeat: {int(d / .23)}, ease: "sine.inOut"}}, 0);')
    js += "".join(f'tl.fromTo("#{P(f"r{k}")}", {{y: 0}}, {{y: {VH + 120}, duration: {_rnd(k + 9, .45, .75):.2f}, ease: "none", repeat: {int(d / .45) + 2}}}, {_rnd(k + 1, 0, .6):.2f});' for k in range(55))
    ids = [["x0", "x0b"], ["x1"], ["x2"], ["x3", "x3b"], ["x4"], ["x5"], ["x6"], ["x7"], ["x8"], ["x9"], ["x10"], ["x11"]]
    cues, times = [(0.0, "whoosh")], []
    for i, (name, w) in enumerate(steps):
        t = T(cx, {"w": w}, "w", 1.5 + i * 1.6) if not isinstance(w, (int, float)) else w
        times.append(t)
        sel = ", ".join(f'"#{P(x)}"' for x in ids[i])
        js += (f'tl.set("#{P(f"li{i}")}", {{opacity: 0}}, 0);'
               f'tl.fromTo("#{P(f"li{i}")}", {{opacity: 0, x: -40, scale: 1.25, color: "{GOLD}"}}, {{opacity: 1, x: 0, scale: 1, duration: .3, ease: "back.out(2)"}}, {t:.2f});'
               f'tl.to("#{P(f"li{i}")}", {{color: "#ffffff", duration: .3}}, {t + 1.2:.2f});'
               f'tl.fromTo([{sel}], {{opacity: 0}}, {{opacity: 1, duration: .45, ease: "power2.out", immediateRender: false}}, {t:.2f});'
               f'tl.fromTo("#{P("wipe")}", {{x: 0}}, {{x: 1400, duration: .4, ease: "power2.inOut", immediateRender: false}}, {t:.2f});')
        cues.append((t, "whoosh" if i % 2 == 0 else "pop"))
    js += f'tl.set("#{P("vp")}", {{filter: "contrast(1.12) saturate(1.25)"}}, {times[-1]:.2f});'
    tc = T(cx, b, "w_cta", d - 1.6)
    allsel = ", ".join(f'"#{P(x)}"' for g in ids for x in g)
    tb = max(times[-1] + .6, tc - .9)
    js += (f'tl.set([{allsel}], {{opacity: 0}}, {tb:.2f});tl.set("#{P("vp")}", {{filter: "none"}}, {tb:.2f});tl.set("#{P("tag")}", {{opacity: 1}}, {tb:.2f});'
           f'tl.set([{allsel}], {{opacity: 1}}, {tb + .7:.2f});tl.set("#{P("vp")}", {{filter: "contrast(1.12) saturate(1.25)"}}, {tb + .7:.2f});'
           f'tl.set("#{P("tag")}", {{opacity: 0}}, {tb + .7:.2f});tl.set("#{P("tag2")}", {{opacity: 1}}, {tb + .7:.2f});'
           f'tl.fromTo("#{P("cta")}", {{opacity: 0, scale: 1.3}}, {{opacity: 1, scale: 1, duration: .3, ease: "back.out(2)"}}, 0);'
           f'tl.to("#{P("cta")}", {{opacity: 0, y: -30, duration: .25}}, {times[0] - .25:.2f});'
           + shake(cx, tb + .72, 10))
    cues += [(tb, "thud"), (tb + .7, "boom")]
    bg = f'<div style="position:absolute;inset:0;background:linear-gradient(180deg,#0a0f22,#05070f)"></div>'
    return _scene2(cx, b, P, bg, defs + lst + vp + cta, js, cues)


for _n in [n for n in list(globals()) if n.startswith("art_v_")]:
    globals()[_n] = _kit_wrap(globals()[_n])
