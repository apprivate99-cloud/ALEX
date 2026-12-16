"""Paycheck kit, part 7: 'richest owners' ranking scenes (vertical 1080x1920).

A night-skyline money backdrop, a mystery line-up hook with a counting total, one ranked owner card per scene
(suited figure + club initials tile + net worth count-up + fact chip), a subscribe call-to-action before #1, and a
sovereign-fund twist (one owner's bar vs a fund's bar).
Layout: header label y300, content y400-1290, captions y1330+.
"""
from scenes import shake
from paycheck import GOLD
from paycheck2 import T, _scene2, person
from longform import CLUBS, _num_js

CLUB = {c[0]: c for c in CLUBS}


def skyline(P):
    """Dark city skyline at night with lit windows and a soft gold glow."""
    import random
    rnd = random.Random(7)
    blds, x = [], -60
    while x < 1140:
        w, h = rnd.randint(90, 170), rnd.randint(260, 620)
        win = "".join(f'<div style="position:absolute;left:{12 + c * 26}px;top:{16 + r * 34}px;width:12px;height:16px;background:rgba(255,214,140,{rnd.choice((0, 0, .5, .8))})"></div>'
                      for r in range(h // 34 - 1) for c in range((w - 12) // 26))
        blds.append(f'<div style="position:absolute;left:{x}px;top:{1300 - h}px;width:{w}px;height:{h + 700}px;background:#0b1122">{win}</div>')
        x += w + rnd.randint(4, 14)
    return ('<div style="position:absolute;inset:-60px;background:linear-gradient(180deg,#0a1230 0%,#121c40 45%,#2a2440 70%,#05070d 100%)"></div>'
            '<div style="position:absolute;left:140px;top:500px;width:800px;height:800px;border-radius:50%;background:radial-gradient(circle,rgba(232,178,90,.28) 0%,rgba(0,0,0,0) 65%)"></div>'
            + "".join(blds)
            + '<div style="position:absolute;left:-60px;right:-60px;top:1000px;bottom:-60px;background:linear-gradient(180deg,rgba(5,7,13,0),rgba(5,7,13,.9) 40%)"></div>')


def big_tile(key, w=280):
    name, bg, band, col = CLUB[key]
    fs = int(w / 150 * {3: 46, 4: 33, 5: 28}.get(len(name), 28))
    bh = int(w * .15)
    return (f'<div style="position:relative;width:{w}px;height:{w}px;border-radius:{w // 7}px;background:{bg};overflow:hidden;'
            f'border:5px solid rgba(255,255,255,.4);box-shadow:0 20px 50px rgba(0,0,0,.55)">'
            f'<div style="position:absolute;left:0;right:0;bottom:0;height:{bh}px;background:{band}"></div>'
            f'<div style="position:absolute;left:0;right:0;top:0;bottom:{bh}px;display:flex;align-items:center;justify-content:center;'
            f'font:900 {fs}px Montserrat;color:{col};white-space:nowrap">{name}</div></div>')


def _rise(sel, t, y=80):
    return (f'tl.set("{sel}", {{opacity: 0}}, 0);tl.fromTo("{sel}", {{opacity: 0, y: {y}, scale: .92}}, '
            f'{{opacity: 1, y: 0, scale: 1, duration: .32, ease: "back.out(1.8)"}}, {t:.2f});')


def art_pc_richhook(cx, b, P):
    """Frame-0 hook: five suited silhouettes with '?' heads and a combined fortune counting up."""
    tc = T(cx, b, "w_go", .1)
    figs = []
    for k in range(5):
        x = 30 + k * 205
        figs.append(f'<div id="{P(f"f{k}")}" style="position:absolute;left:{x}px;top:700px;filter:brightness(0) drop-shadow(0 0 2px rgba(232,178,90,.9))">'
                    + person(P, 0, 0, .7, suit="#222", sid=f"s{k}") + '</div>'
                    f'<div id="{P(f"q{k}")}" style="position:absolute;left:{x}px;width:210px;top:735px;text-align:center;font:900 80px Montserrat;color:{GOLD}">?</div>')
    hook = (f'<div style="position:absolute;left:40px;right:40px;top:400px;text-align:center;font:900 80px Montserrat;line-height:1.05;color:#fff;'
            f'text-shadow:0 6px 24px rgba(0,0,0,.6)">{b["hook"]}</div>')
    num = (f'<div id="{P("nb")}" style="position:absolute;left:0;right:0;top:1120px;text-align:center">'
           f'<div id="{P("n")}" style="font:900 170px Montserrat;line-height:1;color:{GOLD};letter-spacing:.01em;white-space:nowrap;text-shadow:0 10px 40px rgba(0,0,0,.7)">$0BN</div></div>')
    js = "".join(_rise(f"#{P(f'f{k}')}", .05 + k * .08, 60) + _rise(f"#{P(f'q{k}')}", .2 + k * .08, 40) for k in range(5))
    js += _num_js(P, "n", 0, b["total"], tc, 1.4, "$", "BN") + shake(cx, tc + 1.4, 14)
    return _scene2(cx, b, P, skyline(P), hook + "".join(figs) + num, js, [(0.0, "boom"), (tc, "riser"), (tc + 1.4, "stamp")])


def art_pc_owner(cx, b, P):
    """Ranked owner: '#n' + name, suited figure beside his club tile, net worth counts up, fact chip.
    b: rank, name=(first, last), club, role, worth (float, $bn), fact, look=dict(hair, skin, stache), w_rank, w_worth, w_fact."""
    tr, tw, tf = T(cx, b, "w_rank", .1), T(cx, b, "w_worth", cx.dur * .45), T(cx, b, "w_fact", cx.dur * .7)
    first, last = b["name"]
    lk = b.get("look", {})
    top = (f'<div id="{P("hd")}" style="position:absolute;left:60px;right:60px;top:390px;display:flex;align-items:center;gap:30px">'
           f'<div style="flex:none;width:200px;height:200px;border-radius:40px;background:{GOLD};display:flex;align-items:center;justify-content:center;'
           f'font:900 120px Montserrat;color:#1a1208;box-shadow:0 16px 40px rgba(0,0,0,.5)">#{b["rank"]}</div>'
           f'<div style="min-width:0"><div style="font:800 52px Montserrat;color:rgba(255,255,255,.8);white-space:nowrap">{first}</div>'
           f'<div style="font:900 {b.get("name_size", 84)}px Montserrat;line-height:1;color:#fff;white-space:nowrap">{last}</div></div></div>')
    fig = (f'<div id="{P("pp")}" style="position:absolute;left:120px;top:640px">'
           + person(P, 0, 0, .8, shirt="#1d2333", suit=lk.get("suit", "#1d2333"), hair=lk.get("hair"), skin=lk.get("skin"), stache=lk.get("stache"), sid="ow") + '</div>')
    club = (f'<div id="{P("cl")}" style="position:absolute;left:560px;top:660px;width:380px;text-align:center">'
            f'<div style="display:inline-block">{big_tile(b["club"], 280)}</div>'
            f'<div style="margin:16px auto 0;display:inline-block;padding:8px 22px;border-radius:16px;background:rgba(5,7,13,.85)">'
            f'<div style="font:900 40px Montserrat;letter-spacing:.06em;color:#fff;white-space:nowrap">{b["club_name"]}</div>'
            f'<div style="font:800 30px Montserrat;letter-spacing:.14em;color:{GOLD};white-space:nowrap">{b.get("role", "OWNER")}</div></div></div>')
    worth = (f'<div id="{P("wb")}" style="position:absolute;left:0;right:0;top:1060px;text-align:center">'
             f'<div id="{P("w")}" style="display:inline-block;padding:4px 36px;border-radius:26px;background:rgba(5,7,13,.75);border:4px solid {GOLD};'
             f'font:900 120px Montserrat;line-height:1.1;color:{GOLD};white-space:nowrap">$0BN</div>'
             + (f'<div style="font:900 34px Montserrat;letter-spacing:.14em;color:rgba(255,255,255,.75);margin-top:-6px">{b["worth_note"]}</div>' if b.get("worth_note") else "") + '</div>')
    fact = (f'<div id="{P("fc")}" style="position:absolute;left:40px;right:40px;top:1220px;text-align:center"><span style="display:inline-block;padding:10px 28px;'
            f'border-radius:18px;background:#fff;font:900 {b.get("fact_size", 44)}px Montserrat;color:#0b0d12;white-space:nowrap">{b["fact"]}</span></div>')
    dec = 1 if b["worth"] % 1 else 0
    js = (f'tl.set("#{P("hd")}", {{opacity: 0}}, 0);tl.fromTo("#{P("hd")}", {{opacity: 0, x: -200}}, {{opacity: 1, x: 0, duration: .35, ease: "expo.out"}}, {tr:.2f});'
          + _rise(f"#{P('pp')}", tr + .15, 120) + _rise(f"#{P('cl')}", tr + .3, 120)
          + _rise(f"#{P('wb')}", tw, 40) + _num_js(P, "w", 0, b["worth"], tw, .9, "$", "BN", dec) + shake(cx, tw + .9, 12)
          + _rise(f"#{P('fc')}", tf, 30))
    return _scene2(cx, b, P, skyline(P), top + fig + club + worth + fact, js, [(tr, "whoosh"), (tw, "coin"), (tw + .9, "boom"), (tf, "pop")])


def art_pc_subcta(cx, b, P):
    """Before #1: a locked mystery silhouette, then a SUBSCRIBE button gets tapped and flips to SUBSCRIBED."""
    tb, tt = T(cx, b, "w_btn", .3), T(cx, b, "w_tap", cx.dur * .6)
    fig = (f'<div style="position:absolute;left:390px;top:420px;filter:brightness(0) drop-shadow(0 0 3px rgba(232,178,90,.9))">'
           + person(P, 0, 0, .8, suit="#222", sid="mys") + '</div>'
           f'<div style="position:absolute;left:390px;width:240px;top:460px;text-align:center;font:900 90px Montserrat;color:{GOLD}">?</div>'
           f'<div style="position:absolute;left:0;right:0;top:860px;text-align:center"><span style="display:inline-block;padding:8px 30px;border-radius:16px;'
           f'background:{GOLD};font:900 60px Montserrat;color:#1a1208">#1</span></div>')
    btn = (f'<div id="{P("bt")}" style="position:absolute;left:0;right:0;top:1020px;text-align:center">'
           f'<div style="position:relative;display:inline-block">'
           f'<div id="{P("red")}" style="padding:26px 70px;border-radius:70px;background:#ff0033;font:900 76px Montserrat;color:#fff;white-space:nowrap;box-shadow:0 18px 40px rgba(0,0,0,.55)">SUBSCRIBE</div>'
           f'<div id="{P("grey")}" style="position:absolute;inset:0;border-radius:70px;background:#3b3f4a;display:flex;align-items:center;justify-content:center;'
           f'font:900 64px Montserrat;color:#e8e8e8;white-space:nowrap">SUBSCRIBED ✓</div></div></div>')
    cursor = (f'<div id="{P("cur")}" style="position:absolute;left:700px;top:1100px">'
              '<svg width="110" height="130" viewBox="0 0 22 26"><path d="M8 2 V15 L5 12 Q3 10.5 2 12 L7 20 Q8.5 23 12 23 H15 Q19 23 19 19 V12 Q19 10 17 10 Q16 10 15.5 11 '
              'Q15.5 9 13.5 9 Q12.5 9 12 10 Q12 8.5 10.5 8.5 Q10 8.5 10 9 V2 Q10 0.5 9 0.5 Q8 0.5 8 2 Z" fill="#fff" stroke="#111" stroke-width="1.2"/></svg></div>')
    js = (_rise(f"#{P('bt')}", tb, 60) + f'tl.set("#{P("grey")}", {{opacity: 0}}, 0);'
          f'tl.set("#{P("cur")}", {{opacity: 0}}, 0);tl.fromTo("#{P("cur")}", {{opacity: 0, x: 160, y: 140}}, {{opacity: 1, x: 0, y: 0, duration: .45, ease: "power2.out"}}, {tt - .5:.2f});'
          f'tl.to("#{P("cur")}", {{scale: .85, duration: .08}}, {tt:.2f});tl.to("#{P("cur")}", {{scale: 1, duration: .12}}, {tt + .08:.2f});'
          f'tl.to("#{P("bt")}", {{scale: .93, duration: .08}}, {tt:.2f});tl.to("#{P("bt")}", {{scale: 1, duration: .2, ease: "back.out(3)"}}, {tt + .08:.2f});'
          f'tl.to("#{P("grey")}", {{opacity: 1, duration: .1}}, {tt + .05:.2f});')
    return _scene2(cx, b, P, skyline(P), fig + btn + cursor, js, [(tb, "pop"), (tt, "stamp")])


def art_pc_fund(cx, b, P):
    """Twist: club tile + 'NOT A PERSON' stamp, then a richest person's bar is dwarfed by a fund's bar.
    b: club, club_name, stamp, rows=[(label, value, text, colour, word)], w_stamp."""
    ts = T(cx, b, "w_stamp", .4)
    club = (f'<div id="{P("cl")}" style="position:absolute;left:0;right:0;top:400px;text-align:center">'
            f'<div style="display:inline-block">{big_tile(b["club"], 240)}</div>'
            f'<div style="margin-top:14px"><span style="display:inline-block;padding:6px 22px;border-radius:14px;background:rgba(5,7,13,.85);font:900 44px Montserrat;color:#fff;white-space:nowrap">{b["club_name"]}</span></div></div>')
    stamp = (f'<div id="{P("st")}" style="position:absolute;left:0;right:0;top:768px;text-align:center"><span style="display:inline-block;padding:8px 30px;'
             f'border:8px solid #ff3b4e;border-radius:18px;background:rgba(10,0,0,.6);font:900 66px Montserrat;color:#ff3b4e;white-space:nowrap;transform:rotate(-6deg)">{b["stamp"]}</span></div>')
    vmax = max(r[1] for r in b["rows"])
    rows, js, cues = ['<div style="position:absolute;left:30px;right:30px;top:930px;height:378px;border-radius:26px;background:rgba(5,7,13,.8)"></div>'], [], [(ts, "stamp")]
    for k, (lab, v, txt, col, w) in enumerate(b["rows"]):
        t = T(cx, {"w": w}, "w", 1 + k)
        y = 955 + k * 170
        wd = max(8, 960 * v / vmax)
        rid = P(f"r{k}")
        rows.append(f'<div id="{rid}" style="position:absolute;left:60px;top:{y}px;width:960px">'
                    f'<div style="display:flex;justify-content:space-between;font:900 42px Montserrat;color:#fff;white-space:nowrap"><span>{lab}</span>'
                    f'<span style="color:{col}">{txt}</span></div>'
                    f'<div id="{rid}f" style="margin-top:12px;width:{wd:.0f}px;height:80px;border-radius:12px;background:{col};transform-origin:0 50%"></div></div>')
        js.append(f'tl.set("#{rid}", {{opacity: 0}}, 0);tl.to("#{rid}", {{opacity: 1, duration: .15}}, {t:.2f});'
                  f'tl.fromTo("#{rid}f", {{scaleX: 0}}, {{scaleX: 1, duration: {.4 if k == 0 else 1.2}, ease: "power2.out"}}, {t:.2f});')
        cues.append((t, "pop" if k == 0 else "riser"))
        if k: js.append(shake(cx, t + 1.2, 14)); cues.append((t + 1.2, "boom"))
    js.append(_rise(f"#{P('cl')}", .1, 60) + f'tl.set("#{P("st")}", {{opacity: 0}}, 0);tl.fromTo("#{P("st")}", {{opacity: 0, scale: 1.8}}, '
              f'{{opacity: 1, scale: 1, duration: .25, ease: "back.out(2)"}}, {ts:.2f});' + shake(cx, ts + .1, 14))
    return _scene2(cx, b, P, skyline(P), club + stamp + "".join(rows), "".join(js), cues)
