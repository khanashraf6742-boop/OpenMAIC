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
        ["13 - 14", "Gifts, dowry, testimonials - the money figures", "12 to 14 - the limits that changed in 2014 and 2019"],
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
    "cols": [1.25, 1, 1, 1.35],
    "head": ["Gift limit (Rs)", "Group A", "Group B", "Group C / D"],
    "rows": [
        ["REPORT above - G.S.R. 149(E), 04.03.2014",
         "25,000", "15,000", "7,500 for C, 2,000 for D"],
        ["SANCTION above - G.S.R. 531(E), 29.07.2019",
         "5,000", "5,000", "2,000"],
        ["From a person having official dealings",
         "NIL - barred", "NIL - barred", "NIL - barred"],
        ["From a foreign mission, firm or contractor",
         "NIL - barred", "NIL - barred", "NIL - barred"],
    ],
    "notes": ["Old books say 2,500 / 1,000 / 500 / 175 rupees. Those figures died in 2014 - do not quote them."],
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
         "Rs 5,000 generally; Rs 2,000 for C and D",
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
         "Rule 7(1) bans only the listed prejudicial kinds"),
        ("Strike",
         "A penal offence under the 1926 Act",
         "Rule 7(2) - any form of strike, and abetment, is misconduct"),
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
