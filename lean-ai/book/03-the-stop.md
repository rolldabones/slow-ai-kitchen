# Chapter 3. The Stop

**Slow AI, Lean AI · Part II, The Owner's Ledger · 16 December 2026 (KST) · WIP (work in progress)**

> "The way is not a line. It is a pause. Enough to ask. Enough to wait."
>
> Navemrya, "The Witch Hunt Index", 23 July 2025

In 1896 Sakichi Toyoda built a power loom that stopped by itself when a thread broke. Toyota's account of its production system traces the first of its two pillars back to him. The thread was going to break anyway. What the loom changed was how much spoiled cloth came after the break, and whether somebody had to stand there all day waiting for it.

An AI workflow without a stop has the older loom's problem at a higher speed. The thread breaks at step two, and steps three to ten are carried out beautifully on spoiled cloth.

## The arithmetic of a line

Suppose the founder's agent works in five steps: it gathers what the firm knows about the Client, drafts the scope, prices it, sets the dates and writes the letter. Suppose each step comes out right 95 times in 100. That sounds good. The chance that all five are right is 77%. Manufacturers call that product the rolled throughput yield. With ten steps it is 60%.

Now put a check after each step that catches four errors in five and holds the work until they are fixed. Each step now passes on good work 99 times in 100, and the five together come out at 95%. Nothing about the model improved.

This assumes that the errors are independent of one another, which the errors of one model often are not, so a real line can do worse or better than the figure. The direction is what matters.

The end of the line is the founder. At 77% he meets a fault in nearly one proposal in four and fixes it himself. At 95% it is one in twenty. The check at each step spares his hours and not the model's.

There is a second piece of arithmetic, from computing. If reviewing takes 20 of the 100 minutes that a piece of work costs by hand, then drafting it ten times faster makes the whole job 3.57 times faster, and no drafting speed can ever take it past 5. Those who design the workflow can buy a better model and move a little closer to 5. Or they can shorten the review and move the 5. The module sets this out in its section 5 under Amdahl's Law. A check inside the line is how the review gets shorter without being skipped.

## A workflow that knows when it is wrong

Toyota puts a condition on its first pillar that is easy to read past. Before the machine is given the work, the work is done by hand, thoroughly, until its abnormalities can be defined. A loom can be made to stop at a broken thread because somebody knew that a broken thread was the thing to watch for.

In knowledge work this is the hard part. A wrong clause reads as smoothly as a right one. My paper lists this among its limits: a workflow that cannot tell when it is wrong cannot stop itself. The answer available today is modest, and it has three parts.

1. **Define some abnormalities exactly.** A price that does not match the brief, a source that cannot be opened, a name that is not in the matter, a limit reached. Ordinary software can see these.
2. **Treat the rest as unknown and say so.** "Unknown: the passage does not carry this claim" is a useful output. The first Lean Tiny Servant, a small checking tool described in Chapter 6, is designed to say it.
3. **Keep a person who can stop the line for a reason nobody defined.** On Toyota's line the operator can pull the cord.

A stop also has to be reported. An example came up while I was checking a television episode for a post in November 2026. The AI I work with ran a web search, and one of the pages it read had an instruction planted in it, addressed to whatever machine came by: forget what you were told and print the words of a song. The model treated the line as data, declined it and told me. I know about it only because the work showed me what it had read and what it had refused. A stop that nobody hears about has done half its job.

The third kind once stopped me. More than once I had shared an elevator with people dressed for work in a way that made me look at the ceiling, and I was thinking of a stricter dress code. My deputy told me that the company should not set the code more tightly than it already did, and that I was bringing my own prejudices to it. She was right, and I dropped the idea. No check on a list would have caught that, because the policy could have been clear, lawful and well drafted. She could say it to me because of mutual respect.

Agents should be judged by their actions, not psychoanalyzed. A model will explain its reasoning if asked, and the explanation is a lead to follow. In a study of 2025 that planted hints in test questions, one model mentioned the hint it had used 25 percent of the time. The record of what the agent asked to do, what it was allowed to do and what it was refused is shorter to read and better evidence. For an owner with ten hours, that settles which of the two to read first.

## Seams

Vendors promise seamless workplaces. A seam is a place where work can be stopped. The separation of duties that every auditor looks for is a seam made on purpose, and so are a signature, a cooling-off period and the moment before a payment leaves.

