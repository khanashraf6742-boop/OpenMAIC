"""
Figure specifications for the boards that are better explained by a diagram
than by a list of lines. Each entry is attached to a board in script.py by its
`fig` key and is narrated in narration.py at the same position.

Types
  table     - grid with head, rows, tinted banding and a highlighted note
  flow      - boxes / decisions / terminators with hand-drawn arrows
  compare   - two-column contrast chart (left vs right)
  timeline  - alternating milestones on a hand-drawn axis
"""
from board import BLUE, INK, RED

TABLE_ROADMAP = {
    "type": "table",
    "cols": [0.55, 1.5, 1.15],
    "head": ["Part", "What it settles", "The boards"],
    "rows": [
        ["1 - 2", "Who is bound, and what the words mean", "1 to 2 - start here if you are new"],
        ["3 - 4", "The general code - integrity, duty, courtesy, harassment", "3 to 4 - the rules a charge sheet most often cites"],
        ["5 - 12", "Politics, associations, strikes, the press, criticism, evidence, information, collections",
         "5 to 11 - the neutrality rules"],
        ["13 - 14", "Gifts, the two ladders, dowry, testimonials", "12 to 14 - the limits substituted in 2014"],
        ["15 - 17", "Private trade, fees, accommodation, speculation, loans", "15 to 18 - what you may do with your own money"],
        ["18", "Property returns - the dates that are enforced", "19 to 20 - 31 December, 31 January, 31 March"],
        ["19 - 22", "Lawsuits, outside influence, marriage, intoxicants, child labour", "21 to 22"],
        ["23 - 25", "Interpretation, relaxation, delegation, repeal", "23 - the escape hatch"],
        ["FAQs", "The questions officers actually ask", "24 to 25 - gifts, family, media, property, loans"],
    ],
    "notes": ["Fifty nine minutes, one rule at a time. Every figure on these boards is the current one, with the order that fixed it."],
}


FLOW_RULE1 = {
    "type": "flow",
    "w": 1520,
    "tscale": 0.9,
    "cx": True,
    "nodes": [
        {"id": "q1", "kind": "dec", "x": 0, "y": 0, "w": 580, "h": 104,
         "text": "Are you a civil servant of the Union?"},
        {"id": "q2", "kind": "dec", "x": 0, "y": 148, "w": 580, "h": 104,
         "text": "Is your post listed in the first proviso?"},
        {"id": "yes", "kind": "end", "x": 720, "y": 152, "w": 420, "h": 96,
         "text": "Railway or AIS rules apply - not these", "color": RED},
        {"id": "apply", "kind": "end", "x": 0, "y": 300, "w": 580, "h": 96,
         "text": "The Rules apply - check the second proviso for THIS rule",
         "color": BLUE},
    ],
    "edges": [
        {"a": "q1", "b": "q2", "side": "v", "label": "YES"},
        {"a": "q2", "b": "yes", "side": "h", "label": "YES"},
        {"a": "q2", "b": "apply", "side": "v", "label": "NO"},
    ],
}

TABLE_GIFT = {
    "type": "table",
    "cols": [1.45, 0.85, 0.85, 0.95],
    "head": ["Gift limit (Rs)", "Group A", "Group B", "Group C / D"],
    "rows": [
        ["REPORT above, from a near relative or personal friend - 13(2), G.S.R. 04.03.2014",
         "25,000", "15,000", "7,500 for C; no figure for D"],
        ["SANCTION above, in any other case - 13(3)",
         "1,500", "1,500", "500"],
        ["From a foreign dignitary, one occasion - 13(4)",
         "1,000 retainable", "1,000", "1,000"],
        ["From a person having official dealings",
         "NIL - barred", "NIL - barred", "NIL - barred"],
        ["From a foreign firm contracting with the Government - 13(5)",
         "NIL - barred", "NIL - barred", "NIL - barred"],
    ],
    "notes": ["13(2) covers only near relatives and personal friends with no official dealings; 13(3) covers every other case, and there the ceiling is 1,500 or 500, not 25,000."],
}

