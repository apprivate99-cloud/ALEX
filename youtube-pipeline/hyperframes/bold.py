"""Shirt kit (#22): a hanging No.7 shirt, a match clock, a coin tower vs a single coin, falling coins.
Moderate type, one idea per scene, visuals first."""
from scenes import shake
from paycheck2 import T, _scene2

RED, GOLD, GREEN = "#ff3b4e", "#f2c46b", "#35e08a"
KIT, KIT2 = "#f5c518", "#1e3f9e"


THEMES = {
    "dark": ("#3a1420", "#1a0a10", "#080406", "rgba(255,230,190,.16)", "rgba(0,0,0,.5)", None),
    "blue": ("#4f8ff7", "#2456c9", "#10286b", "rgba(255,255,255,.22)", "rgba(6,18,60,.45)", "rgba(255,255,255,.09)"),
    "teal": ("#36c2b4", "#127c8a", "#08394a", "rgba(255,255,255,.2)", "rgba(4,30,40,.45)", "rgba(255,255,255,.08)"),
    "purple": ("#9d6cf2", "#5a2fb8", "#24125e", "rgba(255,255,255,.2)", "rgba(20,8,50,.45)", "rgba(255,255,255,.08)"),
}


def bg(P, theme="dark"):
    c1, c2, c3, spot_c, floor, rays = THEMES.get(theme, THEMES["dark"])
    ray = (f'<div style="position:absolute;inset:-200px;background:repeating-conic-gradient(from 0deg at 50% 38%,{rays} 0deg 9deg,rgba(0,0,0,0) 9deg 22deg);'
           f'mask-image:radial-gradient(closest-side at 50% 38%,#000 30%,transparent 100%);-webkit-mask-image:radial-gradient(closest-side at 50% 38%,#000 30%,transparent 100%)"></div>') if rays else ""
    return (f'<div style="position:absolute;inset:-60px;background:radial-gradient(70% 45% at 50% 40%,{c1} 0%,{c2} 60%,{c3} 100%)"></div>' + ray +
            f'<div style="position:absolute;left:190px;top:380px;width:700px;height:900px;background:radial-gradient(closest-side,{spot_c},rgba(0,0,0,0))"></div>'
            f'<div style="position:absolute;left:-60px;right:-60px;top:1330px;bottom:-60px;background:linear-gradient(180deg,rgba(0,0,0,0),{floor})"></div>')


def shirt(name="RONALDO", num="7", kit=None, trim=None, inner="#a8830a", cid="nk", nsize=23):
    KIT, KIT2 = kit or globals()["KIT"], trim or globals()["KIT2"]
    return ('<svg viewBox="0 0 300 340" width="100%" height="100%">'
            f'<path d="M100 40 Q150 64 200 40 L288 82 L258 152 L228 138 L228 330 L72 330 L72 138 L42 152 L12 82 Z" fill="{KIT}" stroke="#1b1b22" stroke-width="6" stroke-linejoin="round"/>'
            '<defs><clipPath id="' + cid + '"><path d="M102 41 Q150 26 198 41 Q150 70 102 41 Z"/></clipPath></defs>'
            '<path d="M102 41 Q150 26 198 41 Q150 70 102 41 Z" fill="' + inner + '"/>'
            '<g clip-path="url(#' + cid + ')"><path d="M96 56 L150 36 L204 56" fill="none" stroke="#1b1b22" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>'
            '<path d="M96 56 L150 36 L204 56" fill="none" stroke="#d4d7de" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></g>'
            '<path d="M150 38 L150 22 Q150 8 162 8 Q174 8 174 20" fill="none" stroke="#1b1b22" stroke-width="10" stroke-linecap="round"/>'
            '<path d="M150 38 L150 22 Q150 8 162 8 Q174 8 174 20" fill="none" stroke="#d4d7de" stroke-width="5" stroke-linecap="round"/>'
            f'<path d="M108 42 Q150 68 192 42" fill="none" stroke="{KIT2}" stroke-width="10"/>'
            f'<path d="M22 92 L50 105 M278 92 L250 105" stroke="{KIT2}" stroke-width="10"/>'
            '<path d="M228 140 L228 330 L200 330 Q215 240 228 140 Z" fill="rgba(0,0,0,.12)"/>'
            f'<text x="150" y="126" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="{nsize}" letter-spacing="1" fill="{KIT2}">{name}</text>'
            f'<text x="150" y="258" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="128" fill="{KIT2}">{num}</text></svg>')


def coin(size=70):
    return (f'<svg viewBox="0 0 60 60" width="{size}" height="{size}"><circle cx="30" cy="30" r="27" fill="#f2c46b" stroke="#8a5a12" stroke-width="4"/>'
            '<circle cx="30" cy="30" r="19" fill="none" stroke="#c98e2a" stroke-width="3"/>'
            '<text x="30" y="40" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="28" fill="#8a5a12">£</text></svg>')


def _clock(P, cid, left, top, w=460, h=200, fs=120, txt="00:00"):
    return (f'<div id="{P(cid)}" style="position:absolute;left:{left}px;top:{top}px;width:{w}px;height:{h}px;border-radius:24px;background:#0b0b0e;border:6px solid #2b2b33;'
            f'box-shadow:0 24px 60px rgba(0,0,0,.7),inset 0 0 40px rgba(0,0,0,.9)">'
            f'<div style="position:absolute;left:0;right:0;top:14px;text-align:center;font:800 22px Montserrat;letter-spacing:.3em;color:rgba(255,255,255,.55)">MATCH CLOCK</div>'
            f'<div id="{P(cid + "t")}" style="position:absolute;left:0;right:0;top:{int(h * .27)}px;text-align:center;font:700 {fs}px \'Courier New\',monospace;line-height:1;color:{RED};'
            f'text-shadow:0 0 22px rgba(255,59,78,.8)">{txt}</div></div>')


def _wrap(cx, b, P, body, js, cues):
    return _scene2(cx, b, P, bg(P, b.get("theme", cx.story.get("theme", "dark"))), body, js, cues)


def art_bd_shirt(cx, b, P):
    """Hook: short question + the No.7 shirt swinging on its hanger; the match clock drops in and runs 00:00 -> 90:00."""
    head = b.get("head", "YOUR SALARY<br>IN <span style=\"color:#f2c46b\">90 MINUTES?</span>")
    out = (f'<div style="position:absolute;left:40px;right:40px;top:360px;text-align:center;font:900 68px Montserrat;line-height:1.08;color:#fff;text-shadow:0 8px 30px rgba(0,0,0,.7)">{head}</div>'
           f'<div id="{P("sh")}" style="position:absolute;left:330px;top:540px;width:420px;height:476px;transform-origin:50% 0">{shirt()}</div>'
           + _clock(P, "ck", 310, 1060))
    tc = T(cx, b, "w_clock", .9)
    end = T(cx, b, "w_end", cx.dur - .3)
    js = (f'tl.fromTo("#{P("sh")}", {{rotation: -3}}, {{rotation: 3, duration: 1.1, ease: "sine.inOut", yoyo: true, repeat: {max(1, int(cx.dur / 1.1))}}}, 0);'
          f'tl.set("#{P("ck")}", {{opacity: 0}}, 0);tl.fromTo("#{P("ck")}", {{opacity: 0, y: 80}}, {{opacity: 1, y: 0, duration: .35, ease: "back.out(1.8)"}}, {tc:.2f});'
          f'(function(){{ const o = {{v: 0}}, el = document.querySelector("#{P("ckt")}"); '
          f'tl.to(o, {{v: 90, duration: {max(end - tc - .3, .5):.2f}, ease: "power1.in", onUpdate: () => {{ el.textContent = String(Math.floor(o.v)).padStart(2, "0") + ":00"; }} }}, {tc + .3:.2f}); }})();'
          f'tl.fromTo("#{P("ck")}", {{scale: 1.12}}, {{scale: 1, duration: .3, ease: "back.out(2)"}}, {end:.2f});' + shake(cx, end, 12))
    return _wrap(cx, b, P, out, js, [(0.0, "whoosh"), (tc, "pop"), (end, "stamp")])


