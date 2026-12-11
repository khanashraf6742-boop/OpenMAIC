#!/usr/bin/env python3
"""Whiteboard-style slide renderer v2 — sticky-note grid, callout stat notes, progress rail."""
import json, math, os, random
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.abspath(__file__))
import glob
DATA = sorted(glob.glob(os.path.join(ROOT, "script_*.json")))
FRAMES = os.path.join(ROOT, "frames")
FONTS = os.path.join(ROOT, "assets", "fonts")
os.makedirs(FRAMES, exist_ok=True)
W, H = 1920, 1080

INK    = (34, 33, 40)
PAPER  = (250, 248, 240)
CARD   = (255, 255, 255)
TEAL   = (18, 96, 110)
BLUE   = (33, 84, 155)
RED    = (178, 60, 50)
GREEN  = (30, 122, 78)
MUST   = (217, 161, 36)
ORANGE = (200, 113, 37)
SOFT   = (236, 233, 224)
GRAY   = (118, 116, 112)

F_KICK = lambda s: ImageFont.truetype(os.path.join(FONTS, "Kalam-Bold.ttf"), s)
F_TITLE= lambda s: ImageFont.truetype(os.path.join(FONTS, "Kalam-Bold.ttf"), s)
F_BODY = lambda s: ImageFont.truetype(os.path.join(FONTS, "PatrickHand-Regular.ttf"), s)
F_SMALL= lambda s: ImageFont.truetype(os.path.join(FONTS, "PatrickHand-Regular.ttf"), s)

