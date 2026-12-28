"""Football Money #32: your matchday = seconds of Haaland's pay.
- Haaland ~£525,000/week -> £0.868 a second.
- Emirates pint £6.80 (Zable, Aug 2026) -> 7.8 s. Pie + pint £16.05 at Arsenal (Novuna) -> 18.5 s.
- Arsenal cheapest season ticket £978 (Novuna) -> 1,127 s = 18.8 min ("under 19 minutes"); 18.8/90 = 21% of a match."""
GOLD = "#e8b25a"
STORY = dict(
    series="FOOTBALL MONEY #32", title="Your matchday = seconds of Haaland's pay",
    pay="£525K A WEEK", brand_late=True,
    striker=dict(shirt="#6cabdd", shorts="#ffffff", socks="#6cabdd", num="9", num_col="#ffffff", hair="#e6c27a", tag="#6cabdd", tag_fg="#0b1a2e"),
    palette=dict(bg1="#0f1f3a", bg2="#05070d", glow="rgba(108,171,221,.30)", ink="#f4f8ff", acc=GOLD, hi="#ffd99a", on_acc="#1a1208", paper="#f4f1ea", stamp="#ff3b4e", good="#35e08a", cap_hi="#ffd99a"),
    bpm=120, music_amp=0.05, tail=1.0,
    caption_map={"six pounds eighty": "£6.80", "eight seconds": "8 seconds", "sixteen pounds": "£16", "eighteen seconds": "18 seconds",
                 "nine hundred and seventy eight pounds": "£978", "nineteen minutes": "19 minutes"},
    sfx_gain={"boom": 0.6, "stamp": 0.6, "thud": 0.5, "whoosh": 0.35, "pop": 0.35, "coin": 0.5, "riser": 0.45},
    beats=[
        dict(scene="art", cut=None, art="pc_pint", price="£6.80", sub="EMIRATES PINT", secs=8, w_go="haaland", run=1.0, t_tag=0.0, brand_t=99, no_pill=True,
             heads=[("Your pint 🍺", 0.0, GOLD)], head_size=70,
             say="Your pint at the Emirates costs six pounds eighty. Haaland earns that in eight seconds."),
        dict(scene="art", art="pc_pint", pie=True, price="£16.05", sub="PIE + PINT", secs=18, w_pie=0.15, w_go="that's", run=1.2, no_pill=True,
             say="A pie and a pint? Sixteen pounds. That's eighteen seconds of his week."),
        dict(scene="art", art="pc_stopwatch", label="ARSENAL", amount="£978", amt_sub="CHEAPEST SEASON TICKET", secs=18 * 60 + 47, w_amt=0.1, w_go="he", no_pill=True,
             amt_top=500, amt_size=124,
             say="Arsenal's cheapest season ticket is nine hundred and seventy eight pounds. He earns that in under nineteen minutes."),
        dict(scene="art", art="pc_timeline", label="ONE MATCH", frac=18.8 / 90, mark="19'", big="UNDER A QUARTER", big_size=78, l_lab="0'", r_lab="90'", icon="⚽",
             track_bg="linear-gradient(90deg,#1e6b35,#2fae66,#1e6b35)", w_go=0.1, run=1.0, no_pill=True,
             say="Less than a quarter of a match."),
        dict(scene="art", art="pc_comment", typed="Ticket + pint + pie = ?", reply="Haaland: ⏱ ??:??", w_reply="seconds", c1_top=600, c2_top=870, w_type=0.2, no_pill=True,
             heads=[("How many seconds is YOUR matchday?", 0.1, GOLD)], head_size=52,
             say="So, how many seconds is your matchday?"),
    ],
)
