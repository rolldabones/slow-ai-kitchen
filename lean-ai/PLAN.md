# Lean AI: Plan and Log

**Slow AI Kitchen · [Lean AI](../lean-ai.md) · the plan for this folder and the log of what has shipped · 2026-12-06 (KST) · WIP (work in progress)**

Lean AI is being developed in the open, one unit a week. This page says what is being built, in what order and under what rules, and it logs each unit as it ships. It is a plan, so it will change, and each change is dated in the log.

## What is being built

| Piece | What it is | Where | State on 4 December 2026 |
|---|---|---|---|
| The module | The operating practice: the cost of one accepted outcome, counted once | [../lean-ai.md](../lean-ai.md) | v0.3.0 (unit 2): review as the serial fraction of Amdahl's Law; *Organizing Intelligence* distinguished. v0.2.0 (unit 1): the owner's hours, the order of the two pillars and a vendor's usage analytics |
| The book | *Slow AI, Lean AI: The Owner's Acceptance and the Power to Stop* | [book/](book/README.md) | Title, thesis and contents set. No chapter drafted |
| The Lean Tiny Servants | Sample workflows for the workplace, each specified, then run and tested | [tiny-servants/](tiny-servants/README.md) | The first, the [qualifier check](tiny-servants/qualifier-check/README.md), Specified (unit 3). None run |
| The pilot protocol and the evidence | The plan for a pilot and the dated record behind the module | [pilot-protocol.md](pilot-protocol.md), [audit-and-validation-report.md](audit-and-validation-report.md) | The protocol at v0.2.0 (unit 1), with the record of an owner's hours; the report and evidence as issued on 15 November 2026. No pilot run |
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

| Unit | Session (KST) | Work |
|---|---|---|
| 1 | Wednesday 25 November 2026 | Module v0.2.0: oversight load per owner and the governed share; the order of the two pillars; the pilot protocol's record of an owner's hours |
| 2 | Sunday 29 November 2026 | Module v0.3.0: review as the serial fraction of Amdahl's Law; *Organizing Intelligence* distinguished and read through Quinn and Drucker |
| 3 | 6 December 2026 | The first Servant, Specified, built as an installed app |
| 4 | 13 December 2026 | Chapter 1, Not Headcount |
| 5 | 20 December 2026 | The first Servant, Run |
| 6 | 27 December 2026 | Chapter 2, The Accepted Outcome |
| 7 | 3 January 2027 | Chapter 3, The Stop |
| 8 | 10 January 2027 | The second Servant, Specified |
| 9 | 17 January 2027 | Chapter 4, The Owner's Hours |
| 10 | 24 January 2027 | The second Servant, Run |
| 11 | 31 January 2027 | Chapter 5, Avoidable Work |
| 12 | 7 February 2027 | Review of cycle 1 |

On 29 November 2026 the session moved to Sundays and unit 2 became a module revision, so every later unit moved by one, and the third Servant, Specified, moves to cycle 2.

The order is a default. The author chooses each next unit when the last one ships.

## Log

| Date (KST) | Unit | Shipped in |
|---|---|---|
| 19 November 2026 | Foundation: this plan, the folder index, the book's front matter and contents, the Lean Tiny Servant card and stages | slow-ai-kitchen v3.8.0 |
| 25 November 2026 | Unit 1: module v0.2.0 (the owner's hours: oversight load per owner and the governed share; the order of the two pillars; reading a vendor's usage analytics) and pilot protocol v0.2.0 (the record of an owner's hours). Source carried in: the author's LinkedIn post and first comment on Claude Enterprise smart reports, 21 November 2026 | slow-ai-kitchen v3.9.0 |
| 29 November 2026 | Unit 2, the first Lean Sunday: module v0.3.0 (review as the serial fraction of Amdahl's Law, with illustrative figures recomputed by `tools/amdahl.py`; *Organizing Intelligence*, Imas, Koh and Legg, arXiv:2611.05417v1, cited to be distinguished and read through *The Core and the Capability*). Sources carried in: the author's rulings of 26 to 28 November 2026 and his LinkedIn post "The Rise and Fall of the Middle Manager." and its four comments, 29 November 2026; the fourth comment (*Modern Times* and *Brazil*) is used in the module, and the second (an instruction planted in a web page, which the model read as data and declined) and the third (WIS, the one stat that cannot be rented) are carried for Chapter 3, The Stop and Chapter 1, Not Headcount. The plan moves to Sundays | slow-ai-kitchen v3.10.0; AOTL in the text, v3.10.1 |
| 4 December 2026 | Unit 3: the first Lean Tiny Servant, the [qualifier check](tiny-servants/qualifier-check/README.md), Specified: the card, twelve synthetic cases and the author's blind hand pass on them (6 of 10 dropped or changed qualifiers caught, no false alarms, 4 minutes; n = 1). The Servants page takes the slate ruled on 1 December 2026 (qualifier check, house-style check, pointer check, Owner's Ledger) and names the oversight share on card line 15. Shipped on Friday 4 December 2026, not at the Sunday session, by the author's ruling of that day; the gate, the hand pass and the read were done the same evening. Sources carried in and ruled at the gate: Rebecca Hinds and the Work AI Index 2026 (the worked example on the card), compounding error from *The Little Book of Agent Engineering* (the detector's definition of done) and five practice lines from the author's Agent Engineering lesson (three frame this build; their home is the module, unit 4) | slow-ai-kitchen v3.11.0 |

## The author's oversight log

Rule 6: the author's own minutes on each unit, reading, correcting and approving, and whether he accepted it at the first read. Self-administered evidence from one owner, and nothing more.

| Date (KST) | Unit | Reading | Correcting | Approving | Accepted at first read |
|---|---|---:|---:|---:|---|
| 25 November 2026 | Unit 1, module v0.2.0 | 30, reading and approving together | 0 | in the 30 | Yes, after working through it with a second AI model (Astra 6.2) |
| 29 November 2026 | Unit 2, module v0.3.0 | 10, reading and approving together | 0 | in the 10 | Yes |
| 4 December 2026 | Unit 3, the qualifier check, Specified | 5, reading and approving together | 0 | in the 5 | Yes |

**Final Liability rests with the Human.**