CALLOUTS = {
 "01_rebuild_title": None,
 "02_bigpicture": ("13", "chapters in one\nretirement file"),
 "03_chapter_map": ("87", "rules across\n13 chapters"),
 "04_eligibility": ("31.12.2003", "the coverage\ndate line"),
 "05_qualifying_service": ("18 y / 5 y", "verification\nmilestones"),
 "06_pension_formula": ("50 %", "of emoluments or\navg. emoluments"),
 "07_gratuity": ("₹ 25 L", "gratuity ceiling\nfrom 01.01.2024"),
 "08_family_pension": ("30 / 50 %", "ordinary / enhanced\nfamily pension"),
 "09_procedure": ("T − 6 mo", "Form 6-A\nfiling deadline"),
 "10_faq_closing": ("40 %", "max commuted\n(restored in 15 yrs)"),
 "11_ch1_definition": ("Rule 2", "the gate that\ndecides coverage"),
 "12_ch2_conduct": ("Rule 8", "provisional only;\ngratuity stays frozen"),
 "13_ch3_counting": ("Rule 26", "verification ~\n18 yrs of service"),
 "14_suspension_resign": ("Rule 25", "past service revives\non reinstatement"),
 "15_ch4_emoluments": ("FR 9(21)", "what ‘emoluments’\nactually means"),
 "16_ch5_superannuation": ("R. 33 / 34", "superannuation vs\nvoluntary retirement"),
 "17_invalid_family_election": ("Rule 2(5)", "the NPS carve-out —\nverify the option"),
 "18_pension_types": ("Rule 44", "pension classes:\nordinary to invalid"),
 "19_gratuity_formula": ("₹ 25 L", "cap on gratuity\n(from 01.01.2024)"),
 "20_death_gratuity": ("33×", "max multiple —\ndeath gratuity"),
 "21_residuary_gratuity": ("12 ×", "emoluments shortfall\nwithin 5 years"),
 "22_family_priority": ("Form 3", "gratuity nomination —\n≠ Form A / Form 6-A"),
 "23_family_basics": ("₹ 9,000–\n₹ 75,000", "ordinary family\npension band"),
 "24_family_priority_order": ("50(8)(a)", "multiple wives —\nequal shares"),
 "25_enhanced_family_pension": ("67", "fixed age — enhanced\nFP stops here"),
 "26_missing_person": ("Rule 51", "missing person —\n6-month bar"),
 "27_commutation": ("40 %", "max commuted\n+ DR on full pension"),
 "28_ndr_and_dues": ("~ 8 mo", "No Demand Certificate\nto the Directorate"),
 "29_form6a_deepdive": ("15.10.2024", "Form 6-A live on\nBhavishya / e-HRMS"),
 "30_accounts_ppons": ("21 days", "CPAO Special Seal\nof Authority"),
 "31_death_claims": ("15 days", "provisional family\npension — Rule 75(1)"),
 "32_appeals_review": ("2 years", "no adverse revision\nwithout DoPPW"),
 "33_osm_dr_other_benefits": ("63 %", "DR from 01.07.2026\n+ 8th CPC due ~ May ’27"),
 "34_common_myths": ("5", "costly mix-ups\nto avoid"),
 "c01_notification": ("868(E)", "the Gazette that\nstarted it — 20.12.2021"),
 "c02_application_h": ("(a)-(h)", "who these rules\nare NOT for"),
 "c03_explanations": ("6", "explanation categories\nthat extend coverage"),
 "c04_definitions": ("Rule 3", "the dictionary —\nevery term defined"),
 "c05_transfer_in": ("Rule 4", "transfer in +\nwritten election"),
 "c06_claims_double": ("Rule 5 / 6", "claims at entitlement\nno double pensions"),
 "c07_good_conduct": ("Rule 7", "future good conduct —\nan implied condition"),
 "c08_rule8_flow": ("1/3", "max monthly recovery\nfrom pension"),
 "c09_provisional": ("Rule 8(4)", "provisional pension —\ngratuity frozen meanwhile"),
 "c10_commercial_flow": ("1 year", "bar on post-retirement\ncommercial employment"),
 "c11_commercial_parts": ("(i)-(ii)", "what ‘commercial\nemployment’ means"),
 "c12_foreign_govt": ("Rule 10", "employment under a\nforeign Government"),
 "c13_forms_map": ("Form map", "every form and format\nin one place"),
 "c14_handoff": ("Ch III", "next — qualifying\nservice, Rules 11-30"),
 "d01_chapter3_map": ("11-30", "Chapter III —\nthe counting house"),
 "d02_rule11_commencement": ("18 yrs", "age bar for\nthe count"),
 "d03_rule12_conditions": ("Rule 12", "consolidated\nor local fund"),
 "d04_rule13_state_govt": ("31.12.2003", "the cut-off —\nstate service"),
 "d05_rule14_autonomous": ("PSU", "never counts\nas qualifying"),
 "d06_rule15_casual": ("50 %", "of temporary-status\nservice counts"),
 "d07_rule16_17_probation": ("Rule 17", "apprentice —\nno count"),
 "d08_rule18_contract": ("CPF", "refund the employer\nshare to convert"),
 "d09_rule19_reemployed": ("36", "monthly instalments\nto refund"),
 "d10_rule20_military": ("Rule 20", "military → civil —\nrefund & count"),
 "d11_rule21_leave": ("EOL", "only the certified\nkind counts"),
 "d12_rule22_training": ("Rule 22(4)", "regularised gaps\ncount"),
 "d13_rule23_suspension": ("Rule 23", "vindication unlocks\nthe count"),
 "d14_rules24_26_forfeit": ("Rule 26(8)", "absorption resignations\nnot forfeited"),
 "d15_rules27_28_interruption": ("Rule 28", "condonation is\nautomatic by default"),
 "d16_rule29_un": ("Rule 29", "contribute, or\ncarry the gap"),
 "d17_rule30_verification": ("Format 4", "two audits —\nfinal thereafter"),
 "d18_handoff": ("Ch IV", "next — emoluments\n& average, Rules 31-32"),
}

def dot_grid(d):
    for y in range(120, H - 90, 36):
        for x in range(60, W - 40, 36):
            if (x * 31 + y * 17) % 7 == 0:
                continue
            d.ellipse([x-1.6, y-1.6, x+1.6, y+1.6], fill=(213, 210, 200))

