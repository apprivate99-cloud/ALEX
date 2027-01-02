"""Paycheck kit, part 6: 'modern star in 1888' scenes.

A 2026 | 1888 split screen (modern striker vs a sepia Victorian footballer on a muddy pitch), a stopwatch, a mill with a
clock-in card, 'unstoppable' comparison bars, a Ballon d'Or that didn't exist yet, and a mud-and-leather-ball ending.
"""
from scenes import shake
from paycheck import GOLD, world, crowd, crowd_js
from paycheck2 import T, _scene2, person

RED9 = "#dc052d"
SHD = "text-shadow:0 6px 0 rgba(0,0,0,.35),0 12px 34px rgba(0,0,0,.6)"
SEPIA = "filter:sepia(.85) saturate(1.1) contrast(1.05)"


_K = [dict(shirt=RED9, shorts="#f4f4f4", socks=RED9, num="9", num_col="#fff", hair=None, tag=RED9)]


def striker(P, x, y, scale=1.0, arms_up=False, sid="ks"):
    k = _K[0]
    return person(P, x, y, scale, shirt=k["shirt"], shorts=k["shorts"], socks=k["socks"], num=k["num"], num_col=k["num_col"], arms_up=arms_up, sid=sid, hair=k.get("hair"), skin=k.get("skin"), stache=k.get("stache"))


def victorian(P, x, y, scale=1.0, sid="vic"):
    """1888 footballer: striped shirt, long knickerbockers, flat cap, moustache (same box as person())."""
    base = person(P, 0, 0, scale, shirt="#f2ede2", shorts="#f2ede2", socks="#3a2a1a", sid=sid)
    over = (f'<svg width="{300 * scale:.0f}" height="{600 * scale:.0f}" viewBox="0 0 220 440" style="position:absolute;left:0;top:0;overflow:visible">'
            '<rect x="58" y="150" width="104" height="14" fill="#7a2b22"/><rect x="58" y="180" width="104" height="14" fill="#7a2b22"/>'
            '<rect x="58" y="210" width="104" height="14" fill="#7a2b22"/>'
            '<rect x="64" y="234" width="92" height="112" rx="14" fill="#f2ede2"/><rect x="108" y="250" width="4" height="96" fill="#d8d0c0"/>'
            '<path d="M66 56 Q70 22 112 22 Q152 24 156 52 L172 60 Q170 66 150 64 L70 64 Z" fill="#4a3a2a"/>'
            '<path d="M90 92 Q100 86 110 92 Q120 86 130 92 Q124 100 110 96 Q96 100 90 92 Z" fill="#3a2414"/></svg>')
    return f'<div style="position:absolute;left:{x}px;top:{y}px">{base}{over}</div>'


def mud(P):
    """Grey sky, wooden rail, churned muddy pitch with puddles (apply sepia on a wrapper)."""
    return ('<div style="position:absolute;inset:-60px;background:linear-gradient(180deg,#5d6670 0%,#8a8f94 60%,#a7a49c 75%)"></div>'
            '<div style="position:absolute;left:-60px;right:-60px;top:860px;height:330px;background:#3b3a36"></div>'
            + "".join(f'<div style="position:absolute;left:{x}px;top:920px;width:16px;height:270px;background:#5a4630"></div>' for x in range(-20, 1100, 120))
            + '<div style="position:absolute;left:-60px;right:-60px;top:960px;height:14px;background:#6b553a"></div>'
            '<div style="position:absolute;left:-60px;right:-60px;top:1060px;height:14px;background:#6b553a"></div>'
            '<div style="position:absolute;left:-60px;right:-60px;top:1190px;bottom:-60px;background:linear-gradient(180deg,#5b4a32,#3e3122)"></div>'
            + "".join(f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;border-radius:50%;background:rgba(150,160,165,.55)"></div>'
                      for x, y, w, h in ((90, 1330, 220, 40), (640, 1420, 300, 50), (380, 1560, 260, 44), (820, 1250, 160, 30))))


def leather_ball(size=120):
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 100 100"><circle cx="50" cy="50" r="46" fill="#7a4a22" stroke="#4a2a10" stroke-width="4"/>'
            '<path d="M50 6 Q62 50 50 94 M8 44 Q50 34 92 44 M12 66 Q50 58 88 66" fill="none" stroke="#4a2a10" stroke-width="4"/>'
            '<path d="M44 40 H56 M44 48 H56 M44 56 H56" stroke="#e8d6b0" stroke-width="3"/></svg>')


def _half(P, side, inner):
    left = 0 if side == "L" else 540
    return (f'<div style="position:absolute;left:{left}px;top:0;width:540px;height:1920px;overflow:hidden;{SEPIA if side == "R" else ""}">'
            f'<div style="position:absolute;left:-270px;top:0;width:1080px;height:1920px">{inner}</div></div>')


def art_pc_era(cx, b, P):
    """Frame-0 hook / loop: 2026 striker | 1888 sepia footballer, year tags, optional pay figures (b: l_amt, r_amt, w_l, w_r)."""
    L = _half(P, "L", world(P, "night") + crowd(P, 1290, raised=(3, 5, 8)) + striker(P, 412, 760, .85, arms_up=b.get("arms", False)))
    R = _half(P, "R", mud(P) + victorian(P, 412, 760, .85))
    seam = '<div style="position:absolute;left:532px;top:520px;width:16px;height:1400px;background:#fff;box-shadow:0 0 40px rgba(255,255,255,.7)"></div>'
    tags = "".join(f'<div style="position:absolute;left:{x}px;width:540px;top:{b.get("tag_y", 500)}px;text-align:center"><span style="display:inline-block;padding:6px 26px;'
                   f'border-radius:14px;background:{bg};font:900 64px Montserrat;letter-spacing:.04em;color:{fg}">{yr}</span></div>'
                   for x, yr, bg, fg in ((0, b.get("now_tag", "2026"), _K[0]["tag"], _K[0].get("tag_fg", "#fff")), (540, "1888", "#c9a46a", "#2a1c0c")))
    out, js, cues = [], [], []
    for side, x, key, wkey in (("l", 0, "l_amt", "w_l"), ("r", 540, "r_amt", "w_r")):
        if b.get(key):
            t = T(cx, b, wkey, .3)
            aid = P(f"a{side}")
            out.append(f'<div id="{aid}" style="position:absolute;left:{x}px;width:540px;top:600px;text-align:center;font:900 {b.get("amt_size", 84)}px Montserrat;'
                       f'letter-spacing:.01em;color:{GOLD};white-space:nowrap;text-shadow:0 0 6px #000,0 8px 30px rgba(0,0,0,.85)">{b[key]}'
                       f'<div style="font:900 34px Montserrat;letter-spacing:.12em;color:#fff">A WEEK</div></div>')
            js.append(f'tl.set("#{aid}", {{opacity: 0}}, 0);tl.fromTo("#{aid}", {{opacity: 0, scale: 1.6}}, {{opacity: 1, scale: 1, duration: .3, ease: "back.out(2)"}}, {t:.2f});'
                      + shake(cx, t + .05, 12))
            cues.append((t, "boom"))
    if b.get("btns"):
        tb = T(cx, b, "w_btn", .4)
        out.append(f'<div id="{P("btn")}" style="position:absolute;left:0;right:0;top:{b.get("btn_top", 610)}px;display:flex;justify-content:center;gap:40px">'
                   f'<div style="padding:20px 50px;border-radius:24px;background:#2fd47a;color:#08130c;font:900 60px Montserrat">YES</div>'
                   f'<div style="padding:20px 50px;border-radius:24px;background:#e8343a;color:#fff;font:900 60px Montserrat">NO</div></div>')
        js.append(f'tl.set("#{P("btn")}", {{opacity: 0}}, 0);tl.fromTo("#{P("btn")}", {{opacity: 0, scale: .6}}, {{opacity: 1, scale: 1, duration: .35, ease: "back.out(2)"}}, {tb:.2f});')
        cues.append((tb, "pop"))
    if b.get("hook"):
        out.append(f'<div style="position:absolute;left:30px;right:30px;top:270px;text-align:center;font:900 76px Montserrat;line-height:1.08;text-transform:uppercase;'
                   f'color:#fff;text-shadow:0 0 8px #000,0 6px 24px rgba(0,0,0,.8)">{b["hook"]}</div>')
        js.append(shake(cx, .05, 14)); cues.append((0.0, "boom"))
    return _scene2(cx, b, P, "", L + R + seam + tags + "".join(out), "".join(js) + crowd_js(P, dur=cx.dur), cues)


