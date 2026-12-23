"""Football Money #26: How much does a Premier League manager make?
- Arteta ~£15m a year incl. ~£5m bonuses after the title (Football Whispers / Pulse Sports, 2026-27 estimates).
- Xabi Alonso (Chelsea) & Oliver Glasner (Forest) ~£11.5m each; Unai Emery ~£8m (same reports; estimates).
- ONS median full-time salary £39,039 -> 15,000,000 / 39,039 = 384 years.
- Chelsea paid Antonio Conte & staff £26.6m after sacking him in 2018 (Sky Sports, Chelsea accounts) - PL-era record."""
GOLD, RED, GREEN = "#f2c46b", "#ff3b4e", "#35e08a"
STORY = dict(
    series="FOOTBALL MONEY #26",
    title="How much does a Premier League manager make?",
    brand_late=True,
    theme="purple",
    palette=dict(bg1="#9d6cf2", bg2="#24125e", glow="rgba(255,255,255,.15)", ink="#fff6ea", acc=GOLD, hi="#ffd99a", on_acc="#1a1208",
                 paper="#f4f1ea", stamp=RED, good=GREEN, cap_hi="#ffd99a"),
    bpm=120, music_amp=0.05,
    caption_map={"three hundred eighty four years": "384 years", "fifteen million pounds": "£15 million", "eleven and a half": "11.5",
                 "eight million": "£8 million", "twenty six point six million pounds": "£26.6 million"},
    sfx_gain={"boom": 0.6, "stamp": 0.6, "pop": 0.35, "whoosh": 0.4, "coin": 0.45, "riser": 0.45},
    beats=[
        dict(scene="art", art="bd_years", cut=None, brand_t=99, no_pill=True, z1=1.03, w_end="years", years=384,
             say="You'd have to work three hundred eighty four years to earn what Mikel Arteta makes in one season."),
        dict(scene="art", art="bd_chart", no_pill=True, label="MANAGER PAY (EST.)", w_last="sacking", w_end="leave",
             fmt=lambda v: f"£{v:g}M",
             rows=[("ARTETA", 15, GOLD, "ARSENAL"), ("ALONSO", 11.5, "#3d7be0", "CHELSEA"), ("GLASNER", 11.5, "#e8343a", "FOREST"),
                   ("EMERY", 8, "#8fb3ff", "VILLA"), ("CONTE", 26.6, RED, "SACKED")],
             say="He's on about fifteen million pounds a year. Xabi Alonso and Oliver Glasner, around eleven and a half. Unai Emery, eight. "
                 "But the biggest payday? A sacking. Chelsea paid Antonio Conte twenty six point six million pounds to leave."),
        dict(scene="art", art="bd_rate", no_pill=True,
             steps=[("£15M", "FOR WINNING THE LEAGUE", GREEN, 0.1), ("£26.6M", "FOR GETTING SACKED", RED, "sacked")],
             say="That's more for getting sacked than Arteta got for winning the league."),
        dict(scene="art", art="bd_cta", no_pill=True, w_sub="subscribe", head="MORE FOOTBALL VIDEOS", shirt=("MANAGER", "1", "#141418", GOLD),
             say="Subscribe for more football videos."),
    ],
)
