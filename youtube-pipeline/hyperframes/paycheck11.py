"""Paycheck kit, part 11: 'prime Salah in 1888' scenes.

pc_anfield: a sepia Victorian ground entrance. The ANFIELD board drops in, then an 'EVERTON F.C.' plank slams under it;
a red club card flies in and gets a 'DOESN'T EXIST YET' stamp with 'FOUNDED 1892'. The modern star (in colour) stands at the gate.
pc_offside: sepia muddy pitch, the star sprints in behind; '1', '2', '3' pop over three Victorian defenders, then a
flag shoots up and a FLAGGED stamp slams in.
"""
from scenes import shake
from paycheck import GOLD
from paycheck2 import T, _scene2
from paycheck6 import SEPIA, SHD, mud, victorian, striker, _kit_wrap

STAMP = "#c8102e"


def _stamp(P, sid, txt, top, size=70, rot=-8):
    return (f'<div id="{P(sid)}" style="position:absolute;left:0;right:0;top:{top}px;text-align:center"><span style="display:inline-block;padding:6px 28px;'
            f'border:8px solid {STAMP};border-radius:16px;font:900 {size}px Montserrat;white-space:nowrap;color:{STAMP};background:rgba(242,232,207,.92);transform:rotate({rot}deg)">{txt}</span></div>')


def _pop(P, sid, t, s0=2.2):
    return (f'tl.set("#{P(sid)}", {{opacity: 0}}, 0);tl.fromTo("#{P(sid)}", {{opacity: 0, scale: {s0}}}, {{opacity: 1, scale: 1, duration: .24, ease: "back.out(2)"}}, {t:.2f});')


def _stand(P):
    """1888 Anfield: covered wooden grandstand with a gable, open terraces either side, flat-cap crowd, pitch, posts without nets."""
    caps = []
    for row in range(4):
        y = 700 + row * 46
        for k in range(22):
            x = 150 + k * 36 + (row % 2) * 18
            sid = P(f"fc{row}_{k}")
            caps.append(f'<div id="{sid}" style="position:absolute;left:{x}px;top:{y}px;width:30px;height:44px">'
                        f'<div style="position:absolute;left:3px;top:10px;width:24px;height:24px;border-radius:50%;background:#c9a27c"></div>'
                        f'<div style="position:absolute;left:0;top:4px;width:30px;height:12px;border-radius:12px 12px 3px 3px;background:{("#3a2a1a", "#4a3a2a", "#2a2018")[(k + row) % 3]}"></div>'
                        f'<div style="position:absolute;left:1px;top:32px;width:28px;height:16px;border-radius:8px 8px 0 0;background:{("#4a3a2a", "#2e2418", "#5a4630")[(k * 2 + row) % 3]}"></div></div>')
    bank = []
    for side, x0 in (("l", -40), ("r", 950)):
        for row in range(5):
            for k in range(5):
                bank.append(f'<div style="position:absolute;left:{x0 + k * 34 + (row % 2) * 17}px;top:{820 + row * 34}px;width:26px;height:26px;border-radius:50%;background:#3a2e22"></div>')
    return ('<div style="position:absolute;inset:-60px;background:linear-gradient(180deg,#5d6670,#8a8f94 60%,#a7a49c)"></div>'
            '<div style="position:absolute;left:-60px;width:260px;top:800px;height:200px;background:#6b5a44;clip-path:polygon(0 30%,100% 0,100% 100%,0 100%)"></div>'
            '<div style="position:absolute;left:880px;width:260px;top:800px;height:200px;background:#6b5a44;clip-path:polygon(0 0,100% 30%,100% 100%,0 100%)"></div>'
            + "".join(bank)
            + '<div style="position:absolute;left:120px;width:840px;top:600px;height:60px;background:#3a2414;clip-path:polygon(4% 0,96% 0,100% 100%,0 100%)"></div>'
            '<div style="position:absolute;left:380px;width:320px;top:520px;height:100px;background:#3a2414;clip-path:polygon(50% 0,100% 100%,0 100%)"></div>'
            '<div style="position:absolute;left:130px;width:820px;top:660px;height:250px;background:repeating-linear-gradient(0deg,#6b4e34 0 44px,#5a4028 44px 46px)"></div>'
            + "".join(caps)
            + "".join(f'<div style="position:absolute;left:{x}px;top:660px;width:12px;height:250px;background:#2a1c10"></div>' for x in range(130, 960, 164))
            + '<div style="position:absolute;left:100px;width:880px;top:900px;height:24px;background:#d9ccb2;border-top:4px solid #3a2414"></div>'
            '<div style="position:absolute;left:-60px;right:-60px;top:924px;bottom:-60px;background:linear-gradient(180deg,#6f7452,#4f5a3c 40%,#4a3e2a)"></div>'
            '<div style="position:absolute;left:-60px;right:-60px;top:1000px;height:6px;background:rgba(242,236,220,.7)"></div>'
            '<div style="position:absolute;left:40px;top:930px;width:8px;height:150px;background:#f2ede2"></div><div style="position:absolute;left:250px;top:930px;width:8px;height:150px;background:#f2ede2"></div>'
            '<div style="position:absolute;left:40px;top:930px;width:218px;height:8px;background:#f2ede2"></div>')


