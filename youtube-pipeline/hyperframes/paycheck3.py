"""Paycheck kit, part 3: second-person 'what if you woke up as ___' scenes.

Bedroom world, a phone with a bank notification, sleeping-earnings, a week calendar that fills, and a choose-one ending.
"""
from scenes import shake
from paycheck import GOLD, world, crowd, crowd_js, header
from paycheck2 import T, _scene2, player, person, SKIN, HAIR


def bedroom(P, night=False, win=(600, 560, 380, 420), short=False):
    bw = 420 if short else 760
    sky = ("#0b1230", "#1c2a5a") if night else ("#f3b27a", "#ffd9a8")
    wall = "#1f2440" if night else "#e9dccb"
    moon = ('<div style="position:absolute;left:50px;top:30px;width:60px;height:60px;border-radius:50%;background:#f4f1d8;box-shadow:0 0 40px rgba(244,241,216,.7)"></div>' if night
            else '<div style="position:absolute;left:120px;top:150px;width:110px;height:110px;border-radius:50%;background:#fff3c4;box-shadow:0 0 80px rgba(255,220,140,.9)"></div>')
    return (f'<div style="position:absolute;inset:-60px;background:{wall}"></div>'
            f'<div style="position:absolute;left:{win[0]}px;top:{win[1]}px;width:{win[2]}px;height:{win[3]}px;border-radius:14px;border:16px solid {"#151a30" if night else "#fbf6ef"};'
            f'overflow:hidden;background:linear-gradient(180deg,{sky[0]},{sky[1]})">{moon}'
            f'<div style="position:absolute;left:0;right:0;bottom:0;height:90px;background:{"#0a0f22" if night else "#8bb37a"}"></div></div>'
            f'<div style="position:absolute;left:-60px;right:-60px;top:1180px;bottom:-60px;background:{"#151a2e" if night else "#b98d63"}"></div>'
            f'<div style="position:absolute;left:-60px;right:-60px;top:1180px;bottom:-60px;background:linear-gradient(180deg,rgba(0,0,0,0),rgba(0,0,0,.5))"></div>'
            # bed: headboard, mattress, pillow, sleeper's head, duvet
            f'<div style="position:absolute;left:60px;top:900px;width:70px;height:360px;border-radius:20px 20px 0 0;background:{"#3a2a48" if night else "#6b4a6e"}"></div>'
            f'<div style="position:absolute;left:100px;top:1080px;width:{bw}px;height:110px;border-radius:18px;background:{"#cfd4e6" if night else "#fbfbfb"}"></div>'
            f'<div style="position:absolute;left:130px;top:1010px;width:220px;height:90px;border-radius:40px;background:{"#e3e6f2" if night else "#ffffff"};box-shadow:0 6px 0 rgba(0,0,0,.08)"></div>'
            f'<div style="position:absolute;left:200px;top:960px;width:110px;height:110px;border-radius:50%;background:{SKIN}"></div>'
            f'<div style="position:absolute;left:196px;top:950px;width:118px;height:60px;border-radius:60px 60px 10px 10px;background:{HAIR}"></div>'
            f'<div style="position:absolute;left:300px;top:1040px;width:{bw - 200}px;height:120px;border-radius:30px 18px 18px 18px;background:{"#3d5a99" if night else "#5b8bd9"}"></div>'
            f'<div style="position:absolute;left:{bw + 80}px;top:1150px;width:24px;height:110px;background:#4a3528"></div>'
            f'<div style="position:absolute;left:100px;top:1150px;width:24px;height:110px;background:#4a3528"></div>')


