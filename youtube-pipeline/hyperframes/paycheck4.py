"""Paycheck kit, part 4: bets and odds. Bet slips, a league-table climb, a trophy lift and a cash-out decision."""
from scenes import shake
from paycheck import GOLD, world, crowd, crowd_js
from paycheck2 import T, _scene2, person

BLUE = "#1f4fbf"


def fan(P, x, y, scale=1.0, arms_up=False, sid="fan"):
    return person(P, x, y, scale, shirt=BLUE, shorts="#1b2340", socks=BLUE, num="", arms_up=arms_up, sid=sid)


def slip(P, sid, x, y, w, rows, ret_label="POTENTIAL RETURNS", ret="£5,001", tag="BET SLIP"):
    """A betting slip card. rows=[(label, value)]. The returns value has id sid+'r'."""
    rh = "".join(f'<div style="display:flex;justify-content:space-between;align-items:baseline;padding:{w * .022:.0f}px 0;border-bottom:2px solid #e6e8ee;'
                 f'white-space:nowrap"><span style="font:700 {w * .045:.0f}px Montserrat;color:#56607a">{l}</span>'
                 f'<span style="font:900 {w * .055:.0f}px Montserrat;color:#0b0d12">{v}</span></div>' for l, v in rows)
    return (f'<div id="{P(sid)}" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;border-radius:{w * .05:.0f}px;background:#fff;'
            f'box-shadow:0 30px 80px rgba(0,0,0,.55);overflow:hidden">'
            f'<div style="padding:{w * .035:.0f}px {w * .05:.0f}px;background:#18a058;font:900 {w * .05:.0f}px Montserrat;letter-spacing:.12em;color:#fff">{tag}</div>'
            f'<div style="padding:{w * .02:.0f}px {w * .05:.0f}px {w * .04:.0f}px">{rh}'
            f'<div style="margin-top:{w * .03:.0f}px;font:800 {w * .04:.0f}px Montserrat;letter-spacing:.08em;color:#56607a">{ret_label}</div>'
            f'<div id="{P(sid + "r")}" style="font:900 {w * .12:.0f}px Montserrat;letter-spacing:.01em;color:#18a058;white-space:nowrap">{ret}</div></div></div>')


def art_pc_slip(cx, b, P):
    """Frame-0 hook: the slip is already on screen with the date stamp; odds punch in."""
    to = T(cx, b, "w_odds", .1)
    s = slip(P, "sl", 170, 520, 740, b["rows"], b.get("ret_label", "POTENTIAL RETURNS"), b["ret"])
    hook = (f'<div style="position:absolute;left:30px;right:30px;top:330px;text-align:center;font:900 54px Montserrat;line-height:1.12;color:#fff;'
            f'text-transform:uppercase;text-shadow:0 6px 24px rgba(0,0,0,.75)">{b["hook"]}</div>') if b.get("hook") else ""
    date = (f'<div id="{P("dt")}" style="position:absolute;left:0;right:0;top:440px;text-align:center"><span style="padding:8px 20px;border-radius:12px;background:#e8343a;'
            f'font:900 40px Montserrat;color:#fff;white-space:nowrap">{b["date"]}</span></div>') if b.get("date") else ""
    js = (f'tl.fromTo("#{P("sl")}", {{rotation: -2, scale: 1.04}}, {{rotation: -2, scale: 1, duration: .3, ease: "back.out(2)"}}, {to:.2f});'
          + shake(cx, to + .05, 10))
    html, sjs, cues = _scene2(cx, b, P, world(P, b.get("mood", "night")), crowd(P, 1290, raised=(2, 6, 9)) + s + date, js + crowd_js(P, dur=cx.dur),
                              [(0.0, "boom"), (to, "stamp")])
    return html + hook, sjs, cues


