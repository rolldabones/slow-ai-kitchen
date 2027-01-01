# Chapter 9. The Pilot

**Slow AI, Lean AI · Part III, Keeping It Lean · 24 December 2026 (KST)**

In December 2026, the day after this project published five propositions, a review pointed out that a successful pilot could be read as refuting the book. The result that was supposed to count against the first proposition was also the result that a good tool would produce. I asked whether that was not the core of the scientific method. It is, and the two days that followed were uncomfortable.

The question that came out of it is the one this chapter leaves with the reader. What would a result have to look like for us to say that we were wrong, and could the theory have produced it too?

## Five claims and how each was wrong at first

Every proposition below has been reworded, and every first wording had the same kind of fault. The result meant to count against it was one that the theory itself predicts, or one that could not be reached.

| # | The claim now | What was wrong with the first wording | What would count against it |
|---|---|---|---|
| 1 | Once the owner's review is full, more cannot be accepted by reading each item less without more escapes | A good tool would have produced the refuting result, and so would an owner who began with spare hours | From a start at which the owner is already full, production alone is added, with the hours and the written review design unchanged. The owner gives each item fewer minutes, more is accepted and an audit scaled to the whole finds no rise in escapes |
| 2 | With drafts released as they are made, the wait for the owner grows well before the owner's hours are full | A limit on waiting drafts, which this book recommends, would have kept the waits flat and refuted it | With no limit on waiting drafts, no leveling of their release and the minutes per item unchanged, waits stay flat as the load climbs from 0.5 to 0.8 |
| 3 | Review that is skipped because the owner is full costs more in extra escapes than the minutes it saved | It said that escapes always cost more than review, which the book's own advice to review light work lightly contradicts | At a tier and a price list fixed before the audit, items that got less review than the design asked for are compared with similar items that got all of it, and the extra escapes cost less than the minutes saved |
| 4 | Built-in checks cut detection minutes by a larger share than acceptance minutes, and acceptance has a floor below which escapes rise | Any counterexample could be explained away as removing the owner | Acceptance minutes fall by as large a share as detection minutes, or fall below a floor that the owner named beforehand, with no rise in escapes |
| 5 | At the same demand, drawing drafts at the owner's rate leaves no fewer accepted outcomes standing after an audit than pushing them | It counted a shorter line in front of the owner as a result, and a limit shortens that line by definition | Over alternating periods of equal demand, the pushed periods leave more: accepted outcomes less those in which an audit scaled to the whole finds an escape |

I got these wrong several times, and how I got them wrong is the useful part. On 6 December 2026 I read all five and accepted them. Within two days, reviews had found the same fault in every one. I mended them and gave the whole draft to a model from another maker, with orders to attack it. It found that one of the mended ones was still wrong. Two days later, two more readings and a second attack found the old fault four more times, and one test that arithmetic made impossible to fail. The table shows where the wording stands now. The plan keeps every earlier version, with its date and the reason it went.

What I take from this is simple. I was the owner, I read the claims and I signed. Five faults went past me in one sitting. Before you accept a test, ask what you would expect to see if you were wrong.

Parts of these claims are not claims about the world at all. That a full owner with fixed minutes can accept only so many items is arithmetic. That waits grow as a queue fills is mathematics, under assumptions. I keep those parts visible so that nobody, the author included, can win a point about the world with a point about numbers.

Two things to know before you use the table. "No rise" in escapes means no rise in the rate, within a margin and an audit size that you write down before you count.

The other is a problem with Proposition 4 that I have not solved, and it is the most serious objection I have left standing. I count reading and correcting as detection, and the final approval as acceptance. But an owner may decide while still reading. The clock then counts some of the deciding as reading, and a quick approval at the end proves nothing about a floor. I have no way to separate the two by the clock. If you use the split, write it down first and keep it the same before and after. Even then, Proposition 4 can lose only as far as the floor that an owner named. That there is a floor somewhere is a hypothesis no single result can end.

