"""Paycheck kit, part 8: 'you vs Haaland's pay' scenes (salary ticker, day/match timeline, career race, comment reply,
pint-and-pie stopwatch). Reuses the modern striker from paycheck6 (kit set by story['striker'])."""
from scenes import shake
from paycheck import GOLD, world
from paycheck2 import T, _scene2
from paycheck6 import striker, _kit_wrap

INK = "#1c2233"


def _count(P, cid, t, dur, end, fmt="gbp", ease="power1.in", start=0):
    """JS counter on element #cid: fmt gbp -> £12,345 ; hm -> HH:MM from hours ; yrs/wks -> '12 YEARS' ; ms -> MM:SS from secs ; dec -> £6.80."""
    f = {"gbp": '"£" + Math.round(o.v).toLocaleString("en-GB")',
         "hm": 'String(Math.floor(o.v)).padStart(2, "0") + ":" + String(Math.floor((o.v % 1) * 60)).padStart(2, "0")',
         "ms": 'String(Math.floor(o.v / 60)).padStart(2, "0") + ":" + String(Math.floor(o.v % 60)).padStart(2, "0")',
         "yrs": 'Math.round(o.v) + " YEARS"', "wks": '(Math.round(o.v * 10) / 10).toFixed(1) + " WEEKS"',
         "dec": '"£" + o.v.toFixed(2)'}[fmt]
    return (f'(function(){{ const o = {{v: {start}}}, el = document.querySelector("#{P(cid)}"); tl.fromTo(o, {{v: {start}}}, {{v: {end}, duration: {dur:.2f}, ease: "{ease}", '
            f'onUpdate: () => {{ el.textContent = {f}; }} }}, {t:.2f}); }})();')


def _clock(P, x, y, size=400, digital="00:00"):
    s = size
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;width:{s}px;height:{s}px">'
            f'<div style="position:absolute;inset:0;border-radius:50%;background:#f4f1ea;border:20px solid {INK};box-shadow:0 30px 80px rgba(0,0,0,.6)"></div>'
            + "".join(f'<div style="position:absolute;left:{s / 2 - 4}px;top:28px;width:8px;height:26px;background:{INK};transform-origin:4px {s / 2 - 28}px;transform:rotate({k * 30}deg)"></div>' for k in range(12))
            + f'<div id="{P("hh")}" style="position:absolute;left:{s / 2 - 8}px;top:{s / 2 - 110}px;width:16px;height:116px;border-radius:8px;background:{INK};transform-origin:8px 110px"></div>'
            f'<div id="{P("mh")}" style="position:absolute;left:{s / 2 - 5}px;top:{s / 2 - 150}px;width:10px;height:156px;border-radius:5px;background:#e8343a;transform-origin:5px 150px"></div>'
            f'<div style="position:absolute;left:{s / 2 - 22}px;top:{s / 2 - 22}px;width:44px;height:44px;border-radius:50%;background:{INK}"></div>'
            f'<div id="{P("dig")}" style="position:absolute;left:0;right:0;top:{s * .62:.0f}px;text-align:center;font:900 {s * .15:.0f}px Montserrat;color:{INK}">{digital}</div></div>')


def _runner(P, x, y, scale, dur):
    html = f'<div id="{P("run")}" style="position:absolute;left:{x}px;top:{y}px;transform-origin:50% 100%">{striker(P, 0, 0, scale)}</div>'
    js = (f'tl.fromTo("#{P("run")}", {{y: 0, rotation: -3}}, {{y: -26, rotation: 3, duration: .22, ease: "sine.inOut", yoyo: true, repeat: {max(1, int(dur / .22))}}}, 0);')
    return html, js


