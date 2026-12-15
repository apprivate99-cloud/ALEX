"""Paycheck kit, part 5: 'how long would YOU need to work' scenes.

A years-vs-week hook, an office worker with the average salary, a working-life bar (age 18 -> 65) and a catch-up year counter.
"""
from scenes import shake
from paycheck import GOLD, world, MOODS
from paycheck2 import T, _scene2, person

SKY = "#6cabdd"
MOODS.setdefault("sky", ("#06101f", "#163a63", "#3f7fb8"))


def star(P, x, y, scale=1.0, arms_up=False, sid="st"):
    """Sky-blue kit, number 9 (no club badge)."""
    return person(P, x, y, scale, shirt=SKY, shorts="#f4f4f4", socks=SKY, num="9", num_col="#0b1a33", arms_up=arms_up, sid=sid)


def worker(P, x, y, scale=1.0, sid="wk"):
    return person(P, x, y, scale, shirt="#3a4a63", suit="#3a4a63", sid=sid)


def _row(P, rid, big, col, tag, tag_bg, tag_col, top):
    return (f'<div id="{P(rid)}" style="position:absolute;left:0;right:0;top:{top}px;text-align:center">'
            f'<div style="display:inline-block;padding:6px 22px;border-radius:12px;background:{tag_bg};font:900 38px Montserrat;letter-spacing:.08em;color:{tag_col}">{tag}</div>'
            f'<div style="font:900 170px Montserrat;line-height:1.02;letter-spacing:.01em;color:{col};white-space:nowrap;'
            f'text-shadow:0 10px 40px rgba(0,0,0,.7)">{big}</div></div>')


def art_pc_years(cx, b, P):
    """Frame-0 hook / loop ending: 'YOU 13 YEARS' over 'HAALAND 1 WEEK'. Both visible on frame 0 (clean thumbnail)."""
    t0 = T(cx, b, "w_go", 0.0)
    a = _row(P, "a", b.get("a", "13 YEARS"), "#fff", b.get("a_tag", "YOU"), "#e8343a", "#fff", 560)
    eq = (f'<div id="{P("eq")}" style="position:absolute;left:0;right:0;top:812px;text-align:center;font:900 64px Montserrat;color:rgba(255,255,255,.8)">=</div>')
    c = _row(P, "c", b.get("c", "1 WEEK"), SKY, b.get("c_tag", "HAALAND"), SKY, "#0b1a33", 900)
    js = (f'tl.fromTo("#{P("a")}", {{scale: 1.12}}, {{scale: 1, duration: .3, ease: "back.out(2)"}}, {t0:.2f});'
          f'tl.fromTo("#{P("c")}", {{scale: 1.12}}, {{scale: 1, duration: .3, ease: "back.out(2)"}}, {t0 + .15:.2f});'
          + shake(cx, t0 + .08, 16))
    return _scene2(cx, b, P, world(P, "sky", stadium=True, pitch=False), a + eq + c, js, [(t0, "boom")])


def art_pc_star(cx, b, P):
    """The star in the stadium; weekly figure slams in on w_num."""
    tn = T(cx, b, "w_num", .5)
    num = (f'<div id="{P("n")}" style="position:absolute;left:0;right:0;top:560px;text-align:center;font:900 160px Montserrat;letter-spacing:.01em;color:{GOLD};'
           f'text-shadow:0 8px 30px rgba(0,0,0,.6)">{b["amount"]}</div>'
           f'<div id="{P("sub")}" style="position:absolute;left:0;right:0;top:740px;text-align:center;font:900 56px Montserrat;color:#fff">{b.get("sub", "A WEEK")}</div>')
    js = (f'tl.set("#{P("n")}", {{opacity: 0}}, 0);tl.set("#{P("sub")}", {{opacity: 0}}, 0);'
          f'tl.fromTo("#{P("n")}", {{opacity: 0, scale: 2.2}}, {{opacity: 1, scale: 1, duration: .35, ease: "back.out(2)"}}, {tn:.2f});'
          f'tl.to("#{P("sub")}", {{opacity: 1, duration: .25}}, {tn + .4:.2f});' + shake(cx, tn + .1, 12))
    return _scene2(cx, b, P, world(P, "sky"), num + star(P, 412, 830, .85), js, [(tn, "boom"), (tn + .05, "coin")])


