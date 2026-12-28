"""Football Money #31 (v3, after 5-agent review): ONE continuous shot. A real-time counter shows what Haaland has earned
since you hit play (87p a second) while a bar fills to YOUR hour at work (£35k job = £17.95/h) and stamps PASSED at ~20.7 s.
- Haaland ~£525,000 a week (reportedly; Capology est. base £27.3m/yr 2026/27) -> /604,800 s = 86.8p a second; £52.08 a minute.
- £35,000 / £52.08 a minute = 672 min = 11.2 h ("just over 11 hours").
- 40 x £35k = £1.4m / £525k = 2.67 weeks = 18.7 days ("about 19 days").
- £35k / (37.5 h x 52) = £17.95 an hour -> 1795p / 86.8p = 20.7 s.
- No fake comment/like counts on screen (review fix)."""
GOLD = "#e8b25a"
STORY = dict(
    series="FOOTBALL MONEY #31", title="Haaland earns your hour before this video ends",
    pay="£525K A WEEK", brand_late=True,
    striker=dict(shirt="#6cabdd", shorts="#ffffff", socks="#6cabdd", num="9", num_col="#ffffff", hair="#e6c27a", tag="#6cabdd", tag_fg="#0b1a2e"),
    palette=dict(bg1="#0f1f3a", bg2="#05070d", glow="rgba(108,171,221,.30)", ink="#f4f8ff", acc=GOLD, hi="#ffd99a", on_acc="#1a1208", paper="#f4f1ea", stamp="#ff3b4e", good="#35e08a", cap_hi="#ffd99a"),
    bpm=120, music_amp=0.05, tail=1.0,
    caption_map={"thirty five thousand pounds": "£35,000", "five hundred and twenty five thousand": "£525,000", "fifty two pounds": "£52",
                 "twelve hours": "12 hours", "forty year": "40 year", "three weeks": "3 weeks", "eighty seven p": "87p", "eleven hours": "11 hours", "nineteen days": "19 days", "thirty five thousand": "35,000"},
    sfx_gain={"boom": 0.6, "stamp": 0.6, "thud": 0.5, "whoosh": 0.35, "pop": 0.35, "coin": 0.5, "riser": 0.45},
    beats=[
        dict(scene="art", cut=None, art="v_race", brand_t=99, no_pill=True, rate=86.8, hour_p=1795,
             cards=[("£525K", "A WEEK<br>(REPORTEDLY)", "#1f4fbf", "reportedly"),
                    ("87p", "EVERY<br>SECOND", "#4f9fd8", "eighty"),
                    ("11 HRS", "TO EARN<br>YOUR £35K", "#2a9d4b", ("earn", 1)),
                    ("19 DAYS", "YOUR WHOLE<br>40-YR CAREER", "#c8102e", "whole")],
             cta=("COMMENT YOUR SALARY 👇", "comment"),
             say="By the end of this video, Erling Haaland will have earned more than your hour at work. "
                 "He's reportedly on five hundred and twenty five thousand pounds a week. That's eighty seven p every second. "
                 "Earn thirty five thousand a year? He makes that in just over eleven hours. "
                 "Your whole forty year career? About nineteen days. "
                 "Comment your salary and I'll work out yours. And that bar up top? That was your hour. Gone."),
    ],
)
