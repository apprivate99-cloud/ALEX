"""Top-5 countdown videos. Usage: python3 rankings.py <video_key> <out.mp4>"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit2 import *
import kit
from engine2 import SAFE_DEFAULT
from PIL import ImageChops
from hungary import pengo
from landfill import hard_drive, btc_coin, bin_bag, shovel, ITEMS, draw_item
kit.ERA = "1920s"; kit.COIN_SYM = ""

RANK_BG = {5: ((24, 30, 48), (8, 10, 18)), 4: ((36, 30, 52), (10, 8, 18)), 3: ((56, 30, 44), (14, 8, 12)),
           2: ((84, 26, 34), (20, 6, 8)), 1: ((140, 24, 34), (30, 4, 6))}
GREEN_C, CHEESE, CHEESE_D = (40, 150, 80), (240, 200, 110), (190, 140, 60)

# ======================= colour palettes =======================
# Each video picks one, so the feed doesn't look the same colour every day.
# ACC: pills, borders, rank numbers. COLD: cold-open gradient. COLD_INK: dark text on it.
# RANK: backgrounds for #5..#1. CAP_HI: highlighted caption word. The Doolian Dollars badge stays gold.
PALETTES = {
    "gold":   dict(acc=(232, 178, 72), cold=((255, 214, 90), (226, 120, 24)), ink=(30, 14, 4), cap=(255, 206, 72),
                 rank={5: ((24, 30, 48), (8, 10, 18)), 4: ((36, 30, 52), (10, 8, 18)), 3: ((56, 30, 44), (14, 8, 12)),
                       2: ((84, 26, 34), (20, 6, 8)), 1: ((140, 24, 34), (30, 4, 6))}),
    "teal":   dict(acc=(70, 220, 200), cold=((110, 236, 214), (14, 128, 136)), ink=(2, 30, 34), cap=(96, 236, 214),
                 rank={5: ((18, 36, 48), (6, 12, 18)), 4: ((16, 44, 54), (4, 14, 18)), 3: ((14, 54, 60), (4, 16, 18)),
                       2: ((12, 66, 70), (4, 18, 20)), 1: ((10, 96, 98), (2, 24, 26))}),
    "violet": dict(acc=(196, 150, 255), cold=((206, 150, 255), (96, 40, 196)), ink=(26, 6, 46), cap=(210, 170, 255),
                 rank={5: ((30, 26, 52), (8, 8, 18)), 4: ((40, 26, 62), (10, 6, 20)), 3: ((52, 26, 74), (12, 6, 22)),
                       2: ((66, 24, 88), (14, 4, 24)), 1: ((96, 26, 130), (20, 4, 34))}),
    "green":  dict(acc=(130, 230, 110), cold=((160, 240, 120), (28, 140, 64)), ink=(6, 34, 10), cap=(150, 240, 120),
                 rank={5: ((20, 36, 36), (6, 12, 12)), 4: ((20, 44, 34), (6, 14, 10)), 3: ((22, 54, 34), (6, 16, 10)),
                       2: ((24, 66, 34), (6, 18, 10)), 1: ((26, 96, 44), (6, 26, 12))}),
    "blue":   dict(acc=(100, 180, 255), cold=((130, 204, 255), (26, 84, 206)), ink=(4, 18, 46), cap=(130, 200, 255),
                 rank={5: ((22, 30, 52), (6, 8, 18)), 4: ((20, 34, 64), (6, 10, 22)), 3: ((18, 40, 78), (4, 10, 24)),
                       2: ((16, 46, 96), (4, 12, 28)), 1: ((16, 60, 140), (4, 14, 40))}),
    "coral":  dict(acc=(255, 130, 140), cold=((255, 160, 150), (214, 50, 90)), ink=(48, 6, 16), cap=(255, 150, 160),
                 rank={5: ((36, 26, 44), (10, 8, 14)), 4: ((48, 26, 46), (14, 8, 14)), 3: ((62, 26, 46), (16, 6, 12)),
                       2: ((80, 24, 44), (20, 6, 10)), 1: ((130, 26, 56), (30, 4, 12))}),
}
ACC = COLD = COLD_INK = CAP_HI = None
def use_palette(name):
    global ACC, COLD, COLD_INK, CAP_HI, RANK_BG
    p = PALETTES[name]; ACC, COLD, COLD_INK, CAP_HI, RANK_BG = p["acc"], p["cold"], p["ink"], p["cap"], p["rank"]
use_palette("gold")


# ======================= shared backgrounds =======================
from functools import lru_cache as _lru
_radial_raw = radial
@_lru(None)
def _rad(*a): return _radial_raw(*a)
def radial(*a): return _rad(*a).copy()          # same pixels as before, computed once


def bg_hook(T):
    img = radial((40, 30, 40), (8, 6, 10)); rays(ImageDraw.Draw(img, "RGBA"), T * 0.5, ACC + (10,), 24, 540, 900); return img
def bg_rank(rank, T, card):
    img = radial(*RANK_BG[rank])
    if card and rank == 1: rays(ImageDraw.Draw(img, "RGBA"), T, ACC + (22,), 24, 540, 760)
    return img
def bg_final(): return radial((40, 30, 40), (8, 6, 10))
def bg_cold(T):
    img = radial(*COLD); rays(ImageDraw.Draw(img, "RGBA"), T * 0.6, (255, 255, 255, 26), 24, 540, 760); return img


# ======================= precise text helpers =======================
def ink(d, cx, cy, text, font, fill, stroke=0, sf=None):
    """Draw text so its visible ink is centred exactly on (cx, cy)."""
    l, t, r, b = d.textbbox((0, 0), text, font=font, stroke_width=stroke)
    d.text((cx - (l + r) / 2, cy - (t + b) / 2), text, font=font, fill=fill, stroke_width=stroke, stroke_fill=sf)
    return r - l, b - t


def ink_size(d, text, font, stroke=0):
    l, t, r, b = d.textbbox((0, 0), text, font=font, stroke_width=stroke); return r - l, b - t


def pill(d, y, text, fg, bgc, size=40, x=None, maxw=W - 100):
    """Rounded tag whose box is sized to the text and whose text is optically centred."""
    cx = W / 2 if x is None else x; f = fit(d, text, "sans_black", size, maxw - 2 * size * 0.7)
    w, h = ink_size(d, text, f); px, py = size * 0.65, size * 0.42; hh = h + 2 * py
    d.rounded_rectangle((cx - w / 2 - px, y, cx + w / 2 + px, y + hh), hh / 2, fill=bgc)
    ink(d, cx, y + hh / 2, text, f, fg)


def badge(text, col=RED, size=96, rot=-8, paper=(252, 248, 238)):
    """Rubber stamp on a solid paper backing, so it reads on any picture."""
    f = F("sans_black", size); tmp = ImageDraw.Draw(Image.new("RGBA", (1, 1))); w, h = ink_size(tmp, text, f)
    pw, ph = int(w + 2 * size * 0.55), int(h + 2 * size * 0.45)
    st = Image.new("RGBA", (pw + 20, ph + 20), (0, 0, 0, 0)); sd = ImageDraw.Draw(st)
    sd.rounded_rectangle((10, 10, pw + 10, ph + 10), int(size * 0.25), fill=paper, outline=col, width=max(8, size // 9))
    sd.rounded_rectangle((10 + size * 0.14, 10 + size * 0.14, pw + 10 - size * 0.14, ph + 10 - size * 0.14), int(size * 0.18), outline=col, width=3)
    ink(sd, (pw + 20) / 2, (ph + 20) / 2, text, f, col)
    return st.rotate(rot, expand=True, resample=Image.BICUBIC)


def stat_box(d, rank, stat, sub, e):
    """Stat panel sized to its two lines of text."""
    sf = fit(d, stat, "sans_black", 110, 860); sw, sh = ink_size(d, stat, sf)
    subf = fit(d, sub, "sans_bold", 46, 860) if sub else None; bw, bh = ink_size(d, sub, subf) if sub else (0, 0)
    pad = 30; gap = 22 if sub else 0
    bottom = 1270 - 32 - 12 * (1 - e)                       # leaderboard starts at y=1270: keep a clear gap
    top = bottom - (pad + sh + gap + bh + pad)
    d.rounded_rectangle((60, top, 1020, bottom), 28, fill=(10, 10, 14, 235), outline=RED if rank == 1 else ACC, width=6)
    ink(d, 540, top + pad + sh / 2, stat, sf, RED if rank <= 2 else ACC)
    if sub: ink(d, 540, top + pad + sh + gap + bh / 2, sub, subf, CREAM)


# ======================= shared template =======================
def board(d, entries, upto, current=None):
    """Leaderboard strip: ranks revealed so far, current one highlighted."""
    x0, y0, w, h = 30, 1270, 196, 110
    for i, e in enumerate(entries):           # entries are listed #5 -> #1
        rank = 5 - i; x = x0 + i * (w + 8); shown = rank >= upto
        on = rank == current
        d.rounded_rectangle((x, y0, x + w, y0 + h), 16, fill=(255, 255, 255, 235) if on else (12, 12, 18, 210), outline=ACC if (on or shown) else (90, 90, 96), width=4)
        col = INK if on else (CREAM if shown else (130, 130, 136))
        ink(d, x + w / 2, y0 + 36, f"#{rank}", F("sans_black", 44), (ACC if not on else RED) if shown else col)
        lab = e["short"] if shown else "?"
        ink(d, x + w / 2, y0 + 80, lab, fit(d, lab, "sans_black", 30, w - 26), col)


def hook_scene(spec_v):
    def draw(lt, dur, T):
        img = bg_hook(T); d = ImageDraw.Draw(img, "RGBA")
        e = back(lt / 0.35)
        tc(d, 230 + 20 * (1 - e), "TOP 5", F("sans_black", 190), ACC + (int(255 * clamp(e)),), 10, (10, 10, 10))
        tc(d, 450, spec_v["topic"], fit(d, spec_v["topic"], "sans_black", 84, W - 100), CREAM, 8, (10, 10, 10))
        for i in range(5):     # five face-down cards; #1 glows and shakes
            rank = 5 - i; x = 140 + i * 200; y = 860
            st = 0.3 + i * 0.12; k = back((lt - st) / 0.3)
            if lt < st: continue
            jitter = (6 * math.sin(T * 30) if rank == 1 and lt > dur * 0.5 else 0)
            if rank == 1:
                g = 0.5 + 0.5 * math.sin(T * 6); d.rounded_rectangle((x - 100, y - 160, x + 100, y + 160), 26, fill=(255, 200, 80, int(60 * g)))
            d.rounded_rectangle((x - 80 + jitter, y - 130 + 30 * (1 - k), x + 80 + jitter, y + 130 + 30 * (1 - k)), 18, fill=(150, 20, 34) if rank == 1 else (40, 40, 52), outline=ACC, width=5)
            d.text((x + jitter, y + 30 * (1 - k)), f"#{rank}", font=F("sans_black", 70), fill=ACC if rank == 1 else CREAM, anchor="mm")
        if lt > dur * 0.5:
            e2 = back((lt - dur * 0.5) / 0.35); pill(d, 1120 + 10 * (1 - e2), "WAIT FOR NUMBER ONE", INK, ACC, 50)
        return img
    draw._bg = lambda lt, dur, T: bg_hook(T)
    return draw


def rank_card(spec_v, idx):
    ent = spec_v["entries"][idx]; rank = 5 - idx
    def draw(lt, dur, T):
        img = bg_rank(rank, T, True); d = ImageDraw.Draw(img, "RGBA")
        e = back(lt / 0.3); s = 1 + 0.5 * (1 - clamp(e))
        f = F("sans_black", int(380 * s)); d.text((540, 640), f"#{rank}", font=f, fill=ACC + (int(255 * clamp(e)),), anchor="mm", stroke_width=14, stroke_fill=(10, 10, 10))
        if rank == 1 and lt > 0.2:
            cx, cy = 540, 360; d.polygon([(cx - 150, cy + 60), (cx - 150, cy - 30), (cx - 75, cy + 20), (cx, cy - 70), (cx + 75, cy + 20), (cx + 150, cy - 30), (cx + 150, cy + 60)], fill=ACC)
        e2 = back((lt - 0.25) / 0.35)
        if lt > 0.25:
            tc(d, 900 + 20 * (1 - e2), ent["name"], fit(d, ent["name"], "sans_black", 120, W - 100), CREAM, 8, (10, 10, 10))
            if ent.get("year"): pill(d, 1060, ent["year"], INK, ACC, 56)
        board(d, spec_v["entries"], rank, rank)
        return img
    draw._bg = lambda lt, dur, T: bg_rank(5 - idx, T, True)
    return draw


def detail_scene(spec_v, idx):
    ent = spec_v["entries"][idx]; rank = 5 - idx
    def draw(lt, dur, T):
        img = bg_rank(rank, T, False); d = ImageDraw.Draw(img, "RGBA")
        pill(d, 230, f"#{rank} · {ent['short']}", INK, ACC, 46)
        ent["icon"](img, d, 540, 720, lt, dur, T); d = ImageDraw.Draw(img, "RGBA")
        reveal = dur * ent.get("stat_at", 0.35)
        if lt > reveal and ent.get("stat"):
            e = back((lt - reveal) / 0.3)
            stat = ent["stat"]
            if ent.get("count"):
                v = ent["count"] * eio((lt - reveal) / 0.9); stat = ent["fmt"].format(v)
            stat_box(d, rank, stat, ent.get("sub"), clamp(e))
        board(d, spec_v["entries"], rank, rank)
        return img
    draw._bg = lambda lt, dur, T: bg_rank(5 - idx, T, False)
    return draw


def final_board(spec_v):
    def draw(lt, dur, T):
        img = bg_final(); d = ImageDraw.Draw(img, "RGBA")
        tc(d, 220, spec_v["question1"], fit(d, spec_v["question1"], "sans_black", 100, W - 100), CREAM, 8, (10, 10, 10))
        tc(d, 340, spec_v["question2"], fit(d, spec_v["question2"], "sans_black", 100, W - 100), RED, 8, (10, 10, 10))
        for i, ent in enumerate(reversed(spec_v["entries"])):      # #1 at the top
            rank = i + 1; y = 500 + i * 140; e = back((lt - 0.1 * i) / 0.3)
            d.rounded_rectangle((90, y, 990, y + 116), 22, fill=(150, 20, 34) if rank == 1 else (20, 20, 28), outline=ACC, width=4)
            ink(d, 170, y + 58, f"#{rank}", F("sans_black", 64), ACC)
            nf = fit(d, ent["name"], "sans_black", 58, 680); nw, _ = ink_size(d, ent["name"], nf)
            ink(d, 260 + nw / 2, y + 58, ent["name"], nf, CREAM)
        if lt > dur * 0.35:
            e2 = back((lt - dur * 0.35) / 0.4); pill(d, 1230 + 10 * (1 - e2), "FOLLOW FOR MORE FINANCE HISTORY", INK, ACC, 46)
        return img
    draw._bg = lambda lt, dur, T: bg_final()
    return draw


def cold_open(v, scene=None):
    """Bright first frame: the most shocking fact, readable from frame 0, then '...AND IT'S ONLY #N'."""
    c = v["cold"]
    def draw(lt, dur, T):
        from engine2 import word_at
        img = bg_cold(T); d = ImageDraw.Draw(img, "RGBA")
        k = 1 + 0.08 * max(0, 1 - lt / 0.25)                     # tiny punch-in, but fully readable at frame 0
        pill(d, 185, "TOP 5 · " + v["topic"], ACC, COLD_INK, 38)
        tc(d, 310, c["head"], fit(d, c["head"], "sans_black", int(150 * k), W - 130), (255, 255, 255), 12, COLD_INK)
        if c.get("sub"): tc(d, 485, c["sub"], fit(d, c["sub"], "sans_black", 70, W - 100), COLD_INK)
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); c["icon"](lay, ImageDraw.Draw(lay, "RGBA"), 540, 900, 0, 1, T)
        bb = lay.getbbox()
        if bb:
            ic = lay.crop(bb)
            if "_sc" not in c:   # fixed size and anchor from the first frame: no wobble as the picture animates
                c["_sc"] = min(c.get("scale", 1.5), 920 / ic.width, 360 / ic.height); c["_cx"], c["_cy"] = (bb[0] + bb[2]) / 2, (bb[1] + bb[3]) / 2
            sc = c["_sc"]
            ic = ic.resize((int(ic.width * sc), int(ic.height * sc)), Image.LANCZOS); img.paste(ic, (int(540 + (bb[0] - c["_cx"]) * sc), int(870 + (bb[1] - c["_cy"]) * sc)), ic)
        d = ImageDraw.Draw(img, "RGBA")
        if c.get("tag"): pill(d, 1080, c["tag"], (255, 255, 255), COLD_INK, 64)
        d.rounded_rectangle((40, 1400, 1040, 1590), 30, fill=(20, 10, 4, 215))     # caption backing on the bright frame
        at = word_at(scene, c["banner_word"], dur * c.get("banner_at", 0.5)) if (scene is not None and c.get("banner_word")) else dur * c.get("banner_at", 0.5)
        if lt > at:
            e = back((lt - at) / 0.3); y = 1290 + 30 * (1 - e)
            d.rounded_rectangle((90, y - 70, 990, y + 70), 30, fill=(200, 24, 40), outline=(255, 255, 255), width=6)
            ink(d, 540, y, c["banner"], fit(d, c["banner"], "sans_black", 80, 800), (255, 255, 255))
        return img
    draw._bg = lambda lt, dur, T: bg_cold(T)
    return draw


