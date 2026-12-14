"""Scene library for Doolian Dollars story shorts (HyperFrames).

Each scene function takes (beat, ctx) and returns (scene_html, sfx_cues).
ctx.t("word") is the local time (s) the narrator says that word, so motion lands on the word.
Layout (1080x1920): top label ~300, picture 470-1140, captions ~1165-1275; everything centred.
"""
import re

W, H = 1080, 1920


class Ctx:
    def __init__(self, sid, words, times, dur, pal, story, last):
        self.sid, self.words, self.times, self.dur, self.pal, self.story, self.last = sid, words, times, dur, pal, story, last

    def id(self, n): return f"{self.sid}-{n}"
    def q(self, n): return f'"#{self.sid}-{n}"'

    def t(self, word, nth=0, default=None):
        """Local time of the nth word starting with `word` (case-insensitive)."""
        w = word.lower(); hits = [t for x, t in zip(self.words, self.times) if re.sub(r"[^a-z0-9']", "", x.lower()).startswith(w)]
        if len(hits) > nth: return round(max(hits[nth], 0), 3)
        return round(self.dur * 0.5 if default is None else default, 3)


# ---------------------------------------------------------------- shared look
def base_css(p):
    return f"""
    #root {{ position: absolute; inset: 0; overflow: hidden; font-family: 'Montserrat', sans-serif; color: {p['ink']}; }}
    .bg {{ position: absolute; inset: 0; background: radial-gradient(120% 80% at 50% 38%, {p['bg1']} 0%, {p['bg2']} 72%); }}
    .glow {{ position: absolute; width: 1100px; height: 1100px; left: -10px; top: 380px; border-radius: 50%;
             background: radial-gradient(circle, {p['glow']} 0%, rgba(0,0,0,0) 62%); opacity: .55; }}
    .cam {{ position: absolute; left: 0; right: 0; top: 110px; bottom: -110px; transform-origin: 540px 800px; }}
    .lbl {{ position: absolute; left: 0; right: 0; text-align: center; font-weight: 900; letter-spacing: .14em; text-transform: uppercase; }}
    .chip {{ display: inline-block; padding: 14px 30px; border-radius: 999px; font: 900 34px 'Montserrat'; letter-spacing: .12em;
             background: {p['acc']}; color: {p['on_acc']}; }}
    .head {{ position: absolute; left: 60px; right: 60px; text-align: center; font-family: 'Playfair Display', serif; font-weight: 900;
             line-height: 1.02; color: {p['ink']}; text-shadow: 0 6px 30px rgba(0,0,0,.45); }}
    .hl {{ color: {p['acc']}; }}
    .card {{ position: absolute; background: {p['paper']}; color: #1d1a16; border-radius: 22px; box-shadow: 0 40px 90px rgba(0,0,0,.55); }}
    .stamp {{ position: absolute; font: 900 120px 'Archivo Black', sans-serif; padding: 6px 44px 12px; border: 12px solid {p['stamp']};
              color: {p['stamp']}; border-radius: 22px; letter-spacing: .04em; background: rgba(255,255,255,.04); white-space: nowrap; }}
    .big {{ font-family: 'League Gothic', 'Oswald', sans-serif; letter-spacing: .01em; }}
    svg {{ overflow: visible; }}
    """


def scene(cx, body, css, js, glow_drift=True):
    p = cx.pal
    drift = (f'tl.fromTo({cx.q("glow")}, {{x: -60, y: 0}}, {{x: 60, y: -40, duration: {cx.dur:.3f}, ease: "none"}}, 0);'
             if glow_drift else "")
    return f"""<template>
  <style>{base_css(p)}{css}</style>
  <div id="root" data-composition-id="{cx.sid}" data-width="{W}" data-height="{H}" data-layout-allow-overlap>
    <div class="bg"></div>
    <div class="glow" id="{cx.id('glow')}"></div>
    <div class="cam" id="{cx.id('cam')}">
{body}
    </div>
  </div>
  <script>
    (function () {{
      const tl = gsap.timeline({{ paused: true }});
      {drift}
{js}
      window.__timelines = window.__timelines || {{}};
      window.__timelines["{cx.sid}"] = tl;
    }})();
  </script>
</template>
"""


def punch(cx, t, s=1.06):
    """A quick camera punch-in on an emphasis word, then settle."""
    return (f'tl.fromTo({cx.q("cam")}, {{scale: 1}}, {{scale: {s}, duration: 0.22, ease: "power3.out"}}, {t});'
            f'tl.to({cx.q("cam")}, {{scale: 1, duration: 0.7, ease: "power2.inOut"}}, {t + 0.35});')


def blur_in(sel, t, d=0.5, y=40, s=0.94):
    return (f'tl.fromTo({sel}, {{opacity: 0, y: {y}, scale: {s}, filter: "blur(14px)"}}, '
            f'{{opacity: 1, y: 0, scale: 1, filter: "blur(0px)", duration: {d}, ease: "expo.out"}}, {t});')


def words_in(sels, t, gap=0.08):
    return "".join(f'tl.fromTo({s}, {{opacity: 0, filter: "blur(8px)"}}, {{opacity: 1, filter: "blur(0px)", duration: 0.16, ease: "power2.out"}}, {t + i * gap:.3f});'
                   for i, s in enumerate(sels))


def slam(sel, t, rot=-12):
    return (f'tl.fromTo({sel}, {{opacity: 0, scale: 2.4, rotation: {rot - 8}}}, '
            f'{{opacity: 1, scale: 1, rotation: {rot}, duration: 0.24, ease: "power4.in"}}, {t});')


def shake(cx, t, amp=14):
    seq = [amp, -amp * .8, amp * .55, -amp * .35, amp * .15, 0]
    return "".join(f'tl.to({cx.q("cam")}, {{x: {v:.1f}, y: {-v * .5:.1f}, duration: 0.045, ease: "none"}}, {t + i * 0.045:.3f});' for i, v in enumerate(seq))


