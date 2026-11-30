"""Hungary 1946: the worst hyperinflation ever recorded and the 100 quintillion pengő note."""
import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from kit2 import *
import kit
kit.ERA = "1920s"; kit.COIN_SYM = ""

NOTE_BG, NOTE_INK, NOTE_ACC = (214, 196, 226), (70, 40, 90), (160, 60, 90)
HU_RED, HU_GREEN = (206, 41, 57), (71, 112, 80)
BIG = "100,000,000,000,000,000,000"


def pengo(img, cx, cy, s, amount=BIG, rot=0.0, label="PENGŐ", col=NOTE_BG, ink=NOTE_INK, bank="MAGYAR NEMZETI BANK"):
    """A colourful 1946-style pengő banknote."""
    w, h = int(900 * s), int(480 * s)
    nt = Image.new("RGBA", (w, h), (0, 0, 0, 0)); nd = ImageDraw.Draw(nt, "RGBA")
    nd.rounded_rectangle((0, 0, w - 1, h - 1), int(24 * s), fill=col, outline=ink, width=max(int(10 * s), 2))
    nd.rounded_rectangle((26 * s, 26 * s, w - 26 * s, h - 26 * s), int(14 * s), outline=ink, width=max(int(3 * s), 1))
    for k in range(9):   # guilloche-ish waves
        pts = [(x, h * 0.78 + 18 * s * math.sin(x / (40 * s) + k)) for x in np.linspace(40 * s, w - 40 * s, 80)]
        nd.line(pts, fill=ink + (60,), width=max(int(2 * s), 1))
    nd.text((w / 2, 82 * s), bank, font=F("serif_bold", int(42 * s)), fill=ink, anchor="mm")
    nd.text((w / 2, 215 * s), amount, font=fit(nd, amount, "sans_black", int(96 * s), w - 140 * s), fill=NOTE_ACC, anchor="mm")
    nd.text((w / 2, 320 * s), label, font=F("serif_bold", int(64 * s)), fill=ink, anchor="mm")
    for x in (110 * s, w - 110 * s): nd.ellipse((x - 36 * s, 300 * s, x + 36 * s, 372 * s), outline=ink, width=max(int(4 * s), 1))
    nt = nt.rotate(rot, expand=True, resample=Image.BICUBIC)
    img.paste(nt, (int(cx - nt.width / 2), int(cy - nt.height / 2)), nt)


def zeros_hook(lt, dur, T):
    img = deco_bg(); d = ImageDraw.Draw(img, "RGBA")
    n = min(20, int(lt / (dur * 0.75) * 20) + 1)   # zeros land one by one
    amount = "1" + "0" * n
    grouped = f"{int(amount):,}"
    pengo(img, 540, 760, 1.05, amount=grouped, rot=-4)
    d = ImageDraw.Draw(img, "RGBA")
    tc(d, 250, "ONE HUNDRED", F("sans_black", 96), CREAM, 8, (10, 10, 10))
    tc(d, 360, "QUINTILLION", F("sans_black", 120), GOLD, 8, (10, 10, 10))
    e = back((lt - 0.2) / 0.3)
    pill(d, 1120 + 10 * (1 - e), f"{n} ZERO" + ("S" if n != 1 else ""), CREAM, (150, 20, 34), 60)
    return img


def its_real(lt, dur, T):
    img = deco_bg(); d = ImageDraw.Draw(img, "RGBA")
    pengo(img, 540, 760, 1.05, rot=-4)
    slam(img, stamp_img("REAL", (30, 140, 70), 150, -10), lt, 0.05, 540, 1150)
    return img


def hungary_map(lt, dur, T):
    img = Image.new("RGB", (W, H), SEA); d = ImageDraw.Draw(img, "RGBA"); k = eio(lt / dur)
    pr = draw_map(img, d, 19.3 - 4 * (1 - k), 47.2, 40 + 60 * k, T, hl=("HUN",))
    x, y = pr(19.4, 47.2)
    pill(d, 230, "HUNGARY · 1946", INK, GOLD, 56)
    if lt > dur * 0.4:
        e = back((lt - dur * 0.4) / 0.35)
        pengo(img, x, y + 330 + 30 * (1 - e), 0.55 * clamp(e) + 0.01, rot=6); d = ImageDraw.Draw(img, "RGBA")
        pill(d, 1250, "THE BIGGEST BANKNOTE EVER ISSUED", CREAM, (150, 20, 34), 42)
    return img