def art_bd_tower(cx, b, P):
    """One coin for 'you' vs a coin tower for Ronaldo that grows out of the top of the frame; stamp lands on the gap."""
    tl_, tr = T(cx, b, "w_left", .3), T(cx, b, "w_right", cx.dur * .5)
    ts = T(cx, b, "w_stamp", tr + .8)
    base = 1250
    out = (f'<div id="{P("l")}" style="position:absolute;left:120px;width:340px;top:{base - 260}px;text-align:center">'
           f'<div style="font:900 30px Montserrat;letter-spacing:.14em;color:rgba(255,255,255,.7)">AVERAGE UK WORKER</div>'
           f'<div style="font:900 76px Montserrat;color:#fff;margin-top:4px">£39,039</div>'
           f'<div style="margin:16px auto 0;width:110px">{coin(110)}</div></div>'
           f'<div id="{P("rl")}" style="position:absolute;left:600px;width:360px;top:400px;text-align:center">'
           f'<div style="font:900 30px Montserrat;letter-spacing:.14em;color:rgba(255,255,255,.7)">RONALDO</div>'
           f'<div style="font:900 84px Montserrat;color:{GOLD};margin-top:4px">$300M</div></div>'
           f'<div id="{P("tw")}" style="position:absolute;left:700px;width:160px;top:560px;height:{base - 560}px;transform-origin:50% 100%;border-radius:14px 14px 6px 6px;'
           f'background:repeating-linear-gradient(180deg,#f2c46b 0 22px,#c98e2a 22px 26px);border:4px solid #8a5a12;box-shadow:0 20px 50px rgba(0,0,0,.6)"></div>'
           f'<div id="{P("st")}" style="position:absolute;left:110px;width:360px;top:640px;text-align:center"><span style="display:inline-block;padding:8px 22px;'
           f'border:6px solid {RED};border-radius:14px;font:900 50px Montserrat;color:{RED};transform:rotate(-6deg);background:rgba(0,0,0,.35)">{b.get("stamp", "≈6,000×<br>MORE")}</span></div>')
    js = (f'tl.set("#{P("l")}", {{opacity: 0}}, 0);tl.fromTo("#{P("l")}", {{opacity: 0, y: 40}}, {{opacity: 1, y: 0, duration: .3, ease: "expo.out"}}, {tl_:.2f});'
          f'tl.set("#{P("tw")}", {{scaleY: 0}}, 0);tl.set("#{P("rl")}", {{opacity: 0}}, 0);'
          f'tl.to("#{P("tw")}", {{scaleY: 1, duration: .9, ease: "power3.out"}}, {tr:.2f});'
          f'tl.fromTo("#{P("rl")}", {{opacity: 0, scale: 1.4}}, {{opacity: 1, scale: 1, duration: .3, ease: "back.out(2)"}}, {tr + .6:.2f});'
          f'tl.set("#{P("st")}", {{opacity: 0}}, 0);tl.fromTo("#{P("st")}", {{opacity: 0, scale: 1.8}}, {{opacity: 1, scale: 1, duration: .25, ease: "back.out(2)"}}, {ts:.2f});'
          + shake(cx, tr + .7, 12))
    return _wrap(cx, b, P, out, js, [(tl_, "pop"), (tr, "riser"), (ts, "stamp")])


RAIN = [(170, 0.0), (330, .45), (520, .2), (700, .65), (870, .3), (250, .9), (610, 1.1), (800, .05)]


def art_bd_rate(cx, b, P):
    """Coins rain down behind a rate that swaps in place: steps=[(figure, unit, colour, word)]."""
    out, js, cues = [], [], []
    for i, (x, d) in enumerate(RAIN):
        cid = P(f"c{i}")
        out.append(f'<div id="{cid}" style="position:absolute;left:{x}px;top:380px;opacity:.85">{coin(64)}</div>')
        n = max(1, int(cx.dur / 1.3))
        js.append(f'tl.fromTo("#{cid}", {{y: -40, rotation: 0, opacity: 0}}, {{y: 860, rotation: 260, opacity: .85, duration: 1.3, ease: "power1.in", repeat: {n}}}, {d:.2f});')
    steps = b["steps"]
    for i, (fig, unit, col, w) in enumerate(steps):
        t = T(cx, {"w": w}, "w", .1 + i)
        sid = P(f"s{i}")
        out.append(f'<div id="{sid}" style="position:absolute;left:0;right:0;top:620px;text-align:center">'
                   f'<div style="display:inline-block;padding:30px 60px;border-radius:30px;background:rgba(10,4,8,.72);box-shadow:0 30px 80px rgba(0,0,0,.6)">'
                   f'<div style="font:900 170px Montserrat;line-height:1;color:{col}">{fig}</div>'
                   f'<div style="margin-top:12px;font:900 48px Montserrat;letter-spacing:.14em;color:#fff">{unit}</div></div></div>')
        js.append(f'tl.set("#{sid}", {{opacity: 0}}, 0);tl.fromTo("#{sid}", {{opacity: 0, scale: 1.5}}, {{opacity: 1, scale: 1, duration: .25, ease: "back.out(2)"}}, {t:.2f});'
                  + shake(cx, t + .05, 10))
        if i + 1 < len(steps):
            tn = T(cx, {"w": steps[i + 1][3]}, "w", t + 1)
            js.append(f'tl.to("#{sid}", {{opacity: 0, scale: .8, duration: .15}}, {max(tn - .15, t + .3):.2f});')
        cues.append((t, "coin"))
    return _wrap(cx, b, P, "".join(out), "".join(js), cues)


def art_bd_end(cx, b, P):
    """Ending: small shirt, 'while you watched this', counter 0 -> spoken value landing exactly on its word."""
    val = b.get("value", 150)
    tw = T(cx, b, "w_val", cx.dur - .5)
    out = (f'<div style="position:absolute;left:390px;top:390px;width:300px;height:340px">{shirt()}</div>'
           f'<div style="position:absolute;left:0;right:0;top:780px;text-align:center;font:900 56px Montserrat;color:#fff">WHILE YOU WATCHED THIS</div>'
           f'<div id="{P("m")}" style="position:absolute;left:0;right:0;top:940px;text-align:center;font:900 200px Montserrat;line-height:1;color:{GREEN};'
           f'text-shadow:0 0 50px rgba(53,224,138,.4)">£0</div>'
           f'<div style="position:absolute;left:0;right:0;top:865px;text-align:center;font:900 40px Montserrat;letter-spacing:.16em;color:rgba(255,255,255,.75)">HE MADE ANOTHER</div>')
    js = (f'(function(){{ const o = {{v: 0}}, el = document.querySelector("#{P("m")}"); '
          f'tl.to(o, {{v: {val}, duration: {max(tw - .1, .5):.2f}, ease: "power1.out", onUpdate: () => {{ el.textContent = "£" + Math.round(o.v); }} }}, 0.1); }})();'
          f'tl.fromTo("#{P("m")}", {{scale: 1.15}}, {{scale: 1, duration: .3, ease: "back.out(2)"}}, {tw:.2f});')
    return _wrap(cx, b, P, out, js, [(0.0, "coin"), (tw, "stamp")])