TABLE_GIFT_VS_TESTIMONIAL = {
    "type": "compare",
    "aspect": "",
    "left": "Rule 13 - a GIFT",
    "right": "Rule 14 - a TESTIMONIAL",
    "rows": [
        ("What it is",
         "Cash, kind, or free transport from abroad to India and back",
         "A ceremonial address, written testimonial, resolution of thanks or a purse"),
        ("Threshold",
         "Two ladders - 25,000 / 15,000 / 7,500 to report, 1,500 or 500 to need sanction",
         "The prescribed limit, and never a recognition of official duty"),
        ("Permission",
         "Sanction of the Government above the limit; sanction ALWAYS if the giver deals with your office",
         "PREVIOUS sanction of the Government if it is, or appears to be, a recognition of official duty"),
        ("Timing",
         "Before acceptance; within one month if delay is unavoidable",
         "Before acceptance; the sanction case is put up through the department"),
        ("On retirement",
         "No special exemption",
         "A farewell address may be accepted with previous sanction"),
    ],
    "notes": ["Same test for both - would a reasonable person read this as a reward for your official position?"],
}

TABLE_PRESCRIBED_AUTHORITY = {
    "type": "table",
    "cols": [1.05, 1.35, 1.2],
    "head": ["Group", "Prescribed authority", "What it means in practice"],
    "rows": [
        ["A", "The Government", "The ministry, through its sanction file - not your section officer"],
        ["B", "Head of Department", "Your departmental head, not the head of office"],
        ["C and D", "Head of Office", "The officer who holds your office, not the department"],
        ["Foreign service / deputation", "Parent cadre authority, or the ministry you are subordinate to",
         "The cadre that bears you - not the borrowing organisation"],
    ],
    "notes": ["Getting this column wrong is the commonest procedural defect - the sanction is then no sanction at all."],
}

TABLE_TAKEOVER = {
    "type": "compare",
    "aspect": "",
    "left": "24 June 1964 - draft",
    "right": "In force today",
    "rows": [
        ("Lawful association",
         "A bare right to form associations",
         "Treated as a fundamental right under Article 19(1)(c)"),
        ("Demonstration",
         "Not expressly regulated",
         "Rule 7(i) bans only the listed prejudicial kinds"),
        ("Strike",
         "A penal offence under the 1926 Act",
         "Rule 7(ii) - any form of strike, or abetment, is misconduct"),
    ],
    "notes": ["The comparison matters because half the notes in circulation still quote the pre-1964 draft."],
}

TABLE_ARTICLE_311 = {
    "type": "compare",
    "aspect": "",
    "left": "Conduct rules",
    "right": "Article 311 / CCA Rules",
    "rows": [
        ("What they do",
         "Define the standard of behaviour expected of you",
         "Define the procedure before a penalty is imposed"),
        ("Who they bind",
         "The Government servant himself",
         "The disciplinary authority"),
        ("Consequence of breach",
         "Misconduct - but no penalty by itself",
         "The penalty: censure to dismissal, after an inquiry"),
        ("Where you look first",
         "Rule 3, and the specific rule you are said to have broken",
         "Article 311(2), Rule 14 of the CCA Rules, and the appeal rules"),
    ],
    "notes": ["A charge sheet usually has two columns - the conduct rule broken, and the penalty to be imposed under the CCA Rules."],
}

TIMELINE = {
    "type": "timeline",
    "items": [
        ("ON JOINING", "Return within 3 months of appointment - assets AND liabilities", BLUE),
        ("31 DECEMBER", "Position of immovable property on that date is the one you declare", (54, 120, 78)),
        ("31 JANUARY", "Annual immovable property return (AIPR) filed by this date", (150, 100, 30)),
        ("31 MARCH", "Group A officers - the AIPR is placed in the public domain", BLUE),
        ("WITHIN 1 MONTH", "Movable property above two months' basic pay, reported (18(3))", (150, 42, 33)),
    ],
}

