"""Football money kit: premium data visuals (no cartoons).

Every art draws a stadium-floodlight backdrop, then a data graphic: league table, transfer ticker,
amortisation split, manager cards, trophies, rule card. All motion is word-timed and deterministic.
Club colours come from the story palette (P = cx.pal): acc (club colour), hi (highlight), ink.
"""
from scenes import blur_in


def _q(P, n):
    return f'"#{P(n)}"'


def stadium(P, pal, tint=None, lights=True):
    """Night stadium: deep gradient, perspective pitch with stripes and lines, floodlight glows, haze."""
    c1, c2 = tint or (pal["bg1"], pal["bg2"])
    glows = "".join(
        f'<div style="position:absolute;left:{x}px;top:{y}px;width:{s}px;height:{s}px;border-radius:50%;'
        f'background:radial-gradient(circle,rgba(255,255,255,.85) 0%,rgba(190,220,255,.35) 18%,rgba(120,170,255,0) 62%)"></div>'
        for x, y, s in ((-160, 40, 520), (720, 40, 520), (330, -120, 420))) if lights else ""
    pitch = (
        '<div style="position:absolute;left:-600px;right:-600px;top:1080px;height:1500px;'
        'transform:perspective(900px) rotateX(62deg);transform-origin:50% 0;'
        'background:repeating-linear-gradient(90deg,#1d5a2c 0 120px,#226532 120px 240px);opacity:.55">'
        '<div style="position:absolute;left:50%;top:0;bottom:0;width:8px;margin-left:-4px;background:rgba(255,255,255,.55)"></div>'
        '<div style="position:absolute;left:50%;top:380px;width:520px;height:520px;margin-left:-260px;border-radius:50%;border:8px solid rgba(255,255,255,.5)"></div>'
        '</div>')
    haze = ('<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,0) 30%,rgba(0,0,0,.55) 75%,rgba(0,0,0,.8))"></div>'
            f'<div style="position:absolute;inset:0;background:radial-gradient(ellipse at 50% 38%,{pal["glow"]},rgba(0,0,0,0) 60%)"></div>')
    return (f'<div id="{P("stadium")}" style="position:absolute;inset:0;overflow:hidden;background:linear-gradient(180deg,{c1},{c2})">'
            f'{glows}{pitch}{haze}</div>')


def _drift(P, cx, z=(1.0, 1.08)):
    return f'tl.fromTo("#{P("stadium")}", {{scale: {z[0]}}}, {{scale: {z[1]}, duration: {cx.dur + .4:.2f}, ease: "none"}}, 0);'


def panel_css(pal):
    return (f'background:linear-gradient(180deg,rgba(255,255,255,.12),rgba(255,255,255,.05));border:2px solid rgba(255,255,255,.18);'
            f'border-radius:28px;box-shadow:0 30px 80px rgba(0,0,0,.55);backdrop-filter:blur(6px)')


