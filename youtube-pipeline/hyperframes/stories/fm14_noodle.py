"""Promo Short cut from the long-form (Archer voice reused): commercial deals. Figures are reported (not official). Facts as verified for lf1_club_money."""
from promo import GOLD, HI, RED, GREEN
PAL = dict(bg1="#0a1230", bg2="#05070d", glow="rgba(232,178,90,.28)", ink="#fff6ea", acc=GOLD, hi=HI, on_acc="#1a1208", paper="#f4f1ea",
           stamp="#ff3b4e", good="#35e08a", cap_hi=HI)
SFX = {"boom": 0.6, "stamp": 0.6, "thud": 0.5, "whoosh": 0.3, "pop": 0.35, "coin": 0.5, "riser": 0.45}

LBL = "SPONSOR MONEY"
STORY = dict(series="FOOTBALL MONEY #14", title="Man United's official noodle partner", brand_late=True, palette=PAL, bpm=116, music_amp=0.05, sfx_gain=SFX,
    caption_map={"sixty million pounds": "£60 million", "a hundred million pounds": "£100 million", "seven hundred and three million pounds": "£703 million"},
    beats=[
        dict(scene="art", cut=None, art="pr_lines", club="MUFC", brand_t=99, no_pill=True,
             lines=[("MAN UNITED'S", "#fff", 0.0, 84), ("OFFICIAL", "#fff", 0.0, 84), ("NOODLE PARTNER", GOLD, 0.0, 104)],
             say="Manchester United have even had an official noodle partner."),
        dict(scene="art", art="pr_rows", label=LBL, no_pill=True, title="FRONT OF SHIRT (REPORTED)",
             rows=[("LFC", "STAN. CHARTERED", "≈£60M", 60, GOLD, "liverpool's"), ("MUFC", "SNAPDRAGON", "≈£60M", 60, GOLD, "manchester")],
             say="Start with the front of the shirt. Liverpool's deal with Standard Chartered is reported at around sixty million pounds a season. Manchester United's with Snapdragon, around sixty too."),
        dict(scene="art", art="pr_rows", label=LBL, no_pill=True, title="KIT DEALS · A YEAR (REPORTED)", lab_size=40,
             rows=[("MCFC", "PUMA", "≈£100M", 100, "#6cabdd", "city's"), ("MUFC", "ADIDAS", "≈£90M", 90, "#da291c", "ninety"),
                   ("AFC", "ADIDAS", "≈£75M", 75, "#ef0107", "arsenal"), ("LFC", "ADIDAS", "≈£60M", 60, "#c8102e", "liverpool")],
             say="Just making the kit is worth a fortune. Man City's deal with Puma is reported at around a hundred million pounds a year. United get about ninety from Adidas. Arsenal, around seventy five. Liverpool, around sixty."),
        dict(scene="art", art="pr_chips", label=LBL, no_pill=True, title="THEN EVERYTHING ELSE",
             chips=[("SLEEVE SPONSOR", "sleeve", False), ("TRAINING KIT", "training", False), ("OFFICIAL AIRLINE", "airline", False), ("OFFICIAL TYRE PARTNER", "tyre", True)],
             say="Then there's everything else. Sleeve sponsors. Training kit. An official airline. An official tyre partner."),
        dict(scene="art", art="pr_lines", label=LBL, no_pill=True,
             lines=[("BIGGER FANBASE", "#fff", "bigger", 80), ("= BIGGER DEALS", GOLD, "worth", 80), ("SUMMER TOURS:", "#fff", "tour", 60), ("AMERICA · ASIA", GOLD, "america", 70)],
             say="And the bigger your fanbase around the world, the more all of this is worth. That's why clubs tour America and Asia every summer. A brand wants to be on the shirt the whole world is watching."),
        dict(scene="art", art="pr_rows", label=LBL, no_pill=True, title="REVENUE IN ONE SEASON",
             rows=[("LFC", "LIVERPOOL", "£703M", 703, "#c8102e", "liverpool"), (None, "AVERAGE PL CLUB", "≈ HALF", 350, "#8a93a6", "average")],
             note=("DOUBLE THE REVENUE", "double"),
             say="That's why Liverpool brought in seven hundred and three million pounds. City, Arsenal and United, all close behind. The average Premier League club? About half that. Same TV money. Double the revenue."),
    ])
