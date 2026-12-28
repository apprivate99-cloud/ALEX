"""Football Money #30 (v3, after 5-agent review): you fall into 1888 with £20 - and you're rich. For about 10 seconds.
- Very best 1888 players got up to £4 a week (Otago Witness 1888: big-club average 30s, 'clever players' up to £4) -> 5 weeks.
- A League ticket cost about sixpence (6d minimum, Spartacus/Dave Russell). £20 = 4,800d = 800 sixpences.
- 1888-89: 12 clubs, 22 games -> 11 home games; 800/11 = 72.7 -> "72 years of home games" (no end year: war years).
- Twist: 1888 Bank of England notes were paper (white, one-sided); Victoria reigned (1837-1901). Today's £20 is polymer
  with King Charles III -> nobody in 1888 would take it. Ends 'In 1888.' -> loops into the opening line."""
GOLD = "#e8b25a"
STORY = dict(
    series="FOOTBALL MONEY #30",
    title="You fall into 1888 with £20. You are broke.",
    brand_late=True,
    striker=dict(shirt="#3b4252", shorts="#2b3a5a", socks="#2b3a5a", num="", num_col="#fff", hair="#5a3a22", tag="#3b4252", tag_fg="#fff"),
    palette=dict(bg1="#2a1c0c", bg2="#07080f", glow="rgba(201,164,106,.28)", ink="#fff6ea", acc=GOLD, hi="#ffd99a",
                 on_acc="#1a1208", paper="#f4f1ea", stamp="#ff3b4e", good="#35e08a", cap_hi="#ffd99a"),
    bpm=118, music_amp=0.05, tail=1.0,
    caption_map={"eighteen eighty eight": "1888", "twenty pound": "£20", "twenty quid": "£20", "eight hundred": "800",
                 "seventy two years": "72 years", "four pounds": "£4", "five weeks": "5 weeks", "twenty pounds": "£20"},
    sfx_gain={"boom": 0.6, "stamp": 0.6, "thud": 0.5, "whoosh": 0.35, "pop": 0.35, "coin": 0.5, "riser": 0.45},
    beats=[
        dict(scene="art", cut=None, art="pc_fall", hook="1888 football match.<br>You've got £20.", brand_t=99, no_pill=True, start_falling=True, note=True,
             say="You fall through the pitch into an eighteen eighty eight football match, with a twenty pound note. And you're rich. For about ten seconds."),
        dict(scene="art", art="pc_contract", no_pill=True, w_weeks="five", w_sign="five",
             say="The very best players got up to four pounds a week. You could pay a star for five weeks."),
        dict(scene="art", art="pc_tickets", no_pill=True, w_price=0.1, w_count="eight", w_years="every", years=72, yr_mode="years",
             say="A ticket's about sixpence. That's eight hundred tickets. Every home game for seventy two years."),
        dict(scene="art", art="pc_fake", no_pill=True, w_plastic="plastic", w_king="king", w_vic="victoria", w_fake="fake", w_broke="broke",
             say="Then they look at your note. It's plastic, with a King on it. Victoria's on the throne. Fake. You're broke. In eighteen eighty eight."),
    ],
)
