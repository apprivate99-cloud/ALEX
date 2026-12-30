"""Football Money #37: Chelsea spent over £1bn and finished 10th.
- Transfer spend since the 2022 takeover: ~EUR1.69bn by Mar 2026 (FootballTransfers), ESPN EUR1.62bn -> 'over a billion pounds'.
- 24 May 2026: Sunderland 2-1 Chelsea at the Stadium of Light. Chelsea 10th, 52 pts, no Europe; promoted Sunderland into the
  Europa League, first European football since 1973 (Sky Sports, Flashscore, TSN).
- 2025/26 merit: 1st Arsenal £75.2m, 10th £41.36m (PL central payments). £41.4m < 1/20 of £1bn."""
GOLD = "#e8b25a"
STORY = dict(
    series="FOOTBALL MONEY #37", title="£1 billion spent, finished 10th",
    brand_late=True, fx=True,
    striker=dict(shirt="#034694", shorts="#034694", socks="#ffffff", num="", num_col="#fff", hair="#2a1a10", tag="#034694", tag_fg="#fff"),
    palette=dict(bg1="#141b33", bg2="#05070f", glow="rgba(232,178,90,.25)", ink="#fff6ea", acc=GOLD, hi="#ffd99a", on_acc="#1a1208",
                 paper="#f4f1ea", stamp="#ff3b4e", good="#35e08a", cap_hi="#ffd99a"),
    bpm=124, music_amp=0.05, tail=0.8,
    caption_map={"a billion pounds": "£1 billion", "two one": "2-1", "forty one million": "£41 million", "seventy five": "£75 million",
                 "nineteen seventy three": "1973", "tenth": "10th"},
    sfx_gain={"boom": 0.6, "stamp": 0.6, "thud": 0.5, "whoosh": 0.3, "pop": 0.35, "coin": 0.45, "riser": 0.4},
    beats=[
        dict(scene="art", cut=None, art="v_stack", brand_t=99, no_pill=True, total=1, fmt="bn", suf="+", w_go=.1, kicker="SPENT ON PLAYERS SINCE 2022",
             sub="TRANSFER FEES ONLY · NOT WAGES", n=16,
             say="This club spent over a billion pounds on players, and finished tenth."),
        dict(scene="art", art="v_board", brand_t=99, no_pill=True, teams=("SUNDERLAND", "CHELSEA"), score=(2, 1), clock="FULL TIME",
             kicker="FINAL DAY · PREMIER LEAGUE", date="24 MAY 2026", name_size=46,
             say="It's Chelsea. On the final day, they lost two one at Sunderland."),
        dict(scene="art", art="v_level", brand_t=99, no_pill=True, kicker="WHO GOT EUROPE?", sign="vs",
             clubs=[("SUNDERLAND", "#e2001a", "#ffffff", "EUROPE ✓", [("FIRST SINCE 1973", "#2a9d4b", "first")]),
                    ("CHELSEA", "#034694", "#ffffff", "EUROPE ✗", [("10TH · 52 PTS", "#c8102e", "chelsea")])],
             say="Sunderland, just promoted, are in Europe for the first time since nineteen seventy three. Chelsea? No Europe at all."),
        dict(scene="art", art="v_versus", brand_t=99, no_pill=True, kicker="PREMIER LEAGUE MERIT MONEY",
             rows=[("1ST · ARSENAL", "£75.2M", 1.0, "#c8102e", "champions"), ("10TH · CHELSEA", "£41.4M", .55, "#034694", "tenth")],
             stamp=("< 1/20 OF THE SPEND", "#c8102e", 1, "twentieth"), stamp_below=True,
             say="The champions got seventy five million in merit money. Tenth got forty one. Not even a twentieth of what they spent."),
        dict(scene="art", art="v_stack", brand_t=99, no_pill=True, total=1, fmt="bn", suf="+", w_go=.1, kicker="CHELSEA · 10TH · NO EUROPE",
             sub="", n=16, heads=[("Was it worth it?", 0.05, "#e8b25a")], head_size=56,
             say="Was it worth a billion?"),
    ],
)
