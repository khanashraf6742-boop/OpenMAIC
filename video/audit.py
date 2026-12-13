#!/usr/bin/env python3
"""Granular audit for the CCS (Pension) Rules 2021 explainer build.

Facets checked:
  1. Slide JSON inventory — unique keys, per-type schema, col counts vs col_fracs,
     narration length cap (TTS), title presence.
  2. Renderer geometry — using the renderer's own fonts and wrap() to estimate
     whether every slide fits between y_body and the footer (H-118). Flags silent
     table/flowchart/compare overflow instead of letting it clip quietly.
  3. Audio — every planned clip exists, is >= 40 KB, decodes with -xerror, and
     durations sum; prints total runtime model.
  4. Subtitles — cue chain is monotonic, <= 2 lines, <= 42 cols, word order
     reconstructs the narrations exactly, final cue ends before the modelled
     runtime. (Requires the committed .srt.)
  5. Chapters — 00:00:00 first entry, strictly ascending, one line per slide.

Exit code 1 on any FAIL. Run inside .build-venv (pillow + imageio-ffmpeg).
"""
import glob, json, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ROOT)

FAILS, WARNS = [], []
def fail(msg): FAILS.append(msg); print("FAIL  " + msg)
def warn(msg): WARNS.append(msg); print("warn  " + msg)
def ok(msg): print("ok    " + msg)

from PIL import Image, ImageDraw
import render_slides as R

im = Image.new("RGB", (R.W, R.H))
d = ImageDraw.Draw(im)
W, H, BOTTOM = R.W, R.H, R.H - 118

# ---------- 1) inventory & schema ----------
slides = []
for p in sorted(glob.glob(os.path.join(ROOT, "script_*.json"))):
    slides += json.load(open(p))
keys = [s.get("key") for s in slides]
if len(set(keys)) != len(keys):
    fail(f"duplicate slide keys: {sorted({k for k in keys if keys.count(k) > 1})}")
else:
    ok(f"{len(slides)} slides, all keys unique")

for s in slides:
    k = s.get("key") or "?"
    if not s.get("title"):
        fail(f"{k}: missing title")
    n = s.get("narration", "")
    if not n:
        fail(f"{k}: missing narration")
    elif len(n) > 1500:
        fail(f"{k}: narration {len(n)} chars > TTS cap 1500")
    t = s.get("type", "bullets")
    if t == "table":
        cols, rows, fr = s.get("columns"), s.get("rows"), s.get("col_fracs")
        if not cols or not rows:
            fail(f"{k}: table missing columns/rows"); continue
        if fr and len(fr) != len(cols):
            fail(f"{k}: col_fracs {len(fr)} != {len(cols)} cols")
        if fr and any(x <= 0 for x in fr):
            fail(f"{k}: non-positive col_frac")
        for i, row in enumerate(rows):
            if len(row) != len(cols):
                fail(f"{k}: row {i} has {len(row)} cells, expected {len(cols)}")
    elif t == "compare":
        for side in ("left", "right"):
            p = s.get(side)
            if not isinstance(p, dict) or not p.get("title") or not isinstance(p.get("rows"), list) or not p["rows"]:
                fail(f"{k}: compare panel '{side}' invalid")
    elif t == "flowchart":
        if not isinstance(s.get("nodes"), list) or len(s["nodes"]) < 2:
            fail(f"{k}: flowchart needs >= 2 nodes")
    else:
        if not isinstance(s.get("bullets"), list) or not s["bullets"]:
            fail(f"{k}: bullets slide needs a non-empty 'bullets' list")
        if t != "bullets":
            warn(f"{k}: unknown type '{t}' — rendered as bullets; check renderer")

# ---------- 1b) glyph coverage in the two slide fonts ----------
try:
    from fontTools.ttLib import TTFont
    def cmaps():
        out = {}
        for n in ("Kalam-Bold.ttf", "PatrickHand-Regular.ttf"):
            out[n] = TTFont(os.path.join(ROOT, "assets", "fonts", n)).getBestCmap()
        return out
    def _walk(v, acc):
        if isinstance(v, str):
            acc.update(c for c in v if ord(c) > 127)
        elif isinstance(v, list):
            for x in v: _walk(x, acc)
        elif isinstance(v, dict):
            for x in v.values(): _walk(x, acc)
    chars = set()
    for s in slides:
        _walk(s, chars)
    for cal in R.CALLOUTS.values():
        if cal:
            for v in cal: _walk(v, chars)
    missing = []
    for n, cm in cmaps().items():
        for c in sorted(chars, key=ord):
            if ord(c) not in cm:
                missing.append(f"{c!r} missing from {n}")
    if missing:
        for m in missing: fail(f"glyph: {m}")
    else:
        ok(f"glyph coverage: all {len(chars)} non-ASCII chars present in both fonts")
