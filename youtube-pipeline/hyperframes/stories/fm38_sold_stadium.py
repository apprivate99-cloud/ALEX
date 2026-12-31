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
             title=("THEY SOLD", "THEIR OWN STADIUM"),
             ev=dict(h0=1.0, h1=2.3, sold=("sold", 1), invade="invaded", last="april", demolish="bulldozers", goal="scored",
                     bus0="home", bus1="gillingham", amex=("new", 1), retail="retail", night="today"),
             shots=[
                 dict(w=0.0, p0=[95, 105, 130], p1=[70, 80, 100], l0=[0, 0, 0], loc=[0, 0, 0]),
                 dict(w=("this", 1), tag="1990s", p0=[-80, 46, -118], p1=[62, 40, -104], l0=[0, 4, 0], loc=[0, 0, 0]),
                 dict(w="board", tag="1995", p0=[0, 15, 12], p1=[0, 15, -6], l0=[0, 13, -50], loc=[0, 0, -20]),
                 dict(w="fans", tag="1996", p0=[34, 11, 34], p1=[24, 8, 24], l0=[0, 2, 0], loc=[0, 0, 0]),
                 dict(w="april", tag="APRIL 1997", p0=[0, 95, 150], p1=[0, 72, 116], l0=[0, 0, 0], loc=[0, 0, 0]),
                 dict(w="days", tag="3 MAY 1997", p0=[421, 10, 4], p1=[420.5, 8, -6], l0=[420, 1, -36], loc=[420, 0, -20]),
                 dict(w="but", tag="1997–99", bus=1, p0=[10, 8, 150], p1=[10, 8, 925], l0=[0, 2, 205], l1=[0, 2, 985], loc=[0, 0, 600]),
                 dict(w="twelve", tag="1999–2011", p0=[-330, 62, 95], p1=[-362, 46, 64], l0=[-420, 0, 0], loc=[-420, 0, 0]),
                 dict(w="finally", tag="2011", p0=[95, 72, -300], p1=[72, 56, -330], l0=[0, 6, -420], loc=[0, 0, -420]),
                 dict(w=("goldstone", 1), tag="TODAY", p0=[75, 52, 95], p1=[52, 40, 72], l0=[0, 4, -10], loc=[0, 0, 0]),
                 dict(w="today", tag="TODAY", night=1, p0=[0, 42, -300], p1=[0, 30, -342], l0=[0, 8, -420], loc=[0, 0, -420]),
                 dict(w="would", night=1, p0=[0, 30, -342], p1=[0, 125, -290], l0=[0, 0, -420], loc=[0, 0, -420]),
             ],
             chips=[dict(w="ahead", until="scored", html="HEREFORD 1-0 BRIGHTON", top=330),
                    dict(w="scored", until="but", html="HEREFORD 1-1 BRIGHTON", top=330),
                    dict(w="seventy", until="twelve", html="70 MILES", top=330),
                    dict(w=("ninety", 2), until=("goldstone", 1), html="£93 MILLION", top=330),
                    dict(w="would", html="Would YOUR club survive?", top=330, size=56)],
             say="This club sold its own stadium, and nearly stopped existing. "
                 "This is the Goldstone Ground. Brighton's home for ninety five years. "
                 "Then the board sold it to developers, with no new stadium to go to. "
                 "Fans were so angry, they invaded the pitch. "
                 "In April nineteen ninety seven, they played their last game there. Then the bulldozers came. "
                 "Days later, they needed a point at Hereford, or drop out of the Football League. Hereford went ahead. "
                 "Then Robbie Reinelt scored. One one. Brighton stayed up. Hereford went down. "
                 "But they had no home. So for two years, they played seventy miles away, at Gillingham. "
                 "Then twelve years, at an athletics track. "
                 "Finally, in twenty eleven, a new stadium. It cost ninety three million pounds. "
                 "And the Goldstone? It's now a retail park. "
                 "Today, Brighton are in the Premier League, and they've played in Europe. "
                 "Would your club survive losing its ground?"),
    ],
)
