"""Football Money #5: Ronaldo vs a GP.
Facts: Ronaldo's June 2025 Al Nassr renewal reported at ~£178m a year basic wages (~£488k a day) - press estimates
(Goal, SPORTbible, FourFourTwo); not club-confirmed. Salaried GP pay range, England 2026/27: £78,699-£118,759
(NHS Employers circular MD 1/2026, DDRB +3.5%). Comparisons use the TOP of the GP range:
£178m / £118,759 = ~1,500x (>1,000x); £118,759 at £5.64/s = 5h 50m; £488k/day = 4.1 GP-years."""
RATE = 178_000_000 / (365 * 86400)
GOLD, GREEN, RED = "#e8b25a", "#6ee7a0", "#ff5a5f"
STORY = dict(
    series="FOOTBALL MONEY #5",
    title="Ronaldo vs a doctor",
    pay="£178M A YEAR", brand_late=True, rate=RATE, live_label="RONALDO HAS EARNED",
    palette=dict(bg1="#232a4a", bg2="#07080f", glow="rgba(232,178,90,.28)", ink="#fff6ea", acc=GOLD, hi="#ffd99a",
                 on_acc="#1a1208", paper="#f4f1ea", stamp="#ff3b4e", good="#35e08a", cap_hi="#ffd99a"),
    bpm=118, music_amp=0.05,
    caption_map={"one hundred and seventy eight million pounds": "£178 million", "one hundred and nineteen thousand": "£119,000",
                 "one hundred and sixty pounds": "£160"},
    sfx_gain={"boom": 0.6, "stamp": 0.6, "thud": 0.5, "whoosh": 0.3, "pop": 0.35, "coin": 0.45, "riser": 0.45},
    beats=[
        dict(scene="art", cut=None, art="pc_split", mult="1,000×", mult_sub="MORE THAN A DOCTOR", w_mult=0.12, brand_t=2.0, no_pill=True,
             say="This man kicks a football for a living and earns over a thousand times more than a doctor."),
        dict(scene="art", art="pc_amount", label="THE PAY", amount="£178M", w_num="one",
             heads=[("How much does Ronaldo make?", "how", None)], head_size=60,
             say="So how much does Cristiano Ronaldo make? About one hundred and seventy eight million pounds a year."),
        dict(scene="art", art="pc_worker", label="THE DOCTOR", amount="£118,759", sub="TOP GP PAY", w_num="up",
             heads=[("A GP in England", "a", None)],
             say="A GP in England earns up to around one hundred and nineteen thousand."),
        dict(scene="art", art="pc_clock", label="THE HOURS", hours=5.83, w_go="ronaldo", bar_label="A GP'S WHOLE YEAR",
             heads=[("Under 6 hours", "under", GOLD)],
             say="Ronaldo earns that in under six hours."),
        dict(scene="art", art="pc_people", label="THE DAY", n=4, w_go="four", step=.3,
             heads=[("Every single day", "every", None), ("= 4 GPs' yearly pay", "four", GOLD)],
             say="Every single day, he makes what four GPs earn in a year."),
        dict(scene="art", art="pc_bignum", label="THE CLOCK",
             heads=[("Since you started watching", "since", None)], head_size=58, no_live=True,
             say="Since you started watching this, he's made around one hundred and sixty pounds."),
        dict(scene="art", art="pc_end2", label="YOU DECIDE", w_btn="is",
             heads=[("Is he worth it?", "worth", GOLD)],
             say="So, is he worth it?"),
    ],
)
