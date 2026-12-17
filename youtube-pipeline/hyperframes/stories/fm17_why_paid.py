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
    caption_map={"twelve point four billion euros": "€12.4 billion", "five point three billion": "€5.3 billion", "four point seven": "€4.7 billion",
                 "two point four": "€2.4 billion", "one point one six billion euros": "€1.16 billion", "sixty five pence": "65p",
                 "nine hundred and forty eight million pounds": "£948 million"},
    sfx_gain={"boom": 0.6, "stamp": 0.6, "thud": 0.5, "whoosh": 0.3, "pop": 0.35, "coin": 0.5, "riser": 0.45},
    beats=[
        dict(scene="art", cut=None, art="pr_hook", word="OVERPAID?", hook_chip="HERE'S THE MATHS", w_strike="aren't", w_chip="maths", brand_t=99, no_pill=True,
             say="Footballers aren't overpaid. Here's the maths."),
        dict(scene="art", art="pr_big", label=LBL, no_pill=True, top="TOP 20 CLUBS · ONE SEASON", value=12.4, pre="€", suf="BN", dec=1, w_num="twenty",
             sub="A RECORD", w_sub="record",
             say="Last season, the twenty richest clubs in the world made twelve point four billion euros. A record."),
        dict(scene="art", art="pr_rows", label=LBL, no_pill=True, title="WHERE IT COMES FROM", val_size=70, lab_size=50,
             rows=[(None, "SPONSORS & DEALS", "€5.3BN", 5.3, GOLD, "commercial"), (None, "TV", "€4.7BN", 4.7, "#6cabdd", "tv"),
                   (None, "TICKETS", "€2.4BN", 2.4, "#8a93a6", "tickets")],
             say="Sponsors and commercial deals brought in five point three billion. TV, four point seven. Tickets, just two point four."),
        dict(scene="art", art="pr_lines", label=LBL, no_pill=True,
             lines=[("FANS DON'T PAY", "#fff", "who", 80), ("TO WATCH THE CHAIRMAN", "#fff", "chairman", 60), ("THEY PAY TO WATCH", "#fff", "players", 64), ("THE PLAYERS", GOLD, "players", 110)],
             say="And who is all that money paying to watch? Not the chairman. The players."),
        dict(scene="art", art="pr_big", label=LBL, no_pill=True, top="REAL MADRID · ONE SEASON", value=1.16, pre="€", suf="BN", dec=2, w_num="real",
             sub="THE PLAYERS WANT THEIR SHARE", w_sub="share", sub_size=46,
             say="So when Real Madrid make one point one six billion euros, the players want their share."),
        dict(scene="art", art="pr_big", label=LBL, no_pill=True, top="EVERY £1 A PL CLUB EARNS", value=65, pre="", suf="p", w_num="sixty",
             sub="GOES ON WAGES", w_sub="wages",
             say="In the Premier League, sixty five pence of every pound goes on wages."),
        dict(scene="art", art="pr_chips", label=LBL, no_pill=True, title="SUPPLY & DEMAND",
             chips=[("ONLY A FEW HUNDRED", "few", False), ("ELITE PLAYERS", "good", False), ("EVERY TOP CLUB WANTS THEM", "every", False), ("PRICE GOES UP", "price", True)],
             say="And there are only a few hundred players good enough. Every top club wants the same ones. So the price goes up."),
        dict(scene="art", art="pr_big", label=LBL, no_pill=True, top="PREMIER LEAGUE CLUBS LOST", value=948, col=RED, w_num="still", sub="IN ONE SEASON", w_sub="last",
             say="But here's the crazy part. Even with all that money, Premier League clubs still lost nine hundred and forty eight million pounds last season."),
        dict(scene="art", art="pr_lines", label=LBL, no_pill=True,
             lines=[("OVERPAID PLAYERS?", "#fff", "overpaid", 84), ("OR CLUBS THAT ARE", GOLD, "clubs", 72), ("BAD WITH MONEY?", RED, "bad", 80)],
             say="So are footballers overpaid? Or are the clubs just bad with money?"),
    ],
)
