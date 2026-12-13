"""Football money kit, part 2: story-telling arts for narrative episodes (fast cuts, each a different look).

ledger (club accounts page), rewind (year counter spinning back), shirt (player shirt back with name/number),
bidwar (two clubs racing for a signing), flight (map flight path), contract (contract signed with a highlight).
All deterministic and word-timed; each art takes about 2 s on screen.
"""
import math

from football import stadium, _drift, _q, T, panel_css


# ------------------------------------------------------------------ accounts ledger
def art_ledger(cx, b, P):
    """A club accounts page. b: title, rows=[(label, amount)], hl (row index), new (replacement amount),
    w_strike (word: the highlighted amount is struck out and replaced), note (red handwritten note), instant."""
    pal = cx.pal
    rows = b["rows"]
    hl = b.get("hl", 0)
    ts = T(cx, b, "w_strike", cx.dur * .5)
    out = [f'<div style="position:absolute;inset:0;background:radial-gradient(ellipse at 50% 40%,#3a2a1c,#120c07)"></div>']
    lines = "".join(f'<div style="position:absolute;left:0;right:0;top:{180 + k * 124}px;height:2px;background:rgba(40,80,140,.18)"></div>' for k in range(len(rows) + 2))
    body = []
    for k, (lab, amt) in enumerate(rows):
        y = 196 + k * 124
        is_hl = k == hl
        body.append(f'<div id="{P(f"row{k}")}" style="position:absolute;left:60px;right:60px;top:{y}px;height:110px;display:flex;align-items:center;'
                    f'font:800 54px Montserrat;color:#1b1d22">'
                    f'<span style="flex:1">{lab}</span>'
                    f'<span style="position:relative;font:400 100px \'League Gothic\'">{amt}'
                    + (f'<div id="{P("strike")}" style="position:absolute;left:-10px;right:-10px;top:44%;height:9px;background:{pal["stamp"]};transform-origin:0 50%"></div>' if is_hl else '')
                    + '</span></div>')
    new = b.get("new")
    if new:
        body.append(f'<div id="{P("new")}" style="position:absolute;right:50px;top:{196 + hl * 124 + 96}px;font:900 italic 110px \'Playfair Display\';color:{pal["stamp"]}">{new}</div>')
    if b.get("note"):
        body.append(f'<div id="{P("note")}" style="position:absolute;left:60px;right:60px;bottom:50px;text-align:center;font:900 italic 76px \'Playfair Display\';color:{pal["stamp"]}">{b["note"]}</div>')
    out.append(f'<div id="{P("pg")}" style="position:absolute;left:70px;top:360px;width:940px;height:{196 + len(rows) * 124 + (230 if (new or b.get('note')) else 60)}px;border-radius:10px;background:#f4f1ea;'
               f'box-shadow:0 40px 90px rgba(0,0,0,.7);overflow:hidden">'
               f'<div style="position:absolute;left:0;right:0;top:0;height:130px;background:{pal["acc"]};color:#fff;display:flex;flex-direction:column;justify-content:center;padding:0 60px">'
               f'<div style="font:800 28px Montserrat;letter-spacing:.24em;opacity:.8">{b.get("kicker", "THE BOOKS")}</div>'
               f'<div style="font:900 52px \'Playfair Display\'">{b.get("title", "Chelsea FC · Accounts")}</div></div>'
               f'{lines}{"".join(body)}</div>')
    js = [f'tl.fromTo({_q(P, "pg")}, {{scale: 1, rotation: -1.5}}, {{scale: 1.07, rotation: .5, duration: {cx.dur + .3:.2f}, ease: "none"}}, 0);']
    if not b.get("instant"):
        js.append(f'tl.fromTo({_q(P, "pg")}, {{y: 900}}, {{y: 0, duration: .45, ease: "expo.out"}}, 0.02);')
    cues = []
    if b.get("strike", True):
        js.append(f'tl.fromTo({_q(P, "strike")}, {{scaleX: 0}}, {{scaleX: 1, duration: .22, ease: "power2.in"}}, {ts - .25:.2f});')
        cues.append((ts - .1, "thud"))
    else:
        js.append(f'tl.set({_q(P, "strike")}, {{scaleX: 0}}, 0);')
    if new:
        js.append(f'tl.set({_q(P, "new")}, {{opacity: 0}}, 0);tl.fromTo({_q(P, "new")}, {{opacity: 0, scale: 1.8, rotation: -14}}, '
                  f'{{opacity: 1, scale: 1, rotation: -6, duration: .3, ease: "back.out(2)"}}, {ts:.2f});')
        cues.append((ts, "stamp"))
    if b.get("note"):
        tn = T(cx, b, "w_note", ts + .5)
        js.append(f'tl.set({_q(P, "note")}, {{opacity: 0}}, 0);tl.fromTo({_q(P, "note")}, {{opacity: 0, y: 30}}, {{opacity: 1, y: 0, duration: .3, ease: "power3.out"}}, {tn:.2f});')
    return "".join(out), "".join(js), cues


