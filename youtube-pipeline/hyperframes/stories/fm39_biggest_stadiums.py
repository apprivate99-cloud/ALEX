"""Football Stories #39 (3D): Europe's biggest stadiums, and the biggest is still a building site.
- Camp Nou: being rebuilt to ~105,000; licence for 62,652 in 2026 (FC Barcelona; Catalan News; Goal).
- Wembley 90,000, arch 133 m (wembleystadium.com). Bernabeu ~83,000 after renovation, retractable roof (ICE).
- Signal Iduna Park 81,365 incl. the ~25,000 standing south terrace. Luzhniki 81,000, 2018 World Cup final venue."""
GOLD = "#e8b25a"
PAL = dict(bg1="#141b33", bg2="#05070f", glow="rgba(232,178,90,.25)", ink="#fff6ea", acc=GOLD, hi="#ffd99a", on_acc="#1a1208",
           paper="#f4f1ea", stamp="#ff3b4e", good="#35e08a", cap_hi="#ffd99a")

SITES = [
    dict(name="camp nou", se=2.6, a=66, b=82, h=22, seat=["#a50044", "#004d98"], upper=dict(h=16, frac=.55), roof=False, facade="concrete",
         cranes=[[-112, -30], [104, 50], [10, -120]], craneAlways=True, tall=True),
    dict(name="wembley", se=4, a=60, b=74, h=26, seat=["#c8102e", "#a00d24"], arch=100, facade="glass"),
    dict(name="bernabeu", se=7, a=58, b=72, h=32, seat=["#e9ecf1", "#9aa3b2"], facade="steel", lid=True, roofCol=0xdfe4ea, tall=True),
    dict(name="dortmund", se=10, a=58, b=74, h=22, seat=["#2b2f38", "#ffd200"], pylons=0xffd200, roofCol=0xe8e8e8,
         wall=dict(th=[4.092, 5.332], col=["#ffd200", "#ffe14d"], extra=10)),
    dict(name="luzhniki", se=2.2, a=60, b=78, h=20, seat=["#c8102e", "#f4f4f4"], facade="colonnade", roofIn=6, roofCol=0xf2f4f6),
]
AER = dict(p0=[230, 185, 255], p1=[175, 150, 215], l0=[0, 6, 0])
STORY = dict(
    series="FOOTBALL STORIES #39", title="Europe's biggest stadiums", three=True, brand_late=True, palette=PAL,
    bpm=96, music_amp=0.05, tail=0.8,
    caption_map={"twenty eighteen": "2018", "eighty one thousand, three hundred and sixty five": "81,365", "eighty one thousand": "81,000",
                 "twenty five thousand": "25,000", "eighty three thousand": "83,000", "ninety thousand": "90,000",
                 "one hundred and thirty three metre": "133 metre", "one hundred and five thousand": "105,000", "sixty two thousand": "62,000",
                 "top five": "top 5", "number five": "number 5", "number four": "number 4", "number three": "number 3", "number two": "number 2", "number one": "number 1",
                 "Bernabeu": "Bernabéu"},
    sfx_gain={"boom": 0.5, "thud": 0.5, "whoosh": 0.25},
    beats=[
        dict(scene="art", cut=None, art="w3d_tour", brand_t=99, no_pill=True, sites=SITES,
             title=("EUROPE'S BIGGEST STADIUM", "IS A BUILDING SITE"),
             acts=[dict(site=2, kind="roof", w="roof", dur=2.2, to=1)],
             shots=[
                 dict(w=0.0, site=0, p0=[260, 210, 280], p1=[200, 170, 230], l0=[0, 14, 0]),
                 dict(w=("number", 0), site=4, rank=5, name="LUZHNIKI", sub="Moscow", **AER),
                 dict(w="hosted", site=4, p0=[-190, 80, 220], p1=[-150, 70, 180], l0=[0, 10, 0], night=1),
                 dict(w=("number", 1), site=3, rank=4, name="SIGNAL IDUNA PARK", sub="Dortmund", **AER),
                 dict(w="including", site=3, p0=[0, 120, -270], p1=[0, 105, -230], l0=[0, 10, 50]),
                 dict(w=("number", 2), site=2, rank=3, name="SANTIAGO BERNABÉU", sub="Madrid", **AER),
                 dict(w="roof", site=2, p0=[80, 230, 200], p1=[60, 215, 175], l0=[0, 10, 0]),
                 dict(w=("number", 3), site=1, rank=2, name="WEMBLEY", sub="London", p0=[230, 150, 290], p1=[180, 125, 240], l0=[0, 34, 0]),
                 dict(w="arch", site=1, p0=[-60, 40, 330], p1=[-30, 45, 290], l0=[0, 52, -40], night=1),
                 dict(w=("number", 4), site=0, rank=1, name="CAMP NOU", sub="Barcelona", p0=[250, 190, 270], p1=[195, 160, 225], l0=[0, 10, 0]),
                 dict(w="right", site=0, clear=1, p0=[170, 90, 190], p1=[140, 80, 160], l0=[0, 28, 0]),
                 dict(w="which", site=0, night=1, p0=[0, 190, 230], p1=[0, 175, 200], l0=[0, 0, 0]),
             ],
             chips=[dict(w=("eighty", 0), until="hosted", html="{n} SEATS", count=(0, 81000, 1.2)),
                    dict(w="hosted", until=("number", 1), html="2018 WORLD CUP FINAL", size=52),
                    dict(w=("eighty", 1), until="including", html="{n}", count=(0, 81365, 1.4)),
                    dict(w="including", until=("number", 2), html="{n} STANDING", count=(0, 25000, 1.2), col="#ffd200"),
                    dict(w=("eighty", 2), until="roof", html="~{n}", count=(0, 83000, 1.2)),
                    dict(w="roof", until=("number", 3), html="ROOF CLOSES ✓", size=56),
                    dict(w="ninety", until="arch", html="{n} SEATS", count=(0, 90000, 1.2)),
                    dict(w="arch", until=("number", 4), html="{n}M ARCH", count=(0, 133, 1.0)),
                    dict(w="finished", until="right", html="{n} SEATS", count=(0, 105000, 1.4)),
                    dict(w="right", until="which", html="ONLY ~{n} NOW", count=(105000, 62000, 1.4), stamp=True, size=54),
                    dict(w="which", html="BEST ATMOSPHERE? 👇", size=56)],
             say="Europe's biggest stadium is still a building site. But first, the top five. "
                 "Number five. The Luzhniki, in Moscow. Eighty one thousand seats. It hosted the twenty eighteen World Cup final. "
                 "Number four. Signal Iduna Park, Dortmund. Eighty one thousand, three hundred and sixty five, including a wall of around twenty five thousand standing fans. "
                 "Number three. The Bernabeu, Madrid. Around eighty three thousand, now with a roof that closes. "
                 "Number two. Wembley. Ninety thousand seats, under a one hundred and thirty three metre arch. "
                 "And number one. The Camp Nou, Barcelona. When it's finished, one hundred and five thousand seats. "
                 "Right now? Room for about sixty two thousand. "
                 "Which stadium has the best atmosphere? Comment below."),
    ],
)
