# PRODUCTION STATUS — NPS / UPS / PFRDA / NPS-Gratuity explainer (Dec 2026)

## Scope & decision record
- Requested by owner (Dec 2026): "same way" as the CCS (Pension) Rules 2021 build — full ~2 h rule-by-rule whiteboard explainer, same aesthetic/voice/pipeline, Drive-hosted delivery link (compressed <100 MB share copy; the full-quality master is never uploaded to Drive). Instruments: (i) CCS (Implementation of NPS) Rules, 2021 (G.S.R. 227(E), 31.03.2021); (ii) CCS (Payment of Gratuity under NPS) Rules, 2021 (G.S.R. 658(E), 23.09.2021); (iii) PFRDA Act, 2013 + PFRDA (Exits & Withdrawals under NPS) Regulations, 2015 (consolidated, last amended 16.12.2025; published 02.02.2026); (iv) PFRDA (Operationalisation of UPS under NPS) Regulations, 2025 (19.03.2025, eff. 01.04.2025) + DFS notification FX-1/3/2024-PR (24.01.2025) + CCS (UPS under NPS) Rules, 2025 (G.S.R. 599(E), 02.09.2025) + PFRDA Amendment 23.12.2025 [F]; (v) DoPPW O.Ms incl. 30.05.2024 Rs 25L gratuity ceiling and 04.11.2026 DR 63% (w.e.f. 01.07.2026).
- Branch arena/460d4282-openmaic (PR #1). Remote is source of truth; never force-push.

## Status (as of HEAD 05340b8)
- [x] Pipeline rebranded to NPS (render_slides/assemble/make_subtitles/audit outputs renamed)
- [x] Source map: source/SOURCE_NOTES.md (tiers [P]/[VS]/[F])
- [x] OUTLINE.md — 10 parts, ~164 target; ACTUAL: 200 slides authored across script_a..k
- [x] All 200 slides authored + JSON-validated (a=10, b=14, c=18, d=24, e=22, f=18, g=34, h=16, i=14, j=18, k=12); narration ~119,259 chars (~149 min speech @800 cpm) => ~2 h with zoom/fades
- [x] Renderer schema alignment (compare -> 3-col table; flow -> flowchart nodes) — all 200 frames rendered & visually spot-checked (g01/g05/k06/01_rebuild_title)
- [x] .build-venv rebuilt (pillow 13.0.0, imageio-ffmpeg, fonttools)
- [x] tools_gen_audio_plan.py added; audio_plan.json builds from script order
- [ ] TTS voice-00: 20/200 clips done (part a 10/10; part b 10/10 — NOTE: b01 clip audio text differs slightly from script b01 narration; REGENERATE b01 to exact script text next TTS turn). Remaining: 180 clips
- [ ] Assembly / audit / SRT — once TTS complete
- [ ] Drive upload (compressed copy) — once master assembled

## Build artifacts
- frames/ rendered 200/200 (git-ignored). audio/ committed (one-shot TTS artifact). MP4/SRT git-ignored except movie/srt outputs per repo convention.

## Known verification gaps / flags on slides
1. ~~CCS NPS Rules 2021 only Rules 1-6 read~~ CLOSED — full PDF read (chunks 1-6): Rules 1-30 verified verbatim incl. Rule 10/11-30, Forms 1-4, Rule 8 interest (PPF rate; DFS F.No. 1/3/2016-PR; Expenditure O.M. 12.04.2019), Rule 12(7) deferral cross-ref. Rule 17 boarding-out text NOT verbatim-read — flagged on slide d11.
2. CCS (UPS) Rules 2025 (G.S.R. 599(E)) — only pp. 1-2 of gazette read (definitions start). Slides g19-g22, g27 carry [F] flags on Rule 10/Form 1/2 mechanics and switch clause; do NOT assert verbatim text until gazette PDF read.
3. PFRDA Exit Regs — CLOSED for govt sector: consolidated PDF (02.02.2026) read verbatim; Reg. 3(1)(a)-(d): 40% default annuity (superannuation; stay till 85; Rs 8L/12L tiers; deferral till 85), 80% mandatory annuity (resignation/dismissal/removal; Rs 5L floor), death 80% + 8L/12L tiers, invalidation/premature retirement => clause (a) path, missing-person 20%/80%. Default annuity order: self+spouse -> mother -> father -> children -> legal heirs; return of purchase price.
4. FIXED (misdated): Rs 25L gratuity ceiling applies w.e.f. 01.01.2024 per DoPPW O.M. No. 28/03/2024-P&PW(B)/Gratuity/9559 dated **30.05.2024** (trigger: 7th CPC DA >= 50%; Expenditure O.M. 12.03.2024). Never quote Rs 20L.
5. 23.12.2025 PFRDA (UPS) amendment scope — still [F]; railways RBE No. 20/2026 (13.03.2026) also [F]; UPS tax (80CCD / 10(12A) / lump-sum head) — all slides flagged [F]; CA verification advised on-slide.
6. Rule 10 (G.S.R. 599(E)) mechanics + O.M. 57/01/2025-P&PW(B)/UPS/10498 (18.06.2025) — text unverified; slide g19 flagged.
7. b08 ("Rule 25 resumption mechanics") — Rule 25 (deputation) read verbatim; the cross-reference stays flagged as approximate. b12 grievance helplines — sites cited, numbers not asserted (change frequently).
8. Tape 20/200 TTS done; audio b01 must be regenerated to match script text exactly.

## House rules (carried from pension-rules build)
- Whiteboard aesthetic; Kalam Bold / PatrickHand; NO U+2192 in rendered text (ASCII -> wraps as glyph risk avoided by convert; e-conversions used ->) — Kalam/Calam tested OK with em-dash and middle dot; "Rs" not the rupee sign; 2-line footer legal-advice disclaimer; density-proportional runtime; no duplicated slides; voice-00; max 10 clips/turn; audit.py run on every build; MP4 git-ignored; SRT 2x42 packing; chapters from 00:00:00; audio/ committed; frames/ git-ignored.
