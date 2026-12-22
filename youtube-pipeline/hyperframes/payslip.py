"""Payslip kit (Football Money #19): the sky-blue No.9 under raining money signs, one continuous growing payslip,
and the loop ending with a YES / NO question + subscribe button."""
from scenes import shake
from paycheck import GOLD, world
from paycheck2 import T, _scene2
from paycheck5 import star

MONEY = [(160, 740, 92, "£", -14), (290, 680, 70, "$", 10), (420, 775, 62, "£", -6), (660, 775, 62, "$", 12),
         (790, 680, 72, "£", -10), (920, 740, 88, "$", 8)]


def _money(cx, P, t0=0.0, items=None):
    """Gold £/$ signs above the player's head: pop in, then bob gently for the rest of the scene."""
    out, js = [], []
    for i, (x, y, s, ch, r) in enumerate(items or MONEY):
        mid = P(f"m{i}")
        out.append(f'<div id="{mid}" style="position:absolute;left:{x - s // 2}px;top:{y}px;width:{s}px;text-align:center;'
                   f'font:900 {s}px Montserrat;color:{GOLD};text-shadow:0 0 30px rgba(232,178,90,.7),0 8px 20px rgba(0,0,0,.6);transform:rotate({r}deg)">{ch}</div>')
        t = t0 + .06 * i
        bob = .9 + .13 * (i % 3)
        reps = max(1, int((cx.dur + .5) / bob))
        js.append(f'tl.fromTo("#{mid}", {{opacity: 0, scale: 0, y: 60}}, {{opacity: 1, scale: 1, y: 0, duration: .35, ease: "back.out(2.4)"}}, {t:.2f});'
                  f'tl.to("#{mid}", {{y: -22, rotation: {-r}, duration: {bob:.2f}, ease: "sine.inOut", yoyo: true, repeat: {reps}}}, {t + .35:.2f});')
    return "".join(out), "".join(js)


def art_ps_star(cx, b, P):
    """Sky-blue No.9 with money signs above his head. Either a big figure (hook) or a question + YES/NO + subscribe (ending)."""
    m_html, m_js = _money(cx, P)
    js = [m_js]
    cues = [(0.0, "coin")]
    if b.get("question"):
        tb = T(cx, b, "w_btn", .4)
        ts = T(cx, b, "w_sub", cx.dur * .7)
        top = (f'<div style="position:absolute;left:40px;right:40px;top:380px;text-align:center;font:900 92px Montserrat;line-height:1.05;color:#fff;'
               f'text-shadow:0 8px 30px rgba(0,0,0,.7)">{b["question"]}</div>'
               f'<div id="{P("btn")}" style="position:absolute;left:0;right:0;top:600px;display:flex;justify-content:center;gap:40px">'
               f'<div style="padding:14px 50px;border-radius:22px;background:#2fd47a;color:#08130c;font:900 60px Montserrat">YES</div>'
               f'<div style="padding:14px 50px;border-radius:22px;background:#e8343a;color:#fff;font:900 60px Montserrat">NO</div></div>'
               f'<div id="{P("sb")}" style="position:absolute;left:0;right:0;top:600px;text-align:center"><span style="display:inline-block;padding:14px 44px;'
               f'border-radius:16px;background:#ff0033;color:#fff;font:900 50px Montserrat;letter-spacing:.06em;box-shadow:0 14px 40px rgba(0,0,0,.6)">▶ SUBSCRIBE</span></div>')
        js.append(f'tl.set("#{P("btn")}", {{opacity: 0}}, 0);tl.fromTo("#{P("btn")}", {{opacity: 0, scale: .6}}, {{opacity: 1, scale: 1, duration: .35, ease: "back.out(2)"}}, {tb:.2f});'
                  f'tl.to("#{P("btn")}", {{opacity: 0, scale: .8, duration: .2}}, {ts - .2:.2f});tl.set("#{P("sb")}", {{opacity: 0}}, 0);tl.fromTo("#{P("sb")}", {{opacity: 0, y: 40}}, {{opacity: 1, y: 0, duration: .35, ease: "back.out(2)"}}, {ts:.2f});'
                  f'tl.to("#{P("sb")}", {{scale: 1.07, duration: .3, yoyo: true, repeat: 3, ease: "sine.inOut"}}, {ts + .4:.2f});')
        cues += [(tb, "pop"), (ts, "pop")]
    else:
        top = (f'<div id="{P("n")}" style="position:absolute;left:0;right:0;top:370px;text-align:center;font:900 176px Montserrat;line-height:1;color:{GOLD};'
               f'text-shadow:0 10px 40px rgba(0,0,0,.7)">{b["amount"]}</div>'
               f'<div style="position:absolute;left:0;right:0;top:560px;text-align:center;font:900 60px Montserrat;letter-spacing:.2em;color:#fff;'
               f'text-shadow:0 6px 20px rgba(0,0,0,.7)">{b.get("sub", "EVERY WEEK")}</div>')
        js.append(f'tl.fromTo("#{P("n")}", {{scale: 1.15}}, {{scale: 1, duration: .3, ease: "back.out(2)"}}, 0);' + shake(cx, .08, 14))
        cues.append((0.0, "boom"))
    body = m_html + star(P, 412, 840, .85) + top
    return _scene2(cx, b, P, world(P, "sky"), body, "".join(js), cues)


