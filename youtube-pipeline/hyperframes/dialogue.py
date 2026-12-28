"""Dialogue kit: 'I'm buying a football club' style two-hander.

Two cartoon busts (THE FAN in a scarf, THE ACCOUNTANT in a suit) with expressions, blinking and a mouth that
flaps on every spoken word, plus a glass 'money jar' that drains cost by cost with a LEFT counter.
"""
from scenes import shake
from paycheck import GOLD, world
from paycheck2 import T, _scene2

SKIN_F, SKIN_A = "#f3c9a2", "#e2b088"
INK = "#1b1b22"
RED, GREEN, BLUE, PURPLE, ORANGE = "#e8343a", "#2fae66", "#3d7be0", "#8a55d6", "#f08a24"


# ------------------------------------------------------------------ faces
def _eyes(expr, iris="#3b2a1c"):
    L, R = 152, 248
    if expr == "shock":
        return (f'<ellipse cx="{L}" cy="172" rx="30" ry="36" fill="#fff" stroke="{INK}" stroke-width="5"/><ellipse cx="{R}" cy="172" rx="30" ry="36" fill="#fff" stroke="{INK}" stroke-width="5"/>'
                f'<circle cx="{L}" cy="174" r="9" fill="{INK}"/><circle cx="{R}" cy="174" r="9" fill="{INK}"/>')
    base = (f'<ellipse cx="{L}" cy="172" rx="25" ry="29" fill="#fff" stroke="{INK}" stroke-width="5"/><ellipse cx="{R}" cy="172" rx="25" ry="29" fill="#fff" stroke="{INK}" stroke-width="5"/>'
            f'<circle cx="{L + 3}" cy="{178 if expr == "sad" else 174}" r="13" fill="{iris}"/><circle cx="{R - 3}" cy="{178 if expr == "sad" else 174}" r="13" fill="{iris}"/>'
            f'<circle cx="{L + 7}" cy="{170 if expr == "sad" else 166}" r="4" fill="#fff"/><circle cx="{R + 1}" cy="{170 if expr == "sad" else 166}" r="4" fill="#fff"/>')
    if expr == "smug":
        base += (f'<path d="M{L - 28} 168 Q{L} 150 {L + 28} 168 L{L + 28} 140 L{L - 28} 140 Z" fill="{{SK}}" stroke="none"/>'
                 f'<path d="M{L - 27} 168 L{L + 27} 168" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>'
                 f'<path d="M{R - 28} 168 Q{R} 150 {R + 28} 168 L{R + 28} 140 L{R - 28} 140 Z" fill="{{SK}}" stroke="none"/>'
                 f'<path d="M{R - 27} 168 L{R + 27} 168" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>')
    return base


def _brows(expr, col):
    if expr == "shock":
        return (f'<path d="M122 118 Q152 98 180 114" stroke="{col}" stroke-width="10" fill="none" stroke-linecap="round"/>'
                f'<path d="M220 114 Q248 98 278 118" stroke="{col}" stroke-width="10" fill="none" stroke-linecap="round"/>')
    if expr == "sad":
        return (f'<path d="M126 136 Q150 124 178 122" stroke="{col}" stroke-width="10" fill="none" stroke-linecap="round"/>'
                f'<path d="M222 122 Q250 124 274 136" stroke="{col}" stroke-width="10" fill="none" stroke-linecap="round"/>')
    if expr == "smug":
        return (f'<path d="M126 130 Q152 120 180 130" stroke="{col}" stroke-width="10" fill="none" stroke-linecap="round"/>'
                f'<path d="M220 124 Q248 110 276 122" stroke="{col}" stroke-width="10" fill="none" stroke-linecap="round"/>')
    if expr == "deadpan":
        return (f'<path d="M126 134 L180 134" stroke="{col}" stroke-width="10" fill="none" stroke-linecap="round"/>'
                f'<path d="M220 134 L276 134" stroke="{col}" stroke-width="10" fill="none" stroke-linecap="round"/>')
    return (f'<path d="M126 128 Q152 114 180 124" stroke="{col}" stroke-width="10" fill="none" stroke-linecap="round"/>'
            f'<path d="M220 124 Q248 114 274 128" stroke="{col}" stroke-width="10" fill="none" stroke-linecap="round"/>')


