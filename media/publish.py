"""
Publishing extras for the finished film: chapter markers, an SRT subtitle track and
a quick-reference card, all derived from the same data the renderer uses.

    python publish.py chapters   -> CCS_Conduct_Rules_1964.chapters.txt  (YouTube style)
    python publish.py srt        -> CCS_Conduct_Rules_1964.srt
    python publish.py card       -> CCS_Conduct_Rules_1964_Quick_Reference.png
    python publish.py mux        -> rewrites the film with chapters + metadata in the mp4

Timings come from media/audio/durations.json plus each clip's measured length, so the
subtitle cues follow the actual audio rather than an estimate.
"""
from __future__ import annotations

import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from build import AUDIO, OUT, chunks, audio_dur, ffmpeg  # noqa: E402
from script import SCENES  # noqa: E402

ROOT = os.path.dirname(HERE)
TARGET_RATE = 1040.0  # characters per minute, the pace the audio step aims for


def scene_starts() -> tuple[list[float], float]:
    """Start time of every board, in seconds, from the built scene tracks."""
    dpath = os.path.join(AUDIO, "durations.json")
    with open(dpath) as f:
        durations = json.load(f)
    starts, t = [], 0.0
    for i in range(len(SCENES)):
        starts.append(t)
        t += durations[str(i)]
    return starts, t


def scene_titles() -> list[str]:
    out = []
    for i, s in enumerate(SCENES):
        t = s["title"]
        if i == 0:
            t = "Introduction - what this film covers"
        elif i == len(SCENES) - 1:
            t = "Sources, the orders relied on, and how to use this"
        out.append(t)
    return out


def mmss(x: float) -> str:
    m, s = divmod(int(round(x)), 60)
    return f"{m}:{s:02d}"


def cmd_chapters():
    starts, total = scene_starts()
    titles = scene_titles()
    lines = []
    for st, title in zip(starts, titles):
        lines.append(f"{mmss(st)} {title}")
    path = os.path.join(ROOT, "CCS_Conduct_Rules_1964.chapters.txt")
    with open(path, "w") as f:
        f.write("\n".join(lines) + "\n")
    print(f"{len(lines)} chapters, film {mmss(total)} -> {path}")
    return path


def _split_cues(text: str, limit: int = 84) -> list[str]:
    """Break one clip into readable cues: sentence end first, then clause, then word."""
    import re

    text = " ".join(text.split())
    out, cur = [], ""
    # sentence-ish boundaries, keeping the punctuation
    parts = re.split(r"(?<=[.;:?!])\s+", text)
    for p in parts:
        if not p:
            continue
        if len(cur) + len(p) + 1 <= limit:
            cur = (cur + " " + p).strip()
        else:
            if cur:
                out.append(cur)
            if len(p) <= limit:
                cur = p
            else:
                # still too long: break on commas, then on words
                sub, buf = [], ""
                for w in re.split(r"(?<=,)\s+", p):
                    if len(buf) + len(w) + 1 <= limit:
                        buf = (buf + " " + w).strip()
                    else:
                        if buf:
                            sub.append(buf)
                        if len(w) <= limit:
                            buf = w
                        else:
                            words, line = w.split(), ""
                            for wd in words:
                                if len(line) + len(wd) + 1 <= limit:
                                    line = (line + " " + wd).strip()
                                else:
                                    sub.append(line)
                                    line = wd
                            buf = line
                if buf:
                    sub.append(buf)
                out.extend(sub)
                cur = ""
    if cur:
        out.append(cur)
    return out


def cmd_srt():
    starts, _ = scene_starts()
    by_scene: dict[int, list[dict]] = {}
    for c in chunks():
        by_scene.setdefault(c["scene"], []).append(c)

    def ts(x: float) -> str:
        ms = int(round(x * 1000))
        h, ms = divmod(ms, 3600000)
        m, ms = divmod(ms, 60000)
        s, ms = divmod(ms, 1000)
        return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"

    cues = []
    for i in range(len(SCENES)):
        t = starts[i]
        for c in by_scene.get(i, []):
            d = audio_dur(os.path.join(AUDIO, c["file"]))
            # clips are pace-adjusted to TARGET_RATE when mixed, so the played length differs
            rate = len(c["text"]) / (d / 60.0)
            tm = min(0.86, max(0.62, TARGET_RATE / rate))
            played = d * tm
            lines = _split_cues(c["text"])
            # merge a very short opening cue into its neighbour, so "Namaste." is not
            # flashed on its own for a third of a second
            if len(lines) > 1 and len(lines[0]) < 24 and len(lines[0]) + len(lines[1]) < 110:
                lines = [lines[0] + " " + lines[1]] + lines[2:]
            if lines:
                # distribute the played time over the cues by character count
                total_chars = sum(len(x) for x in lines) or 1
                tc = t
                for ln in lines:
                    span = played * len(ln) / total_chars
                    cues.append((tc + 0.05, tc + span - 0.05, ln))
                    tc += span
            t += played
    path = os.path.join(ROOT, "CCS_Conduct_Rules_1964.srt")
    with open(path, "w") as f:
        for n, (a, b, txt) in enumerate(cues, 1):
            f.write(f"{n}\n{ts(a)} --> {ts(b)}\n{txt}\n\n")
    print(f"{len(cues)} cues -> {path}")
    return path