def art_pc_ticker(cx, b, P):
    """Hook: Haaland jogging; a pay counter races from frame 0 to `target` while a clock spins `hours`; a 'YOUR YEAR' bar fills."""
    t0, run = b.get("t0", 0.0), b.get("run", cx.dur - .4)
    tgt, hrs = b["target"], b["hours"]
    cnt = (f'<div style="position:absolute;left:0;right:0;top:{b.get("cnt_top", 500)}px;text-align:center">'
           f'<div id="{P("cnt")}" style="font:900 150px Montserrat;color:{GOLD};text-shadow:0 8px 30px rgba(0,0,0,.6)">£0</div>'
           f'<div style="font:900 40px Montserrat;letter-spacing:.12em;color:#fff">{b.get("sub", "HAALAND\'S PAY")}</div></div>')
    rh, rj = _runner(P, 650, 720, .8, cx.dur)
    bar = (f'<div style="position:absolute;left:90px;right:90px;top:1236px;height:56px;border-radius:28px;background:rgba(255,255,255,.12);border:4px solid rgba(255,255,255,.35);overflow:hidden">'
           f'<div id="{P("fill")}" style="position:absolute;left:0;top:0;bottom:0;width:100%;background:linear-gradient(90deg,#2fae66,#35e08a);transform-origin:0 50%"></div>'
           f'<div style="position:absolute;inset:0;text-align:center;font:900 30px Montserrat;letter-spacing:.12em;line-height:48px;color:#fff;text-shadow:0 2px 8px rgba(0,0,0,.6)">{b.get("bar", "YOUR YEAR\'S SALARY")}</div></div>')
    js = (_count(P, "cnt", t0, run, tgt, ease="none") + _count(P, "dig", t0, run, hrs, "hm", "none")
          + f'tl.fromTo("#{P("hh")}", {{rotation: 0}}, {{rotation: {hrs * 30:.0f}, duration: {run:.2f}, ease: "none"}}, {t0:.2f});'
          f'tl.fromTo("#{P("mh")}", {{rotation: 0}}, {{rotation: {hrs * 360:.0f}, duration: {run:.2f}, ease: "none"}}, {t0:.2f});'
          f'tl.fromTo("#{P("fill")}", {{scaleX: 0}}, {{scaleX: 1, duration: {run:.2f}, ease: "none"}}, {t0:.2f});'
          + rj + shake(cx, t0 + run, 12))
    return _scene2(cx, b, P, world(P, "night", stadium=True, pitch=False), cnt + _clock(P, 90, 790, 400) + rh + bar, js,
                   [(0.0, "riser"), (t0 + run, "boom")])


def art_pc_timeline(cx, b, P):
    """A timeline track (l_lab -> r_lab); an icon runs to `frac`, then the marker/stamp `mark` lands; big text `big` on top."""
    tg, run = T(cx, b, "w_go", .2), b.get("run", 1.4)
    frac = b["frac"]
    x0, w = 110, 860
    icon = b.get("icon", "☀️")
    track = (f'<div style="position:absolute;left:0;right:0;top:{b.get("big_top", 520)}px;text-align:center;font:900 {b.get("big_size", 110)}px Montserrat;color:{GOLD};text-shadow:0 8px 30px rgba(0,0,0,.6)" id="{P("big")}">{b["big"]}</div>'
             f'<div style="position:absolute;left:{x0}px;width:{w}px;top:820px;height:40px;border-radius:20px;background:{b.get("track_bg", "linear-gradient(90deg,#1b2340,#f2b45a 50%,#1b2340)")};border:4px solid rgba(255,255,255,.5)"></div>'
             f'<div id="{P("done")}" style="position:absolute;left:{x0}px;width:{w}px;top:820px;height:40px;border-radius:20px;background:rgba(53,224,138,.85);transform-origin:0 50%"></div>'
             f'<div style="position:absolute;left:{x0 - 40}px;top:890px;font:900 36px Montserrat;color:#fff">{b.get("l_lab", "00:00")}</div>'
             f'<div style="position:absolute;left:{x0 + w - 110}px;width:150px;text-align:right;top:890px;font:900 36px Montserrat;color:#fff">{b.get("r_lab", "24:00")}</div>'
             f'<div id="{P("ic")}" style="position:absolute;left:{x0 - 45}px;top:740px;width:90px;text-align:center;font:80px serif">{icon}</div>'
             f'<div id="{P("mk")}" style="position:absolute;left:{x0 + w * frac - 170:.0f}px;width:340px;top:960px;text-align:center">'
             f'<div style="width:8px;height:60px;margin:0 auto;background:{GOLD}"></div>'
             f'<div style="display:inline-block;padding:10px 26px;border-radius:16px;background:{GOLD};font:900 50px Montserrat;color:#1a1208">{b["mark"]}</div></div>')
    body = track
    js = (f'tl.fromTo("#{P("ic")}", {{x: 0}}, {{x: {w * frac:.0f}, duration: {run:.2f}, ease: "power2.inOut"}}, {tg:.2f});'
          f'tl.to("#{P("ic")}", {{y: -14, rotation: 12, duration: .35, yoyo: true, repeat: {max(1, int(cx.dur / .35))}, ease: "sine.inOut"}}, 0);'
          f'tl.fromTo("#{P("done")}", {{scaleX: 0}}, {{scaleX: {frac:.3f}, duration: {run:.2f}, ease: "power2.inOut"}}, {tg:.2f});'
          f'tl.set("#{P("mk")}", {{opacity: 0}}, 0);tl.fromTo("#{P("mk")}", {{opacity: 0, y: 60}}, {{opacity: 1, y: 0, duration: .3, ease: "back.out(2)"}}, {tg + run:.2f});'
          f'tl.set("#{P("big")}", {{opacity: 0}}, 0);tl.fromTo("#{P("big")}", {{opacity: 0, scale: 1.5}}, {{opacity: 1, scale: 1, duration: .3, ease: "back.out(2)"}}, {tg + run:.2f});'
          f'tl.to("#{P("big")}", {{scale: 1.04, duration: .5, yoyo: true, repeat: {max(1, int(cx.dur / .5))}, ease: "sine.inOut"}}, {tg + run + .3:.2f});'
          + shake(cx, tg + run, 10))
    extra = ""
    if b.get("runner", True):
        rh, rj = _runner(P, 80 if frac > .5 else 820, 990, .5, cx.dur)
        extra, js = rh, js + rj
    return _scene2(cx, b, P, world(P, b.get("mood", "night"), stadium=True, pitch=False), body + extra, js, [(tg, "whoosh"), (tg + run, "stamp")])


