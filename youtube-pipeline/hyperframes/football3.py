"""Football money kit, part 3: league ladder (a club badge falling down the pyramid) and a dictionary card."""
from football import stadium, _drift, _q, panel_css, T
from scenes import shake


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
    out.append(f'<div id="{P("flash")}" style="position:absolute;inset:0;background:{pal["stamp"]};opacity:0;z-index:5;pointer-events:none"></div>')
    cur = b.get("start", 0)
    by = lambda r: y0 + r * gap - 15
    out.append(f'<div id="{P("bd")}" style="position:absolute;left:800px;top:{by(cur)}px;width:160px;height:160px;border-radius:50%;background:#fff;'
               f'border:10px solid {pal["acc"]};box-shadow:0 20px 50px rgba(0,0,0,.6);display:flex;flex-direction:column;align-items:center;justify-content:center;'
               f'font:900 34px Montserrat;color:{pal["acc"]}"><span id="{P("bt")}" style="{"font-size:80px;line-height:.9" if b.get("badge") == "?" else ""}">{b.get("badge", "LEEDS")}</span>'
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
        if r in bad:
            js.append(f'tl.fromTo({_q(P, "flash")}, {{opacity: .55}}, {{opacity: 0, duration: .5, ease: "power2.out", immediateRender: false}}, {t + .3:.2f});'
                      + shake(cx, t + .3, 22))
            cues.append((t + .3, "boom"))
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


# ------------------------------------------------------------------ mystery reveal
def art_reveal(cx, b, P):
    """Light rays + a shield that flips from '?' to the club name, with a particle burst. b: name, sub, w_reveal, c1, c2."""
    pal = cx.pal
    tr = T(cx, b, "w_reveal", .5)
    c1, c2 = b.get("c1", "#ffffff"), b.get("c2", pal["acc"])
    rays = (f'<div id="{P("rays")}" style="position:absolute;left:-460px;top:-160px;width:2000px;height:2000px;border-radius:50%;'
            f'background:repeating-conic-gradient(from 0deg,rgba(255,255,255,.10) 0deg 8deg,rgba(255,255,255,0) 8deg 20deg);'
            f'-webkit-mask:radial-gradient(circle,#000 0,transparent 62%);mask:radial-gradient(circle,#000 0,transparent 62%)"></div>')
    shield = ("M150 10 L280 50 Q285 210 150 320 Q15 210 20 50 Z")
    def sh(i, inner):
        return (f'<svg id="{P(i)}" width="360" height="390" viewBox="0 0 300 330" style="position:absolute;left:360px;top:470px">'
                f'<path d="{shield}" fill="{c1}" stroke="{c2}" stroke-width="16"/>{inner}</svg>')
    q = sh("s0", f'<text x="150" y="215" text-anchor="middle" font-family="League Gothic" font-size="190" fill="{c2}">?</text>')
    r = sh("s1", f'<text x="150" y="150" text-anchor="middle" font-family="League Gothic" font-size="88" fill="{c2}">{b.get("short", "LEEDS")}</text>'
                 f'<rect x="70" y="175" width="160" height="12" rx="6" fill="{c2}"/>'
                 f'<text x="150" y="250" text-anchor="middle" font-family="League Gothic" font-size="64" fill="{c2}">{b.get("short2", "UNITED")}</text>')
    parts = "".join(f'<div id="{P(f"p{k}")}" style="position:absolute;left:{530}px;top:{660}px;width:{10 + (k % 3) * 6}px;height:{10 + (k % 3) * 6}px;'
                    f'border-radius:50%;background:{["#ffffff", pal["hi"], pal["acc"]][k % 3]}"></div>' for k in range(24))
    out = [f'<div style="position:absolute;inset:0;background:radial-gradient(ellipse at 50% 38%,{pal["bg1"]},{pal["bg2"]} 70%)"></div>', rays, parts, q, r,
           f'<div id="{P("nm")}" style="position:absolute;left:0;right:0;top:900px;text-align:center;font:400 190px \'League Gothic\';line-height:1;color:#fff;'
           f'text-shadow:0 0 60px {pal["hi"]}">{b["name"]}</div>']
    if b.get("sub"):
        out.append(f'<div id="{P("sub")}" style="position:absolute;left:0;right:0;top:1100px;text-align:center"><span class="chip" style="font-size:44px">{b["sub"]}</span></div>')
    import math
    js = [f'tl.fromTo({_q(P, "rays")}, {{rotation: 0}}, {{rotation: 40, duration: {cx.dur:.2f}, ease: "none"}}, 0);',
          f'tl.fromTo({_q(P, "s0")}, {{scale: .6, opacity: 0}}, {{scale: 1, opacity: 1, duration: .35, ease: "back.out(2)"}}, .02);',
          f'tl.to({_q(P, "s0")}, {{scaleX: 0, duration: .14, ease: "power2.in"}}, {tr - .14:.2f});',
          f'tl.fromTo({_q(P, "s1")}, {{scaleX: 0}}, {{scaleX: 1, duration: .2, ease: "back.out(2)", immediateRender: true}}, {tr:.2f});',
          f'tl.fromTo({_q(P, "s1")}, {{scale: 1}}, {{scale: 1.12, duration: {max(cx.dur - tr, .3):.2f}, ease: "power1.out", immediateRender: false}}, {tr + .2:.2f});',
          f'tl.set({_q(P, "nm")}, {{opacity: 0}}, 0);tl.fromTo({_q(P, "nm")}, {{opacity: 0, scale: 1.6, filter: "blur(12px)"}}, '
          f'{{opacity: 1, scale: 1, filter: "blur(0px)", duration: .35, ease: "expo.out"}}, {tr + .05:.2f});']
    for k in range(24):
        a = k / 24 * 2 * math.pi + .3 * (k % 2)
        d = 300 + (k * 53) % 260
        js.append(f'tl.set({_q(P, f"p{k}")}, {{opacity: 0}}, 0);tl.fromTo({_q(P, f"p{k}")}, {{opacity: 1, x: 0, y: 0}}, '
                  f'{{opacity: 0, x: {math.cos(a) * d:.0f}, y: {math.sin(a) * d:.0f}, duration: .9, ease: "expo.out"}}, {tr:.2f});')
    if b.get("sub"):
        js.append(f'tl.set({_q(P, "sub")}, {{opacity: 0}}, 0);tl.to({_q(P, "sub")}, {{opacity: 1, duration: .3}}, {tr + .4:.2f});')
    return "".join(out), "".join(js), [(tr, "boom"), (tr, "riser")]


# ------------------------------------------------------------------ future tickets borrowed against
def art_tickets(cx, b, P):
    """Season tickets for future years slide in, then get sucked into a £ total. b: seasons=[...], total, w_suck, label."""
    pal = cx.pal
    ts_ = T(cx, b, "w_suck", cx.dur * .6)
    seasons = b["seasons"]
    out = [stadium(P, pal, lights=b.get("lights", True))]
    js = [_drift(P, cx)]
    for k, s in enumerate(seasons):
        tid = P(f"t{k}")
        x, y = 90 + (k % 2) * 470, 440 + (k // 2) * 200
        out.append(f'<div id="{tid}" style="position:absolute;left:{x}px;top:{y}px;width:430px;height:170px;border-radius:18px;background:#f7f5ef;color:#16181d;'
                   f'box-shadow:0 18px 40px rgba(0,0,0,.5);display:flex;overflow:hidden">'
                   f'<div style="width:60px;background:{pal["acc"]};"></div>'
                   f'<div style="flex:1;padding:18px 24px;border-right:4px dashed #c9c3b5">'
                   f'<div style="font:900 22px Montserrat;letter-spacing:.2em;color:#8a8a8a">SEASON TICKET</div>'
                   f'<div style="font:400 74px \'League Gothic\';line-height:1">{s}</div></div>'
                   f'<div style="width:90px;display:flex;align-items:center;justify-content:center;font:900 26px Montserrat;color:{pal["stamp"]};writing-mode:vertical-rl">NOT SOLD YET</div></div>')
        t = .1 + k * .14
        cx_, cy_ = 540 - (x + 215), 760 - (y + 85)
        js.append(f'tl.fromTo("#{tid}", {{opacity: 0, x: {-300 if k % 2 == 0 else 300}, rotation: {-6 if k % 2 == 0 else 6}}}, '
                  f'{{opacity: 1, x: 0, rotation: {-2 if k % 2 == 0 else 2}, duration: .35, ease: "expo.out"}}, {t:.2f});'
                  f'tl.to("#{tid}", {{x: {cx_}, y: {cy_}, scale: .2, rotation: {90 if k % 2 else -90}, opacity: 0, duration: .45, ease: "power3.in"}}, {ts_ + k * .04:.2f});')
    out.append(f'<div id="{P("tot")}" style="position:absolute;left:0;right:0;top:600px;text-align:center">'
               f'<div style="font:400 300px \'League Gothic\';line-height:1;color:#fff;text-shadow:0 0 80px {pal["hi"]}">{b["total"]}</div>'
               f'<div style="font:800 38px Montserrat;letter-spacing:.1em;white-space:nowrap;color:{pal["hi"]}">{b.get("label", "BORROWED TODAY")}</div></div>')
    js.append(f'tl.set({_q(P, "tot")}, {{opacity: 0}}, 0);tl.fromTo({_q(P, "tot")}, {{opacity: 0, scale: .3}}, {{opacity: 1, scale: 1, duration: .4, ease: "back.out(2)"}}, {ts_ + .45:.2f});')
    js.append(shake(cx, ts_ + .5, 12))
    return "".join(out), "".join(js), [(.1, "whoosh"), (ts_, "whoosh"), (ts_ + .45, "boom")]