def _mouth(expr):
    """(closed, open) mouth for an expression."""
    o = lambda w, h, y=252: (f'<ellipse cx="200" cy="{y}" rx="{w}" ry="{h}" fill="#5a1620" stroke="{INK}" stroke-width="5"/>'
                             f'<ellipse cx="200" cy="{y + h * .5:.0f}" rx="{w * .6:.0f}" ry="{h * .35:.0f}" fill="#e0606e"/>')
    if expr == "shock":
        return o(22, 28, 256), o(28, 36, 258)
    if expr == "sad":
        return f'<path d="M170 262 Q200 240 230 262" stroke="{INK}" stroke-width="6" fill="none" stroke-linecap="round"/>', o(20, 14, 256)
    if expr == "deadpan":
        return f'<path d="M172 254 L228 254" stroke="{INK}" stroke-width="6" fill="none" stroke-linecap="round"/>', o(22, 12, 254)
    if expr == "smug":
        return f'<path d="M168 248 Q206 270 236 240" stroke="{INK}" stroke-width="6" fill="none" stroke-linecap="round"/>', \
            '<path d="M166 244 Q200 292 236 240 Z" fill="#5a1620" stroke="#1b1b22" stroke-width="5"/><path d="M182 262 Q200 280 222 258 Z" fill="#e0606e"/>'
    # happy
    return f'<path d="M160 240 Q200 282 240 240" stroke="{INK}" stroke-width="6" fill="none" stroke-linecap="round"/>', \
        '<path d="M158 238 Q200 300 242 238 Z" fill="#5a1620" stroke="#1b1b22" stroke-width="5"/><path d="M176 264 Q200 290 224 262 Z" fill="#e0606e"/><path d="M164 240 L236 240 L232 250 L168 250 Z" fill="#fff"/>'


def _face(P, sid, expr, skin, brow_col, extra=""):
    closed, opened = _mouth(expr)
    return (f'<g id="{P(sid + "e")}" style="transform-origin:200px 172px">{_eyes(expr).replace("{SK}", skin)}</g>{_brows(expr, brow_col)}{extra}'
            f'<g id="{P(sid + "mc")}">{closed}</g><g id="{P(sid + "mo")}" opacity="0">{opened}</g>')


def fan(P, expr, sid="fn"):
    """Young fan: messy ginger-brown hair, freckles, red home shirt, red/white bar scarf."""
    scarf = "".join(f'<rect x="{x}" y="318" width="22" height="40" fill="{"#fff" if i % 2 else RED}"/>' for i, x in enumerate(range(100, 300, 22)))
    tail = "".join(f'<rect x="232" y="{y}" width="46" height="20" fill="{"#fff" if i % 2 else RED}"/>' for i, y in enumerate(range(352, 452, 20)))
    face = _face(P, sid, expr, SKIN_F, "#7a3d1c",
                 '<g fill="#d9876a" opacity=".7"><circle cx="128" cy="214" r="4"/><circle cx="140" cy="222" r="4"/><circle cx="122" cy="226" r="4"/>'
                 '<circle cx="272" cy="214" r="4"/><circle cx="260" cy="222" r="4"/><circle cx="278" cy="226" r="4"/></g>'
                 '<path d="M196 196 Q188 222 200 226" stroke="#b9805c" stroke-width="5" fill="none" stroke-linecap="round"/>')
    return (f'<svg viewBox="0 0 400 460" width="100%" height="100%" overflow="visible">'
            f'<path d="M40 460 Q48 352 140 330 L260 330 Q352 352 360 460 Z" fill="#c8202f" stroke="{INK}" stroke-width="6"/>'
            f'<path d="M176 330 L200 372 L224 330" fill="#fff" stroke="{INK}" stroke-width="5"/>'
            f'<rect x="172" y="282" width="56" height="52" fill="{SKIN_F}" stroke="{INK}" stroke-width="5"/>'
            f'<g stroke="{INK}" stroke-width="5">{scarf}</g><rect x="100" y="318" width="198" height="40" fill="none" stroke="{INK}" stroke-width="5" rx="6"/>'
            f'<g stroke="{INK}" stroke-width="4">{tail}</g>'
            f'<circle cx="92" cy="186" r="24" fill="{SKIN_F}" stroke="{INK}" stroke-width="5"/><circle cx="308" cy="186" r="24" fill="{SKIN_F}" stroke="{INK}" stroke-width="5"/>'
            f'<ellipse cx="200" cy="178" rx="108" ry="122" fill="{SKIN_F}" stroke="{INK}" stroke-width="6"/>'
            f'<path d="M92 160 Q78 60 160 46 Q190 18 236 40 Q300 36 314 110 Q320 140 306 160 Q296 104 250 96 Q262 120 232 116 Q214 92 178 100 Q160 120 132 110 Q108 124 92 160 Z" '
            f'fill="#a4532a" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
            f'{face}</svg>')


