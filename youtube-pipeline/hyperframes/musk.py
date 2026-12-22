"""Ronaldo vs Musk kit: the No.7 vs a suited billionaire, a catch-up race with year/age counters, and a one-day jump."""
from scenes import shake
from paycheck import GOLD, world
from paycheck2 import T, _scene2, person
from payslip import _money
from dialogue import spot, RED, GREEN

KIT, KIT2 = "#f5c518", "#1e3f9e"   # yellow shirt, blue shorts (no badge)


def no7(P, x, y, s, sid="r7"):
    return person(P, x, y, s, shirt=KIT, shorts=KIT2, socks=KIT, num="7", num_col=KIT2, sid=sid)


def boss(P, x, y, s, sid="bz"):
    return person(P, x, y, s, suit="#1b1f2a", hair="#2a1d14", sid=sid)


ROCKET = ('<svg viewBox="0 0 60 120" width="100%" height="100%"><path d="M30 4 Q52 30 48 78 L12 78 Q8 30 30 4 Z" fill="#e9edf3" stroke="#1b1b22" stroke-width="4"/>'
          '<circle cx="30" cy="42" r="9" fill="#3d7be0" stroke="#1b1b22" stroke-width="4"/><path d="M12 62 L0 90 L14 82 Z M48 62 L60 90 L46 82 Z" fill="#e8343a" stroke="#1b1b22" stroke-width="3"/>'
          '<path d="M18 80 Q30 118 42 80 Z" fill="#ffb02e"/></svg>')


def _tag(P, tid, x, w, top, txt, bg, fg, size=46):
    return (f'<div id="{P(tid)}" style="position:absolute;left:{x}px;width:{w}px;top:{top}px;text-align:center"><span style="display:inline-block;padding:8px 22px;border-radius:16px;'
            f'background:{bg};color:{fg};font:900 {size}px Montserrat;white-space:nowrap;box-shadow:0 10px 30px rgba(0,0,0,.5)">{txt}</span></div>')


def art_rm_vs(cx, b, P):
    """Head-to-head: No.7 (left) vs the billionaire (right), headline on top, value tags over their heads."""
    m_html, m_js = "", ""
    head = b.get("headline", "HOW LONG TO<br>CATCH MUSK?")
    out = [f'<div id="{P("hl")}" style="position:absolute;left:30px;right:30px;top:{b.get("hl_top", 380)}px;text-align:center;font:900 {b.get("hl_size", 88)}px Montserrat;line-height:1.02;color:#fff;'
           f'text-shadow:0 8px 30px rgba(0,0,0,.7)">{head}</div>',
           f'<div style="position:absolute;left:158px;top:750px;width:255px;height:510px">{no7(P, 0, 0, .85)}</div>',
           f'<div style="position:absolute;left:668px;top:750px;width:255px;height:510px">{boss(P, 0, 0, .85)}</div>',
           f'<div id="{P("rk")}" style="position:absolute;left:930px;top:720px;width:70px;height:140px;transform:rotate(18deg)">{ROCKET}</div>',
           f'<div style="position:absolute;left:0;right:0;top:{b.get("vs_top", 880)}px;text-align:center;font:900 80px Montserrat;color:rgba(255,255,255,.9);text-shadow:0 6px 20px rgba(0,0,0,.6)">VS</div>']
    if not b.get("buttons"):
        out += [_tag(P, "ta", 60, 460, 660, b.get("a", "$300M A YEAR"), KIT, KIT2), _tag(P, "tb", 560, 460, 660, b.get("c", "$950BN"), GOLD, "#1a1208")]
    js = (m_js + f'tl.fromTo("#{P("hl")}", {{scale: 1.12}}, {{scale: 1, duration: .3, ease: "back.out(2)"}}, 0);'
          f'tl.to("#{P("rk")}", {{y: -30, duration: .9, ease: "sine.inOut", yoyo: true, repeat: {max(1, int(cx.dur / .9))}}}, 0);' + shake(cx, .06, 12))
    cues = [(0.0, "boom")]
    if b.get("buttons"):
        tb = T(cx, b, "w_btn", cx.dur * .5)
        out.append(f'<div id="{P("bt")}" style="position:absolute;inset:0">' + _tag(P, "b1", 60, 460, 660, "RONALDO?", KIT, KIT2, 52)
                   + _tag(P, "b2", 560, 460, 660, "MUSK?", GOLD, "#1a1208", 52) + '</div>')
        js += f'tl.set("#{P("bt")}", {{opacity: 0}}, 0);tl.fromTo("#{P("bt")}", {{opacity: 0, scale: .6}}, {{opacity: 1, scale: 1, duration: .3, ease: "back.out(2)"}}, {tb:.2f});'
        cues.append((tb, "pop"))
    return _scene2(cx, b, P, world(P, "night"), m_html + "".join(out), js, cues)


