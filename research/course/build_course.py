#!/usr/bin/env python3
"""Build episode packages from the clause inventory. No audio/video is fabricated."""
from __future__ import annotations
import csv
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent
INV = json.loads((ROOT / "clause_inventory.json").read_text(encoding="utf-8"))
RULES = {r["rule_id"]: r for r in INV["rules"]}
SEGMENTS = INV["segments"]
OVERLAYS = INV["overlays"]


def base_number(rule_id: str) -> int:
    return int(re.search(r"(\d+)", rule_id).group(1))


def rule_range(family: str, start: int, end: int) -> list[str]:
    return sorted([rid for rid, r in RULES.items() if r["family"] == family and start <= base_number(rid) <= end], key=lambda rid: (base_number(rid), rid))


def rr(family: str, start: int, end: int) -> list[str]:
    return rule_range(family, start, end)


def sr317(start: int, end: int) -> list[str]:
    return [f"SR 317-B-{n}" for n in range(start, end + 1) if f"SR 317-B-{n}" in RULES] + (["SR 317-B-8A"] if start <= 8 <= end else [])


EPISODES = [
    ("E01", "How to use this course: authority, scope and verification", [], "Distinguish authoritative law from working transcriptions; navigate citations; identify currentness gaps."),
    ("E02", "FR 1–8: commencement, application, relaxation and delegation", rr("FR", 1, 8), "Explain who is covered, the FR 5-A relaxation limits, and the separate FR 6/7 controls."),
    ("E03", "FR 9(1)–(20): core definitions", ["FR 9"], "Define duty, fee, foreign service, honorarium, joining time, lien and related terms."),
    ("E04", "FR 9(21)–(32): pay, posts and travelling allowance", ["FR 9"], "Use presumptive pay, special pay, substantive pay and time-scale definitions accurately."),
    ("E05", "FR 10–13: health, whole-time service and lien", rr("FR", 10, 13), "Apply medical-certificate rules and explain when lien is retained."),
    ("E06", "FR 14–17-A: lien termination, transfer and unauthorized absence", rr("FR", 14, 17), "Identify safeguards against leaving a servant without lien and the effect of unauthorized absence."),
    ("E07", "FR 18–21: leave limit, pay ceiling and deleted rules", rr("FR", 18, 21), "Apply the five-year continuous-leave limit and the limit on pay exceeding sanctioned post pay."),
    ("E08", "FR 22: initial pay and the 2018 split option", ["FR 22"], "Work through one-increment fixation, equal/next-higher-cell placement, split option and exceptions."),
    ("E09", "FR 22-A–24: probationers, deleted rules and increments", rr("FR", 22, 24), "Explain probationer pay protection and the requirements for withholding an increment."),
    ("E10", "FR 25–29-A: increment service and penalties", rr("FR", 25, 29), "Determine counting service and distinguish reduction to lower stage/time-scale from other penalties."),
    ("E11", "FR 30–36: officiating pay and reductions", rr("FR", 30, 36), "Apply personal-pay limits, premature increments and pay regulation on reduction/reversion."),
    ("E12", "FR 37–40: temporary posts and source gaps", rr("FR", 37, 40), "Recognize the pay principles for temporary posts and the missing FR 41/43 text in the working source."),
    ("E13", "FR 41–45: source gaps, compensatory allowance and rent", [f"FR {n}" for n in range(41, 46)], "Separate source gaps from repeal and explain compensatory allowance and residential rent principles."),
    ("E14", "FR 45-A–45-C: residence valuation and licence fee", ["FR 45-A", "FR 45-B", "FR 45-C"], "Trace capital cost, standard licence fee, fittings, services and recalculation."),
    ("E15", "FR 46–48-B: fees and honoraria", rr("FR", 46, 48), "Distinguish fee, honorarium and professional attendance, including exceptions and crediting rules."),
    ("E16", "FR 49: additional charge and remuneration", ["FR 49"], "Choose the correct FR 49 clause and avoid paying additional charge where it is barred."),
    ("E17", "FR 50–52: dearness, compensatory and children’s allowances", rr("FR", 50, 52), "Explain allowance admissibility during leave, transfer and joining time."),
    ("E18", "FR 53: subsistence during suspension", ["FR 53"], "Calculate the subsistence basis and apply the three-month variation and representation rules."),
    ("E19", "FR 54–55: suspension, reinstatement and leave", rr("FR", 54, 55), "Distinguish exoneration, procedural defect and other cases; apply the bar on leave during suspension."),
    ("E20", "FR 56(a)–(b): superannuation and workmen", ["FR 56"], "Calculate the retirement date, including the first-of-month proviso and workman definition."),
    ("E21", "FR 56(bb)–(bbb): doctors and nursing faculty", ["FR 56"], "Identify the specified doctor categories, option functions, CAPF rule and M.Sc. Nursing faculty condition."),
    ("E22", "FR 56(d)–(i): extensions and cessation", ["FR 56"], "Apply each extension proviso, caps, recorded-reasons requirements and early-termination notice."),
    ("E23", "FR 56(j)–(m) and Pension Rule 43: review and voluntary retirement", ["FR 56"], "Distinguish premature retirement from penalty and follow review, representation and voluntary-retirement procedures."),
    ("E24", "FR 57–108: leave/joining-time scope and source gaps", [f"FR {n}" for n in range(57, 109)], "Recognize the working-source gap and avoid inferring repeal; understand FR 108 joining-time overstay."),
    ("E25", "FR 108-A–114: private-employment joining time and foreign service", ["FR 108-A"] + rr("FR", 109, 114), "Apply FR 108-A’s pay cap and the conditions governing transfer to foreign service."),
    ("E26", "FR 115–120: foreign-service contributions and leave", rr("FR", 115, 120), "Explain pension/leave contributions, remission and the consequences of counting foreign service."),
    ("E27", "FR 121–127: foreign employer benefits, reversion and cost recovery", rr("FR", 121, 127), "Apply restrictions on foreign pensions, reversion-date rules and recovery of additional-establishment cost."),
    ("E28", "SR 1–4-A: application, definitions and medical fitness", rr("SR", 1, 4), "Use SR definitions and identify who signs or is exempt from medical fitness certification."),
    ("E29", "SR 5–12: allowances, medical fees and outside work", rr("SR", 5, 12), "Apply compensatory-allowance cessation and the sanctions/crediting rules for fees and outside work."),
    ("E30", "SR 13–20: cancelled rules, pay grades and part-time service", rr("SR", 13, 20), "Read the SR 17 grouping instruction without treating not-printed text as a live rate table."),
    ("E31", "SR 21–32-A: travelling allowance foundations", rr("SR", 21, 32), "Classify travelling allowances and determine shortest route, duty point and actual-class entitlement."),
    ("E32", "SR 33–48-E: rail, steamer, road and air mileage", rr("SR", 33, 48), "Apply mode-specific fare limits, through booking, air authorization and return-ticket rules."),
    ("E33", "SR 49–65: daily allowance and actual expenses", rr("SR", 49, 65), "Determine daily-allowance eligibility, headquarters, tour status and exceptional actual-cost claims."),
    ("E34", "SR 66–82: tents, permanent allowance and railway travel", rr("SR", 66, 82), "Apply tentage carriage, permanent-travelling-allowance exchange and constant-railway-travel concessions."),
    ("E35", "SR 83–92: departmental concessions and local journeys", rr("SR", 83, 92), "Handle postal, Survey of India and geological concessions, ferry/toll claims and camp-equipage maintenance."),
    ("E36", "SR 93–113: luggage, first appointment and transfer eligibility", rr("SR", 93, 113), "Identify deleted/not-printed rules and apply the public-convenience condition for transfer TA."),
    ("E37", "SR 114–116: transfer journey rates", ["SR 114", "SR 115", "SR 116"], "Work through rail/steamer, air and road transfer claims, family fares, effects and certificates."),
    ("E38", "SR 116-A–126-A: handover, changed HQ and leave in transit", rr("SR", 116, 126), "Apply tour/transfer differences, changed headquarters and short/long leave in transit."),
    ("E39", "SR 127–140: examinations, leave journeys and joining time", rr("SR", 127, 140), "Determine examination TA, recall from leave, post-retirement journeys and Survey concessions."),
    ("E40", "SR 141–153-A: recall, death, retirement and suspension journeys", rr("SR", 141, 153), "Apply recall curtailment thresholds, family journeys, retirement/dismissal TA and enquiry attendance."),
    ("E41", "SR 154–165: witnesses, medical care and training", rr("SR", 154, 165), "Distinguish official-knowledge evidence, court payments, medical-board journeys and training travel."),
    ("E42", "SR 166–184: reserved/free transit and Government conveyances", rr("SR", 166, 184), "Apply fare deductions, free-pass reductions and incidental allowances for free locomotion."),
    ("E43", "SR 185–195: Government motor cars and TA control", rr("SR", 185, 195), "Apply the 32-km motor-car rule, chauffeur entitlement, countersignature, limitation and scrutiny duties."),
    ("E44", "SR 196–205: service books", rr("SR", 196, 205), "Maintain, attest, audit and annually display service books, including suspension and foreign-service entries."),
    ("E45", "SR 206–302-A: leave/joining-time redirection", rr("SR", 206, 302), "Recognize not-printed/deleted ranges and the need to consult CCS Leave/Joining Time rules."),
    ("E46", "SR 303–310: joining-time deletions and foreign-service delegations", rr("SR", 303, 310), "Apply contribution deadlines/interest, TA responsibility and delegation conditions."),
    ("E47", "SR 311–317: Government residence allotment", [f"SR {n}" for n in range(311, 318)], "Apply allotment, occupation, suspension, exchange, storage and cancellation rules."),
    ("E48", "SR 317-B-1–7: Delhi General Pool definitions and allotment", sr317(1, 7), "Use definitions and application/allotment priority while treating the entitlement table as unresolved."),
    ("E49", "SR 317-B-8–15: pools, offers, retention and surrender", sr317(8, 15), "Apply special pools, refusal consequences, retention periods, licence-fee liability and ten-day surrender notice."),
    ("E50", "SR 317-B-16–26: changes, breaches and overstay", sr317(16, 26), "Apply change/exchange, family education, maintenance, subletting, cancellation, damages and relaxation rules."),
    ("E51", "SR 318–326: FR 45-A residence valuation", rr("SR", 318, 326), "Calculate site cost, fittings, standard licence fee, alterations and service charges."),
    ("E52", "SR 327–335: FR 45-B and course synthesis", rr("SR", 327, 335), "Contrast FR 45-B valuation with FR 45-A and integrate the full FR/SR workflow."),
]


