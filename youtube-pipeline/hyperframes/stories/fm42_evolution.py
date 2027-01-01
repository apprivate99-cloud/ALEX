"""Football Stories #42 (3D): the man who invented modern football, and how his game changed.
- Ebenezer Cobb Morley: solicitor, born Hull 1831, moved to Barnes 1858; his 1863 letter to Bell's Life led to the
  Freemasons' Tavern meeting (26 Oct 1863) that formed the FA; he drafted the laws at his home in Barnes (TheFA; Hull History Centre).
- 1863 laws: ground max 200 x 100 yards; goals two upright posts 8 yards apart, no tape or bar (Wikisource 1863 laws).
- 1863 FA founded (Freemasons' Tavern); the 1863 laws had no tape or bar (TheFA; FourFourTwo).
- 14 Oct 1878 first floodlit match, Bramall Lane, lamps on timber gantries (MoneyWeek; englandsoldestfootballclubs).
- 1882 crossbar compulsory (FourFourTwo; Sheffield Home of Football). 1888 Football League, 12 clubs (TheFA; CityAM).
- 1891-92 penalty kick introduced and goal nets used at Bramall Lane (Sheffield United 1891-92 season).
- Taylor Report Jan 1990: top divisions all-seated by Aug 1994. Premier League first games 15 Aug 1992. VAR first used 2019/20 (premierleague.com)."""
GOLD = "#e8b25a"
PAL = dict(bg1="#141b33", bg2="#05070f", glow="rgba(232,178,90,.25)", ink="#fff6ea", acc=GOLD, hi="#ffd99a", on_acc="#1a1208",
           paper="#f4f1ea", stamp="#ff3b4e", good="#35e08a", cap_hi="#ffd99a")
