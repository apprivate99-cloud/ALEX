"""Paycheck kit, part 9: 'viral' scenes. Each scene has its own colour world (bold.bg themes + custom skies), a big
physical action (money storm, ATM spitting notes, sunrise + coin jar, tearing calendars, phone, pint pour, pie slam,
spinning ticket, top-down pitch) and a punch-in entrance so cuts feel like a whip, not a slide change."""
import math
from scenes import shake
from paycheck import GOLD
from paycheck2 import T, _scene2
from paycheck6 import striker, _kit_wrap
from bold import bg, THEMES

THEMES.setdefault("red", ("#e0464f", "#9c1424", "#3a0610", "rgba(255,255,255,.2)", "rgba(40,4,10,.45)", "rgba(255,255,255,.08)"))
THEMES.setdefault("green", ("#3fd17a", "#138a4a", "#06331d", "rgba(255,255,255,.2)", "rgba(4,30,16,.45)", "rgba(255,255,255,.08)"))
THEMES.setdefault("orange", ("#ffab45", "#e0611c", "#5a1c06", "rgba(255,255,255,.2)", "rgba(50,14,4,.45)", "rgba(255,255,255,.09)"))
INK = "#141826"
SH = "text-shadow:0 8px 0 rgba(0,0,0,.25),0 14px 40px rgba(0,0,0,.45)"


def _rnd(k, a, b):
    return a + (b - a) * ((math.sin(k * 12.9898) * 43758.5453) % 1)


def _count(P, cid, t, dur, end, fmt="gbp", ease="none", start=0):
    f = {"gbp": '"£" + Math.round(o.v).toLocaleString("en-GB")',
         "hm": 'String(Math.floor(o.v)).padStart(2, "0") + ":" + String(Math.floor((o.v % 1) * 60)).padStart(2, "0")',
         "ms": 'String(Math.floor(o.v / 60)).padStart(2, "0") + ":" + String(Math.floor(o.v % 60)).padStart(2, "0")',
         "int": 'String(Math.round(o.v))', "min": 'Math.round(o.v) + "\'"'}[fmt]
    return (f'(function(){{ const o = {{v: {start}}}, el = document.querySelector("#{P(cid)}"); tl.fromTo(o, {{v: {start}}}, {{v: {end}, duration: {dur:.2f}, ease: "{ease}", '
            f'onUpdate: () => {{ el.textContent = {f}; }} }}, {t:.2f}); }})();')


def _punch(P, cid="stage", soft=False):
    """Whip-in entrance for the whole stage: zoomed + tilted -> settled (soft: a small push-in for continuity scenes)."""
    if soft:
        return f'tl.fromTo("#{P(cid)}", {{scale: 1.08}}, {{scale: 1, duration: .3, ease: "power2.out"}}, 0);'
    return (f'tl.fromTo("#{P(cid)}", {{scale: 1.3, rotation: -4}}, {{scale: 1, rotation: 0, duration: .3, ease: "power3.out"}}, 0);')


def _stage(P, inner):
    return f'<div id="{P("stage")}" style="position:absolute;inset:0;transform-origin:50% 45%">{inner}</div>'


def _note(val="£50", col="#d8413a", w=230):
    return (f'<div style="width:{w}px;height:{w * .5:.0f}px;border-radius:12px;background:linear-gradient(135deg,{col},#8f1d1a);border:5px solid #fff3;'
            f'box-shadow:0 12px 30px rgba(0,0,0,.35);font:900 {w * .26:.0f}px Montserrat;color:#fff;display:flex;align-items:center;justify-content:space-between;padding:0 18px;box-sizing:border-box">'
            f'<span>{val}</span><span style="width:{w * .22:.0f}px;height:{w * .22:.0f}px;border-radius:50%;background:#fff4"></span></div>')


def _big(P, cid, txt, top, size=150, col=GOLD, sub=None):
    return (f'<div style="position:absolute;left:0;right:0;top:{top}px;text-align:center">'
            f'<div id="{P(cid)}" style="font:900 {size}px Montserrat;color:{col};{SH};letter-spacing:-.01em">{txt}</div>'
            + (f'<div style="font:900 38px Montserrat;letter-spacing:.12em;color:#fff;{SH}">{sub}</div>' if sub else "") + '</div>')


def _scene(cx, b, P, theme, inner, js, cues, soft=False):
    return _scene2(cx, b, P, bg(P, b.get("theme", theme)), _stage(P, inner), _punch(P, soft=soft) + js, cues)


# ------------------------------------------------------------------ #31 scenes
def art_v_storm(cx, b, P):
    """HOOK: Haaland sprinting at you, £50 notes blasting past in front of and behind him, a giant pay counter racing."""
    run = b.get("run", cx.dur - .3)
    back = "".join(f'<div id="{P(f"nb{k}")}" style="position:absolute;left:0;top:{_rnd(k, 380, 1250):.0f}px;transform:scale({_rnd(k + 3, .45, .7):.2f})">{_note()}</div>' for k in range(10))
    front = "".join(f'<div id="{P(f"nf{k}")}" style="position:absolute;left:0;top:{_rnd(k + 40, 520, 900):.0f}px;transform:scale({_rnd(k + 9, 1.0, 1.3):.2f})">{_note()}</div>' for k in range(5))
    lines = "".join(f'<div id="{P(f"sl{k}")}" style="position:absolute;left:0;top:{_rnd(k + 70, 300, 1350):.0f}px;width:{_rnd(k, 200, 420):.0f}px;height:8px;border-radius:4px;background:rgba(255,255,255,.35)"></div>' for k in range(10))
    hero = f'<div id="{P("h")}" style="position:absolute;left:420px;top:530px;transform-origin:50% 100%">{striker(P, 0, 0, .8)}</div>'
    out = (lines + back + hero + front
           + _big(P, "cnt", "£2,140", 1030, 140, sub=b.get("sub", "HAALAND IS EARNING…")))
    js = (_count(P, "cnt", 0, run, b["target"], start=b.get("start", 2140))
          + f'tl.fromTo("#{P("h")}", {{y: 0, rotation: 5}}, {{y: -40, rotation: 9, duration: .18, ease: "sine.inOut", yoyo: true, repeat: {int(cx.dur / .18)}}}, 0);'
          f'tl.fromTo("#{P("h")}", {{scale: .86}}, {{scale: 1.06, duration: {cx.dur:.2f}, ease: "none"}}, 0);'
          + "".join(f'tl.fromTo("#{P(f"nb{k}")}", {{x: {_rnd(k + 11, 100, 900):.0f}}}, {{x: -400, duration: {_rnd(k + 11, 100, 900) / 1300:.2f}, ease: "none"}}, 0);' for k in range(10))
          + "".join(f'tl.fromTo("#{P(f"nf{k}")}", {{x: {_rnd(k + 21, 200, 900):.0f}}}, {{x: -600, duration: {_rnd(k + 21, 200, 900) / 2000:.2f}, ease: "none"}}, 0);' for k in range(5))
          + "".join(f'tl.fromTo("#{P(f"nb{k}")}", {{x: 1200, rotation: {_rnd(k, -40, 40):.0f}}}, {{x: -400, rotation: {_rnd(k + 1, -200, 200):.0f}, duration: {_rnd(k, .9, 1.4):.2f}, ease: "none", repeat: {int(cx.dur / .9) + 1}}}, {_rnd(k + 11, 100, 900) / 1300 + .01:.2f});' for k in range(10))
          + "".join(f'tl.fromTo("#{P(f"nf{k}")}", {{x: 1300, rotation: {_rnd(k, -30, 30):.0f}}}, {{x: -600, rotation: {_rnd(k + 2, -260, 260):.0f}, duration: {_rnd(k + 4, .55, .8):.2f}, ease: "none", repeat: {int(cx.dur / .55) + 1}}}, {_rnd(k + 21, 200, 900) / 2000 + .01:.2f});' for k in range(5))
          + "".join(f'tl.fromTo("#{P(f"sl{k}")}", {{x: 1200}}, {{x: -500, duration: {_rnd(k, .3, .5):.2f}, ease: "none", repeat: {int(cx.dur / .3) + 1}}}, {_rnd(k + 2, 0, .2):.2f});' for k in range(10))
          + f'tl.to("#{P("cnt")}", {{scale: 1.06, duration: .12, yoyo: true, repeat: {int(cx.dur / .12)}, ease: "sine.inOut"}}, 0);'
          + shake(cx, run, 12))
    return _scene(cx, b, P, "blue", out, js, [(0.0, "riser"), (run, "boom")])


def art_v_atm(cx, b, P):
    """A cash machine: screen shows '+£525,000 / WEEK', then spits a £50-ish note every beat onto a growing pile; minute timer."""
    tg = T(cx, b, "w_go", .6)
    atm = (f'<div style="position:absolute;left:230px;top:520px;width:620px;height:700px;border-radius:40px;background:linear-gradient(180deg,#3a4256,#1d2230);border:8px solid #0c0f18;box-shadow:0 40px 90px rgba(0,0,0,.55)">'
           f'<div style="position:absolute;left:60px;right:60px;top:60px;height:250px;border-radius:20px;background:#0b2a1a;border:6px solid #0c0f18;box-shadow:inset 0 0 40px rgba(53,224,138,.4);text-align:center;color:#35e08a;font-family:Montserrat">'
           f'<div style="font:900 30px Montserrat;letter-spacing:.16em;margin-top:26px">HAALAND · WAGES</div>'
           f'<div id="{P("scr")}" style="font:900 84px Montserrat;margin-top:6px">+£525,000</div>'
           f'<div id="{P("scr2")}" style="font:900 34px Montserrat;letter-spacing:.12em">EVERY WEEK</div></div>'
           f'<div style="position:absolute;left:90px;right:90px;top:360px;height:34px;border-radius:17px;background:#05070c"></div>'
           + "".join(f'<div style="position:absolute;left:{110 + (k % 3) * 140}px;top:{430 + (k // 3) * 70}px;width:110px;height:52px;border-radius:12px;background:#596178;border-bottom:6px solid #2b3142"></div>' for k in range(6))
           + '</div>')
    notes = "".join(f'<div id="{P(f"n{k}")}" style="position:absolute;left:425px;top:880px">{_note("£52", "#3b9b5a", 230)}</div>' for k in range(8))
    pile = "".join(f'<div id="{P(f"p{k}")}" style="position:absolute;left:{30 + (k % 4) * 12 + (k // 4) * 830}px;top:{1150 - (k % 4) * 22}px;transform:rotate({_rnd(k, -12, 12):.0f}deg) scale(.8)">{_note("£52", "#3b9b5a", 230)}</div>' for k in range(8))
    js = (f'tl.set("#{P("scr")}", {{}}, 0);'
          f'tl.call(() => {{}}, null, {tg:.2f});'
          f'tl.fromTo("#{P("scr")}", {{scale: 1}}, {{scale: 1.12, duration: .15, yoyo: true, repeat: 1}}, {tg:.2f});'
          + "".join(f'tl.fromTo("#{P(f"n{k}")}", {{y: 0, scale: .4, opacity: 1, rotation: 0}}, {{y: {_rnd(k, 260, 380):.0f}, x: {_rnd(k + 3, -360, 360):.0f}, scale: 1.1, rotation: {_rnd(k, -60, 60):.0f}, opacity: 0, duration: .7, ease: "power2.in"}}, {tg + .15 + k * .32:.2f});' for k in range(8))
          + "".join(f'tl.set("#{P(f"p{k}")}", {{opacity: 0}}, 0);tl.to("#{P(f"p{k}")}", {{opacity: 1, duration: .1}}, {tg + .8 + k * .32:.2f});' for k in range(8))
          + f'tl.to("#{P("stage")}", {{y: 6, duration: .08, yoyo: true, repeat: {int(cx.dur / .16)}}}, {tg:.2f});')
    return _scene(cx, b, P, "purple", atm + pile + notes, js, [(tg, "coin")] + [(tg + .15 + k * .32, "pop") for k in range(0, 8, 2)])