def art_pc_career(cx, b, P):
    """Two race bars to the same total: YOU (slow, counts years) vs HAALAND (fast, counts weeks)."""
    ty, th = T(cx, b, "w_you", .15), T(cx, b, "w_him", cx.dur * .55)
    tot = b.get("total", "£1,400,000")

    def row(rid, top, name, col, lab):
        return (f'<div style="position:absolute;left:90px;top:{top}px;font:900 40px Montserrat;letter-spacing:.1em;color:#fff">{name}</div>'
                f'<div id="{P(rid + "t")}" style="position:absolute;right:90px;top:{top}px;font:900 40px Montserrat;color:{col}">{lab}</div>'
                f'<div style="position:absolute;left:90px;right:90px;top:{top + 64}px;height:90px;border-radius:20px;background:rgba(255,255,255,.1);border:4px solid rgba(255,255,255,.3);overflow:hidden">'
                f'<div id="{P(rid)}" style="position:absolute;inset:0;background:{col};transform-origin:0 50%"></div></div>')
    body = (f'<div style="position:absolute;left:0;right:0;top:500px;text-align:center"><div style="font:900 120px Montserrat;color:{GOLD};text-shadow:0 8px 30px rgba(0,0,0,.6)">{tot}</div>'
            f'<div style="font:900 38px Montserrat;letter-spacing:.12em;color:#fff">{b.get("sub", "A WHOLE CAREER OF YOUR PAY")}</div></div>'
            + row("ry", 790, "YOU", "#35e08a", "0 YEARS") + row("rh", 1010, "HAALAND", "#6cabdd", "0.0 WEEKS"))
    yd, hd = b.get("you_dur", max(1.2, th - ty - .2)), .6
    js = (f'tl.fromTo("#{P("ry")}", {{scaleX: 0}}, {{scaleX: 1, duration: {yd:.2f}, ease: "none"}}, {ty:.2f});' + _count(P, "ryt", ty, yd, b.get("years", 40), "yrs", "none")
          + f'tl.fromTo("#{P("rh")}", {{scaleX: 0}}, {{scaleX: 1, duration: {hd}, ease: "power3.out"}}, {th:.2f});' + _count(P, "rht", th, hd, b.get("weeks", 2.7), "wks", "power3.out")
          + shake(cx, th + hd, 14))
    return _scene2(cx, b, P, world(P, "night", stadium=True, pitch=False), body, js, [(ty, "riser"), (th, "whoosh"), (th + hd, "boom")])


