#!/usr/bin/env python3
"""Build a traceable clause inventory from the restored working corpus.

This is deliberately conservative: source text is retained, status labels describe
what the working source prints, and official OMs are separate overlay segments.
It does not certify that the 2023 secondary transcription is current law.
"""
from __future__ import annotations
import csv
import hashlib
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SOURCES = ROOT / "sources"
FR_URL = "https://www.cgspublicationindia.com/Pdf/FRSR/FR%20(1-127).pdf"
SR_URL = "https://www.cgspublicationindia.com/Pdf/FRSR/SR(1-335).pdf"

SOURCE_REGISTER = [
    dict(id="CGS-FR-2023", title="Fundamental Rules, 1922 — CGS-hosted transcription", authority="non_authoritative_secondary", url=FR_URL, date="2023-09-06 host metadata", files="cgs_fr_2023_chunk_00.md–14.md", scope="FR 1–127 and printed suffixes; incomplete/absent text is explicitly flagged"),
    dict(id="CGS-SR-2023", title="Supplementary Rules — CGS-hosted transcription", authority="non_authoritative_secondary", url=SR_URL, date="2023-09-06 host metadata", files="cgs_sr_2023_chunk_00.md–23.md", scope="SR 1–335 and printed suffixes; tables and cross-references require reconciliation"),
    dict(id="DOPT-ARCHIVE-2021", title="DoPT FR/SR archive retrieval evidence", authority="official_archive_limited_extract", url="https://web.archive.org/web/20210916140755id_/https://dopt.gov.in/sites/default/files/Compilation_FR_SR_English.pdf", date="archived 2021-09-16", files="dopt_2021_archive_evidence.md", scope="readable through printed p.64 / FR 9(25); not a complete current consolidation"),
    dict(id="DOPT-FR22-2018", title="G.S.R. 370(E), Fundamental (Amendment) Rules, 2018", authority="official_gazette_mirror", url="https://dtf.in/wp-content/files/DoPT_Notification_dated_19.11.2018_-_Amendment_to_FR_22I.pdf", date="2018-11-19", files="dopt_2018_fr22_amendment.md", scope="substituted FR 22(I)(a)(1), including split option and provisos"),
    dict(id="DOPT-FR49-2022", title="DoPT O.M. DOPT-1667564284437 — Combination of appointments", authority="official_om_mirror", url="https://dtf.in/wp-content/files/DoPT_O.M._dated_30.09.2022_-_Combination_of_appointments_FR_49.pdf", date="2022-09-30", files="dopt_2022_fr49_om.md", scope="FR 49 consolidated provisions and guidelines"),
    dict(id="DOPT-RET-2022", title="DoPT O.M. DOPT-1669894287310 — Superannuation/retirement", authority="official_om_mirror", url="https://dtf.in/wp-content/files/DoPT_O.M._dated_01.12.2022_-_Superannuation_extension_in_service_re-employment_premature_retirement_and_VRS.pdf", date="2022-12-01", files="dopt_2022_retirement_om.md", scope="FR 56(a)–(d), procedure, Pension Rule 43, leave and VRS guidance"),
    dict(id="DOPT-REVIEW-2024", title="DoPT O.M. 27.06.2024 with enclosed 28.08.2020 guidelines", authority="official_om_mirror", url="https://dtf.in/wp-content/files/DoPT_O.M._dated_27.06.2024_-_Periodic_Review_of_employees_for_strengthening_of_administration_under_FRjl__Rule_42_of_the_Pension_Rules_2021_-_reg..pdf", date="2024-06-27 / 2020-08-28", files="dopt_2024_periodic_review_om.md", scope="periodic review, committees, criteria, timelines, representations and reporting"),
    dict(id="DOPT-REVIEW-REMINDER-2024", title="DoPT reminder — periodic review", authority="official_om_mirror", url="https://dtf.in/wp-content/files/DoPT_O.M._dated_26.07.2024_-_Periodic_Review_of_employees_for_strengthening_of_administration_under_FRjl__Rule_42_of_the_Pension_Rules_2021_-_reg..pdf", date="2024-07-26", files="dopt_2024_review_reminder.md", scope="top-priority direction and monthly reporting reminder"),
    dict(id="DOPT-COMMITTEE-2025", title="DoPT O.M. 25013/01/2024-Pers.Policy A-IV", authority="official_om_mirror", url="https://dtf.in/wp-content/files/DoPT_O.M._dated_22.05.2025-Revised_composition_of_Representation_committee_for_Periodic_Review_of_employees_under_FR_56jI__Pension_Rlule_42.pdf", date="2025-05-22", files="dopt_2025_representation_committee_om.md", scope="latest fetched Representation Committee composition"),
]
REG = {s["id"]: s for s in SOURCE_REGISTER}


def clean_chunk(path: Path) -> str:
    text = path.read_text(encoding="utf-8")
    text = re.sub(r"\A# Source:.*?Status: NON-AUTHORITATIVE secondary transcription\.\n", "", text, flags=re.S)
    continuation = bool(re.match(r"\s*\[[^\]]+continued:\]", text))
    text = re.sub(r"(?m)^\s*\[[^\]]+continued:\]\s*", "", text)
    # Page footers are retained here so load_corpus can record the printed page
    # before removing the furniture from rule bodies.
    kept = []
    for line in text.splitlines():
        if line.lstrip().startswith(">"):
            candidate = line.lstrip()[1:].strip()
            if re.fullmatch(r"\(\s*(?:\d+(?:-[A-Za-z]+)?|[A-Za-z]{1,3}|[IVXLCDM]+|[ivxlcdm]+)\s*\)", candidate):
                kept.append(candidate)
            continue
        kept.append(line)
    text = "\n".join(kept)
    return text.strip(), continuation


def load_corpus(kind: str) -> tuple[str, dict[int, int]]:
    raw = ""
    pages: dict[int, int] = {}
    for path in sorted(SOURCES.glob(f"cgs_{kind.lower()}_2023_chunk_*.md")):
        text, continuation = clean_chunk(path)
        split_word_continuation = bool(raw.rstrip().endswith("S.R") and re.match(r"\s*\.\s*\d+", text))
        if raw and (continuation or split_word_continuation):
            raw += text
        else:
            raw += ("\n\n" if raw else "") + text
    raw = raw.replace("SR-317-B-", "S.R. 317-B-").replace("[S.R. 317-B-8A", "S.R. 317-B-8A")
    raw = re.sub(r"(?m)^(\s*F\.?\s*R\.?\s*)5A\b", r"\g<1>5-A", raw)
    if kind == "FR":
        raw = re.sub(r"(?m)^[ \t]*([ab])\)[ \t]+", r"(\1) ", raw)
        raw = re.sub(r"(?m)^[ \t]*(\d{1,2}(?:-[A-Z])?)\)[ \t]+", r"(\1) ", raw)
    raw = re.sub(r"(?im)^\s*S\.R\.317-B-8A:.*?\]", "S.R. 317-B-8A:", raw)
    # Specific OCR corrections are documented in RECONCILIATION_LOG.md.
    raw = raw.replace("(I-A)(a)", "(1-A)(a)")
    # The printed rule is alphabetic (l), not numeric (1), in the legacy source.
    raw = re.sub(r"(?m)^\(1\)(\s+A Government servant, who has elected to retire)", r"(l)\1", raw)
    for m in re.finditer(r"(?im)^\s*(\d+)\s*\|\s*P\s*a\s*g\s*e\s*$", raw):
        pass
    # Preserve page location metadata before removing page furniture.
    out = []
    offset = 0
    footer_re = re.compile(r"(?i)(?:Fundamental Rules, GOI|Supplementary Rules, GOI)\s+www\.cgspublicationindia\.com\s*(\d+)\s*\|\s*P\s*a\s*g\s*e")
    for line in raw.splitlines(keepends=True):
        m = footer_re.search(line)
        if m:
            # A printed folio ends the page containing the preceding text.
            # Record the footer's cleaned-text offset, then remove only the
            # furniture (it can occur mid-line in the extraction).
            pages[offset + m.start()] = int(m.group(1))
            line = footer_re.sub("", line)
        out.append(line)
        offset += len(line)
    cleaned = "".join(out)
    # Do not collapse newlines here: footer offsets must remain aligned with
    # the exact positions used by parse_rules().
    leading = len(cleaned) - len(cleaned.lstrip())
    if leading:
        pages = {i - leading: p for i, p in pages.items() if i >= leading}
    return cleaned.strip(), pages


