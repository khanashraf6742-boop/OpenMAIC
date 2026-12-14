"""
Printable companion to the film: the comparative tables, laid out for a page.

The whiteboard boards have to be read while a voice talks over them, so they
carry one idea at a time. A table that contrasts eight timelines or eleven
sanction clauses needs a page you can hold, mark and photocopy. This script
renders the dense comparisons to a tall PNG and to a multi-page PDF.

  python companion.py            -> both files beside the film
"""
from __future__ import annotations

import os

import numpy as np
from PIL import Image, ImageDraw

import figures
from board import INK, RED, BLUE, font, lh_for

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT_PNG = os.path.join(ROOT, "CCS_Conduct_Rules_1964_Comparison_Tables.png")
OUT_PDF = os.path.join(ROOT, "CCS_Conduct_Rules_1964_Comparison_Tables.pdf")

W = 2480                      # A4 at 300 dpi, portrait
MARGIN = 170
PAPER = (252, 250, 244)
RULE = (176, 168, 150)
BAND = (246, 242, 232)

# ---------------------------------------------------------------- page model

class Page:
    """A single tall canvas that we slice into A4 pages at the end."""

    def __init__(self) -> None:
        self.img = Image.new("RGB", (W, 400), PAPER)
        self.d = ImageDraw.Draw(self.img)
        self.y = MARGIN

    def _grow(self, h: int) -> None:
        if self.y + h <= self.img.height:
            return
        bigger = Image.new("RGB", (W, self.img.height + max(h, 1200)), PAPER)
        bigger.paste(self.img, (0, 0))
        self.img = bigger
        self.d = ImageDraw.Draw(self.img)

    def gap(self, h: int) -> None:
        self._grow(h)
        self.y += h

    def title(self, text: str, size: int = 64) -> None:
        f = font("c", size)
        self._grow(size * 2)
        self.d.text((MARGIN, self.y), text, font=f, fill=INK)
        self.y += int(size * 1.5)
        self.d.line((MARGIN, self.y, MARGIN + 720, self.y), fill=RULE, width=3)
        self.y += int(size * 0.7)

    def subtitle(self, text: str) -> None:
        f = font("k", 34)
        _, lines = _wrap(text, f, W - 2 * MARGIN, self.d)
        self._grow(len(lines) * 46 + 20)
        for ln in lines:
            self.d.text((MARGIN, self.y), ln, font=f, fill=(96, 90, 80))
            self.y += 46
        self.y += 14

    def para(self, text: str, size: int = 34, color=INK, italic: bool = False,
             indent: int = 0) -> None:
        f = font("k", size)
        _, lines = _wrap(text, f, W - 2 * MARGIN - indent, self.d)
        self._grow(len(lines) * int(size * 1.45) + 12)
        for ln in lines:
            self.d.text((MARGIN + indent, self.y), ln, font=f, fill=color)
            self.y += int(size * 1.45)
        self.y += 12

    def heading(self, text: str, size: int = 44) -> None:
        f = font("c", size)
        self._grow(int(size * 2.6))
        self.y += 12
        self.d.text((MARGIN, self.y), text, font=f, fill=BLUE)
        self.y += int(size * 1.55)
        self.d.line((MARGIN, self.y - 8, W - MARGIN, self.y - 8), fill=(210, 202, 186), width=2)
        self.y += 8

    def note(self, text: str) -> None:
        f = font("k", 30)
        _, lines = _wrap(text, f, W - 2 * MARGIN - 40, self.d)
        h = len(lines) * 42 + 34
        self._grow(h + 12)
        self.d.rounded_rectangle((MARGIN, self.y, W - MARGIN, self.y + h), radius=14,
                                 fill=(250, 244, 220), outline=(226, 214, 176), width=2)
        yy = self.y + 17
        for ln in lines:
            self.d.text((MARGIN + 22, yy), ln, font=f, fill=(74, 66, 50))
            yy += 42
        self.y += h + 16

    def grid(self, head: list[str], rows: list[list[str]], widths: list[float],
             zebra: bool = True, size: int = 30, head_size: int = 32) -> None:
        total = sum(widths)
        avail = W - 2 * MARGIN
        xs, x = [], MARGIN
        for w in widths:
            xs.append(x)
            x += int(avail * w / total)
        xs.append(W - MARGIN)
        fh = font("kb", head_size)
        fb = font("k", size)
        lhb, lhh = int(size * 1.42), int(head_size * 1.45)

        # header band
        hh = lhh + 22
        self._grow(hh)
        self.d.rectangle((MARGIN, self.y, W - MARGIN, self.y + hh), fill=(232, 226, 210))
        for j, cell in enumerate(head):
            lines = _split(cell, fh, xs[j + 1] - xs[j] - 24, self.d)
            for k, ln in enumerate(lines):
                self.d.text((xs[j] + 12, self.y + 11 + k * lhh), ln, font=fh, fill=INK)
        self.y += hh

        for i, row in enumerate(rows):
            cells = [_split(str(c), fb, xs[j + 1] - xs[j] - 24, self.d) for j, c in enumerate(row)]
            rh = max(len(c) for c in cells) * lhb + 20
            self._grow(rh)
            if zebra and i % 2 == 1:
                self.d.rectangle((MARGIN, self.y, W - MARGIN, self.y + rh), fill=BAND)
            for j, lines in enumerate(cells):
                for k, ln in enumerate(lines):
                    self.d.text((xs[j] + 12, self.y + 10 + k * lhb), ln, font=fb, fill=INK)
            self.y += rh
            self.d.line((MARGIN, self.y, W - MARGIN, self.y), fill=(214, 206, 190), width=2)
        self.y += 18


