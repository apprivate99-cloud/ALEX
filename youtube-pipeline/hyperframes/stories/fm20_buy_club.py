"""Football Money #20: "Have you ever dreamed of owning a football club?" One narrator, two cartoon characters as visuals.
Where every £1 a Premier League club earns goes (Deloitte Annual Review of Football Finance 2026, season 2024/25):
- Revenue £6.8bn; wages £4.4bn = 65p per £1.
- Operating profit £263m (~4p per £1) -> non-wage operating costs = 6.8 - 4.4 - 0.263 = £2.14bn = 31p.
- Pre-tax loss £948m (-14p per £1) -> transfer amortisation net of player-sale profits + finance costs etc = £1.21bn = 18p.
IFR draft State of the Game report (Oct 2026): 94% of clubs in England's top five divisions made a loss in 2025/26;
pyramid revenue ~£9bn (record), collective losses ~£1.7bn."""
from dialogue import RED, GREEN, BLUE, PURPLE
GOLD = "#e8b25a"
TITLE = "EVERY £1 A PREM CLUB EARNS"
C1 = ("WAGES", "THE PLAYERS", "65p", RED)
C2 = ("RUNNING IT", "STADIUM · STAFF · TRAVEL", "31p", BLUE)
C3 = ("TRANSFERS", "FEES · DEBT INTEREST", "18p", PURPLE)
STORY = dict(
    series="FOOTBALL MONEY #20",
    title="Have you ever dreamed of owning a football club?",
    brand_late=True,
    palette=dict(bg1="#232a3d", bg2="#0c0f18", glow="rgba(232,178,90,.25)", ink="#fff6ea", acc=GOLD, hi="#ffd99a", on_acc="#1a1208",
                 paper="#f4f1ea", stamp="#ff3b4e", good="#35e08a", cap_hi="#ffd99a"),
    bpm=116, music_amp=0.05,
    caption_map={"sixty five pee": "65p", "thirty one pee": "31p", "four pee": "4p", "eighteen pee": "18p", "minus fourteen pee": "−14p",
                 "ninety four percent": "94%", "nine billion pounds": "£9 billion", "one point seven billion": "£1.7 billion", "one pound": "£1"},
    sfx_gain={"boom": 0.6, "stamp": 0.6, "thud": 0.5, "whoosh": 0.35, "pop": 0.35, "coin": 0.5, "riser": 0.45},
    beats=[
        dict(scene="art", cut=None, art="dl_talk", who="fan", expr="smug", talk=False, tag="OWN A CLUB = £££?", tag_w=0.0, money=True, brand_t=99, no_pill=True,
             say="Have you ever dreamed of owning a football club and earning loads of money?"),
        dict(scene="art", art="dl_talk", who="acc", expr="deadpan", talk=False, tag="£1 OF CLUB MONEY", tag_w="one", no_pill=True,
             say="Let's see. Here's one pound of Premier League club money."),
        dict(scene="art", art="dl_drain", frm=100, to=35, w="sixty", costs=[C1], label=TITLE, no_pill=True,
             say="First, player wages. Sixty five pee."),
        dict(scene="art", art="dl_drain", frm=35, to=4, w="thirty", costs=[C1, C2], label=TITLE, no_pill=True,
             say="Then running the club. Stadium, staff, travel. Thirty one pee. You've got four pee left."),
        dict(scene="art", art="dl_drain", frm=4, to=-14, w="eighteen", costs=[C1, C2, C3], label=TITLE, no_pill=True,
             say="Then transfer fees and interest on the debt. Eighteen pee."),
        dict(scene="art", art="dl_talk", who="fan", expr="shock", talk=False, tag="−14p", tag_w="minus", tag_col=RED, tag_fg="#fff", tag_size=90,
             tag_sfx="boom", tag_shake=True, no_pill=True,
             say="That's minus fourteen pee. For every pound."),
        dict(scene="art", art="dl_grid", label="ENGLAND'S TOP 5 DIVISIONS · 2025/26", w="ninety", tag="94% LOST MONEY", no_pill=True,
             say="And it's not just the Premier League. Across England's top five divisions, ninety four percent of clubs lost money last season."),
        dict(scene="art", art="dl_stat", label="ENGLISH FOOTBALL · ONE SEASON", no_pill=True,
             lines=[("MADE £9BN", GOLD, "made", 130), ("A RECORD", "#fff", "record", 56), ("LOST £1.7BN", RED, "lost", 130)],
             say="Together they made a record nine billion pounds. And still lost one point seven billion."),
        dict(scene="art", art="dl_talk", who="fan", expr="sad", expr2="happy", w2="which", talk=False, tag="WHICH CLUB WOULD YOU OWN?", tag_w="which", tag_size=50, no_pill=True,
             say="So, which football club would you want to own?"),
    ],
)
