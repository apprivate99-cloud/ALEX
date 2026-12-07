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
        dict(scene="cover", cut=None, art="painting_hero", head="He fooled|*Goering*", sizes=[140, 150],
             say="Did you know a forger fooled Hermann Goering, then had to prove it to save his life?",
             callouts=[dict(word="forger", text="FAKE", kind="stamp", y=1080, size=130, shake=True)]),
        dict(scene="art", art="painter", chip="HAN VAN MEEGEREN",
             say="Han van Meegeren was a Dutch painter the art world ignored.",
             callouts=[dict(word="ignored", text="IGNORED", kind="stamp", y=1170, size=96)]),
        dict(scene="art", art="gallery", chip="FAKE VERMEERS",
             say="So he started painting fake Vermeers. Experts called them masterpieces.",
             callouts=[dict(word="masterpieces", text="MASTERPIECE ✓", kind="good", y=1180, size=84)]),
        dict(scene="stat", art="cap", chip="SOLD TO GOERING", word="one", value=1.65, decimals=2, suffix="M", label="GUILDERS", y=520,
             say="One was sold to Goering, for one point six five million guilders."),
        dict(scene="art", art="jail", chip="AFTER THE WAR",
             say="But after the war, he was arrested for selling a national treasure to the Nazis. A crime that could mean death.",
             callouts=[dict(word="treasure", text="TREASON?", kind="stamp", y=1180, size=100)]),
        dict(scene="quote", chip="HIS DEFENCE", text="It's a fake.|I *painted* it.".replace("|", "<br/>"), word="fake", size=120, y=620,
             say="His defence? It's a fake. I painted it. Nobody believed him.",
             callouts=[dict(word="nobody", text="NOBODY BELIEVED HIM", kind="pill", y=1000, size=44)]),
        dict(scene="art", art="easel_court", chip="SO HE PROVED IT", w_witness="witnesses",
             say="So he painted another one, in front of witnesses. Honestly? The most stressful art exam in history."),
        dict(scene="art", art="gavel", w_gavel="fraud",
             say="Treason became fraud, and he got just one year in prison.",
             callouts=[dict(word="treason", text="TREASON", kind="stamp", y=560, size=96, rot=-6),
                       dict(word="fraud", text="FRAUD", kind="good", y=720, size=110, rot=4),
                       dict(word="year", text="ONLY 1 YEAR", kind="big", y=880, size=150)]),
        dict(scene="outro2", question="Criminal|or hero?", q_word="hero", next_word="part", part="PART 3", a="CRIMINAL", b="HERO",
             next="The salad oil scam that helped make Warren Buffett rich",
             say="Criminal, or hero? Part three: the salad oil scam that helped make Warren Buffett rich. Follow for more."),
    ],
)