def phone(P, x, y, w, sid, title, body, amount, sub=""):
    h = int(w * 2.05)
    return (f'<div id="{P(sid)}" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;border-radius:{w * .14:.0f}px;background:#0b0d12;'
            f'border:{max(8, w // 30)}px solid #2a2f3d;box-shadow:0 30px 80px rgba(0,0,0,.55);overflow:hidden">'
            f'<div style="position:absolute;inset:0;background:linear-gradient(160deg,#1d2b55,#0b0f1e)"></div>'
            f'<div style="position:absolute;left:0;right:0;top:{h * .1:.0f}px;text-align:center;font:800 {w * .2:.0f}px Montserrat;color:#fff">7:00</div>'
            f'<div id="{P(sid + "n")}" style="position:absolute;left:{w * .05:.0f}px;right:{w * .05:.0f}px;top:{h * .36:.0f}px;padding:{w * .045:.0f}px {w * .05:.0f}px;'
            f'border-radius:{w * .06:.0f}px;background:rgba(255,255,255,.94)">'
            f'<div style="display:flex;align-items:center;gap:{w * .03:.0f}px;font:800 {w * .05:.0f}px Montserrat;color:#56607a;white-space:nowrap">'
            f'<span style="display:inline-block;width:{w * .075:.0f}px;height:{w * .075:.0f}px;border-radius:{w * .02:.0f}px;background:#2fae66"></span>{title}</div>'
            f'<div style="margin-top:{w * .02:.0f}px;font:900 {w * .098:.0f}px Montserrat;letter-spacing:.01em;color:#0b0d12;white-space:nowrap">{amount}</div>'
            f'<div style="font:700 {w * .05:.0f}px Montserrat;color:#56607a;white-space:nowrap">{body}</div></div>'
            f'<div style="position:absolute;left:0;right:0;bottom:{h * .06:.0f}px;text-align:center;font:700 {w * .045:.0f}px Montserrat;color:rgba(255,255,255,.6)">{sub}</div></div>')


def art_pc_wake(cx, b, P):
    """Frame-0 hook: morning bedroom, phone pops up buzzing with the wage notification."""
    tn = T(cx, b, "w_note", .2)
    ph = phone(P, 560, 560, 370, "ph", "BANK · NOW", b.get("note_body", "Weekly wages"), b["amount"])
    hook = (f'<div style="position:absolute;left:30px;right:30px;top:330px;text-align:center;font:900 54px Montserrat;white-space:nowrap;line-height:1.1;color:#fff;'
            f'text-transform:uppercase;text-shadow:0 6px 24px rgba(0,0,0,.75)">{b["hook"]}</div>')
    js = (f'tl.fromTo("#{P("ph")}", {{rotation: -4}}, {{rotation: -4, duration: .1}}, 0);'
          f'tl.fromTo("#{P("phn")}", {{scale: 1.12}}, {{scale: 1, duration: .3, ease: "back.out(2)"}}, {tn:.2f});'
          + "".join(f'tl.to("#{P("ph")}", {{x: {a}, duration: .04}}, {tn + .05 + k * .04:.2f});' for k, a in enumerate((12, -12, 10, -10, 6, -6, 0))))
    html, sjs, cues = _scene2(cx, b, P, bedroom(P, win=(150, 520, 300, 320), short=True), ph, js, [(0.0, "whoosh"), (tn, "coin"), (tn + .05, "thud")])
    return html + hook, sjs, cues


def art_pc_sleep(cx, b, P):
    """Night bedroom: you're asleep, a per-hour figure ticks up with Zzz."""
    tn = T(cx, b, "w_num", .3)
    num = (f'<div id="{P("n")}" style="position:absolute;left:0;right:0;top:560px;text-align:center;font:900 170px Montserrat;letter-spacing:.01em;color:{GOLD};'
           f'text-shadow:0 8px 30px rgba(0,0,0,.6)">{b["amount"]}</div>'
           f'<div id="{P("sub")}" style="position:absolute;left:0;right:0;top:760px;text-align:center"><span style="padding:8px 26px;border-radius:14px;background:#5b6bd9;'
           f'font:900 46px Montserrat;color:#fff">{b.get("sub", "EVERY HOUR")}</span></div>')
    zz = "".join(f'<div id="{P(f"z{k}")}" style="position:absolute;left:{250 + k * 50}px;top:{1010 - k * 50}px;font:900 {44 + k * 14}px Montserrat;color:#cfd8ff">Z</div>' for k in range(3))
    js = (f'tl.set("#{P("n")}", {{opacity: 0}}, 0);tl.set("#{P("sub")}", {{opacity: 0}}, 0);'
          f'tl.fromTo("#{P("n")}", {{opacity: 0, scale: 2, filter: "blur(16px)"}}, {{opacity: 1, scale: 1, filter: "blur(0px)", duration: .35, ease: "back.out(2)"}}, {tn:.2f});'
          f'tl.to("#{P("sub")}", {{opacity: 1, duration: .25}}, {tn + .35:.2f});'
          + "".join(f'tl.fromTo("#{P(f"z{k}")}", {{opacity: 0, y: 20}}, {{opacity: 1, y: -30, duration: .9, repeat: {int(cx.dur / 1.2)}, repeatDelay: .3, ease: "sine.out"}}, {k * .3:.2f});' for k in range(3))
          + shake(cx, tn + .1, 10))
    return _scene2(cx, b, P, bedroom(P, night=True, win=(840, 520, 190, 240)), zz + num, js, [(tn, "boom")])