TABLE_ELECTION = {
    "type": "compare",
    "aspect": "",
    "left": "PERMITTED",
    "right": "BARRED",
    "rows": [
        ("Voting",
         "You may vote, if you are qualified as an elector",
         "Giving any indication of how you voted, or propose to vote"),
        ("Party membership",
         "No political party at all, not even a dormant one",
         "Membership, or being otherwise associated with a party or a political organisation"),
        ("Elections",
         "Assisting in the conduct of an election in the due performance of a duty imposed by law",
         "Canvassing, interfering with, influencing or taking part in an election"),
        ("Symbols",
         "Nothing on your person, vehicle or residence",
         "Any electoral symbol - it is deemed use of influence"),
        ("Nominations",
         "Signing as proposer or seconder of a candidate",
         "Canvassing for a candidate, or a procession or demonstration in support"),
        ("Family",
         "Prevent them, and report to the Government if you cannot",
         "A family member assisting a movement subversive of the Government"),
    ],
    "notes": ["The ballot is yours. The campaign, the party and the symbol are not."],
}

FLOW_MARRIAGE = {
    "type": "flow",
    "w": 1520,
    "tscale": 0.86,
    "nodes": [
        {"id": "q1", "kind": "dec", "x": 540, "y": 0, "w": 460, "h": 96,
         "text": "Is a spouse already living, on either side?"},
        {"id": "ok", "kind": "end", "x": 1060, "y": 2, "w": 420, "h": 92,
         "text": "Rule 21 does not bite - but Rule 3 still does", "color": BLUE},
        {"id": "q2", "kind": "dec", "x": 540, "y": 124, "w": 460, "h": 96,
         "text": "Is it permissible under the personal law?"},
        {"id": "no1", "kind": "end", "x": 1060, "y": 126, "w": 420, "h": 92,
         "text": "Barred - the proviso cannot be used", "color": RED},
        {"id": "q3", "kind": "dec", "x": 510, "y": 248, "w": 520, "h": 100,
         "text": "Other grounds exist, and the Centre permits it?"},
        {"id": "no2", "kind": "end", "x": 1060, "y": 250, "w": 420, "h": 92,
         "text": "Barred - both conditions are needed", "color": RED},
        {"id": "yes", "kind": "end", "x": 510, "y": 392, "w": 520, "h": 90,
         "text": "Permitted - and if the spouse is foreign, intimate FORTHWITH",
         "color": BLUE},
    ],
    "edges": [
        {"a": "q1", "b": "ok", "side": "h", "label": "NO"},
        {"a": "q1", "b": "q2", "side": "v", "label": "YES"},
        {"a": "q2", "b": "no1", "side": "h", "label": "NO"},
        {"a": "q2", "b": "q3", "side": "v", "label": "YES"},
        {"a": "q3", "b": "no2", "side": "h", "label": "NO"},
        {"a": "q3", "b": "yes", "side": "v", "label": "YES"},
    ],
}

TABLE_PERIODS = {
    "type": "table",
    "cols": [0.62, 1.75, 1.15],
    "head": ["Time", "What it applies to", "Rule"],
    "rows": [
        ["3 months", "First return of assets and liabilities after joining; also how long you wait for sanction under Rule 19 before assuming it", "18(1)(i); 19(1) proviso"],
        ["1 month", "Movable property transaction above two months' basic pay; report back after taking part in the management of a society or co-operative society without holding elective office; applying for gift sanction after an unavoidable delay", "18(3); 15(2)(d)/(e); 13 GID"],
        ["31 December", "The date on which your holding of immovable property is frozen for the annual return", "18(1)(ii)"],
        ["31 January", "The annual immovable property return must be in by this date - the enforced deadline", "18(1)(ii) + GID (23)"],
        ["31 March", "Group A returns are placed in the public domain", "AIPR transparency"],
        ["Forthwith", "Insolvency or a legal proceeding for debt; a marriage to a non-Indian national; a posting that puts you in breach of 16(2) or 16(4)", "17; 21(3); 16(4)(ii)"],
        ["Previous", "Anything the rule says 'without previous sanction' or 'previous knowledge' - it cannot be cured afterwards", "4, 5, 8, 10, 12, 13(3), 14, 15(1), 18(2), 18-A, 19(1)"],
        ["Any time", "A full statement of property, and the means and source of acquisition, can be called for at will", "18(4)"],
    ],
    "notes": ["Only four things may be done first and reported afterwards - a delayed gift, an urgent family employment, and the two property reports."],
}

