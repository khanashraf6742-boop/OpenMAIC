#!/usr/bin/env python3
"""Generate .srt subtitles and chapter lists from the audio plan.

Timing model matches assemble.py exactly: each segment is (clip duration + 1.2s),
and speech begins 0.4s into each segment (adelay=400). Requires imageio-ffmpeg
(the same bundled binary assemble.py uses).

Outputs (tracked in git): CCS_Pension_Rules_2021_Explainer.srt, chapters.txt,
chapters_parts.txt.
"""
import glob, json, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.abspath(__file__))
try:
    import imageio_ffmpeg
except ImportError:
    sys.exit("needs imageio-ffmpeg (run in the same venv as assemble.py)")
FF = imageio_ffmpeg.get_ffmpeg_exe()

def probe(path):
    r = subprocess.run([FF, '-hide_banner', '-i', path], capture_output=True, text=True)
    m = re.search(r'Duration: (\d+):(\d+):([0-9.]+)', r.stderr)
    return int(m.group(1)) * 3600 + int(m.group(2)) * 60 + float(m.group(3))

def load_slides():
    out = []
    for path in sorted(glob.glob(os.path.join(ROOT, 'script_*.json'))):
        out += json.load(open(path))
    return out

def wrap_lines(text, width=42):
    words, lines, cur = text.split(), [], ""
    for w in words:
        if len(cur) + len(w) + (1 if cur else 0) <= width:
            cur = (cur + " " + w).strip()
        else:
            lines.append(cur); cur = w
    if cur:
        lines.append(cur)
    return lines

def make_cues(text, start, span):
    """Greedy word-pack into <=2-line cues of ~42 cols; time ∝ chars."""
    words, chunks, cur, limit = text.split(), [], "", 84
    for w in words:
        if len(cur) + len(w) + (1 if cur else 0) <= limit:
            cur = (cur + " " + w).strip()
        else:
            chunks.append(cur); cur = w
    if cur:
        chunks.append(cur)
    total = sum(len(c) + 1 for c in chunks)
    cues, t = [], start
    for i, c in enumerate(chunks):
        frac = (len(c) + 1) / total
        end = start + span * (sum(len(x) + 1 for x in chunks[:i + 1]) / total)
        cues.append((t, min(end, start + span), wrap_lines(c)))
        t = end
    return cues

def ts(t, srt=True):
    h, rem = divmod(t, 3600); m, s = divmod(rem, 60)
    if srt:
        ms = int(round((s - int(s)) * 1000))
        return f"{int(h):02d}:{int(m):02d}:{int(s):02d},{ms:03d}"
    return f"{int(h):02d}:{int(m):02d}:{int(s):02d}"

def main():
    slides = load_slides()
    plan = json.load(open(os.path.join(ROOT, 'audio_plan.json')))
    assert len(slides) == len(plan), (len(slides), len(plan))
    srt_lines, chapters, offset = [], [], 0.0
    cue_idx = 1
    part_markers = {}
    for i, (s, e) in enumerate(zip(slides, plan), 1):
        clip = os.path.join(ROOT, e['file'])
        dur = probe(clip)
        seg = dur + 1.2
        chapters.append((offset, s['title']))
        if s['key'].startswith(('c01', 'd01', 'e01', 'f01', 'g01', 'h01', 'i01', 'j01', '02_')):
            part_markers[s['key']] = offset
        speech_start = offset + 0.4
        span = max(dur - 0.4, 1.0)
        for a, b, lines in make_cues(s['narration'], speech_start, span):
            srt_lines.append(str(cue_idx))
            srt_lines.append(f"{ts(a)} --> {ts(b)}")
            srt_lines.append("\n".join(lines))
            srt_lines.append("")
            cue_idx += 1
        offset += seg
    with open(os.path.join(ROOT, 'CCS_Pension_Rules_2021_Explainer.srt'), 'w') as f:
        f.write("\n".join(srt_lines))
    with open(os.path.join(ROOT, 'chapters.txt'), 'w') as f:
        for off, title in chapters:
            f.write(f"{ts(off, srt=False)} {title}\n")
    labels = {'02_': 'Part 0 · Overview', 'c01': 'Part 1 · Rules 1-10', 'd01': 'Part 2 · Rules 11-30',
              'e01': 'Part 3 · Rules 31-32', 'f01': 'Part 4 · Rules 33-43', 'g01': 'Part 5 · Rules 44-49',
              'h01': 'Part 6 · Rules 50-52', 'i01': 'Part 7 · Rules 53-87', 'j01': 'Part 8 · Worked Examples & Nuances'}
    with open(os.path.join(ROOT, 'chapters_parts.txt'), 'w') as f:
        for pref, label in labels.items():
            key = next((k for k in part_markers if k.startswith(pref)), None)
            if key:
                f.write(f"{ts(part_markers[key], srt=False)} {label}\n")
    print(f"slides: {len(slides)}  cues: {cue_idx - 1}")
    print(f"total runtime: {ts(offset, srt=False)}  ({offset:.1f}s)")

if __name__ == '__main__':
    main()
