# Lean AI, Round Two: One Ledger, Five Propositions and a Book in Three Registers

**Slow AI Kitchen · Lean AI · a proposal for the author's ruling · 2026-12-01 (KST), evening · [⇥ pending review]**

[Purpose] Take everything built on 1 December 2026 (the augmentation proposal and its rulings, the v0.4.0 reading copy, the Drucker note, the Bartolucci and Vivo reading, the music image, Rush, Navemrya and *Everyman*) and turn it from a collection into an architecture.
[Decisions Made] None in this note. It builds only on rulings already made today.
[Outstanding Items] Five rulings at the end. Nothing here enters the module or the book until ruled; no new source is cited that was not opened today.

## TL;DR

- ⧉ **Lean AI's own backlog is now its biggest risk.** Today produced more material than the plan can accept: about a dozen carry-in items for one author reading one unit a week. That is the overproduction the module warns against. Rope the program to the author's reading rate.
- **One instrument instead of many measures: the Owner's Ledger.** Three columns for one owner and one week: time (Drucker's record), acceptance (accepted against relied-upon) and flow (load, wait, items waiting). Every measure ruled today lands in one of them.
- **Five propositions, each falsifiable.** The book stops being an argument and becomes five claims, each with the result that would count against it and the servant run that tests it.
- **The book in three registers:** *Everyman* for the moral (who answers), the measures for the method, Navemrya and the music for the experience. A contents change follows.
- **The first evidence is already in hand.** The author's own rule-6 log reads 10, 1 and 1 minutes, all accepted at first read. A small acceptance review after a heavy prevention effort is Proposition 4, observed once in one owner.

## 1. The Owner's Ledger

Today's rulings added measures to four places: relied-upon outcome (section 4), the queue and the 0.8 ceiling (section 4), detection and acceptance (section 5), and the release limit (section 6). A reader needs one page, not four sections. Proposal: one ledger per named owner per week, three columns.

| Column | Question | Measures (all already ruled) | Source of the idea |
|---|---|---|---|
| Time | Where did the owner's hours go? | Detection minutes r_d, acceptance minutes r_a, qualified hours O | Drucker, "Know Thy Time" (cleared, p. 25) |
| Acceptance | What did the owner stand behind, and did it hold? | Accepted, refused, escapes found, cost per relied-upon outcome | Feigenbaum; Bartolucci and Vivo |
| Flow | Did work wait for the owner? | Load D / O against 0.8, items waiting, wait in days | Little; Kingman (via Bartolucci and Vivo) |

The ledger is itself a Lean Tiny Servant that needs no model: a script that reads the W16 log and the escape audit and prints the three columns. It belongs in the slate after the house-style check, and it is the strongest single piece of evidence for Chapter 6, Avoidable Inference: the instrument that governs AI use contains no AI.

## 2. Five propositions, each with what would count against it

The module's own bias check asks for the result that would disprove the preferred story. Proposal: state the book's claims as five propositions, each paired with its refutation and its test.

| # | Proposition | What would count against it | Tested by |
|---|---|---|---|
| 1 | The owner's attention is the binding constraint (Simon; Penrose's managerial limit) | A logged Run in which output and accepted outcomes rise together while the owner's hours stay flat and escapes do not rise | Pilot 0; first servant's Run |
| 2 | A load below one is not a safe load; waiting rises before the hours run out | Waits that stay flat as D / O approaches 0.8 | The Ledger's flow column over four weeks |
| 3 | The expensive minute is the one nobody spent: escapes cost more than review | An escape audit that finds escapes cheaper per outcome than the review minutes saved | The escape audit in pilot protocol v0.3.0 |
| 4 | Prevention shrinks detection, never acceptance | A design that lowers r_a without a rise in escapes | Every servant's Run, split by W16 category |
| 5 | Work drawn at the owner's rate beats work pushed at the producer's rate | A pushed period with fewer escapes and shorter waits than a roped one | Pilot 0, alternating weeks |

The author's own log is the first observation on Proposition 4: ten minutes, then one, then one, all accepted at first read, after he described instructing "as carefully as possible". It shows the shape the proposition predicts. It is one owner observing himself, and it is recorded as that.

## 3. The book in three registers

Today's material sorts into three registers, and each does a different job.

- **The moral register: *Everyman*.** Who answers. Everything delegated stays behind; "Except my Good-Deeds that bideth truly" (public domain, read today). It opens the book or its back matter, and it is AOTL five centuries early.
- **The method register: the measures.** The Ledger and the five propositions, with Drucker, Little, Kingman, Feigenbaum, Deming, Goldratt, Penrose and Simon credited at each step.
- **The experience register: music and Navemrya.** One listener, one song at a time; the concert, the jam session, the vinyl side that ends; and the monk-litigator whose staff "registers tension and inscribes consequence."

Proposed contents, keeping every ruled chapter and moving none of today's rulings:

| Part | Chapters | Register |
|---|---|---|
| I. Who Answers | 1 Not Headcount; 2 The Accepted Outcome | Moral, opening on *Everyman* |
| II. The Owner's Ledger | 3 The Stop; 4 The Owner's Hours (music opening); 5 Avoidable Work; 6 Avoidable Inference | Method |
| III. Keeping It Lean | 7 Avoidable Dependency (Syrinx); 8 Kaizen; 9 The Pilot; 10 The Firm We Would Build | Method and theory |
| Back matter | Where this began: Navemrya, July 2025 (twelve posts); the test records | Experience, then evidence |

## 4. Two further uses, briefly

- **Teaching.** The author teaches a graduate class in the coming year. One session fits as built: students keep a one-week Owner's Ledger on their own AI use and test Proposition 4 on themselves. It needs no new material.
- **The Diagnostic.** The Lean AI Diagnostic ruled today becomes "two weeks of the Owner's Ledger for one named owner", which makes it concrete enough to price.

## 5. The rope applied to Lean AI itself (the ⧉)

Today's carry-in now holds: v0.4.0 and its three unread sources, the Drucker credits, the qualifier check (unit 3), Pilot 0, the slate, the Diagnostic, the Chapter 4 opening, Syrinx, the Navemrya appendix, the *Everyman* note and this round. At one unit a week read by one author, that is a quarter of work, and more will arrive. The plan already has the remedy: one unit in progress at a time. Proposal: a visible backlog list in PLAN.md, capped at the next six units, with everything else parked and dated. The owner's reading rate is the drum, and the plan should say so.

## Rulings requested, with recommendations

| # | Question | Recommendation |
|---|---|---|
| 1 | Adopt the Owner's Ledger as the module's single summary instrument, built as a no-model servant | Yes; ledger page in v0.4.0, servant after the house-style check |
| 2 | State the book's claims as the five propositions with their refutations | Yes, in the book's front matter and module section 9 |
| 3 | Reorganize the book's contents into three parts and three registers | Yes, as above; no chapter added or dropped |
| 4 | Add a one-session Ledger exercise to the graduate class | Yes, as a draft for the author's syllabus |
| 5 | Cap the PLAN.md backlog at six units, the rest parked and dated | Yes, in the unit 4 release |

**Final Liability rests with the Human.**
