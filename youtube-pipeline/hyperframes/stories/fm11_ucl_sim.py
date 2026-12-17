"""Football Money #11: every Champions League winner since 1992/93 (34 finals, 1993-2026) in one simulated knockout.
Method (disclosed): each winning side gets an Elo-style strength rating (my estimate of how good that team was, 1840-2070);
scores drawn from Poisson goals scaled by rating gap; draws -> extra time -> penalties. 4 lowest-rated play a play-in -> 32.
This is one run (seed 1). Over 10,000 runs: Barcelona 2011 12.4%, Man City 2023 11.7%, Bayern 2020 10.4%, Barcelona 2015 8.6%.
Facts: 2026 final PSG 1-1 Arsenal, PSG won 4-3 on pens (Budapest, 30 May 2026) - back-to-back. Mourinho managed Porto 2004;
Ferguson managed Man Utd 1999 and 2008; Real Madrid 2002 = Galacticos era."""
from ucl import SILVER, ICE
LBL = "EVERY UCL WINNER · ONE TOURNAMENT"
STORY = dict(
    series="FOOTBALL MONEY #11",
    title="Every Champions League winner in one tournament",
    brand_late=True,
    palette=dict(bg1="#0b1a4a", bg2="#05070d", glow="rgba(127,178,255,.28)", ink="#f2f6ff", acc=ICE, hi=SILVER,
                 on_acc="#05070d", paper="#f4f1ea", stamp="#ff3b4e", good="#35e08a", cap_hi=SILVER),
    bpm=122, music_amp=0.05,
    caption_map={"nineteen ninety two": "1992", "thirty four": "34", "twenty twelve": "2012", "twenty eleven": "2011",
                 "two thousand and eight": "2008", "twenty thirteen": "2013", "twenty twenty three": "2023", "twenty twenty": "2020",
                 "three nil": "3-0", "four three": "4-3", "ten thousand": "10,000"},
    sfx_gain={"boom": 0.55, "stamp": 0.6, "thud": 0.5, "whoosh": 0.3, "pop": 0.35, "coin": 0.5, "riser": 0.45},
    beats=[
        dict(scene="art", cut=None, art="ucl_grid", hook="EVERY UCL WINNER<br>ONE TOURNAMENT", hook_top=290, grid_top=510, brand_t=99, no_pill=True,
             say="We put every Champions League winner since nineteen ninety two into one tournament."),
        dict(scene="art", art="ucl_grid", label=LBL, fly=False, no_pill=True,
             chips=[("34 WINNERS", "thirty"), ("RATED BY STRENGTH", "rated"), ("EVERY GAME SIMULATED", "simulated")],
             say="Thirty four teams, rated on how good they really were. Then we simulated every single game."),
        dict(scene="art", art="ucl_rows", title="EARLY ROUNDS", label=LBL, no_pill=True,
             rows=[("CHE", 2012, 1, 2, "POR", 2004, "PLAY-IN", "chelsea"), ("RMA", 2002, 2, 2, "POR", 2004, "PENS 1-4", "real")],
             hl=[(1, "penalties")],
             say="Mourinho's Porto knocked out Chelsea twenty twelve, then the Real Madrid Galacticos on penalties."),
        dict(scene="art", art="ucl_card", title="FAVOURITES OUT", title_col="#ff3b4e", label=LBL, no_pill=True,
             a=("BAR", 2011), c=("RMA", 2014), score=(0, 2), w_in="barcelona", w_score="went", w_end="first", stamp="THROUGH", w_stamp="real",
             say="The favourites, Barcelona twenty eleven, went out in the first round to Real Madrid."),
        dict(scene="art", art="ucl_rows", title="ROUND OF 16", label=LBL, no_pill=True, w_go="last", gap=.32,
             rows=[("MUN", 2008, 1, 0, "MUN", 1999, "AET", None), ("PSG", 2026, 0, 1, "LIV", 2019, "", None),
                   ("AJA", 1995, 2, 0, "BAR", 2006, "", None), ("POR", 2004, 0, 2, "PSG", 2025, "", None),
                   ("RMA", 2022, 2, 3, "RMA", 2016, "", None), ("MCI", 2023, 2, 0, "RMA", 2014, "", None),
                   ("CHE", 2021, 1, 3, "BAY", 2013, "", None), ("BAY", 2020, 3, 1, "BAR", 2009, "", None)],
             hl=[(0, "fergie"), (1, "liverpool")],
             say="Last sixteen. Fergie's two United sides met, and two thousand and eight won in extra time. Liverpool knocked out the holders, PSG."),
        dict(scene="art", art="ucl_rows", title="QUARTER-FINALS", label=LBL, no_pill=True,
             rows=[("LIV", 2019, 0, 1, "MUN", 2008, "", "united"), ("BAY", 2013, 1, 0, "BAY", 2020, "", "bayern"),
                   ("RMA", 2016, 0, 1, "MCI", 2023, "", "city"), ("AJA", 1995, 3, 4, "PSG", 2025, "", "psg")],
             say="Quarter finals. United beat Liverpool. Bayern twenty thirteen beat Bayern twenty twenty. City and PSG went through."),
        dict(scene="art", art="ucl_rows", title="SEMI-FINALS", label=LBL, no_pill=True,
             rows=[("MUN", 2008, 3, 1, "PSG", 2025, "AET", "united"), ("MCI", 2023, 3, 0, "BAY", 2013, "", "city")],
             say="Semi finals. United beat PSG in extra time. City smashed Bayern, three nil."),
        dict(scene="art", art="ucl_card", title="THE FINAL", label=LBL, no_pill=True, title_col=ICE,
             a=("MUN", 2008), c=("MCI", 2023), score=None, w_in="which", w_score="manchester", tag=("COMMENT YOUR PICK ↓", "comment"),
             say="Which means a Manchester derby final. Comment who you think wins, before we show you."),
        dict(scene="art", art="ucl_card", title="THE FINAL", label=LBL, no_pill=True, title_col=ICE,
             a=("MUN", 2008), c=("MCI", 2023), score=(3, 4), goals="BABABAB", w_in=0.05, w_score="classic", w_end="city",
             stamp="CHAMPIONS", w_stamp="win", champion=True,
             say="It was a classic. Seven goals. And Manchester City twenty twenty three win it, four three."),
        dict(scene="art", art="ucl_odds", title="10,000 SIMULATIONS", label=LBL, no_pill=True, w_go="but",
             rows=[("BAR", 2011, 12.4, "barcelona"), ("MCI", 2023, 11.7, None), ("BAY", 2020, 10.4, None), ("BAR", 2015, 8.6, None)],
             q="WHO'S THE GREATEST?", w_q="who's",
             say="But over ten thousand simulations, Barcelona twenty eleven won it most. So who's the greatest Champions League winner since nineteen ninety two?"),
    ],
)