The five come down to two questions. Does reading each item less let through more than it saves? Propositions 1, 3 and 4 share that one. Does pacing the work to the owner do better than pushing it? Propositions 2 and 5 share that one.

Suppose the first answer goes against me. The arithmetic and the doctrine still stand. An owner could read less, and it would still have to be somebody's decision, made beforehand and audited afterwards. What would go is the claim that the reading cannot be thinned without letting more through. The owner's hours would still run out, only much later.

## What the evidence says so far

Two studies of software bear on this, and one trial from medicine. The first is where Proposition 1 starts: review fills up before production does. When agents write more code, changes wait longer for review, and finished work rises by less than written work, and that smaller rise is short of significance (Chen and Stratton).

The second is the nearest thing I know in software to a result against it. One firm merged far more while its people reviewed and commented on a smaller share of the changes, and the share that were reverts did not rise (He and others). It does not settle the matter, because the measure was coarse and a mistake in software can often be reverted in an afternoon. The firm also moved much of its review to machines, so strictly it misses the condition in the table. I do not rest on that. If I could call every thinning of review a change of design, the proposition could not lose.

The strongest evidence I know from outside software is a trial in breast screening. It cuts against anyone who says that less reading must mean more misses, and this book comes close to saying so. In Sweden about 106,000 women were assigned at random to two groups. In one, every mammogram was read twice, as usual. In the other, software scored each one first and most were read once. The reading fell by 44.3 percent, counted when 80,000 women had enrolled. Cancers that turned up later, after a clear screening, did not rise: 1.55 in 1,000 women with the software against 1.76 without it (Lång and others; Gommers and others).

The software also marked suspicious places for the radiologists, so this is not a test of reading less and changing nothing else. The reading was redesigned. Somebody decided that beforehand, and somebody went back for two years to count what had been missed. That is how this book says a cut should be made. It also shows that a good deal of reading can go.

A fourth piece of evidence is in Chapter 4 and bears on Proposition 4 only. In one supplier's test of its own product, people approving an agent's commands stopped a planted dangerous one less often as a session went on. It is about software too, it counts prompts and not minutes and it shows detection falling without showing a floor.

None of the four measured a named owner's hours beside the work that owner accepted. The Swedish trial comes nearest, because it counted the readings. I have found none that did, in any field. Such a study would do more for this question than anything in this book.

## A test someone else could run

I will not be running it. I think things through, and I observe, and I label what I observe as experience. I am one person with a thesis and a practice that benefits from it, which is a poor place from which to test either. Testing it on my Students would not be fair to them. Testing it on one Client's workflow could not come out against me: to show that escapes did not rise by five points, from a base of five in a hundred, takes about 235 audited outcomes on each side, and one owner does not supply them.

So there is a protocol, in [its own file](../pace-protocol.md), written for a person who would be glad to prove me wrong. In outline, adults who agree to take part check AI-drafted sentences against their sources. Each first works at a comfortable pace, which sets that person's own rate. Then the pace is imposed, in balanced order, at that rate and at 1.25, 1.6 and 2 times it, with the instructions and the minutes unchanged. About a quarter of the sentences carry a planted error, and the reviewers are not told how many. What is counted is the number of good sentences correctly accepted and the number of planted errors let through.

If people accept a tenth more good work at the faster pace and let no more errors through, within a margin the runner sets beforehand, that counts against something Propositions 1 and 4 both lean on, which is that reading faster than one's own pace lets errors through. If someone runs the protocol and gets that result, I will link to it here. If more errors come through, that supports one sentence only: on this task, reading faster cost errors. It would say nothing about where real owners fill up.

That last limit is the important one, and it holds whichever way the test comes out. The test is of a neighboring claim. The main claim needs firms.

## What a savings claim needs

Most pilots are not run to test a theory. They are run to find out whether something saves money, and they are usually run by people who hope that it does. In November 2026 I posted the short form of this section: "What I do not have is your number. Nobody does." Ask of any claim "what was measured, over what period, against what baseline, counting whose review time." The module's section 8 and the pilot protocol give the full requirements. Five of them do most of the work.