# ---------------------------------------------------------------- drawings (SVG)
TOWER_D = ("M4 900 Q70 760 88 600 L80 600 L80 560 L108 560 Q128 450 144 360 L138 360 L138 340 L150 340 Q176 200 186 90 "
           "L192 90 L192 60 L197 60 L198 0 L202 0 L203 60 L208 60 L208 90 L214 90 Q224 200 250 340 L262 340 L262 360 L256 360 "
           "Q272 450 292 560 L320 560 L320 600 L312 600 Q330 760 396 900 L300 900 Q200 650 100 900 Z")


def tower_svg(id_, w=420, col1="#d99a62", col2="#7a4527"):
    h = w * 900 / 400
    return f"""<svg id="{id_}" width="{w}" height="{h:.0f}" viewBox="0 0 400 900">
      <defs>
        <linearGradient id="{id_}-g" x1="0" x2="1"><stop offset="0" stop-color="{col2}"/><stop offset=".5" stop-color="{col1}"/><stop offset="1" stop-color="{col2}"/></linearGradient>
        <pattern id="{id_}-p" width="22" height="22" patternUnits="userSpaceOnUse"><path d="M0 0L22 22M22 0L0 22" stroke="rgba(20,10,4,.55)" stroke-width="2.2"/></pattern>
      </defs>
      <path d="{TOWER_D}" fill="url(#{id_}-g)"/>
      <path d="{TOWER_D}" fill="url(#{id_}-p)"/>
      <path d="{TOWER_D}" fill="none" stroke="rgba(255,230,200,.35)" stroke-width="3"/>
      <rect x="74" y="556" width="252" height="12" fill="#3b2213"/><rect x="132" y="336" width="136" height="10" fill="#3b2213"/>
      <rect x="184" y="86" width="32" height="8" fill="#3b2213"/>
    </svg>"""


def man_svg(id_, w=340, coat="#22262e", band="#b8323f", tie="#c8323f", skin="#e7c39c", hat="#15171c", glasses=False, bowler=False, tache=True):
    h = w * 460 / 400
    hat_svg = (f'<ellipse cx="200" cy="168" rx="118" ry="20" fill="{hat}"/><path d="M122 168 Q126 92 200 92 Q274 92 278 168 Z" fill="{hat}"/>'
               f'<rect x="124" y="146" width="152" height="18" fill="{band}"/>') if not bowler else \
              (f'<ellipse cx="200" cy="172" rx="100" ry="16" fill="{hat}"/><path d="M128 172 Q128 92 200 92 Q272 92 272 172 Z" fill="{hat}"/>')
    gl = ('<circle cx="176" cy="232" r="19" fill="none" stroke="#1b1b1b" stroke-width="6"/><circle cx="224" cy="232" r="19" fill="none" stroke="#1b1b1b" stroke-width="6"/>'
          '<path d="M195 232 L205 232" stroke="#1b1b1b" stroke-width="6"/>') if glasses else \
         ('<path d="M162 230 Q176 222 190 230" stroke="#2a1d14" stroke-width="7" fill="none" stroke-linecap="round"/>'
          '<path d="M210 230 Q224 222 238 230" stroke="#2a1d14" stroke-width="7" fill="none" stroke-linecap="round"/>')
    ts = '<path d="M168 268 Q200 254 232 268 Q200 276 168 268 Z" fill="#2a1d14"/>' if tache else ""
    return f"""<svg id="{id_}" width="{w}" height="{h:.0f}" viewBox="0 0 400 460">
      <path d="M30 460 Q50 322 200 306 Q350 322 370 460 Z" fill="{coat}"/>
      <path d="M160 312 L200 420 L240 312 Z" fill="#f4efe6"/><path d="M191 330 L200 420 L209 330 Z" fill="{tie}"/>
      <path d="M160 312 L200 420 L150 460 L120 330 Z" fill="rgba(0,0,0,.25)"/><path d="M240 312 L200 420 L250 460 L280 330 Z" fill="rgba(0,0,0,.25)"/>
      <rect x="176" y="270" width="48" height="46" fill="{skin}"/>
      <ellipse cx="200" cy="232" rx="64" ry="74" fill="{skin}"/>
      <ellipse id="{id_}-blush1" cx="160" cy="262" rx="20" ry="11" fill="#ff5a6a" opacity="0"/>
      <ellipse id="{id_}-blush2" cx="240" cy="262" rx="20" ry="11" fill="#ff5a6a" opacity="0"/>
      {gl}{ts}{hat_svg}
    </svg>"""


def badge_svg(id_, w=220, col="#3d6fd9"):
    return f"""<svg id="{id_}" width="{w}" height="{w * 1.15:.0f}" viewBox="0 0 200 230">
      <path d="M100 6 L186 38 Q190 150 100 224 Q10 150 14 38 Z" fill="{col}" stroke="#e8eefc" stroke-width="8"/>
      <path d="M100 58 L114 96 L154 96 L122 120 L134 160 L100 136 L66 160 L78 120 L46 96 L86 96 Z" fill="#f2d27a"/>
    </svg>"""


def suitcase_svg(id_, w=200):
    return f"""<svg id="{id_}" width="{w}" height="{w * .8:.0f}" viewBox="0 0 200 160">
      <path d="M70 30 Q70 8 100 8 Q130 8 130 30" fill="none" stroke="#3a2416" stroke-width="12"/>
      <rect x="6" y="28" width="188" height="128" rx="18" fill="#8a4f2a"/><rect x="6" y="28" width="188" height="128" rx="18" fill="none" stroke="#5a2f17" stroke-width="6"/>
      <rect x="46" y="28" width="16" height="128" fill="#5a2f17"/><rect x="138" y="28" width="16" height="128" fill="#5a2f17"/>
      <rect x="88" y="80" width="24" height="18" rx="4" fill="#e3c27a"/>
    </svg>"""


