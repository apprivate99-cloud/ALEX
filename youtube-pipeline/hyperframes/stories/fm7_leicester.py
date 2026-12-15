"""Football Money #7: the £1 Leicester bet.
Facts: Leicester were 5000-1 to win the 2015/16 Premier League at the start of the season and won it (confirmed 2 May
2016). In 2014/15 they were bottom for much of the season and survived in 14th. £1 at 5000/1 returns £5,001.
An anonymous fan's £50 bet at 5000/1 (potential £250,050) was cashed out with Ladbrokes in March 2016, before the 1-0 win
at Watford (ten league games left), for £72,335 (SBC News, ITV, Reuters via Yahoo). £250,050 - £72,335 = £177,715."""
GOLD, BLUE = "#e8b25a", "#1f4fbf"
STORY = dict(
    series="FOOTBALL MONEY #7",
    title="The £1 Leicester bet",
    pay="5000/1 ODDS", brand_late=True,
    palette=dict(bg1="#16285a", bg2="#050914", glow="rgba(31,79,191,.30)", ink="#f4f7ff", acc=GOLD, hi="#ffd99a",
                 on_acc="#1a1208", paper="#f4f1ea", stamp="#ff3b4e", good="#35e08a", cap_hi="#ffd99a"),
    bpm=122, music_amp=0.05,
    caption_map={"one pound": "£1", "five thousand to one": "5000/1", "five thousand and one pounds": "£5,001", "fifty pounds": "£50",
                 "two hundred and fifty thousand": "£250,000", "seventy two thousand": "£72,000", "one hundred and seventy thousand pounds": "£170,000",
                 "twenty fifteen": "2015"},
    sfx_gain={"boom": 0.6, "stamp": 0.6, "thud": 0.5, "whoosh": 0.3, "pop": 0.35, "coin": 0.5, "riser": 0.45},
    beats=[
        dict(scene="art", cut=None, art="pc_slip", hook="You could've bet £1 on this", date="AUG 2015", w_odds=0.1, brand_t=2.0, no_pill=True,
             rows=[("SELECTION", "LEICESTER"), ("MARKET", "WIN THE LEAGUE"), ("ODDS", "5000/1"), ("STAKE", "£1")], ret="£5,001",
             say="In August twenty fifteen, you could have bet one pound on Leicester City to win the Premier League."),
        dict(scene="art", art="pc_amount", label="THE ODDS", amount="5000/1", sub="NOBODY BELIEVED", w_num="five", no_pill=True, kit="blue",
             say="The odds? Five thousand to one."),
        dict(scene="art", art="pc_climb", label="THE SEASON BEFORE", start=20, end=14, w_go="almost", run=1.6,
             heads=[("Almost relegated", "almost", "#ff5a5f")],
             say="The season before, they almost got relegated."),
        dict(scene="art", art="pc_trophy", label="MAY 2016", w_cup="champions",
             heads=[("Champions", "champions", GOLD)],
             say="Nine months later, they were champions."),
        dict(scene="art", art="pc_payout", label="YOUR £1", rows=[("SELECTION", "LEICESTER"), ("ODDS", "5000/1"), ("STAKE", "£1")], value=5001, w_win="your",
             say="Your one pound? Five thousand and one pounds."),
        dict(scene="art", art="pc_cashout", label="ONE FAN", rows=[("SELECTION", "LEICESTER"), ("ODDS", "5000/1"), ("STAKE", "£50")],
             potential="£250,050", cash="£72,335", missed="£177,715", show_btn=False, show_miss=False,
             heads=[("A £50 bet", "one", None)],
             say="One fan bet fifty pounds. That's two hundred and fifty thousand."),
        dict(scene="art", art="pc_cashout", label="MARCH 2016", rows=[("SELECTION", "LEICESTER"), ("ODDS", "5000/1"), ("STAKE", "£50")],
             potential="£250,050", cash="£72,335", missed="£177,715", w_cash="cashed", show_miss=False,
             heads=[("10 games left", "with", GOLD)],
             say="But with ten games left, he cashed out for seventy two thousand."),
        dict(scene="art", art="pc_cashout", label="THE COST", rows=[], potential="", cash="", missed="£177,715", w_miss=0.15, show_btn=False, show_slip=False,
             say="He missed out on over one hundred and seventy thousand pounds."),
        dict(scene="art", art="pc_choose", label="YOUR CALL", w_btn="would", opts=[("CASH OUT", "#f2b705"), ("HOLD", "#18a058")], kit="blue",
             heads=[("Would you?", "would", GOLD)],
             say="Would you have cashed out?"),
    ],
)