def merged_scene(v, idx):
    card, det = rank_card(v, idx), detail_scene(v, idx); hold = v["entries"][idx].get("hold", 1.8)
    def draw(lt, dur, T):
        if lt < hold: return card(lt, dur, T)
        b = det(lt - hold, max(dur - hold, 0.5), T)
        a = clamp((lt - hold) / 0.35)
        return b if a >= 1 else Image.blend(card(lt, dur, T).convert("RGB"), b.convert("RGB"), eio(a))
    def _bg(lt, dur, T, rank=5 - idx):
        if lt < hold: return bg_rank(rank, T, True)
        a = clamp((lt - hold) / 0.35); b = bg_rank(rank, T, False)
        return b if a >= 1 else Image.blend(bg_rank(rank, T, True), b, eio(a))
    draw._bg = _bg
    return draw


def build(v):
    use_palette(v.get("palette", "gold"))
    S = lambda say, draw, **kw: dict(say=say, draw=draw, **kw)
    if v.get("cold"):
        first = S(v["hook"], None, sfx=[(0.0, "boom"), ("WORD:" + v["cold"]["banner_word"] if v["cold"].get("banner_word") else v["cold"].get("banner_sfx", 1.8), "thud")])
        first["draw"] = cold_open(v, first); scenes = [first]
    else:
        scenes = [S(v["hook"], hook_scene(v), sfx=[(0.3 + 0.12 * i, "pop") for i in range(5)])]
    for i, ent in enumerate(v["entries"]):
        rank = 5 - i
        if v.get("calm") and not ent.get("split"):     # one scene per entry: rank card holds, then eases into the detail picture
            scenes.append(S(ent["intro"] + " " + ent["detail"], merged_scene(v, i), tr="flash" if rank == 1 else "zoom",
                            sfx=[(0.05, "boom" if rank == 1 else "thud")], shake=[(0.07, 0.25, 14 if rank == 1 else 4)], drop=[(0.0, 1.0)] if rank == 1 else []))
            continue
        scenes.append(S(ent["intro"], rank_card(v, i), tr="flash" if rank == 1 else "whip",
                        sfx=[(0.05, "boom" if rank == 1 else "thud")], shake=[(0.07, 0.3, 20 if rank == 1 else 10)], drop=[(0.0, 1.0)] if rank == 1 else []))
        scenes.append(S(ent["detail"], detail_scene(v, i), tr="zoom" if v.get("calm") else "whip", sfx=ent.get("sfx", [])))
    if v.get("loop"):
        fb, first = final_board(v), cold_open(v)
        def outro(lt, dur, T, fb=fb, first=first):
            tail = v.get("loop_tail", 0.55); a = clamp((lt - (dur - tail)) / (tail * 0.8))
            if a <= 0: return fb(lt, dur, T)
            f0 = first(0.0, 4.0, 0.0)
            return f0 if a >= 1 else Image.blend(fb(lt, dur, T).convert("RGB"), f0.convert("RGB"), eio(a))
        def outro_bg(lt, dur, T):
            tail = v.get("loop_tail", 0.55); a = clamp((lt - (dur - tail)) / (tail * 0.8))
            if a <= 0: return bg_final()
            return bg_cold(0.0) if a >= 1 else Image.blend(bg_final(), bg_cold(0.0), eio(a))
        scenes.append(S(v["outro"], outro, tr="zoom", sfx=[(0.1 * i, "pop") for i in range(5)], bg=outro_bg))
    else:
        scenes.append(S(v["outro"], final_board(v), tr="zoom", sfx=[(0.1 * i, "pop") for i in range(5)]))
    # background-only twin of every scene, so the video can fill the screen edge to edge
    for sc in scenes:
        if "bg" not in sc: sc["bg"] = sc["draw"]._bg if hasattr(sc["draw"], "_bg") else None
    theme = dict(chrome=chrome, cap=(255, 255, 255), cap_hi=CAP_HI, cap_stroke=(0, 0, 0), cap_y=1425)
    loopk = dict(lead=0.0, tail=0.12, trim_silence=True) if v.get("loop") else {}
    return dict(**loopk, theme=theme, safe=v.get("safe", SAFE_DEFAULT), voice=25, speed=1.18, one_take=True, breath=0.0, bpm=116, music_amp=0.06, gap=0.06,
                chords=[[110, 138.6, 164.8], [98, 123.5, 146.8], [87.3, 110, 130.8], [82.4, 103.8, 123.5]], scenes=scenes)


