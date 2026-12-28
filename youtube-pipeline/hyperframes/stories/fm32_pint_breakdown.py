"""Football Money #32: where does your £6.80 pint at the footy go? (#20 'drain' format: one glass, LEFT counter, cards)
- £6.80: Emirates pint (Zable, Aug 2026). VAT is in the price -> 6.80/6 = £1.13.
- Duty ~48p a pint (CAMRA 2025 breakdown) -> "about 50p".
- Beer/brewery ~£1.30 (CAMRA cost of sales £1.30 per pint). Bar staff ~£1 (CAMRA wages £0.98; 15-20% of a pint).
- Caterer ~£1.40 and club the last ~£1.47: OUR ESTIMATE of how the remaining £2.87 splits (concession deals
  aren't published). Labelled 'ROUGH FIGURES' on screen."""
GOLD = "#e8b25a"
RED, CLARET, AMBER, GRASS, ROYAL, SKY = "#c8102e", "#7a263a", "#c98a14", "#2a9d4b", "#1f4fbf", "#4f9fd8"
COSTS = [("VAT", "TAX", "£1.13", RED), ("BEER DUTY", "TAX", "~50p", CLARET), ("BREWERY", "THE BEER ITSELF", "~£1.30", AMBER),
         ("BAR STAFF", "WAGES", "~£1.00", GRASS), ("CATERER", "KIT & PROFIT", "~£1.40", ROYAL), ("THE CLUB", "ITS CUT", "~£1.47", SKY)]
STORY = dict(
    series="FOOTBALL MONEY #32", title="Where does your pint at the footy go?",
    brand_late=True,
    palette=dict(bg1="#232a3d", bg2="#0c0f18", glow="rgba(232,178,90,.25)", ink="#fff6ea", acc=GOLD, hi="#ffd99a", on_acc="#1a1208",
                 paper="#f4f1ea", stamp="#ff3b4e", good="#35e08a", cap_hi="#ffd99a"),
    bpm=116, music_amp=0.05, tail=1.2,
    caption_map={"six pound eighty": "£6.80", "one pound thirteen": "£1.13", "fifty p": "50p", "one pound thirty": "£1.30",
                 "a pound": "£1", "one pound forty": "£1.40", "one pound forty seven": "£1.47"},
    sfx_gain={"boom": 0.6, "stamp": 0.6, "thud": 0.5, "whoosh": 0.35, "pop": 0.35, "coin": 0.5, "riser": 0.45},
    beats=[
        dict(scene="art", cut=None, art="dl_drain", frm=680, full=680, fill=0.01, fill_from=240, fill_dur=1.6, left_at="vat", foam=True, pint=True, world="night", brand_t=99, no_pill=True,
             label="YOUR PINT · ROUGH FIGURES", title="ONE £6.80 PINT",
             steps=[("vat", 567), ("duty", 517), ("brewery", 387), ("staff", 287), ("caterer", 147), ("last", 0)],
             costs=COSTS, card_h=88, card_gap=100,
             say="Ever wondered where your six pound eighty pint at the footy actually goes? VAT takes one pound thirteen. "
                 "Beer duty, about fifty p. The brewery gets roughly one pound thirty for the beer. The bar staff, about a pound. "
                 "The caterer, around one pound forty, for the cups, the kit and their profit. "
                 "And the last one pound forty seven? That's the club's cut. What's a pint at your ground?"),
    ],
)
