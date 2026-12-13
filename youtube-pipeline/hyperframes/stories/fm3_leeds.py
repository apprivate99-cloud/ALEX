"""Football Money #3: Leeds United, from a Champions League semi-final to League One ("doing a Leeds").
Facts: Leeds reached the 2000-01 Champions League semi-final (lost to Valencia, May 2001). In 2001 the club raised a
£60m bond from Met Life, Teachers and M&G secured against future season-ticket and match-day income. Rio Ferdinand
signed from West Ham in Nov 2000 for £18m, a British record. Leeds missed Champions League qualification after 2001
and sold Ferdinand to Man United in summer 2002 for about £30m (£29.3m + later £1.5m settlement). Relegated from the
Premier League 9 May 2004; entered administration May 2007, 10-point deduction confirmed relegation to League One.
'Doing a Leeds' entered the language for over-spending chasing success and collapsing."""
NAVY, WHITE = "#1d428a", "#ffffff"
RUNGS = ["CHAMPIONS LEAGUE", "PREMIER LEAGUE", "CHAMPIONSHIP", "LEAGUE ONE"]
STORY = dict(
    series="FOOTBALL MONEY #3",
    title="Champions League semi-final to League One in 6 years",
    palette=dict(bg1="#173a7a", bg2="#020816", glow="rgba(120,160,255,.28)", ink="#f4f7ff", acc=NAVY, hi="#9fc3ff",
                 on_acc="#ffffff", paper="#f4f1ea", stamp="#ff3b4e", good="#2fd47a", cap_hi="#9fc3ff"),
    bpm=126, music_amp=0.05,
    caption_map={"two thousand and one": "2001", "two thousand and four": "2004", "two thousand and seven": "2007",
                 "sixty million pounds": "£60 million", "eighteen million": "£18 million", "thirty million": "£30 million"},
    sfx_gain={"boom": 0.6, "stamp": 0.6, "thud": 0.55, "whoosh": 0.3, "pop": 0.35, "coin": 0.45, "riser": 0.45},
    beats=[
        dict(scene="art", cut=None, art="ladder", instant=True, rungs=RUNGS, start=0, badge="?", year="2001", bad=[3],
             moves=[("third", 3, "2007")],
             say="Did you know, one football club went from a Champions League semi-final to the third tier of English football, in just six years?",
             callouts=[dict(word="did", text="DID YOU KNOW?", kind="pill", y=330, size=56),
                       dict(word="six", text="IN 6 YEARS", kind="stamp", y=1205, size=56, rot=-3)]),
        dict(scene="art", art="reveal", name="LEEDS UNITED", w_reveal="leeds", sub="CHAMPIONS LEAGUE → LEAGUE ONE",
             say="That club was Leeds United."),
        dict(scene="art", art="rewind", from_year=2026, year=2001, month="LAST 4 IN EUROPE", w_land="one",
             say="It's two thousand and one. Leeds are one of the last four teams in Europe."),
        dict(scene="art", art="tickets", seasons=["2002/03", "2003/04", "2004/05", "2005/06", "2006/07", "2007/08"],
             total="£60M", label="BORROWED AGAINST FUTURE TICKETS", w_suck="sixty",
             say="But behind the scenes, they'd borrowed sixty million pounds, against ticket sales that hadn't even happened yet."),
        dict(scene="art", art="contract", kicker="TRANSFER · NOV 2000", title="Rio Ferdinand",
             fields=[("FROM", "WEST HAM"), ("TO", "LEEDS UNITED"), ("FEE", "£18M")], hl=2, w_hl="eighteen", w_sign="record.",
             say="They spent big. Rio Ferdinand, eighteen million. A British record.",
             callouts=[dict(word="british", text="BRITISH RECORD", kind="stamp", y=1460, size=78, shake=True)]),
        dict(scene="art", art="ladder", instant=True, rungs=RUNGS, start=0, year="2001", bad=[3],
             say="But the plan only worked if Leeds kept playing in the Champions League.",
             callouts=[dict(word="kept", text="THE PLAN: STAY HERE", kind="good", y=335, size=50, rot=-2)]),
        dict(scene="art", art="ladder", instant=True, rungs=RUNGS, start=0, year="2001", bad=[3], moves=[("didn't", 1, "2002")],
             say="They didn't.",
             callouts=[dict(word="didn't", text="NO CHAMPIONS LEAGUE", kind="stamp", y=330, size=50, rot=-4, shake=True)]),
        dict(scene="art", art="shirt", name="FERDINAND", num="", c1="#f4f4f4", c2="#e6e9ef", club="LEEDS UNITED",
             chips=[("£30M", "thirty"), ("TO MAN UNITED", "manchester")],
             say="So the stars were sold. Ferdinand went to Manchester United for thirty million.",
             callouts=[dict(word="sold.", text="SOLD", kind="stamp", y=800, size=150, shake=True)]),
        dict(scene="art", art="ladder", instant=True, rungs=RUNGS, start=1, year="2002", bad=[3],
             moves=[("four.", 2, "2004"), ("league", 3, "2007")],
             say="Relegated in two thousand and four. Into administration in two thousand and seven. A ten point penalty, and down to League One.",
             callouts=[dict(word="administration", text="ADMINISTRATION", kind="stamp", y=1200, size=56, rot=-3),
                       dict(word="ten", text="−10 POINTS", kind="stamp", y=335, size=60, rot=4)]),
        dict(scene="art", art="dictionary", word="doing a Leeds", phon="/ˈduːɪŋ ə liːdz/", kind="phrase", w_def="doing",
             definition="To overspend chasing glory, then collapse.",
             say="Fans even have a name for it now. Doing a Leeds."),
        dict(scene="outro2", question="Who's doing|a Leeds now?", q_word="which", next_word="now", part="THE GLAZERS", a="CHELSEA", b="MAN UTD",
             next="How the Glazers made Man United pay for itself",
             say="So, which club is doing a Leeds right now?"),
    ],
)