def art_pc_stopwatch(cx, b, P):
    """'£700 in today's money' then a stopwatch races to mm:ss (b: amount, secs, w_amt, w_go)."""
    ta, tg = T(cx, b, "w_amt", .3), T(cx, b, "w_go", 1.5)
    secs = b["secs"]
    run = b.get("run", 1.6)
    amt = (f'<div id="{P("amt")}" style="position:absolute;left:0;right:0;top:{b.get("amt_top", 540)}px;text-align:center">'
           f'<div style="font:900 {b.get("amt_size", 150)}px Montserrat;letter-spacing:.01em;color:{GOLD};text-shadow:0 8px 30px rgba(0,0,0,.6)">{b["amount"]}</div>'
           f'<div style="font:900 40px Montserrat;letter-spacing:.12em;color:#fff">{b.get("amt_sub", "IN TODAY\'S MONEY")}</div></div>')
    watch = (f'<div style="position:absolute;left:300px;top:810px;width:440px;height:440px">'
             f'<div style="position:absolute;left:195px;top:-40px;width:70px;height:56px;border-radius:12px;background:#c9ced8"></div>'
             f'<div style="position:absolute;inset:0;border-radius:50%;background:#f4f1ea;border:22px solid #1c2233;box-shadow:0 30px 80px rgba(0,0,0,.6)"></div>'
             f'<div id="{P("hand")}" style="position:absolute;left:224px;top:50px;width:12px;height:186px;border-radius:6px;background:#e8343a;transform-origin:6px 180px"></div>'
             f'<div style="position:absolute;left:206px;top:206px;width:48px;height:48px;border-radius:50%;background:#1c2233"></div>'
             f'<div id="{P("dig")}" style="position:absolute;left:0;right:0;top:280px;text-align:center;font:900 72px Montserrat;color:#1c2233">00:00</div></div>')
    js = (f'tl.set("#{P("amt")}", {{opacity: 0}}, 0);tl.fromTo("#{P("amt")}", {{opacity: 0, scale: 1.5}}, {{opacity: 1, scale: 1, duration: .3, ease: "back.out(2)"}}, {ta:.2f});'
          f'tl.fromTo("#{P("hand")}", {{rotation: 0}}, {{rotation: {secs / 60 * 360:.0f}, duration: {run}, ease: "power2.inOut"}}, {tg:.2f});'
          f'(function(){{ const o = {{v: 0}}, el = document.querySelector("#{P("dig")}"); tl.fromTo(o, {{v: 0}}, {{v: {secs}, duration: {run}, ease: "power2.inOut", '
          f'onUpdate: () => {{ const s = Math.round(o.v); el.textContent = String(Math.floor(s / 60)).padStart(2, "0") + ":" + String(s % 60).padStart(2, "0"); }} }}, {tg:.2f}); }})();'
          + shake(cx, tg + run, 10))
    return _scene2(cx, b, P, world(P, "night", stadium=True, pitch=False), amt + watch, js, [(ta, "coin"), (tg, "riser"), (tg + run, "boom")])


def art_pc_mill(cx, b, P):
    """Sepia mill: brick wall, chimney smoke, the Victorian player, and a clock-in card stamped on w_card."""
    tc = T(cx, b, "w_card", cx.dur * .5)
    scene = ('<div style="position:absolute;inset:-60px;background:linear-gradient(180deg,#6b6f75,#9a978f)"></div>'
             '<div style="position:absolute;left:780px;top:640px;width:120px;height:340px;background:repeating-linear-gradient(0deg,#7a3b28 0 30px,#6a3020 30px 34px)"></div>'
             + "".join(f'<div id="{P(f"sm{k}")}" style="position:absolute;left:{790 + k * 40}px;top:{560 - k * 30}px;width:{120 + k * 30}px;height:{110 + k * 30}px;border-radius:50%;background:rgba(60,60,60,.55)"></div>' for k in range(3))
             + '<div style="position:absolute;left:-60px;right:-60px;top:820px;height:400px;background:repeating-linear-gradient(0deg,#8a4a32 0 38px,#6f3a26 38px 42px)"></div>'
             + "".join(f'<div style="position:absolute;left:{x}px;top:880px;width:120px;height:150px;background:#2a2420;border:8px solid #c9b48a"></div>' for x in (60, 900))
             + '<div style="position:absolute;left:-60px;right:-60px;top:1220px;bottom:-60px;background:#4a3e30"></div>')
    card = (f'<div id="{P("card")}" style="position:absolute;left:510px;top:1010px;width:360px;padding:18px 0;border-radius:10px;background:#efe3c4;'
            f'text-align:center;box-shadow:0 14px 40px rgba(0,0,0,.55);transform:rotate(-4deg)">'
            f'<div style="font:900 30px Montserrat;letter-spacing:.14em;color:#3a2a1a">CLOCK-IN CARD</div>'
            f'<div style="font:900 44px Montserrat;color:#7a2b22">{_K[0].get("card", "H. KANE")}</div>'
            f'<div style="font:800 30px Montserrat;color:#3a2a1a">MON · 6:00 AM</div></div>')
    body = f'<div style="position:absolute;inset:0;{SEPIA}">{scene}{victorian(P, 160, 800, .85)}</div>' + card
    js = (f'tl.set("#{P("card")}", {{opacity: 0}}, 0);tl.fromTo("#{P("card")}", {{opacity: 0, scale: 1.6, rotation: -14}}, {{opacity: 1, scale: 1, rotation: -4, duration: .3, ease: "back.out(2)"}}, {tc:.2f});'
          + "".join(f'tl.fromTo("#{P(f"sm{k}")}", {{x: 0, y: 0}}, {{x: 90, y: -20, duration: {cx.dur:.2f}, ease: "none"}}, 0);' for k in range(3))
          + shake(cx, tc + .05, 10))
    return _scene2(cx, b, P, "", body, js, [(tc, "stamp")])