def page_at(pos: int, pages: dict[int, int]) -> int:
    # In this extraction a folio starts its page; text after it until the next
    # folio is on that page. The first folio is printed before the title.
    eligible = [p for i, p in pages.items() if i <= pos]
    return max(eligible) if eligible else 1


def expand_suffixes(start: str, end: str) -> list[str]:
    def split(v: str):
        m = re.fullmatch(r"(\d+)(?:-([A-Z]+))?", v)
        return int(m.group(1)), m.group(2) or ""
    a, sa = split(start)
    b, sb = split(end)
    vals = []
    for n in range(a, b + 1):
        vals.append(str(n))
    if sb:
        vals.append(f"{b}-{sb}")
    if sa and not (a == b and sb):
        vals.insert(0, f"{a}-{sa}")
    return vals


def parse_rules(kind: str) -> list[dict]:
    raw, pages = load_corpus(kind)
    prefix = "FR" if kind == "FR" else "SR"
    base_pat = r"F\.?\s*Rs?\.?" if kind == "FR" else r"S\.?\s*Rs?\.?"
    range_re = re.compile(rf"(?im)^\s*{base_pat}\s*(\d+(?:-[A-Z]+)?)\s+to\s+(?:{base_pat}\s*)?(\d+(?:-[A-Z]+)?)\b[^\n]*")
    single_re = re.compile(rf"(?im)^\s*{base_pat}\s*(\d+)(?:\s*[-–]\s*([A-Z]+))?(?:\s*[-–]\s*(\d+[A-Z]?))?\b\.?\s*:?")
    events = []
    for m in range_re.finditer(raw):
        for value in expand_suffixes(m.group(1), m.group(2)):
            events.append((m.start(), m.end(), value, "range", m.group(0)))
    for m in single_re.finditer(raw):
        value = m.group(1) + (f"-{m.group(2)}" if m.group(2) else "")
        if m.group(3):
            value += f"-{m.group(3)}"
        events.append((m.start(), m.end(), value, "single", m.group(0)))
    events.sort(key=lambda e: (e[0], 0 if e[3] == "range" else 1, e[1]))
    rules: dict[str, dict] = {}
    for idx, (start, end, value, typ, heading) in enumerate(events):
        if value in rules:
            continue
        body_end = events[idx + 1][0] if idx + 1 < len(events) else len(raw)
        body = raw[end:body_end].strip(" \n:.-")
        if typ == "range":
            printed_status = re.search(r"(?i)\b(deleted|cancelled|omitted|not printed)\b", heading)
            body = (printed_status.group(1) + ". " + body).strip() if printed_status else body
        low = body.lower()
        if re.fullmatch(r"(?:deleted|cancelled|omitted|not printed)[\s.\-]*", low):
            status = next(s for s in ("deleted", "cancelled", "omitted", "not_printed") if s.replace("_", " ") in low)
        elif not body:
            status = "not_printed"
        elif re.match(r"not printed\b", low):
            status = "not_printed"
        elif re.match(r"\[?omitted\b", low):
            status = "omitted"
        elif re.match(r"deleted\b", low) and len(body) < 240:
            status = "deleted"
        elif re.match(r"cancelled\b", low):
            status = "cancelled"
        else:
            status = "active"
        rules[value] = dict(rule_id=f"{prefix} {value}", family=prefix, number=value,
                            status=status, status_basis="printed in CGS working source" if typ == "single" else "range heading in CGS working source",
                            heading=re.sub(r"\s+", " ", heading).strip(), body=body,
                            source_id=f"CGS-{kind}-2023", source_file=f"cgs_{kind.lower()}_2023_chunk_*.md",
                            source_url=FR_URL if kind == "FR" else SR_URL, page=page_at(start, pages),
                            source_sha256=hashlib.sha256(body.encode()).hexdigest())
    # Fill numeric gaps explicitly; absence from the working source is not a legal repeal finding.
    max_num = 127 if kind == "FR" else 335
    for n in range(1, max_num + 1):
        if str(n) not in rules:
            warning = "No rule text appears in the CGS working source. Do not infer repeal; verify the current official rule/CCS compendium."
            if kind == "FR" and 58 <= n <= 107:
                warning = "No FR text appears in the CGS working source. Working scope inference only: this leave/joining-time area is redirected to CCS Leave/Joining Time rules; verify officially."
            rules[str(n)] = dict(rule_id=f"{prefix} {n}", family=prefix, number=str(n), status="not_printed",
                                 status_basis="numeric slot absent from CGS working source", heading=f"{prefix} {n}",
                                 body=warning, source_id=f"CGS-{kind}-2023", source_file=f"cgs_{kind.lower()}_2023_chunk_*.md",
                                 source_url=FR_URL if kind == "FR" else SR_URL, page=None, source_sha256="")
    # Suffix completion for ranges such as 109-A to 111 and 303 to 306-A.
    for value, rule in list(rules.items()):
        if rule["status_basis"].startswith("range") and "-" not in value:
            n = int(value)
            for suffix in ("A",):
                key = f"{value}-{suffix}"
                if key not in rules and ((kind == "FR" and n == 109) or (kind == "SR" and n in (302, 306))):
                    rules[key] = {**rule, "rule_id": f"{prefix} {key}", "number": key}
    return sorted(rules.values(), key=lambda r: rule_sort(r))


def rule_sort(r: dict):
    m = re.match(r"(\d+)(?:-([A-Z]+))?(?:-(\d+[A-Z]?))?", r["number"])
    return (int(m.group(1)), m.group(2) or "", int(re.match(r"\d+", m.group(3)).group()) if m.group(3) else -1, m.group(3) or "")


MARKER_RE = re.compile(r"\(\s*(\d+(?:-[A-Za-z]+)?|[IVXLCDM]+(?:-[A-Z]+)?|[ivxlcdm]+|[A-Za-z]{1,3})\s*\)")
LEADING_MARKERS_RE = re.compile(r"^(?:\s*\(\s*(?:\d+(?:-[A-Za-z]+)?|[IVXLCDM]+(?:-[A-Z]+)?|[ivxlcdm]+|[A-Za-z]{1,3})\s*\))+")
ROMAN = {"i", "ii", "iii", "iv", "v", "vi", "vii", "viii", "ix", "x", "xi", "xii", "xiii", "xiv", "xv", "xvi", "xvii", "xviii", "xix", "xx"}