def accountant(P, expr, sid="ac"):
    """Club accountant: navy suit, red tie, round glasses, grey side-parted hair, short grey beard."""
    face = _face(P, sid, expr, SKIN_A, "#5c5c5c",
                 f'<g fill="none" stroke="{INK}" stroke-width="6"><circle cx="152" cy="172" r="40"/><circle cx="248" cy="172" r="40"/><path d="M192 170 L208 170"/>'
                 f'<path d="M112 166 L96 158"/><path d="M288 166 L304 158"/></g>'
                 '<path d="M196 196 Q186 222 200 226" stroke="#a87250" stroke-width="5" fill="none" stroke-linecap="round"/>')
    beard = (f'<path d="M98 196 Q100 286 200 302 Q300 286 302 196 Q290 250 250 262 Q200 236 150 262 Q110 250 98 196 Z" fill="#8d8d8d" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>')
    return (f'<svg viewBox="0 0 400 460" width="100%" height="100%" overflow="visible">'
            f'<path d="M34 460 Q44 350 140 326 L260 326 Q356 350 366 460 Z" fill="#1d2a48" stroke="{INK}" stroke-width="6"/>'
            f'<path d="M150 326 L200 420 L250 326 Z" fill="#fff" stroke="{INK}" stroke-width="5"/>'
            f'<path d="M190 340 L210 340 L218 400 L200 424 L182 400 Z" fill="#c8202f" stroke="{INK}" stroke-width="4"/>'
            f'<path d="M140 326 L200 440 L120 420 Z M260 326 L200 440 L280 420 Z" fill="#26365c" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
            f'<rect x="270" y="392" width="44" height="10" rx="3" fill="#fff"/>'
            f'<rect x="172" y="280" width="56" height="50" fill="{SKIN_A}" stroke="{INK}" stroke-width="5"/>'
            f'<circle cx="92" cy="186" r="24" fill="{SKIN_A}" stroke="{INK}" stroke-width="5"/><circle cx="308" cy="186" r="24" fill="{SKIN_A}" stroke="{INK}" stroke-width="5"/>'
            f'<ellipse cx="200" cy="178" rx="108" ry="122" fill="{SKIN_A}" stroke="{INK}" stroke-width="6"/>'
            f'{beard}'
            f'<path d="M94 156 Q86 70 170 52 Q250 40 296 86 Q316 116 306 156 Q300 112 262 98 Q190 104 150 86 Q118 110 94 156 Z" fill="#9a9a9a" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
            f'{face}</svg>')


# ------------------------------------------------------------------ rooms
def office(P):
    shelves = '<svg style="position:absolute;left:0;top:0" width="400" height="900">' + "".join(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="{c}" stroke="#0e1220" stroke-width="3"/>'
                      for y in (566, 726) for x, w, h, c in ((70, 34, 110, "#2c5aa0"), (106, 30, 100, "#c8202f"), (138, 38, 112, "#2f8f5b"),
                                                            (178, 30, 96, "#d6a13a"), (210, 34, 108, "#2c5aa0"), (248, 28, 100, "#7a4bb8"))) + '</svg>'
    chart = ('<div style="position:absolute;left:640px;top:520px;width:340px;height:250px;background:#f1ede2;border:10px solid #3a2c22;border-radius:6px">'
             '<svg viewBox="0 0 320 230" width="100%" height="100%"><path d="M20 40 L90 80 L150 70 L210 140 L290 200" stroke="#c8202f" stroke-width="10" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
             '<path d="M270 186 L292 202 L266 210" stroke="#c8202f" stroke-width="10" fill="none" stroke-linecap="round"/>'
             '<text x="20" y="30" font-family="Montserrat" font-weight="900" font-size="22" fill="#3a2c22">PROFIT</text></svg></div>')
    return (f'<div style="position:absolute;inset:-60px;background:linear-gradient(180deg,#232a3d 0%,#2e364d 60%,#1b2030 100%)"></div>'
            f'<div style="position:absolute;left:-60px;right:-60px;top:400px;height:12px;background:#3a2c22"></div>'
            f'<div style="position:absolute;left:50px;top:530px;width:260px;height:340px;background:#3a2c22;border-radius:6px"></div>'
            f'<div style="position:absolute;left:50px;top:680px;width:260px;height:14px;background:#2a1f18"></div>'
            f'{shelves}{chart}'
            f'<div style="position:absolute;left:290px;top:390px;width:500px;height:500px;border-radius:50%;background:radial-gradient(circle,rgba(255,236,190,.22),rgba(0,0,0,0) 65%)"></div>')


def spot(P):
    return ('<div style="position:absolute;inset:-60px;background:radial-gradient(70% 50% at 50% 40%,#2b3247 0%,#12151f 70%,#0a0c12 100%)"></div>'
            '<div style="position:absolute;left:-60px;right:-60px;top:1330px;bottom:-60px;background:linear-gradient(180deg,#151a28,#0a0c12)"></div>'
            '<div style="position:absolute;left:140px;top:1250px;width:800px;height:90px;border-radius:50%;background:radial-gradient(closest-side,rgba(0,0,0,.55),rgba(0,0,0,0))"></div>')


def terrace(P):
    return world(P, "night")


