"""Money League kit (vertical 1080x1920): the world's highest-earning clubs countdown.

Gold money skyline backdrop (paycheck7.skyline), club tiles from ucl.TEAM (name + season), euro count-ups.
Scenes: ml_hook (mystery tile + headline + big figure), ml_rank (#n badge + club tile + revenue + fact chip).
Layout: header label y300, content y400-1290, captions y1330+.
"""
from scenes import shake
from paycheck2 import T, _scene2
from paycheck7 import skyline, _rise
from longform import _num_js
from ucl import tile

GOLD, RED = "#e8b25a", "#ff3b4e"


def art_ml_hook(cx, b, P):
    """b: hook (html), value (€m), w_num, tag (label under the figure)."""
    tn = T(cx, b, "w_num", .3)
    hook = (f'<div style="position:absolute;left:30px;right:30px;top:390px;text-align:center;font:900 {b.get("hook_size", 76)}px Montserrat;line-height:1.08;color:#fff;'
            f'text-shadow:0 6px 24px rgba(0,0,0,.7)">{b["hook"]}</div>')
    mys = (f'<div id="{P("m")}" style="position:absolute;left:340px;top:630px;width:400px;height:300px;border-radius:44px;background:#0b1122;'
           f'border:6px solid {GOLD};box-shadow:0 0 80px rgba(232,178,90,.45);display:flex;align-items:center;justify-content:center;'
           f'font:900 220px Montserrat;color:{GOLD}">?</div>')
    num = (f'<div id="{P("nb")}" style="position:absolute;left:0;right:0;top:990px;text-align:center">'
           f'<div id="{P("n")}" style="font:900 150px Montserrat;line-height:1;color:{GOLD};white-space:nowrap;text-shadow:0 10px 40px rgba(0,0,0,.7)">€0M</div>'
           f'<div style="margin-top:14px;font:900 40px Montserrat;letter-spacing:.14em;color:rgba(255,255,255,.85)">{b.get("tag", "")}</div></div>')
    js = (f'tl.fromTo("#{P("m")}", {{scale: .6, rotation: -8}}, {{scale: 1, rotation: 0, duration: .4, ease: "back.out(2)"}}, 0);'
          f'tl.to("#{P("m")}", {{scale: 1.05, duration: .5, yoyo: true, repeat: {int(cx.dur / 1)}, ease: "sine.inOut"}}, .4);'
          + (_rise(f"#{P('nb')}", tn, 40) + _num_js(P, "n", 0, b["value"], tn, 1.2, "€", "M") + shake(cx, tn + 1.2, 14) if b.get("count", True) else
             f'tl.fromTo("#{P("nb")}", {{scale: 1.15}}, {{scale: 1, duration: .3, ease: "back.out(2)"}}, 0);' + shake(cx, .05, 14)))
    if not b.get("count", True):
        num = num.replace(">€0M<", f">€{b['value']:,}M<")
    cues = [(0.0, "boom"), (tn, "riser"), (tn + 1.2, "stamp")] if b.get("count", True) else [(0.0, "boom")]
    return _scene2(cx, b, P, skyline(P), hook + mys + num, js, cues)


def art_ml_rank(cx, b, P):
    """b: rank, club (ucl.TEAM key), season, value (€m, may have 1 dp), fact, fact_size, w_rank, w_num, w_fact, col, stamp=(text, word)."""
    tr, tn, tf = T(cx, b, "w_rank", .1), T(cx, b, "w_num", cx.dur * .35), T(cx, b, "w_fact", cx.dur * .65)
    col = b.get("col", GOLD)
    badge = (f'<div id="{P("bd")}" style="position:absolute;left:0;right:0;top:400px;text-align:center"><span style="display:inline-block;padding:4px 40px;border-radius:30px;'
             f'background:{col};font:900 110px Montserrat;line-height:1.1;color:#1a1208">#{b["rank"]}</span></div>')
    club = f'<div id="{P("cl")}" style="position:absolute;left:250px;top:580px">{tile(b["club"], b.get("season", "MONEY LEAGUE 2026"), 580, 300, True)}</div>'
    dec = 1 if b["value"] % 1 else 0
    num = (f'<div id="{P("nb")}" style="position:absolute;left:0;right:0;top:930px;text-align:center">'
           f'<div id="{P("n")}" style="display:inline-block;padding:4px 36px;border-radius:26px;background:rgba(5,7,13,.8);border:4px solid {col};'
           f'font:900 130px Montserrat;line-height:1.1;color:{col};white-space:nowrap">€0M</div></div>')
    fact = (f'<div id="{P("fc")}" style="position:absolute;left:30px;right:30px;top:{1108 if b.get("stamp") else 1150}px;text-align:center"><span style="display:inline-block;padding:10px 28px;'
            f'border-radius:18px;background:#fff;font:900 {b.get("fact_size", 40)}px Montserrat;color:#0b0d12;white-space:nowrap">{b["fact"]}</span></div>')
    js = (f'tl.set("#{P("bd")}", {{opacity: 0}}, 0);tl.fromTo("#{P("bd")}", {{opacity: 0, scale: 2}}, {{opacity: 1, scale: 1, duration: .3, ease: "back.out(2)"}}, {tr:.2f});'
          f'tl.set("#{P("cl")}", {{opacity: 0}}, 0);tl.fromTo("#{P("cl")}", {{opacity: 0, x: 400}}, {{opacity: 1, x: 0, duration: .4, ease: "expo.out"}}, {tr + .2:.2f});'
          + _rise(f"#{P('nb')}", tn, 40) + _num_js(P, "n", 0, b["value"], tn, 1.0, "€", "M", dec) + shake(cx, tn + 1.0, 12)
          + _rise(f"#{P('fc')}", tf, 30))
    cues = [(tr, "whoosh"), (tn, "coin"), (tn + 1.0, "boom"), (tf, "pop")]
    if b.get("stamp"):
        txt, w = b["stamp"]
        ts = T(cx, {"w": w}, "w", tf + .5)
        js += (f'tl.to("#{P("cl")}", {{filter: "grayscale(1)", opacity: .5, duration: .3}}, {tf:.2f});'
               f'tl.set("#{P("st")}", {{opacity: 0}}, 0);tl.fromTo("#{P("st")}", {{opacity: 0, scale: 2}}, {{opacity: 1, scale: 1, duration: .25, ease: "back.out(2)"}}, {ts:.2f});'
               + shake(cx, ts + .1, 14))
        club += (f'<div id="{P("st")}" style="position:absolute;left:0;right:0;top:1200px;text-align:center"><span style="display:inline-block;padding:4px 26px;'
                 f'border:6px solid {RED};border-radius:16px;background:rgba(10,0,0,.8);font:900 46px Montserrat;color:{RED};white-space:nowrap">{txt}</span></div>')
        cues.append((ts, "stamp"))
    return _scene2(cx, b, P, skyline(P), badge + club + num + fact, js, cues)
