"""Build a HyperFrames project for one Doolian Dollars story short, then render it.

Usage:
  python3 build_story.py <story_key> <narration.wav|preview> [--render out.mp4]

  narration: the user's ElevenLabs Archer recording, already sped up (e.g. 1.15x wav),
             or "preview" to use the local Kokoro voice so the timing can be checked.

The story lives in stories/<key>.py as STORY = dict(beats=[...]). Each beat is one scene:
its words are spoken, and its scene type (in scenes.py) animates in time with those words.
"""
import sys, os, json, re, importlib, shutil, subprocess
import numpy as np, soundfile as sf

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "..", "src")
sys.path.insert(0, SRC); sys.path.insert(0, HERE)
from engine import tts, word_times, SR          # noqa: E402  (existing pipeline: voice + word timings)
from engine2 import sfx as synth_sfx, music     # noqa: E402
import scenes, scenes2                           # noqa: E402

W, H, FPS = 1080, 1920, 30


def load_voice(arg, story):
    text = " ".join(b["say"] for b in story["beats"])
    if arg == "preview" and any("voice" in b for b in story["beats"]):
        # dialogue: each beat in its speaker's preview voice, with a short beat between lines
        gap = np.zeros(int(SR * .22), np.float32)
        parts = []
        for b in story["beats"]:
            parts += [tts(b["say"], b.get("voice", story.get("preview_voice", 25)), story.get("preview_speed", 1.12)), gap]
        a = np.concatenate(parts[:-1])
    elif arg == "preview":
        a = tts(text, story.get("preview_voice", 25), story.get("preview_speed", 1.12))
    else:
        a, r = sf.read(arg, dtype="float32")
        if a.ndim > 1: a = a.mean(1)
        if r != SR: a = np.interp(np.linspace(0, len(a) - 1, int(len(a) * SR / r)), np.arange(len(a)), a).astype(np.float32)
    # loop-friendly: no dead air before the first word or after the last one
    env = np.convolve(np.abs(a), np.ones(240) / 240, mode="same")
    on = np.where(env > 10 ** (-38 / 20) * np.abs(a).max())[0]
    if len(on): a = a[max(on[0] - int(0.02 * SR), 0): on[-1] + int(0.08 * SR)]
    return a / (np.abs(a).max() + 1e-6) * 0.9


def caption_tokens(words, times, cmap):
    """Script words -> caption tokens; phrases in cmap (e.g. 'nineteen twenty five' -> '1925') merge into one."""
    norm = lambda w: re.sub(r"[^a-z0-9' ]", "", w.lower())
    keys = sorted(((k.split(), v) for k, v in cmap.items()), key=lambda kv: -len(kv[0]))
    out, i = [], 0
    while i < len(words):
        for kw, v in keys:
            seg = [norm(w) for w in words[i:i + len(kw)]]
            if seg == kw:
                tail = re.findall(r"[.,?!]*$", words[i + len(kw) - 1])[0]
                out.append(dict(text=v + tail, start=times[i], idx=i)); i += len(kw); break
        else:
            out.append(dict(text=words[i], start=times[i], idx=i)); i += 1
    return out


def caption_groups(tokens, total, maxn=3):
    groups, cur = [], []
    for k, t in enumerate(tokens):
        cur.append(t)
        nxt = tokens[k + 1]["start"] if k + 1 < len(tokens) else total
        if len(cur) >= maxn or re.search(r"[.?!,]$", t["text"]) or nxt - t["start"] > 0.6:
            groups.append(cur); cur = []
    if cur: groups.append(cur)
    for gi, g in enumerate(groups):
        for k, t in enumerate(g):
            t["end"] = g[k + 1]["start"] if k + 1 < len(g) else (groups[gi + 1][0]["start"] if gi + 1 < len(groups) else total)
    return groups


