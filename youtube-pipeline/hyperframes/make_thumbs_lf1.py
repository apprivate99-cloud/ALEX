"""Thumbnails for long-form #1 (how Premier League clubs make money), rendered as cinematic HTML scenes.

Night stadium (perspective pitch, crowd tiers, floodlights with volumetric beams), 3D extruded type, flying generic banknotes,
film grain + vignette. Output: 1920x1080 JPEGs (YouTube accepts 16:9, < 2MB).  Usage: python3 make_thumbs_lf1.py <outdir>
"""
import os, sys, random, subprocess
from PIL import Image

GOLD = "#ffc23d"
FONT = '<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@800;900&family=Anton&display=block" rel="stylesheet">'
CSS = """<style>*{margin:0;box-sizing:border-box}body{width:1280px;height:720px;overflow:hidden;background:#02040a;font-family:Montserrat}
.abs{position:absolute}
.x3d{font-family:Anton,Montserrat;font-weight:400;line-height:.9;white-space:nowrap;letter-spacing:.01em}
</style>"""


def extrude(depth, col, glow):
    """Layered text-shadow: a solid 3D extrusion plus a dark drop shadow and a coloured glow."""
    sh = [f"{i * .6:.1f}px {i:.0f}px 0 {col}" for i in range(1, depth + 1)]
    sh += [f"{depth * .6 + 4:.0f}px {depth + 10}px 18px rgba(0,0,0,.85)", f"0 0 60px {glow}"]
    return "text-shadow:" + ",".join(sh)


def gold_text(txt, size, x, y, w=None, align="left", rot=0):
    """Metallic gold face (gradient-clipped) on top of a brown extrusion layer."""
    box = f"left:{x}px;top:{y}px;" + (f"width:{w}px;text-align:{align};" if w else "")
    base = f'<div class="abs x3d" style="{box}font-size:{size}px;color:#7a4b06;{extrude(14, "#5c3803", "rgba(255,190,60,.55)")};transform:rotate({rot}deg)">{txt}</div>'
    face = (f'<div class="abs x3d" style="{box}font-size:{size}px;background:linear-gradient(180deg,#fff6c9 0%,#ffd45a 30%,#f0a713 55%,#ffd96b 75%,#c27d06 100%);'
            f'-webkit-background-clip:text;background-clip:text;color:transparent;transform:rotate({rot}deg)">{txt}</div>')
    return base + face


def plain_text(txt, size, x, y, col, ecol, w=None, align="left", rot=0, glow="rgba(0,0,0,0)"):
    box = f"left:{x}px;top:{y}px;" + (f"width:{w}px;text-align:{align};" if w else "")
    return f'<div class="abs x3d" style="{box}font-size:{size}px;color:{col};{extrude(10, ecol, glow)};transform:rotate({rot}deg)">{txt}</div>'


def stadium(seed=3, tint="rgba(40,90,200,.35)"):
    rnd = random.Random(seed)
    # sky + far stand glow
    out = [f'<div class="abs" style="inset:0;background:radial-gradient(120% 80% at 50% 0%,#14244f 0%,#070b1c 55%,#02040a 100%)"></div>',
           f'<div class="abs" style="inset:0;background:radial-gradient(60% 40% at 50% 62%,{tint},rgba(0,0,0,0) 70%)"></div>']
    # crowd tiers: bands of tiny lit dots (phone lights / faces) with perspective
    for k, (top, h, op) in enumerate(((250, 90, .55), (330, 110, .7), (430, 120, .8))):
        dots = "".join(f'<div class="abs" style="left:{rnd.randint(-20, 1300)}px;top:{rnd.randint(0, h)}px;width:{rnd.choice((2, 3, 3, 4))}px;height:{rnd.choice((2, 3, 4))}px;'
                       f'border-radius:50%;background:rgba({rnd.choice(("255,230,200", "200,220,255", "255,90,90", "255,255,255"))},{rnd.uniform(.3, .9):.2f})"></div>'
                       for _ in range(520))
        out.append(f'<div class="abs" style="left:-40px;right:-40px;top:{top}px;height:{h}px;background:linear-gradient(180deg,#0c1124,#161c33);'
                   f'opacity:{op};filter:blur({.6 - k * .2:.1f}px)">{dots}</div>'
                   f'<div class="abs" style="left:-40px;right:-40px;top:{top + h - 6}px;height:6px;background:rgba(255,255,255,.08)"></div>')
    # advertising LED board
    out.append('<div class="abs" style="left:-40px;right:-40px;top:548px;height:26px;background:linear-gradient(90deg,#0a2a6a,#1f5fd0,#0a2a6a);box-shadow:0 0 30px rgba(60,120,255,.6)"></div>')
    # perspective pitch with mowing stripes
    out.append('<div class="abs" style="left:-600px;right:-600px;top:560px;height:700px;transform:perspective(500px) rotateX(58deg);transform-origin:50% 0;'
               'background:repeating-linear-gradient(90deg,#1f7a36 0 120px,#1a6b2f 120px 240px);box-shadow:inset 0 0 200px rgba(0,0,0,.7)"></div>'
               '<div class="abs" style="left:0;right:0;top:560px;height:160px;background:linear-gradient(180deg,rgba(0,0,0,.35),rgba(0,0,0,0) 40%,rgba(0,0,0,.55))"></div>')
    # floodlights: towers, bright flares and volumetric beams
    for x, flip in ((150, 1), (1130, -1)):
        out.append(f'<div class="abs" style="left:{x - 60}px;top:40px;width:120px;height:50px;border-radius:8px;background:#fff;box-shadow:0 0 40px #fff,0 0 120px #bcd4ff,0 0 260px rgba(150,190,255,.8);'
                   f'background-image:radial-gradient(circle,#fff 0 6px,#dfe9ff 7px) ;background-size:20px 20px"></div>'
                   f'<div class="abs" style="left:{x - 520}px;top:60px;width:1040px;height:900px;background:conic-gradient(from {180 - flip * 22}deg at 50% 0%,'
                   f'rgba(0,0,0,0) 0deg,rgba(190,215,255,.16) 10deg,rgba(190,215,255,.05) 26deg,rgba(0,0,0,0) 34deg);filter:blur(6px);mix-blend-mode:screen"></div>')
    return "".join(out)


