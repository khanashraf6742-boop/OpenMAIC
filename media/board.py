"""
Whiteboard renderer for the CCS (Conduct) Rules 1964 explainer.

Handwritten look: Kalam (body) + Caveat (notes), warm paper, ink strokes that are
"written" progressively while the narration plays, with a moving Pen dot.

    python board.py 3          # render only scene 3 (needs its audio)
"""
from __future__ import annotations

import os
import random
import subprocess
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 1920, 1080
MARGIN_X = 120
HERE = os.path.dirname(os.path.abspath(__file__))
FONT_DIR = os.path.join(HERE, "fonts")

INK = (36, 41, 46)
BLUE = (28, 78, 121)
RED = (150, 42, 33)
MARKER = (255, 226, 122)
PAPER = (252, 250, 244)

_FONT_CACHE: dict[tuple[str, int], ImageFont.FreeTypeFont] = {}


def font(fam: str, size: int):
    key = (fam, int(size))
    if key in _FONT_CACHE:
        return _FONT_CACHE[key]
    path = {
        "k": "Kalam-Regular.ttf",
        "kb": "Kalam-Bold.ttf",
        "kl": "Kalam-Light.ttf",
        "cb": "Caveat-Variable.ttf",
        "c": "Caveat-Variable.ttf",
    }[fam]
    f = ImageFont.truetype(os.path.join(FONT_DIR, path), int(size))
    if fam in ("cb", "c"):
        try:
            f.set_variation_by_axes([700 if fam == "cb" else 500])
        except Exception:
            pass
    _FONT_CACHE[key] = f
    return f