# ======================= icons =======================
def flag(d, x, y, cols, w=360, h=220, vertical=False):
    n = len(cols)
    for k, c in enumerate(cols):
        if vertical: d.rectangle((x - w / 2 + k * w / n, y - h / 2, x - w / 2 + (k + 1) * w / n, y + h / 2), fill=c)
        else: d.rectangle((x - w / 2, y - h / 2 + k * h / n, x + w / 2, y - h / 2 + (k + 1) * h / n), fill=c)
    d.rectangle((x - w / 2, y - h / 2, x + w / 2, y + h / 2), outline=(20, 20, 20), width=4)


def doubling_clock(d, x, y, R, T, label):
    d.ellipse((x - R, y - R, x + R, y + R), fill=CREAM, outline=GOLD, width=10)
    a = T * 4; d.line([(x, y), (x + R * 0.8 * math.sin(a), y - R * 0.8 * math.cos(a))], fill=RED, width=10)
    d.ellipse((x - 12, y - 12, x + 12, y + 12), fill=RED)
    tc(d, y + R + 20, label, F("sans_black", 50), CREAM, 6, (10, 10, 10), x=x)


def note_icon(amount, label, col, ink, bank, extra=None):
    def ic(img, d, x, y, lt, dur, T):
        pengo(img, x, y - 40, 0.95, amount=amount, rot=-4 + 2 * math.sin(T), label=label, col=col, ink=ink, bank=bank)
        d2 = ImageDraw.Draw(img, "RGBA")
        if extra: extra(img, d2, x, y, lt, dur, T)
    return ic


