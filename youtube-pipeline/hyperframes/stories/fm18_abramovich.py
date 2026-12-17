"""Football Money #18: Abramovich sold Chelsea for GBP 2.5bn and has never seen a penny.
Facts: bought from Ken Bates 2003 for a reported GBP 140m (Sky Sports). 21 trophies (Sky Sports count; AP says 19 major).
Put up for sale 2 Mar 2022, sanctioned 10 Mar 2022; Boehly/Clearlake deal GBP 2.5bn purchase price (GBP 4.25bn incl. committed investment),
approved only with guarantees he would not benefit. Proceeds (~GBP 2.35bn) frozen in a UK account of his company Fordstam; still frozen as of
June 2026 (RBC Ukraine, Foreign Office; UK threatened legal action June 2025). He said he would not demand repayment of GBP 1.5bn of loans.
'Biggest club sale football had ever seen' = the record price for a sports club at the time (2022)."""
from promo import GOLD, HI, RED, GREEN
ICE = "#9fd8ff"
LBL = "THE £2.5BN HE CAN'T TOUCH"
STORY = dict(
    series="FOOTBALL MONEY #18",
    title="He sold Chelsea for £2.5bn and never saw a penny",
    brand_late=True,
    palette=dict(bg1="#0a1230", bg2="#05070d", glow="rgba(232,178,90,.28)", ink="#fff6ea", acc=GOLD, hi=HI, on_acc="#1a1208", paper="#f4f1ea",
                 stamp="#ff3b4e", good="#35e08a", cap_hi=HI),
    bpm=108, music_amp=0.05,
    caption_map={"a hundred and forty million pounds": "£140 million", "one hundred and forty million pounds": "£140 million", "two point five billion": "£2.5 billion",
                 "two thousand and three": "2003", "twenty oh three": "2003", "twenty one": "21", "twenty twenty two": "2022",
                 "two point three billion pounds": "£2.3 billion", "one point five billion": "£1.5 billion"},
    sfx_gain={"boom": 0.6, "stamp": 0.6, "thud": 0.5, "whoosh": 0.3, "pop": 0.35, "coin": 0.5, "riser": 0.45},
    beats=[
        dict(scene="art", cut=None, art="pr_big", club="CFC", top="BOUGHT FOR £140M · SOLD FOR", value=2.5, pre="£", suf="BN", dec=1, count=False, w_num=0.05,
             sub="HE'S NEVER SEEN A PENNY", w_sub="never", brand_t=99, no_pill=True,
             say="He bought Chelsea for a hundred and forty million pounds. He sold it for two point five billion. And he's never seen a penny."),
        dict(scene="art", art="pr_big", label=LBL, no_pill=True, club="CFC", top="TROPHIES · 2003–2022", value=21, pre="", suf="", w_num="trophies",
             sub="ROMAN ABRAMOVICH", w_sub="roman",
             say="In two thousand and three, Roman Abramovich took over Chelsea. Twenty one trophies later, he was untouchable."),
        dict(scene="art", art="pr_lines", label=LBL, no_pill=True,
             lines=[("2022", "#fff", "then", 110), ("RUSSIA INVADES UKRAINE", "#fff", "russia", 56), ("HE HAS TO SELL", GOLD, "sell", 76), ("SANCTIONED", RED, "sanctioned", 104)],
             say="Then in twenty twenty two, Russia invaded Ukraine. He had to sell, and the UK sanctioned him."),
        dict(scene="art", art="pr_big", label=LBL, no_pill=True, top="THE NEW OWNERS PAID", size=190, value=2.5, pre="£", suf="BN", dec=1, w_num="paid",
             sub="❄ STRAIGHT INTO A FROZEN ACCOUNT", w_sub="frozen", sub_size=42,
             say="The new owners paid two point five billion pounds. But the money went straight into a frozen bank account."),
        dict(scene="art", art="pr_big", label=LBL, no_pill=True, top="STILL FROZEN TODAY", value=2.3, pre="£", suf="BN", dec=1, col=ICE, size=190, w_num="over",
             sub="HE CAN'T TOUCH IT", w_sub="can't",
             say="Over two point three billion pounds is still sitting there today. He can't touch it."),
        dict(scene="art", art="pr_big", label=LBL, no_pill=True, top="LOANS CHELSEA OWED HIM", size=190, value=1.5, pre="£", suf="BN", dec=1, col=RED, w_num="one",
             sub="WRITTEN OFF", w_sub="wrote",
             say="And the one point five billion Chelsea owed him? He wrote that off too."),
        dict(scene="art", art="pr_lines", label=LBL, no_pill=True, club="CFC",
             lines=[("THE BIGGEST CLUB SALE", "#fff", "biggest", 70), ("FOOTBALL HAD EVER SEEN", "#fff", "football", 64), ("THE SELLER GOT NOTHING", RED, "seller", 62)],
             say="The biggest club sale football had ever seen. And the seller got nothing."),
    ],
)
