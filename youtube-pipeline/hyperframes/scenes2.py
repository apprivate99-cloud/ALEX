"""Generic story scenes (v2, Poyais-style openings) for "History's Greatest Cons".

Beat types:
  cover  - frame 0 is the thumbnail: one full-screen picture + a headline of 5 words or fewer.
  art    - an illustration from arts.py with word-timed callouts (stamps / pills / big words).
  stat   - one big number counting up on its word.
  vs     - two numbers compared (needed vs existed).
  quote  - one big quote.
  outro2 - question + yes/no, next-part teaser card, follow pill.
Callouts: dict(word=..., text=..., kind="stamp"|"pill"|"big"|"good", x=..., y=..., rot=...).
"""
import re
import arts
from scenes import scene, base_css, blur_in, slam, shake, punch, words_in, W, H


def hl(s):
    """'HIS NAME MEANS *SCAM*' -> highlighted markup."""
    return re.sub(r"\*(.+?)\*", r'<span class="hl">\1</span>', s)


def scene2(cx, body, css, js):
    """Like scenes.scene but the picture layer sits at true frame coordinates (no camera offset)."""
    html = scene(cx, body, css + "\n    .cam { top: 0 !important; bottom: 0 !important; }", js, glow_drift=False)
    return html


def P_for(cx):
    return lambda n: cx.id("a-" + n)


def run_art(cx, b, name=None):
    fn = getattr(arts, "art_" + (name or b["art"]))
    return fn(cx, b, P_for(cx))


def callouts(cx, b):
    html, js, cues = [], [], []
    for k, c in enumerate(b.get("callouts", [])):
        i = cx.id(f"co{k}"); t = cx.t(c["word"]) + c.get("dt", 0)
        kind = c.get("kind", "pill"); x, y, rot = c.get("x"), c.get("y", 1180), c.get("rot", -8 if kind == "stamp" else 0)
        pos = f"left:{x}px;" if x is not None else "left:0;right:0;text-align:center;"
        if kind == "stamp" or kind == "good":
            col = cx.pal["good"] if kind == "good" else cx.pal["stamp"]
            style = f"position:absolute;{pos}top:{y}px"
            inner = f'<span class="stamp" style="position:static;display:inline-block;font-size:{c.get("size", 96)}px;border-color:{col};color:{col}">{c["text"]}</span>'
            html.append(f'<div id="{i}" style="{style}">{inner}</div>')
            js.append(f'tl.set("#{i}", {{opacity: 0}}, 0);' + slam(f'"#{i}"', round(t, 3), rot)); cues.append((t + 0.24, "stamp"))
        elif kind == "big":
            html.append(f'<div id="{i}" style="position:absolute;{pos}top:{y}px;font:400 {c.get("size", 200)}px \'League Gothic\';line-height:.9;color:{c.get("color", cx.pal["acc"])};text-shadow:0 10px 40px rgba(0,0,0,.6)">{c["text"]}</div>')
            js.append(f'tl.set("#{i}", {{opacity: 0}}, 0);tl.fromTo("#{i}", {{opacity: 0, scale: 1.5, filter: "blur(16px)"}}, {{opacity: 1, scale: 1, filter: "blur(0px)", duration: .35, ease: "expo.out"}}, {t:.3f});')
            cues.append((t, "pop"))
        else:
            html.append(f'<div id="{i}" style="position:absolute;{pos}top:{y}px"><span class="chip" style="font-size:{c.get("size", 44)}px">{c["text"]}</span></div>')
            js.append(f'tl.set("#{i}", {{opacity: 0}}, 0);tl.fromTo("#{i}", {{opacity: 0, scale: .6}}, {{opacity: 1, scale: 1, duration: .4, ease: "back.out(1.8)"}}, {t:.3f});')
            cues.append((t, "pop"))
        if c.get("shake"): js.append(shake(cx, t + 0.24, 12))
    return "".join(html), "".join(js), cues


def chip(cx, b, y=330):
    if not b.get("chip"): return "", ""
    return (f'<div class="lbl" id="{cx.id("chip")}" style="top:{y}px"><span class="chip">{b["chip"]}</span></div>',
            blur_in(cx.q("chip"), 0.02, .4, 10))