def art_pc_power(cx, b, P):
    """Chips pop on words (training/diet/science), then three 2026-vs-1888 bars fill on their words."""
    out, js, cues = [], [], []
    for k, (txt, w) in enumerate(b.get("chips", [])):
        t = T(cx, {"w": w}, "w", .3 + k * .4)
        cid = P(f"ch{k}")
        out.append(f'<div id="{cid}" style="position:absolute;left:{60 + k * 330}px;width:300px;top:560px;text-align:center"><span style="display:inline-block;padding:10px 0;width:290px;'
                   f'border-radius:16px;background:rgba(255,255,255,.12);border:3px solid rgba(255,255,255,.3);font:900 36px Montserrat;color:#fff">{txt}</span></div>')
        js.append(f'tl.set("#{cid}", {{opacity: 0}}, 0);tl.fromTo("#{cid}", {{opacity: 0, y: 30}}, {{opacity: 1, y: 0, duration: .25, ease: "back.out(2)"}}, {t:.2f});')
        cues.append((t, "pop"))
    for k, (lab, w) in enumerate(b["bars"]):
        t = T(cx, {"w": w}, "w", 2 + k * .4)
        y = 700 + k * 170
        out.append(f'<div style="position:absolute;left:90px;top:{y}px;font:900 44px Montserrat;letter-spacing:.06em;color:#fff">{lab}</div>'
                   f'<div style="position:absolute;left:90px;right:90px;top:{y + 58}px;height:34px;border-radius:17px;background:rgba(255,255,255,.12);overflow:hidden">'
                   f'<div id="{P(f"b{k}")}" style="width:96%;height:100%;border-radius:17px;background:{RED9};transform-origin:0 50%"></div></div>'
                   f'<div style="position:absolute;left:90px;right:90px;top:{y + 100}px;height:22px;border-radius:11px;background:rgba(255,255,255,.12);overflow:hidden">'
                   f'<div id="{P(f"o{k}")}" style="width:58%;height:100%;border-radius:11px;background:#c9a46a;transform-origin:0 50%"></div></div>')
        js.append(f'tl.fromTo("#{P(f"b{k}")}", {{scaleX: 0}}, {{scaleX: 1, duration: .45, ease: "expo.out"}}, {t:.2f});'
                  f'tl.fromTo("#{P(f"o{k}")}", {{scaleX: 0}}, {{scaleX: 1, duration: .45, ease: "expo.out"}}, {t + .1:.2f});')
        cues.append((t, "whoosh"))
    legend = (f'<div style="position:absolute;left:0;right:0;top:1215px;text-align:center;font:800 30px Montserrat;letter-spacing:.08em;color:rgba(255,255,255,.85)">'
              f'<span style="display:inline-block;width:26px;height:18px;border-radius:9px;background:{RED9};margin-right:10px"></span>KANE '
              f'<span style="display:inline-block;width:26px;height:18px;border-radius:9px;background:#c9a46a;margin:0 10px 0 34px"></span>1888 PLAYERS</div>')
    return _scene2(cx, b, P, world(P, "night", stadium=True, pitch=False), "".join(out) + legend, "".join(js), cues)


def ballon(size=300):
    return (f'<svg width="{size}" height="{size * 1.3:.0f}" viewBox="0 0 100 130">'
            f'<circle cx="50" cy="46" r="40" fill="{GOLD}"/><path d="M18 36 Q50 20 82 36 M14 56 Q50 72 86 56 M50 6 Q34 46 50 86 M50 6 Q66 46 50 86" fill="none" stroke="#a87a2a" stroke-width="3"/>'
            f'<path d="M30 28 Q36 18 48 16" fill="none" stroke="rgba(255,255,255,.6)" stroke-width="5" stroke-linecap="round"/>'
            f'<path d="M36 84 L64 84 L70 112 L30 112 Z" fill="#c9922f"/><rect x="22" y="110" width="56" height="14" rx="3" fill="#3a2a10"/></svg>')


def art_pc_ballon(cx, b, P):
    """Golden ball. mode='missing': greyed + 'NOT INVENTED' stamp and a 1888 -> 1956 timeline. mode='won': glow + '2026 WINNER'."""
    won = b.get("mode") == "won"
    ts = T(cx, b, "w_stamp", cx.dur * .5)
    trophy = (f'<div id="{P("tr")}" style="position:absolute;left:390px;top:560px;{"" if won else "filter:grayscale(.8) brightness(.8)"}">{ballon(300)}</div>')
    if won:
        glow = f'<div id="{P("gl")}" style="position:absolute;left:240px;top:470px;width:600px;height:600px;border-radius:50%;background:radial-gradient(circle,rgba(232,178,90,.55),rgba(0,0,0,0) 65%)"></div>'
        stamp = (f'<div id="{P("st")}" style="position:absolute;left:0;right:0;top:1000px;text-align:center"><span style="display:inline-block;padding:10px 34px;border-radius:18px;'
                 f'background:{GOLD};font:900 64px Montserrat;color:#1a1208">2026 WINNER</span></div>')
        js = (f'tl.fromTo("#{P("gl")}", {{opacity: 0, scale: .6}}, {{opacity: 1, scale: 1, duration: .6, ease: "expo.out"}}, {ts - .2:.2f});'
              f'tl.fromTo("#{P("tr")}", {{scale: .9}}, {{scale: 1.08, duration: .4, ease: "back.out(2)"}}, {ts:.2f});'
              f'tl.set("#{P("st")}", {{opacity: 0}}, 0);tl.fromTo("#{P("st")}", {{opacity: 0, scale: 1.5}}, {{opacity: 1, scale: 1, duration: .3, ease: "back.out(2)"}}, {ts:.2f});'
              + shake(cx, ts + .05, 12))
        return _scene2(cx, b, P, world(P, "night", stadium=True, pitch=False), glow + trophy + stamp, js, [(ts, "boom")])
    tl_y = 1120
    tline = (f'<div id="{P("tl")}" style="position:absolute;left:120px;right:120px;top:{tl_y}px;height:8px;border-radius:4px;background:rgba(255,255,255,.5)"></div>'
             f'<div style="position:absolute;left:90px;top:{tl_y + 26}px;font:900 48px Montserrat;color:#c9a46a">1888</div>'
             f'<div id="{P("y56")}" style="position:absolute;right:90px;top:{tl_y + 26}px;font:900 48px Montserrat;color:{GOLD}">1956</div>')
    stamp = (f'<div id="{P("st")}" style="position:absolute;left:0;right:0;top:880px;text-align:center"><span style="display:inline-block;padding:4px 26px;border:8px solid #e8343a;'
             f'border-radius:14px;font:900 66px Montserrat;color:#e8343a;background:rgba(255,255,255,.95);transform:rotate(-6deg)">NOT INVENTED</span></div>')
    ty = T(cx, b, "w_year", cx.dur * .8)
    js = (f'tl.set("#{P("st")}", {{opacity: 0}}, 0);tl.fromTo("#{P("st")}", {{opacity: 0, scale: 2}}, {{opacity: 1, scale: 1, duration: .25, ease: "back.out(2)"}}, {ts:.2f});'
          f'tl.fromTo("#{P("tl")}", {{scaleX: 0}}, {{scaleX: 1, duration: .6, ease: "power2.inOut", transformOrigin: "0 50%"}}, {ty - .5:.2f});'
          f'tl.set("#{P("y56")}", {{opacity: 0}}, 0);tl.fromTo("#{P("y56")}", {{opacity: 0, scale: 1.5}}, {{opacity: 1, scale: 1, duration: .25, ease: "back.out(2)"}}, {ty:.2f});'
          + shake(cx, ts + .08, 12))
    return _scene2(cx, b, P, world(P, "night", stadium=True, pitch=False), trophy + tline + stamp, js, [(ts, "stamp"), (ty, "pop")])


