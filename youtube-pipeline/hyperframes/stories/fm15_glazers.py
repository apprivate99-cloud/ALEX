"""Promo Short cut from the long-form (Archer voice reused): the Glazer takeover debt. ~£1bn interest (widely reported). Facts as verified for lf1_club_money."""
from promo import GOLD, HI, RED, GREEN
PAL = dict(bg1="#0a1230", bg2="#05070d", glow="rgba(232,178,90,.28)", ink="#fff6ea", acc=GOLD, hi=HI, on_acc="#1a1208", paper="#f4f1ea",
           stamp="#ff3b4e", good="#35e08a", cap_hi=HI)
SFX = {"boom": 0.6, "stamp": 0.6, "thud": 0.5, "whoosh": 0.3, "pop": 0.35, "coin": 0.5, "riser": 0.45}

LBL = "THE GLAZER TAKEOVER"
STORY = dict(series="FOOTBALL MONEY #15", title="How the Glazers bought Man United", brand_late=True, palette=PAL, bpm=112, music_amp=0.05, sfx_gain=SFX,
    caption_map={"two thousand and five": "2005", "a billion pounds": "£1 billion"},
    beats=[
        dict(scene="art", cut=None, art="pr_lines", club="MUFC", brand_t=99, no_pill=True,
             lines=[("2005: THE GLAZERS", "#fff", 0.0, 76), ("BORROWED THE MONEY", GOLD, "borrowed", 70), ("& PUT THE DEBT ON THE CLUB", RED, "debt", 56)],
             say="When the Glazers bought Manchester United in two thousand and five, they borrowed the money and put the debt on the club."),
        dict(scene="art", art="pr_big", label=LBL, no_pill=True, club="MUFC", top="INTEREST PAID SINCE", value=1, pre="≈£", suf="BN", w_num="around", col=RED, size=230,
             say="Since then, United have paid around a billion pounds in interest."),
        dict(scene="art", art="pr_lines", label=LBL, no_pill=True,
             lines=[("SOME OWNERS LEND", "#fff", "some", 72), ("THEIR OWN MONEY", "#fff", "lending", 72), ("SOME DO WORSE…", RED, "worse", 90)],
             say="Some of that is owners lending their own money. But some of it is worse."),
    ])
