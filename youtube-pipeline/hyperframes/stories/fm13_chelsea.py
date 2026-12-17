"""Promo Short cut from the long-form (Archer voice reused): Chelsea and the amortisation loophole. Facts as verified for lf1_club_money."""
from promo import GOLD, HI, RED, GREEN
PAL = dict(bg1="#0a1230", bg2="#05070d", glow="rgba(232,178,90,.28)", ink="#fff6ea", acc=GOLD, hi=HI, on_acc="#1a1208", paper="#f4f1ea",
           stamp="#ff3b4e", good="#35e08a", cap_hi=HI)
SFX = {"boom": 0.6, "stamp": 0.6, "thud": 0.5, "whoosh": 0.3, "pop": 0.35, "coin": 0.5, "riser": 0.45}

LBL = "THE ACCOUNTING TRICK"
STORY = dict(series="FOOTBALL MONEY #13", title="How Chelsea bent the rules", brand_late=True, palette=PAL, bpm=116, music_amp=0.05, sfx_gain=SFX,
    caption_map={"two hundred and sixty two million pounds": "£262 million", "a hundred million": "£100 million", "twenty million": "£20 million",
                 "eighty eight million": "£88 million", "eleven million": "£11 million", "thirtieth of june": "30th of June", "twenty ninth": "29th", "first of july": "1st of July"},
    beats=[
        dict(scene="art", cut=None, art="pr_big", club="CFC", top="LOST IN ONE YEAR", value=262, w_num=0.05, count=False, col=RED, sub="A PREMIER LEAGUE RECORD", w_sub="premier",
             brand_t=99, no_pill=True,
             say="Chelsea lost two hundred and sixty two million pounds in a single year. A Premier League record."),
        dict(scene="art", art="pr_split", label="£100M · 5-YEAR CONTRACT", fee=100, n=5, per="£20M", w_split="spread", no_pill=True,
             say="Buy a player for a hundred million on a five year contract, and the cost is spread out. Only twenty million a year shows up in the accounts."),
        dict(scene="art", art="pr_split", label="MUDRYK · 8-YEAR CONTRACT", fee=88, n=8, per="≈£11M", w_split="cost", stamp=("MAX 5 YEARS NOW", "closed"), no_pill=True,
             say="So Chelsea handed out eight year contracts. Mudryk cost eighty eight million, but only about eleven million a year on paper. Then the league closed the loophole. Five years, maximum."),
        dict(scene="art", art="pr_lines", label=LBL, no_pill=True,
             lines=[("SELLING?", "#fff", "selling", 90), ("PROFIT COUNTS", GOLD, "profit", 84), ("STRAIGHT AWAY", GOLD, "straight", 84)],
             say="Selling works the other way. When you sell a player, the profit counts straight away."),
        dict(scene="art", art="pr_chips", label=LBL, no_pill=True, title="ACADEMY PLAYER",
             chips=[("COST: £0", "nothing", False), ("FEE ≈ ALL PROFIT", "whole", True), ("MASON MOUNT", "mason", False), ("CONOR GALLAGHER", "conor", False)],
             say="And if he came through your academy, he cost you nothing, so almost the whole fee is profit. That's why Chelsea sold homegrown players like Mason Mount and Conor Gallagher."),
        dict(scene="art", art="pr_dates", label=LBL, no_pill=True, title="THE FINANCIAL YEAR ENDS",
             pages=[("29", "JUNE", "THIS YEAR'S BOOKS", GREEN, "✓", "twenty"), ("1", "JULY", "TOO LATE", RED, "✗", "july")],
             say="It's also why clubs rush to sell players before the thirtieth of June. For most clubs, that's the end of the financial year. A sale on the twenty ninth helps this year's accounts. A sale on the first of July doesn't."),
        dict(scene="art", art="pr_lines", label=LBL, no_pill=True, club="CFC", lines=[("IT STILL DIDN'T", "#fff", "still", 84), ("SAVE THEM", RED, "save", 96)],
             say="And it still didn't save them."),
    ])
