"""Football Money #16: the 5 highest-earning clubs in the world (Deloitte Football Money League 2026, season 2024/25).
1 Real Madrid EUR 1,161m (~GBP 975.2m, Sky Sports), commercial EUR 594m (> Chelsea's total EUR 584.1m).
2 Barcelona EUR 974.8m (played 2024/25 at the Olympic stadium on Montjuic, not the Camp Nou).
3 Bayern EUR 860.6m. 4 PSG EUR 837.0m. 5 Liverpool EUR 836.1m - first time an English club's top earner was Liverpool
(highest-earning English club for the first time in Money League history). Man Utd 8th (EUR 793.1m) - lowest ever.
Sources: realmadrid.com (Deloitte summary), Sky Sports, GOAL, Al Jazeera (Jan 2026)."""
GOLD = "#e8b25a"
LBL = "RICHEST CLUBS IN THE WORLD · 2024/25"
STORY = dict(
    series="FOOTBALL MONEY #16",
    title="The 5 richest football clubs in the world",
    brand_late=True,
    palette=dict(bg1="#0a1230", bg2="#05070d", glow="rgba(232,178,90,.28)", ink="#fff6ea", acc=GOLD, hi="#ffd99a",
                 on_acc="#1a1208", paper="#f4f1ea", stamp="#ff3b4e", good="#35e08a", cap_hi="#ffd99a"),
    bpm=114, music_amp=0.05,
    caption_map={"eight hundred and thirty six million euros": "€836 million", "eight hundred and thirty seven million": "€837 million",
                 "one million euros": "€1 million", "eight hundred and sixty one million": "€861 million",
                 "nine hundred and seventy five million": "€975 million", "one point one six billion euros": "€1.16 billion",
                 "five hundred and ninety four million": "€594 million"},
    sfx_gain={"boom": 0.6, "stamp": 0.6, "thud": 0.5, "whoosh": 0.3, "pop": 0.35, "coin": 0.5, "riser": 0.45},
    beats=[
        dict(scene="art", cut=None, art="ml_hook", hook="RICHEST LEAGUE.<br>NOT THE RICHEST CLUB.", value=1161, count=False, tag="ONE CLUB · ONE SEASON",
             brand_t=99, no_pill=True,
             say="The Premier League is the richest league in the world. But it doesn't have the richest club."),
        dict(scene="art", art="ml_rank", label=LBL, rank=5, club="LIV", value=836.1, w_rank="number", w_num="eight", w_fact="richest",
             fact="RICHEST CLUB IN ENGLAND · FIRST TIME EVER", fact_size=36, no_pill=True,
             say="Number five. Liverpool, eight hundred and thirty six million euros. The richest club in England, for the first time ever."),
        dict(scene="art", art="ml_rank", label=LBL, rank=4, club="PSG", value=837, w_rank="number", w_num="eight", w_fact="less",
             fact="UNDER €1M MORE THAN LIVERPOOL", fact_size=40, no_pill=True,
             say="Number four. PSG, eight hundred and thirty seven million. Less than one million euros more than Liverpool."),
        dict(scene="art", art="ml_rank", label=LBL, rank=3, club="BAY", value=860.6, w_rank="number", w_num="eight", w_fact="germany",
             fact="BIGGEST CLUB IN GERMANY", no_pill=True,
             say="Number three. Bayern Munich, eight hundred and sixty one million. Nobody in Germany comes close."),
        dict(scene="art", art="ml_rank", label=LBL, rank=2, club="BAR", value=974.8, w_rank="number", w_num="almost", w_fact="weren't",
             fact="WITHOUT PLAYING AT THE CAMP NOU", fact_size=38, no_pill=True,
             say="Number two. Barcelona, almost nine hundred and seventy five million. And they weren't even playing at the Camp Nou."),
        dict(scene="art", art="pc_subcta", label="BEFORE NUMBER ONE…", w_btn="before", w_tap="subscribe",
             say="Before number one, hit subscribe. It's free, and it's where the football money lives."),
        dict(scene="art", art="ml_rank", label=LBL, rank=1, club="RMA", value=1161, w_rank="number", w_num="one", w_fact="commercial",
             fact="DEALS ALONE (€594M) > ALL OF CHELSEA", fact_size=38, no_pill=True,
             say="Number one. Real Madrid. One point one six billion euros. Their commercial deals alone, five hundred and ninety four million, are more than Chelsea's entire revenue."),
        dict(scene="art", art="ml_rank", label=LBL, rank=8, club="MUN", value=793.1, w_rank="eighth", w_num="manchester", w_fact="lowest", col="#ff3b4e",
             fact="LOWEST RANKING EVER", stamp=("RICHEST LEAGUE ≠ RICHEST CLUB", "because"), no_pill=True,
             say="And Manchester United? Eighth. Their lowest ever. Because the richest league in the world doesn't have the richest club."),
    ],
)
