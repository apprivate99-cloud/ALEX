"""Football Stories #40 (3D): the most expensive stadiums in European football.
- Wembley £798m, opened 2007 (wembleystadium.com). Tottenham Hotspur Stadium ~£1bn (Wikipedia; some put £1.2bn), first estimated ~£400m (Goal), opened 2019.
- Bernabeu renovation ~€1.35bn (Real Madrid financial preview, €1.347bn). Espai Barca (Camp Nou) budget €1.5bn; Ara estimates ~€3bn incl. interest."""
GOLD = "#e8b25a"
PAL = dict(bg1="#141b33", bg2="#05070f", glow="rgba(232,178,90,.25)", ink="#fff6ea", acc=GOLD, hi="#ffd99a", on_acc="#1a1208",
           paper="#f4f1ea", stamp="#ff3b4e", good="#35e08a", cap_hi="#ffd99a")

SITES = [
    dict(name="tottenham", se=7, a=58, b=72, h=24, seat=["#132257", "#f4f4f4"], facade="glass", roofCol=0xe9ecef,
         wall=dict(th=[4.092, 5.332], col=["#132257", "#1d3a8a"], extra=12), tall=True),
    dict(name="wembley", se=4, a=60, b=74, h=26, seat=["#c8102e", "#a00d24"], arch=100, facade="glass"),
    dict(name="bernabeu", se=7, a=58, b=72, h=32, seat=["#e9ecf1", "#9aa3b2"], facade="steel", lid=True, roofCol=0xdfe4ea, tall=True),
    dict(name="camp nou", se=2.6, a=66, b=82, h=22, seat=["#a50044", "#004d98"], upper=dict(h=16, frac=.55), roof=False, facade="concrete",
         cranes=[[-112, -30], [104, 50], [10, -120]], craneAlways=True, tall=True),
]
AER = dict(p0=[230, 185, 255], p1=[175, 150, 215], l0=[0, 6, 0])
STORY = dict(
    series="FOOTBALL STORIES #40", title="The most expensive stadiums", three=True, brand_late=True, palette=PAL,
    bpm=96, music_amp=0.05, tail=0.8,
    caption_map={"seven hundred and ninety eight million pounds": "£798 million", "twenty oh seven": "2007", "four hundred million": "£400 million",
                 "one billion pounds": "£1 billion", "a billion pounds": "a billion pounds", "one point three five billion euros": "€1.35 billion",
                 "one point five billion euros": "€1.5 billion", "three billion": "€3 billion", "twenty nineteen": "2019",
                 "number four": "number 4", "number three": "number 3", "number two": "number 2", "number one": "number 1", "Bernabeu": "Bernabéu"},
    sfx_gain={"boom": 0.5, "thud": 0.5, "whoosh": 0.25},
    beats=[
        dict(scene="art", cut=None, art="w3d_tour", brand_t=99, no_pill=True, sites=SITES,
             title=("THIS COST £1 BILLION", "BUT IT'S NOT #1"),
             acts=[dict(site=1, kind="build", w=("number", 0), dur=4.2),
                   dict(site=0, kind="build", w=("number", 1), dur=6.0),
                   dict(site=2, kind="build", w=("number", 2), dur=5.0, **{"from": .45}),
                   dict(site=2, kind="roof", w="renovation", dur=2.4, to=1),
                   dict(site=3, kind="build", w=("number", 3), dur=6.0)],
             shots=[
                 dict(w=0.0, site=0, p0=[220, 165, 255], p1=[170, 135, 210], l0=[0, 8, 0]),
                 dict(w=("number", 0), site=1, rank=4, name="WEMBLEY", sub="London · 2007", p0=[250, 165, 300], p1=[190, 135, 250], l0=[0, 30, 0]),
                 dict(w=("number", 1), site=0, rank=3, name="TOTTENHAM HOTSPUR STADIUM", sub="London · 2019", **AER),
                 dict(w=("number", 2), site=2, rank=2, name="SANTIAGO BERNABÉU", sub="Madrid · renovation", **AER),
                 dict(w=("number", 3), site=3, rank=1, name="CAMP NOU", sub="Barcelona · rebuild", p0=[250, 190, 270], p1=[195, 160, 225], l0=[0, 10, 0]),
                 dict(w=("is", 1), site=3, night=1, clear=1, p0=[0, 190, 230], p1=[0, 175, 200], l0=[0, 0, 0]),
             ],
             chips=[dict(w=("number", 0), until=("number", 1), html="£{n}M", count=(0, 798, 4.0)),
                    dict(w=("number", 1), until="ended", html="PLANNED: £{n}M", count=(0, 400, 2.0), size=56),
                    dict(w="ended", until=("number", 2), html="ACTUAL: ~£1BN", stamp=True),
                    dict(w=("number", 2), until=("number", 3), html="~€{n}BN", count=(0, 1.35, 4.8, "2")),
                    dict(w=("number", 3), until="interest", html="BUDGET: €{n}BN", count=(0, 1.5, 3.0, "1"), size=56),
                    dict(w="interest", until=("is", 1), html="WITH INTEREST: ~€{n}BN", count=(1.5, 3, 1.4, "1"), stamp=True, size=52),
                    dict(w=("is", 1), html="WORTH IT? 👇", size=60)],
             say="This stadium cost a billion pounds. But it isn't the most expensive. "
                 "Number four. Wembley. Opened in twenty oh seven, for seven hundred and ninety eight million pounds. "
                 "Number three. Tottenham Hotspur Stadium. Planned at four hundred million. It ended up at around one billion pounds. "
                 "Number two. The Bernabeu. Not even new. Real Madrid's renovation cost about one point three five billion euros. "
                 "Number one. Barcelona's Camp Nou rebuild. Budgeted at one point five billion euros. "
                 "And with interest, one estimate says close to three billion. "
                 "Is any stadium worth that? Comment below."),
    ],
)
