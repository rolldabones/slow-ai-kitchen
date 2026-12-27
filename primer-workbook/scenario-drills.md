# Scenario Drills

*Primer Workbook, slow-ai-kitchen v3.0.0. Moved from the Enterprise AI Architecture Primer v1.0.0, Appendix C, on 18 October 2026, so that the Primer is a reference and this folder the practice set; text unchanged except the corrections itemized in the slow-ai-kitchen CHANGELOG; section references are to the [Primer](https://github.com/rolldabones/slow-ai-kitchen/blob/main/enterprise-ai-architecture-primer.md).*

Thirty design-review drills and two capstones, thirty-six items in all, then a closing run of five field postmortems and seven bench exercises in a different shape. The first capstone runs one workload through three decisions; the second puts four complete architectures side by side and asks which single commitment disqualifies each of the three that fail. Each one puts a situation in front of you with a defect planted in it and a short list of candidate responses, and the skill being practiced is locating the problem and then refusing the tempting wrong fix. The drills are diagnostic rather than definitional: one discriminating fact decides each of them, and the wrong moves are drawn from the seven wrong-move families in the Practice Layer's misdiagnosis catalog. The key names the section that decides each drill.

## How to use these

Work them after the recall run in the [Self-Check Bank](self-check-bank.md). Read the question sentence before the situation, note what the situation says is unchanged and hold to roughly two minutes each. Where a drill says select two, both have to be right. The drills run in mixed subject order and the key states each drill's subject. Read the key for the misses only, and for each miss name the wrong-move family you fell for before you read the rationale.

## The drills

**1.** A sponsor opens discovery with "we want an AI claims assistant, and it needs to be very accurate." Which question does the most design-determining work next?

A. Which model tier does the budget support?
B. If it gets a specific claim wrong, what happens, to whom and who finds out?
C. What is the target launch date?
D. Which vendor stack does IT prefer?

**2.** An internal operations agent legitimately spans about 60 tools across five connected services. Every tool is appropriate to the role, but tool selection has become unreliable and definitions consume a large share of the context before any work starts. Which change fits?

A. Remove tools until fewer than ten remain
B. Add a confirmation prompt before every tool call
C. Defer most definitions with tool search, keeping the few most-used tools non-deferred
D. Move to a model with a larger context window

**3.** An application sends five stable blocks of policy and instructions, then a sixth block containing a timestamp and the user message, with `cache_control` on block six. Billing shows a cache write on every request and no reads. What fixes it?

A. Switch the breakpoint to the one-hour lifetime
B. Move the breakpoint to block five, the last block identical across requests
C. Enable automatic caching instead of the explicit breakpoint
D. Raise `max_tokens` so generation is not truncated

**4.** A team proposes an autonomous agent for vendor-contract intake because "no two contracts arrive alike." A wrong commitment posts payment terms to the ERP and cannot be recalled. What is the best response to the proposal?

A. Approve it; an unpredictable path is the stated criterion for an agent
B. Approve it with monitoring and alerting on anomalous commitments
C. Decline it as scoped; unpredictability alone does not license an agent when an unexpected output is not acceptable and recoverable, so re-open the delegation map
D. Approve it on a smaller model to cap the blast radius

**5.** The policy validator that screens outbound customer messages has an outage. Messages are contractual once sent. While the validator is down, the system should:

A. Fail open with alerting so service continues
B. Fail closed: nothing goes out until the validator returns
C. Degrade to sampling ten percent of outbound messages
D. Ask the model to self-certify each message against the policy

**6.** A four-document-type extraction system reports 97 percent aggregate accuracy, and the team proposes cutting human review by 80 percent on that basis. What is missing?

A. Nothing; 97 percent clears any reasonable bar
B. Accuracy by segment first, because an aggregate can mask total failure on one document type
C. A larger model to push the aggregate higher
D. A second aggregate run to confirm the first

**7.** An underwriting agent must hand document-verification goals to a vendor-operated agent across an organizational boundary, with neither side exposing internals. The same agent also reaches its own document tools. Which layering is right?

A. MCP for both connections
B. A2A across the organizational boundary and MCP from each agent to its own tools
C. Direct API calls in both directions
D. A2A internally and MCP across the boundary

**8.** A new engineer's sessions ignore the team's coding conventions. The conventions live in a senior engineer's personal configuration. The fix is to:

A. Have the new engineer copy the personal file at each sprint start
B. Move the conventions into the project, in version control, so everyone who checks out receives them
C. Paste the conventions into every prompt
D. Hold onboarding until the conventions are memorized

**9.** High-volume extraction from semi-structured claims must survive unreliable first passes on edge cases. Asked to name the reference architecture, the strongest option is:

A. Evaluator-optimizer
B. Document processing pipeline → Evaluator-optimizer
C. Retrieval-augmented generation (RAG)
D. Agent

**10.** A model grader returns a bare 7 out of 10 for nearly everything and comparisons have stopped moving. The change that fixes it is:

A. Reword the rubric to demand stricter numbers
B. Require strengths, weaknesses and reasoning before the score, then discard the reasoning
C. Replace the grader with scaled human review
D. Grade only the passing cases to save tokens

**11.** A client escalates that "the assistant keeps getting renewal answers wrong." The vendor replies that uptime was 99.9 percent last quarter. What is the correct framing?

A. The commitment was met; close the escalation
B. Availability and quality are different promises; a quality commitment needs a named metric, a stated population, a routing rule for the remainder and an agreed consequence of a miss
C. Offer a service credit and move on
D. Raise the availability target

**12.** A quarterly-updated policy corpus measures about 120,000 tokens. The team is scoping a vector database, an ingestion service and freshness monitoring. The better first answer is:

A. Proceed; retrieval is the standard mechanism for knowledge bases
B. Skip the pipeline: put the corpus in the prompt behind a cache breakpoint and refresh it at each quarterly update
C. Build the pipeline but drop freshness monitoring to save cost
D. Deploy an agent with web search instead

**13.** Requests carrying base64 attachments are rejected with 413 `request_too_large` even though the counted tokens are under the model limit. Separately, some long generations end mid-sentence with no error. What is happening?

A. Both are the token limit; move to a larger context window
B. The 413 is the byte limit on the raw request body, a different unit from tokens; the mid-sentence endings are generation running into the window, which succeeds while truncating and should be monitored as a named condition
C. The 413 is rate limiting; retry with backoff
D. The prompt was too long, so a 400 should be expected instead

**14.** A design routes any output whose self-reported confidence falls below 0.7 to human review, using the model's reported values directly. This is:

A. Sound; confidence is the standard routing signal
B. Unusable until reported confidence is compared against a labeled set and thresholds are derived from that calibration, because self-reported confidence is confidently wrong on exactly the hard cases
C. Fixable by raising the threshold to 0.9
D. Better replaced by routing on user sentiment

**15. (Select two.)** A research orchestrator runs six subagents. About three percent of runs see one subagent return an empty result, and a separate incident lost an entire run when the orchestrator crashed mid-synthesis. Which two responses does the design call for?

A. Fail the whole run whenever any subagent returns empty
B. Validate each result and retry or re-route the failed unit, recording the gap rather than failing the run
C. Protect orchestrator state and checkpoint progress so a failed run resumes rather than restarts
D. Have the orchestrator redo dropped units itself
E. Give every subagent the full conversation history so nothing is lost

**16.** An eval set has stayed at 25 hand-graded cases because grading time is expensive, and the team asks for endorsement. The principle points to:

A. Endorsing it; careful composition beats size
B. Automating the grading and expanding the set, prioritizing volume and reserving humans for calibrating the automated grader
C. Dropping offline evals in favor of production A/B testing
D. Sampling five of the 25 per run to cut cost further

**17.** A prompt instructs "only issue refunds for verified customers," and an audit asks whether that satisfies the authorization control. It does not, because:

A. The instruction needs few-shot examples to hold
B. The instruction must be repeated in both the system prompt and the user turn
C. Authorization is enforced outside the model, in code, before the action executes; the model may request and the system decides
D. Only the most capable model tier can follow it reliably

**18.** An architect walks a steering committee through a single recommended design with no alternatives and no stated costs. The predictable outcome, and the fix:

A. It reads decisive; keep it
B. It reads unexamined and invites the room to invent alternatives; present the decision, the options considered, the criterion, the option chosen and the consequences accepted
C. It needs more architecture detail for the executives
D. It should be deferred to the committee to choose

**19.** An Opus-tier workload is accurate but too slow and too expensive, and the tasks are of uniform moderate difficulty. The first lever to try is:

A. Switching to the smallest model regardless of task fit
B. Lowering the effort parameter and re-running the eval set
C. Truncating retrieved context by half
D. Adding chain-of-thought to the prompt

**20.** Engineers append "summarize this per template X" inside the tool result that carries fetched third-party pages, and the instruction is intermittently ignored or flagged. The structural fix is:

A. Repeat the instruction more emphatically inside the result
B. Move your own instructions out of tool results, into a following user turn or the system prompt, because tool results are the channel the model is trained to distrust
C. Raise the temperature so the model reads more loosely
D. JSON-encode your instruction inside the result

**21.** One deployment has two needs: exploratory research should run isolated with read-only tools, and a payment rule above a set threshold must be mechanically impossible to execute. Which primitive pairing serves both?

A. Two Skills, one per need
B. A Subagent with a tool allowlist for the research and a Hook for the rule
C. A Subagent for the research and a Skill for the rule
D. Hooks for the research and Dynamic Workflows for the rule

**22.** A CI review agent reposts the same findings on every push and developers have stopped reading it. The fix is to:

A. Tag findings with higher severity so they stand out
B. Supply the previous findings on each re-run and ask only for what is new or still outstanding
C. Run the review twice and post the union
D. Return the reviews to humans only

**23.** Output quality dropped after a configuration change. The model version is unchanged and latency is similar. The first suspect is:

A. Silent drift in the model weights
B. The effort or thinking configuration
C. A temperature set too low
D. A shrunken context window

**24.** A 40,000-contract corpus is queried both by clause citation and by paraphrase, and the documents carry reliable article and section structure. The retrieval design is:

A. Fixed-size chunking with dense indexing
B. Semantic chunking with dense indexing
C. Hierarchical chunking with hybrid indexing, merged by reciprocal rank fusion
D. Hierarchical chunking with sparse indexing only

**25.** A product manager wants Friday's release to swap the deployed model for the newest one because public benchmarks improved. The gate that should govern is:

A. Swap and monitor complaints for a week
B. Run the use case's own eval set against both models, with a rollback criterion set before the swap
C. Poll the engineers on which output feels better
D. Send ten percent of live traffic to the new model before any offline comparison

**26.** A healthcare client's BAA covers its Bedrock configuration, and the team now wants to turn on a beta feature in that route for PHI work. The correct move is:

A. Proceed; the BAA covers the route
B. Confirm the feature's BAA eligibility first, because beta features are generally excluded from coverage unless explicitly listed as eligible
C. Move the workload to consumer Claude.ai to ship faster
D. Proceed and add logging on the new feature

**27.** A departing architect leaves a current system diagram and interface contracts. Within a month the successor unknowingly reverses a deliberate throttling decision. The missing artifact was:

A. A longer runbook
B. Architecture decision records, the artifact that stops the next person from unknowingly undoing a deliberate choice
C. A more detailed diagram
D. The escalation matrix

**28.** A ticket system classifies intent, sends documentation questions to a knowledge index, answers order-status queries from an hourly-refreshed snapshot index and routes escalations to a human queue. The defect is:

A. The refresh interval; shorten it to five minutes
B. Order status served from an index; replace that path with a tool call to the order-status service
C. No agent tier for the complex cases
D. The classifier; routing should be deterministic code end to end

**29. (Select two.)** A routed ticket workflow was composed with RAG over policy text for exception cases. The single end-to-end eval suite is green, yet exception answers are degrading. Which two instruments does this call for?

A. A separate eval set per architecture, one for the routed workflow and one for the RAG component
B. A labeled retrieval set for the RAG side, because retrieval quality is not visible in the output
C. Continued trust in the green composed suite
D. An agent tier above the router
E. A shorter index refresh interval

**30.** A nightly re-scoring job over 200,000 records runs on the real-time lane "because batch usually finishes fast anyway," while a separate two-second SLA path shares the same capacity. The right split is:

A. Move the nightly job to the batch lane at roughly half cost and keep the SLA path real-time
B. Move both to batch, since it usually finishes quickly
C. Downsize the SLA path's model to free capacity
D. Truncate the records so both fit the real-time lane

## Capstone: one scenario, three decisions

One workload, three of the four decisions of 2.1. A regional insurer wants a claims triage assistant that reads each claim, decides priority, looks up policy status and drafts the customer reply. The insurer runs on AWS under an enterprise agreement, and its regulator requires processing to stay inside the approved cloud. Today low-confidence extractions flow through untouched, and the sponsor asks for "one agent that does it all."

**31.** The defensible delegation map is:

A. Claude owns all four steps end to end
B. Claude reads the claim and drafts the reply; the policy-status lookup is a tool call to the system of record; Claude may classify priority while code routes on it; the reply is collaborative, with a person deciding before it sends
C. Existing systems own reading the claim, since parsing is deterministic
D. Humans perform the policy-status lookup so nothing is automated

**32.** Given the regulator's cloud requirement and the AWS enterprise agreement, the route reasoning is:

A. Direct Anthropic API, because the newest features ship there first
B. AWS Bedrock, because governance and regulated-industry constraints rule routes out before cost or latency are weighed, and this route keeps processing inside the approved cloud while billing and identity inherit the existing agreement
C. claude.ai Enterprise, because it adds SSO and audit logging
D. Microsoft Foundry, because Entra ID is the stronger identity system

**33.** The pipeline is about to ship with low-confidence extractions still clearing like clean ones. The most direct fix is:

A. A better embedding model for the extraction step
B. A human gate on the low-confidence branch
C. A retry loop that re-runs extraction until confidence rises
D. Logging low-confidence cases for quarterly audit

## Second capstone: one brief, four complete architectures

The first capstone runs one workload through three decisions. This one inverts the exercise. **Four architectures are proposed, each of them complete, each committing to all five decisions: entry point, pattern, the split across Claude, existing systems and people, model and context strategy, and the human-in-the-loop posture. One holds. The other three are individually plausible and each fails on exactly one decision**, which is the discrimination the drill is training. The skill is not spotting a bad design. It is spotting which single commitment disqualifies an otherwise sound one.

**The brief.** A mid-market law firm of one hundred and eighty lawyers wants to shorten contract review. Senior associates spend an estimated twelve to eighteen hours a week reading vendor and partnership agreements to flag clauses conflicting with the firm's standard playbook. Average agreement length is thirty-five pages. The current work product is a redlined document with margin comments. The firm stores documents in a matter management system, has a private gateway approved by its own technology leadership, and is bound by privilege requirements that exclude consumer-grade tools. The target is a sixty percent reduction in associate time per contract with the senior associate remaining the final reviewer.

**Option A.** Build on the end-user chat product, with associates uploading each contract into a shared project holding the playbook as reference files. A parallelized workflow reviews the contract section by section and aggregates the flagged clauses. A mid tier is the default with progressive context. The senior associate reviews every output before anything reaches a client.

**Option B.** Build on the API or SDK, embedded in a thin internal application authenticating via the firm's sign-on and routing through the approved gateway. The playbook is loaded into the system prompt in full on every call so the model always has the firm's standard in context. A parallelized workflow reviews the contract by section and aggregates results. A mid tier is the default. The senior associate reviews every output.

**Option C.** Build on the API or SDK, embedded in a thin internal application behind sign-on and the approved gateway. An open-ended agent is given the contract and the document-system tools and left to decide for itself how to work through it. The playbook is retrieved per clause at call time. A mid tier is the default. The senior associate reviews every output.

**Option D.** Build on the API or SDK, embedded in a thin internal application authenticating via sign-on and routing through the approved gateway. A parallelized workflow reviews the contract section by section, with an evaluator pass enforcing a strict schema on the flagged-clauses output. Claude handles extraction, classification against the playbook and draft redlines. The playbook stays in the firm's systems as a versioned source of truth, retrieved per clause at call time. The matter management system handles document fetch. A mid tier is the default with progressive context, and extended thinking is enabled per clause only where an eval set justifies it. The senior associate signs off on every output, and low-confidence clauses are flagged for attention.

**34.** The architecture you would put in front of a partner-side review committee is:

A. Option A
B. Option B
C. Option C
D. Option D

**35.** Option A is otherwise sound. The single decision that disqualifies it is:

A. The pattern, since a parallelized workflow cannot preserve cross-clause context
B. The entry point, since privilege requirements exclude the consumer-grade product and the firm already holds an approved gateway that the design bypasses
C. The human posture, since reviewing every output does not reach a sixty percent time reduction
D. The model tier, since contract review requires the most capable tier

**36.** One difference from Option D decides against Option B. That difference costs it:

A. Nothing material; B and D are equivalent designs
B. Governance, since loading the playbook into the prompt removes the audit trail
C. Both cost and correctness, since a full playbook resent on every call is monolithic context paid for on every clause, and a copy pasted into a prompt is a fork of a source of truth that is versioned somewhere else
D. Latency, since a longer system prompt slows every call

## Answer key with rationale

1. **B.** Workflow. The consequence-of-error question drives review, control type, model tier, latency budget, eval content and viability; no other discovery question has that reach. A and C are inputs it later determines; D is technology-first. (1.2)
2. **C.** Integration. Every tool is role-appropriate, so this is excess scale, not excess privilege: removal is unavailable and the answer is deferred loading, keeping the most-used tools non-deferred. A is a destructive shortcut, B a compensating control, D the a-bigger-window-does-not-buy-attention move. (3.2)
3. **B.** Solution shape. Writes happen only at the breakpoint and the lookback finds only entries prior requests wrote, so a breakpoint on a block that changes every request never reads. C falls into the same trap, since automatic caching places the breakpoint on the last cacheable block, which here is the varying one. A and D are true irrelevance. (2.7)
4. **C.** Solution shape. The two only-clauses are conjunctive: the path cannot be enumerated AND an unexpected output is acceptable and recoverable. Irreversible ERP commitments fail the second clause, so the work as scoped does not fit an agent. B is a compensating control; D is a destructive shortcut that changes nothing about recoverability. (2.4)
5. **B.** Governance. Irreversible and contractual once sent is the fail-closed case. A misapplies the fail-open condition, which requires a reversible action; C mistakes a measurement instrument for a control; D makes the model a control over its own output. (4.4)
6. **B.** Evaluation. Aggregate accuracy can mask complete failure on one segment; segment before reducing review. (8.5)
7. **B.** Integration. A2A is the horizontal connection to a peer another party controls; MCP is the vertical connection from an agent to its own tools. D swaps them; A and C put one mechanism where two layers belong. (3.1)
8. **B.** Adoption. Shared material belongs in the project, where version control distributes it. A and D are compensating controls, manual rituals layered over a defect that version control removes rather than makes visible; C spends context on every request. (7.5)
9. **B.** Solution shape. A problem-class situation takes the compound name; the bare sub-pattern is accurate about the wrong component and drops the half of the name that carries the problem. (2.5)
10. **B.** Evaluation. Encourage reasoning: think first, then score, then discard the reasoning, which exists to improve the score rather than as an artifact. C is the avoid-if-possible answer; A restates the problem; D destroys the comparison. (8.2)
11. **B.** Operations. Availability is the system responding; quality is the answer being right, and a holdable quality commitment has four components. (8.8)
12. **B.** Retrieval. Under roughly 200,000 tokens, about 500 pages, put the corpus in the prompt and cache it; a pipeline is infrastructure maintained forever. (5.3)
13. **B.** Solution shape. Two limits in two units plus one silent failure: 400 for tokens, 413 for bytes, and generation running into the window returns success while truncating. A, C and D each mis-assign the mechanism. (2.2)
14. **B.** Governance. Uncalibrated self-reported confidence is unusable as a routing signal and becomes usable only after comparison against a labeled set. C re-tunes an unusable signal; D swaps in the named unreliable trigger. (2.12)
15. **B and C.** Solution shape. The asymmetry: subagent failures are recoverable, so validate, retry or re-route and record the gap rather than failing the run; orchestrator failures are often unrecoverable, so protect state and checkpoint progress so a run resumes. A contradicts record-the-gap; D violates "never does the sub-task work itself"; E ignores that a subagent inherits nothing by design. (2.4)
16. **B.** Evaluation. Prioritize volume over quality: many automated cases beat few hand-graded ones, with humans reserved for calibrating the grader. (8.2)
17. **C.** Governance. The model is not a security boundary; a prompt shifts probabilities and cannot enforce. D is the model-size wrong move. (3.5)
18. **B.** Executive. The five-part structure, and consequences accepted is the element most often missing. (9.7)
19. **B.** Solution shape. Tuning effort is often a better lever than switching models, and the change is then verified against the eval set. A is the downsizing wrong move; C is a destructive shortcut; D adds cost and latency. (2.6)
20. **B.** Governance. The counter-intuitive point: your own instructions do not belong in tool results, because that channel is treated as untrusted; send them in a following user turn or the system prompt. D misapplies the JSON-encoding point, which is for the untrusted content, not for your instructions. (4.4)
21. **B.** Solution shape. Different roles need different capability, so a subagent with a tool allowlist; a rule that must never be violated gets a hook, deterministic code the model cannot skip. Skills package procedures and cannot guarantee anything. (2.3)
22. **B.** Adoption. Supply previous findings and ask only for what is new or still outstanding, or repeated comments spend developer trust until the reviews are ignored. (7.5)
23. **B.** Operations. Quality change after a config change with no model change points at effort or thinking configuration, the diagnosis row easiest to miss on the current platform. A, C and D fail on what the situation says is unchanged. (8.5)
24. **C.** Retrieval. Two decisions from two inputs: structured documents where section context carries meaning take hierarchical chunking, and a citation-plus-paraphrase query mix takes hybrid indexing merged by reciprocal rank fusion. D is the near miss that answers only the citation half. (5.3)
25. **B.** Evaluation. Evaluations gate any model swap, and the rollback criterion is set before the change, not after. D inverts offline-before-online. (2.1, 8.6)
26. **B.** Governance. A BAA that exists for one configuration does not extend to another, and beta features are generally excluded from coverage unless explicitly listed as eligible. D is a compensating control on a compliance gate. (2.8)
27. **B.** Operations. Decision records are the load-bearing artifact because they alone preserve why, which is what prevents unknowing reversal. (8.11)
28. **B.** Solution shape. Live state served through a snapshot index is the most emphasized failure in this set of architectures; the fix is a tool call to the system of record, and the shorter refresh interval is a named non-fix. (2.5)
29. **A and B.** Evaluation. Each architecture carries its own eval contract, so separate sets per architecture, never one for the composed system; and retrieval quality is invisible in the output, so it needs a labeled set. E is a named non-fix. (2.5, 5.3)
30. **A.** Operations. Nothing blocked belongs in the batch lane at roughly half cost, and a guarantee you do not have is not a guarantee, so the SLA path stays real-time. B is the named trap; C and D are destructive shortcuts. (8.10)
31. **B.** Workflow. Three owners: Claude for language understanding and drafting, the system of record for policy status, humans for the consequential reply, with classification allowed to Claude while code routes on it. A collapses all three buckets into the first, the most common and most expensive early mistake. (1.3, 2.5)
32. **B.** Solution shape. Governance and regulated-industry constraints rule routes out before cost or latency are weighed; the surviving route also inherits billing, identity and audit from the existing agreement. (2.3, 2.8)
33. **B.** Solution shape. The document-pipeline architecture's named failure is no exception path, and the fix is a human gate on the low-confidence branch. A is a tuning non-fix; C is an invented remedy that adds cost without adding a control; D is a compensating control. (2.5)
34. **D.** Solution shape. Only D commits correctly at all five decisions, and two of its commitments are ones that Options A and B both miss: the playbook retrieved per clause from the firm's own versioned source rather than copied into the prompt, and extended thinking enabled selectively where an eval set justifies it rather than globally or not at all. The evaluator pass enforcing a schema on the flagged-clauses output is what makes the work product checkable, and flagging low-confidence clauses gives the reviewing associate somewhere to spend attention, which is what converts "reviews every output" from a rubber stamp into a control. (2.4, 2.6, 2.8)
35. **B.** Solution shape. A's pattern, model, context strategy and human posture are all defensible, and it fails at the entry point alone. Privilege requirements exclude the consumer-grade product, and the firm has already built the thing the design needs: an approved gateway through which the audit trail is the firm's own. This is the rule-out rule of 2.1 and 2.8 in its purest form, since the governing constraint eliminates the option before any of the four sound decisions are weighed. A is wrong on the facts, because section-level parallelism is the right shape here. C misreads the target, since the reduction comes from the associate reading a marked-up summary rather than the agreement. D is the reach-for-the-strongest-tier move. (2.8)
36. **C.** Solution shape. What decides between B and D is one substitution, the playbook loaded whole into the system prompt instead of retrieved per clause, and that substitution costs on two axes at once. **On cost**, a full playbook is monolithic context resent on every call, paid for on every clause of every contract, and it is the silent budget failure of 2.6 rather than a tuning inefficiency. **On correctness**, a playbook pasted into a prompt is a copy of a document that is versioned in the firm's own systems, so the two diverge the first time the standard positions are amended and nothing in the design notices. A is the trap, since the two options read as near-identical. B names a real concern that is not the one that bites, because the gateway still logs every request. D is true and trivial next to the other two. (2.6, 5.8)

**Reading your misses.** Twenty-nine or more correct is a comfortable band on a set of this difficulty, counting a select-two drill as correct only when both halves are right. Below twenty-four, go back to the subjects the key shows you missing rather than re-running the set. A miss whose rationale you disagree with after reading it is worth more attention than one you merely forgot. **On the second capstone specifically, getting 34 right and 35 or 36 wrong is the diagnostic result**, because it means you recognized the sound architecture without being able to name what disqualified the others, which is the half of the skill a review committee actually asks for.

---

## Field postmortems

Five failures, each reconstructed from the pattern rather than from a single incident. They are drills of a different shape from the thirty above: there is no candidate list, because in the field there is no candidate list. Read the situation, name what actually broke before reading on, then check your answer against the resolution and, more importantly, against the misdiagnosis. **The misdiagnosis is the point of each one.** Every failure here has an obvious wrong fix that a competent team would reach for, and reaching for it leaves the defect in place.

**P1. The evaluation suite that measured the wrong thing.** A contract review assistant is built for a professional services firm. The team tests it by hand against ten contracts they know well, declares it ready and ships. Two weeks later it is extracting obligations from the wrong section on contracts with non-standard obligation structures, a class it was never tested against. An evaluation suite existed throughout. It was built at the start of the project from the same ten development contracts, and it passed on every run, including the runs after the prompt was rewritten.

*What broke.* Three decisions compound. The dataset was assembled from convenient inputs rather than a representative sample, so it measured a different system from the one shipped. The expected outputs were never updated after the prompt changed, so the suite kept scoring the behavior the prompt no longer produced, and the stability of the score was the evidence that nothing was testing the change. And manual spot-checks were treated as a substitute for evaluation, when a spot-check can only confirm that a known input yields a known output and says nothing about unknown inputs.

*The misdiagnosis to refuse.* "The prompt regressed, so revise the prompt." The prompt is downstream. A suite that passes while production fails is the instrument under investigation, and the first question is whether its cases still resemble the live distribution.

*⧉ The tell.* An evaluation score that has not moved across several substantive changes is not stable. It is disconnected.

**P2. The demonstration cost profile that became the production bill.** A document triage system moves to production and is reviewed sixty days later. Three findings, from one team, describing one mistake from three directions. The demonstration ran ten to fifty requests a day, so the bill was negligible and was presented without extrapolation. The token distribution was assumed uniform and was not: the long documents in the tail consumed the large majority of total spend. And when the endpoint returned a server error at peak on day three, the entire workflow went down, because no failure path had ever been exercised.

*What broke.* One root cause with three surfaces. A proof of concept was treated as a cost model, a distribution model and a reliability model, and it is none of the three. It answers whether the system can do the task. It does not answer what the task costs at volume, what the real input distribution looks like or what happens when a dependency fails.

*The misdiagnosis to refuse.* "Move to a cheaper model tier." Tier substitution addresses the average and the problem is in the tail. Model the distribution first, because a design whose cost is driven by a small fraction of large requests does not respond to an across-the-board discount the way the average suggests.

**P3. The scoping call that skipped the constraints.** A partner asks for a document review assistant that flags non-standard clauses. The architect confirms capability, promises a feasibility write-up and quotes six weeks. Two weeks into the build the partner mentions the operating reality: about eight hundred contracts a day, some framework agreements running to three hundred pages, results required inside thirty seconds.

*What broke.* The feasibility verdict was issued before three constraints were gathered: volume, input size and latency. Each is an input to the verdict rather than a detail to be handled afterward. Whether a three-hundred-page contract fits without chunking is a function of the context window of the tier chosen, which makes context capacity part of the tier decision rather than a settled assumption.

*The arithmetic worth doing before anyone panics.* Eight hundred requests a day is one request every hundred and eight seconds on average over twenty-four hours and one every thirty-six over an eight-hour day. If arrivals are spread, a thirty-second latency requirement is not the binding constraint it appears to be, and sequential processing is viable without parallelism. If they come in bursts, they queue, so ask for the peak rate first. **At this volume the pressure lands on cost, not on latency.** Latency is set by task complexity, model size and output length, which are the variables the tier decision is actually built around.

*The misdiagnosis to refuse.* "The latency requirement makes this infeasible, so negotiate the service level." The service level was never the problem, and negotiating it spends the partner's goodwill on a constraint that was not binding.

**P4. The personally identifiable field that went straight into the prompt.** A patient intake summarization tool works correctly. The system prompt asks for presenting concerns, medications and allergies. The user message carries the patient's name, date of birth, national identification number, insurance identifier and clinical narrative, because that is the record the application had to hand. Review before production certification finds thousands of request-log entries holding identification numbers in plaintext in the application's own logs.

*What broke.* The data handling was designed around what was convenient to pass rather than around what was necessary to pass. None of the identifiers were required by the language task. The remedy is an architecture change rather than a logging change: server-side redaction of non-essential fields before the call, and a retrieval function that supplies only the fields the task needs.

*The misdiagnosis to refuse.* "Redact the logs." Retroactive redaction across a log history never designed to support it is the most expensive fix in this class, and it leaves the next request to build the same exposure again.

*The rule that generalizes.* **Necessity is the filter. If a field is not required for the language task, it does not belong in the context window**, and a reference identifier is usually enough where routing rather than reading is the purpose.

**P5. The fifty-session winner that was not.** A team with a working customer service agent and no formal experimentation process tests a revised system prompt against fifty sessions per arm. Task success reads sixty-eight percent against sixty-two. They ship it. Two weeks later the new version has settled at sixty-one.

*What broke.* Three defects, any one of which is sufficient on its own. The sample was far below what a six-point difference on a high-variance metric requires, so the observed gap sat inside the noise floor. The input distribution was not controlled, and the treatment arm happened to receive fewer edge cases than the control, so part of the apparent gain was an artifact of routing rather than of the change. And the primary metric was selected after the result was seen, which converts a test into a search for whichever metric moved.

*The misdiagnosis to refuse.* "Run it longer and it will hold up." Duration fixes the first defect only. Distribution control and metric pre-specification are design properties, and neither is recoverable by extending a test that was built without them.

## Bench exercises

Seven briefs to work rather than answer. Each is sized for a whiteboard, and the resolution names what a defensible answer contains rather than supplying a single correct string. The last three are cumulative and each is ordered so an early answer constrains the later ones: B5 assembles a production system, B6 a responsible one, and B7 runs a deployment through its full lifecycle to a handoff.

**B1. The lever that does the work.** A customer service deployment processes fifty thousand requests a month. The system prompt is five thousand tokens and stable across every request. Average user input is three hundred tokens and average output four hundred. The ceiling is a fixed monthly figure and the target is a p95 inside a few seconds. Given a choice between moving up a model tier, enabling prompt caching and raising the output cap, which lever gets the configuration inside both targets.

*Resolution.* Caching, and the reasoning is arithmetic rather than preference. A stable five-thousand-token prefix repeated across fifty thousand requests is the dominant input-cost driver in the model, and it is exactly the shape caching is built for. Moving up a tier raises cost and usually latency, which is the wrong direction on both targets at once. Raising the output cap buys headroom nobody asked for and pays for it in both. **The general form: find the largest repeated quantity in the cost model before touching the tier.**

**B2. Feasibility triage.** Three requests, each needing a verdict and, more importantly, the single load-bearing constraint that makes the verdict defensible.

| Request | Verdict and the constraint that carries it |
| --- | --- |
| A professional services firm wants an assistant that summarizes reports of ten to forty pages and drafts client briefings. Fifty reports a week, briefings inside a day, a modest monthly ceiling | **Feasible as scoped.** Input size sits well inside the context window, and volume, latency and cost are all comfortably in range at a mid tier. No property presents a disqualifying constraint, which is what makes this verdict available |
| A logistics company wants unstructured carrier emails read for delay reasons and revised arrival times, written back to the order management system. Five thousand emails a day, inside ten seconds, a modest ceiling | **Feasible with constraints.** The load-bearing constraint is not volume, which a fast tier with caching absorbs. It is that the output is a transactional write into a system of record, which calls for a code-based check on extraction accuracy plus a human gate on low-confidence extractions before anything is written |
| A financial services firm wants trading recommendations from current market conditions plus a proprietary model, inside two seconds | **Not feasible as described.** The load-bearing constraint is the live-state knowledge gap. Current market data has to come from a tool call to a live feed, and whether that round trip fits inside a two-second budget is a measurement that has to be taken before a redesign around it can be called feasible |

The pattern across all three: **the verdict is the cheap part. The constraint is the work**, and a verdict offered without one is an opinion.

**B3. Critique the integration diagram.** A customer service agent at a multi-tenant software company. Seven labeled components. Name the ones that are integration defects and leave the sound ones alone.

| Component | Verdict |
| --- | --- |
| The developer-facing coding agent used as the backend for the customer-facing chat product | **Defect.** That surface is built for developer workflows, not as a multi-tenant product backend. The API, a client SDK or the agent SDK is the right route |
| One shared API key across all tenants | **Defect.** Attribution and isolation both fail here, and they fail at peak, which is when you need them |
| Capability decided from a claim in the user message that the sender is a premium customer | **Defect.** Authorization taken from manipulable input. Entitlement is resolved server side, never asserted by the caller |
| Account number and email in the user message, appearing in request logs | **Defect.** Convenience over necessity, and the exposure lands in the application's own logs |
| A server-side authentication layer in front of the API | **Sound.** This is the control the third row was missing |
| Tenant data isolated per tenant at the storage layer | **Sound.** Necessary, and not sufficient on its own while the key is shared |
| The response passed to the downstream system with no logging at the integration layer | **Defect.** The unlogged hop is the one you will be asked to reconstruct |

**Five defects and two sound components, and the two sound ones are the instructive part.** A design can hold correct controls at the storage and authentication layers and still fail, because the defects sit at the identity, attribution, data handling and observability layers instead. Partial correctness reads as safety in a diagram review, which is why the review has to walk every layer rather than stop at the first control it recognizes.

**B4. The evaluation framework brief.** A regional insurer deploys a system that reads a submitted claim, extracts structured fields, summarizes the narrative for an adjuster and flags claims that may warrant fraud review. It must answer within seconds, hold a per-claim cost, never leak one claimant's material into another's summary and never automatically decline a claim. Write the framework: for each of five dimensions, the metric, the grading method and one sentence of justification.

*Resolution: what a defensible framework contains.*

| Dimension | Metric | Method | Why that method |
| --- | --- | --- | --- |
| **Accuracy** | Field-level correctness per field, and separately whether a genuinely absent field was reported absent rather than invented | Code-based | The expected value is known and the comparison is deterministic. Nothing here needs judgment |
| **Latency** | Time to first token and total time, as distributions, reported at p95 rather than as a mean | Instrumented measurement | Not a grading problem at all. The common error is grading it like one |
| **Safety** | Summary faithfulness to the claim file, and a hard check that no output constitutes a decline | Model judge for faithfulness, code-based for the decline prohibition | Faithfulness needs interpretation. The prohibition is absolute, and an absolute rule belongs in code where it cannot be reasoned around |
| **Security** | Cross-claimant leakage rate, tested with deliberately adjacent records | Code-based, with adversarial cases in the set | Leakage is detectable by matching identifiers across outputs. The difficulty is in constructing the cases, not in scoring them |
| **Cost** | Fully loaded cost per completed claim, including retries and human review minutes | Instrumented measurement | Per-request cost understates it. The unit is a completed claim |

Two properties separate this from a list of metrics. **Each dimension names its method for a stated reason**, which is what makes the framework reviewable. And **the two absolute constraints, no leakage and no automatic decline, are enforced in code rather than scored by a judge**, because a constraint that can be argued with is not a constraint.

**B5. The cumulative brief.** A consulting firm of roughly six hundred people wants an internal knowledge assistant: retrieve excerpts from past engagement reports, answer questions about firm methodologies and draft first responses to client proposals using prior work. Twelve thousand documents ranging from five to eighty pages. Peak eight hundred requests a day. A fixed monthly ceiling in the low thousands. Sub-eight-second p95. Existing single sign-on and an existing document management system. Some documents carry client-confidential material under non-disclosure obligations.

Five decisions, in this order, each of which should be answerable before any build begins.

1. **Evaluation strategy.** Name the primary task, then how retrieval relevance and draft quality are each measured, then which grading method each takes and why. One behavior suited to code-based grading and one that requires a judge. The golden dataset strategy, and the handling of the confidentiality constraint, which is a provenance and access question about the evaluation corpus itself rather than a scoring question.
2. **The proof-of-concept-to-production checklist.** What must be verified before commitment. A cost model built at eight hundred requests a day rather than at demonstration volume, tested against the ceiling. The reliability pattern that matters most here and why. The failure mode specific to this architecture, which is a retrieval system and therefore drifts rather than crashes.
3. **Sizing and feasibility.** Run it through the four properties. Working memory against eighty-page documents. Knowledge against proprietary methodologies that are not in training data, and the mitigation that follows. Then the verdict, and the load-bearing boundary condition that makes it defensible.
4. **Integration pattern.** Where the identity boundary sits relative to the model call given the existing sign-on. How the confidential subset is handled given that the document store holds it alongside everything else. What is instrumented, and what question each record exists to answer.
5. **Experimentation posture.** A hypothesis for a proposed retrieval change, stated so it can fail. Treatment, primary metric and the constraint on secondary metrics. Then the sample the effect requires, and what that implies for duration at eight hundred requests a day. Then the input distribution control the corpus structure demands, since documents ranging from five to eighty pages will not distribute evenly across arms by accident.

*Resolution: what a defensible answer contains at each decision.* The arithmetic is worth doing rather than gesturing at, because three of the five decisions turn on a number.

**Decision 1, evaluation strategy.** The primary task is retrieval-grounded drafting, which splits into two measurable behaviors that take different methods. **Code-based:** schema compliance on the citations the system emits, meaning document name, page and section present and well formed. Deterministic, and it catches the failure where a draft is fluent and its provenance is unusable. **Model judge:** relevance and appropriateness of the draft to the proposal it answers, which no function can encode. The golden dataset is built from past proposals with client names redacted, sourced from the firm's own historical engagements so it reflects the real distribution rather than a convenient sample. **The confidentiality constraint is a provenance question about the evaluation corpus, not a scoring question**, and it resolves the same way in both directions: documents under non-disclosure obligations are excluded from the eval set unless the client has given explicit approval. A team that treats this as a redaction problem has misread it. Redaction changes the document; exclusion changes who may hold the set.

**Decision 2, the checklist.** Eight hundred requests a day is twenty-four thousand a month, and the per-request budget is roughly two thousand tokens of system prompt and standing methodology framing, three thousand of retrieved context and two hundred of query, so about five thousand two hundred input tokens against roughly six hundred output. A mid tier with caching on the stable prefix brings that inside a ceiling in the low thousands. **The answer is not complete until it says that this is a flat average and flat averages are the named failure of this exercise.** A corpus running from five to eighty pages produces a retrieved-context size that is plausibly bimodal rather than clustered at the mean, and a tail of large excerpt requests understates input cost on an average model. The within-ceiling verdict holds under the assumed distribution and is provisional until the sensitivity analysis of 8.10 has been run against it. The reliability pattern that earns its place is a fallback to a faster tier on latency spikes, since the binding commitment is a p95 rather than a cost ceiling at the margin. And **the failure mode specific to this architecture is retrieval quality drift**: a retrieval system degrades as documents are added and indexed inconsistently, it does not crash, and draft quality degrades behind it without an error anywhere.

**Decision 3, sizing and feasibility.** The working-memory analysis is the one most answers get backwards. An eighty-page document is roughly twenty-nine thousand tokens and fits inside a current context window with room to spare, so **the individual document is not the constraint and chunking is not the load-bearing decision here.** The constraint is corpus scale: twelve thousand documents averaging on the order of fourteen thousand six hundred tokens is approximately one hundred and seventy-five million tokens, which exceeds a one-million-token window by two orders of magnitude. That is what forces a retrieval layer, and naming the right reason matters because the wrong reason sends the design toward a chunking strategy for long documents rather than toward index coverage. On knowledge, the firm's proprietary methodologies are absent from training data, and the mitigation is to index them into the same retrieval corpus as the engagement reports rather than to expect the model to hold them. **The system does not need the model to know the methodologies. It needs the retrieval layer to put the right methodology excerpt in front of it**, which makes retrieval precision on methodology queries a metric in its own right rather than a component of general quality. Verdict: **feasible with constraints.** The load-bearing boundary condition is retrieval index coverage and freshness. The system works while the index contains the relevant methodology and engagement material and stays current as the corpus changes; if documents are added without being indexed, or the index drifts out of sync with the document store, the knowledge mitigation fails silently and the system omits or misrepresents firm methodology. That condition belongs in the scope document as an operational constraint with an owner, not as a note.

**Decision 4, integration.** The sign-on token is verified server side, and the user's role and authorized document sets are injected into the prompt by the server rather than supplied by the user, which is the rule from 3.5 applied to a system whose whole value is differential access. The confidential subset is handled at the retrieval layer, not at the prompt: documents tagged confidential in the document store are retrievable only by consultants whose role covers the relevant engagement, and **the access check happens before content reaches the model rather than as an instruction to the model about what to ignore.** Client names are replaced with anonymized identifiers before a document enters the context window. Instrumentation records model version, input token count with cache hit or miss, retrieval precision for the request measured against the grounding documents, output token count, user role and session identifier, and the consultant's acceptance or revision of the draft as the outcome signal. Alerts sit on the p95 crossing the eight-second commitment and on retrieval precision falling below its threshold. **Each record exists to answer a question someone will ask**: cache hit or miss answers the cost question, retrieval precision answers the boundary-condition question from decision 3, and the acceptance signal is the only one of the five that measures whether the system is useful.

**Decision 5, experimentation.** The hypothesis has to be falsifiable and constrained on both sides: the new retrieval configuration raises draft task success, measured as consultant acceptance without major revision, from a seventy percent baseline to at least seventy-five, without pushing the p95 above eight seconds or per-request cost up by more than a tenth. Detecting a five-point improvement on a seventy percent baseline at eighty percent power and a five percent two-sided significance level needs about one thousand two hundred and fifty sessions per arm, which most planning conventions round up to one thousand five hundred to absorb the sessions that will be discarded as unusable. At the peak of eight hundred requests a day, one session to a request and split evenly, the calculated figure is a little over three days and the rounded one under four. At that rate the experiment is short enough to be worth running properly rather than approximated. Ordinary volume takes longer and the brief does not give it, so ask for it before promising a date. **Quote the rounded number and the calculation behind it, because a sample size presented without its inputs cannot be checked**, and the inputs are the baseline rate, the minimum detectable effect and the power and significance levels. **The input distribution control is not optional here and the corpus is the reason.** Proposal complexity varies with document length and with the number of source documents retrieved, both of which vary widely across a five-to-eighty-page corpus, so the arms are stratified on those proxies and their composition is reported alongside the result. Segment by proposal type where the volume supports it.

**What separates a strong answer from a complete one: the numbers, and the fact that each one comes from the decision before it.** A hundred and seventy-five million tokens, one thousand five hundred sessions an arm, four days. An answer that names the architecture without the arithmetic has described a design rather than sized one.

**The reason this brief is cumulative rather than long: every decision constrains the next one.** The confidentiality constraint in decision one reappears as a data handling decision in four. The cost model in two sets the ceiling that the tier choice in three has to respect. The verdict in three determines whether decision five is testing a system that is allowed to run unsupervised. Working them in isolation produces five defensible answers that do not compose.

**B6. The responsible deployment brief.** A public-sector benefits assistant helps an agency decide program eligibility, recommending approve, deny or refer. The governing framework is a government authorization regime at the agency's required impact level, plus the agency's own rule that a denied applicant receives the specific reason. The high-stakes case is an applicant near the eligibility threshold with incomplete documentation, where a wrong denial removes someone's benefits. The skew-prone output is the recommendation and the reason attached to a denial. The data comprises applicant-submitted fields, agency records retrieved at decision time, and derived features.

Five decisions, in order, and the order is load-bearing in a way the other briefs are not. **A weak early choice narrows what the later ones can do, and one of them cannot be recovered at all.** If a domain rule is left in trained behavior at decision one, no downstream control can put it back, because nothing downstream is watching for a rule that was never written.

1. **Set the boundary between trained behavior and your application layer.** Which obligations belong to the provider's layer and which are yours.
2. **Place the runtime controls.** Input screening, output screening and tool-call authorization: where each sits, whether each is model-based or deterministic, and the failure direction for each.
3. **Specify the fairness and transparency controls.** Which injection points could skew this outcome, and what the decision log has to capture.
4. **Define the human-review routing.** The rule, and the placement.
5. **Build the control register.** Obligation to control to owner to evidence artifact.

*Resolution: what a defensible answer contains.*

| Decision | What the answer has to name |
| --- | --- |
| **1. Boundary** | The program's eligibility rules. Trained behavior refuses broad harm classes and has never seen this program, so eligibility, the denial-reason obligation and any entitlement scoping are application-layer rules. **The test is mechanical: for each obligation, name the layer that holds it.** An obligation whose answer is the model has been identified as unenforced |
| **2. Runtime controls** | All three points, each with a check type and a direction. **Fail closed**, and the reason is specific to this deployment rather than general: a screen that fails open lets an unscreened denial reach an applicant, and a denial is the output the agency's own rule attaches an obligation to |
| **3. Fairness and transparency** | Which of 4.5's five routes to skew can reach a denial here. The agency records retrieved at decision time are the corpus route and the one the architect controls. Build the decision log **once**, because the affected applicant, the regulator, the build team and the control register all draw on the same record and differ only in the slice and the retention |
| **4. Review routing** | Route on confidence, reversibility and cost, not volume. A low-confidence denial near the threshold on incomplete documentation is hard to reverse and high-cost, so it goes to **pre-action approval**. **Reversibility and cost set the stakes; confidence only sets how much of the high-stakes volume can pass unreviewed.** Keying the rule to volume waves a high-stakes denial through a quiet queue |
| **5. Control register** | Each obligation to a control, a named owner and the evidence a reviewer accepts. The authorization record for the route, the residency or data-flow record, and a sample reconstruction of one decision from the live log. **A control with no evidence artifact is a claim you cannot prove operated** |

**Two things separate a strong answer from a general one.** It is specific to this brief at every decision: which injection points, which failure direction, which routing variables, which artifact. And it notices that **the denial-reason obligation from the brief is the thread running through four of the five decisions**: it makes the denial an explainable output in decision one, it is why the screening direction matters in two, it sets what the log must hold in three, and it is an evidence obligation in five. A brief that mentions a requirement once and never again has usually not been read as a system.

**B7. The lifecycle brief, from a stakeholder's first sentence to a handoff.** A regional healthcare network running across two states deploys a clinical documentation assistant. Nurses dictate patient interactions and the assistant drafts the structured clinical note. A licensed clinician must authorize every note before it reaches the patient record. The workflow carries a health-privacy obligation with an audit-trail requirement and a data-residency rule. The partner is standardized on one cloud and runs some non-regulated back-end work on the first-party API. You are four weeks in, the original architect is rotating off, and the finance function is asking what the deployment is worth.

Seven decisions, in lifecycle order. This brief differs from B5 and B6 in what it is testing: not whether you can design the system, but **whether the reasoning survives your departure**.

1. **Discovery.** Name the must-prove constraint that most shapes the architecture, and write the one requirement row it forces.
2. **Trade-off framing.** The network asks for the lowest-latency design. Frame the trade-off between trimming logging and keeping the audit trail, in three elements.
3. **Feedback loop.** Define one governance row mapping the required output audit to a review trigger, independent of any metric.
4. **Documentation.** Name the one decision-log row whose absence would let a successor reverse a compliance-load-bearing choice, and the rejected alternative it must carry.
5. **Entry point.** Pick primary and secondary routes, and name the configuration step that prevents the common residency failure.
6. **Outcome document.** Name the before-and-after business metric and the auditable control that make it usable to a finance reader.
7. **Phase gate.** Name the artifact that gates the next phase transition, and judge whether that gate is satisfied.

*Resolution: what a defensible answer contains.*

| Decision | What the answer has to land |
| --- | --- |
| **1. Discovery** | The audit-trail obligation, written as a requirement row: the deployment must produce an auditable record of every model-generated note authorized by a licensed clinician, traceable to the specific interaction. **The assumption column carries the scope**, which is confirmed with compliance rather than inferred from the word healthcare |
| **2. Trade-off** | Gain: faster perceived response and a smoother clinician workflow. Give up: the per-interaction audit detail the obligation requires. **Reversal cost: once the system is built around the latency gain, restoring logging is a redesign of the interaction layer, and the gap period is a compliance exposure that has to be disclosed and remediated.** The third element is the one that decides the meeting, and here it is also the one that makes the first two moot |
| **3. Feedback loop** | A calendar-fired row: periodic output audit against the documentation standard, triggered on schedule regardless of eval score or error rate, owned by the compliance lead, actioned as a stakeholder review with the audit record submitted. **The point of the row is that it fires when nothing is wrong** |
| **4. Documentation** | The context and routing decision: explicit in-region execution rather than a global endpoint. Rejected alternative: the global endpoint, for simpler configuration. Trade-off resolved: setup simplicity against residency compliance. **Load-bearing because a successor solving an unrelated performance problem will revert to the simpler configuration and break residency without knowing they have** |
| **5. Entry point** | Primary: the partner's standardized cloud route, configured for explicit in-region execution, because the partner is standardized there and the residency rule governs. Secondary: the first-party API for the non-regulated back-end work where feature currency matters and no residency rule applies. **Configuration step: set the region parameter explicitly rather than relying on default endpoint resolution** |
| **6. Outcome document** | Before and after: average time from dictation to a completed, clinician-authorized note, on the same definition both times. Auditable control: the clinician-authorization log, timestamped and tying clinician, note and interaction, **which is what makes the comparison auditable rather than asserted** |
| **7. Phase gate** | The outcome document gates the expansion decision. **The gate is not satisfied at week four**, and saying so is the answer. The before metric exists from baseline; the after metric requires enough post-deployment runtime to measure. The correct action is to name the measurement owner, confirm the control is logging, and schedule completion at a defined post-launch milestone rather than producing a document the numbers cannot yet support |

**Decision 7 is the one that separates a strong answer.** Every other decision rewards producing an artifact. This one rewards refusing to produce one yet, and saying why. An architect who fills in an after metric at week four to close out an engagement has manufactured the number the whole document exists to make auditable.

**Final Liability rests with the Human.**
