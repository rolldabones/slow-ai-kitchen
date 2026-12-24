# Chapter 6. Avoidable Inference

**Slow AI, Lean AI · Part II, The Owner's Ledger · 24 December 2026 (KST)**

Two changes saved the panda ninety minutes a week, a better brief and a check. The check has no AI in it. It reads the prices in the brief, reads the prices in the draft and holds the draft if they differ. A beginner could write it in an afternoon. It gives the same answer every time, costs next to nothing to run and can be explained to a Client in one sentence.

The agent that writes the proposal could have been asked to check its own prices. Most of the time it would have been right.

This chapter is about the difference between those two arrangements. Inference is the act of asking a model. It is avoidable when a rule could have done the job.

## A steampunk solution

I call this kind of arrangement a steampunk solution. The machinery is in plain view, and parts from different ages work side by side.

My favorite example is a watch. In the 1790s Abraham-Louis Breguet, who was famous for expensive and complicated watches, came back to Paris from exile and had to rebuild his business. He offered a simple one, the *souscription*. It had one hand. The dial was large enough to read the time to within a minute or two, and leaving out the other hand also left out the gearing that would have driven it, with its friction. Any competent watchmaker could repair it. Buyers paid a quarter of the price with the order, the watches were made in small batches and delivery followed the order of the subscriptions. The mechanism was only half of the design. The other half was the price, the deposit, the batch and the watchmaker in another town who could keep it running. Chapter 9 has a name for that other half.

I already had a line for my own work when I first wrote about this watch. It came to me in 2024, while I was learning to build AI workflows: **Human-made, for Easy Work, Simply Done**. A person designs it, out of experience. It takes away the toil and leaves the deciding. And it is plain enough for somebody else to understand and repair. Breguet's watch fits it, two centuries early.

Breguet is also reported to have held that nothing already decided should be left to a worker's judgment or memory. That is the price check. What has been decided goes into the mechanism, and judgment is kept for what has not.

The panda's firm can be built the same way. A rule compares the prices, a model drafts the scope and a person reads the proposal and sends it.

The comparison has a limit. Open the back of the watch and you can see why it runs. Nobody can do that yet with a large model. What can be kept in view is everything around it: what goes in, what comes out, who checks it and how it is stopped.

## If the model is so cheap, why bother

Chapter 2 showed that the model's charges are a small part of what an accepted proposal costs. At five times the price the total moved by about a third. A fair reader will ask why a whole chapter should be spent on saving the small part.

There are two answers, and the first is the one that matters.

**Every inference makes something that somebody may have to check.** A tested rule's output is right or wrong for reasons anyone can read. A model's output is right at some rate. Put a model where a rule would do and you have added a small uncertainty to the line, a few items to the owner's queue and one more thing that can change when the provider updates it. The price of the inference is paid in tokens. Its cost is paid in attention.

**The small part does not stay small.** In the company that He and colleagues studied, spending on one coding tool rose from 42 to 856 dollars per developer per month between July 2025 and April 2026. Over the same months the changes submitted per developer rose about 1.7 times, so the spending on each change rose more than tenfold. Chapter 1's figure of 2.09 is measured from an earlier start. The authors call that a lower bound on what the added output cost, because it leaves out a second tool and everybody's time. Whether it was worth it is a question for that company. It does show that "tokens are cheap" is a statement about a price, and that what a firm spends is a price multiplied by a habit.

## The ladder

For each step of a workflow, start at the top and go down only as far as the work requires.

| Rung | Use it when | The panda's example |
|---|---|---|
| Do not do it | No recipient, no decision | The eight proposals |
| Reuse | An approved version exists and still applies | The standard terms, with a review date |
| A rule in ordinary software | The rule can be stated and tested without judgment | The price check; the date check |
| A model, in the smallest configuration that clears the cases | The step needs judgment about language or meaning | Drafting the scope in the Client's words |
| A model that chooses its own next step | The next useful step depends on what the last one found | Finding what the firm already knows about this Client |
| A person | The step commits the firm or needs someone to answer | Reading it and sending it |