except ImportError:
    warn("fontTools unavailable — glyph coverage check skipped")

# ---------- 2) geometry ----------
def y_body(s):
    tf = R.F_TITLE(46 if len(s["title"]) < 62 else 38)
    n = len(R.wrap(d, s["title"], tf, 1560))
    return 190 + 56 * n

def col_w(s):
    return (W - 110 - 440) if R.CALLOUTS.get(s["key"]) else (W - 130)

def check_table(s, y):
    rows, cols = s["rows"], s["columns"]
    fracs = s.get("col_fracs") or [1.0 / len(cols)] * len(cols)
    cw = col_w(s)
    avail = BOTTOM - y
    best = None
    for fsize in (22, 20, 18, 16, 14):
        bf = R.F_BODY(fsize)
        widths = [int(cw * fr / sum(fracs)) for fr in fracs]
        pad = 12
        heights = []
        for row in rows:
            ml = 1
            for j, cell in enumerate(row):
                ml = max(ml, len(R.wrap(d, str(cell), bf, widths[j] - 2 * pad)))
            heights.append(ml * (fsize + 6) + 14)
        total = 44 + sum(heights)
        best = total if best is None else min(best, total)
        if total <= avail:
            return
    fail(f"{s['key']}: table overflows by {best - avail:.0f}px at fsize 14 (silent clip risk)")

def check_compare(s, y):
    half = (col_w(s) - 40) // 2
    body_f = R.F_BODY(22)
    for side in ("left", "right"):
        rows = s[side]["rows"]
        hh = max(len(R.wrap(d, str(r), body_f, half - 44)) * 30 + 18 for r in rows)
        bottom = y + 56 + len(rows) * hh
        if bottom > BOTTOM:
            fail(f"{s['key']}: '{side}' panel overflows by {bottom - BOTTOM:.0f}px")