def greece_icon(img, d, x, y, lt, dur, T):
    flag(d, x, y - 220, [(13, 94, 175), (255, 255, 255)] * 4 + [(13, 94, 175)], 420, 270)
    cx0, cy0, cs = x - 210, y - 355, 150
    d.rectangle((cx0, cy0, cx0 + cs, cy0 + cs), fill=(13, 94, 175))
    d.rectangle((cx0 + cs * 0.4, cy0, cx0 + cs * 0.6, cy0 + cs), fill=(255, 255, 255)); d.rectangle((cx0, cy0 + cs * 0.4, cx0 + cs, cy0 + cs * 0.6), fill=(255, 255, 255))
    doubling_clock(d, x, y + 140, 120, T, "×2 EVERY ~4 DAYS")


def germany_icon(img, d, x, y, lt, dur, T):
    d.rectangle((x - 200, y - 260, x + 200, y + 200), fill=(36, 36, 40)); d.rectangle((x - 140, y - 160, x + 140, y + 80), fill=(18, 14, 12))
    for k in range(7):
        fx = x - 120 + k * 36; h = 120 + 60 * math.sin(T * 9 + k * 1.7)
        d.polygon([(fx, y + 80), (fx + 18, y + 80 - h), (fx + 36, y + 80)], fill=(255, 120 + 60 * (k % 2), 30))
    for i in range(3):
        u = (lt * 0.7 + i / 3) % 1; nx, ny = x + 380 - 330 * u, y - 260 + 220 * u
        d.rounded_rectangle((nx - 80, ny - 40, nx + 80, ny + 40), 6, fill=(196, 186, 150, int(255 * (1 - u * u))), outline=(110, 96, 70, int(255 * (1 - u * u))), width=3)


def zim_extra(img, d, x, y, lt, dur, T):
    tc(d, y + 210, "couldn't buy much at all", F("serif_bold", 46), CREAM, x=x)


def hun_icon(img, d, x, y, lt, dur, T):
    n = min(20, int(lt / (dur * 0.5) * 20) + 1)
    pengo(img, x, y - 40, 1.0, amount=f"{int('1' + '0' * n):,}", rot=-4)


# ---- frauds ----
def vault_icon(img, d, x, y, lt, dur, T):
    """Bank vault whose door swings open on its hinge to reveal it is EMPTY."""
    vx = x - 20; R = 230
    d.rounded_rectangle((vx - 290, y - 300, vx + 290, y + 220), 34, fill=(96, 100, 112), outline=(40, 42, 48), width=12)
    d.ellipse((vx - R, y - 40 - R, vx + R, y - 40 + R), fill=(18, 18, 22), outline=(40, 42, 48), width=10)
    k = eio(lt / 1.0)
    if k > 0.55: ink(d, vx, y - 40, "EMPTY", fit(d, "EMPTY", "sans_black", 96, 2 * R - 70), RED)
    hx = vx + R                                                            # hinge on the right of the doorway
    w = 2 * R * (1 - 0.82 * k)                                              # door narrows as it swings towards us
    d.ellipse((hx - w if k < 0.5 else hx - 10, y - 40 - R, hx if k < 0.5 else hx - 10 + w * 0.55, y - 40 + R), fill=(150, 156, 168), outline=(60, 62, 70), width=10)
    if k < 0.5:
        cx = hx - w / 2
        for a in range(0, 360, 60): d.line([(cx, y - 40), (cx + 0.35 * w * math.cos(math.radians(a + 200 * k)), y - 40 + 0.35 * R * 2 * math.sin(math.radians(a + 200 * k)) / 2)], fill=(80, 82, 90), width=10)
    d.rectangle((hx - 14, y - 40 - 70, hx + 14, y - 40 + 70), fill=(60, 62, 70))

def clapper_icon(img, d, x, y, lt, dur, T):
    """Film clapperboard: striped hinged stick that claps shut."""
    BK, WH = (28, 28, 32), (245, 245, 240)
    bx0, by0, bx1, by1 = x - 260, y - 90, x + 260, y + 230
    d.rounded_rectangle((bx0, by0, bx1, by1), 18, fill=BK)
    d.rectangle((bx0, by0, bx1, by0 + 64), fill=WH)                       # striped top band
    for k in range(6):
        sx = bx0 + 20 + k * 92; d.polygon([(sx, by0), (sx + 46, by0), (sx + 10, by0 + 64), (sx - 36, by0 + 64)], fill=BK)
    d.rectangle((bx0, by0, bx1, by0 + 64), outline=BK, width=4)
    for k in range(2): d.line([(bx0 + 30, by0 + 140 + k * 70), (bx1 - 30, by0 + 140 + k * 70)], fill=(90, 90, 96), width=4)
    ink(d, x, by0 + 175, "HOLLYWOOD", fit(d, "HOLLYWOOD", "sans_black", 64, 440), WH)
    a = -0.26 * abs(math.sin(T * 2.2))                                    # stick opens and snaps shut
    px, py = bx0, by0 - 4; L, h = 520, 60
    u = (math.cos(a), math.sin(a)); n = (math.sin(a), -math.cos(a))
    P = lambda s_, t_: (px + u[0] * s_ + n[0] * t_, py + u[1] * s_ + n[1] * t_)
    d.polygon([P(0, 0), P(L, 0), P(L, h), P(0, h)], fill=WH)
    for k in range(6):
        s0 = 20 + k * 92; d.polygon([P(s0, h), P(s0 + 46, h), P(s0 + 10, 0), P(s0 - 36, 0)], fill=BK)
    d.polygon([P(0, 0), P(L, 0), P(L, h), P(0, h)], outline=BK, width=4)
    d.ellipse((px - 14, py - 14, px + 14, py + 14), fill=(150, 150, 156))

def app_icon(img, d, x, y, lt, dur, T):
    v = 8_000_000_000 * (1 - eio(lt / (dur * 0.6)))
    phone(d, x, y - 40, 1.1, f"${v:,.0f}")
    if dur * 0.3 < lt < dur * 0.6: tc(d, y + 290, "WITHDRAWALS PAUSED", F("sans_black", 54), RED, 6, (10, 10, 10), x=x)


def shredder_icon(img, d, x, y, lt, dur, T):
    d.rounded_rectangle((x - 230, y - 120, x + 230, y + 60), 20, fill=(60, 64, 72))
    d.rectangle((x - 180, y - 140, x + 180, y - 120), fill=(20, 20, 24))
    u = (lt * 0.8) % 1
    d.rectangle((x - 140, y - 340 + 200 * u, x + 140, y - 140), fill=(250, 250, 246), outline=(160, 160, 160), width=3)
    for k in range(8): d.rectangle((x - 140 + k * 36, y + 60, x - 116 + k * 36, y + 60 + 180 * u + 40), fill=(250, 250, 246))
    d.text((x, y - 30), "ENRON", font=F("sans_black", 60), fill=CREAM, anchor="mm")