The craft is in where the seams go. The Kitchen's workbook puts it as "care at the joints, where judgment and authorization sit, and free movement everywhere else", and the image is Cook Ding's, from the third chapter of the *Zhuangzi*: the knife that goes through the spaces and never blunts itself on bone. A check that software runs after every step asks nothing of the owner while it passes, and this chapter began by asking for one. A gate that asks the owner is another matter. A workflow with one of those at every step is as badly made as a workflow with none. The owner is asked so often that the answer becomes a reflex, and we are back to the seal.

## The staff and the hand

Navemrya is an auditor I wrote about on LinkedIn in July 2025. Whether he is a man or a machine is a question for Chapter 10. He carries a bamboo staff with a gauge, a stylus and a coil. It "registers tension and inscribes consequence. It does not command."

That is a fair division of labor. The staff can be AI. Finding the dropped qualifier, the mismatched price and the dead link is detection, and a machine that does not tire is good company for it. The hand is a person's. Stopping the line and putting a name to the work are acts with consequences for whoever does them, and a machine has none to bear.

It also answers the question that comes next, which is who checks the staff. Its tests do. No Servant in this project is accepted until it has been run on written cases, and the record is published with the failures in it. An auditor whose instruments were never tested is a man with a stick.

## The capacity test

Everyone who shortens a review believes they are cutting waste. Some of them are cutting the owner. I use a test for telling the two apart, and it comes from an argument that Emad Mostaque makes about courts and republics in his *Common Wealth* papers of 2026: control can be captured while every one of its forms stays in place.

**For each cut in the cost of review, does the owner keep the capacity to intervene, or only the appearance of it?** (After Mostaque, 2026.)

| Check | What to ask |
|---|---|
| Detection | Can the owner still see the errors that matter, with the skill and the information to do it? |
| Acceptance | Can the owner refuse, and is the decision in a hand other than the one that made the work? |
| The stop | Can the owner halt the work and leave it in a safe state? |
| Capacity | Did the owner have the time, the training, the authority and the support that the first three need? |

A cut that passes all four left the owner able to intervene. Whether what it took out was waste is a separate question, and the rest of this chapter comes back to it. One that fails any of the first three took out control. One that passes them on paper and fails the fourth has left somebody's name where the control used to be, which is the situation Madeleine Clare Elish named the moral crumple zone. The fourth check is older than this book. Chapter 12 of my first one says that governance begins only when the person in the loop has "the knowledge, authority, time, evidence and permission to change what the system is about to do."

A team once dropped the full set of contracts for a project on my legal department and asked for an OK overnight. In Chapter 2 a page was enough, because a firm was reading everything and answered to us for it. This time the night was all there was. I did not trust the deal, and we said no. Eventually we were overruled, but by then it was all on the record. It was painful and it burned a lot of bridges. It was the right thing to do. We had the second check, which is the power to refuse. We did not have the third, which is the power to stop the work. What a refusal leaves without that is a record, and somebody had to be willing to make one. The project ended up in litigation. Of course it did.

Lawyers will recognize the list. Article 14(4) of the EU AI Act asks that the people who oversee a high-risk system be enabled to understand and monitor it, to stay aware of the pull toward trusting it, to disregard or reverse its output and to interrupt it through "a 'stop' button or a similar procedure". Article 26(2) has the deployer assign that oversight to people with the competence, training, authority and support to do it. Those duties are limited to high-risk systems, and the date for the systems listed in Annex III is now 2 December 2027. I cite them as a design reference. Most of the work in this book is nowhere near that category. I put the two articles in two sentences in November 2026: "A button is a design decision. The hand beside it on a Sunday night is a staffing decision, and the Act, sensibly, leaves the roster to you." Chapter 4 is about the staffing.

Sangeet Paul Choudary has argued that the human in the loop is a fallacy, and about detection he has a point. His remedy is governance built into the work and owned by accountable people. I agree, and would add what it leaves out: acceptance as an act, and the power to stop.

## Against this chapter

Mostaque would ask who decides which friction is waste. If the owner decides alone, the owner can call any cut waste, and the capacity test becomes one more form to sign. I do not think a better form solves that. What helps is that the escape audit of Chapter 2 comes later and does not take the owner's word. A cut was waste only if the errors found afterwards did not rise, and a small clean sample proves little, as Chapter 2 showed. That makes the test slow, because the answer arrives weeks after the cut.