def _wrap(text: str, f, maxw: int, d) -> tuple[int, list[str]]:
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if d.textlength(trial, font=f) <= maxw or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return len(lines), lines


def _split(text: str, f, maxw: int, d) -> list[str]:
    return _wrap(text, f, maxw, d)[1]


# ---------------------------------------------------------------- the content

def build_pages() -> list[Image.Image]:
    p = Page()

    p.title("CCS (Conduct) Rules, 1964")
    p.subtitle("The comparison tables - timelines, thresholds, instruments and the pairs that are "
               "easily confused. Companion to the 59-minute whiteboard film.")
    p.note("Every figure here is the current one, with the order that fixed it. Where a rule was "
           "amended, the amending notification is named on the same line. Rules 1 to 25, with 3-A, "
           "3-B, 3-C, 13-A, 15-A, 18-A and 22-A inserted between them.")

    # ---- 1. every period
    p.heading("1. Every time-limit in the rulebook, in one table")
    p.para("The rulebook never lists its own periods together. They are scattered across eleven "
           "rules, and a file that misses one is a file that fails on limitation rather than on merit.")
    p.grid(
        ["Time", "What it applies to", "Rule"],
        [
            ["3 months", "First return of assets and liabilities after joining; and the wait for sanction under Rule 19 before silence counts as consent", "18(1)(i); 19(1) proviso"],
            ["1 month", "Movable property transaction above two months' basic pay; report back after taking part in the management of a society or co-operative society without holding elective office; applying for gift sanction after an unavoidable delay", "18(3); 15(2)(d)/(e); 13 GID"],
            ["31 December", "The date on which your holding of immovable property is frozen for the annual return", "18(1)(ii)"],
            ["31 January", "The annual immovable property return must be in by this date - the enforced deadline", "18(1)(ii) + DoPT decision"],
            ["31 March", "Group A returns are placed in the public domain", "AIPR transparency"],
            ["Forthwith", "Insolvency or a legal proceeding for debt; a marriage to a non-Indian national; a posting that puts you in breach of 16(2) or 16(4)", "17; 21(3); 16(4)(ii)"],
            ["Previous", "Anything the rule says 'without previous sanction' or 'previous knowledge' - it cannot be cured afterwards", "4, 5, 8, 10, 12, 13(3), 14, 15(1), 18(2), 18-A, 19(1)"],
            ["Any time", "A full statement of property, and of the means and source of acquisition, can be called for at will", "18(4)"],
        ], [0.6, 2.0, 1.0], size=28)
    p.note("Only four things in this rulebook may be done first and reported afterwards: a gift "
           "accepted on unavoidable delay, a family employment that cannot await permission, and the "
           "two Rule 18 reports. Everything else is a prior condition.")
    p.para("The Government's order of 26 June 1961 is blunt about the difference: where a rule "
           "stipulates prior permission, that permission must invariably be obtained before any move, "
           "and requests for ex post facto sanction are to be severely discouraged. A late request is "
           "not a cure - it is evidence of the breach.", color=(96, 90, 80))

    # ---- 2. instrument
    p.heading("2. Sanction, knowledge, report - which instrument does the rule ask for?")
    p.para("Seven different instruments run through these rules, and they are not interchangeable. "
           "The commonest defect in a charge-sheet is the wrong one: a sanction demanded where the "
           "rule asked only for knowledge, or an act treated as cured when the rule asked for "
           "previous sanction.")
    p.grid(
        ["Instrument", "What the rule asks", "Where it appears"],
        [
            ["PREVIOUS SANCTION", "Ask before you act; the act without it is itself the misconduct", "4(1); 5 note; 7; 8(1); 10(1); 12; 13(3); 14; 15(1); 15(4); 18(2) proviso; 18(3) proviso; 18-A; 19(1)"],
            ["PREVIOUS KNOWLEDGE", "Tell them before you act; you do not need permission", "18(2) and 18(3), immovable and movable property"],
            ["SANCTION", "Permission, with a ceiling that still applies", "13(3) gifts; 4(1) family employment"],
            ["REPORT", "Act first, then inform - usually within a stated period", "13(2); 15(3); 16(4)(ii); 17; 18(1); 18(3); 21(3)"],
            ["INTIMATION", "A near report, 'forthwith' or 'as soon as he becomes aware'", "4(2)(ii); 21(3)"],
            ["REFERENCE", "Do not decide it yourself; put the matter up", "4(3) - matters and contracts touching a family member"],
            ["DELEGATION", "Only the named authority may exercise the power; Rules 23 and 24 cannot be delegated at all", "24"],
        ], [0.75, 1.7, 1.6], size=28)
    p.note("Read the sub-rule for the instrument, then read the proviso - the proviso is where the "
           "standard is raised. Knowledge becomes sanction the moment the other party has official "
           "dealings with you.")

    # ---- 3. gifts
    p.heading("3. Rule 13 - the two ladders, and where each one applies")
    p.para("Rule 13 has a reporting ladder and a sanction ladder, and they answer different "
           "questions. Confusing the two is what produces the wrong figure on a charge-sheet.")
    p.grid(
        ["Limit (Rs)", "Group A", "Group B", "Group C / D", "When it bites"],
        [
            ["25,000 / 15,000 / 7,500", "25,000", "15,000", "7,500 for C; no figure for D", "REPORT above this, on a wedding, anniversary, funeral or religious function, from a near relative or personal friend with no official dealings - 13(2), substituted by the CCS (Conduct) Amendment Rules 2014, notification dated 4 March 2014, F.No.11013/3/2013-Estt.(A)"],
            ["1,500 / 1,500 / 500", "1,500", "1,500", "500", "SANCTION above this, in any other case - 13(3)"],
            ["1,000", "1,000", "1,000", "1,000", "Gift from a foreign dignitary, retainable if the market value on one occasion does not exceed it - 13(4)"],
            ["Nil", "barred", "barred", "barred", "Any gift from a person having official dealings with you, and any gift from a foreign firm contracting with the Government - 13(1) Explanation, 13(5)"],
        ], [0.62, 0.5, 0.5, 0.72, 2.4], size=26)
    p.note("13(2) never authorises acceptance - it only fixes the point at which acceptance must be "
           "reported. The authority to accept is 13(1) read with the Explanation, and for a giver with "
           "official dealings there is none. Old books still print 2,500 / 1,000 / 500 / 175 rupees; "
           "those figures died in 2014.")
    p.para("The Explanation is wider than cash. 'Gift' includes free transport, boarding, lodging or "
           "other service, or any other pecuniary advantage, when provided by anyone other than a near "
           "relative or a personal friend having no official dealings with you. Note (1) saves a casual "
           "meal, a lift or other social hospitality. Note (2) tells you to avoid lavish or frequent "
           "hospitality from individuals, firms or organisations having official dealings with you - "
           "the rule may not catch it, and the disciplinary authority still can.")

    # ---- 4. 13 vs 14
    p.heading("4. Rule 13 and Rule 14 - gift, or honour?")
    p.para("Rule 14's heading is 'Public demonstrations in honour of Government servants'. It is not a "
           "second gift rule, and it has no rupee ceiling at all. Rule 13 asks who gave it; Rule 14 "
           "asks what it was and what the function looked like.")
    _compare(p, "Rule 13 - a gift", "Rule 14 - an honour", [
        ("What is caught", "Accepting any gift, or letting a family member or anyone acting for you accept one", "Receiving a complimentary or valedictory address, accepting a testimonial, or attending a meeting or entertainment in your honour or in the honour of any other Government servant"),
        ("The test", "Who gave it - a near relative or personal friend with no official dealings is outside; a person with official dealings is barred outright", "Is it substantially private and informal, or simple and inexpensive?"),
        ("The money", "Two ladders - 25,000 / 15,000 / 7,500 to report, 1,500 or 500 to need sanction", "No rupee ceiling; the character of the function decides"),
        ("Permission", "Sanction above the 13(3) limit, and always where the giver deals with your office", "Previous sanction of the Government for anything outside the two provisos"),
        ("The hidden bar", "Nothing at all from a foreign firm contracting with, or dealing with, the Government - 13(5)", "Pressure to subscribe to a private farewell is forbidden; collecting from Class III/IV staff for the entertainment of anyone above them is forbidden under any circumstances"),
    ])
    p.note("Rule 14's NOTE is absolute in its second limb. It is not a question of the amount "
           "collected, or of whether the officer knew - the collection itself is forbidden.")

    # ---- 5. fee or not
    p.heading("5. Rule 15 - what needs sanction, and what does not")
    p.para("Sub-rule (1) is the prohibition; sub-rule (2) is the permission-free list; sub-rule (3) is "
           "a reporting duty; sub-rule (4) is the fee rule. The dividing line is an elective office and "
           "a fee.")
    p.grid(
        ["Activity", "Sanction?", "Provision"],
        [
            ["Honorary work of a social or charitable nature", "No", "15(2)(a)"],
            ["Occasional work of a literary, artistic or scientific character", "No", "15(2)(b)"],
            ["Sport as an amateur", "No", "15(2)(c)"],
            ["Registration, promotion or management (without elective office) of a literary, scientific or charitable society or a club", "No - but report within one month, and official duties must not suffer", "15(2)(d)"],
            ["Same, for a co-operative society substantially for the benefit of Government servants", "No - but report within one month", "15(2)(e)"],
            ["Engaging directly or indirectly in any trade or business", "Yes", "15(1)(a)"],
            ["Negotiating for, or undertaking, any other employment", "Yes", "15(1)(b)"],
            ["Holding an ELECTIVE office in any body, incorporated or not", "Yes", "15(1)(c)"],
            ["Canvassing for a candidate for an elective office in any body", "Yes", "15(1)(c)"],
            ["Canvassing in support of the insurance or commission agency business of a family member", "Yes", "15(1)(d)"],
            ["Registration, promotion or management of a bank, company or commercial co-operative society - except in official duty", "Yes", "15(1)(e)"],
            ["A sponsored radio/TV programme, one commissioned by Government media but privately produced, or a privately produced media programme", "Yes - unless the programme is produced or commissioned by Government media and you take part in your official capacity", "15(1)(f)"],
            ["A fee for a book, a lecture or any private work", "Yes - sanction of the prescribed authority; 'fee' has the meaning in FR 9(6-A)", "15(4)"],
            ["A fee for work done in an official capacity", "Never", "15(4)"],
        ], [1.6, 1.3, 0.9], size=28)
    p.note("15(3) is a reporting duty, not a prohibition: report if any family member is engaged in a "
           "trade or business, or owns or manages an insurance agency or a commission agency. It asks "
           "for a report, which is exactly why it is the clause most often forgotten.")

    # ---- 6. 19 halves
    p.heading("6. Rule 19 - official act and private act")
    p.para("One rule, two halves, and the whole case usually turns on which half you are in.")
    _compare(p, "Official act - 19(1)", "Private act - 19(2)", [
        ("What was criticised", "An act done in your official capacity which has drawn adverse criticism or a defamatory attack", "Your private character, or an act done in a private capacity"),
        ("Court or press", "Not without the previous sanction of the Government", "No sanction needed at all"),
        ("If you go ahead", "Apply first; if no reply comes within three months of the Government receiving the request, you may assume permission was granted", "You may act at once"),
        ("Duty afterwards", "Nothing further, once sanctioned", "Submit a report of the action to the prescribed authority"),
        ("The trap", "A writ, a press conference or a social media post about a transfer order is an official act, not a private grievance", "A private dispute that is really about your posting will be read as an official act"),
    ])
    p.note("Rule 20 sits beside it: no servant shall bring, or attempt to bring, any political or other "
           "outside influence to bear upon a superior authority to further his interests in service "
           "matters. Attempting is enough, and no notice is to be taken of a representation submitted "
           "by a relative.")

    # ---- 7. pairs
    p.heading("7. The pairs that are easily confused")
    p.grid(
        ["Pair", "The difference in one line"],
        [
            ["13 vs 14 vs 15(4)", "13 is a gift from someone; 14 is an honour from a gathering; 15(4) is a fee for work. Only 13 has rupee ceilings."],
            ["13-A vs 13", "13-A is dowry - giving, taking, abetting, and demanding, under the Dowry Prohibition Act 1961. A gift under 13 is lawful within the limits; dowry never is."],
            ["5 vs 7", "5(1) is political activity - membership, canvassing, an electoral symbol. 7 is a strike, a demonstration, or coercion. A dharna is a demonstration; a party membership is neither."],
            ["9 vs 10 vs 11", "9 is criticism of Government in public; 10 is evidence before a committee; 11 is official information. The same broadcast can breach 9 and 11 at once."],
            ["16 vs 18", "16 governs what you may invest in; 18 governs what you must report. A lawful purchase still needs a return."],
            ["18(2) vs 18(3) vs 18-A", "18(2) is immovable property, previous knowledge; 18(3) is movable property, transactional and reported in one month; 18-A is foreign property, barred with no threshold at all."],
            ["19 vs 20", "19 is how you may defend yourself in public; 20 is how you may not ask for help in private."],
            ["23 vs 24", "23 lets the Government relax the rules for undue hardship; 24 lets it delegate its powers - but never the powers under 23 or 24."],
        ], [0.65, 2.7], size=28)
    p.note("Where two rules appear to overlap, ask three questions in order: whose interest is being "
           "protected, what instrument the rule names, and what the proviso adds. The proviso almost "
           "always raises the standard rather than lowering it.")

    # ---- 7A. rule 3 code of ethics
    p.heading("7A. Rule 3(1) - the eighteen clauses inserted on 27 November 2014")
    p.para("G.S.R. 845(E), 27.11.2014, F.No.11013/6/2014-Estt.A. Almost every summary still prints Rule 3 as "
           "three lines. It has been twenty-one clauses since 2014, and the added ones are what a modern "
           "charge sheet cites.")
    _rows = [
        ("(iv)", "uphold the supremacy of the Constitution and democratic values"),
        ("(v)", "defend the sovereignty and integrity of India, the security of the State, public order, decency and morality"),
        ("(vi)", "maintain high ethical standards and honesty"),
        ("(vii)", "maintain political neutrality"),
        ("(viii)", "promote merit, fairness and impartiality in the discharge of duties"),
        ("(ix)", "maintain accountability and transparency"),
        ("(x)", "maintain responsiveness to the public, particularly to the weaker section"),
        ("(xi)", "maintain courtesy and good behaviour with the public"),
        ("(xii)", "take decisions solely in the public interest and use public resources efficiently, effectively and economically"),
        ("(xiii)", "declare any private interests relating to public duties and resolve conflicts to protect the public interest"),
        ("(xiv)", "not place himself under any financial or other obligation which may influence him in his official duties"),
        ("(xv)", "not misuse his position, and not take decisions to derive financial or material benefit for himself, his family or his friends"),
        ("(xvi)", "make choices, decisions and recommendations on merit alone"),
        ("(xvii)", "act with fairness and impartiality and not discriminate, particularly against the poor and under-privileged"),
        ("(xviii)", "refrain from doing anything contrary to any law, rules, regulations or established practices"),
        ("(xix)", "maintain discipline and implement lawful orders duly communicated to him"),
        ("(xx)", "maintain confidentiality as required by law, in particular on matters affecting sovereignty, security and strategic, scientific or economic interests"),
        ("(xxi)", "perform his duties with the highest degree of professionalism and dedication"),
    ]
    p.grid(["Clause", "The duty it imposes (paraphrased - read the rule for the exact words)"],
           [[c, t] for c, t in _rows], [0.22, 3.0], size=27)
    p.note("Clauses (i) to (iii) are the 1964 originals - absolute integrity, devotion to duty, and nothing "
           "unbecoming of a Government servant. Explanation I to the rule deems habitual late or poor-quality "
           "work to be a lack of devotion to duty; Explanation II stops a servant evading responsibility by "
           "seeking instructions that were not necessary.")

    # ---- 7B. instruments that are not what they look like
    p.heading("7B. Four provisions that are commonly mis-stated")
    p.para("These are the traps. Each one is regularly printed, taught and quoted the wrong way round, "
           "including in material that looks authoritative.")
    p.grid(
        ["Provision", "What it is usually said to be", "What it actually says"],
        [
            ["16(1) proviso + 16(2)", "A general permission to invest, subject to conditions",
             "16(1) bars speculation but saves occasional investment through a licensed or registered broker. 16(2) is a further PROHIBITION - no investment likely to embarrass or influence you - and the director's quota is deemed to be one. There is no general licence to invest; a purchase is lawful only because it is neither speculation nor embarrassing."],
            ["12", "A bar on collecting for an unauthorised representation",
             "'...in pursuance of any object whatsoever.' There is no qualifying purpose in the rule at all. The permissions that exist are in the GIDs - union subscriptions among members, and the National Defence Fund - not in the rule."],
            ["2(c)(iii)", "'Any near relation residing with and wholly dependent on him'",
             "Residence is not a test anywhere in Rule 2. The operative words are 'wholly dependent', and they attach to dependent children and to other relatives - never to the spouse, who is family whether residing with him or not."],
            ["17", "A duty to report insolvency",
             "A duty to so manage private affairs as to avoid habitual indebtedness or insolvency, plus a duty to report a recovery or insolvency proceeding forthwith - and a NOTE placing the BURDEN OF PROOF on the servant to show the cause was unforeseeable and not extravagance."],
        ], [0.65, 1.2, 2.5], size=26)
    p.note("Rule 4 has one too: the proviso to 4(2)(i) is not a second proviso to 4(2)(ii). The exemption "
           "from intimation sits INSIDE clause (ii) - no separate intimation is needed from a Group A officer "
           "who has already obtained sanction or sent a report to the Government under clause (i).")

    # ---- 7C. family and marriage
    p.heading("7C. 'Members of family' - and Rule 21")
    p.para("One definition governs a dozen rules, so it is worth knowing exactly.")
    p.grid(
        ["Limb", "Who is included", "The exception"],
        [
            ["2(c)(i)", "The wife or husband, whether residing with the servant or not", "A spouse separated by a decree or order of a competent court"],
            ["2(c)(ii)", "Son, daughter, step-son or step-daughter", "Only if wholly dependent; not one no longer dependent, or whose custody he has lost by or under any law"],
            ["2(c)(iii)", "Any other person related by blood or marriage to him or to his spouse", "Only if wholly dependent on him"],
            ["Rule 4 only", "The 20.07.2016 DoPT widening: spouse, children, parents, brothers, sisters and their relations by blood or marriage, whether dependent or not", "Applies to Rule 4(1) and 4(3) only - not to the general definition"],
            ["Rule 21(1)-(2)", "No servant may contract a marriage with a person having a spouse living, nor, having a spouse living, with any person", "Government may permit it if it is permissible under the personal law of both parties AND there are other grounds"],
            ["Rule 21(3)", "A servant who marries a person other than an Indian national shall intimate the fact FORTHWITH", "No permission is needed - it is an intimation"],
        ], [0.55, 1.6, 1.6], size=26)

    # ---- 8. closing
    p.heading("8. How to use this with the film")
    p.para("The film walks the rules in order, board by board, at about a minute a board. These tables "
           "are the revision layer: the periods on page one, the instruments on page two, the figures "
           "on page three. Watch the board you need, then come back here to check the numbers.")
    p.para("Two cautions. First, a Conduct Rule is not a penal provision - a breach is misconduct under "
           "the CCA Rules 1965, and the penalty follows the procedure in that rulebook, not this one. "
           "Second, the Government's decision under Rule 23 is final on interpretation, and the "
           "relaxation power in the same rule is the only lawful way out of undue hardship; hardship "
           "argued after the event is not a defence.", color=(96, 90, 80))
    p.note("Sources: the CCS (Conduct) Rules 1964 as amended, read against the bare text and the "
           "amending notifications - in particular the CCS (Conduct) Amendment Rules 2014 (gift "
           "limits, 4 March 2014, F.No.11013/3/2013-Estt.(A)) and the property-return provisions "
           "substituted by G.S.R. 370(E) dated 9 May 2011.")

    img = p.img.crop((0, 0, W, p.y + MARGIN))
    return img