Three cautions about the ladder. A rule is only as good as the person who stated it, and software can carry out the wrong rule with great precision. The rungs are for steps and not for jobs. Most useful workflows stand on four of them at once. And the last rung is of a different kind. The first five are ordered, roughly, by how much they leave to be checked. The sixth is there because it can answer, and any workflow that commits the firm ends on it, or runs inside limits that a person has set and answers for (Chapter 2). Either way it is AOTL.

My Wife was a creative director in fashion, and she tells a story about a hair stylist, an expensive and well-regarded one. Many of the others brought entire trunks of tools to a shoot. He came with a plastic spray bottle, a brush and not much else. He put a packet or two of coffee shop sugar into the water, shook it up and used it to fix the models' hair. Apparently he did it very, very well. That is the smallest sufficient configuration. It took somebody who knew hair to know what the job did not need.

The smallest sufficient configuration is a rule about the number of agents as much as the size of the model. Nate B. Jones argued in December 2026 that an added agent earns its cost in only three ways. It tries an approach the others are not trying, it reads evidence the others have not read, or it produces an intermediate result the others can build on. Copies of one model that agree have read the same evidence once, and their agreement is not more evidence.

He also makes two points this book makes elsewhere. Faster generation moves the bottleneck downstream to review, as in Chapter 5. And he reads Amdahl's Law as Chapter 3 does, with one addition: a redesign of the work can shrink the step that has to happen in sequence. For producing the work, I accept that. For accepting it, this book's hypothesis stands. Acceptance can be shortened, and I think it has a floor.

## What a detector looks like inside

The first Lean Tiny Servant reads a drafted sentence beside its source and lists the qualifiers the draft has lost: the "about" that became exact, the "may" that became "will", the "or more" that went missing. It is a good example because it needs both rungs. As I write, it has been specified and its cases have been tried by hand, and no model has been run in it.

Ordinary software can find most of the markers. "About", "at least", "may" and "among respondents who" are words on a list, and a comparison of two lists takes no judgment. What a list of words cannot see is that "no fewer than 1,000" has kept everything in "at least 1,000". For that one question, whether a qualifier survives in other words, a model earns its place. The software narrows the question first, so the model is asked about one phrase and not about the whole passage.

The result is easier to check too. When the Servant is wrong, the record shows whether the list missed the word or the model misjudged it, and the first of those can be repaired for good.

The fourth Servant on the list goes further. The Owner's Ledger, the page that shows one owner's time, acceptance and flow, is meant to be a script with no model in it at all. It has not been built, and it may not be. An instrument that governs the use of AI should be readable by someone who does not trust AI.

## Every quality claim is a rate

A model asked the same thing twice may answer twice. A good demonstration therefore proves little, and an acceptance criterion for a model is a rate over repeated trials. The same holds when a cheaper model is proposed to replace a dearer one. The question is whether the smaller configuration clears the same cases, the hard ones included, as often as it has to. Cases used to tune a configuration stop being a test of it, so some are held back (the module, section 8).

The whole configuration is what is tested: the model, the instructions, the sources, the tools and the rule that decides which request goes to which model. A router that sends easy work to a small model is making a judgment, and that judgment needs cases of its own. It is the hard case sent down the easy road that costs money.

The account's own records, that is, those of the GitHub account this book is published from, have one example, and its lesson is narrow. Two model configurations were run on the same 26 cases with the same input. One wrote 14.622 percent more than the other, and it was the one that was not accepted. That is no ranking of models, and the record says why. It shows that writing more and being accepted are different things even when everything else is held still.

## Against this chapter

Rules rot. A check written for last year's price list will hold good proposals this year, and somebody has to own it. A model might have coped with the new list without being told. Firms that replace inference with software collect small scripts that nobody remembers writing, and the cost of that does not appear in any table here. The honest comparison includes the upkeep on both sides, and for a rule used twice a year the model may win.

It is also possible that checking by models becomes so good and so cheap that the distinction stops mattering. Hao He and colleagues report automated review on 84 percent of changes, with no rise in the share of changes that were reverts. I would still want to know two things: what the automated review misses, and whether two models from the same maker miss the same things.

Setting one agent to watch another can also be a reflex. In September 2026 I called that reflex an axe, after Goethe's apprentice, who split the broom he could not stop and got two: "A second agent deployed to watch the first, before anyone can say what the first one is doing, is an axe." My paper's view is that a check performed by the party that did the work is not a confirmation, however fast it runs.

