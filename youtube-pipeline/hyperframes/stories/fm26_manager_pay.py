"""Football Money #26: How much does a Premier League manager make? (same format as #4 referee)
- Average: no official figure; reports put a typical/mid-table PL manager at ~£4-6m a year -> "around five million" (BusinessDay, Football Whispers).
  £5m / 52 = £96,154 a week.
- Top 3 per the user's wage table (GMS, 2026-27): 1 Arteta (Arsenal) £25m; 2 Pochettino (Man Utd) £12-15m;
  =3 Glasner (Forest) & Xabi Alonso (Chelsea) £11.5m. Then Maresca (Man City) £10m, Iraola (Liverpool) £8m.
- ONS median full-time salary £39,039 -> £25m = 640 years. £25m / 52 = £480,769 a week."""
GOLD, RED = "#e8b25a", "#ff5a5f"
STORY = dict(
    series="FOOTBALL MONEY #26",
    title="How much does a Premier League manager make?",
    figure="manager",
    pay="£5M A YEAR (AVG)",
    palette=dict(bg1="#232a4a", bg2="#07080f", glow="rgba(232,178,90,.28)", ink="#fff6ea", acc=GOLD, hi="#ffd99a",
                 on_acc="#1a1208", paper="#f4f1ea", stamp="#ff3b4e", good="#35e08a", cap_hi="#ffd99a"),
    bpm=118, music_amp=0.05,
    caption_map={"five million pounds": "£5 million", "ninety six thousand pounds": "£96,000", "eleven and a half million": "£11.5 million",
                 "twenty five million": "£25 million", "fifteen million": "£15 million", "six hundred forty years": "640 years", "sixty thousand": "60,000"},
    sfx_gain={"boom": 0.55, "stamp": 0.6, "thud": 0.5, "whoosh": 0.3, "pop": 0.35, "coin": 0.45, "riser": 0.45},
    beats=[
        dict(scene="art", cut=None, art="pc_hook", question="How much does a Premier<br>League manager make?", q_size=48, q_top=290, board=True, amount=5000000, sub="A YEAR (AVERAGE)", w_num="around",
             say="How much does a Premier League manager make? On average, around five million pounds a year."),
        dict(scene="art", art="pc_ref", label="THE AVERAGE", pose="whistle",
             heads=[("£96,000 a week", "that's", GOLD)],
             say="That's ninety six thousand pounds every week."),
        dict(scene="art", art="pc_top3", label="THE TOP 3", heads=[("Way more", 0.05, GOLD)],
             rows=[("=3", "GLASNER<br>& ALONSO", "FOREST · CHELSEA", "£11.5M", "glasner"), ("2", "POCHETTINO", "MAN UNITED", "UP TO £15M", "pochettino"),
                   ("1", "ARTETA", "ARSENAL", "£25M", "arteta")],
             say="But the top three earn way more. Oliver Glasner and Xabi Alonso, eleven and a half million each. "
                 "Mauricio Pochettino at Man United, up to fifteen million. And number one, Mikel Arteta at Arsenal. Twenty five million."),
        dict(scene="art", art="pc_bars", label="YOU vs ARTETA", a=("YOU", 39039, "£39K"), c=("ARTETA", 25000000, "£25M"), w_c="six",
             heads=[("640 years' pay", "six", GOLD)], cap=560,
             say="That's six hundred forty years of your salary."),
        dict(scene="art", art="pc_crowd", label="THE CATCH", pose="stand",
             heads=[("Lose 5 games…", "lose", None), ("Fans want you out", "fans", RED)], head_size=66, w_tweets="five",
             tweets=[("@matchday_mike", "GAFFER OUT. 😤"), ("@terrace_talk", "He's got to go."), ("@north_stand_92", "Sack him TONIGHT"), ("@fullback_fiona", "#ManagerOut")],
             say="But lose five games, and all the fans want you sacked."),
        dict(scene="art", art="pc_end", label="YOU DECIDE", w_btn="could",
             heads=[("Could you do it?", "could", GOLD)],
             say="So, could you be a Premier League manager?"),
    ],
)