def is_roman(t: str) -> bool:
    if re.fullmatch(r"[IVXLCDM]+(?:-[A-Z]+)?", t):
        return True
    return t.lower() in ROMAN and not (t == "l" and len(t) == 1)


def marker_level(token: str, stack: list[str], body: str, next_token: str | None = None, rule_id: str = "") -> int:
    numeric = bool(token.isdigit() or re.fullmatch(r"\d+-[A-Za-z]+", token))
    if numeric:
        if not stack:
            return 0
        base = re.match(r"\d+", token).group()
        if stack[0].isdigit() and re.match(r"\d+", stack[0]).group() == base:
            return 0
        if body.startswith("Unless there be something repugnant") and token.isdigit():
            return 0
        if stack[-1].isdigit() or re.fullmatch(r"\d+-[A-Za-z]+", stack[-1]):
            return len(stack) - 1 if len(stack) > 1 else 0
        if is_roman(stack[-1]) or re.fullmatch(r"[a-z]{1,3}", stack[-1]):
            numeric_ancestors = [i for i, x in enumerate(stack) if x.isdigit() or re.fullmatch(r"\d+-[A-Za-z]+", x)]
            if numeric_ancestors:
                return numeric_ancestors[-1]
        return len(stack)
    if token.isupper() and is_roman(token):
        # FR 45-A/B use I–VIII as main clauses, including where the source
        # prints only the later clauses in parentheses.
        if rule_id in {"FR 45-A", "FR 45-B"}:
            return 0
        if rule_id == "SR 116":
            return 1 if stack else 0
        if not stack:
            return 0
        if stack[0].isupper() and is_roman(stack[0]):
            return 0
        if is_roman(stack[-1]):
            return len(stack) - 1 if len(stack) > 1 else 0
        return len(stack)
    if is_roman(token):
        if not stack:
            return 0
        if rule_id == "SR 116" and token == "ii" and len(stack) >= 4 and stack[0] == "a" and stack[1] == "I-A" and stack[2] == "i" and stack[3] == "b":
            return 2
        # In FR 56, (i) following (h) and followed by (j) is alphabetic,
        # not a nested Roman list. The same pattern occurs in letter sequences.
        if token == "i" and stack[-1] == "h" and next_token in {"j", "jj"}:
            return 0
        if stack[-1].isupper() and is_roman(stack[-1]):
            return len(stack)
        if is_roman(stack[-1]):
            return len(stack) - 1 if len(stack) > 1 else 0
        if stack[-1].isdigit() or re.fullmatch(r"\d+-[A-Za-z]+", stack[-1]):
            for i in range(len(stack) - 2, -1, -1):
                if is_roman(stack[i]):
                    return i
            return len(stack)
        if re.fullmatch(r"[a-z]{1,3}", stack[-1]):
            if stack and re.fullmatch(r"[ivxlcdm]+", stack[0]):
                return 0
            return len(stack)
        return len(stack)
    # alphabetic
    if not stack:
        return 0
    if rule_id == "SR 116" and token == "b" and stack == ["a", "II", "iv"]:
        return 2
    if token in {"l", "m"} and stack and stack[0] in {"j", "k"} and (stack[-1].isdigit() or re.fullmatch(r"\d+-[A-Za-z]+", stack[-1] or "")):
        return 0
    if token.isupper() and len(stack) == 1 and is_roman(stack[-1]):
        return 0
    if stack and re.fullmatch(r"[a-z]{1,3}", stack[0]) and token in {"j", "jj", "k", "l", "m"}:
        return 0
    if is_roman(stack[-1]) or stack[-1].isdigit() or re.fullmatch(r"\d+-[A-Za-z]+", stack[-1]):
        # A new letter after a Roman/numeric list is normally a sibling of
        # the letter that governed that list (FR 26(b)(i) → FR 26(c)).
        for i in range(len(stack) - 1, -1, -1):
            if re.fullmatch(r"[a-z]{1,3}", stack[i]) and not is_roman(stack[i]):
                if any(x.isupper() and is_roman(x) for x in stack[i + 1:]):
                    return len(stack)
                return i
        if stack[-1].isdigit() or re.fullmatch(r"\d+-[A-Za-z]+", stack[-1]):
            return len(stack)
        if stack[-1].isupper() and is_roman(stack[-1]):
            return len(stack)
        if re.fullmatch(r"[ivxlcdm]+", stack[-1]):
            return len(stack)
        return len(stack) - 1 if len(stack) > 1 else 0
    if len(stack) >= 2 and (stack[0].isdigit() or (stack[0].isupper() and is_roman(stack[0]))):
        return 1
    return len(stack) - 1 if len(stack) > 1 else 0


def logical_blocks(body: str) -> list[str]:
    body = body.replace("\r", "")
    blocks = [re.sub(r"\s+", " ", b).strip() for b in re.split(r"\n\s*\n", body) if b.strip()]
    out = []
    for block in blocks:
        block = re.sub(r"^\*+\s*", "", block).strip()
        # Split a second marker only at a sentence boundary; avoids breaking Rule 9(6)(b) citations.
        pieces = re.split(r"(?<=[.;:\]])\s+(?=\((?:[IVXLCDM]+(?:-[A-Z]+)?|[ivxlcdm]+|[A-Za-z]{1,3}|\d+(?:-[A-Za-z]+)?)\)\s)", block)
        out.extend(p.strip() for p in pieces if p.strip())
    return out


def split_qualifiers(block: str) -> list[tuple[str, str]]:
    pattern = re.compile(r"(?=(?:Provided that|Provided further that|Provided also that|Provided that\s*$|Explanation\s*[:\-]|Note\s*[:\-]))", re.I)
    parts = [p.strip() for p in pattern.split(block) if p.strip()]
    result = []
    for p in parts:
        if re.match(r"(?i)^provided", p):
            result.append(("proviso", p))
        elif re.match(r"(?i)^explanation", p):
            result.append(("explanation", p))
        elif re.match(r"(?i)^note", p):
            result.append(("note", p))
        else:
            result.append(("text", p))
    return result