def art_pc_mudpitch(cx, b, P):
    """Sepia muddy pitch, a heavy leather ball rolls in; chips (MUDDY PITCHES / HEAVY BALL / BRUTAL TACKLES) pop on words."""
    tb = T(cx, b, "w_ball", .3)
    ball = f'<div id="{P("ball")}" style="position:absolute;left:470px;top:1180px">{leather_ball(140)}</div>'
    body = f'<div style="position:absolute;inset:0;{SEPIA}">{mud(P)}{victorian(P, 150, 760, .85, sid="v1")}{victorian(P, 700, 760, .85, sid="v2")}{ball}</div>'
    out, js, cues = [], [], []
    for k, (txt, w) in enumerate(b["chips"]):
        t = T(cx, {"w": w}, "w", .5 + k * .6)
        cid = P(f"c{k}")
        out.append(f'<div id="{cid}" style="position:absolute;left:0;right:0;top:{530 + k * 80}px;text-align:center"><span style="display:inline-block;padding:6px 26px;border-radius:14px;'
                   f'background:#2a1c0c;border:3px solid #c9a46a;font:900 42px Montserrat;color:#f2e6c8">{txt}</span></div>')
        js.append(f'tl.set("#{cid}", {{opacity: 0}}, 0);tl.fromTo("#{cid}", {{opacity: 0, scale: 1.4}}, {{opacity: 1, scale: 1, duration: .28, ease: "back.out(2)"}}, {t:.2f});'
                  + shake(cx, t + .05, 8))
        cues.append((t, "thud"))
    js.append(f'tl.fromTo("#{P("ball")}", {{x: -600, rotation: -540}}, {{x: 0, rotation: 0, duration: 1.2, ease: "power2.out"}}, {tb:.2f});')
    return _scene2(cx, b, P, "", body + "".join(out), "".join(js), cues)


def art_pc_paypacket(cx, b, P):
    """Pay comparison (not the hook frame): sepia 1888 wage packet on top, modern bank notification below.
    b: old=(tag, amount), new=(tag, amount), w_old, w_new."""
    to, tn = T(cx, b, "w_old", .3), T(cx, b, "w_new", cx.dur * .6)
    (otag, oamt), (ntag, namt) = b["old"], b["new"]
    env = ('<svg width="230" height="170" viewBox="0 0 230 170"><rect x="6" y="20" width="218" height="144" rx="10" fill="#b98a52" stroke="#6b4a26" stroke-width="5"/>'
           '<path d="M6 30 L115 100 L224 30" fill="none" stroke="#6b4a26" stroke-width="5"/>'
           '<text x="115" y="150" text-anchor="middle" font-family="Georgia,serif" font-style="italic" font-weight="700" font-size="34" fill="#3a2414">Wages</text></svg>')
    old = (f'<div id="{P("old")}" style="position:absolute;left:70px;right:70px;top:{480 + b.get("dy", 0)}px;height:320px;border-radius:28px;background:#d9ccb2;'
           f'box-shadow:0 24px 60px rgba(0,0,0,.5);display:flex;align-items:center;gap:34px;padding:0 44px;box-sizing:border-box">{env}'
           f'<div><div style="display:inline-block;padding:6px 20px;border-radius:12px;background:#6b4a26;font:900 34px Montserrat;letter-spacing:.06em;color:#f2e6c8;white-space:nowrap">{otag}</div>'
           f'<div style="font:900 150px Georgia,serif;line-height:1.05;color:#3a2414;white-space:nowrap">{oamt}</div>'
           f'<div style="font:900 36px Montserrat;letter-spacing:.12em;color:#6b4a26">A WEEK</div></div></div>')
    vs = (f'<div id="{P("vs")}" style="position:absolute;left:490px;top:{822 + b.get("dy", 0)}px;width:100px;height:100px;border-radius:50%;background:#fff;'
          f'display:flex;align-items:center;justify-content:center;font:900 46px Montserrat;color:#0b0d12;box-shadow:0 10px 30px rgba(0,0,0,.5)">VS</div>')
    new = (f'<div id="{P("new")}" style="position:absolute;left:70px;right:70px;top:{944 + b.get("dy", 0)}px;height:300px;border-radius:28px;background:linear-gradient(160deg,#1d2b55,#0b0f1e);'
           f'border:4px solid rgba(255,255,255,.15);box-shadow:0 24px 60px rgba(0,0,0,.55);padding:30px 40px;box-sizing:border-box">'
           f'<div style="display:inline-block;padding:6px 20px;border-radius:12px;background:{_K[0]["tag"]};font:900 34px Montserrat;letter-spacing:.06em;color:{_K[0].get("tag_fg", "#fff")};white-space:nowrap">{ntag}</div>'
           f'<div style="margin-top:18px;padding:16px 24px;border-radius:20px;background:rgba(255,255,255,.95)">'
           f'<div style="display:flex;align-items:center;gap:12px;font:800 28px Montserrat;color:#56607a;white-space:nowrap">'
           f'<span style="display:inline-block;width:26px;height:26px;border-radius:7px;background:#2fae66"></span>BANK · WEEKLY WAGES</div>'
           f'<div style="font:900 84px Montserrat;letter-spacing:.01em;color:#0b0d12;white-space:nowrap">+{namt}</div></div></div>')
    js = (f'tl.set("#{P("old")}", {{opacity: 0}}, 0);tl.fromTo("#{P("old")}", {{opacity: 0, x: -140, rotation: -3}}, {{opacity: 1, x: 0, rotation: 0, duration: .35, ease: "back.out(1.8)"}}, {to:.2f});'
          f'tl.set("#{P("vs")}", {{opacity: 0}}, 0);tl.fromTo("#{P("vs")}", {{opacity: 0, scale: .4}}, {{opacity: 1, scale: 1, duration: .25, ease: "back.out(2.5)"}}, {(to + tn) / 2:.2f});'
          f'tl.set("#{P("new")}", {{opacity: 0}}, 0);tl.fromTo("#{P("new")}", {{opacity: 0, y: 140, scale: .9}}, {{opacity: 1, y: 0, scale: 1, duration: .35, ease: "back.out(1.8)"}}, {tn:.2f});'
          + shake(cx, tn + .1, 14))
    return _scene2(cx, b, P, world(P, "night", stadium=True, pitch=False), old + vs + new, js, [(to, "thud"), (tn, "coin"), (tn + .05, "boom")])


