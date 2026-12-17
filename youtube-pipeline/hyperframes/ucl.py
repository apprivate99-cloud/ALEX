"""Champions League simulation kit (vertical 1080x1920): every UCL winner since 1992/93 in one knockout.

Team tiles use club colours + short name + year (no badges). A starry night backdrop.
Scenes: ucl_grid (34-tile wall + optional rule chips), ucl_rows (a round's results, rows reveal in turn),
ucl_card (one big match: score / goal-by-goal / mystery '?-?' / winner stamp), ucl_odds (10,000-run bars).
Layout: header label y300, content y400-1290, captions y1330+.
"""
import random
from scenes import shake
from paycheck2 import T, _scene2

SILVER, ICE = "#cfe0ff", "#7fb2ff"
# club -> (short name, bg, band, text)
TEAM = {
    "MAR": ("MARSEILLE", "#2faee0", "#ffffff", "#ffffff"), "MIL": ("MILAN", "#c8102e", "#111111", "#ffffff"),
    "AJA": ("AJAX", "#ffffff", "#d2122e", "#d2122e"), "JUV": ("JUVENTUS", "#111111", "#ffffff", "#ffffff"),
    "BVB": ("DORTMUND", "#fde100", "#111111", "#111111"), "RMA": ("REAL MADRID", "#ffffff", "#00529f", "#00529f"),
    "MUN": ("MAN UTD", "#da291c", "#111111", "#ffffff"), "BAY": ("BAYERN", "#dc052d", "#ffffff", "#ffffff"),
    "POR": ("PORTO", "#0057a8", "#ffffff", "#ffffff"), "LIV": ("LIVERPOOL", "#c8102e", "#00b2a9", "#ffffff"),
    "BAR": ("BARCELONA", "#a50044", "#004d98", "#ffffff"), "INT": ("INTER", "#0068a8", "#111111", "#ffffff"),
    "CHE": ("CHELSEA", "#034694", "#ffffff", "#ffffff"), "MCI": ("MAN CITY", "#6cabdd", "#1c2c5b", "#1c2c5b"),
    "PSG": ("PSG", "#004170", "#da291c", "#ffffff"),
}
WINNERS = [("MAR", 1993), ("MIL", 1994), ("AJA", 1995), ("JUV", 1996), ("BVB", 1997), ("RMA", 1998), ("MUN", 1999), ("RMA", 2000),
           ("BAY", 2001), ("RMA", 2002), ("MIL", 2003), ("POR", 2004), ("LIV", 2005), ("BAR", 2006), ("MIL", 2007), ("MUN", 2008),
           ("BAR", 2009), ("INT", 2010), ("BAR", 2011), ("CHE", 2012), ("BAY", 2013), ("RMA", 2014), ("BAR", 2015), ("RMA", 2016),
           ("RMA", 2017), ("RMA", 2018), ("LIV", 2019), ("BAY", 2020), ("CHE", 2021), ("RMA", 2022), ("MCI", 2023), ("RMA", 2024),
           ("PSG", 2025), ("PSG", 2026)]


def world(P):
    rnd = random.Random(5)
    stars = "".join(f'<div style="position:absolute;left:{rnd.randint(0, 1080)}px;top:{rnd.randint(0, 1920)}px;width:{s}px;height:{s}px;border-radius:50%;'
                    f'background:#fff;opacity:{rnd.choice((.25, .4, .6, .9))}"></div>' for s in (rnd.choice((2, 2, 3, 4)) for _ in range(140)))
    return ('<div style="position:absolute;inset:-60px;background:radial-gradient(ellipse at 50% 38%,#1b3a8c 0%,#0b1a4a 45%,#05070d 100%)"></div>'
            + stars +
            '<div style="position:absolute;left:90px;top:420px;width:900px;height:900px;border-radius:50%;border:2px solid rgba(207,224,255,.10);'
            'box-shadow:0 0 120px rgba(127,178,255,.15) inset"></div>')