def cmd_mux():
    """Rewrite the film with chapter markers and metadata, without re-encoding video."""
    meta = os.path.join(ROOT, "CCS_Conduct_Rules_1964.ffmeta")
    starts, total = scene_starts()
    titles = scene_titles()
    with open(meta, "w") as f:
        f.write(";FFMETADATA1\n")
        f.write("title=CCS (Conduct) Rules, 1964 - the complete whiteboard explainer\n")
        f.write("artist=Whiteboard explainer\n")
        f.write("comment=Rules 1 to 25 with 3-A, 3-B, 3-C, 13-A, 15-A, 18-A and 22-A, "
                "read with the DoPT orders current to 2019, and the Conduct Rules as amended to date\n")
        for st, en, title in zip(starts, starts[1:] + [total], titles):
            f.write("\n[CHAPTER]\nTIMEBASE=1/1000\n")
            f.write(f"START={int(st * 1000)}\nEND={int(en * 1000)}\n")
            f.write(f"title={title}\n")
    srt = os.path.join(ROOT, "CCS_Conduct_Rules_1964.srt")
    tmp = OUT.replace(".mp4", ".tagged.mp4")
    cmd = [ffmpeg(), "-y", "-loglevel", "error", "-i", OUT, "-i", meta]
    if os.path.exists(srt):
        # soft subtitles: switchable in VLC/QuickTime, off by default, and still
        # shipped as a separate .srt for YouTube and editing
        cmd += ["-i", srt, "-map", "0:v", "-map", "0:a", "-map", "2:s",
                "-c:s", "mov_text", "-metadata:s:s:0", "language=eng",
                "-metadata:s:s:0", "title=English"]
    cmd += ["-map_metadata", "1", "-map_chapters", "1",
            "-c:v", "copy", "-c:a", "copy", "-c:s", "mov_text",
            "-movflags", "+faststart", tmp]
    # drop the stray bin_data stream ffmpeg likes to carry over from the metadata file
    subprocess.run(cmd, check=True)
    os.replace(tmp, OUT)
    print(f"chapters embedded -> {OUT}")


# --------------------------------------------------------------------------- #
# quick-reference card
# --------------------------------------------------------------------------- #
def cmd_card():
    from PIL import Image, ImageDraw

    import board
    from board import BLUE, H, INK, PAPER, RED, W, font, wrap
    import fig

    W_, H_ = 2400, 3200
    img = Image.new("RGB", (W_, H_), PAPER)
    d = ImageDraw.Draw(img)

    fs_title = 96
    ft = font("cb", fs_title)
    d.text((120, 110), "CCS (Conduct) Rules, 1964", font=ft, fill=INK)
    fsub = font("k", 54)
    d.text((124, 232), "Quick reference - the figures and dates that are actually enforced", font=fsub, fill=BLUE)
    d.line((120, 320, W_ - 120, 316), fill=INK, width=5)

    # reuse the figure engine at card scale
    import figures
    cw = W_ - 240
    specs = [
        ("Gifts - Rule 13", figures.TABLE_GIFT),
        ("Property returns - Rule 18", figures.TIMELINE),
        ("Prescribed authority - Rule 18, Explanation I(2)", figures.TABLE_PRESCRIBED_AUTHORITY),
    ]
    y = 380
    for heading, spec in specs:
        fh = font("cb", 58)
        d.text((120, y), heading, font=fh, fill=RED)
        y += 84
        els, height = fig.build(spec, cw, 1.62)
        for el, (x, yy), _w in els:
            if el.mode != "RGBA":
                el = el.convert("RGBA")
            box = (120 + x, y + yy)
            layer = Image.new("RGBA", el.size, (0, 0, 0, 0))
            layer.paste(el, (0, 0))
            img.paste(Image.alpha_composite(
                img.crop((box[0], box[1], box[0] + el.width, box[1] + el.height)).convert("RGBA"),
                layer).convert("RGB"), box)
        y += height + 70

    fnote = font("k", 44)
    notes = [
        "Two months' basic pay - G.S.R. 370(E), 09.05.2011.  Gift reporting - G.S.R. 149(E), 04.03.2014.",
        "Gift sanction - 13(3), unchanged.  Rule 3-C - G.S.R. 823(E), 19.11.2014.  Rule 3 code - G.S.R. 845(E), 27.11.2014.",
        "Read with the CCA Rules, 1965 for procedure and penalty. A teaching aid, not a legal opinion.",
    ]
    wrapped = [wrap(n, fnote, W_ - 300, d) for n in notes]
    need = y + 70 + sum(len(w) for w in wrapped) * 62 + 80
    if need > H_:
        taller = Image.new("RGB", (W_, need), PAPER)
        taller.paste(img, (0, 0))
        img = taller
        d = ImageDraw.Draw(img)
    y += 70
    for lines in wrapped:
        for line in lines:
            d.text((120, y), line, font=fnote, fill=INK)
            y += 62

    path = os.path.join(ROOT, "CCS_Conduct_Rules_1964_Quick_Reference.png")
    img.save(path)
    print(f"card -> {path}")
    return path


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "chapters"
    {"chapters": cmd_chapters, "srt": cmd_srt, "mux": cmd_mux, "card": cmd_card}[cmd]()