# ------------------------------------------------------------------ scenes
def cover(b, cx):
    ah, ajs, acues = run_art(cx, b)
    ch, cjs, ccues = callouts(cx, b)
    lines = b["head"].split("|")
    sizes = b.get("sizes", [132] * len(lines))
    heads = "".join(f'<div class="head" id="{cx.id(f"h{k}")}" style="top:{b.get("head_y", 330) + sum(int(s * 1.02) for s in sizes[:k])}px;font-size:{sizes[k]}px;'
                    f'text-transform:uppercase;-webkit-text-stroke:0;{("font-family:" + b["head_font"] + ";font-weight:400;letter-spacing:.01em;line-height:.92;") if b.get("head_font") else ""}">{hl(l)}</div>' for k, l in enumerate(lines))
    body = f"""
      <div id="{cx.id('art')}" style="position:absolute;inset:0">{ah}</div>
      <div style="position:absolute;left:0;right:0;top:0;height:900px;background:linear-gradient(180deg,rgba(0,0,0,.55) 0%,rgba(0,0,0,.25) 60%,rgba(0,0,0,0) 100%)"></div>
      {heads}{ch}
    """
    js = ajs + cjs + (punch(cx, cx.t(b["punch"]), 1.05) if b.get("punch") else "")
    return scene2(cx, body, "", js), [(0.0, "boom")] + acues + ccues


def art(b, cx):
    c_html, c_js = chip(cx, b)
    ah, ajs, acues = run_art(cx, b)
    ch, cjs, ccues = callouts(cx, b)
    body = f"<div id=\"{cx.id('art')}\" style=\"position:absolute;inset:0\">{ah}</div>{c_html}{ch}"
    js = c_js + ajs + cjs + (punch(cx, cx.t(b["punch"]), 1.05) if b.get("punch") else "")
    return scene2(cx, body, "", js), acues + ccues


def stat(b, cx):
    c_html, c_js = chip(cx, b)
    ah, ajs, acues = run_art(cx, b) if b.get("art") else ("", "", [])
    ch, cjs, ccues = callouts(cx, b)
    t = cx.t(b["word"]); v = b["value"]; dec = b.get("decimals", 0)
    body = f"""<div id="{cx.id('art')}" style="position:absolute;inset:0">{ah}</div>{c_html}
      <div id="{cx.id('num')}" style="position:absolute;left:0;right:0;top:{b.get('y', 560)}px;text-align:center">
        <div style="font:400 {b.get('size', 300)}px 'League Gothic';line-height:.9;color:{cx.pal['ink']};text-shadow:0 10px 40px rgba(0,0,0,.6)">
          {b.get('prefix', '')}<span id="{cx.id('n')}">0</span>{b.get('suffix', '')}</div>
        <div style="font:900 64px 'Montserrat';letter-spacing:.1em;color:{cx.pal['acc']}">{b.get('label', '')}</div>
      </div>{ch}"""
    js = (c_js + ajs + cjs + f'tl.set({cx.q("num")}, {{opacity: 0}}, 0);'
          f'tl.fromTo({cx.q("num")}, {{opacity: 0, scale: .8}}, {{opacity: 1, scale: 1, duration: .4, ease: "expo.out"}}, {t - 0.15:.3f});'
          f'(function(){{ const o = {{v: 0}}, el = document.querySelector({cx.q("n")}); tl.to(o, {{v: {v}, duration: {b.get("count", 1.0)}, ease: "power2.out", onUpdate: () => {{ el.textContent = o.v.toLocaleString("en-US", {{minimumFractionDigits: {dec}, maximumFractionDigits: {dec}}}); }} }}, {t - 0.1:.3f}); }})();'
          + punch(cx, t + b.get("count", 1.0), 1.05))
    return scene2(cx, body, "", js), [(t, "riser")] + acues + ccues


def vs(b, cx):
    c_html, c_js = chip(cx, b)
    rows, js, cues = [], [c_js], []
    for k, (word, label, num, col) in enumerate(b["rows"]):
        t = cx.t(word); i = cx.id(f"r{k}")
        nstyle = f"font:400 {b.get('size', 210)}px 'League Gothic';line-height:.95;color:{cx.pal[col]};text-shadow:0 10px 40px rgba(0,0,0,.6)"
        rows.append(f'<div id="{i}" style="position:absolute;left:0;right:0;top:{560 + k * 330}px;text-align:center">'
                    f'<div style="font:900 50px Montserrat;letter-spacing:.14em;color:{cx.pal["ink"]}">{label}</div>'
                    f'<div style="position:relative;height:{b.get("size", 210)}px"><div id="{i}-q" style="position:absolute;left:0;right:0;{nstyle}">?</div>'
                    f'<div id="{i}-n" style="position:absolute;left:0;right:0;{nstyle}">{num}</div></div></div>')
        show = 0.15 if k == 0 else t - .1
        js.append(f'tl.set("#{i}", {{opacity: 0}}, 0);tl.set("#{i}-n", {{opacity: 0}}, 0);'
                  f'tl.fromTo("#{i}", {{opacity: 0, y: 60, filter: "blur(14px)"}}, {{opacity: 1, y: 0, filter: "blur(0px)", duration: .5, ease: "expo.out"}}, {show:.3f});'
                  f'tl.to("#{i}-q", {{opacity: 0, duration: .12}}, {t - .1:.3f});'
                  f'tl.fromTo("#{i}-n", {{opacity: 0, scale: 1.4, filter: "blur(14px)"}}, {{opacity: 1, scale: 1, filter: "blur(0px)", duration: .4, ease: "expo.out"}}, {t - .1:.3f});')
        cues.append((t, "pop" if k == 0 else "thud"))
    ch, cjs, ccues = callouts(cx, b)
    return scene2(cx, c_html + "".join(rows) + ch, "", "".join(js) + cjs), cues + ccues


