# Lean AI: Plan and Log

**Slow AI Kitchen · [Lean AI](../lean-ai.md) · the plan for this folder and the log of what has shipped · 2026-12-06 (KST) · WIP (work in progress)**

Lean AI is being developed in the open, one unit a week. This page says what is being built, in what order and under what rules, and it logs each unit as it ships. It is a plan, so it will change, and each change is dated in the log.

## What is being built

| Piece | What it is | Where | State on 6 December 2026 |
|---|---|---|---|
| The module | The operating practice: the cost of one accepted outcome, counted once | [../lean-ai.md](../lean-ai.md) | v0.4.0 (unit 4): escapes and the cost per relied-upon outcome, the owner as a queue with a planning ceiling of 0.8, the Owner's Ledger, review split into detection and acceptance, the release rule, five practice rules and five propositions. v0.3.0 (unit 2): review as the serial fraction of Amdahl's Law; *Organizing Intelligence* distinguished. v0.2.0 (unit 1): the owner's hours, the order of the two pillars and a vendor's usage analytics |
| The book | *Slow AI, Lean AI: The Owner's Acceptance and the Power to Stop* | [book/](book/README.md) | Title, thesis, five propositions and contents in three parts set (unit 4). No chapter drafted |
| The Lean Tiny Servants | Sample workflows for the workplace, each specified, then run and tested | [tiny-servants/](tiny-servants/README.md) | The first, the [qualifier check](tiny-servants/qualifier-check/README.md), Specified (unit 3). None run |
| The pilot protocol and the evidence | The plan for a pilot and the dated record behind the module | [pilot-protocol.md](pilot-protocol.md), [audit-and-validation-report.md](audit-and-validation-report.md) | The protocol at v0.3.0 (unit 4), with the record of an owner's hours and the escape audit; the report and evidence as issued on 15 November 2026. No pilot run |
| The proposals | The proposals of 1 December 2026 and the author's rulings on them | [proposals/](proposals/) | Ruled, and merged in unit 4 as the dated record |
| The Ledger exercise | One class session on the Owner's Ledger | [ledger-exercise.md](ledger-exercise.md) | In draft (unit 4). Not yet taught |
| The theory | *The Boundary and the Limit*, a working paper | [AI-Governance-Academy](https://github.com/rolldabones/AI-Governance-Academy/blob/main/the-boundary-and-the-limit.md) | Version 1.4. On the theory, the paper governs |

## The thesis the work serves

An outcome costs what it takes of its owner's attention, and no more outcomes can be accepted than the owner can stand behind. Two things the owner holds keep AI useful, cost-effective and proper: the definition of done and the power to stop.

In the author's words, from his LinkedIn posts of November 2026: "That is Lean AI: the power to intervene, improved by AI and not overwhelmed by it. AI should take busywork away from the Human, not manufacture more of it to check." And: "Lean AI is not about headcount. It is about a better process." The thesis sentence puts those lines in terms that can be counted.

The module and the paper are one calculation seen from two sides. The module counts the cost of an accepted outcome: model and tool charges, the effort of producing the work and the effort of overseeing it, divided by the outcomes accepted. The paper counts the oversight that an owner's workflows demand and sets it beside the hours that owner can give. The oversight effort in the first is the demand in the second, priced. The same minutes sit in both.

This is a hypothesis. The only figures behind it so far are the invented ones in the module's illustration and in the paper's worked example. Each Lean Tiny Servant reports what share of its cost per accepted outcome was oversight, so that its runs can count against the claim as well as for it.

## The rules of the work

1. **One unit a week, on Wednesdays, 21:00 to 22:00** (Korea Standard Time, KST), from 9 December 2026, a session of one hour; on Sundays from 29 November to 6 December 2026, and on Wednesdays before that. A unit is one chapter, one stage of one Servant or one revision of the module.
2. **One unit in progress at a time.** A unit that is not finished carries to the next week, and nothing new starts until it ships.
3. **The author reads every unit before it ships.** A unit he has not read does not ship. A skipped week is skipped, not doubled.
4. **Nothing here claims a saving.** A savings claim needs a pilot run under the [pilot protocol](pilot-protocol.md) and reported whatever its result.
5. **Every Servant is tested, and its test record is kept,** failures included. The records are the book's appendices.
6. **The author keeps a log of his own oversight:** the minutes he spends reading, correcting and approving each unit, and whether he accepted it at the first read. It is published in this folder from unit 1 as self-administered evidence from one owner, and as nothing more.
7. **A case drawn from Client work appears only with the Client's written consent,** anonymized and as derived figures. No Client data is kept in this repository.
8. **Twelve sessions make a cycle,** and the twelfth is a review of the plan against the log.

Lean AI adds no doctrine, step, gate, tier, role or rule to the Kitchen. The [doctrine canon](https://github.com/rolldabones/rolldabones/blob/main/DOCTRINE.md) governs.

## Cycle 1

| Unit | Session (KST) | Work | State |
|---|---|---|---|
| 1 | Wednesday 25 November 2026 | Module v0.2.0: oversight load per owner and the governed share; the order of the two pillars; the pilot protocol's record of an owner's hours | Shipped |
| 2 | Sunday 29 November 2026 | Module v0.3.0: review as the serial fraction of Amdahl's Law; *Organizing Intelligence* distinguished and read through Quinn and Drucker | Shipped |
| 3 | Friday 4 December 2026 | The first Servant, the qualifier check, Specified | Shipped |
| 4 | Sunday 6 December 2026 | Module v0.4.0, the proposals of 1 December 2026 merged and the backlog capped | Shipped |

On 29 November 2026 the session moved to Sundays and unit 2 became a module revision. On 1 December 2026 the author ruled that module v0.4.0 ships as unit 4, so Chapter 1 moved to unit 5 and every later unit moved with it. On 5 December 2026 the session moved to Wednesdays and to one hour.

## The backlog

From the unit 4 release the backlog holds at most six units (the author's ruling of 1 December 2026). The author's reading is the drum: one unit a week, read by one person. Everything else is parked below with its date, and an idea raised in a session goes to the parked list, not into the unit.

| Unit | Session (KST) | Work | Carried in, already ruled |
|---|---|---|---|
| 5 | Wednesday 23 December 2026 | Chapter 1, Not Headcount | The author's two Drucker posts and the owner's own stopwatch ([the Drucker note](proposals/2026-12-01-lean-ai-drucker.md)); the third comment on his post of 29 November 2026 |
| 6 | Wednesday 30 December 2026 | The first Servant, the qualifier check, Run | The split of review into detection and acceptance, measured; "level the release, consolidate the review" as the rule under test; cases 1, 7, 9 and 12 re-read cold |
| 7 | Wednesday 6 January 2027 | Chapter 2, The Accepted Outcome | Drucker's essay of 1999, to be read in full first; escapes and the relied-upon outcome |
| 8 | Wednesday 13 January 2027 | Chapter 3, The Stop | Choudary's article, with the rewritten fourth distinction (ruled 6 December 2026); Mostaque's *Common Wealth* (ruled 2 December 2026); the staff and the hand; rolled throughput yield; the second comment on the post of 29 November 2026 |
| 9 | Wednesday 20 January 2027 | The second Servant, the house-style check, Specified | None |
| 10 | Wednesday 27 January 2027 | Chapter 4, The Owner's Hours | [The opening image](proposals/2026-12-01-chapter-4-music-image.md) and Simon's epigraph; "Know Thy Time"; one sentence on Jones's example in the wording approved on 6 December 2026, then an invented example of Lean AI's own |

Two sessions of cycle 1 follow the backlog. The session of 3 February 2027 is filled from the parked list when the backlog has room. The session of 10 February 2027 is the review of rule 8.

The order is a default. The author chooses each next unit when the last one ships.

## Parked

| Parked | From | Dated |
|---|---|---|
| The second Servant, Run | The cycle table of 29 November 2026 | 6 December 2026 |
| Chapter 5, Avoidable Work, with Drucker's purposeful abandonment and his article of 1963 | The cycle table; the Drucker note | 6 December 2026 |
| The pointer check and the Owner's Ledger as Servants | The slate | 1 December 2026 |
| Pilot 0: the author's own publishing line, logged over four session posts with the checks on alternate posts; n = 1 stated in every record. Ruled for four Sundays from 13 December 2026, before the session moved to Wednesdays; its start is the author's to set | Ruling 8 on the augmentation proposal | 1 December 2026 |
| The Lean AI Diagnostic, as a draft offering with no public pricing | Ruling 9 on the augmentation proposal | 1 December 2026 |
| Penrose as the precedent, in the paper and in Chapter 10. The book itself is to be read first | Ruling 6 on the augmentation proposal | 1 December 2026 |
| Navemrya: the staff as the emblem of the Servant card; one line opening each of Chapters 3, 4, 5 and 10; the twelve posts as the book's back matter, with the note on *Everyman* | The Chapter 4 note | 1 December 2026 |
| First-pass yield per step on the Servant ledger | The augmentation proposal, A5 | 1 December 2026 |
| Who watches the watchers: the three layers, for Chapter 9 | The round-two addendum | 1 December 2026 |
| A Rush reference for Chapter 7, at most one. A candidate, not ruled | The Chapter 4 note | 1 December 2026 |
| Pointers to the module's Five practice rules from `grc-workbook`, the Final Liability book and `DOCTRINE.md` | The unit 3 gate | 4 December 2026 |
| Expected answers written before the run, and cases held back for the retest: a convergence with the Servant method, credited to Nate B. Jones's post of 1 December 2026 | The author's ruling on the Jones note | 6 December 2026 |
| The machine-heart parable (*Zhuangzi*, chapter 12, in James Legge's translation of 1891) as the opening image of Chapter 5, told with Confucius's rejoinder: take the lever, keep the heart. Both renderings of 機心 are to be given, Legge's "a scheming mind" and the literal "machine heart", with the publisher's page linked | The author's ruling on the machine-heart note | 6 December 2026 |
| A line reported of Liu Yongmou, on people being made machine-like, known here only from the public preview of a paid essay: held until his own text is found and opened | The author's ruling on the machine-heart note | 6 December 2026 |
| A point reported of Zhao Tingyang, that benefits numb where harms provoke resistance, for Chapter 3 and known here only at second hand: parked until his own text is opened. Nothing is attributed to him before then | The author's ruling on the machine-heart note | 6 December 2026 |

## Log

| Date (KST) | Unit | Shipped in |
|---|---|---|
| 19 November 2026 | Foundation: this plan, the folder index, the book's front matter and contents, the Lean Tiny Servant card and stages | slow-ai-kitchen v3.8.0 |
| 25 November 2026 | Unit 1: module v0.2.0 (the owner's hours: oversight load per owner and the governed share; the order of the two pillars; reading a vendor's usage analytics) and pilot protocol v0.2.0 (the record of an owner's hours). Source carried in: the author's LinkedIn post and first comment on Claude Enterprise smart reports, 21 November 2026 | slow-ai-kitchen v3.9.0 |
| 29 November 2026 | Unit 2, the first Lean Sunday: module v0.3.0 (review as the serial fraction of Amdahl's Law, with illustrative figures recomputed by `tools/amdahl.py`; *Organizing Intelligence*, Imas, Koh and Legg, arXiv:2611.05417v1, cited to be distinguished and read through *The Core and the Capability*). Sources carried in: the author's rulings of 26 to 28 November 2026 and his LinkedIn post "The Rise and Fall of the Middle Manager." and its four comments, 29 November 2026; the fourth comment (*Modern Times* and *Brazil*) is used in the module, and the second (an instruction planted in a web page, which the model read as data and declined) and the third (WIS, the one stat that cannot be rented) are carried for Chapter 3, The Stop and Chapter 1, Not Headcount. The plan moves to Sundays | slow-ai-kitchen v3.10.0; AOTL in the text, v3.10.1 |
| 4 December 2026 | Unit 3: the first Lean Tiny Servant, the [qualifier check](tiny-servants/qualifier-check/README.md), Specified: the card, twelve synthetic cases and the author's blind hand pass on them (6 of 10 dropped or changed qualifiers caught, no false alarms, 4 minutes; n = 1). The Servants page takes the slate ruled on 1 December 2026 (qualifier check, house-style check, pointer check, Owner's Ledger) and names the oversight share on card line 15. Shipped on Friday 4 December 2026, not at the Sunday session, by the author's ruling of that day; the gate, the hand pass and the read were done the same evening. Sources carried in and ruled at the gate: Rebecca Hinds and the Work AI Index 2026 (the worked example on the card), compounding error from *The Little Book of Agent Engineering* (the detector's definition of done) and five practice lines from the author's Agent Engineering lesson (three frame this build; their home is the module, unit 4) | slow-ai-kitchen v3.11.0 |
| 6 December 2026 | Unit 4: module v0.4.0 (escapes and the cost per relied-upon outcome; the owner as a queue, with a planning ceiling of 0.8; the Owner's Ledger; review split into detection and acceptance; drawing work at the owner's rate; five practice rules; five propositions, each with what would count against it), pilot protocol v0.3.0 (the escape audit), the book's contents in three parts with the propositions in its front matter, a one-session [Ledger exercise](ledger-exercise.md) in draft, and the [proposals](proposals/) of 1 December 2026 merged as the dated record. The backlog is capped at six units from this release. Shipped on Sunday 6 December 2026, not at the Wednesday session of 16 December 2026, by the author's ruling of that day, a departure from rule 1; the gate restated rulings already made, and the read was done the same day. Rulings carried in: the author's of 1 December 2026 on the augmentation, Drucker and round-two proposals; of 4 December 2026 on the five practice lines; and of 6 December 2026 on three notes. On those three: [G1] re-anchored to Goldratt (2009) with his stated limit carried; the cap on items awaiting review kept and credited as the inventory form; [D1] carries "on a mass basis" and rests on the Deming Institute's page, dated 1986 with the 1982 note; `validate.py` unchanged; Choudary's "The 'Human-in-the-Loop' Fallacy" (*Harvard Business Review*, 2 November 2026) cited to be distinguished; Nate B. Jones's "You Learned AI. Now the Job Is Changing." (1 December 2026) cited as paid and recommended, with none of its figures. Paid sources are described and not quoted (the author's instruction of 6 December 2026) | slow-ai-kitchen v3.13.0 |

## The author's oversight log

Rule 6: the author's own minutes on each unit, reading, correcting and approving, and whether he accepted it at the first read. Self-administered evidence from one owner, and nothing more.

| Date (KST) | Unit | Reading | Correcting | Approving | Accepted at first read |
|---|---|---:|---:|---:|---|
| 25 November 2026 | Unit 1, module v0.2.0 | 30, reading and approving together | 0 | in the 30 | Yes, after working through it with a second AI model (Astra 6.2) |
| 29 November 2026 | Unit 2, module v0.3.0 | 10, reading and approving together | 0 | in the 10 | Yes |
| 4 December 2026 | Unit 3, the qualifier check, Specified | 5, reading and approving together | 0 | in the 5 | Yes |
| 1 December 2026 | Unit 4, the reading copy of module v0.4.0, first pass | 10, reading and approving together | 0 | in the 10 | Yes |
| 1 December 2026 | Unit 4, the reading copy, second and third passes | 1, reading and approving together | 0 | in the 1 | Yes |
| 6 December 2026 | Unit 4 as built: the module, the pilot protocol, the book page, the exercise and this plan | 10, reading and approving together | 0 | in the 10 | Yes |

**Final Liability rests with the Human.**
