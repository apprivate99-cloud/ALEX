"""Football Money #32 (v3, after 5-agent review): your £6.80 footy pint is split 6 ways - guess who takes the most?
Smallest slice -> biggest; the club looks like the winner, then the twist: VAT + duty = £1.63, so the taxman takes most.
- £6.80: Arsenal/Emirates pint (SeatPick Aug 2026 survey; Zable). VAT inside the price: 6.80/6 = £1.13.
- Duty ~49p on a 4.5% draught pint (gov.uk draught rate £19.08/litre of alcohol) -> "50p". Tax total £1.63.
- Brewery ~£1.30 (CAMRA cost of sales; wholesale kegs ~£1.25-2.40 a pint incl. duty), staff ~£1 (CAMRA £0.98).
- Caterer ~£1.40 / club ~£1.47 = OUR ESTIMATE of the remaining £2.87 (stadium catering splits aren't published).
  Screen says ROUGH FIGURES; all non-tax values carry '~'."""
GOLD = "#e8b25a"
RED, CLARET, AMBER, GRASS, ROYAL, SKY = "#c8102e", "#7a263a", "#c98a14", "#2a9d4b", "#1f4fbf", "#4f9fd8"
PARTS = [("BEER DUTY", "TAX", "~50p", CLARET, 50, "duty"),
         ("BAR STAFF", "WAGES", "~£1.00", GRASS, 100, "staff"),
         ("VAT", "TAX", "£1.13", RED, 113, "vat"),
         ("BREWERY", "THE BEER", "~£1.30", AMBER, 130, "brewery"),
         ("CATERER", "KIT & PROFIT", "~£1.40", ROYAL, 140, "caterer"),
         ("THE CLUB", "ITS CUT", "~£1.47", SKY, 147, "club")]
STORY = dict(
    series="FOOTBALL MONEY #32", title="Your £6.80 footy pint: who takes the most?",
    brand_late=True,
    palette=dict(bg1="#141b33", bg2="#05070f", glow="rgba(232,178,90,.25)", ink="#fff6ea", acc=GOLD, hi="#ffd99a", on_acc="#1a1208",
                 paper="#f4f1ea", stamp="#ff3b4e", good="#35e08a", cap_hi="#ffd99a"),
    bpm=120, music_amp=0.05, tail=0.6,
    caption_map={"six pound eighty": "£6.80", "one pound thirteen": "£1.13", "fifty p": "50p", "one pound thirty": "£1.30",
                 "a pound": "£1", "one pound forty seven": "£1.47", "one pound forty": "£1.40", "one pound sixty three": "£1.63"},
    sfx_gain={"boom": 0.6, "stamp": 0.6, "thud": 0.5, "whoosh": 0.3, "pop": 0.35, "coin": 0.45, "riser": 0.4},
    beats=[
        dict(scene="art", cut=None, art="v_pintdrain", brand_t=99, no_pill=True, parts=PARTS,
             hook="WHO TAKES THE MOST?", twist=("THE TAXMAN: £1.63", "taxman"), refill="so",
             say="Your six pound eighty pint at the footy gets split six ways. Guess who takes the most. "
                 "Beer duty, fifty p. The bar staff, about a pound. VAT, one pound thirteen. The brewery, roughly one pound thirty. "
                 "The caterer, around one pound forty. And the club, about one pound forty seven. The biggest slice? "
                 "Not quite. Add VAT and duty together, and the taxman takes one pound sixty three. "
                 "So who really wins on your six pound eighty pint?"),
    ],
)
