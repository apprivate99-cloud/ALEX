"""The Money Game #1: the 1993 Grand National, 'the race that never was'. Version 2: fast cuts (new shot every ~2 s),
full-frame racecourse illustrations with galloping horses.
Facts: 3 April 1993, Aintree. After a false start the recall flag failed to unfurl properly and most riders did not
see it; 30 of 39 runners set off; officials trying to stop them were taken by some riders for animal-rights protesters
(protesters had delayed the start); seven completed the course; Esha Ness (John White) finished first; the race was
declared void; bookmakers refunded around GBP 75 million in bets."""
STORY = dict(
    series="THE MONEY GAME #1",
    title="The Money Game #1: The Grand National that never happened",
    palette=dict(bg1="#13233a", bg2="#04080f", glow="rgba(230,57,70,.18)", ink="#f6f1e7", acc="#ff4d5e", on_acc="#2a0207",
                 paper="#f1ebdd", stamp="#e3263f", good="#36c47a", cap_hi="#7ee0ff"),
    bpm=124, music_amp=0.05,
    caption_map={"nineteen ninety three": "1993", "seventy five million pounds": "£75 million", "esha ness": "Esha Ness"},
    sfx_gain={"boom": 0.6, "stamp": 0.6, "thud": 0.45, "whoosh": 0.28, "pop": 0.35, "coin": 0.5, "riser": 0.5},
    beats=[
        # 1 ---- hook: horses already galloping at frame 0
        dict(scene="cover", cut=None, art="course", horses=7, x0=420, x1=1300, zoom=(1.12, 1.0), fence=760,
             head="A winner.|*No race.*", sizes=[160, 160], head_y=300,
             say="Did you know the Grand National once had a winner,"),
        dict(scene="art", art="course", horses=7, x0=200, x1=1300, grey=.85, zoom=(1.0, 1.15),
             say="but the race never officially happened?",
             callouts=[dict(word="never", text="VOID", kind="stamp", y=700, size=260, shake=True)]),
        # 2 ---- 1993, millions bet
        dict(scene="art", art="course", horses=0, zoom=(1.0, 1.25), pan=(0, -60),
             say="It was nineteen ninety three.",
             callouts=[dict(word="nineteen", text="1993", kind="big", y=380, size=300, color="#f6f1e7")]),
        dict(scene="art", art="betslip", slip_y=820,
             say="Millions of people had money on it.",
             callouts=[dict(word="millions", text="MILLIONS BET", kind="big", y=420, size=180, color="#7ee0ff")]),
        # 3 ---- false start, the flag
        dict(scene="art", art="course", horses=6, lanes=3, x0=380, x1=520, tape=760, tape_snap="false", stand=False, zoom=(1.25, 1.1),
             say="There was a false start.",
             callouts=[dict(word="false", text="FALSE START", kind="stamp", y=520, size=120, shake=True)]),
        dict(scene="art", art="recall_flag", chip="THE RECALL FLAG", w_flag="recall",
             say="But the recall flag didn't wave properly,"),
        dict(scene="art", art="course", horses=8, x0=-100, x1=1500, zoom=(1.0, 1.2),
             say="and most of the jockeys never saw it.",
             callouts=[dict(word="never", text="NOBODY SAW IT", kind="stamp", y=520, size=96)]),
        # 4 ---- thirty set off, officials, protesters
        dict(scene="art", art="course", horses=14, lanes=3, spread=900, x0=-200, x1=1300, fence=640, zoom=(1.05, 1.0),
             say="Thirty horses set off anyway.",
             callouts=[dict(word="thirty", text="30 SET OFF", kind="big", y=360, size=220, color="#f6f1e7")]),
        dict(scene="art", art="course", horses=5, x0=-300, x1=1200, official=700, stand=True, zoom=(1.1, 1.0),
             say="Officials waved and shouted,",
             callouts=[dict(word="shouted", text="STOP!", kind="big", y=420, size=240, color="#ff4d5e")]),
        dict(scene="art", art="course", horses=1, lanes=1, x0=330, x1=620, stand=False, zoom=(1.5, 1.6), pan=(0, -40),
             say="and some riders thought they were protesters.",
             callouts=[dict(word="protesters", text="\"PROTESTERS?\"", kind="pill", y=420, size=70)]),
        # 5 ---- seven finish, Esha Ness
        dict(scene="art", art="course", horses=7, lanes=3, x0=-100, x1=1300, fence=560, grey=0, zoom=(1.0, 1.1),
             say="Seven horses ran the whole course.",
             callouts=[dict(word="seven", text="ONLY 7 FINISHED", kind="big", y=360, size=170, color="#f6f1e7")]),
        dict(scene="art", art="course", horses=3, lanes=2, x0=-150, x1=1250, finish=800, lead=1, lead_label="ESHA NESS", lead_word="esha", zoom=(1.15, 1.0),
             say="Esha Ness crossed the line first.",
             callouts=[dict(word="first", text="1ST · 50/1", kind="good", y=480, size=110)]),
        # 6 ---- void
        dict(scene="art", art="headline", np_title="THE DAILY RACING", np_head="NATIONAL", np_red="DECLARED VOID", np_date="APRIL 1993", np_y=560,
             say="Then came the news."),
        dict(scene="art", art="course", horses=3, lanes=2, x0=500, x1=520, finish=800, grey=1, stand=True, zoom=(1.0, 1.2),
             say="The race was void. No winner.",
             callouts=[dict(word="void", text="VOID", kind="stamp", y=640, size=280, shake=True),
                       dict(word="winner", text="NO WINNER", kind="pill", y=1060, size=70)]),
        # 7 ---- the money
        dict(scene="stat", art="cash_rain", chip="THE BOOKIES", word="seventy", value=75, prefix="£", suffix="M", label="HANDED BACK", y=620,
             say="Bookmakers had to hand back around seventy five million pounds in bets."),
        # 8 ---- the race that never was: empty course
        dict(scene="art", art="course", horses=0, grey=.6, zoom=(1.2, 1.0), fence=700,
             say="It's still called the race that never was.",
             callouts=[dict(word="race", text="THE RACE THAT", kind="big", y=380, size=150, color="#f6f1e7"),
                       dict(word="never", text="NEVER WAS", kind="big", y=530, size=200, color="#ff4d5e")]),
        # 9 ---- outro
        dict(scene="outro2", question="Would you be|gutted?", q_word="gutted", next_word="follow", part="PART 2", a="GUTTED", b="RELIEVED",
             next="Bobby Bonilla: paid $1.19M a year to do nothing",
             say="If you'd backed Esha Ness, would you be gutted? Follow for more money stories from sport."),
    ],
)