def ruins(lt, dur, T):
    img = radial((110, 104, 100), (40, 38, 38)); d = ImageDraw.Draw(img, "RGBA")
    tc(d, 230, "A COUNTRY IN RUINS", fit(d, "A COUNTRY IN RUINS", "sans_black", 96, W - 120), CREAM, 8, (10, 10, 10))
    d.rectangle((0, 1000, W, 1200), fill=(60, 90, 120))                              # the river
    d.rectangle((0, 1180, W, H), fill=(70, 62, 56))
    d.rectangle((0, 880, 380, 920), fill=(120, 110, 100)); d.rectangle((700, 880, W, 920), fill=(120, 110, 100))   # broken bridge
    for x in (120, 260, 820, 960): d.rectangle((x - 18, 920, x + 18, 1180), fill=(100, 92, 84))
    d.polygon([(380, 880), (450, 980), (420, 1000), (380, 920)], fill=(120, 110, 100)); d.polygon([(700, 880), (640, 990), (670, 1010), (700, 920)], fill=(120, 110, 100))
    for i, (fx, fy) in enumerate(((180, 860), (900, 860))): factory(d, fx, fy, 1.3, T + i, smoking=True)
    labels = ["FACTORIES DESTROYED", "BRIDGES BLOWN UP"]
    for i, lab in enumerate(labels):
        st = dur * 0.25 + i * dur * 0.3
        if lt > st: e = back((lt - st) / 0.3); pill(d, 420 + i * 110 + 10 * (1 - e), lab, CREAM, (150, 20, 34), 50)
    return img


def no_money(lt, dur, T):
    img = bg("paper").copy(); d = ImageDraw.Draw(img, "RGBA")
    tc(d, 230, "BILLS TO PAY", F("sans_black", 110), INK)
    for i in range(int(1 + 6 * eio(lt / (dur * 0.6)))):   # unpaid bills pile up
        x = 280 + (i % 3) * 30; y = 900 - i * 70
        d.rectangle((x - 140, y - 60, x + 140, y + 60), fill=(255, 255, 255), outline=INK, width=4)
        d.text((x, y - 20), "BILL", font=F("serif_bold", 44), fill=INK, anchor="mm"); d.text((x, y + 30), "UNPAID", font=F("sans_black", 34), fill=RED, anchor="mm")
    d.rounded_rectangle((640, 640, 960, 1100), 20, fill=(90, 90, 96), outline=(40, 40, 46), width=10)   # empty safe
    d.rounded_rectangle((670, 670, 930, 1070), 12, fill=(30, 30, 34))
    tc(d, 1130, "TREASURY", F("sans_black", 44), INK, x=800)
    if lt > dur * 0.5: e = back((lt - dur * 0.5) / 0.35); tc(d, 840 + 10 * (1 - e), "EMPTY", F("sans_black", 64), RED + (int(255 * clamp(e)),), x=800)
    return img


def press(lt, dur, T, speed=1.0, title="SO IT PRINTED MORE"):
    img = radial((80, 84, 92), (20, 22, 26)); d = ImageDraw.Draw(img, "RGBA")
    tc(d, 230, title, fit(d, title, "sans_black", 100, W - 120), GOLD, 8, (10, 10, 10))
    d.rectangle((230, 820, 850, 1180), fill=(60, 64, 72)); d.rectangle((200, 1150, 880, 1200), fill=(40, 42, 48))
    for cx in (400, 680):
        d.ellipse((cx - 110, 720, cx + 110, 940), fill=(90, 94, 104), outline=(30, 30, 34), width=8)
        for k in range(6):
            a = T * 8 * speed + k * math.pi / 3; d.line([(cx, 830), (cx + 100 * math.cos(a), 830 + 100 * math.sin(a))], fill=(40, 42, 48), width=10)
    rng = np.random.default_rng(int(speed * 10))
    for i in range(int(20 * speed)):
        u = (lt * 0.9 * speed + i / (20 * speed)) % 1
        vx = rng.uniform(-420, 420); x = 540 + vx * u; y = 760 - 700 * u + 1500 * u * u
        if y < 1400:
            d.rounded_rectangle((x - 70, y - 36, x + 70, y + 36), 6, fill=NOTE_BG, outline=NOTE_INK, width=3)
    return img


