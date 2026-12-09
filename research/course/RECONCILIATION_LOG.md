# Reconciliation log

This log records source defects, parser repairs and unresolved risks in the FR/SR working course. It is not a legal opinion or a certificate of currentness.

## Authority and scope decisions

| Issue | Treatment | Residual risk |
|---|---|---|
| CGS FR/SR PDFs are secondary transcriptions | Labelled `non_authoritative_secondary`; retained as the working corpus | OCR, omissions, obsolete text and layout loss remain possible |
| Official DoPT archive extraction is incomplete | Recorded as readable only through printed p.64 / FR 9(25) | No complete official current compilation was obtained |
| DoPT OMs were retrieved through mirrors | Labelled `official_om_mirror`; structured extracts saved locally | Verify quotations and numbering against the issuing server/Gazette before publication |
| Absence from the working corpus | Status `not_printed` with a warning; never treated as repeal | Current legal status requires official verification |
| No official FAQ collection obtained | `COURSE_FAQ.md` is explicitly a set of course explanations with citations | It must not be cited as an official DoPT FAQ |
| No current Directorate of Estates entitlement table, travel-rate tables or complete appendices obtained | Explicit source-gap warnings | Do not use the course to determine current rates/entitlements |

## Parser and citation repairs

| Area | Defect found | Repair |
|---|---|---|
| Page locators | Page furniture was removed before folios could be recorded; inline footers could delete adjacent rule text | Preserve footers until page metadata is captured, remove only the furniture, and align offsets without collapsing newlines |
| FR 45-A/B | Main clauses I–VIII and nested licence-fee provisions collapsed into implausible paths such as `FR 45-A(b)(2)(b)(b)` | Restore plain-text Roman headings as structural markers; repair Roman/letter/numeric sibling handling; retain the reused Item (8)/Clause IV(d) letters at their proper levels |
| FR 45-C | Rule-level Notes 1–3 inherited Clause (vi) | Reset explicit numbered notes to rule level and cite `FR 45-C — Note N` |
| FR 56 Notes 1–6 | Notes inherited `FR 56(m)(iii)`; Note 6 conditions `(a)`–`(c)` were miscited as `FR 56(m)(a–c)` | Reset explicit notes to rule level and cite conditions as `FR 56 — Note 6(a–c)` |
| FR 56(k) | Proviso sub-items and `(1-A)` were miscited under root letters or `(b)(2)` | Restore `FR 56(k)(1)(a–c)`, `FR 56(k)(1-A)(a/b)` and `FR 56(k)(2)` |
| FR 56(k)(2) | OCR reads “within the intended date” and contains `rcq uest` | Preserve the defect and attach the 01.12.2022 OM overlay stating approval plus a request at least 15 days before intended retirement |
| SR 116 | Journey headings `I`, `I-A` and `II` were printed without parentheses; air/road content collapsed under `(a)(2)/(b)` | Restore headings as `(I)`, `(I-A)` and `(II)` and repair the air `(ii)` and road `(b)` transitions |
| SR 317-B-8A | Roman items `(i)`/`(ii)` and their lettered dignitary lists were flattened | Restore `SR 317-B-8A(i)(a/b)` and `(ii)(a/b/c)` |
| SR 317-B-11 | The retention table was linearized; periods were cited under unrelated latest markers | Reconstruct explicit event rows with `table_event`, `table_period` and `mapping_status=reconstructed_with_warning`; join only semantically explicit pairs |
| SR 317-B-5 | Collapsed tables produced repeated generic citations | Give each preserved row a unique `table row N` citation and an obsolete/malformed warning |
| FR 54(5) | The source prints item `(b)` but omits the preceding item `(a)` | Preserve it as `FR 54(5) — proviso 1 — source item (b)` with a warning; do not invent `FR 54(5)(b)` |
| Provisos, notes and explanations | Segment IDs were unique but displayed citations often repeated the parent clause | Add clause-local qualifier ordinals to citations and IDs; avoid duplicating an already explicit `Note N` |
| Continuations | Page-boundary fragments shared the parent citation | Add `continuation N` to repeated text citations while retaining the parent clause |
| FR 9 / FR 26 and similar lists | Repeated labels and Roman/letter transitions could imply false nesting | Use continuation labels for repeated source labels and restore sibling transitions; no missing active-rule source tokens remain in QC |

## Known residual source defects and conflicts

1. **FR 49 numbering conflict:** the 30.09.2022 source refers to routine current charge as FR 49(iv), while the consolidated clause is `(v)`. The course uses `(v)` and retains the conflict warning.
2. **FR 56(k)(2):** the working proviso is OCR-malformed. The official overlay is used for the operative withdrawal timing; the defective source text remains visible.
3. **SR 317-B-5:** the entitlement table is obsolete/malformed and unusable for current entitlement without the current Directorate of Estates table.
4. **SR 317-B-11:** the table is reconstructed from flattened text. Items (v) and (vi) have no unambiguous period cell recovered; Item (ii) retains both the printed `1 month` and later `2 months` pending official verification. Pre-2013 and post-2013 contexts are labelled rather than silently merged.
5. **SR 116:** Note-3 under Clause (a)(I)(i) reads only “Note printed.” The missing note text is flagged, not reconstructed.
6. **SR 130:** the working source jumps from proviso (2) to sub-item (ii); visible sub-item (i) text is absent.
7. **FR 9:** repeated `(a)(ii)` material and the split `President.` fragment are preserved with continuation citations rather than silently rewritten.
8. **Chunk boundaries:** some words/sentences cross chunk boundaries. The loader joins explicit continuations, but the corpus still requires official comparison.
9. **OM extracts:** local Markdown files are structured transcriptions/extracts, not certified verbatim facsimiles.
10. **Page locators:** folios are working-source locators, not official Gazette pagination.

## QC interpretation

`qc_course.py` checks structure, source-token retention, known citation regressions, episode/segment coverage, transcripts, scripts, quizzes, audio plans, FAQ references and production counts. A passing QC result does **not** prove that the corpus is complete, current or legally correct. Those require official-source reconciliation and legal review.