def note_html(id_, x, y, rot=0, cls=""):
    return (f'<div id="{id_}" class="note {cls}" style="left:{x}px;top:{y}px"><span>1000</span><b>FRANCS</b></div>')


NOTE_CSS = """
    .note { position: absolute; width: 210px; height: 112px; border-radius: 10px; background: linear-gradient(135deg, #cfe3c4, #9fc39a);
            border: 5px solid #5f8a5c; box-shadow: 0 10px 24px rgba(0,0,0,.35); color: #2f4f2d; text-align: center; }
    .note span { display: block; font: 900 46px 'Archivo Black'; margin-top: 8px; }
    .note b { display: block; font: 900 20px 'Montserrat'; letter-spacing: .2em; }
"""


# ---------------------------------------------------------------- scenes
def hook_markup(cx, pre):
    p = cx.pal; i = lambda n: f"{cx.sid}-{pre}{n}"
    return f"""
      <div class="lbl" id="{i('top')}" style="top:300px"><span class="chip">PARIS · 1925</span></div>
      <div class="head" id="{i('h1')}" style="top:390px;font-size:74px">This man sold the</div>
      <div class="head hl" id="{i('h2')}" style="top:474px;font-size:108px">EIFFEL TOWER</div>
      <div id="{i('tw')}" style="position:absolute;left:330px;top:640px">{tower_svg(i('tws'), 420)}</div>
      <div id="{i('man')}" style="position:absolute;left:140px;top:820px">{man_svg(i('mans'), 300)}</div>
    """


def hook(b, cx):
    p = cx.pal; ts, tp = cx.t("sold"), cx.t("police")
    body = hook_markup(cx, "") + f"""
      <div class="stamp" id="{cx.id('sold')}" style="left:470px;top:820px;font-size:110px">SOLD</div>
      <div id="{cx.id('cop')}" style="position:absolute;left:760px;top:930px">{badge_svg(cx.id('badge'), 170)}</div>
      <div id="{cx.id('x')}" style="position:absolute;left:740px;top:930px;font:900 200px 'Archivo Black';color:{p['stamp']};line-height:1;width:210px;text-align:center">✕</div>
    """
    js = (f'tl.fromTo({cx.q("tw")}, {{scale: 1.0}}, {{scale: 1.0, duration: 0.01}}, 0);'
          + slam(cx.q("sold"), round(ts, 3)) + shake(cx, ts + 0.24, 16)
          + f'tl.set({cx.q("cop")}, {{opacity: 0}}, 0); tl.set({cx.q("x")}, {{opacity: 0}}, 0);'
          + f'tl.fromTo({cx.q("cop")}, {{opacity: 0, scale: .4, y: 40}}, {{opacity: 1, scale: 1, y: 0, duration: .45, ease: "back.out(1.6)"}}, {max(tp - 0.5, ts + 0.6):.3f});'
          + f'tl.fromTo({cx.q("x")}, {{opacity: 0, scale: 2}}, {{opacity: 1, scale: 1, duration: .2, ease: "power4.in"}}, {tp:.3f});')
    css = f'#{cx.id("sold")} {{ opacity: 0; }}'
    return scene(cx, body, css, js), [(0.0, "boom"), (ts + 0.24, "stamp"), (tp + 0.2, "thud")]


def paris(b, cx):
    p = cx.pal; tr = cx.t("reads"); tc = cx.t("costly")
    body = f"""
      <div class="head" id="{cx.id('yr')}" style="top:300px;font-size:150px"><span class="big" style="font-size:190px;letter-spacing:.04em">PARIS 1925</span></div>
      <div id="{cx.id('tw')}" style="position:absolute;left:390px;top:560px;opacity:.35">{tower_svg(cx.id('tws'), 300)}</div>
      <div class="card" id="{cx.id('paper')}" style="left:150px;top:600px;width:780px;height:500px;padding:34px 40px">
        <div style="font:900 64px 'Playfair Display';text-align:center;border-bottom:5px double #1d1a16;padding-bottom:10px">LE QUOTIDIEN</div>
        <div style="font:700 22px 'Montserrat';letter-spacing:.3em;text-align:center;margin:10px 0 18px">PARIS · MAI 1925</div>
        <div id="{cx.id('hd')}" style="font:900 64px 'Playfair Display';line-height:1.02;text-align:center">EIFFEL TOWER RUSTING,<br/><span style="color:{p['stamp']}">TOO COSTLY TO FIX?</span></div>
        <div style="display:flex;gap:18px;margin-top:22px">{''.join('<div style="flex:1;height:10px;background:#bdb3a2;border-radius:5px"></div>' for _ in range(3))}</div>
        <div style="display:flex;gap:18px;margin-top:14px">{''.join('<div style="flex:1;height:10px;background:#bdb3a2;border-radius:5px"></div>' for _ in range(3))}</div>
      </div>
    """
    js = (blur_in(cx.q("yr"), 0, 0.6, 30, 1.08)
          + f'tl.fromTo({cx.q("paper")}, {{opacity: 0, y: 260, rotation: 8}}, {{opacity: 1, y: 0, rotation: -3, duration: .8, ease: "expo.out"}}, {max(tr - 0.35, 0.15):.3f});'
          + f'tl.fromTo({cx.q("hd")}, {{scale: 1}}, {{scale: 1.06, duration: .25, ease: "power3.out", yoyo: true, repeat: 1}}, {tc:.3f});')
    return scene(cx, body, "", js), [(max(tr - 0.35, 0.15), "whoosh")]