def clock15(lt, dur, T):
    img = deco_bg(); d = ImageDraw.Draw(img, "RGBA")
    tc(d, 230, "PRICES DOUBLED", F("sans_black", 100), CREAM, 8, (10, 10, 10))
    cx, cy, R = 540, 780, 280
    d.ellipse((cx - R, cy - R, cx + R, cy + R), fill=CREAM, outline=GOLD, width=16)
    for i in range(12):
        a = math.radians(i * 30); d.line([(cx + (R - 30) * math.sin(a), cy - (R - 30) * math.cos(a)), (cx + (R - 60) * math.sin(a), cy - (R - 60) * math.cos(a))], fill=INK, width=8)
    turns = lt / dur * 3; a = turns * 2 * math.pi
    d.line([(cx, cy), (cx + 220 * math.sin(a), cy - 220 * math.cos(a))], fill=RED, width=14); d.ellipse((cx - 20, cy - 20, cx + 20, cy + 20), fill=RED)
    price = 2 ** int(turns)
    tc(d, 1110, f"PRICE ×{price}", F("sans_black", 120), RED, 8, (10, 10, 10))
    tc(d, 1260, "every 15 hours or so", F("serif_bold", 50), DECO)
    return img


def fifteen(lt, dur, T):
    img = Image.new("RGB", (W, H), (150, 20, 34)); d = ImageDraw.Draw(img, "RGBA")
    rays(d, T * 2, (255, 255, 255, 16), 20, 540, 800)
    e = back(lt / 0.3)
    tc(d, 600 + 30 * (1 - e), "15", F("sans_black", 420), CREAM, 12, (40, 6, 10))
    tc(d, 1040, "HOURS", F("sans_black", 160), CREAM, 10, (40, 6, 10))
    return img


def coffee(lt, dur, T):
    k = eio(lt / (dur * 0.85))
    sky = tuple(int(a * (1 - k) + b * k) for a, b in zip((250, 210, 140), (20, 26, 50)))
    img = radial(sky, tuple(max(c - 40, 0) for c in sky)); d = ImageDraw.Draw(img, "RGBA")
    tc(d, 230, "BREAKFAST" if k < 0.5 else "DINNER", F("sans_black", 110), CREAM, 8, (10, 10, 10))
    sx = 160 + 760 * k; sy = 520 - 220 * math.sin(math.pi * k)
    if k < 0.5: d.ellipse((sx - 70, sy - 70, sx + 70, sy + 70), fill=(255, 220, 90))
    else: d.ellipse((sx - 60, sy - 60, sx + 60, sy + 60), fill=(240, 240, 220)); d.ellipse((sx - 30, sy - 70, sx + 80, sy + 40), fill=sky)
    cx, cy = 480, 960   # coffee cup
    d.rounded_rectangle((cx - 160, cy - 140, cx + 160, cy + 160), 40, fill=(250, 250, 246), outline=INK, width=8)
    d.arc((cx + 120, cy - 80, cx + 240, cy + 60), -90, 90, fill=INK, width=18)
    d.ellipse((cx - 150, cy - 160, cx + 150, cy - 110), fill=(110, 70, 40))
    for i in range(3):
        u = (T * 0.8 + i / 3) % 1; d.line([(cx - 60 + i * 60, cy - 180 - 120 * u), (cx - 40 + i * 60, cy - 220 - 120 * u)], fill=(255, 255, 255, int(160 * (1 - u))), width=10)
    price = 1000 * (2 if k > 0.6 else 1)
    d.rounded_rectangle((680, 760, 1000, 900), 20, fill=CREAM, outline=RED if k > 0.6 else INK, width=8)
    d.text((840, 830), f"{price:,}", font=F("sans_black", 76), fill=RED if k > 0.6 else INK, anchor="mm")
    if k > 0.6: e = back((lt - dur * 0.55) / 0.3); pill(d, 1180 + 10 * (1 - e), "×2", CREAM, (150, 20, 34), 80)
    return img