def art_pc_anfield(cx, b, P):
    ts, tc, tx = T(cx, b, "w_sign", .2), T(cx, b, "w_lfc", cx.dur * .45), T(cx, b, "w_stamp", cx.dur * .7)
    te = T(cx, b, "w_ev", ts + .6)
    board = (f'<div id="{P("bd")}" style="position:absolute;left:300px;top:430px;width:480px;height:100px;border-radius:10px;background:#3a2414;border:8px solid #c9a46a;'
             f'text-align:center;font:900 78px Georgia,serif;letter-spacing:.08em;color:#f2e6c8;line-height:86px;box-shadow:0 16px 40px rgba(0,0,0,.55)">ANFIELD</div>')
    ev = (f'<div id="{P("ev")}" style="position:absolute;left:330px;top:606px;width:420px;height:54px;border-radius:6px;background:#f2e6c8;border:5px solid #3a2414;'
          f'text-align:center;font:900 40px Georgia,serif;color:#3a2414;line-height:46px">EVERTON F.C.</div>')
    body = f'<div id="{P("sb")}" style="position:absolute;inset:0;{SEPIA}">{_stand(P)}{board}{ev}</div>'
    hero = f'<div id="{P("h")}" style="position:absolute;left:600px;top:930px">{striker(P, 0, 0, .7)}</div>'
    q = f'<div id="{P("q")}" style="position:absolute;left:860px;top:910px;font:900 130px Montserrat;color:#fff;{SHD}">?</div>'
    card = (f'<div id="{P("cd")}" style="position:absolute;left:40px;top:1010px;width:540px;height:300px;border-radius:26px;background:linear-gradient(160deg,#d81e3a,#8e0c20);'
            f'border:6px solid #f4d36b;box-shadow:0 24px 60px rgba(0,0,0,.55);text-align:center;transform:rotate(-5deg)">'
            f'<div style="margin-top:26px;font:900 56px Montserrat;color:#fff;white-space:nowrap">LIVERPOOL F.C.</div>'
            f'<div style="position:absolute;left:0;right:0;bottom:24px;font:900 44px Montserrat;letter-spacing:.1em;color:#f4d36b">FOUNDED 1892</div></div>')
    st = (f'<div style="position:absolute;left:40px;width:540px;top:0">' + _stamp(P, "st", "DOESN'T EXIST YET", 1125, 40) + '</div>')
    js = (f'tl.fromTo("#{P("sb")}", {{scale: 1.18, y: 80}}, {{scale: 1, y: 0, duration: {min(2.0, cx.dur):.2f}, ease: "power2.out"}}, 0);'
          f'tl.fromTo("#{P("bd")}", {{y: -600}}, {{y: 0, duration: .45, ease: "bounce.out"}}, {max(0, ts - .25):.2f});'
          + _pop(P, "ev", te, 1.8) + shake(cx, te + .05, 14)
          + "".join(f'tl.fromTo("#{P(f"fc{r}_{k}")}", {{y: 0}}, {{y: -8, duration: .3, yoyo: true, repeat: {max(1, int(cx.dur / .3))}, ease: "sine.inOut"}}, {((k * 7 + r * 3) % 10) * .05:.2f});'
                    for r in range(4) for k in range(0, 22, 2))
          + f'tl.fromTo("#{P("h")}", {{x: 600}}, {{x: 0, duration: .5, ease: "power3.out"}}, .05);'
          f'tl.fromTo("#{P("h")}", {{rotation: -2}}, {{rotation: 2, duration: .4, yoyo: true, repeat: {max(1, int(cx.dur / .4))}, ease: "sine.inOut", transformOrigin: "50% 100%"}}, .6);'
          + _pop(P, "q", te + .35, 1.6)
          + f'tl.set("#{P("cd")}", {{opacity: 0}}, 0);tl.fromTo("#{P("cd")}", {{opacity: 0, x: -700, rotation: -30}}, {{opacity: 1, x: 0, rotation: -5, duration: .4, ease: "power3.out"}}, {tc:.2f});'
          + _pop(P, "st", tx) + shake(cx, tx + .04, 18))
    prob = _prob(cx, b, P)
    return _scene2(cx, b, P, "", body + hero + q + card + st + prob[0], js + prob[1], [(ts, "whoosh"), (te, "thud"), (tc, "whoosh"), (tx, "stamp")])


