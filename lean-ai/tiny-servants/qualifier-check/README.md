# Qualifier check

**Slow AI Kitchen · [Lean AI](../../../lean-ai.md) · [Lean Tiny Servants](../README.md) · the first servant · 2026-12-04 (KST) · Specified; not an instrument**

The qualifier check reads one drafted sentence beside the source passage it rests on. It lists every qualifier the source carries that the draft dropped or changed: "about" that became an exact figure, "or more" that disappeared, a population that grew, a period that stretched, a "may" that became a "will". It does not rewrite the sentence and it does not judge whether the source is right. It finds; the owner decides.

It is built for one error that its author has made in public and set a rule against (his LinkedIn method, rule 3: carry the source's own qualifiers). At the Specified stage it is a card, a set of cases and the author's own pass over those cases by hand. No instruction text ships at this stage ([Two stages](../README.md#two-stages)), so nothing here is yet an instrument.

*GRC Solutions Korea is not affiliated with Anthropic, and Anthropic has not reviewed or endorsed this sample. Claude is Anthropic's product name, used here to refer to the product.*

## The card

Lines 1 to 10 are the ten-line Tiny Servant spec of [The AI Generalist](https://github.com/rolldabones/the-ai-generalist/blob/main/facilitator-guide.md), Module 3. Lines 11 to 15 are the ledger. Every ledger line is stated before the run; none is a measurement.

| Line | Field | Written |
|---|---|---|
| 1 | Purpose | List the qualifiers in a source passage that a drafted sentence dropped or changed |
| 2 | Inputs | One drafted sentence and the source passage it rests on, at most 400 words, pasted by the owner |
| 3 | Outputs | To the owner only: one row for each dropped or changed qualifier, giving the source's words, the draft's words (or "missing") and the type; or "None found"; or a stop message (line 14) |
| 4 | Boundaries | Reads the two inputs and nothing else. Never rewrites the draft. Never judges whether the source is true. Synthetic text or the owner's own drafts only; no Client data and no personal data. No tools, no files, no network beyond its one model call |
| 5 | Owner | Son-U Michael Paik, with decision rights, oversight and the power to intervene |
| 6 | Exit | Paused by not running it. Retired by removing this folder. The card and the cases are plain text and can be run by hand or on another assistant |
| 7 | Evidence | For each run: the inputs, the output, the instruction version, the model and its configuration, the date and the owner's acceptance or correction |
| 8 | Review | The owner reads every output before the sentence is used. The servant detects; the owner accepts. The two are kept apart and timed apart |
| 9 | Tier | Low at this stage: synthetic cases, output to the owner only, no action taken. When it is used on a post that cites figures, its misses carry that post's consequence, which is why acceptance stays with the owner |
| 10 | Done-when | On the cases below: every dropped or changed qualifier in the eight positive cases is listed, and nothing is flagged in the four negative cases. The critical cases are the owner's to name at Run, under [ACCEPTANCE.md](https://github.com/rolldabones/rolldabones/blob/main/ACCEPTANCE.md) |
| 11 | Unit | One sentence whose qualifier list the owner accepts as complete and correct. A list the owner rejects is refused. A stop message is unresolved and is counted apart, never as accepted |
| 12 | Means | Hypothesis, tested at Run: ordinary software compares the qualifier markers of source and draft against a fixed list (approximations, floors and ceilings, populations, comparison bases, periods, scope words, modal verbs and source status); a model is used only to judge whether a qualifier survives in other words. The smallest configuration that clears the cases is found at Run |
| 13 | Envelope | One sentence and one passage an item; at most one model call an item; a passage of at most 400 words. Time, spend and the number of items waiting for review are set at Run |
| 14 | Stop | No passage: "Unknown: source not given". A passage over 400 words: "Split the passage". A claim the passage does not carry: "Unknown: the passage does not carry this claim". A refusal is not retried by another route. Fallback: the owner checks by hand |
| 15 | Ledger | To be filled from the run: cost per accepted outcome in the owner's full-cost view; the share of that cost that was oversight; for the owner, the items, the routine minutes per item, the share of items needing a person, the minutes each of those takes and the standing hours; time to exit. The baseline is the owner's hand pass below |

No service ticket: the servant uses no tools and takes no action.

## How done is judged

The servant is a detector. Its definition of done is stated in a detector's terms: the share of dropped qualifiers it catches on the cases, and the false alarms it raises on the cases where nothing was dropped. One good run proves little; at Run the result is stated over repeated trials. The model behind this framing, and the four questions on when an agent is worth it, are from *The Little Book of Agent Engineering* (Gappy + Agents), Section 1.5. "Compounding errors" is Anthropic's phrase, in [Building effective agents](https://www.anthropic.com/research/building-effective-agents) (19 December 2024).

A detector needs a definition of good before it can be built. Rebecca Hinds, of the Work AI Institute at Glean, puts the point as knowing "what good looks like". This servant writes down one narrow piece of it: a sentence keeps its source's qualifiers.

## The hand pass

The owner checks every case by hand before any model does, with the expected answers hidden. His result is the baseline: what he caught, his false alarms and his minutes. It is one owner's self-administered record and nothing more (n = 1).

Result, 4 December 2026: 6 of 10 dropped or changed qualifiers caught, no false alarms, in 4 minutes. Three of the four misses sat beside a qualifier the owner did catch in the same sentence. The record is in [cases.md](cases.md).

## Reading note: a worked example from the record

This example is not a case. The cases stay synthetic; this one is real and shows the error the servant is for.

In a recorded talk (Conversations in Action, Imagination in Action, at about 9:44 to 10:44), figures from the *Work AI Index 2026* of the Work AI Institute at Glean were given aloud. Set beside the published report, four of eight drifted, and every drift ran one way:

| Said in the talk | The report, as published | Qualifier lost |
|---|---|---|
| About 70 percent of knowledge workers ship unchecked AI content | 69 percent of AI users admit to "botshitting", a composite of behaviors | Approximation, population and the composite definition |
| 61 percent find AI more helpful than their human colleagues | 61 percent say AI helps more with day-to-day work than their own manager | Comparison base |
| About 33 percent more coordination delegated | High-achiever managers offload 32 percent more coordination work to AI | The figure (33 for 32) and the population |
| Six and a half hours a week of botsitting | 6.4 hours a week, 37 percent of AI time | The figure, rounded up |

Sources: the report, [Work AI Index 2026](https://www.glean.com/work-ai-institute/reports/work-ai-index) (survey of 6,000 full-time digital workers in the US, UK and Australia, fielded December 2025 to January 2026, self-reported; read 30 November 2026), and the [talk](https://www.youtube.com/watch?v=i0r11t3B22w). "Botsitting" and "botshitting" are Glean's terms.

**Final Liability rests with the Human.**