def _bust(cx, P, who, expr, expr2=None, w2=None, talk=True):
    """The talking bust with mouth flaps on the beat's spoken words, blinks, and an optional expression switch."""
    draw = fan if who == "fan" else accountant
    sid = "fn" if who == "fan" else "ac"
    js, svg = [], f'<div id="{P("f1")}" style="position:absolute;inset:0">{draw(P, expr, sid)}</div>'
    sids = [sid]
    t2 = None
    if expr2:
        t2 = T(cx, {"w": w2}, "w", cx.dur * .5)
        svg += f'<div id="{P("f2")}" style="position:absolute;inset:0;opacity:0">{draw(P, expr2, sid + "2")}</div>'
        js.append(f'tl.set("#{P("f1")}", {{opacity: 0}}, {t2:.2f});tl.set("#{P("f2")}", {{opacity: 1}}, {t2:.2f});'
                  f'tl.fromTo("#{P("f2")}", {{scale: 1.06}}, {{scale: 1, duration: .25, ease: "back.out(3)"}}, {t2:.2f});')
        sids.append(sid + "2")
    times = list(cx.times) if talk else []
    for i, t in enumerate(times):
        end = min(t + .14, (times[i + 1] - .03) if i + 1 < len(times) else t + .16)
        if end - t < .05: continue
        for s in sids:
            js.append(f'tl.set("#{P(s + "mo")}", {{opacity: 1}}, {t:.2f});tl.set("#{P(s + "mo")}", {{opacity: 0}}, {end:.2f});')
    for tb in [x for x in (.9, 2.7, 4.6, 6.4) if x < cx.dur - .2]:
        for s in sids:
            js.append(f'tl.to("#{P(s + "e")}", {{scaleY: .1, duration: .06}}, {tb:.2f});tl.to("#{P(s + "e")}", {{scaleY: 1, duration: .08}}, {tb + .08:.2f});')
    js.append(f'tl.to("#{P("bust")}", {{y: -10, rotation: {1.2 if who == "fan" else -1}, duration: {max(cx.dur / 2, .4):.2f}, ease: "sine.inOut", yoyo: true, repeat: 1}}, 0);')
    html = (f'<div id="{P("bw")}" style="position:absolute;left:220px;top:540px;width:640px;height:736px">'
            f'<div id="{P("bust")}" style="position:absolute;inset:0;transform-origin:50% 90%">{svg}</div></div>')
    return html, "".join(js)


def art_dl_talk(cx, b, P):
    """A character talking. b: who=fan|acc, expr, expr2+w2 (switch), tag (top chip), tag_col, tag_w (when the chip lands), money (gold £ sparkles)."""
    who = b.get("who", "fan")
    bust, js = _bust(cx, P, who, b.get("expr", "happy"), b.get("expr2"), b.get("w2"), b.get("talk", True))
    out, cues = [bust], []
    js = [js, f'tl.fromTo("#{P("bw")}", {{y: 40, scale: .96}}, {{y: 0, scale: 1, duration: .25, ease: "expo.out"}}, 0);']
    if b.get("tag"):
        tw = T(cx, b, "tag_w", 0.0)
        col, fg = b.get("tag_col", GOLD), b.get("tag_fg", "#1a1208")
        out.append(f'<div id="{P("tag")}" style="position:absolute;left:0;right:0;top:{b.get("tag_top", 400)}px;text-align:center"><span style="display:inline-block;padding:12px 34px;border-radius:20px;'
                   f'background:{col};color:{fg};font:900 {b.get("tag_size", 62)}px Montserrat;white-space:nowrap;box-shadow:0 14px 40px rgba(0,0,0,.55);transform:rotate(-2deg)">{b["tag"]}</span></div>')
        js.append(f'tl.set("#{P("tag")}", {{opacity: 0}}, 0);tl.fromTo("#{P("tag")}", {{opacity: 0, scale: 1.6}}, {{opacity: 1, scale: 1, duration: .26, ease: "back.out(2)"}}, {tw:.2f});')
        cues.append((tw, b.get("tag_sfx", "pop")))
        if b.get("tag_shake"): js.append(shake(cx, tw + .05, 14))
    if b.get("money"):
        for i, (x, y, s, r) in enumerate(((180, 560, 80, -12), (880, 600, 90, 10), (240, 760, 60, 8), (840, 800, 64, -8))):
            mid = P(f"m{i}")
            out.append(f'<div id="{mid}" style="position:absolute;left:{x - s // 2}px;top:{y}px;font:900 {s}px Montserrat;color:{GOLD};'
                       f'text-shadow:0 0 26px rgba(232,178,90,.8);transform:rotate({r}deg)">£</div>')
            js.append(f'tl.fromTo("#{mid}", {{opacity: 0, scale: 0}}, {{opacity: 1, scale: 1, duration: .3, ease: "back.out(2.4)"}}, {.1 + i * .08:.2f});'
                      f'tl.to("#{mid}", {{y: -24, duration: .8, ease: "sine.inOut", yoyo: true, repeat: {max(1, int(cx.dur / .8))}}}, {.4 + i * .08:.2f});')
        cues.append((0.1, "coin"))
    room = office(P) if who == "acc" else terrace(P)
    return _scene2(cx, b, P, room, "".join(out), "".join(js), cues)


# ------------------------------------------------------------------ the money jar
def _left_txt(p):
    if p < 0: return f"−{-p}p"
    return f"£{p / 100:.2f}" if p >= 100 else f"{p}p"


