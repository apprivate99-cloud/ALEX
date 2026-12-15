"""Long form #1 (example cut: cold open + Chapter 1): how does a Premier League club make money?
Facts (2024/25 season):
- Deloitte Annual Review of Football Finance 2026: PL club revenue £6.8bn (+8%); broadcast £3.4bn (+2%); matchday topped £1bn
  for the first time; commercial +13%; pre-tax losses £948m; wages £4.4bn. Commercial ~£2.4bn is our remainder (6.8-3.4-1.0).
- Premier League central payments 2024/25 (via SalarySport / SI / NBC / Football365): equal share £96.9m per club
  (UK £29.8m + international £59.2m + central commercial £7.9m); merit £53.1m (1st) to £2.6m (20th);
  Liverpool: 30 live UK TV games = £24.9m facility fees; total £174.9m (96.9 + 53.1 + 24.9). Southampton (20th): £109.2m.
- 2025/26 central payments (Nairametrics, The Esk analysis, Football365): total £3,141.7m; equal share £99.6m; merit = 20 shares of
  £3.76m (1st £75.2m, 2nd £71.4m, 3rd £67.7m, 19th £7.5m, 20th £3.8m); Arsenal (champions) 33 live UK TV games = £23.3m;
  Arsenal total £198.1m (99.6 + 75.2 + 23.3). Wolves (20th) £117.2m. Deloitte's 2025/26 club accounts are not out until mid-2027."""
GOLD, SKY, GREEN, RED = "#e8b25a", "#6cabdd", "#2fae66", "#e8343a"
CH1 = "CHAPTER 1 · THE TV MONEY"
STORY = dict(
    title="How does a Premier League club make money?",
    palette=dict(cap_hi="#ffd99a"),
    bpm=96, music_amp=0.035, preview_speed=1.05,
    caption_map={"six point eight billion pounds": "£6.8 billion", "three point four billion pounds": "£3.4 billion",
                 "almost a hundred million pounds": "almost £100 million", "seventy five million": "£75 million", "under four": "under £4m",
                 "twenty three million pounds": "£23 million", "two hundred million pounds": "£200 million",
                 "a hundred and seventeen million": "£117 million", "thirty three": "33"},
    sfx_gain={"boom": 0.45, "stamp": 0.45, "whoosh": 0.25, "pop": 0.3, "coin": 0.4, "riser": 0.35},
    beats=[
        dict(art="lf_counter", cut=None, tag="LATEST CLUB ACCOUNTS · 2024/25",
             items=[("£", 6.8, 1, "BN", "REVENUE", GOLD, "six"), ("-£", 948, 0, "M", "PRE-TAX LOSS", RED, "lost")],
             say="In their latest accounts, Premier League clubs made six point eight billion pounds. And between them, they still lost nearly a billion."),
        dict(art="lf_title", lines=("HOW A PREMIER LEAGUE CLUB", "MAKES MONEY"), w_go="how",
             say="So how does a Premier League club actually make its money? And where does it all go?"),
        dict(art="lf_pillars", cards=[("ticket", "MATCHDAY", "matchday"), ("shirt", "COMMERCIAL", "commercial"), ("tv", "TV", "biggest")],
             hl=2, w_hl="tv",
             say="Every club makes money in three ways. Matchday. Commercial. And the biggest of all. TV."),
        dict(art="lf_chapter", num="CHAPTER 1", title="THE TV MONEY",
             say="Chapter one. The TV money."),
        dict(art="lf_stack", tag_ch=CH1, top="£6.8BN TOTAL REVENUE · 2024/25",
             segs=[("BROADCAST", "£3.4BN", .5, SKY, "half"), ("COMMERCIAL", "~£2.4BN", .353, GOLD, "three"), ("MATCHDAY", "£1BN+", .147, GREEN, "comes")],
             hl=0, w_hl="broadcasting",
             say="Half of everything Premier League clubs earn, three point four billion pounds, comes from broadcasting."),
        dict(art="lf_grid", tag_ch=CH1, amount="£99.6M", banner="EVERY CLUB GOT £99.6M", w_go="surprising", w_banner="almost",
             say="And here's the surprising part. Most of it is shared equally. Last season, every club, from the champions to the team that finished bottom, "
                 "got almost a hundred million pounds before a ball was kicked."),
        dict(art="lf_ladder", tag_ch=CH1,
             rows=[("1ST", "£75.2M", GOLD, "first"), ("2ND", "£71.4M", None, None), ("3RD", "£67.7M", None, None), ("…", "…", None, None),
                   ("19TH", "£7.5M", None, None), ("20TH", "£3.8M", RED, "bottom")],
             say="Then there's merit money. Finish first, and you get seventy five million. Finish bottom, under four."),
        dict(art="lf_tv", tag_ch=CH1, matches=33, fee=23.3, w_go="arsenal", w_fee="worth",
             say="And every time you're picked for live TV, you get paid again. Arsenal were on live TV thirty three times. That was worth over twenty three million pounds."),
        dict(art="lf_sum", tag_ch=CH1, parts=[("EQUAL SHARE", 99.6, "#fff", "add"), ("MERIT (1ST)", 75.2, GOLD, "won"), ("LIVE TV FEES", 23.3, SKY, "took")],
             total=198.1, total_label="ARSENAL 2025/26", w_total="almost",
             say="Add it all up, and when Arsenal won the league, they took home almost two hundred million pounds from the Premier League alone."),
        dict(art="lf_counter", tag_ch=CH1, tag="BOTTOM OF THE LEAGUE", items=[("£", 117.2, 1, "M", "WOLVES · 20TH", "#fdb913", "wolves")],
             say="Even Wolves, who finished bottom, got a hundred and seventeen million."),
        dict(art="lf_chapter", num="CHAPTER 2", title="THE COMMERCIAL GAME", size=112, w_go="so",
             say="But TV money is shared. So how do the biggest clubs pull so far ahead? That's chapter two."),
    ],
)