def art_v_sky(cx, b, P):
    """One day: the sky goes night -> dawn -> bright; the sun arcs up; a giant jar fills with gold to £35,000; time stamps."""
    tg, run = T(cx, b, "w_go", .25), b.get("run", 1.8)
    sky = (f'<div style="position:absolute;inset:-60px;background:linear-gradient(180deg,#0a1230,#1a2a5c)"></div>'
           f'<div id="{P("dawn")}" style="position:absolute;inset:-60px;background:linear-gradient(180deg,#f2845c,#ffc773 70%,#ffe3a6)"></div>'
           f'<div id="{P("day")}" style="position:absolute;inset:-60px;background:linear-gradient(180deg,#3aa6ff,#8fd3ff 70%,#d8f1ff)"></div>'
           f'<div id="{P("arc")}" style="position:absolute;left:540px;top:1500px;width:0;height:0">'
           f'<div style="position:absolute;left:-90px;top:-1180px;width:180px;height:180px;border-radius:50%;background:radial-gradient(circle,#fff6c8,#ffcf3f 60%,#ff9e1f);box-shadow:0 0 120px 40px rgba(255,210,80,.6)"></div></div>'
           + "".join(f'<div id="{P(f"cl{k}")}" style="position:absolute;left:{(-160, 640, -120, 860)[k]}px;top:{(200, 250, 820, 900)[k]}px;width:{_rnd(k, 220, 340):.0f}px;height:90px;border-radius:45px;background:rgba(255,255,255,.85)"></div>' for k in range(4))
           + '<div style="position:absolute;left:-60px;right:-60px;top:1250px;bottom:-60px;background:linear-gradient(180deg,#2fae66,#167a3f)"></div>')
    jar = (f'<div style="position:absolute;left:350px;top:720px;width:380px;height:500px">'
           f'<div style="position:absolute;left:60px;right:60px;top:-30px;height:50px;border-radius:14px;background:#c9a46a;border:6px solid {INK}"></div>'
           f'<div style="position:absolute;inset:20px 0 0 0;border-radius:60px 60px 70px 70px;background:rgba(255,255,255,.28);border:8px solid rgba(255,255,255,.9);overflow:hidden">'
           f'<div id="{P("fill")}" style="position:absolute;left:0;right:0;bottom:0;height:100%;transform-origin:50% 100%;'
           f'background:radial-gradient(circle at 30% 30%,#fff2b0 0 10px,transparent 11px) 0 0/70px 60px,radial-gradient(circle at 70% 70%,#fff2b0 0 8px,transparent 9px) 0 0/90px 70px,linear-gradient(180deg,#ffd45a,#e0961c)"></div></div>'
           f'<div style="position:absolute;left:0;right:0;top:200px;text-align:center;font:900 64px Montserrat;color:#fff;{SH}">£35,000</div></div>'
           + "".join(f'<div id="{P(f"co{k}")}" style="position:absolute;left:{470 + _rnd(k, -60, 60):.0f}px;top:600px;width:80px;height:80px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#fff3b8,#f2b632 60%,#b9780f);border:5px solid #8a5a0a;font:900 40px Montserrat;color:#7a4a08;text-align:center;line-height:70px">£</div>' for k in range(6)))
    out = sky + jar + _big(P, "t", "11 HRS 12 MINS", 545, 84, col="#fff")
    js = (f'tl.set("#{P("dawn")}", {{opacity: 0}}, 0);tl.set("#{P("day")}", {{opacity: 0}}, 0);'
          f'tl.to("#{P("dawn")}", {{opacity: 1, duration: {run * .45:.2f}, ease: "none"}}, {tg:.2f});'
          f'tl.to("#{P("day")}", {{opacity: 1, duration: {run * .45:.2f}, ease: "none"}}, {tg + run * .5:.2f});'
          f'tl.fromTo("#{P("arc")}", {{rotation: -75}}, {{rotation: -8, duration: {run:.2f}, ease: "power1.out"}}, {tg:.2f});'
          f'tl.fromTo("#{P("fill")}", {{scaleY: 0}}, {{scaleY: 1, duration: {run:.2f}, ease: "none"}}, {tg:.2f});'
          + "".join(f'tl.fromTo("#{P(f"cl{k}")}", {{x: 0}}, {{x: {_rnd(k, 120, 260):.0f}, duration: {cx.dur:.2f}, ease: "none"}}, 0);' for k in range(4))
          + "".join(f'tl.fromTo("#{P(f"co{k}")}", {{y: -60, rotation: 0, opacity: 1}}, {{y: {_rnd(k, 200, 330):.0f}, rotation: 360, opacity: 0, duration: .55, ease: "power2.in", repeat: {int(run / .55)}}}, {tg + k * .09:.2f});' for k in range(6))
          + f'tl.set("#{P("t")}", {{opacity: 0}}, 0);tl.fromTo("#{P("t")}", {{opacity: 0, scale: 2}}, {{opacity: 1, scale: 1, duration: .3, ease: "back.out(2)"}}, {tg + run:.2f});'
          + shake(cx, tg + run, 14))
    return _scene2(cx, b, P, "", _stage(P, out), _punch(P) + js, [(tg, "riser"), (tg + run, "boom")])


def _cal(P, cid, x, y, title, col, first):
    page = lambda inner, i: (f'<div id="{i}" style="position:absolute;inset:0;border-radius:22px;background:#fbf7ee;border:6px solid {INK};overflow:hidden;box-shadow:0 20px 50px rgba(0,0,0,.45)">'
                             f'<div style="height:90px;background:{col};font:900 40px Montserrat;color:#fff;text-align:center;line-height:90px;letter-spacing:.12em">{title}</div>'
                             f'<div style="text-align:center;font:900 110px Montserrat;color:{INK};line-height:230px">{inner}</div></div>')
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;width:400px;height:360px">'
            + page(f'<span id="{P(cid + "n")}">{first}</span>', P(cid + "base"))
            + page(f'<span id="{P(cid + "fn")}">{first}</span>', P(cid + "fly")) + '</div>')


def art_v_pages(cx, b, P):
    """Career race: YOUR calendar tears through 40 years of pages; Haaland's tears 3 week-pages and is done."""
    ty, th = T(cx, b, "w_you", .2), T(cx, b, "w_him", cx.dur * .55)
    yd = max(1.2, th - ty - .15)
    nt = int(yd / .1)
    out = (_big(P, "tot", "£1,400,000", 470, 112, sub="A WHOLE CAREER OF YOUR PAY")
           + f'<div style="position:absolute;left:80px;width:400px;top:720px;text-align:center;font:900 44px Montserrat;color:#fff;{SH}">YOU</div>'
           + f'<div style="position:absolute;left:600px;width:400px;top:720px;text-align:center;font:900 44px Montserrat;color:#fff;{SH}">HAALAND</div>'
           + _cal(P, "a", 80, 790, "YEAR", "#2fae66", "2026") + _cal(P, "b", 600, 790, "WEEK", "#4a90d9", "1")
           + f'<div id="{P("done")}" style="position:absolute;left:600px;width:400px;top:1000px;text-align:center"><span style="display:inline-block;padding:8px 22px;border:7px solid #ff3b4e;border-radius:14px;font:900 56px Montserrat;color:#ff3b4e;background:#fff;transform:rotate(-10deg)">DONE ✓</span></div>')
    js = (_count(P, "an", ty, yd, 2066, "int") + _count(P, "afn", ty, yd, 2066, "int")
          + f'tl.fromTo("#{P("afly")}", {{x: 0, y: 0, rotation: 0, opacity: 1}}, {{x: -260, y: -160, rotation: -35, opacity: 0, duration: .1, ease: "power1.out", repeat: {nt}}}, {ty:.2f});'
          + f'tl.set("#{P("bn")}", {{textContent: "1"}}, 0);'
          + "".join(f'tl.set("#{P("bn")}", {{textContent: "{w + 2}"}}, {th + w * .22 + .05:.2f});tl.set("#{P("bfn")}", {{textContent: "{w + 1}"}}, {th + w * .22:.2f});'
                    f'tl.fromTo("#{P("bfly")}", {{x: 0, y: 0, rotation: 0, opacity: 1}}, {{x: 280, y: -180, rotation: 40, opacity: 0, duration: .2, ease: "power1.out", immediateRender: false}}, {th + w * .22:.2f});' for w in range(2))
          + f'tl.set("#{P("bn")}", {{textContent: "3"}}, {th + .5:.2f});'
          + f'tl.set("#{P("done")}", {{opacity: 0}}, 0);tl.fromTo("#{P("done")}", {{opacity: 0, scale: 2.2}}, {{opacity: 1, scale: 1, duration: .25, ease: "back.out(2)"}}, {th + .7:.2f});'
          + f'tl.fromTo("#{P("tot")}", {{scale: 1}}, {{scale: 1.05, duration: .4, yoyo: true, repeat: {int(cx.dur / .4)}, ease: "sine.inOut"}}, 0);'
          + shake(cx, th + .72, 14))
    return _scene(cx, b, P, "red", out, js, [(ty, "riser"), (th, "whoosh"), (th + .7, "stamp")])


