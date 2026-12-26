"""Football Money #28: Pause when Salah has earned what you want.
- Salah ~£400,000 a week (The Sun via Goal, after his extension to 2027; basic wage not officially confirmed).
- Per minute: 400,000 / 10,080 = £39.68. Boots £250 = 6.3 min; PS5 £480 = 12 min; iPhone £1,000 = 25 min;
  car £20,000 = 8.4 hrs; UK median full-time salary £39,039 (ONS) = 16.4 hrs."""
GOLD = "#f2c46b"
STORY = dict(
    series="FOOTBALL MONEY #28",
    title="Pause when Salah has earned what you want",
    brand_late=True, theme="blue",
    palette=dict(bg1="#4f8ff7", bg2="#10286b", glow="rgba(255,255,255,.15)", ink="#fff6ea", acc=GOLD, hi="#ffd99a", on_acc="#1a1208",
                 paper="#f4f1ea", stamp="#ff3b4e", good="#35e08a", cap_hi="#ffd99a"),
    bpm=124, music_amp=0.05,
    caption_map={},
    sfx_gain={"boom": 0.6, "stamp": 0.6, "pop": 0.35, "whoosh": 0.35, "coin": 0.45, "riser": 0.45},
    beats=[
        dict(scene="art", art="bd_meter", cut=None, brand_t=99, no_pill=True, z1=1.02, rate=39.68, who="SALAH", stamp="LESS THAN A DAY", w_stamp="day",
             head="PAUSE WHEN SALAH HAS<br>EARNED WHAT YOU WANT",
             items=[("👟", "NEW BOOTS", 250, "6 MINS", "boots"), ("🎮", "A PS5", 480, "12 MINS", "five"), ("📱", "AN IPHONE", 1000, "25 MINS", "iphone"),
                    ("🚗", "A CAR", 20000, "8 HOURS", "car"), ("🏠", "MUM'S YEAR OF PAY", 39039, "16 HOURS", "year")],
             say="Pause the video when Salah has earned what you want. New boots. A PS five. An iPhone. A car. "
                 "Or your mum's whole year of pay. He earns all of that in less than a day."),
    ],
)
