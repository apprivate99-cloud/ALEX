"""The fortune buried in a Welsh rubbish dump: James Howells' lost bitcoin hard drive."""
import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from kit2 import *
import kit
kit.ERA = "1920s"; kit.COIN_SYM = ""

BTC, BTC_D = (247, 170, 40), (170, 100, 10)
SKY_DAY, SKY_DUSK = (150, 200, 235), (60, 70, 110)
DIRT, DIRT_D = (110, 86, 62), (70, 54, 40)
HOODIE = (60, 90, 140)
SURFACE = 700           # world y of the ground in the dive shot
DRIVE_Y = 3700          # world y of the buried hard drive


# ---------------- props ----------------
def btc_coin(d, x, y, r, a=255):
    d.ellipse((x - r, y - r, x + r, y + r), fill=BTC_D + (a,))
    d.ellipse((x - r * 0.88, y - r * 0.88, x + r * 0.88, y + r * 0.88), fill=BTC + (a,))
    d.text((x, y + r * 0.04), "B", font=F("sans_black", max(int(r * 1.15), 6)), fill=(255, 250, 236, a), anchor="mm")
    for dx in (-0.14, 0.12):
        d.line([(x + r * dx, y - r * 0.72), (x + r * dx, y + r * 0.74)], fill=(255, 250, 236, a), width=max(int(r * 0.11), 2))


def hard_drive(d, x, y, s, glow=0.0, label=True):
    if glow > 0:
        for k in range(6, 0, -1):
            r = 140 * s + k * 26 * s; d.ellipse((x - r, y - r * 0.7, x + r, y + r * 0.7), fill=BTC + (int(22 * glow),))
    d.rounded_rectangle((x - 120 * s, y - 80 * s, x + 120 * s, y + 80 * s), int(18 * s), fill=(70, 74, 84), outline=(30, 32, 38), width=max(int(6 * s), 2))
    d.rounded_rectangle((x - 100 * s, y - 60 * s, x + 100 * s, y + 20 * s), int(10 * s), fill=(160, 166, 178))
    d.ellipse((x + 70 * s, y + 40 * s, x + 92 * s, y + 62 * s), fill=(80, 220, 120))
    if label:
        f = fit(d, "8,000 BTC", "sans_black", max(int(40 * s), 6), 168 * s); l, t_, r, b = d.textbbox((0, 0), "8,000 BTC", font=f)
        d.text((x - (l + r) / 2, y - 20 * s - (t_ + b) / 2), "8,000 BTC", font=f, fill=(30, 32, 38))


def bin_bag(d, x, y, s, a=255):
    d.ellipse((x - 110 * s, y - 120 * s, x + 110 * s, y + 90 * s), fill=(24, 24, 28, a))
    d.polygon([(x - 40 * s, y - 110 * s), (x, y - 170 * s), (x + 40 * s, y - 110 * s)], fill=(24, 24, 28, a))
    d.ellipse((x - 18 * s, y - 130 * s, x + 18 * s, y - 100 * s), fill=(220, 200, 60, a))
    d.arc((x - 70 * s, y - 70 * s, x + 30 * s, y + 30 * s), 200, 300, fill=(70, 70, 80, a), width=max(int(6 * s), 2))


def laptop(d, x, y, s, screen=(40, 60, 90)):
    d.rounded_rectangle((x - 160 * s, y - 220 * s, x + 160 * s, y), int(12 * s), fill=(50, 52, 60))
    d.rectangle((x - 140 * s, y - 200 * s, x + 140 * s, y - 20 * s), fill=screen)
    d.polygon([(x - 200 * s, y), (x + 200 * s, y), (x + 230 * s, y + 30 * s), (x - 230 * s, y + 30 * s)], fill=(90, 94, 104))


def lorry(d, x, y, s):
    d.rectangle((x - 200 * s, y - 150 * s, x + 80 * s, y), fill=(60, 140, 80))
    d.rectangle((x + 80 * s, y - 110 * s, x + 200 * s, y), fill=(40, 110, 60))
    d.rectangle((x + 110 * s, y - 95 * s, x + 185 * s, y - 50 * s), fill=(190, 220, 240))
    for wx in (x - 140 * s, x + 130 * s):
        d.ellipse((wx - 40 * s, y - 30 * s, wx + 40 * s, y + 50 * s), fill=(30, 30, 34)); d.ellipse((wx - 16 * s, y - 6 * s, wx + 16 * s, y + 26 * s), fill=(150, 150, 156))
    d.text((x - 60 * s, y - 75 * s), "REFUSE", font=F("sans_black", max(int(40 * s), 6)), fill=(240, 240, 230), anchor="mm")


