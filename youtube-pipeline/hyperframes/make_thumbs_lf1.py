"""Thumbnails (1280x720) for long-form #1: how Premier League clubs make money."""
import sys
import subprocess, os
from paycheck2 import person
from longform import tile, CLUBS

P = lambda s: s
GOLD, RED, GREEN = "#ffc14d", "#ff2d3d", "#2fdc7a"
HEAD = ('<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@800;900&display=block" rel="stylesheet">'
        '<style>*{margin:0;box-sizing:border-box}body{width:1280px;height:720px;overflow:hidden;font-family:Montserrat;background:#050914}'
        '.t{position:absolute;font-weight:900;white-space:nowrap;line-height:.95;-webkit-text-stroke:10px #000;paint-order:stroke fill}</style>')
BG = ('<div style="position:absolute;inset:0;background:radial-gradient(90% 90% at 30% 40%,#1c3470 0%,#070b18 70%)"></div>'
      '<div style="position:absolute;inset:0;background:radial-gradient(circle,rgba(255,255,255,.06) 0 2px,rgba(0,0,0,0) 3px) 0 0/40px 40px"></div>')


def coins(x, y, n=7):
    return "".join(f'<div style="position:absolute;left:{x + (k % 2) * 6}px;top:{y - k * 22}px;width:150px;height:44px;border-radius:50%;'
                   f'background:linear-gradient(180deg,#ffd76a,#c8901e);border:4px solid #7a5310;box-shadow:0 6px 12px rgba(0,0,0,.5)"></div>' for k in range(n))


def owner(x, y, s):
    return f'<div style="position:absolute;left:{x}px;top:{y}px">' + person(P, 0, 0, s, shirt="#1d2333", suit="#1d2333", hair="#c9c9c9", sid="o") + '</div>'


A = (BG + '<div class="t" style="left:60px;top:70px;font-size:50px;color:#fff">PREMIER LEAGUE CLUBS MAKE</div>'
     f'<div class="t" style="left:50px;top:150px;font-size:210px;color:{GOLD}">£7BN</div>'
     f'<div style="position:absolute;left:60px;top:400px;padding:14px 30px;border-radius:20px;background:{RED};font-weight:900;font-size:76px;color:#fff;'
     'transform:rotate(-3deg);box-shadow:0 14px 34px rgba(0,0,0,.6)">BUT LOST £948M</div>'
     + coins(860, 640, 8) + coins(1100, 660, 6) + owner(930, 150, .9)
     + '<div class="t" style="left:1140px;top:90px;font-size:140px;color:#fff">?!</div>')

grid = "".join(f'<div style="position:absolute;left:{40 + (k % 10) * 122}px;top:{(k // 10) * 122 + 430}px;transform:scale(.72);transform-origin:0 0">{tile(*c)}</div>'
               for k, c in enumerate(CLUBS))
B = (BG + grid + '<div style="position:absolute;left:0;right:0;top:440px;height:280px;background:linear-gradient(180deg,rgba(5,9,20,.2),rgba(5,9,20,.75))"></div>'
     '<div class="t" style="left:0;right:0;text-align:center;top:60px;font-size:150px;color:#fff">WHERE DOES</div>'
     f'<div class="t" style="left:0;right:0;text-align:center;top:205px;font-size:150px;color:{GOLD}">£7BN GO?</div>')

C = (BG + '<div style="position:absolute;left:0;top:0;width:640px;height:720px;background:linear-gradient(160deg,rgba(47,220,122,.25),rgba(0,0,0,0))"></div>'
     '<div style="position:absolute;left:640px;top:0;width:640px;height:720px;background:linear-gradient(200deg,rgba(255,45,61,.3),rgba(0,0,0,0))"></div>'
     '<div style="position:absolute;left:636px;top:0;width:8px;height:720px;background:#fff"></div>'
     f'<div class="t" style="left:0;width:640px;text-align:center;top:80px;font-size:80px;color:{GREEN}">MONEY IN</div>'
     f'<div class="t" style="left:0;width:640px;text-align:center;top:200px;font-size:140px;color:#fff">£6.8BN</div>'
     f'<div class="t" style="left:640px;width:640px;text-align:center;top:80px;font-size:80px;color:{RED}">WAGES</div>'
     f'<div class="t" style="left:640px;width:640px;text-align:center;top:200px;font-size:140px;color:#fff">£4.4BN</div>'
     + coins(245, 540, 6)
     + '<div style="position:absolute;left:880px;top:340px;width:150px;height:240px">'
       '<svg width="240" height="240" viewBox="0 0 100 100" style="margin-left:-45px"><path d="M50 8 L50 70 M28 50 L50 74 L72 50" stroke="#ff2d3d" stroke-width="14" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg></div>'
     f'<div style="position:absolute;left:0;right:0;top:600px;text-align:center"><span style="display:inline-block;padding:8px 26px;border-radius:16px;background:{GOLD};'
     'font-weight:900;font-size:52px;color:#1a1208">WHERE IT ALL GOES</span></div>')

out = os.path.abspath(sys.argv[1])
for name, body in (("A", A), ("B", B), ("C", C)):
    open(f"{out}/lf1_thumb_{name}.html", "w").write(f"<html><head>{HEAD}</head><body>{body}</body></html>")
js = """const { chromium } = require('playwright');
(async () => { const br = await chromium.launch(); const pg = await br.newPage({viewport: {width: 1280, height: 720}});
for (const n of ['A','B','C']) { await pg.goto('file://' + process.argv[2] + '/lf1_thumb_' + n + '.html'); await pg.waitForTimeout(1500);
await pg.screenshot({path: process.argv[2] + '/lf1_thumb_' + n + '.png'}); } await br.close(); })();"""
subprocess.run(["node", "-e", js, "x", out], check=True)
for n in "ABC": os.remove(f"{out}/lf1_thumb_{n}.html")
