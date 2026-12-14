"""Football Money #4: How much does a Premier League referee make?
Facts (press reports; PGMOL doesn't publish pay): Select Group 1 referees earn a retainer of roughly £72k-£148k plus
about £1,100 per Premier League match, typically ~£170k a year in total. Distance: the Premier League says a referee
covers ~11.8 km per match (Sky Sports 2018: referees run about as far as the average player). Feb 2021: Mike Dean asked
not to officiate that weekend after he and his family received death threats (CBS, Sky, ESPN). Haaland ~£500k a week =
£71,429 a day, so £170k = ~2.4 days."""
GOLD, RED = "#e8b25a", "#ff5a5f"
STORY = dict(
    series="FOOTBALL MONEY #4",
    title="How much does a Premier League referee make?",
    pay="£170,000 A YEAR",
    palette=dict(bg1="#232a4a", bg2="#07080f", glow="rgba(232,178,90,.28)", ink="#fff6ea", acc=GOLD, hi="#ffd99a",
                 on_acc="#1a1208", paper="#f4f1ea", stamp="#ff3b4e", good="#35e08a", cap_hi="#ffd99a"),
    bpm=118, music_amp=0.05,
    caption_map={"one hundred and seventy thousand pounds": "£170,000", "seventy two thousand": "£72,000",
                 "eleven hundred pounds": "£1,100", "eleven kilometres": "11 km", "sixty thousand": "60,000",
                 "twenty twenty one": "2021"},
    sfx_gain={"boom": 0.55, "stamp": 0.6, "thud": 0.5, "whoosh": 0.3, "pop": 0.35, "coin": 0.45, "riser": 0.45},
    beats=[
        dict(scene="art", cut=None, art="pc_hook", question="How much does a<br>Premier League ref make?", amount=170000, sub="A YEAR", w_num="about",
             say="How much does a Premier League referee make? About one hundred and seventy thousand pounds a year."),
        dict(scene="art", art="pc_ref", label="THE CATCH", pose="whistle", w_whistle="here's",
             heads=[("Sounds like a lot", "sounds", None), ("Here's the job", "here's", GOLD)],
             say="Sounds like a lot. But here's the job."),
        dict(scene="art", art="pc_pay", label="THE PAY", parts=[("BASIC PAY", 72000, "basic"), ("MATCH FEES", 98000, "eleven")], total=170000,
             heads=[("From £72,000", "basic", None), ("+ £1,100 a match", "eleven", GOLD)],
             say="Basic pay starts around seventy two thousand. On top of that, about eleven hundred pounds a match."),
        dict(scene="art", art="pc_run", label="THE RUNNING", km=11, w_km="eleven",
             heads=[("11 km a game", "runs", None), ("Same as the players", "as", GOLD)],
             say="He runs around eleven kilometres a game. As far as most of the players."),
        dict(scene="art", art="pc_crowd", label="THE PRESSURE", pose="card",
             heads=[("60,000 think he's wrong", "sixty", RED)],
             say="Sixty thousand fans think he's wrong."),
        dict(scene="art", art="pc_tv", label="THE REPLAYS",
             heads=[("Replayed", "every", None), ("Slowed down", "slowed", GOLD), ("Argued about", "argued", RED)],
             say="Every decision is replayed, slowed down, and argued about on TV."),
        dict(scene="art", art="pc_phone", label="THE THREATS",
             heads=[("2021: Mike Dean", "twenty", None), ("Death threats", "death", RED)],
             say="In twenty twenty one, Mike Dean asked to sit out a game after his family received death threats."),
        dict(scene="art", art="pc_bars", label="THE PLAYERS", a=("REFEREE", 170000, "£170K"), c=("HAALAND", 26000000, "£26M"), w_c="haaland",
             heads=[("Under 3 days", "under", GOLD)],
             say="And the players he's in charge of? Haaland earns that whole salary in under three days."),
        dict(scene="art", art="pc_end", label="YOU DECIDE", w_btn="paid",
             heads=[("Paid enough?", "paid", GOLD)],
             say="So, is a referee paid enough?"),
    ],
)
