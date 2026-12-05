"""The man who sold the Eiffel Tower (Victor Lustig, Paris 1925).

Hooks written with the prompt: open with the viewer's problem, promise one clear result,
never mislead, re-hook mid-video (a short is under a minute, so one re-hook at ~18s).
  1. This man sold the Eiffel Tower for scrap. And the buyer never went to the police.   <- chosen
  2. Would you buy the Eiffel Tower if a government official offered it to you? One man did.
  3. The greatest con in history needed no gun and no money. Just one fake letter.
  4. How do you sell something you don't own? Ask the man who sold the Eiffel Tower.
  5. In 1925, someone bought the Eiffel Tower. Here's why he never told a soul.
Facts (hedged where the record is thin): Lustig posed as a deputy director-general of the
Ministry of Posts and Telegraphs, met scrap dealers at the Hotel de Crillon, took a bribe on
top of the payment from André Poisson, fled to Vienna, and later returned to try again.
"""
STORY = dict(
    title="The man who sold the Eiffel Tower",
    palette=dict(bg1="#16263f", bg2="#060b14", glow="rgba(91,140,255,.35)", ink="#f6efe0", acc="#ff5468", on_acc="#ffffff",
                 paper="#f3ead7", stamp="#e3263f", good="#36c47a", cap_hi="#ff6b7d"),
    bpm=96, music_amp=0.045,
    caption_map={"nineteen twenty five": "1925", "seven thousand": "7,000", "andre": "André"},
    sfx_gain={"boom": 0.55, "stamp": 0.6, "thud": 0.45, "whoosh": 0.35, "pop": 0.35, "coin": 0.5, "riser": 0.6},
    beats=[
        dict(scene="hook", cut=None, say="This man sold the Eiffel Tower for scrap. And the buyer never went to the police."),
        dict(scene="paris", say="Paris, nineteen twenty five. Con man Victor Lustig reads that the tower is rusting, and costly to repair."),
        dict(scene="lustig", say="So he poses as a government official, forges official letters, and invites six scrap dealers to a secret meeting at a luxury hotel."),
        dict(scene="pitch", say="His pitch? The city will tear the tower down, and the best bid wins seven thousand tonnes of iron."),
        dict(scene="genius", say="But here's the genius part."),
        dict(scene="bribe", say="One dealer, Andre Poisson, seems unsure. So Lustig hints that he wants a bribe."),
        dict(scene="convinced", say="Now Poisson is convinced. Who would fake asking for a bribe?"),
        dict(scene="flee", say="He pays. Lustig flees to Vienna with a suitcase of cash."),
        dict(scene="embarrassed", say="And Poisson? He's too embarrassed to tell the police."),
        dict(scene="again", say="A month later, Lustig came back, and tried to sell it again."),
        dict(scene="outro", say="Would you have fallen for it? Follow for more finance history."),
    ],
)
