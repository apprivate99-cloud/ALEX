"""Football money kit, part 3: league ladder (a club badge falling down the pyramid) and a dictionary card."""
from football import stadium, _drift, _q, panel_css


def art_ladder(cx, b, P):
    """League pyramid rungs with a club badge that moves between them.
    b: rungs=[...], start (rung index), badge (text), year (start label), moves=[(word, rung, year)], bad=[rung indexes shown red],
    hl_rung (rung lit at start), y0."""
    pal = cx.pal
    rungs = b["rungs"]
    y0, gap = b.get("y0", 470), b.get("gap", 190)
    bad = set(b.get("bad", []))
    out = [stadium(P, pal, lights=b.get("lights", True))]
    for k, name in enumerate(rungs):
        col = pal["stamp"] if k in bad else "rgba(255,255,255,.9)"
        out.append(f'<div id="{P(f"r{k}")}" style="position:absolute;left:70px;top:{y0 + k * gap}px;width:940px;height:130px;border-radius:22px;'
                   f'{panel_css(pal)};display:flex;align-items:center;padding-left:40px;box-sizing:border-box;font:400 84px \'League Gothic\';letter-spacing:.02em;color:{col}">{name}</div>')
    cur = b.get("start", 0)
    by = lambda r: y0 + r * gap - 15
    out.append(f'<div id="{P("bd")}" style="position:absolute;left:800px;top:{by(cur)}px;width:160px;height:160px;border-radius:50%;background:#fff;'
               f'border:10px solid {pal["acc"]};box-shadow:0 20px 50px rgba(0,0,0,.6);display:flex;flex-direction:column;align-items:center;justify-content:center;'
               f'font:900 34px Montserrat;color:{pal["acc"]}">{b.get("badge", "LEEDS")}'
               f'<span id="{P("yr")}" style="font:400 50px \'League Gothic\';color:#16181d;line-height:1">{b.get("year", "")}</span></div>')
    js = [_drift(P, cx), f'tl.fromTo({_q(P, f"r{cur}")}, {{backgroundColor: "rgba(255,255,255,.10)"}}, {{backgroundColor: "{pal["acc"]}", duration: .3}}, 0.05);']
    if not b.get("instant"):
        js.append(f'tl.fromTo({_q(P, "bd")}, {{scale: 0}}, {{scale: 1, duration: .4, ease: "back.out(2)"}}, .1);')
    cues = []
    for k, (w, r, yr) in enumerate(b.get("moves", [])):
        t = cx.t(w) if isinstance(w, str) else w
        dy = (r - b.get("start", 0)) * gap
        js.append(f'tl.to({_q(P, "bd")}, {{y: {dy}, duration: .45, ease: "power3.in"}}, {t - .15:.2f});'
                  f'tl.to({_q(P, f"r{cur}")}, {{backgroundColor: "rgba(255,255,255,.10)", duration: .2}}, {t + .2:.2f});'
                  f'tl.fromTo({_q(P, f"r{r}")}, {{backgroundColor: "rgba(255,255,255,.10)"}}, {{backgroundColor: "{pal["stamp"] if r in bad else pal["acc"]}", color: "#ffffff", duration: .2, immediateRender: false}}, {t + .3:.2f});'
                  f'tl.fromTo({_q(P, "bd")}, {{rotation: 0}}, {{rotation: {-14 if k % 2 else 14}, duration: .12, yoyo: true, repeat: 1, immediateRender: false}}, {t + .3:.2f});')
        if yr:
            js.append(f'tl.set({_q(P, "yr")}, {{textContent: "{yr}"}}, {t + .3:.2f});')
        cues.append((t + .3, "thud"))
        cur = r
    return "".join(out), "".join(js), cues


def art_dictionary(cx, b, P):
    """Dictionary entry card. b: word, phon, kind, definition, w_def."""
    pal = cx.pal
    from football import T
    td = T(cx, b, "w_def", cx.dur * .5)
    out = [stadium(P, pal, lights=False),
           f'<div id="{P("card")}" style="position:absolute;left:100px;top:470px;width:880px;padding:56px 60px;border-radius:18px;background:#f7f5ef;color:#16181d;'
           f'box-shadow:0 40px 90px rgba(0,0,0,.7)">'
           f'<div style="font:900 30px Montserrat;letter-spacing:.3em;color:#8a8a8a">DICTIONARY</div>'
           f'<div style="font:900 italic 104px \'Playfair Display\';line-height:1.05;margin-top:16px">{b["word"]}</div>'
           f'<div style="font:600 36px Montserrat;color:#6b6b6b;margin-top:10px">{b.get("phon", "")} · <i>{b.get("kind", "phrase")}</i></div>'
           f'<div id="{P("def")}" style="font:700 46px Montserrat;line-height:1.3;margin-top:34px;border-left:10px solid {pal["acc"]};padding-left:26px">{b["definition"]}</div></div>']
    js = [f'tl.fromTo({_q(P, "card")}, {{y: 600, rotation: 5}}, {{y: 0, rotation: -1.5, duration: .5, ease: "expo.out"}}, 0.02);',
          f'tl.fromTo({_q(P, "card")}, {{scale: 1}}, {{scale: 1.06, duration: {cx.dur:.2f}, ease: "none"}}, 0);',
          f'tl.set({_q(P, "def")}, {{opacity: 0}}, 0);tl.fromTo({_q(P, "def")}, {{opacity: 0, x: -40}}, {{opacity: 1, x: 0, duration: .35, ease: "power3.out"}}, {td:.2f});']
    return "".join(out), "".join(js), [(0.05, "whoosh"), (td, "pop")]
