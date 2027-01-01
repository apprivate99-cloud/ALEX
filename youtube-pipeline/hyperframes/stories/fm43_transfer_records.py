"""Football Stories #43 (3D): the world transfer record, 1893 -> 2017, as a cash pile growing on the same ground.
- 1893 Willie Groves, WBA -> Aston Villa, £100, first three-figure fee. 1905 Alf Common, Sunderland -> Middlesbrough, £1,000,
  "national sensation and outrage". 1928 David Jack, Bolton -> Arsenal, £10,890 (Wikipedia British transfer record; FourFourTwo).
- 1973 Cruyff, Ajax -> Barcelona, just under £1m. 1982 Maradona to Barcelona, ~£3m. 1992 Papin to Milan £10m, record lasted
  24 days (Vialli £12m). 1996 Shearer £15m Newcastle. 2001 Zidane ~£46m. 2017 Neymar €222m (FourFourTwo; Sportskeeda; ESPN)."""
GOLD = "#e8b25a"
PAL = dict(bg1="#141b33", bg2="#05070f", glow="rgba(232,178,90,.25)", ink="#fff6ea", acc=GOLD, hi="#ffd99a", on_acc="#1a1208",
           paper="#f4f1ea", stamp="#ff3b4e", good="#35e08a", cap_hi="#ffd99a")
LO = dict(l0=[0, 3, 0])
STORY = dict(
    series="FOOTBALL STORIES #43", title="Every world record transfer", three=True, brand_late=True, palette=PAL,
    bpm=100, music_amp=0.05, tail=0.8,
    caption_map={"eighteen ninety three": "1893", "nineteen oh five": "1905", "nineteen twenty eight": "1928", "nineteen seventy three": "1973",
                 "nineteen eighty two": "1982", "nineteen ninety two": "1992", "nineteen ninety six": "1996", "two thousand one": "2001",
                 "twenty seventeen": "2017", "a hundred pounds": "£100", "a thousand pounds": "£1,000", "ten thousand pounds": "£10,000",
                 "a million pounds": "£1 million", "three million pounds": "£3 million", "ten million pounds": "£10 million",
                 "fifteen million pounds": "£15 million", "forty six million pounds": "£46 million", "two hundred and twenty two million euros": "€222 million",
                 "two million times": "2 million times", "twenty four days": "24 days"},
    sfx_gain={"boom": 0.5, "thud": 0.5, "whoosh": 0.25},
    beats=[
        dict(scene="art", cut=None, art="w3d_evo", brand_t=99, no_pill=True,
             title=("THE FIRST TRANSFER", "RECORD WAS £100"), title_col="#f2c14e",
             shots=[
                 dict(w=0.0, era=3, cash=.0, kit=[0x7a003c, 0x1b2a4a], p0=[95, 50, 100], p1=[70, 38, 80], l0=[0, 4, 0]),
                 dict(w=("eighteen", 0), era=3, year=1893, place="Willie Groves · Aston Villa", kit=[0x7a003c, 0x1b2a4a], cash=.004, p0=[9, 4, 10], p1=[7, 3, 8], **LO),
                 dict(w="nineteen", era=4, year=1905, place="Alf Common · Middlesbrough", kit=[0xd1101a, 0x1b2a4a], cash=.012, p0=[10, 5, -11], p1=[8, 4, -9], **LO),
                 dict(w=("nineteen", 1), era=5, year=1928, place="David Jack · Arsenal", kit=[0xef0107, 0x1b2a4a], cash=.03, p0=[-12, 6, 13], p1=[-10, 5, 11], **LO),
                 dict(w=("nineteen", 2), era=5, year=1973, place="Johan Cruyff · Barcelona", kit=[0xa50044, 0xf2f2f2], cash=.08, night=1, p0=[16, 9, 18], p1=[14, 8, 16], **LO),
                 dict(w=("nineteen", 3), era=5, year=1982, place="Diego Maradona · Barcelona", kit=[0xa50044, 0xf2f2f2], cash=.16, night=1, p0=[-20, 11, -20], p1=[-18, 10, -18], **LO),
                 dict(w=("nineteen", 4), era=6, year=1992, place="Jean-Pierre Papin · AC Milan", kit=[0xd4111e, 0xf2f2f2], cash=.28, p0=[26, 14, 26], p1=[24, 13, 24], **LO),
                 dict(w=("nineteen", 5), era=7, year=1996, place="Alan Shearer · Newcastle", kit=[0x1c1c1c, 0xd9d9d9], cash=.38, p0=[-30, 16, 28], p1=[-28, 15, 26], **LO),
                 dict(w=("two", 3), era=7, year=2001, place="Zinedine Zidane · Real Madrid", kit=[0xf4f4f4, 0x1b2a4a], cash=.6, night=1, p0=[36, 20, -34], p1=[34, 19, -32], **LO),
                 dict(w=("and", 1), era=9, year=2017, place="Neymar · PSG", kit=[0x004170, 0xf2f2f2], cash=1, night=1, p0=[14, 16, 24], p1=[20, 34, 44], l0=[0, 4, 0]),
                 dict(w="who", era=9, night=1, cash=1, kit=[0x004170, 0xf2f2f2], p0=[150, 120, 160], p1=[120, 100, 130], l0=[0, 4, 0]),
             ],
             chips=[dict(w=("hundred", 0), until=("eighteen", 0), html="TODAY: 2,000,000× MORE", size=52),
                    dict(w=("hundred", 1), until="nineteen", html="£{n}", count=(0, 100, .8)),
                    dict(w="outraged", until=("nineteen", 1), html="£{n}", count=(100, 1000, .8)),
                    dict(w="over", until=("nineteen", 2), html="£{n}", count=(1000, 10890, .9)),
                    dict(w="nearly", until=("nineteen", 3), html="~£{n}", count=(10890, 922000, 1.1)),
                    dict(w="about", until=("nineteen", 4), html="~£{n}M", count=(0, 3, .9)),
                    dict(w=("ten", 1), until="lasted", html="£{n}M", count=(3, 10, .8)),
                    dict(w="lasted", until=("nineteen", 5), html="RECORD LASTED 24 DAYS", stamp=True),
                    dict(w="fifteen", until=("two", 3), html="£{n}M", count=(10, 15, .8)),
                    dict(w="around", until=("and", 1), html="~£{n}M", count=(15, 46, .9)),
                    dict(w="neymar", until="who", html="€{n}M", count=(46, 222, 1.4), stamp=True),
                    dict(w="who", html="WHO BREAKS IT NEXT? 👇", size=52)],
             say="The first transfer record was a hundred pounds. Today it's two million times bigger. "
                 "Eighteen ninety three. Willie Groves joins Aston Villa, for a hundred pounds. "
                 "Nineteen oh five. Alf Common moves for a thousand pounds, and the country was outraged. "
                 "Nineteen twenty eight. David Jack joins Arsenal for over ten thousand pounds. "
                 "Nineteen seventy three. Johan Cruyff joins Barcelona, for nearly a million pounds. "
                 "Nineteen eighty two. Maradona. About three million pounds. "
                 "Nineteen ninety two. Papin goes to Milan for ten million pounds. The record lasted twenty four days. "
                 "Nineteen ninety six. Alan Shearer, fifteen million pounds, to Newcastle. "
                 "Two thousand one. Zidane to Real Madrid, around forty six million pounds. "
                 "And in twenty seventeen? Neymar. Two hundred and twenty two million euros. "
                 "Who breaks it next? Comment below."),
    ],
)