def segment_episode(s: dict) -> str | None:
    sid = s["segment_id"]
    if s["family"] == "OVERLAY":
        if sid.startswith(("OV-FR49-",)):
            return "E16"
        if sid.startswith("OV-FR22-"):
            return "E08"
        if sid.startswith("OV-SR317B-5"):
            return "E48"
        if sid.startswith("OV-FR56-"):
            tail = sid[len("OV-FR56-"):]
            if tail.startswith(("a", "b")):
                return "E20"
            if tail.startswith(("bb", "bbb")):
                return "E21"
            if tail.startswith(("c", "d", "e", "i", "procedure", "reemployment")):
                return "E22"
            return "E23"
        if sid.startswith(("OV-PENSION-", "OV-REVIEW-")):
            return "E23"
    if s["rule_id"] == "FR 9":
        m = re.search(r"FR 9\((\d+)", s["citation"])
        n = int(m.group(1)) if m else 0
        return "E03" if n <= 20 else "E04"
    if s["rule_id"] == "FR 56":
        c = s["citation"]
        if re.match(r"FR 56\((?:a|b)\)", c):
            return "E20"
        if re.match(r"FR 56\(b{2,3}\)", c):
            return "E21"
        if re.match(r"FR 56\([c-i]\)", c) and not re.match(r"FR 56\(i\)", c):
            return "E22"
        if c == "FR 56(i)":
            return "E22"
        return "E23"
    for eid, _, rules, _ in EPISODES:
        if s["rule_id"] in rules:
            return eid
    # Defensive numeric fallback for a rule omitted from a hand-maintained episode list.
    n = base_number(s["rule_id"])
    for eid, _, _, _ in EPISODES[1:]:
        rules = next(x[2] for x in EPISODES if x[0] == eid)
        nums = [base_number(x) for x in rules if x.startswith(s["family"] + " ")]
        if nums and min(nums) <= n <= max(nums):
            return eid
    raise AssertionError(f"No episode for {s['segment_id']} ({s['rule_id']})")


