# PRODUCTION STATUS

## Current build (11–12 Dec 2026) — 164-slide "full masterclass" edition
- **Deliverable**: `video/CCS_Pension_Rules_2021_Explainer.mp4` — **01:59:26** runtime, 1920×1080, 24 fps, h264/AAC (mono 44.1 kHz), ~144 MB; **limited-range yuv420p(tv)** (was yuvj420p), **moov/faststart** enabled; full `-f null` decode pass clean (exit 0, no errors, 12 Dec 2026). The earlier 21-min overview and the 1:42 overview+Parts rebuild are obsolete.
- **164 slides** across `script_a.json`…`script_j.json`: a/b = 34 overview, c = Rules 1–10, d = Rules 11–30, e = Rules 31–32, f = Rules 33–43, g = Rules 44–49, h = Rules 50–52, i = Rules 53–87 + O.M. timeline + master recap, **j = Part X — worked computations & examinable nuances** (21 new slides: retirement/death/service gratuity worked examples, the ₹25 lakh ceiling bite, residuary gratuity queue, types-of-pension nuance matrix + three-exit worked comparison, Rule 8 full anatomy/worked timeline/trap table/Rule 7-vs-8-vs-66(2) comparison, would-be-67 and birthday-month worked FP math, share-table re-division ledger, commutation worked example, 16-number desk sheet), then the myths round and closing.
- **Audio**: 164/164 narration clips (voice-00), all committed under `video/audio/` (tracked since `cc94877`). `make_audio_plan.py` regenerates the plan; `make_subtitles.py` generates **CCS_Pension_Rules_2021_Explainer.srt** (1529 cues, 2-line cues, timing matched to the assemble model) and **chapters.txt** (164 markers) / **chapters_parts.txt** (9 parts) — both SRT and chapters are tracked in git.
- **Renderer v3.1**: sticky-note layouts; `type=table` (auto-shrink/zebra), `type=flowchart`, `type=compare`; footer now renders a full 2-line disclaimer that fits even at 164 slides (rail auto-shrinks); title slide carries a "CURRENT AS OF DEC 2026 · DR MOVES…" ribbon. Frames/`tmp/`/MP4 are git-ignored build artifacts.
- Rebuild: `python3 render_slides.py && python3 assemble.py` (assemble needs imageio-ffmpeg; it does NOT use system ffmpeg). Runtime estimated up-front by `make_subtitles.py` (01:59:26 model matched the actual probe exactly).

## Compliance & caveats (unchanged, on-slide)
- Delivered as an explainer; **not legal advice** — every slide footer states it; the notification text governs over any paraphrase.
- Official Gazette PDF ends at Rule 50(5)(a); Rules 50(6)+/51/52/53–87 derive from verified reproductions/O.Ms and are flagged on-slide; see `video/source/SOURCE_NOTES.md`.
- G.S.R. 410(E) 120-day commencement vs 15.10.2024 live date — unresolved; flagged on slides 01/29/34 and i15; do not assert a fixed date.
- 8th CPC report due ~May 2027 — ceilings/rates re-price when it lands. DR moves January/July (63% from 01.07.2026, O.M. 04.11.2026).
- Announced live uncertainties stay flagged; no 2024–2026 order is asserted without the citation captured in this file/SOURCE_NOTES.

## Audit & stress test (12 Dec 2026) — `audit.py`, run on every build
Machine-checked facets (exit 1 on any FAIL): slide JSON inventory & per-type schema; glyph coverage of ALL non-ASCII chars used by slides/CALLOUTS against both Kalam-Bold and PatrickHand cmaps (12 chars pass; U+2192 purged — fonts lack it); renderer geometry estimated with the renderer's own fonts (no table/compare/flowchart/bullet overflow ≤ H-118); all 164 clips decode with `-xerror` and ≥ 40 KB; SRT monotonic, ≤ 2×42 cols, exact narration reconstruction; chapters ascending from 00:00:00. Result: **0 FAIL / 0 warn**. Known residual: SRT timing is proportional, not word-level forced alignment; TTS pronunciation is voice-00's business (spot-checked).

## Verification checklist (this build)
- [x] 164/164 frames rendered clean (v3.1; spot-checked j07/j10/j19 + title)
- [x] 164/164 narration clips present; full audio probe (durations sum ≈ 99 min) + per-clip size/ID3 sanity
- [x] SRT generated from the same timing model as assemble.py (1529 cues)
- [x] Final MP4 probe: 01:59:26.56; limited-range tv tag; faststart; full decode clean
- [x] `audit.py` run: 0 FAIL / 0 warn (schema, glyphs, geometry, audio decode, SRT, chapters)
- [x] QA sweep of scripts: no repeated-word defects ("twenty twenty …" is intentional), no narration > 1500 chars, keys unique
- [x] Footer disclaimer fully visible at 164-slide rail; title "current as of" ribbon added

## Earlier audit log (Dec 2026, pre-extension builds)
- Audit: DR 63% w.e.f. 01.07.2026; additional pension/FP ladder payable from 1st of birth month (O.M. 38/10(03)/2025-P&PW(A)); Form 6-A live 15.10.2024; grievance timelines (O.M. 31.10.2025, restated 26.10.2026); ₹25 lakh gratuity ceiling from 01.01.2024 (O.M. 30.05.2024); 15-day provisional FP (Rule 75(1)); missing-person Rule 51 (O.M. 29.10.2026); multiple-wife equal shares (Rule 50(8)(a); O.M. 09.03.2023); Rule 66(2) 2-year bar (18.10.2024 & 30.10.2025); residuary gratuity = Rule 45(3); NPS carve-outs (Rule 39/50); Rule 25 reinstatement (O.M. 26.10.2026); 8th CPC ToR 28.10.2025; Form 6-A merges the 9 forms (G.S.R. 410(E), 16.07.2024).
- Resolved earlier errors: Rule 51 numbering; residuary gratuity = Rule 45(3) (not Rule 48); additional-pension rule number; "single spouse first" → equal shares; trailing-zeros narration glitch (j02 fixed in f976eee).
