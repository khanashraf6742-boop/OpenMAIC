# PRODUCTION STATUS — NPS / UPS / PFRDA / NPS-Gratuity explainer (Dec 2026)

## Scope & decision record
- Requested by owner (14 Dec 2026): "same way" as the CCS (Pension) Rules 2021 build — full ~2 h rule-by-rule whiteboard explainer, same aesthetic/voice/pipeline, Drive-hosted delivery link. Instruments: (i) CCS (Implementation of NPS) Rules, 2021 (G.S.R. 227(E), 31.03.2021 — "CCS NPS Rules 2004" context); (ii) CCS (Payment of Gratuity under NPS) Rules, 2021 (G.S.R. 658(E), 23.09.2021); (iii) PFRDA Act, 2013 + PFRDA (Exits & Withdrawals under NPS) Regulations, 2015 (last amended 16.12.2025); (iv) CCS (Implementation of UPS under NPS) Rules, 2025 (G.S.R. 599(E), 02.09.2025) + DFS notification FX-1/3/2024-PR (24.01.2025) + PFRDA (Operationalisation of UPS under NPS) Regulations, 2025 (19.03.2025) + 23.12.2025 amendment; (v) DoPPW O.Ms incl. 30.05.2024 ₹25 lakh gratuity ceiling.
- Delivery decisions (14 Dec 2026): full ~2 h rule-by-rule scope; sourcing = official Gazette/DoPPW/PFRDA where readable, otherwise on-slide flag — nothing asserted unverified; same delivery as pension build (whiteboard + voice-00 + not-legal-advice footer) with compressed Drive copy for sharing; works on branch arena/460d4282-openmaic (PR #1).

## Status (do not claim built)
- [x] Project scaffolding copied from video/ build pipeline (renderer, assembler, SRT/chapter/audit tooling, fonts) — NOT yet run for NPS content.
- [x] Source map written: `source/SOURCE_NOTES.md` (tiers [P]/[VS]/[F]; every instrument located; verification gaps enumerated).
- [x] Outline written: `OUTLINE.md` (~188 planned slides across 10 parts; will trim to ~164).
- [ ] Script JSON (script_a…k.json) — not started
- [ ] TTS narration (voice-00) — not started (10 clips/turn cap)
- [ ] Frames / assembly / audit / SRT — not started
- [ ] PRODUCTION_STATUS final verification + Drive upload — not started

## Known verification gaps to close before the corresponding slides are scripted
1. CCS NPS Rules 2021 — only Rules 1–6 headings + Forms list read verbatim (cpao.nic.in PDF, chunk 0). Read chunks 1–7; verify Rule 10 option text verbatim (Forms 1/2).
2. CCS (UPS) Rules 2025 (G.S.R. 599(E)) — only Ch. I (definitions) read (thc.nic.in PDF, chunk 0). Read chunks 1–10; verify Rules 4, 10, 13–29 text, esp. Rule 10 Form 1/2 and the switch clause; verify Rule 29 (retirement notification) exact text.
3. PFRDA (Exits & Withdrawals) Regulations 2015 — consolidate "last amended 16.12.2025" text (NPS Trust list) before asserting any govt-sector exit percentage; Dec-2025 amendments mostly non-govt.
4. 00.01.2024 ₹25L O.M. — verified (O.M. 28/03/2024-P&PW(B)/Gratuity/9559, 01.01.2024, covers NPS gratuity rules); formal rule amendment pending as of O.M. date — note on-slide.
5. 23.12.2025 PFRDA amendment scope — read the notification before any slide on it; until then it stays [F].
6. UPS tax treatment (80CCD) — not yet verified; either verify or omit from slides.
7. NPS vs EPF comparisons, state-Govt UPS uptake list — out of scope (CS-only explainer) unless needed for context.

## House rules (carried from pension-rules build)
- Whiteboard aesthetic; Kalam Bold / PatrickHand; NO U+2192 (fonts lack it) — ASCII "->"; "Rs" not "₹" in rendered text; 2-line footer legal-advice disclaimer; density-proportional runtime; no duplicated content; TTS voice-00; max 10 clips/turn; audit.py run on every build; MP4 git-ignored; SRT 2×42 packing; chapters from 00:00:00; frames git-ignored.