def james(d, x, y, s, t, mood="happy", arm=None):
    merchant(d, x, y, s, t, mood, coat=HOODIE, hat=False, beard=True, arm=arm, tie=HOODIE)
    hy = y + math.sin(t * 5 + x) * 4 * s - 410 * s
    d.chord((x - 62 * s, hy - 72 * s, x + 62 * s, hy + 6 * s), 180, 360, fill=(70, 46, 30))   # short dark hair


def shovel(d, x, y, s, ang=0.0):
    ca, sa = math.cos(ang), math.sin(ang)
    P = lambda px, py: (x + px * ca - py * sa, y + px * sa + py * ca)
    d.line([P(0, -300 * s), P(0, 60 * s)], fill=(150, 100, 50), width=max(int(18 * s), 3))
    d.polygon([P(-60 * s, 60 * s), P(60 * s, 60 * s), P(50 * s, 200 * s), P(0, 240 * s), P(-50 * s, 200 * s)], fill=(160, 166, 178))
    d.line([P(-40 * s, -300 * s), P(40 * s, -300 * s)], fill=(150, 100, 50), width=max(int(18 * s), 3))


def rubbish_items(seed=7, n=180, top=SURFACE + 20, bottom=DRIVE_Y + 300):
    rng = np.random.default_rng(seed); items = []
    for _ in range(n):
        items.append((rng.integers(0, 5), rng.uniform(-40, W + 40), rng.uniform(top, bottom), rng.uniform(0.6, 1.3), rng.uniform(0, 6.28)))
    return items
ITEMS = rubbish_items()


def draw_item(d, kind, x, y, s, rot):
    if kind == 0: bin_bag(d, x, y, 0.55 * s)
    elif kind == 1: d.ellipse((x - 60 * s, y - 60 * s, x + 60 * s, y + 60 * s), fill=(30, 30, 30)); d.ellipse((x - 28 * s, y - 28 * s, x + 28 * s, y + 28 * s), fill=DIRT)   # tyre
    elif kind == 2: d.rectangle((x - 70 * s, y - 50 * s, x + 70 * s, y + 50 * s), fill=(190, 150, 100), outline=(120, 90, 60), width=4)  # box
    elif kind == 3: d.rounded_rectangle((x - 22 * s, y - 50 * s, x + 22 * s, y + 50 * s), 10, fill=(200, 40, 50))                        # can
    else: d.polygon([(x - 50 * s, y - 30 * s), (x + 50 * s, y - 40 * s), (x + 40 * s, y + 30 * s), (x - 46 * s, y + 36 * s)], fill=(80, 170, 200))  # crisp packet


def dive_frame(cam, T, glow=1.0):
    """Cross-section of the landfill with the camera at world-y `cam` (top of screen)."""
    img = Image.new("RGB", (W, H), SKY_DAY); d = ImageDraw.Draw(img, "RGBA")
    gs = SURFACE - cam
    if gs < H:
        d.rectangle((0, max(gs, 0), W, H), fill=DIRT)
        if gs > -100:   # the mound and a "TIP" sign on the surface
            d.polygon([(0, gs), (300, gs - 160), (600, gs - 80), (W, gs - 200), (W, gs), (0, gs)], fill=(96, 120, 70))
            d.rectangle((780, gs - 420, 800, gs - 180), fill=(110, 80, 50))
            d.rounded_rectangle((660, gs - 470, 920, gs - 360), 12, fill=(250, 250, 240), outline=INK, width=6)
            d.text((790, gs - 415), "LANDFILL", font=F("sans_black", 46), fill=INK, anchor="mm")
    for kind, x, y, s, rot in ITEMS:
        sy = y - cam
        if -120 < sy < H + 120: draw_item(d, kind, x, sy, s, rot)
    for k in range(0, 5000, 280):   # faint strata lines
        sy = SURFACE + k - cam
        if 0 < sy < H: d.line([(0, sy), (W, sy + 30)], fill=DIRT_D + (90,), width=6)
    dy = DRIVE_Y - cam
    if -200 < dy < H + 200: hard_drive(d, 540, dy, 1.4, glow=glow * (0.6 + 0.4 * math.sin(T * 5)))
    return img


