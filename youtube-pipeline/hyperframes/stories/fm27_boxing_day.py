"""Football Money #27: Imagine it's Boxing Day and you're a Premier League footballer.
- 2026/27 festive programme runs 26 Dec - 7 Jan (premierleague.com): Boxing Day (Sat 26 Dec), 29/30 Dec, 1-3 Jan, 5-7 Jan
  -> four rounds in 13 days. Clubs guaranteed 60+ hours between games.
- Average PL wage £79,500 a week (Capology 2025/26 via SportBible). 13 days = 79,500 x 13/7 = £147,643 -> "about 148,000".
- Your 13 days at the UK median £39,039 a year = 39,039 x 13/365 = £1,390 -> "about 1,400".
- Players typically cover 10-12 km a match; squads usually train on Christmas Day before Boxing Day games."""
GOLD, RED = "#e8b25a", "#ff5a5f"
STORY = dict(
    series="FOOTBALL MONEY #27",
    title="Imagine you're a Premier League footballer on Boxing Day",
    figure="player", kit=("#c8102e", "#f4f4f4", "10"), snow=True,
    pay="£79,500 A WEEK (AVG)",
    palette=dict(bg1="#232a4a", bg2="#07080f", glow="rgba(232,178,90,.28)", ink="#fff6ea", acc=GOLD, hi="#ffd99a",
                 on_acc="#1a1208", paper="#f4f1ea", stamp="#ff3b4e", good="#35e08a", cap_hi="#ffd99a"),
    bpm=118, music_amp=0.05,
    caption_map={"sixty thousand": "60,000", "eleven kilometres": "11 km", "four games in thirteen days": "4 games in 13 days",
                 "seventy nine thousand five hundred pounds": "£79,500", "fourteen hundred pounds": "£1,400",
                 "one hundred and forty eight thousand": "£148,000"},
    sfx_gain={"boom": 0.55, "stamp": 0.6, "thud": 0.5, "whoosh": 0.3, "pop": 0.35, "coin": 0.45, "riser": 0.45},
    beats=[
        dict(scene="art", art="pc_run", cut=None, no_km=True, no_pill=True, x_from=430, x_to=560, mood="night", match=True,
             heads=[("Boxing Day.", 0.0, GOLD), ("You're a Prem player", "you're", None)], head_size=70,
             say="Imagine it's Boxing Day, and you're a Premier League footballer."),
        dict(scene="art", art="pc_sheet", label="CHRISTMAS DAY", mood="night", no_pill=True,
             rows=[("10:00", "TRAINING", "train", ""), ("18:00", "TEAM HOTEL", "hotel", ""), ("19:00", "PIGS IN BLANKETS", "no", "x")],
             say="On Christmas Day, you train, then sleep in a team hotel. No pigs in blankets."),
        dict(scene="art", art="pc_run", label="BOXING DAY", km=11, w_km="kilometres", km_top=545, mood="night", match=True, x_from=430, x_to=600,
             heads=[("60,000 fans", "sixty", GOLD)],
             say="Boxing Day. Sixty thousand fans, and you run about eleven kilometres."),
        dict(scene="art", art="pc_cal", label="THE FESTIVE RUSH", games=[(1, "then"), (4, "again"), (8, "four"), (13, "thirteen")],
             heads=[("4 games in 13 days", "four", GOLD)],
             say="Then you do it again. And again. Four games in thirteen days."),
        dict(scene="art", art="pc_bars", label="YOUR 13 DAYS vs HIS", a=("YOU", 1390, "£1,400"), c=("PREM PLAYER", 148000, "£148K"), w_c="average", cap=560,
             heads=[("His 13 days: £148K", "average", GOLD)], head_size=64,
             say="In those thirteen days, you'd earn about fourteen hundred pounds. The average Premier League player? About one hundred and forty eight thousand."),
        dict(scene="art", art="pc_end", label="YOU DECIDE", w_btn="would", pose="whistle",
             heads=[("Swap Christmas?", "would", GOLD)],
             say="Would you give up Christmas for that?"),
    ],
)