# ------------------------------------------------------------------ league table
def art_table(cx, b, P):
    """Rows of a final league table; the club's row lights up on its word.
    b: rows=[(pos, team, pts)], hl=team, w_hl=word, title, y."""
    pal = cx.pal
    rows, hl = b["rows"], b["hl"]
    th = cx.t(b["w_hl"]) if b.get("w_hl") else .6
    y0 = b.get("y", 560)
    out = [stadium(P, pal)]
    out.append(f'<div id="{P("tbl")}" style="position:absolute;left:90px;top:{y0}px;width:900px;padding:26px 30px;{panel_css(pal)}">'
               f'<div style="display:flex;justify-content:space-between;font:800 30px Montserrat;letter-spacing:.18em;color:rgba(255,255,255,.65);padding:0 16px 16px">'
               f'<span>{b.get("title", "PREMIER LEAGUE")}</span><span>PTS</span></div>')
    js = [_drift(P, cx), f'tl.fromTo({_q(P, "tbl")}, {{opacity: {1 if b.get("instant") else 0}, y: {0 if b.get("instant") else 80}}}, {{opacity: 1, y: 0, duration: .45, ease: "expo.out"}}, 0.02);']
    for k, (pos, team, pts) in enumerate(rows):
        rid = P(f"r{k}")
        is_hl = team == hl
        out.append(f'<div id="{rid}" style="position:relative;display:flex;align-items:center;height:92px;padding:0 18px;margin-top:6px;border-radius:16px;'
                   f'font:800 46px Montserrat;color:{pal["ink"]}">'
                   f'<div id="{rid}-bg" style="position:absolute;inset:0;border-radius:16px;background:{pal["acc"]};box-shadow:0 0 50px {pal["acc"]}"></div>'
                   f'<span style="position:relative;width:90px;font:400 64px \'League Gothic\';color:rgba(255,255,255,.75)">{pos}</span>'
                   f'<span style="position:relative;flex:1">{team}</span>'
                   f'<span style="position:relative;font:400 60px \'League Gothic\'">{pts}</span></div>')
        js.append(f'tl.set("#{rid}-bg", {{opacity: 0}}, 0);'
                  f'tl.fromTo("#{rid}", {{opacity: {1 if b.get("instant") else 0}, x: {0 if b.get("instant") else -60}}}, {{opacity: 1, x: 0, duration: .3, ease: "power3.out"}}, {.12 + k * .06:.2f});')
        if is_hl:
            js.append(f'tl.to("#{rid}-bg", {{opacity: 1, duration: .2}}, {th - .05:.2f});'
                      f'tl.fromTo("#{rid}", {{scale: 1}}, {{scale: 1.08, duration: .18, ease: "power2.out"}}, {th - .05:.2f});'
                      f'tl.to("#{rid}", {{scale: 1.04, duration: .4, ease: "power2.inOut"}}, {th + .15:.2f});')
            for k2 in range(len(rows)):
                if rows[k2][1] != hl:
                    js.append(f'tl.to("#{P(f"r{k2}")}", {{opacity: .35, duration: .3}}, {th:.2f});')
    out.append('</div>')
    return "".join(out), "".join(js), [(th, "thud")]


# ------------------------------------------------------------------ transfer ticker
def art_ticker(cx, b, P):
    """Signings slam in one after another, fee on the right, while a running total climbs.
    b: signings=[(name, fee_m)], total=600, w_start (word the first card lands on), step seconds."""
    pal = cx.pal
    sig = b["signings"]
    t0 = cx.t(b["w_start"]) if b.get("w_start") else .3
    step = b.get("step", max(.18, (cx.dur - t0 - .4) / max(len(sig), 1)))
    out = [stadium(P, pal)]
    js = [_drift(P, cx, (1.04, 1.12))]
    cues = []
    for k, (name, fee) in enumerate(sig):
        cid = P(f"c{k}")
        y = b.get('y0', 330) + k * 104
        out.append(f'<div id="{cid}" style="position:absolute;left:90px;top:{y}px;width:900px;height:96px;display:flex;align-items:center;'
                   f'padding:0 30px;border-radius:18px;{panel_css(pal)};font:800 42px Montserrat;color:{pal["ink"]}">'
                   f'<span style="flex:1;white-space:nowrap">{name}</span>'
                   f'<span style="font:400 66px \'League Gothic\';color:{pal["hi"]}">{(str(fee) + b["unit"]) if b.get("unit") else f"£{fee}M"}</span></div>')
        t = t0 + k * step
        js.append(f'tl.set("#{cid}", {{opacity: 0}}, 0);'
                  f'tl.fromTo("#{cid}", {{opacity: 0, x: 220, scale: 1.08}}, {{opacity: 1, x: 0, scale: 1, duration: .22, ease: "power3.out"}}, {t:.2f});')
        cues.append((t, "pop" if k % 2 else "coin"))
    if b.get("no_total"):
        return "".join(out), "".join(js), cues
    total = b.get("total", sum(f for _, f in sig))
    tid = P("tot")
    out.append(f'<div id="{tid}" style="position:absolute;left:0;right:0;top:{b.get('y0', 330) + len(sig) * 104 + 20}px;text-align:center">'
               f'<div style="font:800 34px Montserrat;letter-spacing:.24em;color:rgba(255,255,255,.7)">{b.get("total_label", "RUNNING TOTAL")}</div>'
               f'<div style="font:400 170px \'League Gothic\';line-height:.95;color:{pal["ink"]};text-shadow:0 0 60px {pal["acc"]}">£<span id="{tid}-n">{b.get("start", 0)}</span>M</div></div>')
    end = t0 + len(sig) * step
    js.append(f'(function(){{ const o = {{v: {b.get("start", 0)}}}, el = document.querySelector("#{tid}-n"); el.textContent = "{b.get("start", 0)}"; '
              f'tl.fromTo(o, {{v: {b.get("start", 0)}}}, {{v: {total}, duration: {max(end - t0, .5):.2f}, ease: "none", onUpdate: () => {{ el.textContent = Math.round(o.v).toLocaleString("en-GB"); }} }}, {t0:.2f}); }})();')
    return "".join(out), "".join(js), cues