# ---------------- scenes ----------------
DIVE_END = DRIVE_Y - 900
def hook(lt, dur, T, phase):
    """Phase 0: dive down to the drive. Phase 1: value counter. Phase 2: DO NOT DIG."""
    if phase == 0: cam = DIVE_END * eio(lt / (dur * 0.95))
    else: cam = DIVE_END
    img = dive_frame(cam, T); d = ImageDraw.Draw(img, "RGBA")
    if phase == 0:
        if cam < 200: pill(d, 230, "WALES · UK", INK, GOLD, 50)
    if phase >= 1:
        v = 500_000_000 * eio((lt + (0 if phase == 1 else 9)) / max(dur * 0.9, 0.5))
        d.rounded_rectangle((90, 210, 990, 470), 30, fill=(10, 10, 14, 220), outline=BTC, width=6)
        tc(d, 240, "WORTH", F("sans_black", 60), CREAM)
        tc(d, 320, "HUNDREDS OF MILLIONS", fit(d, "HUNDREDS OF MILLIONS", "sans_black", 96, 860), BTC)
    if phase == 2:
        slam(img, stamp_img("DO NOT DIG", RED, 130, -6), lt, 0.25, 540, 1180)
    return img


def intro(lt, dur, T):
    img = radial((60, 80, 120), (16, 20, 34)); d = ImageDraw.Draw(img, "RGBA")
    james(d, 540, 1270, 1.15, T, "happy")
    e = back(lt / 0.4)
    card(d, (170, 230, 910, 470), [("THIS IS", "sans_bold", 50, (150, 156, 170)), ("JAMES HOWELLS", "sans_black", 96, CREAM)], fill=(10, 12, 20), outline=GOLD)
    return img


def mining(lt, dur, T):
    img = radial((40, 50, 80), (10, 12, 20)); d = ImageDraw.Draw(img, "RGBA")
    pill(d, 230, "2009", INK, GOLD, 64)
    tc(d, 340, "almost nobody had heard of bitcoin", F("serif_bold", 48), CREAM)
    laptop(d, 540, 1050, 1.6, screen=(20, 30, 50))
    for i in range(10):   # coins pop out of the laptop
        u = (lt * 0.9 + i / 10) % 1; ang = -math.pi / 2 + (i - 4.5) * 0.25
        btc_coin(d, 540 + math.cos(ang) * 500 * u, 820 + math.sin(ang) * 500 * u, 46, int(255 * min(1, 3 * (1 - u))))
    james(d, 170, 1300, 0.7, T, "happy")
    return img


def storing(lt, dur, T):
    img = radial((40, 50, 80), (10, 12, 20)); d = ImageDraw.Draw(img, "RGBA")
    n = int(8000 * eio(lt / (dur * 0.85)))
    tc(d, 230, f"{n:,}", F("sans_black", 170), BTC, 8, (10, 10, 10)); tc(d, 420, "BITCOINS", F("sans_black", 80), CREAM)
    hard_drive(d, 540, 1050, 1.7, glow=0.6)
    for i in range(12):   # coins falling into the drive
        u = (lt * 1.2 + i / 12) % 1; x = 540 + math.sin(i * 2.3) * 300 * (1 - u)
        btc_coin(d, x, 520 + 420 * u, 40, int(255 * (1 - u ** 3)))
    return img


def clear_out(lt, dur, T):
    img = bg("paper").copy(); d = ImageDraw.Draw(img, "RGBA")
    pill(d, 230, "2013 · A CLEAR OUT", CREAM, (40, 40, 40), 50)
    d.rectangle((100, 820, 640, 850), fill=(120, 80, 50)); d.rectangle((130, 850, 160, 1250), fill=(120, 80, 50)); d.rectangle((580, 850, 610, 1250), fill=(120, 80, 50))
    u = eio((lt - 0.4) / 1.1)   # drive slides off the desk into the bag
    x = 420 + 380 * u; y = 760 + 360 * u ** 2
    bin_bag(d, 840, 1220, 1.5)
    if u < 0.98: hard_drive(d, x, y, 0.6, label=False)
    if u >= 0.98: e = back((lt - 1.5) / 0.3); tc(d, 820 + 10 * (1 - e), "OOPS", F("sans_black", 80), RED + (int(255 * clamp(e)),), x=840)
    return img