def build(key, narr, out_dir):
    story = importlib.import_module(f"stories.{key}").STORY
    voice = load_voice(narr, story)
    beats = story["beats"]
    words, first = [], []
    for b in beats:
        first.append(len(words)); words += b["say"].split()
    wt = word_times(voice, words)
    total = len(voice) / SR + story.get("tail", 0.1)
    starts = [0.0] + [max(wt[i] - 0.1, 0) for i in first[1:]]
    ends = starts[1:] + [total]

    if os.path.exists(out_dir): shutil.rmtree(out_dir)
    os.makedirs(os.path.join(out_dir, "compositions")); os.makedirs(os.path.join(out_dir, "assets"))
    shutil.copy(os.path.join(HERE, "node_modules", "gsap", "dist", "gsap.min.js"), os.path.join(out_dir, "assets", "gsap.min.js"))
    if story.get("three"):
        shutil.copy(os.path.join(HERE, "vendor", "three.iife.js"), os.path.join(out_dir, "assets", "three.iife.js"))
    for ph in story.get("photos", []):
        shutil.copy(os.path.join(HERE, "photos", ph), os.path.join(out_dir, "assets", ph))
    sf.write(os.path.join(out_dir, "assets", "voice.wav"), voice, SR)

    pal = story["palette"]
    hosts, fx = [], []
    for k, b in enumerate(beats):
        sid = f"s{k:02d}-{b['scene']}"
        bw = words[first[k]: first[k] + len(b["say"].split())]
        bt = [t - starts[k] for t in wt[first[k]: first[k] + len(bw)]]
        cx = scenes.Ctx(sid, bw, bt, ends[k] - starts[k], pal, story, k == len(beats) - 1)
        cx.start = starts[k]
        html, cues = getattr(scenes2, b["scene"], None)(b, cx) if hasattr(scenes2, b["scene"]) else getattr(scenes, b["scene"])(b, cx)
        with open(os.path.join(out_dir, "compositions", f"{sid}.html"), "w") as f: f.write(html)
        hosts.append(f'      <div id="{sid}" data-composition-id="{sid}" data-composition-src="compositions/{sid}.html" '
                     f'data-start="{starts[k]:.3f}" data-duration="{ends[k] - starts[k]:.3f}" data-track-index="1" '
                     f'data-track-kind="graphics" data-width="{W}" data-height="{H}"></div>')
        if k > 0 and b.get("cut", "whoosh"): fx.append((starts[k] - 0.12, b.get("cut", "whoosh")))
        fx += [(starts[k] + t, n) for t, n in cues]

    # captions: one composition holding every group
    toks = caption_tokens(words, wt, story.get("caption_map", {}))
    groups = caption_groups(toks, total)
    with open(os.path.join(out_dir, "compositions", "captions.html"), "w") as f:
        f.write(scenes.captions_html(groups, total, pal))
    with open(os.path.join(out_dir, "compositions", "chrome.html"), "w") as f:
        f.write(scenes.chrome_html(total, pal, story))

    # music bed + sound effects, premixed on one track (voice stays on its own)
    n = int((total + 1) * SR)
    bed = np.zeros(n, np.float32)
    m = music(total + 1, story.get("bpm", 100), story.get("chords", [[110, 130.8, 164.8], [87.3, 110, 130.8], [98, 123.5, 146.8], [82.4, 98, 123.5]]),
              story.get("music_amp", 0.05), drops=[tuple(d) for d in story.get("music_drops", [])])
    bed[: len(m)] += m[:n]
    for t, name in fx:
        s = synth_sfx(name) * story.get("sfx_gain", {}).get(name, 0.5)
        i0 = max(int(t * SR), 0); seg = bed[i0: i0 + len(s)]; seg += s[: len(seg)]
    fo = int(0.15 * SR); bed[int(total * SR) - fo: int(total * SR)] *= np.linspace(1, 0, fo); bed[int(total * SR):] = 0
    bed = np.clip(bed, -0.89, 0.89)
    sf.write(os.path.join(out_dir, "assets", "bed.wav"), bed[: int(total * SR)], SR)

    index = f"""<!doctype html>
<html lang="en" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width={W}, height={H}" />
    <script src="assets/gsap.min.js"></script>
{'    <script src="assets/three.iife.js"></script>' + chr(10) if story.get("three") else ""}    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ margin: 0; width: {W}px; height: {H}px; overflow: hidden; background: {pal['bg2']}; }}
      #root {{ width: 100%; height: 100%; position: relative; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{total:.3f}" data-width="{W}" data-height="{H}">
{chr(10).join(hosts)}
      <div id="captions" data-composition-id="captions" data-composition-src="compositions/captions.html" data-start="0" data-duration="{total:.3f}" data-track-index="2" data-track-kind="captions" data-width="{W}" data-height="{H}"></div>
      <div id="chrome" data-composition-id="chrome" data-composition-src="compositions/chrome.html" data-start="0" data-duration="{total:.3f}" data-track-index="3" data-track-kind="graphics" data-width="{W}" data-height="{H}"></div>
      <audio id="voice" class="clip" src="assets/voice.wav" data-start="0" data-duration="{len(voice) / SR:.3f}" data-track-index="4" data-volume="1"></audio>
      <audio id="bed" class="clip" src="assets/bed.wav" data-start="0" data-duration="{total:.3f}" data-track-index="5" data-volume="1"></audio>
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }});
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
"""
    with open(os.path.join(out_dir, "index.html"), "w") as f: f.write(index)
    with open(os.path.join(out_dir, "meta.json"), "w") as f: json.dump(dict(id=key, name=story.get("title", key)), f)
    with open(os.path.join(out_dir, "hyperframes.json"), "w") as f:
        json.dump({"paths": {"blocks": "compositions", "components": "compositions/components", "assets": "assets"}}, f, indent=2)
    with open(os.path.join(out_dir, "timings.txt"), "w") as f:
        for k, b in enumerate(beats): f.write(f"{starts[k]:6.2f}-{ends[k]:6.2f}  {b['scene']:<10} {b['say']}\n")
    print(f"built {out_dir}: {total:.1f}s, {len(beats)} scenes")
    return total


if __name__ == "__main__":
    key, narr = sys.argv[1], sys.argv[2]
    out_dir = os.path.join(HERE, "projects", key)
    build(key, narr, out_dir)
    if "--render" in sys.argv:
        out = os.path.abspath(sys.argv[sys.argv.index("--render") + 1])
        subprocess.run(["npx", "hyperframes", "render", "-o", out, "--quality", "high"], cwd=out_dir, check=True)
