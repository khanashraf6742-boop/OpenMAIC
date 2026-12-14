"""
Board content for the CCS (Conduct) Rules 1964 whiteboard explainer.

One dict per board. `kind` values:
  k  key rule heading (bold, marker wash)
  b  body line (bullet)
  n  small handwritten note (Caveat, highlighter)
  q  question (FAQ boards)
  c  call out (red ink)
  h  sub heading
The spoken words live in narration.py, indexed by the same position. Board text is
kept tight so it stays legible; the detail is carried by the narration.
"""

"""Board content for the CCS (Conduct) Rules 1964 explainer."""

"""Board content for the CCS (Conduct) Rules 1964 explainer."""

"""Board content for the CCS (Conduct) Rules 1964 explainer."""

"""Board content for the CCS (Conduct) Rules 1964 explainer."""

"""Board content for the CCS (Conduct) Rules 1964 explainer."""

"""Board content for the CCS (Conduct) Rules 1964 explainer."""

"""Board content for the CCS (Conduct) Rules 1964 explainer."""

"""Board content for the CCS (Conduct) Rules 1964 explainer."""

"""Board content for the CCS (Conduct) Rules 1964 explainer."""

"""Board content for the CCS (Conduct) Rules 1964 explainer."""

"""Board content for the CCS (Conduct) Rules 1964 explainer."""

"""Board content for the CCS (Conduct) Rules 1964 explainer."""