def office(P):
    win = ('<div style="position:absolute;left:600px;top:760px;width:380px;height:260px;border:14px solid #2a3142;border-radius:6px;overflow:hidden;'
           'background:linear-gradient(180deg,#9cc6ea,#d9e8f5)">'
           + "".join(f'<div style="position:absolute;left:{x}px;bottom:0;width:{w}px;height:{h}px;background:#6d7f99"></div>'
                     for x, w, h in ((0, 70, 160), (80, 60, 230), (150, 90, 130), (250, 55, 260), (315, 90, 180)))
           + '<div style="position:absolute;left:196px;top:0;width:14px;height:100%;background:#2a3142"></div></div>')
    return (f'<div style="position:absolute;inset:-60px;background:linear-gradient(180deg,#2c3346,#3b4359)"></div>' + win
            + '<div style="position:absolute;left:-60px;right:-60px;top:1180px;bottom:-60px;background:#4a4f5c"></div>'
            '<div style="position:absolute;left:520px;top:1040px;width:520px;height:34px;border-radius:6px;background:#8a6544"></div>'
            '<div style="position:absolute;left:560px;top:1074px;width:22px;height:140px;background:#6b4c31"></div>'
            '<div style="position:absolute;left:980px;top:1074px;width:22px;height:140px;background:#6b4c31"></div>'
            '<div style="position:absolute;left:640px;top:900px;width:260px;height:150px;border-radius:10px;background:#11151f;border:8px solid #2a3142"></div>'
            '<div style="position:absolute;left:752px;top:1040px;width:36px;height:12px;background:#2a3142"></div>'
            '<div style="position:absolute;left:-60px;right:-60px;top:1180px;bottom:-60px;background:linear-gradient(180deg,rgba(0,0,0,0),rgba(0,0,0,.5))"></div>')


def art_pc_office(cx, b, P):
    """Office worker at a desk with the average salary."""
    tn = T(cx, b, "w_num", .5)
    num = (f'<div id="{P("n")}" style="position:absolute;left:0;right:0;top:500px;text-align:center;font:900 150px Montserrat;letter-spacing:.01em;color:#fff;'
           f'text-shadow:0 8px 30px rgba(0,0,0,.6)">{b["amount"]}</div>'
           f'<div id="{P("chip")}" style="position:absolute;left:0;right:0;top:672px;text-align:center"><span style="padding:8px 24px;border-radius:14px;background:#2fae66;'
           f'font:900 44px Montserrat;color:#fff;white-space:nowrap">{b.get("sub", "A YEAR")}</span></div>')
    js = (f'tl.set("#{P("n")}", {{opacity: 0}}, 0);tl.set("#{P("chip")}", {{opacity: 0}}, 0);'
          f'tl.fromTo("#{P("n")}", {{opacity: 0, y: 30}}, {{opacity: 1, y: 0, duration: .35, ease: "expo.out"}}, {tn:.2f});'
          f'tl.to("#{P("chip")}", {{opacity: 1, duration: .25}}, {tn + .3:.2f});')
    return _scene2(cx, b, P, office(P), num + worker(P, 170, 790, .95), js, [(tn, "pop")])


def art_pc_life(cx, b, P):
    """Working-life bar fills 18 -> 65 (with the lifetime total), then the star's 'under a month' card slams in."""
    tf, te = T(cx, b, "w_fill", .3), T(cx, b, "w_end", 1.6)
    tc = T(cx, b, "w_card", cx.dur * .6)
    top = (f'<div style="position:absolute;left:0;right:0;top:560px;text-align:center;font:800 34px Montserrat;letter-spacing:.2em;color:rgba(255,255,255,.75)">YOUR WORKING LIFE</div>'
           f'<div id="{P("tot")}" style="position:absolute;left:0;right:0;top:610px;text-align:center;font:900 96px Montserrat;color:#fff;text-shadow:0 8px 30px rgba(0,0,0,.6)">{b.get("total", "47 YEARS · £1.9M")}</div>')
    bar = (f'<div style="position:absolute;left:110px;right:110px;top:770px;height:64px;border-radius:32px;background:rgba(255,255,255,.14);border:3px solid rgba(255,255,255,.3);overflow:hidden">'
           f'<div id="{P("fill")}" style="width:100%;height:100%;background:linear-gradient(90deg,#2fae66,#6ee7a0);transform-origin:0 50%"></div></div>'
           f'<div style="position:absolute;left:90px;top:850px;font:900 44px Montserrat;color:#fff">18</div>'
           f'<div style="position:absolute;right:90px;top:850px;font:900 44px Montserrat;color:#fff">65</div>')
    card = (f'<div id="{P("card")}" style="position:absolute;left:110px;right:110px;top:960px;padding:24px 0;border-radius:24px;background:{SKY};text-align:center;'
            f'box-shadow:0 20px 60px rgba(0,0,0,.55)"><div style="font:900 36px Montserrat;letter-spacing:.12em;color:#0b1a33">HAALAND EARNS IT IN</div>'
            f'<div style="font:900 72px Montserrat;color:#0b1a33;white-space:nowrap">{b.get("card", "UNDER A MONTH")}</div></div>')
    js = (f'tl.fromTo("#{P("fill")}", {{scaleX: 0}}, {{scaleX: 1, duration: {max(te - tf + .4, .6):.2f}, ease: "power1.inOut"}}, {tf:.2f});'
          f'tl.set("#{P("card")}", {{opacity: 0}}, 0);tl.fromTo("#{P("card")}", {{opacity: 0, scale: 1.4}}, {{opacity: 1, scale: 1, duration: .3, ease: "back.out(2)"}}, {tc:.2f});'
          + shake(cx, tc + .08, 14))
    return _scene2(cx, b, P, world(P, "night", stadium=True, pitch=False), top + bar + card, js, [(tf, "riser"), (tc, "stamp")])


