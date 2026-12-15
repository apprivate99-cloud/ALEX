"""Football Money #9: what if Harry Kane played when the Football League began (1888)?
Facts: Football League founded 1888 (12 clubs). 1888 wages: typical ~30 shillings (£1.50) a week; 'clever players' as much as
£4 a week (1888 newspaper, via Papers Past / the1888letter / Spartacus). £1 in 1888 ~ £120-£169 today (in2013dollars), so £4 ~ £475-£675.
Kane at Bayern ~EUR 480k/week basic (Capology est.) ~ £400k. £400k/week = ~£40/min -> £675 in ~17 min ("less than twenty minutes").
1888-89 top scorer John Goodall (Preston) 21 league goals (some sources 20). Kane 61 goals for Bayern in 2025/26 all comps (73 incl. England).
Ballon d'Or first awarded 1956; Kane won the 2026 Ballon d'Or (26 Oct 2026). 'Fitter, stronger, faster' / 'unstoppable' = opinion."""
GOLD, RED9 = "#e8b25a", "#dc052d"
STORY = dict(
    series="FOOTBALL MONEY #9",
    title="What if Harry Kane played in 1888?",
    pay="£400K A WEEK", brand_late=True,
    palette=dict(bg1="#2a1c0c", bg2="#07080f", glow="rgba(201,164,106,.28)", ink="#fff6ea", acc=GOLD, hi="#ffd99a",
                 on_acc="#1a1208", paper="#f4f1ea", stamp="#ff3b4e", good="#35e08a", cap_hi="#ffd99a"),
    bpm=116, music_amp=0.05,
    caption_map={"eighteen eighty eight": "1888", "four pounds": "£4", "four hundred thousand": "£400,000", "seven hundred pounds": "£700",
                 "twenty minutes": "20 minutes", "twenty one": "21", "sixty": "60", "nineteen fifty six": "1956", "four hundred grand": "£400k"},
    sfx_gain={"boom": 0.6, "stamp": 0.6, "thud": 0.5, "whoosh": 0.3, "pop": 0.35, "coin": 0.5, "riser": 0.45},
    beats=[
        dict(scene="art", cut=None, art="pc_era", hook="What if Kane<br>played in 1888?", brand_t=99, no_pill=True,
             say="What if Harry Kane played when the Football League began?"),
        dict(scene="art", art="pc_era", no_pill=True, r_amt="£4", w_r="four", l_amt="£400,000", w_l="today", amt_size=80,
             heads=[("The best paid", "the", None)], head_size=62,
             say="In eighteen eighty eight, the best players got about four pounds a week. Today, Kane is paid around four hundred thousand."),
        dict(scene="art", art="pc_stopwatch", label="IN TODAY'S MONEY", amount="£700", w_amt="seven", secs=17 * 60, w_go="kane", no_pill=True,
             heads=[("Kane earns that in…", "kane", None)], head_size=60,
             say="That's about seven hundred pounds in today's money. Kane earns that in less than twenty minutes."),
        dict(scene="art", art="pc_mill", label="MONDAY MORNING", w_card="mill", no_pill=True,
             heads=[("He'd need a day job", "so", None)], head_size=60,
             say="So back then, he'd probably need another job, in a mill or a factory."),
        dict(scene="art", art="pc_power", label="ON THE PITCH", no_pill=True,
             chips=[("TRAINING", "training"), ("DIET", "diet"), ("SCIENCE", "sports")],
             bars=[("FITTER", "fitter"), ("STRONGER", "stronger"), ("FASTER", "faster")],
             heads=[("Unstoppable", "unstoppable", GOLD)],
             say="But on the pitch, he'd be unstoppable. Modern training, modern diet, modern sports science. He'd be fitter, stronger and faster than anyone he played against."),
        dict(scene="art", art="pc_bars2", label="THE GOALS", a=("1888-89 TOP SCORER", "21"), c=("KANE 2025/26", "60+"), w_c="last", no_pill=True,
             say="The top scorer that first season got twenty one goals. Last season, Kane scored more than sixty."),
        dict(scene="art", art="pc_trophy", label="TITLE AFTER TITLE", w_cup=0.1, no_pill=True,
             heads=[("Every record", "every", GOLD), ("Title after title", "title", GOLD)],
             say="He'd smash every record, and win title after title."),
        dict(scene="art", art="pc_ballon", label="THE BALLON D'OR", w_stamp="didn't", w_year="nineteen", no_pill=True,
             heads=[("Just one thing…", "there's", None), ("The Ballon d'Or", "ballon", GOLD)],
             say="There's just one thing he couldn't win. The Ballon d'Or. It didn't exist until nineteen fifty six."),
        dict(scene="art", art="pc_ballon", mode="won", label="2026", w_stamp="finally", no_pill=True,
             say="And this year, Kane finally won one."),
        dict(scene="art", art="pc_mudpitch", label="1888 CONDITIONS", w_ball="could", no_pill=True,
             chips=[("MUDDY PITCHES", "muddy"), ("HEAVY LEATHER BALL", "heavy"), ("BRUTAL TACKLES", "brutal")],
             heads=[("Could he hack it?", "could", GOLD)],
             say="But could a modern great really hack it? The muddy pitches, the heavy leather ball, the brutal tackles."),
        dict(scene="art", art="pc_era", btns=True, w_btn="what", no_pill=True,
             heads=[("What do you think?", "what", GOLD)], head_size=62,
             say="What do you think?"),
    ],
)
