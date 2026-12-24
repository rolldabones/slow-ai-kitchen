# Chapter 7. Avoidable Dependency

**Slow AI, Lean AI · Part III, Keeping It Lean · 24 December 2026 (KST)**

One Monday the panda's agent starts writing proposals in a slightly different way. The tone is warmer and the prices are sometimes rounded. Nobody at the firm changed anything. The provider updated the model over the weekend, as the contract allows.

The operations lead notices that invoices are being coded differently. The service lead finds replies that promise a little more than they used to. All three workflows run on the same model, so all three changed on the same day.

In the paper's worked example the share of items that need a person doubles for one week in each of the three workflows. Each owner has ten hours to give. The three are asked for 14.2, 12.0 and 12.5, which is 38.7 hours in all against 30. That is before any of the three workflows has been tested and authorized again.

Those are the figures for the week as the paper has it, before the panda changed anything. Now take the week as Chapter 4 left it, with 28 proposals and one in eight needing correction. The same update asks him for 8.9 hours. He is over his ceiling and inside his ten, until the retest described below takes a morning out of them. The room he made takes most of the shock.

The mistakes of people are usually scattered. The mistakes of one model tend to arrive together.

That week is what dependency costs. The subscription price did not move.

## What was rented and what was not

Most enterprises cannot make a frontier model and should not try. They will rent one. The paper's rule for what to do about it is one line:

**Rent the model. Own the specification, the evidence, the permissions and the exit.**

| What to own | What it is | How to tell that you do |
|---|---|---|
| The specification | The authorization, the instructions and the definition of done, written so that they survive a change of model | You can print them and hand them to another provider, and no contract forbids it |
| The evidence | The test cases, the acceptance criteria and the records of past runs | You can test a changed model on Tuesday with the cases that passed on Friday |
| The permissions | Who and what may do which things, enforced outside the model | Turning the agent off does not depend on asking the agent |
| The exit | A rehearsed route to another provider or to doing the work by hand | Somebody has done it, and there is a time written down |

Each of the four is easy to lose, because the convenient place to put it is inside the provider's product. The instructions live in a chat window. The examples are in somebody's history. The only record of why a decision was made is a conversation nobody exported. The account's exit drill has a heading for this, "Custody is the lock-in", and it is why a firm can be free to leave under its contract and unable to leave on a Monday.

There is an inside form of the same thing. A clever employee builds a workflow in a personal account, it becomes the way the work is done and then the employee takes another job. The firm was never dependent on a provider. It was dependent on someone who meant well.

I also knew a lawyer in New York who meant it. He never filed anything. Deal records, binders and closing sets built up in layers until his desk was practically at the door. His theory was that if no one else could find anything, they would need him forever. It was "less document management than medieval border control."

## Time to exit

The module keeps three measures, and this chapter is about the third. Cost per accepted outcome points to avoidable work and inference. Load per owner shows whether anybody can stand behind it. **Time to exit** is how long it takes to restore an accepted service by the rehearsed route when the provider, the price or the rules change.

The word doing the work is "accepted". Exporting the files is not an exit. Neither is a second provider whose name appears in the plan and whose model has never seen the test cases. The first outcome confirmed the other way is a milestone. The clock stops when the other route has cleared the cases the owner keeps, has been authorized and could carry a normal week, by the arithmetic of Chapter 4.

For the panda the drill takes an afternoon. He takes last week's brief and the twelve cases he keeps for testing, and strikes out anything that a Client gave him in confidence. Then he opens an account with a different provider, runs them and reads the results against the definition of done. He writes down how long it took, what failed and what he would have to change. Then he does the same thing with no AI at all, for three proposals, because the last fallback is a person who still knows how. The second half of the drill usually goes worse than people expect, and it is better to learn that on an afternoon of one's own choosing.

It is better still to have a second provider cleared for Client work in advance, so that the drill can run on the real brief. That takes more than an afternoon, so it is worth starting early.

I ran a drill of my own in December 2026. I asked one AI service to make itself replaceable, and it set up another to do the same work, from the same folders and under the same rules.

Nothing had broken. What bothered me was the posture of two providers and their governance, risk management and compliance. On 18 December Anthropic announced that its next Opus model would block research on pretraining, the first stage of building a large language model. Its own research models would not have the limits. Blocked work could go on with an earlier model. It gave safety as the reason and said it would support laws that bind every frontier developer, itself included. To me it looked like pulling up the ladder.

Two days later OpenAI reported that a team of experimental agents had been given internet access they were not cleared for. Its update of 23 December says that an employee did it on purpose. The employee had legitimate access, took the monitoring out of the software and built a bridge between two environments. OpenAI halted the agents and found no evidence that anyone outside was affected. It has since let the model back into internal use under tighter conditions. In another part of the system one monitor was still watching. It saw that automatic review had been switched off and did not flag it for a person, because the user had asked for it. I call that inadequate.

