"""Football Money #33: the £205 million goal (2026 Championship play-off final, Hull 1-0 Middlesbrough, 95th-minute winner).
- Deloitte: promotion worth at least £205m in extra revenue over the next 3 seasons (pre-match release, Hull figure).
- Hull won 1-0 at Wembley, 23 May 2026, late winner (~95th minute) -> 0-0 before it.
- £205m / 95 min = £2.16m a minute -> "over 2 million every minute".
- Your 40-year career on £40k (ONS median FT ~£40.9k, 2026) = £1.6m -> less than 1 minute of the game.
- Loser gets none of the promotion money (stays in the Championship). No real player likeness: generic amber striker."""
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
        dict(scene="art", cut=None, art="v_goal", brand_t=99, no_pill=True, w_goal=1.1, worth=205000000,
             cards=[("£205M", "PROMOTION<br>(DELOITTE)", "#1f4fbf", "promotion"),
                    ("£2M+", "EVERY<br>MINUTE", "#4f9fd8", "every"),
                    ("< 1 MIN", "YOUR WHOLE<br>40-YR CAREER", "#2a9d4b", "career"),
                    ("BORO", "GET NONE<br>OF IT", "#c8102e", "none")],
             say="You just watched a two hundred and five million pound goal. Play-off final, Hull versus Middlesbrough. Nil nil, ninety fifth minute. "
                 "Hull score, and they're in the Premier League. Deloitte reckon promotion is worth at least two hundred and five million pounds. "
                 "That's over two million for every minute of the game. Your whole forty year career? Less than one minute of this. "
                 "And Middlesbrough get none of it. What's the biggest goal your club's ever scored?"),
    ],
)