def sr317b11_table_segments(rule: dict) -> list[dict]:
    """Reconstruct the flattened SR 317-B-11(2) retention table.

    The CGS transcription extracts all event labels first and many periods
    later. Only semantically explicit event/period pairs are joined. Missing
    pre-2013 cells remain explicit gaps rather than invented entitlements.
    """
    rows = [
        ("header", None, "Events (1) Permissible period for retention of the residence (2)", None, "Table header recovered from flattened source."),
        ("i", None, "Resignation, dismissal or removal from service, termination of service or unauthorized absence without permission", "12 months Now 2 years.- See SR 317-B-22.", "Period appears in the on/after 1-7-2013 block; the source itself points to SR 317-B-22."),
        ("ii", None, "Retirement or terminal leave.", "1 month.; 2 months.", "The source prints 1 month immediately after Item (ii) and 2 months in the later period block; both are retained pending official verification."),
        ("pre-2013", None, "In cases of accommodation allotted prior to 1-7-2013:", None, "Source table subsection."),
        ("iii", None, "Death of the allottee", "2 months.", "Period recovered from the later period block; verify the original table layout."),
        ("iv", None, "Transfer to a place outside Delhi", "2 months.", "Period recovered from the later period block; verify the original table layout."),
        ("v", None, "Transfer to an ineligible office in Delhi", None, "No unambiguous period cell is recoverable from the flattened working source."),
        ("vi", None, "On proceeding on foreign service in India", None, "No unambiguous period cell is recoverable from the flattened working source."),
        ("vii", None, "Temporary transfer in India or transfer to a place outside India", "4 months.", "Period recovered from the later period block; verify the original table layout."),
        ("viii", None, "Leave (other than leave preparatory to retirement, medical leave, maternity leave or study leave)", "For the period of leave but not exceeding four months.", "Period recovered from the later period block; verify the original table layout."),
        ("viii-a", "(a)", "Maternity leave", "For the period of maternity leave plus leave granted in continuation subject to a maximumof five months.", "Sub-item (a) under Item (viii); period recovered from the later block."),
        ("ix", None, "Leave preparatory to retirement", "For the full period of leave on full average pay subject to a maximum 180 days in the case of leave preparatory to retirement inclusive of the period permissible in the case of retirement.", "Period recovered from the later period block; verify the original table layout."),
        ("x", None, "Study leave in or outside India", "Pre-1-7-2013 text: 2 months on normal licence fee, another 2 months on double of the normal licence fee, further 2months on four times of the normal licence fee and subsequent 2months on six times of the normal fee. On/after-1-7-2013 text: 2 months on normal licence fee, another 2 months on double of the normal licence fee, further 2months on four times of the normal licence fee.", "Both printed study-leave period strings are retained with their source-block context."),
        ("x-a", "(a)", "In case the officer is in occupation of accommodation below his entitlement, for the entire period of study leave.", None, "Study-leave sub-item; no separate period cell beyond the event text."),
        ("x-b", "(b)", "In case the officer is in occupation of his entitled type accommodation, for the period of study leave but not exceeding six months:", "Provided that where the study leave extends beyond six months, he may be allotted alternative accommodation, one type below his entitlement, on the expiry of six months or from the date of commencement of the study leave, if he so desires.", "The source splits this cell across a page boundary; joined here with a warning."),
        ("post-2013", None, "In cases of accommodation allotted on or after 1-7-2013:", None, "Source table subsection."),
        ("xi", None, "Deputation outside India", "For the period of deputation but not exceeding six months.", "Period recovered from the later period block; verify the original table layout."),
        ("xii", None, "Leave on medical grounds", "Full period of leave.", "Period recovered from the later period block; verify the original table layout."),
        ("xiii", None, "On proceeding on training", "For full period of training.", "Period recovered from the later period block; verify the original table layout."),
        ("explanation-1", None, "Explanation-I: Where an officer on transfer or foreign service in India is sanctioned leave and avails of it before joining duty at the new office, he may be permitted to retain the residence for the period mentioned against Items (iv), (v), (vi) and (vii) or for the period of leave, whichever is more.", None, "Table explanation."),
        ("explanation-2", None, "Explanation-II: Where an order of transfer or foreign service in India is issued to an officer while he is already on leave, the period permissible under Explanation I, shall count from the date of issue of such order.", None, "Table explanation."),
    ]
    result = []
    for key, submarker, event, period, note in rows:
        citation = "SR 317-B-11(2) — table " + (f"item ({key})" if key not in {"header", "pre-2013", "post-2013", "explanation-1", "explanation-2"} else key.replace("-", " "))
        text = event + (f" | Permissible period: {period}" if period else "")
        result.append(dict(segment_id=f"SR-317-B-11-table-{key}", rule_id=rule["rule_id"], family="SR",
                           citation=citation, kind="table_row", legal_level=1, text=text, status="active",
                           table_event=event, table_period=period, mapping_status="reconstructed_with_warning",
                           warning="Reconstructed from a flattened CGS table; " + note + " Verify against the official/current table before reliance.",
                           source_refs=[ref(rule["source_id"], "SR 317-B-11(2) table, printed pp.56–57", rule["source_url"])]))
    return result