# ------------------------------------------------------------------ amortisation split
def art_amort(cx, b, P):
    """One fee bar splits into N yearly slices. b: fee=88.5, years=8.5, per='£10M', w_split word, label."""
    pal = cx.pal
    yrs = b.get("years", 8.5)
    n = int(yrs + .999)
    ts = cx.t(b["w_split"]) if b.get("w_split") else .8
    out = [stadium(P, pal)]
    out.append(f'<div class="lbl" style="top:470px;font-size:40px;color:rgba(255,255,255,.75)">{b.get("label", "TRANSFER FEE")}</div>')
    out.append(f'<div id="{P("fee")}" style="position:absolute;left:0;right:0;top:530px;text-align:center;font:400 200px \'League Gothic\';color:{pal["ink"]}">£{b["fee"]}M</div>')
    bw = 900
    out.append(f'<div id="{P("bar")}" style="position:absolute;left:90px;top:800px;width:{bw}px;height:150px">')
    js = [_drift(P, cx), blur_in(_q(P, "fee"), .05, .4)]
    seg = (bw - (n - 1) * 10) / yrs
    x = 0
    for k in range(n):
        w = seg * (.5 if (k == n - 1 and yrs % 1) else 1)
        sid = P(f"s{k}")
        out.append(f'<div id="{sid}" style="position:absolute;left:{x:.0f}px;top:0;width:{w:.0f}px;height:150px;border-radius:14px;'
                   f'background:linear-gradient(180deg,{pal["hi"]},{pal["acc"]})"></div>')
        js.append(f'tl.fromTo("#{sid}", {{x: {-k * 10}}}, {{x: 0, duration: .55, ease: "expo.out", immediateRender: true}}, {ts:.2f});')
        x += w + 10
    out.append('</div>')
    # year ticks
    out.append(f'<div id="{P("yrs")}" style="position:absolute;left:90px;top:970px;width:{bw}px;display:flex;justify-content:space-between;'
               f'font:800 30px Montserrat;color:rgba(255,255,255,.6)"><span>YEAR 1</span><span>{yrs:g} YEARS →</span></div>')
    out.append(f'<div id="{P("per")}" style="position:absolute;left:0;right:0;top:1060px;text-align:center">'
               f'<div style="font:400 150px \'League Gothic\';color:{pal["hi"]};text-shadow:0 0 50px {pal["acc"]}">{b.get("per", "£10M")}</div>'
               f'<div style="font:800 40px Montserrat;letter-spacing:.2em;color:{pal["ink"]}">{b.get("per_label", "A YEAR ON PAPER")}</div></div>')
    js.append(f'tl.set(["#{P("yrs")}", "#{P("per")}"], {{opacity: 0}}, 0);'
              f'tl.to("#{P("yrs")}", {{opacity: 1, duration: .3}}, {ts + .3:.2f});'
              f'tl.fromTo("#{P("per")}", {{opacity: 0, scale: 1.4}}, {{opacity: 1, scale: 1, duration: .35, ease: "expo.out"}}, {T(cx, b, "w_per", ts + .8):.2f});')
    return "".join(out), "".join(js), [(ts, "whoosh")]


def T(cx, b, key, default):
    return cx.t(b[key]) if b.get(key) else default


