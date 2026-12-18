"""Football Money #19: how much do footballers actually get paid? Haaland's payslip.
Facts (estimates, flagged on screen):
- Haaland highest-paid PL player: Capology 2026-27 gross fixed salary GBP 525,000/week = GBP 27.3m/yr (Football Whispers citing Capology).
  Still at Man City Dec 2026 (178th City goal, 2 Dec 2026).
- Average PL wage 2025/26 ~GBP 79,500/week (Capology). UK median full-time pay ~GBP 39k/yr (ONS ASHE 2025) -> ~2 years per week.
- Forbes 2026 soccer list: Haaland ~$80m total, ~$60m on-field (salary + bonuses), ~$20m off-field (sponsors e.g. Nike, Breitling).
- UK tax: 45% additional rate + 2% employee NI above the upper limit -> ~47% ('almost half'); 525k x 0.53 ~ GBP 278k ('about 280,000').
  280,000 / 39,000 ~ 7.2 years."""
from promo import GOLD, HI, RED, GREEN
LBL = "HOW MUCH FOOTBALLERS ACTUALLY GET PAID"
NAME, SUB = "E. HAALAND", "MAN CITY · 2026/27"
NOTE = "ESTIMATES · CAPOLOGY / FORBES"
R = [("BASIC PAY · PER WEEK", "£525,000", "#15171c"), ("BASIC PAY · PER YEAR", "≈ £27.3M", "#15171c"),
     ("+ CITY BONUSES (TOTAL)", "≈ $60M", "#1f8f4e"), ("+ SPONSORS", "≈ $20M", "#1f8f4e"),
     ("− TAX & NI", "≈ 47%", "#d61f33"), ("TAKE-HOME / WEEK", "≈ £280K", "#1f8f4e")]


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
    caption_map={"five hundred twenty five thousand pounds": "£525,000", "seventy nine thousand five hundred pounds": "£79,500",
                 "twenty seven million pounds": "£27 million", "sixty million dollars": "$60 million", "twenty million dollars": "$20 million",
                 "two hundred eighty thousand pounds": "£280,000", "seven years": "7 years", "two years'": "2 years'"},
    sfx_gain={"boom": 0.6, "stamp": 0.6, "thud": 0.5, "whoosh": 0.3, "pop": 0.35, "coin": 0.5, "riser": 0.45},
    beats=[
        dict(scene="art", cut=None, art="pr_payslip", name=NAME, sub=SUB, note=NOTE, enter=True, rows=rows(1, [0.15]), hero=("£525,000", "EVERY WEEK"),
             big=("NOT WHAT HE TAKES HOME", "lands"), brand_t=99, no_pill=True,
             say="Erling Haaland gets paid five hundred twenty five thousand pounds a week. But that's not what lands in his bank. Here's his payslip."),
        dict(scene="art", art="pr_lines", label=LBL, no_pill=True,
             lines=[("HOW MUCH DO", "#fff", 0.05, 80), ("FOOTBALLERS", GOLD, "footballers", 120), ("ACTUALLY EARN?", "#fff", "actually", 80)],
             say="First, how much do footballers actually earn?"),
        dict(scene="art", art="pr_big", label=LBL, no_pill=True, top="AVERAGE PL PLAYER · PER WEEK", value=79500, pre="£", suf="", w_num="average", size=180, sub="≈ £4.1M A YEAR", w_sub="week", sub_size=50,
             say="The average Premier League player gets about seventy nine thousand five hundred pounds a week."),
        dict(scene="art", art="pr_lines", label=LBL, no_pill=True,
             lines=[("1 WEEK OF THAT", "#fff", 0.05, 64), ("= 2 YEARS", GOLD, "two", 150), ("FOR AN AVERAGE UK WORKER", "#fff", "worker", 50), ("EVERY. WEEK.", RED, "every", 84)],
             say="That's two years' wages for the average UK worker. Every week."),
        dict(scene="art", art="pr_payslip", label=LBL, no_pill=True, name=NAME, sub=SUB, note=NOTE, rows=rows(2, ["basic"]),
             say="Haaland's basic salary is around twenty seven million pounds a year."),
        dict(scene="art", art="pr_payslip", label=LBL, no_pill=True, name=NAME, sub=SUB, note=NOTE, rows=rows(3, ["forbes"]),
             big=("GOALS · WINS · TROPHIES", "goals"),
             say="Then bonuses. Goals, wins, trophies. Forbes reckons his City deal paid him about sixty million dollars last year."),
        dict(scene="art", art="pr_payslip", label=LBL, no_pill=True, name=NAME, sub=SUB, note=NOTE, rows=rows(4, ["sponsors"]),
             big=("NIKE · BREITLING", "nike"),
             say="Then sponsors like Nike and Breitling. Another twenty million dollars."),
        dict(scene="art", art="pr_payslip", label=LBL, no_pill=True, name=NAME, sub=SUB, note=NOTE, rows=rows(5, ["taxman"]),
             say="But then the taxman takes almost half."),
        dict(scene="art", art="pr_payslip", label=LBL, no_pill=True, name=NAME, sub=SUB, note=NOTE, rows=rows(6, ["keeps"]), total_last=True,
             big=("= 7 YEARS OF UK AVERAGE PAY", "seven"), big_top=1222, big_size=42,
             say="So he keeps about two hundred eighty thousand pounds a week. Still more than most people earn in seven years."),
    ],
)
