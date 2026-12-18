"""Promo Shorts kit (vertical 1080x1920) for clips cut from the long-form 'How Premier League clubs make money'.

Night stadium backdrop + a dark content panel, gold accent. Scenes:
  pr_big    giant figure (count-up) with a small top label, optional club tile above and white sub chip below
  pr_tiles  the 20 Premier League club tiles pop in, then a big chip ('≈£100M EACH')
  pr_rows   rows [club tile | label | value] with optional proportional bars, each on its word
  pr_chips  stacked text chips popping on words (one can be the 'hero' chip, bigger and gold)
  pr_split  one fee bar splits into N yearly slices, per-year figure, optional rule stamp
  pr_lines  big statement lines on words (optional club tile on top)
  pr_dates  two calendar pages (29 JUNE ✓ / 1 JULY ✗)
Layout: header label y300, content y400-1290, captions y1330+.
"""
from scenes import shake
from paycheck import world
from paycheck2 import T, _scene2
from paycheck7 import big_tile
from longform import CLUBS, _num_js

GOLD, HI, RED, GREEN = "#e8b25a", "#ffd99a", "#ff3b4e", "#35e08a"
CLUB = {c[0]: c for c in CLUBS}


def bg(P):
    return (world(P, "night") +
            '<div style="position:absolute;left:30px;right:30px;top:385px;height:925px;border-radius:34px;background:rgba(5,7,13,.62);'
            'border:2px solid rgba(232,178,90,.22)"></div>')


def _rise(sel, t, y=60, d=.3):
    return (f'tl.set("{sel}", {{opacity: 0}}, 0);tl.fromTo("{sel}", {{opacity: 0, y: {y}, scale: .9}}, '
            f'{{opacity: 1, y: 0, scale: 1, duration: {d}, ease: "back.out(1.8)"}}, {t:.2f});')


def _slam(sel, t, s=1.6):
    return (f'tl.set("{sel}", {{opacity: 0}}, 0);tl.fromTo("{sel}", {{opacity: 0, scale: {s}}}, '
            f'{{opacity: 1, scale: 1, duration: .26, ease: "back.out(2)"}}, {t:.2f});')


def art_pr_big(cx, b, P):
    """b: value (number), pre, suf, dec, top (label over the number), club (tile key), sub (white chip), w_num, w_sub, col."""
    tn = T(cx, b, "w_num", .05)
    col = b.get("col", GOLD)
    out, js, cues = [], [], [(tn, "boom")]
    y = 430
    if b.get("club"):
        out.append(f'<div id="{P("cl")}" style="position:absolute;left:0;right:0;top:{y}px;text-align:center"><div style="display:inline-block">{big_tile(b["club"], 250)}</div></div>')
        js.append(_rise(f"#{P('cl')}", 0, 60) if tn > .3 else "")
        y += 300
    else:
        y += 120
    out.append(f'<div style="position:absolute;left:40px;right:40px;top:{y}px;text-align:center;font:900 44px Montserrat;letter-spacing:.12em;color:rgba(255,255,255,.85);white-space:nowrap">{b.get("top", "")}</div>')
    pre, suf, dec = b.get("pre", "£"), b.get("suf", "M"), b.get("dec", 0)
    v = b["value"]
    out.append(f'<div id="{P("nb")}" style="position:absolute;left:0;right:0;top:{y + 70}px;text-align:center">'
               f'<div id="{P("n")}" style="font:900 {b.get("size", 210)}px Montserrat;line-height:1;color:{col};white-space:nowrap;'
               f'text-shadow:0 12px 50px rgba(0,0,0,.7)">{pre}{v}{suf}</div></div>')
    if b.get("count", True) and tn > .2:
        js.append(_rise(f"#{P('nb')}", tn, 40) + _num_js(P, "n", 0, v, tn, .9, pre, suf, dec) + shake(cx, tn + .9, 14))
        cues = [(tn, "riser"), (tn + .9, "boom")]
    else:
        js.append(f'tl.fromTo("#{P("nb")}", {{scale: 1.15}}, {{scale: 1, duration: .3, ease: "back.out(2)"}}, {tn:.2f});' + shake(cx, tn + .05, 16))
    if b.get("sub"):
        ts = T(cx, b, "w_sub", cx.dur * .6)
        out.append(f'<div id="{P("sb")}" style="position:absolute;left:40px;right:40px;top:{y + 70 + b.get("size", 210) + 50}px;text-align:center"><span style="display:inline-block;'
                   f'padding:12px 34px;border-radius:20px;background:#fff;font:900 {b.get("sub_size", 52)}px Montserrat;color:#0b0d12;white-space:nowrap">{b["sub"]}</span></div>')
        js.append(_slam(f"#{P('sb')}", ts, 1.3))
        cues.append((ts, "stamp"))
    return _scene2(cx, b, P, bg(P), "".join(out), "".join(js), cues)


