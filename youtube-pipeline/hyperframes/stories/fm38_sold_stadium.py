"""Football Stories #38 (3D): Brighton, the club that sold its own stadium.
- Goldstone Ground, Hove: home 1902-1997. The board sold it to developers with no new home lined up; fan protests incl. a
  pitch invasion v York (1996). Last game there 26 Apr 1997 (1-0 v Doncaster). Now Goldstone Retail Park (Wikipedia; BHAFC).
- 3 May 1997: Hereford 1-1 Brighton (Reinelt equaliser); Brighton stayed in the Football League, Hereford went down (BHAFC; Wikipedia).
- 1997-99 groundshare at Gillingham's Priestfield, ~70 miles away; 1999-2011 Withdean athletics stadium (12 seasons).
- Amex (Falmer) opened 2011, cost about £93m (Wikipedia; StadiumDB says £105m). Premier League since 2017; Europa League 2023/24."""
GOLD = "#e8b25a"
STORY = dict(
    series="FOOTBALL STORIES #38", title="They sold their own stadium", three=True,
    brand_late=True,
    palette=dict(bg1="#141b33", bg2="#05070f", glow="rgba(232,178,90,.25)", ink="#fff6ea", acc=GOLD, hi="#ffd99a", on_acc="#1a1208",
                 paper="#f4f1ea", stamp="#ff3b4e", good="#35e08a", cap_hi="#ffd99a"),
    bpm=96, music_amp=0.05, tail=0.8,
    caption_map={"nineteen ninety seven": "1997", "seventy miles": "70 miles", "twenty eleven": "2011", "ninety three million pounds": "£93 million",
                 "twelve years": "12 years", "one one": "1-1"},
    sfx_gain={"boom": 0.5, "thud": 0.5, "whoosh": 0.25},
    beats=[
        dict(scene="art", cut=None, art="w3d_brighton", brand_t=99, no_pill=True,
             title=("BRIGHTON'S OLD GROUND", "IS NOW A RETAIL PARK"),
             ev=dict(h0=1.0, h1=2.3, sold=("sold", 1), invade="fans", last="last", demolish=("then", 1), goal="reinelt",
                     bus0=("home", 1), bus1="gillingham", amex="twenty", retail="retail", night="today"),
             red=[("scored", 0)],
             shots=[
                 dict(w=0.0, p0=[36, 118, 158], p1=[26, 96, 128], l0=[0, 0, -6], loc=[0, 0, 0]),
                 dict(w=("this", 1), tag="1990s", p0=[-80, 46, -118], p1=[62, 40, -104], l0=[0, 4, 0], loc=[0, 0, 0]),
                 dict(w="then", tag="1995", p0=[0, 17, 30], p1=[0, 16, 16], l0=[0, 15, -50], loc=[0, 0, -20]),
                 dict(w="fans", tag="1996", p0=[70, 34, 70], p1=[54, 26, 54], l0=[0, 2, 0], loc=[0, 0, 0]),
                 dict(w="last", tag="APRIL 1997", p0=[0, 95, 150], p1=[0, 72, 116], l0=[0, 0, 0], loc=[0, 0, 0]),
                 dict(w="days", tag="3 MAY 1997", p0=[500, 62, 70], p1=[478, 48, 48], l0=[420, 0, -4], loc=[420, 0, 0]),
                 dict(w=("hereford", 1), p0=[420, 3.5, 30], p1=[420, 4, 22], l0=[420, 2, 0], loc=[420, 0, 0]),
                 dict(w=("then", 2), p0=[428, 9, -28], p1=[425, 7, -25], l0=[419, 1.2, -37], loc=[420, 0, -20]),
                 dict(w=("home", 1), tag="1997–99", bus=1, p0=[3, 7, 285], p1=[6, 11, 880], l0=[9, 6, 430], l1=[2, 3, 990], loc=[0, 0, 600]),
                 dict(w="twelve", tag="1999–2011", p0=[-310, 75, 115], p1=[-345, 58, 85], l0=[-420, 0, 0], loc=[-420, 0, 0]),
                 dict(w="twenty", tag="2011", fog=[260, 900], p0=[235, 150, -250], p1=[205, 128, -300], l0=[0, 4, -420], loc=[0, 0, -420]),
                 dict(w=("goldstone", 1), tag="TODAY", p0=[22, 100, 160], p1=[16, 88, 140], l0=[0, 2, -14], loc=[0, 0, 0]),
                 dict(w="today", tag="TODAY", night=1, fog=[260, 900], p0=[150, 165, -230], p1=[120, 150, -250], l0=[0, 0, -420], loc=[0, 0, -420]),
                 dict(w="would", night=1, fog=[260, 900], p0=[120, 150, -250], p1=[60, 185, -265], l0=[0, 0, -420], loc=[0, 0, -420]),
                 dict(w="comment", p0=[30, 100, 130], p1=[26, 96, 128], l0=[0, 0, -6], loc=[0, 0, 0]),
             ],
             chips=[dict(w="new", until="fans", html="NO NEW STADIUM", stamp=True, top=330),
                    dict(w="worse", until="days", html="BUT IT GOT WORSE…", top=330),
                    dict(w="point", until=("hereford", 1), html="LOSE = OUT OF THE LEAGUE", top=330, size=50),
                    dict(w="scored", until="reinelt", html="HEREFORD 1-0 BRIGHTON", top=330),
                    dict(w="reinelt", until="down", html="HEREFORD 1-1 BRIGHTON", top=330),
                    dict(w="down", until=("home", 1), html="HEREFORD RELEGATED", stamp=True, top=330),
                    dict(w="seventy", until="twelve", html="{n} MILES", count=(0, 70, 1.2), top=330),
                    dict(w="track", until="twenty", html="{n} YEARS WITHOUT A HOME", count=(0, 14, 1.0), top=330, size=48),
                    dict(w=("ninety", 2), until=("goldstone", 1), html="£{n} MILLION", count=(0, 93, 1.2), top=330),
                    dict(w=("premier", 1), until="europe", html="PREMIER LEAGUE ✓", top=330),
                    dict(w="europe", until="would", html="EUROPE ✓", top=330),
                    dict(w="would", until="comment", html="WOULD YOUR CLUB SURVIVE?", top=330, size=54),
                    dict(w="comment", html="COMMENT YOUR CLUB 👇", top=330, size=54)],
             say="This Premier League club sold its own stadium, with nowhere to go. "
                 "This is the Goldstone Ground. Brighton's home for ninety five years. "
                 "Then the board sold it, with no new stadium to go to. "
                 "Fans were so angry, they invaded the pitch. "
                 "Last game, April nineteen ninety seven. Then the bulldozers came. But it got worse. "
                 "Days later, they needed a point at Hereford, or drop out of the Football League. "
                 "Hereford scored. Then, Robbie Reinelt. One one. Brighton survived. Hereford went down. "
                 "No home. Two years, seventy miles away, at Gillingham. "
                 "Then twelve years on an athletics track. "
                 "Twenty eleven, a new stadium. Ninety three million pounds. "
                 "And the Goldstone? It's now a retail park. "
                 "Today, Brighton are in the Premier League, and they've played in Europe. "
                 "Would your club survive losing its ground? Comment your club."),
    ],
)
