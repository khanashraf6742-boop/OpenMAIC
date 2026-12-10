"""
Figures for the CCS (Conduct) Rules explainer: tables, flowcharts, comparison
charts and timelines, drawn in the same hand-written ink style as the boards.

Each builder returns (elements, height) where an element is
    (PIL.Image RGBA, (x, y), weight)
in page coordinates, already offset by the box origin. Elements are revealed in
order by the renderer, so a table fills row by row and a flowchart node by node.
"""
from __future__ import annotations

import random

from PIL import Image, ImageDraw

from board import BLUE, H, INK, MARKER, RED, W, font, wrap

GRID = (150, 146, 138)
SOFT = (232, 226, 212)
PAPER = (252, 250, 244)


# --------------------------------------------------------------------------- #
# primitives
# --------------------------------------------------------------------------- #
def _layer(w, h):
    img = Image.new("RGBA", (max(2, int(w)), max(2, int(h))), (0, 0, 0, 0))
    return img, ImageDraw.Draw(img)


def hand_rect(d, box, color=INK, width=3, rng=None, fill=None, radius=8):
    """Slightly wobbly rectangle that reads as hand drawn."""
    rng = rng or random.Random(1)
    x0, y0, x1, y1 = box
    if fill:
        d.rounded_rectangle((x0 + 1, y0 + 1, x1 - 1, y1 - 1), radius=radius, fill=fill)
    pts = [(x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, y0)]
    for i in range(4):
        ax, ay = pts[i]
        bx, by = pts[i + 1]
        steps = 6
        prev = (ax, ay)
        for s in range(1, steps + 1):
            t = s / steps
            jx = rng.uniform(-1.1, 1.1) if 0 < s < steps else 0
            jy = rng.uniform(-1.1, 1.1) if 0 < s < steps else 0
            nx, ny = ax + (bx - ax) * t + jx, ay + (by - ay) * t + jy
            d.line((prev[0], prev[1], nx, ny), fill=color + (255,), width=width)
            prev = (nx, ny)


def arrow(d, p0, p1, color=INK, width=3, head=11):
    d.line((p0[0], p0[1], p1[0], p1[1]), fill=color + (255,), width=width)
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]
    ln = max(1e-3, (dx * dx + dy * dy) ** 0.5)
    ux, uy = dx / ln, dy / ln
    px, py = -uy, ux
    a = (p1[0] - ux * head + px * head * 0.55, p1[1] - uy * head + py * head * 0.55)
    b = (p1[0] - ux * head - px * head * 0.55, p1[1] - uy * head - py * head * 0.55)
    d.line((a[0], a[1], p1[0], p1[1], b[0], b[1]), fill=color + (255,), width=width)


def _blit_text(img, xy, lines, fnt, color, lh, align="left", maxw=None):
    d = ImageDraw.Draw(img)
    for i, ln in enumerate(lines):
        tw = d.textlength(ln, font=fnt)
        x = xy[0]
        if align == "center" and maxw:
            x = xy[0] + (maxw - tw) / 2
        elif align == "right" and maxw:
            x = xy[0] + (maxw - tw)
        d.text((x, xy[1] + i * lh), ln, font=fnt, fill=color + (255,))


def _text_block(text, fam, size, maxw, color=INK, pad=10, align="left", bold_bg=None):
    f = font(fam, size)
    probe = ImageDraw.Draw(Image.new("RGB", (8, 8)))
    lines = wrap(text, f, int(maxw - 2 * pad), probe)
    lh = int(size * (1.5 if fam != "cb" else 1.62))
    w = int(maxw)
    h = int(lh * len(lines) + 2 * pad)
    img, d = _layer(w, h)
    if bold_bg:
        d.rounded_rectangle((0, 0, w - 1, h - 1), radius=10, fill=bold_bg + (255,))
    _blit_text(img, (pad, pad - 2), lines, f, color, lh, align=align, maxw=w - 2 * pad)
    return img, h


