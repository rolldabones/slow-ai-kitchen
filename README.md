# Slow AI Kitchen

### Method and Workshop Guide

*AI is a tool in the kitchen, not the chef.*

**Son-U Michael Paik**
Founder, GRC Solutions Korea
[www.grcskorea.com](http://www.grcskorea.com)

| Version | Date | Status | License |
|---|---|---|---|
| v3.26.1 | 2027-01-02 (KST, Korea Standard Time) | Final | CC BY-NC-SA 4.0 (see [License](#license)) |

A 12-step governed AI methodology for professional work, from individual task discipline through organizational deployment and institutional program governance, with the Enterprise AI Architecture Primer, seven derivation modules and Lean AI. It includes risk tiers, role architecture, a workshop guide and an addendum on sustained AI governance, risk management and compliance (GRC).

**In use and still changing.** The Kitchen belongs to a body of work that the author uses with Clients and keeps revising. Use is not proof, and no result is claimed from it: [How this work is used](https://github.com/rolldabones/rolldabones/blob/main/README.md#how-this-work-is-used).

It is built on one principle.

**Final Liability rests with the Human.**

---

## Contents

- [How to Use This Repository](#how-to-use-this-repository)
- [Repository Contents](#repository-contents)
- [What Slow AI Kitchen Is](#what-slow-ai-kitchen-is)
- [Five Operating Rules](#five-operating-rules)
- [Why This Works](#why-this-works)
- [The Method at a Glance](#the-method-at-a-glance)
- [Risk Tiers](#risk-tiers)
- [Roles](#roles)
- [The Twelve-Step Method](#the-twelve-step-method)
  - [Step 1: Define the Dish](#step-1-define-the-dish)
  - [Step 2: Mise en Place (Gate 1: Definition of Done)](#step-2-mise-en-place-gate-1-definition-of-done)
  - [Step 3: Knife Work (Gate 2: Manual First Pass)](#step-3-knife-work-gate-2-manual-first-pass)
  - [Step 4: Read the Kitchen (Gate 3: Socio-Technical Context)](#step-4-read-the-kitchen-gate-3-socio-technical-context)
  - [Step 5: Apply Heat (Gate 4: Bounded AI Use)](#step-5-apply-heat-gate-4-bounded-ai-use)
  - [Step 6: Name the Chef de Partie (Gate 5: Final Liability)](#step-6-name-the-chef-de-partie-gate-5-final-liability)
  - [Step 7: Build the Plate](#step-7-build-the-plate)
  - [Step 8: Taste Before Service (Gate 6: Verification and Validation)](#step-8-taste-before-service-gate-6-verification-and-validation)
  - [Step 9: Open the Pass (Gate 7: Human Release Decision)](#step-9-open-the-pass-gate-7-human-release-decision)
- [The Feast](#the-feast)
  - [Step 10: Plan the Menu (Gate 8: Authorized Tool Registry)](#step-10-plan-the-menu-gate-8-authorized-tool-registry)
  - [Step 11: Staff the Brigade (Gate 9: Competency and Authorization Record)](#step-11-staff-the-brigade-gate-9-competency-and-authorization-record)
  - [Step 12: Run the Event (Gate 10: Operational Audit and Review Cycle)](#step-12-run-the-event-gate-10-operational-audit-and-review-cycle)
- [Definition of Done for the Method Itself](#definition-of-done-for-the-method-itself)
- [The Workshop](#the-workshop)
- [Addendum: Cooking at Home](#addendum-cooking-at-home)
- [Addendum: Your Restaurant](#addendum-your-restaurant)
- [Part of the ecosystem](#part-of-the-ecosystem)
- [How to Cite](#how-to-cite)
- [License](#license)
- [Changelog](#changelog)
- [About the Author](#about-the-author)

---

## How to Use This Repository

**One professional, one task.** Read [Five Operating Rules](#five-operating-rules) and Steps 1 through 9, then cook from the [Slow AI Cookbook](./slow-ai-cookbook.md). The Cookbook stays in Tier 1 and Tier 2 and needs no org chart.

**A professional learning on your own, where work does not yet allow it.** Read [Cooking at Home](#addendum-cooking-at-home).

**A team lead or trainer.** Run [The Workshop](#the-workshop) with [The Workshop Pack](./the-workshop-pack.md). Load one of the sample kitchen prompts as the operating prompt for the exercise.

**A function or program owner.** Read [The Feast](#the-feast) and [Your Restaurant](#addendum-your-restaurant), then start the tool registry at Step 10. The [restaurant resources](./restaurant-resources.md) file collects the referenced standards; the [workforce AI literacy bridge](./federal-workforce-literacy-bridge.md) aligns the method with the U.S. Department of Labor's AI Literacy Framework (TEN 07-25).

**A Client and a consultant making a plan together.** Read [The Front of House](./the-front-of-house.md), the practical handbook for both, from the first conversation to the handover.

**A consultant or facilitator delivering an engagement.** Read [consultant-workbook.md](./consultant-workbook.md): One Workflow, Thirty Days, the engagement on one priority workflow for a named business owner, with the delivery cadence, the thirty-day calendar, six delivery instruments and twenty-six working records keyed to the steps and gates, each with a Done when line, also published one record per file under workbook/, with its [Consultant Workbook: reading index](./workbook/README.md). It changes no step, gate, tier, role or principle.

**A business owner, architect or finance reviewer asking what it costs.** Read [lean-ai.md](./lean-ai.md): the cost of one accepted outcome measured with the records the Consultant Workbook already has, and the pilot that a savings claim needs. The rest is in [Lean AI: Plan, Book, Tiny Servants and Evidence](./lean-ai/README.md): the finished book, *Slow AI, Lean AI*, the plan it was written under and one sample workflow, specified and not run.

**A reader who wants the derivations.** Read the seven derivation modules: [karpathys-kitchen.md](./karpathys-kitchen.md) (the principles derived from the technology's mechanisms), [newtons-kitchen.md](./newtons-kitchen.md) (the three doctrines as three laws of consequential motion), [coetzees-kitchen.md](./coetzees-kitchen.md) (the epistemics of the working session), [mondrians-kitchen.md](./mondrians-kitchen.md) (the doctrines and the GRCnext™ primitives seen as one composition, and the twelve steps as the method of reaching it), [wiszowatys-kitchen.md](./wiszowatys-kitchen.md) (a software architect's six-part practical reference set against the steps and gates, and the page it does not have), [my-kitchen.md](./my-kitchen.md) (the author's own place and its names: listening before naming, and what lies beneath a name) and [who-will-do-the-cooking.md](./who-will-do-the-cooking.md) (an actual kitchen, read through the Netflix series *Cooked*: what is handed on, what is lost with it and who answers for the meal). They change no step, gate, role or principle.

**A reader who has finished the method.** Follow the coda sign to [coda.md](./coda.md), *Coda: An Ode to Tom Sawyer*: the closing passage, on who the method needs the reader to be. It changes no step, gate, role or principle.

**Prefer a guided tool.** A web application at https://kitchen.grcskorea.com/ carries the twelve steps and, since 11 October 2026, the Cookbook, the sample prompts, the Consultant Workbook, the agent companion, the derivation modules (six as of the v3.3.0 rebuild of 1 November 2026), the workforce AI literacy bridge and the reference resources, in English, Korean, Vietnamese and Japanese. This repository is the text of record; the application states the release its text follows and is rebuilt from it only after a human release.

## Repository Contents

| File | What it is | Use it when |
|---|---|---|
| [README.md](./README.md) | The canonical method: principles, tiers, roles, twelve steps, workshop guide and the Your Restaurant addendum | Always; every other file defers to this one |
| [slow-ai-cookbook.md](./slow-ai-cookbook.md) | Starter Edition recipes opening with the One Sheet; each is one pass through Steps 1 through 9 for Tier 1 and 2 work | You want to run the Kitchen on a real task today |
| [sample-kitchen-prompts-compressed-builder-version.md](./sample-kitchen-prompts-compressed-builder-version.md) | Single-layer operating prompt implementing Steps 1 through 9 for GRC work (March 2026) | You want the discipline enforced inside the AI session itself |
| [sample-kitchen-prompts-two-layer-version.md](./sample-kitchen-prompts-two-layer-version.md) | Two-layer operating prompt: Steps 1 through 9 plus abbreviated Feast controls (March 2026) | You want session-level discipline with light deployment controls |
| [restaurant-resources.md](./restaurant-resources.md) | Reference standards and supervisory guidance for the Restaurant addendum (ISO/IEC 42001, NIST, MAS), with a note on certification versus substance | You are building the program governance layer |
| [federal-workforce-literacy-bridge.md](./federal-workforce-literacy-bridge.md) | Standalone module aligning the method with the U.S. Department of Labor AI Literacy Framework (TEN 07-25) for the public workforce and education systems | You are aligning training to the DOL framework for state workforce agencies, boards, grantees and colleges |
| [enterprise-ai-architecture-primer.md](./enterprise-ai-architecture-primer.md) | Companion architecture reference across ten competencies, grounded in one vendor's platform, with its own How to Cite and amendment record; perishable figures in [primer/figures.yaml](./primer/figures.yaml); on method questions this README controls | You are designing or reviewing the systems the Kitchen governs |
| [Enterprise AI Architecture Primer: reading index](./primer/README.md) | The Primer in 21 derived parts with a reading index and a section index, verified to rebuild the single file byte for byte | You want to read the Primer rather than download it |
| [Primer Workbook](./primer-workbook/README.md) | The Primer's practice set: scenario drills, the self-check bank, twenty-five artifact templates, eighteen diagrams as Mermaid sources and the enterprise vocabulary, each file rendering as it is | You want to practice the Primer or copy an artifact template |
| [karpathys-kitchen.md](./karpathys-kitchen.md) | Standalone module: twelve works by Andrej Karpathy read for what they establish about the technology's limits; an independent reading, not endorsed by its subject | You need the technical warrant for the method rather than its assertion |
| [newtons-kitchen.md](./newtons-kitchen.md) | Standalone module: the three doctrines as three laws of consequential motion in the order of the *Principia*; restates DOCTRINE.md and varies nothing | You want the conceptual warrant for the method rather than its assertion |
| [coetzees-kitchen.md](./coetzees-kitchen.md) | Standalone module: the epistemics of the human-AI working session, read through Coetzee's 2003 Nobel lecture; introduces Return to Source and Cognitive Provenance | You want to understand what working with the machine does to the person doing the work, and why the gates exist |
| [mondrians-kitchen.md](./mondrians-kitchen.md) | Standalone module: the three doctrines and the GRCnext™ primitives read as a single Mondrian composition, with the twelve steps as the method of arriving at it; states three limits of the analogy; credits Onofrio Napolitano's interactive tribute | You want to see the governed whole before building it one gate at a time, or you teach the method and need one picture of it |
| [wiszowatys-kitchen.md](./wiszowatys-kitchen.md) | Standalone module: the six-part Practical Reference of Karol Wiszowaty's *The One Minute Architect* (purpose, domain, constraints, style and debt, drawings, tests and people) read part by part against the steps and gates, with the missing page named: no instrument in the reference records the Human who answers for the system | You build, or are learning to, and want to see that the method restates what careful builders already do, and where the builder's reference stops short of Gate 5 |
| [my-kitchen.md](./my-kitchen.md) | Standalone module: the author's LinkedIn post "Names of places matter" and its first comment reworked against the steps and gates: what a name preserves, listening before naming, the owl in the overlap at Step 5, the post's three moments read against DOCTRINE.md and the comment's standard placed under Gate 6 | You want the method derived from where its author stands, or a plain account of why the machine's elegant sentences must be held to the world |
| [who-will-do-the-cooking.md](./who-will-do-the-cooking.md) | Standalone module, the last one: chewing, bread, fermentation and The Community Kitchen, taken in the order of Michael Pollan's Netflix series *Cooked* and set against the steps and gates, with five limits of the comparison | You want the whole argument in one kitchen, or a way to ask what a firm loses when it hands its judgment on |
| [know-your-ingredients.md](./know-your-ingredients.md) | Reference module for Step 4: what an AI system is made of (model and system, thresholds and review, generative harnesses, retrieval, agents and tool connections, the supply chain), the risks generative systems add, explanations and documentation as evidence, red flags and a Step 4 checklist | You are mapping an AI system at Gate 3 and need to know what is inside it |
| [the-tasting-spoon.md](./the-tasting-spoon.md) | Reference module for Step 8: turning a use case into requirements with a metric, a zone and a threshold; validity; the test plan; intervals and paired comparisons with a runnable worked example; robustness; benchmarks; red teaming; monitoring and re-validation; reading a vendor's test report | You are the Reviewer at Gate 6 for an AI system, or reading someone else's test report |
| [the-workshop-pack.md](./the-workshop-pack.md) | Companion to the workshop: a pass or fail checklist for each of the ten gates, a facilitator guide to the full day and the half day with a question for each step, and step and role cards to print; adds no rule | You are running the workshop, or you want to test a piece of work against the gates |
| [service-record.md](./service-record.md) | One-page close-out of a single service, written by the named owner within a day of release; ten records trigger a method review (Step 12) | You have released a service and are closing it out, or you are refining the method against records rather than recollection |
| [the-front-of-house.md](./the-front-of-house.md) | Handbook for a Client and a consultant to use together: twelve practical sections from the problem page to the handover, the four honest answers, the thirty days, teaching the people who do the work, reading the numbers, fees and contracts, six figures and nine pages to copy, one of them for a demonstration | You are about to plan AI work with someone else, from either side of the table |
| [consultant-workbook.md](./consultant-workbook.md) | One Workflow, Thirty Days: the delivery instrument for a bounded engagement, with cadence, calendar, six instruments and twenty-six working records with Done when lines | You are delivering the method to a Client as a bounded engagement, or training the consultants who will |
| [Consultant Workbook: reading index](./workbook/README.md) | The Consultant Workbook in 48 derived parts, one section or working record per file, verified to rebuild the single file byte for byte | You need one working sheet rather than the whole workbook |
| [take-out-delivery-and-vending-machines.md](./take-out-delivery-and-vending-machines.md) | Operating companion for AI agents: three service patterns, a service ticket and receipt keyed to Informed Intent and a stop, reconcile and hand-back procedure | You are commissioning an agent run or maintaining a reusable agent service under the existing method |
| [lean-ai.md](./lean-ai.md) | Operating module: the cost of one accepted outcome, counted once across every attempt and everyone's effort; oversight load per owner and the governed share; review as the serial fraction of Amdahl's Law, split into detection and acceptance; escapes and the cost per relied-upon outcome; the owner as a queue and the Owner's Ledger; constrained model choice as a scenario; a resource envelope in the authorization; an exit that is tested. Connects W15 to W17, F22 and F24 and adds no step, gate, tier or doctrine | You must show what an AI-enabled workflow costs per accepted outcome, or whether it survives a narrower or dearer choice of models |
| [Lean AI: Plan, Book, Tiny Servants and Evidence](./lean-ai/README.md) | The Lean AI folder, closed to additions on 24 December 2026: the plan and its log; the finished book, *Slow AI, Lean AI: The Owner's Acceptance and the Power to Stop*, with its first page, Chapters 1 to 10 and its back matter; one Lean Tiny Servant, a sample workflow, specified and not run; the pilot protocol; a pace protocol for others to run and the dated evidence behind the module, the audit and validation report of 15 November 2026 with its derived records and the scripts that rerun them | You want to read the book, are planning a Lean AI pilot or are checking what the module's evidence does and does not establish |
| [coda.md](./coda.md) | Closing passage, reached by the coda sign at the end of the twelve steps: Rush's "Tom Sawyer" and Twain's *The Adventures of Tom Sawyer* read for the person the method needs, with Rush's integration of Anika Nilles as the model for bringing AI into a going concern; adds no step, gate, tier or doctrine and is not a derivation module | You have finished the method and want to be reminded who it needs you to be |

Both sample prompts carry scope notes identifying where they deviate from the canonical method. The scope note governs. Where a prompt and this README conflict, this README controls.

---

## What Slow AI Kitchen Is

Most organizations do not fail because they lack AI access. They fail because they use AI too early, too vaguely, too fast and without enough human control. Slow AI Kitchen corrects that by imposing sequence, standards and accountability.

The method is a disciplined operating framework for using artificial intelligence in professional work without outsourcing judgment. It is designed for knowledge work, operational work and team-based decision support. It works for one professional working alone, a cross-functional team producing a shared deliverable or a corporate workshop teaching proper AI use.

It is called a kitchen because a kitchen is not a theory space. It is a production space. Ingredients must be prepared. Order matters. Heat must be controlled. Hygiene matters. Standards matter. The thing that leaves the counter must be fit to serve. And in any real kitchen, the chef (the human) is responsible for what goes out the pass. When the kitchen scales to feed an organization, the kitchen becomes a feast: planned, staffed and governed as an event, not improvised as a series of individual meals.

**Where the name Slow AI comes from.** The phrase began as a passing remark by Rory Sutherland at Nudgestock 2024. The doctrine is mine.

**Final Liability rests with the Human.**

---

## Five Operating Rules

Five operating rules follow from that principle and govern the method. They are not aspirational. They are operating constraints.

**1. Think before prompting.** AI should extend thought, not replace the initial act of thinking.

**2. Define success before producing output.** The team must know what "done" means before it starts.

**3. Use AI inside a bounded frame.** AI is introduced only after the task, constraints and context are clear.

**4. Verify before reliance.** Plausible output is not trustworthy output.

**5. Keep responsibility human.** AI can assist, draft, simulate and challenge. It does not own the decision.

---

## Why This Works

The problem with most organizational AI use is not that the tools are bad. It is that premature prompting disconnects output generation from the cognitive work that would otherwise catch its errors. When a team prompts before it has thought, the AI fills the gap, and the team inherits whatever the AI invented without having the intellectual scaffolding to evaluate it.

Slow AI Kitchen corrects this by inserting irreversible human-first steps before AI is available. By the time AI is used, the team has already formed a judgment. The AI extends that judgment rather than substituting for it.

The method does not slow AI down arbitrarily. It slows it down to the speed of human verification, which is the only speed at which AI output can be responsibly relied upon. At organizational scale, the same logic applies: the Feast steps prevent institutions from deploying tools before they have defined what governed use looks like, staffed the people who will be accountable for it and built the operational layer to detect when it fails.

---

## The Method at a Glance

The method is both a sequence and a control architecture. It operates in two registers. Steps 1 through 9 (the Kitchen) govern the production of individual and team work product. Steps 10 through 12 (the Feast) govern the organizational deployment of multiple AI tools across multiple users and functions.

Ten of the twelve steps function as gates: checkpoints that output or deployment decisions must pass before advancing. Steps 1 and 7 are pure production steps with no gate function. A gate that is skipped does not disappear; it becomes a liability.

| Step | Register | Name | Gate | Gate Function | Primary Role | Output |
|---|---|---|---|---|---|---|
| 1 | Kitchen | Define the Dish | none | Production step | Preparer | Task brief, with the named Owner |
| 2 | Kitchen | Mise en Place | Gate 1 | Definition of Done | Preparer | Definition of Done (DoD) checklist |
| 3 | Kitchen | Knife Work | Gate 2 | Manual First Pass | Preparer | Annotated sources, first-pass draft |
| 4 | Kitchen | Read the Kitchen | Gate 3 | Socio-Technical Context | Preparer | Context and risk map |
| 5 | Kitchen | Apply Heat | Gate 4 | Bounded AI Use | Builder | AI-assisted working draft |
| 6 | Kitchen | Name the Chef de Partie | Gate 5 | Final Liability | Owner (named at Step 1, confirmed here) | Accountability record |
| 7 | Kitchen | Build the Plate | none | Production step | Builder | Versioned deliverable |
| 8 | Kitchen | Taste Before Service | Gate 6 | Verification and Validation | Reviewer | Evidence and validation log |
| 9 | Kitchen | Open the Pass | Gate 7 | Human Release Decision | Approver, Owner | Decision record, post-action review |
| 10 | Feast | Plan the Menu | Gate 8 | Authorized Tool Registry | Executive Sponsor, AI Owner | Tool registry, deployment policy |
| 11 | Feast | Staff the Brigade | Gate 9 | Competency and Authorization Record | AI Owner | Role matrix, training log, escalation chain |
| 12 | Feast | Run the Event | Gate 10 | Operational Audit and Review Cycle | AI Owner, Executive Sponsor | Audit log, incident record, revised registry |

**Steps 1–9 are the kitchen. Steps 10–12 are the feast.**

---

## Risk Tiers

Not every task needs the same depth of control. A three-tier model makes the method usable in real organizations without treating a formatting task as a high-stakes audit. The tiers apply to task-level work governed by Steps 1 through 9. Steps 10 through 12 are not a tier; they are a separate organizational governance layer that applies whenever an organization deploys AI tools at any scale, regardless of which task tier dominates their work.

**Tier 1: Low-Stakes Work**
Examples: rough brainstorming, non-public internal drafts, formatting, idea generation.
Controls: abbreviated DoD; basic human review; no external deployment without verification.

**Tier 2: Moderate-Stakes Work**
Examples: internal analyses, training materials, client-facing drafts under review, process documentation.
Controls: full DoD; socio-technical context check; named reviewer; evidence log.

**Tier 3: High-Stakes Work**
Examples: decisions affecting customers, employees or regulated operations; legal, compliance or risk determinations; external representations; automation tied to action.
Controls: full Steps 1–9 method; explicit escalation path; second review; sign-off record; remediation or rollback plan.

### Tier Application Map

Tiering adjusts the depth of each gate. It never deletes a gate. These are defaults; a function may set stricter requirements through its tool registry under Step 10, never looser ones for Tier 3 work. The tier is assigned before the work begins, by a named human, with the reason recorded. In organizational use the tool registry under Step 10 sets it, and a team does not classify its own work down.

| Gate or close-out | Tier 1 | Tier 2 | Tier 3 |
|---|---|---|---|
| Gate 1: Definition of Done | Abbreviated: 1–3 pass/fail tests | Full: 3–7 tests | Full: 3–7 tests |
| Gate 2: Manual First Pass | At least one light form (sketch or outline) | At least one full form | Full first pass, retained as evidence |
| Gate 3: Socio-Technical Context | Rapid scan: who is affected if this is wrong | Documented context check | Documented context and risk map with escalation triggers |
| Gate 4: Bounded AI Use | Required | Required | Required; tools and uses logged |
| Gate 5: Final Liability | Individual is Owner by default | Named reviewer and Owner | Distinct Reviewer, Approver and Owner; escalation path named |
| Gate 6: Verification and Validation | Basic human review | Review against DoD with evidence log | Second review with evidence log |
| Gate 7: Human Release Decision | No external deployment without verification | Reviewer sign-off before release | Sign-off record; remediation or rollback plan on file |
| Service Record (close-out after Gate 7) | Optional | Recommended | Required |

---

## Roles

The method uses two distinct role sets at two different levels. Task roles govern Steps 1 through 9 and apply to individual and team work. Organizational roles govern Steps 10 through 12 and apply to the deployment and oversight of AI tools across functions.

### Task Roles (Steps 1 to 9)

| Role | Responsibility |
|---|---|
| Preparer | Frames the task, gathers sources, performs first-pass work |
| Builder | Uses AI within the approved frame to produce the artifact |
| Reviewer | Checks substance, logic, completeness and fit |
| Approver | Signs off on consequential use or deployment |
| Owner | Bears final responsibility for the outcome |

### Organizational Roles (Steps 10 to 12)

| Role | Responsibility | Task-Level Analogue |
|---|---|---|
| AI Owner | Accountable for AI-assisted outcomes within a specific function; carries organizational rather than task-specific accountability | Approver and Owner |
| AI Operator | Trained and authorized to use specific tools at specific risk tiers within their function | Builder |
| Executive Sponsor | The named executive at the top of the escalation chain; accountable for the deployment program | None; this role exists only at scale |

In a small team, one person may hold multiple task roles, except in Tier 3 work, where the Reviewer, the Approver and the Owner are distinct. In a larger team, they should be distinct. In every context, the Owner cannot be the AI.

---

## The Twelve-Step Method

### Step 1: Define the Dish

State the task clearly before work begins. Identify the objective, audience, business use, deadline, constraints and decision to be supported, and name the Owner: the human who will be accountable for the outcome. This prevents the most common failure mode: using AI to compensate for a poorly formed task. This step has no gate function; it is the act of picking up the recipe. The gate that follows it ensures the dish is worth making.

*Output: Task brief, with the named Owner.*

---

### Step 2: Mise en Place *(Gate 1: Definition of Done)*

Translate the task into 3 to 7 observable pass/fail tests (1 to 3 for Tier 1 work). These are the acceptance criteria for the work. They should cover substance, usability, constraints and sign-off. Setting these before AI is used ensures the finish line is human-defined, not machine-generated.

Typical checks: accurate enough for intended use; tailored to the intended audience; within scope; supported by evidence or logic; includes owner and review path; fit for release or action.

*Output: DoD checklist.*

---

### Step 3: Knife Work *(Gate 2: Manual First Pass)*

Before AI is introduced, the human team must do the irreversible preparation. This is the knife work: reading, reasoning, calculating and sketching that cannot be delegated without losing cognitive grip on the task. A team that has not done this work cannot evaluate AI output on the same task.

Acceptable forms: annotated source materials, a hand-written outline or issue tree, a working thesis or hypothesis list, manual estimates with stated assumptions, a sketch of the structure or decision tree. Not every task requires all forms. Every task requires at least one.

*Output: Annotated source set and first-pass draft or sketch.*

---

### Step 4: Read the Kitchen *(Gate 3: Socio-Technical Context)*

Map the real-world setting in which the output will operate. Identify affected stakeholders, dependencies, weak inputs, edge cases, escalation triggers and foreseeable harms. This is where the team stops thinking about the document and starts thinking about the system.

Key questions: What is the real-world environment? What inputs are being relied on? What decision is being informed? What action will follow? Who could be affected if the output is wrong?

Where the work is an AI system, [Know Your Ingredients](./know-your-ingredients.md) is the reference for taking it apart before mapping it.

*Output: Context and risk map.*

---

### Step 5: Apply Heat *(Gate 4: Bounded AI Use)*

Now, and only now, use AI. Use it as an amplifier, critic, simulator, organizer or drafting assistant inside the defined frame. The controlling rule: use AI at the speed of human verification, not at the speed of machine generation.

Appropriate uses: challenge testing, alternative framing, red-teaming, outline expansion, structured drafting, summarization after human review, scenario generation.

Inappropriate uses: replacing the first pass, substituting for expert review, making unverified factual claims, making consequential decisions without human judgment.

*Output: AI-assisted working draft or analysis.*

---

### Step 6: Name the Chef de Partie *(Gate 5: Final Liability)*

Before relying on any consequential AI-assisted output, confirm the accountable human named in the task brief at Step 1. The chef de partie is the station chef who owns a specific section of the kitchen and is answerable for everything that leaves it. Confirm the equivalent here: the decision owner named at Step 1, and name the reviewer, approver and escalation path for this output. If no one owns the outcome, the process stops.

This step prevents the standard institutional dodge: "the system said so."

Final Liability allocates accountability within the organization. Legal liability follows the law. The law is the floor, and accountability asks for more. That "more" is how we improve, along with the technology. Meeting a doctrine does not show that the law has been met.

*Output: Accountability record.*

---

### Step 7: Build the Plate

Convert the work into the actual deliverable: memo, checklist, workflow, briefing, presentation, policy, training asset or analysis pack. Build against the DoD, not against vague preference. Use version control where practical.

*Output: Versioned deliverable.*

---

### Step 8: Taste Before Service *(Gate 6: Verification and Validation)*

Test the deliverable against the DoD, evidence, logic, arithmetic, audience fit and operational context. Note what was checked, what failed, what changed and what remains uncertain.

This is the difference between "looks good" and "fit for use."

Gate 6 is performed by the human Reviewer against something outside the model: the source text, a calculation that actually runs, a second reader. A model's review of its own output in the same session is not verification and does not pass the gate. It may inform review; it cannot perform it.

Evidence for this rule is recorded in [Karpathy's Kitchen](./karpathys-kitchen.md#11-verifiability). Where the work is an AI system, whose fitness is a claim about rates and not one output, [The Tasting Spoon](./the-tasting-spoon.md) is the reference for testing it and reading its test reports.

*Output: Evidence and validation log.*

---

### Step 9: Open the Pass *(Gate 7: Human Release Decision)*

Make the human decision. The pass is the final counter between the kitchen and the dining room. The chef stands there, reviews every plate and approves it before service. Nothing leaves without passing the pass. Here, the human reviews the verified deliverable and makes the release decision. Release or act only within defined scope.

The release carries a test of ownership, the Whiteboard Test. The owner can stand at a whiteboard and explain to another human what was done, how and why, including what was tried and rejected, with no model in the room. If not, the work is not owned, however good the output looks. The listener must come equally prepared: an explanation no one is equipped to question is a performance, not a check. Logs show what the model did; the exchange shows whether the humans understood it.

Where an agent did part of the work, judge it by its actions and do not psychoanalyze it. Ask three questions, in this order. What did it ask to do, and what was it allowed to do? The log answers. What did the human who authorized it intend, before it ran? The authorization answers, if it was written down. What care was taken? The evidence and validation log from Step 8 shows what was checked, and the Whiteboard Test shows whether the owner can explain it. The agent's account of its own reasoning is a lead to follow and settles none of the three.

Then review the result: did it achieve the objective, did AI help, where did risk surface and what control should change next time? This post-action review is not a formality. It is the prep list for the next service, and for any organization deploying AI at scale, it is the direct input into Steps 10 through 12.

This step turns the method into a learning system rather than a one-time ritual. The service closes with a Service Record, written by the owner within a day of release; see [service-record.md](./service-record.md).

*Output: Decision record and post-action review.*

---

## The Feast

*Organizational Deployment of Multiple Tools for Multiple Users*

A single dish, well executed, is a kitchen success. Feeding an organization is a different challenge entirely. A feast requires a menu, a brigade and a plan for running the event. Steps 10 through 12 address what happens when Slow AI Kitchen scales from one team producing one deliverable to an organization deploying multiple AI tools across multiple functions, roles and risk tiers.

The governance principles do not change. The scope does. At this scale, the failure mode is no longer one person prompting too early. It is an organization deploying tools without a menu, running an event without a brigade and blaming the kitchen when the service fails.

---

### Step 10: Plan the Menu *(Gate 8: Authorized Tool Registry)*

Before deploying multiple tools across multiple users, the organization must define which tools are authorized, for which workflows, at which risk tier and by whom. A feast is not one dish repeated. It is a coordinated set of courses, each designed for its audience, its sequence and its constraints. The organizational equivalent is a tool registry: authorized AI systems, permitted use cases, risk tier assignments and prohibited uses for each function.

Key decisions: Which tools are approved for production use? Which workflows may use AI without second review? What is the maximum risk tier any function may operate at without escalation? What tools are prohibited entirely? Who maintains the registry and on what review cycle?

This step prevents the most common organizational failure: individual teams deploying whatever tool is convenient, at whatever tier they choose, without any coordinated governance layer above them.

*Output: AI tool registry and deployment policy.*

---

### Step 11: Staff the Brigade *(Gate 9: Competency and Authorization Record)*

A large event cannot run on one chef. It requires a brigade de cuisine (the structured hierarchy of kitchen roles, from executive chef down to each station) with each position staffed, scoped and accountable upward. Deploying AI across an organization requires the same architecture. Individual competence does not aggregate into organizational reliability without explicit structure.

The brigade model applied to AI deployment: each function has a designated AI Owner (accountable for outcomes in that function), AI Operators (trained and authorized to use specific tools at specific tiers) and an escalation chain that reaches a named executive. No one operates above their authorized tier. No tool is deployed without a trained operator. No operator is authorized without verified training.

Key requirements: role assignment matrix mapping functions to authorized tools and risk tiers; training completion records for each authorized operator; documented escalation chain from operator to executive; periodic reauthorization cycle as tools and risks evolve.

*Output: Role assignment matrix, training completion log and escalation chain.*

---

### Step 12: Run the Event *(Gate 10: Operational Audit and Review Cycle)*

A feast that has been planned and staffed still has to be executed. Running the event means coordinating the brigade in real time, managing exceptions as they arise, logging what went wrong and why and conducting a full debrief afterward. Organizational AI governance requires exactly this: not a policy document that lives in a folder, but an active operational layer that monitors, responds, records and revises.

Operational requirements: audit logging for consequential AI-assisted decisions (what tool, what input, what output, what human reviewed it); incident response procedure for AI failures, errors or misuse; periodic review of the tool registry against regulatory developments, new risk disclosures and operational experience; updated training standards as tools change; executive reporting on AI use, incidents and governance health. Ten Service Records trigger a method review under this step.

The event does not end when the last plate goes out. It ends when the debrief is complete, the waste log is filed and the prep list for next service is written. An organization that skips the debrief repeats the same failures under a different tool name.

*Output: Operational audit log, incident record, revised tool registry and updated training standards.*

**The rest of the Kitchen.** The addendum, [Your Restaurant](#addendum-your-restaurant), takes the method to program governance. It is one resource among many. The Cookbook, the prompts, the Consultant Workbook, the handbook for Clients and consultants, the companion for agents, the reference and derivation modules and Lean AI are listed under [Repository Contents](#repository-contents), each with when to use it.

<img src="./coda-sign.svg" alt="Coda sign" height="20"> **To Coda.** The twelve steps end here. The closing passage, [Coda: An Ode to Tom Sawyer](./coda.md), is about the person the method needs to carry them.

---

## Definition of Done for the Method Itself

If you want to know whether Slow AI Kitchen was properly applied, use this test:

- [ ] the task was clearly framed
- [ ] "done" was defined in advance
- [ ] a real manual first pass occurred
- [ ] context and downstream consequences were considered
- [ ] AI was used in a bounded way
- [ ] a human owner was identified
- [ ] the deliverable was tested before reliance
- [ ] a named human made and recorded the release decision
- [ ] the outcome was reviewed after use

For organizational deployment, add:

- [ ] a tool registry authorizes the AI system in use
- [ ] operators are trained and assigned to their tier
- [ ] an audit and review cycle is active and maintained
- [ ] every Tier 3 service in the review period has a Service Record on file

If those are not true, the method was not followed, even if AI was used productively.

---

## The Workshop

### Purpose

The workshop teaches teams how to use AI properly in the normal course of work. It is not a prompt trick session. It is not a tour of features. It is a discipline workshop. Participants leave with a completed artifact, not a slide deck.

The Workshop is a facilitation design, not a priced offering: it is Day 2 of the Academy's [Practitioner Academy](https://github.com/rolldabones/AI-Governance-Academy/blob/main/04-practitioner-academy.md) and the exercise form [The AI Generalist](https://github.com/rolldabones/the-ai-generalist), an archived edition, draws on; the Half-Day format is a variant of the same design.

### Learning Objectives

By the end of the workshop, participants will be able to:

- frame a task clearly before prompting
- define measurable completion standards
- perform a meaningful manual first pass
- assess the socio-technical context of AI-assisted work
- use AI in a bounded and purposeful way
- verify output before relying on it
- identify the accountable human
- decide whether a deliverable is fit to deploy
- build and maintain an authorized tool registry for their function
- assign brigade roles and training requirements at organizational scale
- design an operational audit and review cycle for deployed AI tools

### Module Structure

**Module 1: Foundations (Steps 1–3)**
Focus: task clarity, Definition of Done, manual cognition and first-pass reasoning.
Message: human thinking is not optional overhead. It is the control surface.

**Module 2: Governance (Steps 4–6)**
Focus: socio-technical context, pacing and bounded AI use, accountability.
Message: AI output lives inside systems. Systems create risk. Risk requires named ownership.

**Module 3: Execution (Steps 7–9)**
Focus: building, validation, decision and deployment, review and improvement.
Message: real work is not finished when text appears. It is finished when a human can defend using it.

**Module 4: Organizational Deployment (Steps 10–12)**
Focus: tool authorization and registry, brigade structure and training at scale, operational governance and audit.
Message: individual discipline does not aggregate into organizational reliability without deliberate structure. A feast without a menu, a brigade and a debrief is just a lot of cooking happening at the same time.

### Workshop Agendas

#### Full-Day Format (8 hours including breaks)

| Time | Session |
|---|---|
| 09:00 – 09:20 | Opening: What Slow AI Kitchen is and why discipline, not access, is the problem |
| 09:20 – 10:15 | Module 1 instruction: Foundations (Steps 1–3) |
| 10:15 – 11:00 | Exercise 1: Define the task, set the DoD, complete the manual first pass |
| 11:00 – 11:15 | Break |
| 11:15 – 12:00 | Module 2 instruction: Governance (Steps 4–6) |
| 12:00 – 13:00 | Lunch |
| 13:00 – 13:45 | Exercise 2: Map socio-technical context, apply AI in bounded form, assign ownership |
| 13:45 – 14:15 | Module 3 instruction: Execution (Steps 7–9) |
| 14:15 – 15:00 | Exercise 3: Build the artifact, verify and validate, open the pass |
| 15:00 – 15:15 | Break |
| 15:15 – 16:00 | Module 4 instruction: Organizational Deployment via The Feast (Steps 10–12) |
| 16:00 – 16:40 | Exercise 4: Draft a tool registry entry, assign brigade roles, design an audit cycle |
| 16:40 – 17:00 | Closing: teams present deployment decision; common failure modes; next steps |

#### Half-Day Format (3.5 hours)

| Time | Session |
|---|---|
| 09:00 – 09:15 | Opening and framing: the kitchen and the feast |
| 09:15 – 10:00 | Condensed instruction: all twelve steps, gates and roles |
| 10:00 – 10:15 | Break |
| 10:15 – 11:30 | Integrated exercise: full sequence on one real problem through Step 9 |
| 11:30 – 12:00 | Module 4 debrief: draft tool registry entry and brigade assignment for the exercise tool |
| 12:00 – 12:30 | Debrief: failure modes surfaced, accountability assigned, deployment and registry decisions |

### Workshop Exercise

Use one real business problem relevant to the participants. The exercise must produce a genuine artifact, not a simulated one. Suitable examples:

- draft a client advisory
- prepare a policy summary
- build a workflow for customer intake
- create a management briefing
- structure a risk analysis
- develop a training note

Teams work the full sequence through Step 9: define the task, set the DoD, complete the manual first pass, map the socio-technical context, use AI in bounded form, assign ownership, build the deliverable, verify it and open the pass. In Module 4, they then treat the tool used in the exercise as the subject of an organizational deployment question: would you authorize it in a tool registry, who is the AI Owner, what training would operators require and what audit event would trigger a review?

This creates behavior change, not mere agreement.

### Workshop Outputs

A properly run workshop ends with eleven tangible artifacts:

- [ ] completed task brief
- [ ] DoD checklist
- [ ] first-pass notes
- [ ] context and risk map
- [ ] AI-assisted draft
- [ ] accountability record
- [ ] validated final artifact
- [ ] short post-action review
- [ ] draft AI tool registry entry
- [ ] brigade role assignment matrix
- [ ] audit and review cycle design

Teams leave with evidence of a process, not just slides. In a Consultant Workbook engagement the task brief, DoD checklist, first-pass notes and validated final artifact are W03, W08, W09 and W13 of [consultant-workbook.md](./consultant-workbook.md); the context and risk map is W03 and W05, the accountability record W04, the post-action review W18, the tool registry entry W06, the brigade role assignment matrix W04 (roles) and the audit and review cycle design W18 (cadence), as the Workbook's Exercise 4 records them; the AI-assisted draft is the work product W13 verifies and has no record of its own.

The gate checklists, the facilitator guide and the cards to print are in [The Workshop Pack](./the-workshop-pack.md).

### Facilitator Principles

Do not reward speed alone. Reward clear framing, good constraints, quality of review, the ability to spot weak outputs and the willingness to reject plausible but unfit AI output.

The core teaching move: show that the most dangerous AI outputs are often the most fluent ones, not the most useful. Polished language is not correct analysis.

### Common Failure Modes

Surface these explicitly in every session. They are not edge cases; they are the default behavior the method is designed to replace.

- prompting before the task is clear
- treating the DoD as a formality
- skipping the manual pass
- using AI without understanding context
- failing to name an owner
- confusing polished language with correct analysis
- asking the model to check its own work and calling that verification
- deploying without evidence
- omitting post-action review
- deploying tools without an authorized registry
- assuming individual training scales without brigade structure
- treating the first deployment as the governance model and never revising it

---

## Addendum: Cooking at Home

Not every kitchen lets its cooks practice. Some employers block AI tools, issue a weak one or forbid it outright. The method still works at home, on your own time. Think of the traveler who keeps fit in a hotel room with push-ups, squats and a plank: no gym, no equipment, only the movements done properly and often. The strength comes back with you, and so do these habits when the door at work opens.

One skill carries all of them, and it needs no equipment either: draw your thinking on a sheet of paper before you ask, and explain the result at a whiteboard after.

1. **Invented ingredients only.** Use a personal account with training turned off. Cook with made-up or public material. Nothing from work comes home: no company documents, Client records or internal messages. Practice that leaks an employer's data is not practice. It is an incident.
2. **Paper first.** Before you ask, draw the problem on one sheet: the parts, how they connect, the answer you expect and what you would check first. "I don't know" counts. This is the Kitchen's Knife Work (Step 3) at home. Compare afterward. An explanation read before you have committed to anything always seems clear.
3. **Two lists.** On one, the jobs you stopped asking AI to do at work, with what you did yourself in the ten minutes after you gave up. That is the judgment nobody wrote down. On the other, what people in your role elsewhere now do routinely. Read five postings for your own job, one of them a company's first hire for it, and mark each deliverable you would today have to ask someone else to do for you.
4. **Taste before you fix.** When a result fails, do not just ask for a fix. Find the last point where the work was right and the first point where it was wrong.
5. **One judgment, made repeatable.** Take a mistake you would catch today that you would have missed in your first year. Build a small invented case that tests for it. Then move the case to an unfamiliar setting and see whether your rule survives.
6. **The smallest sanctioned experiment.** Take what works at home to your manager as one request: anonymized cases, read-only access in a test environment or an hour with the person who owns the problem. Put a date three months out on your calendar. If nothing has moved by then, you have learned something about the job as well.
7. **Whiteboard after.** When the work is done, close the model and explain it to another person at a whiteboard: what you did, how and why, and what you tried and threw away. Ask them to interrupt. If you cannot, you have not learned it yet, however good the output looks. This is the Kitchen's Whiteboard Test (Step 9), and it is the habit that shows at work first.

**What the practice is for.** The work you are practicing toward is changing as well, and three things are worth learning early, at home, on invented work. More agents are not more evidence: several copies of one model that agree have still read the same material once, so each added agent has to earn its place by trying a different approach, reading something the others have not or producing a piece the others can build on. Long runs fail where a correction has no home: write each decision where the next session will find it, and keep what was approved apart from what merely arrived last. Choose the model by the task, not by habit, and remember that a second model repeating the first one's conclusion has not checked it.

Keep a short note for each attempt: what you used to need help with, what you can now do, how you checked it and what almost got past you.

Habits 1 to 6 adapt advice from Nate B. Jones, ["Why the Best AI Users Keep Pulling Away"](https://natesnewsletter.substack.com/p/ai-at-work-falling-behind), Nate's Newsletter (Substack), 15 December 2026. The paragraph on what the practice is for draws on three more of his posts: ["AI Swarms Are Overhyped. Here Is What They're Actually Good For."](https://natesnewsletter.substack.com/p/when-to-use-multi-agent-ai) (10 December 2026), ["OpenAI Has AI Working While Its Engineers Sleep"](https://natesnewsletter.substack.com/p/long-running-ai-agents) (20 November 2026) and ["The Next AI Breakthrough Could Get Bad Reviews"](https://natesnewsletter.substack.com/p/judge-ai-models) (23 November 2026). All four are subscriber posts, described and not quoted. The sheet of paper in habit 2, the Whiteboard Test of habit 7, the account-hygiene line in habit 1 and the mapping to Steps 3 and 9 are this repository's. This addendum changes no step, gate, role or principle.

---

## Addendum: Your Restaurant

*Sustained Institutional Deployment of AI*

Slow AI Kitchen is a method for producing governed AI-assisted work. The Feast extends it to organizational deployment. But both are episodic: a task, a project, an event. They are not a permanent institution.

Running your restaurant is different. A restaurant has a fixed address. It opens every day. Its Clients return and remember. Its staff turn over. Its menu must evolve. Regulators inspect it on a schedule it does not control. Its reputation compounds (in both directions). A single bad service does not close a well-run restaurant. A pattern of bad services does.

The difference between running a feast well and running a restaurant well is the difference between project governance and program governance. The twelve-step method and its feast extension will not, by themselves, sustain an AI program at institutional scale. That requires a permanent governance, risk management and compliance architecture built on five pillars.

### 1. Governance Structure

A restaurant needs an owner, a head chef, a floor manager and clear lines of authority. An institutional AI program needs the same: a named executive accountable for the AI program, a governance body with authority to approve and revoke tool authorizations, defined escalation paths that function in practice and board or senior leadership oversight where the risk profile warrants it. Governance is not a policy document. It is a set of humans with authority, accountability and the information they need to exercise both.

### 2. Risk Management Framework

A restaurant assesses risk continuously: ingredient quality, allergen exposure, equipment failure, staff error, supply chain disruption. An institutional AI program requires the same ongoing discipline. Risk assessments must be conducted before new tools are deployed, updated when tools or use cases change and reviewed on a defined cycle. The tool registry from Step 10 is a starting point, not a substitute. A risk management framework identifies what could go wrong across the entire program, prioritizes it and assigns remediation owners. The NIST AI Risk Management Framework provides a structured, jurisdiction-neutral approach to this work: its Govern, Map, Measure and Manage functions map directly onto the program governance obligations described here. Risk that is not actively managed defaults to the person holding liability when something fails.

### 3. Regulatory Compliance

A restaurant operates under health codes, labor law and food safety regulation. It does not choose which inspections to prepare for. An institutional AI program operates under an expanding and jurisdiction-specific body of AI regulation: the EU AI Act, data protection frameworks and sector-specific obligations in financial services, healthcare and employment. Compliance is not a one-time assessment. It is an ongoing obligation that must be mapped to the program, owned by a named function and updated as the regulatory landscape shifts. Regulatory change is not a surprise event. It is a scheduled cost of operating at institutional scale.

### 4. AI Lifecycle Management

A restaurant does not serve the same menu indefinitely. Ingredients change. Suppliers fail. Dishes are retired. The menu is revised. An institutional AI program must manage the full lifecycle of each deployed system: initial authorization, version tracking as models and tools are updated by vendors, performance monitoring for drift or degradation, incident response when outputs fail and formal decommissioning when a tool is retired or replaced. ISO/IEC 42001, the international standard for AI management systems, provides a lifecycle framework purpose-built for this work, covering design, development, deployment, monitoring and continual improvement of AI systems within a governed institutional structure. A tool that was fit for deployment in year one may not be fit in year two. Lifecycle management is the discipline that catches the difference before a Client does.

### 5. Continuous Improvement

A well-run restaurant debriefs every service, adjusts its prep, retrains its staff and revises its standards. The post-action review in Step 9 and the operational debrief in Step 12 are the correct instincts at task and event scale. At program scale, those instincts must be institutionalized: a regular review cycle for the governance framework itself, a mechanism for surfacing and acting on lessons from incidents and near-misses, updated training standards as tools and risks evolve and a clear process for incorporating regulatory and technological change into program design. Continuous improvement is not a quality aspiration. It is the mechanism that keeps the program calibrated to reality rather than to the assumptions made at launch.

---

These five pillars are not a checklist. They are a description of what a permanent institution requires to operate AI responsibly over time. The twelve-step method teaches the discipline of the kitchen. The feast teaches how to scale it to an event. Your restaurant is what you build when the events become a way of life. The [restaurant resources](./restaurant-resources.md) file in this repository collects the referenced standards and explains which are load-bearing and which are signals.

No method, framework or audit standard removes the obligation to govern. It can only make governance easier to see, easier to assign and harder to avoid. The pillar that holds up every other pillar is the one the twelve-step method places at the center of every step: a named human who owns the outcome and can be held to account for it.

*The kitchen teaches discipline. The feast teaches scale. The restaurant teaches permanence.*

---

## Part of the ecosystem

This method is one component of a larger body of AI governance, risk management and compliance work. The canonical map of all repositories is [ECOSYSTEM.md](https://github.com/rolldabones/rolldabones/blob/main/ECOSYSTEM.md) in the profile repository.

The three doctrines are used in this repository as stated in [DOCTRINE.md](https://github.com/rolldabones/rolldabones/blob/main/DOCTRINE.md), the account's single normative statement; where this repository compresses a doctrine, it uses the short forms of [DOCTRINE.md section 8](https://github.com/rolldabones/rolldabones/blob/main/DOCTRINE.md#8-short-forms).

Nearest neighbors:
- [definition-of-done](https://github.com/rolldabones/definition-of-done) (archived edition): the depth companion to Gates 1, 6 and 7
- [origami-method](https://github.com/rolldabones/origami-method) (archived edition): the workflow-design discipline within this method's larger arc; use it to turn a recurring Kitchen task into a repeatable, gated workflow
- [grc](https://github.com/rolldabones/grc) (archived edition): the working method on the OCEG spine; the Feast's tool registry, tiers and escalation chains map to the GRCnext™ primitives as a Service inventory, Tolerances and Switches, run as an engine in GRCnext-Copilot
- [grc-workbook](https://github.com/rolldabones/grc-workbook): the module-by-module instrument for building the permanent governance, risk management and compliance capability the Restaurant addendum describes
- [the-ai-generalist](https://github.com/rolldabones/the-ai-generalist) (archived edition): the one-day corporate workshop that compresses this method for a general professional audience

Entries marked archived edition are dated editions that receive no corrections; [DISPOSITION.md](https://github.com/rolldabones/rolldabones/blob/main/DISPOSITION.md) lists them.

---

## How to Cite

> Paik, Son-U Michael. *Slow AI Kitchen: Method and Workshop Guide*, v3.26.1. GRC Solutions Korea, 2027. https://github.com/rolldabones/slow-ai-kitchen

A machine-readable citation is in [CITATION.cff](CITATION.cff).

---

## License

This repository, including the method and all companion files, is licensed under the Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International License (CC BY-NC-SA 4.0). You may share and adapt this material for non-commercial purposes provided you give appropriate credit, indicate if changes were made and distribute your contributions under the same license. Commercial use requires the author's prior written permission.

Commercial use, including a Client's use in its own operations, is set out in [LICENSING.md](https://github.com/rolldabones/rolldabones/blob/main/LICENSING.md).

Suggested attribution: "Slow AI Kitchen by Son-U Michael Paik, GRC Solutions Korea, licensed under CC BY-NC-SA 4.0."

Quotations and other third-party materials identified in a file's own conventions remain the property of their owners and are excluded from this grant.

Full license text: https://creativecommons.org/licenses/by-nc-sa/4.0/

---

## Changelog

Current version: **v3.26.1 (2027-01-02)**.
Minor release: The Workshop Pack, with checklists for the ten gates, a facilitator guide and cards to print. From 1 January 2027 the Kitchen is maintained, not extended.
The full version history is in [CHANGELOG.md](./CHANGELOG.md).

---

## About the Author

Son-U Michael Paik is an attorney, AI auditor and architect with more than 25 years of experience designing risk and compliance systems for cross-border institutions in regulated, high-stakes sectors across Asia, Europe and the United States. He is the former General Counsel of BABL AI, a global AI audit provider, and the Founder of GRC Solutions Korea. He holds a Juris Doctor from Columbia Law School, a Master of Business Administration from the Yale School of Management and a Bachelor of Arts in Economics from Syracuse University, is admitted to the New York Bar and holds AI audit certifications from BABL AI and ForHumanity, including certifications under the EU AI Act, GDPR and the Digital Services Act.

**GRC Solutions Korea:** [www.grcskorea.com](http://www.grcskorea.com)
**LinkedIn:** [linkedin.com/in/sonupaik](https://linkedin.com/in/sonupaik)

---

*AI is a tool in the kitchen, not the chef.*

**Final Liability rests with the Human.**
