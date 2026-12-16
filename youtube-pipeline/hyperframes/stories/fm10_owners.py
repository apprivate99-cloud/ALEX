"""Football Money #10: the 5 richest owners in English football (Forbes 2026 figures, US dollars).
Facts: Forbes 2026 billionaires list / Forbes real-time (secondary reports where noted):
- #1 Stan Kroenke (Arsenal) $22.2bn (Forbes, March 2026; Forbes sports-owners list later $27.6bn). Owns LA Rams, Denver Nuggets; wife Ann Walton (Walmart).
- #2 Sir Jim Ratcliffe (Man Utd co-owner, ~29%) ~$17.2bn (Forbes Jan 2026 via secondary; Sunday Times Rich List 2026 £15.194bn). INEOS chemicals.
- #3 Shahid Khan (Fulham) $15bn (Forbes 2026). First US job washing dishes for $1.20 an hour.
- #4 Dan Friedkin (Everton; also AS Roma) $11.4bn (Forbes 2026). Gulf States Toyota distributor.
- #5 Daniel Kretinsky (West Ham co-owner) $10.2bn (Forbes, March 2026 via CTK). Energy (EPH).
Combined 10.2+11.4+15+17.2+22.2 = $76bn.
- Not ranked: Sheikh Mansour (Man City) - royal wealth not tracked by Forbes. Newcastle: majority owned by Saudi Arabia's Public Investment
  Fund (PIF), assets 'over $900bn' (PIF annual report 2025)."""
GOLD = "#e8b25a"
LBL = "RICHEST OWNERS · ENGLISH FOOTBALL"
STORY = dict(
    series="FOOTBALL MONEY #10",
    title="The 5 richest owners in English football",
    brand_late=True,
    palette=dict(bg1="#0a1230", bg2="#05070d", glow="rgba(232,178,90,.28)", ink="#fff6ea", acc=GOLD, hi="#ffd99a",
                 on_acc="#1a1208", paper="#f4f1ea", stamp="#ff3b4e", good="#35e08a", cap_hi="#ffd99a"),
    bpm=112, music_amp=0.05,
    caption_map={"seventy five billion dollars": "$75 billion", "ten billion dollars": "$10 billion", "eleven point four billion": "$11.4 billion",
                 "a dollar twenty an hour": "$1.20 an hour", "fifteen billion": "$15 billion", "seventeen billion": "$17 billion",
                 "twenty two billion dollars": "$22 billion", "nine hundred billion": "$900 billion"},
    sfx_gain={"boom": 0.6, "stamp": 0.6, "thud": 0.5, "whoosh": 0.3, "pop": 0.35, "coin": 0.5, "riser": 0.45},
    beats=[
        dict(scene="art", cut=None, art="pc_richhook", hook="5 RICHEST OWNERS<br>IN ENGLISH FOOTBALL", total=76, w_go=0.05, brand_t=99, no_pill=True,
             say="These five football owners are worth over seventy five billion dollars."),
        dict(scene="art", art="pc_owner", label=LBL, rank=5, name=("DANIEL", "KRETINSKY"), club="WHUFC", club_name="WEST HAM", role="CO-OWNER",
             worth=10.2, fact="CZECH ENERGY TYCOON", look=dict(hair="#3a2a1e"), w_rank="number", w_worth="worth", w_fact="energy",
             say="Number five. Daniel Kretinsky, West Ham. The Czech energy tycoon is worth ten billion dollars."),
        dict(scene="art", art="pc_owner", label=LBL, rank=4, name=("DAN", "FRIEDKIN"), club="EFC", club_name="EVERTON", role="OWNER",
             worth=11.4, fact="MADE HIS MONEY SELLING TOYOTAS", fact_size=40, look=dict(hair="#b9b9b9"), w_rank="number", w_worth="eleven", w_fact="selling",
             say="Number four. Dan Friedkin, Everton. Made his fortune selling Toyotas. Eleven point four billion."),
        dict(scene="art", art="pc_owner", label=LBL, rank=3, name=("SHAHID", "KHAN"), club="FFC", club_name="FULHAM", role="OWNER",
             worth=15, fact="FIRST JOB: WASHING DISHES · $1.20/HR", fact_size=36, look=dict(hair="#cfcfcf", skin="#b07a52", stache="#2a2a2a"),
             w_rank="number", w_fact="washing", w_worth="now",
             say="Number three. Shahid Khan, Fulham. His first job was washing dishes for a dollar twenty an hour. Now, fifteen billion."),
        dict(scene="art", art="pc_owner", label=LBL, rank=2, name=("SIR JIM", "RATCLIFFE"), club="MUFC", club_name="MAN UNITED", role="CO-OWNER",
             worth=17.2, fact="CHEMICALS BILLIONAIRE · INEOS", fact_size=42, look=dict(hair="#d4d4d4"), w_rank="number", w_fact="chemicals", w_worth="around",
             say="Number two. Sir Jim Ratcliffe, Manchester United. The chemicals billionaire, worth around seventeen billion."),
        dict(scene="art", art="pc_subcta", label="BEFORE NUMBER ONE…", w_btn="before", w_tap="subscribe",
             say="Before number one, hit subscribe. It's free, and it's where the football money lives."),
        dict(scene="art", art="pc_owner", label=LBL, rank=1, name=("STAN", "KROENKE"), club="AFC", club_name="ARSENAL", role="OWNER",
             worth=22.2, fact="ALSO OWNS THE LA RAMS & DENVER NUGGETS", fact_size=34, look=dict(hair="#cfcfcf", stache="#bdbdbd"),
             w_rank="number", w_worth="over", w_fact="also",
             say="Number one. Stan Kroenke, Arsenal. Over twenty two billion dollars. He also owns the LA Rams and the Denver Nuggets."),
        dict(scene="art", art="pc_fund", label="BUT…", club="NUFC", club_name="NEWCASTLE UNITED", stamp="NOT A PERSON", w_stamp="isn't",
             rows=[("KROENKE", 22.2, "$22BN", GOLD, "worth"), ("SAUDI PIF", 900, "$900BN+", "#2fae66", "nine")],
             say="But Newcastle's owner isn't a person at all. It's a Saudi fund worth over nine hundred billion."),
    ],
)
