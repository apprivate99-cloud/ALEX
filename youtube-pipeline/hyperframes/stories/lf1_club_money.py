"""Long form #1 (full: cold open + Chapters 1-6): how does a Premier League club make money?
Facts (2024/25 season):
- Deloitte Annual Review of Football Finance 2026: PL club revenue £6.8bn (+8%); broadcast £3.4bn (+2%); matchday topped £1bn
  for the first time; commercial +13%; pre-tax losses £948m; wages £4.4bn. Commercial ~£2.4bn is our remainder (6.8-3.4-1.0).
- Premier League central payments 2024/25 (via SalarySport / SI / NBC / Football365): equal share £96.9m per club
  (UK £29.8m + international £59.2m + central commercial £7.9m); merit £53.1m (1st) to £2.6m (20th);
  Liverpool: 30 live UK TV games = £24.9m facility fees; total £174.9m (96.9 + 53.1 + 24.9). Southampton (20th): £109.2m.
- 2025/26 central payments (Nairametrics, The Esk analysis, Football365): total £3,141.7m; equal share £99.6m; merit = 20 shares of
  £3.76m (1st £75.2m, 2nd £71.4m, 3rd £67.7m, 19th £7.5m, 20th £3.8m); Arsenal (champions) 33 live UK TV games = £23.3m;
  Arsenal total £198.1m (99.6 + 75.2 + 23.3). Wolves (20th) £117.2m. Deloitte's 2025/26 club accounts are not out until mid-2027.
Chapters 2-6:
- 2024/25 club accounts: Liverpool £703m, Man City £694.1m, Arsenal £691m, Man Utd £666.5m (club accounts / Deloitte Money League 2026).
  League average ~£340m = £6.8bn / 20 (derived).
- Kit deals (reported, per year): Man City-Puma ~£100m (the "£1bn" 10-year deal), Man Utd-Adidas ~£90m, Arsenal-Adidas ~£75m, Liverpool-Adidas ~£60m.
- Matchday: topped £1bn (Deloitte) = ~15% of £6.8bn. Tottenham matchday 2024/25 £126.5m (club accounts).
- Amortisation capped at 5 years by PL vote, Dec 2023 (Sky Sports / ESPN). Mudryk £88.5m over 8 years ~£11m a year.
  Chelsea 2024/25 pre-tax loss £262.4m, a Premier League record.
- Wages £4.4bn (65% of revenue); pre-tax losses £948m; net debt £3.6bn (Deloitte 2026).
- Squad Cost Ratio from 2026/27: squad costs capped at 85% of revenue (+ net player-sale profit); 115%+ = points deductions; UEFA limit 70%."""
GOLD, SKY, GREEN, RED = "#e8b25a", "#6cabdd", "#2fae66", "#e8343a"
CH1 = "CHAPTER 1 · THE TV MONEY"
CH2, CH3, CH4, CH5, CH6 = ("CHAPTER 2 · THE COMMERCIAL GAME", "CHAPTER 3 · MATCHDAY", "CHAPTER 4 · PLAYER TRADING",
                           "CHAPTER 5 · WHERE IT GOES", "CHAPTER 6 · THE NEW RULES")