def clean_text(text: str) -> str:
    text = re.sub(r"\s+", " ", text).strip()
    replacements = {
        "aGovernment": "a Government", "Govennment": "Government", "oftficiating": "officiating",
        "atemporary": "a temporary", "Govenunent": "Government", "pennanent": "permanent",
        "theAppropriateAuthority": "the Appropriate Authority", "theApp": "the App",
        "thatthe": "that the", "ora request": "or a request", "ofthis": "of this",
        "inthe": "in the", "onthe": "on the", "for the purpose ofthis": "for the purpose of this",
    }
    for a, b in replacements.items():
        text = text.replace(a, b)
    text = re.sub(r"^\*+\s*", "", text)
    if not text or re.fullmatch(r"\*+", text):
        return "Not printed in the working source (source marker: ***)."
    return text


def split_text(text: str, limit: int = 900) -> list[str]:
    text = clean_text(text)
    if len(text) <= limit:
        return [text]
    sentences = re.split(r"(?<=[.!?])\s+", text)
    chunks, current = [], ""
    for sentence in sentences:
        if len(current) + len(sentence) + 1 <= limit:
            current = (current + " " + sentence).strip()
        else:
            if current:
                chunks.append(current)
            while len(sentence) > limit:
                cut = sentence.rfind(" ", 0, limit)
                if cut < limit // 2:
                    cut = limit
                chunks.append(sentence[:cut].strip())
                sentence = sentence[cut:].strip()
            current = sentence
    if current:
        chunks.append(current)
    return chunks