def art_pc_fall(cx, b, P):
    """Hook: the striker is already running on a modern floodlit pitch that is cracking under him; at w_fall the pitch
    opens, he drops through a tunnel while the year spins 2026 -> 1888, and lands with a splat on a sepia muddy field
    (he stays in colour). Victorian players look on; the question sits on top."""
    early = b.get("start_falling", False)
    t1 = -0.12 if early else T(cx, b, "w_fall", .9)
    t2 = t1 + b.get("fall", 1.1)
    crack = ('<svg viewBox="0 0 1080 1920" style="position:absolute;inset:0;width:100%;height:100%">'
             f'<path id="{P("ck")}" d="M300 1290 L380 1270 L430 1300 L520 1275 L560 1310 L640 1280 L700 1305 L790 1285" fill="none" stroke="#0b0d12" stroke-width="10" '
             'stroke-linejoin="round" stroke-dasharray="700" stroke-dashoffset="700"/></svg>')
    hole = f'<div id="{P("hole")}" style="position:absolute;left:290px;top:1210px;width:500px;height:150px;border-radius:50%;background:radial-gradient(#000 55%,#1a1208)"></div>'
    modern = (f'<div id="{P("mod")}" style="position:absolute;inset:0">{world(P, "night")}{crowd(P, 1420, raised=(2, 6, 9))}{crack}{hole}</div>')
    lines = "".join(f'<div id="{P(f"ln{k}")}" style="position:absolute;left:{(k * 97) % 1040}px;top:0;width:8px;height:{220 + (k * 53) % 200}px;border-radius:4px;background:rgba(255,230,190,.35)"></div>' for k in range(14))
    tunnel = (f'<div id="{P("tun")}" style="position:absolute;inset:-60px;background:radial-gradient(circle at 50% 50%,#3a2a14,#07060a 70%)">{lines}'
              f'<div id="{P("yr")}" style="position:absolute;left:0;right:0;top:900px;text-align:center;font:900 220px Montserrat;color:#f2c46b;text-shadow:0 10px 40px rgba(0,0,0,.8)">{b.get("from_year", 2026)}</div></div>')
    splats = "".join(f'<div id="{P(f"sp{k}")}" style="position:absolute;left:{530 + dx}px;top:{1240 + dy}px;width:{w}px;height:{w * .7:.0f}px;border-radius:50%;background:#4a3a24"></div>'
                     for k, (dx, dy, w) in enumerate([(-200, -30, 70), (-140, -80, 46), (140, -60, 60), (200, -20, 40), (-40, -110, 36), (60, -100, 50)]))
    old = (f'<div id="{P("old")}" style="position:absolute;inset:0;{SEPIA}">{mud(P)}{victorian(P, 60, 780, .78, sid="v1")}{victorian(P, 790, 780, .78, sid="v2")}{splats}</div>')
    note = (f'<div style="position:absolute;left:190px;top:200px;width:120px;height:64px;border-radius:8px;background:#8e5bb5;border:4px solid #2a1840;'
            f'transform:rotate(-14deg);font:900 34px Montserrat;color:#fff;text-align:center;line-height:56px">£20</div>') if b.get("note") else ""
    hero = f'<div id="{P("h")}" style="position:absolute;left:412px;top:760px;transform-origin:50% 100%">{striker(P, 0, 0, .85)}{note}</div>'
    q = (f'<div id="{P("q")}" style="position:absolute;left:30px;right:30px;top:270px;text-align:center;font:900 72px Montserrat;line-height:1.08;text-transform:uppercase;'
         f'color:#fff;text-shadow:0 0 8px #000,0 6px 24px rgba(0,0,0,.8)">{b.get("hook", "")}</div>')
    if early:
        js = (f'tl.set("#{P("ck")}", {{strokeDashoffset: 0}}, 0);'
              f'tl.fromTo("#{P("h")}", {{y: 120, rotation: -12, scaleY: .92}}, {{y: 420, rotation: -25, scaleY: .85, duration: .2, ease: "power2.in"}}, 0);')
    else:
        js = (f'tl.fromTo("#{P("ck")}", {{strokeDashoffset: 380}}, {{strokeDashoffset: 0, duration: {t1:.2f}, ease: "power1.in"}}, 0);'
              f'tl.fromTo("#{P("mod")}", {{x: -5}}, {{x: 5, duration: .06, yoyo: true, repeat: {max(1, int(t1 / .06))}}}, 0);'
              f'tl.fromTo("#{P("h")}", {{y: 0}}, {{y: -14, duration: .18, yoyo: true, repeat: {max(1, int(t1 / .18))}, ease: "sine.inOut"}}, 0);'
              f'tl.set("#{P("hole")}", {{scale: 0}}, 0);tl.to("#{P("hole")}", {{scale: 1, duration: .2, ease: "back.out(2)"}}, {t1:.2f});'
              f'tl.to("#{P("h")}", {{y: 420, scaleY: .85, duration: .2, ease: "power2.in"}}, {t1 + .1:.2f});')
    js += (
          f'tl.set("#{P("tun")}", {{opacity: 0}}, 0);tl.set("#{P("tun")}", {{opacity: 1}}, {t1 + .33:.2f});tl.set("#{P("mod")}", {{opacity: 0}}, {t1 + .33:.2f});'
          f'tl.set("#{P("h")}", {{y: -900, scaleY: 1}}, {t1 + .33:.2f});'
          f'tl.to("#{P("q")}", {{opacity: 0, duration: .1}}, {max(t1 + .25, 0):.2f});tl.to("#{P("q")}", {{opacity: 1, duration: .15}}, {t2 + .1:.2f});tl.fromTo("#{P("q")}", {{scale: 1.3}}, {{scale: 1, duration: .3, ease: "back.out(2)", immediateRender: false}}, {t2 + .1:.2f});'
          f'tl.to("#{P("h")}", {{y: 0, rotation: 360, duration: {t2 - t1 - .33:.2f}, ease: "power1.in"}}, {t1 + .33:.2f});'
          + "".join(f'tl.fromTo("#{P(f"ln{k}")}", {{y: 2100}}, {{y: -400, duration: .35, ease: "none", repeat: {max(1, int((t2 - t1) / .35) + 1)}}}, {t1 + .33 + (k % 5) * .06:.2f});' for k in range(14))
          + f'(function(){{ const o = {{v: {b.get('from_year', 2026)}}}, el = document.querySelector("#{P("yr")}"); tl.to(o, {{v: 1888, duration: {t2 - t1 - .45:.2f}, ease: "power2.out", '
          f'onUpdate: () => {{ el.textContent = Math.round(o.v); }} }}, {t1 + .35:.2f}); }})();'
          f'tl.set("#{P("old")}", {{opacity: 0}}, 0);tl.set("#{P("old")}", {{opacity: 1}}, {t2:.2f});tl.set("#{P("tun")}", {{opacity: 0}}, {t2:.2f});'
          f'tl.to("#{P("h")}", {{scaleY: .78, scaleX: 1.12, duration: .1}}, {t2:.2f});tl.to("#{P("h")}", {{scaleY: 1, scaleX: 1, duration: .35, ease: "elastic.out(1,.5)"}}, {t2 + .1:.2f});'
          + "".join(f'tl.fromTo("#{P(f"sp{k}")}", {{scale: 0, x: 0, y: 0}}, {{scale: 1, x: {dx}, y: {dy}, duration: .35, ease: "power2.out"}}, {t2:.2f});'
                    for k, (dx, dy) in enumerate([(-60, -40), (-30, -90), (40, -70), (70, -20), (-10, -120), (20, -110)]))
          + shake(cx, t2, 18)
          + f'tl.fromTo("#{P("h")}", {{rotation: -3}}, {{rotation: 3, duration: .5, yoyo: true, repeat: {max(1, int((cx.dur - t2) / .5))}, ease: "sine.inOut"}}, {t2 + .5:.2f});')
    return _scene2(cx, b, P, "", modern + tunnel + old + hero + q, js, [(t1, "thud"), (t1 + .33, "whoosh"), (t2, "boom")])


