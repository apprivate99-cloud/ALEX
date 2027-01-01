"""Football Stories #44 (3D): could you catch a football dropped off the Burj Khalifa?
- Burj Khalifa 828 m (CTBUH Skyscraper Center). No air: v = sqrt(2gh) = 127 m/s = 459 km/h.
- With air: terminal velocity of a football ~35 m/s ~125 km/h (COMSOL estimate; drag crisis lowers Cd at speed).
  Fall time with vt = 34.7 m/s: ~26 s (vt/g * acosh(exp(gh/vt^2))).
- Fastest shot in English top-flight history: David Hirst, 114 mph / 183 km/h, Sheffield Wednesday v Arsenal, Highbury, 16 Sep 1996."""
GOLD = "#e8b25a"
PAL = dict(bg1="#141b33", bg2="#05070f", glow="rgba(255,122,60,.25)", ink="#fff6ea", acc="#ff7a3c", hi="#ffb38a", on_acc="#1a1208",
           paper="#f4f1ea", stamp="#ff3b4e", good="#35e08a", cap_hi="#ff9a66")
STORY = dict(
    series="FOOTBALL STORIES #44", title="Could you catch it?", three=True, brand_late=True, palette=PAL,
    bpm=100, music_amp=0.05, tail=0.8,
    caption_map={"eight hundred and twenty eight metres": "828 metres", "four hundred and fifty": "450", "a hundred and twenty five": "125",
                 "a hundred and seven": "107", "twenty six seconds": "26 seconds", "ten seconds": "10 seconds", "twenty twenty two": "2022", "nineteen ninety six": "1996", "a hundred and eighty three": "183"},
    sfx_gain={"boom": 0.5, "thud": 0.7, "whoosh": 0.25},
    beats=[
        dict(scene="art", cut=None, art="w3d_drop", brand_t=99, no_pill=True, title_size=64,
             title=("CATCH A FOOTBALL", "FROM 828 METRES?"), title_col="#ff7a3c",
             ev=dict(drop=0.0, land="there"),
             shots=[
                 # hook: at the very top, looking straight down the tower to the plaza
                 dict(w=0.0, mode="follow", o0=[3.0, 7.0, 3.0], o1=[2.5, 6.2, 2.5], lo=[-.8, -2.5, -.5], fov=55),
                 # the tower from across the city
                 dict(w="burj", mode="abs", p0=[900, 260, 1250], p1=[720, 330, 980], l0=[0, 420, 0]),
                 # let it go: falling with the ball, facade rushing past
                 dict(w="with", mode="follow", o0=[12, 4, 6], o1=[10, 3, 5], lo=[-8, -4, 0], hud=1),
                 dict(w="but", mode="follow", o0=[16, .5, 5], o1=[14, 0, 4], lo=[-3, 0, 0], hud=1, arrows=1),
                 dict(w="after", mode="follow", o0=[9, -5, 5], o1=[8, -4, 4], lo=[-6, 3, 0], hud=1),
                 dict(w="still", mode="follow", o0=[22, 7, 14], o1=[20, 6, 13], lo=[-10, -12, 0]),
                 dict(w="whole", mode="abs", p0=[420, 120, 520], p1=[360, 160, 450], l0=[70, 330, 0], hud=1),
                 # from down here
                 dict(w="from", mode="pov", ring=1, hud=1),
                 dict(w="then", mode="behind", o0=[.9, 1.4, -3.0], o1=[.6, 1.5, -2.3], fov=62, ly=9, shake=.5),
                 dict(w="keepers", mode="abs", p0=[72.6, 1.6, 3.8], p1=[71.8, 1.75, 3.0], l0=[70, 1.75, .9]),
             ],
             bars=[dict(w="still", until="whole", top=560, rows=[("This ball", 125, "#ff7a3c"), ("David Hirst, 1996", 183, "#8fb6d9")])],
             chips=[dict(w="no", until="but", html="NO AIR: {n} km/h", count=(0, 459, 1.2), size=50),
                    dict(w="stops", until="still", html="TOP SPEED ~125 km/h", size=50),
                    dict(w=("about", 1), until="from", html="~{n} SECONDS", count=(0, 26, 1.0)),
                    dict(w="there", until="keepers", html="CAUGHT?", stamp=True),
                    dict(w=("could", 1), html="COULD YOU CATCH IT? 👇", size=52)],
             say="Could you catch a football dropped off the tallest building in the world? "
                 "The Burj Khalifa. Eight hundred and twenty eight metres. "
                 "With no air, it would hit the ground at over four hundred and fifty kilometres an hour. "
                 "But air pushes back. The faster it falls, the harder it pushes. "
                 "After about ten seconds, it stops speeding up, at around a hundred and twenty five kilometres an hour. "
                 "Still, that's slower than the fastest shot in English top flight history. David Hirst, nineteen ninety six. A hundred and eighty three kilometres an hour. "
                 "The whole fall takes about twenty six seconds. "
                 "From down here, you can barely see it. Then, suddenly, it's there. "
                 "Keepers stop shots like this every week. Could you? Comment below."),
    ],
)
