"""Football Money #7: the 5000-1 Leicester bet (v3: number hook, no lottery).
March 2016: Leicester top of the table before the Watford game (5 Mar 2016).
Facts: Leicester were 5000-1 to win the 2015/16 Premier League pre-season and were confirmed champions on 2 May 2016.
2014/15: 14th on 41 points, six points clear of the drop (Sky Sports season review; Sportskeeda). Claudio Ranieri was
sacked by Greece after a 1-0 home defeat to the Faroe Islands (Nov 2014) and appointed by Leicester on 13 July 2015.
Bookmakers (William Hill and others) offered 2,000-1 on Elvis being found alive and 500-1 on the Loch Ness monster
(Dallas News). UK Lotto jackpot odds 1 in 45,057,474. An anonymous fan's £50 bet at 5000-1 (potential £250,050) was cashed
out with Ladbrokes in March 2016, before the Watford game (ten league games left), for £72,335 -> missed £177,715 (SBC News,
ITV, Reuters). At 5000-1: William Hill took 25 bets, Ladbrokes 47, Sky Bet 75 (~150 across three bookies; Business Insider,
CBS Sports, SBC News). Leigh Herbert staked £5, cashed out £2 for £5,600 and let £3 ride for £15,000: £20,600 total."""
GOLD, BLUE, RED = "#e8b25a", "#1f4fbf", "#ff5a5f"
STORY = dict(
    series="FOOTBALL MONEY #7",
    title="The 5000-1 Leicester bet",
    pay="5000/1 ODDS", brand_late=True,
    palette=dict(bg1="#16285a", bg2="#050914", glow="rgba(31,79,191,.30)", ink="#f4f7ff", acc=GOLD, hi="#ffd99a",
                 on_acc="#1a1208", paper="#f4f1ea", stamp="#ff3b4e", good="#35e08a", cap_hi="#ffd99a"),
    bpm=122, music_amp=0.05,
    caption_map={"fifty pound": "£50", "fifty pounds": "£50", "a hundred and seventy seven thousand pounds": "£177,000",
                 "five thousand to one": "5000/1", "two thousand to one": "2000/1", "forty five million to one": "45 million to 1",
                 "two hundred and fifty thousand": "£250,000", "seventy two thousand": "£72,000", "five pounds": "£5",
                 "twenty thousand": "£20,000", "twenty fifteen": "2015", "a hundred and fifty": "150"},
    sfx_gain={"boom": 0.6, "stamp": 0.6, "thud": 0.5, "whoosh": 0.3, "pop": 0.35, "coin": 0.5, "riser": 0.45},
    beats=[
        dict(scene="art", cut=None, art="pc_number", value="£177,715", brand_t=2.0, no_pill=True, w_num=0.0, red=True, sub="WITH ONE BUTTON", w_sub="button",
             say="This man missed out on a hundred and seventy seven thousand pounds, by pressing one button."),
        dict(scene="art", art="pc_table", label="SUMMER 2015", pos=14, gap_label="+6 PTS", w_gap="six",
             heads=[("Survived", "leicester", None)],
             say="Summer twenty fifteen. Leicester had just survived relegation by six points."),
        dict(scene="art", art="pc_manager", label="THE NEW MANAGER", score=(("GREECE", "0"), ("FAROE ISLANDS", "1")), board_sub="NOVEMBER 2014",
             w_sack="sacked", heads=[("Claudio Ranieri", "then", None)],
             say="Then they hired Claudio Ranieri. A manager just sacked by Greece, after losing to the Faroe Islands."),
        dict(scene="art", art="pc_odds", label="THE ODDS",
             rows=[("LOCH NESS MONSTER", "500/1", 0.15, "#3a7d5c"), ("ELVIS FOUND ALIVE", "2000/1", "elvis", "#7a4fd0"),
                   ("LEICESTER TO WIN IT", "5000/1", "five", BLUE)],
             heads=[("Bookies' odds", 0.1, None)],
             say="The bookies made them five thousand to one to win the league. Worse odds than finding Elvis alive."),
        dict(scene="art", art="pc_cashout", label="ONE FAN", rows=[("SELECTION", "LEICESTER"), ("ODDS", "5000/1"), ("STAKE", "£50")],
             potential="£250,050", cash="£72,335", missed="£177,715", show_btn=False, show_miss=False,
             heads=[("£50 on Leicester", "one", None)],
             say="One fan put fifty pounds on them anyway."),
        dict(scene="art", art="pc_odds", label="5000/1 BACKERS",
             rows=[("WILLIAM HILL", "25 BETS", "wasn", "#16365f"), ("LADBROKES", "47 BETS", "three", "#a3121f"), ("SKY BET", "75 BETS", "bookies", "#0b4fa8")],
             total=("TOTAL", "~150"), w_total="hundred",
             heads=[("Not the only one", "and", None)],
             say="And he wasn't the only one. Just three bookies took around a hundred and fifty bets at five thousand to one."),
        dict(scene="art", art="pc_table", label="MARCH 2016", pos=1, gap_label="TOP!", w_gap="top",
             heads=[("Top of the league", "top", GOLD)],
             say="By March, Leicester were top of the league. His bet could pay two hundred and fifty thousand."),
        dict(scene="art", art="pc_cashout", label="THE OFFER", rows=[("SELECTION", "LEICESTER"), ("ODDS", "5000/1"), ("STAKE", "£50")],
             potential="£250,050", cash="£72,335", missed="£177,715", w_cash="took", show_miss=False,
             heads=[("Cash out?", "the", GOLD)],
             say="The bookies offered him seventy two thousand to cash out. He took it."),
        dict(scene="art", art="pc_trophy", label="MAY 2016", w_cup=0.15,
             heads=[("Champions", "champions", GOLD)],
             say="Two months later, Leicester were champions."),
        dict(scene="art", art="pc_number", value="£177,715", top="ONE BUTTON COST HIM", w_num="cost", red=True,
             say="That one button cost him a hundred and seventy seven thousand pounds."),
        dict(scene="art", art="pc_choose", label="YOUR CALL", w_btn="would", opts=[("CASH OUT", "#f2b705"), ("HOLD", "#18a058")], kit="blue",
             heads=[("Would you?", "would", GOLD)],
             say="Would you have cashed out?"),
    ],
)
