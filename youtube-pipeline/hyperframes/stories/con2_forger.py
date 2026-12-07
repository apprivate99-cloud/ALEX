"""History's Greatest Cons, part 2: Han van Meegeren, the Vermeer forger.
Facts: Dutch painter ignored by critics; forged 'Vermeers' praised by experts; one sold to
Hermann Goering for 1.65 million guilders; after the war arrested for collaboration (selling a
national treasure to the enemy), a crime that could carry the death penalty; to prove it was a
forgery he painted another 'Vermeer' in front of witnesses; convicted of fraud, sentenced to
one year (died before serving it)."""
STORY = dict(
    series="GREATEST CONS #2",
    title="History's Greatest Cons #2: The forger who fooled Goering",
    palette=dict(bg1="#3a2418", bg2="#0c0604", glow="rgba(255,190,120,.18)", ink="#f6efe2", acc="#56c8e0", on_acc="#04222a",
                 paper="#f1e8d6", stamp="#e3263f", good="#36c47a", cap_hi="#6fdcf2"),
    bpm=92, music_amp=0.045,
    caption_map={"one point six five million": "1.65 million", "van meegeren": "van Meegeren", "goering": "Goering"},
    sfx_gain={"boom": 0.55, "stamp": 0.6, "thud": 0.45, "whoosh": 0.35, "pop": 0.35, "coin": 0.5, "riser": 0.5},
    beats=[
        dict(scene="cover", cut=None, art="painting_hero", head="Fake it|*or die*", sizes=[170, 170],
             say="To save his life, this man had to prove he was a fraud.",
             callouts=[dict(word="fraud", text="FAKE", kind="stamp", y=1080, size=130, shake=True)]),
        dict(scene="art", art="gallery", chip="HAN VAN MEEGEREN",
             say="Han van Meegeren painted fake Vermeers, so good that Hermann Goering bought one.",
             callouts=[dict(word="goering", text="SOLD TO GOERING", kind="pill", y=1180, size=52)]),
        dict(scene="art", art="jail", chip="AFTER THE WAR",
             say="After the war, that sale got him charged with treason. The punishment could be death.",
             callouts=[dict(word="treason", text="TREASON", kind="stamp", y=1000, size=100)]),
        dict(scene="quote", chip="HIS DEFENCE", text="It's a fake.|I *painted* it.".replace("|", "<br/>"), word="fake", size=120, y=620,
             say="His defence? It's a fake. I painted it. Nobody believed him.",
             callouts=[dict(word="nobody", text="NOBODY BELIEVED HIM", kind="pill", y=1000, size=44)]),
        dict(scene="art", art="easel_court", chip="SO HE PROVED IT", w_witness="witnesses",
             say="So he painted another one, in front of witnesses. Honestly? The most stressful art exam ever."),
        dict(scene="art", art="gavel", w_gavel="fraud",
             say="Treason became fraud, and he got just one year.",
             callouts=[dict(word="treason", text="TREASON", kind="stamp", y=560, size=96, rot=-6),
                       dict(word="fraud", text="FRAUD", kind="good", y=720, size=110, rot=4),
                       dict(word="year", text="ONLY 1 YEAR", kind="big", y=880, size=150)]),
        dict(scene="outro2", question="Criminal|or hero?", q_word="hero", next_word="part", part="PART 3", a="CRIMINAL", b="HERO",
             next="The salad oil scam that helped make Warren Buffett rich",
             say="Criminal, or hero? Part three is a salad oil scam. Follow for more."),
    ],
)
