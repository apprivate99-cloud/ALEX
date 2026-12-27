"""Football Money #29: what if Haaland played when the Football League began (1888)? (follow-up to #9 Kane)
- Football League founded 1888. Best 1888 wages ~£4 a week (1888 newspaper via the #9 research); £4 then ~ £700 today.
- Haaland ~£525,000 a week (Capology-style estimate) -> £52.08 a minute -> £700 in ~13.4 min ("under fifteen minutes").
- 1888-89 top scorer John Goodall (Preston) 21 league goals. Haaland 36 PL goals in 2022/23 (PL single-season record)."""
GOLD = "#e8b25a"
STORY = dict(
    series="FOOTBALL MONEY #29",
    title="What if Haaland played in 1888?",
    pay="£525K A WEEK", brand_late=True,
    striker=dict(shirt="#6cabdd", shorts="#ffffff", socks="#6cabdd", num="9", num_col="#ffffff", hair="#e6c27a", tag="#6cabdd", tag_fg="#0b1a2e", card="E. HAALAND"),
    palette=dict(bg1="#2a1c0c", bg2="#07080f", glow="rgba(201,164,106,.28)", ink="#fff6ea", acc=GOLD, hi="#ffd99a",
                 on_acc="#1a1208", paper="#f4f1ea", stamp="#ff3b4e", good="#35e08a", cap_hi="#ffd99a"),
    bpm=116, music_amp=0.05, tail=1.2,
    caption_map={"eighteen eighty eight": "1888", "four pounds": "£4", "five hundred and twenty five thousand": "£525,000", "seven hundred pounds": "£700",
                 "fifteen minutes": "15 minutes", "twenty one": "21", "thirty six": "36"},
    sfx_gain={"boom": 0.6, "stamp": 0.6, "thud": 0.5, "whoosh": 0.35, "pop": 0.35, "coin": 0.5, "riser": 0.45},
    beats=[
        dict(scene="art", cut=None, art="pc_fall", hook="What if Haaland<br>played in 1888?", brand_t=99, no_pill=True, start_falling=True,
             say="What if Erling Haaland played when the Football League began?"),
        dict(scene="art", art="pc_paypacket", label="THE PAY", no_pill=True, old=("1888 · BEST PAID", "£4"), new=("2026 · HAALAND", "£525,000"),
             w_old=0.1, w_new="haaland",
             say="In eighteen eighty eight, the best players got about four pounds a week. Haaland is paid around five hundred and twenty five thousand."),
        dict(scene="art", art="pc_stopwatch", label="IN TODAY'S MONEY", amount="£700", secs=13 * 60 + 26, w_amt=0.1, w_go="earns", no_pill=True, amt_top=500, amt_size=124,
             heads=[("Haaland earns that in…", "earns", None)], head_size=56,
             say="That's about seven hundred pounds in today's money. Haaland earns that in under fifteen minutes."),
        dict(scene="art", art="pc_mill", label="MONDAY MORNING", w_card="mill", no_pill=True,
             heads=[("He'd need a day job", "back", None)], head_size=60,
             say="Back then, he'd need a day job, in a mill or a factory."),
        dict(scene="art", art="pc_bars2", label="THE GOALS", a=("1888-89 TOP SCORER", "21"), c=("HAALAND 2022/23", "36"), w_c="haaland", no_pill=True, bar_top=700, a_h=280, cd_top=720,
             say="The top scorer that first season got twenty one goals. Haaland once scored thirty six in a single Premier League season."),
        dict(scene="art", art="pc_mudpitch", label="1888 CONDITIONS", w_ball="could", no_pill=True,
             chips=[("MUDDY PITCHES", "muddy"), ("HEAVY LEATHER BALL", "heavy"), ("BRUTAL TACKLES", "brutal")],
             heads=[("Could he hack it?", "could", GOLD)],
             say="But could he hack it? The muddy pitches, the heavy leather ball, the brutal tackles."),
        dict(scene="art", art="pc_era", btns=True, w_btn="what", no_pill=True, tag_y=520, btn_top=650,
             heads=[("What do you think?", "what", GOLD), ("Could Haaland hack it?", "could", GOLD)], head_size=62,
             say="What do you think? Could Haaland hack it?"),
    ],
)