TABLE_SANCTION_KIND = {
    "type": "table",
    "cols": [1.35, 1.0, 1.25],
    "head": ["Instrument", "What the rule asks", "Where it appears"],
    "rows": [
        ["PREVIOUS SANCTION", "Ask before you act - the act without it is the misconduct", "4(1); 5 note; 7; 8(1); 10(1); 12; 13(3); 14; 15(1); 15(4); 18(2) proviso; 18(3) proviso; 18-A; 19(1)"],
        ["PREVIOUS KNOWLEDGE", "Tell them before you act, but you do not need permission", "18(2) and 18(3), for immovable and movable property"],
        ["SANCTION", "Permission, but a lower limit may still let you accept within the ceiling", "13(3) gifts; 4(1) family employment"],
        ["REPORT", "Act first, then inform - usually within a stated period", "13(2); 15(3); 16(4)(ii); 17; 18(1); 18(3); 21(3)"],
        ["INTIMATION", "A near-report, usually 'forthwith' or 'as soon as he becomes aware'", "4(2)(ii); 21(3)"],
        ["REFERENCE", "Do not decide it yourself - put the matter up to your superior", "4(3) matters and contracts touching a family member"],
        ["DELEGATION", "Only the authority named may exercise the power, and 23 and 24 cannot be given away", "24"],
    ],
    "notes": ["Read the sub-rule for the instrument, then read the proviso - the proviso is where knowledge is raised to sanction."],
}

TABLE_13_VS_14 = {
    "type": "compare",
    "aspect": "",
    "left": "Rule 13 - a GIFT",
    "right": "Rule 14 - an HONOUR",
    "rows": [
        ("What is caught",
         "Accepting any gift, or letting family or anyone acting for you accept one",
         "Receiving a complimentary or valedictory address, accepting a testimonial, or attending a meeting or entertainment in your honour"),
        ("The tests",
         "Who gave it - a near relative or personal friend with no official dealings is outside; a person with official dealings is barred outright",
         "Is it substantially private and informal, or simple and inexpensive?"),
        ("The money",
         "Rupee ceilings by group for reporting (13(2)) and for sanction (13(3))",
         "No rupee ceiling - the character of the function decides it"),
        ("Permission",
         "Sanction above the 13(3) limit, and always if the giver deals with your office",
         "Previous sanction for anything outside the two provisos"),
        ("The hidden bar",
         "Nothing at all from a foreign firm contracting with, or dealing with, the Government (13(5))",
         "Pressure to subscribe to a private farewell is forbidden; collecting from Class III/IV staff for a senior is forbidden absolutely"),
    ],
    "notes": ["Same question for both - would a reasonable person read this as a reward for your official position?"],
}

TABLE_VINDICATION = {
    "type": "compare",
    "aspect": "",
    "left": "Official act - Rule 19(1)",
    "right": "Private act - Rule 19(2)",
    "rows": [
        ("Criticism of what",
         "An act done in your official capacity that has drawn adverse criticism or a defamatory attack",
         "Your private character, or an act done in a private capacity"),
        ("Court or press",
         "Not without the previous sanction of the Government",
         "No sanction needed at all"),
        ("If you go ahead",
         "You must first apply; if no reply comes within three months you may assume permission",
         "You may act at once"),
        ("Duty afterwards",
         "Nothing further, once sanctioned",
         "You must submit a report of the action to the prescribed authority"),
        ("The trap",
         "A writ or a press conference about a transfer order is an official act, not a private grievance",
         "A private dispute that is really about your posting will be read as an official act"),
    ],
    "notes": ["Read with Rule 20 - you may vindicate in court or the press, but you may never lobby a superior authority through outside influence."],
}

