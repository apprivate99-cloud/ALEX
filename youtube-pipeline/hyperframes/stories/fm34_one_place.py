"""Football Money #34 (v2, after review): one Premier League place = £3.76m. True story: Brentford v Brighton, 2025/26.
- 2025/26 merit payment: one share = £3.76m (£1.715m UK + £2.045m international); 20th = 1 share, champions 20 = £75.2m.
  Cross-check: Arsenal (champions, 85 pts) merit £34.3m UK + £40.9m intl = £75.2m = 20 shares (PL central payments release
  26 Nov 2026; theesk.org; Nairametrics).
- Final day 2025/26: Brighton lost 3-0 at home to Man Utd but finished 8th on goal difference, level on 53 pts with
  Brentford (drew 1-1 at Liverpool, 9th). Brighton also took a Conference League place (TSN, theScore).
- 8th = 13 shares = £48.88m, 9th = 12 = £45.12m -> the gap is exactly £3.76m."""
GOLD = "#e8b25a"
STORY = dict(
    series="FOOTBALL MONEY #34", title="One league place is worth £3.76 million",
    brand_late=True,
    palette=dict(bg1="#141b33", bg2="#05070f", glow="rgba(232,178,90,.25)", ink="#fff6ea", acc=GOLD, hi="#ffd99a", on_acc="#1a1208",
                 paper="#f4f1ea", stamp="#ff3b4e", good="#35e08a", cap_hi="#ffd99a"),
    bpm=120, music_amp=0.05, tail=0.8,
    caption_map={"three point seven six million": "£3.76 million", "seventy five million": "£75 million", "fifty three": "53",
                 "three nil": "3-0", "eighth": "8th", "ninth": "9th"},
    sfx_gain={"boom": 0.6, "stamp": 0.6, "thud": 0.5, "whoosh": 0.3, "pop": 0.35, "coin": 0.5, "riser": 0.4},
    beats=[
        dict(scene="art", cut=None, art="v_board", brand_t=99, no_pill=True, teams=("BRIGHTON", "MAN UTD"), score=(0, 3), clock="FULL TIME",
             kicker="FINAL DAY · 2025/26", stamp=("+£3.76M", "#e8b25a"), w_stamp="still", name_size=50,
             say="This team lost three nil on the final day, and still banked an extra three point seven six million pounds."),
        dict(scene="art", brand_t=99, art="v_level", no_pill=True, kicker="LEVEL ON POINTS", sign="=",
             clubs=[("BRIGHTON", "#0057b8", "#ffffff", "53 PTS", []), ("BRENTFORD", "#d71920", "#ffffff", "53 PTS", [])],
             say="Brighton and Brentford, both on fifty three points."),
        dict(scene="art", brand_t=99, art="v_board", no_pill=True, teams=("LIVERPOOL", "BRENTFORD"), score=(1, 1), clock="FULL TIME", kicker="BRENTFORD'S FINAL DAY", name_size=46,
             say="Brentford draw at Liverpool."),
        dict(scene="art", brand_t=99, art="v_level", no_pill=True, kicker="GOAL DIFFERENCE DECIDES IT", sign="vs",
             clubs=[("BRIGHTON", "#0057b8", "#ffffff", "8TH", [("ON GOAL DIFF ✓", "#2a9d4b", "eighth")]),
                    ("BRENTFORD", "#d71920", "#ffffff", "9TH", [("ONE PLACE BELOW", "#c8102e", "ninth")])],
             say="Brighton finish eighth on goal difference. Brentford, ninth."),
        dict(scene="art", brand_t=99, art="v_versus", no_pill=True, kicker="PREMIER LEAGUE MERIT MONEY",
             rows=[("8TH · BRIGHTON", "£48.9M", 1.0, "#0057b8", "every"), ("9TH · BRENTFORD", "£45.1M", .923, "#d71920", "three")],
             stamp=("-£3.76M", "#c8102e", 1, "merit"),
             say="Every Premier League place is worth three point seven six million in merit money."),
        dict(scene="art", brand_t=99, art="v_level", no_pill=True, kicker="AND THERE'S MORE…", sign="vs",
             clubs=[("BRIGHTON", "#0057b8", "#ffffff", "EUROPE ✓", [("CONFERENCE LEAGUE", "#2a9d4b", "europe")]),
                    ("BRENTFORD", "#d71920", "#ffffff", "EUROPE ✗", [("NO EUROPE", "#c8102e", "europe")])],
             heads=[("Which club pipped yours?", "which", "#e8b25a")], head_size=52,
             say="And Brighton got Europe too. Which club pipped yours?"),
    ],
)