def finish():
    """Vignette, grain and a subtle colour grade on top of everything."""
    return ('<div class="abs" style="inset:0;background:radial-gradient(85% 85% at 50% 45%,rgba(0,0,0,0) 55%,rgba(0,0,0,.75) 100%);pointer-events:none"></div>'
            '<svg class="abs" width="1280" height="720" style="left:0;top:0;opacity:.13;mix-blend-mode:overlay"><filter id="g"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" stitchTiles="stitch"/></filter>'
            '<rect width="1280" height="720" filter="url(#g)"/></svg>')


def note(x, y, w, rot, blur=0, val="50", hue=("#6a2bb0", "#c24cc9")):
    """Generic banknote (not a replica of any real note): guilloche pattern, value numerals, foil strip."""
    h = int(w * .52)
    return (f'<div class="abs" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;border-radius:{w // 40}px;transform:rotate({rot}deg);filter:blur({blur}px) drop-shadow(0 {w // 14}px {w // 12}px rgba(0,0,0,.6));'
            f'background:repeating-radial-gradient(circle at 30% 50%,rgba(255,255,255,.12) 0 2px,rgba(255,255,255,0) 2px 7px),linear-gradient(135deg,{hue[0]},{hue[1]} 60%,{hue[0]});'
            f'border:{max(2, w // 60)}px solid rgba(255,255,255,.55);overflow:hidden">'
            f'<div class="abs" style="left:{w * .62:.0f}px;top:0;width:{w * .07:.0f}px;height:100%;background:linear-gradient(180deg,#fff7c9,#d9a730,#fff3b0,#b98316)"></div>'
            f'<div class="abs" style="left:{w * .06:.0f}px;top:{h * .08:.0f}px;font:900 {h * .34:.0f}px Montserrat;color:rgba(255,255,255,.92)">£{val}</div>'
            f'<div class="abs" style="right:{w * .05:.0f}px;bottom:{h * .06:.0f}px;font:900 {h * .26:.0f}px Montserrat;color:rgba(255,255,255,.75)">{val}</div>'
            f'<div class="abs" style="left:{w * .72:.0f}px;top:{h * .2:.0f}px;width:{h * .55:.0f}px;height:{h * .55:.0f}px;border-radius:50%;border:{max(2, w // 80)}px solid rgba(255,255,255,.35)"></div></div>')


def coin(x, y, d, rot=0, blur=0):
    return (f'<div class="abs" style="left:{x}px;top:{y}px;width:{d}px;height:{d}px;border-radius:50%;transform:rotate({rot}deg);filter:blur({blur}px) drop-shadow(0 10px 14px rgba(0,0,0,.6));'
            f'background:radial-gradient(circle at 35% 30%,#fff2b3,#f3b52a 45%,#a96c08 80%);border:{d // 14}px solid #c98d12;display:flex;align-items:center;justify-content:center;'
            f'font:900 {d * .5:.0f}px Montserrat;color:#8a5806;text-shadow:0 2px 0 #ffe59a">£</div>')