def art_pc_year(cx, b, P):
    """A year counter rolls from y0 to y1 while a pay bar fills toward one week of the star; stamp at the end."""
    y0, y1 = b.get("y0", 2026), b.get("y1", 2039)
    tg, ts = T(cx, b, "w_go", .3), T(cx, b, "w_stamp", cx.dur * .75)
    run = max(ts - tg - .1, .8)
    yr = (f'<div style="position:absolute;left:0;right:0;top:540px;text-align:center;font:800 34px Montserrat;letter-spacing:.2em;color:rgba(255,255,255,.75)">{b.get("top", "START WORK TODAY")}</div>'
          f'<div id="{P("yr")}" style="position:absolute;left:0;right:0;top:590px;text-align:center;font:900 220px Montserrat;line-height:1;letter-spacing:.02em;color:#fff;'
          f'text-shadow:0 10px 40px rgba(0,0,0,.7)">{y0}</div>')
    bar = (f'<div style="position:absolute;left:110px;right:110px;top:860px;height:64px;border-radius:32px;background:rgba(255,255,255,.14);border:3px solid rgba(255,255,255,.3);overflow:hidden">'
           f'<div id="{P("fill")}" style="width:100%;height:100%;background:linear-gradient(90deg,#2fae66,#6ee7a0);transform-origin:0 50%"></div></div>'
           f'<div style="position:absolute;left:0;right:0;top:940px;text-align:center;font:800 32px Montserrat;letter-spacing:.1em;color:rgba(255,255,255,.8)">{b.get("bar_label", "YOUR PAY SO FAR")}</div>')
    stamp = (f'<div id="{P("st")}" style="position:absolute;left:0;right:0;top:1020px;text-align:center"><span style="display:inline-block;padding:10px 34px;border-radius:20px;'
             f'background:{SKY};font:900 64px Montserrat;color:#0b1a33;white-space:nowrap;box-shadow:0 14px 40px rgba(0,0,0,.55)">{b.get("stamp", "= 1 WEEK OF HAALAND")}</span></div>')
    js = (f'(function(){{ const o = {{v: {y0}}}, el = document.querySelector("#{P("yr")}"); '
          f'tl.fromTo(o, {{v: {y0}}}, {{v: {y1}, duration: {run:.2f}, ease: "power1.in", onUpdate: () => {{ el.textContent = Math.round(o.v); }} }}, {tg:.2f}); }})();'
          f'tl.fromTo("#{P("fill")}", {{scaleX: 0}}, {{scaleX: 1, duration: {run:.2f}, ease: "power1.in"}}, {tg:.2f});'
          f'tl.set("#{P("st")}", {{opacity: 0}}, 0);tl.fromTo("#{P("st")}", {{opacity: 0, scale: 1.5}}, {{opacity: 1, scale: 1, duration: .3, ease: "back.out(2)"}}, {ts:.2f});'
          + shake(cx, ts + .08, 14))
    return _scene2(cx, b, P, world(P, "sky", stadium=True, pitch=False), yr + bar + stamp, js, [(tg, "riser"), (ts, "boom")])