SCALE = [("THOUSANDS", "1,000"), ("MILLIONS", "1,000,000"), ("BILLIONS", "1,000,000,000"), ("QUINTILLIONS", BIG)]
def cascade(lt, dur, T):
    img = deco_bg(); d = ImageDraw.Draw(img, "RGBA")
    shown = min(4, int(lt / (dur / 4)) + 1)
    for i in range(shown):
        lab, amt = SCALE[i]; e = back((lt - i * dur / 4) / 0.3)
        y = 360 + i * 250 + 20 * (1 - e)
        pengo(img, 400, y, 0.46, amount=amt, rot=(-1) ** i * 3,
              col=[(220, 226, 200), (210, 220, 236), (236, 214, 200), NOTE_BG][i]); d = ImageDraw.Draw(img, "RGBA")
        pill(d, y - 30, lab, CREAM, (150, 20, 34), 40, x=850)
    return img


def faceoff(lt, dur, T):
    img = deco_bg(); d = ImageDraw.Draw(img, "RGBA")
    tc(d, 230, "WORST EVER", F("sans_black", 120), GOLD, 8, (10, 10, 10))
    for i, (name, yr, cols, height, x) in enumerate((("GERMANY", "1923", [(20, 20, 20), (200, 30, 30), (240, 200, 40)], 0.35, 300),
                                                      ("HUNGARY", "1946", [HU_RED, (250, 250, 250), HU_GREEN], 1.0, 780))):
        for k, c in enumerate(cols): d.rectangle((x - 120, 400 + k * 40, x + 120, 440 + k * 40), fill=c)
        tc(d, 530, name, F("sans_black", 60), CREAM, x=x); tc(d, 600, yr, F("serif_bold", 50), DECO, x=x)
        st = 0.3 + i * dur * 0.35; e = eio((lt - st) / 0.8)
        top = 1300 - 600 * height * e - (300 * e * (1 + 0.05 * math.sin(T * 8)) if i == 1 else 0)
        d.rectangle((x - 110, max(top, 780), x + 110, 1300), fill=RED if i == 1 else (120, 120, 126))
        if i == 1 and e > 0.95:   # crown on the winning bar
            d.polygon([(x - 80, 770), (x - 80, 715), (x - 40, 745), (x, 695), (x + 40, 745), (x + 80, 715), (x + 80, 770)], fill=GOLD)
    if lt > dur * 0.7: e = back((lt - dur * 0.7) / 0.3); pill(d, 1340 + 10 * (1 - e), "THE WORST EVER RECORDED", INK, GOLD, 44)
    return img


def forint(lt, dur, T):
    img = bg("paper").copy(); d = ImageDraw.Draw(img, "RGBA")
    calendar(d, 540, 520, 1.1, "AUG", 1, 1946, (40, 120, 70))
    e = back((lt - 0.5) / 0.4)
    if lt > 0.5:
        r = 200 * clamp(e) + 1
        d.ellipse((540 - r, 960 - r, 540 + r, 960 + r), fill=(214, 190, 140), outline=(120, 90, 50), width=10)
        d.text((540, 960), "1 FT", font=F("serif_bold", max(int(r * 0.6), 8)), fill=(110, 80, 40), anchor="mm")
        tc(d, 1200, "THE FORINT", F("sans_black", 96), (40, 120, 70))
    return img


