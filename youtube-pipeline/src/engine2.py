"""Shorts renderer v2: full-frame scenes, transitions, shake, SFX, word-highlight captions."""
import math, os, subprocess, numpy as np, soundfile as sf
from PIL import Image, ImageDraw, ImageFilter
from engine import tts, tts_scene, split_sentences, word_times, check_words, font, ease, clamp, W, H, FPS, SR

def eio(x): x = clamp(x); return x * x * (3 - 2 * x)
def back(x, k=1.70158): x = clamp(x) - 1; return 1 + x * x * ((k + 1) * x + k)
def tc(d, y, s, f, fill, stroke=0, sf_=None, x=None):
    w = d.textlength(s, font=f); d.text(((W - w) / 2 if x is None else x - w / 2, y), s, font=f, fill=fill, stroke_width=stroke, stroke_fill=sf_)

# ---------- sound effects ----------
def _t(d): return np.arange(int(d * SR)) / SR
def sfx(name):
    rng = np.random.default_rng(len(name))
    if name == "whoosh":
        t = _t(0.45); n = rng.normal(0, 1, len(t)); out = np.zeros_like(n); a = 0
        cut = np.linspace(0.02, 0.35, len(t)) * np.sin(np.pi * t / 0.45)
        for i in range(len(n)): a += cut[i] * (n[i] - a); out[i] = a
        return out * np.sin(np.pi * t / 0.45) ** 2 * 0.9
    if name == "pop":
        t = _t(0.16); f = 700 * np.exp(-t * 18) + 180; return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 28) * 0.8
    if name == "coin":
        t = _t(0.5); return sum(np.sin(2 * np.pi * f * t) * np.exp(-t * k) for f, k in [(2637, 9), (3951, 12), (5274, 16)]) * 0.18
    if name == "boom":
        t = _t(1.4); f = 70 * np.exp(-t * 2) + 32
        return (np.sin(2 * np.pi * np.cumsum(f) / SR) * 1.0 + rng.normal(0, 0.25, len(t)) * np.exp(-t * 8)) * np.exp(-t * 2.6) * 0.9
    if name == "thud":
        t = _t(0.35); f = 140 * np.exp(-t * 14) + 50; return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 12) * 0.9
    if name == "ding":
        t = _t(0.9); return (np.sin(2 * np.pi * 1318 * t) + 0.5 * np.sin(2 * np.pi * 1976 * t)) * np.exp(-t * 5) * 0.22
    if name == "tick":
        t = _t(0.05); return np.sin(2 * np.pi * 1900 * t) * np.exp(-t * 90) * 0.3
    if name == "riser":
        t = _t(1.2); f = 200 + 900 * (t / 1.2) ** 2
        return np.sin(2 * np.pi * np.cumsum(f) / SR) * (t / 1.2) ** 2 * 0.12 + rng.normal(0, 0.05, len(t)) * (t / 1.2) ** 3
    if name == "stamp":
        return np.concatenate([sfx("thud") * 1.1, np.zeros(10)])
    raise KeyError(name)