def lustig(b, cx):
    p = cx.pal; tf, ti, th = cx.t("forges"), cx.t("invites"), cx.t("hotel")
    dealers = [("#3c4a5e", "#6a7f9c"), ("#5a3d33", "#9c6a55"), ("#2f4d3f", "#5f8f74"), ("#4b3a5c", "#856aa0"), ("#5c4a2c", "#a58a55"), ("#33404a", "#6b8090")]
    pos = [(150, 780), (320, 700), (540, 660), (760, 700), (930, 780), (480, 900)]
    deal = "".join(f'<div id="{cx.id(f"d{k}")}" style="position:absolute;left:{x - 100}px;top:{y}px">{man_svg(cx.id(f"ds{k}"), 200, coat=c, hat=h2, bowler=True, tache=k % 2 == 0)}</div>'
                   for k, ((c, h2), (x, y)) in enumerate(zip(dealers, pos[:5])))
    body = f"""
      <div class="lbl" id="{cx.id('tag')}" style="top:300px"><span class="chip">THE CON MAN</span></div>
      <div class="head" id="{cx.id('nm')}" style="top:380px;font-size:120px">Victor Lustig</div>
      <div id="{cx.id('man')}" style="position:absolute;left:340px;top:560px">{man_svg(cx.id('mans'), 400)}</div>
      <div class="card" id="{cx.id('letter')}" style="left:190px;top:580px;width:700px;height:560px;padding:40px">
        <div style="font:900 30px 'Playfair Display';text-align:center;letter-spacing:.06em">MINISTÈRE DES POSTES<br/>ET TÉLÉGRAPHES</div>
        <div style="height:4px;background:#1d1a16;margin:18px 0 26px"></div>
        <div style="font:900 40px 'Montserrat';color:{p['stamp']};text-align:center;letter-spacing:.2em">CONFIDENTIEL</div>
        {''.join(f'<div style="height:12px;background:#c9bfae;border-radius:6px;margin:22px {k * 30}px 0 0"></div>' for k in range(5))}
        <svg width="260" height="80" viewBox="0 0 260 80" style="position:absolute;left:60px;bottom:40px"><path id="{cx.id('sig')}" d="M5 60 C40 0 60 80 90 40 S140 10 150 50 S210 70 255 20" fill="none" stroke="#1f3a8a" stroke-width="6" stroke-linecap="round" pathLength="1" stroke-dasharray="1 1.2" stroke-dashoffset="1.1"/></svg>
        <div id="{cx.id('seal')}" style="position:absolute;right:50px;bottom:30px;width:150px;height:150px;border-radius:50%;background:radial-gradient(circle at 40% 35%,#e04b55,#8f1622);box-shadow:0 8px 18px rgba(0,0,0,.4);color:#ffd9dc;font:900 26px 'Playfair Display';display:flex;align-items:center;justify-content:center;text-align:center">RF</div>
      </div>
      <div id="{cx.id('meet')}" style="position:absolute;inset:0">
        <div class="lbl" style="top:470px;font-size:40px;color:{p['ink']}">SECRET MEETING · 6 SCRAP DEALERS</div>
        <div style="position:absolute;left:140px;top:1000px;width:800px;height:120px;border-radius:50%;background:#3a2417;box-shadow:inset 0 -14px 0 #24150c"></div>
        {deal}
        <div class="stamp" id="{cx.id('ts')}" style="left:250px;top:560px;font-size:84px">TOP SECRET</div>
      </div>
    """
    tl_ = max(tf - 0.3, 1.0)
    js = (blur_in(cx.q("man"), 0, .6) + words_in([cx.q("tag"), cx.q("nm")], 0.05, 0.12)
          + f'tl.set({cx.q("letter")}, {{opacity: 0}}, 0);'
          + f'tl.to({cx.q("man")}, {{opacity: 0, scale: .9, filter: "blur(10px)", duration: .3, ease: "power3.in"}}, {tl_:.3f});'
          + f'tl.fromTo({cx.q("letter")}, {{opacity: 0, y: 200, rotation: -6}}, {{opacity: 1, y: 0, rotation: 2, duration: .7, ease: "expo.out"}}, {tl_ + 0.1:.3f});'
          + f'tl.to({cx.q("sig")}, {{strokeDashoffset: 0, duration: .8, ease: "power2.inOut"}}, {tl_ + 0.6:.3f});'
          + f'tl.fromTo({cx.q("seal")}, {{opacity: 0, scale: 2}}, {{opacity: 1, scale: 1, duration: .22, ease: "power4.in"}}, {tl_ + 1.3:.3f});'
          + f'tl.set({cx.q("meet")}, {{opacity: 0}}, 0);'
          + f'tl.to([{cx.q("letter")}, {cx.q("tag")}, {cx.q("nm")}], {{opacity: 0, y: -40, filter: "blur(10px)", duration: .3, ease: "power3.in"}}, {ti - 0.1:.3f});'
          + f'tl.to({cx.q("meet")}, {{opacity: 1, duration: .2}}, {ti + 0.1:.3f});'
          + "".join(f'tl.fromTo({cx.q(f"d{k}")}, {{opacity: 0, y: 80}}, {{opacity: 1, y: 0, duration: .5, ease: "back.out(1.5)"}}, {ti + 0.15 + k * 0.12:.3f});' for k in range(5))
          + f'tl.set({cx.q("ts")}, {{opacity: 0}}, 0);' + slam(cx.q("ts"), round(max(th, ti + 1.0), 3), -8))
    cues = [(tl_ + 1.3, "thud"), (ti + 0.15, "pop"), (ti + 0.39, "pop"), (ti + 0.63, "pop"), (max(th, ti + 1.0) + 0.24, "stamp")]
    return scene(cx, body, "", js), cues


