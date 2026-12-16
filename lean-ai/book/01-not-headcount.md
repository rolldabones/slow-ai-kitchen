# Chapter 1. Not Headcount

**Slow AI, Lean AI · Part I, Who Answers · 16 December 2026 (KST) · WIP (work in progress)**

A founder runs an advisory firm of five people. He has an agent that drafts proposals, and this week it has drafted 36 of them. He has ten hours to oversee them. Reading every draft takes 7 hours 12 minutes, correcting the ones that need it takes 3 and reviewing how the week went takes 1. That is 11 hours 12 minutes against 10.

He appeared as a panda in a LinkedIn post of mine on 18 November 2026. The figures are invented, and they come from the worked example in my paper, *The Boundary and the Limit*. He will be with us for the whole book, because his week is small enough to hold in the head and every question this book asks can be put to it.

The fashionable answer to his problem is to skip the read, send the drafts and call it lean. He does not. A proposal commits the firm, so he reads every one. His trouble is that the reading no longer fits in the week.

This chapter is about the word in the title, because the fashionable answer uses the same word.

## Three things called lean

**A ratio.** In the vocabulary of AI start-ups, lean is now a number: revenue per employee. A public leaderboard of "lean AI native" companies admits firms with revenue above five million dollars, fewer than 50 employees and less than five years of age (the paper, Section 9.2). Some of those firms may be very well run. The ratio cannot tell which, because it says nothing about how much of what the firm directs anyone has read.

**A stopwatch.** Frederick Taylor timed each elementary movement of a job and removed the movements that added nothing. On 10 November 2026 I opened a post with the line "Less Taylor. More Drucker." Drucker's own essay of 1999 on knowledge workers will not let it stand as it is. He says there that announcing that one's method rejects Taylor is close to standard public relations, and he puts just-in-time, continuous improvement and Deming's quality control among the methods built on Taylor's principles. The line needs repair. I had put it better on 24 September. Taylor's discipline, I wrote then, is to "study the work, improve the method and measure performance". Drucker recognized that achievement, and for knowledge work he insisted on a prior question. The slogan dropped the first half. Drucker supplies the repair. Taylor's question was how the work should be done, because in manual work the task is given. In knowledge work the first question is what the task is, and only the person doing the work can answer it. So this book keeps Taylor's tools and changes the order. The question of what the work is for comes first. Then look at the work, time it and take out what nobody needs.

There is a second change, and it is who holds the watch. Taylor timed the worker for the manager. Drucker, in *The Effective Executive*, has executives record their own time in order to manage it. The records in this book are of that kind: the owner times the owner.

**A pair of pillars.** The word was attached to the Toyota Production System, and Toyota's own account of that system rests on two pillars. The first is *jidoka*, which the company translates loosely as "automation with a human touch": when something abnormal happens, the machine stops or a person stops the line. The second is just-in-time: making only what is needed, when it is needed and in the amount needed. The page that says this opens by stating the premise of the whole system as "making work easier for workers". Its stated objective is to eliminate waste and to deliver quickly, at low cost and with high quality.

This is the lean the book means. Neither pillar is a headcount target. Where Toyota's account mentions saving labor, it is the labor of standing beside a machine and watching it. Toyota names *jidoka* first. I take the order to matter, with the power to stop first and economy second. That is my reading and not the company's. The doctrine canon gives **Slow AI** one sentence: "AI that cannot be governed, explained and audited is not deployed; the three tests are conjunctive, and the doctrine is a precondition, not a speed limit." Lean AI is the practice that follows once that precondition is met.

## What the organization is for

If lean were a small payroll, the best organization would be the one with nobody in it. Drucker held the opposite. In his account an organization has one purpose that is its own, which is to make people's strengths productive. It exists so that ordinary people can do things that none of them could do alone.

