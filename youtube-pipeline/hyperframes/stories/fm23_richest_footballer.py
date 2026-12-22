"""Football Money #23: Ronaldo isn't even top 3 richest footballers (current AND retired), top-5 countdown.
- Messi ~$1.1bn (Forbes 2026). Ronaldo ~$1.4bn (Bloomberg Billionaires Index, Oct 2025).
- Louis Saha ~$5.95bn and Mathieu Flamini ~$13.2bn: rich-list figures tied to company valuations (AxisStars; GF Biochemicals),
  widely disputed -> script says "reportedly", screen says REPORTED.
- Faiq Bolkiah: nephew of the Sultan of Brunei, ex-Leicester City youth/U23. ~$20bn is an unverified estimate of FAMILY wealth
  (personal est. ~$50m, Celebrity Net Worth) -> script says "his family's fortune"."""
GOLD = "#f2c46b"
STORY = dict(
    series="FOOTBALL MONEY #23",
    title="Ronaldo isn't the richest footballer in the world",
    brand_late=True,
    palette=dict(bg1="#3a1420", bg2="#080406", glow="rgba(242,196,107,.2)", ink="#fff6ea", acc=GOLD, hi="#ffd99a", on_acc="#1a1208",
                 paper="#f4f1ea", stamp="#ff3b4e", good="#35e08a", cap_hi="#ffd99a"),
    bpm=122, music_amp=0.05,
    caption_map={"one point one billion dollars": "$1.1 billion", "one point four billion": "$1.4 billion", "six billion": "$6 billion",
                 "thirteen billion": "$13 billion", "twenty billion dollars": "$20 billion", "top three": "top 3", "number one": "number 1",
                 "number five": "number 5", "number four": "number 4", "number three": "number 3", "number two": "number 2"},
    sfx_gain={"boom": 0.6, "stamp": 0.6, "pop": 0.35, "whoosh": 0.4},
    beats=[
        dict(scene="art", cut=None, art="bd_rank", brand_t=99, no_pill=True, z1=1.03, head="RICHEST FOOTBALLERS<br>EVER?", top=560,
             items=[dict(shirt_name="RONALDO", num="7", kit="#f5c518", trim="#1e3f9e", inner="#a8830a")],
             stamp=("NOT EVEN TOP 3", "even"),
             say="Ronaldo isn't even in the top three richest footballers in the world."),
        dict(scene="art", art="bd_rank", no_pill=True, z1=1.02,
             items=[dict(rank=5, name="LIONEL MESSI", val="$1.1BN", shirt_name="MESSI", num="10", kit="#f4a3c0", trim="#111111"),
                    dict(w=("number", 1), rank=4, name="CRISTIANO RONALDO", val="$1.4BN", shirt_name="RONALDO", num="7", kit="#f5c518", trim="#1e3f9e", inner="#a8830a"),
                    dict(w=("number", 2), rank=3, name="LOUIS SAHA", val="$6BN", sub="REPORTED · TECH BUSINESS", shirt_name="SAHA", num="9", kit="#d0202e", trim="#ffffff"),
                    dict(w=("number", 3), rank=2, name="MATHIEU FLAMINI", val="$13BN", sub="REPORTED · CHEMICALS FIRM", shirt_name="FLAMINI", num="16", kit="#f2f2f2", trim="#c8102e")],
             say="Number five. Lionel Messi. One point one billion dollars. Number four. Cristiano Ronaldo. One point four billion. "
                 "Number three. Louis Saha. Reportedly six billion, from his tech business. Number two. Mathieu Flamini. Reportedly thirteen billion, from a green chemicals company."),
        dict(scene="art", art="bd_rank", no_pill=True, z1=1.04,
             items=[dict(rank=1, name="???", val="$???", shirt_name="", num="?", kit="#22222a", trim="#888892", rank_bg="#ff3b4e"),
                    dict(w="faiq", flip=True, rank=1, name="FAIQ BOLKIAH", val="$20BN", sub="FAMILY FORTUNE (EST.)", shirt_name="BOLKIAH", num="1",
                         kit="#141418", trim=GOLD, rank_bg="#ff3b4e")],
             say="And number one. Faiq Bolkiah. Once at Leicester City. He's the nephew of the Sultan of Brunei, and his family's fortune is an estimated twenty billion dollars."),
        dict(scene="art", art="bd_rank", no_pill=True, head="WOULD YOU<br>SWAP WITH HIM?", top=560,
             items=[dict(shirt_name="BOLKIAH", num="1", kit="#141418", trim=GOLD)],
             say="Would you swap with him?"),
    ],
)