1. **A baseline that was measured.** What the work cost before, by the actual method, with failures included.
2. **A definition of done that stays still.** The same tests before and after. A saving that comes from accepting worse work is not one.
3. **The whole cost, counted once.** Reviewers' minutes, corrections, upkeep and what came back.
4. **An audit afterwards,** scaled to the whole and done by someone who did not accept the work.
5. **A result that would end it,** written down before the start and shown to someone who will remember.

In December 2026 Nate B. Jones published a test for a setup of several agents, and it counts much the same things. It keeps quality, total spend, elapsed time and the hours people spend cleaning up the result and fitting it in separate from each other. Where the owner does the cleaning up, those are the owner's hours by another name. The test is run again at every major model release, and the result is followed past the task, in case another department absorbed a cost nobody counted.

A post of his on choosing models bears on how this book was tested. A second model that repeats the first one's conclusion has not checked it. Checking needs the evidence and a way to judge it. The person who owns the work should help define the test and judge the result, and the result has to hold up beyond the person who first liked it. The attacks on this book by a model from another maker found faults, and none of them accepted anything. An attacker is not an accepter.

Drucker's advice on how to begin is as good as any. He said that a change of this kind has to be piloted. Find a small group who want it, work with them patiently and for a considerable time, and expect the first attempts to run into problems nobody foresaw. Those who skip the pilot, he warned, get their mistakes in public.

The companies that sell the models teach some of this too. I have been working through OpenAI's training for partners, and two of its public lessons for administrators are worth borrowing from. One gives a pilot a question whose answer is already known. Someone who should be able to find it tries, then someone who should not, then someone outside the pilot. A pilot that tests only success has tested half of what matters. The other lesson says to record a starting point, compare similar work over time and remember that usage shows participation. Neither asks for the fifth item above, a result that would end it. OpenAI sells what it is teaching people to pilot, so I would write that one down first.

## Choosing the work

All of that assumes that the right work was chosen. OpenAI's public guides give sensible advice on choosing. Look for repetitive work, for skills in short supply and for the places where people get stuck. Score each candidate by its impact and by the effort it takes, and score them again every quarter, because what is hard now may be easy for a later model. For agents, favor the work that older automation could not handle: judgment calls, tangled rules and loose documents. Start small and grow.

I would add one question to the score. Who will check this, and do they have the hours? The effort the guide describes is the effort of building. The work it recommends for agents, with its judgment calls and loose documents, is often the hardest to check. A candidate can be high in impact, easy to build and still more than its owner can accept.

The score also changes for more reasons than a better model. The people change. They get better at judging the work, or they lose the knack because all they do is approve (Chapter 8). The firm changes around them, with new rules, new Clients and new managers.

I first learned the name for this at BABL AI, an AI audit firm where I used to work: socio-technical context. The term is older than AI. It comes from the English coal mines just after the Second World War, where new machinery was put in and did less than was hoped. Researchers found that it had broken up the small groups of men who won the coal. The output had never belonged to the machines or to the men alone. It belonged to the two together. An agent is new machinery, and the hours of the person who answers for it are part of the mine.

Expect to start aground, and go in small steps. Sailors had a way to move a stranded ship when there was no wind, no tug and no tide to help. They put a small anchor in a boat, rowed it out ahead, dropped it and hauled the ship up to it. Then they did it again. It is called kedging, and I know it from Patrick O'Brian's novels. Many firms start like that, with the systems already deployed and the contracts already signed. One workflow with a named owner and a definition of done is a small anchor. Haul the firm up to it, and then row out the next.

This is the core of Lean AI as I now see it. Choose work whose result somebody can judge. Give the agent a little more when the person who answers for it can review a little more, and take some back when they cannot. The owner's capacity sets the pace, and not the model's.

## Against this chapter

A book that tells others to run its tests is open to an easy remark, and the remark is fair. A reader may decide that a claim its author has not tested is a claim to be ignored. I would ask that reader for something smaller: use the arithmetic, which does not depend on me, and treat the rest as a set of questions to put to your own records.

