"""Football Money #25: Imagine selling your house to yourself to pay your bills. Three clubs did.
- Derby: Pride Park sold 28 Jun 2018 for £81.1m to Gellaw Newco 202, controlled by owner Mel Morris (EFL decision).
  Administration Sep 2021 (-12) + admitted P&S breaches over the sale, Nov 2021 (-9) = 21 points. Relegated to League One 2022.
  Clowes Developments bought the stadium company in 2022, est. ~£22m (Kieran Maguire, via Irish Examiner/FourFourTwo).
- Sheffield Wednesday: Hillsborough sold to owner Dejphon Chansiri for ~£60m (The Stadium Business; EFL decision).
- Aston Villa: Villa Park sold for £56.7m (May 2019) to NSWE Stadium Ltd, owned by Sawiris and Edens (SI, Land Registry)."""
GOLD = "#f2c46b"
STORY = dict(
    series="FOOTBALL MONEY #25",
    title="Three clubs sold their stadium to themselves",
    brand_late=True,
    theme="teal",
    palette=dict(bg1="#36c2b4", bg2="#08394a", glow="rgba(255,255,255,.15)", ink="#fff6ea", acc=GOLD, hi="#ffd99a", on_acc="#1a1208",
                 paper="#f4f1ea", stamp="#ff3b4e", good="#35e08a", cap_hi="#ffd99a"),
    bpm=120, music_amp=0.05,
    caption_map={"eighty one million pounds": "£81 million", "eighty one million": "£81 million", "sixty million": "£60 million",
                 "fifty seven million": "£57 million", "twenty one points": "21 points", "twenty two million": "£22 million"},
    sfx_gain={"boom": 0.6, "stamp": 0.6, "pop": 0.35, "whoosh": 0.4, "coin": 0.45, "riser": 0.45},
    beats=[
        dict(scene="art", cut=None, art="bd_sold", brand_t=99, no_pill=True, z1=1.03,
             say="Imagine selling your house to yourself to pay your bills. Three football clubs did exactly that."),
        dict(scene="art", art="bd_cards", no_pill=True,
             cards=[("DERBY COUNTY", "PRIDE PARK", "£81M", "2018", "#ffffff", "derby"),
                    ("SHEFF WEDNESDAY", "HILLSBOROUGH", "£60M", "2018", "#3d7be0", "sheffield"),
                    ("ASTON VILLA", "VILLA PARK", "£57M", "2019", "#8a1e41", "aston")],
             say="Derby County sold Pride Park for eighty one million pounds, to a company owned by their own chairman. "
                 "Sheffield Wednesday and Aston Villa did the same."),
        dict(scene="art", art="bd_ledger", no_pill=True, w_flip="profit", w_rules="inside",
             say="Why? On paper, it turned a loss into a profit, inside the spending rules."),
        dict(scene="art", art="bd_collapse", no_pill=True,
             stamps=[("ADMINISTRATION", "#ff3b4e", "administration"), ("−21 POINTS", "#ff3b4e", "twenty"), ("RELEGATED", "#ffffff", "relegated")],
             say="But Derby went into administration, were docked twenty one points, and were relegated."),
        dict(scene="art", art="bd_rate", no_pill=True,
             steps=[("£81M", "SOLD FOR", "#ffffff", 0.1), ("£22M", "LATER BOUGHT FOR", "#ff3b4e", "around")],
             say="And that eighty one million pound stadium? Reportedly bought later for around twenty two million."),
        dict(scene="art", art="bd_cta", no_pill=True, w_sub="subscribe", head="MORE FOOTBALL VIDEOS", shirt=("DERBY", "81", "#ffffff", "#111111"),
             say="Subscribe for more football videos."),
    ],
)