def to_tip(lt, dur, T):
    img = Image.new("RGB", (W, H), SEA); d = ImageDraw.Draw(img, "RGBA")
    pr = draw_map(img, d, -3.4, 52.3, 120, T, hl=("GBR",), cy=760)
    nx, ny = pr(-3.0, 51.58)
    d.ellipse((nx - 16, ny - 16, nx + 16, ny + 16), fill=RED, outline=CREAM, width=4)
    pill(d, ny + 40, "NEWPORT, WALES", CREAM, (150, 20, 34), 44, x=nx)
    u = eio(lt / (dur * 0.9)); lx = -260 + (W + 520) * u
    lorry(d, lx, 1290, 1.1)
    bin_bag(d, lx - 60, 1110, 0.5)
    pill(d, 230, "OFF TO THE LOCAL TIP", INK, GOLD, 50)
    return img


def no_big_deal(lt, dur, T):
    img = bg("paper").copy(); d = ImageDraw.Draw(img, "RGBA")
    k = abs(math.sin(T * 3))
    james(d, 540, 1250, 1.1, T, "happy", arm=(700, 760 - 40 * k))
    slam(img, stamp_img("NO BIG DEAL", (60, 60, 70), 100, -6), lt, 0.4, 540, 420)
    return img


BTC_PTS = [(0, 1), (0.15, 2), (0.3, 8), (0.42, 5), (0.55, 30), (0.68, 20), (0.8, 70), (0.9, 55), (1.0, 120)]
def exploded(lt, dur, T):
    img = bg("chart").copy(); d = ImageDraw.Draw(img, "RGBA")
    tc(d, 230, "THEN BITCOIN EXPLODED", fit(d, "THEN BITCOIN EXPLODED", "sans_black", 90, W - 100), BTC, 8, (10, 10, 10))
    tc(d, 340, "illustrative", F("sans_med", 34), (150, 156, 170))
    line_chart(d, BTC_PTS, 140, 960, 1250, 520, 100, eio(lt / (dur * 0.8)), (70, 210, 120))
    return img


STEPS = [("MILLIONS", 0.0), ("TENS OF MILLIONS", 0.3), ("£770,000,000", 0.55)]
def value_climb(lt, dur, T, step=None):
    img = deco_bg(); d = ImageDraw.Draw(img, "RGBA")
    rng = np.random.default_rng(4)
    for i in range(30):   # money rain
        u = (T * 0.5 + i / 30) % 1; x = rng.uniform(40, W - 40)
        d.rounded_rectangle((x - 60, -60 + 1500 * u - 26, x + 60, -60 + 1500 * u + 26), 6, fill=(140, 190, 140, 200), outline=(40, 100, 50), width=3)
    if step is None: step = max([i for i, (_, s) in enumerate(STEPS) if max(lt, 0) >= s * dur] or [0]); t0 = STEPS[step][1] * dur
    else: t0 = 0
    lab = STEPS[step][0]; e = back((lt - t0) / 0.3)
    peak = step == 2
    d.rounded_rectangle((60, 560, 1020, 960 if peak else 900), 30, fill=(10, 10, 14, 230), outline=RED if peak else BTC, width=8 if peak else 6)
    tc(d, 610, "AT BITCOIN'S PEAK" if peak else "WORTH", F("sans_black", 60), RED if peak else CREAM)
    tc(d, 700 + 15 * (1 - e), lab, fit(d, lab, "sans_black", 150 if peak else 110, 900), BTC)
    if peak: tc(d, 880, "for 8,000 coins", F("serif_bold", 44), (200, 190, 170))
    return img