def art_rm_pay(cx, b, P):
    """The No.7 alone: big yearly figure, then a '0% INCOME TAX' badge."""
    m_html, m_js = _money(cx, P, items=[(170, 750, 88, "$", -14), (360, 780, 60, "$", -6), (720, 780, 60, "$", 12), (910, 750, 84, "$", 8)])
    out = (f'<div id="{P("n")}" style="position:absolute;left:0;right:0;top:370px;text-align:center;font:900 170px Montserrat;line-height:1;color:{GOLD};text-shadow:0 10px 40px rgba(0,0,0,.7)">{b["amount"]}</div>'
           f'<div id="{P("s")}" style="position:absolute;left:0;right:0;top:550px;text-align:center;font:900 56px Montserrat;letter-spacing:.18em;color:#fff">{b.get("sub", "A YEAR")}</div>'
           f'<div style="position:absolute;left:428px;top:820px;width:225px;height:450px">{no7(P, 0, 0, .75)}</div>')
    tn, tbd = T(cx, b, "w_num", .3), T(cx, b, "w_badge", cx.dur * .7)
    js = (m_js + f'tl.set("#{P("n")}", {{opacity: 0}}, 0);tl.set("#{P("s")}", {{opacity: 0}}, 0);'
          f'tl.fromTo("#{P("n")}", {{opacity: 0, scale: 2}}, {{opacity: 1, scale: 1, duration: .35, ease: "back.out(2)"}}, {tn:.2f});tl.to("#{P("s")}", {{opacity: 1, duration: .25}}, {tn + .3:.2f});'
          + shake(cx, tn + .1, 12))
    cues = [(tn, "boom")]
    if b.get("badge"):
        out += _tag(P, "bd", 0, 1080, 640, b["badge"], GREEN, "#fff", b.get("badge_size", 52)).replace("left:0px;width:1080px", "left:0;right:0")
        js += f'tl.set("#{P("bd")}", {{opacity: 0}}, 0);tl.fromTo("#{P("bd")}", {{opacity: 0, scale: 1.7, rotation: -6}}, {{opacity: 1, scale: 1, rotation: -3, duration: .28, ease: "back.out(2)"}}, {tbd:.2f});'
        cues.append((tbd, "stamp"))
    return _scene2(cx, b, P, world(P, "night"), m_html + out, js, cues)


def _count(P, eid, a, z, t, d, fmt="n"):
    f = {"n": 'Math.round(v).toLocaleString("en-GB")', "plain": 'String(Math.round(v))'}[fmt]
    return (f'(function(){{ const o = {{v: {a}}}, el = document.querySelector("#{P(eid)}"); el.textContent = (v => {f})({a}); '
            f'tl.to(o, {{v: {z}, duration: {d}, ease: "power2.out", onUpdate: () => {{ el.textContent = (v => {f})(o.v); }} }}, {t:.2f}); }})();')


def art_rm_race(cx, b, P):
    """Catch-up race: stat rows (years needed, the year, his age) count up on their words while the No.7's bar crawls to Musk's.
    b: rows=[(label, frm, to, word, colour, fmt, suffix)]."""
    out, js, cues = [], [], []
    y = 450
    for i, (lab, a, z, w, col, fmt, suf) in enumerate(b["rows"]):
        t = T(cx, {"w": w}, "w", .4 + i)
        rid = P(f"w{i}")
        out.append(f'<div id="{rid}" style="position:absolute;left:0;right:0;top:{y}px;text-align:center">'
                   f'<div style="font:900 30px Montserrat;letter-spacing:.2em;color:rgba(255,255,255,.7)">{lab}</div>'
                   f'<div style="font:900 120px Montserrat;line-height:1.05;color:{col};text-shadow:0 10px 30px rgba(0,0,0,.6)"><span id="{P(f"v{i}")}"></span>{suf}</div></div>')
        js.append(f'tl.set("#{rid}", {{opacity: 0}}, 0);tl.fromTo("#{rid}", {{opacity: 0, y: 30}}, {{opacity: 1, y: 0, duration: .25, ease: "expo.out"}}, {t:.2f});'
                  + _count(P, f"v{i}", a, z, t, 1.1, fmt))
        cues.append((t, "riser" if i == 0 else "pop"))
        y += 190
    t0 = T(cx, {"w": b["rows"][0][3]}, "w", .4)
    out.append('<div style="position:absolute;left:120px;top:1060px;font:900 30px Montserrat;letter-spacing:.12em;color:rgba(255,255,255,.75)">MUSK</div>'
               f'<div style="position:absolute;left:120px;top:1100px;width:840px;height:50px;border-radius:25px;background:linear-gradient(90deg,#ffd76a,#c98612)"></div>'
               '<div style="position:absolute;left:120px;top:1170px;font:900 30px Montserrat;letter-spacing:.12em;color:rgba(255,255,255,.75)">RONALDO</div>'
               f'<div style="position:absolute;left:120px;top:1210px;width:840px;height:50px;border-radius:25px;background:rgba(255,255,255,.1)"></div>'
               f'<div id="{P("rb")}" style="position:absolute;left:120px;top:1210px;width:840px;height:50px;border-radius:25px;background:{KIT};transform-origin:0 50%"></div>')
    js.append(f'tl.set("#{P("rb")}", {{scaleX: .004}}, 0);tl.to("#{P("rb")}", {{scaleX: 1, duration: {max(cx.dur - t0 - .3, .5):.2f}, ease: "power1.in"}}, {t0:.2f});')
    return _scene2(cx, b, P, spot(P), "".join(out), "".join(js), cues)
