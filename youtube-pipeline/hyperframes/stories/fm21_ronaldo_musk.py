"""Football Money #21: How long would it take Ronaldo to catch Elon Musk's net worth?
- Forbes 2026 highest-paid athletes (May 2026): Ronaldo $300m (on-field $235m, off-field $65m), 4th year running at No.1. Plays for Al Nassr.
- Saudi Arabia levies no personal income tax on salaries.
- Musk net worth ~ $952.5bn (Forbes real-time, Dec 2026, user screenshot) -> "about 950 billion".
- Ronaldo net worth ~$1.4bn (Bloomberg Billionaires Index, Oct 2025: first billionaire footballer).
- (950 - 1.4)bn / 0.3bn = 3,162 -> "about 3,160 years"; 2026 + 3,160 = 5186; Ronaldo born Feb 1985 -> aged 41 + 3,160 = 3,201.
- June 2026: Forbes real-time tracker one-day paper gain $164.8bn after a SpaceX share surge (24/7 Wall St, 16 Jun 2026).
  164.8 / 0.3 = 549 years."""
from musk import KIT
from dialogue import GREEN, RED
GOLD = "#e8b25a"
STORY = dict(
    series="FOOTBALL MONEY #21",
    title="How long would it take Ronaldo to catch Elon Musk?",
    brand_late=True,
    palette=dict(bg1="#232a3d", bg2="#0c0f18", glow="rgba(232,178,90,.25)", ink="#fff6ea", acc=GOLD, hi="#ffd99a", on_acc="#1a1208",
                 paper="#f4f1ea", stamp="#ff3b4e", good="#35e08a", cap_hi="#ffd99a"),
    bpm=118, music_amp=0.05,
    caption_map={"three hundred million dollars": "$300 million", "three hundred million": "$300 million", "nine hundred fifty billion dollars": "$950 billion",
                 "three thousand one hundred sixty years": "3,160 years", "fifty one eighty six": "5186", "three thousand two hundred one": "3,201", "one point four billion dollars": "$1.4 billion",
                 "one hundred sixty four billion dollars": "$164 billion", "five hundred forty nine years": "549 years"},
    sfx_gain={"boom": 0.6, "stamp": 0.6, "thud": 0.5, "whoosh": 0.35, "pop": 0.35, "coin": 0.5, "riser": 0.45},
    beats=[
        dict(scene="art", cut=None, art="rm_vs", brand_t=99, no_pill=True,
             say="How long would it take Ronaldo to catch Elon Musk's net worth?"),
        dict(scene="art", art="rm_pay", label="BLOOMBERG BILLIONAIRES INDEX", no_pill=True, amount="$1.4BN", sub="NET WORTH", w_num="one", badge="FOOTBALL'S FIRST BILLIONAIRE", w_badge="first", badge_size=42,
             say="Ronaldo is already worth about one point four billion dollars. Football's first billionaire."),
        dict(scene="art", art="rm_pay", label="HIGHEST-PAID ATHLETE · FORBES 2026", no_pill=True, amount="$300M", sub="A YEAR", w_num="three", badge="0% INCOME TAX", w_badge="no",
             say="And he's the highest-paid athlete on the planet. Three hundred million dollars a year. In Saudi Arabia, there's no income tax on his wages."),
        dict(scene="art", art="dl_stat", label="ELON MUSK · NET WORTH", no_pill=True, y0=600,
             lines=[("ELON MUSK", "#fff", 0.05, 80), ("$950BN", GOLD, "nine", 190)],
             say="Musk is worth about nine hundred fifty billion dollars."),
        dict(scene="art", art="rm_race", label="RONALDO CATCHING MUSK", no_pill=True,
             rows=[("YEARS NEEDED", 0, 3160, "need", "#fff", "n", ""), ("THE YEAR", 2026, 5186, "catch", GOLD, "plain", ""), ("HIS AGE", 41, 3201, "eighty", KIT, "n", "")],
             say="At three hundred million a year, Ronaldo would need about three thousand one hundred sixty years. He'd catch him in the year fifty one eighty six. Aged three thousand two hundred one."),
        dict(scene="art", art="dl_stat", label="ELON MUSK · JUNE 2026", no_pill=True, y0=520,
             lines=[("IN ONE DAY", "#fff", "single", 80), ("+$164BN", GREEN, "jumped", 180), ("= 549 YEARS", RED, "five", 110), ("OF RONALDO'S PAY", "#fff", "ronaldo", 56)],
             say="But here's the problem. In one single day this June, Musk's fortune jumped one hundred sixty four billion dollars. That's five hundred forty nine years of Ronaldo's pay. In one day."),
        dict(scene="art", art="rm_vs", headline="WHO WOULD YOU<br>RATHER BE?", buttons=True, w_btn="ronaldo", a="$300M A YEAR", c="$950BN", no_pill=True,
             say="So who would you rather be? Ronaldo, or Musk?"),
    ],
)
