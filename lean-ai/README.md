# Lean AI: Plan, Book, Tiny Servants and Evidence

**Slow AI Kitchen · the working folder of [Lean AI](../lean-ai.md) · v0.7.1 · 2027-01-02 (KST) · closed to additions**

The module is [../lean-ai.md](../lean-ai.md). This folder holds what stands behind it and what was built from it: the plan, a finished book, a sample workflow of the kind called a Lean Tiny Servant, the protocol for a pilot and the record of the checks that have been run. The program closed on 24 December 2026. An error of fact is corrected if one is found, and nothing is added, with the two exceptions named below. The report, its evidence and its three tools were issued with the module's v0.1.0 on 15 November 2026 (KST) and are unchanged; the report keeps v0.1.0 as the dated record of that day. At v0.2.0, 25 November 2026 (KST), the module and the pilot protocol gain the owner's hours, and `tools/oversight.py` recomputes the module's invented figures for them. At v0.3.0, 29 November 2026 (KST), the module gains review as the serial fraction of Amdahl's Law and a distinction of *Organizing Intelligence*, and `tools/amdahl.py` recomputes its illustrative figures. At v0.4.0, 6 December 2026 (KST), the module gains escapes and the cost per relied-upon outcome, the owner as a queue, the Owner's Ledger, review split into detection and acceptance and five propositions; the pilot protocol gains the escape audit; and `tools/flow.py` recomputes the new figures. At v0.5.0, 16 December 2026 (KST), the five propositions are restated, the escape formula is corrected, the book gains its first page and Chapters 1 to 4, a pace protocol is published for others to run and `tools/week.py` recomputes the book's worked example. At v0.5.1, 21 December 2026 (KST), the module credits OpenAI's earlier use of the cost per accepted outcome. At v0.5.2, 23 December 2026 (KST), its Sources point to the Navemrya stories in the book's back matter. At v0.5.3, 24 December 2026 (KST), the book is finished, and the module and the pilot protocol count a defect in released work as an escape. At v0.6.0, 27 December 2026 (KST), as an exception to the closing, the module follows DOCTRINE.md v1.3.0: how much care is due, what an accepted risk does not cover and practice rule 4 for a bounded class of acts. At v0.6.1, 28 December 2026 (KST), the module, the pilot protocol and Chapter 4 of the book are corrected to agree with it. At v0.6.2, the same day, small slips are corrected. At v0.7.0, 30 December 2026 (KST), as a second exception, the module, the pilot protocol and Chapters 3 and 4 of the book follow section 4.1 of DOCTRINE.md v1.4.0: what the review caught, a comparison in shadow before review is reduced and the hours that keep an owner able to judge. At v0.7.1, 2 January 2027 (KST), the module and the pilot protocol say that no pilot result is published here.

