"""Football Money #6: what if you woke up as a Premier League footballer?
Facts: average Premier League wage estimates range ~£60k-£79.5k a week (Flashscore/footballwhispers ~£60k; Capology mean
£79.5k for 2025/26, via SPORTbible). We use the conservative £60,000 a week. £60k/168 h = £357 an hour; £8,571 a day;
by the end of Friday (5 days) = £42,857 > UK median full-time pay £40,911 (ONS ASHE 2026 provisional)."""
GOLD = "#e8b25a"
STORY = dict(
    series="FOOTBALL MONEY #6",
    title="What if you woke up as a Premier League footballer?",
    pay="£60K A WEEK", brand_late=True,
    palette=dict(bg1="#232a4a", bg2="#07080f", glow="rgba(232,178,90,.28)", ink="#fff6ea", acc=GOLD, hi="#ffd99a",
                 on_acc="#1a1208", paper="#f4f1ea", stamp="#ff3b4e", good="#35e08a", cap_hi="#ffd99a"),
    bpm=120, music_amp=0.05,
    caption_map={"sixty thousand pounds": "£60,000", "three hundred and fifty pounds": "£350"},
    sfx_gain={"boom": 0.6, "stamp": 0.6, "thud": 0.5, "whoosh": 0.3, "pop": 0.35, "coin": 0.5, "riser": 0.45},
    beats=[
        dict(scene="art", cut=None, art="pc_wake", hook="You just woke up as a<br>Premier League footballer", amount="+£60,000.00",
             note_body="Weekly wages · Football Club", w_note=0.0, brand_t=2.0, no_pill=True,
             say="You just woke up as a Premier League footballer. Your phone buzzes."),
        dict(scene="art", art="pc_amount", label="PAYDAY", amount="£60,000", sub="THIS WEEK'S WAGES", w_num="sixty",
             no_pill=True,
             say="Sixty thousand pounds. That's this week's wages."),
        dict(scene="art", art="pc_sleep", label="WHILE YOU SLEEP", amount="£357", sub="EVERY HOUR", w_num="three",
             heads=[("Even asleep", "even", None)],
             say="That's about three hundred and fifty pounds every hour. Even while you sleep."),
        dict(scene="art", art="pc_week", label="THE WEEK", days=5, w_go="by", step=.32, value="£40,911", value_label="AVERAGE UK YEARLY PAY",
             heads=[("By Friday…", "by", GOLD)],
             say="By Friday, you've made more than the average UK worker earns in a whole year."),
        dict(scene="art", art="pc_choose", label="YOUR MOVE", w_btn="first", opts=[("HOUSE", "#2fd47a"), ("CAR", "#e8343a"), ("WATCH", "#5b6bd9")],
             heads=[("What first?", "what", GOLD)],
             say="So, what's the first thing you're buying?"),
    ],
)