def art_pc_climb(cx, b, P):
    """League table column 20..1; a blue marker climbs from `start` to 1st. b: name, start, w_go, run."""
    start = b.get("start", 14)
    end = b.get("end", 1)
    tg = T(cx, b, "w_go", .4)
    run = b.get("run", 2.2)
    rows = []
    top, rh = 520, 38
    for k in range(20):
        pos = k + 1
        rows.append(f'<div style="position:absolute;left:300px;top:{top + k * rh}px;width:480px;height:{rh - 6}px;border-radius:8px;'
                    f'background:{"rgba(232,178,90,.25)" if pos == 1 else ("rgba(232,52,58,.22)" if pos >= 18 else "rgba(255,255,255,.08)")};'
                    f'font:800 24px Montserrat;color:rgba(255,255,255,.6);line-height:{rh - 6}px;padding-left:16px;box-sizing:border-box">{pos}</div>')
    mk = (f'<div id="{P("mk")}" style="position:absolute;left:280px;top:{top + (start - 1) * rh - 8}px;width:520px;height:{rh + 10}px;border-radius:12px;'
          f'background:{BLUE};border:3px solid #fff;box-shadow:0 10px 30px rgba(0,0,0,.5);display:flex;align-items:center;justify-content:space-between;padding:0 20px;box-sizing:border-box;'
          f'font:900 28px Montserrat;color:#fff;white-space:nowrap"><span id="{P("pos")}">{start}</span><span>{b.get("name", "LEICESTER")}</span></div>')
    js = (f'tl.to("#{P("mk")}", {{y: {-(start - end) * rh}, duration: {run}, ease: "power2.inOut"}}, {tg:.2f});'
          f'(function(){{ const o = {{v: {start}}}, el = document.querySelector("#{P("pos")}"); '
          f'tl.fromTo(o, {{v: {start}}}, {{v: {end}, duration: {run}, ease: "power2.inOut", onUpdate: () => {{ el.textContent = Math.round(o.v); }} }}, {tg:.2f}); }})();'
          + shake(cx, tg + run, 12))
    return _scene2(cx, b, P, world(P, "night", stadium=True, pitch=False), "".join(rows) + mk, js, [(tg, "riser"), (tg + run, "boom")])


def art_pc_trophy(cx, b, P):
    """Trophy lift: gold cup, confetti, fans with arms up."""
    tt = T(cx, b, "w_cup", .2)
    cup = (f'<svg id="{P("cup")}" width="360" height="440" viewBox="0 0 180 220" style="position:absolute;left:360px;top:560px;overflow:visible">'
           f'<path d="M40 20 H140 V70 Q140 120 90 130 Q40 120 40 70 Z" fill="{GOLD}"/>'
           f'<path d="M40 34 Q10 34 12 62 Q16 92 46 96" fill="none" stroke="{GOLD}" stroke-width="10"/>'
           f'<path d="M140 34 Q170 34 168 62 Q164 92 134 96" fill="none" stroke="{GOLD}" stroke-width="10"/>'
           f'<rect x="80" y="128" width="20" height="36" fill="#c9922f"/><rect x="52" y="162" width="76" height="18" rx="4" fill="{GOLD}"/>'
           f'<rect x="40" y="180" width="100" height="30" rx="6" fill="#3a2a10"/><path d="M58 30 Q60 90 84 116" fill="none" stroke="rgba(255,255,255,.45)" stroke-width="8"/></svg>')
    conf = "".join(f'<div id="{P(f"c{k}")}" style="position:absolute;left:{(k * 83) % 1040}px;top:{-80 - (k * 37) % 120}px;width:16px;height:26px;border-radius:3px;'
                   f'background:{["#1f4fbf", GOLD, "#fff", "#e8343a"][k % 4]}"></div>' for k in range(26))
    fans = "".join(fan(P, x, 1000, .55, arms_up=True, sid=f"f{i}") for i, x in enumerate((40, 820)))
    js = (f'tl.set("#{P("cup")}", {{opacity: 0}}, 0);'
          f'tl.fromTo("#{P("cup")}", {{opacity: 0, y: 200, scale: .6}}, {{opacity: 1, y: 0, scale: 1, duration: .5, ease: "back.out(1.8)"}}, {tt:.2f});'
          + "".join(f'tl.set("#{P(f"c{k}")}", {{opacity: 0}}, 0);tl.fromTo("#{P(f"c{k}")}", {{opacity: 1, y: 0, rotation: 0}}, {{opacity: 1, y: {700 + (k * 53) % 400}, rotation: {(k * 97) % 720 - 360}, '
                    f'duration: {2.2 + (k % 5) * .3:.1f}, ease: "none"}}, {tt + .2 + (k % 6) * .08:.2f});' for k in range(26))
          + shake(cx, tt + .3, 12))
    return _scene2(cx, b, P, world(P, "dusk"), crowd(P, 1290, raised=tuple(range(13))) + fans + cup + conf, js + crowd_js(P, dur=cx.dur, amp=16),
                   [(tt, "boom"), (tt + .1, "riser")])


