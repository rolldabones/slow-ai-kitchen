# The Pace Protocol

**Slow AI Kitchen · [Lean AI](../lean-ai.md) · a test for someone else to run · 16 December 2026 (KST) · WIP (work in progress)**

This is a design for a small experiment. Nobody has run it. The author will not run it and asks others to: he holds the thesis it bears on, and he would be a poor judge. It is written so that a person who thinks the thesis is wrong can use it.

## The one sentence it tests

At a pace above a reviewer's own calibrated rate, with the written instructions and the minutes unchanged, more items are correctly accepted and no more planted defects pass.

If that sentence is true, it counts against something that Propositions 1 and 4 of [Lean AI](../lean-ai.md#five-propositions-and-what-would-count-against-each) both lean on: that reading faster than one's own pace lets errors through. It does not refute either of them, because it has no production stage and no built-in checks. If it is false, it supports one statement only: on this task, reviewing faster cost errors. It does not test where real owners fill up, and no report of it should say so.

## What the runner decides, not the author

| Decision | Rule |
|---|---|
| The margin | How many percentage points the miss rate may rise and still count as "no more". The runner sets it, in writing, before any session. The whole curve is reported at 2, 5 and 10 points as well |
| The reviewers | The runner recruits them. They are not the author's Students, Clients or colleagues |
| The items | The runner may use the author's synthetic cases as examples of the form. The items used in the test are new |
| The key | Set by two people who did not write the items. Disputed items are removed |
| The ethics | The runner obtains whatever review and consent the law and the institution require, before the first session |

## The design

| Element | Fixed before the first session |
|---|---|
| Task | One AI-drafted sentence checked against the short source passage it rests on: accept it, or return it naming the defect |
| Items | At least 200, synthetic, with several types of defect. About a quarter carry one. The share varies by block and is not disclosed |
| Reviewers | Adults used to checking written work, taking part by consent and identified by code only. They are told that the study is about reviewing AI drafts. They are not told the hypothesis until afterwards |
| Baseline | Ten minutes at the reviewer's own pace, with unlimited supply. This sets the reviewer's rate K, and K is binding: nobody may say later that K had slack |
| Pace | Four blocks of twelve minutes at 1.0, 1.25, 1.6 and 2.0 times K, in balanced order. An item not decided in its time is recorded as not reviewed and is never counted as accepted |
| Control | A last block at the reviewer's own pace, to measure practice and fatigue |
| Held still | The written instructions, the minutes, the tool and the mix of items |
| Counted | Good items correctly accepted; planted defects accepted; defects returned with the right defect named; good items wrongly returned; items not reviewed; seconds per item |
| Main comparison | 1.25 K against 1.0 K |
| Sample | Eight pilot sessions, left out of the result, give the miss rate and its spread. The number of reviewers is computed from them and written down before the ninth. If it comes to more than the runner can recruit, the test is declared infeasible, and that is published |
| Analysis | A mixed model with reviewer and item as crossed effects and a term for the order of the blocks |

## How to read the result

1. **Against what the thesis leans on.** Correct acceptances rise by 10 percent or more and the miss rate rises by less than the margin, both at one-sided 95 percent bounds.
2. **For one sentence.** The miss rate rises, with its lower bound above zero. This takes precedence if both fire.
3. **Not tested.** Correct acceptances did not rise because reviewers let items time out. This is reported as no test and never as support.
4. **Inconclusive.** Anything else, published as such.

## What the author undertakes

While this repository is maintained, to link any result sent to him with its data and its key, whichever way it comes out. The link will say who ran it. He is not running a research program, and he promises nothing beyond the link. He will not ask for a change of design after seeing a result.

## Known weaknesses

The reviewers have nothing at stake, and owners do. The items come from one kind of task. That people miss more when hurried is expected before any data, so the likeliest result is the second, and it is the least interesting. The first result is the one worth looking for.

The design was attacked on 7 December 2026 by a separate AI agent that was told to be hostile and was given none of the reasoning. It made twelve findings. Most were fixed. Two could not be: the test is of a neighboring claim, and its reviewers are volunteers.

**Final Liability rests with the Human.**
