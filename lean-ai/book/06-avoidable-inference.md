# Chapter 6. Avoidable Inference

**Slow AI, Lean AI · Part II, The Owner's Ledger · 18 December 2026 (KST) · WIP (work in progress)**

Two changes saved the founder ninety minutes a week, a better brief and a check. The check has no AI in it. It reads the prices in the brief, reads the prices in the draft and holds the draft if they differ. A beginner could write it in an afternoon. It gives the same answer every time, costs nothing to run and can be explained to a Client in one sentence.

The agent that writes the proposal could have been asked to check its own prices. Most of the time it would have been right.

This chapter is about the difference between those two arrangements. Inference is the act of asking a model. It is avoidable when a rule could have done the job.

## If the model is so cheap, why bother

Chapter 2 showed that the model's charges are a small part of what an accepted proposal costs. At five times the price the total moved by about a third. A fair reader will ask why a whole chapter should be spent on saving the small part.

There are two answers, and the first is the one that matters.

**Every inference makes something that somebody may have to check.** A tested rule's output is right or wrong for reasons anyone can read. A model's output is right at some rate. Put a model where a rule would do and you have added a small uncertainty to the line, a few items to the owner's queue and one more thing that can change when the provider updates it. The price of the inference is paid in tokens. Its cost is paid in attention.

**The small part does not stay small.** In the company that He and colleagues studied, spending on one coding tool rose from 42 to 856 dollars per developer per month between July 2025 and April 2026. Over the same months the changes merged per developer rose about 1.7 times, so the spending on each change rose more than tenfold. Chapter 1's figure of 2.09 is measured from an earlier start. The authors call that a lower bound on what the added output cost, because it leaves out a second tool and everybody's time. Whether it was worth it is a question for that company. It does show that "tokens are cheap" is a statement about a price, and that what a firm spends is a price multiplied by a habit.

## The ladder

For each step of a workflow, start at the top and go down only as far as the work requires.

| Rung | Use it when | The founder's example |
|---|---|---|
| Do not do it | No recipient, no decision | The eight proposals |
| Reuse | An approved version exists and still applies | The standard terms, with a review date |
| A rule in ordinary software | The rule can be stated and tested without judgment | The price check; the date check |
| A model, in the smallest configuration that clears the cases | The step needs judgment about language or meaning | Drafting the scope in the Client's words |
| A model that chooses its own next step | The next useful step depends on what the last one found | Finding what the firm already knows about this Client |
| A person | The step commits the firm or needs someone to answer | Reading it and sending it |

Three cautions about the ladder. A rule is only as good as the person who stated it, and software can carry out the wrong rule with great precision. The rungs are for steps and not for jobs. Most useful workflows stand on four of them at once. And the last rung is of a different kind. The first five are ordered, roughly, by how much they leave to be checked. The sixth is there because it can answer, and any workflow that commits the firm ends on it.

The smallest sufficient configuration is a rule about the number of agents as much as the size of the model. Nate B. Jones argued in December 2026 that an added agent earns its cost in only three ways: it tries an approach the others are not trying, it reads evidence the others have not read, or it produces an intermediate result the others can build on. Copies of one model that agree have read the same evidence once, and their agreement is not more evidence. He makes Chapter 5's point as well, that faster generation moves the bottleneck downstream to review, and he reads Amdahl's Law as Chapter 3 does, with one addition: a redesign of the work can shrink the step that has to happen in sequence. For producing the work, I accept that. For accepting it, the position of this book stands. Acceptance can be shortened, and it has a floor.

## What a detector looks like inside

The first Lean Tiny Servant reads a drafted sentence beside its source and lists the qualifiers the draft has lost: the "about" that became exact, the "may" that became "will", the "or more" that went missing. It is a good example because it needs both rungs. As I write, it has been specified and its cases have been tried by hand, and no model has been run in it.

Ordinary software can find most of the markers. "About", "at least", "may" and "among respondents who" are words on a list, and a comparison of two lists takes no judgment. What a list of words cannot see is that "no fewer than 1,000" has kept everything in "at least 1,000". For that one question, whether a qualifier survives in other words, a model earns its place. The software narrows the question first, so the model is asked about one phrase and not about the whole passage.