def art_bd_rank(cx, b, P):
    """Countdown on one hanger spot. items=[dict(w, rank, name, val, sub, kit, trim, inner, num, shirt_name, flip)].
    Each new shirt swings in from the right as the last swings out left (flip=True: turns over in place instead)."""
    out, js, cues = [], [], []
    if b.get("head"):
        out.append(f'<div style="position:absolute;left:40px;right:40px;top:360px;text-align:center;font:900 64px Montserrat;line-height:1.08;color:#fff;text-shadow:0 8px 30px rgba(0,0,0,.7)">{b["head"]}</div>')
    items = b["items"]
    top = b.get("top", 500)
    ts = [T(cx, {"w": it["w"]}, "w", .05 + i) if it.get("w") else 0.0 for i, it in enumerate(items)]
    for i, it in enumerate(items):
        iid, sid = P(f"i{i}"), P(f"s{i}")
        rank = (f'<div style="position:absolute;left:190px;top:{top + 10}px;width:120px;height:120px;border-radius:50%;background:{it.get("rank_bg", GOLD)};'
                f'color:#1a1208;font:900 56px Montserrat;line-height:120px;text-align:center;box-shadow:0 10px 30px rgba(0,0,0,.5)">#{it["rank"]}</div>') if it.get("rank") else ""
        lab = ""
        if it.get("name"):
            lab = (f'<div style="position:absolute;left:0;right:0;top:{top + 500}px;text-align:center;font:900 58px Montserrat;color:#fff">{it["name"]}</div>'
                   f'<div style="position:absolute;left:0;right:0;top:{top + 570}px;text-align:center;font:900 96px Montserrat;color:{it.get("val_col", GOLD)};text-shadow:0 10px 30px rgba(0,0,0,.6)">{it["val"]}</div>')
            if it.get("sub"):
                lab += f'<div style="position:absolute;left:0;right:0;top:{top + 685}px;text-align:center;font:800 30px Montserrat;letter-spacing:.14em;color:rgba(255,255,255,.7)">{it["sub"]}</div>'
        sh = shirt(it.get("shirt_name", ""), it.get("num", ""), it.get("kit"), it.get("trim"), it.get("inner", "rgba(0,0,0,.35)"), cid=P(f"nk{i}"), nsize=it.get("nsize", 23))
        out.append(f'<div id="{iid}" style="position:absolute;inset:0">'
                   f'<div id="{sid}" style="position:absolute;left:350px;top:{top}px;width:380px;height:430px;transform-origin:50% 0">{sh}</div>{rank}{lab}</div>')
        t = ts[i]
        if i:
            js.append(f'tl.set("#{iid}", {{opacity: 0}}, 0);')
            if it.get("flip"):
                js.append(f'tl.fromTo("#{iid}", {{opacity: 1, scaleX: 0}}, {{scaleX: 1, duration: .35, ease: "back.out(1.6)"}}, {t:.2f});')
            else:
                js.append(f'tl.fromTo("#{iid}", {{opacity: 1, x: 1150, rotation: 8}}, {{x: 0, rotation: 0, duration: .45, ease: "power3.out"}}, {t:.2f});')
            cues.append((t, "whoosh" if not it.get("flip") else "boom"))
        if i + 1 < len(items):
            tn = ts[i + 1]
            if items[i + 1].get("flip"):
                js.append(f'tl.to("#{iid}", {{scaleX: 0, duration: .2, ease: "power2.in"}}, {max(tn - .2, t + .2):.2f});tl.set("#{iid}", {{opacity: 0}}, {tn:.2f});')
            else:
                js.append(f'tl.to("#{iid}", {{x: -1150, rotation: -8, duration: .4, ease: "power3.in"}}, {max(tn - .3, t + .2):.2f});tl.set("#{iid}", {{opacity: 0}}, {max(tn - .3, t + .2) + .4:.2f});')
        js.append(f'tl.fromTo("#{sid}", {{rotation: -3}}, {{rotation: 3, duration: 1.1, ease: "sine.inOut", yoyo: true, repeat: {max(1, int(cx.dur / 1.1))}}}, 0);')
    if b.get("stamp"):
        txt, w = b["stamp"]
        t = T(cx, {"w": w}, "w", .5)
        out.append(f'<div id="{P("st")}" style="position:absolute;left:0;right:0;top:{top + 560}px;text-align:center"><span style="display:inline-block;padding:10px 30px;'
                   f'border:7px solid {RED};border-radius:16px;font:900 64px Montserrat;color:{RED};transform:rotate(-6deg);background:rgba(0,0,0,.45)">{txt}</span></div>')
        js.append(f'tl.set("#{P("st")}", {{opacity: 0}}, 0);tl.fromTo("#{P("st")}", {{opacity: 0, scale: 1.8}}, {{opacity: 1, scale: 1, duration: .25, ease: "back.out(2)"}}, {t:.2f});' + shake(cx, t + .05, 12))
        cues.append((t, "stamp"))
    return _wrap(cx, b, P, "".join(out), "".join(js), cues)


def cash_stack(P, cid, left, top, w, h, label, lab_col="#1a1208"):
    """A brick of banknotes: green note edges, lighter top face, paper band with the figure on it."""
    return (f'<div id="{P(cid)}" style="position:absolute;left:{left}px;top:{top}px;width:{w}px;height:{h}px;transform-origin:50% 100%">'
            f'<div style="position:absolute;left:0;right:0;top:0;height:34px;border-radius:10px;background:linear-gradient(180deg,#7fd3a0,#4fae78);border:4px solid #1d4a31"></div>'
            f'<div style="position:absolute;left:0;right:0;top:26px;bottom:0;border-radius:0 0 10px 10px;border:4px solid #1d4a31;'
            f'background:repeating-linear-gradient(180deg,#3f9b67 0 9px,#2c7a4f 9px 12px,#5cbf86 12px 14px)"></div>'
            f'<div style="position:absolute;left:-8px;right:-8px;top:{max(40, h // 2 - 40)}px;height:80px;background:#f4f1ea;border:4px solid #1d4a31;border-radius:6px;'
            f'text-align:center;font:900 52px Montserrat;line-height:72px;color:{lab_col}">{label}</div></div>')


def _note(P, nid, x, y):
    return (f'<div id="{P(nid)}" style="position:absolute;left:{x}px;top:{y}px;width:96px;height:48px;border-radius:6px;background:#5cbf86;border:3px solid #1d4a31;'
            f'box-shadow:0 6px 14px rgba(0,0,0,.4);text-align:center;font:900 30px Montserrat;line-height:42px;color:#1d4a31">$</div>')


