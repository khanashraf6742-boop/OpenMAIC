"""
Build the CCS (Conduct) Rules 1964 whiteboard video.

  python build.py chunks            -> print the narration chunks that need voicing
  python build.py audio [n ...]     -> stitch per-scene audio from the chunk clips
  python build.py scenes [n ...]    -> render per-scene segments
  python build.py assemble          -> concat the segments into the final mp4
"""
from __future__ import annotations

import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from script import SCENES  # noqa: E402

try:
    from narration import NARRATION  # noqa: E402
except ImportError:  # pragma: no cover
    NARRATION = []

for _i, _s in enumerate(SCENES):
    if _i < len(NARRATION) and NARRATION[_i]:
        _s["say"] = NARRATION[_i]
    else:
        _s.setdefault("say", "")

ROOT = os.path.dirname(HERE)
AUDIO = os.path.join(HERE, "audio")
SEG = os.path.join(HERE, "segments")
OUT = os.path.join(ROOT, "CCS_Conduct_Rules_1964_Whiteboard_Explainer.mp4")


def ffmpeg() -> str:
    try:
        import imageio_ffmpeg

        return imageio_ffmpeg.get_ffmpeg_exe()
    except Exception:  # pragma: no cover
        return "ffmpeg"


def sh(args):
    subprocess.run(args, check=True)


