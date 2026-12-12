"""'What if you earned what a footballer earns?' kit: one consistent world with a game-style scoreboard (HUD).

The HUD's left cell is a live counter of what the player has earned since the video started (story['rate'] £ per
second, measured on the global clock, so it keeps running across cuts). Unlock scenes drop an item on a pedestal,
spin a 'time to earn it' clock and stamp it PAID.
"""
from football import _q, T


def _world(P, pal, night=False):
    return (f'<div id="{P("w")}" style="position:absolute;inset:0;background:radial-gradient(120% 70% at 50% 40%,{pal["bg1"]},{pal["bg2"]} 75%)">'
            '<div style="position:absolute;inset:0;background:repeating-linear-gradient(90deg,rgba(255,255,255,.035) 0 2px,rgba(0,0,0,0) 2px 120px),'
            'repeating-linear-gradient(0deg,rgba(255,255,255,.035) 0 2px,rgba(0,0,0,0) 2px 120px)"></div>'
            f'<div style="position:absolute;left:190px;top:960px;width:700px;height:120px;border-radius:50%;'
            f'background:radial-gradient(closest-side,rgba(255,255,255,.28),rgba(255,255,255,0))"></div>'
            f'<div style="position:absolute;left:340px;top:-200px;width:400px;height:1250px;'
            f'background:linear-gradient(180deg,rgba(255,255,255,.10),rgba(255,255,255,0) 85%);clip-path:polygon(40% 0,60% 0,100% 100%,0 100%)"></div></div>')


def _live(cx, sel, rate, decimals=2):
    """Counter showing rate * global time, running over this scene."""
    v0, v1 = rate * cx.start, rate * (cx.start + cx.dur)
    return (f'(function(){{ const o = {{v: {v0:.4f}}}, el = document.querySelector({sel}); el.textContent = "£" + ({v0:.4f}).toFixed({decimals}); '
            f'tl.fromTo(o, {{v: {v0:.4f}}}, {{v: {v1:.4f}, duration: {cx.dur:.3f}, ease: "none", '
            f'onUpdate: () => {{ el.textContent = "£" + o.v.toFixed({decimals}); }} }}, 0); }})();')


def hud(cx, b, P):
    pal, st = cx.pal, cx.story
    rank = b.get("rank", "—")
    html = (f'<div style="position:absolute;left:70px;top:330px;width:940px;height:150px;border-radius:26px;background:rgba(6,12,24,.82);'
            f'border:3px solid rgba(255,255,255,.16);box-shadow:0 20px 50px rgba(0,0,0,.45);display:flex">'
            f'<div style="flex:1.1;padding:22px 34px;border-right:2px solid rgba(255,255,255,.12)">'
            f'<div style="font:800 24px Montserrat;letter-spacing:.16em;color:rgba(255,255,255,.6)">{st.get("hud_left", "HAALAND HAS EARNED")}</div>'
            f'<div id="{P("hl")}" style="font:400 84px \'League Gothic\';line-height:1;color:{pal["hi"]};margin-top:6px">£0.00</div></div>'
            f'<div style="flex:1;padding:22px 34px">'
            f'<div style="font:800 24px Montserrat;letter-spacing:.16em;color:rgba(255,255,255,.6)">YOU UNLOCKED</div>'
            f'<div id="{P("hr")}" style="font:400 84px \'League Gothic\';line-height:1;color:{pal["good"]};margin-top:6px;white-space:nowrap">{rank}</div></div></div>')
    js = _live(cx, _q(P, "hl"), st["rate"])
    if b.get("rank"):
        js += (f'tl.set({_q(P, "hr")}, {{opacity: 0}}, 0);tl.fromTo({_q(P, "hr")}, {{opacity: 0, scale: 1.6}}, '
               f'{{opacity: 1, scale: 1, duration: .3, ease: "back.out(2)"}}, {b.get("_tp", .5):.2f});')
    return html, js