# ------------------------------------------------------------------ rewind
def art_rewind(cx, b, P):
    """VHS-style rewind: the year spins back from `from_year` to `year`, then the month lands. b: from_year, year, month, w_land."""
    pal = cx.pal
    y1, y0 = b.get("from_year", 2026), b["year"]
    tl_ = T(cx, b, "w_land", cx.dur * .6)
    out = [f'<div id="{P("bg")}" style="position:absolute;inset:0;background:radial-gradient(ellipse at 50% 45%,#1b2f66,#03060f 70%)"></div>',
           '<div style="position:absolute;inset:0;background:repeating-linear-gradient(180deg,rgba(255,255,255,.05) 0 2px,rgba(0,0,0,0) 2px 6px)"></div>',
           f'<div id="{P("rw")}" style="position:absolute;left:0;right:0;top:420px;text-align:center;font:900 54px Montserrat;letter-spacing:.2em;color:{pal["hi"]}">◀◀ REWIND</div>',
           f'<div id="{P("yr")}" style="position:absolute;left:0;right:0;top:500px;text-align:center;font:400 400px \'League Gothic\';line-height:1;color:#fff;'
           f'text-shadow:-8px 0 0 rgba(255,40,80,.55),8px 0 0 rgba(60,200,255,.55)">{y1}</div>',
           f'<div id="{P("mo")}" style="position:absolute;left:0;right:0;top:930px;text-align:center"><span class="chip" style="font-size:72px">{b.get("month", "JANUARY")}</span></div>']
    js = [f'(function(){{ const o = {{v: {y1}}}, el = document.querySelector("#{P("yr")}"); '
          f'tl.fromTo(o, {{v: {y1}}}, {{v: {y0}, duration: {max(tl_ - .15, .4):.2f}, ease: "power2.inOut", onUpdate: () => {{ el.textContent = Math.round(o.v); }} }}, 0.05); }})();',
          f'tl.fromTo({_q(P, "yr")}, {{filter: "blur(10px)", scaleY: 1.15}}, {{filter: "blur(0px)", scaleY: 1, duration: .2, ease: "power2.out"}}, {tl_ - .1:.2f});',
          f'tl.fromTo({_q(P, "rw")}, {{opacity: 1}}, {{opacity: .15, duration: .12, repeat: {max(int(tl_ / .24), 1)}, yoyo: true, ease: "none"}}, 0);',
          f'tl.set({_q(P, "rw")}, {{opacity: 0}}, {tl_:.2f});',
          f'tl.set({_q(P, "mo")}, {{opacity: 0}}, 0);tl.fromTo({_q(P, "mo")}, {{opacity: 0, scale: .5}}, {{opacity: 1, scale: 1, duration: .35, ease: "back.out(2)"}}, {tl_:.2f});',
          f'tl.fromTo({_q(P, "bg")}, {{scale: 1.3}}, {{scale: 1, duration: {cx.dur:.2f}, ease: "power2.out"}}, 0);']
    return "".join(out), "".join(js), [(0.05, "riser"), (tl_, "boom")]


