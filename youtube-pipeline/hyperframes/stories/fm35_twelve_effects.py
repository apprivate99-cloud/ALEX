"""#35: a football game goes from flat to real, one rendering effect at a time (format from a viral TikTok list video).
One continuous shot: the list builds at the top, the night match upgrades in the viewport, BEFORE/AFTER flip at the end."""
GOLD = "#e8b25a"
STORY = dict(
    series="FOOTBALL #35", title="12 effects that make a football game look real",
    brand_late=True,
    striker=dict(shirt="#c8102e", shorts="#ffffff", socks="#c8102e", num="", num_col="#fff", hair="#2a1a10", tag="#c8102e", tag_fg="#fff"),
    palette=dict(bg1="#141b33", bg2="#05070f", glow="rgba(232,178,90,.25)", ink="#fff6ea", acc=GOLD, hi="#ffd99a", on_acc="#1a1208",
                 paper="#f4f1ea", stamp="#ff3b4e", good="#35e08a", cap_hi="#ffd99a"),
    bpm=124, music_amp=0.05, tail=0.8,
    caption_map={"h d r i": "HDRI", "colour": "colour"},
    sfx_gain={"boom": 0.6, "thud": 0.5, "whoosh": 0.25, "pop": 0.3},
    beats=[
        dict(scene="art", cut=None, art="v_fx", brand_t=99, no_pill=True, z0=1.0, z1=1.0, w_cta="which",
             steps=[("Procedural noise", "proced"), ("Normal maps", "normal"), ("Roughness map", "rough"), ("Ambient occlusion", "ambient"),
                    ("HDRI sky", "sky"), ("Soft shadows", "soft"), ("Planar reflection", "reflect"), ("Subsurface scattering", "scatter"),
                    ("Particles", "rain"), ("Volumetric light", "volum"), ("Motion blur", "motion"), ("Colour grade", "colo")],
             say="Your favourite football game starts like this. Twelve tricks make it look real. Procedural noise for the grass. "
                 "Normal maps for the bumps. A roughness map, so the pitch looks wet. Ambient occlusion. An H D R I sky. Soft shadows. "
                 "Planar reflection. Subsurface scattering on the skin. Rain particles. Volumetric light. Motion blur. And a colour grade. "
                 "Which one changed it the most?"),
    ],
)