# ------------------------------------------------------------------ live earnings counter (hook / outro beat)
def art_earned(cx, b, P):
    pal = cx.pal
    out = [_world(P, pal),
           f'<div id="{P("top")}" style="position:absolute;left:0;right:0;top:470px;text-align:center;font:800 46px Montserrat;letter-spacing:.14em;color:#fff">{b.get("top", "HAALAND HAS EARNED")}</div>',
           f'<div id="{P("n")}" style="position:absolute;left:0;right:0;top:540px;text-align:center;font:400 380px \'League Gothic\';line-height:1;'
           f'color:{pal["hi"]};text-shadow:0 0 80px {pal["acc"]}">£0.00</div>',
           f'<div id="{P("bot")}" style="position:absolute;left:0;right:0;top:930px;text-align:center"><span class="chip" style="font-size:40px;white-space:nowrap">{b.get("bot", "SINCE YOU STARTED WATCHING")}</span></div>']
    js = [_live(cx, _q(P, "n"), cx.story["rate"]),
          f'tl.fromTo({_q(P, "n")}, {{scale: 1}}, {{scale: 1.08, duration: {cx.dur:.2f}, ease: "none"}}, 0);',
          f'tl.set({_q(P, "bot")}, {{opacity: 0}}, 0);tl.fromTo({_q(P, "bot")}, {{opacity: 0, y: 30}}, {{opacity: 1, y: 0, duration: .35, ease: "expo.out"}}, {T(cx, b, "w_bot", .5):.2f});']
    if b.get("hud"):
        h, hj = hud(cx, b, P); out.append(h); js.append(hj)
    return "".join(out), "".join(js), [(0.05, "coin")]


# ------------------------------------------------------------------ big figure
def art_figure(cx, b, P):
    """Big number with a label; optional night mode on a word (moon + darker world). b: value, label, pill, w_pill, w_night."""
    pal = cx.pal
    out = [_world(P, pal)]
    tn = T(cx, b, "w_night", None) if b.get("w_night") else None
    if tn is not None:
        out.append(f'<div id="{P("night")}" style="position:absolute;inset:0;background:linear-gradient(180deg,#02040c,#0a1430);opacity:0">'
                   + "".join(f'<div style="position:absolute;left:{x}px;top:{y}px;width:6px;height:6px;border-radius:50%;background:#fff;opacity:.7"></div>'
                             for x, y in ((120, 520), (300, 610), (880, 540), (760, 700), (200, 1050), (930, 980), (520, 1120), (640, 470)))
                   + '<div style="position:absolute;left:760px;top:430px;width:170px;height:170px;border-radius:50%;background:#f1f4ff;'
                     'box-shadow:0 0 80px rgba(220,230,255,.6),inset -40px -10px 0 0 #c9d3ee"></div></div>')
    out.append(f'<div id="{P("v")}" style="position:absolute;left:0;right:0;top:{b.get("y", 560)}px;text-align:center;font:400 {b.get("size", 300)}px \'League Gothic\';'
               f'line-height:1;color:#fff;text-shadow:0 0 70px {pal["acc"]}">{b["value"]}</div>')
    out.append(f'<div id="{P("l")}" style="position:absolute;left:0;right:0;top:{b.get("y", 560) + b.get("size", 300) + 10}px;text-align:center;'
               f'font:800 56px Montserrat;letter-spacing:.16em;color:{pal["hi"]}">{b.get("label", "")}</div>')
    js = [f'tl.fromTo({_q(P, "v")}, {{opacity: 0, scale: 1.5, filter: "blur(14px)"}}, {{opacity: 1, scale: 1, filter: "blur(0px)", duration: .35, ease: "expo.out"}}, {T(cx, b, "w_value", .05):.2f});',
          f'tl.fromTo({_q(P, "v")}, {{y: 0}}, {{y: -20, duration: {cx.dur:.2f}, ease: "none"}}, 0);',
          f'tl.set({_q(P, "l")}, {{opacity: 0}}, 0);tl.to({_q(P, "l")}, {{opacity: 1, duration: .3}}, {T(cx, b, "w_label", .35):.2f});']
    cues = [(T(cx, b, "w_value", .05), "boom")]
    if b.get("pill"):
        out.append(f'<div id="{P("p")}" style="position:absolute;left:0;right:0;top:{b.get("pill_y", 1050)}px;text-align:center"><span class="chip" style="font-size:54px">{b["pill"]}</span></div>')
        tp = T(cx, b, "w_pill", cx.dur * .6)
        js.append(f'tl.set({_q(P, "p")}, {{opacity: 0}}, 0);tl.fromTo({_q(P, "p")}, {{opacity: 0, scale: .5}}, {{opacity: 1, scale: 1, duration: .3, ease: "back.out(2)"}}, {tp:.2f});')
        cues.append((tp, "pop"))
    if tn is not None:
        js.append(f'tl.to({_q(P, "night")}, {{opacity: 1, duration: .5, ease: "power2.out"}}, {tn - .1:.2f});')
    if b.get("hud", True):
        h, hj = hud(cx, b, P); out.append(h); js.append(hj)
    return "".join(out), "".join(js), cues