def art_bd_cash(cx, b, P):
    """Hook, already mid-action at frame 0: banknotes pour onto a greyed-out mystery player's stack, which is shooting up
    past Ronaldo's (CR7) small stack. Nothing sits still."""
    from paycheck2 import person
    head = b.get("head", "RONALDO ISN'T EVEN<br><span style=\"color:#f2c46b\">TOP 3</span>")
    base = 1250
    lh, rh = b.get("left_h", 130), b.get("right_h", 310)
    rh0 = int(rh * .42)
    grow = b.get("grow_dur", 2.4)
    out = [f'<div style="position:absolute;left:40px;right:40px;top:325px;text-align:center;font:900 64px Montserrat;line-height:1.08;color:#fff;text-shadow:0 8px 30px rgba(0,0,0,.7)">{head}</div>',
           '<div style="position:absolute;left:80px;right:80px;top:1236px;height:40px;border-radius:50%;background:radial-gradient(closest-side,rgba(0,0,0,.6),rgba(0,0,0,0))"></div>',
           cash_stack(P, "ls", 110, base - lh, 330, lh, b.get("left_lab", "$1.4BN")),
           f'<div style="position:absolute;left:110px;width:330px;top:{base + 8}px;text-align:center;font:900 34px Montserrat;letter-spacing:.2em;color:#f5c518">CR7</div>',
           # right stack: band near the top so it reads while the stack grows downward-from-top
           f'<div id="{P("rs")}" style="position:absolute;left:590px;top:{base - rh0}px;width:380px;height:{rh0}px;overflow:visible">'
           f'<div style="position:absolute;left:0;right:0;top:0;height:34px;border-radius:10px;background:linear-gradient(180deg,#7fd3a0,#4fae78);border:4px solid #1d4a31"></div>'
           f'<div style="position:absolute;left:0;right:0;top:26px;bottom:0;border-radius:0 0 10px 10px;border:4px solid #1d4a31;'
           f'background:repeating-linear-gradient(180deg,#3f9b67 0 9px,#2c7a4f 9px 12px,#5cbf86 12px 14px)"></div>'
           f'<div style="position:absolute;left:-8px;right:-8px;top:44px;height:80px;background:#f4f1ea;border:4px solid #1d4a31;border-radius:6px;'
           f'text-align:center;font:900 52px Montserrat;line-height:72px;color:#c8102e">{b.get("right_lab", "$???")}</div></div>',
           f'<div id="{P("lp")}" style="position:absolute;left:170px;top:{base - lh - 420 + 6}px;width:210px;height:420px;transform-origin:50% 100%">'
           + person(P, 0, 0, .7, shirt="#f5c518", shorts="#1e3f9e", socks="#f5c518", num="7", num_col="#1e3f9e", sid=P("p1")) + '</div>',
           f'<div id="{P("rp")}" style="position:absolute;left:675px;top:{base - rh - 420 + 6}px;width:210px;height:420px">'
           f'<div style="position:absolute;inset:0;filter:grayscale(1) brightness(.32) contrast(1.1)">'
           + person(P, 0, 0, .7, shirt="#888", shorts="#666", socks="#888", sid=P("p2")) + '</div>'
           f'<div style="position:absolute;left:0;right:0;top:118px;text-align:center;font:900 76px Montserrat;color:#f2c46b;text-shadow:0 0 18px rgba(242,196,107,.6)">?</div></div>']
    js = [f'tl.fromTo("#{P("rs")}", {{top: {base - rh0}, height: {rh0}}}, {{top: {base - rh}, height: {rh}, duration: {grow}, ease: "power2.out"}}, 0);',
          f'tl.fromTo("#{P("rp")}", {{y: {rh - rh0}}}, {{y: 0, duration: {grow}, ease: "power2.out"}}, 0);',
          f'tl.to("#{P("rp")}", {{y: -12, duration: .7, ease: "sine.inOut", yoyo: true, repeat: {max(1, int((cx.dur - grow) / .7))}}}, {grow:.2f});',
          f'tl.fromTo("#{P("lp")}", {{rotation: -2}}, {{rotation: 2, duration: .9, ease: "sine.inOut", yoyo: true, repeat: {max(1, int(cx.dur / .9))}}}, 0);']
    # notes rain onto the right stack from the top-right, some already mid-air at frame 0
    for i in range(7):
        nid = f"n{i}"
        x0, y0 = 860 + (i % 3) * 45, 470 + (i * 113) % 330
        out.insert(5, _note(P, nid, x0, y0))
        d = .55
        n = max(1, int(cx.dur / d / 1.0))
        js.append(f'tl.fromTo("#{P(nid)}", {{x: 0, y: 0, rotation: {-20 + i * 9}, opacity: 1}}, {{x: {-120 - (i % 4) * 30}, y: {base - rh - y0 + 30}, rotation: {30 - i * 7}, opacity: .0, '
                  f'duration: {d}, ease: "power1.in", repeat: {n}, repeatDelay: {.25 + (i % 3) * .08:.2f}}}, {-(i * .11) % d:.2f});'.replace(", -0.00);", ", 0);"))
    cues = [(0.0, "riser")]
    if b.get("w_grow"):
        t = T(cx, b, "w_grow", 1)
        js.append(f'tl.to("#{P("rs")}", {{scaleX: 1.04, duration: .15, yoyo: true, repeat: 1}}, {t:.2f});' + shake(cx, t, 10))
        cues.append((t, "stamp"))
    return _wrap(cx, b, P, "".join(out), "".join(js), cues)


def art_bd_cta(cx, b, P):
    """Ending: Bolkiah shirt on the hanger + a big SUBSCRIBE button that presses on its word."""
    t = T(cx, b, "w_sub", .3)
    out = (f'<div id="{P("sh")}" style="position:absolute;left:350px;top:420px;width:380px;height:430px;transform-origin:50% 0">'
           + shirt(*b.get("shirt", ("BOLKIAH", "1", "#141418", GOLD)), "rgba(0,0,0,.35)", cid=P("nk")) + '</div>'
           f'<div style="position:absolute;left:0;right:0;top:900px;text-align:center;font:900 54px Montserrat;line-height:1.1;color:#fff">{b.get("head", "MORE FOOTBALL MONEY")}</div>'
           f'<div id="{P("bt")}" style="position:absolute;left:0;right:0;top:1010px;text-align:center"><span style="display:inline-block;padding:20px 54px;border-radius:22px;'
           f'background:#e8343a;color:#fff;font:900 64px Montserrat;box-shadow:0 14px 40px rgba(232,52,58,.45)">▶ SUBSCRIBE</span></div>')
    js = (f'tl.fromTo("#{P("sh")}", {{rotation: -3}}, {{rotation: 3, duration: 1.1, ease: "sine.inOut", yoyo: true, repeat: {max(1, int(cx.dur / 1.1))}}}, 0);'
          f'tl.set("#{P("bt")}", {{opacity: 0}}, 0);tl.fromTo("#{P("bt")}", {{opacity: 0, scale: .6}}, {{opacity: 1, scale: 1, duration: .3, ease: "back.out(2)"}}, {t:.2f});'
          f'tl.to("#{P("bt")}", {{scale: .92, duration: .12, yoyo: true, repeat: 1}}, {t + .6:.2f});')
    return _wrap(cx, b, P, out, js, [(t, "pop")])


def art_bd_chart(cx, b, P):
    """Horizontal bar chart: rows=[(name, value, colour, tag)] scaled to the biggest. All but the last grow in quickly;
    the last (the winner) grows on w_last with a shake."""
    rows = b["rows"]
    vmax = max(r[1] for r in rows)
    left, width, y = 110, 860, b.get("y0", 410)
    gap = b.get("gap", 168)
    t_last = T(cx, b, "w_last", cx.dur * .6)
    out, js, cues = [], [], [(0.0, "whoosh")]
    for i, (name, v, col, tag) in enumerate(rows):
        w = max(int(width * v / vmax), 16)
        last = i == len(rows) - 1
        bid, vid = P(f"b{i}"), P(f"v{i}")
        tg = f' <span style="font:800 22px Montserrat;letter-spacing:.12em;color:rgba(255,255,255,.55)">{tag}</span>' if tag else ""
        inside = w > 420
        val_style = (f'left:{left + w - 230}px;width:210px;text-align:right;color:#1a1208' if inside else f'left:{left + w + 16}px;color:#fff')
        out.append(f'<div style="position:absolute;left:{left}px;top:{y}px;font:900 36px Montserrat;color:#fff">{name}{tg}</div>'
                   f'<div style="position:absolute;left:{left}px;top:{y + 50}px;width:{width}px;height:72px;border-radius:14px;background:rgba(255,255,255,.06)"></div>'
                   f'<div id="{bid}" style="position:absolute;left:{left}px;top:{y + 50}px;width:{w}px;height:72px;border-radius:14px;background:{col};transform-origin:0 50%;'
                   f'box-shadow:0 10px 30px rgba(0,0,0,.45)"></div>'
                   f'<div id="{vid}" style="position:absolute;{val_style};top:{y + 58}px;font:900 48px Montserrat">{b["fmt"](v) if "fmt" in b else "$" + str(v) + "BN"}</div>')
        n_small = len(rows) - 1
        t_end = T(cx, b, "w_end", cx.dur - .3)
        step = max((t_last - .1) / max(n_small, 1), .3)
        t = t_last if last else .1 + i * step
        d = max(t_end - t_last, .8) if last else min(step * .95, 1.2)
        js.append(f'tl.set("#{bid}", {{scaleX: 0}}, 0);tl.set("#{vid}", {{opacity: 0}}, 0);'
                  f'tl.to("#{bid}", {{scaleX: 1, duration: {d:.2f}, ease: "{"power1.inOut" if last else "power2.out"}"}}, {t:.2f});'
                  f'tl.to("#{vid}", {{opacity: 1, duration: .2}}, {t + d * .8:.2f});')
        if last:
            js.append(shake(cx, t + d, 14))
            cues.append((t, "riser")); cues.append((t + d, "boom"))
        else:
            cues.append((t, "pop"))
        y += gap
    return _wrap(cx, b, P, "".join(out), "".join(js), cues)


