#!/usr/bin/env python3
"""Render whiteboard slides for the rebuilt CCS (Pension) Rules explainer."""
import json, math, os, random
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.abspath(__file__))
DATA = [os.path.join(ROOT, "script_a.json"), os.path.join(ROOT, "script_b.json")]
FRAMES = os.path.join(ROOT, "frames")
FONTS = os.path.join(ROOT, "assets", "fonts")
os.makedirs(FRAMES, exist_ok=True)
W, H = 1920, 1080
INK = (28, 28, 32)
BLUE = (31, 78, 140)
RED = (185, 55, 48)
GREEN = (35, 116, 74)
GRAY = (112, 112, 118)
PAPER = (252, 251, 247)

F_TITLE = lambda s: ImageFont.truetype(os.path.join(FONTS, "Kalam-Bold.ttf"), s)
F_KICK = lambda s: ImageFont.truetype(os.path.join(FONTS, "Kalam-Regular.ttf"), s)
F_BODY = lambda s: ImageFont.truetype(os.path.join(FONTS, "PatrickHand-Regular.ttf"), s)

def line(d, x1, y1, x2, y2, color=INK, width=4, seed=1):
    rng = random.Random(seed)
    d.line([x1 + rng.randint(-2,2), y1 + rng.randint(-2,2), x2 + rng.randint(-2,2), y2 + rng.randint(-2,2)], fill=color, width=width)

def squiggle(d, x1, x2, y, color=RED, seed=3):
    pts, x = [], x1
    rng = random.Random(seed)
    while x <= x2:
        pts.append((x, y + rng.choice([-3, -1, 1, 3])))
        x += 28
    d.line(pts, fill=color, width=5, joint="curve")

def paper():
    im = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(im)
    # faint marker dust and edge rule
    for i in range(0, W, 36):
        d.line([(i, 32), (i + 10, 32)], fill=(239,238,233), width=1)
    line(d, 0, 0, W-1, 0, BLUE, 6, 1); line(d, 0, 0, 0, H-1, BLUE, 6, 1)
    d.rounded_rectangle([18, 18, W-18, H-18], radius=2, outline=INK, width=3)
    return im, d

def draw_doc(d, x, y, scale=1.0, seed=5):
    w, h = int(118*scale), int(154*scale)
    rng = random.Random(seed)
    d.rounded_rectangle([x, y, x+w, y+h], radius=8, outline=BLUE, width=5, fill=(246,249,253))
    for i in range(4):
        yy = y + int(28*scale + i*24*scale)
        d.line([(x+18*scale, yy), (x+w-(18+i*14)*scale, yy)], fill=INK, width=3)
    d.polygon([(x+w-34*scale, y), (x+w, y+34*scale), (x+w-34*scale, y+34*scale)], outline=BLUE, width=4)

def draw_lamp(d, x, y, seed=8):
    rng = random.Random(seed)
    d.ellipse([x-64, y-52, x+64, y+52], outline=RED, width=6)
    d.line([(x-42, y), (x+42, y)], fill=RED, width=5)
    d.line([(x, y-38), (x, y+38)], fill=RED, width=5)
    for a in range(0, 360, 45):
        dx, dy = int(math.cos(math.radians(a))*86), int(math.sin(math.radians(a))*86)
        line(d, x+dx*.72, y+dy*.72, x+dx, y+dy, RED, 4, seed + a)

def wrap(d, text, font, maxw):
    words, lines, line_cur = text.split(), [], ""
    for word in words:
        trial = (line_cur + " " + word).strip()
        if d.textlength(trial, font=font) <= maxw:
            line_cur = trial
        else:
            if line_cur: lines.append(line_cur)
            line_cur = word
    if line_cur: lines.append(line_cur)
    return lines

def render(slide, idx, total):
    seed = idx * 97 + 11
    im, d = paper()
    # doodles are decorative, never cover text
    if idx % 3 == 0: draw_lamp(d, 1675, 180, seed)
    else: draw_doc(d, 1660, 105, 1.0, seed)
    d.text((70, 52), slide.get("kicker", "CCS (Pension) Rules, 2021").upper(), font=F_KICK(29), fill=BLUE)
    title = slide["title"]
    tfont = F_TITLE(46 if len(title) < 84 else 40)
    for i, tline in enumerate(wrap(d, title, tfont, 1530)):
        d.text((70, 96 + i*54), tline, font=tfont, fill=INK)
    squiggle(d, 70, 70 + min(760, d.textlength(title, font=tfont)), 100 + len(wrap(d, title, tfont, 1530))*54, RED, seed)
    y = 255
    bullets = slide.get("bullets", [])
    bfont = F_BODY(30)
    for i, bullet in enumerate(bullets):
        bullet = str(bullet)
        marker = "check" if i % 3 == 0 else ("arrow" if i % 3 == 1 else "dot")
        color = GREEN if marker == "check" else (BLUE if marker == "arrow" else RED)
        if marker == "check":
            d.line([(78, y + 17), (91, y + 30), (116, y + 2)], fill=color, width=6, joint="curve")
        elif marker == "arrow":
            d.line([(76, y + 16), (113, y + 16)], fill=color, width=6)
            d.line([(99, y + 3), (114, y + 16), (99, y + 29)], fill=color, width=6, joint="curve")
        else:
            d.ellipse([82, y + 7, 102, y + 27], outline=color, width=5)
        lines = wrap(d, bullet, bfont, 1630)
        for j, line_text in enumerate(lines):
            d.text((125, y + j*39), line_text, font=bfont, fill=INK)
        y += len(lines)*39 + 13
        if y > 900:
            d.text((74, 908), "…continued in narration", font=F_BODY(25), fill=GRAY)
            break
    d.line([(70, H-82), (W-70, H-82)], fill=(210,209,205), width=2)
    d.text((70, H-58), "CCS (Pension) Rules, 2021  ·  working explainer  ·  verify before acting", font=F_BODY(21), fill=GRAY)
    d.text((W-245, H-58), f"{idx:02d} / {total}", font=F_BODY(23), fill=GRAY)
    name = f"{slide['key']}.jpg"
    im.save(os.path.join(FRAMES, name), quality=94)

def main():
    slides = []
    for path in DATA:
        if os.path.exists(path): slides.extend(json.load(open(path)))
    total = len(slides)
    for i, slide in enumerate(slides, 1):
        render(slide, i, total)
    print(f"rendered {total} frames -> {FRAMES}")

if __name__ == "__main__": main()