def art_pr_tiles(cx, b, P):
    """All 20 club tiles pop in, then a chip lands over the bottom. b: big_chip, w_chip, head (text above grid)."""
    out, js = [], []
    if b.get("head"):
        out.append(f'<div style="position:absolute;left:40px;right:40px;top:410px;text-align:center;font:900 54px Montserrat;color:#fff;white-space:nowrap">{b["head"]}</div>')
    for i, c in enumerate(CLUBS):
        r, k = divmod(i, 5)
        tid = P(f"t{i}")
        out.append(f'<div id="{tid}" style="position:absolute;left:{95 + k * 185}px;top:{500 + r * 170}px">{big_tile(c[0], 150)}</div>')
        js.append(f'tl.set("#{tid}", {{opacity: 0}}, 0);tl.fromTo("#{tid}", {{opacity: 0, scale: .3}}, {{opacity: 1, scale: 1, duration: .22, ease: "back.out(2)"}}, {T(cx, b, "w_go", .1) + i * .05:.2f});')
    tc = T(cx, b, "w_chip", cx.dur * .6)
    out.append(f'<div id="{P("ch")}" style="position:absolute;left:0;right:0;top:1185px;text-align:center"><span style="display:inline-block;padding:10px 40px;'
               f'border-radius:22px;background:{GOLD};font:900 66px Montserrat;color:#1a1208;white-space:nowrap;box-shadow:0 14px 40px rgba(0,0,0,.6)">{b["big_chip"]}</span></div>')
    js.append(_slam(f"#{P('ch')}", tc) + shake(cx, tc + .1, 12))
    return _scene2(cx, b, P, bg(P), "".join(out), "".join(js), [(T(cx, b, "w_go", .1), "riser"), (tc, "stamp")])


