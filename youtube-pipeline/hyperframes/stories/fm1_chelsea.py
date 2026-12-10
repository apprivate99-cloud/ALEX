"""Football Money #1: Chelsea's spending under the Boehly/Clearlake ownership.
Facts (checked): takeover May 2022; about £600m spent on signings in 2022-23 and the team finished 12th, the club's
lowest finish since 1993-94; four managers that season (Tuchel, Potter, Saltor as caretaker, Lampard as interim);
Enzo Fernandez £106.7m (British record, Jan 2023); Mykhailo Mudryk £88.5m on an 8.5-year contract, about £10m a year
on the books; spending passed £1bn with Cole Palmer (Sept 2023, about 15 months in); Premier League capped
amortisation at five years (Dec 2023); Chelsea won the Conference League and the Club World Cup in 2025.
2022-23 table rows: 9 Brentford 59, 10 Fulham 52, 11 Crystal Palace 45, 12 Chelsea 44, 13 Wolves 41, 14 West Ham 40."""
TABLE = [(9, "Brentford", 59), (10, "Fulham", 52), (11, "Crystal Palace", 45), (12, "Chelsea", 44), (13, "Wolves", 41), (14, "West Ham", 40)]
STORY = dict(
    series="FOOTBALL MONEY #1",
    title="Football Money #1: Chelsea spent £600m and finished 12th",
    palette=dict(bg1="#0b2a6f", bg2="#020816", glow="rgba(60,130,255,.30)", ink="#f4f7ff", acc="#1f5bd8", hi="#7fd3ff",
                 on_acc="#ffffff", paper="#f4f1ea", stamp="#ff3b4e", good="#2fd47a", cap_hi="#7fd3ff"),
    bpm=128, music_amp=0.05,
    caption_map={"six hundred million pounds": "£600 million", "twenty twenty two": "2022", "a hundred and seven million": "£107 million",
                 "eighty eight million": "£88 million", "eight and a half": "8.5", "ten million": "£10 million",
                 "a billion pounds": "£1 billion", "enzo fernandez": "Enzo Fernández", "mykhailo mudryk": "Mykhailo Mudryk"},
    sfx_gain={"boom": 0.6, "stamp": 0.6, "thud": 0.5, "whoosh": 0.3, "pop": 0.35, "coin": 0.45, "riser": 0.5},
    beats=[
        dict(scene="cover", cut=None, art="table", instant=True, rows=TABLE, hl="Chelsea", w_hl="twelfth", y=640, title="PREMIER LEAGUE 2022-23",
             head="*£600M* spent.", sizes=[230], head_y=300, head_font="'League Gothic'",
             say="Chelsea spent six hundred million pounds on players in one season, and finished twelfth."),
        dict(scene="art", art="stadium", zoom=(1.15, 1.0),
             say="In twenty twenty two, new owners took over,",
             callouts=[dict(word="twenty", text="2022", kind="big", y=560, size=320, color="#f4f7ff"),
                       dict(word="owners", text="NEW OWNERS", kind="pill", y=900, size=64)]),
        dict(scene="art", art="ticker", w_start="wildest", total=600, total_label="SPENT IN ONE SEASON",
             signings=[("Enzo Fernández", 107), ("Mykhailo Mudryk", 89), ("Wesley Fofana", 70), ("Marc Cucurella", 60),
                       ("Raheem Sterling", 48), ("Benoît Badiashile", 35), ("Kalidou Koulibaly", 34)],
             say="and went on the wildest spending spree the Premier League had ever seen."),
        dict(scene="stat", art="stadium", word="enzo", value=107, prefix="£", suffix="M", label="ENZO FERNÁNDEZ", y=560, count=1.6,
             say="Enzo Fernandez, a hundred and seven million. A British record.",
             callouts=[dict(word="british", text="BRITISH RECORD", kind="stamp", y=1050, size=100, shake=True)]),
        dict(scene="stat", art="stadium", word="mykhailo", value=88.5, decimals=1, prefix="£", suffix="M", label="MYKHAILO MUDRYK", y=560, count=1.4,
             say="Mykhailo Mudryk, eighty eight million."),
        dict(scene="art", art="amort", fee=88.5, years=8.5, w_split="eight", w_per="ten", per="£10M", per_label="A YEAR, ON PAPER",
             label="THE TRICK: AN 8.5-YEAR CONTRACT",
             say="The trick? Contracts up to eight and a half years long. On paper, Mudryk cost just ten million a year."),
        dict(scene="art", art="managers", names=["TUCHEL", "POTTER", "SALTOR", "LAMPARD"], w_start="work", step=.3,
             say="It didn't work. Four managers.",
             callouts=[dict(word="four", text="4 MANAGERS", kind="big", y=300, size=170, color="#f4f7ff")]),
        dict(scene="art", art="table", rows=TABLE, hl="Chelsea", w_hl="twelfth", y=560, title="PREMIER LEAGUE 2022-23",
             say="Twelfth place. Their worst finish in almost thirty years.",
             callouts=[dict(word="worst", text="WORST SINCE 1994", kind="stamp", y=1330, size=84)]),
        dict(scene="art", art="ticker", w_start="kept", start=600, total=1000, total_label="TOTAL SPENT",
             signings=[("Moisés Caicedo", 115), ("Roméo Lavia", 58), ("Christopher Nkunku", 52), ("Cole Palmer", 43),
                       ("Axel Disasi", 39), ("Nicolas Jackson", 32), ("Robert Sánchez", 25)],
             say="And they kept spending. In just over a year, the total passed a billion pounds.",
             callouts=[dict(word="billion", text="£1 BILLION+", kind="stamp", y=1500, size=110, shake=True)]),
        dict(scene="art", art="rulecard", old="Spread a fee over the whole contract", new="MAX 5 YEARS", w_new="closed",
             say="Then the Premier League closed the loophole."),
        dict(scene="art", art="trophies", items=[("CONFERENCE LEAGUE", "2025", "conference"), ("CLUB WORLD CUP", "2025", "club")],
             say="But since then? They've won the Conference League and the Club World Cup."),
        dict(scene="outro2", question="Genius|or madness?", q_word="genius", next_word="madness", part="MAN UNITED", a="GENIUS", b="MADNESS",
             next="How Man United's owners bought the club with borrowed money",
             say="So, genius, or madness?"),
    ],
)