# ------------------------------------------------------------------ shirt
def _shirt_svg(c1, c2, name, num, w=640):
    path = "M150 40 L240 6 Q300 44 360 6 L450 40 L566 168 L486 246 L444 204 L444 600 L156 600 L156 204 L114 246 L34 168 Z"
    stripes = "".join(f'<rect x="{x}" y="0" width="44" height="620" fill="{c2}"/>' for x in range(150, 460, 88))
    return (f'<svg width="{w}" height="{w * 620 / 600:.0f}" viewBox="0 0 600 620">'
            f'<defs><clipPath id="sc{name}"><path d="{path}"/></clipPath>'
            f'<linearGradient id="sh{name}" x1="0" x2="1"><stop offset="0" stop-color="#000" stop-opacity=".35"/><stop offset=".5" stop-color="#000" stop-opacity="0"/>'
            f'<stop offset="1" stop-color="#000" stop-opacity=".35"/></linearGradient></defs>'
            f'<g clip-path="url(#sc{name})"><rect width="600" height="620" fill="{c1}"/>{stripes}<rect width="600" height="620" fill="url(#sh{name})"/></g>'
            f'<path d="{path}" fill="none" stroke="rgba(0,0,0,.4)" stroke-width="6"/>'
            f'<text x="300" y="190" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="{min(64, int(300 / (0.75 * max(len(name), 1))))}" fill="#fff" stroke="#111" stroke-width="3" paint-order="stroke">{name}</text>'
            f'<text x="300" y="430" text-anchor="middle" font-family="League Gothic" font-size="250" fill="#fff" stroke="#111" stroke-width="5" paint-order="stroke">{num}</text></svg>')


def art_shirt(cx, b, P):
    """Back of a player's shirt + info chips. b: name, num, c1, c2, club, chips=[(text, word)]."""
    pal = cx.pal
    out = [stadium(P, pal, tint=b.get("tint"))]
    out.append(f'<div id="{P("sh")}" style="position:absolute;left:220px;top:{b.get("y", 440)}px">{_shirt_svg(b.get("c1", "#f26b0f"), b.get("c2", "#111"), b["name"], b["num"])}</div>')
    if b.get("club"):
        out.append(f'<div id="{P("club")}" style="position:absolute;left:0;right:0;top:{b.get("y", 440) - 90}px;text-align:center;font:800 40px Montserrat;letter-spacing:.22em;color:#fff">{b["club"]}</div>')
    js = [_drift(P, cx), f'tl.fromTo({_q(P, "sh")}, {{y: 160, opacity: 0, rotation: 4}}, {{y: 0, opacity: 1, rotation: -1, duration: .45, ease: "expo.out"}}, 0.02);'
          f'tl.fromTo({_q(P, "sh")}, {{scale: 1}}, {{scale: 1.06, duration: {cx.dur:.2f}, ease: "none"}}, 0);']
    if b.get("club"):
        js.append(f'tl.fromTo({_q(P, "club")}, {{opacity: 0, scale: 1.3}}, {{opacity: 1, scale: 1, duration: .5, ease: "expo.out"}}, .1);')
    cues = [(0.05, "whoosh")]
    for k, (txt, w) in enumerate(b.get("chips", [])):
        cid = P(f"ch{k}")
        nch = len(b["chips"])
        x = 540 + (k - (nch - 1) / 2) * 320 - 200
        out.append(f'<div id="{cid}" style="position:absolute;left:{x:.0f}px;width:400px;white-space:nowrap;text-align:center;top:{b.get("y", 440) + 690}px"><span class="chip" style="font-size:46px">{txt}</span></div>')
        t = cx.t(w) if isinstance(w, str) else w
        js.append(f'tl.set("#{cid}", {{opacity: 0}}, 0);tl.fromTo("#{cid}", {{opacity: 0, scale: .4}}, {{opacity: 1, scale: 1, duration: .3, ease: "back.out(2)"}}, {t:.2f});')
        cues.append((t, "pop"))
    return "".join(out), "".join(js), cues


