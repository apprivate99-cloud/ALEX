"""Football Stories #42 (3D): the evolution of football, one ground through time.
- 1863 FA founded (Freemasons' Tavern); the 1863 laws had no tape or bar (TheFA; FourFourTwo).
- 14 Oct 1878 first floodlit match, Bramall Lane, lamps on timber gantries (MoneyWeek; englandsoldestfootballclubs).
- 1882 crossbar compulsory (FourFourTwo; Sheffield Home of Football). 1888 Football League, 12 clubs (TheFA; CityAM).
- 1891-92 penalty kick introduced and goal nets used at Bramall Lane (Sheffield United 1891-92 season).
- Taylor Report Jan 1990: top divisions all-seated by Aug 1994. Premier League first games 15 Aug 1992. VAR first used 2019/20 (premierleague.com)."""
GOLD = "#e8b25a"
PAL = dict(bg1="#141b33", bg2="#05070f", glow="rgba(232,178,90,.25)", ink="#fff6ea", acc=GOLD, hi="#ffd99a", on_acc="#1a1208",
           paper="#f4f1ea", stamp="#ff3b4e", good="#35e08a", cap_hi="#ffd99a")
HI = dict(p0=[150, 120, 170], p1=[115, 100, 140], l0=[0, 2, 0])
STORY = dict(
    series="FOOTBALL STORIES #42", title="The evolution of football", three=True, brand_late=True, palette=PAL,
    bpm=96, music_amp=0.05, tail=0.8,
    caption_map={"eighteen sixty three": "1863", "eighteen seventy eight": "1878", "eighteen eighty two": "1882", "eighteen eighty eight": "1888",
                 "eighteen ninety one": "1891", "nineteen ninety two": "1992", "nineteen ninety": "1990", "twenty nineteen": "2019",
                 "a hundred years": "100 years", "sixty thousand": "60,000", "twelve clubs": "12 clubs", "fifty years": "50 years"},
    sfx_gain={"boom": 0.5, "thud": 0.5, "whoosh": 0.25},
    beats=[
        dict(scene="art", cut=None, art="w3d_evo", brand_t=99, no_pill=True,
             title=("THIS IS FOOTBALL", "IN 1863"), title_col="#f2c14e",
             shots=[
                 dict(w=0.0, era=0, p0=[70, 40, 96], p1=[52, 30, 76], l0=[0, 2, 0]),
                 dict(w="no", era=0, year=1863, place="London, England", p0=[16, 4, 30], p1=[12, 3.5, 33], l0=[0, 1.5, 41]),
                 dict(w="just", era=0, **HI),
                 dict(w=("eighteen", 1), era=1, year=1878, place="Bramall Lane, Sheffield", night=1, p0=[90, 42, 110], p1=[70, 34, 90], l0=[0, 6, 0]),
                 dict(w=("eighteen", 2), era=2, year=1882, first=1, p0=[20, 9, 26], p1=[15, 7, 28], l0=[0, 2.5, 41]),
                 dict(w=("eighteen", 3), era=3, year=1888, first=1, place="The Football League", p0=[120, 60, 110], p1=[96, 48, 90], l0=[-10, 3, 0]),
                 dict(w=("eighteen", 4), era=4, year=1891, first=1, p0=[16, 7, 24], p1=[12, 6, 20], l0=[0, 2, 41]),
                 dict(w="then", era=5, year=1989, roll=3.5, first=1, p0=[160, 110, 170], p1=[120, 90, 140], l0=[0, 4, 0]),
                 dict(w=("nineteen", 0), era=6, year=1990, first=1, place="The Taylor Report", **HI),
                 dict(w=("nineteen", 1), era=7, year=1992, place="The Premier League", p0=[-60, 22, 70], p1=[-46, 18, 56], l0=[0, 6, -10]),
                 dict(w="twenty", era=8, year=2019, first=1, p0=[30, 20, -28], p1=[24, 18, -20], l0=[0, 20, 50]),
                 dict(w="today", era=9, year=2026, first=1, night=1, p0=[230, 180, 250], p1=[180, 150, 210], l0=[0, 6, 0]),
                 dict(w="what", era=9, night=1, p0=[0, 190, 220], p1=[0, 175, 190], l0=[0, 0, 0]),
             ],
             chips=[dict(w="no", until="just", html="NO CROSSBAR · NO NETS", size=52),
                    dict(w="first", until=("eighteen", 2), html="FIRST FLOODLIT MATCH", size=54),
                    dict(w=("crossbar", 1), until=("eighteen", 3), html="CROSSBAR ✓"),
                    dict(w="twelve", until=("eighteen", 4), html="{n} CLUBS", count=(0, 12, .8)),
                    dict(w=("nets", 1), until="then", html="NETS ✓  PENALTIES ✓", size=54),
                    dict(w="stood", until=("nineteen", 0), html="STANDING ONLY", stamp=True),
                    dict(w="seats", until=("nineteen", 1), html="ALL-SEATER", size=60),
                    dict(w="var", until="today", html="VAR ✓", size=64),
                    dict(w=("sixty", 1), until="what", html="{n} FANS", count=(0, 60000, 1.4)),
                    dict(w="what", html="FOOTBALL IN 50 YEARS? 👇", size=52)],
             say="This is football in eighteen sixty three. No crossbar. No nets. No penalties. Just two posts in a field. "
                 "Eighteen seventy eight. The first match under floodlights, at Bramall Lane. "
                 "Eighteen eighty two. The crossbar becomes compulsory. "
                 "Eighteen eighty eight. Twelve clubs start the Football League. "
                 "Eighteen ninety one. Goal nets arrive, and so does the penalty kick. "
                 "Then, for almost a hundred years, fans stood on packed terraces. "
                 "Nineteen ninety. The Taylor Report. Top grounds must switch to seats. "
                 "Nineteen ninety two. The Premier League kicks off. "
                 "Twenty nineteen. VAR arrives. "
                 "And today? Stadiums for sixty thousand, under the lights. "
                 "What will football look like in fifty years? Comment below."),
    ],
)