def _val(cx, P, rid, val, col, size, js, cues):
    """A row value. val may be (before, after, word): shows `before` (e.g. '£???') then flips to `after` on the word."""
    if isinstance(val, str):
        return f'<span style="font:900 {size}px Montserrat;color:{col}">{val}</span>'
    before, after, w = val
    t = T(cx, {"w": w}, "w", cx.dur * .8)
    js.append(f'tl.set("#{rid}b", {{opacity: 1}}, 0);tl.set("#{rid}a", {{opacity: 0}}, 0);'
              f'tl.to("#{rid}b", {{opacity: 0, scale: .6, duration: .15}}, {t:.2f});'
              f'tl.fromTo("#{rid}a", {{opacity: 0, scale: 1.8}}, {{opacity: 1, scale: 1, duration: .3, ease: "back.out(2)"}}, {t + .1:.2f});')
    cues.append((t, "boom"))
    return (f'<span style="position:relative;display:inline-block;font:900 {size}px Montserrat">'
            f'<span id="{rid}a" style="color:{col};display:inline-block">{after}</span>'
            f'<span id="{rid}b" style="position:absolute;right:0;top:0;color:#8a8a8a;display:inline-block">{before}</span></span>')


def art_ps_slip(cx, b, P):
    """One continuous payslip. Rows already shown sit still; new rows grow the paper smoothly on their word (no re-entry).
    b: name, sub, note, rows=[(label, value, colour, word|None)], total_last, chips=[(text, word, bg, fg)] (each replaces the last)."""
    rows = b["rows"]
    out, js, cues = [], [], []
    paper = (f'<div style="position:absolute;left:80px;width:920px;top:400px">'
             f'<div id="{P("pp")}" style="position:relative;border-radius:20px;background:#f7f4ec;'
             f'box-shadow:0 30px 80px rgba(0,0,0,.6);padding:26px 40px 20px;box-sizing:border-box;color:#15171c">'
             f'<div style="display:flex;justify-content:space-between;align-items:flex-end;border-bottom:4px solid #15171c;padding-bottom:12px">'
             f'<div><div style="font:900 30px Montserrat;letter-spacing:.24em;color:#6b6b6b">PAYSLIP</div>'
             f'<div style="font:900 56px Montserrat;line-height:1.1">{b.get("name", "")}</div></div>'
             f'<div style="font:800 30px Montserrat;color:#6b6b6b;white-space:nowrap">{b.get("sub", "")}</div></div>')
    for i, (lab, val, col, w) in enumerate(rows):
        rid = P(f"r{i}")
        last = i == len(rows) - 1 and b.get("total_last")
        h = 100 if last else 78
        bgc = "background:rgba(53,224,138,.16);margin:0 -40px;padding:0 40px;" if last else ""
        paper += (f'<div id="{rid}" style="height:{h}px;overflow:hidden;{bgc}">'
                  f'<div id="{rid}i" style="height:{h}px;display:flex;justify-content:space-between;align-items:center;gap:20px;'
                  f'border-bottom:2px dashed rgba(21,23,28,.25);white-space:nowrap;box-sizing:border-box">'
                  f'<span style="font:900 {40 if last else 36}px Montserrat">{lab}</span>'
                  + _val(cx, P, rid, val, col, 64 if last else 52, js, cues) + '</div></div>')
        if w is not None:
            t = T(cx, {"w": w}, "w", .3)
            js.append(f'tl.set("#{rid}", {{height: 0, opacity: 0}}, 0);'
                      f'tl.to("#{rid}", {{height: {h}, opacity: 1, duration: .45, ease: "power3.out"}}, {t:.2f});'
                      f'tl.fromTo("#{rid}i", {{x: -50}}, {{x: 0, duration: .45, ease: "power3.out"}}, {t:.2f});'
                      f'tl.fromTo("#{rid}i", {{backgroundColor: "rgba(232,178,90,.5)"}}, {{backgroundColor: "rgba(232,178,90,0)", duration: 1.2}}, {t + .2:.2f});')
            cues.append((t, "coin"))
    if b.get("note"):
        paper += f'<div style="margin-top:12px;font:800 22px Montserrat;letter-spacing:.08em;color:#8a8a8a;text-align:right">{b["note"]}</div>'
    paper += '</div>'
    if b.get("enter"):
        js.insert(0, f'tl.fromTo("#{P("pp")}", {{y: 500, rotation: 4, opacity: 0}}, {{y: 0, rotation: -1, opacity: 1, duration: .5, ease: "expo.out"}}, 0);')
        cues.insert(0, (0.0, "whoosh"))
    paper += '<div style="position:relative;height:80px;margin-top:30px">'
    chips = b.get("chips", [])
    times = [T(cx, {"w": w}, "w", .5) for _, w, *_ in chips]
    for k, (txt, w, *cols) in enumerate(chips):
        bgc, fg = (cols + [GOLD, "#1a1208"])[:2] if cols else (GOLD, "#1a1208")
        cid, t = P(f"c{k}"), times[k]
        paper += (f'<div id="{cid}" style="position:absolute;left:-80px;right:-80px;top:0;text-align:center"><span style="display:inline-block;padding:10px 32px;'
                   f'border-radius:20px;background:{bgc};font:900 44px Montserrat;color:{fg};white-space:nowrap;box-shadow:0 14px 40px rgba(0,0,0,.6)">{txt}</span></div>')
        js.append(f'tl.set("#{cid}", {{opacity: 0}}, 0);tl.fromTo("#{cid}", {{opacity: 0, y: 30, scale: .9}}, {{opacity: 1, y: 0, scale: 1, duration: .3, ease: "back.out(2)"}}, {t:.2f});')
        if k + 1 < len(chips):
            js.append(f'tl.to("#{cid}", {{opacity: 0, y: -20, duration: .2}}, {times[k + 1] - .2:.2f});')
        cues.append((t, "pop"))
    out.append(paper + '</div></div>')
    return _scene2(cx, b, P, world(P, "night", stadium=True, pitch=False), "".join(out), "".join(js), cues)