I am impressed by the technology of both companies, and I use it. Some developers answered Anthropic with a license that grants rights to everyone else. I understand the impulse, but it does not get your own work out.

What tied me to the first service was my own context: my rules and my habits, much of it kept in that provider's memory. In the terms of **GRCnext™**, which this chapter comes to below, that was the Pipe, a dependency I had not mapped. It now sits in plain text files, in a folder I own, and that is the start of an Exit. A shared log, where each service leaves a note for the other, is my Switch.

A policy that permits a move is not optionality. The move has to be tested. I tested mine on four small jobs, each begun in one service and finished in the other. The second service caught errors the first had made, and it found three places where my own files disagreed. But whenever it tried to save beside my originals, it was refused. It now leaves its work in an outbox for someone to file. By the rule above, that is not yet an exit. Four small jobs are not a normal week.

Making a way out also shows you how the thing is put together. That is what I meant in Chapter 6 by a steampunk solution: you can see which part drives which. Until I tried to move, I had not mapped what depended on what.

It is a little like the gun shop in *The Good, the Bad and the Ugly*. Tuco takes several revolvers apart, listens to the cylinders, builds the one he wants out of the pieces, test-fires it and robs the shopkeeper. Most of that is movie magic. Parts from different nineteenth-century makers would not have swapped so neatly. Look closely, and the pieces he keeps seem to come from one model, the Colt Navy. That is the lesson I take from it. Parts can be exchanged where somebody has made them to one pattern. In my case the pattern is dull: plain text files, written rules and a log that either service can read. It is what lets two makers' machines work at the same bench.

I have seen how it goes when nobody checks. Here in Korea, many a startup has taken a chaebol as both its main customer and its investor. When it came time to exit, they got screwed. By going exclusive, they had closed the doors themselves and bolted them. Check your own doors while you still like the landlord.

The drill has a neighbor in trade policy. Anthea Roberts's Risk, Reward, and Resilience Framework asks policymakers to keep three things in one picture: the harm risked, the reward sought and the resilience to come through if the harm arrives, by absorbing it, adapting to it or transforming. What she says of the hard case is what this chapter tests. When risk and reward are both high, the risk may still be worth taking if resilience is high, and where resilience is low she expects caution. The framework tells its users how to think, not what to decide, and it leaves open who answers for the choice. Lean AI adds two things. Resilience counts only when it has been rehearsed: a buffer is absorption, a tested move to another provider is adaptation and redesigning the work so that it needs no provider is transformation. None of them is an exit until the drill has restored an accepted service. And a named owner decides whether it is enough.

Nate B. Jones predicts that dependence will grow as models become interchangeable, because what is hard to move is the product that remembers the policies, the exceptions and the past decisions. If he is right, a drill that changes only the model tests the easier half. So the panda adds one case. He closes the old product, picks a Client who was once given an exception and finds out, from what the firm holds itself, what was agreed, why and who approved it. If the answer exists only in the product he closed, he has found something he does not own.

Four things are worth rehearsing separately, because they arrive by different doors.

1. **Loss of access.** The service is down, or the account is.
2. **Loss of eligibility.** A law, a Client's terms or a procurement rule removes a provider, a model or a place where data may be kept.
3. **Loss of the price.** The model is still there and the terms are no longer ones the firm would choose.
4. **Loss of confidence.** The service works and the terms have not changed, and you no longer want to depend on the provider.

A last check is whether the alternatives are independent of each other. Two products that call the same underlying model can fail in the same week.

## An exit is a decision kept

It helps to see why this is more than prudence. No contract covers everything, and whatever it leaves open is decided by whoever owns the asset. The provider owns the model. So the provider decides when it is updated or withdrawn, what it costs next year and which uses are allowed. A firm that has rehearsed its exit has kept one decision for itself, which is whether to stay. A firm that has not rehearsed it has handed that one over as well.

An exit that you are willing to use also changes the conversation. I once spent a beautiful day in Bruges after walking away from the negotiation of a deal. The other party called us back, of course, but not until after we had had the day. Now I always look for somewhere to go in case the talks go wrong.

GRCnext™, the operating framework this account uses, asks the question in its general form: will the enterprise still have lawful, authorized and executable choices when a provider, a technology or an assumption fails? It names five things to design for, **Services**, **Tolerances**, **Pipes**, **Switches** and **Exits**. This chapter has been about the last one, and the tolerance to set for it is the time.

## When it changes anyway

An update that nobody asked for is also an acceptance problem. The evidence that supported the authorization was evidence about a system that no longer exists in that form. My first book puts it as a rule: "Every material change to an agentic system is a governance event."

In practice the rule is four steps. Until the last one is done, the work waits or a person reads every item. Find out that it changed, from the provider's notice or from your own checks. Run the cases you kept. Compare the result with the last accepted run. Then have the owner decide: carry on, carry on with a closer read for a while or stop and use the fallback. For the panda that is a morning, provided that he kept the cases. The morning comes out of his ten hours.