def art_pr_rows(cx, b, P):
    """b: title, rows=[(club|None, label, value_text, value_num|None, colour|None, word)], bars=True, note=(text, word)."""
    rows = b["rows"]
    n = len(rows)
    out, js, cues = [], [], []
    if b.get("title"):
        out.append(f'<div id="{P("ti")}" style="position:absolute;left:0;right:0;top:420px;text-align:center;font:900 56px Montserrat;color:#fff;white-space:nowrap">{b["title"]}</div>')
        js.append(_rise(f"#{P('ti')}", .05, 30))
    pitch = min(210, (1180 - 520) // n)
    th = min(150, pitch - 26)
    room = 1290 - 520 - (110 if b.get("note") else 0)
    y0 = 520 + max(0, (room - n * pitch) // 2)
    vmax = b.get("vmax") or max((r[3] or 0) for r in rows) or 1
    for i, (club, lab, vt, vn, col, w) in enumerate(rows):
        t = T(cx, {"w": w}, "w", .4 + i * .6)
        rid = P(f"r{i}")
        tile = f'<div style="flex:none">{big_tile(club, th)}</div>' if club else ""
        barw = 900 - (th + 30 if club else 0)
        bar = ""
        if b.get("bars", True) and vn:
            bar = (f'<div style="margin-top:12px;height:{max(22, th // 4)}px;width:{int(barw * vn / vmax)}px;border-radius:10px;background:{col or GOLD};'
                   f'transform-origin:0 50%" id="{rid}f"></div>')
        out.append(f'<div id="{rid}" style="position:absolute;left:90px;width:900px;top:{y0 + i * pitch}px;display:flex;align-items:center;gap:30px">{tile}'
                   f'<div style="flex:1;min-width:0"><div style="display:flex;justify-content:space-between;align-items:baseline;gap:20px;white-space:nowrap">'
                   f'<span style="font:900 {b.get("lab_size", 44)}px Montserrat;color:#fff">{lab}</span>'
                   f'<span style="font:900 {b.get("val_size", 60)}px Montserrat;color:{col or GOLD}">{vt}</span></div>{bar}</div></div>')
        js.append(f'tl.set("#{rid}", {{opacity: 0}}, 0);tl.fromTo("#{rid}", {{opacity: 0, x: -160}}, {{opacity: 1, x: 0, duration: .3, ease: "expo.out"}}, {t:.2f});')
        if bar:
            js.append(f'tl.fromTo("#{rid}f", {{scaleX: 0}}, {{scaleX: 1, duration: .6, ease: "power2.out"}}, {t + .1:.2f});')
        cues.append((t, "pop"))
    if b.get("note"):
        txt, w = b["note"]
        tn = T(cx, {"w": w}, "w", cx.dur * .8)
        out.append(f'<div id="{P("nt")}" style="position:absolute;left:40px;right:40px;top:{y0 + n * pitch + 20}px;text-align:center"><span style="display:inline-block;padding:8px 30px;'
                   f'border-radius:18px;background:#fff;font:900 46px Montserrat;color:#0b0d12;white-space:nowrap">{txt}</span></div>')
        js.append(_slam(f"#{P('nt')}", tn, 1.3))
        cues.append((tn, "stamp"))
    return _scene2(cx, b, P, bg(P), "".join(out), "".join(js), cues)


def art_pr_chips(cx, b, P):
    """b: chips=[(text, word, hero?)], title. Chips stack, centred vertically in the panel."""
    chips = b["chips"]
    out, js, cues = [], [], []
    hs = [150 if h else 112 for _, _, h in chips]
    top = 400 + (900 - sum(hs)) // 2 + (40 if b.get("title") else 0)
    if b.get("title"):
        out.append(f'<div style="position:absolute;left:0;right:0;top:{top - 100}px;text-align:center;font:900 50px Montserrat;color:rgba(255,255,255,.85);white-space:nowrap">{b["title"]}</div>')
    for i, (txt, w, hero) in enumerate(chips):
        t = T(cx, {"w": w}, "w", .3 + i * .5)
        cid = P(f"c{i}")
        st = (f"background:{GOLD};color:#1a1208;font:900 70px Montserrat" if hero else "background:rgba(255,255,255,.1);border:3px solid rgba(255,255,255,.35);color:#fff;font:900 52px Montserrat")
        out.append(f'<div id="{cid}" style="position:absolute;left:40px;right:40px;top:{top}px;text-align:center"><span style="display:inline-block;padding:12px 36px;'
                   f'border-radius:22px;{st};white-space:nowrap">{txt}</span></div>')
        js.append((_slam(f"#{cid}", t) + shake(cx, t + .1, 14)) if hero else _rise(f"#{cid}", t, 40))
        cues.append((t, "stamp" if hero else "pop"))
        top += hs[i]
    return _scene2(cx, b, P, bg(P), "".join(out), "".join(js), cues)


def art_pr_split(cx, b, P):
    """b: fee, n (years), per (text), w_split, label, stamp=(text, word), col."""
    ts = T(cx, b, "w_split", cx.dur * .4)
    n, col = b["n"], b.get("col", GOLD)
    out = [f'<div style="position:absolute;left:0;right:0;top:440px;text-align:center;font:900 44px Montserrat;letter-spacing:.12em;color:rgba(255,255,255,.8)">{b.get("label", "TRANSFER FEE")}</div>',
           f'<div id="{P("fee")}" style="position:absolute;left:0;right:0;top:500px;text-align:center;font:900 180px Montserrat;line-height:1;color:#fff">£{b["fee"]}M</div>']
    js = [_slam(f"#{P('fee')}", .05, 1.3)]
    bw, gap = 900, 14
    seg = (bw - (n - 1) * gap) / n
    for k in range(n):
        sid = P(f"s{k}")
        out.append(f'<div id="{sid}" style="position:absolute;left:{90 + k * (seg + gap):.0f}px;top:760px;width:{seg:.0f}px;height:150px;border-radius:14px;'
                   f'background:linear-gradient(180deg,{HI},{col});display:flex;align-items:flex-end;justify-content:center;padding-bottom:10px;box-sizing:border-box;'
                   f'font:900 {28 if n > 6 else 34}px Montserrat;color:#1a1208">Y{k + 1}</div>')
        js.append(f'tl.set("#{sid}", {{opacity: 0}}, 0);tl.fromTo("#{sid}", {{opacity: 0, y: -30}}, {{opacity: 1, y: 0, duration: .3, ease: "back.out(2)"}}, {ts + .05 + k * .06:.2f});')
    out.append(f'<div id="{P("wh")}" style="position:absolute;left:90px;top:760px;width:{bw}px;height:150px;border-radius:14px;background:linear-gradient(180deg,{HI},{col})"></div>')
    js.append(f'tl.to("#{P("wh")}", {{opacity: 0, duration: .12}}, {ts:.2f});')
    out.append(f'<div id="{P("per")}" style="position:absolute;left:0;right:0;top:950px;text-align:center"><span style="display:inline-block;padding:8px 34px;border-radius:22px;'
               f'background:rgba(5,7,13,.8);border:4px solid {col};font:900 84px Montserrat;color:{col};white-space:nowrap">{b["per"]} A YEAR</span></div>')
    js.append(_rise(f"#{P('per')}", ts + .5, 40))
    cues = [(.05, "boom"), (ts, "whoosh"), (ts + .5, "pop")]
    if b.get("stamp"):
        txt, w = b["stamp"]
        tt = T(cx, {"w": w}, "w", cx.dur * .8)
        out.append(f'<div id="{P("st")}" style="position:absolute;left:0;right:0;top:1140px;text-align:center"><span style="display:inline-block;padding:8px 30px;'
                   f'border:7px solid {RED};border-radius:18px;background:rgba(10,0,0,.7);font:900 62px Montserrat;color:{RED};white-space:nowrap;transform:rotate(-4deg)">{txt}</span></div>')
        js.append(_slam(f"#{P('st')}", tt, 1.8) + shake(cx, tt + .1, 14))
        cues.append((tt, "stamp"))
    return _scene2(cx, b, P, bg(P), "".join(out), "".join(js), cues)


def art_pr_lines(cx, b, P):
    """b: club (optional tile), lines=[(text, colour, word, size)] stacked + centred."""
    lines = b["lines"]
    out, js, cues = [], [], []
    hs = [int(s * 1.25) + 24 for _, _, _, s in lines]
    th = 230 if b.get("club") else 0
    top = 400 + (900 - sum(hs) - th - (40 if th else 0)) // 2
    if b.get("club"):
        out.append(f'<div id="{P("cl")}" style="position:absolute;left:0;right:0;top:{top}px;text-align:center"><div style="display:inline-block">{big_tile(b["club"], th)}</div></div>')
        js.append(_rise(f"#{P('cl')}", .05, 60))
        top += th + 40
    for i, (txt, col, w, size) in enumerate(lines):
        t = T(cx, {"w": w}, "w", .2 + i * .6)
        lid = P(f"l{i}")
        out.append(f'<div id="{lid}" style="position:absolute;left:40px;right:40px;top:{top}px;text-align:center;font:900 {size}px Montserrat;line-height:1.2;color:{col};'
                   f'text-shadow:0 6px 24px rgba(0,0,0,.6)">{txt}</div>')
        js.append(_rise(f"#{lid}", t, 30))
        cues.append((t, "pop"))
        top += hs[i]
    return _scene2(cx, b, P, bg(P), "".join(out), "".join(js), cues)


def art_pr_dates(cx, b, P):
    """b: pages=[(day, month, verdict, colour, mark, word)], title."""
    out, js, cues = [], [], []
    if b.get("title"):
        out.append(f'<div style="position:absolute;left:40px;right:40px;top:430px;text-align:center;font:900 52px Montserrat;color:#fff;white-space:nowrap">{b["title"]}</div>')
    for i, (day, mon, verdict, col, mark, w) in enumerate(b["pages"]):
        t = T(cx, {"w": w}, "w", .4 + i)
        pid = P(f"p{i}")
        x = 90 + i * 470
        out.append(f'<div id="{pid}" style="position:absolute;left:{x}px;top:560px;width:430px;text-align:center">'
                   f'<div style="border-radius:26px;overflow:hidden;background:#f4f1ea;box-shadow:0 20px 50px rgba(0,0,0,.6)">'
                   f'<div style="background:{col};padding:12px 0;font:900 46px Montserrat;color:#fff">{mon}</div>'
                   f'<div style="font:900 200px Montserrat;line-height:1.1;color:#15171c">{day}</div></div>'
                   f'<div style="margin-top:26px;font:900 110px Montserrat;line-height:1;color:{col}">{mark}</div>'
                   f'<div style="margin-top:14px;font:900 40px Montserrat;color:#fff;white-space:nowrap">{verdict}</div></div>')
        js.append(_rise(f"#{pid}", t, 80))
        cues.append((t, "stamp"))
    return _scene2(cx, b, P, bg(P), "".join(out), "".join(js), cues)


def art_pr_hook(cx, b, P):
    """Frame-0 hook: a footballer under floodlights, a giant question word, a strike-through on w_strike and a chip on w_chip.
    b: word ('OVERPAID?'), chip, w_strike, w_chip, kit=(shirt, shorts, num)."""
    from paycheck2 import person
    ts, tc = T(cx, b, "w_strike", .5), T(cx, b, "w_chip", cx.dur * .6)
    shirt, shorts, num = b.get("kit", ("#c8102e", "#ffffff", "10"))
    fig = f'<div id="{P("pp")}" style="position:absolute;left:300px;top:350px">' + person(P, 0, 0, 1.05, shirt=shirt, shorts=shorts, num=num, num_col="#fff", sid="hk") + '</div>'
    word = (f'<div style="position:absolute;left:0;right:0;top:1000px;text-align:center"><span id="{P("w")}" style="position:relative;display:inline-block;'
            f'font:900 {b.get("size", 124)}px Montserrat;line-height:1.1;color:{RED};text-shadow:0 10px 40px rgba(0,0,0,.7)">{b["word"]}'
            f'<span id="{P("x")}" style="position:absolute;left:-10px;right:-10px;top:48%;height:16px;border-radius:8px;background:#fff;transform-origin:0 50%"></span></span></div>')
    chip = (f'<div id="{P("ch")}" style="position:absolute;left:0;right:0;top:1185px;text-align:center"><span style="display:inline-block;padding:10px 36px;border-radius:20px;'
            f'background:{GOLD};font:900 56px Montserrat;color:#1a1208;white-space:nowrap">{b["hook_chip"]}</span></div>')
    js = (f'tl.fromTo("#{P("w")}", {{scale: 1.2}}, {{scale: 1, duration: .3, ease: "back.out(2)"}}, 0);' + shake(cx, .05, 14)
          + f'tl.fromTo("#{P("x")}", {{scaleX: 0}}, {{scaleX: 1, duration: .25, ease: "power2.in"}}, {ts:.2f});'
          + _slam(f"#{P('ch')}", tc, 1.3))
    return _scene2(cx, b, P, bg(P), fig + word + chip, js, [(0.0, "boom"), (ts, "whoosh"), (tc, "stamp")])


def art_pr_payslip(cx, b, P):
    """A paper payslip. Rows already revealed sit still; new rows pop on their word.
    b: name, sub, rows=[(label, value, colour, word|None)] (None = already shown), enter (slide the paper in), note (footer), big=(text, word) chip."""
    rows = b["rows"]
    out, js, cues = [], [], []
    top = 410
    paper = (f'<div id="{P("pp")}" style="position:absolute;left:80px;width:920px;top:{top}px;border-radius:20px;background:#f7f4ec;'
             f'box-shadow:0 30px 80px rgba(0,0,0,.6);padding:28px 40px 22px;box-sizing:border-box;color:#15171c">'
             f'<div style="display:flex;justify-content:space-between;align-items:flex-end;border-bottom:4px solid #15171c;padding-bottom:14px">'
             f'<div><div style="font:900 30px Montserrat;letter-spacing:.24em;color:#6b6b6b">PAYSLIP</div>'
             f'<div style="font:900 56px Montserrat;line-height:1.1">{b.get("name", "")}</div></div>'
             f'<div style="font:800 30px Montserrat;color:#6b6b6b;white-space:nowrap">{b.get("sub", "")}</div></div>')
    for i, (lab, val, col, w) in enumerate(rows):
        rid = P(f"r{i}")
        last = i == len(rows) - 1 and b.get("total_last")
        paper += (f'<div id="{rid}" style="display:flex;justify-content:space-between;align-items:center;gap:20px;padding:{20 if last else 13}px 0;'
                  f'border-bottom:2px dashed rgba(21,23,28,.25);{"background:rgba(53,224,138,.15);margin:0 -40px;padding-left:40px;padding-right:40px;" if last else ""}white-space:nowrap">'
                  f'<span style="font:900 {40 if last else 36}px Montserrat">{lab}</span>'
                  f'<span style="font:900 {62 if last else 50}px Montserrat;color:{col}">{val}</span></div>')
        if w is not None:
            t = T(cx, {"w": w}, "w", .3)
            js.append(f'tl.set("#{rid}", {{opacity: 0}}, 0);tl.fromTo("#{rid}", {{opacity: 0, x: -60}}, {{opacity: 1, x: 0, duration: .3, ease: "back.out(2)"}}, {t:.2f});'
                      f'tl.fromTo("#{rid}", {{backgroundColor: "rgba(232,178,90,.45)"}}, {{backgroundColor: "rgba(232,178,90,0)", duration: 1.2}}, {t + .1:.2f});')
            cues.append((t, "coin"))
    if b.get("note"):
        paper += f'<div style="margin-top:14px;font:800 22px Montserrat;letter-spacing:.08em;color:#8a8a8a;text-align:right">{b["note"]}</div>'
    paper += '</div>'
    out.append(paper)
    if b.get("enter"):
        js.insert(0, f'tl.fromTo("#{P("pp")}", {{y: 300, rotation: 4, opacity: 0}}, {{y: 0, rotation: -1, opacity: 1, duration: .45, ease: "expo.out"}}, 0);')
        cues.insert(0, (0.0, "whoosh"))
    if b.get("hero"):
        ht, hs = b["hero"]
        out.append(f'<div id="{P("hr")}" style="position:absolute;left:0;right:0;top:{b.get("hero_top", 730)}px;text-align:center">'
                   f'<div style="font:900 170px Montserrat;color:{GOLD};line-height:1;text-shadow:0 10px 40px rgba(0,0,0,.7)">{ht}</div>'
                   f'<div style="margin-top:14px;font:900 58px Montserrat;letter-spacing:.2em;color:#fff">{hs}</div></div>')
        js.append(_slam(f"#{P('hr')}", .05, 1.25))
        cues.append((.05, "boom"))
    if b.get("big"):
        txt, w = b["big"]
        tb = T(cx, {"w": w}, "w", cx.dur * .7)
        out.append(f'<div id="{P("bg")}" style="position:absolute;left:0;right:0;top:{b.get("big_top", 1215)}px;text-align:center"><span style="display:inline-block;padding:10px 32px;'
                   f'border-radius:20px;background:{GOLD};font:900 {b.get("big_size", 46)}px Montserrat;color:#1a1208;white-space:nowrap;box-shadow:0 14px 40px rgba(0,0,0,.6)">{txt}</span></div>')
        js.append(_slam(f"#{P('bg')}", tb, 1.3) + shake(cx, tb + .1, 12))
        cues.append((tb, "stamp"))
    return _scene2(cx, b, P, bg(P), "".join(out), "".join(js), cues)
