"""History's Greatest Cons, part 1: Charles Ponzi (Boston, 1920).
Facts: promised 50% in 45 days; claimed profit from international reply coupons; paying
everyone would have needed ~160 million coupons when ~27,000 circulated; reportedly taking
in ~$250,000 a day at the peak; The Boston Post investigated; collapse Aug 1920; investors
lost around $20 million."""
STORY = dict(
    series="GREATEST CONS #1",
    title="History's Greatest Cons #1: Charles Ponzi",
    palette=dict(bg1="#0f3326", bg2="#03110c", glow="rgba(80,220,150,.25)", ink="#f4f1e6", acc="#5ee39a", on_acc="#062012",
                 paper="#f1e6cc", stamp="#e3263f", good="#36c47a", cap_hi="#6dffad"),
    bpm=100, music_amp=0.045,
    caption_map={"nineteen twenty": "1920", "fifty percent": "50%", "forty five days": "45 days",
                 "a hundred and sixty million": "160 million", "twenty seven thousand": "27,000",
                 "two hundred and fifty thousand dollars": "$250,000", "twenty million dollars": "$20 million"},
    sfx_gain={"boom": 0.55, "stamp": 0.6, "thud": 0.45, "whoosh": 0.35, "pop": 0.35, "coin": 0.5, "riser": 0.5},
    beats=[
        dict(scene="cover", cut=None, art="ponzi_hero", head="His name|means|*scam*", sizes=[130, 130, 200],
             say="Did you know one man's name became the word for a scam?",
             callouts=[dict(word="scam", text="PONZI", kind="stamp", y=1100, size=120, shake=True)]),
        dict(scene="art", art="boston_ad", w50="fifty", w45="forty",
             say="In nineteen twenty, Charles Ponzi promised Boston investors fifty percent profit, in just forty five days."),
        dict(scene="art", art="coupons", chip="HIS 'SECRET'", w_abroad="abroad", w_swap="swapped",
             say="His secret? Cheap international postal coupons, bought abroad and swapped in America."),
        dict(scene="vs", chip="BUT HERE'S THE CATCH", rows=[("hundred", "COUPONS NEEDED", "160,000,000", "ink"), ("twenty", "COUPONS THAT EXISTED", "27,000", "stamp")],
             say="But here's the catch. To pay everyone, he'd have needed about a hundred and sixty million coupons. Only around twenty seven thousand existed."),
        dict(scene="art", art="money_flow", w_new="new",
             say="So he paid old investors with new investors' money.",
             callouts=[dict(word="money", text="A PONZI SCHEME", kind="stamp", y=1200, size=80, dt=0.3)]),
        dict(scene="stat", art="cash_big", chip="AT HIS PEAK", word="two", value=250000, prefix="$", label="A DAY (REPORTEDLY)",
             say="At his peak, he was reportedly taking in two hundred and fifty thousand dollars a day."),
        dict(scene="art", art="crash_news", w_crash="collapsed",
             say="Then a newspaper started digging, and it all collapsed. Investors lost around twenty million dollars.",
             callouts=[dict(word="lost", text="$20 MILLION LOST", kind="stamp", y=1180, size=84, dt=0.2)]),
        dict(scene="outro2", question="Would you have|invested?", q_word="invested", next_word="part", part="PART 2",
             next="The forger who fooled Hermann Goering",
             say="Would you have invested? Part two: the forger who fooled Hermann Goering. Follow for more."),
    ],
)
