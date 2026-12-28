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
        dict(scene="art", cut=None, art="v_table2", brand_t=99, no_pill=True, share=3.76,
             hl={8: ("#0057b8", "#ffffff"), 9: ("#d71920", "#ffffff")},
             labels={8: [("BRIGHTON · 53 PTS", "#0057b8", "brentford"), ("LOST 3-0 · STILL 8TH", "#0057b8", "lose"), ("£48.9M + EUROPE ✓", "#0057b8", "europe")],
                     9: [("BRENTFORD · 53 PTS", "#d71920", "brentford"), ("9TH ON GOAL DIFF", "#d71920", "ninth"), ("£45.1M · NO EUROPE", "#d71920", "europe")],
                     1: [("1ST: £75.2M", "#b07a1e", "champions")]},
             bag=(9, 8, "that"),
             say="Your club finishing one place higher is worth three point seven six million pounds. Ask Brentford. "
                 "Final day, level on fifty three points with Brighton. Brighton lose three nil, but finish eighth on goal difference. Brentford, ninth. "
                 "That one place? Three point seven six million in merit money. Champions get seventy five million. "
                 "And Brighton got Europe too. Which club pipped yours?"),
    ],
)
