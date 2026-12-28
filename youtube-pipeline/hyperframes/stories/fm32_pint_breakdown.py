"""Football Money #32: where does your £6.80 pint at the footy go?
- £6.80: Arsenal/Emirates pint (Zable, Aug 2026). VAT 20% is included in the price -> 6.80/6 = £1.13.
- Beer duty: ~48p a pint (CAMRA 2025 breakdown of a £5 pint; duty is per pint by strength, not price) -> "about 50p".
- Tax ~£1.63 -> rest ~£5.17 ("about 5.20") split brewery / staff / caterer / club.
- Split is confidential: the LLDC withheld West Ham's London Stadium catering-income share under a commercial-interests
  exemption (FOI 22-029/030)."""
GOLD = "#e8b25a"
STORY = dict(
    series="FOOTBALL MONEY #32", title="Where does your pint at the footy go?",
    brand_late=True,
    palette=dict(bg1="#3a0610", bg2="#05070d", glow="rgba(232,178,90,.28)", ink="#fff6ea", acc=GOLD, hi="#ffd99a",
                 on_acc="#1a1208", paper="#f4f1ea", stamp="#ff3b4e", good="#35e08a", cap_hi="#ffd99a"),
    bpm=120, music_amp=0.05, tail=1.0,
    caption_map={"six pound eighty": "£6.80", "one pound thirteen": "£1.13", "fifty p": "50p", "one pound sixty": "£1.60",
                 "five pounds twenty": "£5.20", "west ham's": "West Ham's"},
    sfx_gain={"boom": 0.6, "stamp": 0.6, "thud": 0.5, "whoosh": 0.35, "pop": 0.35, "coin": 0.5, "riser": 0.45},
    beats=[
        dict(scene="art", cut=None, art="v_pintx", stage="pour", theme="red", brand_t=99, no_pill=True, q="WHERE DOES<br>IT GO?",
             say="Ever wondered where your six pound eighty pint at the footy actually goes?"),
        dict(scene="art", art="v_pintx", stage="vat", theme="purple", w_go="vat", no_pill=True,
             heads=[("The taxman", 0.05, "#ffffff")], head_size=66,
             say="First, the taxman. VAT takes one pound thirteen."),
        dict(scene="art", art="v_pintx", stage="duty", theme="purple", w_go="duty", no_pill=True,
             heads=[("The taxman", 0.0, "#ffffff")], head_size=66,
             say="Beer duty takes about another fifty p."),
        dict(scene="art", art="v_pintx", stage="drain", theme="dark", w_go=0.15, no_pill=True,
             heads=[("Before your first sip", 0.0, "#ffffff")], head_size=62,
             say="That's around one pound sixty gone, before you've had a sip."),
        dict(scene="art", art="v_pintx", stage="split", theme="teal", words=["brewery", "staff", "caterer", "club"], no_pill=True,
             heads=[("The other £5.20", 0.0, GOLD)], head_size=64,
             say="The other five pounds twenty is split between the brewery, the bar staff, the caterer and the club."),
        dict(scene="art", art="v_pintx", stage="secret", theme="dark", w_go="club", w_sec="secret", no_pill=True,
             heads=[("What does the club get?", 0.0, "#ffffff")], head_size=60,
             say="And how much does the club get? Often, it's secret. West Ham's stadium catering split was kept hidden as commercially sensitive."),
        dict(scene="art", art="v_phone", typed="Pint at my ground: £", reply="", w_type=0.3,
             others=[("@away_end_al", "#3fb7a8", "Don't ask 😭"), ("@north_bank_nina", "#e8434f", "Worth it for the vibes 🍺")], no_pill=True, theme="blue",
             heads=[("What's a pint at YOUR ground?", 0.0, GOLD)], head_size=56, ph_top=600,
             say="So, how much is a pint at your ground?"),
    ],
)