def pitch(b, cx):
    p = cx.pal; tt, tb, ts = cx.t("tear"), cx.t("bid"), cx.t("seven")
    girders = "".join(f'<div id="{cx.id(f"g{k}")}" style="position:absolute;left:{220 + (k % 3) * 220}px;top:{1040 - (k // 3) * 46}px;width:200px;height:34px;border-radius:6px;background:linear-gradient(#d99a62,#7a4527);box-shadow:0 6px 0 #3b2213"></div>' for k in range(9))
    body = f"""
      <div class="lbl" id="{cx.id('tag')}" style="top:300px"><span class="chip">THE PITCH</span></div>
      <div id="{cx.id('tw')}" style="position:absolute;left:340px;top:450px">{tower_svg(cx.id('tws'), 400)}</div>
      {girders}
      <div id="{cx.id('num')}" style="position:absolute;left:0;right:0;top:480px;text-align:center">
        <div class="big" id="{cx.id('n')}" style="font-size:300px;line-height:.9;color:{p['ink']};text-shadow:0 10px 40px rgba(0,0,0,.5)">0</div>
        <div style="font:900 64px 'Montserrat';letter-spacing:.1em;color:{p['acc']}">TONNES OF IRON</div>
      </div>
    """
    js = (blur_in(cx.q("tag"), 0, .4, 10) + blur_in(cx.q("tw"), 0, .6, 60)
          + f'tl.to({cx.q("tw")}, {{opacity: 0, y: 140, scaleY: .4, filter: "blur(10px)", duration: .6, ease: "power3.in"}}, {tt + 0.2:.3f});'
          + "".join(f'tl.fromTo({cx.q(f"g{k}")}, {{opacity: 0, y: -500, rotation: {(-1) ** k * 14}}}, {{opacity: 1, y: 0, rotation: 0, duration: .5, ease: "bounce.out"}}, {tt + 0.45 + k * 0.07:.3f});' for k in range(9))
          + f'tl.set({cx.q("num")}, {{opacity: 0}}, 0);'
          + f'tl.fromTo({cx.q("num")}, {{opacity: 0, scale: .8}}, {{opacity: 1, scale: 1, duration: .4, ease: "expo.out"}}, {ts - 0.15:.3f});'
          + f'(function(){{ const o = {{v: 0}}, el = document.querySelector({cx.q("n")}); tl.to(o, {{v: 7000, duration: .9, ease: "power2.out", onUpdate: () => {{ el.textContent = Math.round(o.v).toLocaleString("en-GB"); }} }}, {ts - 0.1:.3f}); }})();'
          + punch(cx, ts + 0.8))
    return scene(cx, body, "", js), [(tt + 0.5, "thud"), (tt + 0.8, "thud"), (ts, "riser")]


def genius(b, cx):
    p = cx.pal; tg = cx.t("genius")
    body = f"""
      <div id="{cx.id('spot')}" style="position:absolute;left:140px;top:380px;width:800px;height:800px;border-radius:50%;background:radial-gradient(circle,{p['acc']}55 0%,rgba(0,0,0,0) 65%)"></div>
      <div class="head" style="top:560px;font-size:96px;font-style:italic"><span id="{cx.id('w1')}">But</span> <span id="{cx.id('w2')}">here's</span> <span id="{cx.id('w3')}">the</span></div>
      <div class="head hl" id="{cx.id('w4')}" style="top:690px;font-size:190px"><span class="big" style="font-size:250px">GENIUS PART</span></div>
    """
    js = (words_in([cx.q("w1"), cx.q("w2"), cx.q("w3")], 0.0, 0.12)
          + f'tl.fromTo({cx.q("w4")}, {{opacity: 0, scale: 1.6, filter: "blur(20px)"}}, {{opacity: 1, scale: 1, filter: "blur(0px)", duration: .35, ease: "expo.out"}}, {tg - 0.05:.3f});'
          + f'tl.fromTo({cx.q("spot")}, {{opacity: 0, scale: .6}}, {{opacity: 1, scale: 1, duration: .6, ease: "expo.out"}}, {tg - 0.05:.3f});'
          + shake(cx, tg + 0.1, 10))
    return scene(cx, body, "", js, glow_drift=False), [(tg, "boom")]


def bribe(b, cx):
    p = cx.pal; th, tb = cx.t("hints"), cx.t("bribe")
    body = f"""
      <div class="lbl" id="{cx.id('tag')}" style="top:300px"><span class="chip">THE BUYER · ANDRÉ POISSON</span></div>
      <div id="{cx.id('pm')}" style="position:absolute;left:120px;top:560px">{man_svg(cx.id('pms'), 360, coat="#3c4a5e", hat="#2a2f38", bowler=True, glasses=True, tache=False)}</div>
      <div id="{cx.id('q')}" style="position:absolute;left:150px;top:400px;width:120px;height:120px;border-radius:50%;background:{p['paper']};color:#1d1a16;font:900 90px 'Archivo Black';display:flex;align-items:center;justify-content:center">?</div>
      <div id="{cx.id('lm')}" style="position:absolute;left:600px;top:560px">{man_svg(cx.id('lms'), 360)}</div>
      <div id="{cx.id('env')}" style="position:absolute;left:330px;top:930px;width:420px;height:230px">
        <div style="position:absolute;inset:0;background:#efe3c8;border-radius:16px;box-shadow:0 20px 40px rgba(0,0,0,.45)"></div>
        {note_html(cx.id('n1'), 40, -60)}{note_html(cx.id('n2'), 170, -80)}
        <div style="position:absolute;left:0;right:0;top:0;height:120px;background:#e2d3b2;clip-path:polygon(0 0,100% 0,50% 100%);border-radius:16px 16px 0 0"></div>
      </div>
      <div class="lbl" id="{cx.id('br')}" style="top:470px;font:900 64px 'Montserrat';color:{p['acc']}">A BRIBE?</div>
    """
    js = (blur_in(cx.q("tag"), 0, .4, 10) + blur_in(cx.q("pm"), 0, .6, 60)
          + f'tl.fromTo({cx.q("q")}, {{opacity: 0, scale: .3}}, {{opacity: 1, scale: 1, duration: .45, ease: "back.out(2)"}}, {cx.t("unsure", 0, 1.2) - 0.1:.3f});'
          + f'tl.fromTo({cx.q("lm")}, {{opacity: 0, x: 300}}, {{opacity: 1, x: 0, duration: .6, ease: "expo.out"}}, {th - 0.5:.3f});'
          + f'tl.fromTo({cx.q("env")}, {{opacity: 0, x: 420, rotation: 14}}, {{opacity: 1, x: 0, rotation: -4, duration: .6, ease: "expo.out"}}, {tb - 0.35:.3f});'
          + f'tl.fromTo({cx.q("br")}, {{opacity: 0, scale: 1.5}}, {{opacity: 1, scale: 1, duration: .3, ease: "expo.out"}}, {tb:.3f});'
          + f'tl.set([{cx.q("q")}, {cx.q("lm")}, {cx.q("env")}, {cx.q("br")}], {{opacity: 0}}, 0);')
    return scene(cx, body, NOTE_CSS, js), [(tb - 0.35, "whoosh"), (tb + 0.05, "coin")]


