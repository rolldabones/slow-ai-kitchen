# The Owner's Ledger: A One-Session Exercise

**Slow AI Kitchen · [Lean AI](../lean-ai.md) · a class exercise · 2026-12-16 (KST) · a draft for the author's syllabus, not yet taught**

This is one class session built on [The Owner's Ledger](../lean-ai.md#the-owners-ledger). Each Student keeps a ledger of their own use of AI for one week, and the class sets what they recorded beside one of the module's [five propositions](../lean-ai.md#five-propositions-and-what-would-count-against-each). It was ruled in by the author on 1 December 2026 for the graduate class he teaches in 2027. It adds no doctrine, step, gate, tier, role or rule, and it claims no saving. The figures below are invented.

## Before the session

For one week, each Student records every piece of work they asked an AI system to draft and then used. One row per piece, three columns.

| Column | What to record |
|---|---|
| Time | Minutes spent finding what was wrong with the draft (detection). Minutes spent deciding to put your name to it (acceptance). Record them separately |
| Acceptance | Whether you used it, sent it back or gave up on it. Whether anything wrong was found after you relied on it, and what it cost you to put right |
| Flow | How many drafts were waiting for you when this one arrived, and how long it waited |

The ledgers are the Students' own. They are not collected, and no Student is graded on what a ledger shows. It is a record of one's own time, kept by oneself, in the sense of Drucker's "Know Thy Time".

## The worked example

Start the session with this month. It is invented, and `lean-ai/tools/flow.py` recomputes every figure.

A procurement team writes 240 supplier status notes a month by hand, at 30 minutes a note: 120 hours. A Lean Tiny Servant now drafts the notes, and preparing each one takes 5 minutes. The first count says that 100 hours a month have been removed.

| Line | Hours |
|---|---:|
| Gross hours removed: 240 notes, 25 minutes each | 100 |
| Detection review added: 6 minutes a note | 24 |
| Acceptance added: 2 minutes a note | 8 |
| Exceptions added: one note in ten needs a person, 20 minutes each | 8 |
| Upkeep of the Servant | 4 |
| **Oversight hours added** | 44 |
| **Net capacity** | 56 |

The team has 56 hours of capacity. It does not have 56 hours of cash: no invoice falls until someone decides what those hours now do.

Then ask the class what the table leaves out. Three things, each a line of the ledger.

1. **Escapes.** An audit of a random 48 of the month's notes finds 1 that was accepted and was wrong. Scaled to the 240, that is 5, at 2 hours each to put right with the supplier: 10 hours. Net capacity after escapes is 46.
2. **The owner's hours.** One named owner does the acceptance, resolves the exceptions and keeps the Servant up: 20 hours demanded, against the 22 qualified hours that owner has. The load is 0.91. That is under one and over the planning ceiling of 0.8, so the notes already wait.
3. **Growth.** The notes are now cheap, so the business asks for 360 a month. Review grows with output. The owner is asked for 28 hours and has 22: a load of 1.27 and a governed share of 78.6%.

## In the session

1. Each Student totals the time column of their own week: detection minutes, acceptance minutes and the share of the review that was detection.
2. In pairs, read the two ledgers beside the first half of proposition 4: built-in checks cut detection minutes by a larger share than acceptance minutes. One week has no before and after, so say what record would test it. Did a clearer request, written before the work, lower the detection minutes? Did anything lower the acceptance minutes, and if so, what was given up?
3. Each pair names one check that software could have run before the Student read the draft.
4. Close on the question the module ends with: was avoidable work removed, or was the cost moved to someone less visible?

## What the exercise does not show

One week of one person's own record is self-reported, n = 1 for each Student, and it is no basis for a claim about any workplace. It shows whether the split between detection and acceptance can be recorded at all, and what it feels like to record it.

## Credit

The starting observation, that the hours a tool removes are not the hours a team gets back and that hours got back are capacity and not cash, is made by Nate B. Jones in "You Learned AI. Now the Job Is Changing." (Nate's Newsletter, 1 December 2026), cited in the module as [N1]. The post is paid, and recommended. The example and its figures are this exercise's own. The time record is Peter F. Drucker's, from "Know Thy Time" in *The Effective Executive* (1967), cited in the module as [DR1].

**Final Liability rests with the Human.**
