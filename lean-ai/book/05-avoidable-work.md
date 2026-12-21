# Chapter 5. Avoidable Work

**Slow AI, Lean AI · Part II, The Owner's Ledger · 21 December 2026 (KST) · WIP (work in progress)**

> "That," he said softly, "is a fault worth keeping."
>
> Navemrya, "Vital Signs", 23 July 2025

A disciple of Confucius is traveling home when he sees an old man watering a garden. The man goes to the well, comes back with a jar of water in his arms and pours it into the channels he has dug. The disciple tells him about a device, a lever heavy at one end and light at the other, that would water a hundred plots in a day. The old man is annoyed, and then he laughs. He had it from his teacher that where there are ingenious contrivances there are sure to be subtle doings, and where there are subtle doings there is sure to be "a scheming mind". He knows about the lever. He would be ashamed to use it.

That is James Legge's translation of the twelfth chapter of the *Zhuangzi*, from 1891. The two characters that Legge renders as a scheming mind, 機心, can also be read more literally: a machine heart.

Many people who are uneasy about AI stop the story there. It goes on. The disciple walks thirty li in a daze and reports the meeting to Confucius, who is not impressed. The old man, he says, "knows the first thing, but not the sequel to it." He looks after what is inside himself and neglects what is outside.

I read it as two errors with a space between them. One is to refuse the lever for fear of what it does to the heart. The other is to take the lever and let it decide how much water the garden needs. Take the lever, and keep the heart.

## Doing well what nobody needs

Drucker drew the line in 1963, in the *Harvard Business Review*. Efficiency is doing things right. Effectiveness is doing the right things. He thought the confusion between them was the main problem of the manager's job, and he had no patience at all with people who did with great skill something that should not have been done.

I put the same thought more briefly in a post in March 2026: "A task without a purpose is just a very fast mistake."

AI sharpens the problem by removing a brake. Making a report used to cost a day, and the day was an argument against making it. Now the report is nearly free to make, and the cost has moved to whoever has to read it. In September 2026 I put it in a line: "A report written in seconds can still waste an afternoon." There are three kinds of work to look for.

**Work that no recipient needs.** The weekly report whose readers left in the spring. The test is to name a person and ask them which decision it supports. If nobody can be named, it is a candidate for removal, and the person with authority over the underlying obligation decides.

**Output that nobody will accept.** Drafts made because drafting is free. The founder's eight proposals were of this kind.

**Busywork made for somebody to check.** Three summaries of the same meeting, each slightly different. In my own words of November 2026: "AI should take busywork away from the Human, not manufacture more of it to check."

Drucker's remedy has a name that he used for it himself, purposeful abandonment. At regular intervals the organization asks of each thing it does whether it would start doing it today, knowing what it now knows. If the answer is no, it plans the ending.

## Where the queue goes

The last chapter recommended that drafts arrive evenly. The stronger form of the same advice is to draw them at the rate the owner can accept. A limit is set on the drafts that may wait for the owner, and the agent makes the next one only when there is room. In a factory this is the rope that ties release to the slowest station.

The rope is good practice, and it can be oversold. In the module's illustration 30 requests a day reach an owner who can review 10. Push every draft at the owner and after five days 100 are waiting. Tie release to the owner behind a one-day buffer and at most 10 are waiting. It looks as though 90 items have vanished. They have not.

| After five days | Pushed | Drawn |
|---|---:|---:|
| Requests received | 150 | 150 |
| Accepted | 50 | 50 |
| Drafts waiting for the owner | 100 | 10 |
| Requests not yet started | 0 | 90 |

The same 50 are accepted either way. The drawn week made 60 drafts where the pushed week made 150, so 90 drafts were never paid for. The requests behind those 90 have not gone. They have moved from a pile in front of the owner to a list at the door. The module ends by asking whether an enterprise removed work or merely moved it to someone less visible, and the rope has to answer that question like everything else.

I think the move is worth making, for a reason that has nothing to do with speed. A pile of finished drafts presses on the owner to let them through. A list of requests can be read by someone with the authority to say no. The rope turns a problem of reviewing into a problem of deciding. If nobody then decides, the people who asked are simply waiting somewhere the dashboard does not look.

