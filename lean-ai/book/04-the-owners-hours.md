# Chapter 4. The Owner's Hours

**Slow AI, Lean AI · Part II, The Owner's Ledger · 24 December 2026 (KST)**

> "... any system that renders judgment on a human must declare its standing as a party."
>
> Navemrya, "The Red Inference", 22 July 2025

Music has come to us on vinyl, cassettes, 8-tracks, CDs and a radio that played what it liked. Now almost any song can be had in a few seconds. We still listen to one at a time. Five at once would be noise, and having paid for all five would not help.

Herbert Simon said it of information in 1971: "a wealth of information creates a poverty of attention". He went further than the line everyone quotes. Most of what information costs, he said, falls on the person who receives it, and it can be measured in an executive's time. A new system relieves people only if it takes more reading off them than it gives back. Much of this book is that argument, applied to drafts. In September 2025 I wrote of the paper that began this age, "Attention Is All You Need": "The truth is that what we need is human attention." AI has done to drafts what streaming did to songs. Listening for pleasure and reading to accept are different in one respect. Nobody puts a name to a song in the background.

## Finishing the panda's week

We left the panda with 36 proposals, a better brief and a check on every price. He began the week owing 11.2 hours of oversight against the 10 he had, a load of 1.12. The brief and the check brought him to 9.7 hours, a load of 0.97, and I ended the story there in my post. He was inside his ten.

He was inside it the way a full glass is inside its rim. Proposals do not arrive one every seventeen minutes. They come in clumps, some take longer than others and the owner is the only person who can clear them. The mathematics of queues says what happens as a single server fills up.

Take the simplest case: one reader, and work that arrives and is read at random intervals. Divide the busy share of his reading hours by the share left free, and you have the number of reviews a new proposal waits for. The standing hour comes off both sides first, as it does below for K, his capacity. That leaves nine hours, and his reading takes 8.7 of them. If weeks like this one went on, a new proposal would come to have about 29 reviews ahead of it, counting the one on his desk. At a load of 0.80 he would read for seven of the nine hours, and it would have 3.5. The simplest case overstates it for him, because his own reading times vary less than that. Worked out with his figures, the two lines are about 18 and a little over 2. The shape is the same.

So this book plans to a load of 0.8. The figure is my planning choice. It comes from no study, it has not been tested and an owner with steadier work could run higher. The reason for choosing some figure below one is in the arithmetic.

The ceiling has a price. On average two of his ten hours stand ready and unused, and they are the scarcest hours in the firm. What they buy is a short line and room for a bad week. Whether that is worth it depends on what a waiting proposal costs him, and that is his to judge.

**Prevention alone does not get him there.** Suppose the brief were perfect and no proposal ever needed correcting. He would still read all 36 at twelve minutes each, and his load would be 0.82. The reading by itself is over the line. I have held the twelve minutes still on purpose. Whether they could safely be fewer is the open question of this book, and the section on two kinds of minute comes back to it.

That leaves four things he can change, and the paper lists them: fewer items, a better specification, more qualified hours or an accepted risk with the name of the person who accepted it. He has done the second. He looks at the first and asks who had asked for 36 proposals. Eight had been drafted because drafting was almost free, for firms that had never replied to him. He declines the eight. With 28 proposals his oversight is 7.8 hours, his load is 0.78 and in the simplest case a new proposal has about 3 reviews ahead of it.

He still reads everything that goes out. Nobody was let go. The change that finished the job was a decision about what not to make, and the next chapter is about that decision.

In April 2026 I wrote that in a governed workflow "the slowest step in the chain becomes the human who has to sign", and I added: "That is not a defect. That is the design." I still think so. I also wrote, with some pride, "I am the rate limit on my own files." The post did not say what the design costs, or how to keep the person who signs from being overwhelmed. This chapter is that bill.

## The owner's page

An owner can do this calculation on a single page, from records most teams already have or could start keeping on Monday. I call it a diagnostic because it describes one person's week. It proves nothing about anybody else's.

| Line | What to write | The panda |
|---|---|---:|
| N | Items that reach you in the busiest week. One that comes back to you after you dealt with it counts again | 36 |
| a | Minutes you spend on an item when nothing is wrong | 12 |
| e | Share of items that need more from you | 25 percent |
| t | Minutes each of those takes | 20 |
| s | Hours the work takes whatever its volume: the weekly review, the changes | 1 |
| O | Hours you can give it, when you are fit to judge | 10 |
| **D** | Hours it asks of you: N × (a + e × t) / 60 + s | 11.2 |
| **D / O** | Your load | 1.12 |
| **K** | Items you can stand behind: (O − s) × 60 / (a + e × t) | 31 |
| **K at 0.8** | The same with 0.8 × O, the number to plan to | 24 |

After the brief and the check, his K at the ceiling is 28. Take the standing hours off before dividing.

