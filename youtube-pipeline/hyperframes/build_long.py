"""Build a 16:9 long-form Football Money project (HyperFrames).

Usage: python3 build_long.py <story_key> <narration.wav|preview>
Story: stories/<key>.py with STORY = dict(beats=[dict(art="lf_...", say=..., tag_ch=...), ...]).
Reuses the shorts pipeline for voice, word timing, captions grouping, music and sfx; scenes come from longform.py.
"""
import sys, os, json, importlib, shutil
import numpy as np, soundfile as sf

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "src")); sys.path.insert(0, HERE)
from engine import word_times, SR                 # noqa: E402
from engine2 import sfx as synth_sfx, music       # noqa: E402
from build_story import load_voice, caption_tokens, caption_groups  # noqa: E402
import scenes, longform                           # noqa: E402

W, H = longform.W, longform.H


def build(key, narr, out_dir):
    story = importlib.import_module(f"stories.{key}").STORY
    voice = load_voice(narr, story)
    beats = story["beats"]
    words, first = [], []
    for b in beats:
        first.append(len(words)); words += b["say"].split()
    wt = word_times(voice, words)
    total = len(voice) / SR + story.get("tail", 0.4)
    starts = [0.0] + [max(wt[i] - 0.1, 0) for i in first[1:]]
    ends = starts[1:] + [total]

    if os.path.exists(out_dir): shutil.rmtree(out_dir)
    os.makedirs(os.path.join(out_dir, "compositions")); os.makedirs(os.path.join(out_dir, "assets"))
    shutil.copy(os.path.join(HERE, "node_modules", "gsap", "dist", "gsap.min.js"), os.path.join(out_dir, "assets", "gsap.min.js"))
    sf.write(os.path.join(out_dir, "assets", "voice.wav"), voice, SR)

    pal = story["palette"]
    hosts, fx = [], []
    for k, b in enumerate(beats):
        sid = f"s{k:02d}-{b['art']}"
        bw = words[first[k]: first[k] + len(b["say"].split())]
        bt = [t - starts[k] for t in wt[first[k]: first[k] + len(bw)]]
        cx = scenes.Ctx(sid, bw, bt, ends[k] - starts[k], pal, story, k == len(beats) - 1)
        cx.start = starts[k]
        html, cues = longform.compose(cx, b, lambda n, s=sid: f"{s}-{n}", story)
        with open(os.path.join(out_dir, "compositions", f"{sid}.html"), "w") as f: f.write(html)
        hosts.append(f'      <div id="{sid}" data-composition-id="{sid}" data-composition-src="compositions/{sid}.html" '
                     f'data-start="{starts[k]:.3f}" data-duration="{ends[k] - starts[k]:.3f}" data-track-index="1" '
                     f'data-track-kind="graphics" data-width="{W}" data-height="{H}"></div>')
        if k > 0 and b.get("cut", "whoosh"): fx.append((starts[k] - 0.12, b.get("cut", "whoosh")))
        fx += [(starts[k] + t, n) for t, n in cues]

    groups = caption_groups(caption_tokens(words, wt, story.get("caption_map", {})), total, maxn=story.get("cap_words", 5))
    with open(os.path.join(out_dir, "compositions", "captions.html"), "w") as f:
        f.write(longform.captions_html(groups, total, pal))

    n = int((total + 1) * SR)
    bed = np.zeros(n, np.float32)
    m = music(total + 1, story.get("bpm", 100), story.get("chords", [[110, 130.8, 164.8], [87.3, 110, 130.8], [98, 123.5, 146.8], [82.4, 98, 123.5]]),
              story.get("music_amp", 0.04))
    bed[: len(m)] += m[:n]
    for t, name in fx:
        s = synth_sfx(name) * story.get("sfx_gain", {}).get(name, 0.4)
        i0 = max(int(t * SR), 0); seg = bed[i0: i0 + len(s)]; seg += s[: len(seg)]
    fo = int(0.4 * SR); bed[int(total * SR) - fo: int(total * SR)] *= np.linspace(1, 0, fo)
    bed = np.clip(bed, -0.89, 0.89)
    sf.write(os.path.join(out_dir, "assets", "bed.wav"), bed[: int(total * SR)], SR)

    index = f"""<!doctype html>
<html lang="en" data-resolution="landscape">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width={W}, height={H}" />
    <script src="assets/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ margin: 0; width: {W}px; height: {H}px; overflow: hidden; background: #050914; }}
      #root {{ width: 100%; height: 100%; position: relative; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{total:.3f}" data-width="{W}" data-height="{H}">
{chr(10).join(hosts)}
      <div id="captions" data-composition-id="captions" data-composition-src="compositions/captions.html" data-start="0" data-duration="{total:.3f}" data-track-index="2" data-track-kind="captions" data-width="{W}" data-height="{H}"></div>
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
        for k, b in enumerate(beats): f.write(f"{starts[k]:6.2f}-{ends[k]:6.2f}  {b['art']:<11} {b['say']}\n")
    print(f"built {out_dir}: {total:.1f}s, {len(beats)} scenes")


if __name__ == "__main__":
    build(sys.argv[1], sys.argv[2], os.path.join(HERE, "projects", sys.argv[1]))
