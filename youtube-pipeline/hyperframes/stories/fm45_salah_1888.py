"""Football Money #45: what if prime Salah played when the Football League began (1888)? (same format as #29 Haaland, best retention)
- Everton played at Anfield 1884-1892; Liverpool FC formed 1892 (liverpoolfc.com).
- 1888 offside needed three opponents between attacker and goal (until 1925). Goal nets 1891.
- Best 1888 wages ~£4 a week (1888 press; Spartacus); most players part-time with day jobs.
- Salah reported ~£400,000 a week at Liverpool (Goal/The Sun; not confirmed by the club).
- Salah 32 PL goals in 38 games (2017/18, then a 38-game record) -> 22 games ~ 18. 1888-89 top scorer John Goodall 20 (some sources 21)."""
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
                 "problem one": "Problem 1", "problem two": "Problem 2", "problem three": "Problem 3", "problem four": "Problem 4",
                 "score eighteen": "score 18", "got twenty": "got 20"},
    sfx_gain={"boom": 0.6, "stamp": 0.6, "thud": 0.5, "whoosh": 0.35, "pop": 0.35, "coin": 0.5, "riser": 0.45},
    beats=[
        dict(scene="art", cut=None, art="pc_warp", hook="What if prime Salah<br>played in 1888?", brand_t=99, no_pill=True, from_year=2018,
             w_land="eighteen", w_bad="nightmare",
             say="Prime Salah just got sent back to eighteen eighty eight. And it's a nightmare."),
        dict(scene="art", art="pc_anfield", no_pill=True, prob="PROBLEM 1", w_sign="anfield", w_ev="everton", w_lfc="liverpool", w_stamp="exist",
             say="Problem one: he walks into Anfield, and it's Everton's ground. Liverpool doesn't even exist yet."),
        dict(scene="art", art="pc_mudpitch", w_ball="ball", no_pill=True,
             chips=[("HEAVY LEATHER", "heavy"), ("SOAKS UP RAIN", "rain"), ("TRY HEADING THAT", "try")],
             heads=[("<span style=\"display:inline-block;padding:8px 30px;border-radius:16px;background:#e8343a;color:#fff\">PROBLEM 2: THE BALL</span>", 0.05, None)], head_size=48,
             say="Problem two: the ball. Heavy leather. And in the rain, it gets even heavier. Try heading that."),
        dict(scene="art", art="pc_offside", no_pill=True, prob="PROBLEM 3", w_three=("three", 1), w_run="every", w_flag="flagged",
             say="Problem three: offside. You need three defenders in front of you. Every run in behind? Flagged."),
        dict(scene="art", art="pc_paypacket", no_pill=True, old=("1888 · BEST PAID", "£4"), new=("SALAH · REPORTED", "£400,000"),
             w_old=("four", 1), w_new="today", dy=40, heads=[("<span style=\"display:inline-block;padding:8px 30px;border-radius:16px;background:#e8343a;color:#fff\">PROBLEM 4: THE MONEY</span>", 0.05, None)], head_size=40,
             say="Problem four: the money. About four pounds a week. Today he's on a reported four hundred thousand."),
        dict(scene="art", art="pc_bars2", a=("1888-89 TOP SCORER", "20"), c=("SALAH AT RECORD PACE", "18"), w_c="eighteen",
             no_pill=True, bar_top=910, a_h=300, cd_top=940, stamp=("NOT EVEN<br>TOP SCORER", "twenty"), stamp_top=480,
             say="And the worst part? At his record pace, he'd score eighteen. The top scorer that season got twenty."),
        dict(scene="art", art="pc_era", btns=True, w_btn="comment", no_pill=True, tag_y=580, btn_top=700, now_tag="PRIME",
             heads=[("Best in 1888?", 0.05, GOLD)], head_size=60,
             say="Prime Salah, not even the best in eighteen eighty eight? Comment below."),
    ],
)
