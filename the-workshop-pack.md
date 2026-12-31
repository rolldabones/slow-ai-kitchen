# THE WORKSHOP PACK

### Gate Checklists, a Facilitator Guide and Cards to Print

*A companion to the workshop in [README.md](./README.md#the-workshop), for the person who runs the room and the teams who do the work.*

**Son-U Michael Paik**
Founder, GRC Solutions Korea
[www.grcskorea.com](http://www.grcskorea.com)

| Version | Date | Status | License |
|---|---|---|---|
| v1.0.0 | 2026-12-31 (KST) | Final | CC BY-NC-SA 4.0 |

**Final Liability rests with the Human.**

> **Doctrine.** **Slow AI**, **Informed Intent** and **Final Liability** are stated once, in [DOCTRINE.md](https://github.com/rolldabones/rolldabones/blob/main/DOCTRINE.md). This pack applies them and does not vary them.

**Scope note.** This pack puts what the method already asks into a form a team can use at a table. It adds no step, gate, tier, role or rule. Where a line here and [README.md](./README.md) differ, README.md controls.

**What is in it**

- [Part One: Gate Checklists](#part-one-gate-checklists), one for each of the ten gates
- [Part Two: Facilitator Guide](#part-two-facilitator-guide), for a full day or a half day
- [Part Three: Cards](#part-three-cards), for the twelve steps and the eight roles

---

## Part One: Gate Checklists

**How to use them.** Set the risk tier before the work begins: a named human assigns it and records the reason. Then answer every line that applies to that tier. A gate passes when every such line is a yes. One no means the gate has not passed: fix it or stop. A tick records an answer and proves nothing by itself, so keep the evidence beside it.

Lines marked **T2** apply to Tiers 2 and 3. Lines marked **T3** apply to Tier 3 only. Unmarked lines apply to every tier.

### Gate 1: Definition of Done (Step 2)

- [ ] The tests were written before AI was used.
- [ ] A human set them.
- [ ] There are enough: one to three for Tier 1, three to seven for Tiers 2 and 3.
- [ ] Each test can be answered pass or fail.
- [ ] **T2** Together the tests cover substance, usability, constraints and sign-off.

**Stop if** the finish line was written after the AI output was seen.

### Gate 2: Manual First Pass (Step 3)

- [ ] At least one form of first pass exists: annotated sources, an outline or issue tree, a working thesis, estimates with their assumptions or a sketch of the structure. A light form is enough for Tier 1.
- [ ] It was made before AI was used.
- [ ] It is the team's own reading, reasoning or calculation.
- [ ] **T3** The full first pass is kept as evidence.

**Stop if** the only preparation is a prompt.

### Gate 3: Socio-Technical Context (Step 4)

- [ ] Someone has said who is affected if the output is wrong.
- [ ] **T2** The real-world setting is written down.
- [ ] **T2** The inputs relied on are listed and the weak ones are marked.
- [ ] **T2** The decision the output informs and the action that follows are named.
- [ ] **T3** The context and risk map names the escalation triggers.

**Stop if** no one can say what happens next once the output is used.

### Gate 4: Bounded AI Use (Step 5)

- [ ] The task, the tests and the first pass were in place before AI was used.
- [ ] The job given to AI is named: critic, simulator, organizer, drafting assistant or another bounded use.
- [ ] AI did not replace the first pass or expert review.
- [ ] No factual claim from AI is relied on unverified.
- [ ] AI made no consequential decision.
- [ ] The team worked at the speed at which it could verify.
- [ ] **T3** The tools and their uses are logged.

**Stop if** output is arriving faster than anyone can check it.

### Gate 5: Final Liability (Step 6)

- [ ] The Owner is a named human, confirmed from the task brief.
- [ ] The Owner has decision rights, oversight and the power to intervene.
- [ ] **T2** A Reviewer is named.
- [ ] **T3** The Reviewer, the Approver and the Owner are three different people.
- [ ] **T3** The escalation path is named.

**Stop if** no one owns the outcome.

### Gate 6: Verification and Validation (Step 8)

- [ ] A human did the review.
- [ ] The check was against something outside the model: the source text, a calculation that was run or a second reader.
- [ ] **T2** Every test in the Definition of Done was checked and its result recorded.
- [ ] **T2** The log says what was checked, what failed, what changed and what is still uncertain.
- [ ] **T3** A second review was done and logged.

**Stop if** the only check was the model's review of its own work.

### Gate 7: Human Release Decision (Step 9)

- [ ] A named human made the release decision and recorded it.
- [ ] The release states its scope.
- [ ] The Owner passed the Whiteboard Test: what was done, how and why, and what was tried and rejected, explained to an equally prepared listener with no model in the room.
- [ ] Where an agent did part of the work, three questions were answered in order: what it asked to do and was allowed to do, what the human who authorized it intended and what care was taken.
- [ ] **T2** The Reviewer signed off before release.
- [ ] **T3** The sign-off record and a remediation or rollback plan are on file.

**Stop if** the Owner cannot explain the work without the model.

**After release.** Hold the post-action review. Write the [Service Record](./service-record.md) within a day: required for Tier 3, recommended for Tier 2, optional for Tier 1.

### Gate 8: Authorized Tool Registry (Step 10)

Gates 8 to 10 are for the organization and not for a single task. They have no tier marks.

- [ ] The registry lists each authorized tool, its permitted uses, its risk tier and its prohibited uses, function by function.
- [ ] Tools that are prohibited entirely are named.
- [ ] It says which workflows may use AI without second review.
- [ ] It sets the highest tier each function may work at without escalation.
- [ ] Someone maintains it, on a stated review cycle.

**Stop if** teams are choosing their own tools and their own tiers.

### Gate 9: Competency and Authorization Record (Step 11)

- [ ] Each function has a named AI Owner.
- [ ] Each AI Operator has a training record and is authorized for named tools at named tiers.
- [ ] No tool is deployed without a trained operator.
- [ ] The escalation chain runs from the operator to a named executive.
- [ ] Reauthorization has a cycle.

**Stop if** anyone is working above the tier they are authorized for.

### Gate 10: Operational Audit and Review Cycle (Step 12)

- [ ] For each consequential AI-assisted decision the log shows the tool, the input, the output and the human who reviewed it.
- [ ] There is a procedure for AI failures, errors and misuse.
- [ ] The registry is reviewed against new rules, new risks and experience.
- [ ] Training standards are updated as tools change.
- [ ] Executives receive reports on AI use, incidents and the health of the governance.
- [ ] Every Tier 3 service in the period has a Service Record. Ten Service Records trigger a method review.

**Stop if** the policy exists and the log is empty.

---

## Part Two: Facilitator Guide

### Before the day

1. Choose one real business problem that the participants know. The exercise must produce a genuine artifact.
2. Authorize the room: which tool, which data and who supervises. No confidential or personal material goes into a tool that is not authorized for it.
3. Ask each team to name its Owner before it arrives.
4. Print the gate checklists, one set for each team, and the step and role cards. Keep Part Two for yourself.
5. Run the exercise once yourself, by hand and then with the tool. Keep one fluent answer that is wrong. You will need it at Step 8.

### What to reward

Reward clear framing, good constraints, careful review and the willingness to reject a plausible answer that is unfit. Do not reward speed. The central lesson is that the most dangerous output is often the most fluent one.

### The full day

The times are those of the [full-day agenda](./README.md#full-day-format-8-hours-including-breaks). A justified refusal to release is a good result: say so at the start.

| Time | Session | What you do |
|---|---|---|
| 09:00 to 09:20 | Opening | Say why discipline, and not access, is the problem. Each team states its task and its Owner |
| 09:20 to 10:15 | Module 1, Steps 1 to 3 | Teach with the step cards: 20, 20 and 15 minutes |
| 10:15 to 11:00 | Exercise 1 | No AI. Each team writes its brief, its tests and its first pass. Run Gates 1 and 2 |
| 11:00 to 11:15 | Break | |
| 11:15 to 12:00 | Module 2, Steps 4 to 6 | 15 minutes a step |
| 12:00 to 13:00 | Lunch | |
| 13:00 to 13:45 | Exercise 2 | Trace one plausible error into the next business decision. Then use AI inside the frame. Run Gates 3, 4 and 5 |
| 13:45 to 14:15 | Module 3, Steps 7 to 9 | 10 minutes a step. Show your fluent wrong answer at Step 8 |
| 14:15 to 15:00 | Exercise 3 | Verify one material claim and one calculation at the source and test one edge case. Run Gates 6 and 7, with the Whiteboard Test in front of another team |
| 15:00 to 15:15 | Break | |
| 15:15 to 16:00 | Module 4, Steps 10 to 12 | 15 minutes a step |
| 16:00 to 16:40 | Exercise 4 | Draft a registry entry, assign the roles and design the review cycle for the tool just used. Then change the model or remove the Owner: who can pause it, run the fallback and authorize the restart? Run Gates 8, 9 and 10 against the draft and note what is missing |
| 16:40 to 17:00 | Close | Each team presents its release decision and the reason |

### The half day

The times are those of the [half-day agenda](./README.md#half-day-format-35-hours).

| Time | Session | What you do |
|---|---|---|
| 09:00 to 09:15 | Opening | As above |
| 09:15 to 10:00 | All twelve steps | Teach from the cards. Spend the time on Steps 2, 3, 6 and 8 |
| 10:00 to 10:15 | Break | |
| 10:15 to 11:30 | One exercise, Steps 1 to 9 | 25 minutes without AI for Steps 1 to 4, 25 for Steps 5 to 7 and 25 for Steps 8 and 9 |
| 11:30 to 12:00 | Module 4 | One registry entry and one set of roles for the tool just used |
| 12:00 to 12:30 | Debrief | The four questions below |

### Questions for each step

| Step | Ask | Listen for |
|---|---|---|
| 1. Define the Dish | What decision will this support, and who owns it? | A topic offered in place of a task |
| 2. Mise en Place | What bad result does each test protect against? | Tests that nothing could fail |
| 3. Knife Work | What do you already think, and why? | "We will see what it says" |
| 4. Read the Kitchen | If this is wrong, who finds out first? | Risks to the document and not to people |
| 5. Apply Heat | What exactly is the AI's job here? | "Everything" |
| 6. Name the Chef de Partie | Who can refuse this release? | A department or a committee and no name |
| 7. Build the Plate | Which test does this section meet? | Work that no one asked for |
| 8. Taste Before Service | Which source supports this claim? | "We asked it to double-check" |
| 9. Open the Pass | What did you try and reject? | An Owner who reads from the screen |
| 10. Plan the Menu | Who said this tool could be used for this? | "Everyone uses it" |
| 11. Staff the Brigade | How do you know this operator is ready? | Attendance offered as competence |
| 12. Run the Event | Who reads the alert, and has time to respond? | A policy with no log |

### The debrief

Ask these four of every team, in this order. Write the answers down: together they are the post-action review.

1. Did the work achieve its objective?
2. Did AI help, and where?
3. Where did risk surface?
4. What control should change next time?

Then name the [common failure modes](./README.md#common-failure-modes) that you saw, by behavior and not by person.

### Before anyone leaves

Each team holds its eleven [workshop outputs](./README.md#workshop-outputs). The workshop shows that a team has practiced the method. It does not authorize anyone to operate a tool: that is Gate 9, and the organization decides it.

---

## Part Three: Cards

Print single-sided and cut along the lines. The step cards go on the table in order. Each person holds the card of the role they play.

### Step cards

| Step | Gate | On the card | It leaves behind |
|---|---|---|---|
| 1. Define the Dish | None | State the task, the audience, the deadline, the decision it supports and the Owner | Task brief |
| 2. Mise en Place | 1 | Write the pass or fail tests before AI is used | Definition of Done checklist |
| 3. Knife Work | 2 | Read, reason, calculate and sketch by hand first | Annotated sources and a first pass |
| 4. Read the Kitchen | 3 | Map who is affected, what is weak and what follows | Context and risk map |
| 5. Apply Heat | 4 | Use AI inside the frame, at the speed of human verification | Working draft or analysis |
| 6. Name the Chef de Partie | 5 | Confirm the human who answers for it. No owner, no service | Accountability record |
| 7. Build the Plate | None | Build to the tests and not to taste | Versioned deliverable |
| 8. Taste Before Service | 6 | Check it against something outside the model | Evidence and validation log |
| 9. Open the Pass | 7 | A human decides, and can explain it at a whiteboard | Decision record and post-action review |
| 10. Plan the Menu | 8 | Decide which tools, for which work, at which tier | Tool registry and deployment policy |
| 11. Staff the Brigade | 9 | Train, authorize and connect every station to an executive | Role matrix, training log and escalation chain |
| 12. Run the Event | 10 | Log, respond, review and revise | Audit log, incident record and revised registry |

### Role cards

| Role | Steps | On the card |
|---|---|---|
| Preparer | 1 to 9 | Frames the task, gathers the sources and does the first pass |
| Builder | 1 to 9 | Uses AI within the approved frame to produce the work |
| Reviewer | 1 to 9 | Checks substance, logic, completeness and fit |
| Approver | 1 to 9 | Signs off on consequential use or deployment |
| Owner | 1 to 9 | Bears final responsibility for the outcome. Never the AI |
| AI Owner | 10 to 12 | Accountable for AI-assisted outcomes in one function |
| AI Operator | 10 to 12 | Trained and authorized to use named tools at named tiers |
| Executive Sponsor | 10 to 12 | The named executive at the top of the escalation chain |

In a small team one person may hold several task roles. In Tier 3 work the Reviewer, the Approver and the Owner are three different people.

---

## Part of the Ecosystem

- [README.md](./README.md): the canonical method, with the workshop's agendas, outputs and failure modes.
- [consultant-workbook.md](./consultant-workbook.md): the thirty-day engagement, with the records a workshop starts.
- [slow-ai-cookbook.md](./slow-ai-cookbook.md): worked recipes for a team that needs a first problem.

---

**Final Liability rests with the Human.**