def _prob(cx, b, P):
    """'PROBLEM n' tag near the top (b: prob=text, w_prob)."""
    if not b.get("prob"):
        return "", ""
    t = T(cx, b, "w_prob", .05)
    h = (f'<div id="{P("pb")}" style="position:absolute;left:0;right:0;top:330px;text-align:center"><span style="display:inline-block;padding:8px 30px;border-radius:16px;'
         f'background:#e8343a;font:900 56px Montserrat;letter-spacing:.04em;color:#fff;box-shadow:0 12px 30px rgba(0,0,0,.5)">{b["prob"]}</span></div>')
    return h, _pop(P, "pb", t, 1.8)


def art_pc_warp(cx, b, P):
    """Hook, frame 0 already mid-warp: star tumbles down a time tunnel (rings, streaks), year spins from_year -> 1888;
    lands on a sepia 1888 pitch in front of a wooden stand with a flash and a splat; Victorians react; title on screen throughout."""
    tl_ = T(cx, b, "w_land", 1.3)
    tb = T(cx, b, "w_bad", cx.dur * .75)
    rings = "".join(f'<div id="{P(f"rg{k}")}" style="position:absolute;left:140px;top:560px;width:800px;height:800px;border-radius:50%;border:10px solid rgba(242,196,107,.55);'
                    f'box-shadow:0 0 40px rgba(242,196,107,.35)"></div>' for k in range(6))
    lines = "".join(f'<div id="{P(f"ln{k}")}" style="position:absolute;left:{(k * 97) % 1040}px;top:0;width:8px;height:{220 + (k * 53) % 200}px;border-radius:4px;background:rgba(255,230,190,.4)"></div>' for k in range(16))
    tunnel = f'<div id="{P("tun")}" style="position:absolute;inset:-60px;background:radial-gradient(circle at 50% 52%,#5a3e18,#140d06 45%,#05040a 75%);overflow:hidden">{rings}{lines}</div>'
    splats = "".join(f'<div id="{P(f"sp{k}")}" style="position:absolute;left:{530 + dx}px;top:{1240 + dy}px;width:{w}px;height:{w * .7:.0f}px;border-radius:50%;background:#4a3a24"></div>'
                     for k, (dx, dy, w) in enumerate([(-200, -30, 70), (-140, -80, 46), (140, -60, 60), (200, -20, 40), (-40, -110, 36), (60, -100, 50)]))
    bangs = "".join(f'<div id="{P(f"ex{k}")}" style="position:absolute;left:{x}px;top:700px;font:900 110px Montserrat;color:#fff;{SHD}">!</div>' for k, x in enumerate((150, 880)))
    old = (f'<div id="{P("old")}" style="position:absolute;inset:0;{SEPIA}"><div style="position:absolute;inset:0;transform:translateY(120px)">{_stand(P)}</div>'
           f'{victorian(P, 60, 800, .78, sid="v1")}{victorian(P, 790, 800, .78, sid="v2")}{splats}</div>')
    yr = (f'<div id="{P("yr")}" style="position:absolute;left:0;right:0;top:500px;text-align:center;font:900 200px Montserrat;color:#f2c46b;'
          f'text-shadow:0 0 10px #000,0 10px 40px rgba(0,0,0,.8)">{b.get("from_year", 2018)}</div>')
    hero = f'<div id="{P("h")}" style="position:absolute;left:412px;top:800px;width:255px;height:510px;transform-origin:50% 50%">{striker(P, 0, 0, .85)}</div>'
    flash = f'<div id="{P("fx")}" style="position:absolute;inset:-60px;background:#fff8e6;opacity:0"></div>'
    red = f'<div id="{P("rd")}" style="position:absolute;inset:-60px;background:radial-gradient(circle,rgba(0,0,0,0) 45%,rgba(200,16,46,.55));opacity:0"></div>'
    q = (f'<div style="position:absolute;left:30px;right:30px;top:270px;text-align:center;font:900 72px Montserrat;line-height:1.08;text-transform:uppercase;'
         f'color:#fff;text-shadow:0 0 8px #000,0 6px 24px rgba(0,0,0,.8)">{b.get("hook", "")}</div>')
    fall = max(.6, tl_)
    js = ("".join(f'tl.fromTo("#{P(f"rg{k}")}", {{scale: .05, opacity: 1}}, {{scale: 2.6, opacity: 0, duration: .9, ease: "power1.in", repeat: {int(fall / .9) + 2}}}, {-k * .15:.2f});' for k in range(6))
          + "".join(f'tl.fromTo("#{P(f"ln{k}")}", {{y: 2100}}, {{y: -400, duration: .32, ease: "none", repeat: {int(fall / .32) + 2}}}, {(k % 5) * .05:.2f});' for k in range(16))
          + f'tl.fromTo("#{P("h")}", {{rotation: 0, scale: .9, x: -30}}, {{rotation: 720, scale: 1.05, x: 30, duration: {fall:.2f}, ease: "power1.in"}}, 0);'
          f'(function(){{ const o = {{v: {b.get("from_year", 2018)}}}, el = document.querySelector("#{P("yr")}"); tl.fromTo(o, {{v: {b.get("from_year", 2018)}}}, {{v: 1888, duration: {fall:.2f}, ease: "power2.out", '
          f'onUpdate: () => {{ el.textContent = Math.round(o.v); }} }}, 0); }})();'
          f'tl.set("#{P("old")}", {{opacity: 0}}, 0);tl.set("#{P("old")}", {{opacity: 1}}, {fall:.2f});tl.set("#{P("tun")}", {{opacity: 0}}, {fall:.2f});'
          f'tl.fromTo("#{P("fx")}", {{opacity: 1}}, {{opacity: 0, duration: .35, immediateRender: false}}, {fall:.2f});'
          f'tl.fromTo("#{P("h")}", {{y: -500}}, {{y: 0, duration: .14, ease: "power2.in", immediateRender: false}}, {fall:.2f});'
          f'tl.to("#{P("h")}", {{scaleY: .78, scaleX: 1.12, rotation: 720, duration: .08}}, {fall + .14:.2f});tl.to("#{P("h")}", {{scaleY: 1, scaleX: 1, duration: .4, ease: "elastic.out(1,.5)"}}, {fall + .22:.2f});'
          f'tl.to("#{P("yr")}", {{scale: .55, y: -60, duration: .35, ease: "back.out(2)"}}, {fall + .1:.2f});'
          + "".join(f'tl.fromTo("#{P(f"sp{k}")}", {{scale: 0, x: 0, y: 0}}, {{scale: 1, x: {dx}, y: {dy}, duration: .35, ease: "power2.out"}}, {fall + .14:.2f});'
                    for k, (dx, dy) in enumerate([(-60, -40), (-30, -90), (40, -70), (70, -20), (-10, -120), (20, -110)]))
          + "".join(f'tl.set("#{P(f"ex{k}")}", {{opacity: 0}}, 0);tl.fromTo("#{P(f"ex{k}")}", {{opacity: 0, scale: 2, y: 40}}, {{opacity: 1, scale: 1, y: 0, duration: .25, ease: "back.out(2.5)"}}, {fall + .35 + k * .1:.2f});' for k in range(2))
          + shake(cx, fall + .14, 20)
          + f'tl.fromTo("#{P("rd")}", {{opacity: 0}}, {{opacity: 1, duration: .15, yoyo: true, repeat: 3}}, {tb:.2f});' + shake(cx, tb + .05, 14)
          + f'tl.fromTo("#{P("h")}", {{rotation: 717}}, {{rotation: 723, duration: .5, yoyo: true, repeat: {max(1, int(cx.dur / .5))}, ease: "sine.inOut", immediateRender: false}}, {fall + .7:.2f});')
    return _scene2(cx, b, P, "", tunnel + old + yr + hero + bangs + flash + red + q, js, [(0.0, "whoosh"), (fall + .14, "boom"), (tb, "thud")])


