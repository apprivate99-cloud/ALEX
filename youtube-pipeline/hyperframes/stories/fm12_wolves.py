"""Promo Short cut from the long-form (Archer voice reused): the Premier League money split. Facts as verified for lf1_club_money."""
from promo import GOLD, HI, RED, GREEN
PAL = dict(bg1="#0a1230", bg2="#05070d", glow="rgba(232,178,90,.28)", ink="#fff6ea", acc=GOLD, hi=HI, on_acc="#1a1208", paper="#f4f1ea",
           stamp="#ff3b4e", good="#35e08a", cap_hi=HI)
SFX = {"boom": 0.6, "stamp": 0.6, "thud": 0.5, "whoosh": 0.3, "pop": 0.35, "coin": 0.5, "riser": 0.45}

LBL = "PREMIER LEAGUE MONEY"
STORY = dict(series="FOOTBALL MONEY #12", title="Finish bottom, still get £117 million", brand_late=True, palette=PAL, bpm=116, music_amp=0.05, sfx_gain=SFX,
    caption_map={"a hundred and seventeen million": "£117 million", "a hundred million pounds": "£100 million", "seventy five million": "£75 million",
                 "four million pounds": "£4 million", "thirty three": "33", "twenty three million pounds": "£23 million", "two hundred million pounds": "£200 million"},
    beats=[
        dict(scene="art", cut=None, art="pr_big", club="WWFC", top="FINISHED BOTTOM. STILL GOT", value=117, w_num=0.05, count=False, brand_t=99, no_pill=True,
             say="Even Wolves, who finished bottom, got a hundred and seventeen million."),
        dict(scene="art", art="pr_tiles", label=LBL, no_pill=True, big_chip="≈ £100M EACH", w_chip="almost", head="SHARED EQUALLY", w_go="most",
             say="And here's the surprising part. Most of it is shared equally. Last season, every club, from the champions to the team that finished bottom, got almost a hundred million pounds before a ball was kicked."),
        dict(scene="art", art="pr_rows", label=LBL, no_pill=True, title="MERIT MONEY", val_size=96, lab_size=60,
             rows=[(None, "FINISH 1ST", "£75M", 75, GOLD, "first"), (None, "FINISH 20TH", "UNDER £4M", 4, RED, "bottom")],
             say="Then there's merit money. Finish first, and you get seventy five million. Finish bottom, under four."),
        dict(scene="art", art="pr_big", label=LBL, no_pill=True, top="EVERY PLACE IN THE TABLE", value=4, pre="≈£", w_num="almost", sub="A LAST-DAY WIN = MILLIONS", w_sub="last",
             say="Every place in the table is worth almost four million pounds. That's why a last-day win can be worth millions, even if there's nothing else to play for."),
        dict(scene="art", art="pr_big", label=LBL, no_pill=True, club="AFC", top="LIVE TV PICKS · 33 GAMES", value=23, suf="M+", w_num="worth", sub="PAID EVERY TIME YOU'RE ON", w_sub="every",
             say="And every time you're picked for live TV, you get paid again. Arsenal were on live TV thirty three times. That was worth over twenty three million pounds."),
        dict(scene="art", art="pr_big", label=LBL, no_pill=True, club="AFC", top="ARSENAL · LEAGUE MONEY", value=200, pre="≈£", w_num="almost",
             say="Add it all up, and when Arsenal won the league, they took home almost two hundred million pounds from the Premier League alone."),
    ])