def prison_icon(img, d, x, y, lt, dur, T):
    merchant(d, x, y + 200, 0.95, T, "sad", coat=(220, 110, 40), hat=False, beard=False)
    bars(d, x - 300, y - 320, x + 300, y + 230, 0)


# ---- mistakes ----
def record_icon(img, d, x, y, lt, dur, T):
    a = T * 3
    d.ellipse((x - 260, y - 260, x + 260, y + 260), fill=(20, 20, 22))
    for r in range(80, 250, 22): d.ellipse((x - r, y - r, x + r, y + r), outline=(50, 50, 54), width=3)
    d.ellipse((x - 80, y - 80, x + 80, y + 80), fill=(200, 40, 50)); d.ellipse((x - 10, y - 10, x + 10, y + 10), fill=(20, 20, 22))
    d.line([(x + 60 * math.cos(a), y + 60 * math.sin(a)), (x + 75 * math.cos(a), y + 75 * math.sin(a))], fill=CREAM, width=6)
    if lt > dur * 0.4: slam(img, badge("REJECTED", RED, 92, -8), lt, dur * 0.4, x, y + 175)


def pizza_icon(img, d, x, y, lt, dur, T):
    for k in range(2):
        cx = x - 150 + k * 300; cy = y - 40
        d.pieslice((cx - 170, cy - 170, cx + 170, cy + 170), 0, 360, fill=(230, 170, 70)); d.ellipse((cx - 145, cy - 145, cx + 145, cy + 145), fill=(210, 60, 40))
        for j in range(6): a = j * 1.05 + k; d.ellipse((cx + 80 * math.cos(a) - 22, cy + 80 * math.sin(a) - 22, cx + 80 * math.cos(a) + 22, cy + 80 * math.sin(a) + 22), fill=(150, 30, 30))
    for i in range(10):
        u = (lt * 0.8 + i / 10) % 1; btc_coin(d, x - 420 + 840 * (i / 9), y - 290 + 40 * math.sin(T * 3 + i), 34, int(255 * (1 - abs(u - 0.5))))


def dump_icon(img, d, x, y, lt, dur, T):
    box = (x - 400, y - 330, x + 400, y + 230)
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); ld = ImageDraw.Draw(lay, "RGBA")
    ld.rectangle(box, fill=(110, 86, 62))
    for kind, ix, iy, s, rot in ITEMS[:40]:
        px = x - 400 + (ix / W) * 800; py = y - 330 + ((iy - 700) % 560)
        draw_item(ld, kind, px, py, s * 0.8, rot)
    m = Image.new("L", img.size, 0); ImageDraw.Draw(m).rounded_rectangle(box, 30, fill=255)
    img.paste(lay, (0, 0), ImageChops.multiply(lay.getchannel("A"), m))
    d = ImageDraw.Draw(img, "RGBA"); g = 0.6 + 0.4 * math.sin(T * 5)
    for k in range(5, 0, -1): r = 150 + k * 26; d.ellipse((x - r, y - 40 - r * 0.7, x + r, y - 40 + r * 0.7), fill=(255, 190, 60, int(26 * g)))
    hard_drive(d, x, y - 40, 1.35)
    d.rounded_rectangle(box, 30, outline=(60, 44, 30), width=8)


def vhs_icon(img, d, x, y, lt, dur, T):
    d.rounded_rectangle((x - 360, y - 200, x - 40, y + 200), 14, fill=(20, 40, 110), outline=(240, 200, 40), width=8)
    vf = fit(d, "RENTAL", "sans_black", 60, 250)
    ink(d, x - 200, y - 38, "VIDEO", vf, (240, 200, 40)); ink(d, x - 200, y + 38, "RENTAL", vf, (240, 200, 40))
    k = eio(lt / (dur * 0.8)); r = 120 + 50 * k
    d.ellipse((x + 200 - r, y - r, x + 200 + r, y + r), fill=(200, 30, 40))
    d.polygon([(x + 200 - r * 0.35, y - r * 0.5), (x + 200 - r * 0.35, y + r * 0.5), (x + 200 + r * 0.55, y)], fill=(255, 255, 255))
    ink(d, x + 200, y + 220, "STREAMING", F("sans_black", 44), CREAM)


def apple_icon(img, d, x, y, lt, dur, T):
    ay = y - 115; R = 150
    d.line([(x, ay - R + 10), (x + 18, ay - R - 70)], fill=(110, 70, 30), width=18); d.ellipse((x + 18, ay - R - 80, x + 108, ay - R - 28), fill=(70, 150, 70))
    d.ellipse((x - R - 40, ay - R, x + 40, ay + R), fill=(210, 40, 50)); d.ellipse((x - 40, ay - R, x + R + 40, ay + R), fill=(210, 40, 50))
    d.ellipse((x - R + 10, ay - R + 40, x - R + 70, ay - R + 120), fill=(255, 255, 255, 70))
    if lt > dur * 0.3:
        e = back((lt - dur * 0.3) / 0.35)
        f1, f2 = F("sans_black", 48), F("sans_black", 62); w1, h1 = ink_size(d, "10% STAKE", f1); w2, h2 = ink_size(d, "SOLD: $800", f2)
        bw = max(w1, w2) + 60; bh = h1 + h2 + 70; cx, cy = x, y + 160 + 10 * (1 - clamp(e))
        d.rounded_rectangle((cx - bw / 2, cy - bh / 2, cx + bw / 2, cy + bh / 2), 16, fill=CREAM, outline=INK, width=5)
        ink(d, cx, cy - bh / 2 + 25 + h1 / 2, "10% STAKE", f1, INK); ink(d, cx, cy + bh / 2 - 25 - h2 / 2, "SOLD: $800", f2, RED)


# ---- crashes ----
def crash_icon(drop, label):
    def ic(img, d, x, y, lt, dur, T):
        X0, X1, Y0, Y1 = 120, 960, y + 200, y - 300
        pts = [(0, 100), (0.35, 100), (1.0, 100 - drop)]
        if drop < 30: pts = [(0, 100), (0.5, 100), (0.56, 100 - drop), (1.0, 100 - drop)]
        p = eio(lt / (dur * 0.7)); line_chart(d, pts, X0, X1, Y0, Y1, 110, p, RED)
        tc(d, Y1 - 70, label, F("sans_black", 50), CREAM, 6, (10, 10, 10))
    return ic


# ---- strange money ----
def cocoa_icon(img, d, x, y, lt, dur, T):
    rng = np.random.default_rng(3)
    for i in range(int(10 + 50 * eio(lt / dur))):
        bx, by = x + rng.uniform(-300, 300), y + 150 - abs(rng.normal(0, 90)) - i * 1.5
        d.ellipse((bx - 34, by - 20, bx + 34, by + 20), fill=(120, 60, 30), outline=(70, 34, 16), width=3)
    if lt > dur * 0.3:
        d.rounded_rectangle((x - 330, y - 360, x + 330, y - 160), 20, fill=CREAM, outline=INK, width=5)
        d.text((x, y - 300), "1 AVOCADO = 1 BEAN", font=F("sans_black", 46), fill=INK, anchor="mm"); d.text((x, y - 220), "1 TURKEY = 100 BEANS", font=F("sans_black", 46), fill=INK, anchor="mm")


def cig_icon(img, d, x, y, lt, dur, T):
    d.rounded_rectangle((x - 180, y - 240, x + 180, y + 200), 18, fill=(250, 250, 246), outline=INK, width=6)
    d.rectangle((x - 180, y - 240, x + 180, y - 120), fill=(200, 30, 40))
    for k in range(5): d.rectangle((x - 150 + k * 62, y - 300, x - 110 + k * 62, y - 200), fill=(250, 250, 246)); d.rectangle((x - 150 + k * 62, y - 300, x - 110 + k * 62, y - 270), fill=(220, 150, 80))
    tc(d, y + 240, "POW CAMP CURRENCY", F("sans_black", 50), CREAM, 6, (10, 10, 10), x=x)


