# Self-Check Bank

*Primer Workbook, slow-ai-kitchen v3.0.0. Moved from the Enterprise AI Architecture Primer v1.0.0, Appendix D, on 18 October 2026, so that the Primer is a reference and this folder the practice set; text unchanged except the corrections itemized in the slow-ai-kitchen CHANGELOG; section references are to the [Primer](https://github.com/rolldabones/slow-ai-kitchen/blob/main/enterprise-ai-architecture-primer.md).*

162 questions, grouped by subject, weighted toward the subjects where the work is hardest rather than evenly across the ten. Answer from memory, then check the key. The section reference after each answer says where the material is developed, so a miss sends you somewhere specific.

## Workflow and delegation

1. Name the three owners every solution has, and say what belongs to each.
2. State the three-way delegation rule in one line.
3. Name the three justification criteria for a delegation assignment, each as the question it asks.
4. Reversibility and stakes are not the same axis. Give an example that is low on one and high on the other.
5. State the three outcomes of a delegation decision, and say which one most designs collapse into another.
6. What is the reverse test that most delegation maps are missing?
7. A policy states a spending threshold in prose. Who finds the threshold and who applies it?
8. What three things does over-assigning to Claude do to a process?

## Solution shape and patterns

9. State the four key decisions, in order.
10. Is there an ordering doctrine for the four, and what holds instead?
11. Name the characteristic failure of choosing the entry point first.
12. Name the three layers of the platform map, what each one is chosen for and who in a client organization typically chooses it.
13. A client's regulator requires that processing happen inside its own cloud tenancy. Which layer of the platform map has been constrained, and which two have not?
14. Name all seven primitives with their jobs, and give the distinguishing question for tools versus Skills.
15. Why is a subagent a context-management primitive and not only a delegation primitive?
16. What does a subagent inherit from its parent?
17. Distinguish subagents from agent teams in one sentence, and give the question that tells them apart.
18. When do you reach for a hook rather than a prompt instruction?
19. What is the difference between a tool and an MCP resource, in terms of who decides to use it?
20. Name the rungs of the complexity ladder in order.
21. What two things fall as you climb the ladder, and what does that do to your testing strategy?
22. State Anthropic's rule about adding complexity, and explain what each of its two key words is doing.
23. What are the three augmentations of the augmented LLM?
24. Where exactly is the line between a workflow and an agent?
25. Name the five workflow sub-patterns.
26. What is prompt chaining's trade-off, and why does that make it wrong for a latency problem?
27. What distinguishes parallelization from orchestrator-workers?
28. Name the two variations of parallelization.
29. What are the two signs of good fit for evaluator-optimizer?
30. What must an agent obtain at each step, and what happens without it?
31. Give the two conditions for choosing an agent, and explain why they are conjunctive.
32. Name the four constraints that bind an agent in production, and say whether they are optional.
33. Name Anthropic's three implementation principles for agents.
34. Name the five comparison factors and the question each answers.
35. Why is a workflow rated Low on predictability and an agent High, and what does that tell you about how to read the table?
36. What is the mechanical reason a guardrail is harder to place inside an agent than between workflow steps?
37. Name the two roles in a multi-agent system, and say what the orchestrator never does.
38. Name the three things that must be designed rather than assumed in a multi-agent system.
39. Which multi-agent failure is often unrecoverable, and what are the two design responses?
40. A subagent returns an empty result. What do you do with the run?
41. Where does a human-in-the-loop gate belong in a multi-agent design, and what is the alternative for lower-stakes actions?
42. What is the test for whether you have a reference architecture?
43. Name the five reference architectures.
44. Two of the five names contain an arrow. What does the arrow tell you?
45. What are reference architectures, and what are they not?
46. When do you draw on a second pattern, and what does it mean if you are reaching for one because you have not decided what problem you are solving?
47. Name the three symptoms of the most common reference architecture mistake, and the three non-fixes.
48. Why is switching up the autonomy ladder more expensive than switching down?
49. Give the core trade-off each of Claude.ai, Claude Code and Cowork carries, and the trade-off carried by the direct API and by the SDKs.

## Models, prompting and context

50. Name the four properties of the model and the design verb each implies.
51. What is the value of naming the four properties up front?
52. Why is a model's self-reported confidence poorly calibrated, in terms of the mechanism?
53. Give the four-part risk concentration list for next-token prediction, and the named mitigations.
54. Why does a required schema field cause fabrication, in terms of the mechanism?
55. An instruction's letter and its intent diverge. What is the mitigation, and what is it not?
56. What is the "right altitude" problem, and what are its two failure modes?
57. Name Anthropic's three techniques for long-horizon tasks and the selection rule between them.
58. What is context rot, and what is its architectural cause?
59. Does a larger context window solve attention quality?
60. Name the four questions that design a context system, and the strategy each drives.
61. State the principle distinguishing context strategy from context sizing.
62. What is just-in-time context, what does it buy and what does it cost?
63. Name the four strategies for tool context pressure and what each one reduces.
64. Give the three considerations for deciding between a prompt library and a Skill, and which side of each favors a Skill.
65. In the worked example of a reusable prompt asset, what belongs in the cached prefix, and why?

## Integration

66. Name the four integration mechanisms, say which three move a capability and which one moves a procedure, and give the selection rule.
67. Name the four build-time interfaces, and say what makes MCP and API tool use different layers rather than alternatives.
68. An agent holds tools its role never uses. Name the correct fix and two wrong ones.
69. What is Anthropic's test for whether a tool set is too large?
70. An agent legitimately needs 60 tools. Is the answer removal, and if not, what is it and what is the trade-off?
71. Where do authorization decisions belong, and why?
72. Name four authentication or authorization gaps common in AI integrations.
73. Name the three properties a token presented to a remote MCP server must have, and the failure each one prevents.
74. What is token passthrough, why is it tempting, and what does it actually delete?
75. Why is local versus remote MCP an authorization decision before it is a deployment decision?
76. Agent-to-agent raises two authorization questions the single-agent case never does. Name both.
77. Distinguish server tools from Anthropic-schema client tools, and say why the line matters architecturally.
78. Name two supplied tools that carry an egress or execution risk a design document usually omits, and say what each implies.
79. Why should the latency budget be allocated by segment before any optimization lever is chosen?
80. What almost always owns an unbounded latency tail, and what is the design response?

## Retrieval and knowledge

81. State the retrieval principle, and say why the failure is hard to detect.
82. When should you not build a retrieval pipeline at all?
83. A knowledge base is 150,000 tokens and changes monthly. Design the retrieval approach.
84. Why can retrieval not answer "how many of our contracts contain this clause"?
85. A user searches by contract number and never finds anything. What is wrong?
86. Name the three chunking approaches, what they are chosen by and which one suits contracts and policies.
87. Name the three indexing strategies, what they are chosen by and give three examples of a sparse-retrieval query.
88. What is reciprocal rank fusion, and what property makes it the default?
89. Name the three things every retrieval design trades off, and say which two move in the same direction.
90. State the rule that decides whether retrieval is needed at all, and the threshold attached to it.
91. A counting query returns a wrong number from a retrieval-backed system. Name the correct diagnosis and the wrong fix.

## Evaluation, testing and operations

92. Why must a model grader be asked for reasoning before a score?
93. Your team wants to keep the eval set small because grading is expensive. What does Anthropic's guidance say to do?
94. How many eval sets does a composed two-architecture system need, and why?
95. Why is 97 percent overall accuracy insufficient grounds for reducing human review?
96. What is the single most important item in an observability capture set, and why?
97. What is the difference between a system failure and a quality failure, in terms of instrumentation?
98. What are the four components of a quality commitment you can hold?
99. Why can you not make a quality commitment before an evaluation harness exists?
100. Give the cost optimization order, and name two things not on the list.
101. What does "sizing" mean, and which number actually matters?
102. Give the seven verbs of the ops loop in order.
103. In the ops reference design, what does the machine do and what does the human retain?
104. What is the test of whether documentation is adequate, and which artifact is load-bearing?
105. How many cases does an evaluation set need, and what determines the answer?
106. Describe the failure mode of an evaluation set iterated against for six months, and the two habits that prevent it.
107. The harness score is rising and the production metric is flat. Which one is under investigation?
108. What is the peeking problem, and what is the remedy?
109. Why is reporting a primary metric across twelve segments not twelve free results?
110. Traffic is too low for a clean online split. Name the three honest options and the dishonest one.

## Governance, safety and risk

111. Name the five guardrail layers and say which carries the strongest controls and why.
112. Beyond placing a control, what must you also decide, and what are the three options?
113. Where must untrusted third-party content be placed, and where must your own instructions not be placed?
114. Which of the five human-in-the-loop patterns is a measurement instrument rather than a control?
115. Why is uncalibrated self-reported confidence unusable for review routing?
116. State the discriminator between hooks and permission boundaries, and the separate discriminator between permission boundaries and sandboxing, both under Claude Code's governing layer.
117. Which bias source is most within an architect's control?
118. Why is equal accuracy across two groups not sufficient evidence of fairness?
119. Which named constraint in the regulated-industry constraints table rules out a route on the ground that a BAA exists for a different configuration than the one in use, and why does BAA existence alone not settle the question?
120. A healthcare network holds a confirmed AWS BAA. A competing proposal would negotiate a separate Anthropic BAA instead. Name the deciding factor, and the row of the regulated-industry constraints table that confirms it.
121. Under the GDPR row of the regulated-industry constraints table, which delivery route cannot be confirmed for residency, and what do you do instead?
122. Government-authorized delivery routes run on a lag relative to commercial releases. What does that mean for a design that names a specific Claude model and a FedRAMP requirement together?
123. What distinguishes binding AI legislation from every other framework family, and what does architecture owe the determination?
124. Why is a hook attached to an observe-only event not a control?
125. An enterprise policy and a project setting disagree. Which applies, and why does the answer matter?

## Stakeholder work and adoption

126. Name the three rooms and what is decided in each.
127. Who is interviewed first and second in discovery, and why is the second the highest-value interview?
128. What is the single most design-determining discovery question, and what does it drive?
129. Name the five-part structure for presenting a decision and the part most often missing.
130. Which lifecycle phase is most reliably botched, and what does the failure look like?
131. Name the five business value pillars and say what each one selects.
132. The same contract review workload is designed under efficiency and under a turnaround commitment. Name two ways the architecture differs.
133. Three parties hold three different pillars for the same system and nobody has noticed. What is the architect's move?
134. Which instrument does each pillar name, and why does the owner matter as much as the number?
135. What are the five questions the input stage must answer, and which two answers are characteristically omitted?
136. What is the characteristic omission of the output stage, and why does it bite specifically in AI systems?
137. The feedback stage is designed but nothing improves. Name the missing element.
138. Name three requirements the four-stage pass produces that pattern selection alone never raises.
139. What does the review asymmetry mean for sizing an AI-assisted delivery pipeline?
140. A program reports higher deployment frequency and higher change failure rate in the same quarter. What has happened?

## Enablement and productivity

141. Name the four development workflows, and the wrong answer to reject when complexity is already stated in the requirements.
142. State the shared-versus-personal diagnostic pattern: symptom, cause and fix.
143. What four things does an automated review pipeline require?
144. What is the success measure the word "enablement" implies?
145. Name the four configuration scopes in precedence order and what belongs in each.
146. Distinguish slash commands, Skills and plugins by the question each answers.
147. Why is the marketplace the governance artifact rather than the plugin?
148. Name the four AI-assisted delivery integration points and the characteristic failure of each.
149. State the three rules for an agent doing live incident diagnosis.
150. What is the failure mode of agent-assisted diagnosis, and what contains it?

## Product mechanics and figures

151. In what order does prompt caching process the prompt, and why does that order matter?
152. Your application pays a cache write on every request and never records a read. What is wrong, and what is the fix?
153. What happens if your cached prefix is below the model's minimum cacheable length?
154. Which single change invalidates the entire cache, and what does that imply about how you treat that artifact?
155. Name three benefits of prompt caching beyond cost.
156. Name the two errors that occur at the edge of the context window, the status code each returns and the third failure that returns no error at all.
157. One parameter is often a better lever than switching models. Which, and what does it trade?
158. Which model generations take adaptive thinking with the effort parameter as the recommended control, and what happens to `budget_tokens` on each?
159. Which model tier do you start a new deployment on absent other constraints, and what is the documented default for the unsure case?
160. Name the five end-user entry points, and which one is purpose-built for engineering rather than general knowledge work.
161. Name Claude Code's six permission modes, and which two are scoped to unattended or CI use rather than interactive work.
162. Name the six delivery routes and, for each, the one fact that most directly signals when a client should pick it.

## Answer key

1. What Claude does: work benefiting from language understanding, summarization, planning, drafting or tool-mediated action. What existing systems do: anything the client has already paid to make reliable, being the order-status service, the policy engine, the rules table, the database of record. What humans do: the judgment calls, the exception paths, the approvals, the moments where being right matters more than being fast. (1.3)
2. Claude owns the judgment and drafting work; existing systems own what the client already paid to make reliable; humans own the consequential calls. (1.3)
3. Reversibility: can a wrong call be undone? Stakes: what does a wrong call cost? Accountability: who must answer for it? (1.3)
4. A message sent to a client is cheap and irreversible; a miscalculated quote caught before issue is expensive if it escapes and fully reversible before it does. Different designs follow: the first needs a gate before sending, the second needs a check before release. (1.3)
5. AI-appropriate work, human-retained work and collaborative work where Claude drafts and a person decides. Collaborative work is the one that gets collapsed into AI-appropriate, which strips out the provenance and the real point of refusal that an approved draft needs. (1.3)
6. For every step assigned to Claude, name the thing that verifies it. If you cannot, add verification or move the step. (1.3)
7. Claude may find the threshold in the policy; the policy engine, an existing system, must apply it. (1.3)
8. Makes it more expensive, slower and harder. Slower is the counter-intuitive one. (1.3)
9. What part of the work does Claude own; what is the shape of the work; can you name the reference architecture; where does your work interact with Claude. (2.1)
10. No general doctrine. Do not treat the four as stages: recognize which decision is in front of you, as each one rewards a different move. Two narrower claims hold. Naming a reference architecture up front saves expensive pivots, and over-assigning to Claude is the most common and most expensive early mistake. (2.1)
11. The team commits to a surface because it is familiar, then discovers the work does not fit it and rebuilds. The tell is that someone can name the tool but not the architecture. (2.1)
12. Entry points, chosen for the user and the work, typically by product with the architect. Build-time interfaces, chosen for the engineering team and the integration, by engineering. Delivery routes, chosen for the client's cloud, by infrastructure, procurement and compliance. (2.3)
13. The delivery route, and only that. The entry point and the build-time interface are untouched. Conflating the three is the most common source of muddled architecture conversations, and the practical cost of the error is either killing a viable deployment or waving through a non-compliant one. (2.3)
14. Tools (ACT), MCP (CONNECT), Subagents (ISOLATE / PARALLELIZE), Hooks (GUARANTEE), Skills (PACKAGE A PROCEDURE), Agent Teams (COORDINATE PEERS), Dynamic Workflows (COMPOSE AT RUNTIME). Tools versus Skills: does it create a new capability, or describe how to use existing ones? (2.3)
15. Because it works in a clean context and returns only a condensed summary, so verbose exploration never enters the parent's window. (2.3)
16. Nothing. Not history, not other subagents' findings. Everything must be written into its instructions. (2.3)
17. A subagent receives a scoped sub-task handed down from a parent and returns a result; an agent team is multiple agents working as coordinated peers, each owning part of a larger goal. The question: is the work handed **down**, or **across**? (2.3)
18. When the rule must hold every time. Hooks are deterministic; prompts are probabilistic. Financial, legal and irreversible actions get hooks. (2.3)
19. A tool is used reactively, when the model decides mid-task that it needs something done. A resource is fetched proactively by the application, with no model decision involved. (2.3)
20. Single call; augmented call; chaining; routing; parallelization; evaluator-optimizer; orchestrator-workers; dynamic workflow; autonomous agent; agent team. (2.4)
21. Predictability and testability. A fixed path can be tested step by step; an agent's path differs run to run, so climbing invalidates your testing strategy. (2.4, 2.5)
22. Add complexity only when it demonstrably improves outcomes. "Demonstrably" means measured, not argued. "Only" puts the burden of proof on complexity, not on simplicity. (2.4)
23. Retrieval, tools and memory. (2.4)
24. Who controls the control flow. In a workflow your code decides what happens next; in an agent the model does. (2.4)
25. Prompt chaining, routing, parallelization, orchestrator-workers, evaluator-optimizer. (2.4)
26. It trades latency for higher accuracy by making each call an easier task. So if the problem in front of you is latency, chaining makes it worse. (2.4)
27. Whether the subtasks are pre-defined. Parallelization's are known in advance; orchestrator-workers' are determined by the orchestrator from the specific input. (2.4)
28. Sectioning, being independent subtasks run in parallel, and voting, being the same task run multiple times. (2.4)
29. That responses demonstrably improve when a human articulates feedback, and that the model can provide such feedback. (2.4)
30. Ground truth from the environment, such as tool results or code execution. Without it the agent cannot assess progress, catch its own errors or adapt. (2.4)
31. The path through the work cannot be enumerated in advance, and the cost of an unexpected or inconsistent output is acceptable and recoverable. Conjunctive because unpredictability alone does not license an agent: an unpredictable path with an unrecoverable failure mode means the work does not belong to an agent as scoped. (2.4)
32. Constrained tool entry points, per-turn budgets, explicit permissions and stopping criteria. They are not optional. They keep an agent from becoming a liability. (2.4)
33. Maintain simplicity; prioritize transparency by showing planning steps; carefully craft the agent-computer interface through tool documentation and testing. (2.4)
34. Predictability, can you enumerate the steps in advance? Error cost, what does a wrong answer cost: a retry, an audit, a lawsuit? Observability, can your operations team see what happened and reconstruct why? Latency budget, what is the user-visible deadline? Cost, what is the per-request token cost at your expected volume? (2.4)
35. Because the ratings grade how much of that factor's burden the pattern imposes on you, not the level of the named quality. A workflow imposes no unpredictability burden because you wrote the path; an agent's trajectory is unpredictable by design. Read every cell as "how much of this will hurt," so Low is favorable throughout. (2.4)
36. In a workflow the control flow lives in your code, so there are seams between steps where deterministic guards sit. In an agent the model's trajectory is the control flow, and there is no code boundary where a guard can sit. (2.4)
37. The orchestrator and the subagents. The orchestrator owns the goal: it decomposes the work, decides what to delegate and synthesizes the results into a single answer. It never does the sub-task work itself; its job is delegation and synthesis. Subagents own scoped sub-tasks: each runs in its own context, does one piece and returns a result. (2.4)
38. How the work is decomposed into sub-tasks; how each subagent's result is structured so the orchestrator can combine it; how the orchestrator resolves conflicts or gaps when the results come back. Each of the three has a default a designer falls into without deciding, which is why **assumed** is the word doing the work. (2.4)
39. The orchestrator losing the goal or its synthesis state. Protect orchestrator state, and checkpoint progress so a failed run can resume rather than restart. Everything else in the table is recoverable, and the asymmetry is the point: make subagent work idempotent and retryable, and protect the orchestrator's state. (2.4)
40. Validate each result, retry or re-route the failed unit, then record the gap rather than failing the run. The correct behavior on an unrecoverable sub-task failure is to degrade with a recorded gap, not to abort. (2.4)
41. Before any irreversible or high-stakes action a subagent would otherwise take autonomously. The alternative for lower-stakes actions is to **sample** them, not to gate each one and not to ignore them. The gate is positioned by the risk and reversibility of the action about to be taken, the same two axes as reversibility and stakes in the delegation criteria, and it is part of the orchestration design rather than something bolted on afterward. (2.4, 2.12)
42. Can you name it? If not, you have an accretion: no known failure modes, no cost model, no precedent. (2.5)
43. Agent; Retrieval-augmented generation (RAG); Document processing pipeline → Evaluator-optimizer; Customer-service / ticket triage → Routing; Coding agent (agentic exploration with deterministic edit/test/review steps). (2.5)
44. That the left side is a problem class and the right side is one of the workflow sub-patterns, so the arrow reads "is well served by." Reference architectures are proven pairings of a recurring problem to a pattern, not a separate taxonomy, which is why every row carries a cross-reference back to the pattern material. (2.5)
45. They are documented patterns for how to wire an LLM application together to solve a recurring class of problem, already proven in the Claude ecosystem. They are references to adapt, not specifications to implement as drawn: the goal is explicitly not matching a problem to a fixed design and building it exactly. (2.5)
46. Draw on a second when the two parts of your problem break in different ways that are worth managing separately. If you are reaching for a second because you have not decided what problem you are solving, adapt a single pattern instead: that is a design decision you are deferring, not a pattern you are applying. Composing two roughly doubles the surface area you maintain, so when in doubt, pick one. (2.5)
47. Symptoms: stale chunks; results that shift with each index refresh; answers that contradict what is in the database. Non-fixes: a better chunker or embedding model, a shorter refresh interval, a higher similarity threshold. The fix is a tool call to the system that owns the live state. (2.5)
48. Because switching up invalidates your testing strategy: control flow moves to the model, and what could be tested step by step no longer can. Context passing, error propagation and provenance all become new problems. (2.5)
49. Each entry point carries its own core trade-off: Claude.ai trades zero build cost against zero integration; Claude Code is purpose-built for engineering, which is the trade-off, since it is the wrong shape for non-engineering work; Cowork trades real system actions against supervision overhead. The build-time interfaces trade maximum control against maximum responsibility for the direct API, and ergonomics against control for the SDKs. (2.8)
50. Next-token prediction → verify. Knowledge → supply. **Working memory** → curate. Steerability → constrain. (2.2)
51. It keeps later design conversations precise: you can say "this is a knowledge-boundary problem" instead of debating whether the model is "good enough." (2.2)
52. "I don't know" is itself just a plausible continuation, selected on the same basis as any other output. Nothing in the mechanism inspects the model's own state. (2.2)
53. Names, dates, citations, statistics. The named mitigations are citations, uncertainty signaling and generator-verifier loops, plus routing specific factual lookups through tool calls or authoritative sources. (2.2)
54. Because generation is continuation. Filling the field is a more plausible continuation than leaving it empty, so a required field the source lacks gets invented. (2.2)
55. Restate the goal explicitly alongside the instruction. It is not repeating the instruction more emphatically, not adding constraints and not lengthening the prompt. (2.2)
56. Getting a system prompt's specificity right. Too brittle: hardcoded if-else logic in prose. Too vague: high-level guidance that assumes shared context. (2.7)
57. Compaction, structured note-taking, subagent architectures. Compaction for tasks needing extensive back-and-forth; note-taking for iterative development with clear milestones; multi-agent where parallel exploration pays dividends. (2.2)
58. As token count rises, recall accuracy from context decreases. Cause: transformers create n-squared pairwise relationships, which stretches thin as length grows. Models also see shorter sequences more often in training. (2.6)
59. No. Windows of all sizes remain subject to context pollution and relevance concerns. A bigger window does not buy attention quality. (2.6)
60. "What does the model need at the start?" drives the monolithic baseline. "What does it need from the most recent steps?" drives the progressive window. "What might it need to fetch on demand?" drives the retrieval layer. "What earlier material can be compressed without losing decision-relevant detail?" drives the compaction policy. (2.6)
61. Context strategy and context sizing are separate decisions that interact but do not determine each other. Treating them as one is where most context-management designs go wrong. (2.6)
62. Maintaining lightweight references and loading data at runtime through tools. Buys scale, relevance and lean context, plus behavioral signal from the reference metadata. Costs round trips, and requires good tools and heuristics or the agent wastes context chasing dead ends. (2.6)
63. Tool search reduces definitions loaded up front; programmatic tool calling reduces tool-result round trips; prompt caching reduces the cost of repeated tokens without reducing their number; context editing removes stale tool results from history. Pick the one matching where your tokens are actually going. (2.6)
64. Repeatability, distribution, governance. A Skill is favored when the procedure is stable and run the same way every time, distributed across teams or products needing the same procedure and needs versioning, approval and rollback. A library is favored when the prompt is assembled and tweaked per use, shared within one codebase or team and lightly governed. (2.7)
65. The role, tone rules, output contract and never-promise guardrail, as the stable prefix, with only the ticket and manual section as per-request content. Dynamic content before the breakpoint changes the prefix on every call, so the cache never hits. (2.7)
66. Direct API or CLI, MCP and agent-to-agent move a **capability** across a boundary; the **Skill** moves a **procedure**, and it belongs in this decision because it has a request-time surface, a publication surface and a runtime dependency. One rule covers all four: prefer the simplest mechanism satisfying reuse and ownership. One consumer, call directly; a capability surface owned once and used by many, MCP; two autonomous systems delegating goals across an organizational boundary, agent-to-agent; one procedure that must be versioned and distributed and whose sandboxed runtime is acceptable, a Skill. (3.1)
67. Direct API, SDKs, MCP, Agent SDK. MCP is the protocol for sharing a tool entry point across multiple clients; API tool use, available through the direct API or an SDK, is how Claude calls a tool inside one request. An MCP server exposes tools that any MCP-aware client then calls using API tool use, so the two compose rather than compete. (2.8)
68. Remove them from the configuration. Wrong: adding logging and adding a confirmation prompt. Both are detective or compensating controls that do not reduce attack surface. (3.2)
69. If a human engineer cannot definitively say which tool should be used in a given situation, the model cannot be expected to do better. (3.2)
70. No. Removal answers excess *privilege*; this is excess *scale*, and the answer is tool search, deferring definitions until Claude searches for them. The trade-off is one extra round trip on first discovery, which is why below roughly ten tools loading everything up front is faster. (3.2)
71. Outside the model, in code, before the action executes. A probabilistic component cannot enforce a deterministic rule, and the model is not a security boundary. (3.5)
72. Any four of: shared privileged service account; agent inheriting full operator scope; the model asked to enforce authorization; credentials in shared configuration; long-lived credentials with no revocation; no per-request attribution; tenant bleed in retrieval; injected content treated as authority; over-broad scope at the connector. (3.5)
73. Audience binding, so a token issued for one server is not replayable against another. Governed or dynamic client registration, so the client population is enumerable and revocation is surgical rather than a broadcast. And no token passthrough, so the server obtains its own credential downstream rather than forwarding the caller's. (3.5)
74. Forwarding the caller's downstream token instead of exchanging it. It is tempting because it removes a credential exchange and appears to preserve end-user identity. It deletes the boundary between the connector and the system behind it, so a scope granted for the connector becomes a scope held against everything the connector can reach. (3.5)
75. A local server runs with the desktop user's ambient authority: their filesystem, their network position, their authenticated sessions. Nothing in the protocol constrains that and no central function can see it. Anything reading or changing regulated data therefore belongs in a remote server behind the gateway, where token, scope, audience and log are all controlled. (3.1, 3.5)
76. On whose behalf is the calling agent acting, and does the receiving agent get to know, since authenticating the agent is not establishing the human principal. And how far does delegation extend, which requires authority to attenuate at every hop and the chain to be recorded. (3.5)
77. Server tools are executed on Anthropic's infrastructure; client tools are executed on yours from a published schema. The line is a data-flow decision: a server tool means content leaves your boundary, and for web search and web fetch the system also reaches the public internet from there. It belongs in the data-flow diagram and the residency assessment, and it is invisible in the one line of code that enables it. (3.3)
78. Web fetch, which retrieves content the system did not choose, making every fetched page untrusted input. And code execution, which runs generated code, a capability the risk tier must have contemplated. Neither is an argument against use; both are an argument for naming them in the architecture. (3.3, 4.2, 4.4)
79. Because the easiest lever to pull is rarely the one that owns the wall clock. Teams spend quarters on model latency in systems whose retrieval stage dominates. Instrument every segment separately, budget against the ninety-fifth percentile rather than the median, and leave headroom unassigned. (8.10, 3.9)
80. A retry loop, a tool call without a timeout, or a cache miss on a cold path. The response is an explicit deadline for the whole request, propagated to every segment so each knows how much time remains, plus a defined answer for what the system returns when the deadline passes. A partial answer on time is a design decision; a complete answer late is often an incident. (8.10)
81. Retrieval is for stable knowledge: things that were true yesterday and will be true tomorrow. Tool use is for live state: things whose current value is owned by a system and changes independently of your index. Hard to detect because the system shows no error signal: normal latency, no errors, a fluent and confident answer and nobody in a position to notice except the user whose own data it is. (2.5)
82. When the corpus fits comfortably in the context window and rarely changes. Cache it in the prefix: simpler, more accurate, often cheaper. (5.3)
83. Skip retrieval. At 150,000 tokens it is under Anthropic's ~200,000-token threshold, so put the whole corpus in a cached prefix and re-warm it after each monthly update. Simpler, more accurate and cheaper than a pipeline, with no ingestion or index freshness to operate. (5.3)
84. Retrieval samples; it does not enumerate. It will answer confidently from the handful of chunks it retrieved. Use a structured query. (5.3)
85. Purely semantic search with no lexical component. Semantic matching is weak on exact identifiers. (5.3)
86. Fixed-size, semantic and hierarchical, chosen by the structure of the source material and not by a default size. Hierarchical suits structured documents such as contracts, manuals and policies, where section context carries meaning, and it retrieves at the level that fits. (5.3)
87. Dense (embeddings), sparse (keyword, for example BM25) and hybrid, chosen by the query pattern. Three sparse examples: part numbers, statute citations, error codes. Hybrid is the common production case. (5.3)
88. The standard way to merge the two ranked lists a hybrid index returns: each result is scored by its rank in each list, and the combined score favors items that rank well in both. It is the default because it is **low-tuning**: ranking rather than scoring means it never has to reconcile two incompatible scoring scales. (5.3)
89. Retrieval quality, latency and maintenance. Quality and latency move in the same direction, not against each other: smaller chunks and hybrid indexing raise both, while larger chunks and dense-only indexing lower latency and maintenance but miss exact-match queries. (5.3)
90. Retrieval is for stable knowledge; tool use is for live state owned by a system of record. Below roughly two hundred thousand tokens of corpus, the retrieval layer may not be needed at all and the whole corpus can be supplied directly. (5.3)
91. The diagnosis is that retrieval cannot answer counting queries: similarity returns a sample, not a population. The wrong fix is a better chunker, a shorter refresh interval or a higher similarity threshold. The correct move is a tool call to the system that owns the count. (5.3, 5.4)
92. Asked for a bare number it gives everything a middling score. Forced to state strengths, weaknesses and reasoning first, it differentiates. (8.2)
93. The opposite of keeping it small. The principle is to prioritize volume over quality: automate the grading and expand the set, because many automatically graded cases beat few hand-graded ones. Human grading is to be avoided where possible and reserved for calibration. (8.2)
94. Two, one per architecture, never a single set for the composed system. The reason: a system that looks healthy at the top level can be masking failures in one of its components. Each architecture carries its own eval contract. (2.5, 8.2)
95. It can mask complete failure on one document type or one field. Segment before concluding. (8.5)
96. A correlation identifier tying every step of one logical request together. Without it, multi-step systems are undebuggable. (8.5)
97. A crashed request appears in the logs. A fluent, well-formatted, confidently wrong answer does not. Logs tell you the system ran; only evaluation and sampled review tell you it was right. (8.5)
98. A named task-appropriate metric; the population it applies to; the routing rule for the remainder; the agreed consequence of a miss. (8.8)
99. Because a quality commitment requires the evaluation apparatus: a defined metric, a measurement method, a segment breakdown and an agreed threshold. Availability is a different promise with a different remedy, and if someone has already made a quality commitment on your behalf, surface it early. (8.8)
100. Measure, fix the retry and re-ask loops, cache the stable prefix, lower effort, trim what is not used, defer tool definitions, route by difficulty, parallelize, collapse tool-call chains, batch what is not blocking, stream, shorten the output before the prompt and only then reconsider the model, with an eval run. Not on the list: truncating required content and downsizing the model doing the hard work. (8.10)
101. Capacity and cost modeling: volume and peak, token split, call multiplier, unit prices, sensitivity, feasibility. The number that matters is cost per completed outcome. (8.10)
102. Notice, triage, reproduce, diagnose, propose, review, capture. (8.9)
103. The machine collects the period's errors, discards noise, deduplicates so a hundred instances of one failure are one problem, diagnoses each distinct issue against the codebase and produces a proposed change. The human retains the decision: nothing applies without review. (8.9)
104. Whether a competent person who has never met you could operate, diagnose and safely change the system. The load-bearing artifact is the architecture decision records, because they are the only thing preventing the next person from unknowingly undoing a deliberate choice. (8.11)
105. A floor of thirty to fifty per segment you intend to report on, not thirty to fifty in total, and beyond that the effect size you need to detect against the measured noise floor. Run the unchanged system against the set several times and treat the spread as the floor: a difference smaller than it is not a result. (8.2)
106. It becomes a training set: every revision was selected because it moved the score on those cases, so the score measures fit to the set rather than capability. Hold out a portion from the start and check it only at a release gate, and rotate cases, retiring those every version passes and replacing them from production failures. (8.2)
107. The harness. Production is the population and the set is the sample, so when they disagree the field is right. Look first at whether the set still resembles the live distribution, and resist the reading that production is noisy. (8.2)
108. Checking an online test repeatedly and stopping when it turns significant inflates the false-positive rate, because each look is another chance for noise to cross the line. The remedy is a stopping rule fixed in advance: a target sample size, or an explicitly sequential design whose thresholds account for repeated looks. A continuously watched dashboard is a peeking machine. (8.6)
109. It is twelve tests, and at a conventional threshold roughly one will look significant by chance. Nominate the primary metric and primary segment in advance and treat the rest as exploratory, generating hypotheses for the next test rather than conclusions for this one. (8.6)
110. Lengthen the window and accept the delay; test on a faster-moving proxy metric validated separately against the outcome metric; or abandon the online test and rely on offline comparison plus staged rollout with tight monitoring. The dishonest option is running the underpowered test anyway and presenting the result as evidence. (8.6)
111. Input, model, tool, output, process. The tool layer, because that is where actions happen and its controls are deterministic. (4.4)
112. What happens when it fails. Fail closed for safety-critical or irreversible actions; fail open with alerting only where blocking causes more harm and the action is reversible; or degrade to human review. (4.4)
113. Untrusted content goes **only in tool results**, never in system prompts or plain user text blocks, because Claude is trained to treat tool-result content with skepticism. Your own instructions must **not** go in tool results, for the same reason: they may be ignored or flagged as an injection. Put them in a following user turn or a mid-conversation system message. (4.4)
114. Sampled review. It tells you the error rate; it does not prevent the unsampled remainder from being wrong. (2.12)
115. It is poorly calibrated and is confidently wrong precisely on the hard cases, which is where the signal was needed. Usable only after calibration against a labeled set. (2.12)
116. Hooks govern what must happen before or after an action; permissions govern what the agent is allowed to touch. Sandboxing governs what the agent is physically capable of reaching regardless of what it asks; the environment itself enforces the boundary rather than the agent's judgment or an approval prompt. (2.8)
117. The retrieval corpus. The architect chooses what is indexed, and skew in the corpus is inherited by every answer. (4.5)
118. Because equal accuracy with unequal error *types* is still unfair: a false positive and a false negative have different consequences for the person affected. (4.5)
119. HIPAA. A BAA that exists for one configuration does not extend to another, so an uncovered route is ruled out even when the client holds a BAA elsewhere. Feature eligibility also matters, since beta features are generally excluded from BAA coverage unless explicitly listed as eligible. (2.8)
120. The existing, already-confirmed BAA under AWS Bedrock, against a not-yet-negotiated BAA for the competing direct API proposal. Confirmed by the HIPAA row: an uncovered configuration is ruled out even where a BAA exists elsewhere, and BAA existence alone is not sufficient. (2.8)
121. Microsoft Foundry. Its residency guarantees cannot be confirmed here. Verify against the Foundry route's current documentation before relying on it for residency. (2.8)
122. The model named may not yet be available on the government-authorized route at all, regardless of which route otherwise fits the compliance requirement. The real constraint may be "confirm the model is offered on that route," not just "pick the FedRAMP-authorized route." (2.8)
123. It is entered by operating a system rather than adopted voluntarily, and the obligations depend on the role the organization holds rather than on how it describes itself. Architecture owes a factual record precise enough to support the determination: what the system does, what it is used for, what data it processes, what a human can and cannot override, and what changed since the last assessment. Scope, tier and role are legal conclusions. (4.16)
124. Because a control must be able to refuse. A hook that can only observe is telemetry. When a design says a step is mandatory, the question is which hook class enforces it and whether that class can block. (2.8)
125. Managed policy wins, ahead of the command line, then project settings, then user settings. It matters because a control placed in version-controlled project settings can be lifted by anyone with commit rights to the repository it was meant to constrain, which makes it documentation rather than a control. The test is whether the person the control binds can change it. (2.8)
126. Discovery, where the real requirements are set (1.2); approval, where a trade-off is won or lost (9.3, 9.7); handoff, where the design either survives your absence or quietly degrades (8.11, 10.6).
127. The business owner first, for the outcome and the metric that frame everything else. The people who do the work today second, because they know how it actually works rather than how the process document says, and they hold the unmeasured current error rate that becomes your baseline. Highest-value, most frequently skipped. (1.2)
128. What is the consequence of a specific error? It drives whether human review is required, whether controls must be deterministic, which model tier is justified, the latency budget, the evaluation set and project viability. (1.2)
129. The decision, the options considered, the criterion used, the option chosen and the consequences accepted. The fifth is the one most often missing, and it is what distinguishes a professional recommendation from advocacy. (9.7)
130. Handoff. The design lives in the architect's head, operators inherit something they cannot reason about, and quality degrades quietly because nobody knows what normal looks like. Handoff is a property designed for from the beginning, not an event at the end. (10.6)
131. Efficiency, transformation, productivity, cost and performance service level commitments. The pillar selects what the design optimizes, the metric it is measured against and the baseline that metric needs. Name the pillar before defending the design. (2.1)
132. Under a commitment, extraction runs on arrival rather than in a batch and capacity is sized for the peak rather than the mean; a degraded path returns a partial summary rather than queuing; and caching targets time to first token rather than cost per document. Same workload, same model, different architecture, and neither is better in the abstract. (2.1)
133. Force the question at intake, in writing, because it is answerable in one sentence then and unanswerable once three parties have a stake. Where they genuinely conflict the sponsor arbitrates, and the decision is recorded with the pillars that were not chosen named explicitly. (2.1)
134. Cycle time for efficiency, a previously non-existent outcome measure for transformation, throughput per person with rework alongside for productivity, cost per completed outcome including human minutes for cost, and the committed percentile as users experience it for service levels. The owner matters because an unowned baseline is renegotiated at the moment it would have been inconvenient. (2.1, 8.7)
135. Where each input originates and who owns it; what validates shape and content and what happens on failure; what the maximum size is and what happens above it; which inputs are untrusted; and how much of the available data actually needs to reach the model. Size and failure are omitted: designs specify the happy input and discover the ceiling in production. (2.5)
136. The failure form and the idempotent write. It bites because retries are unavoidable and agents retry on their own initiative, so a write that never considered a retry duplicates records. (2.5, 3.3)
137. The route. Measurement without a defined path by which a result changes a prompt, a retrieval configuration or a model choice, under a named approver, is reporting rather than feedback. (2.5, 8.8)
138. The idempotent write, the licensed unclassifiable or absent value, and the correction signal the architecture generates for free and most implementations discard. Pattern choice gives the shape; the four stages give what the shape has to survive. (2.5, 2.4)
139. Generation is cheap and review is not, so every integration point raises the volume presented for human judgment while judgment capacity stays fixed. Size against review capacity rather than generation capacity, and treat an unreviewed merge as a defect rather than as throughput. (7.5)
140. Work has moved downstream into incidents and the productivity claim is unearned. Change failure rate is the metric that decides the argument, which is why the baseline has to be taken before the rollout rather than after. (7.5)
141. Plan first, direct execution, test first, independent review. Reject "start directly and switch to planning if complexity emerges" when the complexity is already stated in the requirements. (7.5)
142. Symptom: a new team member is not receiving the team's conventions. Cause: someone put them in a personal location, where version control cannot distribute them. Fix: move them to the project. (7.5)
143. Run non-interactively, or the pipeline waits forever; request machine-readable output; supply project conventions so generated work matches house standards; on re-runs, supply the previous findings and ask only for what is new or still outstanding. (7.5)
144. That the team runs the system without the architect. Success is the architect's absence being unremarkable. (8.9)
145. Managed policy for non-negotiable prohibitions; command-line invocation for run-specific choices including pipeline permission mode; project settings, shared for team conventions and local for personal deviations; and user settings for individual ergonomics. Managed policy beats the command line, which beats project settings, which beat user settings. (2.8)
146. A slash command stops a team retyping one instruction. A Skill stops a team re-explaining a multi-step procedure without paying context for it on every task. A plugin, distributed through a marketplace, ships a versioned and revocable bundle of both plus subagents, hooks and server definitions to a large population at once. (2.8)
147. Because it makes the configuration estate enumerable, which is the precondition for saying what is deployed, revoking a component that turns out to be wrong and evidencing that the deployed standard is the documented one. Configuration distributed by pasting files into a chat channel does none of the three. (2.8)
148. Change review, which fails on volume that trains the team to dismiss everything. Test generation, which fails by writing tests against the implementation so they pass permanently and detect nothing. Pipeline gating, which fails on non-determinism at the gate. Documentation generation, which fails by describing intent rather than behavior, and is then trusted. (7.5)
149. Read before write, enforced by the credential and permission mode rather than by instruction. A proposed fix enters normal change control, with the emergency procedure that already exists as the route. And the trace identifier is the handoff, so an estate where an agent cannot rebuild a failed run from its identifier has just measured its own instrumentation. (8.9)
150. Confident narrative: a coherent causal account produced whether or not the evidence supports one, arriving during an incident into an audience that wants one. Require the account to cite the specific log lines, trace segments or code paths it rests on, treat an uncited step as a gap, and record it with its evidence so the post-incident review can test it. (8.9)
151. Tools, then system, then messages, up to and including the block marked with the breakpoint. It matters because each level builds on the previous one, so a change at one level invalidates that level and everything after it. (2.7, Appendix I)
152. The breakpoint sits on a block that changes every request, typically one containing a timestamp or the user message. Cache writes happen only at the breakpoint, and the lookback finds only entries prior requests actually wrote, so nothing ever matches. Move the breakpoint to the last block that is identical across requests. (2.7, Appendix I)
153. Nothing is cached, and **no error is returned**. You have to check `cache_creation_input_tokens` and `cache_read_input_tokens`; if both are zero, caching did not happen. (2.7, Appendix I)
154. Modifying a tool definition, meaning its name, description or parameters, invalidates the whole cache. It implies tool definitions should be treated as a stable versioned artifact rather than something tweaked casually. (2.7, Appendix I)
155. Lower latency, specifically time-to-first-token; **rate-limit relief**, because cache hits are not deducted against rate limits; the ability to afford twenty or more high-quality examples in a prompt that would otherwise be too expensive. Pre-warming also removes the first-request latency penalty. (2.7, Appendix I)
156. Token limit exceeded returns **400 `invalid_request_error`**, prompt too long, rejected before generation. A raw body over the byte limit returns **413 `request_too_large`**. The third is generation running into the window: no error, the request succeeds and the output is cut short. (2.2, 2.6, Appendix I)
157. Effort. It trades intelligence for latency and cost within a single model. (2.6, Appendix I)
158. Opus 4.6 and later, Sonnet 4.6 and later. `budget_tokens` is deprecated on the 4.6 generation. Adaptive thinking is the only available mode on Claude 4.7 and later, which is why the models overview states that `budget_tokens` is not accepted on those models rather than deprecated. (2.6, Appendix I)
159. The vendor's stated default: start capability-first on it and move down a class only on evidence from the evaluation set (8.2). The models overview names the current Opus-class model, "for most workloads" (Appendix I, `vendor.start.default`). A class is not a pinned generation, and the figure is perishable. (2.6, Appendix I)
160. Claude.ai, Claude Code, Claude Cowork, Claude in Chrome, Claude for Excel. Claude Code is purpose-built for engineering, and it could be the wrong shape for a customer-service product or any non-engineering workflow. (2.8, Appendix I)
161. Default, `acceptEdits`, plan mode, auto mode, `dontAsk`, `bypassPermissions`. `dontAsk` and `bypassPermissions` are the two scoped to unattended or CI use. `dontAsk` auto-denies anything that would prompt; file reads in the working directories, read-only Bash commands, allow-rule matches and PreToolUse hook approvals still run. It is the mode for locked-down CI. `bypassPermissions` skips permission prompts and most safety checks; deny rules, explicit ask rules and a few listed actions still apply. It is for isolated containers and virtual machines without internet access only. (2.8, Appendix I)
162. Anthropic first-party: no binding cloud commitment, wants newest features immediately. AWS Bedrock: a committed AWS enterprise agreement. Claude Platform on AWS: an AWS commitment to draw down, but first-party feature timing and cache isolation matter more than Bedrock's operational model. GCP Vertex AI: the rest of the ML stack already lives in Vertex AI. Claude Models on Google Cloud (Anthropic managed): Google Cloud paper and billing with the Claude API operated by Anthropic. Microsoft Foundry: a Microsoft enterprise agreement and identity through Entra ID. (2.8, Appendix I)

**Final Liability rests with the Human.**
