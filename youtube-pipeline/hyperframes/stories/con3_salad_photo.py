"""History's Greatest Cons, part 3: the Great Salad Oil Swindle (Tino De Angelis, 1963).
Facts: borrowed against huge tanks of soybean oil in New Jersey; inspectors checked the top;
tanks were mostly water (seawater) with oil floating on top; collapsed November 1963 with losses
estimated around $150-180 million; American Express was caught up and its shares fell sharply;
Warren Buffett's partnership bought a big stake in American Express afterwards."""
STORY = dict(
    series="GREATEST CONS #3",
    three=True,
    photos=["tino_1963.jpg", "bayonne_tanks.jpg", "buffett.jpg"],
    title="History's Greatest Cons #3: The salad oil swindle",
    palette=dict(bg1="#1d3247", bg2="#050b12", glow="rgba(120,180,255,.22)", ink="#eef4fb", acc="#ff8a4c", on_acc="#2a0f02",
                 paper="#eef2f6", stamp="#e3263f", good="#36c47a", cap_hi="#ff9a62"),
    bpm=104, music_amp=0.045,
    caption_map={"nineteen sixties": "1960s", "nineteen sixty three": "1963", "a hundred and fifty million dollars": "$150 million",
                 "de angelis": "De Angelis"},
    sfx_gain={"boom": 0.55, "stamp": 0.6, "thud": 0.45, "whoosh": 0.35, "pop": 0.35, "coin": 0.5, "riser": 0.5},
    beats=[
        dict(scene="cover", cut=None, art="photo", photo="tino_1963.jpg", mode="framed", frame_w=640, frame_y=600, zoom=(1.0, 1.08), head="A scam made|of *salad oil*", sizes=[110, 110], head_y=320,
             say="This salad oil scam helped make Warren Buffett rich."),
        dict(scene="art", art="photo", photo="bayonne_tanks.jpg", pos="64% 42%", zoom=(1.45, 1.6), pan=(80, -80), chip="BAYONNE, NEW JERSEY",
             callouts=[dict(word="millions", text="BORROWED MILLIONS", kind="pill", y=1150, size=50)],
             say="In the sixties, Tino De Angelis borrowed millions against giant tanks of soybean oil."),
        dict(scene="art", art="inspector", chip="THE INSPECTION", w_oil="oil",
             say="Inspectors climbed up, checked the tanks, saw oil, and went home happy."),
        dict(scene="art", art="tank3d", chip="WHAT THEY DIDN'T SEE", w_reveal="underneath",
             callouts=[dict(word="water", text="WATER", kind="big", y=1000, size=190, color="#e8f4ff"), dict(word="layer", text="THIN LAYER OF OIL", kind="pill", y=470, size=46)],
             say="But underneath? Mostly water, with a thin layer of oil on top."),
        dict(scene="stat", art="photo", photo="tino_1963.jpg", mode="framed", frame_w=600, frame_y=420, dark=.62, zoom=(1.08, 1.0), chip="1963 · IT COLLAPSED", word="hundred", value=150, prefix="$", suffix="M", label="IN LOSSES",
             say="In nineteen sixty three it collapsed. A hundred and fifty million dollars, gone."),
        dict(scene="art", art="stock_crash", w_crash="crashed",
             say="American Express got dragged in, and its shares crashed.",
             callouts=[dict(word="crashed", text="SHARES CRASH", kind="stamp", y=1210, size=84, dt=0.2)]),
        dict(scene="art", art="photo", photo="buffett.jpg", pos="40% 30%", zoom=(1.0, 1.12), pany=(0, 40), chip="ONE INVESTOR BOUGHT BIG",
             say="One young investor bought big. Warren Buffett."),
        dict(scene="outro2", question="Would you have|spotted it?", q_word="spotted", next_word="follow", part="PART 4",
             next="Tomorrow: another con you won't believe",
             say="Would you have spotted it? Follow for part four."),
    ],
)
