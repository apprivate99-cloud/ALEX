import json, re, sys, numpy as np, soundfile as sf, subprocess
S = '/tmp/claude-0/-home-user-ALEX/3826b8a1-56af-56c1-8757-5ad0ef918d87/scratchpad'
d = json.load(open(f'{S}/promo/wt.json')); W = [re.sub(r"[^a-z0-9']", "", w.lower()) for w in d['words']]; T = d['t']
a, sr = sf.read(f'{S}/splice/lf1_full_raw.wav', dtype='float32')
if a.ndim > 1: a = a.mean(1)
env = np.convolve(np.abs(a), np.ones(int(sr * .02)) / int(sr * .02), mode='same')
def find(ph, frm=0):
    p = [re.sub(r"[^a-z0-9']", "", w.lower()) for w in ph.split()]
    for i in range(frm, len(W)):
        if W[i:i + len(p)] == p: return i
    raise SystemExit('not found: ' + ph)
def quiet(t0, t1):
    i0, i1 = int(t0 * sr), int(t1 * sr)
    if i1 <= i0: return t0
    return (i0 + int(np.argmin(env[i0:i1]))) / sr
def clip(first, last):
    i = find(first); j = find(last, i) + len(last.split()) - 1
    s = quiet(max(0, T[i] - .45), T[i] - .02) if i else 0
    e = quiet(T[j] + .25, T[j + 1] - .02) if j + 1 < len(T) else len(a) / sr
    return a[int(s * sr):int(e * sr)]
def build(name, clips):
    gap = np.zeros(int(sr * .12), np.float32)
    out = np.concatenate([np.concatenate([clip(f, l), gap]) for f, l in clips])
    raw = f'{S}/promo/{name}_raw.wav'; sf.write(raw, out, sr)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', raw, '-filter:a', 'atempo=1.15', '-ar', '44100', f'{S}/elevenlabs/{name}_115.wav'], check=True)
    print(name, round(len(out) / sr / 1.15, 2), 's')
SH = {
 'fm12_wolves': [("Even Wolves", "hundred and seventeen million."), ("And here's the surprising", "ball was kicked."), ("Then there's merit", "bottom, under four."),
                 ("Every place in the", "else to play for."), ("And every time you're picked", "twenty three million pounds."), ("Add it all up", "Premier League alone.")],
 'fm13_chelsea': [("Chelsea lost two hundred", "Premier League record."), ("Buy a player for", "shows up in the accounts."), ("So Chelsea handed", "Five years, maximum."),
                  ("Selling works the other", "counts straight away."), ("And if he came through", "Conor Gallagher."), ("It's also why clubs rush", "first of July doesn't."),
                  ("And it still didn't", "didn't save them.")],
 'fm14_noodle': [("Manchester United have even", "official noodle partner."), ("Start with the front", "around sixty too."), ("Just making the kit", "Liverpool, around sixty."),
                 ("Then there's everything else.", "official tyre partner."), ("And the bigger your fanbase", "whole world is watching."), ("That's why Liverpool brought", "Double the revenue.")],
 'fm15_glazers': [("When the Glazers bought", "debt on the club."), ("Since then, United", "pounds in interest."), ("Some of that is owners", "of it is worse.")],
}
for k in (sys.argv[1:] or SH): build(k, SH[k])