def art_pc_offside(cx, b, P):
    tr, tn, tf = T(cx, b, "w_run", cx.dur * .55), T(cx, b, "w_three", cx.dur * .3), T(cx, b, "w_flag", cx.dur * .85)
    defs = [(170, 830), (430, 800), (690, 830)]
    body = (f'<div style="position:absolute;inset:0;{SEPIA}">{mud(P)}'
            + "".join(f'<div id="{P(f"d{k}")}" style="position:absolute;left:{x}px;top:{y}px">{victorian(P, 0, 0, .62, sid=f"d{k}v")}</div>' for k, (x, y) in enumerate(defs))
            + f'<div id="{P("fl")}" style="position:absolute;left:930px;top:820px;width:12px;height:330px;background:#3a2a1a;transform-origin:50% 100%">'
              f'<div style="position:absolute;left:12px;top:0;width:110px;height:76px;background:repeating-linear-gradient(45deg,#e8343a 0 22px,#f2e6c8 22px 44px)"></div></div></div>')
    nums = "".join(f'<div id="{P(f"n{k}")}" style="position:absolute;left:{x + 40}px;top:{y - 150}px;width:110px;height:110px;border-radius:50%;background:{GOLD};'
                   f'text-align:center;font:900 76px Montserrat;line-height:110px;color:#1a1208;box-shadow:0 10px 30px rgba(0,0,0,.6)">{k + 1}</div>' for k, (x, y) in enumerate(defs))
    rule = (f'<div id="{P("ru")}" style="position:absolute;left:0;right:0;top:560px;text-align:center"><span style="display:inline-block;padding:8px 28px;border-radius:16px;'
            f'background:#2a1c0c;border:4px solid #c9a46a;font:900 44px Montserrat;color:#f2e6c8">1888 OFFSIDE: 3 DEFENDERS</span></div>')
    hero = f'<div id="{P("h")}" style="position:absolute;left:-190px;top:860px">{striker(P, 0, 0, .66, sid="hs")}</div>'
    st = _stamp(P, "st", "FLAGGED ✗", 1060, 96, -10)
    js = (_pop(P, "ru", .1, 1.5)
          + "".join(_pop(P, f"n{k}", tn + k * .28, 2.4) + shake(cx, tn + k * .28 + .04, 6) for k in range(3))
          + f'tl.fromTo("#{P("h")}", {{x: 0}}, {{x: 90, duration: {max(.5, tr - .2):.2f}, ease: "sine.inOut"}}, 0);'
          f'tl.to("#{P("h")}", {{x: 1010, duration: .8, ease: "power2.in"}}, {tr:.2f});'
          f'tl.fromTo("#{P("h")}", {{y: 0}}, {{y: -18, duration: .16, yoyo: true, repeat: {max(1, int(cx.dur / .16))}, ease: "sine.inOut"}}, 0);'
          f'tl.fromTo("#{P("fl")}", {{rotation: 70}}, {{rotation: 0, duration: .25, ease: "back.out(2.5)"}}, {tf - .1:.2f});'
          f'tl.to("#{P("h")}", {{x: 970, duration: .3, ease: "power2.out"}}, {tf:.2f});'
          + _pop(P, "st", tf) + shake(cx, tf + .04, 18))
    prob = _prob(cx, b, P)
    return _scene2(cx, b, P, "", body + nums + rule + hero + st + prob[0], js + prob[1], [(tn, "pop"), (tn + .28, "pop"), (tn + .56, "pop"), (tr, "whoosh"), (tf, "stamp")])


art_pc_anfield = _kit_wrap(art_pc_anfield)
art_pc_warp = _kit_wrap(art_pc_warp)
art_pc_offside = _kit_wrap(art_pc_offside)
