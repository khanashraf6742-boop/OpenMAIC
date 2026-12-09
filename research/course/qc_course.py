#!/usr/bin/env python3
"""Validate the clause inventory and every generated text-course package.

This is structural, citation-regression and source-retention QC. It does not
certify legal currentness and it does not pretend that pending media exists.
"""
from __future__ import annotations

import csv
import json
import re
import sys
import wave
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent
MARKER_RE = re.compile(r"\(\s*(\d+(?:-[A-Za-z]+)?|[IVXLCDM]+(?:-[A-Z]+)?|[ivxlcdm]+|[A-Za-z]{1,3})\s*\)")
HEADING_RE = re.compile(r"(?m)^\s*(?:I-A|I|II|III|IV|V|VI|VII|VIII)\s*[.\-–]\s*")

results: list[dict] = []
metrics: dict = {}


def check(name: str, condition: bool, detail: str = "") -> None:
    results.append({"check": name, "status": "pass" if condition else "fail", "detail": detail})


def load_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def tokens(text: str) -> list[str]:
    # Strip structural markers before plain Roman headings; I-A must precede I.
    text = HEADING_RE.sub(" ", text)
    text = MARKER_RE.sub(" ", text)
    return re.findall(r"[A-Za-z0-9]+", text.lower())


def main() -> int:
    required = [
        "clause_inventory.json", "clause_ledger.csv", "coverage_matrix.csv",
        "coverage_matrix.md", "inventory_stats.json", "episode_plan.json",
        "course_manifest.json", "production_stats.json", "sources/SOURCE_REGISTER.md",
        "COURSE_FAQ.md", "course_faq.json",
    ]
    for name in required:
        check(f"file:{name}", (ROOT / name).is_file())
    if any(not (ROOT / name).is_file() for name in required):
        return report()

    inv = load_json(ROOT / "clause_inventory.json")
    rules = inv["rules"]
    segments = inv["segments"]
    overlays = inv["overlays"]
    all_items = segments + overlays
    rule_by_id = {r["rule_id"]: r for r in rules}
    item_by_id = {s["segment_id"]: s for s in all_items}
    source_ids = {s["id"] for s in inv["sources"]}

    metrics["rules"] = len(rules)
    metrics["rules_by_family"] = dict(Counter(r["family"] for r in rules))
    metrics["rules_by_status"] = dict(Counter(r["status"] for r in rules))
    metrics["base_segments"] = len(segments)
    metrics["overlay_segments"] = len(overlays)
    metrics["unique_segment_ids"] = len(item_by_id)

    check("inventory:558 rules", len(rules) == 558, str(len(rules)))
    check("inventory:147 FR", sum(r["family"] == "FR" for r in rules) == 147)
    check("inventory:411 SR", sum(r["family"] == "SR" for r in rules) == 411)
    check("inventory:unique rule IDs", len(rule_by_id) == len(rules))
    check("inventory:unique segment IDs", len(item_by_id) == len(all_items),
          f"{len(all_items) - len(item_by_id)} duplicates")
    check("inventory:79 official/status overlays", len(overlays) == 79, str(len(overlays)))
    check("inventory:known status totals",
          Counter(r["status"] for r in rules) == Counter({"active": 299, "deleted": 74, "not_printed": 179, "cancelled": 5, "omitted": 1}),
          str(Counter(r["status"] for r in rules)))

    segments_by_rule = defaultdict(list)
    for s in segments:
        segments_by_rule[s["rule_id"]].append(s)
    missing_rules = [r["rule_id"] for r in rules if not segments_by_rule[r["rule_id"]]]
    check("inventory:every rule has a segment", not missing_rules, ", ".join(missing_rules))

    bad_item_refs = [s["segment_id"] for s in all_items if s["rule_id"] not in rule_by_id and s["family"] != "OVERLAY"]
    check("inventory:base segment rule references", not bad_item_refs, ", ".join(bad_item_refs[:20]))
    bad_fields = [s["segment_id"] for s in all_items if not all(s.get(k) for k in ("segment_id", "rule_id", "citation", "kind", "text", "status", "source_refs"))]
    check("inventory:required segment fields", not bad_fields, ", ".join(bad_fields[:20]))
    bad_sources = [(s["segment_id"], r.get("source_id")) for s in all_items for r in s.get("source_refs", []) if r.get("source_id") not in source_ids]
    check("inventory:source references resolve", not bad_sources, str(bad_sources[:20]))
    bad_locators = [s["segment_id"] for s in all_items if any(not r.get("locator") for r in s.get("source_refs", []))]
    check("inventory:source locators present", not bad_locators, ", ".join(bad_locators[:20]))
    expected_pages = {"FR 1": 1, "FR 45-A": 17, "SR 116-A": 28, "SR 317-B-11": 55}
    page_results = {rid: rule_by_id[rid].get("page") for rid in expected_pages}
    check("inventory:printed page metadata", page_results == expected_pages, json.dumps(page_results))

    # Text-retention QC compares token multisets, not citation correctness.
    retention_failures = []
    for r in rules:
        if r["status"] != "active":
            continue
        source = Counter(tokens(r["body"]))
        recovered = Counter(tokens(" ".join(s["text"] for s in segments_by_rule[r["rule_id"]])))
        missing = source - recovered
        if missing:
            retention_failures.append({"rule_id": r["rule_id"], "missing": dict(missing)})
    metrics["active_rules_checked_for_text_retention"] = sum(r["status"] == "active" for r in rules)
    metrics["text_retention_failures"] = retention_failures
    check("inventory:active-rule source token retention", not retention_failures, json.dumps(retention_failures, ensure_ascii=False))

    citations = {s["citation"] for s in all_items}
    regression_expectations = {
        "FR 45-A(III)(b)(i)": "FR 45-A licence-fee hierarchy",
        "FR 45-A(IV)(c)(iii)(8)(a)": "FR 45-A Item 8 explanation",
        "FR 45-B(III)(a)(ii)": "FR 45-B requisitioned residence",
        "FR 56 — Note 6(a)": "FR 56 Note 6 conditions",
        "FR 56 — Note 6(b)": "FR 56 Note 6 conditions",
        "FR 56 — Note 6(c)": "FR 56 Note 6 conditions",
        "FR 56(k)(1-A)(b)": "FR 56 shorter notice",
        "FR 56(k)(2)": "FR 56 withdrawal",
        "SR 116(a)(I-A)(ii)": "SR 116 air journey",
        "SR 116(a)(II)(b)(iii)": "SR 116 family explanation",
        "SR 317-B-8A(ii)(c)": "SR 317-B-8A second Roman list",
        "SR 317-B-11(2) — table item (xiii)": "SR 317-B-11 reconstructed table",
        "FR 54(5) — proviso 1 — source item (b)": "FR 54 missing source item (a)",
    }
    for citation, label in regression_expectations.items():
        check(f"citation:{label}", citation in citations, citation)
    forbidden = [
        "FR 45-A(b)(2)(b)(b)", "FR 45-B(b)(4)(e)(c)", "FR 56(m)(a)",
        "FR 56(m)(b)", "FR 56(m)(c)", "SR 317-B-11(2)(b)(xiii)", "FR 54(5)(b)",
    ]
    found_forbidden = sorted(set(forbidden) & citations)
    check("citation:known malformed paths absent", not found_forbidden, ", ".join(found_forbidden))

    warning_text = " ".join(s.get("warning") or "" for s in all_items)
    for label, needle in [
        ("FR 56 OCR withdrawal defect", "rcq uest"),
        ("SR 317-B-5 obsolete table", "obsolete/malformed"),
        ("SR 317-B-11 flattened table", "flattened CGS table"),
        ("SR 116 missing Note 3 text", "Note-3 reads only"),
        ("FR 54 missing item (a)", "omits the preceding item (a)"),
    ]:
        check(f"warning:{label}", needle in warning_text)

    faq = load_json(ROOT / "course_faq.json")
    faq_entries = faq.get("entries", [])
    metrics["faq_entries"] = len(faq_entries)
    check("faq:43 sourced course explanations", len(faq_entries) == 43 and faq.get("status") == "course_explanations_not_official_faq")
    check("faq:unique IDs", len({e.get("faq_id") for e in faq_entries}) == len(faq_entries))
    bad_faq_refs = [e.get("faq_id") for e in faq_entries if not e.get("citation") or not e.get("answer") or not e.get("source_refs")
                    or any(r.get("source_id") not in source_ids for r in e.get("source_refs", []))]
    check("faq:citations and sources present", not bad_faq_refs, ", ".join(bad_faq_refs))
    unresolved_faq = [e.get("faq_id") for e in faq_entries if e.get("citation") not in citations and not e.get("citation", "").startswith("Course orientation")]
    check("faq:working-corpus citations resolve", not unresolved_faq, ", ".join(unresolved_faq))
    check("faq:not represented as official", "not an official DoPT FAQ" in (ROOT / "COURSE_FAQ.md").read_text(encoding="utf-8"))

    plan = load_json(ROOT / "episode_plan.json")
    manifest = load_json(ROOT / "course_manifest.json")
    production = load_json(ROOT / "production_stats.json")
    plan_by_id = {e["episode_id"]: e for e in plan}
    metrics["episodes"] = len(plan)
    check("course:52 episodes", len(plan) == 52 and set(plan_by_id) == {f"E{i:02d}" for i in range(1, 53)})
    bad_faq_episodes = [e.get("faq_id") for e in faq_entries if e.get("episode") and e["episode"] not in plan_by_id]
    check("faq:episode references resolve", not bad_faq_episodes, ", ".join(bad_faq_episodes))
    check("course:manifest episode plan matches", manifest.get("episodes") == plan)
    check("course:authority warning", "not a certified current consolidation" in manifest.get("authority_warning", "").lower())

    all_slide_ids = []
    assigned_item_ids = []
    actual_audio_files = []
    actual_video_files = []
    total_seconds = 0
    total_words = 0
    total_checks = 0
    episode_failures = []

    for e in plan:
        eid = e["episode_id"]
        folder = ROOT / "episodes" / eid
        paths = {k: folder / f for k, f in {
            "episode": "episode.json", "transcript": "transcript.md", "slides": "slides.md",
            "script": "script.json", "audio": "audio_plan.json", "quiz": "quiz.json", "sources": "sources.md",
        }.items()}
        absent = [name for name, path in paths.items() if not path.is_file()]
        if absent:
            episode_failures.append(f"{eid}: missing {', '.join(absent)}")
            continue
        ep = load_json(paths["episode"])
        script = load_json(paths["script"])
        clips = load_json(paths["audio"])
        quiz = load_json(paths["quiz"])
        slides = ep.get("slides", [])
        all_slide_ids.extend(s.get("slide_id") for s in slides)
        assigned_item_ids.extend(ep.get("inventory_segment_ids", []))
        total_seconds += sum(s.get("estimated_seconds", 0) for s in slides)
        total_words += sum(len(s.get("narration", "").split()) for s in slides)
        total_checks += len(quiz)

        if len(slides) != e.get("slide_count") or len(slides) != ep.get("slide_count"):
            episode_failures.append(f"{eid}: slide count mismatch")
        if len(clips) != e.get("audio_clip_count") or len(clips) != ep.get("audio_clip_count"):
            episode_failures.append(f"{eid}: audio clip count mismatch")
        if any(not s.get("citation") or not s.get("text") or not s.get("narration") or not s.get("source_refs") for s in slides):
            episode_failures.append(f"{eid}: slide missing citation/text/narration/source")
        invalid_segment_refs = [sid for s in slides for sid in s.get("segment_ids", []) if sid not in item_by_id]
        if invalid_segment_refs:
            episode_failures.append(f"{eid}: unknown slide segment IDs {invalid_segment_refs[:5]}")
        invalid_slide_sources = [(s.get("slide_id"), r.get("source_id")) for s in slides for r in s.get("source_refs", []) if r.get("source_id") not in source_ids]
        if invalid_slide_sources:
            episode_failures.append(f"{eid}: unknown slide sources {invalid_slide_sources[:5]}")
        ep_item_ids = ep.get("inventory_segment_ids", [])
        slide_item_ids = [sid for s in slides for sid in s.get("segment_ids", [])]
        if set(ep_item_ids) != set(slide_item_ids):
            episode_failures.append(f"{eid}: episode/slide segment coverage mismatch")
        if len(script.get("scenes", [])) != len(slides):
            episode_failures.append(f"{eid}: script scene count mismatch")
        elif any(scene.get("slide_id") != slide.get("slide_id") or scene.get("citation") != slide.get("citation") for scene, slide in zip(script["scenes"], slides)):
            episode_failures.append(f"{eid}: script/slide citation mismatch")

        clip_slide_ids = [sid for clip in clips for sid in clip.get("slide_ids", [])]
        if Counter(clip_slide_ids) != Counter(s.get("slide_id") for s in slides):
            episode_failures.append(f"{eid}: audio plan does not cover each slide once")
        narration_by_id = {s["slide_id"]: s["narration"] for s in slides}
        for clip in clips:
            expected = "\n\n".join(narration_by_id[sid] for sid in clip.get("slide_ids", []))
            if clip.get("text") != expected:
                episode_failures.append(f"{eid}: {clip.get('clip_id')} narration mismatch")
            if clip.get("status") != "pending":
                episode_failures.append(f"{eid}: {clip.get('clip_id')} status is not pending")
            media = folder / clip.get("file", "")
            if media.exists():
                actual_audio_files.append(media)
        if any((folder / "audio").glob("*.wav")) and not actual_audio_files:
            episode_failures.append(f"{eid}: unplanned WAV files present")
        actual_video_files.extend(sorted(folder.glob("*.mp4")))

        if len({q.get("check_id") for q in quiz}) != len(quiz) or any(not q.get("citation") or not q.get("model_answer") or not q.get("source_refs") for q in quiz):
            episode_failures.append(f"{eid}: invalid quiz entries")
        transcript = paths["transcript"].read_text(encoding="utf-8")
        slides_md = paths["slides"].read_text(encoding="utf-8")
        for slide in slides:
            if slide["slide_id"] not in transcript or slide["citation"] not in transcript:
                episode_failures.append(f"{eid}: transcript missing {slide['slide_id']}")
                break
            if slide["slide_id"] not in slides_md:
                episode_failures.append(f"{eid}: slides.md missing {slide['slide_id']}")
                break
        sources_md = paths["sources"].read_text(encoding="utf-8")
        if any(source_id not in sources_md for source_id in e.get("source_ids", [])):
            episode_failures.append(f"{eid}: sources.md missing a declared source")

    check("course:all episode packages valid", not episode_failures, "; ".join(episode_failures[:30]))
    metrics["episode_failures"] = episode_failures
    metrics["slides"] = len(all_slide_ids)
    metrics["unique_slide_ids"] = len(set(all_slide_ids))
    metrics["knowledge_checks"] = total_checks
    metrics["narration_words"] = total_words
    metrics["estimated_seconds"] = total_seconds
    metrics["estimated_hours"] = round(total_seconds / 3600, 2)
    check("course:unique slide IDs", len(all_slide_ids) == len(set(all_slide_ids)))
    check("course:every inventory item assigned once", Counter(assigned_item_ids) == Counter(item_by_id.keys()),
          f"assigned={len(assigned_item_ids)}, inventory={len(item_by_id)}")
    check("course:manifest totals", production.get("episodes") == len(plan) and production.get("slides") == len(all_slide_ids)
          and production.get("knowledge_checks") == total_checks and production.get("narration_words") == total_words
          and production.get("estimated_hours") == round(total_seconds / 3600, 2))
    check("course:pending media status explicit", production.get("status") == "text_packages_complete_audio_video_pending"
          and production.get("generated_audio_clips") == 0 and production.get("rendered_videos") == 0,
          json.dumps(production, ensure_ascii=False))

    valid_wavs = 0
    for path in actual_audio_files:
        try:
            with wave.open(str(path), "rb") as wav:
                if wav.getnframes() > 0 and wav.getframerate() > 0:
                    valid_wavs += 1
        except (wave.Error, EOFError):
            pass
    metrics["actual_audio_files"] = len(actual_audio_files)
    metrics["valid_wav_files"] = valid_wavs
    metrics["actual_video_files"] = len(actual_video_files)
    check("production:reported audio matches disk", production.get("generated_audio_clips") == valid_wavs)
    check("production:reported video matches disk", production.get("rendered_videos") == len(actual_video_files))

    with (ROOT / "coverage_matrix.csv").open(encoding="utf-8", newline="") as fh:
        coverage = list(csv.DictReader(fh))
    metrics["coverage_rows"] = len(coverage)
    check("coverage:558 rule rows", len(coverage) == len(rules))
    check("coverage:all rows covered", all(row.get("coverage") == "covered" for row in coverage))
    check("coverage:rule IDs match inventory", {row.get("rule_id") for row in coverage} == set(rule_by_id))
    bad_coverage_episodes = [row["rule_id"] for row in coverage if any(eid not in plan_by_id for eid in row.get("episodes", "").split(";") if eid)]
    check("coverage:episode references resolve", not bad_coverage_episodes, ", ".join(bad_coverage_episodes[:20]))
    ledger_ok = True
    with (ROOT / "clause_ledger.csv").open(encoding="utf-8", newline="") as fh:
        ledger = list(csv.DictReader(fh))
    ledger_ok = len(ledger) == len(all_items) and {row.get("segment_id") for row in ledger} == set(item_by_id)
    check("ledger:every segment has a row", ledger_ok, f"rows={len(ledger)} items={len(all_items)}")

    placeholder_hits = []
    for path in ROOT.glob("episodes/E*/*.md"):
        text = path.read_text(encoding="utf-8").lower()
        if any(word in text for word in ("lorem ipsum", "todo", "tbd", "insert slide")):
            placeholder_hits.append(str(path.relative_to(ROOT)))
    check("course:no unfinished placeholders", not placeholder_hits, ", ".join(placeholder_hits[:20]))

    return report()