def art_dl_drain(cx, b, P):
    """Glass jar of club money draining cost by cost.
    b: frm, to (pence left before/after), w (drain word), costs=[(label, sub, pence_text, colour)] shown so far (last one is new unless static),
       title (under jar), note, static (no drain this beat), stamp=(text, word)."""
    frm, to = b["frm"], b.get("to", b["frm"])
    tw = T(cx, b, "w", .4)
    top, hgt, left, wid = 560, 600, 130, 340
    full = b.get("full", 100)
    lvl = lambda p: max(p, 0) / full * (hgt - 40)
    pint = b.get("pint")
    if pint:
        left, wid = 110, 380
    shape = ("border:none;clip-path:polygon(0 0,100% 0,86% 100%,14% 100%);background:rgba(255,255,255,.10)" if pint else
             "border:10px solid rgba(220,235,255,.85);border-top:none;border-radius:0 0 46px 46px;background:rgba(255,255,255,.06)")
    jar = (f'<div id="{P("jar")}" style="position:absolute;left:{left}px;top:{top}px;width:{wid}px;height:{hgt}px;{shape};'
           f'box-sizing:border-box;overflow:hidden">'
           f'<div id="{P("liq")}" style="position:absolute;left:0;right:0;bottom:0;height:{lvl(frm):.0f}px;background:linear-gradient(180deg,#ffd76a,#e8a92a 60%,#c98612);'
           f'box-shadow:inset 0 {28 if b.get("foam") else 14}px 0 {"#fff8e8" if b.get("foam") else "rgba(255,255,255,.35)"};overflow:hidden">'
           + "".join(f'<div style="position:absolute;left:{x}px;bottom:{y}px;font:900 {s}px Montserrat;color:rgba(150,90,0,.35)">£</div>'
                     for x, y, s in ((30, 30, 70), (170, 90, 60), (90, 200, 80), (220, 280, 64), (40, 380, 58), (180, 460, 70)))
           + '</div>'
           f'<div id="{P("red")}" style="position:absolute;inset:0;background:rgba(232,52,58,.35);opacity:{1 if frm < 0 else 0}"></div>'
           f'<div style="position:absolute;left:30px;top:0;width:26px;height:100%;background:linear-gradient(90deg,rgba(255,255,255,.28),rgba(255,255,255,0))"></div></div>'
           + (f'<svg style="position:absolute;left:{left - 8}px;top:{top - 8}px;overflow:visible" width="{wid + 16}" height="{hgt + 16}">'
              f'<path d="M8 8 L{wid + 8} 8 L{wid * .86 + 8:.0f} {hgt + 8} L{wid * .14 + 8:.0f} {hgt + 8} Z" fill="none" stroke="rgba(220,235,255,.9)" stroke-width="10" stroke-linejoin="round"/>'
              f'<path d="M{wid * .14 + 8:.0f} {hgt + 8} L{wid * .86 + 8:.0f} {hgt + 8}" stroke="rgba(220,235,255,.9)" stroke-width="22" stroke-linecap="round"/></svg>' if pint else
              f'<div style="position:absolute;left:{left - 16}px;top:{top - 14}px;width:{wid + 32}px;height:18px;border-radius:9px;background:rgba(220,235,255,.85)"></div>')
           + f'<div style="position:absolute;left:{left + wid // 2 - 22}px;top:{top + hgt - 4}px;width:44px;height:40px;background:#8a96a8;border:5px solid #1b1b22;border-radius:6px"></div>'
           + f'<div id="{P("drip")}" style="position:absolute;left:{left + wid // 2 - 8}px;top:{top + hgt + 36}px;width:16px;height:70px;border-radius:8px;background:#e8a92a;opacity:0;transform-origin:50% 0"></div>')
    if b.get("title"):
        jar += (f'<div style="position:absolute;left:{left - 40}px;width:{wid + 80}px;top:{top + hgt + 120}px;text-align:center;font:900 26px Montserrat;letter-spacing:.1em;'
                f'color:rgba(255,255,255,.7)">{b["title"]}</div>')
    crack = (f'<svg id="{P("crk")}" style="position:absolute;left:{left}px;top:{top + 200}px;opacity:{1 if frm < 0 else 0}" width="{wid}" height="300" viewBox="0 0 340 300">'
             f'<path d="M20 20 L90 90 L70 140 L140 200 L120 260" stroke="#fff" stroke-width="6" fill="none"/><path d="M90 90 L150 80 L200 130" stroke="#fff" stroke-width="5" fill="none"/></svg>')
    lcol = RED if to < 0 else (GREEN if to <= 10 else GOLD)
    pill = (f'<div style="position:absolute;left:0;right:0;top:420px;text-align:center"><span id="{P("pill")}" style="display:inline-block;padding:12px 36px;border-radius:20px;'
            f'background:{RED if frm < 0 else GOLD};color:{"#fff" if frm < 0 else "#1a1208"};font:900 56px Montserrat;box-shadow:0 14px 40px rgba(0,0,0,.55)"><span id="{P("lp")}">LEFT:</span> <span id="{P("lt")}">{_left_txt(frm)}</span></span></div>')
    costs = b.get("costs", [])
    rows = []
    for i, (lab, sub, val, col) in enumerate(costs):
        rid = P(f"c{i}")
        ch, cg = b.get("card_h", 108), b.get("card_gap", 128)
        rows.append(f'<div id="{rid}" style="position:absolute;left:520px;width:450px;top:{top + 10 + i * cg}px;height:{ch}px;border-radius:18px;background:{col};'
                    f'box-shadow:0 10px 30px rgba(0,0,0,.45);display:flex;align-items:center;justify-content:space-between;padding:0 26px;box-sizing:border-box;color:#fff">'
                    f'<div><div style="font:900 34px Montserrat;line-height:1.05">{lab}</div><div style="font:800 20px Montserrat;letter-spacing:.06em;opacity:.85">{sub}</div></div>'
                    f'<div style="font:900 52px Montserrat">{val}</div></div>')
    js, cues = [], []

    def drain(t, a, z, d=1.1):
        lc = RED if z < 0 else (GREEN if z <= 10 else GOLD)
        js.append(f'tl.to("#{P("liq")}", {{height: {lvl(z):.0f}, duration: {d}, ease: "power2.inOut"}}, {t + .15:.2f});'
                  f'tl.fromTo("#{P("drip")}", {{opacity: 0, scaleY: .2}}, {{opacity: 1, scaleY: 1, duration: .2}}, {t + .1:.2f});tl.to("#{P("drip")}", {{opacity: 0, duration: .25}}, {t + d + .05:.2f});'
                  f'(function(){{ const o = {{v: {a}}}, el = document.querySelector("#{P("lt")}"); '
                  f'const f = (v) => {{ v = Math.round(v); return v < 0 ? "\\u2212" + (-v) + "p" : (v >= 100 ? "\\u00a3" + (v / 100).toFixed(2) : v + "p"); }}; '
                  f'tl.fromTo(o, {{v: {a}}}, {{v: {z}, duration: {d}, ease: "power2.inOut", immediateRender: false, onUpdate: () => {{ el.textContent = f(o.v); }} }}, {t + .15:.2f}); }})();'
                  f'tl.to("#{P("pill")}", {{backgroundColor: "{lc}", color: "{"#fff" if z <= 10 else "#1a1208"}", duration: .2}}, {t + d:.2f});'
                  f'tl.fromTo("#{P("pill")}", {{scale: 1.25}}, {{scale: 1, duration: .3, ease: "back.out(2)"}}, {t + d:.2f});')
        cues.append((t + .15, "whoosh"))
        if z < 0:
            js.append(f'tl.to("#{P("red")}", {{opacity: 1, duration: .3}}, {t + d:.2f});tl.to("#{P("crk")}", {{opacity: 1, duration: .05}}, {t + d:.2f});' + shake(cx, t + d, 18))
            cues.append((t + d, "boom"))

    def card(i, t):
        nid = P(f"c{i}")
        js.append(f'tl.set("#{nid}", {{opacity: 0}}, 0);tl.fromTo("#{nid}", {{opacity: 0, x: 80, scale: .9}}, {{opacity: 1, x: 0, scale: 1, duration: .3, ease: "back.out(2)"}}, {t:.2f});')
        cues.append((t, "thud"))

    if b.get("steps"):
        # one continuous jar: optional fill, then each step adds a cost card and drains - nothing re-enters
        if b.get("fill"):
            tf = T(cx, {"w": b["fill"]}, "w", .3)
            if b.get("fill_from") is not None:  # frame-0 hook: already pouring, pill counts up with the level
                f0, fd = b["fill_from"], b.get("fill_dur", 1.6)
                js.append(f'tl.fromTo("#{P("liq")}", {{height: {lvl(f0):.0f}}}, {{height: {lvl(frm):.0f}, duration: {fd}, ease: "power1.out"}}, 0);'
                          f'(function(){{ const o = {{v: {f0}}}, el = document.querySelector("#{P("lt")}"); tl.fromTo(o, {{v: {f0}}}, {{v: {frm}, duration: {fd}, ease: "power1.out", '
                          f'onUpdate: () => {{ el.textContent = "\u00a3" + (o.v / 100).toFixed(2); }} }}, 0); }})();'
                          f'tl.set("#{P("lp")}", {{textContent: "{b.get("fill_word", "YOUR PINT:")}"}}, 0);tl.set("#{P("lp")}", {{textContent: "LEFT:"}}, {T(cx, b, "left_at", fd + .4):.2f});'
                          f'tl.fromTo("#{P("pill")}", {{scale: 1}}, {{scale: 1.15, duration: .2, yoyo: true, repeat: 1}}, {fd:.2f});'
                          f'tl.fromTo("#{P("pour")}", {{scaleY: 1, opacity: 1}}, {{scaleY: 0, opacity: 0, duration: .3}}, {fd:.2f});')
                jar += (f'<div id="{P("pour")}" style="position:absolute;left:{left + wid // 2 - 14}px;top:{top - 30}px;width:28px;height:{hgt - 60}px;border-radius:14px;'
                        f'background:linear-gradient(180deg,#ffd76a,#e8a92a);transform-origin:50% 100%"></div>')
            else:
                js.append(f'tl.set("#{P("liq")}", {{height: 0}}, 0);tl.to("#{P("liq")}", {{height: {lvl(frm):.0f}, duration: .9, ease: "power2.out"}}, {tf:.2f});'
                          f'tl.set("#{P("pill")}", {{opacity: 0}}, 0);tl.fromTo("#{P("pill")}", {{opacity: 0, scale: 1.5}}, {{opacity: 1, scale: 1, duration: .3, ease: "back.out(2)"}}, {tf + .6:.2f});')
            cues += [(tf, "coin"), (tf + .6, "pop")]
        cur = frm
        for i, (w, z) in enumerate(b["steps"]):
            t = T(cx, {"w": w}, "w", cx.dur * (i + 1) / (len(b["steps"]) + 1))
            card(i, t)
            drain(t, cur, z)
            cur = z
    else:
        if costs and not b.get("static"):
            card(len(costs) - 1, tw)
        if to != frm:
            drain(tw, frm, to)
    if b.get("stamp"):
        txt, w = b["stamp"]
        ts = T(cx, {"w": w}, "w", cx.dur * .7)
        rows.append(f'<div id="{P("st")}" style="position:absolute;{b.get("stamp_box", "left:0;right:0")};top:{b.get("stamp_top", 1060)}px;text-align:center"><span style="display:inline-block;padding:14px 34px;border-radius:18px;'
                    f'background:{RED};color:#fff;font:900 {b.get("stamp_size", 58)}px Montserrat;line-height:1.05;transform:rotate(-4deg);box-shadow:0 14px 40px rgba(0,0,0,.6);white-space:nowrap">{txt}</span></div>')
        js.append(f'tl.set("#{P("st")}", {{opacity: 0}}, 0);tl.fromTo("#{P("st")}", {{opacity: 0, scale: 1.8}}, {{opacity: 1, scale: 1, duration: .26, ease: "back.out(2)"}}, {ts:.2f});' + shake(cx, ts + .06, 14))
        cues.append((ts, "stamp"))
    back = world(P, b["world"], stadium=True, pitch=True) if b.get("world") else spot(P)
    return _scene2(cx, b, P, back, jar + crack + pill + "".join(rows), "".join(js), cues)