# ------------------------------------------------------------------ bid war
def art_bidwar(cx, b, P):
    """Two clubs chase one signing. b: a=(name, colour, status), c=(name, colour, status),
    a_from (start % of the first club's deal bar), a_to, w_a (bar fills), w_c (second club slams in, first club's bar empties)."""
    pal = cx.pal
    (an, acol, ast), (cn, ccol, cst) = b["a"], b["c"]
    ta = T(cx, b, "w_a", .3)
    tc = T(cx, b, "w_c", None) if b.get("w_c") else None
    out = [stadium(P, pal)]

    def card(i, name, col, status, y):
        return (f'<div id="{P(i)}" style="position:absolute;left:90px;top:{y}px;width:900px;padding:34px 40px;{panel_css(pal)};border-left:16px solid {col}">'
                f'<div style="display:flex;justify-content:space-between;align-items:baseline">'
                f'<span style="font:400 110px \'League Gothic\';color:#fff">{name}</span>'
                f'<span id="{P(i + "s")}" style="font:900 34px Montserrat;letter-spacing:.14em;color:{col};filter:brightness(1.4)">{status}</span></div>'
                f'<div style="margin-top:18px;height:34px;border-radius:17px;background:rgba(255,255,255,.12);overflow:hidden">'
                f'<div id="{P(i + "b")}" style="width:100%;height:100%;border-radius:17px;background:{col};transform-origin:0 50%"></div></div>'
                f'<div style="margin-top:10px;font:800 26px Montserrat;letter-spacing:.2em;color:rgba(255,255,255,.55)">DEAL PROGRESS</div></div>')
    out.append(card("ca", an, acol, ast, 420))
    out.append(card("cc", cn, ccol, cst, 830))
    a0, a1 = b.get("a_from", 0) / 100, b.get("a_to", 90) / 100
    js = [_drift(P, cx),
          f'tl.fromTo({_q(P, "ca")}, {{x: -1000}}, {{x: 0, duration: .4, ease: "expo.out", immediateRender: true}}, {0.02 if b.get("instant") else max(ta - .3, .02):.2f});',
          (f'tl.set({_q(P, "cab")}, {{scaleX: {a1}}}, 0);' if b.get("instant") else
           f'tl.fromTo({_q(P, "cab")}, {{scaleX: {a0}}}, {{scaleX: {a1}, duration: .8, ease: "power2.out", immediateRender: true}}, {ta:.2f});'),
          f'tl.set({_q(P, "cc")}, {{opacity: 0}}, 0);']
    cues = [(ta, "whoosh")]
    if tc is not None:
        js += [f'tl.fromTo({_q(P, "cc")}, {{opacity: 0, x: 1000, scale: 1.1}}, {{opacity: 1, x: 0, scale: 1, duration: .3, ease: "expo.out"}}, {tc - .1:.2f});',
               f'tl.fromTo({_q(P, "ccb")}, {{scaleX: 0}}, {{scaleX: 1, duration: .45, ease: "power3.out", immediateRender: true}}, {tc + .1:.2f});',
               f'tl.to({_q(P, "cab")}, {{scaleX: 0, duration: .45, ease: "power3.in"}}, {tc + .1:.2f});',
               f'tl.to({_q(P, "ca")}, {{opacity: .4, duration: .4}}, {tc + .2:.2f});']
        cues.append((tc, "boom"))
    return "".join(out), "".join(js), cues