def _kit_wrap(fn):
    def run(cx, b, P):
        if cx.story.get("striker"):
            _K[0] = {**_K[0], **cx.story["striker"]}
        import paycheck as _pc
        _pc.FX[0] = bool(b.get("fx", cx.story.get("fx", False)))
        return fn(cx, b, P)
    run.__name__, run.__doc__ = fn.__name__, fn.__doc__
    return run


for _n in [k for k in list(globals()) if k.startswith("art_pc_")]:
    globals()[_n] = _kit_wrap(globals()[_n])


def _sep(inner):
    return f'<div style="position:absolute;inset:0;{SEPIA}">{inner}</div>'


def art_pc_tickets(cx, b, P):
    """Sepia turnstile ticket: '6d' price, then a ticket counter races 0 -> n while tickets fly onto a pile; on w_years a
    year counter runs 1888 -> 1888+years (every home game until then)."""
    n, yrs = b.get("n", 800), b.get("years", 72)
    tp, tc, ty = T(cx, b, "w_price", .2), T(cx, b, "w_count", 1.2), T(cx, b, "w_years", cx.dur * .65)
    tk = ('<div style="width:300px;height:150px;border-radius:12px;background:#efe3c4;border:5px dashed #6b4a26;box-shadow:0 10px 30px rgba(0,0,0,.5);'
          'text-align:center;font-family:Georgia,serif;color:#3a2414"><div style="font:900 22px Montserrat;letter-spacing:.2em;padding-top:14px">ADMIT ONE</div>'
          '<div style="font:900 74px Georgia,serif;line-height:1">6d</div><div style="font:800 18px Montserrat;letter-spacing:.14em">FOOTBALL LEAGUE · 1888</div></div>')
    flying = "".join(f'<div id="{P(f"f{k}")}" style="position:absolute;left:{60 + (k % 4) * 230}px;top:1140px;transform:scale(.45)">{tk}</div>' for k in range(8))
    out = (_sep(mud(P)) + flying
           + f'<div id="{P("tk")}" style="position:absolute;left:390px;top:520px">{tk}</div>'
           + f'<div id="{P("cnt")}" style="position:absolute;left:0;right:0;top:720px;text-align:center;font:900 150px Montserrat;color:{GOLD};text-shadow:0 8px 30px rgba(0,0,0,.7)">0</div>'
           + f'<div id="{P("cl")}" style="position:absolute;left:0;right:0;top:890px;text-align:center;font:900 44px Montserrat;letter-spacing:.12em;color:#fff;text-shadow:0 4px 18px rgba(0,0,0,.7)">TICKETS FOR £20</div>'
           + f'<div id="{P("yr")}" style="position:absolute;left:0;right:0;top:1000px;text-align:center"><span style="display:inline-block;padding:10px 30px;border-radius:18px;background:#2a1c0c;border:4px solid #c9a46a;'
             f'font:900 54px Montserrat;color:#f2e6c8">' + (f'<span id="{P("yn")}">0</span> YEARS OF HOME GAMES' if b.get("yr_mode") == "years" else f'EVERY HOME GAME TO <span id="{P("yn")}">1888</span>') + '</span></div>')
    js = (f'tl.fromTo("#{P("tk")}", {{scale: 1.6, rotation: -8}}, {{scale: 1, rotation: -3, duration: .3, ease: "back.out(2)"}}, {tp:.2f});'
          f'tl.to("#{P("tk")}", {{rotation: 3, y: -10, duration: .7, ease: "sine.inOut", yoyo: true, repeat: {max(1, int(cx.dur / .7))}}}, {tp + .3:.2f});'
          f'tl.set("#{P("cnt")}", {{opacity: 0}}, 0);tl.set("#{P("cl")}", {{opacity: 0}}, 0);tl.to(["#{P("cnt")}", "#{P("cl")}"], {{opacity: 1, duration: .2}}, {tc:.2f});'
          f'(function(){{ const o = {{v: 0}}, el = document.querySelector("#{P("cnt")}"); tl.to(o, {{v: {n}, duration: 1.3, ease: "power2.out", onUpdate: () => {{ el.textContent = Math.round(o.v); }} }}, {tc:.2f}); }})();'
          + "".join(f'tl.fromTo("#{P(f"f{k}")}", {{y: -1300, rotation: {(-1) ** k * 40}, opacity: 1}}, {{y: {-(k % 3) * 30}, rotation: {(-1) ** k * 12}, duration: .5, ease: "power2.in"}}, {tc + k * .14:.2f});' for k in range(8))
          + f'tl.set("#{P("yr")}", {{opacity: 0}}, 0);tl.fromTo("#{P("yr")}", {{opacity: 0, scale: .7}}, {{opacity: 1, scale: 1, duration: .3, ease: "back.out(2)"}}, {ty:.2f});'
          f'(function(){{ const o = {{v: {0 if b.get("yr_mode") == "years" else 1888}}}, el = document.querySelector("#{P("yn")}"); tl.to(o, {{v: {yrs if b.get("yr_mode") == "years" else 1888 + yrs}, duration: 1.2, ease: "power2.out", onUpdate: () => {{ el.textContent = Math.round(o.v); }} }}, {ty:.2f}); }})();'
          + shake(cx, tc + 1.3, 10) + shake(cx, ty + 1.2, 10))
    return _scene2(cx, b, P, "", out, js, [(tp, "stamp"), (tc, "riser"), (tc + 1.3, "boom"), (ty + 1.2, "coin")])


