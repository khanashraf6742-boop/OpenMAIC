#!/usr/bin/env python3
"""Build a sourced course FAQ without presenting it as an official FAQ collection."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent

# Answers are course explanations tied to inventory citations. They are not an
# official DoPT FAQ and do not certify currentness.
FAQ = [
    ("general", "Is this course a certified current consolidation of the FR and SR?", "No. It is an educational working course built from a non-authoritative CGS transcription, a limited official archive extract and labelled official-OM mirrors. Verify the live official rule, amendment and OM before administrative reliance.", "Course orientation — Currentness limits", "DOPT-ARCHIVE-2021"),
    ("general", "Does a missing or not-printed rule mean it has been repealed?", "No. A not-printed or absent entry describes the working corpus only. Do not infer repeal; obtain the current official compilation or order.", "FR 58", "CGS-FR-2023"),
    ("general", "What is the authority hierarchy used in this course?", "Official Gazette notifications and DoPT OMs outrank secondary transcriptions. A mirror of an official document is labelled as a mirror, and the CGS text is labelled non-authoritative.", "Course orientation — Authority hierarchy", "DOPT-ARCHIVE-2021"),
    ("fr", "What must accompany an FR 5-A relaxation?", "The Ministry/Department must record reasons in writing, relax only to the necessary extent and conditions, and obtain the concurrence of the Ministry of Finance.", "FR 5-A — proviso 1", "CGS-FR-2023"),
    ("fr", "How do FR 6 and FR 7 differ?", "FR 6 permits delegation of specified powers subject to conditions and exceptions. FR 7 separately requires Finance consultation unless Finance has prescribed cases in which consent may be presumed.", "FR 7", "CGS-FR-2023"),
    ("fr", "When does probationer or apprentice service count as duty?", "FR 9(6)(a) includes probation/apprenticeship followed by confirmation and joining time. FR 9(6)(b) separately addresses approved training and specified intervals; check the exact conditions.", "FR 9(6)(a)(i)", "CGS-FR-2023"),
    ("fr", "What is fee under FR 9(6-A)?", "Fee is a recurring or non-recurring payment from a source other than the specified Consolidated Funds, subject to the exclusions in sub-clauses (a) and (b).", "FR 9(6-A)", "CGS-FR-2023"),
    ("fr", "What does presumptive pay mean?", "Use the FR 9(24) definition rather than assuming it means only basic pay; the definition determines the basis for calculations such as additional-charge remuneration.", "FR 9(24)", "CGS-FR-2023"),
    ("fr", "Why must special pay be reconciled with historical orders?", "FR 9(25) includes special pay by reference to historical orders and rates. The working corpus is not a current rate table, so the underlying orders must be checked.", "FR 9(25)", "CGS-FR-2023"),
    ("fr", "How is pay fixed on promotion under the amended FR 22(I)(a)(1)?", "Give one increment in the lower level and place the servant at the equal cell in the higher level, or the next higher cell if no equal cell exists, subject to the stated exceptions and proviso.", "FR 22(I)(a)(1)", "DOPT-FR22-2018"),
    ("fr", "What is the FR 22 split option?", "Eligible cases may choose within one month either fixation from the promotion date or initial next-higher-cell fixation followed by re-fixation using two lower-level increments when the next increment accrues. Deputation/ad hoc/direct-recruitment cases are excluded as stated.", "FR 22(I)(a)(1) — split option", "DOPT-FR22-2018"),
    ("fr", "How is a probationer protected under FR 22-B?", "FR 22-B protects the probationer/apprentice pay position subject to its conditions; read it with FR 22 and the applicable appointment orders.", "FR 22-B(1)", "CGS-FR-2023"),
    ("fr", "Which service counts for increments under FR 26?", "FR 26 separately treats duty, other posts/leave/deputation, officiating in higher posts, foreign service and joining time. Apply the specific sub-clause rather than a single general formula.", "FR 26", "CGS-FR-2023"),
    ("fr", "What happens to pay when an increment penalty is set aside or modified?", "Under FR 29-A, a set-aside order attracts the difference in pay for the period it was in force; a modified order is regulated as if the modified order had been made initially, subject to the Explanation.", "FR 29-A(a)", "CGS-FR-2023"),
    ("fr", "When is higher-post pay allowed for a full additional charge in the same office/cadre?", "Under the 2022 FR 49 overlay, formal full charge of a higher post in the same office and cadre/line allows higher-post pay unless reduced under FR 35; a lower post does not create additional-pay entitlement.", "FR 49(i)", "DOPT-FR49-2022"),
    ("fr", "Is additional pay due for two identical-scale posts in the same cadre/office?", "No additional pay is due for formal dual charge of two same-cadre, same-office posts with identical scales, regardless of duration; special pay attached to the additional post remains allowable.", "FR 49(ii)", "DOPT-FR49-2022"),
    ("fr", "What is the FR 49 rule for charge of a post outside the office or cadre/line?", "The overlay provides pay of the higher/highest post plus 10% of presumptive pay when the charge exceeds 45 days but does not exceed three months, with DoPT concurrence required beyond three months.", "FR 49(iii)", "DOPT-FR49-2022"),
    ("fr", "What aggregate cap applies to FR 49 remuneration?", "For formal full additional charge, aggregate pay and additional pay must not exceed ₹2,25,000 under the 2022 overlay.", "FR 49(iv)", "DOPT-FR49-2022"),
    ("fr", "Does routine current charge attract FR 49 additional pay?", "No. Current charge of routine duties of another post or posts carries no additional pay, irrespective of duration.", "FR 49(v)", "DOPT-FR49-2022"),
    ("fr", "Can FR 49 additional pay be given for a PSU or autonomous-body post?", "No. The 2022 guidelines exclude such posts and require them ordinarily to be filled by regular incumbents; any stopgap additional charge is exceptional and short-term.", "FR 49 — guideline C(2)", "DOPT-FR49-2022"),
    ("fr", "How is subsistence allowance calculated during suspension?", "For the ordinary case, FR 53 uses the leave salary basis of half-average-pay or half-pay leave salary plus admissible dearness allowance, with the rule's other allowances and certificate conditions.", "FR 53(1)(ii)(a)", "CGS-FR-2023"),
    ("fr", "Can subsistence be varied after three months of suspension?", "Yes. The competent authority may increase or reduce it by a suitable amount not exceeding 50% for recorded reasons, and DA is based on the varied amount.", "FR 53(1)(ii)(a) — proviso 1", "CGS-FR-2023"),
    ("fr", "How does reinstatement differ after exoneration and after a procedural defect?", "FR 54(2) deals with full exoneration and full pay/allowances, subject to its delay proviso. FR 54(4) covers other cases, including specified Article 311 procedural defects, and allows a determined part of pay after notice and representation.", "FR 54(2)", "CGS-FR-2023"),
    ("fr", "What happens if a suspended servant dies before proceedings conclude?", "FR 54-B(2) treats the suspension-to-death period as duty for all purposes and directs full pay/allowances to the family, subject to adjustment for subsistence already paid.", "FR 54-B(2)", "CGS-FR-2023"),
    ("fr", "When does a Government servant normally retire under FR 56(a)?", "On the afternoon of the last day of the month in which age 60 is attained. If the date of birth is the first of a month, the first proviso moves retirement to the afternoon of the last day of the preceding month.", "FR 56(a) — first proviso", "DOPT-RET-2022"),
    ("fr", "What retirement ages apply to specified doctors and nursing teaching faculty?", "The 2022 overlay explains the specified doctor categories retiring at 62 unless opting for specified functions up to 65, the CAPF/Assam Rifles 65 rule, and M.Sc. Nursing teaching faculty in Central Government Nursing Institutions up to 65 subject to continuing as faculty after 60.", "FR 56(bb)(i)", "DOPT-RET-2022"),
    ("fr", "Can service be extended beyond age 60?", "Only under the listed FR 56(d) provisos. The 2022 overlay requires public interest, recorded reasons/case-to-case treatment where stated, and observes the two-year or governing Act/rules cap and the specific +3-month/+1-year provisions.", "FR 56(d) — fifth proviso", "DOPT-RET-2022"),
    ("fr", "Is premature retirement under FR 56(j) a penalty?", "No. The periodic-review overlay describes it as a public-interest retirement power, not a CCA penalty, with notice or pay/allowances in lieu and the applicable age/service conditions.", "FR 56(j)", "DOPT-REVIEW-2024"),
    ("fr", "What are the age conditions for voluntary retirement under FR 56(k)?", "The working rule uses age 50 for Group A/B servants who entered service before 35 and age 55 in other cases, with at least three months' written notice, subject to the proviso and exclusions.", "FR 56(k)(1)", "CGS-FR-2023"),
    ("fr", "Can a voluntary-retirement notice be withdrawn?", "Under Pension Rule 43(6), withdrawal requires specific approval and a request at least 15 days before intended retirement. The FR 56(k)(2) working proviso is OCR-malformed, so use the official overlay for the operative timing.", "Pension Rule 43(6)", "DOPT-RET-2022"),
    ("fr", "What is the 30-year non-pension Group C retirement route?", "FR 56(l) is compulsory public-interest retirement after 30 years; FR 56(m) is the corresponding voluntary route. Both require at least three months' notice or pay/allowances in lieu as stated and are distinct from Pension Rule 42.", "FR 56(l)", "DOPT-REVIEW-2024"),
    ("om", "What representation timeline applies in periodic review?", "The guidelines allow three weeks to represent, then two weeks each for cadre examination, Representation Committee recommendation and final orders after the recommendation.", "Periodic review — representation", "DOPT-REVIEW-2024"),
    ("om", "What is the latest fetched Representation Committee composition?", "The 22.05.2025 OM names Shri S.C.L. Das, Secretary, M/o MSME; Shri Satendra Singh, IAS, Additional Secretary, Cabinet Secretariat; and one CCA nominee. It supersedes the 08.03.2024 committee.", "Representation Committee — 22.05.2025", "DOPT-COMMITTEE-2025"),
    ("om", "What reporting direction was issued for periodic review in 2024?", "The 27.06.2024 OM directs monthly reporting from July 2024, and the 26.07.2024 reminder accords top priority. Use the categories and dates stated in the OMs.", "Periodic review — 2024 reporting", "DOPT-REVIEW-REMINDER-2024"),
    ("sr", "Does SR 116 supply current air/road transfer rates?", "No. SR 116 contains not-printed entries and refers to later MOF orders. The course preserves those references and the source's missing Note 3 text; obtain the current orders and rates.", "SR 116(a)(I-A)(ii)", "CGS-SR-2023"),
    ("sr", "What source gap affects SR 130 examination travelling allowance?", "The working source jumps from SR 130 proviso (2) to sub-item (ii); the visible sub-item (i) text is missing. Do not reconstruct it without an official source.", "SR 130(d) — proviso 1", "CGS-SR-2023"),
    ("sr", "Can the SR 317-B-5 table be used for current accommodation entitlement?", "No. It is visibly obsolete/malformed, with mixed Grade Pay/basic-pay ranges and misaligned rows. Obtain the current Directorate of Estates entitlement table.", "SR 317-B-5 — source warning", "CGS-SR-2023"),
    ("sr", "How should the SR 317-B-11 retention table be read?", "As a warned reconstruction. Event rows and periods were flattened in the CGS extraction; the course joins only semantically explicit pairs and leaves unresolved cells explicit. Verify the official/current table before reliance.", "SR 317-B-11(2) — table item (v)", "CGS-SR-2023"),
    ("sr", "What retention period is shown for temporary transfer in SR 317-B-11?", "The reconstructed table associates Item (vii), temporary transfer in India or transfer outside India, with four months, but the row-to-period mapping remains subject to official verification because the source table is flattened.", "SR 317-B-11(2) — table item (vii)", "CGS-SR-2023"),
    ("sr", "How much notice is required to surrender a Delhi General Pool residence?", "SR 317-B-14(1) requires intimation to reach the Director of Estates at least ten days before vacation, subject to the Director's power to accept shorter notice.", "SR 317-B-14(1)", "CGS-SR-2023"),
    ("sr", "What do SR 196–203 require for service books?", "They cover the service record, annual display/signature and audit entries, including suspension/interruption and foreign-service entries. Apply the specific rule to the event.", "SR 196", "CGS-SR-2023"),
    ("sr", "What do SR 307–310 cover?", "They cover foreign-service contributions, travelling allowance and delegation conditions, including contribution deadlines/interest and responsibility for TA.", "SR 307(1)", "CGS-SR-2023"),
    ("sr", "What do SR 311–316-A cover?", "They cover Government residence allotment, including application, priority, occupation and related conditions. Read them with the Delhi General Pool rules where applicable.", "SR 311", "CGS-SR-2023"),
]


def main() -> None:
    inv = json.loads((ROOT / "clause_inventory.json").read_text(encoding="utf-8"))
    items = inv["segments"] + inv["overlays"]
    sources = {s["id"]: s for s in inv["sources"]}
    episode_for_item = {}
    for path in sorted((ROOT / "episodes").glob("E*/episode.json")):
        ep = json.loads(path.read_text(encoding="utf-8"))
        for sid in ep.get("inventory_segment_ids", []):
            episode_for_item[sid] = ep["episode_id"]

    entries = []
    errors = []
    for index, (category, question, answer, citation, source_id) in enumerate(FAQ, 1):
        matches = [s for s in items if s["citation"] == citation and any(r["source_id"] == source_id for r in s["source_refs"])]
        if matches:
            item = matches[0]
            refs = item["source_refs"]
            episode = episode_for_item.get(item["segment_id"])
        else:
            # Orientation FAQs cite the source register directly.
            if citation.startswith("Course orientation") and source_id in sources:
                src = sources[source_id]
                refs = [{"source_id": source_id, "authority": src["authority"], "locator": citation, "url": src["url"]}]
                episode = "E01"
            else:
                errors.append(f"FAQ {index}: unresolved citation {citation} / {source_id}")
                continue
        entries.append({"faq_id": f"FAQ-{index:02d}", "category": category, "question": question,
                        "answer": answer, "citation": citation, "episode": episode, "source_refs": refs})
    if errors:
        raise SystemExit("\n".join(errors))

    (ROOT / "course_faq.json").write_text(json.dumps({"status": "course_explanations_not_official_faq", "count": len(entries), "entries": entries}, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    titles = {"general": "Authority and scope", "fr": "Fundamental Rules", "sr": "Supplementary Rules", "om": "Official-OM overlays"}
    lines = ["# Course FAQ", "", "**Status:** Course explanations, not an official DoPT FAQ collection. Every answer carries a working-corpus or official-overlay citation; verify current official sources before reliance.", ""]
    for category, title in titles.items():
        lines += [f"## {title}", ""]
        for entry in entries:
            if entry["category"] != category:
                continue
            refs = "; ".join(f"{r['source_id']} ({r['locator']})" for r in entry["source_refs"])
            lines += [f"### {entry['faq_id']} — {entry['question']}", "", entry["answer"], "",
                      f"**Citation:** `{entry['citation']}`  ", f"**Sources:** {refs}" + (f"  | **Episode:** {entry['episode']}" if entry["episode"] else ""), ""]
    lines += ["## Currentness warning", "", "No search proves that no later amendment or OM exists. The official archive extraction is incomplete, and the CGS FR/SR files are non-authoritative transcriptions.", ""]
    (ROOT / "COURSE_FAQ.md").write_text("\n".join(lines), encoding="utf-8")
    print(json.dumps({"faq_entries": len(entries), "status": "course_explanations_not_official_faq"}, indent=2))


if __name__ == "__main__":
    main()