# ------------------------------------------------------------------ managers
def art_managers(cx, b, P):
    """Name cards, each crossed out in turn. b: names=[...], w_start."""
    pal = cx.pal
    names = b["names"]
    t0 = T(cx, b, "w_start", .2)
    step = b.get("step", .32)
    out = [stadium(P, pal)]
    js = [_drift(P, cx)]
    cues = []
    for k, nm in enumerate(names):
        cid = P(f"m{k}")
        y = 520 + k * 150
        out.append(f'<div id="{cid}" style="position:absolute;left:150px;top:{y}px;width:780px;height:120px;display:flex;align-items:center;justify-content:center;'
                   f'border-radius:20px;{panel_css(pal)};font:900 60px Montserrat;letter-spacing:.06em;color:{pal["ink"]}">{nm}'
                   f'<div id="{cid}-x" style="position:absolute;left:40px;right:40px;top:54px;height:12px;border-radius:6px;background:{pal["stamp"]};transform-origin:0 50%"></div></div>')
        t = t0 + k * step
        js.append(f'tl.set("#{cid}", {{opacity: 0}}, 0);tl.fromTo("#{cid}", {{opacity: 0, y: 40}}, {{opacity: 1, y: 0, duration: .22, ease: "power3.out"}}, {t:.2f});'
                  f'tl.fromTo("#{cid}-x", {{scaleX: 0}}, {{scaleX: 1, duration: .16, ease: "power2.in"}}, {t + .18:.2f});')
        cues.append((t + .2, "thud"))
    return "".join(out), "".join(js), cues


# ------------------------------------------------------------------ trophies
def trophy_svg(id_, w, col="#e8eef7"):
    return (f'<svg id="{id_}" width="{w}" height="{w * 1.25:.0f}" viewBox="0 0 200 250" style="overflow:visible">'
            f'<defs><linearGradient id="{id_}-g" x1="0" x2="1"><stop offset="0" stop-color="#9aa7b8"/><stop offset=".45" stop-color="{col}"/><stop offset="1" stop-color="#7c889a"/></linearGradient></defs>'
            f'<path d="M50 20 H150 Q150 120 100 140 Q50 120 50 20 Z" fill="url(#{id_}-g)"/>'
            f'<path d="M50 34 Q14 34 18 66 Q22 96 60 104" stroke="url(#{id_}-g)" stroke-width="12" fill="none"/>'
            f'<path d="M150 34 Q186 34 182 66 Q178 96 140 104" stroke="url(#{id_}-g)" stroke-width="12" fill="none"/>'
            f'<rect x="88" y="138" width="24" height="44" fill="url(#{id_}-g)"/><rect x="56" y="182" width="88" height="22" rx="4" fill="url(#{id_}-g)"/>'
            f'<rect x="44" y="204" width="112" height="34" rx="6" fill="#26303e"/></svg>')


def art_trophies(cx, b, P):
    """b: items=[(label, year, word)]."""
    pal = cx.pal
    out = [stadium(P, pal)]
    js = [_drift(P, cx)]
    cues = []
    items = b["items"]
    for k, (label, year, word) in enumerate(items):
        x = 100 + k * 460
        tid = P(f"t{k}")
        t = cx.t(word) if word else .3 + k * .5
        out.append(f'<div id="{tid}" style="position:absolute;left:{x}px;top:600px;width:420px;text-align:center">'
                   f'<div style="position:absolute;left:60px;top:40px;width:300px;height:300px;border-radius:50%;background:radial-gradient(circle,{pal["acc"]},rgba(0,0,0,0) 65%)"></div>'
                   f'<div style="position:relative">{trophy_svg(tid + "-svg", 260)}</div>'
                   f'<div style="position:relative;font:900 40px Montserrat;color:{pal["ink"]};margin-top:16px;line-height:1.15">{label}</div>'
                   f'<div style="position:relative;font:400 70px \'League Gothic\';color:{pal["hi"]}">{year} ✓</div></div>')
        js.append(f'tl.set("#{tid}", {{opacity: 0}}, 0);tl.fromTo("#{tid}", {{opacity: 0, y: 120, scale: .8}}, {{opacity: 1, y: 0, scale: 1, duration: .5, ease: "back.out(1.6)"}}, {t - .1:.2f});')
        cues.append((t, "riser" if k == 0 else "boom"))
    return "".join(out), "".join(js), cues


