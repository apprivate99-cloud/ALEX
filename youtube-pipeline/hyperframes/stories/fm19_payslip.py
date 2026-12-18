"""Football Money #19: how much do footballers actually get paid? Haaland's payslip.
Facts (estimates, flagged on screen):
- Sunday Times Tax List 2026 (31 Jan 2026): Haaland top of the football tax list, est. tax bill GBP 16.9m (~GBP 1.4m a month);
  basic wage 'more than GBP 500,000 a week' (~GBP 26m/yr) + ~GBP 10m image rights & bonuses = ~GBP 36m gross.
  36 - 16.9 = GBP 19.1m net = ~GBP 367k a week. Excludes outside endorsements (Nike since 2023, Breitling since 2022).
- UK median full-time weekly pay GBP 766.60 (ONS ASHE April 2025). Average PL wage 2025/26 ~GBP 79,500/week (Capology) -> ~104x.
"""
from promo import GOLD, HI, RED, GREEN
LBL = "HOW MUCH FOOTBALLERS ACTUALLY GET PAID"
NAME, SUB = "E. HAALAND", "MAN CITY"
NOTE = "ESTIMATES · SUNDAY TIMES TAX LIST 2026"
R = [("BASIC PAY · PER WEEK", "£500,000", "#15171c"), ("BASIC PAY · PER YEAR", "≈ £26M", "#15171c"),
     ("+ BONUSES & IMAGE RIGHTS", "≈ £10M", "#1f8f4e"), ("= TOTAL · PER YEAR", "≈ £36M", "#15171c"),
     ("− TAX BILL", "≈ £16.9M", "#d61f33"), ("TAKE-HOME · PER WEEK", "≈ £367K", "#1f8f4e")]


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
    caption_map={"five hundred thousand pounds": "£500,000", "seventy nine thousand five hundred": "£79,500", "seven hundred sixty seven pounds": "£767",
                 "twenty six million pounds": "£26 million", "ten million": "£10 million", "thirty six million pounds": "£36 million",
                 "sixteen point nine million": "£16.9 million", "one point four million": "£1.4 million", "three hundred sixty seven thousand pounds": "£367,000"},
    sfx_gain={"boom": 0.6, "stamp": 0.6, "thud": 0.5, "whoosh": 0.3, "pop": 0.35, "coin": 0.5, "riser": 0.45},
    beats=[
        dict(scene="art", cut=None, art="ps_star", amount="£500,000", sub="EVERY WEEK", brand_t=99, no_pill=True,
             say="This is Erling Haaland's payslip. Five hundred thousand pounds a week."),
        dict(scene="art", art="ps_slip", label=LBL, no_pill=True, name=NAME, sub=SUB, note=NOTE, enter=True, total_last=True,
             rows=[(l, v, c, w) for (l, v, c), w in zip(R, [None, "twenty", "ten", "thirty", "sixteen", "keeps"])],
             chips=[("NOT WHAT LANDS IN HIS BANK", "lands"), ("GOALS · WINS · TROPHIES", "goals"), ("£1.4M A MONTH TO THE TAXMAN", "month", "#e8343a", "#fff"),
                    ("AND THAT'S BEFORE NIKE", "nike", "#2fd47a", "#08130c")],
             say="But that's not what lands in his bank. His basic salary is around twenty six million pounds a year. Then bonuses and image rights. Goals, wins, trophies. "
                 "Another ten million. That's thirty six million pounds. But the taxman takes sixteen point nine million. That's one point four million a month. "
                 "So he keeps around three hundred sixty seven thousand pounds a week. And that's before his Nike deal."),
        dict(scene="art", art="pc_bars2", label="PER WEEK", no_pill=True, a=("AVERAGE UK WORKER", "£767"), c=("AVERAGE PL PLAYER", "£79,500"), w_c="premier", bw=330, cd_size=64, bar_top=430, stamp=("104×<br>MORE", "over"),
             say="The average UK worker earns seven hundred sixty seven pounds a week. The average Premier League player? Seventy nine thousand five hundred. Over a hundred times more."),
        dict(scene="art", art="ps_star", label=LBL, no_pill=True, question="PAID TOO<br>MUCH?", w_btn="footballers", w_sub="subscribe",
             say="So do you think footballers get paid too much? Subscribe for more."),
    ],
)