def art_v_phone(cx, b, P):
    """Phone slides up tilted; inside, a comment types and a reply pops; a like counter bursts with hearts."""
    tt, tr = T(cx, b, "w_type", .3), T(cx, b, "w_reply", cx.dur * .55)
    typed = b["typed"]

    def cm(cid, who, av, txt, extra=""):
        return (f'<div id="{P(cid)}" style="display:flex;gap:18px;padding:22px 24px;border-radius:22px;background:#f2f3f7;margin-top:22px">'
                f'<div style="flex:none;width:70px;height:70px;border-radius:50%;background:{av};font:900 34px Montserrat;color:#fff;text-align:center;line-height:70px">{who[1].upper()}</div>'
                f'<div><div style="font:800 24px Montserrat;color:#6b7280">{who}</div><div style="font:900 40px Montserrat;color:#111;margin-top:4px">{txt}</div>{extra}</div></div>')
    phone = (f'<div id="{P("ph")}" style="position:absolute;left:190px;top:{b.get("ph_top", 560)}px;width:700px;height:680px;border-radius:70px;background:#0c0f18;padding:22px;box-sizing:border-box;box-shadow:0 50px 100px rgba(0,0,0,.55)">'
             f'<div style="width:100%;height:100%;border-radius:52px;background:#fff;overflow:hidden;padding:40px 30px;box-sizing:border-box">'
             f'<div style="font:900 30px Montserrat;color:#111">Comments <span style="color:#9aa0ab">2,481</span></div>'
             + cm("c1", b.get("who", "@you"), "#8e5bb5", f'<span id="{P("typ")}"></span><span id="{P("cur")}" style="color:#e8343a">|</span>')
             + "".join(cm(f"x{i}", w, c, t) for i, (w, c, t) in enumerate(b.get("others", [])))
             + (cm("c2", "@doolian_dollars", GOLD, b["reply"], f'<div style="font:800 24px Montserrat;color:#e8343a;margin-top:8px">❤ <span id="{P("lk")}">0</span> · Reply</div>') if b.get("reply") else "")
             + '</div></div>')
    hearts = "".join(f'<div id="{P(f"hz{k}")}" style="position:absolute;left:{_rnd(k, 910, 990):.0f}px;top:1180px;font:{_rnd(k + 1, 50, 70):.0f}px serif;color:#ff4d6d">❤</div>' for k in range(7))
    n = len(typed)
    js = (f'tl.fromTo("#{P("ph")}", {{y: 900, rotation: 8}}, {{y: 0, rotation: -2, duration: .45, ease: "back.out(1.4)"}}, 0);'
          f'tl.to("#{P("ph")}", {{rotation: 1, y: -10, duration: 1.2, yoyo: true, repeat: {int(cx.dur / 1.2)}, ease: "sine.inOut"}}, .45);'
          f'(function(){{ const s = {typed!r}, o = {{v: 0}}, el = document.querySelector("#{P("typ")}"); tl.fromTo(o, {{v: 0}}, {{v: {n}, duration: {min(1.5, n * .065):.2f}, ease: "none", onUpdate: () => {{ el.textContent = s.slice(0, Math.round(o.v)); }} }}, {tt:.2f}); }})();'
          f'tl.to("#{P("cur")}", {{opacity: 0, duration: .25, yoyo: true, repeat: {int(cx.dur / .25)}, ease: "steps(1)"}}, 0);'
          + "".join(f'tl.fromTo("#{P(f"hz{k}")}", {{y: 0, x: 0, opacity: 0, scale: .5}}, {{y: -{_rnd(k, 380, 620):.0f}, x: {_rnd(k + 2, -20, 30):.0f}, opacity: 1, scale: 1.2, duration: 1.1, ease: "sine.out", repeat: {int(cx.dur / 1.1)}}}, {k * .16:.2f});' for k in range(7)))
    cues = [(0.0, "whoosh"), (tt, "pop")]
    if b.get("reply"):
        js += (f'tl.set("#{P("c2")}", {{opacity: 0}}, 0);tl.fromTo("#{P("c2")}", {{opacity: 0, scale: .6, x: -200}}, {{opacity: 1, scale: 1, x: 0, duration: .35, ease: "back.out(2)"}}, {tr:.2f});'
               + _count(P, "lk", tr + .3, 1.2, b.get("likes", 2400), "int", "power2.out") + shake(cx, tr + .1, 8))
        cues.append((tr, "stamp"))
    return _scene(cx, b, P, b.get("theme", "teal"), phone + hearts, js, cues)


# ------------------------------------------------------------------ #32 scenes
def _watch(P, cid, x, y, s=300):
    return (f'<div id="{P(cid)}" style="position:absolute;left:{x}px;top:{y}px;width:{s}px;height:{s}px">'
            f'<div style="position:absolute;left:{s / 2 - 34}px;top:-34px;width:68px;height:48px;border-radius:10px;background:#c9ced8"></div>'
            f'<div style="position:absolute;inset:0;border-radius:50%;background:#f4f1ea;border:{s * .06:.0f}px solid {INK};box-shadow:0 24px 60px rgba(0,0,0,.55)"></div>'
            f'<div id="{P(cid + "h")}" style="position:absolute;left:{s / 2 - 5}px;top:{s * .12:.0f}px;width:10px;height:{s * .4:.0f}px;border-radius:5px;background:#e8343a;transform-origin:5px {s * .38:.0f}px"></div>'
            f'<div style="position:absolute;left:{s / 2 - 18}px;top:{s / 2 - 18}px;width:36px;height:36px;border-radius:50%;background:{INK}"></div>'
            f'<div id="{P(cid + "d")}" style="position:absolute;left:0;right:0;top:{s * .6:.0f}px;text-align:center;font:900 {s * .17:.0f}px Montserrat;color:{INK}">00:00</div></div>')


def _watch_js(P, cid, t, run, secs):
    return (f'tl.fromTo("#{P(cid + "h")}", {{rotation: 0}}, {{rotation: {secs * 6}, duration: {run}, ease: "none"}}, {t:.2f});'
            + _count(P, cid + "d", t, run, secs, "ms"))


def art_v_pour(cx, b, P):
    """HOOK: a huge pint pouring from a tap from frame 0, foam overflowing; price slams; Haaland's stopwatch whips in."""
    tg, run, secs = T(cx, b, "w_go", .5), b.get("run", 1.0), b["secs"]
    glass = (f'<div style="position:absolute;left:100px;top:560px;width:430px;height:700px">'
             f'<div style="position:absolute;inset:0;clip-path:polygon(0 0,100% 0,86% 100%,14% 100%);background:rgba(255,255,255,.22)"></div>'
             f'<div style="position:absolute;inset:0;clip-path:polygon(0 0,100% 0,86% 100%,14% 100%);overflow:hidden">'
             f'<div id="{P("beer")}" style="position:absolute;left:0;right:0;bottom:0;height:100%;transform-origin:50% 100%;background:linear-gradient(180deg,#fff8e8 0 11%,#f6b23a 11%,#c97212)"></div>'
             + "".join(f'<div id="{P(f"bb{k}")}" style="position:absolute;left:{_rnd(k, 80, 330):.0f}px;top:660px;width:{_rnd(k, 10, 20):.0f}px;height:{_rnd(k, 10, 20):.0f}px;border-radius:50%;background:rgba(255,255,255,.75)"></div>' for k in range(8))
             + '</div>'
             f'<div style="position:absolute;inset:0;clip-path:polygon(0 0,100% 0,86% 100%,14% 100%);background:linear-gradient(90deg,rgba(255,255,255,.35),transparent 30%,transparent 70%,rgba(255,255,255,.2))"></div>'
             f'<div id="{P("foam")}" style="position:absolute;left:-14px;right:-14px;top:-50px;height:80px;border-radius:40px;background:#fff8e8"></div></div>'
             f'<div style="position:absolute;left:230px;top:300px;width:170px;height:120px;border-radius:24px;background:linear-gradient(180deg,#c9ced8,#7a8294);border:6px solid {INK}"></div>'
             f'<div id="{P("stream")}" style="position:absolute;left:300px;top:410px;width:30px;height:300px;border-radius:15px;background:linear-gradient(180deg,#f6b23a,#e09422);transform-origin:50% 0"></div>')
    tag = _big(P, "pr", b["price"], 560, 140, sub=b.get("sub", "YOUR PINT"))
    tag = tag.replace("left:0;right:0", "left:520px;right:20px")
    out = glass + tag + _watch(P, "w", 640, 900, 320) + f'<div style="position:absolute;left:560px;width:480px;top:1250px;text-align:center;font:900 30px Montserrat;letter-spacing:.12em;color:#fff;{SH}">HAALAND EARNS IT IN</div>'
    js = (f'tl.fromTo("#{P("beer")}", {{scaleY: .2}}, {{scaleY: 1, duration: {b.get("pour", 1.6)}, ease: "power1.out"}}, 0);'
          f'tl.fromTo("#{P("foam")}", {{y: 560, scaleY: .6}}, {{y: 0, scaleY: 1, duration: {b.get("pour", 1.6)}, ease: "power1.out"}}, 0);'
          f'tl.to("#{P("foam")}", {{scaleX: 1.06, duration: .3, yoyo: true, repeat: {int(cx.dur / .3)}}}, 1.6);'
          f'tl.fromTo("#{P("stream")}", {{scaleY: 1, opacity: 1}}, {{scaleY: 0, opacity: 0, duration: .3}}, {b.get("pour", 1.6):.2f});'
          + "".join(f'tl.fromTo("#{P(f"bb{k}")}", {{y: 0, opacity: .9}}, {{y: -620, opacity: 0, duration: {_rnd(k, .9, 1.4):.2f}, ease: "sine.in", repeat: {int(cx.dur / .9)}}}, {k * .17:.2f});' for k in range(8))
          + f'tl.fromTo("#{P("pr")}", {{scale: 2.2, rotation: -10}}, {{scale: 1, rotation: -4, duration: .3, ease: "back.out(2)"}}, .05);'
          f'tl.to("#{P("pr")}", {{rotation: 4, duration: .5, yoyo: true, repeat: {int(cx.dur / .5)}, ease: "sine.inOut"}}, .4);'
          f'tl.fromTo("#{P("w")}", {{x: 600, rotation: 90}}, {{x: 0, rotation: 0, duration: .35, ease: "back.out(1.6)"}}, {max(0, tg - .4):.2f});'
          + _watch_js(P, "w", tg, run, secs) + shake(cx, tg + run, 12))
    return _scene(cx, b, P, b.get("theme", "red"), out, js, [(0.0, "whoosh"), (tg, "riser"), (tg + run, "boom")])