SCENES = [{'chapter': 0,
  'title': 'The Conduct Rules, 1964 - what this film covers',
  'icon': 'doc',
  'fig': {'id': 'TABLE_ROADMAP', 'type': 'table'},
  'blocks': [{'kind': 'b',
              'text': 'Every rule that is still alive, sub-rule by sub-rule, with the DoPT orders that actually '
                      'decide cases.'},
             {'kind': 'b',
              'text': 'The figures and dates are the current ones: gifts 2014, property 2011, harassment 2014 - each '
                      'with the amending notification named on the board.'},
             {'kind': 'c', 'text': 'Pause at any board. The rulebook is short; the orders around it are not.'}]},
 {'chapter': 0,
  'title': 'Rule 1 - short title, commencement and who these rules cover',
  'icon': 'doc',
  'fig': {'id': 'FLOW_RULE1', 'type': 'flow'},
  'blocks': [{'kind': 'k',
              'text': '1(1)-(2) The CCS (Conduct) Rules, 1964 - notified 30.11.1964 by the Ministry of Home Affairs, '
                      'in force at once (S.O. 4177), made under Article 309.'},
             {'kind': 'k',
              'text': '1(3) Applies to every person appointed to a civil service or post in connection with the '
                      'affairs of the Union, including a civilian in Defence Service.'},
             {'kind': 'b',
              'text': 'OUTSIDE - railway servants; posts in or under the Railway Board; members of the All India '
                      'Services (IAS, IPS, IFS); any post exempted by the President.'},
             {'kind': 'n',
              'text': 'Second proviso - 15 rules switch off for a servant on pay up to Rs 500 in a non-gazetted '
                      'post: ports, docks, defence installations, work-charged works, irrigation, mines, factories, '
                      'Central Tractor units.'},
             {'kind': 'c',
              'text': 'Third proviso - the rules still apply to a person temporarily transferred to an excluded '
                      'service.'}]},
 {'chapter': 1,
  'title': 'Rule 2 - the definitions that decide cases',
  'icon': 'doc',
  'blocks': [{'kind': 'k',
              'text': "2(a) 'The Government' means the Central Government. 2(b) 'Government servant' means any "
                      'person appointed by Government to any civil service or post in connection with the affairs of '
                      'the Union, and includes a civilian in a Defence Service.'},
             {'kind': 'n',
              'text': 'Explanation to 2(b) - a servant whose services are placed at the disposal of a company, '
                      'corporation, organisation or local authority is still a Government servant, even though his '
                      'salary comes from outside the Consolidated Fund of India. Deputation does not take you out.'},
             {'kind': 'k',
              'text': "2(c) 'Members of family' means - (i) the wife or husband, whether residing with him or not, "
                      'but NOT one separated by a decree or order of a competent court; (ii) son, daughter, step-son '
                      'or step-daughter WHOLLY DEPENDENT on him, but not a child no longer dependent or whose '
                      'custody he has lost by law; (iii) any other person related by blood or marriage to him or to '
                      'his spouse, and wholly dependent on him.'},
             {'kind': 'b',
              'text': "Residence is NOT a test anywhere in Rule 2. The words that do the work are 'wholly dependent' "
                      '- and they attach to the children and to the other relatives, never to the spouse.'},
             {'kind': 'n',
              'text': "A DoPT OM of 20.07.2016 widens 'members of family' for Rule 4(1) and 4(3) only - spouse, "
                      'children, parents, brothers, sisters and their relations by blood or marriage, whether '
                      'dependent or not.'},
             {'kind': 'c',
              'text': "Read the definition into every rule that uses the words 'member of his family' - and use a "
                      'special definition only where a rule gives you one.'}]},
 {'chapter': 2,
  'title': 'Rule 3 - integrity, duty, and the 2014 code of ethics',
  'icon': 'scale',
  'fig': {'id': 'TABLE_RULE3', 'type': 'table'},
  'blocks': [{'kind': 'k',
              'text': '3(1)(i)-(iii) Every servant shall at all times maintain absolute integrity, maintain devotion '
                      'to duty, and do nothing unbecoming of a Government servant.'},
             {'kind': 'k',
              'text': '3(1)(iv)-(xxi) Eighteen clauses inserted by G.S.R. 845(E), 27.11.2014 - read them in the '
                      'table above. A charge sheet now cites political neutrality, declaration of private interests, '
                      'and misuse of position for gain more often than the original three.'},
             {'kind': 'k',
              'text': '3(2)(i) A servant in a supervisory post shall take all possible steps to ensure the integrity '
                      'and devotion to duty of those under his control. 3(2)(ii) He shall act in his best judgment '
                      'except when acting under the direction of his official superior.'},
             {'kind': 'k',
              'text': "3(2)(iii)-(iv) The superior's direction shall ordinarily be in writing; a servant who "
                      'receives an oral direction shall seek written confirmation as early as possible, and the '
                      'superior shall give it.'},
             {'kind': 'n',
              'text': 'Explanation I - habitual failure to do the assigned task in time and to the expected quality '
                      'is deemed a lack of devotion to duty. Explanation II - clause (ii) does not let a servant '
                      'evade responsibility by seeking instructions that are not necessary.'},
             {'kind': 'c',
              'text': 'The 2014 clauses are the ones a charge sheet now quotes - political neutrality, conflict of '
                      'interest, misuse of position for gain.'}]},
 {'chapter': 1,
  'title': '3-A courtesy, 3-B policies, 3-C sexual harassment',
  'icon': 'ban',
  'blocks': [{'kind': 'k',
              'text': '3-A(1) No servant shall act in a discourteous manner in the performance of his official '
                      'duties.'},
             {'kind': 'k',
              'text': '3-A(2) No servant shall adopt dilatory tactics or wilfully cause delays in the disposal of '
                      'work assigned to him.'},
             {'kind': 'k',
              'text': '3-B Every servant shall act in accordance with Government policy on the age of marriage, the '
                      'environment, wildlife, cultural heritage, and prevention of crime against women.'},
             {'kind': 'k',
              'text': '3-C(1) No servant shall indulge in any act of sexual harassment of any woman at any '
                      'workplace.'},
             {'kind': 'k',
              'text': '3-C(2) Every servant in charge of a workplace shall take appropriate steps to prevent sexual '
                      'harassment at that workplace.'},
             {'kind': 'n',
              'text': 'Inserted 1998, substituted wholesale in 2014 (G.S.R. 823(E), 19.11.2014). Discard any '
                      'pre-2014 text.'},
             {'kind': 'b',
              'text': 'Harassment includes physical contact and advances; demand or request for sexual favours; '
                      'sexually coloured remarks; showing pornography; any other unwelcome physical, verbal or '
                      'non-verbal conduct.'},
             {'kind': 'b',
              'text': "'Workplace' - any office, undertaking or unit owned, controlled or substantially financed by "
                      'the Government; any place of employment including a dwelling place; places visited during '
                      'employment; employer-provided transport.'},
             {'kind': 'c',
              'text': 'Read with the POSH Act, 2013 and the 2015 DoPT instructions - an Internal Complaints '
                      'Committee is mandatory in every office.'}]},
 {'chapter': 2,
  'title': 'Rule 4 - employment of near relatives in companies and firms',
  'icon': 'id',
  'blocks': [{'kind': 'k',
              'text': '4(1) No servant shall use his position or influence, directly or indirectly, to secure '
                      'employment for any member of his family in any company or firm.'},
             {'kind': 'n',
              'text': "Every group, and absolute - no sanction cures it. 'Indirectly' covers the phone call and the "
                      'nod at a meeting.'},
             {'kind': 'k',
              'text': '4(2)(i) No Group A officer shall, without previous sanction of the Government, permit his '
                      'son, daughter or other dependent to accept employment in a company or firm having official '
                      'dealings with him or with the Government.'},
             {'kind': 'n',
              'text': 'First proviso - in an urgent case, report to the Government and accept provisionally. Second '
                      'proviso - no separate intimation where sanction already exists.'},
             {'kind': 'k',
              'text': '4(2)(ii) Every servant shall intimate to the prescribed authority, as soon as he becomes '
                      "aware, a family member's acceptance of employment in a company or firm - and state whether he "
                      'has official dealings with it.'},
             {'kind': 'k',
              'text': '4(3) No servant shall deal with any matter, or give or sanction any contract, to a company, '
                      'firm or person in which a family member is employed or interested - he shall REFER it to his '
                      'official superior.'},
             {'kind': 'n',
              'text': "The word is 'shall refer', not 'may'. Minute the reference and the direction you receive."},
             {'kind': 'c',
              'text': 'No dishonesty is needed, only the interest - a tender in your department, a firm where a '
                      'relative is a partner, a sanction signed without noticing it.'}]},
 {'chapter': 4,
  'title': 'Rule 5 - taking part in politics and elections',
  'icon': 'flag',
  'blocks': [{'kind': 'k',
              'text': '5(1) No servant shall be a member of, or be otherwise associated with, any political party or '
                      'any organisation which takes part in politics; nor take part in, subscribe in aid of, or '
                      'assist in any other manner, any political movement or activity.'},
             {'kind': 'n',
              'text': 'Five verbs, not one - member, associated, take part, subscribe in aid, assist. A donation and '
                      'a rally are caught by different verbs, and neither needs you to hold a card.'},
             {'kind': 'k',
              'text': '5(2) Every servant shall endeavour to prevent any member of his family from taking part in, '
                      'subscribing in aid of, or assisting any movement or activity which is, or tends directly or '
                      'indirectly to be, subversive of the Government as by law established - and if he cannot '
                      'prevent it, he shall REPORT to the Government.'},
             {'kind': 'k',
              'text': '5(3) Whether a party is a political party, whether an organisation takes part in politics, or '
                      'whether a movement falls within 5(2) - the decision of the Government is FINAL.'},
             {'kind': 'k',
              'text': '5(4) No servant shall canvass, or otherwise interfere with, or use his influence in '
                      'connection with, or take part in any election to a legislature or local authority.'},
             {'kind': 'n',
              'text': 'The two provisos are the whole practical answer. (i) A servant qualified to vote may vote, '
                      'but shall give no indication of the manner in which he proposes to vote or has voted. (ii) He '
                      'does not contravene 5(4) merely by assisting in the conduct of an election in the due '
                      'performance of a duty imposed on him by law.'},
             {'kind': 'c',
              'text': 'Explanation - the display of any electoral symbol on his person, vehicle or residence is '
                      "deemed to be 'using his influence' in connection with an election."}]},
 {'chapter': 2,
  'title': 'Rule 6 - associations, and Rule 7 - demonstrations and strikes',
  'icon': 'ban',
  'blocks': [{'kind': 'k',
              'text': '6 No servant shall join, or continue to be a member of, an association whose objects or '
                      'activities are prejudicial to the sovereignty and integrity of India, or to public order or '
                      'morality.'},
             {'kind': 'n',
              'text': "'Continue to be a member' bites - if the association changes character, the duty is to "
                      'resign. Recognised service associations and trade unions are permissible.'},
             {'kind': 'k',
              'text': '7(i) No participation in any demonstration prejudicial to the sovereignty and integrity of '
                      'India, the security of the State, friendly relations with foreign States, public order, '
                      'decency or morality, or involving contempt of court, defamation or incitement.'},
             {'kind': 'k',
              'text': '7(ii) No servant shall resort to, or in any way ABET, any form of strike, or coercion, or '
                      'physical force, in connection with any matter pertaining to his service or that of any other '
                      'servant.'},
             {'kind': 'b',
              'text': 'Caught by 7(ii) - token strike, pen-down strike, mass casual leave as a weapon, coercive '
                      'work-to-rule, gherao, and picketing that obstructs entry.'},
             {'kind': 'n',
              'text': "'Any form' catches agitations not labelled strikes; 'abet' catches the officer who speaks, "
                      'signs the notice or funds it.'},
             {'kind': 'c',
              'text': 'Participation in a strike is settled misconduct, and the Essential Services Maintenance Act '
                      'applies additionally where notified.'}]},
 {'chapter': 3,
  'title': 'Rule 8 - connection with the press and other media',
  'icon': 'doc',
  'blocks': [{'kind': 'k',
              'text': '8(1) No servant shall, without previous sanction of the Government, own wholly or in part, or '
                      'conduct or participate in the editing or management of, any newspaper, periodical publication '
                      'or electronic media.'},
             {'kind': 'n',
              'text': "Five activities - owning wholly, owning in part, conducting, editing, managing. 'Electronic "
                      "media' was added in 2014. Writing an article is Rule 9, not Rule 8."},
             {'kind': 'k',
              'text': '8(2) Nothing in sub-rule (1) applies where a servant, in the bona fide discharge of his '
                      'official duties, publishes a book or participates in a public media.'},
             {'kind': 'n',
              'text': 'The textbook by a government professor, the departmental manual, the officer explaining her '
                      'scheme on a panel - all outside the bar. Private publication for profit is not.'},
             {'kind': 'k',
              'text': '8(3) A servant publishing a book or participating in a public media shall make it clear that '
                      'the views expressed are his own and NOT those of the Government.'},
             {'kind': 'b',
              'text': 'DoPT practice - no classified material, no criticism barred by Rule 9, no unauthorised '
                      'disclosure under Rule 11, and any fee must satisfy Rule 15(4).'},
             {'kind': 'c',
              'text': 'Four questions - owning, editing or managing? Bona fide discharge of duty? Views disclaimed? '
                      'Content clean? If any answer is no, take sanction in writing first.'}]},
 {'chapter': 3,
  'title': 'Rule 9 - criticism of Government, limb by limb',
  'icon': 'ban',
  'blocks': [{'kind': 'k',
              'text': 'Modes - radio broadcast, telecast, a document in his own name or anonymously or '
                      "pseudonymously or in another's name, a communication to the press, or a public utterance."},
             {'kind': 'n', 'text': 'Anonymity is covered - the test is who made the statement, not the byline.'},
             {'kind': 'k',
              'text': '9(1) No statement of fact or opinion which has the effect of adverse criticism of any CURRENT '
                      'OR RECENT policy or action of the Central Government or a State Government.'},
             {'kind': 'k',
              'text': '9(2) No statement capable of embarrassing relations between the Central Government and the '
                      'Government of any State.'},
             {'kind': 'k',
              'text': '9(3) No statement capable of embarrassing relations between the Central Government and the '
                      'Government of any foreign State.'},
             {'kind': 'n',
              'text': "The test is 'capable of embarrassing', not 'did embarrass'. Proviso - a bona fide view as an "
                      'office bearer of a service association, on service conditions, is protected.'},
             {'kind': 'c',
              'text': 'Proviso - the rule does not apply to a statement made in the official capacity of the '
                      'servant, or in the due performance of duties assigned to him.'},
             {'kind': 'b',
              'text': 'Even a true fact can breach the rule if it adversely criticises a current policy. Analysis in '
                      'a file, committee or training paper is protected.'}]},
 {'chapter': 3,
  'title': 'Rule 10 - evidence before committees, Rule 11 - official information',
  'icon': 'doc',
  'blocks': [{'kind': 'k',
              'text': '10(1) Save as provided in sub-rule (3), no servant shall, without previous sanction of the '
                      'Government, give evidence in connection with any enquiry conducted by any person, committee '
                      'or authority.'},
             {'kind': 'k',
              'text': '10(2) Once sanction is given, the servant giving evidence shall not criticise the policy or '
                      'any action of the Central Government or of a State Government.'},
             {'kind': 'k',
              'text': '10(3) The rule does not apply to - evidence before an authority appointed by the Government, '
                      'by Parliament or by a State Legislature; evidence in a judicial enquiry; or evidence at a '
                      'departmental enquiry ordered by authorities SUBORDINATE to the Government.'},
             {'kind': 'n',
              'text': 'Read 10(3)(c) closely - it saves an enquiry ordered by a subordinate authority. An enquiry '
                      'the Government itself orders needs no sanction either, because 10(1) speaks of the '
                      "Government's own sanction."},
             {'kind': 'k',
              'text': '11 Every servant shall, in the performance of his duties in good faith, communicate '
                      'information to a person in accordance with the Right to Information Act, 2005 and the rules '
                      'made under it.'},
             {'kind': 'n',
              'text': 'Drafted as a DUTY to communicate, not a mere liberty - the RTI Act turned information-sharing '
                      'into an obligation.'},
             {'kind': 'k',
              'text': '11 proviso - no servant shall, except under a general or special order of the Government, or '
                      'in good faith in the performance of the duties assigned to him, communicate directly or '
                      'indirectly any official document or any part of it, or classified information, to a person '
                      'not authorised to receive it.'},
             {'kind': 'c',
              'text': "'Any part of it' catches the extract, 'indirectly' catches the forwarded copy, and 'not "
                      "authorised' is the test."}]},
 {'chapter': 3,
  'title': 'Rule 12 - subscriptions and collections',
  'icon': 'coin',
  'blocks': [{'kind': 'k',
              'text': '12 No servant shall, except with the previous sanction of the Government or of the prescribed '
                      'authority, ask for or accept contributions to, or otherwise associate himself with the '
                      'raising of, any funds or other collections in cash or in kind, in pursuance of any object '
                      'whatsoever.'},
             {'kind': 'n',
              'text': "'Any object whatsoever' is the widest phrase in the rulebook. There is no qualifying purpose "
                      '- the rule does not ask what the money is for, only whether you may raise it.'},
             {'kind': 'b',
              'text': 'Two exceptions in practice, and neither is in the rule itself. GIDs of 1955 - a union may '
                      'collect subscriptions among its own members for its welfare activities, but any approach to '
                      'the public, direct or indirect, needs permission. And a contribution to the National Defence '
                      'Fund is expressly permitted (OM of 01.11.1962).'},
             {'kind': 'b',
              'text': "'Ask for or accept' covers both arms of a collection; 'otherwise associate himself with the "
                      "raising' covers the organiser, the treasurer and the man who circulates the list. 'In cash or "
                      "in kind' covers the free hall, the printing and the vehicle."},
             {'kind': 'c',
              'text': 'Keep it in writing - sanction on file, no official stationery, no office group. A collection '
                      'on a mobile phone arrives in the charge sheet as a screenshot.'}]},
 {'chapter': 5,
  'title': 'Rule 13(1) - the bar, and what counts as a gift',
  'icon': 'gift',
  'blocks': [{'kind': 'k',
              'text': '13(1) Save as provided in these rules, no Government servant shall accept, or permit any '
                      'member of his family or any other person acting on his behalf to accept, any gift.'},
             {'kind': 'n',
              'text': 'No figure here at all. 13(1) is an absolute bar subject to the rest of the rule - the numbers '
                      'only authorise an exception, and only for the giver the exception names.'},
             {'kind': 'k',
              'text': "Explanation - 'gift' includes free transport, boarding, lodging or other service, or any "
                      'other pecuniary advantage, when provided by any person other than a near relative or a '
                      'personal friend having no official dealings with the servant.'},
             {'kind': 'b',
              'text': 'So a free air ticket is a gift, and so is a hotel bill paid quietly, a sponsored trip, and '
                      'any advantage that can be valued - not just cash in an envelope.'},
             {'kind': 'n',
              'text': 'NOTE (1) - a casual meal, a lift or other social hospitality is not a gift. NOTE (2) - a '
                      'servant shall avoid accepting lavish or frequent hospitality from any individual, firm or '
                      'organisation having official dealings with him.'},
             {'kind': 'c',
              'text': 'Notes save the informal lunch and condemn the standing arrangement. The rule looks at value '
                      'and frequency, not at the label.'}]},
 {'chapter': 5,
  'title': '13(2) to 13(5) - the gift limits that are actually in force',
  'icon': 'gift',
  'fig': {'id': 'TABLE_GIFT', 'type': 'table'},
  'blocks': [{'kind': 'k',
              'text': '13(2) On a wedding, anniversary, funeral or religious function, a gift may be accepted from a '
                      'near relative or a personal friend having no official dealings - but it must be REPORTED '
                      'above 25,000 (A), 15,000 (B) or 7,500 (C).'},
             {'kind': 'k',
              'text': '13(3) In any other case, no gift may be accepted above 1,500 for a Group A or B post, or 500 '
                      'for a Group C or D post, without the sanction of the Government.'},
             {'kind': 'k',
              'text': '13(4) A member of an Indian delegation may receive and retain a gift from a foreign dignitary '
                      'if its market value on one occasion does not exceed 1,000. Beyond that, the Toshakhana '
                      'instructions govern disposal.'},
             {'kind': 'k',
              'text': '13(5) No gift at all from a foreign firm which is contracting with the Government of India, '
                      'or with which the servant had, has or is likely to have official dealings.'},
             {'kind': 'c',
              'text': 'Two ladders, not one ceiling - 13(2) is a reporting ladder, 13(3) a sanction ladder. Neither '
                      'authorises what the Explanation bars.'}]},
 {'chapter': 4,
  'title': '13-A dowry, and Rule 14 - public demonstrations in honour',
  'icon': 'gift',
  'fig': {'id': 'TABLE_13_VS_14', 'type': 'compare'},
  'blocks': [{'kind': 'k',
              'text': '13-A Two limbs - (i) no servant shall give or take or abet the giving or taking of dowry; '
                      '(ii) no servant shall demand, directly or indirectly, from the parent or guardian of a bride '
                      'or bridegroom, any dowry.'},
             {'kind': 'n',
              'text': "Explanation - 'dowry' has the same meaning as in the Dowry Prohibition Act, 1961. The demand "
                      'limb stands alone: asking is misconduct even if nothing is paid.'},
             {'kind': 'k',
              'text': '14 No servant shall, except with the previous sanction of the Government, receive any '
                      'complimentary or valedictory address, accept any testimonial, or attend any meeting or '
                      'entertainment held in his honour or in the honour of any other Government servant.'},
             {'kind': 'n',
              'text': "The heading is 'Public demonstrations in honour of Government servants'. Provisos - (i) a "
                      'farewell entertainment substantially private and informal, on retirement, transfer or recent '
                      'quitting of service; (ii) simple and inexpensive entertainments arranged by public bodies or '
                      'institutions.'},
             {'kind': 'b',
              'text': 'NOTE - pressure or influence of any sort to induce a servant to subscribe towards a '
                      'substantially private farewell is forbidden; and collecting subscriptions from Class III or '
                      'IV employees, under any circumstances, for the entertainment of a servant not belonging to '
                      'Class III or IV is forbidden.'},
             {'kind': 'c', 'text': 'The office goes, the plaque needs sanction, the purse is not yours to take.'}]},
 {'chapter': 6,
  'title': 'Rule 15(1) - six limbs of private trade',
  'icon': 'coin',
  'blocks': [{'kind': 'k',
              'text': '15(1) Subject to sub-rule (2), no servant shall, without previous sanction of the Government '
                      '- (a) engage directly or indirectly in any trade or business; (b) negotiate for, or '
                      'undertake, any other employment; (c) hold an elective office, or canvass for a candidate for '
                      'an elective office, in any body, incorporated or not; (d) canvass in support of the insurance '
                      'or commission agency business of any member of his family; (e) take part, except in the '
                      'discharge of his official duties, in the registration, promotion or management of any bank or '
                      'other company registered under the Companies Act, or of any co-operative society for '
                      'commercial purposes; (f) participate in or associate himself with the making of a sponsored '
                      'radio or television programme, a programme commissioned by Government media but produced by a '
                      'private agency, or a privately produced media programme.'},
             {'kind': 'n',
              'text': 'Proviso to 15(1)(f) - no previous permission is necessary where he participates in a '
                      'programme produced or commissioned by Government media in his official capacity.'},
             {'kind': 'b',
              'text': 'Limb (c) is the elective office, limb (d) the family insurance agency, limb (e) the bank or '
                      'company or commercial co-operative society. Limb (f) is the media programme - the one people '
                      'are surprised to find here.'},
             {'kind': 'k',
              'text': '15(2) Without previous sanction a servant may - (a) undertake honorary work of a social or '
                      'charitable nature; (b) occasional work of a literary, artistic or scientific character; (c) '
                      'participate in sports as an amateur; (d) take part, without holding elective office, in the '
                      'registration, promotion or management of a literary, scientific or charitable society or a '
                      'club; or (e) do so for a co-operative society substantially for the benefit of Government '
                      'servants.'},
             {'kind': 'n',
              'text': 'Proviso to 15(2) - he shall discontinue the activity if the Government so directs; and in a '
                      'case under (d) or (e) his official duties shall not suffer, and he shall report to the '
                      'Government within ONE MONTH giving the nature of his participation.'},
             {'kind': 'c',
              'text': 'Six limbs need sanction. Five activities do not. The dividing line is an elective office, a '
                      'commercial purpose, and a fee - 15(4) governs the fee.'}]},
 {'chapter': 6,
  'title': '15(3) family in business, 15(4) fees, and 15-A accommodation',
  'icon': 'house',
  'fig': {'id': 'TABLE_FEE_OR_NOT', 'type': 'table'},
  'blocks': [{'kind': 'k',
              'text': '15(3) Every servant shall REPORT to the Government if any member of his family is engaged in '
                      'a trade or business, or owns or manages an insurance agency or a commission agency.'},
             {'kind': 'n',
              'text': 'This is a reporting duty, not a prohibition - and it is the one people forget, because it '
                      'asks for a report and not for permission.'},
             {'kind': 'k',
              'text': '15(4) No servant may accept any fee for work done for any private or public body or any '
                      'private person without the sanction of the prescribed authority, unless a general or special '
                      'order allows it.'},
             {'kind': 'n',
              'text': "Explanation - 'fee' has the meaning in Fundamental Rule 9(6-A). An honorarium, a sitting fee "
                      'and a consultancy payment are all fees.'},
             {'kind': 'k',
              'text': '15-A(1) No servant shall sublet, lease or otherwise allow any other person to occupy '
                      'Government accommodation allotted to him. (2) After cancellation of the allotment he shall '
                      'vacate within the time-limit fixed by the allotting authority.'},
             {'kind': 'c',
              'text': 'Two separate defaults under 15-A - letting someone else in, and staying on after the '
                      'allotment dies.'}]},
 {'chapter': 6,
  'title': 'Rule 16(1) to 16(3) - speculation, investment and the final word',
  'icon': 'coin',
  'blocks': [{'kind': 'k',
              'text': '16(1) No servant shall speculate in any stock, share or other investment. Proviso - the '
                      'sub-rule does not apply to occasional investments made through stock brokers or other persons '
                      'duly authorised and licensed, or holding a certificate of registration under the relevant '
                      'law.'},
             {'kind': 'n',
              'text': 'Explanation - frequent purchase or sale, or both, of shares, securities or other investments '
                      'is DEEMED to be speculation. The test is frequency, not profit; a loss made often is still '
                      'speculation.'},
             {'kind': 'k',
              'text': '16(2) No servant shall make, or permit any family member or any person acting on his behalf '
                      'to make, any investment which is LIKELY TO EMBARRASS OR INFLUENCE him in the discharge of his '
                      'official duties.'},
             {'kind': 'b',
              'text': 'The rule then says what that means - any purchase of shares out of the quotas reserved for '
                      'Directors of companies or their friends and associates is deemed to be such an investment. '
                      "GID of 18.09.1976 - do not buy out of a director's quota at all."},
             {'kind': 'k',
              'text': '16(3) If any question arises whether a transaction falls under 16(1) or 16(2), the decision '
                      'of the Government is FINAL.'},
             {'kind': 'c',
              'text': '16(2) is a prohibition, not a permission. There is no general licence to invest - you are '
                      'barred from any investment that could sway you, and the Government decides whether it '
                      'could.'}]},
 {'chapter': 6,
  'title': '16(4) lending and borrowing, Rule 17 - insolvency',
  'icon': 'coin',
  'blocks': [{'kind': 'k',
              'text': '16(4)(i) Save in the ordinary course of business with a bank or a public limited company, no '
                      'servant shall - himself, through a family member, or through anyone acting for him - (a) '
                      'lend, borrow or DEPOSIT money as principal or agent, to or from or with any person, firm or '
                      'PRIVATE LIMITED COMPANY within the local limits of his authority, or with whom he is likely '
                      'to have official dealings, or otherwise place himself under a pecuniary obligation to them; '
                      'or (b) lend money to any person at interest, or in any manner whereby a return in money or in '
                      'kind is charged or paid.'},
             {'kind': 'b',
              'text': 'First proviso - a purely temporary loan of a SMALL amount, free of interest, to or from a '
                      'relative or personal friend; a credit account with a bona fide tradesman; and an advance of '
                      'pay to his private employee. Second proviso - nothing in the sub-rule applies to a '
                      'transaction entered into with the previous sanction of the Government.'},
             {'kind': 'n',
              'text': '16(4)(ii) A servant appointed or transferred to a post which would involve him in a breach of '
                      '16(2) or 16(4) shall FORTHWITH report the circumstances to the prescribed authority and then '
                      'act on its orders.'},
             {'kind': 'k',
              'text': '17 A servant shall so manage his private affairs as to avoid habitual indebtedness or '
                      'insolvency. If any legal proceeding is instituted against him for the recovery of a debt, or '
                      'for adjudging him an insolvent, he shall forthwith report the full facts of that proceeding '
                      'to the Government.'},
             {'kind': 'b',
              'text': 'NOTE - the BURDEN OF PROOF is on the servant. To escape the rule he must show that the '
                      'insolvency or indebtedness arose from circumstances he could not have foreseen with ordinary '
                      'diligence or had no control over, and did not proceed from extravagant or dissipated habits.'},
             {'kind': 'c',
              'text': "'Deposit' catches the private-company fixed deposit; 'pecuniary obligation' catches the "
                      'friendly loan with no paper at all.'}]},
 {'chapter': 8,
  'title': 'Rule 18(1) - returns of assets and liabilities',
  'icon': 'doc',
  'fig': {'id': 'TIMELINE', 'type': 'timeline'},
  'blocks': [{'kind': 'k',
              'text': '18(1)(i) On first appointment, within three months - a return of all assets and liabilities '
                      'in the prescribed form:'},
             {'kind': 'b',
              'text': '(a) immovable property inherited, owned, acquired or held on lease or mortgage - in his name, '
                      "a family member's name or any other person's name;"},
             {'kind': 'b',
              'text': '(b) shares, debentures and cash including bank deposits; (c) other movable property; (d) '
                      'debts and other liabilities incurred directly or indirectly.'},
             {'kind': 'n',
              'text': 'Note 1 - Group D is ordinarily exempt. Note 2 - items under Rs 10,000 may be lumped; clothes, '
                      'utensils, crockery, books excluded. Note 3 - no fresh return on another appointment.'},
             {'kind': 'k',
              'text': '18(1)(ii) Group A and Group B - an ANNUAL return of immovable property, in the prescribed '
                      "form, in his name, a family member's name or any other person's name."},
             {'kind': 'n',
              'text': 'The annual return covers immovable property only. Group C and D do not file it unless '
                      'directed.'},
             {'kind': 'b',
              'text': 'The return is a secret document - Rule 11 applies. The Lokpal return is in addition to, not '
                      'in substitution for, the Rule 18 return.'}]},
 {'chapter': 7,
  'title': '18(2) to 18(5), 18-A, and the prescribed authority',
  'icon': 'house',
  'blocks': [{'kind': 'k',
              'text': '18(2) No servant shall, except with the previous KNOWLEDGE of the prescribed authority, '
                      'acquire or dispose of any immovable property by lease, mortgage, purchase, sale, gift or '
                      'otherwise - in his own name or in the name of a family member. Proviso - previous SANCTION, '
                      'not knowledge, if the transaction is with a person having official dealings with him.'},
             {'kind': 'k',
              'text': "18(3) A transaction in movable property, in his name or a family member's, must be REPORTED "
                      "within ONE MONTH if its value exceeds TWO MONTHS' BASIC PAY (G.S.R. 370(E), 09.05.2011). "
                      'Proviso - previous SANCTION again if the other party has official dealings with him.'},
             {'kind': 'n',
              'text': "Explanation I to Rule 18 - 'movable property' includes jewellery; insurance policies whose "
                      "annual premium exceeds two months' basic pay; shares, securities and debentures; all loans "
                      'advanced or taken; motor cars, motor cycles, horses or other conveyance; and refrigerators, '
                      'radios and television sets.'},
             {'kind': 'b',
              'text': '18(4) The Government or the prescribed authority may at any time require a full and complete '
                      'statement of movable or immovable property held by him or on his behalf or by a family member '
                      '- including the means by which, or the source from which, it was acquired. 18(5) Group C and '
                      'D categories may be exempted from the rule EXCEPT sub-rule (4), and only with the concurrence '
                      'of the Cabinet Secretariat (Department of Personnel).'},
             {'kind': 'k',
              'text': '18-A No servant shall, without the previous sanction of the Government, acquire or dispose of '
                      'any immovable property outside India, or enter into any transaction with a foreigner or '
                      'foreign concern for the acquisition or disposal of such property.'},
             {'kind': 'c',
              'text': 'Prescribed authority - the Government for Group A, Head of Department for B, Head of Office '
                      'for C and D; and for a servant on foreign service or deputation, the parent cadre department '
                      'or the Ministry he is borne on.'}]},
 {'chapter': 8,
  'title': 'Rule 19 - vindication, and Rule 20 - outside influence',
  'icon': 'scale',
  'fig': {'id': 'TABLE_VINDICATION', 'type': 'compare'},
  'blocks': [{'kind': 'k',
              'text': '19(1) No servant shall, without the previous sanction of the Government, have recourse to any '
                      'Court or to the press to vindicate an OFFICIAL act which has been the subject of adverse '
                      'criticism or a defamatory attack.'},
             {'kind': 'n',
              'text': 'Proviso - if no sanction is received within THREE MONTHS from the date the Government '
                      'received the request, he may assume permission was granted.'},
             {'kind': 'k',
              'text': '19(2) Nothing in the rule bars vindication of his PRIVATE character or an act done in a '
                      'private capacity - but he must submit a report of that action to the prescribed authority.'},
             {'kind': 'k',
              'text': '20 No servant shall bring, or attempt to bring, any political or other outside influence to '
                      'bear upon any superior authority to further his interests in respect of matters pertaining to '
                      'his service under the Government.'},
             {'kind': 'b',
              'text': 'GIDs - no canvassing for out-of-turn allotment of accommodation through an MP or a '
                      'politician; no notice is to be taken of a service representation submitted by a relative.'},
             {'kind': 'c',
              'text': 'The lawful route is the only route - representation in writing, through the controlling '
                      'officer, on the file.'}]},
 {'chapter': 8,
  'title': 'Rule 21 - marriage, and Rule 22 / 22-A - drinks, drugs, child labour',
  'icon': 'check',
  'fig': {'id': 'FLOW_MARRIAGE', 'type': 'flow'},
  'blocks': [{'kind': 'k',
              'text': '21(1)-(2) Bigamy barred on both sides; the proviso needs the personal law AND other grounds '
                      'AND permission.'},
             {'kind': 'k',
              'text': '21(3) A marriage with a non-Indian national must be intimated FORTHWITH. GID - the bar binds '
                      'a woman servant equally.'},
             {'kind': 'b',
              'text': 'Rule 22 - (a) abide by the local law; (b) not be under such influence on duty; (bb) not '
                      'consume in a public place; (c) not appear in public intoxicated; (d) not use to excess.'},
             {'kind': 'c',
              'text': '22-A - no servant shall employ a child below FOURTEEN years - a conduct rule and a crime at '
                      'once.'}]},
 {'chapter': 8,
  'title': 'Rules 23 to 25 - interpretation, delegation, repeal',
  'icon': 'doc',
  'blocks': [{'kind': 'k',
              'text': '23 Any question on the interpretation of these rules goes to the Government, whose decision '
                      'is final. The same rule carries the relieving power: where a rule causes UNDUE HARDSHIP the '
                      'Central Government may, by order, relax or dispense with it for a just and equitable result.'},
             {'kind': 'k',
              'text': '24 The Government may, by general or special order, direct that any power exercisable by it '
                      'or by a Head of Department be exercised by a specified officer, subject to conditions - '
                      'EXCEPT the powers under Rule 23 and Rule 24 itself.'},
             {'kind': 'n',
              'text': 'So the relaxation power and the power to delegate can never be handed down. Everything else '
                      'can, and often is.'},
             {'kind': 'k',
              'text': '25 Corresponding rules in force before commencement are repealed. First proviso - anything '
                      'done under a repealed rule is deemed done under these rules. Second proviso - the repeal does '
                      'not affect the previous operation of those rules, and a contravention of them is punishable '
                      'as a contravention of these rules.'},
             {'kind': 'c', 'text': 'The rulebook - Rules 1 to 25, with 3-A, 3-B, 3-C, 13-A, 15-A, 18-A and 22-A.'}]},
 {'chapter': 8,
  'title': 'FAQs - gifts, family, media and politics',
  'icon': 'q',
  'blocks': [{'kind': 'q', 'text': 'A contractor of my office sends a Diwali gift. May I keep it?'},
             {'kind': 'b',
              'text': 'Rule 13(1) bars accepting a gift at all; the Explanation takes in free transport, boarding, '
                      'lodging or any pecuniary advantage from a person having official dealings with you. Return it '
                      'through the Toshakhana route and record the return.'},
             {'kind': 'q', 'text': 'My brother abroad sends me a gift. Is that a problem?'},
             {'kind': 'b',
              'text': 'A near relative falls outside the Explanation, so Rule 13 is not attracted - but report it if '
                      'it crosses your group limit under 13(2), and check FEMA and the FCRA rather than the Conduct '
                      'Rules for the foreign exchange question.'},
             {'kind': 'q', 'text': 'My spouse has been offered a job by a firm that supplies my office.'},
             {'kind': 'b',
              'text': 'Intimate the prescribed authority as soon as you become aware, and say whether you have '
                      'official dealings with that firm (4(2)(ii)). You need previous sanction under 4(1); the '
                      'employment may be accepted provisionally only where it cannot await permission.'},
             {'kind': 'q', 'text': 'Can I write a book, or run a YouTube channel?'},
             {'kind': 'b',
              'text': 'A book is possible - 8(2) protects a bona fide publication in the discharge of official '
                      'duties, 8(3) requires the disclaimer, 15(4) governs the fee. A newspaper, periodical or '
                      'electronic media outlet you own or manage needs previous sanction under 8(1).'},
             {'kind': 'q', 'text': 'Can I join a party, campaign, strike or sit on a dharna?'},
             {'kind': 'b',
              'text': 'No - 5(1) bars party membership and political activity, 5(4) bars canvassing and taking part '
                      'in an election, its Explanation bars any electoral symbol, and 7(ii) bars any form of strike, '
                      'coercion or physical duress.'}]},
 {'chapter': 8,
  'title': 'FAQs - property, loans, evidence, information, and the closing',
  'icon': 'house',
  'blocks': [{'kind': 'q', 'text': 'What is the deadline for the property return?'},
             {'kind': 'b',
              'text': 'AIPR as on 31 December, filed by 31 JANUARY, for Group A and Group B; Group A returns public '
                      'by 31 March.'},
             {'kind': 'q', 'text': 'Must I report a car or a flat?'},
             {'kind': 'b',
              'text': "A car above two months' basic pay, within one month (18(3)). A flat needs previous knowledge "
                      '(18(2)), and sanction if the seller deals with your office.'},
             {'kind': 'q', 'text': 'May I lend to a colleague, or depose in a court case?'},
             {'kind': 'b',
              'text': 'Rule 16(4) - no lending, borrowing or depositing with anyone you deal with or who is within '
                      'your local limits, and lending at interest is barred outright; a small, temporary, '
                      'interest-free loan between relatives or friends is saved. Rule 10 - no sanction for a '
                      'judicial or departmental enquiry.'},
             {'kind': 'q', 'text': 'May I forward an office circular on a WhatsApp group?'},
             {'kind': 'b',
              'text': 'Rule 11 - an official document, a part of it, or classified information goes only to a person '
                      'authorised to receive it, directly or indirectly.'},
             {'kind': 'c',
              'text': 'Sanction before the act; intimation within the time; disclaimer on the publication; previous '
                      'knowledge for property; return in by 31 January.'}]},
 {'chapter': 8,
  'title': 'Every time-limit in the rulebook, in one table',
  'icon': 'clock',
  'fig': {'id': 'TABLE_PERIODS', 'type': 'table'},
  'blocks': [{'kind': 'n',
              'text': "Where a rule says 'without previous sanction', a late request is worthless - the GID of "
                      '26.06.1961 says ex post facto sanction is to be severely discouraged.'},
             {'kind': 'c',
              'text': 'And the instrument differs rule by rule - sanction, knowledge, report, intimation, reference. '
                      'The companion sheet sets all seven side by side.'}]},
 {'chapter': 0,
  'title': 'The orders behind this film, and how to use it',
  'icon': 'scale',
  'blocks': [{'kind': 'h', 'text': 'Read with'},
             {'kind': 'b',
              'text': 'CCS (Classification, Control and Appeal) Rules, 1965 - the procedure and the penalties. The '
                      'conduct rule says what you must not do; the CCA Rules say what happens if you do.'},
             {'kind': 'b',
              'text': 'Article 311 of the Constitution, the Lokpal and Lokayuktas Act 2013, the Prevention of '
                      'Corruption Act 1988, and the Sexual Harassment Act 2013 with the POSH Rules.'},
             {'kind': 'h', 'text': 'The amending orders quoted on these boards'},
             {'kind': 'b',
              'text': "G.S.R. 370(E), 09.05.2011 - two months' basic pay for movable property. G.S.R. 149(E), "
                      '04.03.2014 - gift reporting limits, 25,000 / 15,000 / 7,500. G.S.R. 823(E), 19.11.2014 - Rule '
                      '3-C substituted in full. Gift sanction limits stand unamended at 1,500 and 500.'},
             {'kind': 'n',
              'text': 'Rule numbers, sub-rules and provisos are quoted as they stand in the consolidated text; where '
                      'an order has superseded a figure, the order is named on the board.'},
             {'kind': 'c',
              'text': 'This is a teaching film, not a legal opinion. For a live case, read the rule, then the latest '
                      'DoPT order, then ask your vigilance section.'}]}]
