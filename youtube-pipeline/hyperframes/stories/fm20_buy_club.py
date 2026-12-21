"""Football Money #20: "I'm buying a football club" — a two-hander (THE FAN vs THE ACCOUNTANT).
Where every £1 a Premier League club earns goes (Deloitte Annual Review of Football Finance 2026, season 2024/25):
- Revenue £6.8bn; wages £4.4bn = 65p per £1.
- Operating profit £263m (~4p per £1) -> non-wage operating costs = 6.8 - 4.4 - 0.263 = £2.14bn = 31p.
- Pre-tax loss £948m (-14p per £1) -> transfer amortisation net of player-sale profits + finance costs etc = £1.21bn = 18p.
  £1.00 -> 35p -> 4p -> -14p."""
from dialogue import RED, GREEN, BLUE, PURPLE, ORANGE
GOLD = "#e8b25a"
FAN, ACC = 25, 26          # preview voices (Kokoro): young lad / older man
TITLE = "EVERY £1 A PREM CLUB EARNS"
C1 = ("WAGES", "THE PLAYERS", "65p", RED)
C2 = ("RUNNING IT", "STADIUM · STAFF · TRAVEL", "31p", BLUE)
C3 = ("TRANSFERS", "FEES · DEBT INTEREST", "18p", PURPLE)
STORY = dict(
    series="FOOTBALL MONEY #20",
    title="I'm buying a football club",
    brand_late=True,
    palette=dict(bg1="#232a3d", bg2="#0c0f18", glow="rgba(232,178,90,.25)", ink="#fff6ea", acc=GOLD, hi="#ffd99a", on_acc="#1a1208",
                 paper="#f4f1ea", stamp="#ff3b4e", good="#35e08a", cap_hi="#ffd99a"),
    bpm=116, music_amp=0.05,
    caption_map={"sixty five pee": "65p", "thirty five pee": "35p", "thirty one pee": "31p", "four pee": "4p", "eighteen pee": "18p",
                 "minus fourteen pee": "−14p", "six point eight billion pounds": "£6.8 billion", "nine hundred forty eight million": "£948 million",
                 "one pound": "£1"},
    sfx_gain={"boom": 0.6, "stamp": 0.6, "thud": 0.5, "whoosh": 0.35, "pop": 0.35, "coin": 0.5, "riser": 0.45},
    beats=[
        dict(scene="art", cut=None, art="dl_talk", who="fan", expr="smug", voice=FAN, tag="I'M BUYING A CLUB", tag_w=0.0, money=True, brand_t=99, no_pill=True,
             say="Right. I'm buying a football club. I'll be minted."),
        dict(scene="art", art="dl_talk", who="acc", expr="deadpan", voice=ACC, tag="£1 OF CLUB MONEY", tag_w="one", no_pill=True,
             say="Go on then. Here's one pound of club money. Watch."),
        dict(scene="art", art="dl_drain", voice=ACC, frm=100, to=35, w="sixty", costs=[C1], label=TITLE, no_pill=True,
             say="First, player wages. Sixty five pee."),
        dict(scene="art", art="dl_talk", who="fan", expr="happy", voice=FAN, tag="STILL 35p", tag_w="thirty", no_pill=True,
             say="Fine. That still leaves thirty five pee."),
        dict(scene="art", art="dl_drain", voice=ACC, frm=35, to=4, w="thirty", costs=[C1, C2], label=TITLE, no_pill=True,
             say="Then running the club. Stadium, staff, travel. Thirty one pee."),
        dict(scene="art", art="dl_talk", who="fan", expr="sad", voice=FAN, tag="4p?", tag_w="four", tag_size=80, tag_col=GREEN, tag_fg="#fff", no_pill=True,
             say="Four pee? I'll take four pee."),
        dict(scene="art", art="dl_drain", voice=ACC, frm=4, to=-14, w="eighteen", costs=[C1, C2, C3], label=TITLE, no_pill=True,
             say="Then transfer fees and interest on the debt. Eighteen pee."),
        dict(scene="art", art="dl_talk", who="fan", expr="shock", voice=FAN, tag="−14p?!", tag_w="minus", tag_size=80, tag_col=RED, tag_fg="#fff", tag_sfx="boom", tag_shake=True, no_pill=True,
             say="Minus fourteen pee?!"),
        dict(scene="art", art="dl_stat", voice=ACC, no_pill=True, label="PREMIER LEAGUE · ONE SEASON",
             lines=[("MADE £6.8BN", GOLD, "made", 120), ("LOST £948M", RED, "lost", 120)],
             say="Premier League clubs made six point eight billion pounds in a season. And still lost nine hundred forty eight million."),
        dict(scene="art", art="dl_talk", who="fan", expr="sad", voice=FAN, no_pill=True,
             say="So why would anyone buy one?"),
        dict(scene="art", art="dl_talk", who="acc", expr="smug", voice=ACC, tag="THE CUSTOMERS NEVER LEAVE", tag_w="customers", tag_size=50, no_pill=True,
             say="It's the only business where the customers never leave."),
        dict(scene="art", art="dl_talk", who="fan", expr="happy", voice=FAN, tag="WHICH CLUB WOULD YOU BUY?", tag_w="which", tag_size=50, no_pill=True,
             say="I'll stick with my season ticket. Which club would you buy?"),
    ],
)