def make_slides(items: list[dict]) -> list[dict]:
    slides = []
    i = 0
    while i < len(items):
        item = items[i]
        # Keep every table row separately cited. Grouping flattened rows under
        # the first row's citation would hide which event/period a slide covers.
        parts = split_text(item["text"])
        for part_no, part in enumerate(parts, 1):
            citation = item["citation"] + (f" — part {part_no}/{len(parts)}" if len(parts) > 1 else "")
            slides.append(dict(citation=citation, kind=item["kind"], text=part, warning=item.get("warning"),
                               source_refs=item["source_refs"], segment_ids=[item["segment_id"]]))
        i += 1
    return slides


def narration(citation: str, text: str, kind: str) -> str:
    spoken = citation.replace("FR", "F R").replace("SR", "S R").replace(" — ", ", ")
    if kind == "official_overlay":
        return f"Official overlay. {spoken}. {clean_text(text)}"
    if kind == "status":
        return f"Source-status note. {spoken}. {clean_text(text)} This is a statement about the working source, not a finding that the rule has been repealed."
    return f"{spoken}. {clean_text(text)}"


def episode_items(eid: str, segments: list[dict], overlays: list[dict]) -> list[dict]:
    return [s for s in segments if segment_episode(s) == eid] + [s for s in overlays if segment_episode(s) == eid]