def mackerel_icon(img, d, x, y, lt, dur, T):
    for k in range(4):
        cx = x - 240 + (k % 2) * 300 + (k // 2) * 90; cy = y - 120 + (k // 2) * 220
        d.rounded_rectangle((cx - 150, cy - 70, cx + 150, cy + 70), 30, fill=(170, 176, 186), outline=(90, 94, 104), width=6)
        d.ellipse((cx - 110, cy - 36, cx + 70, cy + 36), fill=(70, 110, 150)); d.polygon([(cx + 60, cy), (cx + 120, cy - 40), (cx + 120, cy + 40)], fill=(70, 110, 150))
    if lt > dur * 0.4: pill(d, y + 260, "1 HAIRCUT = 2 CANS", INK, ACC, 50, x=x)


def cheese_icon(img, d, x, y, lt, dur, T):
    d.rectangle((x - 420, y - 340, x + 420, y + 240), fill=(70, 74, 84))
    for r in range(3):
        for c in range(3):
            cx, cy = x - 280 + c * 280, y - 230 + r * 180
            d.ellipse((cx - 110, cy - 50, cx + 110, cy + 50), fill=CHEESE, outline=CHEESE_D, width=6)
            d.rectangle((cx - 110, cy, cx + 110, cy + 40), fill=CHEESE); d.ellipse((cx - 110, cy + 0, cx + 110, cy + 90), fill=CHEESE_D)
            d.ellipse((cx - 110, cy - 50, cx + 110, cy + 50), fill=CHEESE, outline=CHEESE_D, width=6)
    tc(d, y + 270, "A BANK VAULT… OF CHEESE", F("sans_black", 48), CREAM, 6, (10, 10, 10), x=x)


def stone_icon(img, d, x, y, lt, dur, T):
    """A giant Yap stone that slides off the beach and sinks, while a villager looks on."""
    wl = y + 40; bot = y + 360; SEA = (34, 92, 150)
    d.rectangle((60, wl, W - 60, bot), fill=SEA)
    d.polygon([(W - 60, wl - 40), (x + 200, wl - 40), (x + 140, wl + 30), (W - 60, wl + 30)], fill=(222, 196, 140))   # beach
    k = clamp((lt - dur * 0.45) / 1.8); sink = 250 * eio(k); slide = -120 * eio(clamp(k * 2))
    R = 190; cx, cy = x - 60 + slide, wl - R + 10 + sink
    d.ellipse((cx - R, cy - R, cx + R, cy + R), fill=(204, 198, 182), outline=(130, 126, 110), width=10)
    d.ellipse((cx - 48, cy - 48, cx + 48, cy + 48), fill=SEA if sink > R else (80, 26, 30))
    for b in range(6 if k > 0.05 else 0):                                   # bubbles
        u = (lt * 0.9 + b / 6) % 1; bx = cx - 120 + b * 48 + 10 * math.sin(T * 4 + b)
        d.ellipse((bx - 10, cy - R * 0.2 - 200 * u, bx + 10, cy - R * 0.2 - 200 * u + 20), outline=(200, 230, 255, int(220 * (1 - u))), width=3)
    d.rectangle((60, wl, W - 60, bot), fill=SEA + (205,))                  # water in front: the stone goes under
    d.line([(px, wl + 6 * math.sin(px / 40 + T * 3)) for px in range(60, W - 60, 12)], fill=(150, 200, 240), width=6)
    merchant(d, x + 330, wl - 10, 0.45, T, "shock", coat=(150, 110, 70), era="ancient")


# ======================= the five videos =======================
VIDEOS = {
  "hyperinflation": dict(topic="WORST HYPERINFLATIONS", question1="WHICH ONE", question2="SHOCKED YOU MOST?",
    hook="These are the five worst cases of money collapsing in history. And number one is so extreme, it makes Weimar Germany look calm.",
    outro="Which one shocked you the most? Follow for more finance history.",
    entries=[
      dict(name="GREECE", short="GREECE", year="1944", intro="Number five. Greece, nineteen forty four.",
           detail="During World War Two, Greece's money fell apart. At its worst, prices doubled roughly every four days.", icon=greece_icon),
      dict(name="GERMANY", short="GERMANY", year="1923", intro="Number four. Germany, nineteen twenty three.",
           detail="The most famous one. Families burned banknotes for heat, and prices doubled every few days.", icon=germany_icon,
           stat="×2 EVERY FEW DAYS", stat_at=0.55),
      dict(name="YUGOSLAVIA", short="YUGOSLAVIA", year="1994", intro="Number three. Yugoslavia, nineteen ninety four.",
           detail="As the country broke apart, prices doubled roughly every thirty four hours. The government even printed a five hundred billion dinar note.",
           icon=note_icon("500,000,000,000", "DINARA", (232, 210, 180), (110, 60, 40), "NARODNA BANKA JUGOSLAVIJE"), stat="×2 EVERY 34 HOURS", stat_at=0.2),
      dict(name="ZIMBABWE", short="ZIMBABWE", year="2008", intro="Number two. Zimbabwe, two thousand and eight.",
           detail="Prices doubled about once a day. Zimbabwe ended up printing a one hundred trillion dollar note.",
           icon=note_icon("100,000,000,000,000", "DOLLARS", (214, 232, 200), (40, 90, 50), "RESERVE BANK OF ZIMBABWE"), stat="×2 EVERY DAY", stat_at=0.15),
      dict(name="HUNGARY", short="HUNGARY", year="1946", intro="And number one. Hungary, nineteen forty six.",
           detail="Prices doubled every fifteen hours. Hungary printed the biggest banknote ever issued: one hundred quintillion. That's a one with twenty zeros.",
           icon=hun_icon, stat="×2 EVERY 15 HOURS", stat_at=0.12, sub="the worst ever recorded"),
    ]),
  "frauds": dict(topic="MOST OUTRAGEOUS FRAUDS", question1="WHICH WAS", question2="THE WORST?",
    hook="These five frauds cost people billions. And number one fooled some of the world's richest investors for decades.",
    outro="Which one was the worst? Follow for more finance history.",
    entries=[
      dict(name="WIRECARD", short="WIRECARD", year="2020", intro="Number five. Wirecard, twenty twenty.",
           detail="A German tech giant said it had nearly two billion euros sitting in bank accounts. The money didn't exist.",
           icon=vault_icon, stat="€1.9 BILLION", sub="that never existed", stat_at=0.4),
      dict(name="1MDB", short="1MDB", year="2009–2015", intro="Number four. Malaysia's state investment fund.",
           detail="American prosecutors say more than four and a half billion dollars was stolen. Some of it even helped pay for the film, The Wolf of Wall Street.",
           icon=clapper_icon, stat="$4.5 BILLION+", sub="allegedly stolen", stat_at=0.25),
      dict(name="FTX", short="FTX", year="2022", intro="Number three. A crypto exchange that collapsed in days.",
           detail="Customers lost around eight billion dollars. Its founder, Sam Bankman Fried, was sentenced to twenty five years in prison.",
           icon=app_icon, stat="25 YEARS", sub="in prison", stat_at=0.6),
      dict(name="ENRON", short="ENRON", year="2001", intro="Number two. Enron, two thousand and one.",
           detail="It faked its profits and hid its debts. When it collapsed, shareholders lost around seventy four billion dollars.",
           icon=shredder_icon, stat="$74 BILLION", sub="lost by shareholders", stat_at=0.45),
      dict(name="BERNIE MADOFF", short="MADOFF", year="2008", intro="And number one. Bernie Madoff.",
           detail="The biggest Ponzi scheme in history. On paper, around sixty five billion dollars. He was sentenced to one hundred and fifty years in prison.",
           icon=prison_icon, stat="150 YEARS", sub="in prison", stat_at=0.6),
    ]),
  "mistakes": dict(topic="MOST EXPENSIVE MISTAKES", question1="WHICH HURTS", question2="THE MOST?",
    hook="These are five of the most expensive mistakes in history. And number one gave away a fortune for less than the price of a laptop.",
    outro="Which one hurts the most? Follow for more finance history.",
    entries=[
      dict(name="DECCA RECORDS", short="DECCA", year="1962", intro="Number five. Decca Records, nineteen sixty two.",
           detail="A young band auditioned for them, and got turned down. The band was the Beatles.", icon=record_icon),
      dict(name="THE BITCOIN PIZZAS", short="PIZZA", year="2010", intro="Number four. Two pizzas, twenty ten.",
           detail="A programmer paid ten thousand bitcoins for two pizzas. At bitcoin's peak, those coins were worth over a billion dollars.",
           icon=pizza_icon, stat="$1 BILLION+", sub="for two pizzas", stat_at=0.55),
      dict(name="THE LANDFILL DRIVE", short="LANDFILL", year="2013", intro="Number three. A hard drive in a bin bag.",
           detail="A Welshman threw away eight thousand bitcoins. At their peak, they were worth over seven hundred million pounds.",
           icon=dump_icon, stat="£770 MILLION", sub="buried in a rubbish dump", stat_at=0.5),
      dict(name="BLOCKBUSTER", short="BLOCKBUSTER", year="2000", intro="Number two. Blockbuster, two thousand.",
           detail="It was offered the chance to buy Netflix for fifty million dollars. It said no. Netflix is now worth hundreds of billions.",
           icon=vhs_icon, stat="$50 MILLION", sub="the price they turned down", stat_at=0.3),
      dict(name="RONALD WAYNE", short="WAYNE", year="1976", intro="And number one. Ronald Wayne, nineteen seventy six.",
           detail="He co founded Apple, and owned ten percent of it. Twelve days later, he sold his share for eight hundred dollars.",
           icon=apple_icon, stat="$800", sub="for 10% of Apple", stat_at=0.65),
    ]),
  "crashes": dict(topic="WORST STOCK MARKET CRASHES", question1="WHICH WOULD", question2="SCARE YOU MOST?",
    hook="These are five of the worst stock market crashes in history. And number one took twenty five years to recover from.",
    outro="Which crash would scare you the most? Follow for more finance history.",
    entries=[
      dict(name="BLACK MONDAY", short="1987", year="1987", intro="Number five. Black Monday, nineteen eighty seven.",
           detail="In a single day, the Dow fell more than twenty two percent. It's still the biggest one day drop in its history.",
           icon=crash_icon(22.6, "ONE SINGLE DAY"), stat="-22.6%", sub="in one day", stat_at=0.4),
      dict(name="THE COVID CRASH", short="2020", year="2020", intro="Number four. The Covid crash, twenty twenty.",
           detail="As the pandemic hit, American stocks fell about a third in roughly a month. The fastest crash of its kind on record.",
           icon=crash_icon(34, "ABOUT ONE MONTH"), stat="-34%", sub="in about a month", stat_at=0.35),
      dict(name="THE 2008 CRASH", short="2008", year="2008", intro="Number three. The financial crisis, two thousand and eight.",
           detail="Banks collapsed, and American stocks lost more than half their value.",
           icon=crash_icon(57, "2007 → 2009"), stat="-57%", sub="from the peak", stat_at=0.4),
      dict(name="THE DOT COM CRASH", short="DOT COM", year="2000", intro="Number two. The dot com crash, two thousand.",
           detail="Tech stocks lost almost eighty percent, and the Nasdaq didn't get back to its old high for fifteen years.",
           icon=crash_icon(78, "2000 → 2002"), stat="-78%", sub="15 years to recover", stat_at=0.3),
      dict(name="THE GREAT CRASH", short="1929", year="1929", intro="And number one. The Great Crash, nineteen twenty nine.",
           detail="The Dow lost almost ninety percent, and America sank into the Great Depression. It took twenty five years to recover.",
           icon=crash_icon(89, "1929 → 1932"), stat="-89%", sub="25 years to recover", stat_at=0.3),
    ]),
  "strange_money": dict(topic="WEIRDEST THINGS USED AS MONEY", question1="WHICH WOULD", question2="YOU ACCEPT?",
    hook="These are five of the weirdest things people have used as money. And number one sank to the bottom of the sea, and people kept spending it.",
    outro="Which one would you accept? Follow for more finance history.",
    entries=[
      dict(name="COCOA BEANS", short="COCOA", year="MEXICO", intro="Number five. Cocoa beans.",
           detail="In old Mexico, cocoa beans were money. One record says a ripe avocado cost one bean, and a turkey cost a hundred.", icon=cocoa_icon),
      dict(name="CIGARETTES", short="CIGARETTES", year="WWII", intro="Number four. Cigarettes.",
           detail="In Second World War prison camps, cigarettes became the currency. Prices of everything were set in smokes.", icon=cig_icon),
      dict(name="CANS OF MACKEREL", short="MACKEREL", year="2000s", intro="Number three. Cans of mackerel.",
           detail="When American federal prisons banned smoking, inmates switched to cans of fish. A haircut could cost two cans.", icon=mackerel_icon),
      dict(name="PARMESAN CHEESE", short="PARMESAN", year="ITALY", intro="Number two. Parmesan cheese.",
           detail="An Italian bank accepts giant wheels of Parmesan as security for loans, and keeps them in its own cheese vault.", icon=cheese_icon),
      dict(name="GIANT STONE WHEELS", short="STONES", year="YAP", intro="And number one. Giant stone wheels.",
           detail="On the Pacific island of Yap, money was carved stone, some heavier than a car. One sank to the bottom of the sea, and people kept spending it anyway.",
           icon=stone_icon),
    ]),
}

def drive_cold(img, d, x, y, lt, dur, T):
    hard_drive(d, x, y, 2.2)

def can_cold(img, d, x, y, lt, dur, T):
    mackerel_icon(img, d, x, y - 40, lt, dur, T)

VIDEOS["strange_money_v2"] = dict(VIDEOS["strange_money"],
    cold=dict(head="THIS IS MONEY", sub="IN AMERICAN PRISONS", icon=can_cold, tag="1 HAIRCUT = 2 CANS", banner="…AND IT'S ONLY #3", banner_at=0.55),
    hook="In American prisons, a haircut can cost two cans of fish. And that's only number three.",
    entries=[dict(e) for e in VIDEOS["strange_money"]["entries"]])
for e, (i, dt) in zip(VIDEOS["strange_money_v2"]["entries"], [
    ("Number five. Cocoa beans.", "In old Mexico, a turkey cost a hundred beans."),
    ("Number four. Cigarettes.", "In Second World War prison camps, prices were set in smokes."),
    ("Number three. Cans of mackerel.", "When American federal prisons banned smoking, inmates switched to fish."),
    ("Number two. Parmesan.", "An Italian bank accepts giant wheels of cheese as security for loans."),
    ("And number one. Giant stone wheels.", "On the island of Yap, money was carved stone, some heavier than a car. One reportedly sank to the bottom of the sea, and people kept spending it anyway.")]):
    e["intro"], e["detail"] = i, dt

VIDEOS["mistakes_v2"] = dict(VIDEOS["mistakes"],
    cold=dict(head="£770,000,000", sub="THROWN IN THE BIN", icon=drive_cold, tag="8,000 BITCOINS", banner="…AND IT'S ONLY #3", banner_at=0.55),
    hook="One of these mistakes cost over seven hundred million pounds. And it's only number three.",
    entries=[dict(e) for e in VIDEOS["mistakes"]["entries"]])
for e, (i, dt) in zip(VIDEOS["mistakes_v2"]["entries"], [
    ("Number five.", "Decca Records turned down a young band called the Beatles."),
    ("Number four.", "A programmer paid ten thousand bitcoins for two pizzas. At bitcoin's peak, that's over a billion dollars."),
    ("Number three.", "A Welshman threw away a hard drive with eight thousand bitcoins on it. Over seven hundred million pounds, now buried in a landfill."),
    ("Number two.", "Blockbuster could have bought Netflix for fifty million dollars. It said no."),
    ("And number one.", "Ronald Wayne co founded Apple, then sold his ten percent stake for eight hundred dollars.")]):
    e["intro"], e["detail"] = i, dt

VIDEOS["mistakes_v3"] = dict(VIDEOS["mistakes_v2"], calm=True, entries=[dict(e) for e in VIDEOS["mistakes"]["entries"]])
for e, (i, dt) in zip(VIDEOS["mistakes_v3"]["entries"], [
    ("Number five. Decca Records.", "In nineteen sixty two, they turned down a young band from Liverpool. That band was the Beatles."),
    ("Number four. The bitcoin pizzas.", "In twenty ten, a programmer paid ten thousand bitcoins for two pizzas. At bitcoin's peak, that's over a billion dollars."),
    ("Number three. The landfill hard drive.", "A Welshman threw away a hard drive with eight thousand bitcoins on it. At their peak, they were worth over seven hundred million pounds. And it's still buried in a landfill."),
    ("Number two. Blockbuster.", "In two thousand, it could have bought Netflix for fifty million dollars. It said no."),
    ("And number one. Ronald Wayne.", "He co founded Apple, and owned ten percent of it. Twelve days later, he sold his share for eight hundred dollars.")]):
    e["intro"], e["detail"] = i, dt
VIDEOS["mistakes_v3"]["entries"][3]["stat_at"] = 0.45

VIDEOS["mistakes_v4"] = dict(VIDEOS["mistakes_v3"], loop=True, question1="WHICH HURTS", question2="MORE?",
    cold=dict(VIDEOS["mistakes_v2"]["cold"], sub="THROWN AWAY BY ONE MAN", banner="…AND HE'S ONLY #3"),
    hook="This man threw away bitcoins later worth over seven hundred million pounds. And he's only number three.",
    outro="Which hurts more? That, or...", entries=[dict(e) for e in VIDEOS["mistakes"]["entries"]])
for e, (i, dt) in zip(VIDEOS["mistakes_v4"]["entries"], [
    ("Number five. Decca Records.", "In nineteen sixty two, they turned down a young band from Liverpool. The Beatles."),
    ("Number four.", "A programmer paid ten thousand bitcoins for two pizzas. At bitcoin's peak, that's over a billion dollars."),
    ("Number three.", "A Welshman threw a hard drive with eight thousand bitcoins on it into the bin. At their peak, they were worth over seven hundred million pounds."),
    ("Number two.", "Blockbuster could have bought Netflix for fifty million dollars. It said no."),
    ("Follow for more finance history, because number one is the worst.", "Ronald Wayne co founded Apple, and owned ten percent of it. Twelve days later, he sold it for eight hundred dollars.")]):
    e["intro"], e["detail"] = i, dt
VIDEOS["mistakes_v4"]["entries"][4]["split"] = True
VIDEOS["mistakes_v4"]["entries"][3]["stat_at"] = 0.5

VIDEOS["mistakes_v5"] = dict(VIDEOS["mistakes_v4"],
    hook="This man threw away bitcoins later worth over seven hundred million pounds. And on our list of history's most expensive mistakes, he's only number three.",
    cold=dict(VIDEOS["mistakes_v4"]["cold"], banner_at=0.79, banner_sfx=7.1))

VIDEOS["frauds_v2"] = dict(VIDEOS["frauds"], calm=True, loop=True, question1="WHICH WAS", question2="THE WORST?",
    cold=dict(head="STOLEN MONEY", sub="FUNDED A HOLLYWOOD HIT?", icon=clapper_icon, tag="ALLEGEDLY · $4.5 BILLION",
              banner="…AND IT'S ONLY #4", banner_word="only", banner_at=0.8),
    hook="Stolen money allegedly helped pay for a Hollywood blockbuster. And on our list of history's most outrageous frauds, it's only number four.",
    outro="But was that worse than the fraud where...", entries=[dict(e) for e in VIDEOS["frauds"]["entries"]])
for e, (i, dt, at) in zip(VIDEOS["frauds_v2"]["entries"], [
    ("Number five. Wirecard.", "A German tech giant said it had nearly two billion euros in the bank. The money didn't exist.", 0.45),
    ("Number four. Malaysia's state investment fund.", "American prosecutors say more than four and a half billion dollars was stolen. Some of it allegedly helped fund The Wolf of Wall Street.", 0.3),
    ("Number three. A crypto exchange that collapsed in days.", "Customers lost around eight billion dollars. Its founder, Sam Bankman Fried, got twenty five years in prison.", 0.6),
    ("Number two. Enron.", "It faked its profits and hid its debts. Shareholders lost around seventy four billion dollars.", 0.6),
    ("Follow for more finance history, because number one fooled some of the richest investors in the world.",
     "Bernie Madoff ran the biggest Ponzi scheme in history. On paper, around sixty five billion dollars. He got one hundred and fifty years in prison.", 0.72)]):
    e["intro"], e["detail"], e["stat_at"] = i, dt, at
VIDEOS["frauds_v2"]["entries"][4]["split"] = True

VIDEOS["strange_money_v3"] = dict(VIDEOS["strange_money"], palette="teal", calm=True, loop=True, question1="WHICH IS", question2="THE STRANGEST?",
    cold=dict(VIDEOS["strange_money_v2"]["cold"], banner_word="only", banner_at=0.8),
    hook="In American prisons, a haircut can cost two cans of fish. And on our list of the weirdest things ever used as money, that's only number three.",
    outro="Which is stranger? That, or the fact that...", entries=[dict(e) for e in VIDEOS["strange_money"]["entries"]])
for e, (i, dt) in zip(VIDEOS["strange_money_v3"]["entries"], [
    ("Number five. Cocoa beans.", "In old Mexico, cocoa beans were money. A turkey could cost about a hundred beans."),
    ("Number four. Cigarettes.", "In Second World War prison camps, cigarettes became the currency. Prices of everything were set in smokes."),
    ("Number three. Cans of mackerel.", "When American federal prisons banned smoking, inmates switched to cans of fish."),
    ("Number two. Parmesan cheese.", "An Italian bank accepts giant wheels of Parmesan as security for loans, and keeps them in its own cheese vault."),
    ("Follow for more finance history, because number one is the strangest of all.",
     "On the Pacific island of Yap, money was giant carved stone, some heavier than a car. One reportedly sank to the bottom of the sea, and people kept spending it anyway.")]):
    e["intro"], e["detail"] = i, dt
VIDEOS["strange_money_v3"]["entries"][4]["split"] = True

if __name__ == "__main__":
    spec = build(VIDEOS[sys.argv[1]])
    if len(sys.argv) > 3 and sys.argv[3] == "novoice": spec["no_voice"] = True
    elif len(sys.argv) > 3: spec["narration"] = sys.argv[3]
    render(spec, sys.argv[2])