def art_pc_contract(cx, b, P):
    """Sepia contract: PLAYER CONTRACT / £4 a week / 5 WEEKS / PAID BY: YOU; the signature draws itself and SIGNED lands."""
    tw, ts = T(cx, b, "w_weeks", cx.dur * .4), T(cx, b, "w_sign", cx.dur * .7)
    out = (_sep(mud(P) + victorian(P, 740, 800, .74, sid="vc"))
           + f'<div id="{P("doc")}" style="position:absolute;left:90px;top:500px;width:620px;height:720px;background:#f2e8cf;border:3px solid #b89a6a;box-shadow:0 30px 70px rgba(0,0,0,.6);'
             f'font-family:Georgia,serif;color:#3a2414;padding:46px 50px;box-sizing:border-box;transform:rotate(-2deg)">'
             f'<div style="font:900 30px Montserrat;letter-spacing:.2em;color:#7a2b22;text-align:center">PLAYER CONTRACT</div>'
             f'<div style="font:italic 700 30px Georgia,serif;text-align:center;margin-top:6px">Season 1888–89</div>'
             f'<div style="margin-top:40px;font:700 44px Georgia,serif">Wages: <b>£4 a week</b></div>'
             f'<div id="{P("wk")}" style="margin-top:22px;font:700 44px Georgia,serif">Term: <b style="color:#7a2b22">5 weeks</b></div>'
             f'<div style="margin-top:22px;font:700 44px Georgia,serif">Paid by: <b>YOU</b></div>'
             f'<div style="margin-top:70px;border-bottom:3px solid #3a2414;height:90px;position:relative">'
             f'<svg viewBox="0 0 500 90" style="position:absolute;left:0;bottom:4px;width:100%;height:90px"><path id="{P("sig")}" d="M10 70 C40 10 70 90 100 40 S160 20 180 60 S240 80 270 30 S330 60 360 50 S430 30 480 55" '
             f'fill="none" stroke="#1c2a6b" stroke-width="6" stroke-linecap="round" stroke-dasharray="900" stroke-dashoffset="900"/></svg></div>'
             f'<div style="font:800 20px Montserrat;letter-spacing:.14em;margin-top:8px">SIGNATURE</div></div>'
           + f'<div id="{P("st")}" style="position:absolute;left:150px;width:500px;top:1060px;text-align:center"><span style="display:inline-block;padding:8px 26px;border:7px solid #c8102e;border-radius:14px;'
             f'font:900 60px Montserrat;color:#c8102e;transform:rotate(-10deg);background:rgba(242,232,207,.7)">SIGNED</span></div>')
    js = (f'tl.fromTo("#{P("doc")}", {{y: 900, rotation: 6}}, {{y: 0, rotation: -2, duration: .45, ease: "power3.out"}}, .05);'
          f'tl.to("#{P("doc")}", {{y: -8, duration: .8, ease: "sine.inOut", yoyo: true, repeat: {max(1, int(cx.dur / .8))}}}, .5);'
          f'tl.fromTo("#{P("wk")}", {{scale: 1}}, {{scale: 1.12, duration: .2, yoyo: true, repeat: 1, transformOrigin: "0 50%"}}, {tw:.2f});'
          f'tl.fromTo("#{P("sig")}", {{strokeDashoffset: 900}}, {{strokeDashoffset: 0, duration: .8, ease: "power1.inOut"}}, {ts - .8:.2f});'
          f'tl.set("#{P("st")}", {{opacity: 0}}, 0);tl.fromTo("#{P("st")}", {{opacity: 0, scale: 2}}, {{opacity: 1, scale: 1, duration: .25, ease: "back.out(2)"}}, {ts:.2f});'
          + shake(cx, ts + .05, 12))
    return _scene2(cx, b, P, "", out, js, [(.05, "whoosh"), (tw, "pop"), (ts, "stamp")])


def art_pc_denied(cx, b, P):
    """Modern turnstile at night: price board 'CHEAPEST TICKET' rolls up past £20, the £20 note slides in and gets a red ✗."""
    tb, tx = T(cx, b, "w_board", .3), T(cx, b, "w_x", cx.dur * .6)
    out = (f'<div id="{P("bd")}" style="position:absolute;left:190px;top:520px;width:700px;height:300px;border-radius:24px;background:#0b0d12;border:8px solid #2a2f3d;'
           f'box-shadow:0 0 60px rgba(255,80,80,.25);text-align:center">'
           f'<div style="font:900 32px Montserrat;letter-spacing:.2em;color:#ff6b6b;margin-top:34px">{b.get("board", "MOST PREM GROUNDS")}</div>'
           f'<div id="{P("pr")}" style="font:900 140px Montserrat;color:#ff3b4e;text-shadow:0 0 24px rgba(255,59,78,.6)">£0</div></div>'
           f'<div id="{P("nt")}" style="position:absolute;left:340px;top:900px;width:400px;height:210px;border-radius:18px;background:#8e5bb5;border:6px solid #2a1840;'
           f'box-shadow:0 20px 50px rgba(0,0,0,.5);text-align:center;font:900 120px Montserrat;color:#fff;line-height:200px">£20</div>'
           f'<div id="{P("x")}" style="position:absolute;left:300px;top:880px;width:480px;height:250px">'
           f'<div style="position:absolute;left:-10px;right:-10px;top:110px;height:30px;border-radius:15px;background:#ff3b4e;transform:rotate(24deg);box-shadow:0 6px 20px rgba(0,0,0,.5)"></div>'
           f'<div style="position:absolute;left:-10px;right:-10px;top:110px;height:30px;border-radius:15px;background:#ff3b4e;transform:rotate(-24deg);box-shadow:0 6px 20px rgba(0,0,0,.5)"></div></div>')
    js = (f'(function(){{ const o = {{v: 0}}, el = document.querySelector("#{P("pr")}"); tl.to(o, {{v: {b.get("price", 30)}, duration: 1.0, ease: "power2.out", '
          f'onUpdate: () => {{ el.textContent = "£" + Math.round(o.v) + "+"; }} }}, {tb:.2f}); }})();'
          f'tl.fromTo("#{P("nt")}", {{x: -900, rotation: -12}}, {{x: 0, rotation: -4, duration: .45, ease: "power3.out"}}, {tb + .4:.2f});'
          f'tl.set("#{P("x")}", {{opacity: 0}}, 0);tl.fromTo("#{P("x")}", {{opacity: 0, scale: 2.4}}, {{opacity: 1, scale: 1, duration: .25, ease: "back.out(2)"}}, {tx:.2f});'
          f'tl.to("#{P("nt")}", {{x: 10, duration: .06, yoyo: true, repeat: 7}}, {tx:.2f});' + shake(cx, tx + .05, 14)
          + f'tl.fromTo("#{P("bd")}", {{boxShadow: "0 0 30px rgba(255,80,80,.15)"}}, {{boxShadow: "0 0 80px rgba(255,80,80,.45)", duration: .5, yoyo: true, repeat: {max(1, int(cx.dur / .5))}}}, 0);')
    return _scene2(cx, b, P, world(P, "night", stadium=True, pitch=False), out, js, [(tb, "riser"), (tb + .4, "whoosh"), (tx, "thud")])