def ball(x, y, d, rot=0):
    """Classic football: white sphere with shading and dark pentagon patches (SVG)."""
    return (f'<svg class="abs" style="left:{x}px;top:{y}px;transform:rotate({rot}deg);filter:drop-shadow(0 30px 40px rgba(0,0,0,.7))" width="{d}" height="{d}" viewBox="0 0 100 100">'
            '<defs><radialGradient id="bs" cx="35%" cy="30%" r="75%"><stop offset="0" stop-color="#fff"/><stop offset=".6" stop-color="#e6e9ef"/><stop offset="1" stop-color="#8c94a6"/></radialGradient>'
            '<clipPath id="bc"><circle cx="50" cy="50" r="48"/></clipPath></defs><circle cx="50" cy="50" r="48" fill="url(#bs)"/>'
            '<g clip-path="url(#bc)" fill="#15171c"><polygon points="50,33 63,42 58,57 42,57 37,42"/><polygon points="50,-4 60,4 56,16 44,16 40,4"/>'
            '<polygon points="86,26 98,32 96,46 84,48 78,36"/><polygon points="14,26 22,36 16,48 4,46 2,32"/><polygon points="74,74 86,72 92,84 82,96 70,90"/>'
            '<polygon points="26,74 30,90 18,96 8,84 14,72"/></g>'
            '<g clip-path="url(#bc)" stroke="#15171c" stroke-width="1.6" fill="none"><path d="M50 33 L50 16 M63 42 L78 36 M58 57 L70 74 M42 57 L30 74 M37 42 L22 36"/></g>'
            '<circle cx="50" cy="50" r="48" fill="none" stroke="rgba(0,0,0,.35)" stroke-width="1.5"/></svg>')


def arrow_down(x, y, w, h, col="#ff2a3c"):
    return (f'<svg class="abs" style="left:{x}px;top:{y}px;filter:drop-shadow(0 16px 24px rgba(0,0,0,.7)) drop-shadow(0 0 30px rgba(255,40,60,.6))" width="{w}" height="{h}" viewBox="0 0 100 160">'
            f'<defs><linearGradient id="ar" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ff6b77"/><stop offset="1" stop-color="#b3000f"/></linearGradient></defs>'
            f'<path d="M30 0 H70 V100 H98 L50 158 L2 100 H30 Z" fill="url(#ar)" stroke="#fff" stroke-width="5" stroke-linejoin="round"/></svg>')


# ---------------------------------------------------------------- designs
def design_a():
    """'£7BN' gold 3D + red 'LOST £948M' slash, ball exploding into notes on the right."""
    notes = [(820, 80, 210, -24, 0), (1010, 40, 180, 18, 0), (1080, 250, 230, -8, 0), (760, 330, 160, 30, 2), (980, 470, 200, -32, 0),
             (1160, 470, 150, 22, 3), (690, 520, 140, -12, 4), (900, -30, 130, 40, 5)]
    body = (stadium(5) + '<div class="abs" style="left:640px;top:0;width:640px;height:720px;background:radial-gradient(circle at 60% 50%,rgba(255,190,60,.35),rgba(0,0,0,0) 60%)"></div>'
            + "".join(note(x, y, w, r, b) for x, y, w, r, b in notes[4:])
            + ball(860, 190, 300, -12)
            + "".join(note(x, y, w, r, b) for x, y, w, r, b in notes[:4])
            + coin(1180, 140, 90, 20) + coin(760, 220, 70, -30, 1) + coin(1110, 610, 80, 10)
            + plain_text("PREMIER LEAGUE CLUBS MAKE", 54, 60, 60, "#ffffff", "#0b1430")
            + gold_text("£7BN", 300, 48, 120)
            + f'<div class="abs" style="left:52px;top:470px;padding:16px 34px 12px;background:linear-gradient(180deg,#ff3446,#c3001a);border:5px solid #fff;border-radius:18px;'
              'transform:rotate(-4deg);box-shadow:0 18px 40px rgba(0,0,0,.7),0 0 50px rgba(255,40,60,.55)"><span class="x3d" style="font-size:96px;color:#fff;'
              'text-shadow:0 5px 0 #7d0010">BUT LOST £948M</span></div>'
            + finish())
    return body