def art_pc_comment(cx, b, P):
    """Comment box: a fan types `typed`; on w_reply our reply card pops (`reply`). Hearts float up throughout."""
    tt, tr = T(cx, b, "w_type", .2), T(cx, b, "w_reply", cx.dur * .55)
    typed = b["typed"]
    card = lambda cid, top, who, av, txt, extra="": (
        f'<div id="{P(cid)}" style="position:absolute;left:90px;right:90px;top:{top}px;padding:28px 32px;border-radius:28px;background:#fff;box-shadow:0 24px 60px rgba(0,0,0,.5);display:flex;gap:24px;align-items:flex-start">'
        f'<div style="flex:none;width:84px;height:84px;border-radius:50%;background:{av};font:900 40px Montserrat;color:#fff;text-align:center;line-height:84px">{who[1].upper()}</div>'
        f'<div style="flex:1"><div style="font:800 28px Montserrat;color:#6b7280">{who}</div><div style="font:900 50px Montserrat;color:#111;margin-top:6px">{txt}</div>{extra}</div></div>')
    body = (card("c1", b.get("c1_top", 560), b.get("who", "@you"), "#8e5bb5", f'<span id="{P("typ")}"></span><span id="{P("cur")}" style="color:#e8343a">|</span>')
            + (card("c2", b.get("c2_top", 840), "@doolian_dollars", GOLD, b["reply"], '<div style="font:800 26px Montserrat;color:#e8343a;margin-top:10px">❤ 2.4K · Reply</div>') if b.get("reply") else "")
            + "".join(f'<div id="{P(f"hz{k}")}" style="position:absolute;left:{120 + k * 170}px;top:1240px;font:60px serif;color:#ff4d6d">❤</div>' for k in range(5)))
    n = len(typed)
    js = (f'tl.fromTo("#{P("c1")}", {{y: 500, opacity: 0}}, {{y: 0, opacity: 1, duration: .35, ease: "power3.out"}}, 0);'
          f'(function(){{ const s = {typed!r}, o = {{v: 0}}, el = document.querySelector("#{P("typ")}"); tl.fromTo(o, {{v: 0}}, {{v: {n}, duration: {min(1.6, n * .07):.2f}, ease: "none", onUpdate: () => {{ el.textContent = s.slice(0, Math.round(o.v)); }} }}, {tt:.2f}); }})();'
          f'tl.to("#{P("cur")}", {{opacity: 0, duration: .25, yoyo: true, repeat: {max(1, int(cx.dur / .25))}, ease: "steps(1)"}}, 0);'
          + "".join(f'tl.fromTo("#{P(f"hz{k}")}", {{y: 0, opacity: 0}}, {{y: -170, opacity: 1, duration: 1.2, ease: "sine.out", repeat: {max(1, int(cx.dur / 1.2))}}}, {k * .25:.2f});' for k in range(5)))
    cues = [(0.0, "whoosh"), (tt, "pop")]
    if b.get("reply"):
        js += (f'tl.set("#{P("c2")}", {{opacity: 0}}, 0);tl.fromTo("#{P("c2")}", {{opacity: 0, scale: .6}}, {{opacity: 1, scale: 1, duration: .35, ease: "back.out(2)"}}, {tr:.2f});'
               + shake(cx, tr + .1, 8))
        cues.append((tr, "stamp"))
    return _scene2(cx, b, P, world(P, "night", stadium=True, pitch=False), body, js, cues)


def _pint(P, x, y):
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;width:260px;height:420px">'
            f'<div style="position:absolute;inset:0;clip-path:polygon(0 0,100% 0,88% 100%,12% 100%);background:rgba(255,255,255,.18);border-radius:10px"></div>'
            f'<div style="position:absolute;inset:0;clip-path:polygon(0 0,100% 0,88% 100%,12% 100%);overflow:hidden">'
            f'<div id="{P("beer")}" style="position:absolute;left:0;right:0;bottom:0;height:100%;background:linear-gradient(180deg,#f7f1e3 0 12%,#f0a92e 12%,#c97a12);transform-origin:50% 100%"></div></div>'
            + "".join(f'<div id="{P(f"bb{k}")}" style="position:absolute;left:{60 + k * 45}px;top:380px;width:14px;height:14px;border-radius:50%;background:rgba(255,255,255,.7)"></div>' for k in range(4))
            + '</div>')


