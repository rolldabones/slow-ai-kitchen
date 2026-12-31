# KNOW YOUR INGREDIENTS

### What an AI System Is Made Of, for Step 4

*A standalone reference module to Slow AI Kitchen, for the reader at Step 4 (Read the Kitchen) who has to map a system's real-world setting and needs to know what is inside it first: what a model is, what the system around it adds, where generative systems and agents differ and which questions find the decision hidden inside a technical statement.*

**Son-U Michael Paik**
Founder, GRC Solutions Korea
[www.grcskorea.com](http://www.grcskorea.com)

| Version | Date | Status | License |
|---|---|---|---|
| v1.0.4 | 2026-12-31 (KST) | Final | CC BY-NC-SA 4.0 (see the license convention below) |

**Final Liability rests with the Human.**

> **Doctrine.** The three doctrines engaged here, Slow AI, Informed Intent and Final Liability, are stated normatively once, in [DOCTRINE.md](https://github.com/rolldabones/rolldabones/blob/main/DOCTRINE.md) in the profile repository. This module applies them to the parts of an AI system. It does not vary them. Where a formulation below and DOCTRINE.md differ, DOCTRINE.md controls.

> **License.** The text of this module is licensed under Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International (CC BY-NC-SA 4.0). Suggested attribution: "Know Your Ingredients by Son-U Michael Paik, GRC Solutions Korea, licensed under CC BY-NC-SA 4.0." The standards, statutes, papers and specifications listed under [Sources](#sources) are their owners' work and are excluded from this grant.

> **Link currency.** The sources listed under [Sources](#sources) were read on 17 December 2026 (KST) in the respects this module relies on. Statements of law are as at that date. The law itself is kept in [*AI Governance for Boards*](https://github.com/rolldabones/ai-governance-for-boards); this module states only what Step 4 needs.

**Amendment, 24 December 2026 (KST), v1.0.1.** The statement of Informed Intent takes the canon's words, and one sentence names the training algorithm and the model it speaks of.

**Amendment, 28 December 2026 (KST), v1.0.2 and v1.0.3.** The owner is confirmed, and not first named, at Step 6. Final Liability attaches to the named owner who has all three attributes, and not to whoever sets a threshold.

**Amendment, 31 December 2026 (KST), v1.0.4.** A same-day correction. Section X said, without qualification, that providers of general-purpose AI models must give documentation to downstream system providers. It now states the free and open-source exception of Article 53(2) and the later date in Article 111(3) for models already on the market. Read that day in the consolidated text of 27 July 2026, Articles 53 and 111.

**Scope note.** This module does not alter any step, gate, tier, role, rule or principle of the core method. It introduces no new gate, no new discipline and no new doctrine. It is a reference for Gate 3 (Socio-Technical Context): the questions it adds are ways of answering the questions Step 4 already asks. The two running examples, counterparty screening at a steel exporter and bearing-failure prediction on a merchant fleet, are constructed; neither is a Client matter. The same two examples run through [The Tasting Spoon](./the-tasting-spoon.md), the companion module for Step 8.

---

## Contents

- [Why Step 4 Needs This](#why-step-4-needs-this)
- [I. The Model and the System](#i-the-model-and-the-system)
- [II. Is It an AI System at All?](#ii-is-it-an-ai-system-at-all)
- [III. Four Properties of Any Trained Model](#iii-four-properties-of-any-trained-model)
- [IV. Why Learned Systems Are Harder to Assure](#iv-why-learned-systems-are-harder-to-assure)
- [V. Where the People Sit: Thresholds, Review and Drift](#v-where-the-people-sit-thresholds-review-and-drift)
- [VI. Generative Systems: the Model Is Not the System](#vi-generative-systems-the-model-is-not-the-system)
- [VII. Retrieval, as Deployed](#vii-retrieval-as-deployed)
- [VIII. When the Model Can Act](#viii-when-the-model-can-act)
- [IX. The Risks Generative Systems Add](#ix-the-risks-generative-systems-add)
- [X. Whose Ingredients: the Supply Chain](#x-whose-ingredients-the-supply-chain)
- [XI. Explanations and Documentation as Evidence](#xi-explanations-and-documentation-as-evidence)
- [XII. Red Flags and a Step 4 Checklist](#xii-red-flags-and-a-step-4-checklist)
- [Where This Lands in the Method](#where-this-lands-in-the-method)
- [Sources](#sources)
- [Part of the Ecosystem](#part-of-the-ecosystem)

---

## Why Step 4 Needs This

Step 4 asks what the real-world environment is, what inputs are relied on, what decision is informed, what action follows and who is affected if the output is wrong. A team cannot answer those questions about a system it cannot take apart. Vendors and project sponsors describe systems loosely, and correcting their vocabulary gets nowhere. What works is a small set of questions that find the parts, and enough understanding of each part to know which one carries the risk.

The organizing idea of the whole module is one sentence: much of what drives a learned system's behavior is not learned. The target, the scope, the threshold, the interface, the oversight design and the retraining policy are human decisions, and they are usually where the effective controls sit. Technical fluency for a governance reader means finding the decision inside a technical statement and knowing when a claim needs a specialist.

---

## I. The Model and the System

- **Algorithm.** A finite procedure for getting from inputs to outputs. Sorting invoices by due date is one. Nothing about an algorithm makes it AI.
- **Function and policy.** A function maps data to data: a vessel's sensor readings to a failure probability. A policy maps a situation to an action: "probability at or above 0.40, raise a work order at the next port". Most governance turns on the policy, because the policy is what touches the world.
- **Machine learning.** Methods that derive their behavior from data instead of from rules a person wrote. Generative AI is machine learning that produces new content.
- **Model and system.** The model is the trained input-output function. The system is the model plus everything that makes its output do something: data feeds, thresholds, interface, business rules, human review and logging. The bearing model is a gradient-boosted model scoring vibration and temperature data; the system is that model plus the 0.40 work-order rule, the port scheduling that follows and the engineer who can overrule it.
- **Model and training algorithm.** The training algorithm builds the model from data and then sits idle until retraining. Both are in scope of a review: the training algorithm explains what the model can be.
- **Static and adaptive.** A static model is fixed between releases; an adaptive model changes from data received in use. The difference decides how often evidence goes stale.

**Four questions that find the parts.** Ask them of any system, bought or built, before anything else:

1. What goes in?
2. What comes out?
3. Who set the rule that turns the output into an action?
4. What changes over time without anyone deciding it?

They answer most scope and risk questions at once, and they work on a vendor who will not answer a technical question directly.

---

## II. Is It an AI System at All?

Whether something is "AI" is a question of law for scope and a question of function for risk, and the two answers are reached by different routes.

The EU AI Act defines an AI system in Article 3(1) as a machine-based system designed to operate with varying levels of autonomy, that may exhibit adaptiveness after deployment and that, for explicit or implicit objectives, infers from its input how to generate outputs that can influence physical or virtual environments. The OECD's 2023 definition shares the core wording; NIST's AI Risk Management Framework, which predates that revision, does not use "infers". The European Commission's guidelines on the definition are not binding, but they are how most practitioners read it. Three points from them matter at Step 4:

- **Adaptiveness is optional.** "It does not learn in production" is no argument that a system is out of scope.
- **The test is the system in front of you.** No list or automatic determination is possible; classification turns on architecture and function.
- **The exclusions are narrow.** They cover systems that only speed up or approximate traditional optimization methods, basic data processing such as spreadsheets and dashboards that do not recommend, classical heuristics and simple prediction a basic statistical rule could match.

**A worked case.** A regional insurer deploys a vendor feature that ranks incoming property claims for fast-track payment. The model is a logistic regression trained on five years of settled claims, with fraud investigators' findings as labels. The vendor says logistic regression is "traditional statistics" and the guidelines exclude it.

- **Issue.** Does a logistic regression trained on data to rank claims fall outside Article 3(1) because of its method?
- **Rule.** Article 3(1) requires a system that infers from input how to generate outputs that can influence an environment. Recital 12 excludes only rules defined solely by people and treats learning from data as inference. The guidelines name linear and logistic regression among traditional methods that optimization-acceleration systems may approximate, and exclude systems a basic statistical rule could match.
- **Application.** The optimization exclusion concerns systems whose purpose is computational performance; the ranker is not tuning an optimization routine, it ranks people's claims. Its weights were learned from labeled data, not written by a person. Its output decides who is paid quickly, without a person controlling each rank. The simple-rule exclusion would help the vendor only if ranking by claim amount or by historical average performed as well, and the vendor has offered no comparison.
- **Conclusion.** My inference: the ranker is very likely an AI system, and the vendor reads the guidelines beyond their text. Being in scope does not make it high-risk; that is a separate finding. The law of scope and risk class is in [*AI Governance for Boards*](https://github.com/rolldabones/ai-governance-for-boards/blob/main/05-jurisdictions/eu.md).

The method point outlives the legal one: the method of a system says little about its consequences. Classify by what the system does to whom.

---

## III. Four Properties of Any Trained Model

1. **It maps inputs to outputs.** It does nothing else; everything that turns an output into an action belongs to the system.
2. **It is built from the past.** Explicitly from training data, implicitly from human choices of data, labels and features. A hand-written rule encodes its author's past just as surely.
3. **It is uncertain.** Outputs are estimates; some systems also sample at random, so one input can give different outputs.
4. **It ages.** The model, its inputs and the world it describes change at different speeds.

| Property | Counterparty screening at a steel exporter | Bearing-failure prediction on a merchant fleet |
|---|---|---|
| Input to output | Counterparty name and address in; possible match or no match, with the list entry, out | Main-engine vibration and temperature series in; probability of failure within 30 days out |
| Past, explicit | Matching patterns learned from historical list matches and cleared false hits | Gradient-boosted trees fitted to recorded failures |
| Past, implicit | Which list versions and transliteration rules were used; who labeled past hits as true | Which failures were recorded; which vessels had working sensors at all |
| Uncertainty | Near-matches on romanized Korean and Chinese names; the score has no meaning outside Latin script | Wide on vessel types with few recorded failures |
| Ageing | Lists change daily; new spelling variants appear | New engines, fuel changes and maintenance practice shift the data |

Each class of risk traces to one or more of these properties: unfairness to the past and its implicit choices; opacity to the input-output mapping; accuracy and robustness failures to uncertainty and ageing; privacy exposure to what the model retains and what the system keeps of its inputs. That is why the choice of method is also a choice of risks.

---

## IV. Why Learned Systems Are Harder to Assure

Conventional software does what its code says. A learned system does what its data and objective made it do, which is harder to specify, test and explain. NIST's AI Risk Management Framework lists the risks that are new or greater than those of traditional software. In substance:

- the data may not represent the context or intended use, and ground truth may not exist;
- changes during training, intended or not, can alter performance fundamentally;
- datasets can become detached from their original context or go stale;
- pre-trained models add statistical uncertainty and problems of bias management, scientific validity and reproducibility;
- failure modes of large pre-trained models are hard to predict;
- maintenance is triggered more often by data, model or concept drift;
- testing standards are underdeveloped, and deciding what to test is itself hard;
- side effects may not be predictable or detectable beyond statistical measures.

Two points the list does not make and a Step 4 reader should. First, the human decisions named above (target, scope, threshold, interface, oversight, retraining) are usually where the effective controls sit. Second, automating a decision needs data about the people it decides on, so people the data does not capture well (thin files, unusual names, missing sensors) are filtered before the model sees them. Ask who never reaches the model.

---

## V. Where the People Sit: Thresholds, Review and Drift

A threshold set by a person turns a score into an outcome, and that is where the trade-off between kinds of error lands on people.

- **Thresholds** are often fitted to capacity (how many claims the review team can handle, how many work orders a port can absorb), adjustable by non-technical staff and undocumented. One threshold can produce different error rates across groups.
- **Human review** is real only if it is observable: override rates, time spent, what the reviewer is shown, whether disagreement is possible and recorded, and whether challenging the output costs more effort than accepting it. If the person who reviews every hold releases nearly all of them unread, the model is deciding.
- **Drift.** Performance degrades without any malfunction because the world moves. Validation is a snapshot. A bearing model fitted on one fuel may misread engines after a switch to another, with nothing in the software changed.
- **Feedback loops** arise when the system shapes which outcomes are later observed: claims fast-tracked are rarely investigated, so fraud among them is rarely labeled.
- **Retraining** produces a new model, so earlier evidence does not carry over. Without version records, past decisions cannot be reconstructed.
- **Logging** must trace input, model version, output, threshold, human action and final decision. That trace is the basis for contestability and incident work.
- **Monitoring** often checks uptime, not behavior. Ask what behavior is monitored and who receives the report.

In **GRCnext™** terms the threshold is a Tolerance, version pinning and rollback are Switches and retirement is an Exit. The Step 4 question is which of them will still be available on the day drift is found. And **Final Liability** attaches to the named human owner with decision rights, oversight and the power to intervene, and the threshold is among that person's decisions: a threshold with no named owner is a decision no one answers for.

---

## VI. Generative Systems: the Model Is Not the System

A generative deployment is a model wrapped in a harness, and most of what a reviewer can inspect sits in the harness.

- **The model** is a fixed set of numbers (weights). **The system** adds interface, system prompt, retrieval, tools, memory, filters, logging and human review.
- **Two senses of "probabilistic".** Sampling gives different outputs for the same input. Separately, a small change to the input (a reworded prompt, a different retrieved passage) can change the output sharply even with sampling switched off.
- **What fixes an answer.** Model version, system prompt, user prompt, retrieved or supplied documents and sampling settings, plus tool results where tools exist. Each is a configuration item that needs a version record. Change one and earlier test evidence may no longer apply.

| Layer | What it contains | Who usually controls it | Evidence to ask for |
|---|---|---|---|
| Base model | Weights, tokenizer, training data, safety training | Foundation model provider | Model or system card, provider terms, version identifier |
| Adaptation | Fine-tuning data and method | Provider, platform or deployer | Fine-tuning dataset record, evaluation before and after |
| Harness | System prompt, retrieval index, embedding model, tools, memory, filters, orchestration | Application builder or deployer | Prompt versions, index contents and refresh log, tool permissions, configuration history |
| Operation | Users, human review, action policy, monitoring | Deployer | Logs of full context and tool calls, override rates, incident records |

[Karpathy's Kitchen](./karpathys-kitchen.md) explains from the inside why a language model behaves as it does. This section and the next three are the outside view: what to put in the Step 4 map.

---

## VII. Retrieval, as Deployed

Retrieval-augmented generation (RAG) in most enterprises means: chunk the company's documents, turn each chunk into a vector with an embedding model, store the vectors, turn the user's question into a vector, fetch the most similar chunks, put them in the model's context with the question and generate the answer. The retriever and embedding model are separate components with their own versions and belong in the system description.

Where it fails:

- **Retrieval miss.** The right passage is never fetched. An assistant over a regulation can fetch the article a question names without the definition, set out elsewhere, that decides the answer. If the whole text fits in the context window, chunking it may be the error.
- **Boundary loss.** A definition and its exception land in different chunks.
- **Stale or unauthorized content.** Retrieval ignores document-level access rights unless the harness enforces them, so RAG can show users documents they are not entitled to see.
- **Poisoned content.** Retrieved text can carry instructions (Section IX).
- **Unfaithful answers.** The model ignores or contradicts the retrieved text.

RAG lowers error; it does not remove it. A preregistered evaluation of commercial legal research tools whose vendors had marketed retrieval as eliminating or avoiding hallucination found the tools from LexisNexis and Thomson Reuters each hallucinating between 17 and 33 percent of the time, lower than a general-purpose chatbot but far from the claims (Magesh et al., 2025). The figures describe the versions tested. A retrieval architecture changes the error rate, not who carries it: where the provider's terms disclaim accuracy, the named Human who relies on the answer carries the outcome.

---

## VIII. When the Model Can Act

- **No predefined route.** There is no fixed path to inspect in advance; what has to be reviewed is a trajectory of steps, not a single input and output.
- **Write tools differ in kind from read tools.** Sending, paying, deleting and changing records have effects outside the conversation.
- **Credentials are usually broader than the task.** Reach and retention live in configuration, not in the system description.
- **Memory** can turn one wrong conclusion into a future "fact".
- **Errors compound** from step to step. One successful run shows capability, not reliability.
- **Prompt injection becomes severe** when three conditions meet: the agent reads untrusted content, holds tools with real effects and chooses its own steps. The controls are narrow permissions, confirmation for consequential actions and separating the components that read untrusted content from the components that act.

**Tool connections.** The Model Context Protocol (MCP) is an open protocol for connecting AI applications to data and tools: servers offer resources, prompts and tools that the model can call. Its own specification says that tools amount to arbitrary code execution, that tool descriptions should be treated as untrusted unless they come from a trusted server and that the protocol cannot enforce its security principles itself, so implementers must build consent and authorization. For Step 4, each connected server is a supplier and an input channel: inventory them, record who approved each and treat tool descriptions and tool output as untrusted content.

**Informed Intent** is the authorization standard for an agent: purpose, authority, boundaries and exit, given before the first run by a human who meets the five authorizer conditions. Prompt injection is its mechanical opposite: the agent infers authority from text it happened to read. In **GRCnext™** terms a tool connection is a Pipe and an approval gate is a Switch; ask whether, once a tool call has gone wrong, the action can be reversed, the credential revoked and the agent stopped without stopping the business service.

---

## IX. The Risks Generative Systems Add

**Confabulation.** NIST's term for erroneous or false content that a generative system presents with confidence, including output that diverges from the prompt or contradicts what it said earlier; it notes that the same thing is colloquially called "hallucination" or "fabrication". Next-token prediction optimizes plausibility; nothing in the loop checks truth. It can be measured, and the method should fit the task:

| Method | Needs | How it scores | Limit |
|---|---|---|---|
| Fact-level precision against a trusted source | Outputs plus a reliable source | Split the text into atomic facts and report the share the source supports | Precision only; needs a source for the domain |
| Sampling consistency | Outputs only | Ask the same question several times; facts that vary are flagged | Misses errors the model repeats consistently |
| Semantic entropy | Several sampled answers | Cluster answers by meaning; high spread across meanings signals arbitrary error | Consistent errors show low spread |
| Retrieval triad | Question, retrieved passages, answer | Separate scores for retrieval relevance, faithful use and answer quality | Uses a model as scorer, which itself needs validating |
| Expert-labeled task sets | Outputs plus domain experts | Preregistered queries, hand-coded for correctness and grounding | Costly; the only method that answers a domain claim directly |

**Prompt injection.** Instructions and data share one channel, and a model cannot reliably tell retrieved content from genuine instructions. Direct injection comes from the user; indirect injection is planted by a third party in content the system will read (a web page, an email, a document, a tool result). OWASP's 2025 list ranks it first for LLM applications and says retrieval and fine-tuning do not fully mitigate it. NIST's stance is the one to adopt: assume the model may produce malicious output and design the system around that.

**Data leakage.**

| Path | Mechanism | Control |
|---|---|---|
| Memorization | Training text can be extracted by querying; hundreds of verbatim sequences, including names, phone numbers and email addresses, were extracted from GPT-2 | Keep sensitive data out of training and fine-tuning sets; test for extraction |
| Input reuse | Prompts and uploads may be retained or used for training, depending on settings and terms | Approved tools only; check and record provider terms and settings |
| Retrieval exposure | RAG returns documents the user is not entitled to see | Enforce access control at retrieval time |
| Prompt extraction | System prompts and retrieved rows can be coaxed out | No secrets or credentials in prompts; treat the system prompt as discoverable |
| Agent exfiltration | An injected agent sends data out through a tool | Egress limits; confirmation for outbound actions |

**Bias and toxic output.** Bias enters through corpus text, embeddings, preference training and prompts. The practical test is a template set that swaps only a name or group term and compares the outputs. Toxic output is an action as well as content: an assistant that insults a customer has acted on the organization's behalf.

**Human-AI configuration.** Automation bias, anchoring and over-trust in fluent text. Shadow AI belongs here too: staff use tools whether or not the organization has adopted them, so the risks are already being taken.

**Evaluation difficulty is a risk in itself.** Open-ended answers have no single correct output; public benchmarks are contaminated and saturate; a model grading a model is circular unless the judge is validated. [The Tasting Spoon](./the-tasting-spoon.md) takes this up at Step 8.

---

## X. Whose Ingredients: the Supply Chain

Most organizations run someone else's model, so evidence, access and failure modes are set by position in the chain.

| Role | Typical actor | Holds evidence for |
|---|---|---|
| Foundation model provider | Trains the base model | Training data and process, model evaluations, safety testing |
| Adapter or host | Fine-tunes, hosts or resells access | Adaptation data, hosting configuration, service terms |
| Application builder | Builds the product on the model | Prompts, retrieval design, integrations, product tests |
| Deployer | Uses the product in a business process | Configuration, tool permissions, retrieval data, logs, outcomes, human review |

- The deployer holds evidence mainly for its own layer and cannot grant access it does not have.
- Upstream updates change behavior with no change by the deployer. Ask whether the model version is pinned and what notice the provider gives before retiring one.
- Many products share a few upstream providers, so one upstream fault hits many deployers at once.
- Legal and other professional AI products sit on the same underlying models and share their limits, whatever the packaging.
- Under the EU AI Act, providers of general-purpose AI models must give downstream system providers documentation sufficient to understand the model's capabilities and limits (Article 53(1)(b) and Annex XII). That is the statutory hook for a document request, with two limits. The duty does not apply to a model released under a free and open-source license that meets the conditions of Article 53(2), unless the model poses systemic risk. The provider of a model placed on the market before 2 August 2025 has until 2 August 2027 to comply (Article 111(3)).

**Six questions for any AI tool or vendor:** what data, and from where; which tasks it assists or automates; how outputs are reviewed; whether it keeps learning from inputs; what transparency it offers about how it works; what biases or risks it carries. A supplier that has not considered the risks is a red flag, and the burden then shifts to the buyer.

---

## XI. Explanations and Documentation as Evidence

**Explanations.** An explanation of a model's output is a claim about the model, and it needs testing like any other claim.

| Method | Scope | Needs internals | What it gives | Main caution |
|---|---|---|---|---|
| Model weights | Global | Yes | Association of each feature with the score | Association, not cause; proxies |
| Tree path | Local and global | Yes | The rule and its thresholds | Unreadable when deep or ensembled |
| LIME | Local | No | Weights of a local surrogate model | Random sampling and settings change the answer |
| SHAP | Local, summed to global | Not for the model-agnostic form | Additive shares per feature | Independence assumption; cost |
| Counterfactual | Local | No | The smallest change that flips the outcome | Many valid answers; may be impossible for the person |

Post hoc explanations can be gamed. Slack and co-authors built a scaffold that keeps a classifier's bias on real inputs while choosing what LIME and SHAP report, because both rely on perturbed inputs the scaffold can recognize. An explanation offered by the party being reviewed is evidence of what that party says about its model. Run the method independently, compare it with the model's behavior on chosen inputs and check that it is stable across runs.

**Documentation.** Technical documentation is written for its producer's audience, so most gaps are gaps of attention, not concealment. Read it in four moves:

1. **Sort each statement** into what the system is (description) and how well it works (performance). Descriptions fail by omission; performance claims fail by reaching further than their evidence.
2. **Restore the conditions.** Rewrite every figure with what was left off: which data, which population, which threshold, which version, which date, what uncertainty. "Recall 83.6%" becomes "recall 83.6% at threshold 0.40 on one manager's fleet, 2022 to 2025, one-sided lower bound 79.4%, bulk carriers 60% on 20 failures", and the claim "fit for fleet-wide deployment" no longer follows. The arithmetic is in [The Tasting Spoon](./the-tasting-spoon.md).
3. **Find the evidence.** For each claim: attached, referred to or absent? A claim that points to a document is not yet a claim supported by one.
4. **Classify each gap**: a documentation gap (the work was done but not written), a system gap (the work was never done) or an access gap (the evidence sits with a supplier the organization cannot compel). Each calls for a different remedy; the third is a contracting problem.

---

## XII. Red Flags and a Step 4 Checklist

**Red flags**

- No written reason for the choice of target.
- A performance figure with no data, population, threshold, date or interval.
- "We do not use the protected attribute" offered as the whole fairness analysis.
- A threshold or reward table no one owns.
- Human review with almost no overrides and seconds per case.
- Retraining with no revalidation, or no archive of earlier versions.
- A post hoc explanation presented as the model's reasoning.
- A supplier that cannot say what its system must not be used for.

**Step 4 checklist for an AI system.** Each item should leave a record Gate 3 can inspect.

1. The four questions of Section I answered in writing, with the source of each answer.
2. The system mapped as model plus harness: model and version, prompts, retrieval sources, tools, thresholds, human review and logging (Section VI).
3. The action policy named: who or what turns the output into an action, and who owns the threshold (Section V).
4. The populations the data does not capture well named, with what happens to them (Section IV).
5. Retrieval sources inventoried with owner, refresh schedule and access control at retrieval time (Section VII).
6. Tools split into read and write, with the credential each uses and the actions that need human approval (Section VIII).
7. Untrusted content identified: everything not written by the operator (Section IX).
8. Data classification rule for prompts and uploads; provider retention and training settings checked and recorded (Section IX).
9. The supply chain mapped, with the organization's legal role and the version-pinning and retirement terms (Section X).
10. Documentation read in the four moves, and each gap classified (Section XI).
11. The configuration change log in place, so that a change becomes a trigger for re-testing at Step 8.

---

## Where This Lands in the Method

- **Step 4 (Read the Kitchen), Gate 3.** The context and risk map is incomplete until the system has been taken apart into the parts above. The four questions and the checklist are how the team gets there.
- **Step 5 (Apply Heat), Gate 4.** Bounded AI use presupposes knowing what the AI is connected to. An agent's tools and credentials are its bounds.
- **Step 6 (Name the Chef de Partie), Gate 5.** The owner of the threshold and of each write tool, named at Step 1, is confirmed here.
- **Step 8 (Taste Before Service), Gate 6.** Everything this module identifies as a configuration item is what [The Tasting Spoon](./the-tasting-spoon.md) tests and what a change re-opens.
- **Step 10 (Plan the Menu), Gate 8.** The supply-chain map and the six vendor questions feed the authorized tool registry.

**Slow AI** makes the ability to govern, explain and audit a precondition of deployment. A generative system whose context is not logged, whose model version is not pinned and whose outputs cannot be tested in its own setting fails all three.

---

## Sources

Read on 17 December 2026 (KST) in the respects this module relies on.

- Regulation (EU) 2024/1689 (AI Act), [consolidated text of 27 July 2026](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:02024R1689-20260727): Article 3(1), Article 53(1)(b) and Annex XII, with Articles 53(2) and 111(3) read on 31 December 2026 (KST); [Official Journal text](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=OJ:L_202401689) for Recital 12.
- European Commission, [guidelines on the definition of an AI system](https://digital-strategy.ec.europa.eu/en/library/commission-publishes-guidelines-ai-system-definition-facilitate-first-ai-acts-rules-application) (not binding).
- OECD, [Recommendation of the Council on Artificial Intelligence, OECD/LEGAL/0449](https://legalinstruments.oecd.org/en/instruments/OECD-LEGAL-0449).
- NIST, [AI Risk Management Framework 1.0, Appendix B](https://airc.nist.gov/airmf-resources/airmf/appendices/app-b-how-ai-risks-differ-from-traditional-software-risks/); [NIST AI 600-1, Generative AI Profile](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf); [NIST AI 100-2 E2025, Adversarial Machine Learning](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-2e2025.pdf). The two NIST PDFs, which do not display in a browser, were read in full text from copies downloaded from these addresses the same day.
- OWASP, [LLM01:2025 Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/).
- [Model Context Protocol specification](https://modelcontextprotocol.io/specification/latest), including Security and Trust & Safety.
- Magesh et al., ["Hallucination-Free? Assessing the Reliability of Leading AI Legal Research Tools"](https://doi.org/10.1111/jels.12413), *Journal of Empirical Legal Studies* (2025), abstract.
- Greshake et al., [indirect prompt injection](https://arxiv.org/abs/2302.12173); Carlini et al., [extracting training data from large language models](https://arxiv.org/abs/2012.07805); Slack et al., [Fooling LIME and SHAP](https://arxiv.org/abs/1911.02508); abstracts.
- Min et al., [FActScore](https://aclanthology.org/2023.emnlp-main.741/); Manakul et al., [SelfCheckGPT](https://aclanthology.org/2023.emnlp-main.557/); Farquhar et al., [semantic entropy](https://www.nature.com/articles/s41586-024-07421-0), *Nature* (2024); Es et al., [RAGAs](https://aclanthology.org/2024.eacl-demo.16/).

---

## Part of the Ecosystem

This module is part of the rolldabones ecosystem, mapped in [ECOSYSTEM.md](https://github.com/rolldabones/rolldabones/blob/main/ECOSYSTEM.md). Nearest neighbors:

- [DOCTRINE.md](https://github.com/rolldabones/rolldabones/blob/main/DOCTRINE.md): the single normative statement of the three doctrines. Where a formulation here and DOCTRINE.md differ, DOCTRINE.md controls.
- [the-tasting-spoon.md](./the-tasting-spoon.md): the companion module for Step 8, which tests what this module maps.
- [karpathys-kitchen.md](./karpathys-kitchen.md): the inside view of the same technology, derived from its mechanisms.
- [*AI Governance for Boards*](https://github.com/rolldabones/ai-governance-for-boards): the law of scope and risk class this module points to and does not restate.
- [README.md](./README.md): the canonical method this module serves. Every other file defers to it.

---

**Final Liability rests with the Human.**