def split_say(text: str, limit: int = 1200) -> list[str]:
    """Split narration into near-equal sentence-boundary chunks that fit one TTS call."""
    plain = " ".join(text.split())
    sents = [(x.strip().rstrip(".") + ".") for x in plain.split(". ") if x.strip()]
    n = max(1, -(-len(plain) // limit))
    target = len(plain) / n
    parts, cur = [], ""
    for sent in sents:
        if cur and len(cur) + len(sent) > target * 1.12 and len(parts) < n - 1:
            parts.append(cur.strip())
            cur = sent + " "
        else:
            cur += sent + " "
    if cur.strip():
        parts.append(cur.strip())
    return parts


def chunks() -> list[dict]:
    out = []
    for i, s in enumerate(SCENES):
        for j, part in enumerate(split_say(s["say"])):
            out.append({"scene": i, "idx": j, "chars": len(part), "text": part,
                        "file": f"scene{i:02d}_{j}.mp3"})
    return out


def cmd_chunks():
    cs = chunks()
    print(f"{len(cs)} clips, {sum(c['chars'] for c in cs)} chars total\n")
    for c in cs:
        print(f"### {c['file']}  ({c['chars']} chars)\n{c['text']}\n")


def audio_dur(path: str) -> float:
    d = subprocess.run([ffmpeg(), "-i", path, "-hide_banner", "-f", "null", "-"],
                       capture_output=True, text=True)
    m = re.search(r"Duration: (\d+):(\d+):(\d+\.\d+)", d.stderr)
    if not m:
        raise SystemExit(f"cannot read duration of {path}")
    return int(m.group(1)) * 3600 + int(m.group(2)) * 60 + float(m.group(3))


def cmd_audio(only: list[int] | None = None):
    os.makedirs(AUDIO, exist_ok=True)
    by_scene: dict[int, list[dict]] = {}
    for c in chunks():
        by_scene.setdefault(c["scene"], []).append(c)
    dpath = os.path.join(AUDIO, "durations.json")
    durations = {}
    if os.path.exists(dpath):
        with open(dpath) as f:
            durations = json.load(f)
    for i in sorted(by_scene):
        if only and i not in only:
            continue
        group = by_scene[i]
        missing = [c["file"] for c in group
                   if not os.path.exists(os.path.join(AUDIO, c["file"]))]
        if missing:
            print(f"scene {i}: missing {len(missing)} clip(s), skipped")
            continue
        ins = ["-i", os.path.join(AUDIO, group[0]["file"])]
        for c in group[1:]:
            ins += ["-i", os.path.join(AUDIO, c["file"])]
        n = len(group)
        # pace normalisation: bring every clip to one natural speaking rate
        # (the TTS engine drifts between 1000 and 1750 chars/min)
        target = 1040.0
        filt = []
        for k, c in enumerate(group):
            d = max(0.1, audio_dur(os.path.join(AUDIO, c["file"])))
            rate = len(c["text"]) / (d / 60.0)
            tm = min(0.86, max(0.62, target / rate))   # slow the fast clips, nudge the slow ones
            chain = "aresample=48000,aformat=sample_fmts=fltp:channel_layouts=mono"
            while tm < 0.5:                              # atempo only accepts 0.5 - 2.0
                chain += ",atempo=0.5"
                tm /= 0.5
            filt.append(f"[{k}:a]{chain},atempo={round(tm, 4)}[a{k}]")
        if n == 1:
            filt.append("[a0]anull[join]")
        else:
            filt.append(f"aevalsrc=0:d=0.32:s=48000:c=mono,asplit={n - 1}"
                        + "".join(f"[s{k}]" for k in range(n - 1)))
            chain = []
            for k in range(n):
                chain.append(f"[a{k}]")
                if k < n - 1:
                    chain.append(f"[s{k}]")
            filt.append("".join(chain) + f"concat=n={2 * n - 1}:v=0:a=1[join]")
        # a quiet, deliberately dulled room-tone bed under the voice so the track
        # does not read as a dry studio recording; ~24 dB below speech
        filt.append("[join]highpass=f=90,equalizer=f=240:t=q:w=1.1:g=-1.5,"
                    "acompressor=threshold=-18dB:ratio=2.2:attack=12:release=180:makeup=1.4,"
                    "loudnorm=I=-16:TP=-1.5:LRA=9,aresample=48000,volume=+5.5dB[voice]")
        filt.append("anoisesrc=colour=brown:amplitude=0.05:seed=7:sample_rate=48000,"
                    "highpass=f=60,lowpass=f=2600,volume=-31dB,"
                    "afade=t=in:d=0.4,aresample=48000[air]")
        filt.append("[voice][air]amix=inputs=2:duration=first:normalize=1[out]")
        out = os.path.join(AUDIO, f"scene{i:02d}.m4a")
        sh([ffmpeg(), "-y", "-loglevel", "error", *ins, "-filter_complex", ";".join(filt),
            "-map", "[out]", "-c:a", "aac", "-b:a", "160k", out])
        durations[str(i)] = round(audio_dur(out), 1)
        with open(dpath, "w") as f:
            json.dump(durations, f, indent=1)
        print(f"scene {i}: {durations[str(i)] / 60:.2f} min")
    total = sum(durations.values())
    print(f"total so far: {total / 60:.2f} min over {len(durations)} scenes")


def cmd_scenes(only: list[int] | None = None):
    import board

    os.makedirs(SEG, exist_ok=True)
    dpath = os.path.join(AUDIO, "durations.json")
    durations = {}
    if os.path.exists(dpath):
        with open(dpath) as f:
            durations = json.load(f)
    for i, s in enumerate(SCENES):
        if only and i not in only:
            continue
        audio = os.path.join(AUDIO, f"scene{i:02d}.m4a")
        if not os.path.exists(audio):
            print(f"scene {i}: audio missing, skipped")
            continue
        seg = os.path.join(SEG, f"seg{i:02d}.mp4")
        dur = durations.get(str(i)) or audio_dur(audio)
        n, strokes = board.render_scene(
            dict(s), audio, dur, seg,
            {"left": "CCS (Conduct) Rules, 1964",
             "right": ("Introduction" if i == 0 else
                       "Sources and closing" if i == len(SCENES) - 1 else
                       f"Part {i} of {len(SCENES) - 2}"),
             "chapter": s.get("chapter", 0), "chapters": 9},
            fps=25, crf=24)
        print(f"segment {i}: {n / 60:.2f} min, {strokes} strokes -> {seg}")


def cmd_assemble():
    lst = os.path.join(SEG, "list.txt")
    with open(lst, "w") as f:
        for i in range(len(SCENES)):
            f.write(f"file '{os.path.join(SEG, f'seg{i:02d}.mp4')}'\n")
    sh([ffmpeg(), "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst,
        "-c", "copy", "-movflags", "+faststart", OUT])
    print(f"final: {audio_dur(OUT) / 60:.2f} min -> {OUT}")


if __name__ == "__main__":
    args = sys.argv[1:]
    cmd = args[0] if args else "chunks"
    nums = [int(a) for a in args[1:] if a.isdigit()] or None
    {"chunks": lambda: cmd_chunks(),
     "audio": lambda: cmd_audio(nums),
     "scenes": lambda: cmd_scenes(nums),
     "assemble": lambda: cmd_assemble()}[cmd]()