# ------------------------------------------------------------------ flight
def art_flight(cx, b, P):
    """A flight path between two cities on a dark map. b: a=(name, x, y), c=(name, x, y), w_go, dist label."""
    pal = cx.pal
    (an, ax, ay), (cn, ccx, ccy) = b["a"], b["c"]
    tg = T(cx, b, "w_go", .3)
    dur = b.get("fly", 1.3)
    mx, my = (ax + ccx) / 2 + 120, min(ay, ccy) - 260
    pts = [((1 - t) ** 2 * ax + 2 * (1 - t) * t * mx + t * t * ccx, (1 - t) ** 2 * ay + 2 * (1 - t) * t * my + t * t * ccy) for t in [i / 200 for i in range(201)]]
    L = sum(math.dist(pts[i], pts[i + 1]) for i in range(200))
    grid = "".join(f'<div style="position:absolute;left:0;right:0;top:{y}px;height:1px;background:rgba(127,211,255,.08)"></div>' for y in range(100, 1920, 120)) + \
           "".join(f'<div style="position:absolute;top:0;bottom:0;left:{x}px;width:1px;background:rgba(127,211,255,.08)"></div>' for x in range(60, 1080, 120))
    dots = "".join(f'<div style="position:absolute;left:{x - 16}px;top:{y - 16}px;width:32px;height:32px;border-radius:50%;background:{pal["hi"]};box-shadow:0 0 30px {pal["hi"]}"></div>'
                   f'<div style="position:absolute;left:{x - 200}px;width:400px;top:{y + 30}px;text-align:center;font:900 46px Montserrat;letter-spacing:.12em;color:#fff">{n}</div>'
                   for n, x, y in ((an, ax, ay), (cn, ccx, ccy)))
    plane = (f'<svg id="{P("pl")}" width="110" height="110" viewBox="-50 -50 100 100" style="position:absolute;left:{ax - 55}px;top:{ay - 55}px">'
             f'<path d="M45 0 L10 -8 L-10 -40 L-20 -40 L-8 -8 L-30 -6 L-40 -18 L-46 -18 L-40 0 L-46 18 L-40 18 L-30 6 L-8 8 L-20 40 L-10 40 L10 8 Z" fill="#fff"/></svg>')
    out = [f'<div id="{P("map")}" style="position:absolute;inset:0;background:radial-gradient(ellipse at 50% 50%,#0f2350,#020714 75%)">{grid}</div>',
           f'<svg style="position:absolute;inset:0" width="1080" height="1920"><path id="{P("arc")}" d="M{ax} {ay} Q{mx:.0f} {my:.0f} {ccx} {ccy}" fill="none" '
           f'stroke="{pal["hi"]}" stroke-width="8" stroke-linecap="round" stroke-dasharray="{L:.0f}" stroke-dashoffset="{L:.0f}"/></svg>',
           dots, plane]
    if b.get("dist"):
        out.append(f'<div id="{P("ds")}" style="position:absolute;left:0;right:0;top:{b.get("dist_y", 380)}px;text-align:center;font:400 130px \'League Gothic\';color:#fff">{b["dist"]}</div>')
    js = [f'tl.fromTo({_q(P, "map")}, {{scale: 1.15}}, {{scale: 1, duration: {cx.dur:.2f}, ease: "power1.out"}}, 0);',
          f'(function(){{ const o = {{p: 0}}, pl = document.querySelector("#{P("pl")}"), arc = document.querySelector("#{P("arc")}"); '
          f'const ax={ax}, ay={ay}, mx={mx:.1f}, my={my:.1f}, cx_={ccx}, cy_={ccy}, L={L:.1f}; '
          f'const upd = () => {{ const t = o.p, u = 1 - t; const x = u*u*ax + 2*u*t*mx + t*t*cx_, y = u*u*ay + 2*u*t*my + t*t*cy_; '
          f'const dx = 2*u*(mx-ax) + 2*t*(cx_-mx), dy = 2*u*(my-ay) + 2*t*(cy_-my); '
          f'pl.style.transform = "translate(" + (x-ax) + "px," + (y-ay) + "px) rotate(" + (Math.atan2(dy, dx)*180/Math.PI) + "deg)"; '
          f'arc.style.strokeDashoffset = L*(1-t); }}; upd(); '
          f'tl.fromTo(o, {{p: 0}}, {{p: 1, duration: {dur}, ease: "power1.inOut", onUpdate: upd, immediateRender: true}}, {tg:.2f}); }})();']
    if b.get("dist"):
        js.append(f'tl.set({_q(P, "ds")}, {{opacity: 0}}, 0);tl.fromTo({_q(P, "ds")}, {{opacity: 0, y: -30}}, {{opacity: 1, y: 0, duration: .3}}, {tg + dur * .6:.2f});')
    return "".join(out), "".join(js), [(tg, "whoosh"), (tg + dur * .6, "pop")]


