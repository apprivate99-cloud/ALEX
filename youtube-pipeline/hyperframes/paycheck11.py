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


def art_pc_anfield(cx, b, P):
    ts, tc, tx = T(cx, b, "w_sign", .2), T(cx, b, "w_lfc", cx.dur * .45), T(cx, b, "w_stamp", cx.dur * .7)
    te = T(cx, b, "w_ev", ts + .6)
    ground = ('<div style="position:absolute;inset:-60px;background:linear-gradient(180deg,#5d6670,#8a8f94 70%)"></div>'
              '<div style="position:absolute;left:-60px;right:-60px;top:700px;height:560px;background:repeating-linear-gradient(0deg,#8a4a32 0 38px,#6f3a26 38px 42px)"></div>'
              + "".join(f'<div style="position:absolute;left:{x}px;top:640px;width:70px;height:620px;background:#5a3a26"></div>' for x in (170, 840))
              + '<div style="position:absolute;left:240px;top:840px;width:600px;height:420px;background:#2a2118"></div>'
              + "".join(f'<div style="position:absolute;left:{x}px;top:840px;width:12px;height:420px;background:#6b553a"></div>' for x in range(260, 840, 60))
              + '<div style="position:absolute;left:-60px;right:-60px;top:1260px;bottom:-60px;background:linear-gradient(180deg,#5b4a32,#3e3122)"></div>')
    board = (f'<div id="{P("bd")}" style="position:absolute;left:170px;top:540px;width:740px;height:150px;border-radius:10px;background:#3a2414;border:8px solid #c9a46a;'
             f'text-align:center;font:900 110px Georgia,serif;letter-spacing:.08em;color:#f2e6c8;line-height:134px;box-shadow:0 16px 40px rgba(0,0,0,.55)">ANFIELD</div>')
    ev = (f'<div id="{P("ev")}" style="position:absolute;left:230px;top:706px;width:620px;height:100px;border-radius:8px;background:#f2e6c8;border:6px solid #3a2414;'
          f'text-align:center;font:900 64px Georgia,serif;color:#3a2414;line-height:88px;transform:rotate(-2deg)">EVERTON F.C.</div>')
    body = f'<div style="position:absolute;inset:0;{SEPIA}">{ground}{board}{ev}</div>'
    hero = f'<div id="{P("h")}" style="position:absolute;left:560px;top:880px">{striker(P, 0, 0, .7)}</div>'
    q = f'<div id="{P("q")}" style="position:absolute;left:820px;top:860px;font:900 130px Montserrat;color:#fff;{SHD}">?</div>'
    card = (f'<div id="{P("cd")}" style="position:absolute;left:40px;top:880px;width:540px;height:330px;border-radius:26px;background:linear-gradient(160deg,#d81e3a,#8e0c20);'
            f'border:6px solid #f4d36b;box-shadow:0 24px 60px rgba(0,0,0,.55);text-align:center;transform:rotate(-5deg)">'
            f'<div style="margin-top:30px;font:900 56px Montserrat;color:#fff;white-space:nowrap">LIVERPOOL F.C.</div>'
            f'<div style="position:absolute;left:0;right:0;bottom:28px;font:900 44px Montserrat;letter-spacing:.1em;color:#f4d36b">FOUNDED 1892</div></div>')
    st = (f'<div style="position:absolute;left:40px;width:540px;top:0">' + _stamp(P, "st", "DOESN'T EXIST YET", 1010, 40) + '</div>')
    js = (f'tl.fromTo("#{P("bd")}", {{y: -700}}, {{y: 0, duration: .45, ease: "bounce.out"}}, {max(0, ts - .25):.2f});'
          + _pop(P, "ev", te, 1.8) + shake(cx, te + .05, 14)
          + f'tl.fromTo("#{P("h")}", {{x: 700}}, {{x: 0, duration: .5, ease: "power3.out"}}, .05);'
          f'tl.fromTo("#{P("h")}", {{rotation: -2}}, {{rotation: 2, duration: .4, yoyo: true, repeat: {max(1, int(cx.dur / .4))}, ease: "sine.inOut", transformOrigin: "50% 100%"}}, .6);'
          + _pop(P, "q", te + .35, 1.6)
          + f'tl.set("#{P("cd")}", {{opacity: 0}}, 0);tl.fromTo("#{P("cd")}", {{opacity: 0, x: -700, rotation: -30}}, {{opacity: 1, x: 0, rotation: -5, duration: .4, ease: "power3.out"}}, {tc:.2f});'
          + _pop(P, "st", tx) + shake(cx, tx + .04, 18))
    return _scene2(cx, b, P, "", body + hero + q + card + st, js, [(ts, "whoosh"), (te, "thud"), (tc, "whoosh"), (tx, "stamp")])


def art_pc_offside(cx, b, P):
    tr, tn, tf = T(cx, b, "w_run", cx.dur * .55), T(cx, b, "w_three", cx.dur * .3), T(cx, b, "w_flag", cx.dur * .85)
    defs = [(170, 830), (430, 800), (690, 830)]
    body = (f'<div style="position:absolute;inset:0;{SEPIA}">{mud(P)}'
            + "".join(f'<div id="{P(f"d{k}")}" style="position:absolute;left:{x}px;top:{y}px">{victorian(P, 0, 0, .62, sid=f"d{k}v")}</div>' for k, (x, y) in enumerate(defs))
            + f'<div id="{P("fl")}" style="position:absolute;left:930px;top:820px;width:12px;height:330px;background:#3a2a1a;transform-origin:50% 100%">'
              f'<div style="position:absolute;left:12px;top:0;width:110px;height:76px;background:repeating-linear-gradient(45deg,#e8343a 0 22px,#f2e6c8 22px 44px)"></div></div></div>')
    nums = "".join(f'<div id="{P(f"n{k}")}" style="position:absolute;left:{x + 40}px;top:{y - 150}px;width:110px;height:110px;border-radius:50%;background:{GOLD};'
                   f'text-align:center;font:900 76px Montserrat;line-height:110px;color:#1a1208;box-shadow:0 10px 30px rgba(0,0,0,.6)">{k + 1}</div>' for k, (x, y) in enumerate(defs))
    rule = (f'<div id="{P("ru")}" style="position:absolute;left:0;right:0;top:500px;text-align:center"><span style="display:inline-block;padding:8px 28px;border-radius:16px;'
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
    return _scene2(cx, b, P, "", body + nums + rule + hero + st, js, [(tn, "pop"), (tn + .28, "pop"), (tn + .56, "pop"), (tr, "whoosh"), (tf, "stamp")])


art_pc_anfield = _kit_wrap(art_pc_anfield)
art_pc_offside = _kit_wrap(art_pc_offside)