def art_v_pie(cx, b, P):
    """A giant pie slams down (crumbs burst), steam rises, the pint slides in beside it; stopwatch runs."""
    tp, tg, run, secs = T(cx, b, "w_pie", .1), T(cx, b, "w_go", 1.0), b.get("run", 1.2), b["secs"]
    pie = (f'<div id="{P("pie")}" style="position:absolute;left:120px;top:820px;width:480px;height:300px">'
           f'<div style="position:absolute;left:0;right:0;bottom:0;height:180px;border-radius:0 0 80px 80px;background:repeating-linear-gradient(90deg,#b8742f 0 40px,#a5662a 40px 46px);border:8px solid #6e3f14"></div>'
           f'<div style="position:absolute;left:-20px;right:-20px;top:20px;height:160px;border-radius:50%;background:radial-gradient(circle at 40% 35%,#f6cf7d,#c98a3a);border:8px solid #6e3f14"></div>'
           f'<div style="position:absolute;left:200px;top:80px;width:90px;height:20px;border-radius:10px;background:#6e3f14"></div></div>'
           + "".join(f'<div id="{P(f"cr{k}")}" style="position:absolute;left:{350:.0f}px;top:1080px;width:{_rnd(k, 16, 30):.0f}px;height:{_rnd(k, 12, 24):.0f}px;border-radius:6px;background:#c98a3a"></div>' for k in range(10))
           + "".join(f'<div id="{P(f"st{k}")}" style="position:absolute;left:{260 + k * 70}px;top:760px;width:40px;height:140px;border-radius:20px;background:rgba(255,255,255,.4);filter:blur(6px)"></div>' for k in range(3)))
    out = pie + _big(P, "pr", b["price"], 470, 150, sub=b.get("sub", "PIE + PINT")) + _watch(P, "w", 660, 820, 300)
    js = (f'tl.fromTo("#{P("pie")}", {{y: -1400, rotation: -25, scale: 1.3}}, {{y: 0, rotation: 0, scale: 1, duration: .4, ease: "power4.in"}}, {tp:.2f});'
          f'tl.fromTo("#{P("pie")}", {{scaleY: .8}}, {{scaleY: 1, duration: .3, ease: "elastic.out(1,.4)"}}, {tp + .4:.2f});'
          + "".join(f'tl.set("#{P(f"cr{k}")}", {{opacity: 0}}, 0);tl.fromTo("#{P(f"cr{k}")}", {{x: 0, y: 0, opacity: 1}}, {{x: {_rnd(k, -380, 380):.0f}, y: {_rnd(k + 1, -260, 120):.0f}, rotation: {_rnd(k, -300, 300):.0f}, opacity: 0, duration: .7, ease: "power2.out"}}, {tp + .4:.2f});' for k in range(10))
          + "".join(f'tl.fromTo("#{P(f"st{k}")}", {{y: 0, opacity: 0}}, {{y: -160, opacity: .8, duration: 1.2, ease: "sine.out", repeat: {int(cx.dur / 1.2)}}}, {tp + .5 + k * .3:.2f});' for k in range(3))
          + f'tl.set("#{P("pr")}", {{opacity: 0}}, 0);tl.fromTo("#{P("pr")}", {{opacity: 0, scale: 2}}, {{opacity: 1, scale: 1, duration: .3, ease: "back.out(2)"}}, {tp + .45:.2f});'
          + _watch_js(P, "w", tg, run, secs) + shake(cx, tp + .4, 18) + shake(cx, tg + run, 10))
    return _scene(cx, b, P, b.get("theme", "orange"), out, js, [(tp + .4, "thud"), (tg, "riser"), (tg + run, "boom")])


def art_v_spin(cx, b, P):
    """A season ticket spins in 3D on its own, then flips to the back where Haaland's stopwatch races the price."""
    tg, run, secs = T(cx, b, "w_go", cx.dur * .5), b.get("run", 1.4), b["secs"]
    tk = (f'<div id="{P("tk")}" style="position:absolute;left:150px;top:560px;width:780px;height:420px;border-radius:34px;background:linear-gradient(135deg,#ef3340,#9c0f1d);'
          f'border:8px solid #fff;box-shadow:0 40px 90px rgba(0,0,0,.5);color:#fff;font-family:Montserrat;padding:40px 50px;box-sizing:border-box">'
          f'<div style="font:900 34px Montserrat;letter-spacing:.2em;opacity:.9">{b.get("club", "SEASON TICKET")}</div>'
          f'<div style="font:900 170px Montserrat;line-height:1.05">{b["price"]}</div>'
          f'<div style="font:900 32px Montserrat;letter-spacing:.14em">{b.get("sub", "CHEAPEST · 2026/27")}</div>'
          f'<div style="position:absolute;right:50px;top:60px;width:150px;height:150px;border-radius:20px;background:repeating-linear-gradient(90deg,#fff 0 8px,transparent 8px 14px),#9c0f1d;opacity:.8"></div></div>')
    out = tk + _watch(P, "w", 370, 1010, 340)
    js = (f'tl.fromTo("#{P("tk")}", {{rotationY: -70, rotationX: 18, scale: .7}}, {{rotationY: 0, rotationX: 0, scale: 1, duration: .6, ease: "back.out(1.5)"}}, 0);'
          f'tl.to("#{P("tk")}", {{rotationY: 12, rotationX: -6, duration: 1.1, yoyo: true, repeat: {int(cx.dur / 1.1)}, ease: "sine.inOut"}}, .6);'
          f'tl.fromTo("#{P("w")}", {{y: 700}}, {{y: 0, duration: .4, ease: "back.out(1.6)"}}, {max(.3, tg - .5):.2f});'
          + _watch_js(P, "w", tg, run, secs) + shake(cx, tg + run, 12))
    return _scene(cx, b, P, b.get("theme", "purple"), out, js, [(0.0, "whoosh"), (tg, "riser"), (tg + run, "boom")])


def art_v_quarter(cx, b, P):
    """Top-down pitch; a glowing zone sweeps the first `frac` of it as the match clock races to `mins`; ball dribbles along."""
    tg, run, frac = T(cx, b, "w_go", .2), b.get("run", 1.1), b["frac"]
    x0, y0, w, h = 90, 600, 900, 560
    pitch = (f'<div style="position:absolute;left:{x0}px;top:{y0}px;width:{w}px;height:{h}px;border-radius:20px;background:repeating-linear-gradient(90deg,#2fa35a 0 90px,#2a9452 90px 180px);border:8px solid #fff;box-shadow:0 40px 90px rgba(0,0,0,.45);overflow:hidden">'
             f'<div style="position:absolute;left:{w / 2 - 4}px;top:0;bottom:0;width:8px;background:#fff"></div>'
             f'<div style="position:absolute;left:{w / 2 - 90}px;top:{h / 2 - 90}px;width:164px;height:164px;border-radius:50%;border:8px solid #fff"></div>'
             f'<div style="position:absolute;left:-8px;top:{h / 2 - 150}px;width:130px;height:300px;border:8px solid #fff"></div>'
             f'<div style="position:absolute;right:-8px;top:{h / 2 - 150}px;width:130px;height:300px;border:8px solid #fff"></div>'
             f'<div id="{P("zone")}" style="position:absolute;left:0;top:0;bottom:0;width:{w * frac:.0f}px;background:rgba(255,214,90,.55);transform-origin:0 50%;box-shadow:inset -10px 0 0 #ffd65a"></div></div>'
             f'<div id="{P("ball")}" style="position:absolute;left:{x0 + 10}px;top:{y0 + h / 2 - 35}px;width:70px;height:70px;font:64px serif;line-height:70px;text-align:center">⚽</div>')
    clock = (f'<div style="position:absolute;left:340px;top:440px;width:400px;height:130px;border-radius:24px;background:#0b0d12;border:6px solid #2a2f3d;text-align:center">'
             f'<div id="{P("mc")}" style="font:900 96px Montserrat;color:#ffd65a;line-height:118px">0\'</div></div>')
    out = clock + pitch + _big(P, "big", b["big"], 1200, b.get("big_size", 80), col="#fff")
    js = (f'tl.fromTo("#{P("zone")}", {{scaleX: 0}}, {{scaleX: 1, duration: {run}, ease: "power2.inOut"}}, {tg:.2f});'
          f'tl.fromTo("#{P("ball")}", {{x: 0, rotation: 0}}, {{x: {w * frac - 30:.0f}, rotation: 720, duration: {run}, ease: "power2.inOut"}}, {tg:.2f});'
          f'tl.to("#{P("ball")}", {{y: -30, duration: .15, yoyo: true, repeat: {int(cx.dur / .15)}, ease: "sine.inOut"}}, 0);'
          + _count(P, "mc", tg, run, b["mins"], "min", "power2.inOut")
          + f'tl.set("#{P("big")}", {{opacity: 0}}, 0);tl.fromTo("#{P("big")}", {{opacity: 0, scale: 2}}, {{opacity: 1, scale: 1, duration: .3, ease: "back.out(2)"}}, {tg + run:.2f});'
          + shake(cx, tg + run, 12))
    return _scene(cx, b, P, b.get("theme", "green"), out, js, [(tg, "whoosh"), (tg + run, "boom")])


# ------------------------------------------------------------------ 'where does your pint go' (one pint, broken down)
GX, GY, GW, GH, FOAM = 110, 560, 460, 700, 64
LIQ = GH - FOAM
VAT_H, DUTY_H = round(LIQ * 1.13 / 6.80), round(LIQ * .50 / 6.80)
REST = ["BREWERY", "BAR STAFF", "CATERER", "THE CLUB"]
REST_C = ["#f2a93b", "#3fb7a8", "#6c8cf2", "#e8434f"]


def _band_y(i):
    """Top y (inside the glass) of band i: 0 = VAT, 1 = duty, 2.. = rest bands (after tax is drained the rest stays put)."""
    if i == 0: return FOAM
    if i == 1: return FOAM + VAT_H
    rh = (LIQ - VAT_H - DUTY_H) / 4
    return FOAM + VAT_H + DUTY_H + (i - 2) * rh


