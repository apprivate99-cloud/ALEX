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
    conf = "".join(f'<div id="{P(f"c{k}")}" style="position:absolute;left:{(k * 83) % 1040}px;top:{520 + (k * 37) % 90}px;width:16px;height:26px;border-radius:3px;'
                   f'background:{["#1f4fbf", GOLD, "#fff", "#e8343a"][k % 4]}"></div>' for k in range(26))
    fans = "".join(fan(P, x, 1000, .55, arms_up=True, sid=f"f{i}") for i, x in enumerate((40, 820)))
    js = (f'tl.set("#{P("cup")}", {{opacity: 0}}, 0);'
          f'tl.fromTo("#{P("cup")}", {{opacity: 0, y: 200, scale: .6}}, {{opacity: 1, y: 0, scale: 1, duration: .5, ease: "back.out(1.8)"}}, {tt:.2f});'
          + "".join(f'tl.set("#{P(f"c{k}")}", {{opacity: 0}}, 0);tl.fromTo("#{P(f"c{k}")}", {{opacity: 1, y: 0, rotation: 0}}, {{opacity: 1, y: {500 + (k * 53) % 300}, rotation: {(k * 97) % 720 - 360}, '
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


def art_pc_missed(cx, b, P):
    """Frame-0 hook: 'ONE £50 BET' chip, a red MISSED OUT ON box and a cashed-out slip under it, all on screen at once."""
    chip = (f'<div style="position:absolute;left:0;right:0;top:330px;text-align:center;font:900 56px Montserrat;color:#fff;text-transform:uppercase;'
            f'text-shadow:0 6px 24px rgba(0,0,0,.75);white-space:nowrap">{b["hook"]}</div>')
    box = (f'<div id="{P("ms")}" style="position:absolute;left:0;right:0;top:460px;text-align:center">'
           f'<div style="display:inline-block;padding:14px 34px;border-radius:22px;background:#e8343a;box-shadow:0 20px 60px rgba(0,0,0,.6)">'
           f'<div style="font:900 38px Montserrat;letter-spacing:.1em;color:#fff">MISSED OUT ON</div>'
           f'<div style="font:900 120px Montserrat;letter-spacing:.01em;color:#fff;white-space:nowrap">{b["missed"]}</div></div></div>')
    s = slip(P, "sl", 240, 800, 600, b["rows"], b.get("ret_label", "HE TOOK"), b["took"], tag="CASHED OUT")
    js = (f'tl.fromTo("#{P("ms")}", {{scale: 1.3}}, {{scale: 1, duration: .3, ease: "back.out(2)"}}, 0.05);' + shake(cx, .1, 16))
    html, sjs, cues = _scene2(cx, b, P, world(P, "night", stadium=True, pitch=False), s + box, js, [(0.0, "boom"), (0.08, "stamp")])
    return html + chip, sjs, cues


def art_pc_table(cx, b, P):
    """Static table 1..20 with our row highlighted, the relegation line, and a gap chip. b: pos, gap_label, w_gap."""
    pos = b.get("pos", 14)
    tg = T(cx, b, "w_gap", .6)
    top, rh = 520, 38
    rows = []
    for k in range(20):
        p = k + 1
        rows.append(f'<div style="position:absolute;left:300px;top:{top + k * rh}px;width:480px;height:{rh - 6}px;border-radius:8px;'
                    f'background:{"rgba(232,52,58,.30)" if p >= 18 else "rgba(255,255,255,.08)"};'
                    f'font:800 24px Montserrat;color:rgba(255,255,255,.6);line-height:{rh - 6}px;padding-left:16px;box-sizing:border-box">{p}</div>')
    me = (f'<div id="{P("me")}" style="position:absolute;left:280px;top:{top + (pos - 1) * rh - 8}px;width:520px;height:{rh + 10}px;border-radius:12px;'
          f'background:{BLUE};border:3px solid #fff;display:flex;align-items:center;justify-content:space-between;padding:0 20px;box-sizing:border-box;'
          f'font:900 28px Montserrat;color:#fff;white-space:nowrap"><span>{pos}</span><span>{b.get("name", "LEICESTER")}</span></div>')
    line_y = top + 17 * rh - 4
    line = (f'<div style="position:absolute;left:280px;top:{line_y}px;width:520px;height:6px;background:#e8343a"></div>'
            f'<div style="position:absolute;left:810px;top:{line_y - 20}px;font:900 26px Montserrat;color:#ff6b6f;white-space:nowrap">DROP</div>')
    gap = (f'<div id="{P("gap")}" style="position:absolute;left:70px;top:{top + (pos - 1) * rh + 60}px;padding:10px 18px;border-radius:14px;background:#e8343a;'
           f'font:900 40px Montserrat;color:#fff;white-space:nowrap">{b["gap_label"]}</div>')
    js = (f'tl.set("#{P("gap")}", {{opacity: 0}}, 0);tl.fromTo("#{P("gap")}", {{opacity: 0, scale: .5}}, {{opacity: 1, scale: 1, duration: .3, ease: "back.out(2.5)"}}, {tg:.2f});'
          f'tl.fromTo("#{P("me")}", {{scale: 1.08}}, {{scale: 1, duration: .3}}, .05);' + shake(cx, tg + .05, 8))
    return _scene2(cx, b, P, world(P, "night", stadium=True, pitch=False), "".join(rows) + line + me + gap, js, [(tg, "thud")])


def art_pc_manager(cx, b, P):
    """A manager in a suit next to a scoreboard of his last result; SACKED stamp lands on w_sack."""
    ts = T(cx, b, "w_sack", cx.dur * .5)
    mgr = person(P, 120, 760, .85, shirt="#1d2333", suit="#1d2333", hair="#c9c9c9", sid="mgr")
    (ht, hs), (at, as_) = b["score"]
    board = (f'<div style="position:absolute;left:470px;top:700px;width:540px;border-radius:22px;background:#0b0d12;border:6px solid #2a2f3d;box-shadow:0 20px 60px rgba(0,0,0,.6);overflow:hidden">'
             f'<div style="padding:12px 0;text-align:center;background:#1c2233;font:800 28px Montserrat;letter-spacing:.12em;color:rgba(255,255,255,.75)">{b.get("board_title", "FULL TIME")}</div>'
             + "".join(f'<div style="display:flex;justify-content:space-between;padding:18px 26px;font:900 44px Montserrat;color:#fff;white-space:nowrap;'
                       f'border-top:2px solid #1c2233"><span>{t}</span><span style="color:{GOLD}">{sc}</span></div>' for t, sc in ((ht, hs), (at, as_)))
             + f'<div style="padding:10px 0 16px;text-align:center;font:700 26px Montserrat;color:rgba(255,255,255,.6)">{b.get("board_sub", "")}</div></div>')
    stamp = (f'<div id="{P("st")}" style="position:absolute;left:470px;width:540px;top:1110px;text-align:center"><span style="display:inline-block;padding:4px 26px;'
             f'border:8px solid #e8343a;border-radius:14px;font:900 70px Montserrat;color:#e8343a;background:rgba(255,255,255,.95);transform:rotate(-5deg)">SACKED</span></div>')
    js = (f'tl.set("#{P("st")}", {{opacity: 0}}, 0);tl.fromTo("#{P("st")}", {{opacity: 0, scale: 2}}, {{opacity: 1, scale: 1, duration: .25, ease: "back.out(2)"}}, {ts:.2f});'
          + shake(cx, ts + .1, 12))
    return _scene2(cx, b, P, world(P, "night", stadium=True, pitch=True), mgr + board + stamp, js, [(ts, "stamp")])


def art_pc_odds(cx, b, P):
    """Odds comparison rows; each pops on its word. b: rows=[(label, odds, word, colour)]."""
    out, js, cues = [], [], []
    for k, (lab, odds, w, col) in enumerate(b["rows"]):
        t = T(cx, {"w": w}, "w", .3 + k * .5)
        rid = P(f"o{k}")
        out.append(f'<div id="{rid}" style="position:absolute;left:90px;right:90px;top:{560 + k * 150}px;height:122px;border-radius:22px;background:{col};'
                   f'display:flex;align-items:center;justify-content:space-between;padding:0 34px;box-sizing:border-box;box-shadow:0 14px 40px rgba(0,0,0,.45);white-space:nowrap">'
                   f'<span style="font:900 42px Montserrat;color:#fff">{lab}</span><span style="font:900 50px Montserrat;color:#fff">{odds}</span></div>')
        js.append(f'tl.set("#{rid}", {{opacity: 0}}, 0);tl.fromTo("#{rid}", {{opacity: 0, x: -120}}, {{opacity: 1, x: 0, duration: .3, ease: "back.out(1.6)"}}, {t:.2f});')
        cues.append((t, "pop"))
    if b.get("total"):
        tt = T(cx, b, "w_total", 2.0)
        n = len(b["rows"])
        out.append(f'<div id="{P("tot")}" style="position:absolute;left:90px;right:90px;top:{560 + n * 150 + 20}px;height:130px;border-radius:22px;background:#e8b25a;'
                   f'display:flex;align-items:center;justify-content:space-between;padding:0 34px;box-sizing:border-box;box-shadow:0 0 50px rgba(232,178,90,.5);white-space:nowrap">'
                   f'<span style="font:900 42px Montserrat;color:#1a1208">{b["total"][0]}</span><span style="font:900 58px Montserrat;color:#1a1208">{b["total"][1]}</span></div>')
        js.append(f'tl.set("#{P("tot")}", {{opacity: 0}}, 0);tl.fromTo("#{P("tot")}", {{opacity: 0, scale: 1.15}}, {{opacity: 1, scale: 1, duration: .3, ease: "back.out(2)"}}, {tt:.2f});')
        cues.append((tt, "coin"))
    return _scene2(cx, b, P, world(P, "night", stadium=True, pitch=False), "".join(out), "".join(js), cues)


def art_pc_number(cx, b, P):
    """Just the number: a giant red figure with a small label, slammed on frame 0 (or on w_num)."""
    tn = T(cx, b, "w_num", 0.0)
    num = (f'<div id="{P("n")}" style="position:absolute;left:0;right:0;top:{b.get("y", 620)}px;text-align:center">'
           f'<div style="font:900 40px Montserrat;letter-spacing:.2em;color:rgba(255,255,255,.85)">{b.get("top", "MISSED OUT ON")}</div>'
           f'<div style="font:900 {b.get("size", 200)}px Montserrat;letter-spacing:.01em;line-height:1.05;color:#fff;white-space:nowrap;'
           f'text-shadow:0 0 50px rgba(255,40,40,.9),0 10px 40px rgba(0,0,0,.7)">{b["value"]}</div>'
           + '</div>')
    if b.get("sub"):  # centred in the dark band (y 880-1215)
        num += (f'<div style="position:absolute;left:0;right:0;top:880px;height:335px;display:flex;align-items:center;justify-content:center">'
                f'<div id="{P("sub")}" style="padding:14px 40px;border-radius:20px;background:#fff;box-shadow:0 14px 40px rgba(0,0,0,.55);'
                f'font:900 {b.get("sub_size", 76)}px Montserrat;color:#c8102e;white-space:nowrap">{b["sub"]}</div></div>')
    js = (f'tl.fromTo("#{P("n")}", {{scale: 1.12}}, {{scale: 1, duration: .3, ease: "back.out(2)"}}, {tn:.2f});'
          + (f'tl.set("#{P("sub")}", {{opacity: 0}}, 0);tl.fromTo("#{P("sub")}", {{opacity: 0, scale: 1.3}}, {{opacity: 1, scale: 1, duration: .25, ease: "back.out(2)"}}, {T(cx, b, "w_sub", tn + .8):.2f});' if b.get("sub") else "")
          + shake(cx, tn + .08, 18))
    return _scene2(cx, b, P, world(P, "red" if b.get("red") else "night", stadium=True, pitch=False), num, js, [(tn, "boom")])
