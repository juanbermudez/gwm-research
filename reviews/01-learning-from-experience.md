---
review_version: 1
goal_id: oak-priors-for-lucy
paper_id: 01
source_title: Learning from experience instead of curated datasets
source_date: 2026-07-13
review_date: 2026-07-15
review_status: COMPLETE
verdict: PILOT_LATER
confidence: high_on_evidence_audit_moderate_on_lucy_transfer
---

# Review: *Learning from experience instead of curated datasets*

## Executive verdict

The essay does **not** test its title claim. It never compares learning from an experiential stream with training on a curated dataset, never measures a continual learner under distribution shift, and never evaluates an acting agent. What it demonstrates is narrower: in two synthetic, immediately supervised prediction streams containing many known distractor inputs and additive target noise, the authors' IDBD-style methods produce qualitatively more selective parameter updates than an underspecified SGD baseline.

That narrow result is relevant to Lucy, but only as a warning and a future baseline. Lucy should not let every archived event update every predictor. Per-feature or per-group plasticity adaptation deserves a controlled challenger arm after P9 supplies attributable outcomes. The essay does **not** justify training now, replacing Lucy's deterministic and Bayesian incumbents, adopting NetworkIDBD, building a modular learner, or claiming that experience-first continual learning is a validated scaling direction.

**Lucy verdict: `PILOT LATER`.** Preserve the mechanism as a P10-A/P11-A baseline candidate, conditional on delayed-label replay and stronger controls. **Reject** the essay as evidence for the whole P7-P13 architecture or for “experience instead of curated datasets.”

**Confidence:** high that the published evidence is insufficient for the broad claim; moderate that meta-gradient plasticity will be useful for Lucy, because Lucy's outcome stream does not satisfy the experiment's supervision assumptions.

## Citation and evidence labels