def convinced(b, cx):
    p = cx.pal; tc, tw = cx.t("convinced"), cx.t("who")
    body = f"""
      <div id="{cx.id('pm')}" style="position:absolute;left:370px;top:290px">{man_svg(cx.id('pms'), 340, coat="#3c4a5e", hat="#2a2f38", bowler=True, glasses=True, tache=False)}</div>
      <div class="stamp" id="{cx.id('ok')}" style="left:230px;top:700px;font-size:92px;border-color:{p['good']};color:{p['good']}">IT'S REAL ✓</div>
      <div class="card" id="{cx.id('qt')}" style="left:110px;top:900px;width:860px;padding:34px 40px;text-align:center;font:900 italic 62px 'Playfair Display';line-height:1.12">“Who would fake asking for a <span style="color:{p['stamp']}">bribe?</span>”</div>
    """
    js = (blur_in(cx.q("pm"), 0, .6, 60)
          + f'tl.set([{cx.q("ok")}, {cx.q("qt")}], {{opacity: 0}}, 0);' + slam(cx.q("ok"), tc, -6)
          + f'tl.fromTo({cx.q("qt")}, {{opacity: 0, y: 60, filter: "blur(12px)"}}, {{opacity: 1, y: 0, filter: "blur(0px)", duration: .6, ease: "expo.out"}}, {tw - 0.1:.3f});')
    return scene(cx, body, "", js), [(tc + 0.24, "stamp")]


def flee(b, cx):
    p = cx.pal; tf, tv, tc = cx.t("flees"), cx.t("vienna"), cx.t("cash")
    pts = [(250, 900), (830, 700)]
    body = f"""
      <div class="lbl" id="{cx.id('tag')}" style="top:300px"><span class="chip">HE PAYS</span></div>
      <div class="card" id="{cx.id('map')}" style="left:110px;top:440px;width:860px;height:680px;background:#14243a;border:4px solid {p['acc']}55;overflow:hidden">
        <div style="position:absolute;inset:0;background-image:radial-gradient(#ffffff22 2px, transparent 2px);background-size:34px 34px"></div>
      </div>
      <svg width="1080" height="1920" style="position:absolute;left:0;top:0"><path id="{cx.id('route')}" d="M250 900 Q540 560 830 700" fill="none" stroke="{p['acc']}" stroke-width="8" stroke-dasharray="20 16" pathLength="1000" stroke-dashoffset="1000"/></svg>
      <div id="{cx.id('p1')}" style="position:absolute;left:220px;top:870px;width:60px;height:60px;border-radius:50%;background:{p['ink']};border:10px solid {p['stamp']}"></div>
      <div class="lbl" id="{cx.id('l1')}" style="top:950px;left:-560px;font-size:44px">PARIS</div>
      <div id="{cx.id('p2')}" style="position:absolute;left:800px;top:670px;width:60px;height:60px;border-radius:50%;background:{p['ink']};border:10px solid {p['good']}"></div>
      <div class="lbl" id="{cx.id('l2')}" style="top:560px;left:560px;font-size:44px">VIENNA</div>
      <div id="{cx.id('case')}" style="position:absolute;left:170px;top:760px">{suitcase_svg(cx.id('cs'), 160)}</div>
      {note_html(cx.id('n1'), 640, 600, cls="fly")}{note_html(cx.id('n2'), 700, 560, cls="fly")}{note_html(cx.id('n3'), 760, 620, cls="fly")}
    """
    t0 = max(tf - 0.2, 0.6)
    js = (blur_in(cx.q("tag"), 0, .4, 10) + blur_in(cx.q("map"), 0, .5, 40, .97)
          + blur_in(cx.q("p1"), .2, .4, 0, .5) + blur_in(cx.q("l1"), .3, .4, 10)
          + f'tl.to({cx.q("route")}, {{strokeDashoffset: 0, duration: 1.2, ease: "power2.inOut"}}, {t0:.3f});'
          + f'tl.fromTo({cx.q("case")}, {{x: 0, y: 0, rotation: -8}}, {{keyframes: [{{x: 290, y: -260, rotation: 6, duration: .6, ease: "power1.in"}}, {{x: 580, y: -150, rotation: -4, duration: .6, ease: "power1.out"}}]}}, {t0:.3f});'
          + f'tl.set([{cx.q("p2")}, {cx.q("l2")}], {{opacity: 0}}, 0);'
          + f'tl.fromTo({cx.q("p2")}, {{opacity: 0, scale: .3}}, {{opacity: 1, scale: 1, duration: .4, ease: "back.out(2)"}}, {max(tv, t0 + 1.0):.3f});'
          + f'tl.fromTo({cx.q("l2")}, {{opacity: 0, y: 20}}, {{opacity: 1, y: 0, duration: .4, ease: "expo.out"}}, {max(tv, t0 + 1.0) + 0.05:.3f});'
          + f'tl.set(".fly", {{opacity: 0}}, 0);'
          + "".join(f'tl.fromTo({cx.q(f"n{k}")}, {{opacity: 0, y: 60, rotation: 0, scale: .5}}, {{opacity: 1, y: {-160 - k * 40}, rotation: {(-1) ** k * 25}, scale: .8, duration: .8, ease: "power2.out"}}, {max(tc, t0 + 1.2) + k * 0.1:.3f});' for k in range(1, 4)))
    return scene(cx, body, NOTE_CSS, js), [(t0, "whoosh"), (max(tv, t0 + 1.0), "pop"), (max(tc, t0 + 1.2), "coin")]