# --------------------------------------------------------------------------- #
# paper
# --------------------------------------------------------------------------- #
def make_paper() -> Image.Image:
    rng = np.random.default_rng(7)
    base = np.zeros((H, W, 3), dtype=np.float32)
    base[:] = PAPER
    # fibre noise
    noise = rng.normal(0, 2.4, (H, W, 1)).astype(np.float32)
    base += noise
    # soft mottling
    small = rng.normal(0, 1, (H // 8, W // 8)).astype(np.float32)
    mott = np.array(Image.fromarray((small * 12 + 128).clip(0, 255).astype(np.uint8))
                    .resize((W, H), Image.BICUBIC), dtype=np.float32) - 128
    base += mott[:, :, None] * 0.35
    # vignette
    yy, xx = np.mgrid[0:H, 0:W]
    d = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2)
    vig = np.clip(1 - 0.10 * np.clip(d - 0.55, 0, 2), 0.85, 1)
    base *= vig[:, :, None]
    img = Image.fromarray(np.clip(base, 0, 255).astype(np.uint8), "RGB")
    d = ImageDraw.Draw(img)
    # faint margin rule
    d.line((MARGIN_X - 46, 150, MARGIN_X - 46, H - 70), fill=(214, 206, 192), width=2)
    return img


PAPER_IMG = make_paper()


# --------------------------------------------------------------------------- #
# strokes
# --------------------------------------------------------------------------- #
class Stroke:
    __slots__ = ("kind", "text", "box", "lines", "fsize", "fam", "weight", "icon", "tint",
                 "img")

    def __init__(self, kind, text, box, lines=None, fsize=40, fam="k", weight=1.0,
                 icon=None, tint=None, img=None):
        self.kind = kind
        self.text = text
        self.box = box
        self.lines = lines or [text]
        self.fsize = fsize
        self.fam = fam
        self.weight = weight
        self.icon = icon
        self.tint = tint
        self.img = img


def lh_for(fam: str, size: int) -> int:
    """Line height that keeps ascenders and descenders inside the cropped layer."""
    return int(size * (1.66 if fam == "cb" else 1.55))


def wrap(text, fnt, maxw, draw):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= maxw or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def doodle(kind: str, size: int, color=INK) -> Image.Image:
    s = size
    img = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    m = s * 0.14
    lw = max(3, int(s * 0.045))
    c = color + (255,)
    if kind == "scale":
        d.line((s / 2, m, s / 2, s - m * 1.3), fill=c, width=lw)
        d.line((m, s * 0.32, s - m, s * 0.32), fill=c, width=lw)
        d.line((m, s * 0.32, m * 0.6, s * 0.62), fill=c, width=lw)
        d.line((m * 0.6, s * 0.62, m * 1.8, s * 0.62), fill=c, width=lw)
        d.line((s - m, s * 0.32, s - m * 1.4, s * 0.62), fill=c, width=lw)
        d.line((s - m * 1.4, s * 0.62, s - m * 0.55, s * 0.62), fill=c, width=lw)
        d.line((m, s - m * 0.9, s - m, s - m * 0.9), fill=c, width=lw)
    elif kind == "gift":
        d.rectangle((m, s * 0.45, s - m, s - m), outline=c, width=lw)
        d.rectangle((m * 0.72, s * 0.30, s - m * 0.72, s * 0.47), outline=c, width=lw)
        d.line((s / 2, s * 0.30, s / 2, s - m), fill=c, width=lw)
        d.arc((s * 0.28, m * 0.8, s / 2, s * 0.34), 200, 340, fill=c, width=lw)
        d.arc((s / 2, m * 0.8, s * 0.72, s * 0.34), 200, 340, fill=c, width=lw)
    elif kind == "coin":
        for yy in (0.72, 0.55, 0.38):
            d.ellipse((s * 0.18, s * (yy - 0.07), s * 0.82, s * (yy + 0.12)), outline=c, width=lw)
        d.text((s * 0.40, s * 0.16), "Rs", fill=c, font=font("kb", int(s * 0.2)))
    elif kind == "house":
        d.line((m, s * 0.5, s / 2, m), fill=c, width=lw)
        d.line((s / 2, m, s - m, s * 0.5), fill=c, width=lw)
        d.rectangle((m * 1.35, s * 0.5, s - m * 1.35, s - m * 0.8), outline=c, width=lw)
        d.rectangle((s * 0.42, s * 0.66, s * 0.58, s - m * 0.8), outline=c, width=lw)
    elif kind == "doc":
        d.rounded_rectangle((s * 0.24, m, s * 0.76, s - m), radius=4, outline=c, width=lw)
        for i in range(4):
            y = s * (0.30 + i * 0.14)
            d.line((s * 0.33, y, s * (0.67 - 0.05 * (i % 2)), y), fill=c, width=max(2, lw - 1))
    elif kind == "ban":
        d.ellipse((m, m, s - m, s - m), outline=c, width=lw)
        d.line((m * 1.6, m * 1.6, s - m * 1.6, s - m * 1.6), fill=c, width=lw)
    elif kind == "check":
        d.ellipse((m, m, s - m, s - m), outline=c, width=lw)
        d.line((s * 0.3, s * 0.52, s * 0.45, s * 0.68), fill=c, width=lw + 1)
        d.line((s * 0.45, s * 0.68, s * 0.72, s * 0.33), fill=c, width=lw + 1)
    elif kind == "star":
        cx, cy, r = s / 2, s / 2, s * 0.4
        pts = []
        for k in range(10):
            ang = -np.pi / 2 + k * np.pi / 5
            rr = r if k % 2 == 0 else r * 0.45
            pts.append((cx + rr * np.cos(ang), cy + rr * np.sin(ang)))
        d.polygon(pts, outline=c, width=lw)
    elif kind == "clock":
        d.ellipse((m, m, s - m, s - m), outline=c, width=lw)
        d.line((s / 2, s / 2, s / 2, s * 0.28), fill=c, width=lw)
        d.line((s / 2, s / 2, s * 0.68, s * 0.56), fill=c, width=lw)
    elif kind == "warn":
        d.polygon([(s / 2, m), (s - m * 0.8, s - m), (m * 0.8, s - m)], outline=c, width=lw)
        d.line((s / 2, s * 0.38, s / 2, s * 0.66), fill=c, width=lw)
        d.ellipse((s / 2 - lw / 2, s * 0.72, s / 2 + lw / 2, s * 0.72 + lw), fill=c)
    elif kind == "id":
        d.rounded_rectangle((m, s * 0.16, s - m, s - m * 0.9), radius=6, outline=c, width=lw)
        d.ellipse((s * 0.3, s * 0.3, s * 0.46, s * 0.46), outline=c, width=lw)
        d.line((s * 0.56, s * 0.34, s - m * 0.4, s * 0.34), fill=c, width=lw)
        d.line((s * 0.56, s * 0.44, s - m * 0.6, s * 0.44), fill=c, width=lw)
        d.line((s * 0.3, s * 0.6, s - m * 0.5, s * 0.6), fill=c, width=lw)
    else:  # arrow
        d.line((m, s * 0.6, s - m, s * 0.4), fill=c, width=lw)
        d.line((s - m, s * 0.4, s - m * 1.7, s * 0.28), fill=c, width=lw)
        d.line((s - m, s * 0.4, s - m * 1.6, s * 0.56), fill=c, width=lw)
    return img


# --------------------------------------------------------------------------- #
# layout
# --------------------------------------------------------------------------- #
def layout(scene: dict) -> list[Stroke]:
    probe = ImageDraw.Draw(Image.new("RGB", (10, 10)))
    content_w = W - 2 * MARGIN_X
    chosen = None
    for scale in (1.5, 1.42, 1.34, 1.26, 1.18, 1.1, 1.02, 0.94, 0.86, 0.78,
                  0.70, 0.64, 0.58, 0.53, 0.48, 0.44):
        strokes, bottom = _place(scene, scale, probe, content_w)
        chosen = (scale, strokes, bottom)
        if bottom <= H - 165:
            break
    scale, strokes, bottom = chosen
    # never let content run into the progress bar at the foot of the board
    if bottom > H - 120:
        for st in strokes:
            x0, y0, x1, y1 = st.box
            st.box = (x0, y0 - min(70, bottom - (H - 120)), x1, y1 - min(70, bottom - (H - 120)))
        bottom -= min(70, bottom - (H - 120))
    shift = max(0.0, min((H - 175 - bottom) * 0.5, 150))
    if shift > 0.5:
        for st in strokes:
            x0, y0, x1, y1 = st.box
            st.box = (x0, y0 + shift, x1, y1 + shift)
    return strokes


def _place(scene, scale, probe, content_w):
    out: list[Stroke] = []
    title = scene["title"]
    tsize = max(50, min(96, int(68 * scale)))
    tf = font("cb", tsize)
    icon = scene.get("icon")
    tmax = content_w - (180 if icon else 0)
    tlines = wrap(title, tf, tmax - 30, probe)
    while len(tlines) > 2 and tsize > 44:
        tsize -= 4
        tf = font("cb", tsize)
        tlines = wrap(title, tf, tmax - 30, probe)
    th = int(tsize * 1.14) * len(tlines)
    out.append(Stroke("title", title, (MARGIN_X, 236, MARGIN_X + tmax, 236 + th),
                      lines=tlines, fsize=tsize, fam="cb", weight=len(title) * 0.9 + 40,
                      icon=icon))
    y = 236 + th + int(40 * scale)

    fig_els = []
    if scene.get("fig") and scene["fig"].get("type") != "timeline":
        import fig as figmod
        import figures
        spec = getattr(figures, scene["fig"]["id"])
        fig_els, fh = figmod.build(spec, content_w, scale * spec.get("tscale", 1.0))
        for img, (fx, fy), wgt in fig_els:
            out.append(Stroke("fig", "", (MARGIN_X + fx, y + fy,
                                          MARGIN_X + fx + img.width, y + fy + img.height),
                              weight=wgt, img=img))
        y += fh + int(26 * scale)

    if scene.get("fig") and scene["fig"].get("type") == "timeline":
        import fig as figmod
        import figures
        spec = getattr(figures, scene["fig"]["id"])
        fig_els, fh = figmod.build(spec, content_w, scale * spec.get("tscale", 1.0))
        for img, (fx, fy), wgt in fig_els:
            out.append(Stroke("fig", "", (MARGIN_X + fx, y + fy,
                                          MARGIN_X + fx + img.width, y + fy + img.height),
                              weight=wgt, img=img))
        y += fh + int(24 * scale)

    blocks, bottom = _place_blocks(scene["blocks"], y, scale, probe, content_w)
    out.extend(blocks)
    return out, bottom


def _place_blocks(blocks, y, scale, probe, content_w):
    strokes: list[Stroke] = []
    for b in blocks:
        kind = b["kind"]
        text = b.get("text", "")
        icon = b.get("icon")
        if kind == "h":
            size = max(30, int(48 * scale))
            f = font("kb", size)
            lines = wrap(text, f, content_w - 70, probe)
            lh = int(size * 1.28)
            strokes.append(Stroke("h", text, (MARGIN_X, y, W - MARGIN_X, y + lh * len(lines)),
                                  lines=lines, fsize=size, fam="kb",
                                  weight=len(text) + 26))
            y += lh * len(lines) + int(30 * scale)
        elif kind in ("b", "n", "q", "k", "c", "t"):
            base = {"b": 38, "n": 36, "q": 39, "k": 41, "c": 40, "t": 35}[kind]
            size = max(20, int(base * scale))
            fam = "cb" if kind in ("n", "q") else ("kb" if kind in ("k", "c") else "k")
            f = font(fam, size)
            indent = {"b": 62, "t": 62}.get(kind, 26)
            usable = content_w - indent - (70 if icon else 14)
            lines = wrap(text, f, usable, probe)
            lh = lh_for(fam, size)
            pad = 14 if kind in ("k", "c", "q", "n") else 0
            h = lh * len(lines) + pad * 2
            strokes.append(Stroke(kind, text, (MARGIN_X, y, W - MARGIN_X, y + h),
                                  lines=lines, fsize=size, fam=fam,
                                  weight=float(len(text)) + 16, icon=icon))
            y += h + int((22 if kind == "n" else 18) * scale)
        elif kind == "sp":
            y += int(b.get("h", 24) * scale)
    return strokes, y


# --------------------------------------------------------------------------- #
# drawing one stroke into a cropped RGBA layer
# --------------------------------------------------------------------------- #
def stroke_layer(st: Stroke, rng: random.Random):
    x0, y0, x1, y1 = [int(v) for v in st.box]
    w, h = max(4, x1 - x0), max(4, y1 - y0)
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    pad = int(18 * st.fsize / 40) if st.kind in ("k", "c", "q", "n") else 0
    color = INK
    if st.kind == "h":
        color = BLUE
    elif st.kind == "q":
        color = BLUE
    elif st.kind == "c":
        color = RED

    if st.kind in ("c", "k", "q", "n"):
        # marker wash behind the text, slightly rotated by drawing a rotated rect
        if st.kind == "n":
            wash = Image.new("RGBA", (w, h), (0, 0, 0, 0))
            wd = ImageDraw.Draw(wash)
            wd.rounded_rectangle((2, 4, w - 4, h - 4), radius=14,
                                 fill=MARKER + (70,))
            img = Image.alpha_composite(img, wash)
            d = ImageDraw.Draw(img)
        elif st.kind in ("c", "k"):
            wash = Image.new("RGBA", (w, h), (0, 0, 0, 0))
            wd = ImageDraw.Draw(wash)
            wd.rounded_rectangle((2, 2, w - 3, h - 3), radius=16,
                                 fill=(MARKER + (58,)) if st.kind == "k" else (240, 236, 226, 150))
            img = Image.alpha_composite(img, wash)
            d = ImageDraw.Draw(img)

    f = font(st.fam, st.fsize)
    lh = lh_for(st.fam, st.fsize)
    tx = pad
    if st.icon and st.kind == "title":
        ic = doodle(st.icon, int(st.fsize * 1.25), color)
        img.alpha_composite(ic, (w - ic.width - 6, 0))
        w -= 0
    if st.icon and st.kind != "title":
        ic = doodle(st.icon, int(st.fsize * 1.25), color)
        img.alpha_composite(ic, (0, pad + 2))
        tx = int(st.fsize * 1.45)

    if st.kind == "b":
        cy = lh // 2 + 8
        d.line((14, cy, 42, cy), fill=color + (255,), width=4)
        d.ellipse((20, cy - 4, 28, cy + 4), fill=color + (255,))
        tx = 56
    for i, ln in enumerate(st.lines):
        jitter = rng.uniform(-0.6, 0.6) if st.kind != "title" else 0
        d.text((tx, pad + i * lh + jitter), ln, font=f, fill=color + (255,))
    if st.kind == "title":
        # hand underline
        yy = h - 3
        d.line((4, yy, w * 0.62, yy - 2), fill=BLUE + (170,), width=4)
        d.line((4, yy + 5, w * 0.44, yy + 3), fill=BLUE + (110,), width=3)
    return img, (x0, y0)


# --------------------------------------------------------------------------- #
# header
# --------------------------------------------------------------------------- #
def header_layer(header: dict) -> Image.Image:
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    hf = font("kb", 30)
    d.text((MARGIN_X, 62), header.get("left", ""), font=hf, fill=(126, 132, 138, 255))
    right = header.get("right", "")
    tw = d.textlength(right, font=hf)
    d.text((W - MARGIN_X - tw, 62), right, font=hf, fill=(126, 132, 138, 255))
    d.line((MARGIN_X, 112, W - MARGIN_X, 110), fill=(200, 196, 188, 255), width=2)
    n = header.get("chapters", 0)
    if n:
        cur = header.get("chapter", 0)
        span = 44 if n <= 10 else max(18, int(44 * 10 / n))
        x = MARGIN_X
        for i in range(n):
            col = (52, 96, 140, 255) if i <= cur else (219, 215, 207, 255)
            d.rounded_rectangle((x, 1012, x + span, 1024), radius=6, fill=col)
            x += span + 10
    return img


# --------------------------------------------------------------------------- #
# render
# --------------------------------------------------------------------------- #
def ffmpeg_bin() -> str:
    try:
        import imageio_ffmpeg

        return imageio_ffmpeg.get_ffmpeg_exe()
    except Exception:
        return "ffmpeg"


def render_scene(scene: dict, audio: str, audio_dur: float, out_path: str,
                 header: dict, fps: int = 25, crf: int = 24):
    strokes = layout(scene)
    hdr = header_layer(header)
    base = np.asarray(PAPER_IMG, dtype=np.uint8).copy()
    hb = np.asarray(hdr)
    ha = hb[:, :, 3:4].astype(np.float32) / 255.0
    base = (base.astype(np.float32) * (1 - ha) + hb[:, :, :3].astype(np.float32) * ha
            ).astype(np.uint8)

    rng = random.Random(11)
    layers = []
    for st in strokes:
        if st.kind == "fig" and st.img is not None:
            layers.append((np.asarray(st.img), (int(st.box[0]), int(st.box[1])), st.weight, True))
            continue
        img, pos = stroke_layer(st, rng)
        layers.append((np.asarray(img), pos, st.weight, False))

    total_w = sum(w for _, _, w, _f in layers)
    dur = max(audio_dur + 0.35, 3.0)
    draw_span = max(2.0, dur * 0.93)
    t = 0.0
    timeline = []
    for _, _, w, _f in layers:
        d = max(0.45, draw_span * (w / total_w))
        timeline.append((t, t + d))
        t += d
    # scale to fill the draw span exactly
    k = draw_span / max(t, 1e-6)
    timeline = [(a * k, b * k) for a, b in timeline]

    nframes = int(round(dur * fps))
    cmd = [ffmpeg_bin(), "-y", "-loglevel", "error",
           "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(fps), "-i", "-",
           "-i", audio,
           "-c:v", "libx264", "-preset", "veryfast", "-crf", str(crf), "-tune", "animation",
           "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k", "-ar", "48000", "-shortest",
           out_path]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for fi in range(nframes):
        now = fi / fps
        frame = base.copy()
        for (npa, (x0, y0), w, is_fig), (s0, s1) in zip(layers, timeline):
            if now < s0:
                break
            p = 1.0 if now >= s1 else (now - s0) / max(s1 - s0, 1e-6)
            lh, lw = npa.shape[:2]
            rows = max(1, int(round(lh * p)))
            src = npa[:rows]
            a = src[:, :, 3:4].astype(np.float32) / 255.0
            if is_fig:
                a = a * min(1.0, 0.25 + p * 1.1)
            y1 = min(H, y0 + rows)
            x1 = min(W, x0 + lw)
            rows = y1 - y0
            if rows <= 0:
                continue
            dst = frame[y0:y1, x0:x1].astype(np.float32)
            s = src[:rows, :x1 - x0, :3].astype(np.float32)
            aa = a[:rows, :x1 - x0]
            frame[y0:y1, x0:x1] = (dst * (1 - aa) + s * aa).astype(np.uint8)
        proc.stdin.write(frame.tobytes())
    proc.stdin.close()
    proc.wait()
    return dur, len(strokes)


def main():
    import build

    idx = [int(a) for a in sys.argv[1:]] or list(range(len(build.SCENES)))
    os.makedirs(build.SEG, exist_ok=True)
    for i in idx:
        s = dict(build.SCENES[i])
        audio = os.path.join(build.AUDIO, f"scene{i:02d}.m4a")
        dur, n = render_scene(s, audio, build.audio_dur(audio),
                              os.path.join(build.SEG, f"seg{i:02d}.mp4"),
                              {"left": "CCS (Conduct) Rules, 1964",
                               "right": f"Part {i + 1} of {len(build.SCENES)}",
                               "chapter": s.get("chapter", 0), "chapters": 9})
        print(f"scene {i}: {dur / 60:.2f} min, {n} strokes")


if __name__ == "__main__":
    sys.path.insert(0, HERE)
    main()