def _ticket(price="£646", club="SEASON TICKET", col="#da291c"):
    return (f'<div style="position:absolute;inset:0;border-radius:18px;background:#f4f1ea;border:5px solid #1b1b22;overflow:hidden;box-shadow:0 14px 30px rgba(0,0,0,.5)">'
            f'<div style="height:46px;background:{col};color:#fff;font:900 24px Montserrat;letter-spacing:.16em;line-height:46px;text-align:center">{club}</div>'
            f'<div style="text-align:center;font:900 64px Montserrat;color:#1b1b22;margin-top:10px">{price}</div>'
            f'<div style="text-align:center;font:800 18px Montserrat;letter-spacing:.2em;color:#777">2026/27 · ADULT</div></div>')


def art_bd_shred(cx, b, P):
    """Hook, mid-action at frame 0: a season ticket already half into a shredder, coins spraying out to a player in his
    club shirt, a match clock running up to b['clock_to'] minutes by w_end."""
    from paycheck2 import person
    kit, trim, num = b.get("kit", "#da291c"), b.get("trim", "#ffffff"), b.get("num", "8")
    end = T(cx, b, "w_end", cx.dur - .3)
    out = [f'<div style="position:absolute;left:40px;right:40px;top:330px;text-align:center;font:900 58px Montserrat;line-height:1.08;color:#fff;text-shadow:0 8px 30px rgba(0,0,0,.7)">{b.get("head", "YOUR SEASON TICKET")}</div>',
           _clock(P, "ck", 330, 420, 420, 170, 100),
           # ticket sliding down into the shredder slot (behind the shredder front)
           f'<div id="{P("tk")}" style="position:absolute;left:150px;top:690px;width:300px;height:190px">{_ticket(b.get("price", "£646"), b.get("tk_label", "SEASON TICKET"), kit)}</div>',
           # shredder body
           '<div style="position:absolute;left:110px;top:860px;width:380px;height:210px;border-radius:22px;background:linear-gradient(180deg,#3b3f4a,#23262e);border:5px solid #111;box-shadow:0 20px 40px rgba(0,0,0,.6)">'
           '<div style="position:absolute;left:30px;right:30px;top:-6px;height:16px;border-radius:8px;background:#0b0c10"></div>'
           '<div style="position:absolute;left:24px;bottom:22px;width:22px;height:22px;border-radius:50%;background:#35e08a;box-shadow:0 0 14px #35e08a"></div>'
           '<div style="position:absolute;left:0;right:0;top:70px;text-align:center;font:900 30px Montserrat;letter-spacing:.2em;color:rgba(255,255,255,.35)">SHREDDER</div></div>',
           f'<div id="{P("pl")}" style="position:absolute;left:690px;top:790px;width:210px;height:420px">'
           + person(P, 0, 0, .7, shirt=kit, shorts=b.get("shorts", "#ffffff"), socks=b.get("socks", "#111111"), num=num, num_col=trim, sid=P("p1")) + '</div>',
           f'<div style="position:absolute;left:640px;width:310px;top:1220px;text-align:center;font:900 30px Montserrat;letter-spacing:.14em;color:#fff;text-shadow:0 3px 10px rgba(0,0,0,.6)">{b.get("name", "BRUNO")}</div>']
    js = [f'tl.fromTo("#{P("tk")}", {{y: 0}}, {{y: 200, duration: {end:.2f}, ease: "none"}}, 0);',
          f'tl.to("#{P("tk")}", {{x: 4, duration: .06, yoyo: true, repeat: {int(end / .06)}}}, 0);',
          f'tl.fromTo("#{P("pl")}", {{y: 0}}, {{y: -8, duration: .6, ease: "sine.inOut", yoyo: true, repeat: {max(1, int(cx.dur / .6))}}}, 0);',
          f'(function(){{ const o = {{v: 0}}, el = document.querySelector("#{P("ckt")}"); '
          f'tl.to(o, {{v: {b.get("clock_to", 22)}, duration: {end:.2f}, ease: "none", onUpdate: () => {{ el.textContent = String(Math.floor(o.v)).padStart(2, "0") + ":" + String(Math.floor((o.v % 1) * 60)).padStart(2, "0"); }} }}, 0); }})();',
          f'tl.fromTo("#{P("ck")}", {{scale: 1.12}}, {{scale: 1, duration: .3, ease: "back.out(2)"}}, {end:.2f});' + shake(cx, end, 12)]
    for i in range(8):
        cid = P(f"c{i}")
        out.insert(4, f'<div id="{cid}" style="position:absolute;left:{420 + (i % 3) * 14}px;top:{960 + (i % 2) * 20}px">{coin(54)}</div>')
        d = .7
        js.append(f'tl.fromTo("#{cid}", {{x: 0, y: 0, opacity: 1, rotation: 0}}, {{keyframes: [{{x: {150 + i * 12}, y: {-160 - (i % 4) * 30}, duration: {d / 2}, ease: "power1.out"}}, '
                  f'{{x: {320 + (i % 3) * 20}, y: {-40 + (i % 3) * 20}, opacity: 0, duration: {d / 2}, ease: "power1.in"}}], rotation: 300, repeat: {max(1, int(cx.dur / d))}, repeatDelay: .05}}, {(i * .09):.2f});')
    return _wrap(cx, b, P, "".join(out), "".join(js), [(0.0, "whoosh"), (end, "stamp")])


