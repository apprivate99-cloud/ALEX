"""Long form #1 (example cut: cold open + Chapter 1): how does a Premier League club make money?
Facts (2024/25 season):
- Deloitte Annual Review of Football Finance 2026: PL club revenue £6.8bn (+8%); broadcast £3.4bn (+2%); matchday topped £1bn
  for the first time; commercial +13%; pre-tax losses £948m; wages £4.4bn. Commercial ~£2.4bn is our remainder (6.8-3.4-1.0).
- Premier League central payments 2024/25 (via SalarySport / SI / NBC / Football365): equal share £96.9m per club
  (UK £29.8m + international £59.2m + central commercial £7.9m); merit £53.1m (1st) to £2.6m (20th);
  Liverpool: 30 live UK TV games = £24.9m facility fees; total £174.9m (96.9 + 53.1 + 24.9). Southampton (20th): £109.2m."""
GOLD, SKY, GREEN, RED = "#e8b25a", "#6cabdd", "#2fae66", "#e8343a"
CH1 = "CHAPTER 1 · THE TV MONEY"
STORY = dict(
    title="How does a Premier League club make money?",
    palette=dict(cap_hi="#ffd99a"),
    bpm=96, music_amp=0.035, preview_speed=1.05,
    caption_map={"six point eight billion pounds": "£6.8 billion", "three point four billion pounds": "£3.4 billion",
                 "ninety seven million pounds": "£97 million", "fifty three million": "£53 million", "two and a half": "2.5",
                 "twenty five million pounds": "£25 million", "a hundred and seventy five million pounds": "£175 million",
                 "a hundred and nine million": "£109 million", "thirty": "30"},
    sfx_gain={"boom": 0.45, "stamp": 0.45, "whoosh": 0.25, "pop": 0.3, "coin": 0.4, "riser": 0.35},
    beats=[
        dict(art="lf_counter", cut=None, tag="PREMIER LEAGUE CLUBS · 2024/25",
             items=[("£", 6.8, 1, "BN", "REVENUE", GOLD, "six"), ("-£", 948, 0, "M", "PRE-TAX LOSS", RED, "lost")],
             say="In one season, Premier League clubs made six point eight billion pounds. And between them, they still lost nearly a billion."),
        dict(art="lf_title", lines=("HOW A PREMIER LEAGUE CLUB", "MAKES MONEY"), w_go="how",
             say="So how does a Premier League club actually make its money? And where does it all go?"),
        dict(art="lf_pillars", cards=[("ticket", "MATCHDAY", "matchday"), ("shirt", "COMMERCIAL", "commercial"), ("tv", "TV", "biggest")],
             hl=2, w_hl="tv",
             say="Every club makes money in three ways. Matchday. Commercial. And the biggest of all. TV."),
        dict(art="lf_chapter", num="CHAPTER 1", title="THE TV MONEY",
             say="Chapter one. The TV money."),
        dict(art="lf_stack", tag_ch=CH1, top="£6.8BN TOTAL REVENUE",
             segs=[("BROADCAST", "£3.4BN", .5, SKY, "half"), ("COMMERCIAL", "~£2.4BN", .353, GOLD, "three"), ("MATCHDAY", "£1BN+", .147, GREEN, "comes")],
             hl=0, w_hl="broadcasting",
             say="Half of everything Premier League clubs earn, three point four billion pounds, comes from broadcasting."),
        dict(art="lf_grid", tag_ch=CH1, amount="£96.9M", banner="EVERY CLUB GETS £96.9M", w_go="surprising", w_banner="ninety",
             say="And here's the surprising part. Most of it is shared equally. Every club, from the champions to the team that finishes bottom, "
                 "gets around ninety seven million pounds before a ball is kicked."),
        dict(art="lf_ladder", tag_ch=CH1,
             rows=[("1ST", "£53.1M", GOLD, "first"), ("2ND", "£50.4M", None, None), ("3RD", "£47.8M", None, None), ("…", "…", None, None),
                   ("19TH", "£5.3M", None, None), ("20TH", "£2.6M", RED, "bottom")],
             say="Then there's merit money. Finish first, and you get fifty three million. Finish bottom, just two and a half."),
        dict(art="lf_tv", tag_ch=CH1, matches=30, fee=24.9, w_go="liverpool", w_fee="worth",
             say="And every time you're picked for live TV, you get paid again. Liverpool were on live TV thirty times. That was worth almost twenty five million pounds."),
        dict(art="lf_sum", tag_ch=CH1, parts=[("EQUAL SHARE", 96.9, "#fff", "add"), ("MERIT (1ST)", 53.1, GOLD, "won"), ("LIVE TV FEES", 24.9, SKY, "took")],
             total=174.9, total_label="LIVERPOOL 2024/25", w_total="hundred",
             say="Add it all up, and when Liverpool won the league, they took home a hundred and seventy five million pounds from the Premier League alone."),
        dict(art="lf_counter", tag_ch=CH1, tag="BOTTOM OF THE LEAGUE", items=[("£", 109.2, 1, "M", "SOUTHAMPTON · 20TH", SKY, "southampton")],
             say="Even Southampton, who finished bottom, got a hundred and nine million."),
        dict(art="lf_chapter", num="CHAPTER 2", title="THE COMMERCIAL GAME", size=112, w_go="so",
             say="But TV money is shared. So how do the biggest clubs pull so far ahead? That's chapter two."),
    ],
)
