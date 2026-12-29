"""Football Money #33: the £205 million goal (2026 Championship play-off final, Hull 1-0 Middlesbrough, 95th-minute winner).
- Deloitte: promotion worth at least £205m in extra revenue over the next 3 seasons (pre-match release, Hull figure).
- Hull won 1-0 at Wembley, 23 May 2026, late winner (McBurnie, 90+5, after keeper Brynn dropped a cross) -> 0-0 before it.
- £205m / 95 min = £2.16m a minute -> "over 2 million every minute".
- Your 40-year career on £40k (ONS median FT ~£40.9k, 2026) = £1.6m -> less than 1 minute of the game.
- Southampton beat Boro in the semi but were expelled on 19 May 2026 for spying on rivals' training (ESPN, Irish Times); Boro reinstated.
- ONS median FT pay £40,911 (Apr 2026) x 40 = £1.64m ("about 1.6 million"). No real player likeness: generic amber striker."""
GOLD = "#e8b25a"
STORY = dict(
    series="FOOTBALL MONEY #33", title="The £205 million goal",
    brand_late=True,
    striker=dict(shirt="#f5a12c", shorts="#111111", socks="#f5a12c", num="", num_col="#111", hair="#5a3a22", tag="#f5a12c", tag_fg="#111"),
    palette=dict(bg1="#141b33", bg2="#05070f", glow="rgba(232,178,90,.25)", ink="#fff6ea", acc=GOLD, hi="#ffd99a", on_acc="#1a1208",
                 paper="#f4f1ea", stamp="#ff3b4e", good="#35e08a", cap_hi="#ffd99a"),
    bpm=124, music_amp=0.05, tail=0.8,
    caption_map={"two hundred and five million pound": "£205 million", "two hundred and five million pounds": "£205 million", "nil nil": "0-0",
                 "ninety fifth": "95th", "two million": "£2 million", "forty year": "40 year", "one minute": "1 minute"},
    sfx_gain={"boom": 0.7, "stamp": 0.6, "thud": 0.5, "whoosh": 0.3, "pop": 0.35, "coin": 0.45, "riser": 0.45},
    beats=[
        dict(scene="art", cut=None, art="v_goal2", brand_t=99, no_pill=True, cards=[], worth=200000000, worth_suffix="+", worth_label="THIS GOAL IS WORTH",
             say="This goal is worth over two hundred million pounds."),
        dict(scene="art", brand_t=99, art="v_board", no_pill=True, teams=("HULL", "BORO"), score=(0, 0), clock="90+5'", kicker="PLAY-OFF FINAL · WEMBLEY",
             say="Play-off final, Wembley. Hull against Middlesbrough. Nil nil, ninety fifth minute."),
        dict(scene="art", brand_t=99, art="v_goal2", no_pill=True, cards=[], no_worth=True, worth_label="REPLAY: THE KEEPER DROPS IT",
             say="The keeper drops it, and Hull score."),
        dict(scene="art", brand_t=99, art="v_stack", no_pill=True, total=205, w_go="promotion", kicker="PROMOTION",
             sub="AT LEAST · OVER 3 SEASONS · DELOITTE",
             say="That's promotion to the Premier League. Deloitte say it's worth at least two hundred and five million pounds."),
        dict(scene="art", brand_t=99, art="v_versus", no_pill=True, kicker="WHICH IS BIGGER?",
             rows=[("1 MINUTE OF THIS GAME", "£2.2M", 1.0, "#e8b25a", "minute"), ("YOUR WHOLE 40-YEAR CAREER", "£1.6M", .74, "#4f9fd8", "career")],
             stamp=("LOSES", "#c8102e", 1, "loses"),
             say="That's over two million for every minute. Your whole forty year career? About one point six million. It loses."),
        dict(scene="art", brand_t=99, art="v_bracket", no_pill=True, kicker="AND MIDDLESBROUGH?",
             teams=(("SOUTHAMPTON", "#d71920", "#ffffff"), ("MIDDLESBROUGH", "#e21b23", "#ffffff"), ("HULL CITY", "#f5a12c", "#111111")),
             w_out="kicked", w_in="final", w_res="lost",
             say="Middlesbrough weren't even meant to be there. Southampton beat them, then got kicked out for spying. Boro got the final, and lost."),
        dict(scene="art", brand_t=99, art="v_board", no_pill=True, teams=("HULL", "BORO"), score=(1, 0), clock="FULL TIME", kicker="£200M+ FROM ONE GOAL",
             heads=[("Which goal changed your club forever?", 0.05, "#e8b25a")], head_size=50, say="Which goal changed your club forever?"),
    ],
)
