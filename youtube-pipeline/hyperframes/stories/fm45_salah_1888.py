"""Football Money #45: what if prime Salah played when the Football League began (1888)? (same format as #29 Haaland, best retention)
- Everton played at Anfield 1884-1892; Liverpool FC formed 1892 (liverpoolfc.com).
- 1888 offside needed three opponents between attacker and goal (until 1925). Goal nets 1891.
- Best 1888 wages ~£4 a week (1888 press; Spartacus); most players part-time with day jobs.
- Salah reported ~£400,000 a week at Liverpool (Goal/The Sun; not confirmed by the club).
- Salah 32 PL goals in 38 games (2017/18) -> 22 games ~ 18. 1888-89 top scorer John Goodall 20 (some sources 21)."""
GOLD = "#e8b25a"
STORY = dict(
    series="FOOTBALL MONEY #45",
    title="What if prime Salah played in 1888?",
    brand_late=True,
    striker=dict(shirt="#c8102e", shorts="#c8102e", socks="#c8102e", num="11", num_col="#ffffff", hair="#17100b", skin="#b5784f", stache="#17100b",
                 tag="#c8102e", tag_fg="#ffffff", card="M. SALAH"),
    palette=dict(bg1="#2a1c0c", bg2="#07080f", glow="rgba(201,164,106,.28)", ink="#fff6ea", acc=GOLD, hi="#ffd99a",
                 on_acc="#1a1208", paper="#f4f1ea", stamp="#ff3b4e", good="#35e08a", cap_hi="#ffd99a"),
    bpm=116, music_amp=0.05, tail=1.0,
    caption_map={"eighteen eighty eight": "1888", "four pounds": "£4", "four hundred thousand": "£400,000", "three defenders": "3 defenders",
                 "twenty eighteen": "2018", "score eighteen": "score 18", "twenty two": "22", "got twenty": "got 20"},
    sfx_gain={"boom": 0.6, "stamp": 0.6, "thud": 0.5, "whoosh": 0.35, "pop": 0.35, "coin": 0.5, "riser": 0.45},
    beats=[
        dict(scene="art", cut=None, art="pc_fall", hook="What if prime Salah<br>played in 1888?", brand_t=99, no_pill=True, start_falling=True, from_year=2018,
             say="Prime Mo Salah. Dropped into eighteen eighty eight, the very first Football League season."),
        dict(scene="art", art="pc_anfield", no_pill=True, w_sign="anfield", w_ev="everton", w_lfc="liverpool", w_stamp="exist",
             say="Problem one: Anfield belongs to Everton. Liverpool doesn't even exist yet."),
        dict(scene="art", art="pc_mudpitch", label="1888 CONDITIONS", w_ball="ball", no_pill=True,
             chips=[("HEAVY LEATHER BOOTS", "heavy"), ("BALL SOAKS UP RAIN", "ball"), ("NO GOAL NETS", "no")],
             say="Heavy leather boots. A ball that soaks up the rain. No goal nets."),
        dict(scene="art", art="pc_offside", no_pill=True, w_three="three", w_run="those", w_flag="flagged",
             say="And offside? You need three defenders in front of you. Those runs in behind? Flagged."),
        dict(scene="art", art="pc_paypacket", label="THE PAY", no_pill=True, old=("1888 · BEST PAID", "£4"), new=("SALAH · REPORTED", "£400,000"),
             w_old="four", w_new="today",
             say="His wage: about four pounds a week, and he'd still need a day job. Today? A reported four hundred thousand."),
        dict(scene="art", art="pc_bars2", label="THE GOALS", a=("1888-89 TOP SCORER", "20"), c=("SALAH AT 2018 PACE", "18"), w_c=("eighteen", 1),
             no_pill=True, bar_top=910, a_h=300, cd_top=940, stamp=("NOT EVEN<br>TOP SCORER", "goodall"),
             say="At his twenty eighteen pace, he'd score eighteen in the twenty two game season. The top scorer, John Goodall, got twenty."),
        dict(scene="art", art="pc_era", btns=True, w_btn="comment", no_pill=True, tag_y=580, btn_top=700, now_tag="PRIME",
             heads=[("Best in 1888?", "so", GOLD)], head_size=60,
             say="So would prime Salah even be the best in eighteen eighty eight? Comment below."),
    ],
)
