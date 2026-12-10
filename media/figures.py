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

FLOW_RULE1 = {
    "type": "flow",
    "w": 1520,
    "tscale": 0.86,
    "nodes": [
        {"id": "q1", "kind": "dec", "x": 540, "y": 0, "w": 440, "h": 92,
         "text": "Are you a civil servant of the Union?"},
        {"id": "q2", "kind": "dec", "x": 540, "y": 132, "w": 440, "h": 92,
         "text": "Is your post listed in the first proviso?"},
        {"id": "yes", "kind": "end", "x": 1090, "y": 132, "w": 400, "h": 92,
         "text": "Railway / AIS rules apply - not these", "color": RED},
        {"id": "apply", "kind": "end", "x": 60, "y": 272, "w": 440, "h": 92,
         "text": "The Conduct Rules apply - but check the second proviso for THIS rule",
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
        ("30.11.1964", "Conduct Rules notified by the Ministry of Home Affairs", BLUE),
        ("12.12.1964", "Gazette notification S.O. 4177 - in force at once", BLUE),
        ("09.05.2011", "G.S.R. 370(E) - two months' basic pay replaces Rs 20,000", (54, 120, 78)),
        ("04.03.2014", "G.S.R. 149(E) - gift reporting limits raised", (150, 100, 30)),
        ("19.11.2014", "G.S.R. 823(E) - Rule 3-C substituted wholesale", (54, 120, 78)),
        ("29.07.2019", "G.S.R. 531(E) - gift sanction limits revised", (150, 100, 30)),
    ],
}

FLOW_FAIR_INQUIRY = {
    "type": "flow",
    "w": 1560,
    "tscale": 0.84,
    "nodes": [
        {"id": "a", "kind": "box", "x": 10, "y": 10, "w": 360, "h": 104,
         "text": "1. Complaint, CVC reference or audit para"},
        {"id": "b", "kind": "box", "x": 400, "y": 10, "w": 360, "h": 104,
         "text": "2. Preliminary inquiry - facts only", "highlight": True},
        {"id": "c", "kind": "dec", "x": 790, "y": 4, "w": 410, "h": 116,
         "text": "3. Prima facie case on a CONDUCT RULE?"},
        {"id": "d", "kind": "box", "x": 1230, "y": 10, "w": 320, "h": 104,
         "text": "4. Charge sheet under the CCA Rules", "color": BLUE},
        {"id": "e", "kind": "box", "x": 1230, "y": 160, "w": 320, "h": 104,
         "text": "5. Inquiry - witnesses, defence assistant"},
        {"id": "f", "kind": "box", "x": 790, "y": 160, "w": 410, "h": 104,
         "text": "6. Inquiry report on each article of charge", "color": BLUE},
        {"id": "g", "kind": "dec", "x": 400, "y": 154, "w": 360, "h": 120,
         "text": "7. Charge proved?"},
        {"id": "h", "kind": "end", "x": 10, "y": 160, "w": 360, "h": 104,
         "text": "8. Exonerated - or a minor penalty", "color": BLUE},
        {"id": "i", "kind": "box", "x": 400, "y": 310, "w": 360, "h": 104,
         "text": "9. Penalty with reasons; appeal and review under the CCA Rules",
         "color": RED},
    ],
    "edges": [
        {"a": "a", "b": "b", "side": "h"},
        {"a": "b", "b": "c", "side": "h"},
        {"a": "c", "b": "d", "side": "h", "label": "YES"},
        {"a": "d", "b": "e", "side": "v"},
        {"a": "e", "b": "f", "side": "hback"},
        {"a": "f", "b": "g", "side": "hback"},
        {"a": "g", "b": "h", "side": "hback", "label": "NO"},
        {"a": "g", "b": "i", "side": "v", "label": "YES"},
    ],
}

TABLE_SPECTRUM = {
    "type": "table",
    "cols": [1.0, 1.15, 1.25],
    "head": ["Rule", "What it protects", "The harm it prevents"],
    "rows": [
        ["Rule 3", "Integrity, devotion to duty, conduct",
         "Corruption, negligence and public scandal"],
        ["Rules 4, 15", "Impartiality in employment and trade",
         "Conflict of interest, benami businesses, proxy employment"],
        ["Rules 5, 6, 7", "Political neutrality and discipline",
         "Party politics, canvassing, strikes and coercion"],
        ["Rules 8, 9, 10, 11", "Official information and speech",
         "Unauthorised disclosure, public criticism, leaked records"],
        ["Rules 13, 13-A, 14", "Financial probity",
         "Gifts, dowry, paid testimonials and influence peddling"],
        ["Rules 16, 17, 18, 18-A", "Private finances",
         "Speculation, unexplained assets, foreign property"],
        ["Rules 19, 20, 21, 22", "Personal standing",
         "Private litigation for official acts, outside influence, bigamy, intoxication"],
    ],
    "notes": ["Notice the shape - the rulebook protects the same three things everywhere: money, information and neutrality."],
}
