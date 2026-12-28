"""Football Money #34: one Premier League place is worth £3.76m.
- 2025/26 merit payment: one share = £3.76m (£1.715m UK + £2.045m international); 20th gets 1 share, champions 20.
  Cross-check: Arsenal (champions) UK merit £34.3m = 20 x 1.715; international £40.9m = 20 x 2.045. (PL central payments
  release 26 Nov 2026; theesk.org analysis; Nairametrics.)
- 1st = £75.2m, 20th = £3.76m, 10th = 11 shares = £41.36m, 9th = £45.12m. Merit money only (not TV facility fees)."""
GOLD = "#e8b25a"
STORY = dict(
    series="FOOTBALL MONEY #34", title="One league place is worth £3.76 million",
    brand_late=True,
    palette=dict(bg1="#141b33", bg2="#05070f", glow="rgba(232,178,90,.25)", ink="#fff6ea", acc=GOLD, hi="#ffd99a", on_acc="#1a1208",
                 paper="#f4f1ea", stamp="#ff3b4e", good="#35e08a", cap_hi="#ffd99a"),
    bpm=120, music_amp=0.05, tail=0.8,
    caption_map={"three point seven six million": "£3.76 million", "seventy five million": "£75 million", "four million": "4 million",
                 "twenty shares": "20 shares", "one share": "1 share"},
    sfx_gain={"boom": 0.6, "stamp": 0.6, "thud": 0.5, "whoosh": 0.3, "pop": 0.35, "coin": 0.5, "riser": 0.4},
    beats=[
        dict(scene="art", cut=None, art="v_table", brand_t=99, no_pill=True, share=3.76, w_bottom="bottom", w_top="win", w_up="lifts",
             say="Your club finishing just one place higher is worth almost four million pounds. "
                 "Every Premier League place pays three point seven six million in merit money. "
                 "Finish bottom? One share. Three point seven six million. Win the league? Twenty shares. Seventy five million. "
                 "So that last day goal that lifts you from tenth to ninth? That's three point seven six million pounds. "
                 "Comment your club, and I'll tell you what your finish was worth."),
    ],
)
