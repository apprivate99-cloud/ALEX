"""Football Money #1 (v2): Chelsea's 8.5-year contract loophole.
Facts (checked): Mykhailo Mudryk signed Jan 2023 for about £88.5m on an 8.5-year deal (to 2031), so about £10.4m a year
on the books (a 5-year deal would be about £17.7m a year). Long deals: Enzo Fernández 8.5 yrs (to 2031),
Benoît Badiashile 7.5 yrs, Noni Madueke 7.5 yrs, Wesley Fofana 7 yrs. Spending passed £1bn about 15 months after the
May 2022 takeover. 2022-23: 12th, lowest since 1993-94, four managers. Premier League capped amortisation at 5 years
(Dec 2023). Mudryk: provisional suspension Dec 2024 over a doping case (meldonium); resolved in 2026, about 20 months out;
contract still runs to 2031.
2022-23 table rows: 9 Brentford 59, 10 Fulham 52, 11 Crystal Palace 45, 12 Chelsea 44, 13 Wolves 41, 14 West Ham 40."""
TABLE = [(9, "Brentford", 59), (10, "Fulham", 52), (11, "Crystal Palace", 45), (12, "Chelsea", 44), (13, "Wolves", 41), (14, "West Ham", 40)]
STORY = dict(
    series="FOOTBALL MONEY #1",
    title="Football Money #1: Chelsea's £1bn contract loophole",
    palette=dict(bg1="#0b2a6f", bg2="#020816", glow="rgba(60,130,255,.30)", ink="#f4f7ff", acc="#1f5bd8", hi="#7fd3ff",
                 on_acc="#ffffff", paper="#f4f1ea", stamp="#ff3b4e", good="#2fd47a", cap_hi="#7fd3ff"),
    bpm=128, music_amp=0.05,
    caption_map={"eighty eight million pound": "£88 million", "eighteen million": "£18 million", "eight and a half": "8.5",
                 "ten million": "£10 million", "a billion pounds": "£1 billion", "twenty thirty one": "2031",
                 "twenty months": "20 months", "five years": "5 years"},
    sfx_gain={"boom": 0.6, "stamp": 0.6, "thud": 0.5, "whoosh": 0.3, "pop": 0.35, "coin": 0.45, "riser": 0.5},
    beats=[
        dict(scene="art", cut=None, art="cashwall", instant=True, fee="£88.5M", years=8.5, head_label="ONE PLAYER",
             w_dim="accountants", per="£10M", per_stamp=True, per_label="ON THE BOOKS", w_per="ten",
             say="Chelsea bought an eighty eight million pound player, and told the accountants he cost ten."),
        dict(scene="art", art="stadium", zoom=(1.2, 1.0), say="Here's the trick.",
             callouts=[dict(word="here's", text="THE TRICK", kind="big", y=700, size=260, color="#f4f7ff")]),
        dict(scene="art", art="cashwall", fee="£88.5M", years=5, w_split="spread", per="£17.7M", w_per="eighteen", per_label="A YEAR",
             say="Transfer fees get spread across the contract. Five years? Eighteen million a year."),
        dict(scene="art", art="cashwall", instant=True, fee="£88.5M", years=8.5, w_split="eight", per="£10.4M", w_per="ten",
             per_label="A YEAR", head_label="MUDRYK · 8½-YEAR CONTRACT",
             say="So Chelsea gave Mudryk eight and a half years. Ten million a year."),
        dict(scene="art", art="ticker", step=.3, unit=" YRS", no_total=True, y0=420,
             signings=[("Enzo Fernández", "8½"), ("Benoît Badiashile", "7½"), ("Noni Madueke", "7½"), ("Wesley Fofana", 7)],
             say="Then they did it again. And again. And again.",
             callouts=[dict(word="again.", text="CONTRACT LENGTHS", kind="pill", y=300, size=50)]),
        dict(scene="stat", art="stadium", word="a", value=1, prefix="£", suffix="BN", label="IN JUST OVER A YEAR", y=560, count=.5,
             say="A billion pounds, in just over a year.",
             callouts=[dict(word="year.", text="PREMIER LEAGUE RECORD", kind="stamp", y=1050, size=80, shake=True)]),
        dict(scene="art", art="table", rows=TABLE, hl="Chelsea", w_hl="twelfth", y=560, title="PREMIER LEAGUE 2022-23",
             say="Did it work? Twelfth place. Four managers.",
             callouts=[dict(word="four", text="4 MANAGERS", kind="stamp", y=1480, size=100, shake=True)]),
        dict(scene="art", art="rulecard", old="Spread a fee over 8½ years", new="5 YEARS MAX", w_new="five",
             head="PREMIER LEAGUE RULES · DEC 2023",
             say="So the Premier League banned it. Five years, maximum."),
        dict(scene="art", art="stadium", zoom=(1.0, 1.15),
             say="And Mudryk? He then missed twenty months over a doping case.",
             callouts=[dict(word="and", text="MUDRYK", kind="pill", y=380, size=70),
                       dict(word="twenty", text="20 MONTHS", kind="big", y=560, size=250, color="#f4f7ff"),
                       dict(word="doping", text="SUSPENDED", kind="stamp", y=1000, size=110, shake=True)]),
        dict(scene="art", art="cashwall", instant=True, fee="2031", years=8.5, head_label="CONTRACT ENDS",
             w_dim="contract", per="STILL ON THE BOOKS", per_stamp=True, per_label="£10M A YEAR", w_per="runs",
             say="His contract runs until twenty thirty one."),
        dict(scene="outro2", question="Would you|do this?", q_word="would", next_word="this", part="MAN UNITED", a="YES", b="NO WAY",
             next="How Man United's owners bought the club with borrowed money",
             say="Would you let your club do this?"),
    ],
)
