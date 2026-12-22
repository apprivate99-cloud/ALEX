"""Football Money #22 (new bold format test): Ronaldo earns your yearly salary in under 90 minutes.
- Forbes 2026: Ronaldo $300m/yr (pre-tax). GBP/USD ~1.29 (mid-Dec 2026) -> ~£232.6m/yr.
- Per minute: 232.6m / 525,600 = £442.5 -> "440 pounds every minute". Per second £7.37 -> "over 7 pounds".
- ONS ASHE Apr 2025: median gross annual earnings, full-time employees £39,039 -> 39,039 / 442.5 = 88.2 minutes (< 90).
- 232.6m / 39,039 = 5,958x -> "≈6,000× MORE"."""
STORY = dict(
    series="FOOTBALL MONEY #22",
    title="Ronaldo earns your salary in under 90 minutes",
    brand_late=True,
    palette=dict(bg1="#3a0f1a", bg2="#070305", glow="rgba(255,59,78,.2)", ink="#fff6ea", acc="#f2c46b", hi="#ffd99a", on_acc="#1a1208",
                 paper="#f4f1ea", stamp="#ff3b4e", good="#35e08a", cap_hi="#ffd99a"),
    bpm=124, music_amp=0.05,
    caption_map={"ninety minutes": "90 minutes", "thirty nine thousand pounds": "£39,000", "three hundred million dollars": "$300 million",
                 "four hundred forty pounds": "£440", "seven pounds": "£7", "one hundred fifty pounds": "£150"},
    sfx_gain={"boom": 0.6, "stamp": 0.6, "pop": 0.35, "coin": 0.5},
    beats=[
        dict(scene="art", cut=None, art="bd_hook", brand_t=99, no_pill=True, z1=1.04,
             y0=360, clock_top=1010, lines=[("RONALDO EARNS", "#fff", 112), ("YOUR SALARY", "#f2c46b", 126), ("IN UNDER", "#fff", 112), ("90 MINUTES", "#ff3b4e", 138)],
             say="Cristiano Ronaldo earns your whole year's salary in under ninety minutes. Less than one football match."),
        dict(scene="art", art="bd_bars", no_pill=True,
             rows=[("AVERAGE UK WORKER · A YEAR", "£39,039", "#ffffff", "average", 0.0), ("RONALDO · A YEAR (≈£232M)", "$300M", "#f2c46b", "ronaldo", 1.0)],
             stamp=("≈6,000× MORE", "dollars"), stamp_top=1100, gap=380, y0=380,
             say="The average full-time worker in the UK earns thirty nine thousand pounds a year. Ronaldo earns three hundred million dollars."),
        dict(scene="art", art="bd_rate", no_pill=True,
             steps=[("£440", "EVERY MINUTE", "#f2c46b", "four"), ("£7", "EVERY SECOND", "#35e08a", "seven")],
             say="That's four hundred forty pounds every minute. Over seven pounds every second."),
        dict(scene="art", art="bd_meter", no_pill=True,
             say="So while you watched this, he made another one hundred fifty pounds."),
    ],
)