def art_dl_stat(cx, b, P):
    """Big two-line stat: lines=[(text, colour, word, size)] slam in one after another."""
    out, js, cues = [], [], []
    y = b.get("y0", 560)
    for i, (txt, col, w, s) in enumerate(b["lines"]):
        lid = P(f"l{i}")
        t = T(cx, {"w": w}, "w", .2 + i)
        out.append(f'<div id="{lid}" style="position:absolute;left:30px;right:30px;top:{y}px;text-align:center;font:900 {s}px Montserrat;line-height:1.05;color:{col};'
                   f'text-shadow:0 10px 40px rgba(0,0,0,.7)">{txt}</div>')
        y += int(s * 1.25) + 30
        js.append(f'tl.set("#{lid}", {{opacity: 0}}, 0);tl.fromTo("#{lid}", {{opacity: 0, scale: 1.5}}, {{opacity: 1, scale: 1, duration: .28, ease: "back.out(2)"}}, {t:.2f});' + shake(cx, t + .06, 10))
        cues.append((t, "boom" if col == RED else "pop"))
    return _scene2(cx, b, P, spot(P), "".join(out), "".join(js), cues)


def _shield(fill):
    return (f'<svg viewBox="0 0 60 70" width="100%" height="100%"><path d="M30 3 L56 12 Q56 46 30 67 Q4 46 4 12 Z" fill="{fill}" stroke="#0e1220" stroke-width="4"/>'
            f'<path d="M30 14 L46 20 Q46 42 30 56 Q14 42 14 20 Z" fill="rgba(255,255,255,.18)"/></svg>')