def embarrassed(b, cx):
    p = cx.pal; te, tp = cx.t("embarrassed"), cx.t("police")
    body = f"""
      <div class="lbl" id="{cx.id('tag')}" style="top:300px"><span class="chip">AND POISSON?</span></div>
      <div id="{cx.id('pm')}" style="position:absolute;left:290px;top:420px">{man_svg(cx.id('pms'), 500, coat="#3c4a5e", hat="#2a2f38", bowler=True, glasses=True, tache=False)}</div>
      <div id="{cx.id('cop')}" style="position:absolute;left:150px;top:860px">{badge_svg(cx.id('badge'), 200)}</div>
      <div class="stamp" id="{cx.id('no')}" style="left:380px;top:930px;font-size:76px">NO REPORT</div>
    """
    js = (blur_in(cx.q("tag"), 0, .4, 10) + blur_in(cx.q("pm"), 0, .6, 60)
          + f'tl.to(["#{cx.id("pms")}-blush1", "#{cx.id("pms")}-blush2"], {{opacity: .85, duration: .5, ease: "power2.out"}}, {te:.3f});'
          + f'tl.to({cx.q("pm")}, {{y: 40, scale: .96, duration: .6, ease: "power2.out"}}, {te:.3f});'
          + f'tl.set([{cx.q("cop")}, {cx.q("no")}], {{opacity: 0}}, 0);'
          + f'tl.fromTo({cx.q("cop")}, {{opacity: 0, scale: .4}}, {{opacity: 1, scale: 1, duration: .45, ease: "back.out(1.7)"}}, {tp - 0.45:.3f});'
          + slam(cx.q("no"), round(tp + 0.1, 3), -10))
    return scene(cx, body, "", js), [(tp + 0.34, "stamp")]


def again(b, cx):
    p = cx.pal; tb, ta = cx.t("back"), cx.t("again")
    body = f"""
      <div class="lbl" id="{cx.id('tag')}" style="top:300px"><span class="chip">A MONTH LATER</span></div>
      <div id="{cx.id('tw')}" style="position:absolute;left:330px;top:450px">{tower_svg(cx.id('tws'), 420)}</div>
      <div id="{cx.id('man')}" style="position:absolute;left:130px;top:800px">{man_svg(cx.id('mans'), 320)}</div>
      <div id="{cx.id('sign')}" style="position:absolute;left:520px;top:700px;padding:26px 36px;background:{p['paper']};color:#1d1a16;border-radius:16px;font:900 64px 'Archivo Black';line-height:1;text-align:center;box-shadow:0 20px 40px rgba(0,0,0,.45)">FOR SALE<br/><span style="color:{p['stamp']};font-size:84px">AGAIN</span></div>
    """
    js = (blur_in(cx.q("tag"), 0, .4, 10) + blur_in(cx.q("tw"), 0, .6, 60)
          + f'tl.fromTo({cx.q("man")}, {{opacity: 0, x: -300}}, {{opacity: 1, x: 0, duration: .7, ease: "expo.out"}}, {max(tb - 0.3, 0.2):.3f});'
          + f'tl.set({cx.q("sign")}, {{opacity: 0}}, 0);'
          + f'tl.fromTo({cx.q("sign")}, {{opacity: 0, y: -400, rotation: -20}}, {{opacity: 1, y: 0, rotation: 6, duration: .6, ease: "back.out(1.4)"}}, {ta - 0.5:.3f});'
          + punch(cx, ta, 1.07))
    return scene(cx, body, "", js), [(ta - 0.2, "thud")]