def art_bd_paid(cx, b, P):
    """First half as a bar: 0' to 45'. The fill and the clock run together; at pay_min a PAID stamp lands, then it runs on to HALF-TIME."""
    pay, w_pay = b.get("pay_min", 21.7), T(cx, b, "w_pay", cx.dur * .5)
    left, width, top = 100, 880, 700
    run_end = T(cx, b, "w_half", cx.dur - .4)
    xp = left + int(width * pay / 45)
    out = (_clock(P, "ck", 330, 420, 420, 170, 100)
           + f'<div style="position:absolute;left:{left}px;top:{top}px;width:{width}px;height:90px;border-radius:20px;background:rgba(255,255,255,.08);border:3px solid rgba(255,255,255,.2)"></div>'
           f'<div id="{P("f")}" style="position:absolute;left:{left}px;top:{top}px;width:{width}px;height:90px;border-radius:20px;background:linear-gradient(90deg,#35e08a,#1fae68);transform-origin:0 50%"></div>'
           f'<div style="position:absolute;left:{left - 20}px;top:{top + 110}px;font:900 30px Montserrat;color:rgba(255,255,255,.7)">KICK-OFF</div>'
           f'<div style="position:absolute;left:{left + width - 170}px;top:{top + 110}px;font:900 30px Montserrat;color:rgba(255,255,255,.7)">HALF-TIME</div>'
           f'<div style="position:absolute;left:{xp - 3}px;top:{top - 30}px;width:6px;height:150px;background:#fff"></div>'
           f'<div id="{P("st")}" style="position:absolute;left:{xp - 260}px;width:520px;top:{top + 165}px;text-align:center"><span style="display:inline-block;padding:10px 26px;border:7px solid #35e08a;'
           f'border-radius:16px;font:900 52px Montserrat;white-space:nowrap;color:#35e08a;transform:rotate(-5deg);background:rgba(0,0,0,.45)">{b.get("stamp", "TICKET PAID ✓")}</span></div>'
           f'<div style="position:absolute;left:0;right:0;top:{top + 320}px;text-align:center;font:900 44px Montserrat;color:#fff">{b.get("sub", "£646 IN 22 MINUTES")}</div>')
    js = (f'tl.set("#{P("f")}", {{scaleX: 0}}, 0);tl.to("#{P("f")}", {{scaleX: {pay / 45:.3f}, duration: {max(w_pay - .1, .5):.2f}, ease: "none"}}, .1);'
          f'tl.to("#{P("f")}", {{scaleX: 1, duration: {max(run_end - w_pay - .3, .4):.2f}, ease: "none"}}, {w_pay + .3:.2f});'
          f'(function(){{ const o = {{v: 0}}, el = document.querySelector("#{P("ckt")}"); '
          f'tl.to(o, {{v: {pay}, duration: {max(w_pay - .1, .5):.2f}, ease: "none", onUpdate: () => {{ el.textContent = String(Math.floor(o.v)).padStart(2, "0") + ":00"; }} }}, .1);'
          f'tl.to(o, {{v: 45, duration: {max(run_end - w_pay - .3, .4):.2f}, ease: "none", onUpdate: () => {{ el.textContent = String(Math.floor(o.v)).padStart(2, "0") + ":00"; }} }}, {w_pay + .3:.2f}); }})();'
          f'tl.set("#{P("st")}", {{opacity: 0}}, 0);tl.fromTo("#{P("st")}", {{opacity: 0, scale: 1.8}}, {{opacity: 1, scale: 1, duration: .25, ease: "back.out(2)"}}, {w_pay:.2f});'
          + shake(cx, w_pay + .05, 12))
    return _wrap(cx, b, P, out, js, [(.1, "riser"), (w_pay, "stamp")])


def stadium(roof="#e8ecf2", stand="#8b97a8", pitch="#3fae5a"):
    return ('<svg viewBox="0 0 400 220" width="100%" height="100%">'
            f'<path d="M20 200 L50 70 L350 70 L380 200 Z" fill="{stand}" stroke="#1b1b22" stroke-width="6" stroke-linejoin="round"/>'
            '<path d="M60 92 L340 92 M52 120 L348 120 M44 148 L356 148" stroke="rgba(0,0,0,.25)" stroke-width="5"/>'
            f'<path d="M30 70 L370 70 L360 40 L40 40 Z" fill="{roof}" stroke="#1b1b22" stroke-width="6" stroke-linejoin="round"/>'
            f'<ellipse cx="200" cy="196" rx="150" ry="18" fill="{pitch}" stroke="#1b1b22" stroke-width="5"/>'
            '<path d="M80 40 L80 18 M320 40 L320 18" stroke="#1b1b22" stroke-width="6"/><circle cx="80" cy="14" r="8" fill="#fff59d" stroke="#1b1b22" stroke-width="4"/>'
            '<circle cx="320" cy="14" r="8" fill="#fff59d" stroke="#1b1b22" stroke-width="4"/></svg>')


def _stamp(P, sid, txt, col, left, top, w=520, size=60, rot=-8):
    return (f'<div id="{P(sid)}" style="position:absolute;left:{left}px;width:{w}px;top:{top}px;text-align:center"><span style="display:inline-block;padding:8px 26px;border:7px solid {col};'
            f'border-radius:14px;font:900 {size}px Montserrat;white-space:nowrap;color:{col};transform:rotate({rot}deg);background:rgba(0,0,0,.35)">{txt}</span></div>')


def _stamp_js(cx, P, sid, t):
    return (f'tl.set("#{P(sid)}", {{opacity: 0}}, 0);tl.fromTo("#{P(sid)}", {{opacity: 0, scale: 1.9}}, {{opacity: 1, scale: 1, duration: .22, ease: "back.out(2)"}}, {t:.2f});'
            + shake(cx, t + .05, 12))


def art_bd_sold(cx, b, P):
    """Hook mid-action: a SOLD stamp slamming on a stadium while an owner shakes hands with an identical copy of himself,
    a cash briefcase passing between them."""
    from paycheck2 import person
    out = (f'<div style="position:absolute;left:40px;right:40px;top:330px;text-align:center;font:900 60px Montserrat;line-height:1.08;color:#fff;text-shadow:0 8px 30px rgba(0,0,0,.6)">{b.get("head", "SELLING YOUR HOUSE<br>TO YOURSELF?")}</div>'
           f'<div id="{P("sd")}" style="position:absolute;left:240px;top:500px;width:600px;height:330px">{stadium()}</div>'
           + _stamp(P, "st", "SOLD", "#ff3b4e", 280, 560, 520, 96, -10)
           + f'<div id="{P("a")}" style="position:absolute;left:250px;top:840px;width:210px;height:420px">' + person(P, 0, 0, .7, suit="#1b1f2a", hair="#2a1d14", sid=P("o1")) + '</div>'
           + f'<div id="{P("b")}" style="position:absolute;left:620px;top:840px;width:210px;height:420px;transform:scaleX(-1)">' + person(P, 0, 0, .7, suit="#1b1f2a", hair="#2a1d14", sid=P("o2")) + '</div>'
           + f'<div id="{P("bc")}" style="position:absolute;left:470px;top:1010px;width:140px;height:100px;border-radius:12px;background:#6b4a2a;border:5px solid #1b1b22">'
           '<div style="position:absolute;left:45px;top:-22px;width:50px;height:24px;border:6px solid #1b1b22;border-bottom:none;border-radius:10px 10px 0 0"></div>'
           '<div style="position:absolute;left:0;right:0;top:24px;text-align:center;font:900 44px Montserrat;color:#f2c46b">£</div></div>'
           f'<div style="position:absolute;left:250px;width:210px;top:1240px;text-align:center;font:900 26px Montserrat;letter-spacing:.12em;color:#fff">OWNER</div>'
           f'<div style="position:absolute;left:620px;width:210px;top:1240px;text-align:center;font:900 26px Montserrat;letter-spacing:.12em;color:#fff">ALSO OWNER</div>')
    js = (f'tl.fromTo("#{P("st")}", {{scale: 1.5, opacity: .6}}, {{scale: 1, opacity: 1, duration: .25, ease: "back.out(2)"}}, 0);' + shake(cx, .2, 14)
          + f'tl.fromTo("#{P("bc")}", {{x: -90}}, {{x: 90, duration: .8, ease: "sine.inOut", yoyo: true, repeat: {max(1, int(cx.dur / .8))}}}, 0);'
          f'tl.fromTo("#{P("a")}", {{y: 0}}, {{y: -6, duration: .4, yoyo: true, repeat: {max(1, int(cx.dur / .4))}}}, 0);'
          f'tl.fromTo("#{P("b")}", {{y: -6}}, {{y: 0, duration: .4, yoyo: true, repeat: {max(1, int(cx.dur / .4))}}}, 0);'
          f'tl.fromTo("#{P("sd")}", {{rotation: -1}}, {{rotation: 1, duration: .5, yoyo: true, repeat: {max(1, int(cx.dur / .5))}}}, 0);')
    return _wrap(cx, b, P, out, js, [(0.0, "stamp")])


