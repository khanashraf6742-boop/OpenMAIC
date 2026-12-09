# Course QC report

**Status:** PASS — 66/66 checks passed.

> QC validates package structure, source-text retention and known citation regressions. It does not certify that the working corpus is current or authoritative.

## Metrics

| Metric | Value |
|---|---:|
| `rules` | 558 |
| `rules_by_family` | {"FR": 147, "SR": 411} |
| `rules_by_status` | {"active": 299, "deleted": 74, "not_printed": 179, "cancelled": 5, "omitted": 1} |
| `base_segments` | 1677 |
| `overlay_segments` | 79 |
| `unique_segment_ids` | 1756 |
| `active_rules_checked_for_text_retention` | 299 |
| `text_retention_failures` | [] |
| `faq_entries` | 43 |
| `episodes` | 52 |
| `episode_failures` | [] |
| `slides` | 1771 |
| `unique_slide_ids` | 1771 |
| `knowledge_checks` | 239 |
| `narration_words` | 60029 |
| `estimated_seconds` | 26898 |
| `estimated_hours` | 7.47 |
| `actual_audio_files` | 0 |
| `valid_wav_files` | 0 |
| `actual_video_files` | 0 |
| `coverage_rows` | 558 |

## Checks

| Check | Status | Detail |
|---|---|---|
| file:clause_inventory.json | PASS |  |
| file:clause_ledger.csv | PASS |  |
| file:coverage_matrix.csv | PASS |  |
| file:coverage_matrix.md | PASS |  |
| file:inventory_stats.json | PASS |  |
| file:episode_plan.json | PASS |  |
| file:course_manifest.json | PASS |  |
| file:production_stats.json | PASS |  |
| file:sources/SOURCE_REGISTER.md | PASS |  |
| file:COURSE_FAQ.md | PASS |  |
| file:course_faq.json | PASS |  |
| inventory:558 rules | PASS | 558 |
| inventory:147 FR | PASS |  |
| inventory:411 SR | PASS |  |
| inventory:unique rule IDs | PASS |  |
| inventory:unique segment IDs | PASS | 0 duplicates |
| inventory:79 official/status overlays | PASS | 79 |
| inventory:known status totals | PASS | Counter({'active': 299, 'not_printed': 179, 'deleted': 74, 'cancelled': 5, 'omitted': 1}) |
| inventory:every rule has a segment | PASS |  |
| inventory:base segment rule references | PASS |  |
| inventory:required segment fields | PASS |  |
| inventory:source references resolve | PASS | [] |
| inventory:source locators present | PASS |  |
| inventory:printed page metadata | PASS | {"FR 1": 1, "FR 45-A": 17, "SR 116-A": 28, "SR 317-B-11": 55} |
| inventory:active-rule source token retention | PASS | [] |
| citation:FR 45-A licence-fee hierarchy | PASS | FR 45-A(III)(b)(i) |
| citation:FR 45-A Item 8 explanation | PASS | FR 45-A(IV)(c)(iii)(8)(a) |
| citation:FR 45-B requisitioned residence | PASS | FR 45-B(III)(a)(ii) |
| citation:FR 56 Note 6 conditions | PASS | FR 56 — Note 6(a) |
| citation:FR 56 Note 6 conditions | PASS | FR 56 — Note 6(b) |
| citation:FR 56 Note 6 conditions | PASS | FR 56 — Note 6(c) |
| citation:FR 56 shorter notice | PASS | FR 56(k)(1-A)(b) |
| citation:FR 56 withdrawal | PASS | FR 56(k)(2) |
| citation:SR 116 air journey | PASS | SR 116(a)(I-A)(ii) |
| citation:SR 116 family explanation | PASS | SR 116(a)(II)(b)(iii) |
| citation:SR 317-B-8A second Roman list | PASS | SR 317-B-8A(ii)(c) |
| citation:SR 317-B-11 reconstructed table | PASS | SR 317-B-11(2) — table item (xiii) |
| citation:FR 54 missing source item (a) | PASS | FR 54(5) — proviso 1 — source item (b) |
| citation:known malformed paths absent | PASS |  |
| warning:FR 56 OCR withdrawal defect | PASS |  |
| warning:SR 317-B-5 obsolete table | PASS |  |
| warning:SR 317-B-11 flattened table | PASS |  |
| warning:SR 116 missing Note 3 text | PASS |  |
| warning:FR 54 missing item (a) | PASS |  |
| faq:43 sourced course explanations | PASS |  |
| faq:unique IDs | PASS |  |
| faq:citations and sources present | PASS |  |
| faq:working-corpus citations resolve | PASS |  |
| faq:not represented as official | PASS |  |
| course:52 episodes | PASS |  |
| faq:episode references resolve | PASS |  |
| course:manifest episode plan matches | PASS |  |
| course:authority warning | PASS |  |
| course:all episode packages valid | PASS |  |
| course:unique slide IDs | PASS |  |
| course:every inventory item assigned once | PASS | assigned=1756, inventory=1756 |
| course:manifest totals | PASS |  |
| course:pending media status explicit | PASS | {"episodes": 52, "slides": 1771, "required_audio_clips": 348, "narration_words": 60029, "estimated_hours": 7.47, "knowledge_checks": 239, "generated_audio_clips": 0, "rendered_videos": 0, "status": "text_packages_complete_audio_video_pending"} |
| production:reported audio matches disk | PASS |  |
| production:reported video matches disk | PASS |  |
| coverage:558 rule rows | PASS |  |
| coverage:all rows covered | PASS |  |
| coverage:rule IDs match inventory | PASS |  |
| coverage:episode references resolve | PASS |  |
| ledger:every segment has a row | PASS | rows=1756 items=1756 |
| course:no unfinished placeholders | PASS |  |

## Residual legal/source risks

- CGS FR/SR transcriptions remain non-authoritative working sources.
- The official archive extraction is incomplete and stops at FR 9(25).
- No search proves that no later amendment or OM exists.
- SR 317-B-5 is obsolete/malformed; SR 317-B-11 is reconstructed from a flattened table with explicit gaps.
- Audio and video are pending unless the production metrics above show otherwise.