def art_v_pintx(cx, b, P):
    """stage: pour | vat | duty | drain | split | secret. One giant pint at a fixed spot; each stage adds one layer of the story."""
    st = b["stage"]
    order = ["pour", "vat", "duty", "drain", "split", "secret"]
    lv = order.index(st)
    t1 = T(cx, b, "w_go", .25)
    rh = (LIQ - VAT_H - DUTY_H) / 4
    drained = lv > 3
    clip = "clip-path:polygon(0 0,100% 0,87% 100%,13% 100%)"
    bands = ""
    # tax bands
    for i, (col, cid) in enumerate((("#ff3b4e", "vat"), ("#ff8a2a", "duty"))):
        y, h = _band_y(i), (VAT_H, DUTY_H)[i]
        on = (lv >= 1 and i == 0) or (lv >= 2 and i == 1)
        if lv > 3: h = 0
        bands += (f'<div id="{P("b" + cid)}" style="position:absolute;left:0;right:0;top:{y}px;height:{h}px;overflow:hidden;background:linear-gradient(180deg,#f6b23a,#e8a02a);transform-origin:50% 0">'
                  f'<div id="{P("t" + cid)}" style="position:absolute;inset:0;background:{col};opacity:{1 if (on and not (st == ("vat", "duty")[i])) else 0}"></div></div>')
    for k in range(4):
        y = _band_y(k + 2)
        bands += (f'<div style="position:absolute;left:0;right:0;top:{y:.0f}px;height:{rh + 1:.0f}px;background:linear-gradient(180deg,#e8a02a,#c97212)">'
                  f'<div id="{P(f"tr{k}")}" style="position:absolute;inset:0;background:{REST_C[k]};opacity:{1 if lv > 4 else 0};border-top:4px dashed rgba(255,255,255,.6)"></div></div>')
    foam_y = (_band_y(2) - FOAM) if drained else 0
    glass = (f'<div id="{P("gl")}" style="position:absolute;left:{GX}px;top:{GY}px;width:{GW}px;height:{GH}px">'
             f'<div style="position:absolute;inset:0;{clip};background:rgba(255,255,255,.2)"></div>'
             f'<div style="position:absolute;inset:0;{clip};overflow:hidden"><div id="{P("liq")}" style="position:absolute;inset:0;transform-origin:50% 100%">{bands}'
             + "".join(f'<div id="{P(f"bb{k}")}" style="position:absolute;left:{_rnd(k, 80, 360):.0f}px;top:{GH - 30}px;width:{_rnd(k, 10, 18):.0f}px;height:{_rnd(k, 10, 18):.0f}px;border-radius:50%;background:rgba(255,255,255,.7)"></div>' for k in range(7))
             + f'<div id="{P("foam")}" style="position:absolute;left:0;right:0;top:{foam_y:.0f}px;height:{FOAM + 6}px;background:#fff8e8;border-bottom:4px solid #f2e4c4"></div></div></div>'
             f'<div style="position:absolute;inset:0;{clip};background:linear-gradient(90deg,rgba(255,255,255,.35),transparent 28%,transparent 72%,rgba(255,255,255,.18))"></div>'
             f'<div id="{P("cap")}" style="position:absolute;left:-16px;right:-16px;top:{foam_y - 34:.0f}px;height:70px;border-radius:35px;background:#fff8e8"></div></div>')
    if st == "pour":
        glass += (f'<div style="position:absolute;left:{GX + 150}px;top:330px;width:160px;height:110px;border-radius:24px;background:linear-gradient(180deg,#c9ced8,#7a8294);border:6px solid {INK}"></div>'
                  f'<div id="{P("str")}" style="position:absolute;left:{GX + 215}px;top:430px;width:30px;height:330px;border-radius:15px;background:linear-gradient(180deg,#f6b23a,#e09422);transform-origin:50% 0"></div>'
                  + "".join(f'<div id="{P(f"sp{k}")}" style="position:absolute;left:{GX + 225}px;top:600px;width:22px;height:22px;border-radius:50%;background:#f6c25a"></div>' for k in range(8)))
    # labels on the right
    LX = 610

    def lab(cid, y, name, val, col, vis):
        return (f'<div id="{P(cid)}" style="position:absolute;left:{LX}px;width:450px;top:{GY + y - 6:.0f}px;display:flex;align-items:center;gap:16px;opacity:{1 if vis else 0}">'
                f'<div style="width:40px;height:10px;border-radius:5px;background:{col}"></div>'
                f'<div><div style="font:900 38px Montserrat;color:#fff;letter-spacing:.06em;{SH}">{name}</div>'
                f'<div id="{P(cid + "v")}" style="font:900 60px Montserrat;color:{col};line-height:1;{SH};transform-origin:0 50%">{val}</div></div></div>')
    labels = ""
    if not drained:
        labels += lab("lvat", _band_y(0) + 8, "VAT", "£1.13", "#ff6b78", lv >= 1 and st != "vat")
        labels += lab("lduty", _band_y(1) + 70, "BEER DUTY", "~50p", "#ffa04a", lv >= 2 and st != "duty")
    else:
        for k in range(4):
            labels += lab(f"lr{k}", _band_y(k + 2) + 10, REST[k], "?", REST_C[k], lv > 4)
    price = ""
    if st == "pour":
        price = (f'<div id="{P("pr")}" style="position:absolute;left:{LX - 30}px;width:480px;top:640px;text-align:center"><div style="font:900 128px Montserrat;color:{GOLD};{SH}">£6.80</div>'
                 f'<div style="font:900 60px Montserrat;line-height:1.05;color:#fff;margin-top:10px;{SH}">{b.get("q", "YOUR PINT")}</div></div>')
    stamp = ""
    if st == "drain":
        stamp = (f'<div id="{P("tax")}" style="position:absolute;left:{LX}px;width:440px;top:640px;text-align:center">'
                 f'<div style="display:inline-block;padding:10px 26px;border:8px solid #ff3b4e;border-radius:18px;background:#fff;transform:rotate(-8deg);font:900 74px Montserrat;color:#ff3b4e">£1.63</div>'
                 f'<div style="font:900 40px Montserrat;color:#fff;margin-top:14px;{SH}">GONE IN TAX</div></div>'
                 f'<div id="{P("hm")}" style="position:absolute;left:{LX + 70}px;width:300px;top:900px;height:200px;border-radius:24px;background:#1b2340;border:6px solid #fff;text-align:center;font:900 54px Montserrat;color:#fff;line-height:188px">HMRC 🏛️</div>')
    if st == "secret":
        stamp = (f'<div id="{P("lock")}" style="position:absolute;left:{GX + GW / 2 - 70:.0f}px;top:{GY + _band_y(5) + rh / 2 - 70:.0f}px;width:140px;height:140px;font:110px serif;line-height:140px;text-align:center">🔒</div>'
                 f'<div id="{P("sec")}" style="position:absolute;left:{LX + 40}px;width:300px;top:{GY + _band_y(5) + 58:.0f}px;text-align:left"><span style="display:inline-block;padding:6px 18px;border:6px solid #ff3b4e;border-radius:12px;background:#fff;transform:rotate(-8deg);font:900 46px Montserrat;color:#ff3b4e">SECRET</span></div>')
    out = glass + labels + price + stamp
    js = (f'tl.to("#{P("gl")}", {{rotation: 1.5, y: -8, duration: 1.1, yoyo: true, repeat: {int(cx.dur / 1.1)}, ease: "sine.inOut"}}, 0);'
          + "".join(f'tl.fromTo("#{P(f"bb{k}")}", {{y: 0, opacity: .9}}, {{y: -{GH - 120}, opacity: 0, duration: {_rnd(k, 1.0, 1.6):.2f}, ease: "sine.in", repeat: {int(cx.dur / 1.0)}}}, {k * .2:.2f});' for k in range(7)))
    cues = []
    if st == "pour":
        pr = b.get("pour", 1.7)
        js += (f'tl.fromTo("#{P("liq")}", {{scaleY: .25}}, {{scaleY: 1, duration: {pr}, ease: "power1.out"}}, 0);'
               f'tl.fromTo("#{P("cap")}", {{y: {GH * .75 - FOAM:.0f}}}, {{y: 0, duration: {pr}, ease: "power1.out"}}, 0);'
               f'tl.fromTo("#{P("foam")}", {{y: 0}}, {{y: 0, duration: .1}}, 0);'
               f'tl.fromTo("#{P("str")}", {{scaleY: 1}}, {{scaleY: 0, duration: .25}}, {pr:.2f});'
               f'tl.fromTo("#{P("cap")}", {{scaleX: 1, scaleY: 1}}, {{scaleX: 1.08, scaleY: 1.25, duration: .25, yoyo: true, repeat: {int(cx.dur / .25)}, ease: "sine.inOut"}}, {pr:.2f});'
               + "".join(f'tl.fromTo("#{P(f"sp{k}")}", {{x: 0, y: 0, opacity: 1}}, {{x: {_rnd(k, -160, 160):.0f}, y: {_rnd(k + 1, -200, -60):.0f}, opacity: 0, duration: .5, ease: "power2.out", repeat: {int(pr / .5)}}}, {k * .06:.2f});' for k in range(8))
               + f'tl.fromTo("#{P("pr")}", {{scale: 1.25, rotation: -10}}, {{scale: 1, rotation: -4, duration: .35, ease: "back.out(2)"}}, 0);'
               f'tl.to("#{P("pr")}", {{rotation: 4, duration: .55, yoyo: true, repeat: {int(cx.dur / .55)}, ease: "sine.inOut"}}, .4);'
               + shake(cx, .4, 8))
        cues = [(0.0, "whoosh"), (.4, "stamp")]
    elif st in ("vat", "duty"):
        cid = st
        js += (f'tl.fromTo("#{P("t" + cid)}", {{opacity: 0}}, {{opacity: 1, duration: .25}}, {t1:.2f});'
               f'tl.fromTo("#{P("b" + cid)}", {{scaleX: 1}}, {{scaleX: 1.08, duration: .15, yoyo: true, repeat: 3}}, {t1:.2f});'
               f'tl.fromTo("#{P("l" + cid)}", {{opacity: 0, x: 300}}, {{opacity: 1, x: 0, duration: .35, ease: "back.out(1.8)"}}, {t1 + .1:.2f});'
               + shake(cx, t1 + .1, 10))
        cues = [(t1, "stamp")]
    elif st == "drain":
        js += (f'tl.to(["#{P("lvat")}", "#{P("lduty")}"], {{opacity: 0, x: 200, duration: .3}}, {t1:.2f});'
               f'tl.set(["#{P("tax")}", "#{P("hm")}"], {{opacity: 0}}, 0);'
               f'tl.fromTo("#{P("hm")}", {{opacity: 0, y: 200}}, {{opacity: 1, y: 0, duration: .35, ease: "back.out(1.6)"}}, .1);'
               f'tl.fromTo(["#{P("bvat")}", "#{P("bduty")}"], {{scaleY: 1}}, {{scaleY: 0, duration: .8, ease: "power2.in", stagger: .1}}, {t1:.2f});'
               f'tl.fromTo("#{P("foam")}", {{y: 0}}, {{y: {_band_y(2) - FOAM:.0f}, duration: .9, ease: "power2.in"}}, {t1:.2f});'
               f'tl.fromTo("#{P("cap")}", {{y: 0}}, {{y: {_band_y(2) - FOAM:.0f}, duration: .9, ease: "power2.in"}}, {t1:.2f});'
               f'tl.fromTo("#{P("tax")}", {{opacity: 0, scale: 2.2}}, {{opacity: 1, scale: 1, duration: .3, ease: "back.out(2)"}}, {t1 + .9:.2f});'
               f'tl.fromTo("#{P("hm")}", {{scale: 1}}, {{scale: 1.15, duration: .15, yoyo: true, repeat: 3}}, {t1 + .9:.2f});'
               + shake(cx, t1 + .9, 14))
        cues = [(t1, "whoosh"), (t1 + .9, "stamp")]
    elif st == "split":
        for k in range(4):
            tk = T(cx, {"w": b["words"][k]}, "w", t1 + k * .5)
            js += (f'tl.fromTo("#{P(f"tr{k}")}", {{opacity: 0}}, {{opacity: 1, duration: .25}}, {tk:.2f});'
                   f'tl.fromTo("#{P(f"lr{k}")}", {{opacity: 0, x: 300}}, {{opacity: 1, x: 0, duration: .3, ease: "back.out(1.8)"}}, {tk:.2f});')
            cues.append((tk, "pop"))
        js = js.replace(f'tl.set("#{P("x")}"', "")
        js = js.replace("opacity:1;border-top", "opacity:0;border-top")
    elif st == "secret":
        js += (f'tl.to(["#{P("lr0")}", "#{P("lr1")}", "#{P("lr2")}"], {{opacity: .3, duration: .3}}, {t1:.2f});'
               f'tl.to("#{P("lr3v")}", {{opacity: 0, duration: .15}}, {T(cx, b, "w_sec", t1 + .8) - .1:.2f});'
               f'tl.set(["#{P("lock")}", "#{P("sec")}"], {{opacity: 0}}, 0);'
               f'tl.fromTo("#{P("lock")}", {{opacity: 0, y: -600, rotation: -40}}, {{opacity: 1, y: 0, rotation: 0, duration: .45, ease: "bounce.out"}}, {t1:.2f});'
               f'tl.fromTo("#{P("sec")}", {{opacity: 0, scale: 2.2}}, {{opacity: 1, scale: 1, duration: .3, ease: "back.out(2)"}}, {T(cx, b, "w_sec", t1 + .8):.2f});'
               f'tl.fromTo("#{P("tr3")}", {{opacity: 1}}, {{opacity: .55, duration: .3, yoyo: true, repeat: {int(cx.dur / .3)}}}, {t1:.2f});'
               + shake(cx, T(cx, b, "w_sec", t1 + .8), 12))
        cues = [(t1 + .4, "thud"), (T(cx, b, "w_sec", t1 + .8), "stamp")]
    if st == "pour":  # hook: no entrance zoom, frame 0 must already read as the thumbnail
        return _scene2(cx, b, P, bg(P, b.get("theme", "red")), _stage(P, out), js, cues)
    return _scene(cx, b, P, b.get("theme", "red"), out, js, cues, soft=True)