def mountain(lt, dur, T):
    img = dive_frame(DIVE_END, T); d = ImageDraw.Draw(img, "RGBA")
    k = eio(lt / dur)   # more layers pile on top
    for i in range(int(8 * k)):
        bin_bag(d, 120 + (i % 4) * 280, 300 + (i // 4) * 200, 0.9)
    pill(d, 230, "UNDER A MOUNTAIN OF RUBBISH", CREAM, (40, 40, 40), 44)
    return img


def council(lt, dur, T, phase):
    img = Image.new("RGB", (W, H), SKY_DAY); d = ImageDraw.Draw(img, "RGBA")
    d.rectangle((0, 1180, W, H), fill=(120, 120, 120))
    bx = 640; d.rectangle((bx - 330, 520, bx + 330, 1180), fill=(214, 206, 190))
    d.polygon([(bx - 360, 520), (bx, 380), (bx + 360, 520)], fill=(190, 180, 166))
    d.text((bx, 470), "COUNCIL", font=F("serif_bold", 60), fill=INK, anchor="mm")
    for r in range(3):
        for c in range(4): d.rectangle((bx - 280 + c * 150, 580 + r * 170, bx - 200 + c * 150, 680 + r * 170), fill=(150, 190, 220))
    d.rectangle((bx - 60, 1030, bx + 60, 1180), fill=(90, 60, 40))
    james(d, 230, 1300, 0.9, T, "sad" if phase else "happy", arm=(340, 900))
    shovel(d, 120, 1050, 0.8, -0.15)
    if phase == 0:
        e = back((lt - dur * 0.45) / 0.35)
        if lt > dur * 0.45:
            card(d, (150, 230, 930, 360), [("OFFER: A SHARE OF THE FORTUNE", "sans_black", 50, (30, 110, 60))], fill=CREAM, outline=(30, 110, 60))
    else:
        slam(img, stamp_img("NO", RED, 260, -8), lt, 0.05, 640, 760)
    return img


def court(lt, dur, T):
    img = bg("curtain").copy(); d = ImageDraw.Draw(img, "RGBA")
    pill(d, 230, "JANUARY 2025", CREAM, (0, 0, 0, 170), 50)
    d.rectangle((200, 900, 880, 1180), fill=(90, 56, 34)); d.rectangle((170, 870, 910, 910), fill=(120, 80, 50))
    hit = dur * 0.55; a = 0.0 if lt < hit - 0.3 else (-0.9 if lt < hit else 0.0)
    gx, gy = 700, 760
    ca, sa = math.cos(a), math.sin(a)
    d.line([(gx, gy), (gx + 260 * ca, gy + 260 * sa)], fill=(110, 70, 40), width=22)
    hx, hy = gx, gy; d.rounded_rectangle((hx - 80, hy - 50, hx + 80, hy + 50), 16, fill=(110, 70, 40))
    d.rounded_rectangle((620, 860, 800, 890), 8, fill=(80, 50, 30))
    if lt > hit: slam(img, stamp_img("CASE THROWN OUT", RED, 84, -6), lt, hit, 540, 520)
    return img


def buy_dump(lt, dur, T):
    img = dive_frame(SURFACE - 1300, T, glow=0); d = ImageDraw.Draw(img, "RGBA")
    james(d, 260, 1380, 0.75, T, "smug", arm=(380, 1040))
    e = back((lt - 0.3) / 0.4)
    d.rounded_rectangle((330, 960, 1000, 1150), 14, fill=(240, 250, 240), outline=(30, 110, 60), width=6)
    d.text((665, 1010), "PAY: NEWPORT COUNCIL", font=F("sans_bold", 34), fill=INK, anchor="mm")
    d.text((665, 1080), "TENS OF MILLIONS", font=F("sans_black", 54), fill=(30, 110, 60), anchor="mm")
    tc(d, 230, "HE TRIED TO BUY", F("sans_black", 90), INK, 0)
    tc(d, 340, "THE WHOLE DUMP", F("sans_black", 100), RED)
    return img


def gates(lt, dur, T):
    img = dive_frame(SURFACE - 1300, T, glow=0); d = ImageDraw.Draw(img, "RGBA")
    k = eio((lt - 0.2) / 1.0)
    for side in (-1, 1):   # two gates swinging shut
        x0 = 540 + side * (60 + 420 * (1 - k)); w = 440 * side
        d.rectangle((min(x0, x0 + w), 700, max(x0, x0 + w), 1300), outline=(60, 60, 66), width=14)
        for j in range(1, 7): xx = x0 + w * j / 7; d.line([(xx, 700), (xx, 1300)], fill=(60, 60, 66), width=10)
    if k > 0.98:
        d.rounded_rectangle((490, 960, 590, 1060), 14, fill=(200, 170, 60)); d.arc((500, 900, 580, 990), 180, 360, fill=(150, 150, 156), width=16)
        e = back((lt - 1.3) / 0.35); pill(d, 1360 + 10 * (1 - e), "LANDFILL TO CLOSE", CREAM, (150, 20, 34), 50)
    tc(d, 230, "BUT…", F("sans_black", 120), INK)
    return img


def ending(lt, dur, T):
    cam = DIVE_END * eio(lt / dur)   # the dive, in reverse: back up towards the surface
    img = dive_frame(DIVE_END - cam, T); d = ImageDraw.Draw(img, "RGBA")
    card(d, (120, 230, 960, 470), [("A FORTUNE", "sans_black", 100, BTC), ("NOBODY CAN TOUCH", "sans_black", 70, CREAM)], fill=(10, 10, 14), outline=BTC)
    return img


def shovel_icon(img, d, x, y, T):
    shovel(d, x, y + 130, 0.75, math.sin(T * 3) * 0.2)


theme = dict(chrome=chrome, cap=(255, 255, 255), cap_hi=(255, 206, 72), cap_stroke=(0, 0, 0), cap_y=1450)
S = lambda say, draw, **kw: dict(say=say, draw=draw, **kw)
spec = dict(theme=theme, voice=25, speed=1.18, one_take=True, breath=0.0, bpm=112, music_amp=0.06, gap=0.06,
    chords=[[110, 138.6, 164.8], [98, 123.5, 146.8], [87.3, 110, 130.8], [82.4, 103.8, 123.5]],
    scenes=[
        S("There's a hard drive buried in a rubbish dump in Wales.", lambda l, d_, T: hook(l, d_, T, 0), sfx=[(0.1, "riser")]),
        S("It's worth hundreds of millions of pounds.", lambda l, d_, T: hook(l, d_, T, 1), tr=None, sfx=[(0.1 + 0.1 * i, "coin") for i in range(6)]),
        S("And nobody's allowed to dig it up.", lambda l, d_, T: hook(l, d_, T, 2), tr=None, sfx=[(0.25, "stamp")], shake=[(0.27, 0.25, 14)]),
        S("This is James Howells.", intro, tr="whip", sfx=[(0.1, "pop")]),
        S("Back in two thousand and nine, when almost nobody had heard of bitcoin, he started mining it on his laptop.", mining, tr="whip", sfx=[(0.6 + 0.3 * i, "coin") for i in range(8)]),
        S("He built up eight thousand bitcoins, and stored them on a little hard drive.", storing, tr="whip", sfx=[(0.3 + 0.15 * i, "tick") for i in range(14)]),
        S("Then, in two thousand and thirteen, during a clear out, that hard drive ended up in a bin bag.", clear_out, tr="whip", sfx=[(1.5, "thud")]),
        S("And the bin bag went to the local tip.", to_tip, tr="zoom", sfx=[(0.2, "whoosh")]),
        S("At the time, it didn't seem like a big deal.", no_big_deal, tr="whip", sfx=[(0.4, "stamp")]),
        S("Then bitcoin exploded.", exploded, tr="flash", sfx=[(0.1, "riser"), ("END-0.3", "boom")], shake=[(1.2, 0.3, 14)]),
        S("Those eight thousand coins became worth millions.", lambda l, d_, T: value_climb(l, d_, T, 0), tr="whip", sfx=[("END-0.8", "ding")]),
        S("Then tens of millions.", lambda l, d_, T: value_climb(l, d_, T, 1), tr=None, sfx=[(0.05, "ding")]),
        S("At bitcoin's peak, over seven hundred million pounds.", lambda l, d_, T: value_climb(l, d_, T, 2), tr=None, sfx=[(0.1, "boom")], shake=[(0.12, 0.35, 16)]),
        S("And they were sitting under a mountain of rubbish.", mountain, tr="zoom", sfx=[(0.3 + 0.25 * i, "thud") for i in range(5)]),
        S("James begged the council to let him dig. He even offered them a share of the fortune.", lambda l, d_, T: council(l, d_, T, 0), tr="whip", sfx=[("END-2.4", "pop")]),
        S("They said no.", lambda l, d_, T: council(l, d_, T, 1), tr=None, sfx=[(0.05, "stamp")], shake=[(0.07, 0.3, 18)], drop=[(0.0, 1.2)]),
        S("So he took them to court. In January twenty twenty five, the judge threw out his case.", court, tr="whip", sfx=[("END-2.2", "thud"), ("END-2.1", "stamp")]),
        S("So he tried something even bolder. He offered to buy the entire rubbish dump.", buy_dump, tr="whip", sfx=[(0.4, "riser"), ("END-1.2", "coin")]),
        S("But the council has said it plans to close the landfill.", gates, tr="whip", sfx=[(1.2, "thud")]),
        S("Which means that somewhere under a rubbish dump in Wales, there's a fortune nobody can touch.", ending, tr="zoom"),
        S("Would you keep digging? Follow for more finance history.", lambda l, d_, T: cta_card(l, d_, T, "WOULD YOU", "KEEP DIGGING?", deco_bg, accent=BTC, icon=shovel_icon), tr="flash", sfx=[(0.2, "riser")]),
    ])

if __name__ == "__main__":
    render(spec, sys.argv[1])