| File | What it holds | Read it when |
|---|---|---|
| [PLAN.md](PLAN.md) | What was built, in what order and under what rules, with the log of what shipped | You want to know how the work was done and when it stopped |
| [book/](book/README.md) | *Slow AI, Lean AI: The Owner's Acceptance and the Power to Stop*, the finished book: its first page, its thesis, its contents, its ten chapters and its back matter | You want the argument at length |
| [book/11-where-this-began.md](book/11-where-this-began.md) | *Where This Began*, the author's twelve short stories on Navemrya, posted on LinkedIn from 12 to 23 July 2025 and printed in the book's back matter as posted. Fiction | You want the stories where several of the book's questions were first asked |
| [tiny-servants/](tiny-servants/README.md) | The Lean Tiny Servants: what one is, the card each carries, the two stages each passes and the one Servant specified, which has not been run | You want a small workflow that you can read, run and check |
| [pilot-protocol.md](pilot-protocol.md) | A ready-to-complete extension of W15 to W17: charter, three candidate workflow families, data model, the record of an owner's hours, the escape audit, execution steps and twelve adversarial cases | You have one authorized workflow and want to test whether a Lean change saves anything |
| [pace-protocol.md](pace-protocol.md) | A small experiment on reviewing faster than one's own pace, designed for someone else to run. Nobody has run it | You think the thesis is wrong and want to show it |
| [ledger-exercise.md](ledger-exercise.md) | A one-session class exercise on the Owner's Ledger, in draft, with a second invented example | You teach, or want to try the ledger on your own week |
| [proposals/](proposals/) | The proposals of 1 December 2026 and the author's rulings on them, kept as written on that day. They are the dated record of how v0.4.0 was decided. Where a proposal and the module differ, the module governs; sources a proposal marks as unread were cleared or dropped as the module's own source lines say | You want to know why the module changed |
| [audit-and-validation-report.md](audit-and-validation-report.md) | What was checked on 15 November 2026 (KST), what was found and what was not done | You want to know what the module's evidence does and does not establish |
| [evidence/](evidence/) | The derived records: the captured inventory of 1,658 files in 22 repositories, the per-file and per-link results, the token records of six published runs and the results of the twenty checks; from v0.2.0 also the invented figures of the module's owner's hours, from v0.3.0 its illustrative Amdahl figures and from v0.4.0 the figures of escapes, the queue, the ledger and the release rule, with those of what the review caught from v0.7.0 | You want to check a figure in the module or the report |
| [tools/](tools/) | `audit.py`, `validate.py` and `repository_checks.py`; from v0.2.0, `oversight.py`; from v0.3.0, `amdahl.py`; from v0.4.0, `flow.py`; from v0.5.0, `week.py` | You want to rerun the checks |

The theory behind the module is in the working paper [*The Boundary and the Limit: Effectiveness, Lean AI and the Theory of the Governed Firm*](https://github.com/rolldabones/AI-Governance-Academy/blob/main/the-boundary-and-the-limit.md), which stays in AI-Governance-Academy. On the theory, the paper governs.

## What the evidence is

A dated record. It describes the account's public repositories as captured on 15 November 2026 (KST), each at the commit named in [evidence/snapshot.json](evidence/snapshot.json). It is not regenerated when a repository changes, and the module's section 9 cites it as of that date.

It establishes that the Kitchen's measurement instruments exist and reconcile, that the published run records are internally consistent and that the worked examples compute. It does not establish that Lean AI saves an enterprise anything. That needs the pilot.

## Rerunning the checks

The scripts need Python 3 and its standard library. They make no network request and no model call. `repository_checks.py` also needs the `jsonschema` package, for the GRCnext™ fixture check.

The captured files are not republished here, because they are the account's own repositories. Place each of the 22 repositories at the commit named in `evidence/snapshot.json` under one directory, each in a folder of its own name, and run:

```
LEAN_AI_SOURCES=/path/to/that/directory python3 lean-ai/tools/audit.py
LEAN_AI_SOURCES=/path/to/that/directory python3 lean-ai/tools/validate.py
LEAN_AI_SOURCES=/path/to/that/directory python3 lean-ai/tools/repository_checks.py
```

Each script rewrites its derived files under `evidence/`. `oversight.py` needs no captured sources: `python3 lean-ai/tools/oversight.py` recomputes the invented figures of the module's owner's hours, checks each against the module and rewrites `evidence/oversight-illustration.json`; `python3 lean-ai/tools/amdahl.py` does the same for the Amdahl figures and `evidence/amdahl-illustration.json`, and `python3 lean-ai/tools/flow.py` for the v0.4.0 figures, the exercise's example and `evidence/flow-illustration.json`. `python3 lean-ai/tools/week.py lean-ai/book` recomputes the book's worked example and checks the chapters; it writes nothing. Against the captured commits the files come back byte for byte, except that `repository-checks.json` and the five logs carry the release-check output of the day. Against later commits the hash and link results differ, which is the scan reporting the change.

## Limits

The structural scan covers every captured file for the checks it names: integrity, decoding, JSON and Python syntax and explicit inline Markdown links. It does not check fragment anchors, reference-style links or external sites, and it is not a review of substance. The account's own guards and its weekly sweep remain the maintenance controls; this scan does not replace them.

Model identifiers in the historical records name what those runs used. They say nothing about what is available or what it costs today.

**Final Liability rests with the Human.**