for _n in ("art_pc_tickets", "art_pc_contract", "art_pc_denied"):
    globals()[_n] = _kit_wrap(globals()[_n])


def art_pc_fake(cx, b, P):
    """Sepia 1888: a Victorian inspects YOUR modern polymer £20 (purple, a King's portrait). Chips 'PLASTIC?' / 'A KING?' pop on cue,
    then '1888: PAPER NOTES · QUEEN VICTORIA'; a red FAKE stamp slams onto the portrait, everything clears to YOU'RE BROKE."""
    tp, tk, tv, tf, tb = (T(cx, b, k, d) for k, d in (("w_plastic", 1), ("w_king", 1.6), ("w_vic", 2.4), ("w_fake", 3.2), ("w_broke", 3.8)))
    note = (f'<div id="{P("nt")}" style="position:absolute;left:100px;top:500px;width:540px;height:290px;border-radius:22px;background:linear-gradient(135deg,#8e5bb5,#5a3380);'
            f'border:6px solid #2a1840;box-shadow:0 24px 60px rgba(0,0,0,.55);transform:rotate(-4deg)">'
            f'<div style="position:absolute;left:34px;top:30px;font:900 130px Montserrat;color:#fff">£20</div>'
            f'<div style="position:absolute;left:40px;bottom:26px;font:800 22px Montserrat;letter-spacing:.14em;color:rgba(255,255,255,.8)">BANK OF ENGLAND · POLYMER</div>'
            f'<div style="position:absolute;right:30px;top:34px;width:170px;height:200px;border-radius:50% 50% 46% 46%;background:rgba(255,255,255,.18);overflow:hidden">'
            f'<div style="position:absolute;left:45px;top:26px;width:80px;height:92px;border-radius:50%;background:rgba(255,255,255,.55)"></div>'
            f'<div style="position:absolute;left:20px;top:112px;width:130px;height:110px;border-radius:60px 60px 0 0;background:rgba(255,255,255,.55)"></div>'
            f'<div style="position:absolute;left:52px;top:4px;width:66px;height:34px;background:#e8b25a;clip-path:polygon(0 100%,0 30%,20% 70%,35% 10%,50% 70%,65% 10%,80% 70%,100% 30%,100% 100%)"></div></div></div>')
    chip = lambda cid, txt, x: (f'<div id="{P(cid)}" style="position:absolute;left:{x}px;top:850px"><span style="display:inline-block;padding:8px 22px;border-radius:16px;background:#2a1c0c;'
                                 f'border:4px solid #c9a46a;font:900 44px Montserrat;color:#f2e6c8">{txt}</span></div>')
    out = (_sep(mud(P) + victorian(P, 720, 780, .74, sid="vf")) + note
           + chip("cp", "PLASTIC?", 100) + chip("ck", "A KING?", 400)
           + f'<div id="{P("vc")}" style="position:absolute;left:100px;width:560px;top:980px;font:900 40px Montserrat;line-height:1.25;color:#fff;{SHD}">1888: PAPER NOTES.<br>QUEEN VICTORIA.</div>'
           + f'<div id="{P("st")}" style="position:absolute;left:410px;top:570px;width:300px;text-align:center"><span style="display:inline-block;padding:6px 24px;border:8px solid #c8102e;border-radius:14px;'
             f'font:900 76px Montserrat;color:#c8102e;background:rgba(242,232,207,.85);transform:rotate(-14deg)">FAKE</span></div>'
           + f'<div id="{P("br")}" style="position:absolute;left:100px;width:600px;top:860px;font:900 118px Montserrat;line-height:1;color:#ff3b4e;{SHD}">YOU\'RE<br>BROKE.</div>')
    js = (f'tl.fromTo("#{P("nt")}", {{y: -700, rotation: -30}}, {{y: 0, rotation: -4, duration: .4, ease: "power3.out"}}, .02);'
          f'tl.to("#{P("nt")}", {{rotation: -1, y: -10, duration: .7, ease: "sine.inOut", yoyo: true, repeat: {max(1, int(cx.dur / .7))}}}, .45);'
          + "".join(f'tl.set("#{P(c)}", {{opacity: 0}}, 0);' for c in ("cp", "ck", "vc", "st", "br"))
          + f'tl.fromTo("#{P("cp")}", {{opacity: 0, scale: 1.8}}, {{opacity: 1, scale: 1, duration: .25, ease: "back.out(2)"}}, {tp:.2f});'
          f'tl.fromTo("#{P("ck")}", {{opacity: 0, scale: 1.8}}, {{opacity: 1, scale: 1, duration: .25, ease: "back.out(2)"}}, {tk:.2f});'
          f'tl.fromTo("#{P("vc")}", {{opacity: 0, x: -60}}, {{opacity: 1, x: 0, duration: .3, ease: "power3.out"}}, {tv:.2f});'
          f'tl.fromTo("#{P("st")}", {{opacity: 0, scale: 2.6}}, {{opacity: 1, scale: 1, duration: .22, ease: "back.out(2)"}}, {tf:.2f});' + shake(cx, tf + .03, 16)
          + f'tl.to(["#{P("cp")}", "#{P("ck")}", "#{P("vc")}"], {{opacity: 0, y: 40, duration: .2}}, {tb - .15:.2f});'
          f'tl.fromTo("#{P("br")}", {{opacity: 0, scale: .5}}, {{opacity: 1, scale: 1, duration: .3, ease: "back.out(2.4)"}}, {tb:.2f});' + shake(cx, tb + .05, 10)
          + f'tl.fromTo("#{P("vf")}", {{rotation: 0}}, {{rotation: 6, duration: .15, yoyo: true, repeat: 5, transformOrigin: "50% 100%"}}, {tf:.2f});')
    return _scene2(cx, b, P, "", out, js, [(.02, "whoosh"), (tp, "pop"), (tk, "pop"), (tv, "whoosh"), (tf, "stamp"), (tb, "thud")])


globals()["art_pc_fake"] = _kit_wrap(art_pc_fake)