def exchange(lt, dur, T):
    img = deco_bg(); d = ImageDraw.Draw(img, "RGBA")
    tc(d, 230, "ONE NEW FORINT", F("sans_black", 96), CREAM, 8, (10, 10, 10))
    tc(d, 350, "was worth", F("serif_bold", 60), DECO)
    tc(d, 470, "400 OCTILLION", F("sans_black", 120), RED, 8, (10, 10, 10))
    tc(d, 620, "old pengő", F("serif_bold", 60), DECO)
    for i in range(int(4 + 26 * eio(lt / dur))):   # a mountain of old notes
        x = 140 + (i % 6) * 160; y = 1260 - (i // 6) * 70
        d.rounded_rectangle((x - 70, y - 34, x + 70, y + 34), 6, fill=NOTE_BG, outline=NOTE_INK, width=3)
    return img


def twenty_nine(lt, dur, T):
    img = Image.new("RGB", (W, H), (12, 12, 16)); d = ImageDraw.Draw(img, "RGBA")
    n = min(29, int(lt / (dur * 0.8) * 29) + 1)
    num = "4" + "0" * n
    lines = [num[i:i + 10] for i in range(0, len(num), 10)]
    for i, ln in enumerate(lines): d.text((540, 520 + i * 150), ln, font=F("sans_black", 130), fill=GOLD, anchor="mm")
    tc(d, 230, f"{n} ZERO" + ("S" if n != 1 else ""), F("sans_black", 110), RED, 8, (10, 10, 10))
    return img


theme = dict(chrome=chrome, cap=(255, 255, 255), cap_hi=(255, 206, 72), cap_stroke=(0, 0, 0), cap_y=1450)
S = lambda say, draw, **kw: dict(say=say, draw=draw, **kw)
spec = dict(theme=theme, voice=25, speed=1.18, one_take=True, breath=0.0, bpm=112, music_amp=0.06, gap=0.06,
    chords=[[110, 138.6, 164.8], [98, 123.5, 146.8], [87.3, 110, 130.8], [82.4, 103.8, 123.5]],
    scenes=[
        S("This banknote says one hundred quintillion. That's a one, followed by twenty zeros.", zeros_hook, sfx=[(0.1 + 0.18 * i, "tick") for i in range(20)]),
        S("And it's real.", its_real, tr=None, sfx=[(0.05, "stamp")], shake=[(0.07, 0.25, 14)]),
        S("It's from Hungary, in nineteen forty six. The biggest banknote ever issued.", hungary_map, tr="zoom", sfx=[("END-2.4", "ding")]),
        S("After World War Two, Hungary was in ruins. Factories destroyed. Bridges blown up.", ruins, tr="whip", sfx=[("END-3.0", "thud"), ("END-1.4", "boom")]),
        S("The government had bills to pay, and no money to pay them.", no_money, tr="whip", sfx=[(0.2 + 0.2 * i, "pop") for i in range(6)]),
        S("So it printed more.", lambda l, d_, T: press(l, d_, T, 1.0, "SO IT PRINTED MORE"), tr="whip"),
        S("Then more.", lambda l, d_, T: press(l, d_, T, 2.2, "THEN MORE"), tr=None, sfx=[(0.05, "whoosh")]),
        S("Then so much, that prices doubled roughly every fifteen hours.", clock15, tr="whip", sfx=[(0.3 + 0.25 * i, "tick") for i in range(12)]),
        S("Fifteen hours.", fifteen, tr="flash", sfx=[(0.05, "boom")], shake=[(0.07, 0.3, 16)], drop=[(0.0, 1.2)]),
        S("A coffee that cost one price at breakfast could cost double by dinner.", coffee, tr="whip", sfx=[("END-1.6", "coin")]),
        S("Notes went from thousands, to millions, to billions, to quintillions.", cascade, tr="whip", sfx=[("END-" + str(4.0 - i * 1.0), "pop") for i in range(4)]),
        S("Germany's famous hyperinflation? Hungary's was far worse. It's the worst ever recorded.", faceoff, tr="whip", sfx=[("END-1.8", "ding")]),
        S("In August nineteen forty six, Hungary finally gave up, and launched a brand new currency, the forint.", forint, tr="zoom", sfx=[(0.5, "pop"), ("END-1.6", "ding")]),
        S("One forint was worth four hundred octillion of the old money.", exchange, tr="whip", sfx=[(0.3 + 0.15 * i, "tick") for i in range(16)]),
        S("That's a four, followed by twenty nine zeros.", twenty_nine, tr="flash", sfx=[(0.1 + 0.1 * i, "tick") for i in range(29)]),
        S("Would you want to be paid in quintillions? Follow for more finance history.", lambda l, d_, T: cta_card(l, d_, T, "WOULD YOU WANT", "TO BE PAID IN QUINTILLIONS?", deco_bg), tr="flash", sfx=[(0.2, "riser")]),
    ])

if __name__ == "__main__":
    render(spec, sys.argv[1])
