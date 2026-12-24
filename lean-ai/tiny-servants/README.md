# Lean Tiny Servants

**Slow AI Kitchen · [Lean AI](../../lean-ai.md) · sample workflows for the workplace · 2026-12-24 (KST) · one specified, none run**

**Tiny Servants** are narrow AI services with one purpose, clear boundaries and a named owner, which do one useful task well and then stop ([profile README](https://github.com/rolldabones/rolldabones#definitions)). A Lean Tiny Servant is a Tiny Servant published with its ledger: what one accepted outcome costs, what it asks of its owner and how it stops. A Servant of this kind is a tool with a named owner. It is not a person and should not be taken for one.

This folder was set up to hold the Servants as they were built, one at a time, under the [plan](../PLAN.md), which closed on 24 December 2026. Each is a small workflow for a real kind of work, written so that a reader can read every instruction, run it and check the result. The first, the [qualifier check](qualifier-check/README.md), is specified; none has been run.

*GRC Solutions Korea is not affiliated with Anthropic, and Anthropic has not reviewed or endorsed these samples. Claude is Anthropic's product name, used here to refer to the product.*

## The card

Every Servant carries one card. Lines 1 to 10 are the ten-line Tiny Servant spec, unchanged, as [The AI Generalist](https://github.com/rolldabones/the-ai-generalist/blob/main/facilitator-guide.md) gives it in Module 3: purpose, inputs, outputs, boundaries, owner, exit, evidence, review, tier and done-when. Lines 11 to 15 are the ledger.

| Line | Field | Write |
|---|---|---|
| 11 | Unit | The accepted outcome; how refused, abandoned and unresolved cases are counted |
| 12 | Means | What ordinary software does, what a model does and the smallest configuration that clears the cases |
| 13 | Envelope | Maximum attempts, tool calls, time and spend; where each limit is enforced |
| 14 | Stop | The abnormalities it detects, what it does at each and the fallback |
| 15 | Ledger | Cost per accepted outcome and which cost view it is; the share of that cost that was oversight; for the owner, the items, the routine minutes per item, the share of items needing a person, the minutes each of those takes and the standing hours; time to exit |

The card is the specification, not the authorization. A Servant that uses tools also carries the [service ticket](../../take-out-delivery-and-vending-machines.md#write-the-ticket), and a human who meets the five authorizer conditions of [Informed Intent](https://github.com/rolldabones/rolldabones/blob/main/DOCTRINE.md#2-informed-intent) authorizes it before it runs.

## What makes one lean

The test is the author's: "AI should take busywork away from the Human, not manufacture more of it to check." Six things serve it.

- **By hand first.** A person does the task on the cases before any model does, so that done and its abnormalities can be defined.
- **Ordinary software where a rule can be stated.** A model is used only where the work needs judgment, and then in the smallest configuration that clears the cases.
- **The check comes before the person.** Each step carries its own test, so that the owner's minutes go to the cases that need a person.
- **It stops.** At an abnormality it stops and says why. A refusal is a stop and is not retried by another route.
- **Only what is needed.** When there is nothing to report, it reports nothing.
- **It can leave.** The instructions are plain text and the cases are kept outside any provider, so the Servant can be run elsewhere or by hand.

## Two stages

1. **Specified.** The card; the definition of done as pass or fail cases with literal, synthetic inputs; a first pass by hand on those cases; the service ticket where tools are used. No instruction text ships at this stage, so nothing is yet an instrument.
2. **Run.** The instruction text and any script; a tests file with its critical cases named; one logged run, with the ledger filled from it; the status under [ACCEPTANCE.md](https://github.com/rolldabones/rolldabones/blob/main/ACCEPTANCE.md), stated here and in the account's instrument table.

A Servant that fails its run ships as not accepted, with its failures disclosed, and the failed run stays in the record.

## The slate

The Servants are ordered by how many of the owner's minutes each one takes off finding errors, not by how much each one produces (the author's ruling of 1 December 2026). Each helps the owner check AI output; none produces work of its own.

| Order | Servant | What it does | Model |
|---|---|---|---|
| 1 | Qualifier check | Lists the qualifiers a drafted sentence dropped or changed from its source | Only to judge whether a qualifier survives in other words |
| 2 | House-style check | Checks length, the house punctuation rules, the GRCnext™ form and the closing line | None |
| 3 | Pointer check | Opens every link and citation in a draft and confirms that the quoted words appear on the page | One bounded call, for matching |
| 4 | Owner's Ledger | Prints one owner's week in three columns: time, acceptance and flow | None |

The first is a drafting check its author is qualified to accept or refuse: a dropped qualifier is a legal drafting error as much as a writing one, and an hour of oversight counts only from someone who can judge the work. The order and the names are working ones.

Later, the kinds of work that vendors now package for whole job functions, as mapped in [*Claude's Plugin Families and The Slow AI Kitchen*](https://github.com/rolldabones/AI-Governance-Academy/blob/main/claude-plugin-families-and-the-slow-ai-kitchen.md): non-disclosure agreement (NDA) triage, vendor review, reconciliation check, ticket triage, production report and weekly status summary. That map is a reading of published files, and its Section 12 says so: nothing was run.

## Rules

1. **Written from scratch.** No Servant adapts a vendor's published instruction files. The kinds of work are common, and the text is the author's, under this repository's license.
2. **Plain text.** The instructions can be read by a person and by any assistant, and the checks are code that needs only a standard library. The first runs are made on Claude, and each run record names its configuration.
3. **Synthetic data only.** No Client data and no personal data is used in a case, a run or a record here.
4. **A case drawn from Client work appears only with the Client's written consent,** anonymized and as derived figures. No Client data is kept in this repository.
5. **Tested, and the record kept.** Each Servant's cases, runs, results and failures stay with it, and the [book](../book/README.md) lists them as its appendices.
6. **No doctrine.** A Servant applies the Kitchen's method and adds no step, gate, tier, role or rule.

## Index

| Servant | Stage | Status |
|---|---|---|
| [Qualifier check](qualifier-check/README.md) | Specified, 4 December 2026 (unit 3) | Not an instrument: no instruction text ships at this stage |

**Final Liability rests with the Human.**