def art_pc_week(cx, b, P):
    """A week of day tiles; tiles fill one by one until `days` cover the comparison figure."""
    days = b["days"]
    t0 = T(cx, b, "w_go", .3)
    step = b.get("step", .3)
    names = ["MON", "TUE", "WED", "THU", "FRI", "SAT", "SUN"]
    tiles = []
    js = []
    for k, d in enumerate(names):
        x = 70 + k * 136
        tiles.append(f'<div style="position:absolute;left:{x}px;top:640px;width:120px;height:160px;border-radius:18px;background:rgba(255,255,255,.12);border:3px solid rgba(255,255,255,.25)">'
                     f'<div style="position:absolute;left:0;right:0;top:16px;text-align:center;font:900 30px Montserrat;color:rgba(255,255,255,.8)">{d}</div></div>')
        if k < days:
            fid = P(f"t{k}")
            tiles.append(f'<div id="{fid}" style="position:absolute;left:{x}px;top:640px;width:120px;height:160px;border-radius:18px;background:{GOLD}">'
                         f'<div style="position:absolute;left:0;right:0;top:16px;text-align:center;font:900 30px Montserrat;color:#1a1208">{d}</div>'
                         f'<div style="position:absolute;left:0;right:0;top:70px;text-align:center;font:900 54px Montserrat;color:#1a1208">£</div></div>')
            js.append(f'tl.set("#{fid}", {{opacity: 0}}, 0);tl.fromTo("#{fid}", {{opacity: 0, scale: .5}}, {{opacity: 1, scale: 1, duration: .25, ease: "back.out(2.5)"}}, {t0 + k * step:.2f});')
    tend = t0 + days * step
    res = (f'<div id="{P("res")}" style="position:absolute;left:0;right:0;top:860px;text-align:center">'
           f'<div style="font:900 120px Montserrat;letter-spacing:.01em;color:#fff;text-shadow:0 6px 24px rgba(0,0,0,.6)">{b["value"]}</div>'
           f'<div style="display:inline-block;margin-top:12px;padding:8px 24px;border-radius:14px;background:#2fae66;font:900 40px Montserrat;color:#fff">{b["value_label"]}</div></div>')
    js.append(f'tl.set("#{P("res")}", {{opacity: 0}}, 0);tl.fromTo("#{P("res")}", {{opacity: 0, y: 30}}, {{opacity: 1, y: 0, duration: .35, ease: "expo.out"}}, {tend:.2f});' + shake(cx, tend + .05, 10))
    return _scene2(cx, b, P, world(P, "night", stadium=True, pitch=False), "".join(tiles) + res, "".join(js),
                   [(t0 + k * step, "pop") for k in range(days)] + [(tend, "boom")])


def art_pc_choose(cx, b, P):
    """Ending: you (the player) in the stadium, two choices pop in. b: opts=[(label, colour)], w_btn."""
    tb = T(cx, b, "w_btn", .4)
    opts = b.get("opts", [("HOUSE", "#2fd47a"), ("CAR", "#e8343a")])
    btns = (f'<div id="{P("btn")}" style="position:absolute;left:0;right:0;top:560px;display:flex;justify-content:center;gap:26px">'
            + "".join(f'<div style="padding:22px 34px;border-radius:24px;background:{c};color:#fff;font:900 60px Montserrat;white-space:nowrap">{l}</div>' for l, c in opts)
            + '</div>')
    js = (f'tl.set("#{P("btn")}", {{opacity: 0}}, 0);tl.fromTo("#{P("btn")}", {{opacity: 0, scale: .6}}, {{opacity: 1, scale: 1, duration: .35, ease: "back.out(2)"}}, {tb:.2f});'
          + crowd_js(P, dur=cx.dur))
    return _scene2(cx, b, P, world(P, "dusk"), crowd(P, 1290, raised=(1, 4, 7, 10)) + (person(P, 412, 760, .85, arms_up=True, shirt="#1f4fbf", shorts="#1b2340", socks="#1f4fbf") if b.get("kit") == "blue" else player(P, 412, 760, .85, arms_up=True)) + btns, js, [(tb, "pop")])
