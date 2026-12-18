"""Football Money #19: how much do footballers actually get paid? Haaland's payslip.
Facts (estimates, flagged on screen):
- Haaland highest-paid PL player: Capology 2026-27 gross fixed salary GBP 525,000/week = GBP 27.3m/yr (Football Whispers citing Capology).
  Still at Man City Dec 2026 (178th City goal, 2 Dec 2026).
- UK median full-time weekly pay GBP 766.60 (ONS ASHE April 2025). Average PL wage 2025/26 ~GBP 79,500/week (Capology). UK median full-time pay ~GBP 39k/yr (ONS ASHE 2025) -> ~2 years per week.
- Forbes 2026 soccer list: Haaland ~$80m total = ~$60m on-field (salary + bonuses) + ~$20m off-field (sponsors: Nike since 2023, Breitling since 2022).
  At ~$1.33/GBP: on-field ~GBP 45m -> bonuses ~ 45 - 27.3 ~ GBP 18m; sponsors ~GBP 15m; total ~GBP 60m a year.
- UK tax: 45% additional rate + 2% employee NI -> ~47% ('almost half'). 60m x 0.53 = GBP 31.8m/yr = ~GBP 611k/week ('around 600,000'),
  i.e. take-home is MORE than his GBP 525k basic weekly wage. (Simplification: image-rights income may be taxed differently.)"""
from promo import GOLD, HI, RED, GREEN
LBL = "HOW MUCH FOOTBALLERS ACTUALLY GET PAID"
NAME, SUB = "E. HAALAND", "MAN CITY · 2026/27"
NOTE = "ESTIMATES · CAPOLOGY / FORBES"
R = [("BASIC PAY · PER WEEK", "£525,000", "#15171c"), ("BASIC PAY · PER YEAR", "≈ £27.3M", "#15171c"),
     ("+ BONUSES", "≈ £18M", "#1f8f4e"), ("+ SPONSORS", "≈ £15M", "#1f8f4e"), ("= TOTAL · PER YEAR", "≈ £60M", "#15171c"),
     ("− TAX & NI", "≈ 47%", "#d61f33"), ("TAKE-HOME · PER WEEK", "≈ £600K", "#1f8f4e")]


def rows(n, words):
    """First n rows; the last len(words) of them pop on those words, the rest are already on the slip."""
    k = n - len(words)
    return [(l, v, c, None if i < k else words[i - k]) for i, (l, v, c) in enumerate(R[:n])]


STORY = dict(
    series="FOOTBALL MONEY #19",
    title="Haaland's payslip: what he really takes home",
    brand_late=True,
    palette=dict(bg1="#0a1230", bg2="#05070d", glow="rgba(232,178,90,.28)", ink="#fff6ea", acc=GOLD, hi=HI, on_acc="#1a1208", paper="#f4f1ea",
                 stamp="#ff3b4e", good="#35e08a", cap_hi=HI),
    bpm=112, music_amp=0.05,
    caption_map={"five hundred twenty five thousand pounds": "£525,000", "seventy nine thousand five hundred": "£79,500",
                 "seven hundred sixty seven pounds": "£767", "twenty seven million pounds": "£27 million", 
                 "eighteen million": "£18 million", "fifteen million": "£15 million", "sixty million pounds": "£60 million", "six hundred thousand pounds": "£600,000"},
    sfx_gain={"boom": 0.6, "stamp": 0.6, "thud": 0.5, "whoosh": 0.3, "pop": 0.35, "coin": 0.5, "riser": 0.45},
    beats=[
        dict(scene="art", cut=None, art="ps_star", amount="£525,000", sub="EVERY WEEK", brand_t=99, no_pill=True,
             say="This is Erling Haaland's payslip. Five hundred twenty five thousand pounds a week."),
        dict(scene="art", art="ps_slip", label=LBL, no_pill=True, name=NAME, sub=SUB, note=NOTE, enter=True, total_last=True,
             rows=[(l, v, c, w) for (l, v, c), w in zip(R, [None, "basic", "eighteen", "fifteen", "sixty", "taxman", "keeps"])],
             chips=[("NOT WHAT LANDS IN HIS BANK", "lands"), ("GOALS · WINS · TROPHIES", "goals"), ("NIKE · BREITLING", "nike"),
                    ("ALMOST HALF", "almost", "#e8343a", "#fff"), ("MORE THAN HIS BASIC PAY", "than", "#2fd47a", "#08130c")],
             say="But that's not what lands in his bank. His basic salary is around twenty seven million pounds a year. Then bonuses. Goals, wins, trophies. "
                 "Around eighteen million more. Then sponsors like Nike and Breitling. Another fifteen million. That's sixty million pounds a year. "
                 "But then the taxman takes almost half. So he still keeps around six hundred thousand pounds a week. More than his basic pay."),
        dict(scene="art", art="pc_bars2", label="PER WEEK", no_pill=True, a=("AVERAGE UK WORKER", "£767"), c=("AVERAGE PL PLAYER", "£79,500"), w_c="premier", bw=330, cd_size=64, bar_top=430, stamp=("104×<br>MORE", "over"),
             say="The average UK worker earns seven hundred sixty seven pounds a week. The average Premier League player? Seventy nine thousand five hundred. Over a hundred times more."),
        dict(scene="art", art="ps_star", label=LBL, no_pill=True, question="PAID TOO<br>MUCH?", w_btn="footballers", w_sub="subscribe",
             say="So do you think footballers get paid too much? Subscribe for more."),
    ],
)