General Motors is the case he knew best. William Durant founded the company in 1908 with a gift for buying and building, and he lost control of it twice, in 1910 and again in 1920. Alfred Sloan restructured what Durant had put together, and under Sloan it passed Ford in sales. Drucker studied that organization from the inside and published *Concept of the Corporation* in 1946. The gain was in the design: who decides what on which facts, and who answers for it.

AI now rents to one person a good deal of what used to need a department, so the argument has to be made again. I headed a post with it in November 2026: "Execution can now be rented. Answering for it cannot." Later that month I put it in the terms of a character sheet: the models already roll high on intelligence, and "WIS is the one stat on the sheet we cannot rent." Wisdom there means perception, insight and the fortitude to say stop when the run says go.

The founder's five people are not a cost that the agent has yet to remove. They are the places in the firm where work can be accepted.

On 9 December 2026 I posted "V for Verifier." It answered the strongest argument against the people who check AI's work: Andrej Karpathy's, that what can be verified is what AI learns to do fastest. My answer had two parts. Verifiability moves with the work, so someone has to keep deciding what counts as correct before any machine can be rewarded for it. And checking is not accepting. A machine can pass a test; only a person can answer for the result. That second kind of work is what this book counts in the owner's hours, and it is not headcount. The post also named my worry, and it belongs here: verifiers are made by doing the work, and an enterprise whose people stop carrying consequences will run out of people fit to sign.

The next day I posted on the scaffolding that the models now absorb: "The harness is being taken up into the model. That is why the Human has to evolve, too. As a manager." The post ended on the line this chapter keeps: "Delete the micromanagement. Keep the stop."

## What he does instead

He changes the process. As the week stands, its quality depends on inspection at the end: he reads, finds errors and spends three hours on rework. A better brief keeps some of the defects from being made. A check that compares every price with the brief holds a draft back before it reaches him. The drafts that need correction halve. His oversight falls to 9 hours 42 minutes, inside his ten, and he still reads all 36.

"None of this needed fewer people," I wrote in the post of 18 November. "Headcount is what a good design leaves, not what it targets."

That post ended the story a little early. Ten hours that are 97 percent full are not a comfortable week, and Chapter 4 finishes it.

## Against this chapter

Some of the best evidence now available cuts against this book, and it belongs in the first chapter.

He and colleagues studied one software company whose chief technology officer, in June 2025, set the goal of doubling the changes merged per engineer with AI. By April 2026 the number of changes merged per developer had risen to 2.09 times its level in the months before the goal was set; the authors' more careful estimate of what adopting AI did for a given developer is 1.46 times. Human review did not keep up. The load on each reviewer roughly doubled. The share of changes that any person reviewed fell from 89 to 68 percent, the share reviewed in substance fell from 39 to 21 percent and automated review rose to 84 percent. For the median reviewer, reviews with a written comment stayed flat and approvals without one roughly doubled. The share of changes that were reverts did not rise. Their number did, by the authors' estimate about 1.4 times for each developer, against 1.8 times for all changes on the same model.

That is a firm that merged far more while standing behind each item less, with no fall in quality that it could measure. There was a cost, and the authors say where it fell, which was on review. They are careful about what the rest shows. It is one firm, and an unusually favorable one. Adoption was not randomized. They call their quality measures coarse and say that those measures miss defects, incidents and how hard the code will be to maintain. They read the result as evidence against a sudden drop in quality, and they claim no more than that. A reader who wants to argue that the owner's reading is a luxury can start there all the same.

Chen and Stratton, with 655 firms, found something that leans the other way. Twelve months after firms adopted coding agents, the code changes opened had risen 35.7 percent. The issues resolved had risen 13.7 percent, a result the authors describe as short of significance. The time from submission to merge had risen 56.1 percent. More was written, finished work rose by less and what was written waited longer. They found no significant change in bug reports, which belongs on the other side of the scale.

Both studies are about software, where a mistake can often be reverted in an afternoon. I have found no study of the same kind in law, finance or compliance, where it often cannot. That is a gap in the evidence and not an argument for this book.

