"""Bold kit: no pitch, huge type that fills the frame from frame 0, LED scoreboard accents,
and a live 'he has earned £X since you started watching' ticker that runs across every scene (uses cx.start)."""
from scenes import shake
from paycheck2 import T, _scene2

RED, GOLD, GREEN, WHITE = "#ff3b4e", "#f2c46b", "#35e08a", "#ffffff"
PER_SEC = 7.37  # Ronaldo £/second: $300m / 1.29 / 31,536,000


def bg(P):
    return ('<div style="position:absolute;inset:-60px;background:radial-gradient(80% 55% at 50% 38%,#3a0f1a 0%,#16070c 60%,#070305 100%)"></div>'
            '<div style="position:absolute;inset:-60px;background-image:radial-gradient(rgba(255,255,255,.07) 1.6px,transparent 1.8px);background-size:22px 22px"></div>'
            '<div style="position:absolute;left:-60px;right:-60px;top:1330px;bottom:-60px;background:linear-gradient(180deg,rgba(0,0,0,.0),rgba(0,0,0,.55))"></div>')


def ticker(cx, P, b):
    """Small live counter at the top: earnings since frame 0 of the video."""
    if b.get("no_ticker"):
        return "", ""
    s0 = getattr(cx, "start", 0.0)
    a, z = s0 * PER_SEC, (s0 + cx.dur) * PER_SEC
    html = (f'<div style="position:absolute;left:0;right:0;top:150px;text-align:center">'
            f'<span style="display:inline-block;padding:10px 26px;border-radius:14px;background:rgba(0,0,0,.55);border:2px solid rgba(53,224,138,.6);'
            f'font:800 30px Montserrat;letter-spacing:.06em;color:#fff">RONALDO SINCE YOU STARTED WATCHING: <span id="{P("tk")}" style="color:{GREEN}">£{a:.0f}</span></span></div>')
    js = (f'(function(){{ const o = {{v: {a:.3f}}}, el = document.querySelector("#{P("tk")}"); '
          f'tl.to(o, {{v: {z:.3f}, duration: {cx.dur:.2f}, ease: "none", onUpdate: () => {{ el.textContent = "£" + Math.floor(o.v).toLocaleString("en-GB"); }} }}, 0); }})();')
    return html, js


def _wrap(cx, b, P, body, js, cues):
    th, tj = ticker(cx, P, b)
    return _scene2(cx, b, P, bg(P) + th, body, tj + js, cues)


def art_bd_hook(cx, b, P):
    """Frame-0 hook: stacked giant lines, fully visible at t=0 (no fade-in), plus a scoreboard clock running 00:00 -> 90:00."""
    out, y = [], b.get("y0", 330)
    for i, (txt, col, size) in enumerate(b["lines"]):
        out.append(f'<div style="position:absolute;left:20px;right:20px;top:{y}px;text-align:center;font:900 {size}px Montserrat;line-height:1;color:{col};white-space:nowrap;'
                   f'letter-spacing:-.01em;text-shadow:0 10px 40px rgba(0,0,0,.8)">{txt}</div>')
        y += int(size * 1.08) + 8
    cy = b.get("clock_top", 1010)
    out.append(f'<div style="position:absolute;left:240px;top:{cy}px;width:600px;height:260px;border-radius:26px;background:#0b0b0e;border:6px solid #2b2b33;'
               f'box-shadow:0 30px 70px rgba(0,0,0,.7),inset 0 0 40px rgba(0,0,0,.9)">'
               f'<div style="position:absolute;left:0;right:0;top:20px;text-align:center;font:800 26px Montserrat;letter-spacing:.3em;color:rgba(255,255,255,.55)">MATCH CLOCK</div>'
               f'<div id="{P("clk")}" style="position:absolute;left:0;right:0;top:62px;text-align:center;font:700 150px \'Courier New\',monospace;line-height:1;color:{RED};'
               f'text-shadow:0 0 24px rgba(255,59,78,.8)">00:00</div></div>')
    run = b.get("clock_run", max(cx.dur - .3, 1))
    js = (f'(function(){{ const o = {{v: 0}}, el = document.querySelector("#{P("clk")}"); '
          f'tl.to(o, {{v: 90, duration: {run:.2f}, ease: "power1.in", onUpdate: () => {{ const m = Math.floor(o.v); el.textContent = String(m).padStart(2, "0") + ":00"; }} }}, 0); }})();'
          + shake(cx, run, 14))
    return _wrap(cx, b, P, "".join(out), js, [(0.0, "boom"), (run, "stamp")])


