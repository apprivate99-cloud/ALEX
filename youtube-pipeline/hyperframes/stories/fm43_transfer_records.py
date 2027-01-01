"""Football Stories #43 (3D): the world transfer record as a powers-of-ten ladder, cash pile growing on the same ground.
- 1893 Willie Groves WBA -> Aston Villa £100 (first three-figure fee). 1905 Alf Common -> Middlesbrough £1,000.
  1928 David Jack -> Arsenal £10,890. 1961 Luis Suárez Barcelona -> Inter £152,000 (first £100,000 player).
  1975 Giuseppe Savoldi -> Napoli £1.2m (first over £1m). 1992: record broken 3 times: Papin -> Milan £10m,
  Vialli -> Juventus £12m, Lentini -> Milan £13m. 2017 Neymar -> PSG €222m (~£198m).
  (Wikipedia list of most expensive transfers; FourFourTwo; Sportskeeda; Football365; Sky Sports)."""
GOLD = "#e8b25a"
PAL = dict(bg1="#141b33", bg2="#05070f", glow="rgba(232,178,90,.25)", ink="#fff6ea", acc=GOLD, hi="#ffd99a", on_acc="#1a1208",
           paper="#f4f1ea", stamp="#ff3b4e", good="#35e08a", cap_hi="#ffd99a")
LO = dict(l0=[0, 3, 0])
STORY = dict(
    series="FOOTBALL STORIES #43", title="Every world record transfer", three=True, brand_late=True, palette=PAL,
    bpm=100, music_amp=0.05, tail=0.8,
    caption_map={"eighteen ninety three": "1893", "nineteen oh five": "1905", "nineteen twenty eight": "1928", "nineteen sixty one": "1961",
                 "nineteen seventy five": "1975", "nineteen ninety two": "1992", "twenty seventeen": "2017",
                 "a hundred thousand pounds": "£100,000", "ten thousand pounds": "£10,000", "a thousand pounds": "£1,000", "a hundred pounds": "£100",
                 "a million pounds": "£1 million", "ten million": "£10 million", "twelve million": "£12 million", "thirteen million": "£13 million",
                 "two hundred million pounds": "£200 million", "two million times": "2 million times", "three times": "3 times"},
    sfx_gain={"boom": 0.5, "thud": 0.5, "whoosh": 0.25},
    beats=[
        dict(scene="art", cut=None, art="w3d_evo", brand_t=99, no_pill=True,
             title=("THE FIRST TRANSFER", "RECORD WAS £100"), title_col="#f2c14e",
             shots=[
                 dict(w=0.0, era=3, cash=.0, kit=[0x7a003c, 0x1b2a4a], p0=[95, 50, 100], p1=[70, 38, 80], l0=[0, 4, 0]),
                 dict(w=("eighteen", 0), era=3, year=1893, place="Willie Groves · Aston Villa", kit=[0x7a003c, 0x1b2a4a], cash=.004, p0=[9, 4, 10], p1=[7, 3, 8], **LO),
                 dict(w=("nineteen", 0), era=4, year=1905, place="Alf Common · Middlesbrough", kit=[0xd1101a, 0x1b2a4a], cash=.012, p0=[10, 5, -11], p1=[8, 4, -9], **LO),
                 dict(w=("nineteen", 1), era=5, year=1928, place="David Jack · Arsenal", kit=[0xef0107, 0x1b2a4a], cash=.03, p0=[-12, 6, 13], p1=[-10, 5, 11], **LO),
                 dict(w=("nineteen", 2), era=5, year=1961, place="Luis Suárez · Inter", kit=[0x1f4fa8, 0xf2f2f2], cash=.08, night=1, p0=[16, 9, 18], p1=[14, 8, 16], **LO),
                 dict(w=("nineteen", 3), era=5, year=1975, place="Giuseppe Savoldi · Napoli", kit=[0x12a0d7, 0xf2f2f2], cash=.18, night=1, p0=[-20, 11, -20], p1=[-18, 10, -18], **LO),
                 dict(w=("nineteen", 4), era=6, grow=1, year=1992, place="One summer, 3 records", kit=[0xd4111e, 0xf2f2f2], cash=.3, p0=[34, 20, 34], p1=[28, 16, 28], **LO),
                 dict(w="papin", era=6, place="Jean-Pierre Papin · AC Milan", kit=[0xd4111e, 0xf2f2f2], cash=.36, p0=[24, 12, 24], p1=[22, 11, 22], **LO),
                 dict(w="vialli", era=6, place="Gianluca Vialli · Juventus", kit=[0x1c1c1c, 0x1f4fa8], cash=.42, p0=[-24, 12, 24], p1=[-22, 11, 22], **LO),
                 dict(w="lentini", era=6, place="Gianluigi Lentini · AC Milan", kit=[0xd4111e, 0xf2f2f2], cash=.48, p0=[26, 13, -26], p1=[24, 12, -24], **LO),
                 dict(w="and", era=9, year=2017, place="Neymar · PSG", kit=[0x004170, 0xf2f2f2], cash=1, night=1, p0=[14, 16, 24], p1=[20, 34, 44], l0=[0, 4, 0]),
                 dict(w="who", era=9, night=1, cash=1, kit=[0x004170, 0xf2f2f2], p0=[150, 120, 160], p1=[120, 100, 130], l0=[0, 4, 0]),
             ],
             chips=[dict(w="today", until=("eighteen", 0), html="TODAY: 2,000,000× MORE", size=52),
                    dict(w=("hundred", 1), until=("nineteen", 0), html="£{n}", count=(0, 100, .8)),
                    dict(w=("first", 1), until="outraged", html="FIRST £{n}", count=(100, 1000, .9)),
                    dict(w="outraged", until=("nineteen", 1), html="COUNTRY OUTRAGED", stamp=True),
                    dict(w=("first", 2), until=("nineteen", 2), html="FIRST £{n}", count=(1000, 10000, .9)),
                    dict(w=("first", 3), until=("nineteen", 3), html="FIRST £{n}", count=(10000, 100000, 1.0)),
                    dict(w=("first", 4), until=("nineteen", 4), html="FIRST £{n}", count=(100000, 1000000, 1.1)),
                    dict(w="broken", until="papin", html="RECORD BROKEN ×{n}", count=(0, 3, .9), stamp=True),
                    dict(w="papin", until="vialli", html="£{n}M", count=(1, 10, .7)),
                    dict(w="vialli", until="lentini", html="£{n}M", count=(10, 12, .6)),
                    dict(w="lentini", until="and", html="£{n}M", count=(12, 13, .6)),
                    dict(w="neymar", until="who", html="~£{n}M", count=(13, 198, 1.4), stamp=True),
                    dict(w="who", html="WHO BREAKS IT NEXT? 👇", size=52)],
             say="The first transfer record was a hundred pounds. Today it's two million times bigger. "
                 "Eighteen ninety three. Willie Groves joins Aston Villa, for a hundred pounds. "
                 "Nineteen oh five. Alf Common becomes the first thousand pound player. The country was outraged. "
                 "Nineteen twenty eight. David Jack joins Arsenal. The first ten thousand pounds. "
                 "Nineteen sixty one. Luis Suárez joins Inter. The first hundred thousand. "
                 "Nineteen seventy five. Giuseppe Savoldi joins Napoli. The first million. "
                 "Nineteen ninety two. The record was broken three times in one summer. "
                 "Papin, ten million. Vialli, twelve million. Lentini, thirteen million. "
                 "And in twenty seventeen? Neymar to PSG. Almost two hundred million pounds. "
                 "Who breaks it next? Comment below."),
    ],
)