## For the owner, this week

Write down the name of the person who accepts the output of one AI-assisted workflow. One name, for one workflow. If two people each believe it is the other, or if the answer is a department, stop there. The rest of the book assumes that line has been filled in.

## Where each claim stands

| Claim | Kind | Rests on |
|---|---|---|
| Lean, in its source, rests on two pillars, the power to stop and making only what is needed | Others' account | Toyota's own page |
| The power to stop comes before economy | The author's reading, and doctrine | The paper, Section 9; DOCTRINE.md on Slow AI |
| A small payroll is not evidence that work is governed | Reasoning | The paper, Section 9.2 |
| The task comes before the method, and the owner times the owner | Others' argument, adopted | Drucker 1999 and 1967 |
| What cannot be rented is the person who accepts and answers | Doctrine | **Final Liability**, DOCTRINE.md, section 3 |
| Checking is not accepting: a machine can be rewarded for passing a test, and only a person can answer for the result | The author's argument, against an objection | The author's post of 9 December 2026; Karpathy, "Verifiability" |
| The harness is being taken up into the model, so the Human has to evolve too, as a manager | The author's view | The author's post of 10 December 2026 |
| More output was merged with thinner review and no measured fall in quality, in one software firm, at about twice the load on each reviewer | Others' finding, against the thesis | He et al. |
| When agents write more code, finished work rises less and waits longer | Others' finding, for the thesis. The smaller rise is short of significance | Chen and Stratton |

## Sources

- Toyota Motor Corporation, [Toyota Production System](https://global.toyota/en/company/vision-and-philosophy/production-system/). Read in full in the browser on 8 December 2026.
- Peter F. Drucker, "Knowledge-Worker Productivity: The Biggest Challenge", *California Management Review* 41(2), Winter 1999, 79 to 94 ([publisher's page](https://cmr.berkeley.edu/1999/02/41-2-knowledge-worker-productivity-the-biggest-challenge/)). Read in full on 8 December 2026 in a scanned copy. The publisher's copy is paid: described and not quoted.
- Peter F. Drucker, *The Effective Executive* (1967), chapters 2 and 4; *Concept of the Corporation* (1946). Read at the passages relied on, as the plan's carry-in notes of 1 and 7 December 2026 record. Described, not quoted.
- General Motors and Detroit Historical Society pages on Durant and Sloan. Read on 7 December 2026.
- Hao He and others, [*AI Writes Faster Than Humans Can Review*](https://arxiv.org/abs/2607.01904), arXiv:2607.01904, version 4 of 1 December 2026. Findings (Section IV), discussion and limits read in the browser on 7, 8 and 10 December 2026. The estimates for each type of change are in its Table XI.
- Fiona Chen and James Stratton, [*Artificial Intelligence in the Firm: Bottlenecks in Software Production*](https://fion.ac/jellyfish.pdf), version of 19 November 2026. Abstract, introduction, Sections 4.5 and 5.1 to 5.3 and the conclusion read on 7 December 2026.
- Andrej Karpathy, ["Verifiability"](https://karpathy.bearblog.dev/verifiability/), 17 November 2025 by the page's own timestamp (17:00 UTC; it shows as 18 November in Korea). Read in full in the browser on 9 December 2026. Named as the objection, not relied on for any figure.
- Son-U Michael Paik, LinkedIn posts of 24 September, 3, 10, 18 and 29 November 9 December 2026 ("V for Verifier.", https://www.linkedin.com/feed/update/urn:li:activity:7536409144136937472/) and 10 December 2026 (on the harness, https://www.linkedin.com/feed/update/urn:li:activity:7536691281792712706/), quoted from the text as posted; [*The Boundary and the Limit*](https://github.com/rolldabones/AI-Governance-Academy/blob/main/the-boundary-and-the-limit.md), version 1.4, Sections 8 and 9.

**Final Liability rests with the Human.**