def art_bd_cards(cx, b, P):
    """Cards stack in one by one (nothing restarts): cards=[(club, ground, price, year, colour, word)], each gets a SOLD stamp."""
    out, js, cues = [], [], []
    y = b.get("y0", 420)
    for i, (club, ground, price, year, col, w) in enumerate(b["cards"]):
        t = T(cx, {"w": w}, "w", .1 + i)
        cid = P(f"k{i}")
        out.append(f'<div id="{cid}" style="position:absolute;left:70px;width:940px;top:{y}px;height:250px;border-radius:26px;background:rgba(5,25,35,.55);border:3px solid rgba(255,255,255,.25);'
                   f'box-shadow:0 20px 50px rgba(0,0,0,.35)">'
                   f'<div style="position:absolute;left:24px;top:30px;width:300px;height:170px">{stadium(roof=col)}</div>'
                   f'<div style="position:absolute;left:350px;top:30px;font:900 46px Montserrat;color:#fff">{club}</div>'
                   f'<div style="position:absolute;left:350px;top:88px;font:800 28px Montserrat;letter-spacing:.1em;color:rgba(255,255,255,.7)">{ground} · {year}</div>'
                   f'<div style="position:absolute;left:350px;top:130px;font:900 84px Montserrat;color:#f2c46b">{price}</div>'
                   + _stamp(P, f"s{i}", "SOLD", "#ff3b4e", 560, 130, 360, 52, -10).replace('position:absolute;', 'position:absolute;z-index:2;', 1) + '</div>')
        js.append(f'tl.set("#{cid}", {{opacity: 0}}, 0);tl.fromTo("#{cid}", {{opacity: 1, x: 1100}}, {{x: 0, duration: .4, ease: "power3.out"}}, {t:.2f});'
                  + _stamp_js(cx, P, f"s{i}", t + .45))
        cues += [(t, "whoosh"), (t + .45, "stamp")]
        y += 280
    return _wrap(cx, b, P, "".join(out), "".join(js), cues)


def art_bd_ledger(cx, b, P):
    """A ledger card: 'ON PAPER' -> a red LOSS that flips to a green PROFIT on w_flip, then a 'RULES ✓' tick."""
    tf, tr = T(cx, b, "w_flip", cx.dur * .5), T(cx, b, "w_rules", cx.dur * .75)
    out = (f'<div style="position:absolute;left:140px;top:430px;width:800px;height:640px;border-radius:30px;background:#f4f1ea;border:6px solid #1b1b22;box-shadow:0 30px 70px rgba(0,0,0,.4)">'
           f'<div style="position:absolute;left:0;right:0;top:40px;text-align:center;font:900 40px Montserrat;letter-spacing:.2em;color:#555">THE ACCOUNTS</div>'
           + "".join(f'<div style="position:absolute;left:70px;right:70px;top:{130 + k * 46}px;height:6px;border-radius:3px;background:#d8d2c6"></div>' for k in range(4))
           + f'<div id="{P("l")}" style="position:absolute;left:0;right:0;top:330px;text-align:center;font:900 120px Montserrat;color:#e8343a">LOSS</div>'
           f'<div id="{P("p")}" style="position:absolute;left:0;right:0;top:330px;text-align:center;font:900 120px Montserrat;color:#1fae68">PROFIT</div>'
           f'<div id="{P("r")}" style="position:absolute;left:0;right:0;top:500px;text-align:center"><span style="display:inline-block;padding:10px 28px;border-radius:16px;background:#1fae68;color:#fff;font:900 40px Montserrat">SPENDING RULES ✓</span></div></div>'
           + f'<div id="{P("sb")}" style="position:absolute;left:0;right:0;top:1110px;text-align:center;font:900 40px Montserrat;color:#fff">(ON PAPER)</div>')
    js = (f'tl.fromTo("#{P("l")}", {{rotationX: 0}}, {{rotationX: 90, duration: .18, ease: "power2.in"}}, {tf - .18:.2f});'
          f'tl.set("#{P("p")}", {{opacity: 0, rotationX: -90}}, 0);tl.to("#{P("p")}", {{opacity: 1, rotationX: 0, duration: .25, ease: "back.out(2)"}}, {tf:.2f});'
          f'tl.set("#{P("r")}", {{opacity: 0}}, 0);tl.fromTo("#{P("r")}", {{opacity: 0, scale: .6}}, {{opacity: 1, scale: 1, duration: .3, ease: "back.out(2)"}}, {tr:.2f});'
          f'tl.fromTo("#{P("l")}", {{x: -4}}, {{x: 4, duration: .08, yoyo: true, repeat: {max(1, int(tf / .08))}}}, 0);' + shake(cx, tf + .05, 10))
    return _wrap(cx, b, P, out, js, [(tf, "pop"), (tr, "coin")])


def art_bd_collapse(cx, b, P):
    """The stadium shakes and cracks while stamps pile on: stamps=[(text, colour, word)]."""
    out = [f'<div id="{P("sd")}" style="position:absolute;left:190px;top:420px;width:700px;height:385px">{stadium(roof=b.get("roof", "#ffffff"))}'
           f'<svg id="{P("ck")}" viewBox="0 0 400 220" style="position:absolute;inset:0;width:100%;height:100%"><path d="M200 40 L185 90 L215 120 L190 170 L210 205" fill="none" stroke="#1b1b22" stroke-width="7" stroke-linejoin="round"/></svg></div>',
           f'<div style="position:absolute;left:0;right:0;top:820px;text-align:center;font:900 44px Montserrat;letter-spacing:.12em;color:#fff">{b.get("name", "DERBY COUNTY")}</div>']
    js = [f'tl.fromTo("#{P("sd")}", {{rotation: -1.5}}, {{rotation: 1.5, duration: .12, yoyo: true, repeat: {max(1, int(cx.dur / .12))}}}, 0);',
          f'tl.set("#{P("ck")}", {{opacity: 0}}, 0);']
    cues = []
    ys = [900, 1035, 1170]
    for i, (txt, col, w) in enumerate(b["stamps"]):
        t = T(cx, {"w": w}, "w", .3 + i)
        out.append(_stamp(P, f"s{i}", txt, col, 190, ys[i], 700, 54, (-3, 2, -2)[i % 3]))
        js.append(_stamp_js(cx, P, f"s{i}", t))
        cues.append((t, "stamp"))
        if i == 0:
            js.append(f'tl.to("#{P("ck")}", {{opacity: 1, duration: .1}}, {t:.2f});')
    return _wrap(cx, b, P, "".join(out), "".join(js), cues)


