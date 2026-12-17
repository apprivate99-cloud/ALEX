"""Football Money #17: why are footballers paid so much? (Deloitte Football Money League 2026 + Annual Review of Football Finance 2026, season 2024/25)
Money League top 20: EUR 12.4bn, a record (+11% from 11.2bn). Commercial ~EUR 5.3bn (largest stream), broadcast ~4.7bn (38%), matchday a record ~2.4bn.
Real Madrid EUR 1,161m. ARFF 2026: Premier League revenue GBP 6.8bn, wages/revenue 65%, pre-tax losses GBP 948m.
Sources: Deloitte press release + ESPN + GOAL (Jan 2026); Deloitte ARFF 2026 + ESPN/Euronews (Jul 2026). 'Not overpaid' framing is an opinion, posed as a question."""
from promo import GOLD, HI, RED, GREEN
LBL = "WHY ARE FOOTBALLERS PAID SO MUCH?"
STORY = dict(
    series="FOOTBALL MONEY #17",
    title="Why are footballers paid so much?",
    brand_late=True,
    palette=dict(bg1="#0a1230", bg2="#05070d", glow="rgba(232,178,90,.28)", ink="#fff6ea", acc=GOLD, hi=HI, on_acc="#1a1208", paper="#f4f1ea",
                 stamp="#ff3b4e", good="#35e08a", cap_hi=HI),
    bpm=116, music_amp=0.05,
    caption_map={"twelve point four billion euros": "€12.4 billion", "eight hundred and thirty six million": "€836 million", "eight hundred and thirty seven million": "€837 million", "eight hundred and sixty one million": "€861 million", "nine hundred and seventy five million": "€975 million", "number five": "#5", "number four": "#4", "number three": "#3", "number two": "#2", "number one": "#1", "five point three billion": "€5.3 billion", "four point seven": "€4.7 billion",
                 "two point four": "€2.4 billion", "one point one six billion euros": "€1.16 billion", "sixty five pence": "65p",
                 "nine hundred and forty eight million pounds": "£948 million"},
    sfx_gain={"boom": 0.6, "stamp": 0.6, "thud": 0.5, "whoosh": 0.3, "pop": 0.35, "coin": 0.5, "riser": 0.45},
    beats=[
        dict(scene="art", cut=None, art="pr_hook", word="OVERPAID?", hook_chip="HERE'S THE MATHS", w_strike="aren't", w_chip="maths", brand_t=99, no_pill=True,
             say="Footballers aren't overpaid. Here's the maths."),
        dict(scene="art", art="pr_big", label=LBL, no_pill=True, top="TOP 20 CLUBS · ONE SEASON", value=12.4, pre="€", suf="BN", dec=1, size=180, w_num="twelve",
             sub="A RECORD", w_sub="record",
             say="Last season, the twenty richest clubs made a record twelve point four billion euros."),
        dict(scene="art", art="pr_rows", label=LBL, no_pill=True, title="RICHEST CLUBS · 2024/25", val_size=64, lab_size=50, vmax=1161,
             rows=[(None, "#3 BAYERN", "€861M", 860.6, "#dc052d", "bayern"), (None, "#4 PSG", "€837M", 837, "#3b7be0", "psg"),
                   (None, "#5 LIVERPOOL", "€836M", 836.1, "#c8102e", "liverpool")],
             say="Number five, Liverpool, eight hundred and thirty six million. Number four, PSG, eight hundred and thirty seven million. Number three, Bayern, eight hundred and sixty one million."),
        dict(scene="art", art="pr_rows", label=LBL, no_pill=True, title="RICHEST CLUBS · 2024/25", val_size=60, lab_size=46, vmax=1161,
             rows=[(None, "#1 REAL MADRID", "€1,161M", 1161, GOLD, "real"), (None, "#2 BARCELONA", "€975M", 974.8, "#c2185b", "barcelona"),
                   (None, "#3 BAYERN", "€861M", 860.6, "#dc052d", 0.05), (None, "#4 PSG", "€837M", 837, "#3b7be0", 0.1),
                   (None, "#5 LIVERPOOL", "€836M", 836.1, "#c8102e", 0.15)],
             say="Number two, Barcelona, nine hundred and seventy five million. And number one, Real Madrid. One point one six billion euros."),
        dict(scene="art", art="pr_lines", label=LBL, no_pill=True,
             lines=[("WHO ARE FANS", "#fff", "who", 84), ("PAYING TO WATCH?", "#fff", "paying", 84), ("THE PLAYERS", GOLD, "players", 120)],
             say="And who are fans paying to watch? The players."),
        dict(scene="art", art="pr_big", label=LBL, no_pill=True, top="EVERY £1 A PL CLUB EARNS", value=65, pre="", suf="p", w_num="sixty",
             sub="GOES ON WAGES", w_sub="wages",
             say="That's why sixty five pence of every pound in the Premier League goes on wages."),
        dict(scene="art", art="pr_chips", label=LBL, no_pill=True, title="SUPPLY & DEMAND",
             chips=[("ONLY A FEW HUNDRED", "few", False), ("ELITE PLAYERS", "good", False), ("EVERY CLUB WANTS THEM", "every", True)],
             say="Only a few hundred players are good enough, and every club wants them."),
        dict(scene="art", art="pr_big", label=LBL, no_pill=True, top="PREMIER LEAGUE CLUBS LOST", value=948, col=RED, w_num="lost", sub="IN ONE SEASON", w_sub="last",
             say="But even then, Premier League clubs lost nine hundred and forty eight million pounds last season."),
        dict(scene="art", art="pr_lines", label=LBL, no_pill=True,
             lines=[("OVERPAID PLAYERS?", "#fff", "overpaid", 84), ("OR CLUBS THAT ARE", GOLD, "clubs", 72), ("BAD WITH MONEY?", RED, "bad", 80)],
             say="So are footballers overpaid? Or are clubs just bad with money?"),
    ],
)
