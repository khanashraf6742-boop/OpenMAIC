# PRODUCTION STATUS

## Current build (Dec 2026) — 143-slide "full masterclass" edition
- **Sources**: `script_a.json` … `script_i.json` — 143 slides total: a/b = 34 overview (rules at a glance), c = Rules 1–10, d = Rules 11–30, e = Rules 31–32, f = Rules 33–43, g = Rules 44–49, h = Rules 50–52, i = Rules 53–87 + full DoPPW O.M. timeline + master recap / myths / closing.
- **Audio**: voice-00; one narration clip per slide (143/143), all committed under `video/audio/` (tracked since `cc94877`); `audio_plan.json` regenerates from the scripts via `make_audio_plan.py`.
- **Rebuild**: `python3 render_slides.py` (143 jpgs → `frames/`) then `python3 assemble.py` (uses imageio-ffmpeg bundled binary, not system ffmpeg). Frames and `tmp/` are git-ignored; the MP4 is git-ignored; audio is committed because TTS is a one-shot expensive artifact.
- **Latest full build output**: `video/CCS_Pension_Rules_2021_Explainer.mp4` — **01:42:43** runtime, 1920×1080, 24 fps, h264/AAC (mono 44.1 kHz), ~124 MB, full `-f null` decode pass clean (exit 0, no errors, 11 Dec 2026). Deck is 143 slides / 143 narration clips. Runtime is content-derived at current narration density — **this is ~17 min short of the ~2 h target**; reaching ~2 h needs additional material (e.g., more worked Rule-based examples or denser Part-10 content), not padding.
- Renderer v3: sticky-note grid, KEY NUMBER callouts, `type=table` (auto-shrink/zebra/col_fracs), `type=flowchart` (numbered nodes), `type=compare` (two-panel), footer clears the rail, rail auto-shrinks for >55-slide decks.
- Delivered as an explainer; **not legal advice** — every slide carries the footer disclaimer; the notification text governs over any paraphrase.
- Coverage note: the official Gazette PDF (pensionersportal.gov.in) ends at Rule 50(5)(a). Rules 50(6)+, 51, 52 and 53–87 derive from verified reproductions and DoPPW O.Ms and are flagged as such on-slide; see `video/source/SOURCE_NOTES.md`.
- Known open item (unchanged): G.S.R. 410(E)'s 120-day commencement vs the 15.10.2024 live date on Bhavishya — flagged on slides 01/29/34 (and repeated in Part 10 narration); no corrigendum verified as of recording.
- 8th CPC: ToR 28.10.2025 (Desai); report expected ~May 2027 — entire film's ceilings/rates are provisional pending that report.
- DR 63% w.e.f. 01.07.2026 (O.M. 04.11.2026, No. 42/02/2024-P&PW(D)/E-9475). Additional pension/FP ladder payable from 1st of the birth month (O.M. 38/10(03)/2025-P&PW(A); Rule 44(6) / Rule 50(3)). ₹25 lakh gratuity ceiling w.e.f. 01.01.2024 (O.M. 30.05.2024). Form 6-A live 15.10.2024 (O.M. 15.10.2024). Provisional family pension within 15 days (Rule 75(1); O.M. 29.10.2026). ₹9,000 floor pension; ordinary FP 30% (max ₹75,000) / enhanced 50% (max ₹1,25,000; 7 yrs or would-be 67 after retirement; 10 yrs service death). Multiple widows: equal shares (Rule 50(8)(a); O.M. 09.03.2023). Rule 66(2) 2-year revision bar without DoPPW concurrence. Grievance 30-day service standard (O.M. 31.10.2025, restated 26.10.2026).
- No singing or background music by design; TTS voice is voice-00 (Indian English).

## Verification checklist (this build)
- [x] 143/143 frames rendered clean
- [x] 143/143 narration clips present (all ≥ 40 KB, ID3 headers sane)
- [x] Final MP4 encoded and runtime measured: 01:42:43.36 (imageio-ffmpeg probe); full decode clean
- [x] No legal-advice claims; unverifiable assertions flagged on-slide

## Earlier audit log (Dec 2026, pre-extension build)
- Audit performed: DR 63% w.e.f. 01.07.2026; additional pension payable from 1st of month; Form 6-A live date; grievance timelines; ₹25 lakh ceiling; 15-day provisional FP; missing-person procedure; multiple-wife equal shares; no adverse revision after 2 years without DoPPW concurrence; residuary gratuity = Rule 45(3); NPS carve-out for Invalid/Family pension; reinstatement gap needs express regularisation (O.M. 26.10.2026).
- Resolved earlier errors: Rule 51 ≠ other numbers for missing persons; residuary gratuity is Rule 45(3), not Rule 48; additional pension rule number fixed; "single spouse first" corrected to equal shares.