def art_v_pintflow(cx, b, P):
    """ONE continuous shot: the pint pours from frame 0, then each slice of it lights up in its colour on its word and its
    label slides in on the right with a leader line and a counting price. parts=[(name, value, pence, colour, word)]."""
    parts = b["parts"]
    tot = sum(p[2] for p in parts)
    gx, gy, gw, gh, foam = 110, 600, 460, 690, 60
    liq = gh - foam
    clip = "clip-path:polygon(0 0,100% 0,87% 100%,13% 100%)"
    ys, y = [], foam
    for p_ in parts:
        h = liq * p_[2] / tot
        ys.append((y, h)); y += h
    bands = "".join(f'<div style="position:absolute;left:0;right:0;top:{y0:.1f}px;height:{h + 1:.1f}px;background:linear-gradient(180deg,#f6b23a,#d98418)">'
                    f'<div id="{P(f"t{k}")}" style="position:absolute;inset:0;background:{parts[k][3]};border-top:3px solid rgba(255,255,255,.55)"></div></div>'
                    for k, (y0, h) in enumerate(ys))
    glass = (f'<div id="{P("gl")}" style="position:absolute;left:{gx}px;top:{gy}px;width:{gw}px;height:{gh}px">'
             f'<div style="position:absolute;inset:0;{clip};background:rgba(255,255,255,.2)"></div>'
             f'<div style="position:absolute;inset:0;{clip};overflow:hidden"><div id="{P("liq")}" style="position:absolute;inset:0;transform-origin:50% 100%">{bands}'
             f'<div style="position:absolute;left:0;right:0;top:0;height:{foam + 4}px;background:#fff8e8"></div>'
             + "".join(f'<div id="{P(f"bb{k}")}" style="position:absolute;left:{_rnd(k, 80, 360):.0f}px;top:{gh - 30}px;width:{_rnd(k, 10, 18):.0f}px;height:{_rnd(k, 10, 18):.0f}px;border-radius:50%;background:rgba(255,255,255,.7)"></div>' for k in range(7))
             + f'</div></div><div style="position:absolute;inset:0;{clip};background:linear-gradient(90deg,rgba(255,255,255,.35),transparent 28%,transparent 72%,rgba(255,255,255,.18))"></div>'
             f'<div id="{P("cap")}" style="position:absolute;left:-16px;right:-16px;top:-34px;height:70px;border-radius:35px;background:#fff8e8"></div></div>'
             f'<div id="{P("tap")}" style="position:absolute;left:{gx + 150}px;top:{gy - 250}px;width:160px;height:100px;border-radius:24px;background:linear-gradient(180deg,#c9ced8,#7a8294);border:6px solid {INK}"></div>'
             f'<div id="{P("str")}" style="position:absolute;left:{gx + 215}px;top:{gy - 160}px;width:30px;height:420px;border-radius:15px;background:linear-gradient(180deg,#f6b23a,#e09422);transform-origin:50% 0"></div>')
    # right column: price sticker first, then the labels in fixed slots with leader lines to their band
    LX, slot0, sh = 615, 610, 112
    price = (f'<div id="{P("pr")}" style="position:absolute;left:{LX - 35}px;width:440px;top:680px;text-align:center"><div style="font:900 130px Montserrat;color:{GOLD};{SH}">£6.80</div>'
             f'<div style="font:900 54px Montserrat;line-height:1.05;color:#fff;{SH}">WHERE DOES<br>IT GO?</div></div>')
    note = f'<div id="{P("note")}" style="position:absolute;left:{LX}px;top:{slot0 - 44}px;font:800 24px Montserrat;letter-spacing:.14em;color:rgba(255,255,255,.75)">ROUGH FIGURES</div>'
    labs, lines = "", ""
    for k, (name, val, pen, col, w) in enumerate(parts):
        sy = slot0 + k * sh
        by = gy + ys[k][0] + ys[k][1] / 2
        bx = gx + gw * (1 - .13 * (ys[k][0] + ys[k][1] / 2) / gh) - 30
        lines += (f'<svg style="position:absolute;left:0;top:0;width:1080px;height:1920px;overflow:visible"><path id="{P(f"ln{k}")}" d="M{bx:.0f} {by:.0f} L{LX - 14} {sy + 46}" '
                  f'stroke="{col}" stroke-width="5" stroke-linecap="round" fill="none" stroke-dasharray="400" stroke-dashoffset="400"/>'
                  f'<circle id="{P(f"dt{k}")}" cx="{bx:.0f}" cy="{by:.0f}" r="9" fill="#fff" stroke="{col}" stroke-width="4"/></svg>')
        labs += (f'<div id="{P(f"l{k}")}" style="position:absolute;left:{LX}px;width:370px;top:{sy}px;height:{sh - 10}px;border-radius:20px;background:rgba(0,0,0,.28);border-left:10px solid {col};padding:8px 18px;box-sizing:border-box">'
                 f'<div style="font:900 30px Montserrat;color:#fff;letter-spacing:.06em">{name}</div>'
                 f'<div id="{P(f"v{k}")}" style="font:900 52px Montserrat;color:{col};line-height:1.05;{SH}">{val}</div></div>')
    out = glass + lines + labs + price + note
    pr = b.get("pour", 1.8)
    js = (f'tl.fromTo("#{P("liq")}", {{scaleY: .22}}, {{scaleY: 1, duration: {pr}, ease: "power1.out"}}, 0);'
          f'tl.fromTo("#{P("cap")}", {{y: {gh * .78 - foam:.0f}}}, {{y: 0, duration: {pr}, ease: "power1.out"}}, 0);'
          f'tl.fromTo("#{P("str")}", {{scaleY: 1}}, {{scaleY: 0, duration: .25}}, {pr:.2f});'
          f'tl.to(["#{P("tap")}", "#{P("str")}"], {{y: -320, opacity: 0, duration: .4, ease: "power2.in"}}, {pr + .2:.2f});'
          f'tl.fromTo("#{P("cap")}", {{scaleX: 1, scaleY: 1}}, {{scaleX: 1.06, scaleY: 1.2, duration: .3, yoyo: true, repeat: {int(cx.dur / .3)}, ease: "sine.inOut"}}, {pr:.2f});'
          f'tl.to("#{P("gl")}", {{rotation: 1.2, y: -6, duration: 1.2, yoyo: true, repeat: {int(cx.dur / 1.2)}, ease: "sine.inOut"}}, 0);'
          + "".join(f'tl.fromTo("#{P(f"bb{k}")}", {{y: 0, opacity: .9}}, {{y: -{gh - 120}, opacity: 0, duration: {_rnd(k, 1.0, 1.6):.2f}, ease: "sine.in", repeat: {int(cx.dur / 1.0)}}}, {k * .2:.2f});' for k in range(7))
          + f'tl.fromTo("#{P("pr")}", {{scale: 1.2, rotation: -8}}, {{scale: 1, rotation: -3, duration: .35, ease: "back.out(2)"}}, 0);'
          f'tl.to("#{P("pr")}", {{rotation: 3, duration: .55, yoyo: true, repeat: 3, ease: "sine.inOut"}}, .35);'
          + f'tl.set("#{P("note")}", {{opacity: 0}}, 0);')
    cues = [(0.0, "whoosh"), (.3, "stamp")]
    t_first = None
    for k, (name, val, pen, col, w) in enumerate(parts):
        t = T(cx, {"w": w}, "w", 1.5 + k * 1.2)
        if t_first is None:
            t_first = t
            js += (f'tl.to("#{P("pr")}", {{opacity: 0, scale: .5, x: 200, duration: .3, ease: "power2.in"}}, {t - .3:.2f});'
                   f'tl.to("#{P("note")}", {{opacity: 1, duration: .3}}, {t:.2f});')
        js += (f'tl.set("#{P(f"t{k}")}", {{opacity: 0}}, 0);tl.set("#{P(f"l{k}")}", {{opacity: 0}}, 0);tl.set("#{P(f"dt{k}")}", {{opacity: 0}}, 0);'
               f'tl.to("#{P(f"t{k}")}", {{opacity: 1, duration: .25}}, {t:.2f});'
               f'tl.fromTo("#{P(f"t{k}")}", {{filter: "brightness(1.8)"}}, {{filter: "brightness(1)", duration: .5}}, {t:.2f});'
               f'tl.to("#{P(f"dt{k}")}", {{opacity: 1, duration: .1}}, {t:.2f});'
               f'tl.to("#{P(f"ln{k}")}", {{strokeDashoffset: 0, duration: .25, ease: "power2.out"}}, {t:.2f});'
               f'tl.fromTo("#{P(f"l{k}")}", {{opacity: 0, x: 260}}, {{opacity: 1, x: 0, duration: .32, ease: "back.out(1.8)"}}, {t + .12:.2f});'
               f'tl.fromTo("#{P(f"v{k}")}", {{scale: 1.5}}, {{scale: 1, duration: .3, ease: "back.out(2.5)", transformOrigin: "0 50%"}}, {t + .2:.2f});'
               f'tl.fromTo("#{P("gl")}", {{x: 0}}, {{x: 8, duration: .05, yoyo: true, repeat: 3}}, {t:.2f});')
        cues.append((t, "pop" if k % 2 else "coin"))
    te = T(cx, b, "w_end", cx.dur - 2)
    js += (f'tl.to([' + ",".join(f'"#{P(f"l{k}")}"' for k in range(len(parts))) + f'], {{scale: 1.04, duration: .18, yoyo: true, repeat: 1, stagger: .07}}, {te:.2f});'
           + shake(cx, te, 8))
    cues.append((te, "boom"))
    return _scene2(cx, b, P, bg(P, b.get("theme", "red")), _stage(P, out), js, cues)