def art_bd_bars(cx, b, P):
    """Two rows: label + giant figure + bar. The second bar is so big it bursts the frame; the first is a sliver."""
    out, js, cues = [], [], []
    rows = b["rows"]  # (label, figure, colour, word, bar_frac)
    y = b.get("y0", 400)
    for i, (lab, fig, col, w, frac) in enumerate(rows):
        t = T(cx, {"w": w}, "w", .2 + i)
        rid = P(f"r{i}")
        out.append(f'<div id="{rid}" style="position:absolute;left:60px;right:60px;top:{y}px">'
                   f'<div style="font:900 36px Montserrat;letter-spacing:.14em;color:rgba(255,255,255,.75)">{lab}</div>'
                   f'<div style="font:900 {b.get("fig_size", 130)}px Montserrat;line-height:1.05;color:{col};text-shadow:0 10px 30px rgba(0,0,0,.6)">{fig}</div>'
                   f'<div style="margin-top:14px;height:70px;border-radius:16px;background:rgba(255,255,255,.08);overflow:hidden">'
                   f'<div id="{P(f"b{i}")}" style="height:100%;width:100%;background:{col};transform-origin:0 50%"></div></div></div>')
        js.append(f'tl.set("#{rid}", {{opacity: 0}}, 0);tl.fromTo("#{rid}", {{opacity: 0, x: -60}}, {{opacity: 1, x: 0, duration: .25, ease: "expo.out"}}, {t:.2f});'
                  f'tl.set("#{P(f"b{i}")}", {{scaleX: 0}}, 0);tl.to("#{P(f"b{i}")}", {{scaleX: {max(frac, .006)}, duration: .6, ease: "power3.out"}}, {t + .15:.2f});')
        cues.append((t, "pop" if i == 0 else "boom"))
        if i:
            js.append(shake(cx, t + .2, 16))
        y += b.get("gap", 400)
    if b.get("stamp"):
        txt, w = b["stamp"]
        t = T(cx, {"w": w}, "w", cx.dur * .75)
        out.append(f'<div id="{P("st")}" style="position:absolute;left:0;right:0;top:{b.get("stamp_top", 1180)}px;text-align:center"><span style="display:inline-block;padding:10px 30px;'
                   f'border:7px solid {RED};border-radius:16px;font:900 60px Montserrat;color:{RED};transform:rotate(-4deg);background:rgba(0,0,0,.4)">{txt}</span></div>')
        js.append(f'tl.set("#{P("st")}", {{opacity: 0}}, 0);tl.fromTo("#{P("st")}", {{opacity: 0, scale: 1.8}}, {{opacity: 1, scale: 1, duration: .25, ease: "back.out(2)"}}, {t:.2f});')
        cues.append((t, "stamp"))
    return _wrap(cx, b, P, "".join(out), "".join(js), cues)


def art_bd_rate(cx, b, P):
    """A giant rate that swaps in place: steps=[(figure, unit, colour, word)]. Each replaces the last with a punch."""
    out, js, cues = [], [], []
    steps = b["steps"]
    for i, (fig, unit, col, w) in enumerate(steps):
        t = T(cx, {"w": w}, "w", .1 + i)
        sid = P(f"s{i}")
        out.append(f'<div id="{sid}" style="position:absolute;left:0;right:0;top:{b.get("top", 500)}px;text-align:center">'
                   f'<div style="font:900 {b.get("size", 300)}px Montserrat;line-height:1;color:{col};text-shadow:0 14px 50px rgba(0,0,0,.7)">{fig}</div>'
                   f'<div style="margin-top:20px;font:900 72px Montserrat;letter-spacing:.12em;color:#fff">{unit}</div></div>')
        js.append(f'tl.set("#{sid}", {{opacity: 0}}, 0);tl.fromTo("#{sid}", {{opacity: 0, scale: 1.6}}, {{opacity: 1, scale: 1, duration: .25, ease: "back.out(2)"}}, {t:.2f});'
                  + shake(cx, t + .05, 14))
        if i + 1 < len(steps):
            tn = T(cx, {"w": steps[i + 1][3]}, "w", t + 1)
            js.append(f'tl.to("#{sid}", {{opacity: 0, scale: .7, duration: .15}}, {max(tn - .15, t + .3):.2f});')
        cues.append((t, "boom"))
    return _wrap(cx, b, P, "".join(out), "".join(js), cues)


def art_bd_meter(cx, b, P):
    """Ending: the ticker goes giant. Counter from earnings-so-far to earnings at the end of the video."""
    s0 = getattr(cx, "start", 0.0)
    a, z = s0 * PER_SEC, (s0 + cx.dur) * PER_SEC
    out = (f'<div style="position:absolute;left:30px;right:30px;top:{b.get("top", 420)}px;text-align:center;font:900 78px Montserrat;line-height:1.05;color:#fff">{b.get("head", "WHILE YOU<br>WATCHED THIS")}</div>'
           f'<div id="{P("m")}" style="position:absolute;left:0;right:0;top:{b.get("top", 420) + 230}px;text-align:center;font:900 300px Montserrat;line-height:1;color:{GREEN};'
           f'text-shadow:0 0 60px rgba(53,224,138,.45)">£{a:.0f}</div>'
           f'<div style="position:absolute;left:0;right:0;top:{b.get("top", 420) + 580}px;text-align:center;font:900 52px Montserrat;letter-spacing:.14em;color:rgba(255,255,255,.8)">{b.get("sub", "RONALDO EARNED")}</div>')
    js = (f'(function(){{ const o = {{v: {a:.3f}}}, el = document.querySelector("#{P("m")}"); '
          f'tl.to(o, {{v: {z:.3f}, duration: {cx.dur:.2f}, ease: "none", onUpdate: () => {{ el.textContent = "£" + Math.floor(o.v); }} }}, 0); }})();')
    b = dict(b, no_ticker=True)
    return _wrap(cx, b, P, out, js, [(0.0, "coin")])