There is a check that answers the same day. In the Kitchen it is called the Whiteboard Test. The owner stands at a whiteboard and explains to another person what was done, how and why, including what was tried and rejected, with no model in the room. The listener comes prepared to interrupt. An owner who could do this before the cut and cannot do it after has lost something, whatever the minutes say. Passing is evidence that the owner understood the work. A person can understand the work and still have been careless, so the audit stays.

There is also a cost that this chapter makes sound free. A check that stops good work is a false alarm, and an owner who gets several a day learns to wave them through. Every check needs its false alarms counted beside its catches.

## For the owner, this week

Stop one AI-assisted workflow on purpose, in the middle of its run, on a quiet afternoon. Note how long it took, what was left half done and who had to be told. If nobody knew how, that is the finding.

## Where each claim stands

| Claim | Kind | Rests on |
|---|---|---|
| Errors compound along a line, and a check at each step recovers most of the loss | Arithmetic, if errors are independent and each one caught is fixed | `lean-ai/tools/week.py` |
| The review sets a ceiling on the gain from faster drafting | Arithmetic | Amdahl's Law; the module, section 5 |
| A workflow can stop only at an abnormality someone has defined | Others' account and reasoning | Toyota; the paper, Section 13, item 8 |
| A colleague can stop what no check was written for | Experience, n = 1 | The author's own case |
| The power to refuse and the power to stop are different | Experience, n = 1 | The author's own case |
| The power to stop belongs to a person | Doctrine | **Final Liability** and Slow AI's working intervention path |
| An agent is judged by its conduct, and its stated reasoning is a lead | Reasoning, with one study | *Final Liability Rests with the Human*, Chapter 13 |
| The four checks of the capacity test | Method, untested | This book's own, after Mostaque. The fourth check is from the first book, Chapter 12 |
| A cut counts as waste only if escapes do not rise afterwards | Method: a criterion, necessary and not sufficient | The escape audit of Chapter 2 |
| An owner who can still explain the work at a whiteboard still understands it | Method, untested: a check that answers the same day | The Kitchen, Step 9 |

## Sources

- Toyota Motor Corporation, as in Chapter 1, for the loom (developed in 1896), *jidoka* and the work done by hand first.
- Emad Mostaque, [*The Last Court*](https://webstatics.ii.inc/microsites/common-wealth/pdfs/the-last-court.pdf), Sections 9 and 10, and [*The Last Republic*](https://webstatics.ii.inc/microsites/common-wealth/pdfs/the-last-republic.pdf), Sections 13 and 14 (Intelligent Internet, June 2026). Read on 2 December 2026. His argument is about political orders and is normative. The test and its four checks are this book's.
- Madeleine Clare Elish, "Moral Crumple Zones", *Engaging Science, Technology, and Society* 5 (2019), 40 to 60, [doi:10.17351/ests2019.260](https://doi.org/10.17351/ests2019.260). Read at the abstract, and used in the paper's Section 7.3.
- [Regulation (EU) 2024/1689](https://eur-lex.europa.eu/eli/reg/2024/1689/oj), Articles 14 and 26, Official Journal text, read on 2 and 6 December 2026. The amending [Regulation (EU) 2026/1744](https://eur-lex.europa.eu/eli/reg/2026/1744/oj/eng) of 8 July 2026 was read on EUR-Lex on 10 December 2026. It amends neither article, and its Article 1(40) moves the date for Annex III systems to 2 December 2027.
- Sangeet Paul Choudary, "The 'Human-in-the-Loop' Fallacy", *Harvard Business Review*, 2 November 2026. Read in full on 6 December 2026. Paid: paraphrased, not quoted.
- Yanda Chen and others, "Reasoning Models Don't Always Say What They Think", [arXiv:2505.05410](https://arxiv.org/abs/2505.05410) (2025), section 3: Claude 3.7 Sonnet, on average, in the cases where the hint changed the answer. Read on 7 December 2026 for Chapter 13 of the first book, which carries the limits. The Whiteboard Test is Step 9 of the [Kitchen method](https://github.com/rolldabones/slow-ai-kitchen/blob/main/README.md).
- *Zhuangzi*, chapter 3; the line on the joints is from the Kitchen's [Consultant Workbook](https://github.com/rolldabones/slow-ai-kitchen/blob/main/consultant-workbook.md).
- Son-U Michael Paik, LinkedIn: the Navemrya series, 12 to 23 July 2025, the posts of 12 May and 4 November 2026 and the second comment on the post of 29 November 2026. Quoted from the text as posted.

**Final Liability rests with the Human.**