# ------------------------------------------------------------------ items
def _item_svg(kind):
    if kind == "coffee":
        return ('<svg width="270" height="360" viewBox="0 -40 300 440"><path d="M60 110 L240 110 L215 380 L85 380 Z" fill="#f4f1ea"/>'
                '<path d="M70 190 L230 190 L222 280 L78 280 Z" fill="#8a5a3c"/><rect x="40" y="80" width="220" height="40" rx="14" fill="#fff"/>'
                '<rect x="70" y="60" width="160" height="30" rx="10" fill="#e7e2d8"/>'
                '<path d="M120 40 C100 10 140 0 120 -30 M160 40 C140 10 180 0 160 -30" stroke="rgba(255,255,255,.6)" stroke-width="8" fill="none" stroke-linecap="round"/></svg>')
    if kind == "phone":
        return ('<svg width="226" height="400" viewBox="0 0 260 460"><rect x="10" y="10" width="240" height="440" rx="44" fill="#16181d" stroke="#9aa3b5" stroke-width="6"/>'
                '<rect x="26" y="26" width="208" height="408" rx="32" fill="url(#pg)"/><rect x="95" y="38" width="70" height="20" rx="10" fill="#16181d"/>'
                '<defs><linearGradient id="pg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#6cabdd"/><stop offset="1" stop-color="#7a3cff"/></linearGradient></defs></svg>')
    if kind == "car":
        return ('<svg width="620" height="300" viewBox="0 0 620 300"><path d="M30 200 L60 140 Q80 120 130 118 L200 70 Q230 50 290 50 L400 50 Q450 50 490 90 L540 120 Q590 128 600 160 L600 205 Q600 220 585 220 L40 220 Q28 220 30 200 Z" fill="#e8343a"/>'
                '<path d="M215 82 Q235 66 290 66 L330 66 L330 118 L170 118 Z" fill="#bfe4ff"/><path d="M345 66 L400 66 Q440 66 470 98 L478 118 L345 118 Z" fill="#bfe4ff"/>'
                '<circle cx="150" cy="222" r="52" fill="#16181d"/><circle cx="150" cy="222" r="24" fill="#c9ced8"/><circle cx="480" cy="222" r="52" fill="#16181d"/><circle cx="480" cy="222" r="24" fill="#c9ced8"/>'
                '<rect x="560" y="150" width="30" height="16" rx="6" fill="#fff6c9"/></svg>')
    if kind == "payslip":
        lines = "".join(f'<rect x="50" y="{y}" width="{w}" height="14" rx="7" fill="#d8d3c8"/>' for y, w in ((150, 220), (185, 260), (220, 180), (290, 240), (325, 200)))
        return ('<svg width="330" height="400" viewBox="0 0 380 460"><rect x="10" y="10" width="360" height="440" rx="14" fill="#f7f5ef"/>'
                '<rect x="10" y="10" width="360" height="90" rx="14" fill="#2f6f4e"/><text x="190" y="70" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="40" fill="#fff">PAYSLIP</text>'
                f'{lines}<text x="190" y="410" text-anchor="middle" font-family="League Gothic" font-size="64" fill="#16181d">ONE FULL YEAR</text></svg>')
    if kind == "house":
        return ('<svg width="452" height="400" viewBox="0 0 520 460"><path d="M260 20 L500 210 L460 210 L460 440 L60 440 L60 210 L20 210 Z" fill="#f4f1ea"/>'
                '<path d="M260 20 L500 210 L460 210 L260 60 L60 210 L20 210 Z" fill="#b8473c"/><rect x="215" y="300" width="90" height="140" rx="8" fill="#2f4f7a"/>'
                '<rect x="100" y="250" width="80" height="80" rx="6" fill="#bfe4ff"/><rect x="340" y="250" width="80" height="80" rx="6" fill="#bfe4ff"/>'
                '<rect x="370" y="70" width="44" height="90" fill="#8a3a32"/></svg>')
    return ""