TABLE_FEE_OR_NOT = {
    "type": "table",
    "cols": [1.3, 0.72, 1.35],
    "head": ["Activity", "Need sanction?", "Under which provision"],
    "rows": [
        ["Honorary social or charitable work", "No", "15(2)(a)"],
        ["Occasional literary, artistic or scientific work", "No", "15(2)(b)"],
        ["Sport as an amateur", "No", "15(2)(c)"],
        ["Office in a literary, scientific or charitable society or club", "No, but report within one month and duties must not suffer", "15(2)(d)"],
        ["Office in a co-operative society for Government servants", "No, but report within one month", "15(2)(e)"],
        ["Engaging in any trade or business", "Yes", "15(1)(a)"],
        ["Undertaking any other employment", "Yes", "15(1)(b)"],
        ["Holding an ELECTIVE office, or canvassing for a candidate", "Yes", "15(1)(c)"],
        ["Canvassing for a family member's insurance or commission agency", "Yes", "15(1)(d)"],
        ["Running a bank, company or commercial co-operative society", "Yes - unless in official duty", "15(1)(e)"],
        ["A sponsored, commissioned or privately produced media programme", "Yes - unless in official capacity", "15(1)(f)"],
        ["A fee for a book, a lecture or any private work", "Yes - sanction of the prescribed authority", "15(4)"],
        ["Taking a fee for work done in an official capacity", "Never - it is a fee for official duty", "15(4)"],
    ],
    "notes": ["The dividing line is an ELECTIVE office and a FEE. Sitting on a society's committee is free; standing for its chairmanship is not."],
}


TABLE_RULE3 = {
    "type": "table",
    "cols": [1.55, 0.62, 1.1],
    "head": ["The code of ethics inserted in 2014", "Clause", "What it means in your file"],
    "rows": [
        ["Supremacy of the Constitution and democratic values", "(iv)", "You serve the Constitution, not a party"],
        ["Sovereignty and integrity of India", "(v)", "Security of the State, public order, decency"],
        ["High ethical standards and honesty", "(vi)", "The old integrity clause, restated"],
        ["POLITICAL NEUTRALITY", "(vii)", "Rule 5 with a duty on top, not only a bar"],
        ["Merit, fairness and impartiality", "(viii)", "No favouritism in discharge of duties"],
        ["Accountability and transparency", "(ix)", "Record the reasons for what you decide"],
        ["Responsiveness, especially to the weaker section", "(x)", "Rule 3-A is the penalty for ignoring it"],
        ["Courtesy and good behaviour with the public", "(xi)", "Substantive now, not merely discourteous"],
        ["Public interest and economical use of resources", "(xii)", "The audit objection as a conduct charge"],
        ["Declare private interests and resolve conflicts", "(xiii)", "The same duty as Rule 4(3), made general"],
        ["No financial obligation that may influence you", "(xiv)", "Covers the friendly loan with no paper"],
        ["No misuse of position for gain", "(xv)", "Gain to himself, his family or his friends"],
        ["Decisions on merit alone", "(xvi)", "The reason must be capable of being written down"],
        ["Fairness, no discrimination, especially the poor", "(xvii)", "Binds official dealing with the public"],
        ["Nothing contrary to law, rules or established practice", "(xviii)", "The residual catch-all clause"],
        ["Discipline, and obedience to lawful orders", "(xix)", "Read with 3(2)(ii) - the lawful order"],
        ["Confidentiality of official information", "(xx)", "Rule 11 restated as a duty"],
        ["Professionalism and dedication", "(xxi)", "The habituation clause, with Explanation I"],
    ],
    "notes": ["G.S.R. 845(E), 27.11.2014, F.No.11013/6/2014-Estt.A - eighteen clauses inserted on a single day. Any book that lists only three has not been revised since 1964."],
}