def _compare(p: Page, left: str, right: str, rows) -> None:
    total_avail = W - 2 * MARGIN
    aspect_w = int(total_avail * 0.26)
    col_w = (total_avail - aspect_w) // 2
    fh = font("kb", 32)
    fa = font("kb", 30)
    fb = font("k", 28)
    lh = 40

    # header
    p._grow(80)
    p.d.rectangle((MARGIN, p.y, MARGIN + aspect_w, p.y + 72), fill=(236, 230, 214))
    p.d.rectangle((MARGIN + aspect_w, p.y, MARGIN + aspect_w + col_w, p.y + 72), fill=(228, 240, 246))
    p.d.rectangle((MARGIN + aspect_w + col_w, p.y, W - MARGIN, p.y + 72), fill=(248, 232, 230))
    p.d.text((MARGIN + 12, p.y + 18), "", font=fh, fill=INK)
    p.d.text((MARGIN + aspect_w + 14, p.y + 18), left, font=fh, fill=BLUE)
    p.d.text((MARGIN + aspect_w + col_w + 14, p.y + 18), right, font=fh, fill=RED)
    p.y += 72

    for i, (aspect, a, b) in enumerate(rows):
        ca = _split(a, fb, col_w - 28, p.d)
        cb = _split(b, fb, col_w - 28, p.d)
        cl = _split(aspect, fa, aspect_w - 24, p.d)
        rh = max(len(ca), len(cb), len(cl)) * lh + 22
        p._grow(rh)
        if i % 2 == 1:
            p.d.rectangle((MARGIN, p.y, W - MARGIN, p.y + rh), fill=BAND)
        for k, ln in enumerate(cl):
            p.d.text((MARGIN + 10, p.y + 11 + k * lh), ln, font=fa, fill=INK)
        for k, ln in enumerate(ca):
            p.d.text((MARGIN + aspect_w + 14, p.y + 11 + k * lh), ln, font=fb, fill=INK)
        for k, ln in enumerate(cb):
            p.d.text((MARGIN + aspect_w + col_w + 14, p.y + 11 + k * lh), ln, font=fb, fill=INK)
        p.y += rh
        p.d.line((MARGIN, p.y, W - MARGIN, p.y), fill=(214, 206, 190), width=2)
    p.y += 18


def save(img: Image.Image) -> None:
    img.save(OUT_PNG, optimize=True)
    # slice into A4 pages for the PDF
    a4h = 3508
    pages, y = [], 0
    while y < img.height:
        page = Image.new("RGB", (W, a4h), PAPER)
        page.paste(img.crop((0, y, W, min(y + a4h, img.height))), (0, 0))
        pages.append(page)
        y += a4h
    pages[0].save(OUT_PDF, save_all=True, append_images=pages[1:], resolution=300.0)
    print(f"{os.path.basename(OUT_PNG)}: {img.width}x{img.height}, {os.path.getsize(OUT_PNG)//1024} K")
    print(f"{os.path.basename(OUT_PDF)}: {len(pages)} pages, {os.path.getsize(OUT_PDF)//1024} K")


if __name__ == "__main__":
    save(build_pages())