# ------------------------------------------------------------------ contract
def art_contract(cx, b, P):
    """A player contract. b: fields=[(label, value)], hl (index of the highlighted field), w_hl, w_sign, title."""
    pal = cx.pal
    th = T(cx, b, "w_hl", cx.dur * .5)
    tsg = T(cx, b, "w_sign", th + .5)
    rows = []
    for k, (lab, val) in enumerate(b["fields"]):
        is_hl = k == b.get("hl", -1)
        rows.append(f'<div style="position:relative;display:flex;justify-content:space-between;align-items:baseline;padding:16px 10px;border-bottom:2px solid rgba(0,0,0,.12)">'
                    + (f'<div id="{P("mk")}" style="position:absolute;left:-14px;right:-14px;top:6px;bottom:6px;border-radius:10px;background:{pal["hi"]};opacity:.55;transform-origin:0 50%"></div>' if is_hl else '')
                    + f'<span style="position:relative;font:800 32px Montserrat;letter-spacing:.14em;color:#6b6b6b">{lab}</span>'
                    f'<span style="position:relative;font:{"400 92px" if is_hl else "400 64px"} \'League Gothic\';color:#16181d">{val}</span></div>')
    sig = ('<svg width="420" height="120" viewBox="0 0 420 120" style="position:absolute;right:60px;bottom:40px">'
           f'<path id="{P("sig")}" d="M10 80 C40 20 60 20 70 70 C80 110 100 30 130 50 C150 64 150 90 170 70 C200 40 210 90 240 60 C260 40 290 40 300 66 C320 96 360 30 410 50" '
           'fill="none" stroke="#1a2f7a" stroke-width="6" stroke-linecap="round" stroke-dasharray="700" stroke-dashoffset="700"/></svg>')
    out = [stadium(P, pal, lights=False),
           f'<div id="{P("doc")}" style="position:absolute;left:120px;top:340px;width:840px;height:900px;border-radius:12px;background:#f7f5ef;padding:50px 56px;box-sizing:border-box;'
           f'box-shadow:0 40px 90px rgba(0,0,0,.7)">'
           f'<div style="font:900 30px Montserrat;letter-spacing:.3em;color:#8a8a8a">{b.get("kicker", "PROFESSIONAL PLAYER")}</div>'
           f'<div style="font:900 74px \'Playfair Display\';color:#16181d;margin:6px 0 20px">{b.get("title", "Contract")}</div>{"".join(rows)}'
           f'<div style="position:absolute;left:56px;bottom:60px;font:800 26px Montserrat;letter-spacing:.2em;color:#8a8a8a">SIGNED</div>{sig}</div>']
    js = [f'tl.fromTo({_q(P, "doc")}, {{y: 700, rotation: 6}}, {{y: 0, rotation: -2, duration: .45, ease: "expo.out"}}, 0.02);',
          f'tl.fromTo({_q(P, "doc")}, {{scale: 1}}, {{scale: 1.08, duration: {cx.dur:.2f}, ease: "none"}}, 0);',
          f'tl.fromTo({_q(P, "mk")}, {{scaleX: 0}}, {{scaleX: 1, duration: .3, ease: "power2.out", immediateRender: true}}, {th:.2f});',
          f'tl.fromTo({_q(P, "sig")}, {{strokeDashoffset: 700}}, {{strokeDashoffset: 0, duration: .6, ease: "power1.inOut", immediateRender: true}}, {tsg:.2f});']
    return "".join(out), "".join(js), [(0.05, "whoosh"), (th, "pop")]