# --------------------------------------------------------------------------- #
# table
# --------------------------------------------------------------------------- #
def table(spec, width, scale=1.0):
    """spec: {cols:[w...], head:[...], rows:[[...]], notes:[...], title}"""
    rng = random.Random(7)
    fs = max(17, int(30 * scale))
    fh = font("kb", fs)
    fb = font("k", fs)
    probe = ImageDraw.Draw(Image.new("RGB", (8, 8)))
    cols = spec["cols"]
    tot = sum(cols)
    cw = [int(width * c / tot) for c in cols]
    els = []
    pad = int(9 * scale)
    y = 0

    head_lines = [wrap(t, fh, cw[i] - 2 * pad, probe) for i, t in enumerate(spec["head"])]
    hh = max(len(x) for x in head_lines) * int(fs * 1.45) + 2 * pad
    img, d = _layer(width, hh)
    hand_rect(d, (1, 1, width - 2, hh - 1), INK, 3, rng, fill=SOFT)
    x = 0
    for i, lines in enumerate(head_lines):
        _blit_text(img, (x + pad, pad - 2), lines, fh, INK, int(fs * 1.45))
        if i:
            d.line((x, 2, x, hh - 2), fill=GRID + (255,), width=2)
        x += cw[i]
    els.append((img, (0, 0), 26 + 10 * len(spec["head"])))
    y += hh

    for r_i, row in enumerate(spec["rows"]):
        cell_lines = [wrap(t, fb, cw[i] - 2 * pad, probe) for i, t in enumerate(row)]
        rh = max(len(x) for x in cell_lines) * int(fs * 1.42) + 2 * pad
        img, d = _layer(width, rh)
        tint = (255, 246, 214) if r_i % 2 == 0 else None
        if tint:
            d.rounded_rectangle((2, 1, width - 3, rh - 2), radius=6, fill=tint + (255,))
        d.line((2, rh - 1, width - 3, rh - 1), fill=GRID + (200,), width=2)
        x = 0
        for i, lines in enumerate(cell_lines):
            _blit_text(img, (x + pad, pad - 2), lines, fb, INK, int(fs * 1.42))
            if i:
                d.line((x, 2, x, rh - 2), fill=GRID + (150,), width=2)
            x += cw[i]
        els.append((img, (0, y), 20 + 10 * len(row)))
        y += rh

    for note in spec.get("notes", []):
        img, nh = _text_block(note, "cb", max(16, int(26 * scale)), width, BLUE, pad=int(6 * scale))
        img2, d = _layer(width, nh)
        d.rounded_rectangle((0, 1, width - 1, nh - 2), radius=10, fill=MARKER + (90,))
        img2.alpha_composite(img, (0, 0))
        els.append((img2, (0, y + 6), 40))
        y += nh + 12
    return els, y


# --------------------------------------------------------------------------- #
# flowchart
# --------------------------------------------------------------------------- #
def flow(spec, width, scale=1.0):
    """spec: {nodes:[{id,text,kind,x,y,w,h,color}], edges:[{a,b,label,side}]}"""
    fs = max(20, int(30 * scale))
    rng = random.Random(11)
    shape = {"box": (0, 0, 26, 0), "dec": (0, 0, 30, 0), "end": (0, 0, 30, 0)}
    maxy = 0
    els = []
    placed = {}
    for node in spec["nodes"]:
        x, y, w, h = node["x"], node["y"], node["w"], node["h"]
        col = node.get("color", INK)
        img, d = _layer(w, h)
        if node["kind"] == "dec":
            d.polygon([(w / 2, 2), (w - 3, h / 2), (w / 2, h - 2), (3, h / 2)],
                      outline=col + (255,), width=3, fill=(255, 249, 228, 255))
        elif node["kind"] == "end":
            d.rounded_rectangle((3, 3, w - 4, h - 4), radius=int(h / 2),
                                outline=col + (255,), width=3, fill=(232, 240, 246, 255))
        else:
            fill = (255, 249, 228, 255) if node.get("highlight") else (250, 249, 244, 255)
            hand_rect(d, (3, 3, w - 4, h - 4), col, 3, rng, fill=fill)
        f = font("kb" if node.get("bold") else "k", fs)
        probe = ImageDraw.Draw(Image.new("RGB", (8, 8)))
        inner = int(w * 0.52) if node["kind"] == "dec" else w - 30
        lines = wrap(node["text"], f, inner, probe)
        lh = int(fs * 1.4)
        ty = (h - lh * len(lines)) / 2
        for li, ln in enumerate(lines):
            tw = probe.textlength(ln, font=f)
            img_d = ImageDraw.Draw(img)
            img_d.text(((w - tw) / 2, ty + li * lh), ln, font=f, fill=col + (255,))
        els.append((img, (x, y), 30 + len(node["text"]) * 0.2))
        placed[node["id"]] = (x, y, w, h, node)
        maxy = max(maxy, y + h)

    for e in spec["edges"]:
        ax, ay, aw, ah, a = placed[e["a"]]
        bx, by, bw, bh, b = placed[e["b"]]
        path = None
        if e.get("side") == "v":
            p0 = (ax + aw / 2, ay + ah)
            p1 = (bx + bw / 2, by)
        elif e.get("side") == "h":
            p0 = (ax + aw, ay + ah / 2)
            p1 = (bx, by + bh / 2)
        elif e.get("side") == "hback":
            p0 = (ax, ay + ah / 2)
            p1 = (bx + bw, by + bh / 2)
        else:
            p0 = (ax + aw / 2, ay + ah)
            p1 = (bx + bw / 2, by)
        if abs(p0[0] - p1[0]) > 2 and abs(p0[1] - p1[1]) > 2:
            mx = (p0[0] + p1[0]) / 2
            path = [p0, (mx, p0[1]), (mx, p1[1]), p1]
        x0 = min(p0[0], p1[0]) - 40
        y0 = min(p0[1], p1[1]) - 24
        w = abs(p1[0] - p0[0]) + 80
        h = abs(p1[1] - p0[1]) + 48
        img, d = _layer(w, h)
        pp0 = (p0[0] - x0, p0[1] - y0)
        pp1 = (p1[0] - x0, p1[1] - y0)
        if path:
            pts = [(px - x0, py - y0) for px, py in path]
            d.line(pts[:-1], fill=e.get("color", INK) + (255,), width=3, joint="curve")
            arrow(d, pts[-2], pts[-1], e.get("color", INK), 3)
        else:
            arrow(d, pp0, pp1, e.get("color", INK), 3)
        if e.get("label"):
            f = font("cb", max(15, int(23 * scale)))
            tw = d.textlength(e["label"], font=f)
            lx = (pp0[0] + pp1[0]) / 2 - tw / 2
            ly = (pp0[1] + pp1[1]) / 2 - int(fs * 0.9)
            d.rectangle((lx - 4, ly - 2, lx + tw + 4, ly + int(fs * 1.5)), fill=PAPER + (255,))
            d.text((lx, ly), e["label"], font=f, fill=RED + (255,))
        els.append((img, (int(x0), int(y0)), 16))
        maxy = max(maxy, int(y0 + h))
    return els, maxy