def rounded_shadow(d, box, radius=14, fill=CARD, outline=SOFT, off=(6, 7), shadow=(0, 0, 0, 38)):
    x1, y1, x2, y2 = box
    d.rounded_rectangle([x1+off[0], y1+off[1], x2+off[0], y2+off[1]], radius=radius, fill=(226, 224, 216))
    d.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=2)

def brush_underline(d, x1, x2, y, seed=3):
    rng = random.Random(seed)
    pts = []
    step = 14
    x = x1
    while x <= x2:
        pts.append((x, y + rng.choice([-2, -1, 0, 1, 2])))
        x += step
    for i in range(len(pts) - 1):
        d.line([pts[i], pts[i+1]], fill=RED, width=7)
    d.line([(x2 - 4, y - 3), (x2 + 34, y - 9)], fill=RED, width=7)

def wrap(d, text, font, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if d.textlength(trial, font=font) <= maxw:
            cur = trial
        else:
            if cur: lines.append(cur)
            cur = w
    if cur: lines.append(cur)
    return lines

def draw_chip_symbol(d, kind, cx, cy, r):
    if kind == "check":
        d.line([(cx - r*0.52, cy + r*0.05), (cx - r*0.12, cy + r*0.48), (cx + r*0.62, cy - r*0.52)],
               fill=GREEN, width=max(4, int(r*0.22)), joint="curve")
    elif kind == "arrow":
        d.line([(cx - r*0.55, cy), (cx + r*0.45, cy)], fill=BLUE, width=max(4, int(r*0.22)))
        d.polygon([(cx + r*0.15, cy - r*0.42), (cx + r*0.62, cy), (cx + r*0.15, cy + r*0.42)], fill=BLUE)
    elif kind == "bang":
        d.line([(cx, cy - r*0.5), (cx, cy + r*0.18)], fill=RED, width=max(5, int(r*0.24)))
        d.ellipse([cx - r*0.14, cy + r*0.32, cx + r*0.14, cy + r*0.52], fill=RED)
    else:
        d.ellipse([cx - r*0.34, cy - r*0.34, cx + r*0.34, cy + r*0.34], outline=ORANGE, width=max(4, int(r*0.2)))

def chip(d, cx, cy, r, kind, ring):
    d.ellipse([cx-r-5, cy-r-5, cx+r+5, cy+r+5], fill=PAPER, outline=ring, width=3)
    d.ellipse([cx-r, cy-r, cx+r, cy+r], fill=(255, 255, 255), outline=ring, width=2)
    draw_chip_symbol(d, kind, cx, cy, r*0.66)

def draw_doc(d, x, y, s=1.0):
    w, h = int(96*s), int(126*s)
    d.rounded_rectangle([x, y, x+w, y+h], radius=int(8*s), outline=TEAL, width=4, fill=(243, 250, 251))
    for i in range(4):
        yy = y + int(26*s + i*21*s)
        d.line([(x+15*s, yy), (x+w-(16+i*12)*s, yy)], fill=INK, width=3)
    d.polygon([(x+w-28*s, y), (x+w, y+28*s), (x+w-28*s, y+28*s)], outline=TEAL, width=3)

def top_bar(d, slide, idx, total):
    # brand chip (left)
    brand = "CCS (PENSION) RULES 2021"
    f = F_KICK(23)
    tw = d.textlength(brand, font=f)
    d.rounded_rectangle([64, 46, 64 + tw + 44, 96], radius=12, fill=TEAL)
    d.text((64 + 22, 54), brand, font=f, fill=(255, 255, 255))
    # page counter chip (right)
    page = f"{idx:02d} / {total}"
    fp = F_KICK(24)
    pw = d.textlength(page, font=fp)
    d.rounded_rectangle([W - 64 - pw - 40, 46, W - 64, 96], radius=12, outline=INK, width=3)
    d.text((W - 64 - pw - 20, 52), page, font=fp, fill=INK)
    # kicker
    kick = slide.get("kicker", "CCS (Pension) Rules, 2021").upper()
    d.text((66, 112), kick, font=F_SMALL(22), fill=BLUE)

def title_block(d, slide, idx):
    title = slide["title"]
    tf = F_TITLE(46 if len(title) < 62 else 38)
    lines = wrap(d, title, tf, 1560)
    y = 142
    for i, ln in enumerate(lines):
        d.text((66, y + i*56), ln, font=tf, fill=INK)
    # highlighter swash behind first line
    yline = y + len(lines)*56 + 4
    brush_underline(d, 66, min(66 + d.textlength(lines[0], font=tf) + 30, 1050), yline, seed=idx*7+1)
    return yline + 18

def rail_metrics(total):
    if total > 55:
        gap = 3
        seg_w = max(6, min(20, (1560 + gap) // total - gap))
        return seg_w, gap, 8
    return 20, 4, 9

def progress_rail(d, idx, total):
    seg_w, gap, seg_h = rail_metrics(total)
    total_w = total * (seg_w + gap) - gap
    x0 = W - 66 - total_w
    y = H - 52
    for i in range(total):
        col = TEAL if i < idx else (216, 213, 203)
        d.rounded_rectangle([x0 + i*(seg_w+gap), y, x0 + i*(seg_w+gap) + seg_w, y + seg_h], radius=4, fill=col)

def callout_note(d, text2, label):
    # sticky-note panel on the right
    x1, y1, x2, y2 = W - 470, 300, W - 70, 690
    d.polygon([(x1-14, y1+22), (x2+10, y1-16), (x2+24, y1+38)], fill=(233, 230, 219))
    rounded_shadow(d, (x1, y1, x2, y2), radius=6, fill=(255, 244, 173), outline=(224, 214, 150), off=(5, 6))
    # tape strips
    d.rectangle([x1 + 36, y1 - 12, x1 + 130, y1 + 18], fill=(214, 223, 230))
    d.rectangle([x2 - 130, y1 - 12, x2 - 36, y1 + 18], fill=(214, 223, 230))
    d.text((x1 + 28, y1 + 26), "KEY NUMBER", font=F_SMALL(20), fill=(122, 96, 0))
    vf = F_TITLE(52 if len(text2) <= 10 else 40)
    # wrap the big value across lines if needed
    vlines = wrap(d, text2, vf, (x2 - x1) - 56)
    vy = y1 + 78
    for i, ln in enumerate(vlines):
        d.text((x1 + 28, vy + i*62), ln, font=vf, fill=INK)
    ly = vy + len(vlines)*62 + 14
    d.line([(x1 + 24, ly - 8), (x2 - 24, ly - 8)], fill=(180, 160, 80), width=2)
    lf = F_BODY(25)
    for i, ln in enumerate(label.split("\n")):
        d.text((x1 + 28, ly + i*34), ln, font=lf, fill=(74, 66, 30))

def footer(d, total=0):
    d.line([(64, H - 96), (W - 64, H - 96)], fill=(210, 207, 197), width=2)
    seg_w, gap, _ = rail_metrics(total) if total else (20, 4, 9)
    rail_x = W - 66 - (total * (seg_w + gap) - gap) if total else W - 66
    max_w = rail_x - 90
    size = 17
    while size > 11:
        f = F_SMALL(size)
        if d.textlength("not legal advice — verify before acting", font=f) <= max_w:
            break
        size -= 1
    f = F_SMALL(size)
    d.text((66, H - 84), "CCS (Pension) Rules 2021  ·  whiteboard explainer", font=f, fill=GRAY)
    d.text((66, H - 61), "not legal advice — verify before acting", font=f, fill=GRAY)

def hero_slide(slide, idx, total):
    im = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(im)
    dot_grid(d)
    d.rounded_rectangle([24, 24, W-24, H-24], radius=3, outline=INK, width=4)
    d.rounded_rectangle([40, 40, W-40, H-40], radius=2, outline=(168, 165, 154), width=1)
    # top brand strip
    brand = "CCS (PENSION) RULES 2021"
    f = F_KICK(26); tw = d.textlength(brand, font=f)
    d.rounded_rectangle([(W-tw)/2 - 30, 52, (W+tw)/2 + 30, 108], radius=14, fill=TEAL)
    d.text(((W-tw)/2, 64), brand, font=f, fill=(255, 255, 255))
    # giant title, centered
    tf = F_TITLE(74)
    lines = wrap(d, slide["title"], tf, 1520)
    y = 225
    for i, ln in enumerate(lines):
        lw = d.textlength(ln, font=tf)
        d.text(((W - lw)/2, y + i*88), ln, font=tf, fill=INK)
    yline = y + len(lines)*88 + 8
    brush_underline(d, (W - 680)/2, (W + 680)/2, yline, seed=42)
    sub = F_BODY(34)
    subline = "the honest map — from coverage to calculation, filing to retirement"
    sw = d.textlength(subline, font=sub)
    d.text(((W - sw)/2, yline + 46), subline, font=sub, fill=BLUE)
    # feature chips
    chips = ["SOURCE-VERIFIED", "ELIGIBILITY → GRATUITY → FAMILY PENSION", "PROCEDURE & TIMELINES"]
    cf = F_SMALL(22)
    widths = [d.textlength(c, font=cf) + 54 for c in chips]
    total_w = sum(widths) + 20*(len(chips)-1)
    x = (W - total_w)/2
    cy = yline + 150
    fills = [MUST, (233, 236, 244), (230, 244, 233)]
    for c, wdt, fl in zip(chips, widths, fills):
        d.rounded_rectangle([x, cy, x + wdt, cy + 56], radius=28, fill=fl, outline=(190, 186, 170), width=2)
        d.text((x + 27, cy + 14), c, font=cf, fill=INK)
        x += wdt + 20
    # currency ribbon — the film ages; say so up front
    cur = "CURRENT AS OF DEC 2026  ·  DR MOVES EVERY JANUARY & JULY  ·  RE-CHECK DoPPW ORDERS BEFORE ACTING"
    cur_f = F_SMALL(20)
    cw = d.textlength(cur, font=cur_f)
    d.rounded_rectangle([(W - cw)/2 - 22, cy + 92, (W + cw)/2 + 22, cy + 140], radius=8, fill=(250, 248, 240), outline=(178, 60, 50), width=2)
    d.text(((W - cw)/2, cy + 106), cur, font=cur_f, fill=(178, 60, 50))
    # faint ampersand-styled corner ornaments (kept clear of text)
    d.ellipse([120, H - 260, 210, H - 170], outline=(178, 60, 50), width=5)
    d.line([(131, H - 215), (199, H - 215)], fill=(178, 60, 50), width=4)
    draw_doc(d, W - 235, H - 270, 0.9)
    progress_rail(d, idx, total)
    footer(d, total)
    im.save(os.path.join(FRAMES, f"{slide['key']}.jpg"), quality=95)


def draw_table(d, slide, x, y, col_w):
    cols = slide["columns"]; rows = slide["rows"]
    n = len(cols)
    avail = H - 118 - y
    fracs = slide.get("col_fracs") or [1.0/n]*n
    for fsize in (22, 20, 18, 16):
        header_f = F_KICK(21 if fsize > 18 else fsize); body_f = F_BODY(fsize)
        widths = [int(col_w*fr/sum(fracs)) for fr in fracs]
        pad = 12
        heights = []
        for row in rows:
            max_lines = 1
            for j, cell in enumerate(row):
                cw = widths[j]
                lines = wrap(d, str(cell), body_f, cw - 2*pad)
                max_lines = max(max_lines, len(lines))
            heights.append(max_lines*(fsize+6) + 14)
        head_h = 44
        total = head_h + sum(heights)
        if total <= avail:
            break
    header_f = F_KICK(21 if fsize > 18 else fsize); body_f = F_BODY(fsize)
    cw_list = [int(col_w*fr/sum(fracs)) for fr in fracs]
    pad = 12
    yy = y
    d.rounded_rectangle([x, yy, x + col_w, yy + head_h], radius=10, fill=TEAL)
    cx = x
    for j, c in enumerate(cols):
        d.text((cx + pad, yy + 10), str(c).upper(), font=header_f, fill=(255, 255, 255))
        cx += cw_list[j]
    yy += head_h
    for i, row in enumerate(rows):
        h = heights[i]
        fill = (255, 255, 255) if i % 2 == 0 else (246, 248, 248)
        d.rectangle([x, yy, x + col_w, yy + h], fill=fill, outline=(214, 214, 208), width=1)
        cx = x
        for j, cell in enumerate(row):
            cw = cw_list[j]
            d.line([(cx + cw, yy), (cx + cw, yy + h)], fill=(224, 224, 218), width=1)
            ly = yy + 7
            for ln in wrap(d, str(cell), body_f, cw - 2*pad):
                d.text((cx + pad, ly), ln, font=body_f, fill=INK)
                ly += fsize + 6
            cx += cw
        yy += h
    d.rounded_rectangle([x, y, x + col_w, yy], radius=10, outline=INK, width=3)
    return yy

def draw_flow(d, slide, x, y, col_w):
    nodes = slide["nodes"]
    nf = F_BODY(26)
    max_w = col_w - 60
    heights = [max(1, len(wrap(d, str(n), nf, max_w - 80)))*36 + 30 for n in nodes]
    avail = H - 118 - y
    gap = min(34, max(12, (avail - sum(heights)) // max(len(nodes) - 1, 1)))
    cy = y
    for i, n in enumerate(nodes):
        h = heights[i]
        bw = min(max_w, 200 + d.textlength(str(n).split("\n")[0], font=nf))
        bw = max_w
        d.rounded_rectangle([x, cy, x + bw, cy + h], radius=18, fill=(243, 250, 251), outline=TEAL, width=3)
        d.ellipse([x + 16, cy + h//2 - 17, x + 50, cy + h//2 + 17], fill=TEAL)
        d.text((x + 26, cy + h//2 - 13), str(i+1), font=F_KICK(24), fill=(255,255,255))
        ty = cy + (h - max(1, len(wrap(d, str(n), nf, bw - 90)))*36)//2 + 2
        for ln in wrap(d, str(n), nf, bw - 90):
            d.text((x + 66, ty), ln, font=nf, fill=INK)
            ty += 36
        cy += h
        if i < len(nodes) - 1:
            ax = x + 36
            d.line([(ax, cy), (ax, cy + gap)], fill=TEAL, width=6)
            d.polygon([(ax - 12, cy + gap - 2), (ax + 12, cy + gap - 2), (ax, cy + gap + 14)], fill=TEAL)
            cy += gap
    return cy

def draw_compare(d, slide, x, y, col_w):
    left, right = slide["left"], slide["right"]
    half = (col_w - 40) // 2
    header_f = F_KICK(24); body_f = F_BODY(22)
    for j, panel in enumerate((left, right)):
        px = x + j*(half + 40)
        d.rounded_rectangle([px, y, px + half, y + 56], radius=12, fill=(BLUE if j == 0 else RED))
        d.text((px + 18, y + 12), str(panel["title"]).upper(), font=header_f, fill=(255,255,255))
        yy = y + 56
        rows = panel["rows"]
        hh = 1
        for r in rows:
            hh = max(hh, len(wrap(d, str(r), body_f, half - 44)) * 30 + 18)
        for i, r in enumerate(rows):
            fill = (255,255,255) if i % 2 == 0 else (247,247,243)
            d.rectangle([px, yy, px + half, yy + hh], fill=fill, outline=(214,214,208), width=1)
            ly = yy + 9
            for ln in wrap(d, str(r), body_f, half - 44):
                d.text((px + 18, ly), ln, font=body_f, fill=INK)
                ly += 30
            yy += hh
        d.rounded_rectangle([px, y, px + half, yy], radius=12, outline=INK, width=3)

def render(slide, idx, total):
    rng = random.Random(idx * 131 + 7)
    if slide["key"] == "01_rebuild_title":
        hero_slide(slide, idx, total)
        return
    im = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(im)
    dot_grid(d)
    draw_doc(d, W - 150, 132, 0.82)
    # print-plate borders
    d.rounded_rectangle([24, 24, W-24, H-24], radius=3, outline=INK, width=4)
    d.rounded_rectangle([40, 40, W-40, H-40], radius=2, outline=(168, 165, 154), width=1)

    top_bar(d, slide, idx, total)
    y_body = title_block(d, slide, idx) + 26

    callout = CALLOUTS.get(slide["key"])
    col_w = (W - 110 - 440) if callout else (W - 130)
    if callout:
        callout_note(d, callout[0], callout[1])

    stype = slide.get("type", "bullets")
    if stype == "table":
        draw_table(d, slide, 64, y_body, col_w)
        progress_rail(d, idx, total); footer(d, total)
        im.save(os.path.join(FRAMES, f"{slide['key']}.jpg"), quality=95)
        return
    if stype == "flowchart":
        draw_flow(d, slide, 64, y_body, col_w)
        progress_rail(d, idx, total); footer(d, total)
        im.save(os.path.join(FRAMES, f"{slide['key']}.jpg"), quality=95)
        return
    if stype == "compare":
        draw_compare(d, slide, 64, y_body, col_w)
        progress_rail(d, idx, total); footer(d, total)
        im.save(os.path.join(FRAMES, f"{slide['key']}.jpg"), quality=95)
        return

    bullets = [str(b) for b in slide.get("bullets", [])]
    # choose chip cycle by content
    kinds = ["check", "arrow", "dot", "bang"]
    bf = F_BODY(27)
    # vertical budget: y_body..H-118
    bottom = H - 118
    n = len(bullets)
    row_h = max(64, min(96, (bottom - y_body) // max(n, 1)))
    cy = y_body + row_h // 2
    for i, b in enumerate(bullets):
        kind = kinds[i % len(kinds)]
        accent = {"check": GREEN, "arrow": BLUE, "dot": ORANGE, "bang": RED}[kind]
        rx1, ry1, rx2, ry2 = 64, cy - row_h//2 + 6, 64 + col_w, cy + row_h//2 - 6
        rounded_shadow(d, (rx1, ry1, rx2, ry2), radius=16, fill=CARD, outline=SOFT, shadow=None, off=(4, 5)) if False else None
        d.rounded_rectangle([rx1, ry1, rx2, ry2], radius=16, fill=CARD, outline=SOFT, width=2)
        d.rounded_rectangle([rx1, ry1 + 14, rx1 + 10, ry2 - 14], radius=5, fill=accent)
        chip(d, rx1 + 56, cy, 21, kind, accent)
        lines = wrap(d, b, bf, col_w - 120)
        lh = 33
        ty = cy - (len(lines)*lh)//2 + 2
        for j, ln in enumerate(lines):
            d.text((rx1 + 96, ty + j*lh), ln, font=bf, fill=INK)
        cy += row_h

    progress_rail(d, idx, total)
    footer(d, total)
    im.save(os.path.join(FRAMES, f"{slide['key']}.jpg"), quality=95)

def main():
    slides = []
    for p in DATA:
        if os.path.exists(p): slides.extend(json.load(open(p)))
    for i, s in enumerate(slides, 1):
        render(s, i, len(slides))
    print(f"rendered {len(slides)} frames -> {FRAMES}")

if __name__ == "__main__": main()
