"""Football Money #8: how long would you need to work to earn Haaland's weekly wage?
Facts: Haaland's basic pay after his January 2025 extension (to 2034) is estimated at ~£525,000 a week (Capology; CBS Sports
reported $610k a week). Clubs don't publish wages, bonuses excluded. UK median gross annual pay, full-time employees:
£40,911 (ONS ASHE April 2026, provisional). Both gross.
£525,000 / £40,911 = 12.8 years ("nearly thirteen"). Per day £75,000 = 1.83 years of average pay. Per hour (168 h) £3,125.
Working life 18 -> 65 = 47 years x £40,911 = £1.92m -> 3.7 weeks of Haaland. Start today (2026) + 12.8 years -> 2039."""
RATE = 525_000 / (7 * 86400)
GOLD, SKY = "#e8b25a", "#6cabdd"
STORY = dict(
    series="FOOTBALL MONEY #8",
    title="How long would you need to work to earn Haaland's weekly wage?",
    pay="£525K A WEEK", brand_late=True, rate=RATE, live_label="HAALAND HAS EARNED",
    palette=dict(bg1="#163a63", bg2="#050b16", glow="rgba(108,171,221,.30)", ink="#f4f8ff", acc=GOLD, hi="#ffd99a",
                 on_acc="#1a1208", paper="#f4f1ea", stamp="#ff3b4e", good="#35e08a", cap_hi="#ffd99a"),
    bpm=120, music_amp=0.05,
    caption_map={"five hundred and twenty five thousand pounds": "£525,000", "forty one thousand pounds": "£41,000",
                 "seventy five thousand pounds": "£75,000", "three thousand pounds": "£3,000",
                 "twenty thirty nine": "2039", "eighteen": "18", "sixty five": "65", "thirteen years": "13 years"},
    sfx_gain={"boom": 0.6, "stamp": 0.6, "thud": 0.5, "whoosh": 0.3, "pop": 0.35, "coin": 0.5, "riser": 0.45},
    beats=[
        dict(scene="art", cut=None, art="pc_years", w_go=0.0, brand_t=2.0, no_pill=True, no_live=True,
             say="You'd have to work for nearly thirteen years to earn what Erling Haaland earns in one week."),
        dict(scene="art", art="pc_star", label="HIS PAY", amount="£525,000", sub="A WEEK", w_num="five", no_pill=True,
             say="Haaland is paid around five hundred and twenty five thousand pounds a week."),
        dict(scene="art", art="pc_office", label="YOUR PAY", amount="£40,911", sub="AVERAGE UK SALARY", w_num="forty",
             heads=[("The average worker", "the", None)], head_size=60,
             say="The average full-time worker in the UK earns about forty one thousand pounds a year."),
        dict(scene="art", art="pc_number", top="EVERY SINGLE DAY", value="£75,000", w_num="seventy",
             sub="ALMOST 2 YEARS OF YOUR PAY", w_sub="almost", sub_size=52,
             say="So every single day, Haaland earns seventy five thousand pounds. That's almost two years of your salary. Every day."),
        dict(scene="art", art="pc_sleep", label="WHILE HE SLEEPS", amount="£3,125", sub="EVERY HOUR", w_num="he",
             heads=[("Even asleep", "even", None)],
             say="Every hour, even while he's asleep, he earns over three thousand pounds."),
        dict(scene="art", art="pc_life", label="YOUR CAREER", w_fill="from", w_end="five", w_card="less",
             say="Your whole working life, from eighteen to sixty five? He earns that in less than a month."),
        dict(scene="art", art="pc_year", label="CATCH UP", w_go="started", w_stamp="until",
             say="If you started work today, you wouldn't catch up with one week of Haaland until twenty thirty nine."),
        dict(scene="art", art="pc_years", label="YOUR TURN", w_go=0.1, no_live=True,
             heads=[("How long for you?", "how", GOLD)],
             say="How many years would it take you?"),
    ],
)
