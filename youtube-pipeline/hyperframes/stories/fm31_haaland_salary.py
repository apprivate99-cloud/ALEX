"""Football Money #31: how long Haaland takes to earn YOUR salary.
- Haaland ~£525,000 a week (estimate, as #29) -> /10,080 min = £52.08 a minute.
- £35,000 / 52.08 = 672 min = 11.2 h ("under 12 hours"). 40 x £35k = £1.4m / £525k = 2.67 weeks ("under 3 weeks").
- Reply example £28,000 -> 538 min = 8.96 h ("about 9 hours")."""
GOLD = "#e8b25a"
STORY = dict(
    series="FOOTBALL MONEY #31", title="How long Haaland takes to earn your salary",
    pay="£525K A WEEK", brand_late=True,
    striker=dict(shirt="#6cabdd", shorts="#ffffff", socks="#6cabdd", num="9", num_col="#ffffff", hair="#e6c27a", tag="#6cabdd", tag_fg="#0b1a2e"),
    palette=dict(bg1="#0f1f3a", bg2="#05070d", glow="rgba(108,171,221,.30)", ink="#f4f8ff", acc=GOLD, hi="#ffd99a", on_acc="#1a1208", paper="#f4f1ea", stamp="#ff3b4e", good="#35e08a", cap_hi="#ffd99a"),
    bpm=120, music_amp=0.05, tail=1.0,
    caption_map={"thirty five thousand pounds": "£35,000", "five hundred and twenty five thousand": "£525,000", "fifty two pounds": "£52",
                 "twelve hours": "12 hours", "forty year": "40 year", "three weeks": "3 weeks"},
    sfx_gain={"boom": 0.6, "stamp": 0.6, "thud": 0.5, "whoosh": 0.35, "pop": 0.35, "coin": 0.5, "riser": 0.45},
    beats=[
        dict(scene="art", cut=None, art="pc_ticker", target=35000, hours=11.2, brand_t=99, no_pill=True,
             heads=[("Your salary?", 0.0, GOLD)], head_size=70,
             say="If you earn thirty five thousand pounds a year, Erling Haaland earns that before you've finished a single day."),
        dict(scene="art", art="pc_stopwatch", label="HAALAND'S PAY", amount="£525,000", amt_sub="EVERY WEEK", secs=60, w_amt=0.1, w_go="that's", run=1.0,
             no_pill=True, amt_top=500, amt_size=124, heads=[("£52 every minute", "fifty", GOLD)], head_size=60,
             say="He's paid around five hundred and twenty five thousand a week. That's fifty two pounds every minute."),
        dict(scene="art", art="pc_timeline", label="ONE DAY", frac=11.2 / 24, mark="£35,000 ✓", big="11 HRS 12 MINS", big_size=84, w_go="he", no_pill=True,
             heads=[("Your whole year's pay", 0.1, None)], head_size=58,
             say="Your whole year's salary? He makes it in under twelve hours."),
        dict(scene="art", art="pc_career", label="YOUR CAREER", w_you=0.1, w_him="under", years=40, weeks=2.7, no_pill=True,
             say="And your entire forty year career? Under three weeks."),
        dict(scene="art", art="pc_comment", typed="My salary: £28,000", reply="Haaland: about 9 hours ⏱", w_type=0.2, w_reply="how", no_pill=True,
             heads=[("Comment your salary 👇", 0.1, GOLD)], head_size=58,
             say="Comment your salary and I'll tell you how long it takes him."),
    ],
)