def art_v_pintdrain(cx, b, P):
    """#32 v3, ONE continuous shot on the night stadium. Full pint at frame 0 under a standing question ("WHO TAKES THE MOST?").
    Each slice physically flies out of the glass into its card (level + LEFT counter drop on the same beat); twist swaps the
    question for the answer; the pint refills at the end so the last frame loops into the first.
    parts=[(name, sub, value_text, colour, pence, word)], twist=(text, word), refill=word."""
    from paycheck import world
    parts = b["parts"]
    full = sum(p_[4] for p_ in parts)
    jl, jt, jw, jh = 110, 520, 380, 640
    lvl = lambda p_: max(p_, 0) / full * (jh - 30)
    clip = "clip-path:polygon(0 0,100% 0,86% 100%,14% 100%)"
    CL, CT, CH, CG = 520, 530, 92, 104
    bubbles = "".join(f'<div id="{P(f"bb{k}")}" style="position:absolute;left:{_rnd(k, 40, jw - 60):.0f}px;bottom:10px;width:{_rnd(k, 10, 18):.0f}px;height:{_rnd(k, 10, 18):.0f}px;border-radius:50%;background:rgba(255,255,255,.65)"></div>' for k in range(8))
    glass = (f'<div id="{P("gw")}" style="position:absolute;inset:0;transform-origin:{jl + jw / 2:.0f}px {jt + jh:.0f}px">'
             f'<div style="position:absolute;left:{jl}px;top:{jt}px;width:{jw}px;height:{jh}px;{clip};background:rgba(255,255,255,.10);overflow:hidden">'
             f'<div id="{P("liq")}" style="position:absolute;left:0;right:0;bottom:0;height:{lvl(full):.0f}px;background:linear-gradient(180deg,#ffd76a,#e8a92a 55%,#c98612);overflow:hidden">'
             f'<div id="{P("foam")}" style="position:absolute;left:-10px;right:-10px;top:0;height:30px;background:#fff8e8;border-radius:0 0 14px 14px;transform-origin:50% 0"></div>'
             + "".join(f'<div style="position:absolute;left:{x}px;bottom:{y}px;font:900 {sz}px Montserrat;color:rgba(150,90,0,.3)">£</div>' for x, y, sz in ((60, 40, 70), (200, 120, 60), (110, 260, 80), (230, 360, 64), (80, 470, 58)))
             + bubbles + '</div>'
             f'<div style="position:absolute;left:34px;top:0;width:26px;height:100%;background:linear-gradient(90deg,rgba(255,255,255,.28),rgba(255,255,255,0))"></div></div>'
             f'<svg style="position:absolute;left:{jl - 8}px;top:{jt - 8}px;overflow:visible" width="{jw + 16}" height="{jh + 16}">'
             f'<path d="M8 8 L{jw + 8} 8 L{jw * .86 + 8:.0f} {jh + 8} L{jw * .14 + 8:.0f} {jh + 8} Z" fill="none" stroke="rgba(220,235,255,.92)" stroke-width="10" stroke-linejoin="round"/>'
             f'<path d="M{jw * .14 + 8:.0f} {jh + 8} L{jw * .86 + 8:.0f} {jh + 8}" stroke="rgba(220,235,255,.92)" stroke-width="22" stroke-linecap="round"/></svg></div>'
             f'<div id="{P("pour")}" style="position:absolute;left:{jl + jw / 2 - 14:.0f}px;top:{jt - 40}px;width:28px;height:{jh - 40}px;border-radius:14px;background:linear-gradient(180deg,#ffd76a,#e8a92a);transform-origin:50% 0"></div>')
    hook = (f'<div id="{P("hk")}" style="position:absolute;left:0;right:0;top:250px;text-align:center;font:900 64px Montserrat;color:#fff;{SH}">{b.get("hook", "WHO TAKES THE MOST?")}</div>'
            f'<div id="{P("ans")}" style="position:absolute;left:0;right:0;top:236px;text-align:center"><span style="display:inline-block;padding:8px 28px;border-radius:18px;background:#c8102e;'
            f'font:900 62px Montserrat;color:#fff;box-shadow:0 14px 40px rgba(0,0,0,.5)">{b["twist"][0]}</span></div>'
            f'<div style="position:absolute;left:0;right:0;top:340px;text-align:center;font:800 24px Montserrat;letter-spacing:.3em;color:rgba(255,255,255,.7)">ROUGH FIGURES</div>')
    pill = (f'<div style="position:absolute;left:{jl}px;width:{jw}px;top:412px;text-align:center"><span id="{P("pill")}" style="display:inline-block;padding:10px 30px;border-radius:18px;background:{GOLD};'
            f'color:#1a1208;font:900 50px Montserrat;box-shadow:0 14px 40px rgba(0,0,0,.5);white-space:nowrap"><span id="{P("lp")}">YOUR PINT:</span> <span id="{P("lt")}">£6.80</span></span></div>')
    cards, flies = "", ""
    for i, (nm, sub, val, col, pen, w) in enumerate(parts):
        cards += (f'<div id="{P(f"c{i}")}" style="position:absolute;left:{CL}px;width:450px;top:{CT + i * CG}px;height:{CH}px;border-radius:18px;background:{col};box-shadow:0 10px 30px rgba(0,0,0,.45);'
                  f'display:flex;align-items:center;justify-content:space-between;padding:0 24px;box-sizing:border-box;color:#fff;transform-origin:0 50%">'
                  f'<div><div style="font:900 36px Montserrat;line-height:1.05">{nm}</div><div style="font:800 22px Montserrat;letter-spacing:.06em;opacity:.9">{sub}</div></div>'
                  f'<div style="font:900 52px Montserrat">{val}</div></div>')
        flies += f'<div id="{P(f"f{i}")}" style="position:absolute;left:{jl + 40}px;width:{jw - 80}px;border-radius:12px;background:linear-gradient(180deg,#ffd76a,#e8a92a);box-shadow:0 0 0 4px {col}"></div>'
    fmt = 'const f = (v) => { v = Math.round(v); return v >= 100 ? "\\u00a3" + (v / 100).toFixed(2) : v + "p"; };'

    def counter(t, a, z, d):
        return (f'(function(){{ const o = {{v: {a}}}, el = document.querySelector("#{P("lt")}"); {fmt} tl.fromTo(o, {{v: {a}}}, {{v: {z}, duration: {d}, ease: "power2.out", immediateRender: false, '
                f'onUpdate: () => {{ el.textContent = f(o.v); }}, onComplete: () => {{ el.textContent = f({z}); }} }}, {t:.2f}); }})();')
    js = (f'tl.fromTo("#{P("liq")}", {{height: {lvl(full * .82):.0f}}}, {{height: {lvl(full):.0f}, duration: .7, ease: "power1.out"}}, 0);'
          f'tl.fromTo("#{P("pour")}", {{scaleY: 1}}, {{scaleY: 0, duration: .25, ease: "power2.in"}}, .7);'
          + counter(0, int(full * .82), full, .7)
          + f'tl.fromTo("#{P("gw")}", {{rotation: -1.2}}, {{rotation: 1.2, duration: 1.5, yoyo: true, repeat: {int(cx.dur / 1.5)}, ease: "sine.inOut"}}, 0);'
          f'tl.fromTo("#{P("foam")}", {{scaleY: 1}}, {{scaleY: 1.35, duration: .45, yoyo: true, repeat: {int(cx.dur / .45)}, ease: "sine.inOut"}}, 0);'
          + "".join(f'tl.fromTo("#{P(f"bb{k}")}", {{y: 0, opacity: .9}}, {{y: -560, opacity: 0, duration: {_rnd(k, 1.2, 1.9):.2f}, ease: "sine.in", repeat: {int(cx.dur / 1.2)}}}, {k * .2:.2f});' for k in range(8))
          + f'tl.fromTo("#{P("hk")}", {{scale: 1.15}}, {{scale: 1, duration: .3, ease: "back.out(2)"}}, 0);'
          f'tl.to("#{P("hk")}", {{scale: 1.04, duration: .6, yoyo: true, repeat: __HKREP__, ease: "sine.inOut"}}, .3);'
          f'tl.set("#{P("ans")}", {{opacity: 0}}, 0);')
    cues = [(0.0, "whoosh"), (.05, "stamp")]
    cur = full
    for i, (nm, sub, val, col, pen, w) in enumerate(parts):
        t = T(cx, {"w": w}, "w", 2 + i * 1.5)
        a, z = cur, cur - pen
        ytop, hgt = jt + jh - 15 - lvl(a), lvl(a) - lvl(z)
        fx, fy = CL - (jl + 40), (CT + i * CG + CH / 2) - (ytop + hgt / 2)
        if i == 0:
            js += f'tl.set("#{P("lp")}", {{textContent: "LEFT:"}}, {t:.2f});'
        js += (f'tl.set("#{P(f"f{i}")}", {{top: {ytop:.0f}, height: {max(hgt, 14):.0f}, opacity: 0}}, 0);'
               f'tl.set("#{P(f"c{i}")}", {{opacity: 0}}, 0);'
               f'tl.to("#{P(f"f{i}")}", {{opacity: 1, duration: .05}}, {t:.2f});'
               f'tl.to("#{P(f"f{i}")}", {{x: {fx:.0f}, y: {fy:.0f}, scaleX: 1.5, scaleY: {CH / max(hgt, 14):.2f}, rotation: 6, duration: .45, ease: "power3.in"}}, {t + .05:.2f});'
               f'tl.to("#{P(f"f{i}")}", {{opacity: 0, duration: .08}}, {t + .5:.2f});'
               f'tl.to("#{P("liq")}", {{height: {lvl(z):.0f}, duration: .35, ease: "power2.out"}}, {t + .05:.2f});'
               + counter(t + .05, a, z, .45)
               + f'tl.fromTo("#{P(f"c{i}")}", {{opacity: 0, scaleX: .2}}, {{opacity: 1, scaleX: 1, duration: .32, ease: "back.out(2.2)"}}, {t + .48:.2f});'
               f'tl.fromTo("#{P("pill")}", {{scale: 1.2}}, {{scale: 1, duration: .3, ease: "back.out(2)"}}, {t + .5:.2f});'
               + shake(cx, t + .5, 6))
        cues += [(t, "whoosh"), (t + .5, "pop" if i % 2 else "coin")]
        cur = z
    tw = T(cx, {"w": b["twist"][1]}, "w", cx.dur - 4)
    js = js.replace("__HKREP__", str(max(1, int((tw - .5) / .6) - 1)))
    tax_ids = [f'"#{P(f"c{i}")}"' for i, p_ in enumerate(parts) if p_[0] in ("VAT", "BEER DUTY")]
    rest_ids = [f'"#{P(f"c{i}")}"' for i, p_ in enumerate(parts) if p_[0] not in ("VAT", "BEER DUTY")]
    js += (f'tl.to("#{P("hk")}", {{opacity: 0, scale: .6, duration: .2}}, {tw - .1:.2f});'
           f'tl.fromTo("#{P("ans")}", {{opacity: 0, scale: 2.2, rotation: -6}}, {{opacity: 1, scale: 1, rotation: -2, duration: .3, ease: "back.out(2)"}}, {tw:.2f});'
           f'tl.to([{",".join(rest_ids)}], {{opacity: .35, duration: .3}}, {tw:.2f});'
           f'tl.fromTo([{",".join(tax_ids)}], {{x: 0}}, {{x: -14, duration: .12, yoyo: true, repeat: 5}}, {tw:.2f});'
           + shake(cx, tw + .05, 14))
    cues.append((tw, "stamp"))
    if b.get("refill"):
        tr = T(cx, {"w": b["refill"]}, "w", cx.dur - 1.6)
        js += (f'tl.set("#{P("lp")}", {{textContent: "YOUR PINT:"}}, {tr:.2f});'
               f'tl.fromTo("#{P("pour")}", {{scaleY: 0}}, {{scaleY: 1, duration: .2, immediateRender: false}}, {tr:.2f});'
               f'tl.to("#{P("pour")}", {{scaleY: 0, duration: .25}}, {tr + 1.4:.2f});'
               f'tl.to("#{P("liq")}", {{height: {lvl(full):.0f}, duration: 1.3, ease: "power1.inOut"}}, {tr + .1:.2f});'
               + counter(tr + .1, 0, full, 1.3)
               + f'tl.to([{",".join(rest_ids)}], {{opacity: 1, duration: .3}}, {tr:.2f});')
        cues.append((tr, "riser"))
    out = glass + flies + hook + pill + cards
    return _scene2(cx, b, P, world(P, "night", stadium=True, pitch=True), _stage(P, out), js, cues)