STORY = dict(
    title="How does a Premier League club make money?",
    palette=dict(cap_hi="#ffd99a"),
    bpm=96, music_amp=0.035, preview_speed=1.05,
    caption_map={"almost seven billion pounds": "almost £7 billion", "three point four billion pounds": "£3.4 billion",
                 "almost a hundred million pounds": "almost £100 million", "seventy five million": "£75 million", "under four": "under £4m",
                 "twenty three million pounds": "£23 million", "two hundred million pounds": "£200 million",
                 "a hundred and seventeen million": "£117 million", "thirty three": "33",
                 "a hundred million pounds a year": "£100 million a year", "about ninety": "about £90m", "around seventy five": "around £75m", "around sixty": "around £60m",
                 "seven hundred and three million pounds": "£703 million", "a billion pounds": "£1 billion", "fifteen percent": "15%",
                 "a hundred and twenty six million pounds": "£126 million", "a hundred million": "£100 million", "five year": "5-year",
                 "twenty million": "£20 million", "eight year": "8-year", "eighty eight million": "£88 million", "eleven million": "£11 million",
                 "two hundred and sixty two million pounds": "£262 million", "four point four billion pounds": "£4.4 billion", "sixty five pence": "65p",
                 "nine hundred and forty eight million pounds": "£948 million", "three point six billion": "£3.6 billion",
                 "eighty five percent": "85%", "seventy": "70%", "a hundred and fifteen percent": "115%"},
    sfx_gain={"boom": 0.45, "stamp": 0.45, "whoosh": 0.25, "pop": 0.3, "coin": 0.4, "riser": 0.35},
    beats=[
        dict(art="lf_counter", cut=None, tag="PREMIER LEAGUE CLUBS",
             items=[("£", 6.8, 1, "BN", "A YEAR IN REVENUE", GOLD, "almost"), ("-£", 948, 0, "M", "LOST IN ONE SEASON", RED, "lost")],
             say="Premier League clubs make almost seven billion pounds a year. And in a single season, they still lost nearly a billion."),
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
        dict(art="lf_pillars", tag_ch=CH2, cards=[("shirt", "SHIRT SPONSORS", "shirt"), ("boot", "KIT DEALS", "kit"), ("globe", "GLOBAL TOURS", "stadium")],
             say="Commercial is everything that isn't TV or tickets. Shirt sponsors. Kit deals. Stadium names. Pre-season tours."),
        dict(art="lf_bars", tag_ch=CH2, title="KIT DEALS · PER YEAR (REPORTED)",
             rows=[("MCFC", 100, "~£100M", SKY, "city"), ("MUFC", 90, "~£90M", RED, "united"), ("AFC", 75, "~£75M", "#ef0107", "arsenal"), ("LFC", 60, "~£60M", "#c8102e", "liverpool")],
             subs={"MCFC": "PUMA", "MUFC": "ADIDAS", "AFC": "ADIDAS", "LFC": "ADIDAS"},
             say="Just making the kit is worth a fortune. Man City's deal with Puma is reported at around a hundred million pounds a year. "
                 "United get about ninety from Adidas. Arsenal, around seventy five. Liverpool, around sixty."),
        dict(art="lf_bars", tag_ch=CH2, title="REVENUE · 2024/25 ACCOUNTS",
             rows=[("LFC", 703, "£703M", "#c8102e", "liverpool"), ("MCFC", 694, "£694M", SKY, "city"), ("AFC", 691, "£691M", "#ef0107", "arsenal"),
                   ("MUFC", 667, "£667M", RED, "united"), ("AVERAGE CLUB", 340, "£340M", "rgba(255,255,255,.35)", "average")],
             note="SAME TV MONEY. DOUBLE THE REVENUE.", w_note="same",
             say="That's why Liverpool brought in seven hundred and three million pounds. City, Arsenal and United, all close behind. "
                 "The average Premier League club? About half that. Same TV money. Double the revenue."),
        dict(art="lf_chapter", num="CHAPTER 3", title="MATCHDAY",
             say="Chapter three. Matchday."),
        dict(art="lf_counter", tag_ch=CH3, tag="MATCHDAY · ALL 20 CLUBS",
             items=[("£", 1, 0, "BN+", "TICKETS & HOSPITALITY", GREEN, "billion"), ("", 15, 0, "%", "OF ALL REVENUE", "#fff", "fifteen")],
             say="Tickets, hospitality, food and drink. For the first time, matchday money passed a billion pounds. "
                 "But that's still only about fifteen percent of the total."),
        dict(art="lf_counter", tag_ch=CH3, tag="TOTTENHAM · MATCHDAY 2024/25", items=[("£", 126.5, 1, "M", "FROM ONE STADIUM", "#ffffff", "hundred")],
             say="A new stadium changes everything though. Tottenham's made them a hundred and twenty six million pounds on matchdays in one season."),
        dict(art="lf_chapter", num="CHAPTER 4", title="PLAYER TRADING", size=130,
             say="Chapter four. Player trading. And this is where the accounting gets clever."),
        dict(art="lf_amort", tag_ch=CH4, fee="£100M", label="NEW SIGNING", n=5, per="£20M", w_card="buy", w_go="five",
             note="ONLY £20M A YEAR ON THE BOOKS", w_note="twenty",
             say="Buy a player for a hundred million on a five year contract, and the cost is spread out. Only twenty million a year shows up in the accounts."),
        dict(art="lf_amort", tag_ch=CH4, fee="£88.5M", label="MUDRYK · 8-YEAR DEAL", col="#4f8ff7", n=8, per="£11M", per_size=54, step=.12, w_card="chelsea", w_go="eight",
             note="LOOPHOLE CLOSED · DEC 2023", w_note="league", note_col=RED,
             say="So Chelsea handed out eight year contracts. Mudryk cost eighty eight million, but only about eleven million a year on paper. "
                 "Then the league closed the loophole. Five years, maximum."),
        dict(art="lf_counter", tag_ch=CH4, tag="CHELSEA · 2024/25", items=[("-£", 262.4, 1, "M", "A PREMIER LEAGUE RECORD LOSS", RED, "lost")],
             say="And it still didn't save them. Chelsea lost two hundred and sixty two million pounds in a single year. A Premier League record."),
        dict(art="lf_chapter", num="CHAPTER 5", title="WHERE IT ALL GOES", size=120,
             say="Chapter five. Where it all goes."),
        dict(art="lf_stack", tag_ch=CH5, top="£6.8BN TOTAL REVENUE",
             segs=[("WAGES", "£4.4BN", .647, RED, "wages"), ("EVERYTHING ELSE", "£2.4BN", .353, "#5b6b8c", "everything")],
             hl=0, w_hl="sixty",
             say="The answer is wages. Four point four billion pounds. Everything else has to fit in what's left. Sixty five pence of every pound goes on pay."),
        dict(art="lf_counter", tag_ch=CH5, tag="PREMIER LEAGUE CLUBS",
             size=150, items=[("-£", 948, 0, "M", "LOST IN ONE SEASON", RED, "lost"), ("£", 3.6, 1, "BN", "NET DEBT", "#ffffff", "owe")],
             say="Add transfers on top, and clubs lost nine hundred and forty eight million pounds. They owe three point six billion. The owners cover the gap."),
        dict(art="lf_chapter", num="CHAPTER 6", title="THE NEW RULES", size=130,
             say="Chapter six. The new rules."),
        dict(art="lf_meter", tag_ch=CH6, title="SQUAD COST RATIO", sub="SQUAD SPENDING AS A SHARE OF REVENUE",
             marks=[(70, "UEFA 70%", SKY, True, "uefa"), (85, "PREMIER LEAGUE 85%", GOLD, False, "eighty"), (115, "POINTS 115%", RED, True, "hundred")],
             fills=[(85, GREEN, "spend"), (115, RED, "past")],
             say="From this season, clubs can only spend eighty five percent of their revenue on the squad. Wages, transfers, agents. "
                 "In Europe, UEFA's limit is seventy. Spend more and you're fined. Go past a hundred and fifteen percent, and you lose points."),
        dict(art="lf_pillars", cards=[("tv", "TV PAYS THE BILLS", "tv"), ("shirt", "COMMERCIAL MAKES GIANTS", "commercial"), ("cash", "WAGES EAT IT ALL", "wages")],
             hl=1, w_hl="giants", card_size=40,
             say="So that's how a Premier League club makes money. TV pays the bills. Commercial deals make the giants. And wages eat almost all of it. "
                 "Subscribe for more football money."),
    ],
)