def design_b():
    """'WHERE DOES £7BN GO?' — notes swirl out of a stadium into the night."""
    rnd = random.Random(9)
    notes = "".join(note(rnd.choice((rnd.randint(-60, 380), rnd.randint(820, 1240))), rnd.randint(400, 700), rnd.randint(90, 170), rnd.randint(-50, 50), rnd.choice((0, 0, 2, 4)),
                         hue=rnd.choice((("#6a2bb0", "#c24cc9"), ("#0b6b5a", "#25b38f"), ("#a3401a", "#e07b2e")))) for _ in range(16))
    return (stadium(8, "rgba(255,170,60,.35)") + notes
            + ball(545, 440, 190, 15) + coin(330, 480, 90, -20) + coin(860, 520, 100, 15) + coin(1080, 420, 70, 0, 2) + coin(160, 420, 60, 0, 3)
            + plain_text("WHERE DOES", 150, 0, 40, "#ffffff", "#0b1430", w=1280, align="center")
            + gold_text("£7BN GO?", 210, 0, 175, w=1280, align="center")
            + finish())


def design_c():
    """Money in vs wages: a giant receipt printing 'WAGES £4.4BN' with a '65%' stamp, red arrow down."""
    rows = [("BROADCAST", "+£3.4BN", "#46e08a"), ("COMMERCIAL", "+£2.4BN", "#46e08a"), ("MATCHDAY", "+£1.0BN", "#46e08a"), ("WAGES", "-£4.4BN", "#e0182c")]
    receipt = ('<div class="abs" style="left:700px;top:40px;width:500px;height:700px;transform:rotate(6deg);filter:drop-shadow(0 40px 50px rgba(0,0,0,.75))">'
               '<div style="width:500px;height:640px;background:linear-gradient(180deg,#fbfbf6,#e9e7dc);padding:36px 40px;font-family:Montserrat;'
               '-webkit-mask:linear-gradient(#000,#000) top/100% calc(100% - 20px) no-repeat,radial-gradient(circle at 12px 100%,transparent 11px,#000 12px) bottom/24px 21px repeat-x">'
               '<div style="text-align:center;font:900 34px Montserrat;letter-spacing:.18em;color:#222">PREMIER LEAGUE</div>'
               '<div style="text-align:center;font:800 22px Montserrat;letter-spacing:.3em;color:#777;margin:6px 0 18px">CLUB ACCOUNTS</div>'
               '<div style="border-top:4px dashed #999;margin-bottom:14px"></div>'
               + "".join(f'<div style="display:flex;justify-content:space-between;font:900 {40 if k == 3 else 30}px Montserrat;color:{c};margin:{20 if k == 3 else 10}px {-14 if k == 3 else 0}px;padding:{"8px 14px" if k == 3 else "0"};border-radius:10px;background:{"rgba(224,24,44,.12)" if k == 3 else "none"}">'
                         f'<span style="color:#222">{a}</span><span>{v}</span></div>' for k, (a, v, c) in enumerate(rows))
               + '<div style="border-top:4px dashed #999;margin:18px 0 10px"></div>'
               '<div style="display:flex;justify-content:space-between;font:900 46px Montserrat;color:#e0182c"><span style="color:#222">LOSS</span><span>-£948M</span></div></div>'
               '</div>')
    return (stadium(12, "rgba(255,50,70,.3)") + receipt
            + coin(600, 600, 95, -15) + coin(80, 625, 75, 20, 1)
            + plain_text("WHERE THE", 120, 60, 70, "#ffffff", "#0b1430")
            + plain_text("MONEY", 200, 52, 190, "#ffffff", "#0b1430")
            + gold_text("GOES", 230, 52, 390)
            + arrow_down(500, 420, 120, 195)
            + finish())


def render(outdir):
    outdir = os.path.abspath(outdir)
    designs = {"A": design_a(), "B": design_b(), "C": design_c()}
    for n, body in designs.items():
        open(f"{outdir}/lf1_thumb_{n}.html", "w").write(f"<html><head>{FONT}{CSS}</head><body>{body}</body></html>")
    js = """const { chromium } = require('playwright');
(async () => { const br = await chromium.launch(); const pg = await br.newPage({viewport: {width: 1280, height: 720}, deviceScaleFactor: 1.5});
for (const n of process.argv[3].split(',')) { await pg.goto('file://' + process.argv[2] + '/lf1_thumb_' + n + '.html'); await pg.waitForTimeout(2500);
await pg.screenshot({path: process.argv[2] + '/lf1_thumb_' + n + '.png'}); } await br.close(); })();"""
    subprocess.run(["node", "-e", js, "x", outdir, ",".join(designs)], check=True)
    for n in designs:
        os.remove(f"{outdir}/lf1_thumb_{n}.html")
        p = f"{outdir}/lf1_thumb_{n}.png"
        Image.open(p).convert("RGB").save(p.replace(".png", ".jpg"), quality=92)
        os.remove(p)


if __name__ == "__main__":
    render(sys.argv[1])