def segment_rule(rule: dict) -> list[dict]:
    prefix, num = rule["family"], rule["number"]
    rid = f"{prefix}-{num}"
    body = rule["body"]
    if rule["status"] != "active":
        text = body if body else f"{rule['status'].replace('_', ' ').title()} in the CGS working source."
        return [dict(segment_id=rid, rule_id=rule["rule_id"], family=prefix, citation=rule["rule_id"],
                     kind="status", legal_level=0, text=text, status=rule["status"], warning=rule["status_basis"],
                     source_refs=[ref(rule["source_id"], f"{rule['rule_id']}, printed p.{rule['page']}" if rule["page"] else rule["rule_id"], rule["source_url"])])]
    segments = []
    stack: list[str] = []
    duplicate_counts = Counter()
    qualifier_counts = Counter()
    if rule["rule_id"] in {"FR 45-A", "FR 45-B"}:
        # Main clauses I–VIII are printed as plain text in the CGS extraction.
        body = re.sub(r"(?m)^\s*(I|II|III|IV|V|VI|VII|VIII)\.\s+", lambda m: f"\n({m.group(1)}) ", body)
    if rule["rule_id"] == "SR 116":
        # The working transcription prints journey-class headings without
        # parentheses and uses both hyphens and en dashes.
        body = re.sub(r"(?m)^\s*I-A\s*[-–]\s*For journeys by Air", "\n(I-A) For journeys by Air", body)
        body = re.sub(r"(?m)^\s*I\s*[-–]\s*", "\n(I) ", body)
        body = re.sub(r"(?m)^\s*II\s*[-–]\s*", "\n(II) ", body)
    blocks = logical_blocks(body)
    in_table = False
    note_context: int | None = None
    explanation_context = False
    sr317_table_emitted = False
    sr317_in_table = False
    for block_index, block in enumerate(blocks):
        if rule["rule_id"] == "SR 317-B-11":
            if block == "Events" and not sr317_table_emitted:
                segments.extend(sr317b11_table_segments(rule))
                sr317_table_emitted = True
                sr317_in_table = True
                stack = []
                continue
            if sr317_in_table:
                if block.startswith("(3) Where a residence is retained"):
                    sr317_in_table = False
                    stack = []
                else:
                    continue
        if rule["rule_id"] in {"FR 45-A", "FR 45-B"} and block.startswith("Schedule."):
            segments.append(dict(segment_id=f"{rid}-schedule", rule_id=rule["rule_id"], family=prefix,
                                 citation=rule["rule_id"] + " — Schedule", kind="status", legal_level=0,
                                 text=block, status="deleted", warning="Deleted schedule in working source.",
                                 source_refs=[ref(rule["source_id"], f"printed p.{rule['page']}" if rule["page"] else "rule text", rule["source_url"])]))
            stack = []
            continue
        if rule["rule_id"] == "SR 317-B-11" and block.startswith("Provisions relating to Licence Fee"):
            segments.append(dict(segment_id=f"{rid}-following-heading", rule_id=rule["rule_id"], family=prefix,
                                 citation="SR 317-B-11 — following section heading", kind="source_heading", legal_level=0,
                                 text=block, status="active", warning="This heading introduces the following licence-fee provisions; it is not a clause of SR 317-B-11.",
                                 source_refs=[ref(rule["source_id"], f"printed p.{rule['page']}" if rule["page"] else "rule text", rule["source_url"])]))
            stack = []
            continue
        if rule["rule_id"] == "FR 54" and block.startswith("(b) leave of any kind in excess of five years"):
            segments.append(dict(segment_id=f"{rid}-5-proviso-source-b", rule_id=rule["rule_id"], family=prefix,
                                 citation="FR 54(5) — proviso 1 — source item (b)", kind="source_warning", legal_level=0,
                                 text=block, status="active", warning="The working source prints item (b) but omits the preceding item (a). This is preserved as a source defect, not cited as a new Clause FR 54(5)(b).",
                                 source_refs=[ref(rule["source_id"], f"printed p.{rule['page']}" if rule["page"] else "rule text", rule["source_url"])]))
            continue
        # Explicit numbered notes at the end of these rules apply to the rule,
        # not to the last clause inherited from the flattened transcription.
        explicit_note = re.match(r"(?i)^Note\s*[-–]?\s*(\d+)\s*[:.\-]", block)
        if rule["rule_id"] in {"FR 56", "FR 45-C"} and explicit_note:
            note_context = int(explicit_note.group(1))
            stack = []
            explanation_context = False
        if rule["rule_id"] == "FR 45-A" and block.startswith("Explanation: For the purpose of Item (8)"):
            explanation_context = True
        if rule["rule_id"] == "FR 45-A" and block.startswith("(d) When licence fee has been recovered short"):
            # The same letter (d) is reused at Item (8) explanation level and
            # as main Clause IV(d); restore the main-clause level explicitly.
            stack = ["IV"]
            explanation_context = False
        forced_explanation_level = 4 if rule["rule_id"] == "FR 45-A" and explanation_context and re.match(r"^\([a-d]\)", block) else None
        m = LEADING_MARKERS_RE.match(block)
        tokens = MARKER_RE.findall(m.group()) if m else []
        # The SR 317-B-5 transcription has collapsed tables. Preserve their rows
        # as table rows rather than inventing legal clauses from column labels.
        if rule["rule_id"] == "SR 317-B-5":
            if block == "TABLE":
                in_table = True
            if re.match(r"^Explanation", block):
                in_table = False
            if in_table and not re.match(r"^\(2\)\s*Hostel Accommodation", block):
                base_citation = rule["rule_id"] + "".join(f"({x})" for x in stack if x != "?")
                segments.append(dict(segment_id=f"{rid}-table-{block_index}", rule_id=rule["rule_id"], family=prefix,
                                     citation=base_citation + f" — table row {block_index + 1}", kind="table_row", legal_level=len(stack),
                                     text=block, status="active", warning="Collapsed, obsolete/malformed table in working transcription; do not use for current entitlement.",
                                     source_refs=[ref(rule["source_id"], f"printed p.{rule['page']}" if rule["page"] else "rule text", rule["source_url"])]))
                continue
            in_table = False
        m = LEADING_MARKERS_RE.match(block)
        tokens = MARKER_RE.findall(m.group()) if m else []
        next_block = blocks[block_index + 1] if block_index + 1 < len(blocks) else ""
        nm = LEADING_MARKERS_RE.match(next_block)
        next_tokens = MARKER_RE.findall(nm.group()) if nm else []
        next_token = next_tokens[0] if next_tokens else None
        if tokens:
            for token_index, token in enumerate(tokens):
                lookahead = tokens[token_index + 1] if token_index + 1 < len(tokens) else next_token
                if forced_explanation_level is not None and token_index == 0:
                    level = forced_explanation_level
                elif rule["rule_id"] == "FR 56" and stack and stack[0] == "k" and token in {"a", "b", "c"} and stack[-1] in {"1", "1-A"}:
                    level = 2
                elif rule["rule_id"] == "SR 317-B-11" and token in {"1", "2", "3", "4", "5", "3-A"}:
                    level = 0
                elif rule["rule_id"] == "SR 2" and (is_roman(token) or token == "A"):
                    level = 0
                elif rule["rule_id"] == "SR 2" and token in {"a", "b"} and stack and stack[0] in {"xii", "xviii"}:
                    level = 1
                else:
                    level = marker_level(token, stack, body, lookahead, rule["rule_id"])
                stack = stack[:level]
                while len(stack) < level:
                    stack.append("?")
                stack.append(token)
            if note_context is not None:
                citation = rule["rule_id"] + f" — Note {note_context}" + "".join(f"({x})" for x in stack if x != "?")
            else:
                citation = rule["rule_id"] + "".join(f"({x})" for x in stack if x != "?")
            content = block[m.end():].strip(" :.-")
        else:
            if note_context is not None:
                citation = rule["rule_id"] + f" — Note {note_context}" + "".join(f"({x})" for x in stack if x != "?")
            else:
                citation = rule["rule_id"] + "".join(f"({x})" for x in stack if x != "?")
            content = block
        if not content and rule["rule_id"] == "FR 56" and block in {"(e)", "(f)", "(ff)", "(g)", "(h)"}:
            content = "Deleted."
        if not content and m and not block[m.end():].strip():
            continue
        for kind, text in split_qualifiers(content or block):
            suffix = ""
            ordinal = None
            qualifier_in_citation = kind == "note" and note_context is not None and f" — Note {note_context}" in citation
            if kind in ("proviso", "note", "explanation"):
                qualifier_counts[(citation, kind)] += 1
                ordinal = qualifier_counts[(citation, kind)]
                if kind == "note":
                    numbered = re.match(r"(?i)^Note\s*[-–]?\s*(\d+)", text)
                    if numbered:
                        ordinal = int(numbered.group(1))
                if not qualifier_in_citation:
                    suffix = f" — {kind} {ordinal}"
            base = rid + "-" + (re.sub(r"[^A-Za-z0-9]+", "-", citation[len(rule["rule_id"]):]).strip("-") or "")
            if kind in ("proviso", "note", "explanation") and not qualifier_in_citation:
                base += f"-{kind}-{ordinal}"
            duplicate_counts[base] += 1
            duplicate_number = duplicate_counts[base]
            sid = base if duplicate_number == 1 else f"{base}-cont-{duplicate_number}"
            segment_citation = citation + suffix
            if duplicate_number > 1 and kind == "text":
                segment_citation += f" — continuation {duplicate_number}"
            warning = "OCR/working transcription; verify before reliance." if has_ocr_noise(text) else None
            if rule["rule_id"] == "SR 116" and re.match(r"(?i)^Note-3:\s*Note printed", text):
                warning = "; ".join(x for x in [warning, "Source defect: Note-3 reads only 'Note printed.' Verify the omitted note text officially."] if x)
            if rule["rule_id"] == "FR 56" and citation == "FR 56(k)(2)" and kind == "proviso":
                warning = "; ".join(x for x in [warning, "OCR defect 'rcq uest' retained. The 01.12.2022 OM overlay states that withdrawal requires approval and a request at least 15 days before intended retirement."] if x)
            if duplicate_number > 1:
                warning = "; ".join(x for x in [warning, "Repeated parent citation in working source; segment ID distinguishes this occurrence."] if x)
            segments.append(dict(segment_id=sid, rule_id=rule["rule_id"], family=prefix, citation=segment_citation,
                                 kind=kind, legal_level=len(stack), text=text, status="active", warning=warning,
                                 source_refs=[ref(rule["source_id"], f"printed p.{rule['page']}" if rule["page"] else "rule text", rule["source_url"])]))
    return segments or [dict(segment_id=rid, rule_id=rule["rule_id"], family=prefix, citation=rule["rule_id"], kind="text",
                            legal_level=0, text=body, status=rule["status"], warning="No clause text recovered.",
                            source_refs=[ref(rule["source_id"], f"printed p.{rule['page']}" if rule["page"] else "rule text", rule["source_url"])])]