def _pie(P, x, y):
    return (f'<div id="{P("pie")}" style="position:absolute;left:{x}px;top:{y}px;width:250px;height:150px">'
            f'<div style="position:absolute;left:0;right:0;bottom:0;height:90px;border-radius:0 0 40px 40px;background:#b8742f;border:6px solid #6e3f14"></div>'
            f'<div style="position:absolute;left:-10px;right:-10px;top:10px;height:80px;border-radius:50%;background:radial-gradient(circle at 40% 35%,#f2c46d,#c98a3a);border:6px solid #6e3f14"></div>'
            f'<div style="position:absolute;left:100px;top:30px;width:50px;height:12px;border-radius:6px;background:#6e3f14"></div></div>')


def art_pc_pint(cx, b, P):
    """A pint pours from frame 0 (pie lands on w_pie if pie=True); price tag; Haaland's stopwatch counts `secs` on w_go."""
    tg, run, secs = T(cx, b, "w_go", .4), b.get("run", 1.2), b["secs"]
    tp = T(cx, b, "w_pie", .3)
    body = (_pint(P, 110, 640)
            + (_pie(P, 110, 1120) if b.get("pie") else "")
            + f'<div id="{P("tag")}" style="position:absolute;left:470px;width:520px;top:600px;text-align:center"><div style="font:900 120px Montserrat;color:{GOLD};text-shadow:0 8px 30px rgba(0,0,0,.6)">{b["price"]}</div>'
              f'<div style="font:900 36px Montserrat;letter-spacing:.12em;color:#fff">{b.get("sub", "YOUR PINT")}</div></div>'
            + f'<div style="position:absolute;left:560px;top:850px;width:340px;height:340px">'
              f'<div style="position:absolute;left:135px;top:-34px;width:70px;height:48px;border-radius:10px;background:#c9ced8"></div>'
              f'<div style="position:absolute;inset:0;border-radius:50%;background:#f4f1ea;border:18px solid {INK};box-shadow:0 24px 60px rgba(0,0,0,.6)"></div>'
              f'<div id="{P("sh")}" style="position:absolute;left:165px;top:40px;width:10px;height:136px;border-radius:5px;background:#e8343a;transform-origin:5px 130px"></div>'
              f'<div style="position:absolute;left:150px;top:150px;width:40px;height:40px;border-radius:50%;background:{INK}"></div>'
              f'<div id="{P("sd")}" style="position:absolute;left:0;right:0;top:210px;text-align:center;font:900 56px Montserrat;color:{INK}">00:00</div></div>'
            + f'<div style="position:absolute;left:560px;width:340px;top:1210px;text-align:center;font:900 30px Montserrat;letter-spacing:.12em;color:#fff">HAALAND EARNS IT IN</div>')
    js = (f'tl.fromTo("#{P("beer")}", {{scaleY: .05}}, {{scaleY: 1, duration: {b.get("pour", 1.4)}, ease: "power1.out"}}, 0);'
          + "".join(f'tl.fromTo("#{P(f"bb{k}")}", {{y: 0, opacity: .8}}, {{y: -330, opacity: 0, duration: 1.1, ease: "sine.in", repeat: {max(1, int(cx.dur / 1.1))}}}, {.3 + k * .27:.2f});' for k in range(4))
          + f'tl.fromTo("#{P("tag")}", {{scale: 1.5, opacity: 0}}, {{scale: 1, opacity: 1, duration: .3, ease: "back.out(2)"}}, {b.get("t_tag", .1)});'
          f'tl.to("#{P("tag")}", {{y: -10, duration: .6, yoyo: true, repeat: {max(1, int(cx.dur / .6))}, ease: "sine.inOut"}}, .5);'
          f'tl.fromTo("#{P("sh")}", {{rotation: 0}}, {{rotation: {secs * 6}, duration: {run}, ease: "none"}}, {tg:.2f});'
          + _count(P, "sd", tg, run, secs, "ms", "none") + shake(cx, tg + run, 10))
    cues = [(0.0, "whoosh"), (tg, "riser"), (tg + run, "boom")]
    if b.get("pie"):
        js += f'tl.fromTo("#{P("pie")}", {{y: -900, rotation: -30}}, {{y: 0, rotation: 0, duration: .45, ease: "bounce.out"}}, {tp:.2f});'
        cues.append((tp + .35, "thud"))
    return _scene2(cx, b, P, world(P, "night", stadium=True, pitch=False), body, js, cues)


for _n in ("art_pc_ticker", "art_pc_timeline", "art_pc_career", "art_pc_comment", "art_pc_pint"):
    globals()[_n] = _kit_wrap(globals()[_n])