# ------------------------------------------------------------------ rule card
def art_rulecard(cx, b, P):
    """A rulebook card: old rule struck through, new rule stamped. b: old, new, w_new."""
    pal = cx.pal
    tn = T(cx, b, "w_new", cx.dur * .5)
    out = [stadium(P, pal)]
    out.append(f'<div id="{P("card")}" style="position:absolute;left:110px;top:540px;width:860px;padding:44px 50px;border-radius:24px;'
               f'background:#f4f1ea;color:#15171c;box-shadow:0 30px 80px rgba(0,0,0,.6)">'
               f'<div style="font:900 32px Montserrat;letter-spacing:.24em;color:#6b6b6b">{b.get("head", "PREMIER LEAGUE RULES · 2023")}</div>'
               f'<div style="position:relative;font:900 60px Montserrat;margin-top:26px;line-height:1.15">{b["old"]}'
               f'<div id="{P("strike")}" style="position:absolute;left:-10px;right:-10px;top:50%;height:12px;background:{pal["stamp"]};transform-origin:0 50%"></div></div>'
               f'<div id="{P("new")}" style="font:900 72px Montserrat;margin-top:30px;color:{pal["acc"]}">{b["new"]}</div></div>')
    js = [_drift(P, cx), f'tl.fromTo({_q(P, "card")}, {{opacity: 0, y: 120, rotation: 4}}, {{opacity: 1, y: 0, rotation: -1.5, duration: .5, ease: "expo.out"}}, 0.02);'
          f'tl.fromTo({_q(P, "strike")}, {{scaleX: 0}}, {{scaleX: 1, duration: .25, ease: "power2.in"}}, {tn - .35:.2f});'
          f'tl.set({_q(P, "new")}, {{opacity: 0}}, 0);tl.fromTo({_q(P, "new")}, {{opacity: 0, scale: 1.4}}, {{opacity: 1, scale: 1, duration: .3, ease: "expo.out"}}, {tn:.2f});']
    return "".join(out), "".join(js), [(tn, "stamp")]


def art_stadium(cx, b, P):
    """Backdrop only (for stat / quote / cover scenes)."""
    return stadium(P, cx.pal), _drift(P, cx, b.get("zoom", (1.0, 1.1))), []


# ------------------------------------------------------------------ cash wall (hero for the amortisation trick)
def _brick(w, pal):
    return (f'<div style="width:{w:.0f}px;height:38px;margin-top:2px;border-radius:5px;'
            f'background:linear-gradient(90deg,#a9e4c8 0 40%,#24614a 40% 60%,#a9e4c8 60%),#a9e4c8;'
            f'box-shadow:inset 0 3px 0 rgba(255,255,255,.55),inset 0 -4px 0 rgba(0,60,40,.45)"></div>')