The Oak essay has no substantive section headings or page numbers. Citations therefore identify its figures, numbered body paragraphs, and corresponding lines in the archived HTML. “Oak ¶1” begins with “Learning from experience is different…” at local HTML line 132; subsequent paragraph numbers count only article-body prose, not captions. The primary source is the [live Oak essay](https://oaklab.ai/posts/learning-from-experience-instead-of-curated-datasets), archived at `sources/html/01-learning-from-experience.html`.

This review uses the following labels:

- **DEMONSTRATED** — directly shown by a reported experiment, within that experiment's scope.
- **INFERRED** — a conclusion reconstructed by this reviewer from the source or Lucy plan; it is not directly established by the source.
- **PROPOSED** — an author's architectural or research recommendation not established by the reported evidence.

“Demonstrated” does not mean independently replicated. None of the essay's experiments was rerun for this review.

## 1. Claim under test

The title implies a comparative scaling claim: learning continually from raw experience is a better direction than learning primarily from human-curated datasets. The essay's actual chain of argument is:

1. **PROPOSED:** curated-dataset algorithms can treat all examples as useful, whereas raw experience contains predictable and unpredictable components (Oak ¶1-2; local HTML lines 132-133).
2. **DEMONSTRATED, narrowly:** a displayed SGD run reacts to noise across many synthetic inputs, while a displayed IDBD run concentrates on the one designed relevant feature (Figs. 4-5; lines 205-238).
3. **DEMONSTRATED, narrowly:** a displayed NetworkIDBD parameter map concentrates large first-layer weights in the central MNIST region, while the displayed SGD map contains large weights across the whole 64×64 input (Figs. 7-8; lines 279-312).
4. **PROPOSED:** inability to avoid learning noisy associations is a fundamental reason current systems learn poorly from noisy online streams; large IID mini-batches or replay reduce this problem but fit online continual learning poorly; learned credit assignment is the preferred remedy (Oak ¶20; local HTML line 313).

The experiments bear on item 2 and, more weakly, item 3. They do not directly test items 1 or 4.

### Claim ledger

| Claim | Evidence class | Assessment |
|---|---|---|
| The displayed constant-stream SGD baseline has noisy predictions on the 4,096-feature linear example. | **DEMONSTRATED** | Supported qualitatively by Fig. 4. No numerical error, uncertainty, or run-to-run evidence is reported. |
| The displayed IDBD run isolates the predictable component better than that SGD run. | **DEMONSTRATED** | Supported qualitatively by Fig. 5, conditional on undisclosed settings and the chosen run. |
| NetworkIDBD causes large first-layer weights to concentrate in the known signal region of NoisyMNIST. | **DEMONSTRATED** | Supported only by a thresholded parameter visualization in Fig. 8. This is not a predictive-performance result. |
| SGD, Adam, and RMSProp generally “absorb noise.” | **INFERRED / overgeneralized** | The essay shows only an SGD visualization. Adam and RMSProp are named but not reported as experimental arms. |
| Large minibatches or replay are the main way current algorithms avoid the limitation. | **PROPOSED / incomplete** | Gradient averaging is one variance-reduction mechanism, not the only alternative. Schedules, regularization, robust losses, feature selection, averaging, and explicit uncertainty are not tested. |
| Current systems cannot learn well from online experience because of indiscriminate credit assignment. | **PROPOSED** | No real experience stream, nonstationary task, acting agent, or state-of-the-art system is evaluated. |
| Better learned credit assignment is necessary for effective experiential continual learning. | **PROPOSED** | Plausible, but necessity is not established and “credit” conflates feature relevance, optimizer plasticity, temporal attribution, and causal action credit. |
| Experiential learning is a better scaling direction than curated-data learning. | **NOT TESTED** | There is no curated-data treatment, equal-data comparison, scaling curve, downstream task, or hybrid treatment. |

## 2. Formal setup reconstructed from the essay

### 2.1 Linear stream

The prose implies the following supervised stream. Let $x_t \in \{0,1\}^{4096}$, with every coordinate sampled independently as Bernoulli(0.01). Only $x_{t,1}$ is structurally predictive. The target appears to be

\[
y_t = x_{t,1} + u_t + \epsilon_t,
\]

where $u_t$ is an independent impulse that is $+1$ or $-1$ with total probability 0.01 and zero otherwise, and $\epsilon_t \sim \mathcal{N}(0,5)$. The predictor is linear, $\hat y_t=w_t^\top x_t$, initialized at zero and updated online to reduce sample squared error. This reconstruction combines the successive modifications described in Oak ¶3-9 and Figs. 1-4 (local HTML lines 134-220). The essay does not explicitly write the joint equation, state whether the Gaussian noise replaces or augments the impulse noise, or define the random variables' independence; those are reviewer inferences.

The comparison is described only as “gradient descent combined with the SGD optimizer” versus IDBD for the same number of steps (Oak ¶9-11; lines 206-238). The wording is technically imprecise: SGD is itself an update method, and the step-size, schedule, training horizon, target normalization, intercept, loss reporting window, and model-selection procedure are absent.

### 2.2 IDBD mechanism

For linear least-mean-squares prediction, IDBD gives each coordinate a positive step size \(\alpha_i=e^{\beta_i}\). In simplified notation, it updates

\[
\beta_{t+1,i}=\beta_{t,i}+\theta\,\delta_t x_{t,i} h_{t,i},
\qquad
w_{t+1,i}=w_{t,i}+\alpha_{t+1,i}\delta_t x_{t,i},
\]

and maintains $h_i$, a decaying trace of recent changes to $w_i$. Consistent current and recent updates raise a coordinate's step size; reversals lower it. This is meta-gradient adaptation of plasticity, not a semantic oracle that recognizes “useful experience.” See [Sutton (1992)](https://aaai.org/Papers/AAAI/1992/AAAI92-027.pdf), Eqs. 3-6 and algorithm Fig. 2, publication pp. 172-173 (PDF pp. 2-3).

The original paper demonstrated IDBD only for a **linear** LMS learner. It explicitly placed nonlinear extension beyond scope ([Sutton 1992](https://aaai.org/Papers/AAAI/1992/AAAI92-027.pdf), p. 173, paragraph after Fig. 2) and concluded that its experiments neither established IDBD as the best nor the fastest step-size optimizer (p. 175, “Conclusion”). Those qualifications matter because the Oak essay supplies no derivation for NetworkIDBD.

### 2.3 NoisyMNIST stream

The nonlinear example embeds a 28×28 MNIST digit in the center of a 64×64 binary canvas. Background pixels are Bernoulli(0.01). A digit appears with probability 0.10; its clean target is +1 for odd and -1 for even, otherwise zero. Gaussian target noise has mean zero and variance five. The network has one hidden layer of 10,000 ReLUs; input weights are initialized uniformly in \((-10^{-4},10^{-4})\) and output weights at zero (Oak ¶12-17; Fig. 6; local HTML lines 241-281).

The reported diagnostic renders only connections whose magnitude exceeds 0.0002 after training. SGD and NetworkIDBD are compared through these thresholded maps (Oak ¶17-19; Figs. 7-8; lines 281-312). The essay does not specify NetworkIDBD's update equations, whether plasticity is per-weight or factored, its meta-step size, the SGD step size, the number of samples, digit sampling policy, optimizer schedules, or evaluation protocol.

## 3. What the evidence actually establishes

### 3.1 Linear result

**DEMONSTRATED:** For at least the displayed run and chosen settings, IDBD's predictions visually reveal the rare +1 component more clearly than SGD's predictions (Figs. 4-5). This is consistent with IDBD reducing plasticity on coordinates whose updates alternate under noise.

**Not demonstrated:** superiority in mean squared error, calibration, convergence rate, adaptation after change, compute-adjusted accuracy, or robustness across seeds and hyperparameters. The plots have no uncertainty bands or tabulated values. “Same number of steps” does not imply a matched comparison because IDBD carries per-coordinate traces and step sizes and thus uses more state and arithmetic. Sutton's original accounting estimated roughly 3× the memory and computation of plain LMS for its linear task ([Sutton 1992](https://aaai.org/Papers/AAAI/1992/AAAI92-027.pdf), p. 175, “Conclusion”).

### 3.2 Nonlinear result

**DEMONSTRATED:** The thresholded NetworkIDBD weight map in Fig. 8 is spatially selective in a way that the displayed SGD map in Fig. 7 is not.

**Not demonstrated:** that NetworkIDBD predicts parity more accurately, generalizes to unseen digits, tracks a changing task, retains older knowledge, or improves any agent decision. Weight localization is a mechanistic diagnostic, not an endpoint. A method can have diffuse weights and good predictions, or sparse-looking weights and poor predictions. The hand-designed spatial separation between signal and distractors also makes the visualization unusually favorable: the evaluator already knows that the central square is relevant.

### 3.3 Support from the cited IDBD lineage

Sutton's primary experiment is stronger than the essay's reporting but still narrow. On a 20-input drifting linear tracking task with five permanently relevant coordinates whose signs changed, IDBD attained reported MSE of about 1.5 versus about 3.5 for the best shared-step LMS treatment, with standard errors below 0.1 ([Sutton 1992](https://aaai.org/Papers/AAAI/1992/AAAI92-027.pdf), Experiment 1, pp. 173-174, Fig. 3). It drove irrelevant-coordinate step sizes toward zero and relevant ones near an empirically optimal 0.13 (Experiment 2, p. 174, Figs. 4-5). This establishes that per-feature step-size meta-learning can help in a constructed linear tracking problem.

It does not establish NetworkIDBD, deep continual learning, sparse delayed feedback, causal credit, or the replacement of curated datasets.

A later primary analysis is also more cautious than the essay. Degris et al. show IDBD beating classic SGD, RMSProp, and Adam on simple weight-flipping and rate-tracking problems, but report that IDBD's best meta-step size shifts by **five orders of magnitude** when target scale changes. They call practical deep-network step-size optimization an open problem and propose combining normalization with meta-gradient optimization rather than treating IDBD as solved ([Degris et al. 2024](https://arxiv.org/abs/2401.17401), §§3-5 and §8, especially Fig. 4 on PDF p. 7). This supports investigating the mechanism while directly weakening any production-readiness inference.

## 4. Nearest competing explanation and strongest counterarguments

### 4.1 The result may be optimizer variance control, not “learning from experience”

The simplest explanation is standard stochastic approximation: with additive noise and a non-vanishing step size, online SGD fluctuates around an optimum. IDBD reduces step sizes for coordinates whose updates repeatedly reverse, lowering steady-state variance. That is valuable, but it is not evidence that the learner understands which events are experiential signal or that it solves general credit assignment.

A decaying-step SGD learner can suppress stationary noise, although it eventually loses the ability to track change. Regularization, iterate averaging, robust losses, explicit feature selection, or uncertainty-aware Bayesian updates offer other bias-variance trade-offs. The essay does not compare them. The scientifically defensible conclusion is therefore “adaptive coordinate-wise plasticity can outperform one fixed-plasticity baseline on these streams,” not “SGD cannot learn from experience.”

### 4.2 The baseline is not auditable

The fixed or scheduled step size is the decisive control in a noisy online problem, yet it is unreported. There is no sweep, validation rule, oracle-tuned baseline, L2-regularized baseline, Polyak/Ruppert averaging, Adam/RMSProp result, Autostep result, compute match, or relevance-mask upper bound. Because IDBD adds a meta-learning rate, its own tuning protocol must also be disclosed. Without those controls, algorithm identity is confounded with hyperparameter choice and state budget.

### 4.3 The streams are not meaningfully continual

Both Oak demonstrations appear stationary: feature frequencies, signal location, target rule, and noise law are fixed. No task boundary or drift is reported. The 1992 IDBD experiment does include controlled sign drift, but its set of relevant features remains fixed. Neither source tests representation turnover, abrupt context change, recurring regimes, long delays, capacity saturation, catastrophic forgetting, or interference across heterogeneous tasks—the phenomena that make continual learning difficult.

### 4.4 Immediate privileged targets are doing most of the work

Every stream step supplies a numerical target and sample loss. Lucy often sees no outcome, a delayed outcome, a censored outcome selected by its own past policy, or a vector of partially conflicting outcomes. A feature-level meta-gradient cannot repair a missing or wrongly attributed target. It can confidently optimize the wrong signal.

This is the decisive transfer break. Oak's target noise is largely exogenous, zero-mean, and immediately visible as error. Lucy's hardest noise is semantic and causal: stale state, ambiguous user intent, permission masks, unobserved counterfactuals, and delayed consequences. P9 attribution is therefore logically prior to any IDBD-like update.

### 4.5 “Experience versus curation” is a false dichotomy

An archive of raw experience and curated training/evaluation views are complementary layers. Lucy's plan already encodes that distinction: P6 records reconstructable experience; P7 adds typed, revisioned state; P9 attaches delayed outcomes and preserves pending attribution; P10 learns only after those semantics and gates exist. This pipeline **curates evidence from experience** without pretending that every event is a clean label.

The essay's own synthetic streams are heavily curated by the experimenter: the signal coordinate, distractor distribution, target rule, signal rate, noise distribution, and ground-truth label are all designed and known. They are “unfiltered” only inside a constructed generator.

### 4.6 Selective plasticity is not causal action credit

The essay uses “credit assignment” to mean allocating gradient magnitude across parameters. Lucy needs at least four distinct problems kept separate:

1. Which observation features predict a target?
2. Which past transition deserves temporal attribution for a delayed outcome?
3. Which chosen action caused an outcome rather than merely preceded it?
4. Which module or policy update may safely receive durable influence?

IDBD directly addresses only the first, and only when a target error exists. It supplies no propensity correction, counterfactual identification, reward decomposition, policy constraint, or deletion semantics.

## 5. Assumptions, limitations, and replication concerns

### Assumptions required for the reported interpretation

- Inputs called irrelevant are independent of the target-generating process, not merely absent from the experimenter's intended rule.
- Target noise is independent, approximately zero mean, and does not encode a latent regime.
- Immediate targets are correct and available at every step.
- Squared error is the right objective; rare large errors and Gaussian variance five are acceptable task models.
- The signal remains in the same coordinate or central image region.
- A single stream order is representative.
- Parameter-magnitude localization is a valid proxy for learned relevance in the nonlinear example.
- The undisclosed SGD and meta-step-size settings are reasonably tuned.
- NetworkIDBD is stable and implements the intended meta-gradient rather than an additional undocumented regularizer or mask.

Lucy violates or cannot yet verify most of these assumptions.

### Internal limitations of the essay

1. **No comparative title experiment.** There is no curated-dataset treatment, offline treatment, replay treatment, or hybrid online/offline treatment.
2. **No endpoint metrics.** The essay reports pictures rather than prediction loss, proper scores, calibration, adaptation, retention, or decision utility.
3. **No uncertainty.** Seeds, error bars, confidence intervals, and statistical tests are absent.
4. **No complete method.** NetworkIDBD has no equations, pseudocode, citation, or implementation link.
5. **No full hyperparameters.** Step sizes, meta-step sizes, schedules, horizon, batch size, preprocessing, and selection criteria are absent.
6. **No matched resources.** IDBD's additional per-parameter state and computation are not charged.
7. **No strong controls.** Regularized, averaged, robust, oracle-masked, and adaptive-step baselines are absent.
8. **No nonstationarity test.** The Oak generators' mechanisms appear fixed.
9. **No outcome or agent loop.** The experiments are supervised prediction, not reinforcement learning or interactive experience.
10. **No failure analysis.** There are no instability regions, scale shifts, correlated distractors, adversarial noise, missing labels, or false-relevance examples.

### Replication blockers

An independent replication cannot be exact from the essay because the following are unavailable: executable generator, stream seed(s), sample count, optimizer step-size and schedule, NetworkIDBD equations and numerical safeguards, meta-step size, update ordering, loss normalization, MNIST split/sampling/replacement policy, preprocessing, architecture biases, hardware/numerical precision, evaluation window, figure-generation data, and model-selection procedure.

The local archive contains the HTML and extracted text but not the figure assets, raw arrays, code, or experiment logs. The published page links no repository or appendix. A source search found primary materials for linear IDBD and later step-size analysis, but no supplied primary specification of the particular NetworkIDBD implementation used in the essay. Absence from this review's bounded search is not proof that no such artifact exists.

## 6. Lucy transfer analysis

### Transfer matrix

| Oak condition | Lucy condition | Transfer judgment |
|---|---|---|
| Dense supervised target every step | Outcomes may be absent, delayed, corrected, censored, or policy-selected | **Major mismatch**; P9 attribution must precede updates. |
| One scalar squared-error objective | Outcome vectors include usefulness, interruption, latency, cost, privacy, and hard constraints | **Major mismatch**; do not collapse to one noisy scalar. |
| Fixed known signal location and independent distractors | Typed graph fields can interact, drift, expire, and become relevant by context | **Partial analogy only**; per-group plasticity may be safer than per-parameter semantics. |
| Exogenous zero-mean noise | Semantic ambiguity, stale state, judge drift, and action-dependent missingness | **Major mismatch**; optimizer adaptation cannot solve data validity. |
| Stationary synthetic generator | Personal routines and tools change; feedback frequency is irregular | **Unproven**; requires chronological stress tests and regime shifts. |
| No action or permission mask | Explicit `NOOP`, observe, ask, defer, execute, feasibility and policy masks | **No direct transfer** to action selection. |
| Weight localization diagnostic | Lucy requires calibrated prediction and downstream decision utility | **Insufficient endpoint**. |
| Per-coordinate update state | Local-first daemon has latency, storage, replay, deletion, and lineage budgets | **Conditional**; total state and rollback costs must be charged. |

### Phase-by-phase mapping

#### P6 — Experience and measurement foundation: `ADOPT NOW` as an instrumentation principle

The useful prior is negative: a recorded event is not automatically a trainable association. Add no learner, but ensure future replay can distinguish observation presence, target availability time, attribution status, missingness, correction, and update eligibility. Preserve raw experience and derived training views separately. This reinforces P6; it does not advance P6 or resolve the Native NF5 timing blocker.

#### P7 — Portable memory and typed graph state: `ADOPT NOW` only as schema discipline

Typed fields make later plasticity audits possible, but the essay does not validate a graph representation. Each feature/group should retain provenance, expiry, and deletion behavior so a later learner cannot turn irrelevant co-occurrence into durable canon. Observed state must remain separate from predictions.

#### P8 — Deterministic context and action baseline: `ADOPT NOW` as a control requirement

The essay's weak baseline is exactly what Lucy must avoid. Keep deterministic feasibility, bounded context, and action-versus-`NOOP` baselines strong and tuned. Any learned treatment must beat them; optimizer novelty alone is not value.

#### P9 — Consolidation and attributable transitions: `ADOPT NOW` as a prerequisite, not a learned mechanism

Record when a target becomes available, what evidence linked it to a prior action, and whether the link is replay, experiment, correlation, or unavailable. Pending feedback must not generate a meta-gradient. Exposure of a feature or module is eligibility, not causal credit.

#### P10-A — Calibrated graph-world-model incumbent: `PILOT LATER`

After P9 quality passes, include constant-step SGD, Adam/RMSProp, and an IDBD-family or normalized meta-gradient learner as **optimizer baselines for a narrow prediction head**, not as the world-model architecture. Compare to Lucy's required frequency/recency and hierarchical Bayesian baselines. Evaluate proper score, calibration, coverage, drift adaptation, and cost. Prefer Autostep or another normalized variant as an additional arm because scale sensitivity is a documented IDBD failure mode, not an implementation detail.

#### P11-A — Learned retrieval/action merit: `DEFER`

Per-feature plasticity may eventually reduce updates from unhelpful retrieved evidence, but the essay provides no logged-policy evaluation, propensity correction, safe exploration, action merit, or `NOOP` treatment. Do not infer a policy learner from a predictor optimizer.

#### P12-A / P13-A: `REJECT` as supporting evidence

Nothing in the essay supports counterfactual rollouts, planning depth, self-proposed challengers, promotion, canarying, or rollback. Existing Lucy gates should remain unchanged.

#### DR-17 modular challenger track: `REJECT` as supporting evidence

Per-coordinate learning rates do not demonstrate that multiple predictive modules, sparse routing, localized module updates, or recursive composition beat a monolith. At most, IDBD supplies a **negative-control idea** for P11-B: compare a claimed localized-module update against a monolithic learner with equally localized per-group plasticity. If the monolith matches the module bank, modularity has not earned its cost.

## 7. Adoption boundary

### What Lucy may adopt now

- Treat “predictable enough to update” as a measured property, never an assumption attached to event presence.
- Preserve target-availability time, attribution status, and missingness in P6/P9 records.
- Require chronological/prequential evaluation; random IID splits would erase the continual-learning question.
- Require optimizer baselines to be tuned and compute/state matched.
- Report performance by target and feature group so one dense/easy signal cannot hide damage to sparse outcomes.
- Keep raw archived experience distinct from derived, versioned training and evaluation views.

These are measurement and governance decisions, not authorization to train.

### What Lucy must not adopt from this essay

- “Experience instead of curated data” as a binary product or research strategy.
- NetworkIDBD as a named implementation without a complete primary specification.
- Online parameter updates before P9 attribution and phase-specific authorization.
- A scalar reward that compresses privacy, interruption, cost, and usefulness.
- Weight sparsity/localization as evidence of calibrated prediction or better decisions.
- The claim that Adam/RMSProp/SGD are categorically unable to learn from noisy streams.
- Any P11-P13 or DR-17 capability claim.

## 8. Cheapest decisive Lucy test

The cheapest test that is decisive for Lucy is **not** a NoisyMNIST reproduction. That would verify implementation against the essay but not transfer. Use one frozen, narrow P10-A prediction head after P9 has produced enough attributable chronological transitions—for example, predicting one typed next-delta or one delayed outcome component with the highest reliable label density.

### Pre-registered protocol

1. **Data:** one user's frozen chronological stream, with labels revealed only at their historical availability time. Keep missing and pending outcomes missing; do not backfill them into earlier updates. Use two or more separated time blocks and at least one natural or synthetic regime shift.
2. **Treatments:**
   - no-learning and frequency/recency controls;
   - hierarchical Bayesian incumbent;
   - tuned L2-regularized constant-step SGD;
   - tuned Adam or RMSProp;
   - linear/per-group IDBD;
   - normalized IDBD/Autostep-family arm;
   - oracle relevance mask as an upper bound, never a deployable competitor.
3. **Matching:** equal feature view and target exposure. Report both equal-update-compute and equal-total-resource views. Charge traces, step-size state, replay, tuning, and storage.
4. **Metrics:** prequential log loss/Brier score or CRPS as appropriate, calibration error and coverage, adaptation samples after the shift, retention on pre-shift cases, p50/p95 update and inference latency, bytes per transition/parameter, and downstream action-versus-`NOOP` utility in shadow replay.
5. **Falsifier:** reject the transferred prior if the adaptive-plasticity arm fails to improve held-out prequential proper score **and** calibration over the best simple/Bayesian baseline across both time blocks; if improvement disappears after equal-cost accounting; if delayed/missing labels destabilize it; or if gains do not improve shadow decision utility.
6. **Promotion boundary:** even a positive result promotes only that optimizer for that prediction head. It does not promote online action learning, a general world model, NetworkIDBD, or DR-17.

Before this test, a small synthetic reproduction can be used solely as a code correctness check. It should add correlated distractors, nonzero-mean/censored noise, abrupt relevance swaps, scale changes, and delayed labels; otherwise it merely rebuilds the favorable generator.

## 9. Recommended roadmap effect

No phase reorder is warranted. Lucy's existing sequence is more rigorous than the essay: instrument first, type state, establish `NOOP` and feasibility, solve attribution, then compare learned predictors against simple incumbents.

Three narrow amendments are justified when the relevant phase specifications are written:

1. **P6/P9 evidence taxonomy:** explicitly record whether each prospective target is observed, delayed, censored, corrected, policy-selected, or attribution-unavailable.
2. **P10-A optimizer baseline family:** add per-group meta-gradient plasticity and a normalized variant to the baseline matrix for narrow heads, with scale-shift and missing-label stress tests.
3. **P11-B negative control:** require any “localized module update” claim to beat an equal-cost monolithic model with localized per-group step sizes. This isolates modular factorization from ordinary plasticity control.

The strongest valid lesson is methodological: **do not let ubiquitous co-occurrence masquerade as useful learnable association.** The essay does not show that continual online training is ready; it shows why Lucy is right to delay training until its evidence substrate can tell an update what it is allowed to mean.

## 10. Evidence audit

### Primary sources consulted

1. Oak Lab, [“Learning from experience instead of curated datasets”](https://oaklab.ai/posts/learning-from-experience-instead-of-curated-datasets), 13 July 2026. Local archived HTML: `sources/html/01-learning-from-experience.html`; extracted text: `sources/text/01-learning-from-experience.txt`. Consulted in full and reopened during verification.
2. Richard S. Sutton, [“Adapting Bias by Gradient Descent: An Incremental Version of Delta-Bar-Delta”](https://aaai.org/Papers/AAAI/1992/AAAI92-027.pdf), AAAI-92, pp. 171-176. Local PDF: `sources/pdf/11-incremental-delta-bar-delta.pdf`. Consulted for the algorithm, original experiments, cost, and explicit limits.
3. Thomas Degris, Khurram Javed, Arsalan Sharifnassab, Yuxin Liu, and Richard Sutton, [“Step-size Optimization for Continual Learning”](https://arxiv.org/abs/2401.17401), arXiv:2401.17401v1, 2024. Local PDF: `sources/pdf/05-step-size-optimization.pdf`. Consulted for modern baseline comparisons, IDBD scale sensitivity, and the open deep-network problem.
4. `project-direction.md`, snapshot 2026-07-15. Consulted for Lucy's phase sequence, invariants, implementation boundary, and blockers.
5. `00-charter.md` and `assignments/01-learning-from-experience.md`. Consulted as the review contract and falsifier.

The local Oak HTML's SHA-256 is recorded as `c1406e95bfa5090c95265f460baa1b7538cea3f8f17c7ac9f5cfa7b908440165` in `evidence/source-sha256.txt`.

### Evidence unavailable or not run

- **Unavailable from the essay:** code, raw data, raw figure arrays, seeds, run count, uncertainty estimates, numerical evaluation tables, full hyperparameters, exact training horizon, NetworkIDBD derivation, NetworkIDBD implementation, and compute measurements.
- **Not run:** no Oak experiment, NoisyMNIST generator, SGD/IDBD baseline, Lucy replay, model training, or provider inference. The charter prohibits training and fetched-code execution, and the source does not supply a reproducible package.
- **Not established:** peer-review status for the Oak essay or an independently published specification matching its particular NetworkIDBD implementation.
- **No inaccessible cited primary item affected the conclusion:** the Oak page, official AAAI PDF, and arXiv record were accessible. The experimental artifacts needed for exact replication were not linked.

## Terminal report

- **Status:** `COMPLETE`
- **Paper-level verdict:** `PILOT LATER`
- **Broad title claim:** `NOT DEMONSTRATED`
- **Narrow demonstrated prior:** adaptive coordinate-wise plasticity can suppress irrelevant-update variance better than one fixed-plasticity baseline on constructed, immediately supervised streams.
- **Lucy applicability:** measurement discipline now; optimizer baseline after P9; no learned deployment or phase advance.
- **Primary falsifier:** transfer fails if adaptive plasticity cannot beat a tuned simple/Bayesian baseline under chronological delayed-label replay after equal-cost accounting.
- **Cheapest decisive test:** one narrow, dense-enough P10-A prediction head using frozen P9 transitions and the pre-registered treatment matrix above.
- **Confidence:** high on evidence classification and rejection of the broad claim; moderate on value as a future Lucy optimizer baseline; low on NetworkIDBD specifically because the method and results are not reproducible from the essay.