def art_dl_grid(cx, b, P):
    """100 club crests; on w they turn red one after another, leaving `keep` green. b: n_red, w, tag, sub."""
    import random
    rnd = random.Random(7)
    n_red = b.get("n_red", 94)
    reds = set(rnd.sample(range(100), n_red))
    tw = T(cx, b, "w", .5)
    cell, gap, x0, y0 = 60, 10, 195, 540
    out, js = [], []
    order = sorted(reds, key=lambda k: rnd.random())
    for k in range(100):
        r, c = divmod(k, 10)
        cid = P(f"s{k}")
        out.append(f'<div style="position:absolute;left:{x0 + c * (cell + gap)}px;top:{y0 + r * (cell + gap)}px;width:{cell}px;height:{cell * 1.1:.0f}px">'
                   f'<div style="position:absolute;inset:0">{_shield(GREEN)}</div>'
                   f'<div id="{cid}" style="position:absolute;inset:0;opacity:0">{_shield(RED)}</div></div>')
    for i, k in enumerate(order):
        js.append(f'tl.to("#{P(f"s{k}")}", {{opacity: 1, duration: .08}}, {tw + i * 1.4 / n_red:.2f});')
    keep = [k for k in range(100) if k not in reds]
    for k in keep:
        r, c = divmod(k, 10)
        hid = P(f"h{k}")
        out.append(f'<div id="{hid}" style="position:absolute;left:{x0 + c * (cell + gap) - 10}px;top:{y0 + r * (cell + gap) - 8}px;width:{cell + 20}px;height:{cell * 1.1 + 16:.0f}px;'
                   f'border-radius:16px;box-shadow:0 0 0 5px #fff,0 0 30px rgba(255,255,255,.8);opacity:0"></div>')
        js.append(f'tl.to("#{hid}", {{opacity: 1, duration: .2}}, {tw + 1.6:.2f});')
    if b.get("tag"):
        out.append(f'<div id="{P("tg")}" style="position:absolute;left:0;right:0;top:420px;text-align:center"><span style="display:inline-block;padding:10px 32px;border-radius:20px;'
                   f'background:{RED};color:#fff;font:900 64px Montserrat;box-shadow:0 14px 40px rgba(0,0,0,.55)">{b["tag"]}</span></div>')
        js.append(f'tl.set("#{P("tg")}", {{opacity: 0}}, 0);tl.fromTo("#{P("tg")}", {{opacity: 0, scale: 1.6}}, {{opacity: 1, scale: 1, duration: .26, ease: "back.out(2)"}}, {tw + 1.5:.2f});' + shake(cx, tw + 1.55, 12))
    cues = [(tw, "riser"), (tw + 1.5, "stamp")]
    return _scene2(cx, b, P, spot(P), "".join(out), "".join(js), cues)