def report() -> int:
    failures = [r for r in results if r["status"] == "fail"]
    passed = len(results) - len(failures)
    status = "pass" if not failures else "fail"
    lines = [
        "# Course QC report", "",
        f"**Status:** {status.upper()} — {passed}/{len(results)} checks passed.", "",
        "> QC validates package structure, source-text retention and known citation regressions. It does not certify that the working corpus is current or authoritative.", "",
        "## Metrics", "",
        "| Metric | Value |", "|---|---:|",
    ]
    for key, value in metrics.items():
        if isinstance(value, (dict, list)):
            value = json.dumps(value, ensure_ascii=False)
        lines.append(f"| `{key}` | {value} |")
    lines += ["", "## Checks", "", "| Check | Status | Detail |", "|---|---|---|"]
    for r in results:
        detail = str(r["detail"]).replace("|", "\\|").replace("\n", " ")
        lines.append(f"| {r['check']} | {r['status'].upper()} | {detail} |")
    lines += ["", "## Residual legal/source risks", "",
              "- CGS FR/SR transcriptions remain non-authoritative working sources.",
              "- The official archive extraction is incomplete and stops at FR 9(25).",
              "- No search proves that no later amendment or OM exists.",
              "- SR 317-B-5 is obsolete/malformed; SR 317-B-11 is reconstructed from a flattened table with explicit gaps.",
              "- Audio and video are pending unless the production metrics above show otherwise.", ""]
    (ROOT / "QC_REPORT.md").write_text("\n".join(lines), encoding="utf-8")
    (ROOT / "qc_results.json").write_text(json.dumps({"status": status, "passed": passed, "total": len(results), "metrics": metrics, "checks": results}, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({"status": status, "passed": passed, "total": len(results), "failures": len(failures)}, indent=2))
    return 0 if not failures else 1


if __name__ == "__main__":
    sys.exit(main())
