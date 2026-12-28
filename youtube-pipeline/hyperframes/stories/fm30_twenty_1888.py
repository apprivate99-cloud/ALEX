"""Football Money #30: you fall into 1888 with a £20 note.
- Football League minimum adult admission 6d (sixpence) in its early years (Spartacus Educational, citing Dave Russell;
  Johnes & Taylor, History & Policy). £20 = 4,800 pence = 800 sixpences.
- 1888-89: 12 clubs, 22 games each -> 11 home games. 800 / 11 = 72.7 -> "72 years" -> 1888 + 72 = 1960.
- Best 1888 wages ~£4 a week (from #9 research) -> £20 = 5 weeks.
- Today: the cheapest match ticket at most PL grounds is ~£30+ (BBC Price of Football: average cheapest ~£29-30, older)."""
GOLD = "#e8b25a"
STORY = dict(
    series="FOOTBALL MONEY #30",
    title="You fall into 1888 with £20",
    brand_late=True,
    striker=dict(shirt="#3b4252", shorts="#2b3a5a", socks="#2b3a5a", num="", num_col="#fff", hair="#5a3a22", tag="#3b4252", tag_fg="#fff"),
    palette=dict(bg1="#2a1c0c", bg2="#07080f", glow="rgba(201,164,106,.28)", ink="#fff6ea", acc=GOLD, hi="#ffd99a",
                 on_acc="#1a1208", paper="#f4f1ea", stamp="#ff3b4e", good="#35e08a", cap_hi="#ffd99a"),
    bpm=118, music_amp=0.05, tail=1.0,
    caption_map={"eighteen eighty eight": "1888", "twenty pound": "£20", "twenty quid": "£20", "eight hundred": "800",
                 "seventy two years": "72 years", "four pounds": "£4", "five weeks": "5 weeks", "twenty pounds": "£20"},
    sfx_gain={"boom": 0.6, "stamp": 0.6, "thud": 0.5, "whoosh": 0.35, "pop": 0.35, "coin": 0.5, "riser": 0.45},
    beats=[
        dict(scene="art", cut=None, art="pc_fall", hook="You fell into 1888<br>with £20", brand_t=99, no_pill=True, start_falling=True, note=True,
             say="Imagine you fell through time into an eighteen eighty eight football match, with a twenty pound note in your pocket."),
        dict(scene="art", art="pc_tickets", no_pill=True, w_price=0.1, w_count="twenty", w_years="every", years=72,
             say="A ticket costs sixpence. So your twenty quid buys eight hundred tickets. That's every home game for seventy two years."),
        dict(scene="art", art="pc_contract", no_pill=True, w_weeks="five", w_sign="five",
             say="Or the best players earn about four pounds a week. You could pay a star's wages for five weeks."),
        dict(scene="art", art="pc_denied", no_pill=True, w_board=0.1, w_x="won't", price=30,
             say="Today, twenty pounds won't even get you into most Premier League grounds."),
        dict(scene="art", art="pc_era", btns=True, w_btn="would", no_pill=True, tag_y=520, btn_top=650,
             heads=[("Would you go back?", "would", GOLD)], head_size=58,
             say="So, would you go back?"),
    ],
)
