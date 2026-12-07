"""History's Greatest Cons, part 3: the Great Salad Oil Swindle (Tino De Angelis, 1963).
Facts: borrowed against huge tanks of soybean oil in New Jersey; inspectors checked the top;
tanks were mostly water (seawater) with oil floating on top; collapsed November 1963 with losses
estimated around $150-180 million; American Express was caught up and its shares fell sharply;
Warren Buffett's partnership bought a big stake in American Express afterwards."""
STORY = dict(
    series="GREATEST CONS #3",
    title="History's Greatest Cons #3: The salad oil swindle",
    palette=dict(bg1="#1d3247", bg2="#050b12", glow="rgba(120,180,255,.22)", ink="#eef4fb", acc="#ff8a4c", on_acc="#2a0f02",
                 paper="#eef2f6", stamp="#e3263f", good="#36c47a", cap_hi="#ff9a62"),
    bpm=104, music_amp=0.045,
    caption_map={"nineteen sixties": "1960s", "nineteen sixty three": "1963", "a hundred and fifty million dollars": "$150 million",
                 "de angelis": "De Angelis"},
    sfx_gain={"boom": 0.55, "stamp": 0.6, "thud": 0.45, "whoosh": 0.35, "pop": 0.35, "coin": 0.5, "riser": 0.5},
    beats=[
        dict(scene="cover", cut=None, art="tank_hero", head="A scam made|of *salad oil*", sizes=[124, 124],
             say="Did you know a scam made of salad oil helped make Warren Buffett rich?",
             callouts=[dict(word="buffett", text="WARREN BUFFETT", kind="pill", y=1420, size=46)]),
        dict(scene="art", art="tanks_row", chip="NEW JERSEY · 1960s", w_loan="borrowed",
             say="In the nineteen sixties, Tino De Angelis borrowed millions, using giant tanks of soybean oil as security."),
        dict(scene="art", art="inspector", chip="THE INSPECTION", w_oil="oil",
             say="Inspectors climbed up, checked the tanks, saw oil, and went home happy."),
        dict(scene="art", art="tank_cut", chip="WHAT THEY DIDN'T SEE", w_water="water", w_layer="layer",
             say="What they didn't see? Most of each tank was water, with just a layer of oil floating on top."),
        dict(scene="stat", art="cash_big", chip="1963 · IT COLLAPSED", word="hundred", value=150, prefix="$", suffix="M", label="IN LOSSES",
             say="In nineteen sixty three it collapsed, with losses of around a hundred and fifty million dollars."),
        dict(scene="art", art="stock_crash", w_crash="crashed",
             say="American Express got dragged in, and its shares crashed.",
             callouts=[dict(word="crashed", text="SHARES CRASH", kind="stamp", y=1210, size=84, dt=0.2)]),
        dict(scene="art", art="buyer", chip="ONE INVESTOR BOUGHT BIG", w_name="warren",
             say="But one young investor bought big. His name? Warren Buffett.",
             callouts=[dict(word="warren", text="WARREN BUFFETT", kind="pill", y=1240, size=56)]),
        dict(scene="outro2", question="Would you have|spotted it?", q_word="spotted", next_word="follow", part="PART 4",
             next="Tomorrow: another con you won't believe",
             say="Would you have spotted it? Follow for part four."),
    ],
)