There is also the worry that five careful restatements have made the propositions so narrow that nothing could ever count against them. Each has a result in the right-hand column that I can imagine happening. If you find that one of them cannot happen, it has the old fault again, and I would like to know.

## For the owner, this week

Pick the AI project in your firm that everyone is proudest of. Ask what result would have led to its being stopped. If there is an answer, ask who wrote it down and when.

## Where each claim stands

| Claim | Kind | Rests on |
|---|---|---|
| The five propositions as now worded | Work in progress: hypotheses, with no test of them published. The parts that are arithmetic are named in the text | The table above; the module, section 9 |
| All five first wordings failed as tests | The record | The plan's log |
| The published evidence cuts both ways, and most of it is about software | Others' findings. How they bear on the propositions is the author's reading | Chen and Stratton; He and others; Lång and others; Gommers and others |
| About 235 audited outcomes a side to show no rise within five points | A design estimate: a base rate of five in a hundred, a one-sided test at 5 percent and power of 80 percent | The testing note of 7 December 2026 |
| The pace test is of a neighboring claim | Reasoning | The hostile review of 7 December 2026 |
| Choose work whose result somebody can judge, and let the owner's capacity set the pace | Recommendation, untested | This chapter; Chapters 4 and 8 |
| A savings claim needs all five things | Method | The module, section 8 |
| A fair comparison keeps cleanup hours separate, and a second model that repeats the first has not checked it | Others' method; the reading of this book's own audits is the author's | Jones, 10 December and 23 November 2026 |

## Sources

- Chen and Stratton; He and others; Drucker (1999), p. 92, described and not quoted. All as in Chapter 1.
- Kristina Lång and others, *The Lancet Oncology* 24(8), 2023, 936 to 944, for the reading ([abstract](https://pubmed.ncbi.nlm.nih.gov/37541274/)), and Jessie Gommers and others, *The Lancet* 407, 2026, 505 to 514, for the cancers found later ([abstract](https://pubmed.ncbi.nlm.nih.gov/41620232/)). Two reports of one trial, read at the abstract on 24 December 2026.
- Nate B. Jones, "AI Swarms Are Overhyped. Here Is What They're Actually Good For.", 10 December 2026, as in Chapter 6, and "The Next AI Breakthrough Could Get Bad Reviews", Nate's Newsletter (Substack), 23 November 2026, https://natesnewsletter.substack.com/p/judge-ai-models. Subscriber posts, read in full on 18 December 2026 (KST). Described, not quoted; none of their figures is used.
- Son-U Michael Paik, LinkedIn post of 9 November 2026, quoted from the text as posted.
- His LinkedIn post of 20 April 2026, for kedging, from Patrick O'Brian's Aubrey-Maturin novels.
- [The module](../../lean-ai.md), sections 8 and 9; [the pilot protocol](../pilot-protocol.md); [the pace protocol](../pace-protocol.md); [the plan](../PLAN.md).
- OpenAI, Admin setup training, [Plan an access pilot](https://developers.openai.com/training/courses/admin/admin-test-access) and [Measure value and adoption](https://developers.openai.com/training/courses/admin/admin-value-and-adoption); [Identifying and scaling AI use cases](https://openai.com/business/guides-and-resources/identifying-and-scaling-ai-use-cases/); [A practical guide to building agents](https://openai.com/business/guides-and-resources/a-practical-guide-to-building-ai-agents/), 15 January 2026. All public, read in full in the browser on 24 December 2026. Nothing is taken from the partner courses.
- E. L. Trist and K. W. Bamforth, "Some Social and Psychological Consequences of the Longwall Method of Coal-Getting", *Human Relations* 4(1), 1951, 3 to 38, [doi:10.1177/001872675100400101](https://doi.org/10.1177/001872675100400101). Not opened for this book. The account is taken from the Kitchen's [Coetzee's Kitchen](https://github.com/rolldabones/slow-ai-kitchen/blob/main/coetzees-kitchen.md), Section II.

**Final Liability rests with the Human.**