def tile(key, year, w, h, big=False):
    name, bg, band, col = TEAM[key]
    bh = max(8, int(h * .12))
    ns = int(min(h * (.3 if big else .27), (w - 26) / (max(len(name), 4) * .8)))
    ys = int(min(h * (.36 if big else .34), (w - 26) / (max(len(str(year)), 4) * .8)))
    return (f'<div style="position:relative;width:{w}px;height:{h}px;border-radius:{max(12, h // 7)}px;background:{bg};overflow:hidden;'
            f'border:3px solid rgba(255,255,255,.35);box-shadow:0 10px 26px rgba(0,0,0,.5)">'
            f'<div style="position:absolute;left:0;right:0;bottom:0;height:{bh}px;background:{band}"></div>'
            f'<div style="position:absolute;left:0;right:0;top:0;bottom:{bh}px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:{h // 30}px">'
            f'<div style="font:900 {ns}px Montserrat;line-height:1;color:{col};white-space:nowrap">{name}</div>'
            f'<div style="font:800 {ys}px Montserrat;line-height:1;color:{col};opacity:.85;white-space:nowrap">{year}</div></div></div>')


def _rise(sel, t, y=60, d=.3):
    return (f'tl.set("{sel}", {{opacity: 0}}, 0);tl.fromTo("{sel}", {{opacity: 0, y: {y}, scale: .9}}, '
            f'{{opacity: 1, y: 0, scale: 1, duration: {d}, ease: "back.out(1.8)"}}, {t:.2f});')


def _title(P, text, top=400, size=58, col=SILVER):
    return (f'<div id="{P("ti")}" style="position:absolute;left:0;right:0;top:{top}px;text-align:center"><span style="display:inline-block;padding:8px 34px;'
            f'border-radius:20px;background:rgba(5,7,13,.7);border:3px solid {col};font:900 {size}px Montserrat;letter-spacing:.06em;color:#fff;white-space:nowrap">{text}</span></div>')


def art_ucl_grid(cx, b, P):
    """The 34-winner wall. b: hook (html, top), chips=[(text, word)] -> grid dims and rule chips stack over it."""
    cols, pw, ph, tw, th = 5, 204, 112, 190, 100
    top = b.get("grid_top", 500)
    out, js = [], []
    for i, (k, y) in enumerate(WINNERS):
        r, c = divmod(i, cols)
        n_in_row = min(cols, len(WINNERS) - r * cols)
        x0 = (1080 - ((n_in_row - 1) * pw + tw)) // 2
        tid = P(f"t{i}")
        out.append(f'<div id="{tid}" style="position:absolute;left:{x0 + c * pw}px;top:{top + r * ph}px">{tile(k, y, tw, th)}</div>')
        js.append(f'tl.fromTo("#{tid}", {{opacity: 0, scale: .4, rotation: {(-8, 6, -4, 8, -6)[i % 5]}}}, '
                  f'{{opacity: 1, scale: 1, rotation: 0, duration: .25, ease: "back.out(2)"}}, {b.get("t0", 0) + i * .03:.2f});' if b.get("fly", True) else "")
    grid = f'<div id="{P("g")}" style="position:absolute;inset:0">{"".join(out)}</div>'
    hook = (f'<div style="position:absolute;left:30px;right:30px;top:{b.get("hook_top", 300)}px;text-align:center;font:900 {b.get("hook_size", 70)}px Montserrat;'
            f'line-height:1.05;color:#fff;text-shadow:0 6px 24px rgba(0,0,0,.7)">{b["hook"]}</div>') if b.get("hook") else ""
    cues = [(0.0, "boom"), (.2, "riser")] if b.get("fly", True) else []
    chips = b.get("chips", [])
    if chips:
        t0 = T(cx, {"w": chips[0][1]}, "w", .3)
        js.append(f'tl.to("#{P("g")}", {{opacity: .22, duration: .3}}, {t0 - .1:.2f});')
        ctop = 840 - (len(chips) * 150) // 2
        for k, (txt, w) in enumerate(chips):
            t = T(cx, {"w": w}, "w", t0 + k)
            cid = P(f"c{k}")
            out_c = (f'<div id="{cid}" style="position:absolute;left:0;right:0;top:{ctop + k * 150}px;text-align:center"><span style="display:inline-block;padding:14px 40px;'
                     f'border-radius:22px;background:#0b1a4a;border:4px solid {ICE};font:900 64px Montserrat;color:#fff;white-space:nowrap;'
                     f'box-shadow:0 14px 36px rgba(0,0,0,.6)">{txt}</span></div>')
            grid += out_c
            js.append(_rise(f"#{cid}", t, 50))
            cues.append((t, "pop"))
    return _scene2(cx, b, P, world(P), grid + hook, "".join(js), cues)