def quote(b, cx):
    c_html, c_js = chip(cx, b)
    ah, ajs, acues = run_art(cx, b) if b.get("art") else ("", "", [])
    ch, cjs, ccues = callouts(cx, b)
    t = cx.t(b["word"]) if b.get("word") else 0.1
    body = f"""<div id="{cx.id('art')}" style="position:absolute;inset:0">{ah}</div>{c_html}
      <div class="head" id="{cx.id('q')}" style="top:{b.get('y', 600)}px;font-size:{b.get('size', 104)}px;font-style:italic;line-height:1.08">“{hl(b['text'])}”</div>{ch}"""
    js = (c_js + ajs + cjs + f'tl.set({cx.q("q")}, {{opacity: 0}}, 0);'
          f'tl.fromTo({cx.q("q")}, {{opacity: 0, filter: "blur(16px)", scale: 1.06}}, {{opacity: 1, filter: "blur(0px)", scale: 1, duration: .5, ease: "expo.out"}}, {t:.3f});')
    return scene2(cx, body, "", js), acues + ccues


def outro2(b, cx):
    p = cx.pal; tq, tn, tf = cx.t(b["q_word"]), cx.t(b["next_word"]), cx.t("follow")
    q1, q2 = b["question"].split("|")
    body = f"""
      <div class="head" id="{cx.id('q1')}" style="top:360px;font-size:96px">{q1}</div>
      <div class="head hl" id="{cx.id('q2')}" style="top:466px;font-size:118px;color:{p.get('q_hl', p['cap_hi'])}">{q2}</div>
      <div style="position:absolute;left:0;right:0;top:640px;display:flex;justify-content:center;gap:40px">
        <div id="{cx.id('a')}" style="min-width:300px;box-sizing:border-box;padding:28px 40px;border-radius:24px;background:{p['good']};color:#08130c;font:900 64px 'Archivo Black';text-align:center">{b.get('a', 'YES')}</div>
        <div id="{cx.id('b')}" style="min-width:300px;box-sizing:border-box;padding:28px 40px;border-radius:24px;background:{p['stamp']};color:#fff;font:900 64px 'Archivo Black';text-align:center">{b.get('b', 'NO')}</div>
      </div>
      <div class="card" id="{cx.id('next')}" style="left:150px;top:850px;width:780px;padding:26px 34px;text-align:center">
        <div style="font:900 34px Montserrat;letter-spacing:.2em;color:{p['stamp']}">NEXT · {b['part']}</div>
        <div style="font:900 52px 'Playfair Display';line-height:1.08;margin-top:8px">{b['next']}</div>
      </div>
      <div class="lbl" id="{cx.id('fol')}" style="top:1150px"><span class="chip" style="font-size:38px">FOLLOW FOR MORE</span></div>
    """
    js = (words_in([cx.q("q1"), cx.q("q2")], 0, 0.14)
          + f'tl.set([{cx.q("a")}, {cx.q("b")}, {cx.q("next")}, {cx.q("fol")}], {{opacity: 0}}, 0);'
          + f'tl.fromTo({cx.q("a")}, {{opacity: 0, y: 50}}, {{opacity: 1, y: 0, duration: .5, ease: "back.out(1.6)"}}, {tq + 0.1:.3f});'
          + f'tl.fromTo({cx.q("b")}, {{opacity: 0, y: 50}}, {{opacity: 1, y: 0, duration: .5, ease: "back.out(1.6)"}}, {tq + 0.2:.3f});'
          + f'tl.fromTo({cx.q("next")}, {{opacity: 0, y: 120, rotation: 3}}, {{opacity: 1, y: 0, rotation: -1, duration: .6, ease: "expo.out"}}, {tn - 0.1:.3f});'
          + f'tl.fromTo({cx.q("fol")}, {{opacity: 0, scale: .7}}, {{opacity: 1, scale: 1, duration: .45, ease: "back.out(1.8)"}}, {tf - 0.05:.3f});')
    return scene2(cx, body, "", js), [(tq + 0.1, "pop"), (tq + 0.2, "pop"), (tn, "whoosh"), (tf, "pop")]