# --------------------------------------------------------------------------- #
# comparison chart
# --------------------------------------------------------------------------- #
def compare(spec, width, scale=1.0):
    """spec: {left,right,rows:[(aspect, l, r)], title}"""
    fs = max(16, int(27 * scale))
    pad = int(10 * scale)
    cols = [0.22, 0.39, 0.39]
    cw = [int(width * c) for c in cols]
    els = []
    probe = ImageDraw.Draw(Image.new("RGB", (8, 8)))
    y = 0

    # header
    hh = int(fs * 2.5)
    img, d = _layer(width, hh)
    d.rounded_rectangle((2, 2, cw[0] - 6, hh - 4), radius=10, fill=SOFT + (255,))
    d.rounded_rectangle((cw[0] + 4, 2, cw[0] + cw[1] - 6, hh - 4), radius=10, fill=(214, 230, 240, 255))
    d.rounded_rectangle((cw[0] + cw[1] + 4, 2, width - 2, hh - 4), radius=10,
                        fill=(240, 224, 214, 255))
    fh = font("kb", fs)
    for i, (t, col) in enumerate(((spec.get("aspect", "Aspect"), INK),
                                  (spec["left"], BLUE), (spec["right"], RED))):
        x = sum(cw[:i]) + pad
        lines = wrap(t, fh, cw[i] - 2 * pad, probe)
        _blit_text(img, (x, (hh - int(fs * 1.4) * len(lines)) / 2), lines, fh, col, int(fs * 1.4))
    els.append((img, (0, 0), 40))
    y += hh + int(6 * scale)

    for r_i, (aspect, l, r) in enumerate(spec["rows"]):
        cell = [wrap(aspect, font("kb", fs), cw[0] - 2 * pad, probe),
                wrap(l, font("k", fs), cw[1] - 2 * pad, probe),
                wrap(r, font("k", fs), cw[2] - 2 * pad, probe)]
        rh = max(len(c) for c in cell) * int(fs * 1.42) + 2 * pad
        img, d = _layer(width, rh)
        if r_i % 2 == 0:
            d.rounded_rectangle((2, 1, width - 3, rh - 2), radius=8, fill=(255, 246, 214, 255))
        d.line((2, rh - 1, width - 3, rh - 1), fill=GRID + (170,), width=2)
        for i, lines in enumerate(cell):
            fam = "kb" if i == 0 else "k"
            col = INK if i == 0 else (BLUE if i == 1 else RED)
            _blit_text(img, (sum(cw[:i]) + pad, pad - 2), lines, font(fam, fs), col, int(fs * 1.42))
        els.append((img, (0, y), 24 + len(l) * 0.1 + len(r) * 0.1))
        y += rh
    for note in spec.get("notes", []):
        img, nh = _text_block(note, "cb", max(16, int(26 * scale)), width, BLUE, pad=int(6 * scale))
        img2, d = _layer(width, nh)
        d.rounded_rectangle((0, 1, width - 1, nh - 2), radius=10, fill=MARKER + (100,))
        img2.alpha_composite(img, (0, 0))
        els.append((img2, (0, y + 6), 40))
        y += nh + 12
    return els, y


