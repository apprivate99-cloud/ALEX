"""Football Money #32: where does your £6.80 pint at the footy go? (one continuous shot, rough figures)
- £6.80: Emirates pint (Zable, Aug 2026). VAT is in the price -> 6.80/6 = £1.13.
- Duty ~48p a pint (CAMRA 2025 breakdown) -> "about 50p".
- Beer/brewery ~£1.30 (CAMRA cost of sales £1.30 per pint). Bar staff ~£1 (CAMRA wages £0.98; 15-20% of a pint).
- Caterer ~£1.35 and club ~£1.50: OUR ESTIMATE of how the remaining ~£2.87 splits (concession deals aren't published).
  Shown on screen as 'ROUGH FIGURES'."""
GOLD = "#e8b25a"
STORY = dict(
    series="FOOTBALL MONEY #32", title="Where does your pint at the footy go?",
    brand_late=True,
    palette=dict(bg1="#3a0610", bg2="#05070d", glow="rgba(232,178,90,.28)", ink="#fff6ea", acc=GOLD, hi="#ffd99a",
                 on_acc="#1a1208", paper="#f4f1ea", stamp="#ff3b4e", good="#35e08a", cap_hi="#ffd99a"),
    bpm=120, music_amp=0.05, tail=1.2,
    caption_map={"six pound eighty": "£6.80", "one pound thirteen": "£1.13", "fifty p": "50p", "one pound thirty": "£1.30",
                 "a pound": "£1", "one pound thirty five": "£1.35", "one pound fifty": "£1.50"},
    sfx_gain={"boom": 0.6, "stamp": 0.6, "thud": 0.5, "whoosh": 0.35, "pop": 0.4, "coin": 0.5, "riser": 0.45},
    beats=[
        dict(scene="art", cut=None, art="v_pintflow", theme="red", brand_t=99, no_pill=True, w_end="what's",
             heads=[("Where does £6.80 go?", 2.1, "#ffffff"), ("A pint at YOUR ground?", "what's", GOLD)], head_size=62,
             parts=[("VAT", "£1.13", 113, "#e8434f", "vat"),
                    ("BEER DUTY", "~50p", 50, "#ff8a2a", "duty"),
                    ("THE BREWERY", "~£1.30", 130, "#f2c23b", "brewery"),
                    ("BAR STAFF", "~£1.00", 100, "#3fb7a8", "staff"),
                    ("THE CATERER", "~£1.35", 135, "#6c8cf2", "caterer"),
                    ("THE CLUB", "~£1.50", 150, "#c46cf2", "club")],
             say="Ever wondered where your six pound eighty pint at the footy actually goes? VAT takes one pound thirteen. "
                 "Beer duty, about fifty p. The brewery gets roughly one pound thirty for the beer. The bar staff, about a pound. "
                 "The caterer, around one pound thirty five for the cups, the kit and their profit. "
                 "And the club takes a cut, roughly one pound fifty. What's a pint at your ground?"),
    ],
)