def art_v_race(cx, b, P):
    """#31 v3, ONE continuous shot on the night stadium. A REAL-TIME counter 'HAALAND SINCE YOU HIT PLAY' ticks at his pay rate
    (rate pence/sec) from frame 0 and a bar 'YOUR HOUR AT WORK' fills at the same rate (hour_p pence) -> stamps DONE when he passes it.
    Haaland sprints on the left; on each cue a £ note flies from him into a stat card stacking on the right.
    cards=[(big, sub, colour, word)], cta=(text, word)."""
    from paycheck import world
    rate, hour = b.get("rate", 86.8), b.get("hour_p", 1795)
    t_done = hour / rate
    BL, BT, BW = 100, 430, 880
    top = (f'<div style="position:absolute;left:0;right:0;top:150px;text-align:center;font:900 30px Montserrat;letter-spacing:.16em;color:rgba(255,255,255,.85)">HAALAND SINCE YOU HIT PLAY</div>'
           f'<div style="position:absolute;left:0;right:0;top:192px;text-align:center"><span id="{P("cnt")}" style="display:inline-block;font:900 132px Montserrat;color:{GOLD};{SH}">£0.00</span></div>'
           f'<div style="position:absolute;left:{BL}px;width:{BW}px;top:{BT - 46}px;display:flex;justify-content:space-between;font:900 30px Montserrat;color:#fff">'
           f'<span>YOUR HOUR AT WORK</span><span style="color:rgba(255,255,255,.75)">£{hour / 100:.0f} · £35K JOB</span></div>'
           f'<div style="position:absolute;left:{BL}px;width:{BW}px;top:{BT}px;height:54px;border-radius:27px;background:rgba(255,255,255,.12);border:4px solid rgba(255,255,255,.5);overflow:hidden">'
           f'<div id="{P("bar")}" style="height:100%;width:0;background:linear-gradient(90deg,#4f9fd8,#6cabdd)"></div></div>'
           f'<div id="{P("done")}" style="position:absolute;left:{BL + BW / 2 - 200:.0f}px;width:400px;top:{BT - 2}px;text-align:center"><span style="display:inline-block;padding:2px 24px;border-radius:14px;'
           f'background:#2a9d4b;border:4px solid #fff;font:900 40px Montserrat;color:#fff;white-space:nowrap;box-shadow:0 10px 30px rgba(0,0,0,.5);transform:rotate(-2deg)">HE PASSED IT ✓</span></div>')
    lines = "" and "".join(f'<div id="{P(f"sl{k}")}" style="position:absolute;left:0;top:{_rnd(k + 70, 900, 1220):.0f}px;width:{_rnd(k, 120, 260):.0f}px;height:7px;border-radius:4px;background:rgba(255,255,255,.3)"></div>' for k in range(6))
    body = striker(P, 0, 0, .8)
    i0, i1 = body.index('<rect x="116" y="250"'), body.index('<rect x="66" y="236"')
    body = body[:i0] + f'<g id="{P("kl")}" style="transform-origin:131px 256px">' + body[i0:i1] + '</g>' + body[i1:]
    ball = (f'<div id="{P("ball")}" style="position:absolute;left:292px;top:1080px;width:64px;height:64px">'
            '<svg viewBox="0 0 64 64" width="64" height="64"><circle cx="32" cy="32" r="30" fill="#fff" stroke="#1a1a1a" stroke-width="3"/>'
            '<polygon points="32,20 43,28 39,41 25,41 21,28" fill="#1a1a1a"/>'
            '<path d="M32 20 L32 3 M43 28 L59 23 M39 41 L49 56 M25 41 L15 56 M21 28 L5 23" stroke="#1a1a1a" stroke-width="3"/></svg></div>')
    hero = (f'<div style="position:absolute;left:60px;top:1196px;width:300px;height:44px;border-radius:50%;background:rgba(0,0,0,.45)"></div>'
            f'<div id="{P("bs")}" style="position:absolute;left:290px;top:1150px;width:70px;height:18px;border-radius:50%;background:rgba(0,0,0,.4)"></div>'
            f'<div id="{P("h")}" style="position:absolute;left:70px;top:740px;transform-origin:50% 100%">{body}</div>' + ball)
    CL, CT, CH, CG, CW = 450, 560, 104, 122, 560
    cards, flies = "", ""
    for i, (big, sub, col, w) in enumerate(b["cards"]):
        cards += (f'<div id="{P(f"c{i}")}" style="position:absolute;left:{CL}px;width:{CW}px;top:{CT + i * CG}px;height:{CH}px;border-radius:18px;background:{col};box-shadow:0 10px 30px rgba(0,0,0,.45);'
                  f'display:flex;align-items:center;gap:22px;padding:0 26px;box-sizing:border-box;color:#fff;transform-origin:0 50%">'
                  f'<div style="font:900 56px Montserrat;white-space:nowrap">{big}</div><div style="font:800 24px Montserrat;letter-spacing:.04em;line-height:1.15">{sub}</div></div>')
        flies += f'<div id="{P(f"f{i}")}" style="position:absolute;left:200px;top:700px;transform:scale(.6)">{_note("£52", "#4f9fd8", 200)}</div>'
    cta = ""
    if b.get("cta"):
        cta = (f'<div id="{P("cta")}" style="position:absolute;left:{CL}px;width:{CW}px;top:1040px;text-align:center"><span style="display:inline-block;padding:12px 26px;border-radius:20px;background:{GOLD};'
               f'font:900 36px Montserrat;white-space:nowrap;color:#1a1208;box-shadow:0 14px 40px rgba(0,0,0,.5)">{b["cta"][0]}</span></div>')
    js = (f'(function(){{ const o = {{v: 0}}, el = document.querySelector("#{P("cnt")}"); tl.fromTo(o, {{v: 0}}, {{v: {rate * cx.dur:.1f}, duration: {cx.dur:.2f}, ease: "none", '
          f'onUpdate: () => {{ const v = o.v; el.textContent = v >= 100 ? "\\u00a3" + (v / 100).toFixed(2) : Math.floor(v) + "p"; }} }}, 0); }})();'
          f'tl.fromTo("#{P("cnt")}", {{scale: 1}}, {{scale: 1.06, duration: .5, yoyo: true, repeat: {int(cx.dur / .5)}, ease: "sine.inOut"}}, 0);'
          f'tl.fromTo("#{P("bar")}", {{width: 0}}, {{width: {BW * min(1, cx.dur / t_done):.0f}, duration: {min(cx.dur, t_done):.2f}, ease: "none"}}, 0);'
          f'tl.fromTo("#{P("kl")}", {{rotation: -38, transformOrigin: "50% 0%"}}, {{rotation: 0, transformOrigin: "50% 0%", duration: .35, ease: "power2.out", yoyo: true, repeat: {int(cx.dur / .35)}}}, 0);'
          f'tl.fromTo("#{P("ball")}", {{y: 0}}, {{y: -230, duration: .35, ease: "power2.out", yoyo: true, repeat: {int(cx.dur / .35)}}}, 0);'
          f'tl.fromTo("#{P("ball")}", {{rotation: 0}}, {{rotation: {int(cx.dur / .7) * 360}, duration: {cx.dur:.2f}, ease: "none"}}, 0);'
          f'tl.fromTo("#{P("bs")}", {{scale: 1, opacity: .9}}, {{scale: .5, opacity: .3, duration: .35, ease: "power2.out", yoyo: true, repeat: {int(cx.dur / .35)}}}, 0);'
          f'tl.fromTo("#{P("h")}", {{y: 0, rotation: -2}}, {{y: -6, rotation: 2, duration: .35, ease: "sine.inOut", yoyo: true, repeat: {int(cx.dur / .35)}}}, 0);'
          + f'tl.set("#{P("done")}", {{opacity: 0}}, 0);')
    cues = [(0.0, "riser")]
    if t_done < cx.dur:
        js += (f'tl.fromTo("#{P("done")}", {{opacity: 0, scale: 2.2}}, {{opacity: 1, scale: 1, duration: .28, ease: "back.out(2)"}}, {t_done:.2f});'
               f'tl.to("#{P("bar")}", {{background: "linear-gradient(90deg,#2a9d4b,#35c065)", duration: .2}}, {t_done:.2f});' + shake(cx, t_done + .05, 12))
        cues.append((t_done, "stamp"))
    for i, (big, sub, col, w) in enumerate(b["cards"]):
        t = T(cx, {"w": w}, "w", 2 + i * 2)
        fx, fy = CL + 120 - 200, CT + i * CG + 10 - 700
        js += (f'tl.set("#{P(f"f{i}")}", {{opacity: 0}}, 0);tl.set("#{P(f"c{i}")}", {{opacity: 0}}, 0);'
               f'tl.fromTo("#{P(f"f{i}")}", {{opacity: 1, x: 0, y: 0, rotation: -20, scale: .6}}, {{x: {fx}, y: {fy}, rotation: 340, scale: 1, duration: .45, ease: "power2.in", immediateRender: false}}, {t:.2f});'
               f'tl.to("#{P(f"f{i}")}", {{opacity: 0, duration: .06}}, {t + .45:.2f});'
               f'tl.fromTo("#{P(f"c{i}")}", {{opacity: 0, scaleX: .2}}, {{opacity: 1, scaleX: 1, duration: .32, ease: "back.out(2.2)"}}, {t + .42:.2f});'
               + shake(cx, t + .45, 6))
        cues += [(t, "whoosh"), (t + .45, "coin")]
    if cta:
        tc = T(cx, {"w": b["cta"][1]}, "w", cx.dur - 3)
        js += (f'tl.set("#{P("cta")}", {{opacity: 0}}, 0);tl.fromTo("#{P("cta")}", {{opacity: 0, y: 60, scale: .8}}, {{opacity: 1, y: 0, scale: 1, duration: .35, ease: "back.out(2)"}}, {tc:.2f});'
               f'tl.to("#{P("cta")}", {{scale: 1.05, duration: .4, yoyo: true, repeat: {max(1, int((cx.dur - tc) / .4) - 1)}, ease: "sine.inOut"}}, {tc + .35:.2f});')
        cues.append((tc, "pop"))
    out = hero + flies + top + cards + cta
    return _scene2(cx, b, P, world(P, "night", stadium=True, pitch=True), _stage(P, out), js, cues)


for _n in [n for n in list(globals()) if n.startswith("art_v_")]:
    globals()[_n] = _kit_wrap(globals()[_n])