# ---------------------------------------------------------------- extended cut (inserted lines recorded separately, spliced in)
# Facts: UK rights 2025/26-2028/29 £6.7bn, Sky 215 + TNT 52 = up to ~270 live games (Premier League, Dec 2023). Merit share £3.76m per place.
# Parachute year one ~£49m (reported; PL stopped publishing breakdown after 2018/19). Liverpool-Standard Chartered ~£60m/season (FourFourTwo),
# Man Utd-Snapdragon ~£60m (reported). Man Utd official noodle partner (Nissin). 100,000-seat new Man Utd stadium plan.
# Amortisation: academy sales ~pure profit (Mount, Gallagher). Most PL clubs' financial year ends 30 June.
# Glazers' 2005 leveraged takeover: ~£1bn+ interest since (Kieran Maguire est. £1.06bn). PSR: max £105m loss over 3 years;
# 2023/24 Everton -8 (10 cut to 6, then -2), Forest -4. Chelsea bought for £2.5bn (2022); City chairman: club worth at least £7.5bn.
CH0 = "INTRO"
_NEW = {
    "where does it all go?": [
        dict(art="lf_pillars", cards=[("tv", "THE TV DEAL", "tv"), ("cash", "THE WAGE BILL", "wage"), ("rules", "THE NEW RULES", "rules")],
             say="Over the next few minutes, we're going to follow the money. From the TV deal, to the wage bill, to the new rules that could cost clubs points.")],
    "comes from broadcasting.": [
        dict(art="lf_grid", tag_ch=CH1, amount="", banner="ONE DEAL FOR ALL 20 CLUBS", w_go="and", w_banner="sells",
             say="And clubs don't sell their own TV rights. The Premier League sells them for all twenty clubs together."),
        dict(art="lf_deal", tag_ch=CH1, parts=[("SKY", "215 LIVE GAMES", "#0072c9", "sky"), ("TNT", "52 LIVE GAMES", "#3b3b46", "tnt")],
             total="£6.7BN", total_label="UK RIGHTS · 4 SEASONS", w_total="six", note="+ OVERSEAS DEALS ON TOP", w_note="rest",
             say="In the UK, Sky and TNT are paying six point seven billion pounds for four seasons. That's up to two hundred and seventy live games a year. "
                 "And the rest of the world pays even more on top.")],
    "finish bottom, under four.": [
        dict(art="lf_counter", tag_ch=CH1, tag="MERIT MONEY", items=[("£", 3.76, 2, "M", "FOR EVERY PLACE IN THE TABLE", GOLD, "every")],
             say="Every place in the table is worth almost four million pounds. That's why a last-day win can be worth millions, even if there's nothing else to play for.")],
    "a hundred and seventeen million.": [
        dict(art="lf_parachute", tag_ch=CH1, value=49, w_go="down", w_num="parachute",
             say="And if you go down, you don't fall off a cliff straight away. Relegated clubs get parachute payments, reported at around forty nine million pounds in the first year.")],
    "pre-season tours.": [
        dict(art="lf_bars", tag_ch=CH2, title="FRONT-OF-SHIRT DEALS · PER YEAR (REPORTED)", lab_w=520,
             rows=[("LFC", 60, "~£60M", "#c8102e", "liverpool's"), ("MUFC", 60, "~£60M", RED, "manchester")],
             subs={"LFC": "STANDARD CHARTERED", "MUFC": "SNAPDRAGON"}, gap=150,
             say="Start with the front of the shirt. Liverpool's deal with Standard Chartered is reported at around sixty million pounds a season. "
                 "Manchester United's with Snapdragon, around sixty too.")],
    "liverpool, around sixty.": [
        dict(art="lf_chips", tag_ch=CH2, title="AND EVERYTHING ELSE",
             chips=[("SLEEVE SPONSOR", "sleeve"), ("TRAINING KIT", "training"), ("OFFICIAL AIRLINE", "airline"),
                    ("OFFICIAL TYRE PARTNER", "tyre"), ("OFFICIAL NOODLE PARTNER", "noodle")],
             rows=[[("SLEEVE SPONSOR", "sleeve"), ("TRAINING KIT", "training")], [("OFFICIAL AIRLINE", "airline"), ("OFFICIAL TYRE PARTNER", "tyre")],
                   [("OFFICIAL NOODLE PARTNER", "even")]], hl="OFFICIAL NOODLE PARTNER",
             say="Then there's everything else. Sleeve sponsors. Training kit. An official airline. An official tyre partner. Manchester United have even had an official noodle partner."),
        dict(art="lf_pillars", tag_ch=CH2, cards=[("globe", "USA TOURS", "america"), ("globe", "ASIA TOURS", "asia"), ("shirt", "GLOBAL SHIRT SALES", "brand")],
             hl=2, w_hl="whole", card_size=48,
             say="And the bigger your fanbase around the world, the more all of this is worth. That's why clubs tour America and Asia every summer. "
                 "A brand wants to be on the shirt the whole world is watching.")],
    "fifteen percent of the total.": [
        dict(art="lf_chips", tag_ch=CH3, title="THE REAL MONEY: HOSPITALITY", chips=[("BOXES", "boxes"), ("LOUNGES", "lounges"), ("PREMIUM SEATS", "premium")],
             say="And the real money isn't the ordinary seats. It's hospitality. Boxes, lounges, premium seats."),
        dict(art="lf_seats", tag_ch=CH3, w_left="one", w_right="several",
             say="One premium seat can bring in as much as several normal season tickets.")],
    "on matchdays in one season.": [
        dict(art="lf_chips", tag_ch=CH3, title="TOTTENHAM HOTSPUR STADIUM", chips=[("NFL", "nfl"), ("BOXING", "boxing"), ("CONCERTS", "concerts")],
             note="MONEY ON DAYS WITH NO FOOTBALL", w_note="money",
             say="It hosts NFL games, boxing and concerts, so it makes money on days with no football at all."),
        dict(art="lf_counter", tag_ch=CH3, tag="MANCHESTER UNITED · NEW STADIUM PLAN", items=[("", 100000, 0, "", "SEATS", "#ffffff", "hundred")],
             say="It's exactly why Manchester United want to build a brand new hundred thousand seat stadium."),
        dict(art="lf_statement", tag_ch=CH3, lines=[("BUT MATCHDAY HAS", "#ffffff", "matchday", 110, None), ("A CEILING", "#1a1208", "ceiling", 120, GOLD)],
             say="But matchday has a ceiling. You can only fit so many people in a ground.")],
    "five years, maximum.": [
        dict(art="lf_statement", tag_ch=CH4, lines=[("SELL A PLAYER", "#ffffff", "selling", 110, None), ("PROFIT COUNTS NOW", "#1a1208", "profit", 110, GREEN)],
             say="Selling works the other way. When you sell a player, the profit counts straight away."),
        dict(art="lf_chips", tag_ch=CH4, title="ACADEMY PLAYER · COST £0", chips=[("MASON MOUNT", "homegrown"), ("CONOR GALLAGHER", "mount")],
             note="ALMOST PURE PROFIT", w_note="almost", note_col=GREEN,
             say="And if he came through your academy, he cost you nothing, so almost the whole fee is profit. That's why Chelsea sold homegrown players like Mason Mount and Conor Gallagher."),
        dict(art="lf_calendar", tag_ch=CH4, pages=[("29", "JUNE", "THIS YEAR'S ACCOUNTS", GREEN, "✓", "june"), ("1", "JULY", "NEXT YEAR", RED, "✗", "helps")],
             say="It's also why clubs rush to sell players before the thirtieth of June. For most clubs, that's the end of the financial year. "
                 "A sale on the twenty ninth helps this year's accounts. A sale on the first of July doesn't.")],
    "goes on pay.": [
        dict(art="lf_vbars", tag_ch=CH5, groups=[("PREMIER LEAGUE", [("INCOME", 100, GREEN), ("WAGES", 65, RED)], "players"),
                                                ("RELEGATED", [("INCOME", 35, GREEN), ("WAGES", 65, RED)], "relegated")],
             note="WAGES STAY · INCOME CRASHES", w_note="crashes",
             say="And wages are the hardest cost to cut. Players are on long contracts. Get relegated, and unless there's a relegation clause, the wages stay the same while the income crashes.")],
    "three point six billion.": [
        dict(art="lf_statement", tag_ch=CH5, lines=[("OWNERS' OWN LOANS", "#ffffff", "owners", 100, None), ("OR SOMETHING WORSE", "#ffffff", "worse", 100, RED)],
             say="Some of that is owners lending their own money. But some of it is worse."),
        dict(art="lf_statement", tag_ch=CH5, lines=[("2005: GLAZERS BORROW TO BUY UNITED", "#ffffff", "glazers", 76, None),
                                                    ("THE DEBT GOES ON THE CLUB", "#ffffff", "debt", 90, RED)],
             say="When the Glazers bought Manchester United in two thousand and five, they borrowed the money and put the debt on the club."),
        dict(art="lf_counter", tag_ch=CH5, tag="MAN UTD · INTEREST PAID SINCE 2005 (EST.)", items=[("£", 1, 0, "BN", "IN INTEREST", RED, "billion")],
             say="Since then, United have paid around a billion pounds in interest. The owners cover the gap.")],
    "chapter six. the new rules.": [
        dict(art="lf_counter", tag_ch=CH6, tag="OLD RULES · PROFIT & SUSTAINABILITY", items=[("-£", 105, 0, "M", "MAX LOSS OVER 3 YEARS", RED, "lose")],
             say="Until now, clubs played by the profit and sustainability rules. Lose more than a hundred and five million pounds over three years, and you're in trouble."),
        dict(art="lf_deduct", tag_ch=CH6, items=[("EFC", "-8", "EVERTON", "eight"), ("NFFC", "-4", "NOTTM FOREST", "four")],
             say="In twenty twenty three, twenty four, Everton were docked eight points. Nottingham Forest, four.")],
    "and you lose points.": [
        dict(art="lf_statement", tag_ch=CH6, lines=[("OLD RULES: LOSSES", "#ffffff", "old", 96, None), ("NEW RULES: SPENDING VS INCOME", "#1a1208", "new", 84, GOLD)],
             say="The big change? The old rules cared about losses. The new rules care about spending compared to what you earn."),
        dict(art="lf_chapter", num="FINALLY", title="WHY OWN A CLUB?", size=130, w_go="so",
             say="So is owning a Premier League club even a good business?"),
        dict(art="lf_statement", tag_ch="WHY OWN A CLUB?", lines=[("MOST CLUBS LOSE MONEY", "#ffffff", "most", 96, None), ("BUT VALUES KEEP RISING", "#1a1208", "they're", 96, GREEN)],
             say="Most years, most clubs lose money. But owners aren't really buying profit. They're buying something that keeps going up in value."),
        dict(art="lf_counter", tag_ch="WHY OWN A CLUB?", tag="CLUB VALUES",
             items=[("£", 2.5, 1, "BN", "CHELSEA · 2022 PRICE", "#4f8ff7", "chelsea"), ("£", 7.5, 1, "BN", "MAN CITY · VALUED AT", SKY, "seven")],
             say="Chelsea were bought for two and a half billion pounds in twenty twenty two. Man City's chairman says his club is worth at least seven and a half billion.")],
}


def _extend(beats):
    out = []
    for b in beats:
        say = b["say"]
        if say.endswith("They owe three point six billion. The owners cover the gap."):
            b = dict(b, say=say.replace(" The owners cover the gap.", ""))
        out.append(b)
        low = b["say"].lower()
        for key, extra in _NEW.items():
            if low.endswith(key):
                out.extend(extra)
    return out


STORY["beats"] = _extend(STORY["beats"])
STORY["caption_map"].update({
    "six point seven billion pounds": "£6.7 billion", "two hundred and seventy": "270", "almost four million pounds": "almost £4 million",
    "forty nine million pounds": "£49 million", "sixty million pounds": "£60 million", "a hundred thousand": "100,000",
    "thirtieth of June": "30th of June", "twenty ninth": "29th", "first of July": "1st of July", "two thousand and five": "2005",
    "a billion pounds": "£1 billion", "a hundred and five million pounds": "£105 million", "twenty twenty three, twenty four": "2023-24",
    "two and a half billion pounds": "£2.5 billion", "twenty twenty two": "2022", "seven and a half billion": "£7.5 billion",
    "eight points": "8 points", "twenty clubs": "20 clubs"})