So the rope and the refusal belong together. Someone has to own the list at the door, with the right to decline, and has to tell the people on it.

## What to leave alone

A program for removing waste is dangerous in the hands of people who enjoy it. The Navemrya line at the head of this chapter comes from a city that has solved disorder. The staff's gauge holds perfectly still there until a boy plays an uneven riff on a patched-up machine, and the auditor decides that the riff should stay.

Exploration looks like waste from outside. A morning spent on a question that turns out to be the wrong one produces nothing that can be accepted and may be the most useful morning of the month. Where exploring is the purpose, its definition of done is different: a hypothesis tested, a choice narrowed or a decision to stop. Lean AI does not put a throughput figure on it.

Some friction that looks like waste is protection. A second signature, a waiting period and a conversation with a colleague who will back you if the decision is challenged all take time and produce no document. Before any of them is removed, put the cut through the capacity test of Chapter 3.

White flour is my example. In the Netflix series *Cooked*, Michael Pollan describes what the roller mill did to bread. It gave everybody flour that was white, cheap and slow to spoil, and it took out the most nutritious part of the grain without anyone realizing. The answer was to put vitamins back in. Nobody went back for the whole grain. He is fair to industry: it can be done well or badly. His complaint is about the hurry, in which people forget to ask why the slower way was slow.

So before a step is cut, ask what else it was doing. The hour spent reading drafts may also be the hour in which somebody learns to judge them. A firm that finds this out afterwards can add back the parts it has a name for, such as a second check or a training day. It cannot add back what it never noticed losing.

## Against this chapter

People do not always know what they need until it is in front of them, and AI makes it cheap to put ten possibilities in front of them. A founder who declines every unrequested proposal may decline the one that would have made his year. This chapter's answer is partial. Make the ten possibilities if you like, and let them cost the maker's attention. The rule is about what arrives on the desk of the person who has to answer.

There is also a political difficulty that arithmetic does not touch. The report with no readers usually has an author, and it may be most of that author's job. Asking who needs it is asking something else as well. Chapter 10 comes back to who pays.

## For the owner, this week

List the recurring AI-assisted outputs that carry your name. Beside each write one person and one decision. Stop one that has neither, tell whoever made it why and see whether anyone asks for it back.

## Where each claim stands

| Claim | Kind | Rests on |
|---|---|---|
| Doing the right things comes before doing things right | Others' argument | Drucker 1963 |
| When making is cheap, the cost moves to the reader | Reasoning | Simon 1971; Chapter 4 |
| A limit on waiting drafts moves the queue and does not remove it | Arithmetic, on the example's figures | `lean-ai/tools/week.py` |
| A list that can be refused is better than a pile that presses, if someone owns the list | Hypothesis, with a recommendation | Nothing yet |
| Exploration and protective friction are not waste | Judgment | The module, section 3 |
| Before a step is cut, ask what else it was doing | Analogy, from a documentary. Not evidence about AI | *Cooked*, "Air" |

## Sources

- *Zhuangzi*, chapter 12, "Heaven and Earth", James Legge's translation (1891), read in the browser on 8 December 2026 at the [Chinese Text Project](https://ctext.org/zhuangzi/heaven-and-earth). The reading of 機心 as a machine heart is the literal one.
- Peter F. Drucker, "Managing for Business Effectiveness", *Harvard Business Review*, May to June 1963. Read at the source on 8 December 2026 in the *HBR Peter F. Drucker Reader*. Paid: described, not quoted. The term purposeful abandonment is from *Management Challenges for the 21st Century* (1999), checked on 1 December 2026.
- Eliyahu M. Goldratt, "Standing on the shoulders of giants", *Gestão & Produção* 16(3), 2009, for the rope, as the module's section 5 uses it.
- *Cooked*, episode 3, "Air", Netflix, 2016, with Michael Pollan, https://www.netflix.com/title/80022456. Watched on 19 December 2026 and checked against an unofficial transcript. Described, not quoted.
- Son-U Michael Paik, LinkedIn posts of 12 March, 24 September, 10 November and 18 November 2026, and the Navemrya series, Part 9, 23 July 2025.

**Final Liability rests with the Human.**