def music(dur, bpm, chords, amp, drops=()):
    t = _t(dur); out = np.zeros_like(t); beat = 60 / bpm
    nbeats = int(dur / beat) + 1
    for b in range(nbeats):
        ch = chords[(b // 8) % len(chords)]; st = int(b * beat * SR)
        lt = _t(beat * 1.6); f = ch[b % len(ch)] * 2
        note = (np.sin(2 * np.pi * f * lt) + 0.25 * np.sin(4 * np.pi * f * lt)) * np.exp(-lt * 5)
        seg = out[st: st + len(note)]; seg += note[: len(seg)] * 0.55
        if b % 8 == 0:  # pad
            pl = _t(beat * 8.5); pad = sum(np.sin(2 * np.pi * fr * pl) for fr in ch) / len(ch)
            pad *= np.minimum(pl / 0.6, 1) * np.clip((beat * 8.5 - pl) / 0.6, 0, 1)
            s2 = out[st: st + len(pad)]; s2 += pad[: len(s2)] * 0.5
        if b % 2 == 0:  # soft kick for momentum
            kl = _t(0.18); k = np.sin(2 * np.pi * np.cumsum(90 * np.exp(-kl * 20) + 45) / SR) * np.exp(-kl * 22)
            s3 = out[st: st + len(k)]; s3 += k[: len(s3)] * 0.5
    env = np.ones_like(t)
    for a, b in drops:  # silence the music for impact moments
        env *= 1 - np.clip(np.minimum((t - a) / 0.05, (b - t) / 0.4), 0, 1)
    fade = np.minimum(np.minimum(t / 0.8, 1), np.clip((dur - t) / 1.5, 0, 1))
    return (out * env * fade * amp).astype(np.float32)

# ---------- captions show digits, the voice says words ----------
CAP_MAP = [
    ("nineteen forty four", "1944"), ("nineteen twenty three", "1923"), ("nineteen ninety four", "1994"), ("two thousand and eight", "2008"),
    ("nineteen forty six", "1946"), ("nineteen sixty two", "1962"), ("nineteen seventy six", "1976"), ("nineteen eighty seven", "1987"),
    ("two thousand and one", "2001"), ("twenty twenty", "2020"), ("twenty ten", "2010"), ("Blockbuster, two thousand", "Blockbuster, 2000"),
    ("crash, two thousand", "crash, 2000"), ("every four days", "every 4 days"), ("every thirty four hours", "every 34 hours"),
    ("five hundred billion dinar", "500 billion dinar"), ("one hundred trillion dollar", "100 trillion dollar"), ("every fifteen hours", "every 15 hours"),
    ("one hundred quintillion", "100 quintillion"), ("twenty zeros", "20 zeros"), ("nearly two billion euros", "nearly €2 billion"),
    ("four and a half billion dollars", "$4.5 billion"), ("eight billion dollars", "$8 billion"), ("twenty five years in prison", "25 years in prison"),
    ("seventy four billion dollars", "$74 billion"), ("sixty five billion dollars", "$65 billion"), ("one hundred and fifty years", "150 years"),
    ("ten thousand bitcoins", "10,000 bitcoins"), ("over a billion dollars", "over $1 billion"), ("eight thousand bitcoins", "8,000 bitcoins"),
    ("fifty million dollars", "$50 million"), ("ten percent", "10%"), ("Twelve days", "12 days"), ("eight hundred dollars", "$800"),
    ("more than twenty two percent", "more than 22%"), ("almost eighty percent", "almost 80%"), ("fifteen years", "15 years"),
    ("a turkey cost a hundred", "a turkey cost 100"), ("cost one bean", "cost 1 bean"), ("two cans", "2 cans"),
    ("a turkey cost a hundred beans", "a turkey cost 100 beans"), ("two cans of fish", "2 cans of fish"), ("only number three", "only number 3"), ("only number four", "only number 4"), ("about a hundred beans", "about 100 beans"), ("bitcoins later worth over seven hundred million pounds", "bitcoins later worth over £700 million"), ("In two thousand, it", "In 2000, it"), ("nearly two billion euros in the bank", "nearly €2 billion in the bank"), ("got twenty five years", "got 25 years"), ("Number five", "Number 5"), ("Number four", "Number 4"), ("Number three", "Number 3"), ("Number two", "Number 2"), ("number one", "number 1"),
("over seven hundred million pounds", "over £700 million"), ("around thirty billion dollars", "around $30 billion"), ("over five hundred billion dollars", "over $500 billion"), ("one hundred and eight dollars", "$108"), ("A thousand dollars", "$1,000"), ("almost thirteen percent", "almost 13%"),
    ("another twelve", "another 12%"), ("October twenty fourth", "October 24"), ("two thousand six hundred years", "2,600 years"), ("Around two hundred", "Around 200"), ("three hundred and eighty one", "381"), ("seventeen twenty nine", "1729"),
    ("sixteen ninety four", "1694"), ("nineteen twenty nine", "1929"), ("nineteen thirty two", "1932"), ("nineteen fifty four", "1954"),
    ("October twenty ninth", "October 29"), ("October fifteenth", "October 15"), ("September third", "September 3"),
    ("almost ninety percent", "almost 90%"), ("five hundred livres", "500 livres"), ("around ten thousand", "around 10,000"),
    ("five thousand years", "5,000 years"), ("a thousand years", "1,000 years"), ("twenty five years", "25 years"),
    ("sixteen million", "16 million"), ("ten twenty four", "1024"), ("forty one", "41"), ("a hundred and thirty thousand euros", "€130,000"), ("over two million dollars", "over $2 million"),
    ("ten thousand guilders", "10,000 guilders"), ("three hundred guilders", "300 guilders"), ("thirty seven people", "37 people"),
    ("more than thirty years", "more than 30 years"), ("sixteen thirty seven", "1637"), ("sixteen thirty six", "1636"),
    ("nineteen fourteen", "1914"), ("nineteen twenty three", "1923"), ("seventeen twenty", "1720"),
    ("four point two trillion", "4.2 trillion"), ("four point two", "4.2"), ("one trillion", "1 trillion"),
    ("twenty thousand pounds", "£20,000"), ("a thousand pounds", "£1,000"), ("one American dollar", "$1"), ("one US dollar", "$1"), ("World War One", "WW1")]
def cap_text(s):
    for a, b in CAP_MAP: s = s.replace(a, b).replace(a[0].upper() + a[1:], b)
    return s


def cap_word_times(x, si, cap_words):
    """Start time (within the scene) of each caption word of sentence si, from measured speech timing.
    With cap_words=None, returns the start of sentence si."""
    import difflib, re
    sc = x["sc"]
    if "_wt" not in sc:   # measure once per scene
        spoken = sc["say"].split()
        sc["_wt"] = (spoken, word_times(x["audio"], spoken))
    spoken, times = sc["_wt"]
    sents = split_sentences(sc["say"]); off = sum(len(z.split()) for z in sents[:si])
    sw, st = spoken[off: off + len(sents[si].split())], times[off: off + len(sents[si].split())]
    if cap_words is None: return st[0]
    norm = lambda w: re.sub(r"[^a-z0-9]", "", w.lower())
    m = difflib.SequenceMatcher(a=[norm(w) for w in cap_words], b=[norm(w) for w in sw], autojunk=False)
    out = [None] * len(cap_words); last_b = -1
    for blk in m.get_matching_blocks():
        for k in range(blk.size): out[blk.a + k] = st[blk.b + k]
    # caption-only tokens (e.g. "1929" for "nineteen twenty nine") start where the next unmatched spoken word starts
    bi = 0
    for i in range(len(out)):
        if out[i] is not None:
            bi = st.index(out[i]) + 1 if out[i] in st else bi
        else:
            out[i] = st[min(bi, len(st) - 1)]
            bi += 1
    for i in range(1, len(out)): out[i] = max(out[i], out[i - 1])
    return out


def music_track(path, n, voice, amp, drops=()):
    """Load a real music file (mp3/wav/...), loop it to length, fade in/out, and duck it under the voice."""
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", path, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    m = np.frombuffer(raw, np.float32).copy()
    m /= (np.abs(m).max() + 1e-6)
    if len(m) < n: m = np.tile(m, n // len(m) + 1)
    m = m[:n]
    t = np.arange(n) / SR; dur = n / SR
    m *= np.minimum(np.minimum(t / 1.5, 1), np.clip((dur - t) / 2.5, 0, 1))
    # ducking: music drops to ~35% while the narrator is speaking, with smooth attack/release
    env = np.convolve(np.abs(voice[:n]), np.ones(2400) / 2400, "same")
    speaking = (env > 0.01).astype(np.float32)
    k = np.exp(-np.arange(int(0.25 * SR)) / (0.08 * SR)); k /= k.sum()
    speaking = np.clip(np.convolve(speaking, k, "same") * 1.6, 0, 1)
    gain = 1.0 - 0.65 * speaking
    for a_, b_ in drops:  # silence for impact moments
        gain *= 1 - np.clip(np.minimum((t - a_) / 0.05, (b_ - t) / 0.4), 0, 1)
    return (m * gain * amp).astype(np.float32)

# ---------- render ----------
def word_at(sc, word, default):
    """Scene-relative time the given word is first spoken, from the measured word timings (or default)."""
    import re
    if "_wt" not in sc: return default
    norm = lambda w: re.sub(r"[^a-z0-9']", "", w.lower())
    for w, t in zip(*sc["_wt"]):
        if norm(w) == norm(word): return t
    return default


def safe_compose(img, bimg, safe):
    """Full-bleed version of the safe area: the scene's own background fills the whole screen at full size,
    and only the content (text, pictures, captions) is shrunk and centred. Content = whatever differs from the background."""
    from PIL import ImageChops
    s, x, y = safe; fw, fh = int(W * s), int(H * s)
    mask = ImageChops.difference(img, bimg).convert("L").point(lambda v: min(255, v * 64))
    out = bimg.copy(); out.paste(img.resize((fw, fh), Image.LANCZOS), (x, y), mask.resize((fw, fh), Image.LANCZOS))
    return out


def _transition(img, prev, tr, e):
    if tr == "whip":
        c = Image.new("RGB", (W, H)); c.paste(prev, (int(-W * e), 0)); c.paste(img, (int(W * (1 - e)), 0)); return c
    if tr == "zoom":
        s = 1 + 0.25 * (1 - e); z = img.resize((int(W * s), int(H * s)), Image.BILINEAR)
        z = z.crop(((z.width - W) // 2, (z.height - H) // 2, (z.width - W) // 2 + W, (z.height - H) // 2 + H))
        return Image.blend(prev, z, e)
    if tr == "flash": return Image.blend(Image.new("RGB", (W, H), (255, 250, 240)), img, e)
    if tr == "drop":
        c = prev.copy(); c.paste(img, (0, int(-H * (1 - e)))); return c
    return img


def safe_frame(img, safe):
    """Shrink the finished frame into the area that YouTube Shorts / TikTok buttons don't cover.
    safe = (scale, x, y). The border is filled with a soft, darkened blur of the frame itself."""
    s, x, y = safe; fw, fh = int(W * s), int(H * s)
    back = img.resize((W // 60, H // 60), Image.BILINEAR).filter(ImageFilter.GaussianBlur(2)).resize((W, H), Image.BICUBIC)
    back = Image.blend(back, Image.new("RGB", (W, H), (0, 0, 0)), 0.18)
    fg = img.resize((fw, fh), Image.LANCZOS)
    m = _safe_mask(fw, fh)
    back.paste(fg, (x, y), m)
    return back


_MASKS = {}
def _safe_mask(fw, fh):
    """Feathered edge so the shrunken frame melts into the blurred border (no visible frame line)."""
    if (fw, fh) not in _MASKS:
        f = 28; m = Image.new("L", (fw, fh), 0); ImageDraw.Draw(m).rectangle((f, f, fw - f, fh - f), fill=255)
        _MASKS[(fw, fh)] = m.filter(ImageFilter.GaussianBlur(f / 2))
    return _MASKS[(fw, fh)]


SAFE_DEFAULT = (0.83, (1080 - int(1080 * 0.83)) // 2, (1920 - int(1920 * 0.83)) // 2)   # leaves room for the top icons, the right-hand buttons and the bottom title/handle


def render(spec, out_path):
    if not spec.get("narration"): check_words([sc["say"] for sc in spec["scenes"]])  # a recorded voice says the words itself
    gapd = spec.get("gap", 0.22)
    timeline, t0 = [], spec.get("lead", 0.25)
    if spec.get("narration"):
        # A supplied recording (e.g. ElevenLabs): cut it at the start of each scene's first word.
        import soundfile as _sf
        rec, rsr = _sf.read(spec["narration"], dtype="float32")
        if rec.ndim > 1: rec = rec.mean(1)
        if rsr != SR: rec = np.interp(np.linspace(0, len(rec) - 1, int(len(rec) * SR / rsr)), np.arange(len(rec)), rec).astype(np.float32)
        if spec.get("trim_silence"):   # loops: no dead air before the first word or after the last one
            env = np.convolve(np.abs(rec), np.ones(240) / 240, mode="same"); on = np.where(env > 10 ** (-38 / 20) * np.abs(rec).max())[0]
            if len(on): rec = rec[max(on[0] - int(0.02 * SR), 0): on[-1] + int(0.06 * SR)]
        words, first = [], []
        for sc in spec["scenes"]:
            first.append(len(words)); words += sc["say"].split()
        wt = word_times(rec, words)
        cuts = [0] + [max(int((wt[i] - 0.08) * SR), 0) for i in first[1:]] + [len(rec)]
        for k, sc in enumerate(spec["scenes"]):
            a0, a1 = cuts[k], max(cuts[k + 1], cuts[k] + 1)
            seg = rec[a0:a1]; base = a0 / SR
            nw = len(sc["say"].split()); sc["_wt"] = (sc["say"].split(), [max(t - base, 0) for t in wt[first[k]: first[k] + nw]])
            sc["_spans"] = [(0, len(seg) / SR)] * len(split_sentences(sc["say"]))
            timeline.append(dict(st=t0, dur=len(seg) / SR, sc=sc, audio=seg)); t0 += len(seg) / SR
    for sc in ([] if spec.get("narration") else spec["scenes"]):
        if spec.get("one_take"):
            a, spans = tts_scene(sc["say"], spec["voice"], spec.get("speed", 1.08), breath=spec.get("breath", 0.14))
        else:
            a = tts(sc["say"], spec["voice"], spec.get("speed", 1.0)); spans = None
        dur = len(a) / SR; sc["_spans"] = spans
        timeline.append(dict(st=t0, dur=dur, sc=sc, audio=a)); t0 += dur + sc.get("gap", gapd)
    total = t0 + spec.get("tail", 0.8)
    n = int(total * SR) + SR
    voice = np.zeros(n, np.float32)
    for x in timeline: s = int(x["st"] * SR); voice[s: s + len(x["audio"])] += x["audio"]
    voice = voice / (np.abs(voice).max() + 1e-6) * 0.92
    fx = np.zeros(n, np.float32); drops = []
    for i, x in enumerate(timeline):
        evs = list(x["sc"].get("sfx", []))
        if i > 0 and x["sc"].get("tr", "whip") not in (None, "none"): evs.append((-0.12, "whoosh"))
        for off, name in evs:
            if isinstance(off, str) and off.startswith("WORD:"):   # "WORD:only" = when that word is spoken (recorded voice)
                off = word_at(x["sc"], off[5:], x["dur"] * 0.7)
            elif isinstance(off, str): off = x["dur"] - float(off[4:])  # "END-1.0" = 1s before scene end
            s = max(int((x["st"] + off) * SR), 0); clip = sfx(name).astype(np.float32); fx[s: s + len(clip)] += clip[: n - s]
        for a, b in x["sc"].get("drop", []): drops.append((x["st"] + a, x["st"] + b))
    if spec.get("music_file"):
        mus = music_track(spec["music_file"], n, voice, spec.get("music_amp", 0.16), drops)
    else:
        mus = music(n / SR, spec.get("bpm", 100), spec["chords"], spec.get("music_amp", 0.05), drops)
    mus = np.pad(mus, (0, max(0, n - len(mus))))[:n]  # guard float rounding
    mix = (0 if spec.get("no_voice") else voice) + fx * 0.55 + mus
    wav = out_path + ".wav"; sf.write(wav, np.clip(mix, -1, 1), SR)

    caps = []
    for x in timeline:
        spans = x["sc"].get("_spans")
        if spans:   # one caption group never crosses a full stop; timed to the real sentence audio
            sents = split_sentences(x["sc"]["say"])
            for si, (sent, (s0, s1)) in enumerate(zip(sents, spans)):
                words = cap_text(sent).split()
                if not words: continue
                # phrase groups: break at commas first, then into balanced chunks of up to 3 words
                clauses, cur = [], []
                for wi, w in enumerate(words):
                    cur.append(w)
                    nxt_w = words[wi + 1] if wi + 1 < len(words) else ""
                    is_date = w[:-1].isdigit() and nxt_w[:1].isdigit()   # keep "3, 1929" together
                    if w.endswith((",", ";", ":")) and not is_date: clauses.append(cur); cur = []
                if cur: clauses.append(cur)
                merged = []
                for c in clauses:
                    if merged and (len(c) == 1 or len(merged[-1]) == 1) and len(merged[-1]) + len(c) <= 4: merged[-1] = merged[-1] + c
                    else: merged.append(c)
                sizes = []
                for c in merged:
                    if len(c) <= 4 and sum(len(w) for w in c) <= 19: sizes.append(len(c)); continue   # short phrase: keep whole
                    n = max(1, -(-len(c) // 3)); sizes += [len(c) // n + (1 if k < len(c) % n else 0) for k in range(n)]
                wt = [(x["st"] + tm, w) for tm, w in zip(cap_word_times(x, si, words), words)]
                nxt = (x["st"] + cap_word_times(x, si + 1, None)) if si + 1 < len(spans) else x["st"] + x["dur"] + 0.15
                i = 0
                for sz in sizes:
                    ch = wt[i:i + sz]; end = wt[i + sz][0] if i + sz < len(wt) else nxt
                    caps.append((ch[0][0], end, ch)); i += sz
            continue
        words = cap_text(x["sc"]["say"]).split(); w8 = [len(w) + 3 for w in words]; tot = sum(w8); acc = 0; wt = []
        for w, k in zip(words, w8): wt.append((x["st"] + x["dur"] * acc / tot, w)); acc += k
        step = 3
        for i in range(0, len(wt), step):
            ch = wt[i:i + step]; end = wt[i + step][0] if i + step < len(wt) else x["st"] + x["dur"] + 0.15
            caps.append((ch[0][0], end, ch))
    th = spec["theme"]
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
        "-r", str(FPS), "-i", "-", "-i", wav, "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out_path], stdin=subprocess.PIPE)
    prev_last, cur_idx = None, -1; nframes = int(total * FPS); TR = 0.32
    safe = spec.get("safe", SAFE_DEFAULT)
    full_bleed = bool(safe) and spec.get("full_bleed", True) and all(x["sc"].get("bg") for x in timeline)
    prev_bg = last_bg = None
    for fi in range(nframes):
        t = fi / FPS
        idx = max([i for i, x in enumerate(timeline) if x["st"] - 0.12 <= t] or [0])
        if idx != cur_idx:
            if cur_idx >= 0: prev_last = last_frame; prev_bg = last_bg
            cur_idx = idx
        x = timeline[idx]; sc = x["sc"]; lt = t - x["st"]
        img = sc["draw"](lt, x["dur"], t).convert("RGB")
        bimg = sc["bg"](lt, x["dur"], t).convert("RGB") if full_bleed else None
        for (a, dd, amp) in sc.get("shake", []):
            if a <= lt < a + dd:
                k = amp * (1 - (lt - a) / dd); rng = np.random.default_rng(fi)
                sh = (int(rng.integers(-k, k + 1)), int(rng.integers(-k, k + 1)))
                img = Image.fromarray(np.roll(np.asarray(img), sh, (0, 1)))
                if bimg is not None: bimg = Image.fromarray(np.roll(np.asarray(bimg), sh, (0, 1)))
        last_frame = img.copy(); last_bg = bimg.copy() if bimg is not None else None
        tr = sc.get("tr", "whip"); p = (lt + 0.12) / TR
        if idx > 0 and prev_last is not None and tr not in (None, "none") and p < 1:
            e = eio(p); img = _transition(img, prev_last, tr, e)
            if bimg is not None and prev_bg is not None: bimg = _transition(bimg, prev_bg, tr, e)
        d = ImageDraw.Draw(img, "RGBA")
        th["chrome"](d, t, total)
        for cs, ce, ch in ([] if spec.get("no_captions") else caps):
            if cs <= t < ce:
                parts = [w.upper() for _, w in ch]; sp = 20
                for size in (80, 72, 64, 58, 52):
                    f = font("sans_black", size); ws = [d.textlength(p_, font=f) for p_ in parts]
                    if sum(ws) + sp * (len(parts) - 1) < W - 120: break
                xx = (W - sum(ws) - sp * (len(parts) - 1)) / 2; pop = 1 - ease((t - cs) / 0.1); y = th.get("cap_y", 1440) + 12 * pop
                for (wt_, _), p_, w in zip(ch, parts, ws):
                    on = wt_ <= t
                    d.text((xx, y), p_, font=f, fill=th["cap_hi"] if on else th["cap"], stroke_width=9, stroke_fill=th["cap_stroke"])
                    xx += w + sp
                break
        if full_bleed: img = safe_compose(img, bimg, safe)
        elif safe: img = safe_frame(img, safe)
        ff.stdin.write(img.tobytes())
        if fi % 300 == 0: print(f"  frame {fi}/{nframes}", flush=True)
    ff.stdin.close(); ff.wait(); os.remove(wav)
    with open(os.path.splitext(out_path)[0] + "_timings.txt", "w") as tf:
        for x in timeline: tf.write(f"{int(x['st'] // 60)}:{x['st'] % 60:05.2f}  {x['sc']['say']}\n")
    print("wrote", out_path, f"{total:.1f}s")
    return timeline