def art_pc_payout(cx, b, P):
    """Slip settles: returns count up to the payout, WINNER stamp."""
    tw = T(cx, b, "w_win", .4)
    s = slip(P, "sl", 170, 620, 740, b["rows"], "RETURNS", b.get("from", "£0"), tag="SETTLED")
    stamp = (f'<div id="{P("st")}" style="position:absolute;left:0;right:0;top:484px;text-align:center"><span style="display:inline-block;padding:4px 28px;border:8px solid #18a058;'
             f'border-radius:16px;font:900 72px Montserrat;color:#18a058;background:rgba(255,255,255,.92);transform:rotate(-6deg)">WINNER</span></div>')
    js = (f'(function(){{ const o = {{v: 0}}, el = document.querySelector("#{P("slr")}"); '
          f'tl.fromTo(o, {{v: 0}}, {{v: {b["value"]}, duration: 1.1, ease: "power3.out", onUpdate: () => {{ el.textContent = "£" + Math.round(o.v).toLocaleString("en-GB"); }} }}, {tw:.2f}); }})();'
          f'tl.set("#{P("st")}", {{opacity: 0}}, 0);tl.fromTo("#{P("st")}", {{opacity: 0, scale: 2}}, {{opacity: 1, scale: 1, duration: .25, ease: "back.out(2)"}}, {tw + 1.1:.2f});'
          + shake(cx, tw + 1.2, 12))
    return _scene2(cx, b, P, world(P, "night", stadium=True, pitch=False), s + stamp, js, [(tw, "coin"), (tw + 1.15, "stamp")])


def art_pc_cashout(cx, b, P):
    """The £50 slip: potential £250,000; CASH OUT button pressed (£72,335); then a red MISSED figure."""
    tc = T(cx, b, "w_cash", .8)
    tm = T(cx, b, "w_miss", cx.dur * .7)
    s = slip(P, "sl", 170, 520, 740, b["rows"], "POTENTIAL RETURNS", b["potential"])
    btn = (f'<div id="{P("btn")}" style="position:absolute;left:170px;top:1110px;width:740px;padding:20px 0;border-radius:24px;background:#f2b705;text-align:center;'
           f'font:900 52px Montserrat;color:#1a1208;white-space:nowrap;box-shadow:0 10px 0 #a77d00">CASH OUT {b["cash"]}</div>')
    miss = (f'<div id="{P("ms")}" style="position:absolute;left:0;right:0;top:640px;text-align:center">'
            f'<div style="display:inline-block;padding:16px 34px;border-radius:22px;background:#e8343a;box-shadow:0 20px 60px rgba(0,0,0,.6)">'
            f'<div style="font:900 40px Montserrat;letter-spacing:.1em;color:#fff">MISSED OUT ON</div>'
            f'<div style="font:900 120px Montserrat;letter-spacing:.01em;color:#fff;white-space:nowrap">{b["missed"]}</div></div></div>')
    show_btn, show_miss = b.get("show_btn", True), b.get("show_miss", True)
    if not b.get("show_slip", True): s = fan(P, 435, 960, .65)
    if not show_btn: btn = ""
    if not show_miss: miss = ""
    js = ""
    if show_btn:
        js += (f'tl.set("#{P("btn")}", {{opacity: 0}}, 0);tl.fromTo("#{P("btn")}", {{opacity: 0, y: 40}}, {{opacity: 1, y: 0, duration: .3, ease: "back.out(2)"}}, {tc - .5:.2f});'
          f'tl.to("#{P("btn")}", {{y: 10, boxShadow: "0 0 0 #a77d00", duration: .08}}, {tc:.2f});'
          f'tl.to("#{P("btn")}", {{y: 0, duration: .12}}, {tc + .1:.2f});')
    if show_miss:
        js += (f'tl.set("#{P("ms")}", {{opacity: 0}}, 0);tl.fromTo("#{P("ms")}", {{opacity: 0, scale: 1.8}}, {{opacity: 1, scale: 1, duration: .3, ease: "back.out(2)"}}, {tm:.2f});'
          + shake(cx, tm + .1, 16))
    cues = ([(tc, "pop"), (tc + .05, "coin")] if show_btn else []) + ([(tm, "boom")] if show_miss else [])
    return _scene2(cx, b, P, world(P, "night", stadium=True, pitch=False), s + btn + miss, js, cues)
