# Lean AI: Proposed Augmentations and Where to Go Next

**Slow AI Kitchen · [Lean AI](../../lean-ai.md) · a proposal for the author's ruling · 2026-12-01 (KST) · [⇥ pending review] · rulings recorded 1 December 2026**

> **Status: proposal.** Nothing here is part of the module, the book or the plan until the author rules it in at a Lean Sunday session. Under rule 3 of the [plan](../PLAN.md) this file is committed on a local branch and is not pushed. It adds no doctrine, step, gate, tier, role or rule. The outside sources were cited from memory when drafted; Part E records what was opened on 1 December 2026 and what was not. Anything still unread stays out of the module (the author's rule 13). The figures are illustrative and `tools/flow.py` recomputes them.

[Purpose] Develop the ideas behind Lean AI beyond module v0.3.1 and recommend substantial changes and a direction.
[Decisions Made] The author's rulings of 1 December 2026 (KST), recorded under Part D: A1 to A5 adopted for module v0.4.0, each only after its source is read; the planning ceiling for D / O set at 0.8; the servant slate, Pilot 0, the Penrose anchor and the Lean AI Diagnostic adopted; v0.4.0 ships as unit 4 on 13 December 2026 and Chapter 1 moves to unit 5.
[Outstanding Items] Goldratt and Out of the Crisis to be read in the book itself; a citable source for the Kingman restatement; the PLAN.md log and cycle table to be updated in the unit 4 release.

## TL;DR

- ⧉ **The central metric rewards lax acceptance.** Cost per accepted outcome falls when the definition of done loosens, because nothing in it counts errors that pass review. Add escaped defects: on the module's own illustration one escape in eight lifts 55.75 to 80.75, a rise of 44.8%.
- **Split review in two.** Review that *detects* errors can be engineered down; review that *accepts* (the owner putting a name to the work) cannot. The real Amdahl ceiling is set by acceptance alone. This reconciles Lean AI with Deming's "cease dependence on inspection" and with Final Liability at once.
- **Treat the owner as a queue, not only a ratio.** The oversight load D / O is a utilization. Queueing theory says waiting explodes well before it reaches one, and bursty AI output makes it worse: at 90% load the review wait is 0.90 days with a steady stream and 2.25 days with batched drafts.
- **Run the program on the Theory of Constraints.** The owner's review is the drum; AI production is roped to it. Build the first servants for the drum (to cut review minutes), not for the producer.
- **Anchor the theory in Penrose, not only in *Organizing Intelligence*.** Edith Penrose's managerial limit on the growth of the firm (1959) is the closest precedent for the owner's-hours ceiling and is stronger ground than a 2026 preprint.

---

## Part A. Five substantive augmentations to the module

### A1. From accepted outcome to relied-upon outcome (the ⧉ gap)

**Issue.** Section 4 divides cost by outcomes accepted. The module admits (The owner's hours, last paragraph) that the arithmetic "has no term for errors that pass unseen" and asks the reader to read material defects alongside it. That is a caveat, not a control. Any owner under budget pressure lowers the cost per accepted outcome by accepting more, and the metric cannot tell rigor from leniency. This is Goodhart's law applied to the module's own headline number.

**Proposal.** Keep cost per accepted outcome and add a second line beneath it in the minimum result set:

**Cost per relied-upon outcome = (case-processing cost + escapes × cost per escape) / outcomes accepted**

where an escape is a material defect found after acceptance, counted by a sampled audit of accepted outcomes at a fixed interval after reliance. This is the external-failure line of the quality-cost model that manufacturing has used since the 1950s (prevention, appraisal, internal failure, external failure; Feigenbaum, *to open*). Read across: the definition of done is prevention, review is appraisal, rework is internal failure and an escape is external failure. Lean AI already counts the first three. It is missing the one that costs the Client.

**Illustration (invented figures, on the module's month).** Of the 8 accepted outcomes, an audit finds 1 escape (a rate of 12.5%), costing 200.00 to correct after reliance. The cost per relied-upon outcome is 80.75, against 55.75 accepted. The rise over 55.75 is 44.8%, larger than the fivefold model price rise in section 4 (23.3%). The point for Chapter 2: the expensive minute is the one nobody spent.

**Recommendation.** Adopt in module v0.4.0. Add the escape audit to the pilot protocol. No new rule: it is an extra line in an existing result set.

### A2. Detection review and acceptance review (refines section 5)

**Issue.** Section 5 treats all review as the serial fraction r and calls r "the price of the power to stop." Deming's third point says to cease dependence on inspection to achieve quality (*to open*). Read together, those two sentences contradict each other unless review is split.

**Proposal.** Write r = r_d + r_a.

- **r_d, detection review:** minutes spent finding what is wrong. This is inspection in Deming's sense. Checks built into each step, a definition of done written as pass or fail cases and servants like the qualifier check move it upstream or remove it. It is reducible, and in Lean terms most of it is waste.
- **r_a, acceptance review:** minutes the owner needs to put a name to work that is already right. That means confirming it meets the purpose, can be explained on a whiteboard and is something the owner will answer for. This is AOTL priced. It is irreducible under **Final Liability**.

The Amdahl ceiling that matters is 1 / r_a, not 1 / r. Lean AI's whole agenda in section 5 is to drive r_d toward zero and leave r_a intact. The test for any servant is then simple: which of the two does it lower? A servant that lowers r_a is removing the owner, and it fails.

**Recommendation.** Adopt in module v0.4.0 as a paragraph in When review is the bottleneck, and have the first servant's Run measure the split (W16's initial review and correction minutes are mostly r_d; final approval is mostly r_a). This also gives Chapter 3, The Stop, its argument: the stop belongs in detection, and acceptance comes after it.

### A3. The owner is a queue (extends The owner's hours)

**Issue.** D / O is read as a pass-or-fail line at one. Queueing theory says that line is in the wrong place. A reviewer at 90% load is not 10% short of trouble; the reviewer is already the reason work waits.

**Proposal.** Read D / O as the utilization ρ of a single server and report two flow measures beside it:

1. **Little's law** (Little 1961, abstract read; it holds for long-run averages when the means are finite and the processes stationary): items waiting = arrival rate × time waiting. It turns a backlog into a lead time anyone can check.
2. **Kingman's approximation** (Kingman 1961; see Part E on which form is cited): wait ≈ ρ / (1 − ρ) × (c_a² + c_s²) / 2 × service time. Waiting grows with load and with variability.

**Illustration (illustrative figures).** An owner who can review 10 items a day, so one item takes a tenth of a day.

| Load ρ | Wait, steady arrivals (c_a² = 1) | Wait, drafts released in batches (c_a² = 4) | Items waiting, batched |
|---:|---:|---:|---:|
| 0.50 | 0.10 days | 0.25 days | 1.3 |
| 0.80 | 0.40 days | 1.00 days | 8.0 |
| 0.90 | 0.90 days | 2.25 days | 20.3 |
| 0.95 | 1.90 days | 4.75 days | 45.1 |

Two things the illustration shows. The owner who is "within capacity" at 0.95 has over 45 items waiting when AI delivers in bursts. And variability costs as much as volume: batching the drafts multiplies the wait by 2.5 at every load. AI is a batch producer by temperament. Leveling its release (*heijunka*) is a Lean AI control in its own right.

**Recommendation.** Adopt in v0.4.0 as a short subsection with a governing sentence of the author's choosing, and set a planning ceiling well below one (the author set it at 0.8 on 1 December 2026; it is his planning choice, not a figure taken from a source). This changes the reading of the governed share: a share of 100% can still be a failing service if its queue is long.

### A4. Drum, buffer, rope (gives "pull, not push" an operating rule)

**Issue.** Section 5 says work is drawn by the owner's capacity and not pushed at it, but gives no mechanism.

**Proposal.** Use Goldratt's drum-buffer-rope and five focusing steps (*The Goal*, 1984, *to open*), mapped as follows:

| Step | In Lean AI |
|---|---|
| Identify the constraint | The owner's acceptance review |
| Exploit it | No owner minute goes to anything a check could catch (drive r_d down, A2) |
| Subordinate everything else | AI drafts are released at the owner's rate, behind a fixed buffer |
| Elevate it | More qualified hours under W22 delegation, or a narrower scope |
| Repeat | When the constraint moves, the weekly review finds where it went |

The rope turns the module's backlog example into a control. Pushed, the 30 drafts a day against 10 reviews leave 100 unreviewed after a five-day week. Roped to the drum with a one-day buffer, at most 10 are ever waiting. The rope is a work-in-progress limit enforced where section 6 already puts limits: in the host or gateway, not in a prompt.

**Recommendation.** Adopt the mapping in v0.4.0. Give the resource envelope of section 6 one more field, the maximum items awaiting review, which is a limit and not a new rule.

### A5. Rolled throughput yield (joins the compounding-error carry-in to Six Sigma vocabulary)

The carry-in on compounding error already writes per-step reliability as p. Manufacturing calls p raised to the number of steps the rolled throughput yield. At p = 0.95 over 10 steps the yield is 0.599; at p = 0.99 it is 0.904. The vocabulary is useful because finance reviewers already know it. **Recommendation:** use the term in Chapter 3 and add first-pass yield per step to the servant ledger. Defer any module change to unit 7.

---

## Part B. Theory: where the paper and Chapter 10 can go

1. **Penrose as the precedent (*to open*).** Edith Penrose's *The Theory of the Growth of the Firm* (1959) holds that the capacities of a firm's existing managers set a limit to its expansion in any given period. Her limit is on the rate of growth, not on the size of the firm, and the owner's-hours ceiling is a rate limit too: hours in a week against oversight demanded in that week. It is that limit in the age of AI: production capacity has become cheap and elastic, so the managerial limit binds sooner and harder. It is stronger ground than *Organizing Intelligence* because it is the established economics of firm growth, and it was written about people answering for work. **Recommendation:** add it to *The Boundary and the Limit* Section 10.2 in the version that also takes in *Organizing Intelligence* (already ruled for a later version), and make it the spine of Chapter 10.
2. **Simon on attention (*to open*).** Herbert Simon's line that a wealth of information creates a poverty of attention (1971) is the cleanest statement of the thesis sentence's first clause. **Recommendation:** use it as the epigraph to Chapter 4, The Owner's Hours, if the wording checks out at the source.
3. **The boundary of the firm restated.** In Coase's terms the firm ends where internal coordination costs more than the market. The Lean AI corollary, offered as a hypothesis: *the governed firm ends where no one can answer.* Past the owners' acceptance capacity, output is still produced, but it is no longer the firm's in any sense that survives a regulator or a court. This is the candidate closing claim of the book, and it is testable at the level of one owner.
4. **Rebound (Jevons).** Section 10 already notes that lower unit cost can coexist with higher total expenditure. The sharper form for Chapter 5: when AI makes drafting cheap, the demand for drafts rises, and the owner's review load rises with it. Lower cost per draft can raise cost per accepted outcome. This is the module's strongest contrary result and the pilot should be designed to catch it.

## Part C. Practice: servants, the pilot and the business

### C1. Build servants for the drum

Order the slate by how many owner minutes a servant removes from detection review (r_d), not by how much it produces. The qualifier check (unit 3) is already the right first choice: it cuts the minutes spent finding dropped qualifiers. Proposed next two, in the order ruled (house-style second, pointer third):

- **The pointer check.** It takes a draft and opens every link and citation, then reports whether each resolves and whether the quoted words appear on the page. This is the author's rule 7 turned into a servant. Mostly code, with one bounded model call for matching.
- **The house-style check, with no model at all.** Length in UTF-16 units, Oxford commas, em dashes, GRCnext™ form, the closing line. It is ordinary software, and saying so is the point: a Lean Tiny Servant that makes no inference is the best evidence Chapter 6, Avoidable Inference, can have. It also costs nothing to run every time.

### C2. Pilot 0: the author's own publishing line

The plan has no pilot, and Client consent (rule 7) will take time. The author already runs a documented value stream with measurable rework: the LinkedIn pre-handover method, with its versions, grades, browser checks and the oversight log of rule 6. **Proposal:** for four Sundays, log each session post's draft count, detection minutes, acceptance minutes, first-pass acceptance and any escape found after posting. Run the pointer and style checks on half the posts and not the other half, alternating.

The limits must be stated with the result. This is n = 1, self-administered, by the person whose thesis it tests, and it is no basis for a savings claim under rule 4. It is the first real r_d / r_a split anywhere in the corpus, and it tests whether the split can be measured at all before a Client is asked.

### C3. The business line

**Proposal:** a fixed-scope Lean AI Diagnostic for a Client owner. For two weeks: measure D, O, the r_d / r_a split and the queue for one named owner's workflows, then deliver the governed share, the escape audit design and a roped release plan. It sells the measurement, not a saving, which keeps it inside rule 4. The scope and price are for the author.

## Part D. Rulings requested, with recommendations

| # | Question | Recommendation | Ruling, 1 December 2026 |
|---|---|---|---|
| 1 | Add cost per relied-upon outcome and the escape audit (A1)? | Yes, module v0.4.0 and pilot protocol v0.3.0 | Adopted |
| 2 | Split review into detection and acceptance (A2)? | Yes, v0.4.0; measured in the first servant's Run | Adopted |
| 3 | Read the owner as a queue, with Little and Kingman (A3)? | Yes, v0.4.0, after both papers are opened | Adopted, after the sources are read |
| 4 | Set a planning ceiling for D / O below one? | Yes; the author sets the figure | 0.8 |
| 5 | Adopt drum-buffer-rope and add "maximum items awaiting review" to the envelope (A4)? | Yes, v0.4.0 | Adopted |
| 6 | Use Penrose as the precedent in the paper and Chapter 10 (B1)? | Yes, in the same later version of the paper as *Organizing Intelligence* | Adopted |
| 7 | Reorder the slate as qualifier, house-style, pointer (C1)? | Yes; the house-style check is the second servant because it needs no model | Adopted |
| 8 | Run Pilot 0 on the author's own posts (C2)? | Yes, four Sundays from 13 December 2026, with the n = 1 caveat in every record | Adopted |
| 9 | Develop the Lean AI Diagnostic (C3)? | Yes as a draft offering; no public pricing | Adopted |
| 10 | When does module v0.4.0 ship? | As unit 4 on 13 December 2026, moving Chapter 1 to unit 5; or keep the plan and fold A1 to A5 into Chapters 2 to 4. Recommended: unit 4, because the chapters should be written on the revised measures | Unit 4, 13 December 2026 |

On the current plan, cycle 1 drafts five of ten chapters and two servants. If cycle 2 mirrors it, it ends on 2 May 2027, and the book's last chapter falls after that. That is the plan's own Amdahl problem: the author's reading time is the drum (30 and 10 minutes so far), and it should be planned as such.

## Part E. Sources, as read on 1 December 2026 (KST)

| Source | For | State |
|---|---|---|
| J. D. C. Little, "A Proof for the Queuing Formula: L = λW", *Operations Research* 9(3), 383 to 387 (1961), doi:10.1287/opre.9.3.383 | A3 | Abstract read in the scan hosted at MIT: the law holds when the three means are finite and the processes strictly stationary. Little's own 2011 retrospective (*Operations Research* 59(3)) adds that over a finite observation interval the relation is numerically exact, which suits a weekly log |
| J. F. C. Kingman, "The single server queue in heavy traffic", *Proc. Cambridge Philosophical Society* 57(4), 902 to 904 (1961), doi:10.1017/s0305004100036094 | A3 | Not read: behind a paywall. The paper gives the heavy-traffic result; the three-factor form used in A3 is the later restatement known as Kingman's formula or the VUT equation. Before v0.4.0 cites it, cite a textbook statement of that form read at the source, and keep the 1961 paper as the origin only |
| E. M. Goldratt and J. Cox, *The Goal* (1984) | A4 | Not read. Cite the book for drum-buffer-rope and the five focusing steps only after reading it |
| A. V. Feigenbaum, "Total Quality Control", *Harvard Business Review* 34(6) (1956) | A1 | Attribution confirmed in secondary sources: prevention, appraisal, internal failure and external failure, with external failure being defects that reach the customer. Original not read |
| W. E. Deming, *Out of the Crisis* (1982), pp. 23 to 24 | A2 | Point 3 wording confirmed in two secondary reproductions: cease dependence on inspection, and build quality in "in the first place". A secondary commentary reports that Deming allowed exceptions where no one yet knows how to build quality in. That supports the r_d / r_a split; confirm it in the book before quoting |
| E. Penrose, *The Theory of the Growth of the Firm* (1959) | B1 | Read only in secondary sources: managerial capacities limit the rate of expansion in any period, not firm size. The book itself is to be read before Chapter 10 |
| H. A. Simon, "Designing Organizations for an Information-Rich World", in M. Greenberger (ed.), *Computers, Communications, and the Public Interest* (1971), pp. 40 to 41 | B2 | Primary text read: "Hence a wealth of information creates a poverty of attention", continuing onto p. 41 with the need to allocate that attention efficiently. Cleared for the Chapter 4 epigraph |

`tools/flow.py` recomputes every figure in this proposal, checks that each appears here and writes `evidence/flow-illustration.json`. Its check is weak for short figures such as 1 and 10, which would match anywhere on the page. Before the figures enter the module, the module's own scripts should take them over with a section-scoped check, as `amdahl.py` does.

**Final Liability rests with the Human.**