def write_episode(eid: str, title: str, objectives: str, items: list[dict], force_orientation=False):
    folder = ROOT / "episodes" / eid
    (folder / "audio").mkdir(parents=True, exist_ok=True)
    slides = make_slides(items)
    if eid == "E01" or (force_orientation and not slides):
        orientation = [
            ("Course scope", "This course covers the printed FR 1–127 and SR 1–335 working corpus, including suffixes, sub-rules, provisos, notes, explanations and source-status entries. It is an educational working course, not a certified current consolidation."),
            ("Authority hierarchy", "Official Gazette notifications and DoPT OMs outrank secondary transcriptions. The CGS FR/SR files are useful working sources but are not authoritative. Mirrors of official documents are labelled as mirrors."),
            ("Citation method", "Every slide carries a clause citation and source ID. Use the coverage matrix and clause ledger to trace a slide back to its source and episode."),
            ("Currentness limits", "The official archive extraction stops at FR 9(25). No search proves that no later amendment exists. Verify live official orders before administrative reliance."),
            ("Known gaps", "The Delhi General Pool entitlement table is obsolete/malformed in the working source; current travel rates, complete appendices and current leave/joining-time rules require separate official verification."),
            ("Learning workflow", "Read the slide, listen to the matching audio clip when available, check the cited source, then answer the episode knowledge check. Do not treat a source-status slide as a repeal finding."),
        ]
        slides = [dict(citation=f"Course orientation — {c}", kind="orientation", text=t, warning=None,
                       source_refs=[dict(source_id="DOPT-ARCHIVE-2021", authority="official_archive_limited_extract", locator="retrieval evidence and limits", url="https://dopt.gov.in/acts-archive")], segment_ids=[]) for c, t in orientation] + slides
    if eid == "E52" or (force_orientation and eid != "E01"):
        slides.append(dict(citation=f"{eid} — source gap and verification checklist", kind="synthesis",
                           text="Before acting: identify the exact rule and clause; check the latest official amendment/OM; confirm the employee’s coverage and exceptions; record reasons and approvals; calculate limits and dates; obtain required certificates; and retain a traceable order.",
                           warning=None, source_refs=[dict(source_id="DOPT-ARCHIVE-2021", authority="official_archive_limited_extract", locator="currentness warning", url="https://dopt.gov.in/acts-archive")], segment_ids=[]))
    for idx, slide in enumerate(slides, 1):
        slide["slide_id"] = f"{eid}-S{idx:03d}"
        slide["narration"] = narration(slide["citation"], slide["text"], slide["kind"])
        slide["estimated_seconds"] = max(4, round(len(slide["narration"].split()) / 135 * 60))
    clips = []
    current = ""
    clip_slides = []
    for slide in slides:
        candidate = (current + "\n\n" + slide["narration"]).strip()
        if current and len(candidate) > 1200:
            clips.append(dict(clip_id=f"{eid}-A{len(clips)+1:02d}", file=f"audio/{len(clips)+1:02d}.wav", text=current,
                              slide_ids=clip_slides, status="pending", character_count=len(current)))
            current, clip_slides = "", []
        current = (current + "\n\n" + slide["narration"]).strip()
        clip_slides.append(slide["slide_id"])
    if current:
        clips.append(dict(clip_id=f"{eid}-A{len(clips)+1:02d}", file=f"audio/{len(clips)+1:02d}.wav", text=current,
                          slide_ids=clip_slides, status="pending", character_count=len(current)))
    sources = {}
    for s in slides:
        for r in s["source_refs"]:
            sources[r["source_id"]] = r
    transcript = [f"# {eid} — {title}", "", f"**Objectives:** {objectives}", "", "**Status:** Text package complete; audio/video pending.", ""]
    for slide in slides:
        transcript += [f"## {slide['slide_id']} — {slide['citation']}", "", slide["text"], "", f"Sources: {', '.join(r['source_id'] + ' (' + r['locator'] + ')' for r in slide['source_refs'])}", ""]
        if slide.get("warning"):
            transcript += [f"> Warning: {slide['warning']}", ""]
    checks = []
    candidates = [s for s in slides if 70 <= len(s["text"]) <= 550 and s["kind"] not in {"orientation", "synthesis", "table_extract"}]
    for n, slide in enumerate(candidates[:5], 1):
        checks.append(dict(check_id=f"{eid}-Q{n}", type="short_answer", citation=slide["citation"],
                           question=f"What does {slide['citation']} provide? Answer with the operative rule and any condition.",
                           model_answer=slide["text"], source_refs=slide["source_refs"]))
    duration = sum(s["estimated_seconds"] for s in slides)
    plan = dict(episode_id=eid, title=title, objectives=objectives, status="text_complete_audio_video_pending",
                slide_count=len(slides), audio_clip_count=len(clips), estimated_seconds=duration,
                narration_words=sum(len(s["narration"].split()) for s in slides), source_ids=sorted(sources),
                inventory_segment_count=len(items), inventory_segment_ids=[s["segment_id"] for s in items],
                slides=slides, audio_plan=clips, knowledge_checks=checks)
    (folder / "episode.json").write_text(json.dumps(plan, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (folder / "transcript.md").write_text("\n".join(transcript) + "\n", encoding="utf-8")
    (folder / "slides.md").write_text("\n".join(transcript) + "\n", encoding="utf-8")
    (folder / "script.json").write_text(json.dumps(dict(episode_id=eid, title=title, width=1920, height=1080, fps=30,
                                                       scenes=[dict(slide_id=s["slide_id"], citation=s["citation"], text=s["text"],
                                                                    source_ids=[r["source_id"] for r in s["source_refs"]], duration_seconds=s["estimated_seconds"],
                                                                    warning=s.get("warning")) for s in slides]), ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (folder / "audio_plan.json").write_text(json.dumps(clips, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (folder / "quiz.json").write_text(json.dumps(checks, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    src_md = [f"# {eid} sources", ""]
    for sid, r in sorted(sources.items()):
        src_md += [f"## {sid}", f"- Authority: {r['authority']}", f"- Locator: {r['locator']}", f"- URL: {r['url']}", ""]
    (folder / "sources.md").write_text("\n".join(src_md) + "\n", encoding="utf-8")
    return dict(episode_id=eid, title=title, objectives=objectives, status=plan["status"], slide_count=len(slides),
                audio_clip_count=len(clips), estimated_seconds=duration, narration_words=plan["narration_words"],
                source_ids=sorted(sources), path=str(folder.relative_to(ROOT)))


def main():
    assigned = {}
    for s in SEGMENTS + OVERLAYS:
        eid = segment_episode(s)
        if eid is None:
            raise AssertionError(f"Unassigned segment: {s['segment_id']} {s['citation']}")
        assigned[s["segment_id"]] = eid
    assert len(assigned) == len(SEGMENTS) + len(OVERLAYS)
    plans = []
    for eid, title, rules, objectives in EPISODES:
        items = episode_items(eid, SEGMENTS, OVERLAYS)
        if not items and eid != "E01":
            raise AssertionError(f"Empty episode {eid}: episode ranges do not cover the inventory")
        force_orientation = False
        plans.append(write_episode(eid, title, objectives, items, force_orientation=force_orientation))
    (ROOT / "episode_plan.json").write_text(json.dumps(plans, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    # Add episode assignment to the rule-level coverage matrix.
    rows = list(csv.DictReader((ROOT / "coverage_matrix.csv").open(encoding="utf-8")))
    seg_to_ep = {s["segment_id"]: assigned[s["segment_id"]] for s in SEGMENTS + OVERLAYS}
    by_rule = defaultdict(set)
    for s in SEGMENTS + OVERLAYS:
        by_rule[s["rule_id"]].add(seg_to_ep[s["segment_id"]])
    for row in rows:
        row["episodes"] = ";".join(sorted(by_rule[row["rule_id"]]))
    with (ROOT / "coverage_matrix.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader(); w.writerows(rows)
    md = ["# Clause coverage matrix", "", f"**{len(RULES)} rules; {len(SEGMENTS)} working-source segments; {len(OVERLAYS)} official overlays; {len(plans)} episodes; 0 missing rules.**", "", "`covered` means represented in this course inventory, not certified current or complete official law.", "", "| Rule | Status | Segments | Overlays | Episodes | Sources | Coverage |", "|---|---|---:|---:|---|---|---|"]
    for row in rows:
        md.append(f"| {row['rule_id']} | {row['status']} | {row['segment_count']} | {row['overlay_count']} | {row['episodes']} | {row['source_ids']} | {row['coverage']} |")
    (ROOT / "coverage_matrix.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    stats = dict(episodes=len(plans), slides=sum(p["slide_count"] for p in plans), required_audio_clips=sum(p["audio_clip_count"] for p in plans),
                 narration_words=sum(p["narration_words"] for p in plans), estimated_hours=round(sum(p["estimated_seconds"] for p in plans) / 3600, 2),
                 knowledge_checks=sum(len(json.loads((ROOT / p["path"] / "quiz.json").read_text(encoding="utf-8"))) for p in plans),
                 generated_audio_clips=0, rendered_videos=0, status="text_packages_complete_audio_video_pending")
    (ROOT / "production_stats.json").write_text(json.dumps(stats, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    manifest = dict(course="Fundamental Rules 1922 and Supplementary Rules — clause-level working course", schema_version="2.0",
                    generated_at="2026-12-09", authority_warning="Educational working course; not a certified current consolidation.",
                    inventory="clause_inventory.json", coverage_matrix="coverage_matrix.csv", episodes=plans, stats=stats)
    (ROOT / "course_manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(stats, indent=2))


if __name__ == "__main__":
    main()