# --------------------------------------------------------------------------- #
# timeline
# --------------------------------------------------------------------------- #
def timeline(spec, width, scale=1.0):
    """spec: {items: [(when, what, color)]} - dates above, descriptions below."""
    fs = max(15, int(24 * scale))
    items = spec["items"]
    n = max(1, len(items))
    colw = width / n
    probe = ImageDraw.Draw(Image.new("RGB", (8, 8)))
    fdate = font("kb", fs)
    fdesc = font("cb", max(14, int(21 * scale)))

    def wrapped(text, f, maxw, px=None):
        lines = wrap(text, f, maxw - 12, probe)
        h = int(fs * 1.45) * len(lines) + 6
        img, d = _layer(maxw, h)
        _blit_text(img, (6, 3), lines, f, px or INK, int(fs * 1.45), align="center", maxw=maxw - 14)
        return img, h, lines

    # measure: tallest description and tallest date block over the whole chart
    dmax = 0
    for i, (when, what, col) in enumerate(items):
        _, dh, _ = wrapped(what, fdesc, int(colw - 26))
        dmax = max(dmax, dh)
    top_pad = int(fs * 1.5) + 18          # room for the date line above the axis
    desc_gap = 24
    axis_y = top_pad

    els = []
    img, d = _layer(width, 8)
    d.line((4, 4, width - 5, 4), fill=INK + (255,), width=4, joint="curve")
    els.append((img, (0, axis_y), 30))

    for i, (when, what, col) in enumerate(items):
        cx = colw * (i + 0.5)
        dot, dd = _layer(26, 26)
        dd.ellipse((2, 2, 22, 22), fill=col + (255,), outline=INK + (255,), width=2)
        els.append((dot, (int(cx - 12), axis_y - 12), 20))

        wtxt, wh, _ = wrapped(when, fdate, int(colw - 18), col)
        els.append((wtxt, (int(cx - (colw - 18) / 2), axis_y - 16 - wh), 26))

        dt, dh, _ = wrapped(what, fdesc, int(colw - 26))
        els.append((dt, (int(cx - (colw - 26) / 2), axis_y + desc_gap), 24))

        stem, sd = _layer(14, max(12, desc_gap - 2))
        sd.line((7, 2, 7, desc_gap - 4), fill=col + (255,), width=3)
        els.append((stem, (int(cx - 7), axis_y + 8), 12))

    return els, int(axis_y + desc_gap + dmax + 10)


# --------------------------------------------------------------------------- #
# entry point
# --------------------------------------------------------------------------- #
def build(spec, width, scale=1.0):
    kind = spec["type"]
    if kind == "table":
        return table(spec, width, scale)
    if kind == "flow":
        # scale node geometry to the requested width
        base = spec.get("w", 1560)
        g = 0.82 + 0.18 * scale            # geometry shrinks with the text
        k = width / base
        nodes = []
        for n in spec["nodes"]:
            m = dict(n)
            for key in ("x", "y", "w", "h"):
                m[key] = n[key] * k * g
            nodes.append(m)
        if spec.get("cx"):
            minx = min(n["x"] for n in nodes)
            maxx = max(n["x"] + n["w"] for n in nodes)
            dx = (width - (maxx - minx)) / 2 - minx
            for n in nodes:
                n["x"] += dx
        sp = dict(spec, nodes=nodes)
        els, h = flow(sp, width, scale)
        els = [(img, (x + int(off), y), w) for img, (x, y), w in els
               for off in [round(min(n2["x"] for n2 in nodes)) if spec.get("dx") else 0]]
        return els, h
    if kind == "compare":
        return compare(spec, width, scale)
    if kind == "timeline":
        return timeline(spec, width, scale)
    raise ValueError(kind)
