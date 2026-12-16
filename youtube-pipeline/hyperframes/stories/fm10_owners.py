"""Football Money #10: the 5 richest owners in English football (ranked like most online lists: by controlling owner, PIF included).
Facts:
- #5 Shahid Khan (Fulham) $15bn (Forbes 2026). First US job washing dishes for $1.20 an hour.
- #4 Sir Jim Ratcliffe (Man Utd co-owner, ~29%) ~$17bn (Forbes Jan 2026 via secondary; Sunday Times Rich List 2026 £15.194bn). INEOS.
- #3 Stan Kroenke (Arsenal) ~$27.6bn (Forbes real-time, Oct 2026; Forbes 2026 annual list $22.2bn). Owns LA Rams, Denver Nuggets.
- #2 Sheikh Mansour (Man City) ~$30bn - ESTIMATE (widely reported; Forbes doesn't track royal wealth). Abu Dhabi royal, UAE vice president.
- #1 Saudi Public Investment Fund (Newcastle majority owner) assets over $900bn (PIF annual report 2025).
Combined ~15+17+27.6+30+900 = ~$990bn = 'almost a trillion dollars'."""
GOLD = "#e8b25a"
LBL = "RICHEST OWNERS · ENGLISH FOOTBALL"
STORY = dict(
    series="FOOTBALL MONEY #10",
    title="The 5 richest owners in English football",
    brand_late=True,
    palette=dict(bg1="#0a1230", bg2="#05070d", glow="rgba(232,178,90,.28)", ink="#fff6ea", acc=GOLD, hi="#ffd99a",
                 on_acc="#1a1208", paper="#f4f1ea", stamp="#ff3b4e", good="#35e08a", cap_hi="#ffd99a"),
    bpm=112, music_amp=0.05,
    caption_map={"a trillion dollars": "$1 trillion", "fifteen billion dollars": "$15 billion", "twenty seven billion": "$27 billion", "thirty billion": "$30 billion",
                 "a dollar twenty an hour": "$1.20 an hour", "fifteen billion": "$15 billion", "seventeen billion": "$17 billion",
                 "twenty two billion dollars": "$22 billion", "nine hundred billion dollars": "$900 billion"},
    sfx_gain={"boom": 0.6, "stamp": 0.6, "thud": 0.5, "whoosh": 0.3, "pop": 0.35, "coin": 0.5, "riser": 0.45},
    beats=[
        dict(scene="art", cut=None, art="pc_richhook", hook="5 RICHEST OWNERS<br>IN ENGLISH FOOTBALL", total=990, w_go=0.05, brand_t=99, no_pill=True,
             say="These five football owners are worth almost a trillion dollars."),
        dict(scene="art", art="pc_owner", label=LBL, rank=5, name=("SHAHID", "KHAN"), club="FFC", club_name="FULHAM", role="OWNER",
             worth=15, fact="FIRST JOB: WASHING DISHES · $1.20/HR", fact_size=36, look=dict(hair="#cfcfcf", skin="#b07a52", stache="#2a2a2a"),
             w_rank="number", w_fact="washing", w_worth="now",
             say="Number five. Shahid Khan, Fulham. His first job was washing dishes for a dollar twenty an hour. Now, fifteen billion dollars."),
        dict(scene="art", art="pc_owner", label=LBL, rank=4, name=("SIR JIM", "RATCLIFFE"), club="MUFC", club_name="MAN UNITED", role="CO-OWNER",
             worth=17, fact="CHEMICALS BILLIONAIRE · INEOS", fact_size=42, look=dict(hair="#d4d4d4"), w_rank="number", w_fact="chemicals", w_worth="around",
             say="Number four. Sir Jim Ratcliffe, Manchester United. The chemicals billionaire, worth around seventeen billion."),
        dict(scene="art", art="pc_owner", label=LBL, rank=3, name=("STAN", "KROENKE"), club="AFC", club_name="ARSENAL", role="OWNER",
             worth=27.6, fact="ALSO OWNS THE LA RAMS & DENVER NUGGETS", fact_size=34, look=dict(hair="#cfcfcf", stache="#bdbdbd"),
             w_rank="number", w_worth="around", w_fact="also",
             say="Number three. Stan Kroenke, Arsenal. Around twenty seven billion. He also owns the LA Rams and the Denver Nuggets."),
        dict(scene="art", art="pc_owner", label=LBL, rank=2, name=("SHEIKH", "MANSOUR"), club="MCFC", club_name="MAN CITY", role="OWNER",
             worth=30, fact="ESTIMATED · ABU DHABI ROYAL FAMILY", fact_size=38, look=dict(hair="#1a1a1a", skin="#b9875f", stache="#1a1a1a"),
             w_rank="number", w_fact="abu", w_worth="estimated",
             say="Number two. Sheikh Mansour, Manchester City. A member of Abu Dhabi's royal family, estimated at thirty billion."),
        dict(scene="art", art="pc_subcta", label="BEFORE NUMBER ONE…", w_btn="before", w_tap="subscribe",
             say="Before number one, hit subscribe. It's free, and it's where the football money lives."),
        dict(scene="art", art="pc_fund", label="#1 · RICHEST OWNER", club="NUFC", club_name="NEWCASTLE UNITED", stamp="NOT A PERSON", w_stamp="isn't",
             rows=[("SHEIKH MANSOUR", 30, "$30BN", "#6cabdd", "owned"), ("SAUDI PIF", 900, "$900BN+", "#2fae66", "nine")],
             say="Number one isn't even a person. Newcastle are owned by Saudi Arabia's Public Investment Fund. It's worth over nine hundred billion dollars."),
    ],
)