def art_dl_money(cx, b, P):
    """Made vs lost: a gold bar rises above the line, a red bar drops below it. b: made=(value, text), lost=(value, text), w_made, w_lost, badge=(text, word)."""
    (mv, mt), (lv, lt) = b["made"], b["lost"]
    k, base = b.get("scale", 52), 1010
    tm, tl_ = T(cx, b, "w_made", .3), T(cx, b, "w_lost", cx.dur * .6)
    hm, hl = mv * k, lv * k
    out = (f'<div style="position:absolute;left:110px;right:110px;top:{base - 3}px;height:6px;background:rgba(255,255,255,.75)"></div>'
           f'<div id="{P("gm")}" style="position:absolute;left:200px;width:280px;top:{base - hm:.0f}px;height:{hm:.0f}px;background:linear-gradient(180deg,#ffd76a,#c98612);'
           f'border-radius:14px 14px 0 0;transform-origin:50% 100%;box-shadow:0 0 40px rgba(232,178,90,.35)"></div>'
           f'<div id="{P("gt")}" style="position:absolute;left:150px;width:380px;top:{base - hm - 110:.0f}px;text-align:center;font:900 84px Montserrat;color:{GOLD}">{mt}</div>'
           f'<div style="position:absolute;left:150px;width:380px;top:{base + 22}px;text-align:center;font:900 34px Montserrat;letter-spacing:.12em;color:rgba(255,255,255,.8)">MADE</div>'
           f'<div id="{P("rl")}" style="position:absolute;left:600px;width:280px;top:{base}px;height:{hl:.0f}px;background:linear-gradient(180deg,#ff5a5f,#b3121c);'
           f'border-radius:0 0 14px 14px;transform-origin:50% 0;box-shadow:0 0 40px rgba(232,52,58,.45)"></div>'
           f'<div id="{P("rt")}" style="position:absolute;left:550px;width:380px;top:{base + hl + 20:.0f}px;text-align:center;font:900 84px Montserrat;color:#ff5a5f">{lt}</div>'
           f'<div style="position:absolute;left:550px;width:380px;top:{base - 64}px;text-align:center;font:900 34px Montserrat;letter-spacing:.12em;color:rgba(255,255,255,.8)">LOST</div>')
    js = (f'tl.set("#{P("gm")}", {{scaleY: 0}}, 0);tl.to("#{P("gm")}", {{scaleY: 1, duration: .8, ease: "power3.out"}}, {tm:.2f});'
          f'tl.set("#{P("gt")}", {{opacity: 0}}, 0);tl.fromTo("#{P("gt")}", {{opacity: 0, y: 30}}, {{opacity: 1, y: 0, duration: .3, ease: "back.out(2)"}}, {tm + .6:.2f});'
          f'tl.set("#{P("rl")}", {{scaleY: 0}}, 0);tl.to("#{P("rl")}", {{scaleY: 1, duration: .5, ease: "power3.in"}}, {tl_:.2f});'
          f'tl.set("#{P("rt")}", {{opacity: 0}}, 0);tl.fromTo("#{P("rt")}", {{opacity: 0, scale: 1.6}}, {{opacity: 1, scale: 1, duration: .26, ease: "back.out(2)"}}, {tl_ + .45:.2f});'
          + shake(cx, tl_ + .5, 16))
    cues = [(tm, "riser"), (tl_ + .45, "boom")]
    if b.get("badge"):
        txt, w = b["badge"]
        tb = T(cx, {"w": w}, "w", tm + 1)
        out += (f'<div id="{P("bd")}" style="position:absolute;left:200px;width:280px;top:{base - hm + 30:.0f}px;text-align:center"><span style="display:inline-block;padding:8px 20px;'
                f'border-radius:14px;background:#fff;color:#1a1208;font:900 34px Montserrat;transform:rotate(-5deg)">{txt}</span></div>')
        js += f'tl.set("#{P("bd")}", {{opacity: 0}}, 0);tl.fromTo("#{P("bd")}", {{opacity: 0, scale: 1.6}}, {{opacity: 1, scale: 1, duration: .25, ease: "back.out(2)"}}, {tb:.2f});'
        cues.append((tb, "pop"))
    return _scene2(cx, b, P, spot(P), out, js, cues)
