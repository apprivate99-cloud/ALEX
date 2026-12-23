"""Football Money #24: Your Man United season ticket pays Bruno Fernandes for 22 minutes.
- Man Utd cheapest adult GA season ticket 2026/27: £646 (£34 a match, 19 home PL games) - club announcement, via Yardbarker / Planet Football.
- Bruno Fernandes ~£300,000/week gross (Capology estimate, 2026-27; contract to June 2027).
- Per minute (24/7): 300,000 / 10,080 = £29.76 -> "about 30 pounds every minute". 646 / 29.76 = 21.7 min -> "22 minutes".
- One match ticket £34 / 29.76 = 1.14 min = 69 seconds."""
GOLD = "#f2c46b"
STORY = dict(
    series="FOOTBALL MONEY #24",
    title="Your season ticket pays Bruno for 22 minutes",
    brand_late=True,
    theme="blue",
    palette=dict(bg1="#4f8ff7", bg2="#10286b", glow="rgba(255,255,255,.15)", ink="#fff6ea", acc=GOLD, hi="#ffd99a", on_acc="#1a1208",
                 paper="#f4f1ea", stamp="#ff3b4e", good="#35e08a", cap_hi="#ffd99a"),
    bpm=122, music_amp=0.05,
    caption_map={"twenty two minutes": "22 minutes", "six hundred forty six pounds": "£646", "three hundred thousand pounds": "£300,000",
                 "thirty pounds": "£30", "thirty four pounds": "£34", "sixty nine seconds": "69 seconds"},
    sfx_gain={"boom": 0.6, "stamp": 0.6, "pop": 0.35, "whoosh": 0.4, "coin": 0.45, "riser": 0.45},
    beats=[
        dict(scene="art", cut=None, art="bd_shred", brand_t=99, no_pill=True, z1=1.03, w_end="minutes", clock_to=22,
             say="Your Man United season ticket pays Bruno Fernandes for twenty two minutes."),
        dict(scene="art", art="bd_rate", no_pill=True,
             steps=[("£646", "YOUR SEASON", "#ffffff", 0.1), ("£300K", "HIS WEEK", GOLD, "three"), ("£30", "EVERY MINUTE", "#35e08a", "thirty")],
             say="The cheapest adult season ticket at Old Trafford is six hundred forty six pounds. Bruno earns about three hundred thousand pounds a week. That's thirty pounds every minute."),
        dict(scene="art", art="bd_paid", no_pill=True, w_pay="paid", w_half="half",
             say="So your whole season is paid off before half-time."),
        dict(scene="art", art="bd_rate", no_pill=True,
             steps=[("£34", "ONE MATCH TICKET", "#ffffff", "thirty"), ("69 SECS", "OF BRUNO", "#35e08a", "sixty")],
             say="And one match ticket? Thirty four pounds. That's sixty nine seconds of Bruno."),
        dict(scene="art", art="bd_cta", no_pill=True, w_sub="subscribe", head="MORE FOOTBALL VIDEOS", shirt=("FERNANDES", "8", "#da291c", "#ffffff"),
             say="Subscribe for more football videos."),
    ],
)