Then add production if you like, and watch one thing. If the work you accept climbs past K, either you worked more hours or you spent fewer minutes on each item. Fewer minutes can be good news: the drafts got better, fewer of them needed you and your K has risen. Fill in the page again and see. If the drafts did not get better, you read less, and the errors may be on their way back to you.

A lawyer would add a caution. The page is a record. An owner who writes down a load of 1.12 in March has shown that the firm knew, in March, that the review it had designed could not be done. If something goes wrong in April, that page will be read aloud. The answer is to act on what it says: fewer items, a better brief, more hours or a risk accepted by someone with the authority to accept it. That risk is that the checks fail. It does not cover an owner who can no longer decide, oversee or intervene. Keeping a thinner file is not an answer, and neither is a page filled in to please.

The page has one more use. Most people's hours are not interchangeable. When the panda's week began, the firm as a whole was asked for 28.2 hours and had 30, and not one of the spare hours could sign a proposal. So the page is filled in for each owner. On the paper's figures the operations lead has a load of 0.90 and the service lead 0.80. By this book's ceiling the operations lead is the next to fill it in again.

## Two kinds of minute

The reading splits into two kinds of work that feel alike from the inside. One is finding what is wrong. The other is deciding to put your name to what is right. The module calls the first detection and the second acceptance.

They are worth separating because different things shorten them. Checks, tests and clear specifications take minutes off detection. Better evidence in front of the owner can take some minutes off acceptance too: the source beside the claim, the change since the last version, a list of what was assumed.

My hypothesis is that acceptance has a floor. Below it people are no longer deciding anything, and errors rise. That only a person can accept is doctrine, and I do not offer it as a finding.

The nearest outside evidence I have found is Anthropic's test of its own product. In a coding exercise 1,053 paid testers were asked to approve an agent's commands, among them a planted dangerous one. They stopped it 13.6% of the time: about 17% early in a session, and about 5% after 50 or more prompts. The automatic check blocked 89% of the same commands. It stopped 800 that people had let through, and people stopped six that it let through. Approving the planted one ran nothing.

The test has limits. It counts prompts and not minutes. It comes from a supplier comparing people with the automatic check it sells, and it does not say how often that check stops a safe command. And it shows detection falling without showing a floor.

Drucker's chapter "Know Thy Time" gives the method for the rest: record where the time goes, manage it and gather what is left into the largest blocks you can. Joined to the queue, it gives a practical rule. Let the drafts arrive evenly, and read them in protected blocks. I recommend it, and it has not been tested.

I keep two smaller rules at my own desk. The first is one context at a time. I count contexts and not tasks. When I find three terminals open I close two, because I am the bottleneck, and "I would rather be a bottleneck that reads." The second is to size the servant to the sitting. A small tool that does one job and stops makes something I can read in one go, and what I can read in one go I can review. The agents work in parallel. I do not.

## Where to spend the hours

Say an agent drafts a contract in thirty seconds, and the legal and compliance people take five days to read it. The usual lesson is that the review is the bottleneck. I think that is the wrong lesson. Five days may be exactly right for that contract. The trouble is that everything else gets the same five days, because the firm has one speed and one queue.

So sort the work before it arrives, with two questions. How bad would it be if this were wrong? And can it be undone? A clumsy internal memo can be put right in an afternoon. A payment that has gone out, a notice that has been served or a Client's data that has spilled is much harder to call back. Work that is minor and easy to undo goes on a fast path that has been tested, with automatic checks and a sample. Anything grave or hard to undo goes to a named person, with the evidence attached and the time to read it.

Every team thinks that its own work is special. In Korean companies one hears it all the time: 업계 특성상, "given the nature of the industry". So write the rule before the work arrives, and name the person who owns the call. A fast path that nobody owns is a bypass. And sending work to a sample because nobody had the hours to read it is not sorting. It is the busy Thursday of Chapter 2.

Spend the five days where the consequences are. Give the rest back.

## Capacity is not cash

Hours saved are easy to overstate. Nate B. Jones works a support-team example in which the hours an agent removes are reduced by the hours of review, exceptions and upkeep it adds, and he notes that what remains is capacity, not cash. His post is paid, and recommended.

Here is an example of this book's own, with invented figures. A procurement team writes 240 supplier notes a month by hand, 120 hours of work. A Servant now drafts them.

| Line | Hours a month |
|---|---:|
| Removed, by the first count | 100 |
| Checking that comes back | -24 |
| Acceptance | -8 |
| Exceptions | -8 |
| Upkeep | -4 |
| Left | 56 |
| Five wrong notes to put right, at two hours each | -10 |
| **Left after the audit** | **46** |

The five are an estimate. An audit of a random 48 of the notes found one that was wrong, and 48 is a fifth of the month. Nobody's invoice has fallen. Someone now has 46 hours and a decision to make about them.

And because the notes have become cheap, the business asks for 360.

## Against this chapter