def has_ocr_noise(text: str) -> bool:
    return bool(re.search(r"aGovernment|Govennment|oftficiating|atemporary|Govenunent|pennanent|rcq uest|theApp|thatthe|\(iit\)|maximumof|additiondetermined", text))


def ref(source_id: str, locator: str, url: str | None = None) -> dict:
    s = REG[source_id]
    return dict(source_id=source_id, authority=s["authority"], locator=locator, url=url or s["url"])


def add_overlay(overlays: list[dict], sid: str, citation: str, text: str, source_id: str, locator: str, warning: str | None = None):
    overlays.append(dict(segment_id=sid, rule_id=citation.split(" — ")[0], family="OVERLAY", citation=citation,
                         kind="official_overlay", legal_level=0, text=text, status="active", warning=warning,
                         source_refs=[ref(source_id, locator)]))


def build_overlays() -> list[dict]:
    ov = []
    # FR 49: every operative paragraph of the consolidation.
    fr49 = [
        ("A-i", "FR 49(i)", "Formal full charge of a higher post in the same office and same cadre/line: allow pay admissible on officiation in the higher post unless reduced under FR 35; no additional pay for a lower post."),
        ("A-ii", "FR 49(ii)", "Formal dual charge of two same-cadre, same-office posts with identical scales: no additional pay regardless of duration; special pay attached to the additional post remains allowable."),
        ("A-iii", "FR 49(iii)", "Formal charge of another post outside the office or cadre/line: pay of the higher/highest post plus 10% of presumptive pay of the additional post(s) when charge exceeds 45 days but does not exceed three months; DoPT concurrence is required for additional pay beyond three months."),
        ("A-iv", "FR 49(iv)", "For formal full additional charge, aggregate pay and additional pay must not exceed ₹2,25,000."),
        ("A-v", "FR 49(v)", "Current charge of routine duties of another post or posts carries no additional pay, irrespective of duration."),
        ("A-vi", "FR 49(vi)", "Compensatory/sumptuary allowances are allowed as Central Government may fix, capped at the total attached to all posts."),
        ("B-1", "FR 49 — guideline B(1)", "An ambiguous order does not create remuneration entitlement merely because all functions, including statutory functions, were performed. Formal appointment and competent approval are needed for full additional charge."),
        ("B-2-i", "FR 49 — guideline B(2)(i)", "Where all duties including statutory functions must be discharged, process competent approval and issue formal appointment orders; allow the FR 49 remuneration."),
        ("B-2-ii", "FR 49 — guideline B(2)(ii)", "Where only routine non-statutory day-to-day work is required, issue an order specifying included/excluded duties and stating that no additional remuneration is due."),
        ("C-2", "FR 49 — guideline C(2)", "Neither appointment to full additional charge in PSUs/autonomous bodies nor additional pay for it is permissible under FR 49."),
        ("C-3", "FR 49 — guideline C(3)", "PSU/autonomous-body posts should ordinarily be filled by regular incumbents; additional charge is a rare, exceptional, short stopgap."),
        ("D-i", "FR 49 — guideline D(i)", "FR 49 applies only to Government servants; inter-autonomous-body/PSU appointments are governed by the employer’s rules."),
        ("D-ii", "FR 49 — guideline D(ii)", "Both the held post and the additional post must be under Government."),
        ("D-iii", "FR 49 — guideline D(iii)", "No FR 49 additional pay for PSU/autonomous-body posts."),
        ("D-iv", "FR 49 — guideline D(iv)", "Use FR 49 only for short-term requirements, not to confer promotional benefits indirectly."),
        ("D-v", "FR 49 — guideline D(v)", "Observe Ministry of Finance economy/abolition instructions and obtain approval for revival of posts where necessary before assigning additional charge."),
        ("D-vi", "FR 49 — guideline D(vi)", "Do not appoint to a post next above or higher without DoPT approval."),
        ("D-vii", "FR 49 — guideline D(vii)", "FR 49(i) appointment is not promotion, although higher-post pay is drawn. Prefer the senior-most suitable lower-post officer; specialized skill/training may determine suitability."),
        ("D-viii", "FR 49 — guideline D(viii)", "Do not give additional charge to a person facing disciplinary proceedings or otherwise unsuitable, including a recent adverse APAR."),
        ("D-ix", "FR 49 — guideline D(ix)", "Issue appointment orders only after approval of the authority competent to appoint to the post."),
    ]
    for sid, citation, text in fr49:
        warning = "The source’s section B calls routine current charge FR 49(iv); consolidated clause (v) is the operative numbering. The conflict is retained, not silently resolved." if sid.startswith("B") else None
        add_overlay(ov, "OV-FR49-" + sid, citation, text, "DOPT-FR49-2022", citation, warning)
    # FR 56(a)-(d), including each proviso and the doctor option structure.
    ret = [
        ("a", "FR 56(a)", "General retirement: afternoon of the last day of the month in which age 60 is attained."),
        ("a-p1", "FR 56(a) — first proviso", "If date of birth is the first of a month, retirement is afternoon of the last day of the preceding month on attaining 60."),
        ("a-p2", "FR 56(a) — second proviso", "A servant who attained 58 on/before 1 May 1998 and was on extension retires on expiry of the existing or further public-interest extension, but no extension beyond 60."),
        ("b", "FR 56(b)", "A workman retires on the afternoon of the last day of the month in which he attains 60."),
        ("b-note", "FR 56(b) — note", "Workman means a highly skilled, skilled, semi-skilled or unskilled artisan on monthly pay in an industrial or work-charged establishment."),
        ("bb-i", "FR 56(bb)(i)", "Doctors in Central Health Service; Indian Railways Medical Service; AYUSH under Ministry of AYUSH; civilian doctors under DGAFMS; Ordnance Factory Health Service medical officers; Health & Family Welfare dental doctors; Railways dental doctors; and Bhopal Memorial Hospital GDMOs, Specialist Grade doctors and Teaching Medical Faculty retire at 62 unless opting for specified functions up to 65."),
        ("bb-i-functions", "FR 56(bb)(i) — option functions", "The option concerns posting to Teaching, Clinical, Patient Care, Implementation of Health programmes, Public Health programmes and advisory/consultancy functions, as decided by the competent authority from time to time."),
        ("bb-i-proviso", "FR 56(bb)(i) — proviso", "GDMO sub-cadre of CAPF/Assam Rifles and Specialist Medical Officers of CAPF/Assam Rifles retire at 65."),
        ("bb-ii", "FR 56(bb)(ii)", "Serving doctors who had attained 62 or would attain it within six months of Gazette publication could exercise the specified-function option within 30 days of commencement of the 2018 amendment."),
        ("bb-iii", "FR 56(bb)(iii)", "Serving doctors who did not exercise the option in time superannuate at 62 or 30 days after commencement of the 2018 amendment, whichever is later."),
        ("bbb", "FR 56(bbb)", "M.Sc. Nursing teaching faculty in Central Government Nursing Institutions retire at 65, subject to continuing as faculty after 60."),
        ("c-cc", "FR 56(c)/(cc)", "Deleted."),
        ("d", "FR 56(d)", "No extension beyond retirement age 60 except under the listed provisos."),
        ("d-p1", "FR 56(d) — first proviso", "Budget work or full-time membership of a committee to be wound up shortly: extension up to three months in public interest."),
        ("d-p2", "FR 56(d) — second proviso", "Medical/scientific specialist: extension up to 62 in public interest with grounds recorded in writing."),
        ("d-p3", "FR 56(d) — third proviso", "Eminent scientist of international stature: extension up to 64 in public interest with grounds recorded in writing."),
        ("d-p4", "FR 56(d) — fourth proviso", "Cabinet Secretary: public-interest extension as deemed proper, total term not exceeding four years."),
        ("d-p5", "FR 56(d) — fifth proviso", "Defence, Foreign and Home Secretaries; IB Director; R&AW Secretary; CBI Director under DSPE Act; and Enforcement Director under CVC Act: case-to-case public-interest extension with reasons recorded, total term not exceeding two years or the period in the governing Act/rules."),
        ("d-p6", "FR 56(d) — sixth proviso", "Home Secretary and Defence Secretary: further extension up to three months beyond two years in public interest."),
        ("d-p7", "FR 56(d) — seventh proviso", "Foreign Secretary: further extension up to one year beyond two years in public interest."),
        ("d-p8", "FR 56(d) — eighth proviso", "Secretary, Department of Space and Secretary, Department of Atomic Energy: public-interest extension up to maximum age 66."),
        ("d-p9", "FR 56(d) — ninth proviso", "Appropriate Authority may terminate extension early on three months’ written notice for permanent/quasi-permanent servants, one month for temporary servants, or pay and allowances in lieu."),
        ("e-h", "FR 56(e)/(f)/(ff)/(g)/(h)", "Deleted."),
        ("i", "FR 56(i)", "A Military Officer in a Civil Department ceases civil employment on attaining 60."),
        ("procedure", "FR 56 — extension procedure", "Ordinarily retire on the due date; propose extension only if the rule covers it; refer first/second/third-proviso cases to DoPT two months before superannuation; apply exceptional public-interest, successor-availability, integrity and no-promotion-during-extension tests."),
        ("reemployment", "FR 56 — re-employment", "No proposal for employment/reappointment or contract appointment after superannuation age 60; military pensioners below that age are outside this instruction."),
    ]
    for sid, citation, text in ret:
        add_overlay(ov, "OV-FR56-" + sid, citation, text, "DOPT-RET-2022", citation)
    pension = [
        ("43-1", "Pension Rule 43(1)", "After 20 years’ qualifying service, a servant may retire on at least three months’ written notice and receive pension under Rule 44. Request a service certificate first; it is due within 15 days, and notice may proceed without it if not issued."),
        ("43-1-exclusions", "Pension Rule 43(1) — exclusions", "The rule excludes specified ITEC/aid assignments, foreign-based office postings and specific foreign-Government contract assignments until return to India, resumption of the Indian post and one year’s service. Twenty years must be completed by the intended date; Rule 44(7)’s fraction convention does not apply."),
        ("43-2", "Pension Rule 43(2)", "Notice requires acceptance; if permission is not refused before notice expires, retirement takes effect on expiry."),
        ("43-3", "Pension Rule 43(3)", "Permission may be withheld during suspension, pending charge-sheet proceedings or pending judicial proceedings on charges amounting to grave misconduct; acceptance despite this requires President’s approval."),
        ("43-4", "Pension Rule 43(4)", "Shorter notice may be requested with reasons and allowed if no administrative inconvenience, conditioned on no commutation application before three months’ notice would expire."),
        ("43-5", "Pension Rule 43(5)", "Where Disabilities Act section 20 applies, advise a disabled servant of the option to continue on the same scale and benefits; if notice is not withdrawn, process retirement."),
        ("43-6", "Pension Rule 43(6)", "Withdrawal of notice requires specific approval and a request at least 15 days before intended retirement."),
        ("43-7", "Pension Rule 43(7)", "Rule 43 does not apply to surplus-staff special VRS or permanent/immediate absorption in an autonomous body/PSU as specified."),
        ("leave", "Voluntary retirement — leave", "Credited leave may run concurrently with notice; extraordinary leave is not credited leave. Non-medical extraordinary-leave cases may retire immediately if vigilance-clear; medical extraordinary-leave cases run the notice subject to vigilance clearance."),
    ]
    for sid, citation, text in pension:
        add_overlay(ov, "OV-PENSION-" + sid, citation, text, "DOPT-RET-2022", citation)
    review = [
        ("objective", "FR 56(j)/(l)/Pension Rule 42 — objective", "Periodic review strengthens efficient, economical and speedy administration. Premature retirement is not a CCA penalty."),
        ("j", "FR 56(j)", "Public-interest retirement on at least three months’ notice or pay/allowances in lieu: Group A/B substantive, quasi-permanent or temporary servants who entered before 35, after 50; all others after 55."),
        ("l", "FR 56(l)", "Non-pension Group C servants may be retired in public interest after 30 years’ service on at least three months’ notice or pay/allowances in lieu."),
        ("rule42", "Pension Rule 42", "After 30 years’ qualifying service, Appointing Authority may require retirement in public interest with pension and at least three months’ notice or pay/allowances in lieu."),
        ("schedule", "Periodic review — quarterly schedule", "Jan–Mar review covers Jul–Sep cases; Apr–Jun covers Oct–Dec; Jul–Sep covers Jan–Mar next year; Oct–Dec covers Apr–Jun next year."),
        ("register", "Periodic review — register", "Maintain a register of servants due for 50/55 or 30 years; senior officer scrutinizes it each quarter."),
        ("delay", "Periodic review — delay and re-review", "Administrative delay does not destroy the power. A retained servant may be reviewed again on changed circumstances, with visible meticulousness."),
        ("review-committee", "Periodic review — Review Committee", "CCA Secretary constitutes two-member committees: Group A headed by Secretary/Board Chairman; gazetted Group B by Additional/Joint Secretary; non-gazetted by Joint Secretary or Director/Deputy Secretary where Appointing Authority is lower; HoD/HoO decides in non-centralized cadres. CVO participates where integrity is adverse."),
        ("internal", "Periodic review — Internal Committee", "CCA Secretary may constitute an Internal Committee; complete service record and summary must reach cadre authorities at least three months before review due date."),
        ("criteria-integrity", "Periodic review — doubtful integrity", "Servants whose integrity is doubtful shall be retired; integrity material may include complaints, questionable decisions and suspicious transactions even without sufficient evidence for disciplinary proceedings."),
        ("criteria-ineffective", "Periodic review — ineffectiveness", "Ineffective servants shall be retired based on fitness/competence. Ordinarily do not retire for ineffectiveness within one year of superannuation, except sudden steep decline; nor where preceding five years/highest-post service is satisfactory. These safeguards do not apply to doubtful integrity."),
        ("record", "Periodic review — entire record", "Consider the whole service record, personal file, files handled, papers/reports and even uncommunicated ACR/APAR remarks; prepare a comprehensive brief."),
        ("approval", "Periodic review — approval", "Recommendations for premature retirement require Appropriate/Appointing Authority consideration and approval."),
        ("representation", "Periodic review — representation", "Servant may represent within three weeks of service of notice/order. Cadre examination: two weeks; Representation Committee recommendation: two weeks; final orders: two weeks after recommendation."),
        ("reporting", "Periodic review — 2024 reporting", "Report monthly by the 15th from July 2024, group-wise A/B/C: due for review, reviewed, invoked/recommended, prematurely retired. The 26.07.2024 reminder accords top priority."),
        ("statutory", "Periodic review — statutory bodies", "Ensure adopted FR 56(j) or similar provisions are followed; put rules in place if absent; Representation Committee composition may be decided with Minister-in-charge approval."),
        ("autonomous", "Periodic review — autonomous institutions", "Ensure adopted FR 56(j) or similar provisions are followed; put rules in place if absent."),
        ("committee-2025", "Representation Committee — 22.05.2025", "Shri S.C.L. Das, Secretary, M/o MSME; Shri Satendra Singh, IAS, Additional Secretary, Cabinet Secretariat; and one CCA nominee. This supersedes the committee named in the 08.03.2024 OM."),
    ]
    for sid, citation, text in review:
        source = "DOPT-COMMITTEE-2025" if sid == "committee-2025" else "DOPT-REVIEW-REMINDER-2024" if sid == "reporting" else "DOPT-REVIEW-2024"
        add_overlay(ov, "OV-REVIEW-" + sid, citation, text, source, citation)
    fr22 = [
        ("base", "FR 22(I)(a)(1)", "On promotion/appointment to a post of greater importance (other than a tenure post), give one increment in the lower level and place at the equal cell in the higher level, or next higher cell if no equal cell exists."),
        ("split", "FR 22(I)(a)(1) — split option", "Except deputation to ex-cadre, ad hoc or direct-recruitment cases, choose within one month: fix from promotion date, or fix initially at next higher cell and re-fix on accrual of the next lower-level increment using two increments, then equal/next higher cell."),
        ("adhoc", "FR 22(I)(a)(1) — ad hoc regularisation", "Where ad hoc promotion is followed by regular appointment without break, option runs from initial appointment/promotion and is exercisable within one month of regular appointment."),
        ("retired", "FR 22(I)(a)(1) — retired ad hoc officer", "A retired ad hoc officer later found fit with eligible juniors gets the option within three months of the junior’s eligibility; if the retired officer was junior-most, within three months of the immediate senior’s eligibility."),
        ("max", "FR 22(I)(a)(1) — proviso", "If already at the maximum of the lower level, add an amount equal to the last lower-level increment and place at the equal or next higher cell in the higher level."),
    ]
    for sid, citation, text in fr22:
        add_overlay(ov, "OV-FR22-" + sid, citation, text, "DOPT-FR22-2018", citation)
    add_overlay(ov, "OV-SR317B-5", "SR 317-B-5 — source warning", "The printed entitlement table in the CGS working source is visibly obsolete/malformed (mixed Grade Pay/basic-pay ranges and misaligned rows). It is preserved for audit but must not be used to determine present entitlement. Obtain the current Directorate of Estates table.", "CGS-SR-2023", "SR 317-B-5, printed pp.50–52")
    return ov


