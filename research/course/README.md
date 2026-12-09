# FR 1922 / Supplementary Rules — clause-level working course

This package is an exhaustive, multi-episode course built from the restored working corpus. It covers printed rules and suffixes, deleted/cancelled/not-printed entries, clauses, provisos, explanations, notes, tables, source gaps and labelled official-OM overlays.

> **Authority warning:** This is an educational working course, not a certified current consolidation. The CGS FR/SR files are non-authoritative transcriptions; the official archive extraction is incomplete; OMs are overlays retrieved through labelled mirrors. No search proves that no later amendment exists. Verify live official sources before administrative reliance.

## Current package

| Metric | Count |
|---|---:|
| Rules / printed suffix entries | 558 (147 FR + 411 SR) |
| Rule statuses | 299 active; 74 deleted; 179 not printed; 5 cancelled; 1 omitted |
| Base inventory segments | 1,677 |
| Official/status overlay segments | 79 |
| Unique segment IDs | 1,756 |
| Episodes | 52 |
| Slides | 1,771 |
| Planned audio clips | 348 |
| Narration words | 60,029 |
| Estimated duration at 135 wpm | 7.47 hours |
| Knowledge checks | 239 |
| Sourced course FAQs | 43 |
| Generated audio / video | 0 / 0 |

Audio and video are **pending**, not fabricated. See `PRODUCTION_STATUS.md`.

## Start here

1. Read `COURSE_FAQ.md` for common questions and their citations.
2. Use `coverage_matrix.md` or `coverage_matrix.csv` to find the episode(s) for a rule.
3. Use `clause_ledger.csv` to trace a segment ID to its citation, source and episode.
4. Open the relevant `episodes/E##/transcript.md` or `slides.md`.
5. Check `sources/SOURCE_REGISTER.md` and the cited source file before relying on any statement.
6. Review `RECONCILIATION_LOG.md` for known source defects and unresolved risks.

## Package layout

```text
research/course/
├── README.md
├── COURSE_FAQ.md / course_faq.json
├── RECONCILIATION_LOG.md
├── QC_REPORT.md / qc_results.json
├── PRODUCTION_STATUS.md
├── clause_inventory.json
├── clause_ledger.csv
├── coverage_matrix.csv / coverage_matrix.md
├── inventory_stats.json
├── episode_plan.json
├── course_manifest.json
├── production_stats.json
├── sources/
│   ├── SOURCE_REGISTER.md
│   ├── cgs_fr_2023_chunk_00.md … _14.md
│   ├── cgs_sr_2023_chunk_00.md … _23.md
│   └── dopt_*.md
├── episodes/
│   └── E01 … E52/
│       ├── episode.json
│       ├── transcript.md
│       ├── slides.md
│       ├── script.json
│       ├── audio_plan.json
│       ├── quiz.json
│       ├── sources.md
│       └── audio/          # planned paths only until audio is generated
└── build_inventory.py
    build_course.py
    build_faq.py
    update_production_status.py
    qc_course.py
```

## Episode map

| Episodes | Coverage |
|---|---|
| E01 | Authority, scope, citation method and verification workflow |
| E02–E07 | FR 1–21: application, relaxation, definitions, health, service and lien |
| E08–E12 | FR 22–40: pay fixation, increments, penalties, officiating pay and temporary posts |
| E13–E19 | FR 41–55: source gaps, residence rent, fees, additional charge, allowances and suspension |
| E20–E23 | FR 56 and Pension Rule 43: retirement, extensions, review and voluntary retirement |
| E24–E27 | FR 57–127: leave/joining-time gaps and foreign service |
| E28–E36 | SR 1–113: definitions, allowances and travelling-allowance foundations |
| E37–E43 | SR 114–195: transfer travel, examinations, official journeys and TA control |
| E44–E47 | SR 196–317: service books, leave/joining-time gaps, foreign service and residence allotment |
| E48–E50 | SR 317-B-1–26: Delhi General Pool accommodation |
| E51–E52 | SR 318–335: FR 45-A/B residence valuation and synthesis |

## Citation conventions

- `FR 45-A(III)(b)(i)` identifies a clause in the working transcription.
- `— proviso N`, `— note N`, `— explanation N` and `— continuation N` distinguish repeated or page-split material.
- `— table row N` identifies a preserved row in a collapsed table.
- `OV-*` segment IDs identify official/status overlays; they do not convert the underlying CGS transcription into authoritative text.
- Every generated slide has a citation and one or more source references. Orientation/synthesis slides cite the archive/currentness warning instead of a rule clause.

## Rebuild and validate

Only Python 3's standard library is required.

```bash
cd research/course
python3 build_inventory.py
python3 build_course.py
python3 build_faq.py
python3 update_production_status.py
python3 qc_course.py
```

`qc_course.py` exits non-zero on failure and rewrites `QC_REPORT.md` plus `qc_results.json`. It checks:

- 558-rule inventory and unique segment IDs;
- source references and printed-page metadata;
- zero missing source tokens for active rules;
- known citation regressions in FR 45-A/B, FR 54, FR 56, SR 116 and SR 317-B;
- every inventory item assigned exactly once across 52 episodes;
- slide/transcript/script/quiz/audio-plan consistency;
- FAQ citation and episode references;
- coverage matrix and clause-ledger completeness;
- media counts derived from valid files actually on disk.

A passing QC result does not certify legal currentness or correctness.

## Production policy

- No speech is generated by the builders.
- `audio_plan.json` contains planned clip text and pending WAV paths.
- `update_production_status.py` counts a clip only after a non-empty, readable WAV exists; it counts video only for a non-empty MP4.
- Voice licensing and consent remain unresolved. Do not promise commercial or unrestricted audio rights.
- Historical TTS tooling was not recovered; any future voice/rendering pipeline must document its model, licence, consent and reproducibility.

## Known gaps requiring official follow-up

- Complete current official FR/SR compilation and appendices;
- current Directorate of Estates accommodation-entitlement table;
- current travel-rate tables and the MOF orders referenced by SR 116;
- missing SR 130 proviso text and SR 116 Note 3;
- official reconciliation of the flattened SR 317-B-11 retention table;
- current leave/joining-time rules for the not-printed FR/SR ranges;
- verification of all OM extracts against issuing-server/Gazette copies;
- an official FAQ collection, if one is to be cited as such.