The result is easier to check too. When the Servant is wrong, the record shows whether the list missed the word or the model misjudged it, and the first of those can be repaired for good.

The fourth Servant on the list goes further. The Owner's Ledger, the page that shows one owner's time, acceptance and flow, is meant to be a script with no model in it at all. It has not been built, and it may not be. An instrument that governs the use of AI should be readable by someone who does not trust AI.

## Every quality claim is a rate

A model asked the same thing twice may answer twice. A good demonstration therefore proves little, and an acceptance criterion for a model is a rate over repeated trials. The same holds when a cheaper model is proposed to replace a dearer one. The question is whether the smaller configuration clears the same cases, the hard ones included, as often as it has to. Cases used to tune a configuration stop being a test of it, so some are held back (the module, section 8).

The whole configuration is what is tested: the model, the instructions, the sources, the tools and the rule that decides which request goes to which model. A router that sends easy work to a small model is making a judgment, and that judgment needs cases of its own. It is the hard case sent down the easy road that costs money.

The account's own records have one example, and its lesson is narrow. Two model configurations were run on the same 26 cases with the same input. One wrote 14.622 percent more than the other, and it was the one that was not accepted. That is no ranking of models, and the record says why. It shows that writing more and being accepted are different things even when everything else is held still.

## Against this chapter

Rules rot. A check written for last year's price list will hold good proposals this year, and somebody has to own it. A model would have coped with the new format without being told. Firms that replace inference with software collect small scripts that nobody remembers writing, and the cost of that does not appear in any table here. The honest comparison includes the upkeep on both sides, and for a rule used twice a year the model may win.

It is also possible that checking by models becomes so good and so cheap that the distinction stops mattering. He and colleagues report automated review on 84 percent of changes with no rise in the share that had to be reverted. I would still want to know what the automated review misses, and whether two models from the same maker miss the same things. I called the reflex an axe in September 2026, after Goethe's apprentice, who split the broom he could not stop and got two: "A second agent deployed to watch the first, before anyone can say what the first one is doing, is an axe." My paper's view is that a check performed by the party that did the work is not a confirmation, however fast it runs.

## For the owner, this week

Take one AI-assisted workflow and write its steps down the side of a page. Beside each, write the highest rung that would do. Where a model is standing on a step that a rule could hold, ask for the rule. Where a rule is failing often, ask whether the step needed judgment all along.

## Where each claim stands

| Claim | Kind | Rests on |
|---|---|---|
| An inference costs attention as well as tokens | Reasoning | Chapters 2 and 4 |
| Spending on one tool, for each change merged, rose more than tenfold in one firm | Others' finding | He et al., Section IV-A |
| An added agent earns its cost only by a new approach, new evidence or a result the others build on, and copies that agree are not more evidence | Others' argument | Jones, 10 December 2026 |
| Use a rule where a rule can be stated | Method | The module, section 5; the paper, Section 11.1 |
| A quality claim about a model is a rate over repeated trials | Method | The module, section 6 |
| Output volume and acceptance can part company on the same cases | The account's record, narrow | The module, section 9 |
| A maker's own check is not a confirmation | Doctrine | The Kitchen; the paper, Section 10.2 |

## Sources

- He and others, arXiv:2607.01904, version 4, Section IV-A and Figure 6, read on 8 December 2026.
- [The module](../../lean-ai.md), sections 5, 6 and 9; [the qualifier check](../tiny-servants/qualifier-check/README.md).
- [*The Boundary and the Limit*](https://github.com/rolldabones/AI-Governance-Academy/blob/main/the-boundary-and-the-limit.md), Sections 10.2 and 11.1.
- Nate B. Jones, "AI Swarms Are Overhyped. Here Is What They're Actually Good For.", Nate's Newsletter (Substack), 10 December 2026, https://natesnewsletter.substack.com/p/when-to-use-multi-agent-ai. A subscriber post, read in full on 18 December 2026 (KST). Described, not quoted; none of its figures is used, and the sources it cites were not opened.
- Son-U Michael Paik, LinkedIn post of 12 September 2026, "Two Brooms.", quoted from the text as posted.

**Final Liability rests with the Human.**
