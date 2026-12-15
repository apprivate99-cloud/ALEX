"""Football Money #7: the 5000-1 Leicester bet.
Facts: Leicester were 5000-1 to win the 2015/16 Premier League pre-season and were confirmed champions on 2 May 2016.
2014/15: 14th on 41 points, six points clear of the drop (Sky Sports season review; Sportskeeda). Claudio Ranieri was
sacked by Greece after a 1-0 home defeat to the Faroe Islands (Nov 2014) and appointed by Leicester on 13 July 2015.
Bookmakers (William Hill and others) offered 2,000-1 on Elvis being found alive and 500-1 on the Loch Ness monster
(Dallas News). UK Lotto jackpot odds 1 in 45,057,474. An anonymous fan's £50 bet at 5000-1 (potential £250,050) was cashed
out with Ladbrokes in March 2016, before the Watford game (ten league games left), for £72,335 -> missed £177,715 (SBC News,
ITV, Reuters). Leigh Herbert staked £5, cashed out £2 for £5,600 and let £3 ride for £15,000: £20,600 total."""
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
                 "twenty thousand": "£20,000", "twenty fifteen": "2015"},
    sfx_gain={"boom": 0.6, "stamp": 0.6, "thud": 0.5, "whoosh": 0.3, "pop": 0.35, "coin": 0.5, "riser": 0.45},
    beats=[
        dict(scene="art", cut=None, art="pc_missed", hook="ONE £50 BET", missed="£177,715", took="£72,335", brand_t=2.0, no_pill=True,
             rows=[("SELECTION", "LEICESTER"), ("ODDS", "5000/1"), ("STAKE", "£50")],
             say="One man cashed out a fifty pound bet, and missed out on a hundred and seventy seven thousand pounds."),
        dict(scene="art", art="pc_table", label="2014/15", pos=14, gap_label="+6 PTS", w_gap="six",
             heads=[("14th", "fourteenth", None)],
             say="The season before, Leicester finished fourteenth. Just six points above relegation."),
        dict(scene="art", art="pc_manager", label="THE NEW MANAGER", score=(("GREECE", "0"), ("FAROE ISLANDS", "1")), board_sub="NOVEMBER 2014",
             w_sack="sacked", heads=[("Claudio Ranieri", "then", None)],
             say="Then they hired Claudio Ranieri. Greece had just sacked him after losing to the Faroe Islands."),
        dict(scene="art", art="pc_odds", label="THE ODDS",
             rows=[("LOCH NESS MONSTER", "500/1", 0.15, "#3a7d5c"), ("ELVIS FOUND ALIVE", "2000/1", "elvis", "#7a4fd0"),
                   ("LEICESTER CHAMPIONS", "5000/1", "leicester", BLUE)],
             heads=[("Bookies' odds", 0.1, None)],
             say="The bookies gave better odds on finding Elvis alive. Leicester were five thousand to one."),
        dict(scene="art", art="pc_amount", label="THE LOTTERY", amount="45M/1", sub="9,000× LONGER ODDS", w_num="forty", no_pill=True, kit="blue",
             say="The lottery jackpot? Forty five million to one."),
        dict(scene="art", art="pc_trophy", label="MAY 2016", w_cup=0.15,
             heads=[("Champions", "champions", GOLD)],
             say="Nine months later, Leicester were champions."),
        dict(scene="art", art="pc_cashout", label="THE £50 BET", rows=[("SELECTION", "LEICESTER"), ("ODDS", "5000/1"), ("STAKE", "£50")],
             potential="£250,050", cash="£72,335", missed="£177,715", show_btn=False, show_miss=False,
             heads=[("Would've paid", "would", None)],
             say="That fan's bet would have paid two hundred and fifty thousand."),
        dict(scene="art", art="pc_cashout", label="MARCH 2016", rows=[("SELECTION", "LEICESTER"), ("ODDS", "5000/1"), ("STAKE", "£50")],
             potential="£250,050", cash="£72,335", missed="£177,715", w_cash="cashed", show_miss=False,
             heads=[("10 games left", "ten", GOLD)],
             say="But with ten games left, he cashed out for seventy two thousand."),
        dict(scene="art", art="pc_payout", label="ANOTHER FAN", rows=[("STAKE", "£5"), ("CASHED OUT £2", "£5,600"), ("LET £3 RIDE", "£15,000")],
             value=20600, w_win="still",
             say="Another fan put five pounds on, cashed out two, and still walked away with over twenty thousand."),
        dict(scene="art", art="pc_choose", label="YOUR CALL", w_btn="would", opts=[("CASH OUT", "#f2b705"), ("HOLD", "#18a058")], kit="blue",
             heads=[("Would you?", "would", GOLD)],
             say="Would you have cashed out?"),
    ],
)