The strongest objection is that the page measures the wrong thing. Hours are easy to count and judgment is not. An owner with ten spare hours and no feel for the work is under no load at all and is no control either. The paper says so in its own list of limits: the arithmetic counts hours and not competence. I have no fix for that inside the arithmetic. The word doing the work is "qualified", and Chapter 8 is about where qualified people come from when the routine work that used to form them is delegated.

Keeping them qualified has a price, and it belongs on the page. Give the panda a second standing hour, to write a proposal by hand and to read a few drafts before he sees what the checks found. At 28 proposals a week he now owes 8.8 hours, a load of 0.88. To come back under the ceiling he takes 24. Keeping his judgment costs the firm four proposals a week, and until now this chapter had not charged for it.

The other objection comes from my own desk. I once ran the legal team of a group of companies and tried three times to quit. The third time, the chairman held my hand and asked me to join him for "one more trip". I left that afternoon and did not get home for three months. The deputy I had recruited for headquarters, to hold the fort, was alarmed by the volume, breadth, depth and speed of the work. We talked often by phone. I told him to deal with what he could, when he could, one thing at a time. The shit would go on raining from the sky, but one can bring an umbrella.

The work was less a punch list than ping pong. You swatted a problem back so that you could deal with the next one, for now. The page in this chapter is a punch list. It counts an item once and lets it go. Where the work comes back over the net, every return is another item, and N has to count them all.

The group came apart after I left, and several of its companies went into court receivership. The public accounts give other reasons, and I do not claim that our pile was one of them. An umbrella keeps one person dry. It does nothing about the rain.

## For the owner, this week

Fill in the page for one workflow and the busiest week of the last month. Use records where there are records and mark the guesses as guesses. Keep it. The one filled in a month from now is the one that will tell you something.

## Where each claim stands

| Claim | Kind | Rests on |
|---|---|---|
| A full owner, with minutes per item fixed, can accept no more than the hours allow | Arithmetic | The page above |
| Waiting grows steeply before the hours run out | Others' result, for one reader with arrivals and reading times at random | Little and Kingman, through the module's section 4 |
| Plan to a load of 0.8 | The author's choice, untested | The ruling of 1 December 2026 |
| Acceptance has a floor below which errors rise | Hypothesis | Nothing that shows a floor. One supplier's test shows approvals getting worse as a session goes on (Phillippi 2026) |
| Sort work by how bad an error would be and by whether it can be undone, before it arrives | Method, untested | This chapter; Learned Hand's three things, by analogy, in Chapter 2 |
| One context at a time, and a servant sized to one sitting | Practice, n = 1 | The author's own desk |
| The hours that keep an owner qualified are standing hours, and they cost items | Arithmetic, on an assumed hour; that they must be provided is doctrine | The page above; [DOCTRINE.md, section 4.1](https://github.com/rolldabones/rolldabones/blob/main/DOCTRINE.md#41-the-conditions-of-accountability) |
| Work that comes back counts each time it returns | Method, from experience, n = 1 | The author's own desk |
| Hours removed are capacity and not cash until someone decides what they do | Others' point, with invented figures | Jones; the Ledger exercise |
| Even arrivals and protected blocks of reading | Recommendation, untested | Drucker and the queue, joined |

## Sources

- Herbert A. Simon, "Designing Organizations for an Information-Rich World" (1971), pp. 40 to 42. Read at the passage on 1 December 2026 and checked again on 24 December 2026.
- Peter F. Drucker, *The Effective Executive* (1967), chapter 2. Described, not quoted.
- Nate B. Jones, "You Learned AI. Now the Job Is Changing.", Nate's Newsletter, 1 December 2026. Paid, and recommended; read in full on 6 December 2026. The example and its figures are this book's own and are worked in [the Ledger exercise](../ledger-exercise.md).
- Conner Phillippi, [*Auto mode is now the default in Claude Code for Pro, Max, Ultra, and Team plans*](https://claude.com/resources/articles/auto-mode-default-in-claude-code), Anthropic, 7 August 2026, updated 22 October 2026. The supplier's test of its own product. Read in full on 20 December 2026 and again on 24 December 2026.
- [*The Boundary and the Limit*](https://github.com/rolldabones/AI-Governance-Academy/blob/main/the-boundary-and-the-limit.md), Section 8; [the module](../../lean-ai.md), section 4, The owner as a queue.
- Son-U Michael Paik, LinkedIn, the Navemrya series, Part 5, 22 July 2025, and the posts of 7 September 2025, 30 April 2026 and 18 November 2026.
- On sorting the work: his LinkedIn post of 9 October 2026 (the five days are his example and not a measurement); "The Mechanism That Forgives", Substack, 2026, https://redcaps.substack.com/p/the-mechanism-that-forgives; and the [GRC Workbook](https://github.com/rolldabones/grc-workbook), on actions that can and cannot be undone. On one context at a time: "Attention Is What We Need", Substack, 25 August 2026, https://redcaps.substack.com/p/attention-is-what-we-need.

**Final Liability rests with the Human.**