def art_cashwall(cx, b, P):
    """A wall of cash bricks = one transfer fee. Each column is one contract year (a half column for half a year).
    b: fee (e.g. "£88.5M"), years, w_split (columns pull apart into years), w_dim (all but year 1 fade),
    per / per_label (amount per year), w_per, instant (visible from frame 0), head_label."""
    pal = cx.pal
    yrs = b.get("years", 8.5)
    n = int(yrs + .999)
    W, H, y0 = 860, 440, b.get("y", 560)
    cw = W / n
    rows = 11
    out = [stadium(P, pal)]
    out.append(f'<div id="{P("hd")}" style="position:absolute;left:0;right:0;top:{y0 - 270}px;text-align:center">'
               f'<div style="font:800 36px Montserrat;letter-spacing:.22em;color:rgba(255,255,255,.75)">{b.get("head_label", "TRANSFER FEE")}</div>'
               f'<div style="font:400 210px \'League Gothic\';line-height:.95;color:{pal["ink"]};text-shadow:0 0 60px {pal["acc"]}">{b["fee"]}</div></div>')
    js = [_drift(P, cx)]
    cues = []
    if not b.get("instant"):
        js.append(f'tl.fromTo({_q(P, "hd")}, {{opacity: 0, y: -40}}, {{opacity: 1, y: 0, duration: .35, ease: "expo.out"}}, 0.02);')
    ts = T(cx, b, "w_split", None) if b.get("w_split") else (0.05 if b.get("split_now") else None)
    td = T(cx, b, "w_dim", None) if b.get("w_dim") else None
    gap = 18
    for k in range(n):
        half = (k == n - 1 and yrs % 1)
        cid = P(f"col{k}")
        bricks = "".join(_brick(cw - 6, pal) for _ in range(rows // 2 if half else rows))
        out.append(f'<div id="{cid}" style="position:absolute;left:{110 + k * cw:.0f}px;top:{y0}px;width:{cw:.0f}px;height:{H}px;'
                   f'display:flex;flex-direction:column;justify-content:flex-end;align-items:center">{bricks}</div>')
        if not b.get("instant"):
            js.append(f'tl.fromTo("#{cid}", {{y: -900, opacity: 0}}, {{y: 0, opacity: 1, duration: .45, ease: "bounce.out"}}, {.05 + k * .05:.2f});')
        if ts is not None:
            dx = (k - (n - 1) / 2) * gap
            js.append(f'tl.fromTo("#{cid}", {{x: 0}}, {{x: {dx:.0f}, duration: .5, ease: "expo.out", immediateRender: false}}, {ts:.2f});')
        if td is not None and k > 0:
            js.append(f'tl.to("#{cid}", {{opacity: .14, duration: .3}}, {td:.2f});')
    if ts is not None:
        labels = "".join(f'<div style="position:absolute;left:{110 + k * cw + (k - (n - 1) / 2) * gap:.0f}px;width:{cw:.0f}px;text-align:center">'
                         f'{"½" if (k == n - 1 and yrs % 1) else k + 1}</div>' for k in range(n))
        out.append(f'<div id="{P("yl")}" style="position:absolute;left:0;top:{y0 + H + 14}px;width:1080px;height:50px;font:800 34px Montserrat;color:rgba(255,255,255,.7)">{labels}'
                   f'<div style="position:absolute;left:0;right:0;top:44px;text-align:center;font:800 26px Montserrat;letter-spacing:.24em;color:rgba(255,255,255,.5)">CONTRACT YEARS</div></div>')
        js.append(f'tl.set({_q(P, "yl")}, {{opacity: 0}}, 0);tl.to({_q(P, "yl")}, {{opacity: 1, duration: .3}}, {ts + .3:.2f});')
        cues.append((ts, "whoosh"))
    if td is not None:
        js.append(f'tl.to("#{P("col0")}", {{scale: 1.12, duration: .3, ease: "back.out(2)"}}, {td:.2f});')
        cues.append((td, "thud"))
    if b.get("per"):
        tp = T(cx, b, "w_per", (ts or td or cx.dur * .5) + .6)
        out.append(f'<div id="{P("per")}" style="position:absolute;left:0;right:0;top:{y0 + H + (100 if ts is not None else 30)}px;text-align:center">'
                   f'<span style="display:inline-block;padding:6px 34px 0;border-radius:18px;background:{pal["stamp"] if b.get("per_stamp") else pal["acc"]};'
                   f'font:400 120px \'League Gothic\';line-height:1.05;color:#fff;box-shadow:0 20px 50px rgba(0,0,0,.5)">{b["per"]}</span>'
                   f'<div style="font:800 36px Montserrat;letter-spacing:.2em;margin-top:12px;color:{pal["ink"]}">{b.get("per_label", "A YEAR")}</div></div>')
        js.append(f'tl.set({_q(P, "per")}, {{opacity: 0}}, 0);tl.fromTo({_q(P, "per")}, {{opacity: 0, scale: 1.5, rotation: -4}}, '
                  f'{{opacity: 1, scale: 1, rotation: 0, duration: .3, ease: "expo.out"}}, {tp:.2f});')
        cues.append((tp, "stamp"))
    return "".join(out), "".join(js), cues