def art_unlock(cx, b, P):
    """An item drops onto the pedestal; price tag; the 'time to earn it' clock spins to secs; PAID stamp.
    b: item (coffee|phone|car|payslip|house), price, secs, time_label (shown instead of the clock when given), w_time, w_paid, rank."""
    pal = cx.pal
    tt = T(cx, b, "w_time", cx.dur * .45)
    tp = T(cx, b, "w_paid", min(tt + .45, cx.dur - .3))
    out = [_world(P, pal),
           f'<div id="{P("price")}" style="position:absolute;left:0;right:0;top:498px;text-align:center">'
           f'<span style="display:inline-block;padding:10px 34px 2px;border-radius:16px;background:#fff;color:#0b1f3a;font:400 96px \'League Gothic\';'
           f'box-shadow:0 14px 40px rgba(0,0,0,.4)">{b["price"]}</span></div>',
           f'<div id="{P("it")}" style="position:absolute;left:0;right:0;top:{b.get("item_y", 630)}px;height:400px;display:flex;align-items:flex-end;justify-content:center">{_item_svg(b["item"])}</div>',
           f'<div id="{P("clk")}" style="position:absolute;left:0;right:0;top:1080px;text-align:center">'
           f'<div style="font:800 30px Montserrat;letter-spacing:.2em;color:rgba(255,255,255,.65)">TIME TO EARN IT</div>'
           f'<div id="{P("ct")}" style="font:400 130px \'League Gothic\';line-height:1;color:#fff">00:00:00</div></div>',
           f'<div id="{P("paid")}" style="position:absolute;left:0;right:0;top:700px;text-align:center">'
           f'<span class="stamp" style="position:static;display:inline-block;font-size:130px;border-color:{pal["good"]};color:{pal["good"]}">PAID</span></div>']
    secs = b["secs"]
    js = [f'tl.fromTo({_q(P, "it")}, {{y: -900, rotation: -8}}, {{y: 0, rotation: 0, duration: .5, ease: "bounce.out"}}, 0.03);',
          f'tl.fromTo({_q(P, "price")}, {{opacity: 0, scale: .4}}, {{opacity: 1, scale: 1, duration: .3, ease: "back.out(2)"}}, .25);',
          f'tl.fromTo({_q(P, "it")}, {{scale: 1}}, {{scale: 1.06, duration: {cx.dur:.2f}, ease: "none"}}, .5);',
          f'(function(){{ const o = {{v: 0}}, el = document.querySelector({_q(P, "ct")}); '
          f'const f = (s) => {{ s = Math.round(s); if (s >= 86400) {{ const d = Math.floor(s / 86400), h = Math.floor((s % 86400) / 3600); return d + " DAYS " + h + " HRS"; }} '
          f'const p = (n) => String(n).padStart(2, "0"); return p(Math.floor(s / 3600)) + ":" + p(Math.floor((s % 3600) / 60)) + ":" + p(s % 60); }}; '
          f'el.textContent = f(0); tl.fromTo(o, {{v: 0}}, {{v: {secs}, duration: {max(tt - .3, .4):.2f}, ease: "power3.in", '
          f'onUpdate: () => {{ el.textContent = f(o.v); }} }}, .3); }})();',
          f'tl.fromTo({_q(P, "ct")}, {{scale: 1.25, color: "{pal["good"]}"}}, {{scale: 1, color: "#ffffff", duration: .35, ease: "expo.out", immediateRender: false}}, {tt:.2f});',
          f'tl.set({_q(P, "paid")}, {{opacity: 0}}, 0);tl.fromTo({_q(P, "paid")}, {{opacity: 0, scale: 2.2, rotation: -16}}, '
          f'{{opacity: 1, scale: 1, rotation: -8, duration: .22, ease: "power4.in"}}, {tp:.2f});']
    h, hj = hud(cx, dict(b, _tp=tp + .1), P)
    out.append(h); js.append(hj)
    return "".join(out), "".join(js), [(0.05, "whoosh"), (.45, "thud"), (tt, "pop"), (tp + .2, "stamp")]