def outro(b, cx):
    p = cx.pal; tq, tf = cx.t("fallen"), cx.t("follow")
    loop_t = max(cx.dur - 0.45, tf + 0.8)
    body = f"""
      <div id="{cx.id('main')}" style="position:absolute;inset:0">
        <div class="head" id="{cx.id('q1')}" style="top:380px;font-size:96px">Would you have</div>
        <div class="head hl" id="{cx.id('q2')}" style="top:490px;font-size:116px">FALLEN FOR IT?</div>
        <div style="position:absolute;left:0;right:0;top:720px;display:flex;justify-content:center;gap:40px">
          <div id="{cx.id('yes')}" style="width:300px;padding:30px 0;border-radius:24px;background:{p['good']};color:#08130c;font:900 72px 'Archivo Black';text-align:center">YES</div>
          <div id="{cx.id('no')}" style="width:300px;padding:30px 0;border-radius:24px;background:{p['stamp']};color:#fff;font:900 72px 'Archivo Black';text-align:center">NO</div>
        </div>
        <div class="lbl" id="{cx.id('cm')}" style="top:900px;font-size:40px;color:{p['ink']}">TELL ME IN THE COMMENTS</div>
        <div class="lbl" id="{cx.id('fol')}" style="top:990px"><span class="chip" style="font-size:38px">FOLLOW FOR MORE FINANCE HISTORY</span></div>
      </div>
      <div id="{cx.id('loop')}" style="position:absolute;inset:0">
        <div class="bg"></div>{hook_markup(cx, 'h')}
      </div>
    """
    js = (words_in([cx.q("q1"), cx.q("q2")], 0, 0.14)
          + f'tl.fromTo({cx.q("yes")}, {{opacity: 0, y: 50}}, {{opacity: 1, y: 0, duration: .5, ease: "back.out(1.6)"}}, {tq + 0.1:.3f});'
          + f'tl.fromTo({cx.q("no")}, {{opacity: 0, y: 50}}, {{opacity: 1, y: 0, duration: .5, ease: "back.out(1.6)"}}, {tq + 0.2:.3f});'
          + blur_in(cx.q("cm"), tq + 0.35, .4, 10)
          + f'tl.set({cx.q("fol")}, {{opacity: 0}}, 0);'
          + f'tl.fromTo({cx.q("fol")}, {{opacity: 0, scale: .7}}, {{opacity: 1, scale: 1, duration: .45, ease: "back.out(1.8)"}}, {tf - 0.05:.3f});'
          + f'tl.set({cx.q("loop")}, {{opacity: 0}}, 0);'
          + f'tl.to({cx.q("main")}, {{opacity: 0, filter: "blur(8px)", duration: .22, ease: "power2.in"}}, {loop_t:.3f});'
          + f'tl.to({cx.q("loop")}, {{opacity: 1, duration: {cx.dur - loop_t - 0.12:.3f}, ease: "power2.out"}}, {loop_t + 0.08:.3f});')
    return scene(cx, body, "", js), [(tq + 0.1, "pop"), (tq + 0.2, "pop"), (tf, "pop")]


# ---------------------------------------------------------------- captions + chrome
def captions_html(groups, total, p):
    divs, js = [], []
    for gi, g in enumerate(groups):
        gid = f"cap-g{gi}"
        spans = " ".join(f'<span id="{gid}-w{k}" class="w">{t["text"]}</span>' for k, t in enumerate(g))
        divs.append(f'<div id="{gid}" class="grp">{spans}</div>')
        a, z = max(g[0]["start"], 0.12 if gi == 0 else 0), g[-1]["end"]
        js.append(f'tl.set("#{gid}", {{visibility: "visible"}}, {a:.3f});'
                  f'tl.fromTo("#{gid}", {{opacity: 0, y: 14, scale: .96}}, {{opacity: 1, y: 0, scale: 1, duration: .12, ease: "power3.out"}}, {a:.3f});'
                  f'tl.set("#{gid}", {{opacity: 0, visibility: "hidden"}}, {z:.3f});')
        for k, t in enumerate(g):
            js.append(f'tl.set("#{gid}-w{k}", {{color: "{p["cap_hi"]}"}}, {t["start"]:.3f}); tl.set("#{gid}-w{k}", {{color: "#ffffff"}}, {t["end"]:.3f});')
    return f"""<template>
  <style>
    #root {{ position: absolute; inset: 0; pointer-events: none; }}
    .grp {{ position: absolute; left: 70px; right: 70px; top: 1330px; text-align: center; font: 900 68px 'Montserrat', sans-serif;
            text-transform: uppercase; letter-spacing: .01em; line-height: 1.1; color: #fff;
            -webkit-text-stroke: 12px #0a0a0a; paint-order: stroke fill; text-shadow: 0 8px 22px rgba(0,0,0,.55); opacity: 0; visibility: hidden; }}
    .w {{ display: inline-block; }}
  </style>
  <div id="root" data-composition-id="captions" data-width="{W}" data-height="{H}">
    {''.join(divs)}
  </div>
  <script>
    (function () {{
      const tl = gsap.timeline({{ paused: true }});
      {''.join(js)}
      window.__timelines = window.__timelines || {{}};
      window.__timelines["captions"] = tl;
    }})();
  </script>
</template>
"""


def chrome_html(total, p, story):
    noise = ("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='300' height='300'>"
             "<filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='2' seed='7'/><feColorMatrix values='0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 .55 0'/></filter>"
             "<rect width='300' height='300' filter='url(%23n)'/></svg>")
    return f"""<template>
  <style>
    #root {{ position: absolute; inset: 0; pointer-events: none; }}
    #chrome-grain {{ position: absolute; inset: 0; background-image: url("{noise}"); opacity: .07; mix-blend-mode: overlay; }}
    #chrome-vig {{ position: absolute; inset: 0; background: radial-gradient(110% 75% at 50% 45%, rgba(0,0,0,0) 55%, rgba(0,0,0,.55) 100%); }}
    #chrome-brand {{ position: absolute; left: 0; right: 0; top: 214px; text-align: center; }}
    #chrome-brand span {{ display: inline-flex; align-items: center; gap: 12px; padding: 10px 24px 10px 12px; border-radius: 999px;
                          background: rgba(10,12,18,.72); border: 3px solid #e8b248; color: #f6ecd4; font: 900 26px 'Montserrat'; letter-spacing: .14em; }}
    #chrome-brand i {{ width: 34px; height: 34px; border-radius: 50%; background: radial-gradient(circle at 35% 35%, #ffe08a, #c98a1e); color: #5a3a06;
                       font: 900 22px 'Archivo Black'; font-style: normal; display: flex; align-items: center; justify-content: center; }}
  </style>
  <div id="root" data-composition-id="chrome" data-width="{W}" data-height="{H}" data-no-timeline>
    <div id="chrome-vig"></div>
    <div id="chrome-grain"></div>
    {"" if story.get("brand_late") else f'<div id="chrome-brand"><span><i data-layout-ignore>D</i>DOOLIAN DOLLARS{(" · " + story["series"]) if story.get("series") else ""}</span></div>'}
  </div>
</template>
"""