def write_register():
    lines = ["# Source register", "", "Authority labels are deliberate. A mirror of an official document is not the issuing server; a secondary transcription is not law.", "", "| ID | Source | Date | Authority | Scope |", "|---|---|---|---|---|"]
    for s in SOURCE_REGISTER:
        lines.append(f"| {s['id']} | [{s['title']}]({s['url']}) | {s['date']} | {s['authority']} | {s['scope']} |")
    lines += ["", "## Integrity", "Each inventory segment carries a source ID and locator. Source body SHA-256 values are recorded in `clause_inventory.json`.", "", "## Currentness warning", "No source search proves that no later amendment exists. Verify live official orders before administrative reliance."]
    (ROOT / "sources" / "SOURCE_REGISTER.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def main():
    rules = parse_rules("FR") + parse_rules("SR")
    segments = []
    for rule in rules:
        segments.extend(segment_rule(rule))
    overlays = build_overlays()
    ids = [s["segment_id"] for s in segments + overlays]
    assert len(ids) == len(set(ids)), [x for x, n in Counter(ids).items() if n > 1][:20]
    assert len([r for r in rules if r["family"] == "FR"]) == 147
    # 335 numeric slots + 76 printed suffix/sub-rule entries. The older build's
    # 408 folded/omitted three suffix entries; exhaustive source coverage keeps them.
    assert len([r for r in rules if r["family"] == "SR"]) == 411, len([r for r in rules if r["family"] == "SR"])
    stats = dict(rules_total=len(rules), rules_by_family=dict(Counter(r["family"] for r in rules)),
                 rules_by_status=dict(Counter(r["status"] for r in rules)),
                 segments_total=len(segments), segments_by_family=dict(Counter(s["family"] for s in segments)),
                 overlay_segments=len(overlays), unique_segment_ids=len(set(ids)),
                 missing_rules=0, generated_at="2026-12-09")
    data = dict(schema_version="2.0", stats=stats, sources=SOURCE_REGISTER, rules=rules, segments=segments, overlays=overlays)
    (ROOT / "clause_inventory.json").write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    with (ROOT / "clause_ledger.csv").open("w", encoding="utf-8", newline="") as f:
        fields = ["segment_id", "rule_id", "family", "citation", "kind", "legal_level", "status", "source_ids", "source_locators", "warning", "text"]
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        for s in segments + overlays:
            w.writerow({**{k: s.get(k) for k in fields if k in s}, "source_ids": ";".join(r["source_id"] for r in s["source_refs"]),
                        "source_locators": ";".join(r["locator"] for r in s["source_refs"])})
    with (ROOT / "coverage_matrix.csv").open("w", encoding="utf-8", newline="") as f:
        fields = ["rule_id", "family", "status", "segment_count", "overlay_count", "source_ids", "coverage", "warning"]
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        by_rule = defaultdict(list)
        for s in segments + overlays:
            by_rule[s["rule_id"]].append(s)
        for r in rules:
            ss = by_rule[r["rule_id"]]
            src = sorted({x["source_id"] for s in ss for x in s["source_refs"]})
            w.writerow(dict(rule_id=r["rule_id"], family=r["family"], status=r["status"], segment_count=len(ss),
                            overlay_count=sum(s["family"] == "OVERLAY" for s in ss), source_ids=";".join(src),
                            coverage="covered" if ss else "MISSING", warning=r["status_basis"]))
    md = ["# Clause coverage matrix", "", f"Generated from the restored working corpus. **{len(rules)} rules; {len(segments)} working-source segments; {len(overlays)} official overlays; 0 missing rules.**", "", "`covered` means represented in the course inventory, not certified current or complete official law.", "", "| Rule | Status | Segments | Overlays | Sources | Coverage |", "|---|---|---:|---:|---|---|"]
    for r in rules:
        ss = by_rule[r["rule_id"]]
        src = ",".join(sorted({x["source_id"] for s in ss for x in s["source_refs"]}))
        md.append(f"| {r['rule_id']} | {r['status']} | {len(ss)} | {sum(s['family']=='OVERLAY' for s in ss)} | {src} | {'covered' if ss else 'MISSING'} |")
    (ROOT / "coverage_matrix.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    (ROOT / "inventory_stats.json").write_text(json.dumps(stats, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    write_register()
    print(json.dumps(stats, indent=2))


if __name__ == "__main__":
    main()
