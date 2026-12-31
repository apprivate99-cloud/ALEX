"""Football Stories #41 (3D): when a stadium nearly kills a club.
- Darlington Arena: 25,000 seats, opened 2003 under George Reynolds; planning limit of 10,000 for football; typical crowds ~2,000;
  its cost put the club into administration three times; left in 2012 to ground-share at Bishop Auckland (Wikipedia; WSC).
- Coventry: rent row, 2013-14 at Northampton's Sixfields; 2019-21 at Birmingham's St Andrew's (Wikipedia; doingthe92).
- Valencia: Nou Mestalla work suspended Feb 2009, restarted 10 Jan 2025, target 2027 (Wikipedia; StadiumDB; Valencia CF)."""
GOLD = "#e8b25a"
PAL = dict(bg1="#141b33", bg2="#05070f", glow="rgba(232,178,90,.25)", ink="#fff6ea", acc=GOLD, hi="#ffd99a", on_acc="#1a1208",
           paper="#f4f1ea", stamp="#ff3b4e", good="#35e08a", cap_hi="#ffd99a")

SITES = [
    dict(name="darlington", se=6, a=50, b=62, h=16, seat=["#3a3f4a", "#5a606c"], people=0, fill=.06, crowd=["#111111", "#f4f4f4", "#e8c9a8"], roofCol=0xd5d9de, city=.4),
    dict(name="coventry", se=5, a=54, b=68, h=18, seat=["#6cabdd", "#5a9bd0"], people=0, fill=.9, crowd=["#6cabdd", "#f4f4f4", "#e8c9a8", "#2b2f38"],
         annex=dict(x=0, z=-118, w=120, h=16, d=46, col=0xdfe3e8), city=.6),
    dict(name="sixfields", se=5, a=42, b=56, h=7, seat=["#7a1f3d", "#ffffff"], people=0, fill=.35, crowd=["#6cabdd", "#f4f4f4", "#e8c9a8"], city=.3),
    dict(name="mestalla", se=3.5, a=60, b=76, h=26, seat=["#f4f4f4", "#ff7a00"], people=0, fill=0, base=.42, roof=True, facade="clad", weeds=True, backCol=0x8f8a80,
         cranes=[[-100, -40], [96, 60]], craneCol=0xb5651d, craneAlways=True, concrete=0xb0b2b0, tall=True),
]
AER = dict(p0=[200, 160, 225], p1=[150, 130, 190], l0=[0, 4, 0])
STORY = dict(
    series="FOOTBALL STORIES #41", title="The stadium that nearly killed a club", three=True, brand_late=True, palette=PAL,
    bpm=96, music_amp=0.05, tail=0.8,
    caption_map={"twenty five thousand": "25,000", "two thousand": "2,000", "two thousand and three": "2003", "ten thousand": "10,000",
                 "twenty twelve": "2012", "twenty thirteen": "2013", "twenty nineteen": "2019", "two thousand and nine": "2009",
                 "sixteen years": "16 years", "twenty twenty five": "2025", "three times": "3 times"},
    sfx_gain={"boom": 0.5, "thud": 0.5, "whoosh": 0.25},
    beats=[
        dict(scene="art", cut=None, art="w3d_tour", brand_t=99, no_pill=True, sites=SITES,
             title=("25,000 SEATS", "2,000 FANS"),
             acts=[dict(site=1, kind="fill", w="rent", dur=2.0, to=0),
                   dict(site=3, kind="build", w="restarted", dur=4.0, to=.85, **{"from": .42})],
             red=["administration"],
             shots=[
                 dict(w=0.0, site=0, p0=[120, 95, 140], p1=[90, 80, 110], l0=[0, 4, 0]),
                 dict(w="darlington", site=0, tag="2003", name="DARLINGTON ARENA", sub="25,000 seats", **AER),
                 dict(w="planning", site=0, tag="2003", p0=[-150, 70, 150], p1=[-125, 60, 125], l0=[0, 8, -10]),
                 dict(w="cost", site=0, tag="2003–12", p0=[0, 160, 120], p1=[0, 150, 100], l0=[0, 0, 0]),
                 dict(w="coventry", site=1, tag="2013", clear=1, name="COVENTRY CITY", sub="Ricoh Arena", **AER),
                 dict(w="northampton", site=2, tag="2013–14", name="SIXFIELDS", sub="Northampton", p0=[110, 80, 120], p1=[80, 64, 96], l0=[0, 2, 0]),
                 dict(w=("again", 0), site=1, tag="2019–21", p0=[-150, 90, -120], p1=[-120, 78, -96], l0=[0, 6, 0]),
                 dict(w="valencia", site=3, tag="2009", name="NOU MESTALLA", sub="Valencia", p0=[160, 120, 180], p1=[120, 100, 150], l0=[0, 6, 0]),
                 dict(w="concrete", site=3, tag="2009–2025", p0=[90, 110, 190], p1=[70, 95, 160], l0=[0, 10, 0]),
                 dict(w="restarted", site=3, tag="2025", p0=[170, 140, 170], p1=[140, 120, 150], l0=[0, 6, 0]),
                 dict(w="which", site=3, tag="2027?", p0=[0, 180, 210], p1=[0, 165, 190], l0=[0, 0, 0]),
             ],
             chips=[dict(w="planning", until="cost", html="CAP: {n} FANS", count=(0, 10000, 1.0), size=56),
                    dict(w="administration", until="coventry", html="ADMINISTRATION ×{n}", count=(0, 3, .8), stamp=True, size=56),
                    dict(w="rent", until="northampton", html="RENT ROW", stamp=True),
                    dict(w=("again", 0), until="valencia", html="2 SEASONS IN BIRMINGHAM", size=50),
                    dict(w="concrete", until="restarted", html="{n} YEARS UNFINISHED", count=(0, 16, 1.4), size=54),
                    dict(w="restarted", until="which", html="WORK RESTARTS", size=56),
                    dict(w="which", html="WHO HAD IT WORST? 👇", size=56)],
             say="This club built a twenty five thousand seat stadium, and got crowds of around two thousand. "
                 "Darlington's new arena opened in two thousand and three. But planning rules capped football crowds at ten thousand. "
                 "The cost helped push the club into administration three times. In twenty twelve, they walked away, to share another club's ground. "
                 "Coventry City had it rough too. In twenty thirteen, a rent row forced them out of their own stadium, to play in Northampton. "
                 "In twenty nineteen, it happened again. Two seasons in Birmingham. "
                 "And Valencia? In two thousand and nine, they stopped building their new stadium. "
                 "The concrete shell sat there for sixteen years. Work finally restarted in twenty twenty five. "
                 "Which club had it worst? Comment below."),
    ],
)