def _score_box(P, sid, a, b_, note, w, h, size):
    return (f'<div style="width:{w}px;height:{h}px;border-radius:{h // 6}px;background:rgba(5,7,13,.85);border:3px solid rgba(207,224,255,.4);'
            f'display:flex;flex-direction:column;align-items:center;justify-content:center">'
            f'<div id="{P(sid)}" style="font:900 {size}px Montserrat;line-height:1;color:#fff;white-space:nowrap">{a}–{b_}</div>'
            + (f'<div style="margin-top:4px;font:800 {max(18, size // 3)}px Montserrat;letter-spacing:.06em;color:{ICE};white-space:nowrap">{note}</div>' if note else "")
            + '</div>')


def art_ucl_rows(cx, b, P):
    """A round's results. rows=[(keyA, yearA, goalsA, goalsB, keyB, yearB, note, word|None)]; loser dims after reveal.
    b: title, gap (s between untimed rows), hl=[(row index, word)] pulses a row."""
    rows = b["rows"]
    n = len(rows)
    title_top = 400
    top0 = 510
    pitch = min(190, (1290 - top0) // n)
    th = pitch - 14
    tw, sw = 360, 190
    x0 = (1080 - (2 * tw + sw + 40)) // 2
    out = [_title(P, b["title"], title_top)]
    js = [_rise(f"#{P('ti')}", .05, 30)]
    cues = [(.05, "whoosh")]
    t_prev = T(cx, b, "w_go", .35) - b.get("gap", .3)
    for i, (ka, ya, ga, gb, kb, yb, note, w) in enumerate(rows):
        t = T(cx, {"w": w}, "w", t_prev + b.get("gap", .3)) if w else t_prev + b.get("gap", .3)
        t_prev = t
        rid = P(f"r{i}")
        y = top0 + i * pitch
        size = int(th * .48) if n > 4 else int(th * .42)
        out.append(f'<div id="{rid}" style="position:absolute;left:{x0}px;top:{y}px;display:flex;align-items:center;gap:20px">'
                   f'<div id="{rid}a">{tile(ka, ya, tw, th, n <= 4)}</div>'
                   f'{_score_box(P, f"s{i}", ga, gb, note, sw, th, size)}'
                   f'<div id="{rid}b">{tile(kb, yb, tw, th, n <= 4)}</div></div>')
        lose = "a" if ga < gb or (note.startswith("PENS") and int(note.split()[-1].split("-")[0]) < int(note.split()[-1].split("-")[1])) else "b"
        js.append(f'tl.set("#{rid}", {{opacity: 0}}, 0);tl.fromTo("#{rid}", {{opacity: 0, x: {(-1) ** i * 220}}}, {{opacity: 1, x: 0, duration: .26, ease: "expo.out"}}, {t:.2f});'
                  f'tl.to("#{rid}{lose}", {{opacity: .3, filter: "grayscale(1)", scale: .94, duration: .25}}, {t + .45:.2f});')
        cues.append((t, "pop" if n > 4 else "whoosh"))
    for i, w in b.get("hl", []):
        t = T(cx, {"w": w}, "w", 1)
        js.append(f'tl.to("#{P(f"r{i}")}", {{scale: 1.06, duration: .14, yoyo: true, repeat: 3, ease: "power1.inOut"}}, {t:.2f});')
        cues.append((t, "thud"))
    return _scene2(cx, b, P, world(P), "".join(out), "".join(js), cues)


def art_ucl_card(cx, b, P):
    """One big match. b: title, a=(key, year), c=(key, year), score=(ga, gb) or None (mystery), goals='ABAB..' (goal order),
    w_in, w_score, w_end (goals spread w_score..w_end), note (e.g. 'AFTER EXTRA TIME'), stamp (winner stamp text), w_stamp,
    tag=(text, word) chip under the score, champion=True for a confetti burst."""
    ti, ts = T(cx, b, "w_in", .1), T(cx, b, "w_score", cx.dur * .5)
    (ka, ya), (kc, yc) = b["a"], b["c"]
    tw, th = 420, 280
    out = [_title(P, b["title"], 400, b.get("title_size", 58), b.get("title_col", SILVER))]
    out.append(f'<div id="{P("A")}" style="position:absolute;left:{540 - 40 - tw}px;top:500px">{tile(ka, ya, tw, th, True)}</div>'
               f'<div id="{P("C")}" style="position:absolute;left:580px;top:500px">{tile(kc, yc, tw, th, True)}</div>'
               f'<div id="{P("vs")}" style="position:absolute;left:490px;top:600px;width:100px;height:80px;border-radius:40px;background:#05070d;'
               f'border:3px solid {ICE};display:flex;align-items:center;justify-content:center;font:900 40px Montserrat;color:#fff">VS</div>')
    mystery = b.get("score") is None
    sc = "?–?" if mystery else "0–0"
    out.append(f'<div id="{P("sb")}" style="position:absolute;left:0;right:0;top:900px;text-align:center">'
               f'<div id="{P("s")}" style="display:inline-block;padding:4px 50px;border-radius:30px;background:rgba(5,7,13,.8);border:4px solid {ICE};'
               f'font:900 170px Montserrat;line-height:1.1;color:#fff;white-space:nowrap">{sc}</div></div>')
    js = [_rise(f"#{P('ti')}", .05, 30),
          f'tl.fromTo("#{P("A")}", {{opacity: 0, x: -500}}, {{opacity: 1, x: 0, duration: .35, ease: "expo.out"}}, {ti:.2f});'
          f'tl.fromTo("#{P("C")}", {{opacity: 0, x: 500}}, {{opacity: 1, x: 0, duration: .35, ease: "expo.out"}}, {ti + .12:.2f});'
          f'tl.fromTo("#{P("vs")}", {{opacity: 0, scale: 2.4}}, {{opacity: 1, scale: 1, duration: .25, ease: "back.out(2)"}}, {ti + .35:.2f});',
          _rise(f"#{P('sb')}", ts if not b.get("goals") else min(ts, ti + .6), 40)]
    cues = [(ti, "whoosh"), (ti + .35, "thud")]
    if mystery:
        js.append(f'tl.to("#{P("s")}", {{scale: 1.08, duration: .3, yoyo: true, repeat: {int(cx.dur / .6)}, ease: "sine.inOut"}}, {ts + .3:.2f});')
    else:
        ga, gb = b["score"]
        seq = b.get("goals") or ("A" * ga + "B" * gb)
        te = T(cx, b, "w_end", ts + .2 * len(seq))
        a = c = 0
        for k, g in enumerate(seq):
            t = ts + (te - ts) * (k / max(1, len(seq) - 1) if len(seq) > 1 else 0)
            a, c = (a + 1, c) if g == "A" else (a, c + 1)
            js.append(f'tl.call(() => {{ document.querySelector("#{P("s")}").textContent = "{a}–{c}"; }}, null, {t:.2f});'
                      f'tl.fromTo("#{P("s")}", {{scale: 1.3}}, {{scale: 1, duration: .25, ease: "back.out(2)"}}, {t:.2f});'
                      f'tl.fromTo("#{P("A" if g == "A" else "C")}", {{y: -30}}, {{y: 0, duration: .3, ease: "bounce.out"}}, {t:.2f});'
                      + shake(cx, t, 10))
            cues.append((t, "boom"))
        js.append(f'tl.call(() => {{ document.querySelector("#{P("s")}").textContent = "0–0"; }}, null, 0);')
        lose = "C" if ga > gb or b.get("a_wins") else "A"
        win = "A" if lose == "C" else "C"
        tst = T(cx, b, "w_stamp", te + .4)
        js.append(f'tl.to("#{P(lose)}", {{opacity: .3, filter: "grayscale(1)", scale: .92, duration: .3}}, {tst:.2f});'
                  f'tl.to("#{P(win)}", {{scale: 1.06, duration: .3, ease: "back.out(2)"}}, {tst:.2f});')
        if b.get("stamp"):
            wx = 540 - 40 - tw if win == "A" else 580
            out.append(f'<div id="{P("st")}" style="position:absolute;left:{wx}px;width:{tw}px;top:800px;text-align:center"><span style="display:inline-block;'
                       f'padding:6px 24px;border-radius:14px;background:{ICE};font:900 44px Montserrat;color:#05070d;white-space:nowrap;transform:rotate(-4deg)">{b["stamp"]}</span></div>')
            js.append(f'tl.set("#{P("st")}", {{opacity: 0}}, 0);tl.fromTo("#{P("st")}", {{opacity: 0, scale: 2}}, {{opacity: 1, scale: 1, duration: .25, ease: "back.out(2)"}}, {tst:.2f});')
            cues.append((tst, "stamp"))
        if b.get("champion"):
            rnd = random.Random(3)
            conf = "".join(f'<div class="{P("cf")}" style="position:absolute;left:{rnd.randint(40, 1040)}px;top:{rnd.randint(-200, 200)}px;width:{rnd.randint(12, 22)}px;'
                           f'height:{rnd.randint(22, 36)}px;background:{rnd.choice((SILVER, ICE, "#ffffff", "#6cabdd", "#1c2c5b"))};border-radius:3px"></div>' for _ in range(70))
            out.append(f'<div id="{P("cfw")}" style="position:absolute;inset:0;overflow:hidden">{conf}</div>')
            js.append(f'tl.set("#{P("cfw")}", {{opacity: 0}}, 0);tl.set("#{P("cfw")}", {{opacity: 1}}, {tst:.2f});'
                      f'tl.fromTo(".{P("cf")}", {{y: 0, rotation: 0}}, {{y: 1500, rotation: 540, duration: 3, ease: "power1.in", stagger: .015}}, {tst:.2f});')
    if b.get("note"):
        tn = T(cx, b, "w_note", ts + .3)
        out.append(f'<div id="{P("nt")}" style="position:absolute;left:0;right:0;top:1110px;text-align:center;font:900 40px Montserrat;letter-spacing:.12em;color:{ICE}">{b["note"]}</div>')
        js.append(_rise(f"#{P('nt')}", tn, 20))
    if b.get("tag"):
        txt, w = b["tag"]
        tt = T(cx, {"w": w}, "w", ts + .5)
        out.append(f'<div id="{P("tg")}" style="position:absolute;left:30px;right:30px;top:1180px;text-align:center"><span style="display:inline-block;padding:12px 34px;'
                   f'border-radius:20px;background:#fff;font:900 {b.get("tag_size", 52)}px Montserrat;color:#05070d;white-space:nowrap">{txt}</span></div>')
        js.append(_rise(f"#{P('tg')}", tt, 30))
        cues.append((tt, "pop"))
    return _scene2(cx, b, P, world(P), "".join(out), "".join(js), cues)


def art_ucl_odds(cx, b, P):
    """'10,000 simulations' bars. rows=[(key, year, pct, word|None)]; b: title, q (question text), w_q."""
    rows = b["rows"]
    out = [_title(P, b["title"], 400)]
    js, cues = [_rise(f"#{P('ti')}", .05, 30)], [(.05, "whoosh")]
    vmax = max(r[2] for r in rows)
    t_prev = T(cx, b, "w_go", .4) - .35
    for i, (k, y, pct, w) in enumerate(rows):
        t = T(cx, {"w": w}, "w", t_prev + .35) if w else t_prev + .35
        t_prev = t
        rid = P(f"r{i}")
        yy = 520 + i * 125
        name, bg, band, col = TEAM[k]
        bw = int(400 * pct / vmax)
        out.append(f'<div id="{rid}" style="position:absolute;left:50px;top:{yy}px;display:flex;align-items:center;gap:20px">'
                   f'<div style="flex:none">{tile(k, y, 300, 100)}</div>'
                   f'<div id="{rid}f" style="width:{bw}px;height:70px;border-radius:12px;background:{ICE if i else SILVER};transform-origin:0 50%"></div>'
                   f'<div style="font:900 54px Montserrat;color:#fff;white-space:nowrap">{pct:g}%</div></div>')
        js.append(f'tl.set("#{rid}", {{opacity: 0}}, 0);tl.to("#{rid}", {{opacity: 1, duration: .15}}, {t:.2f});'
                  f'tl.fromTo("#{rid}f", {{scaleX: 0}}, {{scaleX: 1, duration: .5, ease: "power2.out"}}, {t:.2f});')
        cues.append((t, "pop"))
    if b.get("q"):
        tq = T(cx, b, "w_q", cx.dur * .65)
        qy = 520 + len(rows) * 125 + 20
        out.append(f'<div id="{P("q")}" style="position:absolute;left:40px;right:40px;top:{qy}px;text-align:center;font:900 60px Montserrat;line-height:1.08;color:#fff;'
                   f'text-shadow:0 6px 24px rgba(0,0,0,.7)">{b["q"]}</div>')
        js.append(_rise(f"#{P('q')}", tq, 40))
        cues.append((tq, "riser"))
    return _scene2(cx, b, P, world(P), "".join(out), "".join(js), cues)
