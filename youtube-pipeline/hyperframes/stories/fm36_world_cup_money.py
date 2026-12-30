"""Football Money #36: World Cup 2026 prize money vs the Club World Cup.
- Group-stage exits (33rd-48th) got $10m each; 3rd England $30m (beat France 6-4, 18 Jul 2026); runners-up Argentina $34m;
  winners Spain $51m; $871m paid in total (AP via ABC/MPR/TSN, Fortune, SI). Dec 2025 FIFA figures were $9m + $1.5m prep,
  so 'at least $10m' holds either way. Money goes to the federations, not the players.
- Chelsea won the 2025 Club World Cup (3-0 v PSG): $114.6m prize money (SI full list; Swiss Ramble) = more than double Spain."""
GOLD = "#e8b25a"
STORY = dict(
    series="FOOTBALL MONEY #36", title="Lose every World Cup game, still get $10 million",
    brand_late=True, fx=True,
    striker=dict(shirt="#c60b1e", shorts="#0a2a6b", socks="#0a2a6b", num="", num_col="#fff", hair="#2a1a10", tag="#c60b1e", tag_fg="#fff"),
    palette=dict(bg1="#141b33", bg2="#05070f", glow="rgba(232,178,90,.25)", ink="#fff6ea", acc=GOLD, hi="#ffd99a", on_acc="#1a1208",
                 paper="#f4f1ea", stamp="#ff3b4e", good="#35e08a", cap_hi="#ffd99a"),
    bpm=124, music_amp=0.05, tail=0.8,
    caption_map={"ten million dollars": "$10 million", "thirty million": "$30 million", "thirty four million": "$34 million",
                 "fifty one million dollars": "$51 million", "a hundred and fourteen million dollars": "$114 million", "six four": "6-4"},
    sfx_gain={"boom": 0.6, "stamp": 0.6, "thud": 0.5, "whoosh": 0.3, "pop": 0.35, "coin": 0.45, "riser": 0.4},
    beats=[
        dict(scene="art", cut=None, art="v_stack", brand_t=99, no_pill=True, total=10, cur="$", w_go=.1, kicker="LOSE ALL 3 GAMES",
             sub="WORLD CUP 2026 · AT LEAST · FIFA", n=12,
             say="Lose every game at the World Cup, and your country still gets at least ten million dollars."),
        dict(scene="art", art="v_versus", brand_t=99, no_pill=True, kicker="WORLD CUP 2026 PRIZE MONEY", gap=250,
             rows=[("3RD · ENGLAND", "$30M", .59, "#4f9fd8", "england"), ("2ND · ARGENTINA", "$34M", .67, "#75aadb", "argentina"),
                   ("WINNERS · SPAIN", "$51M", 1.0, "#e8b25a", "spain")],
             say="England beat France six four for third. Thirty million. Argentina lost the final, thirty four million. Spain won it. Fifty one million dollars."),
        dict(scene="art", art="v_versus", brand_t=99, no_pill=True, kicker="BUT A YEAR EARLIER…",
             rows=[("SPAIN · WON THE WORLD CUP", "$51M", .45, "#c60b1e", 0.3), ("CHELSEA · CLUB WORLD CUP 2025", "$114.6M", 1.0, "#034694", "chelsea")],
             stamp=("2X+", "#e8b25a", 1, "double"),
             say="But a year earlier, Chelsea won the Club World Cup, and got a hundred and fourteen million dollars. More than double."),
        dict(scene="art", art="v_level", brand_t=99, no_pill=True, kicker="WHICH WOULD YOU RATHER WIN?", sign="vs",
             clubs=[("WORLD CUP", "#c60b1e", "#ffc400", "$51M", []), ("CLUB WC", "#034694", "#ffffff", "$114.6M", [])],
             heads=[("Comment below 👇", "which", "#e8b25a")], head_size=50,
             say="Which would you rather win?"),
    ],
)