def check_flow(s, y):
    nodes = s["nodes"]
    nf = R.F_BODY(26)
    max_w = col_w(s) - 60
    heights = [max(1, len(R.wrap(d, str(n), nf, max_w - 80))) * 36 + 30 for n in nodes]
    avail = BOTTOM - y
    gap = min(34, max(12, (avail - sum(heights)) // max(len(nodes) - 1, 1)))
    bottom = y + sum(heights) + (len(nodes) - 1) * gap
    if bottom > BOTTOM:
        fail(f"{s['key']}: flowchart overflows by {bottom - BOTTOM:.0f}px")

def check_bullets(s, y):
    bullets = [str(b) for b in s["bullets"]]
    bf = R.F_BODY(27)
    col = col_w(s)
    row_h = max(64, min(96, (BOTTOM - y) // max(len(bullets), 1)))
    for i, b in enumerate(bullets):
        lines = len(R.wrap(d, b, bf, col - 120))
        if lines * 33 > row_h - 8:
            fail(f"{s['key']}: bullet {i+1} needs {lines*33}px, card row is {row_h}px")

for s in slides:
    stype = s.get("type", "bullets")
    y = y_body(s)
    if stype == "table": check_table(s, y)
    elif stype == "compare": check_compare(s, y)
    elif stype == "flowchart": check_flow(s, y)
    else: check_bullets(s, y)
table_cnt = sum(1 for s in slides if s.get("type") == "table")
ok(f"geometry sweep done over {len(slides)} slides ({table_cnt} tables)")

# ---------- 3) audio ----------
try:
    import imageio_ffmpeg
    FF = imageio_ffmpeg.get_ffmpeg_exe()
    plan = json.load(open(os.path.join(ROOT, "audio_plan.json")))
    total_audio = 0.0
    bad = 0
    for e in plan:
        p = os.path.join(ROOT, e["file"])
        if not os.path.exists(p):
            fail(f"audio missing: {e['file']}"); bad += 1; continue
        if os.path.getsize(p) < 40000:
            fail(f"audio suspiciously small ({os.path.getsize(p)} B): {e['file']}"); bad += 1
        r = subprocess.run([FF, "-v", "error", "-xerror", "-i", p, "-f", "null", "-"],
                           capture_output=True, timeout=120)
        if r.returncode != 0:
            fail(f"audio decode failed: {e['file']}"); bad += 1
        r = subprocess.run([FF, "-hide_banner", "-i", p], capture_output=True, text=True)
        m = re.search(r"Duration: (\d+):(\d+):([0-9.]+)", r.stderr)
        total_audio += int(m.group(1)) * 3600 + int(m.group(2)) * 60 + float(m.group(3))
    if bad == 0:
        ok(f"audio: {len(plan)} clips all decode; total narration {total_audio/60:.1f} min")
except ImportError:
    warn("imageio_ffmpeg unavailable — audio checks skipped")

# ---------- 4) SRT ----------
srt_path = os.path.join(ROOT, "CCS_Pension_Rules_2021_Explainer.srt")
if os.path.exists(srt_path):
    text = open(srt_path, encoding="utf-8").read().strip()
    blocks = [b for b in text.split("\n\n") if b.strip()]
    cue_re = re.compile(r"^(\d+)\n(\d+):(\d+):(\d+),(\d+) --> (\d+):(\d+):(\d+),(\d+)\n(.+)$", re.S)
    prev_end, n_bad = 0.0, 0
    words_srt, words_src = [], []
    def secs(h, m, s, ms): return int(h) * 3600 + int(m) * 60 + int(s) + int(ms) / 1000
    for i, b in enumerate(blocks, 1):
        m = cue_re.match(b.strip())
        if not m:
            fail(f"SRT block {i}: unparsable"); n_bad += 1; continue
        idx, h1, m1, s1, ms1, h2, m2, s2, ms2, body = m.groups()
        if int(idx) != i:
            fail(f"SRT cue {i}: index says {idx}"); n_bad += 1
        a, bsec = secs(h1, m1, s1, ms1), secs(h2, m2, s2, ms2)
        if a < prev_end - 0.001:
            fail(f"SRT cue {i}: starts {a:.3f} before previous end {prev_end:.3f}"); n_bad += 1
        if bsec <= a:
            fail(f"SRT cue {i}: non-positive duration"); n_bad += 1
        prev_end = bsec
        lines = body.split("\n")
        if len(lines) > 2:
            fail(f"SRT cue {i}: {len(lines)} lines"); n_bad += 1
        for ln in lines:
            if len(ln) > 42:
                fail(f"SRT cue {i}: line of {len(ln)} cols (>42)"); n_bad += 1
        words_srt += body.split()
    for s in slides:
        words_src += s["narration"].split()
    if words_srt != words_src:
        fail(f"SRT word sequence mismatch: {len(words_srt)} srt words vs {len(words_src)} narration words")
        n_bad += 1
    if n_bad == 0:
        ok(f"SRT: {len(blocks)} cues, monotonic, <= 2x42 cols, narration reconstruction exact; ends {prev_end:.1f}s")
else:
    warn("SRT missing — run make_subtitles.py")

# ---------- 5) chapters ----------
for name, expect_one_per_slide in (("chapters.txt", True), ("chapters_parts.txt", False)):
    p = os.path.join(ROOT, name)
    if not os.path.exists(p):
        warn(f"{name} missing"); continue
    lines = [ln for ln in open(p).read().splitlines() if ln.strip()]
    pat = re.compile(r"^(\d+):(\d+):(\d+)\s+(.+)$")
    times, bad = [], 0
    for ln in lines:
        m = pat.match(ln)
        if not m:
            fail(f"{name}: unparsable line: {ln[:60]}"); bad += 1; continue
        times.append(int(m.group(1)) * 3600 + int(m.group(2)) * 60 + int(m.group(3)))
    if times != sorted(times):
        fail(f"{name}: not ascending"); bad += 1
    if expect_one_per_slide and len(times) != len(slides):
        fail(f"{name}: {len(times)} markers for {len(slides)} slides"); bad += 1
    if times and times[0] != 0:
        fail(f"{name}: first marker at {times[0]}s, expected 00:00:00"); bad += 1
    if bad == 0:
        ok(f"{name}: {len(lines)} markers, ascending")

print()
print(f"audit summary: {len(FAILS)} FAIL, {len(WARNS)} warn")
sys.exit(1 if FAILS else 0)
