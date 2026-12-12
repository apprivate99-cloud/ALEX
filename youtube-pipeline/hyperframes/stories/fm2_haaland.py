"""Football Money #2: what if you earned what Erling Haaland earns?
Facts: Haaland's January 2025 Man City contract (to 2034) was widely reported at about £500,000 a week before tax
(City don't publish wages; estimates range £500k-£525k). At £500k a week: £71,429 a day, £2,976 an hour, £49.60 a
minute, 82.7p a second. UK full-time median gross annual pay: £40,911 (ONS ASHE, April 2026, provisional).
UK average house price: about £272,000 (UK HPI, Sept 2025). Times to earn: coffee £3.50 = 4 s; iPhone £999 = 20 min;
£30,000 car = 10 h 5 min; £40,911 = 13 h 45 min; £272,000 = 3 days 19 h."""
RATE = 500000 / (7 * 86400)
SKY, NAVY = "#6cabdd", "#0b1f3a"
STORY = dict(
    series="FOOTBALL MONEY #2",
    title="What if you earned what Haaland earns?",
    rate=RATE, hud_left="HAALAND HAS EARNED",
    palette=dict(bg1="#16406e", bg2="#030a17", glow="rgba(108,171,221,.30)", ink="#f4f7ff", acc=SKY, hi="#b9e3ff",
                 on_acc="#0b1f3a", paper="#f4f1ea", stamp="#ff3b4e", good="#35e08a", cap_hi="#b9e3ff"),
    bpm=124, music_amp=0.05,
    caption_map={"five hundred thousand pounds": "£500,000", "fifty pounds": "£50", "four pounds": "£4", "thirty pounds": "£30",
                 "thirty thousand pound": "£30,000", "iphone": "iPhone"},
    sfx_gain={"boom": 0.55, "stamp": 0.6, "thud": 0.5, "whoosh": 0.3, "pop": 0.35, "coin": 0.45, "riser": 0.45},
    beats=[
        dict(scene="art", cut=None, art="earned", w_bot="since",
             say="Since you started watching this, Erling Haaland has earned about four pounds."),
        dict(scene="art", art="shirt", name="YOU", num=9, c1=SKY, c2="#5e9fd2", club="WHAT IF YOU EARNED…", tint=("#16406e", "#030a17"),
             say="So what if you earned what he does?"),
        dict(scene="art", art="figure", value="£500,000", label="EVERY WEEK", pill="BEFORE TAX", w_pill="week", size=280,
             say="Five hundred thousand pounds a week."),
        dict(scene="art", art="figure", value="£50", label="EVERY MINUTE", pill="EVEN ASLEEP", w_pill="sleep", w_night="even", size=380,
             say="That's fifty pounds every minute. Even while you sleep."),
        dict(scene="art", art="unlock", item="coffee", price="£3.50", secs=4, w_time="four", rank="COFFEE",
             say="Your morning coffee? Paid for in four seconds."),
        dict(scene="art", art="unlock", item="phone", price="£999", secs=1208, w_time="twenty", rank="IPHONE",
             say="A new iPhone? Twenty minutes."),
        dict(scene="art", art="unlock", item="car", price="£30,000", secs=36288, w_time="ten", item_y=660, rank="NEW CAR",
             say="A thirty thousand pound car? Ten hours."),
        dict(scene="art", art="unlock", item="payslip", price="£40,911", secs=49486, w_time="fourteen", rank="A YEAR'S PAY",
             say="The average UK salary? About fourteen hours."),
        dict(scene="art", art="unlock", item="house", price="£272,000", secs=329015, w_time="thursday", rank="A HOUSE",
             say="The average UK house? Paid off by Thursday."),
        dict(scene="art", art="earned", top="AND BY NOW, HE'S EARNED", bot="SINCE YOU STARTED WATCHING", w_bot="over",
             say="By the time this video ends, he's made over thirty pounds."),
        dict(scene="outro2", question="What would you|buy first?", q_word="what", next_word="first", part="NEXT", a="HOUSE", b="CAR",
             next="What does a League Two footballer actually earn?",
             say="So, what would you buy first?"),
    ],
)