X0, TZ = -4000, 400
STORY = dict(
    series="FOOTBALL STORIES #42", title="The man who invented football", three=True, brand_late=True, palette=PAL,
    bpm=96, music_amp=0.05, tail=0.8,
    caption_map={"eighteen sixty three": "1863", "eighteen seventy eight": "1878", "eighteen eighty two": "1882", "eighteen eighty eight": "1888",
                 "eighteen ninety one": "1891", "nineteen ninety two": "1992", "twenty nineteen": "2019", "two hundred yards": "200 yards",
                 "twelve clubs": "12 clubs"},
    sfx_gain={"boom": 0.5, "thud": 0.5, "whoosh": 0.25},
    beats=[
        dict(scene="art", cut=None, art="w3d_evo", brand_t=99, no_pill=True,
             title=("THE MAN WHO", "INVENTED FOOTBALL"), title_col="#f2c14e",
             shots=[
                 # Morley's study in Barnes, candlelit
                 dict(w=0.0, era=0, indoor=1, p0=[X0 + 1.6, 3.5, 7.5], p1=[X0 + .7, 3.1, 4.4], l0=[X0, 2.3, -1]),
                 dict(w="ebenezer", era=0, indoor=1, place="Ebenezer Cobb Morley", p0=[X0 + 1.6, 3.2, 3.4], p1=[X0 + 1.0, 3.0, 2.6], l0=[X0, 2.6, -1.6]),
                 dict(w=("eighteen", 0), era=0, indoor=1, act="paper", year=1863, place="Bell's Life, 1863", p0=[X0 - 2.7, 3.9, 2.6], p1=[X0 - 2.2, 3.1, 1.5], l0=[X0 - 1.9, 1.6, .3]),
                 # the Freemasons' Tavern
                 dict(w="clubs", era=0, indoor=1, place="Freemasons' Tavern, London", p0=[X0 - 15, 6.6, TZ + 6.2], p1=[X0 - 4, 6.0, TZ + 6.2], l0=[X0 - 5, 1.6, TZ], l1=[X0 + 6, 1.6, TZ]),
                 dict(w="formed", era=0, indoor=1, p0=[X0 + 15, 6.8, TZ + 1.2], p1=[X0 + 14, 5.6, TZ + .7], l0=[X0, 1.6, TZ]),
                 # back home: the laws being written
                 dict(w=("morley", 1), era=0, indoor=1, act="laws", place="Barnes, London", p0=[X0 - .1, 6.0, 1.1], p1=[X0 - .1, 5.3, .9], l0=[X0 - .1, 1.6, .1]),
                 # the 1863 game
                 dict(w="pitches", era=0, act="long", p0=[46, 24, -62], p1=[46, 24, 36], l0=[22, 0, -30], l1=[22, 0, 62]),
                 dict(w="no", era=0, act="hi", p0=[3.2, 1.8, 54], p1=[2.6, 1.6, 52], l0=[0, 4.5, 30]),
                 dict(w=("eighteen", 1), era=1, year=1878, place="Bramall Lane, Sheffield", night=1, p0=[-22, 7, -62], p1=[-12, 9, -54], l0=[0, 4, 0]),
                 dict(w=("eighteen", 2), era=2, year=1882, act="bar", p0=[16, 3.5, 22], p1=[13, 3.2, 25], l0=[0, 2, 39]),
                 dict(w=("eighteen", 3), era=3, year=1888, place="The Football League", p0=[52, 24, 70], p1=[40, 18, 58], l0=[-22, 0, 0],
                      panel_title="THE FIRST 12", panel=["Accrington", "Aston Villa", "Blackburn Rovers", "Bolton Wanderers", "Burnley", "Derby County",
                                                          "Everton", "Notts County", "Preston North End", "Stoke", "West Brom", "Wolves"], stagger=.16),
                 dict(w=("eighteen", 4), era=4, year=1891, act="pen", p0=[7, 3.4, 17], p1=[5, 3.0, 20], l0=[0, 1.5, 38]),
                 dict(w=("nineteen", 0), era=7, conf=1, year=1992, roll=1.2, place="The Premier League", p0=[70, 44, -80], p1=[48, 32, -56], l0=[0, 3, 0]),
                 dict(w="twenty", era=8, year=2019, p0=[0, 10, -14], p1=[0, 11, -7], l0=[0, 20, 50]),
                 dict(w="today", era=9, year=2026, night=1, p0=[230, 180, 250], p1=[180, 150, 210], l0=[0, 6, 0]),
                 dict(w="would", era=9, night=1, p0=[0, 190, 220], p1=[0, 175, 190], l0=[0, 0, 0]),
             ],
             chips=[dict(w="rules", until="clubs", html="ONE SET OF RULES", size=56),
                    dict(w="formed", until=("morley", 1), html="THE FOOTBALL ASSOCIATION", stamp=True, size=48),
                    dict(w="two", until="no", html="{n} YARDS", count=(0, 200, 2.4)),
                    dict(w="any", until=("eighteen", 1), html="GOAL ✓", size=64),
                    dict(w=("first", 1), until=("eighteen", 2), html="FIRST FLOODLIT MATCH", size=54),
                    dict(w="compulsory", until=("eighteen", 3), html="CROSSBAR ✓"),
                    dict(w="penalty", until=("nineteen", 0), html="NETS ✓  PENALTIES ✓", size=54),
                    dict(w="would", html="WOULD HE RECOGNISE IT? 👇", size=50)],
             say="The man who invented modern football was a solicitor from Hull. Ebenezer Cobb Morley. "
                 "In eighteen sixty three, he wrote to a newspaper. Football needed one set of rules. "
                 "Clubs met at the Freemasons' Tavern in London, and formed the Football Association. "
                 "Morley wrote the first laws at his home in Barnes. Pitches up to two hundred yards long. "
                 "No crossbar. A goal counted at any height. "
                 "Eighteen seventy eight. The first match under floodlights. "
                 "Eighteen eighty two. The crossbar becomes compulsory. "
                 "Eighteen eighty eight. Twelve clubs start the Football League. "
                 "Eighteen ninety one. Nets, and the penalty kick. "
                 "Nineteen ninety two. The Premier League. Twenty nineteen. VAR. "
                 "Today, Morley's game fills stadiums all over the world. Would he recognise it? Comment below."),
    ],
)
