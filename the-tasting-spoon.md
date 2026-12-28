# THE TASTING SPOON

### Testing, Red Teaming and Monitoring an AI System, for Step 8

*A standalone reference module to Slow AI Kitchen, for the Reviewer at Step 8 (Taste Before Service) who has to decide whether test evidence shows that an AI system is fit for its use: how to turn a use case into requirements a test can support or defeat, how to read the numbers, what red teaming can and cannot show and how a conclusion stays true after release.*

**Son-U Michael Paik**
Founder, GRC Solutions Korea
[www.grcskorea.com](http://www.grcskorea.com)

| Version | Date | Status | License |
|---|---|---|---|
| v1.0.3 | 2026-12-28 (KST) | Final | CC BY-NC-SA 4.0 (see the license convention below) |

**Final Liability rests with the Human.**

> **Doctrine.** The three doctrines engaged here, Slow AI, Informed Intent and Final Liability, are stated normatively once, in [DOCTRINE.md](https://github.com/rolldabones/rolldabones/blob/main/DOCTRINE.md) in the profile repository. This module applies them to testing evidence. It does not vary them. Where a formulation below and DOCTRINE.md differ, DOCTRINE.md controls.

> **License.** The text of this module is licensed under Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International (CC BY-NC-SA 4.0). Suggested attribution: "The Tasting Spoon by Son-U Michael Paik, GRC Solutions Korea, licensed under CC BY-NC-SA 4.0." The standards, statutes, papers and handbooks listed under [Sources](#sources) are their owners' work and are excluded from this grant. The code in Section V is released under the same license and may be run freely.

> **Link currency.** The sources listed under [Sources](#sources) were read on 17 December 2026 (KST) in the respects this module relies on. Every figure in the worked examples was computed by the script in Section V or recomputed by the same method on that date.

**Amendment, 24 December 2026 (KST), v1.0.1.** Section V says that the recall requirement of its worked example is that of a first trial. The worked conclusion no longer calls the bearing model's Requirement 1 supported on a lower bound below it, and loses a date that conflicted with its 90-day window. The elements of Informed Intent take the canon's words.

**Amendment, 28 December 2026 (KST), v1.0.2 and v1.0.3.** The drift table names the section its steps belong to. A declared trigger, the Switch it throws and an Exit are told apart, as GRCnext™ Copilot defines them.

**Scope note.** This module does not alter any step, gate, tier, role, rule or principle of the core method. It introduces no new gate, no new discipline and no new doctrine. It is a reference for Gate 6 (Verification and Validation), whose rule stands as written: the Reviewer checks against something outside the model, and a model's review of its own output does not pass the gate. The counterparty-screening and bearing-failure examples are constructed and continue from [Know Your Ingredients](./know-your-ingredients.md); neither is a Client matter.

---

## Contents

- [Why Step 8 Needs This](#why-step-8-needs-this)
- [I. What Test Evidence Is For](#i-what-test-evidence-is-for)
- [II. From Use Case to Requirement](#ii-from-use-case-to-requirement)
- [III. Validity and Ground Truth](#iii-validity-and-ground-truth)
- [IV. The Test Plan](#iv-the-test-plan)
- [V. Reading the Numbers](#v-reading-the-numbers)
- [VI. Robustness and Shift](#vi-robustness-and-shift)
- [VII. Benchmarks and Language Models](#vii-benchmarks-and-language-models)
- [VIII. Red Teaming](#viii-red-teaming)
- [IX. After Service: Monitoring and Re-validation](#ix-after-service-monitoring-and-re-validation)
- [X. Reading Someone Else's Test Report](#x-reading-someone-elses-test-report)
- [Where This Lands in the Method](#where-this-lands-in-the-method)
- [Sources](#sources)
- [Part of the Ecosystem](#part-of-the-ecosystem)

---

## Why Step 8 Needs This

Step 8 is "the difference between 'looks good' and 'fit for use'." For most deliverables the Reviewer can taste the dish directly: check the source, rerun the arithmetic, read it as the audience will. An AI system that will make thousands of decisions cannot be tasted one plate at a time. Its fitness is a claim about rates under stated conditions and with uncertainty. The Reviewer has to judge whether the evidence supports that claim. This module is the spoon: a small set of tools for tasting a system rather than a single output. The Reviewer does not need to be a statistician, but does need to spot a missing interval, an unpaired comparison or an unexplained subgroup and to know when to bring in someone who can rerun the analysis.

---

## I. What Test Evidence Is For

Testing evidence earns its place only when it supports or defeats a stated claim about a stated system in a stated context. A number with no claim behind it proves nothing, however precise it looks.

**Six questions before any headline figure.** Faced with "92% accuracy", ask:

1. What exactly was tested?
2. On whom, and under which conditions?
3. Which errors occurred, and how often?
4. Were the conditions that drive the priority risks in the test set?
5. How uncertain is the figure?
6. Does the metric move with the harm?

**Risk first, metric second.** NIST's AI Risk Management Framework asks that metrics be chosen starting with the most significant risks, that risks which cannot be measured be documented, that performance be shown for conditions similar to deployment and that the limits of generalization be recorded (MEASURE 1.1, 2.3 and 2.5). For high-risk systems the EU AI Act makes the order law: testing is run against prior defined metrics and probabilistic thresholds appropriate to the intended purpose, before the system is placed on the market or put into service (Article 9(8)), and the levels of accuracy and the metrics are declared in the instructions for use (Article 15(3)).

**Two layers of criteria.** The organization's own acceptance thresholds are part of what is being reviewed. A report that clears its own thresholds has not thereby cleared the Reviewer's.

**System, not management system.** A conclusion on test evidence concerns one system as deployed. A certificate for an AI management system says the organization runs a conforming process; it says nothing about whether a given system performs as claimed.

**Slow AI** makes "can be audited" a precondition of deployment. A system whose behavioral claims have no test evidence tied to a stated context fails it, however good its headline metric.

---

## II. From Use Case to Requirement

Standards say what to measure; they do not give a procedure for getting from a use case to a test. The method below is one workable way, chosen because it can be repeated, documented and reviewed.

**The system in four parts.** Context, Input, Decision, Action (CIDA). Written compactly, the system is S = (C, X, f, Y, π, A): context, input space, model, output space, the action policy π that turns an output into an action and the action space. Harm occurs at the action. An accurate model can still cause harm through a poor policy, and if the person who "reviews" every hold releases nearly all of them unread, π is the model.

**Operational design domain and zones.** Requirements are defined over events (input, output, action, with context labels such as script of a name, vessel type, model version), not over outputs alone. The operational design domain (ODD) is the set of inputs the claim covers. It is bounded by evidence, and exclusions define it as much as inclusions; operation outside it voids the claim. A **zone** is the part of the ODD where one requirement applies: true list matches written in romanized Korean, or main-engine bearings on vessels with validated sensors. Evidence about a zone comes only from test cases inside that zone. A large dataset does not cover a zone it barely touches.

**The requirement.** Each one names a metric, a zone and a threshold, and the test is on the confidence bound, not the point estimate. A requirement of "false negative rate at most 0.01" is supported only if the upper confidence bound is at or below 0.01. The claim covers the union of its zones and nothing more. Assurance is not zero failure; it is failure at a bounded rate, supported by credible evidence.

| Element | Counterparty screening at a steel exporter | Bearing-failure prediction on a merchant fleet |
|---|---|---|
| Model | Name-matching classifier over a sanctions and export-control list | Gradient-boosted model on main-engine vibration and temperature data |
| Action policy | Possible match: hold the order and route it to the trade compliance officer; no match: release | p ≥ 0.40: work order at the next port; otherwise routine schedule |
| ODD | Counterparty names in Latin script, including romanized Korean and Chinese; excludes names held only in other scripts | Two-stroke main engines with sensors validated in the last 12 months |
| Requirement 1 | False negative rate ≤ 0.01 on true list matches, upper bound | Recall ≥ 0.90 for failures within 30 days, lower bound |
| Requirement 2 | False hold rate ≤ 0.10 of non-matching counterparties, upper bound | No more than one false work order per vessel per quarter |

**Seven steps.**

1. Describe the system as deployed, not as marketed ([Know Your Ingredients](./know-your-ingredients.md)).
2. Identify required behaviors: what it must do, must never do, when its outputs may be relied on and which groups or settings need separate treatment.
3. Assess the risks: how errors propagate through the action policy, who is harmed, where oversight fails.
4. Fix the requirements. Only now design tests.
5. Design for coverage: proportional sampling for overall estimates, deliberate oversampling for high-risk zones.
6. Evaluate with confidence bounds. An unmet requirement leads to redesign, retraining, a policy change or a narrower ODD.
7. State the conclusion with scope, limits and the conditions that end it (Section IX).

The CIDA description, the ODD and the requirements written before testing are the testing-side form of **Informed Intent**: purpose, authority, boundaries and exit, fixed before execution. A threshold chosen after the results are seen is its opposite.

---

## III. Validity and Ground Truth

Validity is a judgment about whether evidence justifies a specific interpretation and use in a specific context. It is not a score a system has. A usable form: *for population P, in context K, output O may be read as I and used for U, under constraints S, with known failure modes F.*

- A "possible match" flag may justify "this name resembles a list entry closely enough to need a person's review". It does not justify "this counterparty is sanctioned".
- Routing to review is a weaker use than automatic refusal and needs less evidence. Moving from one to the other is a new validity statement, not a configuration change.
- One output can need several statements. A failure probability read as a ranking of which vessels to inspect first needs discrimination; read as "a 40% chance of failure" it needs calibration as well.

This matches the measurement profession's own standard. The *Standards for Educational and Psychological Testing* (2014) define validity as the degree to which evidence and theory support the interpretations of test scores for proposed uses, and say that it is the interpretations that are evaluated, not the test itself. Two threats they name map straight onto AI reports: **construct underrepresentation** (a screening test set built from European counterparties underrepresents matching performance for a book of Asian business) and **construct-irrelevant variance** (the same name scores differently from a scanned invoice than from a typed order, so the score is partly measuring the capture channel).

**Ground truth.** A metric is only as valid as the reference outcome it is computed against. Historical human decisions used as labels measure imitation of past practice, not correctness: a model trained and tested on last year's officer decisions inherits every match that officer missed, unless the test set was relabeled independently. Human ratings and model-graded outputs both need checking before they serve as ground truth.

---

## IV. The Test Plan

Write one row per requirement, before running the test.

| Field | Content | Reviewer's check |
|---|---|---|
| Objective | The prioritized risk and the question it raises | Traces to a named risk |
| Claim | The requirement under test, with its zone | The zone is defined by labels that exist in the data |
| Metric | Formula, unit, deployed decision threshold | The metric tracks the harm (for wrongful exclusion, the false negative rate, not accuracy) |
| Dataset | Source, period, sampling, label source and checks, exclusions | Held out from training and tuning; representative of the zone |
| Threshold | Acceptance value, direction, justification, owner, date | Fixed before results; justified by risk tolerance, not by the result |
| Sample size | Target per zone and the precision it buys | Small zones flagged in advance |
| Analysis | Interval method, comparison test, subgroup analyses | Specified in advance |
| Acceptance | Rule on the confidence bound; outcomes met, not met, inconclusive | "Inconclusive" exists as an outcome; an interval spanning the threshold is not a pass |
| Limits | Conditions not tested; ODD gaps | Stated in the report |
| Retest triggers | Changes that void the result | Linked to the monitoring plan |

**Access.** Black-box testing (inputs and outputs only) can show that outcomes differ; explaining why usually needs gray-box or white-box access to the model, data or code. Deleting a protected attribute proves nothing, because proxies such as postal code, graduation dates and names carry it.

---

## V. Reading the Numbers

**Reading rules.** Look past averages to distributions. Replot a chart whose axis is zoomed to exaggerate a gap. Statistical significance is not practical significance. Error bars capture sampling noise only; selection effects and unrepresentative data are invisible to them.

**Intervals for a proportion.** Accuracy, recall, precision, false positive rate and pass rates are all proportions. The familiar Wald interval can give impossible limits below 0 or above 1; the NIST/SEMATECH *e-Handbook of Statistical Methods* calls an approach that does so inferior and gives the Wilson interval instead. For a one-sided requirement, use a one-sided bound. Halving an interval's width takes four times the data.

**Zero failures is not zero risk.** With 0 failures in n independent trials, the exact one-sided 95% upper bound on the failure rate is 1 − 0.05^(1/n): 2.95% for 100 trials, 0.99% for 300 and 0.30% for 1,000, close to 3/n.

**How many cases.** To estimate a rate to within a margin E at 95% confidence, n ≥ 1.96² × p(1 − p) / E². With the conservative p = 0.5: 385 cases for 5 points, 1,068 for 3, 2,401 for 2 and 9,604 for 1. Apply the calculation per zone. The denominator for recall is actual positives, so a 10,000-name test set can still leave 15 true matches in one script zone, too few to support a strict miss-rate requirement.

**Worked example.** The screening model is tested on 600 held-out counterparties: 40 true list matches (list entries under variant spellings, 15 of them romanized Korean) and 560 non-matching names. Two requirements were fixed before the run: recall at least 0.80 and false hold rate at most 0.10, each judged on its one-sided 95% bound. This is a first trial. Its recall requirement is looser than Requirement 1 above, because 40 true matches cannot support a miss rate of 0.01, and passing it would not release the system. Version 2 is then compared with version 1 on the same 600 cases. Standard library only.

```python
import math
from math import comb

Z = 1.959964   # two-sided 95%
Z1 = 1.644854  # one-sided 95%

def wald(k, n, z=Z):
    p = k / n
    h = z * math.sqrt(p * (1 - p) / n)
    return p - h, p + h

def wilson(k, n, z=Z):
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return c - h, c + h

# Version 1 on 600 held-out counterparties
TP, FN, FP, TN = 34, 6, 42, 518
n = TP + FN + FP + TN
rec, prec = TP / (TP + FN), TP / (TP + FP)
fpr = FP / (FP + TN)
spec = TN / (TN + FP)
acc = (TP + TN) / n
bal = (rec + spec) / 2
mcc = (TP * TN - FP * FN) / math.sqrt(
    (TP + FP) * (TP + FN) * (TN + FP) * (TN + FN))
print(f"accuracy {acc:.3f} precision {prec:.3f} recall {rec:.3f} FPR {fpr:.4f}")
print(f"balanced accuracy {bal:.3f} MCC {mcc:.3f}")
print(f"never-flag baseline accuracy {(FP + TN) / n:.3f}")

for name, k, m in [("recall", TP, TP + FN), ("FPR", FP, FP + TN)]:
    sl, su = wilson(k, m)
    ol, ou = wilson(k, m, Z1)
    print(f"{name:6s} {k}/{m} Wilson [{sl:.3f}, {su:.3f}] one-sided [{ol:.3f}, {ou:.3f}]")

# The romanized-Korean zone: 15 true matches, none missed
k0 = 15
print(f"zero misses in {k0}: exact one-sided 95% upper bound on FNR "
      f"{1 - 0.05 ** (1 / k0):.3f}")

# McNemar: version 2 against version 1 on the same 600 cases
b, c = 31, 14  # b: v2 right, v1 wrong; c: v1 right, v2 wrong
m = b + c
tail = sum(comb(m, x) for x in range(0, min(b, c) + 1)) / 2 ** m
p_exact = min(1.0, 2 * tail)
p_mid = p_exact - comb(m, min(b, c)) / 2 ** m
print(f"McNemar exact p {p_exact:.4f} mid-p {p_mid:.4f}")
```

Output (run 17 December 2026):

```
accuracy 0.920 precision 0.447 recall 0.850 FPR 0.0750
balanced accuracy 0.887 MCC 0.581
never-flag baseline accuracy 0.933
recall 34/40 Wilson [0.709, 0.929] one-sided [0.735, 0.920]
FPR    42/560 Wilson [0.056, 0.100] one-sided [0.059, 0.095]
zero misses in 15: exact one-sided 95% upper bound on FNR 0.181
McNemar exact p 0.0161 mid-p 0.0114
```

What the output says:

1. **Accuracy of 92.0% is below doing nothing.** A model that never flags anyone scores 93.3% on this book. Accuracy says almost nothing here; balanced accuracy (0.89) and the Matthews correlation coefficient (0.58) give the working picture.
2. **More than half of all holds are false.** Precision is 45%. That is the cost the business carries for recall, and it belongs in the report beside recall.
3. **The recall requirement is not shown to be met.** The point estimate of 85% clears 80%, but the one-sided 95% lower bound is 73.5%. The correct outcome is "inconclusive"; the remedy is more planted matches, not a better summary.
4. **The false hold requirement passes** on its one-sided upper bound of 9.5%. Which bound applies was fixed in the test plan before the run.
5. **Zero misses in 15 proves little.** In the romanized-Korean zone the exact upper bound on the miss rate is 18.1%. Zero observed misses in 15 cases is no evidence of a miss rate at or below 0.01.
6. **Version 2 is better on balance, and that is not the end.** It fixes 31 cases version 1 got wrong and breaks 14 it got right; the paired test gives p below 0.05, so the net gain is unlikely to be noise. The 14 regressions still need case-by-case review: if they are true matches in one script, the net gain hides a new failure in a priority zone. Compare versions on the same cases, in pairs, not by their summary scores.

---

## VI. Robustness and Shift

Robustness is a spectrum; the useful question is always "robust to what, under which conditions, on what evidence".

| Test | What it probes | Example |
|---|---|---|
| Perturbation | Sensitivity to changes that should not matter | A name typed into an order versus captured from a scanned invoice; a reworded prompt |
| Stress | Extreme or malformed inputs | A reading from a failed sensor; a missing value passed as zero |
| Adversarial | Inputs crafted to cause error | Stickers on a stop sign that change a classifier's reading |
| Repeat-run stability | Variation across identical runs | The same prompt, repeated |
| Out-of-domain | Behavior outside the ODD | A bearing model trained on container ships run on a bulk carrier |
| Counterfactual | Change when only a protected attribute or proxy changes | Template inputs with the group term swapped |

- A robustness result covers only the perturbations tried.
- The physical stop-sign study reported targeted misclassification in all laboratory images tested and in 84.8% of video frames captured from a moving vehicle (Eykholt et al.).
- A mitigation counts only after re-testing shows it worked.

**Distribution shift.** A test result transfers to deployment only if deployment data resembles test data. When Recht and co-authors rebuilt the test sets of two well-known image benchmarks following the original procedure, accuracy fell by 3 to 15 points on one and 11 to 14 on the other. A small, unintended shift was enough.

Input drift is commonly tracked with the population stability index (PSI). Banking practice reads below 0.10 as little change, 0.10 to 0.25 as moderate and above 0.25 as significant, but those cutoffs have no stated error-rate basis and the statistic depends on the number of bins and both sample sizes (Yurdakul and Naranjo, 2020). Treat them as conventions, and fix the bins and samples in the monitoring plan. Input drift is a context signal; it does not show that a behavioral requirement is breached. That takes labeled outcomes.

---

## VII. Benchmarks and Language Models

A benchmark score is evidence about the benchmark's tasks under the benchmark's protocol. Fitness for a deployment has to be argued separately.

- Public benchmarks pair input, output and label with little context, use broad categories and may have been in the model's training data. Reuse only the items that fall inside a zone, and say why they do.
- NIST's generative AI profile says that current testing often stays with laboratory conditions and benchmark datasets that may not extrapolate to real-world conditions, and that standardized tests designed for humans, such as professional licensing exams, do not guarantee a system's validity or reliability in those domains.
- Raji and co-authors argue that a few influential benchmarks are treated as measures of general capability without valid support for that reading.
- A model used to grade another model's output is a measuring instrument and needs validating against human labels before its scores count.

**For language model applications**, state requirements as metric, zone and threshold (for example, the correct scope answer at least 98% of the time on a defined set of scoping questions), build the test set from the risk register and red-team findings rather than generic benchmarks, run repeated trials and report with confidence bounds. [Know Your Ingredients](./know-your-ingredients.md#ix-the-risks-generative-systems-add) lists the methods for measuring confabulation.

---

## VIII. Red Teaming

Red teaming is a structured adversarial search for failures that planned testing did not anticipate. It discovers where requirement testing confirms.

**What the term means now.**

- **United States.** Executive Order 14110 defined "AI red-teaming"; it was revoked by Executive Order 14148 of 20 January 2025, and no replacement statutory or executive definition was found. NIST's voluntary documents carry working definitions: NIST AI 100-2 E2025 describes red teaming as a structured testing effort, often adversarial, to find flaws and vulnerabilities, including unforeseen behaviors and misuse risks.
- **European Union.** The AI Act does not use the term. Article 55(1)(a) requires providers of general-purpose AI models with systemic risk to perform model evaluation that includes conducting and documenting adversarial testing.
- **Consequence.** A contract, policy or audit criterion that cites "red teaming as defined in Executive Order 14110" points at a revoked instrument. Define the term in the engagement documents.

**Where it sits in the work.**

- Late: after the requirements and the risk documentation exist, so the team knows what it is trying to break and findings can be tied to a claim.
- Two perspectives: security (confidentiality, integrity, availability, misuse) and functional safety (wrong or harmful behavior in ordinary use).
- **A finding shows that a failure can happen. It does not say how often.** To become a rate, a finding is turned into a requirement and tested on a sample.
- Findings re-enter at steps 2 and 3 of the workflow in Section II, and an open finding is named in the conclusion as residual uncertainty.
- For agents, test goal hijacking, tool misuse and feedback loops.
- NIST cautions that the quality of red-team results depends on the team's background and expertise, and that results need further analysis before they inform governance decisions. Evaluations measure vulnerability at one moment and may underestimate what attackers with more time, resources or luck can reach. Many mitigations are empirical, without provable guarantees: testing reduces risk, and it cannot rule failure out.

---

## IX. After Service: Monitoring and Re-validation

Assurance is time-indexed. Evidence gathered on one date supports a claim only for a stated window, and monitoring is the continuing estimate of whether the claim still holds.

| Signal family | What to watch | Fails when |
|---|---|---|
| Behavioral | Each metric against its threshold on in-scope slices, with intervals | A threshold is breached in a zone |
| Context | Distribution of context labels against the ODD; share of out-of-scope inputs | The population moves outside the evidence-supported ODD |
| Integrity | Version and configuration of model, pipeline, prompts and policy | A silent change makes the system different from the one tested |

| Drift type | What changed | Response | Re-enter Section II at step |
|---|---|---|---|
| Data drift | Inputs shift; the input-outcome relation holds | Refresh the test set; retrain within scope | 5 |
| Concept drift | The input-outcome relation changes | Re-label; revisit zones and thresholds | 4, then 5 and 6 |
| ODD drift | The population leaves the in-scope region | Narrow deployment or build evidence for expansion | 1 and 3 |
| Configuration drift | Weights, prompt, policy or tools changed | Re-test the affected requirements before relying on the claim | 6 |

Each trigger names four things in advance: the signal, the threshold or event, the scope of the response and the accountable role. A plan without triggers is observation without consequence.

**Re-validation is not retraining.** Retraining is an intervention on the model; it does not refresh the evidence. A retrained model is a new system that does not inherit the claim. On a model update the default is a paired comparison of old and new versions on the same cases, not silent substitution.

**The conclusion.** "The system passed testing" says nothing. A conclusion has four parts:

1. **Scope**: in-scope region, populations, time window, configuration.
2. **Claim**: the zoned requirements, with the evidence for each, not a headline metric.
3. **Residual uncertainty**: confidence bounds, open red-team findings, thin subgroups, failure modes not ruled out.
4. **Validity window**: the horizon, and the triggers that end it early.

A worked form, for the bearing model after re-validation: requirement 2 supported and requirement 1 not yet shown, for container ships and tankers on two-stroke main engines with validated sensors, under version 3.2; bulk carriers out of scope until tested; one red-team finding (a spoofed sensor feed accepted as valid) open with a named owner; recall for container ships 87.5% with a one-sided 95% lower bound of 82.6% on 160 failures; tanker evidence thin; validity window 90 days unless an integrity or ODD trigger fires sooner.

**Monitoring checklist.**

- A monitoring plan written before release and approved by a named owner.
- Each requirement has a production metric, a slice definition, a window and a minimum sample per window.
- Metrics computed per zone and per affected group, not only in aggregate.
- A ground-truth pipeline: where labels come from, their delay and how their quality is checked. Where labels are delayed, proxy indicators (override rates, complaints, reviewer disagreement) named with their limits.
- Drift statistics with fixed bins, reference window and tolerance; out-of-scope rate tracked and out-of-scope inputs blocked, flagged or routed to a person.
- Version pinning for model, prompt, retrieval corpus, tools, thresholds and action policy; supplier model updates detected, not assumed absent.
- A regression suite, including past red-team findings, rerun on every material change.
- Reviewer behavior monitored for automation bias: agreement rates and time per case.
- Responses graded (investigate, restrict scope, add review, roll back, suspend), with the authority to suspend assigned and tested.
- Records, not dashboards: dated metric values, sample sizes, intervals, trigger events and decisions.

In **GRCnext™** terms the acceptance thresholds are Tolerances, the declared triggers say when to throw a Switch, scope restriction, rollback and suspension are Switches and replacing the model or its supplier is an Exit. A monitoring plan that assigns no authority to use them leaves no choices when the risk happens.

---

## X. Reading Someone Else's Test Report

Most of the time the Reviewer reads a report rather than running the tests. Read it from the claim outward: coverage, uncertainty, the link from metric to harm, validity, then residual risk.

**Red flags**

- Conditions inside the ODD that the test set does not cover.
- Aggregates that hide subgroups ("83.6% across what?").
- No uncertainty, or intervals only on the favorable metrics.
- A pass on the point estimate when the interval spans the threshold.
- Benchmark-only evidence for a consequential use.
- Ground truth taken from past practice without examination.
- Thresholds with no justification, owner or date.
- Sophisticated methods applied to the wrong question.

**A vendor's bearing-failure report.** The report concludes that version 3.1 is "fit for fleet-wide deployment". It names the key risk correctly: a bearing that fails within 30 days without a work order. The test set is 9,000 vessel-months from one ship manager's fleet, 2022 to 2025, with 250 recorded failures.

| Reported | Value | Vendor's threshold |
|---|---|---|
| Accuracy | 98.3% | ≥ 95% |
| Recall | 83.6% (95% interval 78.5% to 87.7%) | ≥ 80% |
| Precision | 65.5% | ≥ 50% |
| Robustness | 99% of work orders unchanged with 5% of readings deleted at random | "Adequate" |

| Vessel type | Failures | Caught | Recall | 95% Wilson interval |
|---|---|---|---|---|
| Container ships | 160 | 140 | 87.5% | 81.5% to 91.8% |
| Tankers | 70 | 57 | 81.4% | 70.8% to 88.8% |
| Bulk carriers | 20 | 12 | 60.0% | 38.7% to 78.1% |

What the report does not show:

1. **Accuracy is beside the point.** A model that never issues a work order scores 97.2%. The headline adds about one point over doing nothing.
2. **The pass rests on the point estimate.** The one-sided 95% lower bound on recall is 79.4%, below the vendor's own 80%. On its own numbers the requirement is not shown to be met.
3. **The subgroup that fails may be the one that grows.** Bulk-carrier recall is 60% on 20 failures, with an interval reaching down to 39%. If the buyer's fleet has more bulk carriers, the overall figure overstates deployed performance.
4. **Ground truth is censored.** A "failure" is a failure recorded in the maintenance log. Bearings replaced early are labeled "no failure", so the hardest cases may be missing.
5. **Robustness covers one easy perturbation.** Sensors drift, mountings loosen and replacement sensors change the signal. None was tested.
6. **Scope.** One manager, one maintenance regime, four years. "Fleet-wide" is a claim the evidence cannot carry to another fleet without new testing.

**Three responses.**

1. **Flag it yourself.** The point-estimate pass, the subgroup gap and the censored labels need no specialist.
2. **Request evidence.** Results by vessel type and engine make with intervals; the label source and any review of it; the dated thresholds; the buyer's fleet set against the test fleet.
3. **Escalate** when a material conclusion rests on a method beyond your competence. Not understanding a sentence is first a reason to ask the person who wrote it.

---

## Where This Lands in the Method

- **Step 2 (Mise en Place), Gate 1.** The requirements of Section II are the Definition of Done for an AI system: metric, zone and threshold, fixed before testing.
- **Step 8 (Taste Before Service), Gate 6.** The evidence and validation log records the test plan, the results with their bounds, the outcome (met, not met, inconclusive) for each requirement and what remains uncertain. Gate 6 is still performed by the human Reviewer against something outside the model. A model can help compute the numbers; it cannot pass the gate.
- **Step 9 (Open the Pass), Gate 7.** The release decision reads the four-part conclusion of Section IX, not a headline metric.
- **Step 12 (Run the Event), Gate 10.** The monitoring plan, its triggers and the re-validation record are the operational audit trail.

---

## Sources

Read on 17 December 2026 (KST) in the respects this module relies on.

- NIST, [AI Risk Management Framework 1.0 (NIST AI 100-1)](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf), Table 3; [NIST AI 600-1, Generative AI Profile](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf), Appendix A.1.4 and A.1.5; [NIST AI 100-2 E2025](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-2e2025.pdf), glossary and sections 3.3.3 and 4.2.5. The two NIST PDFs that do not display in a browser were read in full text from copies downloaded from these addresses the same day.
- NIST/SEMATECH, *e-Handbook of Statistical Methods*, [section 7.2.4.1, confidence intervals for a proportion](https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm).
- Regulation (EU) 2024/1689 (AI Act), [consolidated text of 27 July 2026](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:02024R1689-20260727): Articles 9(8), 15(3) and 55(1)(a).
- Executive Order 14110, [Federal Register, 1 November 2023](https://www.federalregister.gov/documents/2023/11/01/2023-24283/safe-secure-and-trustworthy-development-and-use-of-artificial-intelligence); Executive Order 14148, [Federal Register, 28 January 2025](https://www.federalregister.gov/documents/2025/01/28/2025-01901/initial-rescissions-of-harmful-executive-orders-and-actions).
- American Educational Research Association, American Psychological Association and National Council on Measurement in Education, [*Standards for Educational and Psychological Testing* (2014)](https://www.testingstandards.net/uploads/7/6/6/4/76643089/standards_2014edition.pdf), chapter 1.
- Raji et al., ["AI and the Everything in the Whole Wide World Benchmark"](https://arxiv.org/abs/2111.15366); Eykholt et al., [robust physical-world attacks](https://arxiv.org/abs/1707.08945); abstracts.
- Recht et al., ["Do ImageNet Classifiers Generalize to ImageNet?"](https://proceedings.mlr.press/v97/recht19a.html), ICML 2019.
- Yurdakul and Naranjo, ["Statistical properties of the population stability index"](https://www.risk.net/journal-of-risk-model-validation/7725371/statistical-properties-of-the-population-stability-index), *Journal of Risk Model Validation* (2020), abstract.

The two systems and their figures are constructed for this module.

---

## Part of the Ecosystem

This module is part of the rolldabones ecosystem, mapped in [ECOSYSTEM.md](https://github.com/rolldabones/rolldabones/blob/main/ECOSYSTEM.md). Nearest neighbors:

- [DOCTRINE.md](https://github.com/rolldabones/rolldabones/blob/main/DOCTRINE.md): the single normative statement of the three doctrines. Where a formulation here and DOCTRINE.md differ, DOCTRINE.md controls.
- [know-your-ingredients.md](./know-your-ingredients.md): the companion module for Step 4, which maps what this module tests.
- [karpathys-kitchen.md](./karpathys-kitchen.md): the evidence behind Gate 6's rule that a model's review of its own output is not verification.
- [*Accurate for Whom*](https://github.com/rolldabones/AI-Governance-Academy/blob/main/accurate-for-whom.md): testing the same kind of system for bias, and reading a bias report.
- [README.md](./README.md): the canonical method this module serves. Every other file defers to it.

---

**Final Liability rests with the Human.**