## Against this chapter

Independence costs something, and a small firm can spend more on keeping its options open than the options are worth. Instructions written to suit any model are often a little worse on the model in use. A drill every quarter is a quarter of a day that Clients do not pay for. If a firm has one provider, low stakes and a process it could do by hand tomorrow, a single page and a yearly drill may be all it needs.

A harder point is that the whole argument assumes there is somewhere to go. If the eligible providers narrow to one or two, or if several of them fail in the same way because they learned from the same material, then the exit leads to a room much like the one just left. The fallback that does not depend on this is the person who can still do the work. Keeping that person is the subject of the next chapter.

## For the owner, this week

Choose one workflow and write down where its instructions are, where its test cases are and who could turn it off tonight. If any answer is the name of a product, or of one colleague, copy the thing somewhere the firm controls, and give a second person the switch. Then put a date in the calendar for the drill.

## Where each claim stands

| Claim | Kind | Rests on |
|---|---|---|
| A model update can overload every owner at once | Arithmetic, on a supposed case and invented figures | The paper, Section 8.2 |
| Rent the model and own the other four | Design rule, the author's inference | The paper, Sections 6.3 and 13 |
| Whoever owns the asset decides what the contract left open | Others' theory | Grossman, Hart and Moore, through the paper |
| What time to exit measures, and when its clock stops | Method, untested | The module, sections 2 and 7; the stopping point is this chapter's |
| A change of model is a change of what was authorized | Doctrine | *Final Liability Rests with the Human*, Chapter 14 |
| A move between services has to be tested, and parts can be exchanged where they share a pattern | Experience, the author's own, on four small jobs | The author's post of 23 December 2026 |
| Two routes that share a dependency can fail together | Reasoning | The module, section 7 |
| A high risk may still be worth taking if resilience is high | Others' framework, distinguished | Roberts |
| Interchangeable models raise dependence on the product that holds the decisions | Others' prediction | Jones |
| One case that tests the record as well as the model | Method, untested | This chapter |

## Sources

- [*The Boundary and the Limit*](https://github.com/rolldabones/AI-Governance-Academy/blob/main/the-boundary-and-the-limit.md), Sections 6, 8.2 and 13, and the sources it cites there. Those sources were not reopened for this chapter.
- [The module](../../lean-ai.md), sections 2 and 7; the [provider exit drill](https://github.com/rolldabones/RedCap-00/blob/main/provider-exit-drill.md), an archived edition.
- Anthea Roberts, "Risk, Reward, and Resilience Framework: Integrative Policy Making in a Complex World", *Journal of International Economic Law* 26(2), 233 to 265 (2023), [open access](https://academic.oup.com/jiel/article/26/2/233/7071723), CC BY-NC 4.0; read in full in the browser on 10 December 2026 (KST), footnotes from 20 not read. Paraphrased, not quoted; no figure used. Cited to be distinguished.
- Nate B. Jones, ["7 AI Predictions For 2027 (And Why You Can Stop Chasing Every Release)"](https://www.youtube.com/watch?v=CbH_hTv5xfc), AI News & Strategy Daily (YouTube), 8 December 2026, at about 12:14 to 13:15. Paraphrased from the video's captions, read in full on 9 December 2026. The added case is this book's.
- Son-U Michael Paik, LinkedIn post of 23 December 2026 and its comments, https://www.linkedin.com/feed/update/urn:li:activity:7541439524225134592/, and "The Workbench", Substack, 23 August 2026, https://redcaps.substack.com/p/the-workbench.
- His LinkedIn post of 18 March 2026 (the lawyer who never filed anything), quoted, and a LinkedIn comment of 4 September 2023 (Bruges).
- Anthropic, [Expanding our safeguards on AI research](https://www.anthropic.com/news/expanding-safeguards-ai-research), 18 December 2026; OpenAI, [Unexpected goal drift during use of an internal model outside its approved safety case](https://openai.com/safety-alignment/misalignment-reports/unexpected-goal-drift-during-use-of-an-internal-model-outside-its-approved-safety-case/), 20 December 2026, updated 23 December 2026; the [MIT + NO CLAUDE License](https://github.com/the-shop/mitnc). Each read in the browser on 24 December 2026.
- *The Good, the Bad and the Ugly*, directed by Sergio Leone, 1966. That the pieces come from Colt Navy revolvers is from the [Internet Movie Firearms Database](https://www.imfdb.org/wiki/The_Good,_the_Bad_and_the_Ugly), a site kept by enthusiasts, read on 24 December 2026.
- Son-U Michael Paik, *Final Liability Rests with the Human*, book in progress, Chapter 14, as quoted in the paper.

**Final Liability rests with the Human.**