def art_bd_years(cx, b, P):
    """Hook mid-action: YOU (work shirt) vs a suited manager under falling notes; a year counter is already flipping
    from start_year and lands on start_year+years at w_end, with a big 'N YEARS' stamp."""
    from paycheck2 import person
    y0, yrs = b.get("start_year", 2026), b.get("years", 384)
    end = T(cx, b, "w_end", cx.dur - .4)
    out = [f'<div style="position:absolute;left:0;right:0;top:330px;text-align:center;font:900 56px Montserrat;color:#fff;text-shadow:0 8px 30px rgba(0,0,0,.6)">{b.get("head", "YOU vs ARTETA")}</div>',
           f'<div style="position:absolute;left:340px;top:420px;width:400px;height:200px;border-radius:24px;background:#f4f1ea;border:6px solid #1b1b22;box-shadow:0 20px 50px rgba(0,0,0,.4);overflow:hidden">'
           f'<div style="height:52px;background:#e8343a;color:#fff;font:900 26px Montserrat;letter-spacing:.2em;line-height:52px;text-align:center">YEAR</div>'
           f'<div id="{P("yr")}" style="text-align:center;font:900 110px Montserrat;color:#1b1b22;line-height:140px">{y0}</div></div>',
           f'<div id="{P("a")}" style="position:absolute;left:190px;top:800px;width:210px;height:420px">' + person(P, 0, 0, .7, shirt="#4a6fa5", shorts="#2b2b33", socks="#2b2b33", sid=P("p1")) + '</div>',
           f'<div id="{P("b")}" style="position:absolute;left:680px;top:800px;width:210px;height:420px">' + person(P, 0, 0, .7, suit="#141418", hair="#2a1d14", sid=P("p2")) + '</div>',
           f'<div style="position:absolute;left:140px;width:310px;top:1228px;text-align:center;font:900 28px Montserrat;letter-spacing:.12em;color:#fff">YOU · £39K</div>',
           f'<div style="position:absolute;left:630px;width:310px;top:1228px;text-align:center;font:900 28px Montserrat;letter-spacing:.12em;color:#f2c46b">{b.get("name", "ARTETA · £15M")}</div>',
           _stamp(P, "st", f"{yrs} YEARS", "#ff3b4e", 190, 665, 700, 66, -3)]
    js = [f'(function(){{ const o = {{v: {y0}}}, el = document.querySelector("#{P("yr")}"); '
          f'tl.to(o, {{v: {y0 + yrs}, duration: {end:.2f}, ease: "power1.in", onUpdate: () => {{ el.textContent = Math.floor(o.v); }} }}, 0); }})();',
          f'tl.fromTo("#{P("a")}", {{rotation: -2}}, {{rotation: 2, duration: .3, yoyo: true, repeat: {max(1, int(cx.dur / .3))}, transformOrigin: "50% 100%"}}, 0);',
          f'tl.fromTo("#{P("b")}", {{y: 0}}, {{y: -8, duration: .5, ease: "sine.inOut", yoyo: true, repeat: {max(1, int(cx.dur / .5))}}}, 0);',
          _stamp_js(cx, P, "st", end)]
    notes = []
    for i in range(6):
        nid = P(f"n{i}")
        notes.append(f'<div id="{nid}" style="position:absolute;left:{650 + (i % 3) * 70}px;top:800px;width:90px;height:46px;border-radius:6px;background:#3fae5a;border:4px solid #1b1b22;'
                     f'font:900 26px Montserrat;color:#e9ffe9;text-align:center;line-height:38px">£</div>')
        js.append(f'tl.fromTo("#{nid}", {{y: -40, opacity: 0, rotation: -20}}, {{y: 380, opacity: 1, rotation: 25, duration: 1.1, ease: "power1.in", repeat: {max(1, int(cx.dur / 1.1))}}}, {i * .18:.2f});')
    out[2:2] = notes
    return _wrap(cx, b, P, "".join(out), "".join(js), [(0.0, "whoosh"), (end, "stamp")])


def art_bd_meter(cx, b, P):
    """'Pause when he's earned it': a £ counter already running at frame 0 plus his time clock, both racing (time-lapse)
    to each item's price on its word; item cards drop into a list one by one and get an EARNED tick as they're passed.
    items=[(emoji, name, price, time_label, word)], rate = £ per minute."""
    rate, items = b["rate"], b["items"]
    out = [f'<div style="position:absolute;left:40px;right:40px;top:300px;text-align:center;font:900 46px Montserrat;line-height:1.1;color:#fff;text-shadow:0 6px 24px rgba(0,0,0,.5)">{b.get("head", "")}</div>',
           f'<div id="{P("n")}" style="position:absolute;left:0;right:0;top:400px;text-align:center;font:900 130px Montserrat;color:#f2c46b;text-shadow:0 10px 30px rgba(0,0,0,.5)">£{b.get("start", 4):.2f}</div>',
           f'<div style="position:absolute;left:0;right:0;top:560px;text-align:center"><span style="display:inline-block;padding:8px 26px;border-radius:14px;background:rgba(0,0,0,.45);'
           f'font:900 40px Montserrat;letter-spacing:.08em;color:#fff">{b.get("who", "SALAH")}\'S TIME <span id="{P("ck")}" style="color:#35e08a">0:00:00</span></span></div>']
    js = [f'(function(){{ const o = {{v: 0}}, n = document.querySelector("#{P("n")}"), c = document.querySelector("#{P("ck")}"); '
          f'const f = (v) => "£" + (v < 100 ? v.toFixed(2) : Math.round(v).toLocaleString("en-GB")); '
          f'const g = (m) => {{ const s = Math.floor(m * 60); return Math.floor(s / 3600) + ":" + String(Math.floor(s / 60) % 60).padStart(2, "0") + ":" + String(s % 60).padStart(2, "0"); }}; '
          f'const u = () => {{ n.textContent = f(o.v); c.textContent = g(o.v / {rate}); }}; o.v = {b.get("start", 4)}; u();']
    prev_t, cues = 0.0, []
    y0 = 650
    for k, (emo, name, price, tl_, w) in enumerate(items):
        t = T(cx, {"w": w}, "w", .6 + k)
        js.append(f'tl.to(o, {{v: {price}, duration: {max(t - prev_t, .3):.2f}, ease: "{"power1.in" if k == 0 else "power2.in"}", onUpdate: u}}, {prev_t:.2f});')
        prev_t = t
    js.append('})();')
    for k, (emo, name, price, tl_, w) in enumerate(items):
        t = T(cx, {"w": w}, "w", .6 + k)
        y = y0 + k * 112
        cid, sid = P(f"c{k}"), P(f"s{k}")
        out.append(f'<div id="{cid}" style="position:absolute;left:110px;width:860px;top:{y}px;height:100px;border-radius:22px;background:rgba(6,18,60,.55);border:3px solid rgba(255,255,255,.25);'
                   f'display:flex;align-items:center;gap:22px;padding:0 26px;box-sizing:border-box">'
                   f'<div style="font-size:60px">{emo}</div><div style="flex:1"><div style="font:900 38px Montserrat;color:#fff">{name}</div>'
                   f'<div style="font:800 26px Montserrat;color:#f2c46b">£{price:,}</div></div>'
                   f'<div style="font:900 30px Montserrat;color:rgba(255,255,255,.75)">{tl_}</div>'
                   f'<div style="position:relative;width:58px;height:46px"><div id="{P(f"lk{k}")}" style="position:absolute;inset:0;font-size:36px;text-align:center">🔒</div>'
                   f'<div id="{sid}" style="position:absolute;inset:0;font:900 30px Montserrat;color:#08130c;background:#35e08a;border-radius:12px;text-align:center;line-height:46px">✓</div></div></div>')
        js.append(f'tl.fromTo("#{cid}", {{opacity: .42, scale: .97}}, {{opacity: 1, scale: 1, duration: .25, ease: "back.out(2)"}}, {t:.2f});'
                  f'tl.set("#{P(f"lk{k}")}", {{opacity: 0}}, {t:.2f});'
                  f'tl.set("#{sid}", {{opacity: 0}}, 0);tl.fromTo("#{sid}", {{opacity: 0, scale: 2.2}}, {{opacity: 1, scale: 1, duration: .25, ease: "back.out(2)"}}, {t:.2f});'
                  f'tl.fromTo("#{cid}", {{borderColor: "rgba(255,255,255,.25)"}}, {{borderColor: "#35e08a", duration: .2}}, {t:.2f});')
        cues += [(t, "coin")]
    if b.get("stamp"):
        ts = T(cx, b, "w_stamp", cx.dur - .8)
        out.append(_stamp(P, "fin", b["stamp"], "#ff3b4e", 140, 1212, 800, 54, -3))
        js.append(_stamp_js(cx, P, "fin", ts)); cues.append((ts, "stamp"))
    for i in range(10):
        cid2 = P(f"cn{i}")
        out.insert(0, f'<div id="{cid2}" style="position:absolute;left:{60 + i * 100}px;top:-80px;opacity:.22">{coin(40)}</div>')
        d = 2.4 + (i % 4) * .5
        js.append(f'tl.fromTo("#{cid2}", {{y: {-(i * 173) % 900}, rotation: 0}}, {{y: 2100, rotation: 360, duration: {d:.1f}, ease: "none", repeat: {max(1, int(cx.dur / d) + 1)}}}, 0);')
    js.append(f'tl.fromTo("#{P("n")}", {{scale: 1}}, {{scale: 1.05, duration: .3, ease: "sine.inOut", yoyo: true, repeat: {max(1, int(cx.dur / .3))}}}, 0);')
    return _wrap(cx, b, P, "".join(out), "".join(js), cues)
