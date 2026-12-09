"""The Money Game #1: the 1993 Grand National, 'the race that never was'.
Facts: 3 April 1993, Aintree. After a false start the recall flag failed to unfurl properly and most riders did not
see it; 30 of 39 runners set off; officials trying to stop them were taken by some riders for animal-rights protesters
(protesters had delayed the start); seven completed the course; Esha Ness (John White) finished first; the race was
declared void; bookmakers refunded around GBP 75 million in bets.
Photos are archive Grand National images (1926 press photos, Becher's Brook), not the 1993 race itself."""
STORY = dict(
    series="THE MONEY GAME #1",
    three=True,
    title="The Money Game #1: The Grand National that never happened",
    palette=dict(bg1="#13233a", bg2="#04080f", glow="rgba(230,57,70,.18)", ink="#f6f1e7", acc="#ff4d5e", on_acc="#2a0207",
                 paper="#f1ebdd", stamp="#e3263f", good="#36c47a", cap_hi="#ff6b78"),
    bpm=112, music_amp=0.045,
    caption_map={"nineteen ninety three": "1993", "seventy five million pounds": "£75 million", "esha ness": "Esha Ness"},
    sfx_gain={"boom": 0.55, "stamp": 0.6, "thud": 0.45, "whoosh": 0.35, "pop": 0.35, "coin": 0.5, "riser": 0.5},
    beats=[
        dict(scene="cover", cut=None, art="betslip", slip_y=720,
             head="A winner.|*No race.*", sizes=[150, 150], head_y=320,
             say="Did you know the Grand National once had a winner, but the race never officially happened?",
             callouts=[dict(word="never", text="VOID", kind="stamp", y=800, size=170, shake=True)]),
        dict(scene="art", art="cash_big", chip="AINTREE · 1993",
             say="It was nineteen ninety three. Millions of people had money on it.",
             callouts=[dict(word="money", text="MILLIONS BET", kind="big", y=560, size=170)]),
        dict(scene="art", art="recall_flag", chip="THE RECALL FLAG", w_flag="recall",
             say="There was a false start. But the recall flag didn't wave properly, and most of the jockeys never saw it.",
             callouts=[dict(word="never", text="NOBODY SAW IT", kind="stamp", y=1500, size=80)]),
        dict(scene="art", art="field", mode="start", chip="THEY RAN ANYWAY",
             say="Thirty horses set off anyway. Officials waved and shouted, and some riders thought they were protesters.",
             callouts=[dict(word="thirty", text="30 SET OFF", kind="big", y=420, size=170),
                       dict(word="protesters", text="\"PROTESTERS?\"", kind="pill", y=1420, size=56)]),
        dict(scene="art", art="field", mode="finish", w_first="esha", chip="THE FULL COURSE",
             say="Seven horses ran the whole course. Esha Ness crossed the line first.",
             callouts=[dict(word="seven", text="ONLY 7 FINISHED", kind="big", y=420, size=150)]),
        dict(scene="art", art="headline", np_title="THE DAILY RACING", np_head="NATIONAL", np_red="DECLARED VOID", np_date="APRIL 1993", np_y=520,
             say="Then came the news. The race was void. No winner.",
             callouts=[dict(word="winner", text="NO WINNER", kind="stamp", y=1080, size=120, shake=True)]),
        dict(scene="stat", art="cash_big", chip="THE BOOKIES", word="seventy", value=75, prefix="£", suffix="M", label="HANDED BACK",
             say="Bookmakers had to hand back around seventy five million pounds in bets."),
        dict(scene="quote", chip="STILL KNOWN AS", text="The race that|*never was*".replace("|", "<br/>"), word="race", size=120, y=640,
             say="It's still called the race that never was."),
        dict(scene="outro2", question="Would you be|gutted?", q_word="gutted", next_word="follow", part="PART 2", a="GUTTED", b="RELIEVED",
             next="Bobby Bonilla: paid $1.19M a year to do nothing",
             say="If you'd backed Esha Ness, would you be gutted? Follow for more money stories from sport."),
    ],
)