I have a small test of my own on that. In October 2026 I wrote a prompt that I was rather pleased with. Before it committed to an answer, the model had to find the strongest ground on which it could be wrong, test it and say what it had tested. I set it against the plain question and against the usual "be skeptical, think carefully", in 864 answers from two models. Out of 288 answers each way, the plain question got 121 wrong, the usual words 123 and my prompt 123. The models reviewed 94 of their own wrong answers. They kept 82, traded seven for a different wrong answer and fixed five. The same review turned one of 96 right answers wrong. All but three of the 94 came from the smaller model, so this says little about the larger one. It is one test, by one person. It was enough to change my question. "Do not ask the model whether it is sure. Ask what it can show you."

## For the owner, this week

Take one AI-assisted workflow and write its steps down the side of a page. Beside each, write the highest rung that would do. Where a model is standing on a step that a rule could hold, ask for the rule. Where a rule is failing often, ask whether the step needed judgment all along.

## Where each claim stands

| Claim | Kind | Rests on |
|---|---|---|
| An inference costs attention as well as tokens | Reasoning | Chapters 2 and 4 |
| Spending on one tool, for each change submitted, rose more than tenfold in one firm | Others' finding | He et al., Section IV-A |
| A design can include the price, the deposit and the person who repairs it as well as the mechanism | Analogy, from a watch. Not evidence about AI | The foundation, the maker, Antiquorum and WorldTempus |
| An added agent earns its cost only by a new approach, new evidence or a result the others build on, and copies that agree are not more evidence | Others' argument | Jones, 10 December 2026 |
| Use a rule where a rule can be stated | Method | The module, section 5; the paper, Section 11.1 |
| A quality claim about a model is a rate over repeated trials | Method | The module, section 6 |
| Output volume and acceptance can part company on the same cases | The account's record, narrow | The module, section 9 |
| A maker's own check is not a confirmation | Doctrine | The Kitchen; the paper, Section 10.2 |
| Asked to review 94 of their own wrong answers, two models fixed five | The author's own test, small. 91 of the 94 came from one model | The author's post of 7 October 2026 and its comments |

## Sources

- He and others, arXiv:2607.01904, version 4, Section IV-A and Figure 6, read on 8 December 2026.
- [The module](../../lean-ai.md), sections 5, 6, 8 and 9; [the qualifier check](../tiny-servants/qualifier-check/README.md).
- [*The Boundary and the Limit*](https://github.com/rolldabones/AI-Governance-Academy/blob/main/the-boundary-and-the-limit.md), Sections 10.2 and 11.1.
- Nate B. Jones, "AI Swarms Are Overhyped. Here Is What They're Actually Good For.", Nate's Newsletter (Substack), 10 December 2026, https://natesnewsletter.substack.com/p/when-to-use-multi-agent-ai. A subscriber post, read in full on 18 December 2026 (KST). Described, not quoted; none of its figures is used, and the sources it cites were not opened.
- On Breguet's *souscription* watch, each read in the browser on 24 December 2026: the [Fondation Haute Horlogerie](https://www.hautehorlogerie.org/en/watches-and-culture/watchmaking-knowledge/encyclopedia/souscription-watch); [Breguet](https://www.breguet.com/en/breguet-house/1775-1801/sale-first-subscription-watch); [Antiquorum](https://catalog.antiquorum.swiss/en/lots/lot-174-21), notes to lot 21 of 14 April 1991; and Olivier Müller, [WorldTempus](https://en.worldtempus.com/article/watch-knowledge/understanding-breguet-classique-souscription-2025-breguet-80479.html), 24 April 2025. They differ on when he had the idea. His remark on judgment and memory is reported by WorldTempus only, without its source.
- Son-U Michael Paik, LinkedIn posts of 23 August 2024, on that watch, and 12 September 2026, "Two Brooms.", the second quoted from the text as posted.
- His LinkedIn posts of 13 October 2024 (the hair stylist) and 7 October 2026, with its comments (the self-review test, on Claude Haiku and Claude Sonnet, with the scoring fixed in advance), the second quoted.

**Final Liability rests with the Human.**
