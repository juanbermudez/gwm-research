---
schema_version: 1
goal_id: oak-priors-for-lucy
artifact_kind: paper_review
owner: paper-05
source_title: "Step-size Optimization for Continual Learning"
source_url: "https://arxiv.org/abs/2401.17401"
source_year: 2024
reviewed_at: 2026-07-15
evidence_cutoff: 2026-07-15
overall_verdict: "USE AS BASELINE — P11-B only; do not adopt as Lucy's optimizer"
confidence: high
---

# Step-size Optimization for Continual Learning: a critical review for Lucy

## Executive verdict

**Verdict: `USE AS BASELINE` in a future P11-B localized-update experiment; do not adopt IDBD now. Confidence: high.**

The paper establishes one narrow and useful fact: on two deliberately simple online linear-regression generators, a per-coordinate stochastic meta-gradient can move step sizes according to their effect on prediction error, whereas RMSProp-style gradient-magnitude normalization can move them in the wrong direction. IDBD separates coordinates that should remain plastic from coordinates that should ignore noise, and it tracks an analytically known optimum when target drift changes. This is a real mechanistic result, not merely an analogy ([Degris et al. 2024, pp. 2–7, Figures 1–4](https://arxiv.org/pdf/2401.17401)).

The title materially overstates the evidence. The paper evaluates no deep network, classification task, continual-learning benchmark, representation learner, recurrent learner, reinforcement-learning agent, delayed outcome, sparse label stream, correlated semantic feature set, or personal-agent interaction. It does not measure catastrophic forgetting, forward transfer, backward transfer, task-order sensitivity, recovery after a previously irrelevant feature becomes relevant, or collateral interference. Its conclusion explicitly says that practical step-size optimization in deep neural networks remains open ([Degris et al. 2024, §8, p. 8](https://arxiv.org/pdf/2401.17401)).

The strongest negative result is supplied by the authors themselves: changing target magnitude from approximately \(0.1\) to \(1\) to \(10\) shifts IDBD's best meta-step-size by **five orders of magnitude**. The method therefore replaces one tuning problem with a scale-sensitive meta-tuning problem unless it is normalized; Autostep is named as a possible remedy but is not evaluated ([Degris et al. 2024, §5–6, p. 7, Figure 4](https://arxiv.org/pdf/2401.17401)).

For Lucy, IDBD has no present target. P10-A is a hierarchical Bayesian incumbent rather than a gradient-trained neural learner. P10-B explicitly forbids local online updates. Only P11-B authorizes one declared localized update rule under chronological, prequential, reversible evaluation. Even there, the source is applicable only if a candidate module is a small differentiable online predictor with a well-defined, sufficiently frequent per-example loss. Sparse delayed outcomes, observational attribution, policy masks, and rollback are outside the paper's mechanism and evidence.

The correct prior is therefore:

> If Lucy eventually tests a low-dimensional differentiable local predictor, compare a scale-normalized meta-descent method and raw IDBD against tuned constant-step, Adam/RMSProp, replay, and no-update controls. Do not infer that adaptive step sizes justify online learning, modularity, or continual intelligence.

## 1. Source status and claim ledger

The reviewed source is the sole arXiv v1, submitted 30 January 2024 by Thomas Degris, Khurram Javed, Arsalan Sharifnassab, Yuxin Liu, and Richard Sutton. The arXiv record shows no later version as of the evidence cutoff and names no peer-reviewed venue ([arXiv record](https://arxiv.org/abs/2401.17401)). The local PDF hash is `51aa56dd3d9f0f114cbc8b986fb57530ec082228db5b7d0ac192e2b626eb6623`. The PDF is ten pages: eight pages of content followed by references; it contains no appendix, code link, dataset release, or reproducibility supplement.

### 1.1 Demonstrated, inferred, and proposed

| Claim | Epistemic status | Exact boundary |
|---|---|---|
| RMSProp/Adam update their effective per-coordinate steps by gradient normalization, not by differentiating the base loss with respect to those steps. | **DEMONSTRATED analytically** | Follows from the algorithms as written; it does not imply their heuristic is generally ineffective ([§§1–2, pp. 2–4](https://arxiv.org/pdf/2401.17401)). |
| On the constructed 2D and 20D weight-flipping problems, RMSProp/Adam fail to learn the desired difference between stable and flipping coordinates. | **DEMONSTRATED on the reported generators** | Independent equal-variance inputs and a shared global residual are central to the failure; this is not a general optimizer ranking ([pp. 2, 4–5, Figures 1–2](https://arxiv.org/pdf/2401.17401)). |
| IDBD reaches the oracle constant-vector performance on the 20D weight-flipping generator. | **DEMONSTRATED in the reported sweep** | The evidence is a synthetic asymptotic curve with unspecified seed count, sweep grid, and uncertainty; “oracle” means first 15 weights and steps are fixed at zero ([§3, pp. 4–5, Figure 2](https://arxiv.org/pdf/2401.17401)). |
| IDBD tracks the analytic optimal step size as the drift variance changes. | **DEMONSTRATED for one dense 1D Gaussian random-walk stream** | The target is observed on every step, the feature is always \(1\), observation-noise variance is known by construction, and results use the best hyperparameter configuration ([pp. 5–6, Eq. 2 and Figure 3](https://arxiv.org/pdf/2401.17401)). |
| IDBD is a stochastic meta-descent method on the prediction loss. | **DEMONSTRATED under a diagonal sensitivity approximation** | The derivation ignores cross-coordinate sensitivities and uses a clipped trace recurrence; it is not an exact full hypergradient ([Sutton 1992, pp. 4–5, Eqs. 9–12](https://cdn.aaai.org/AAAI/1992/AAAI92-027.pdf)). |
| IDBD, RMSProp, and Adam have the same compute and memory complexity. | **DEMONSTRATED only asymptotically / INFERRED for constants** | All use \(O(d)\) time and state for \(d\) parameters, but constants differ and no wall-clock, byte, energy, or latency measurements are reported ([Degris et al. 2024, p. 3](https://arxiv.org/pdf/2401.17401)). |
| Per-coordinate meta-descent should improve deep continual learning. | **PROPOSED** | No deep-network experiment is run; the paper calls this an open question ([§§5, 8, pp. 7–8](https://arxiv.org/pdf/2401.17401)). |
| Combining normalization and step-size optimization is promising. | **PROPOSED** | Autostep is cited as an attempt, but no combined algorithm is tested in this paper ([§§6, 8, pp. 7–8](https://arxiv.org/pdf/2401.17401)). |
| IDBD is relevant to Lucy's localized modules. | **INFERRED and conditional** | It requires a differentiable online learner and attributable target loss. Those do not exist in the currently authorized P10-A/P10-B designs. |

### 1.2 What “continual learning” means here

The paper defines continual learning as minimizing loss while the target keeps moving, rather than converging once to a fixed optimum. Formally, the learner observes a possibly nonstationary sequence \(J_1,J_2,\ldots\), incurs \(J_t(w_t)\), and then updates \(w_t\). Its stated goal is low average lifetime loss ([§2, p. 3](https://arxiv.org/pdf/2401.17401)).

That is **online tracking**, a legitimate continual-learning setting, but it excludes several distinct problems often carried by the same label: class- or task-incremental learning, representation stability, bounded replay, task inference, parameter isolation, transfer, and catastrophic forgetting. The paper's experiments retain a fixed linear representation and a fixed identity for relevant versus irrelevant coordinates. The five relevant coordinates change sign; the fifteen irrelevant coordinates never become relevant. This distinction controls what can be transferred to Lucy.

## 2. Formal setup and the actual meta-objective

### 2.1 Base learner

For clarity, use the sign convention in the IDBD pseudocode rather than the earlier section's opposite residual convention:

\[
\hat y_t = w_t^\top x_t, \qquad
\delta_t = y_t^* - \hat y_t, \qquad
\ell_t(w_t)=\tfrac12\delta_t^2.
\]

A coordinate-wise base update is

\[
w_{t+1}=w_t+\alpha_{t+1}\odot\delta_t x_t.
\]

This is equivalent, up to the absorbed factor of two and residual sign, to the paper's component-wise update \(w_{t+1}=w_t-\alpha_{t+1}\odot \widehat{\nabla J_t(w_t)}\) ([Degris et al. 2024, Eq. 1, p. 2; IDBD pseudocode, p. 6](https://arxiv.org/pdf/2401.17401)). The learner receives a target on every step, computes a dense scalar residual, and updates immediately.

### 2.2 Stated objective versus optimized surrogate

The paper states the high-level objective as average lifetime loss:

\[
\bar L_T = \frac1T\sum_{t=1}^{T} J_t(w_t).
\]

IDBD does not differentiate this finite-horizon sum through an explicitly stored training trajectory. On step \(t\), it performs a stochastic update from the **current pre-update loss** using a sensitivity trace that represents how a persistent meta-parameter would have affected the current weight through prior updates. Sutton's derivation begins with

\[
\beta_{i,t+1}=\beta_{i,t}-\frac{\theta}{2}
\frac{\partial \delta_t^2}{\partial \beta_i},
\]

where the derivative with respect to an unindexed $\beta_i$ means an infinitesimal change applied at all earlier time steps ([Sutton 1992, Eq. 9, pp. 4–5](https://cdn.aaai.org/AAAI/1992/AAAI92-027.pdf)). Thus the current sample loss is a stochastic, prequential proxy for expected continuing loss.

**Critical qualification:** calling this “optimization of the overall objective” is defensible only in that stochastic-approximation sense. Under a nonstationary sequence \(J_t\), the expected current-loss gradient need not equal the gradient of any fixed stationary objective, and the paper supplies no convergence or regret theorem for lifetime loss. IDBD follows a causal local estimate of whether past updates were too small or too large; it does not solve the full nonstationary bilevel problem.

### 2.3 Log-space parameterization

IDBD parameterizes each positive step size as

\[
\alpha_{i,t}=\exp(\beta_{i,t}).
\]

This has two purposes: positivity and geometric adaptation. An additive increment in $\beta_i$ becomes a multiplicative change in $\alpha_i$, allowing some coordinates to become many orders of magnitude smaller than others without choosing one workable additive scale ([Degris et al. 2024, §4, p. 6](https://arxiv.org/pdf/2401.17401); [Sutton 1992, Eq. 4, p. 2](https://cdn.aaai.org/AAAI/1992/AAAI92-027.pdf)). It also creates a risk: when a coordinate's $\alpha_i$ becomes extremely small, its sensitivity trace receives correspondingly tiny increments, so recovery can become slow if that coordinate later becomes relevant. The paper never runs that reversal; this is an **INFERRED** plasticity risk, not a demonstrated failure.

### 2.4 Stochastic-meta-descent derivation

Define the diagonal sensitivity

\[
h_{i,t}=\frac{\partial w_{i,t}}{\partial \beta_i}.
\]

The exact chain rule would sum the effect of $\beta_i$ on every weight $w_j$:

\[
\frac{\partial \ell_t}{\partial \beta_i}
=\sum_j\frac{\partial \ell_t}{\partial w_{j,t}}
\frac{\partial w_{j,t}}{\partial \beta_i}.
\]

IDBD makes the key diagonal approximation

\[
\frac{\partial w_{j,t}}{\partial \beta_i}\approx 0
\quad\text{for }j\ne i.
\]

Since \(\partial \ell_t/\partial w_{i,t}=-\delta_t x_{i,t}\), stochastic descent gives

\[
\boxed{\beta_{i,t+1}=\beta_{i,t}+\theta\,\delta_t x_{i,t}h_{i,t}}
\]

([Sutton 1992, Eqs. 10–11, p. 5](https://cdn.aaai.org/AAAI/1992/AAAI92-027.pdf)). In vector form:

\[
\boxed{\beta_{t+1}=\beta_t+\theta\,\delta_t x_t\odot h_t.}
\]

Now differentiate the base update. Because \(\partial e^{\beta_i}/\partial\beta_i=e^{\beta_i}=\alpha_i\) and

\[
\frac{\partial \delta_t}{\partial\beta_i}
=-\frac{\partial (w_t^\top x_t)}{\partial\beta_i}
\approx-h_{i,t}x_{i,t},
\]

the unbounded sensitivity recurrence is

\[
h_{i,t+1}
\approx h_{i,t}+\alpha_{i,t+1}\delta_t x_{i,t}
-\alpha_{i,t+1}x_{i,t}^2h_{i,t}.
\]

IDBD clips the multiplicative trace factor at zero:

\[
\boxed{
h_{i,t+1}
=\left[1-\alpha_{i,t+1}x_{i,t}^2\right]^+h_{i,t}
+\alpha_{i,t+1}\delta_t x_{i,t},
}
\]

where \([z]^+=\max(z,0)\) ([Sutton 1992, Eq. 12 and derivation, p. 5](https://cdn.aaai.org/AAAI/1992/AAAI92-027.pdf)). The 2024 algorithm applies updates in this order:

1. predict and compute \(\delta_t\);
2. update $\beta_{t+1}$;
3. compute \(\alpha_{t+1}=e^{\beta_{t+1}}\);
4. update \(w_{t+1}\); and
5. update \(h_{t+1}\).

The current target changes future state only after the current prediction loss has been incurred, so the update is causal despite using the current sample to update both levels ([Degris et al. 2024, IDBD pseudocode, p. 6](https://arxiv.org/pdf/2401.17401)).

### 2.5 Mechanistic interpretation

The meta-update is proportional to the product of the current coordinate gradient, \(\delta_t x_{i,t}\), and a decaying trace of recent weight changes, \(h_{i,t}\):

- positive correlation means recent updates have continued in the same direction, so the step was probably too small and \(\alpha_i\) rises;
- negative correlation means updates are reversing, consistent with overshoot, so \(\alpha_i\) falls; and
- gradients oscillating around zero drive the sensitivity trace and step size downward.

This mechanism explains the synthetic results. It is not a general causal test of feature relevance. Correlation of successive gradients can also arise from label delay, feature correlation, optimizer momentum, unmodeled covariates, policy-induced data selection, or a regime change. Those are major Lucy confounders.

### 2.6 Approximations and hidden assumptions

The derivation depends on all of the following:

1. **Differentiable base update and loss.** There must be a gradient from current error through a stable parameterized learner.
2. **Diagonal hypergradient.** Cross-coordinate effects are ignored. This is most favorable for independent linear inputs and least plausible for strongly coupled hidden representations.
3. **Immediate target.** The algorithm is written for one target per example at the time of update. Delayed labels require retaining the earlier feature/prediction context and deciding which state version to differentiate.
4. **One shared scalar meta-step $\theta$.** Per-coordinate gains are adaptive, but their adaptation rate is globally tuned and unnormalized.
5. **Scale compatibility.** Raw gradient magnitude affects the meta-update; Figure 4 shows this is not an innocuous detail.
6. **Trace semantics survive nonstationarity.** \(h_t\) must remain informative about how prior step sizes affected the current loss.
7. **No hard constraints in the objective.** Privacy, permission, interruption, and irreversible-action constraints cannot be represented merely by reducing a scalar step.

The 2024 paper states the diagonal/complexity approximation but delegates the complete derivation to Sutton (1992) ([§4, p. 6](https://arxiv.org/pdf/2401.17401)). The original paper is explicit that the derivation shows a descent tendency, not that IDBD is uniquely optimal or fastest; it even notes a family of alternative scalings of the meta-gradient ([Sutton 1992, p. 5](https://cdn.aaai.org/AAAI/1992/AAAI92-027.pdf)).

## 3. Optimizer variants and what is actually compared

| Method | Effective step mechanism | Persistent vector state beyond \(w\) | Objective relationship | Tested here? |
|---|---|---:|---|---|
| Classic SGD | One tuned scalar \(\eta\) | none | Direct base-loss gradient | Yes |
| RMSProp | \(\eta/(\sqrt{g_t}+\epsilon)\), where \(g_t\) tracks squared gradients | \(g\) | Normalizes magnitude; does not differentiate loss with respect to the step | Yes, often implemented as Adam with momentum disabled |
| Adam | RMSProp-like normalization plus first-moment \(m_t\) and bias correction | \(m,g\) | Smooths and normalizes gradients; does not directly optimize the step vector | Only partially separated; omitted from Figure 1 and collapsed with RMSProp in key runs |
| Oracle SGD | First fifteen weights/steps fixed at their known optimum; last five share a swept step | none beyond privileged setup | Mechanism ceiling for the constructed problem | Weight-flipping only |
| IDBD | $\alpha=e^\beta$; meta-gradient $\theta\delta x\odot h$ | $\beta,h$ | Diagonal stochastic meta-descent on current prediction loss | Yes |
| Autostep | Normalized/tuning-reduced IDBD extension | additional normalization state | Designed to remove problem-specific meta-step tuning | Cited, **not tested** |
| AdaGain | Meta-descent on a proxy related to base-gradient norm; can wrap methods such as RMSProp | method-dependent | Different meta-objective/general update class | Cited, **not tested** |
| SMD / TIDBD / Metatrace | Extensions to multilayer networks or TD/RL | method-dependent | Different base learners and credit structures | Cited, **not tested** |

The omitted methods matter. Autostep directly targets the five-orders-of-magnitude sensitivity that is the paper's central negative result ([Mahmood et al. 2012](https://sites.ualberta.ca/~pilarski/docs/papers/Mahmood_2012_Autostep_ICASSP.pdf)). AdaGain reports broader online-prediction comparisons, including real robotic time series, and is applicable alongside accelerated updates ([Jacobsen et al. 2019](https://arxiv.org/abs/1907.07751)). Their absence means the experiments distinguish raw IDBD from common normalization heuristics on toy generators; they do not identify the best current continual step-size method.

## 4. Experimental audit

### 4.1 Two-dimensional loss landscape

**Protocol.** Two independent standard-normal inputs drive a linear predictor. The first optimal weight is fixed at zero; the second flips between \(-1\) and \(+1\) with probability \(0.5\) every twenty steps. For each fixed step-size pair \((\alpha_1,\alpha_2)\), the plotted step-size-space loss is averaged over one million regression steps from \(w=0\). The reported optimum is \((0,\approx0.33)\). RMSProp trajectories are shown for three normalization step parameters; IDBD trajectories move toward the optimum. Adam is said to behave similarly but is not plotted ([Degris et al. 2024, pp. 2–3, Figure 1](https://arxiv.org/pdf/2401.17401)).

**DEMONSTRATED.** The RMSProp update can move both coordinates together and even farther from the best fixed step vector on this generator; IDBD's trajectory follows the loss-reducing direction.

**Not demonstrated.** The paper reports no seed count, variance, trajectory confidence region, landscape grid resolution, sweep range, or initialization robustness. It does not show Adam's trajectory despite making the comparison. The landscape itself is estimated by long simulation, not derived analytically.

### 4.2 Twenty-dimensional weight-flipping problem

**Protocol.** Each \(x_t\in\mathbb R^{20}\) has independent standard-normal coordinates. Fifteen target weights remain zero. Five remain nonzero and are \(\pm1\); every twenty samples, one of these five is selected and sign-flipped. The label \(y_t^*=w_t^{*\top}x_t\) is available every step. The authors run 200,000 steps and average error across all steps. RMSProp is treated as Adam with \(\gamma_m=1\), and the best swept values of \(\gamma_g\) and \(\eta\) are reported. Oracle SGD fixes both weights and steps of the first fifteen coordinates to zero and sweeps the shared step for the remaining five ([§3, pp. 4–5, Figure 2](https://arxiv.org/pdf/2401.17401)).

**DEMONSTRATED.** IDBD matches the privileged constant-vector oracle over the reported sweep and outperforms Classic SGD and Adam/RMSProp. The mechanism separates permanently irrelevant coordinates from permanently relevant, sign-changing coordinates.

**Competing explanation.** The generator is structurally tailored to IDBD's diagonal feature-relevance mechanism. Equal input variances and a shared residual make the RMSProp second-moment estimates similar across coordinates, so the normalization baseline is deprived of the statistic needed to distinguish relevance. This is a valid counterexample to “normalization is sufficient”; it is not evidence that Adam/RMSProp generally cannot learn useful coordinate-specific effective steps.

**Interference boundary.** Noise from irrelevant coordinates interferes with prediction, and IDBD suppresses it. But this is additive linear input interference. There is no shared hidden representation, cross-task parameter reuse, correlated features, capacity saturation, or previously learned capability to forget. Because irrelevant coordinates never become relevant, the experiment does not test the stability–plasticity reversal most relevant to continual learning.

### 4.3 One-dimensional noisy rate tracking

**Protocol.** The only feature is \(x_t=1\). A latent target follows

\[
z_{t+1}=z_t+\mathcal N(0,\sigma_t^2),\qquad
y_t=z_t+\mathcal N(0,1),
\]

and \(\sigma_t\sim U(0,3)\) is resampled every 50,000 steps. The analytic optimal scalar step is

\[
\alpha_t^*=
\frac{-\sigma_t^2+\sqrt{\sigma_t^4+4\sigma_t^2}}{2}
\]

([Degris et al. 2024, Eq. 2, p. 5](https://arxiv.org/pdf/2401.17401)). The run lasts one million steps. The plotted normalization method is Adam with momentum disabled and initial bias correction treated as negligible. Both methods receive their best hyperparameter configuration ([p. 6](https://arxiv.org/pdf/2401.17401)).

**DEMONSTRATED.** IDBD tracks the changing analytic optimum. RMSProp reacts in the wrong direction because larger residual magnitude can indicate faster target drift, which calls for a larger step, while normalization interprets it as a reason to shrink the effective step.

**Transfer boundary.** This is the strongest changing-target result but the weakest Lucy analogue. Every step supplies a scalar label; the observation and drift processes are Gaussian; there is no action selection, censoring, delayed feedback, attribution ambiguity, or model misspecification. IDBD exploits the temporal correlation of signed updates. Lucy's outcomes may arrive hours or days later, may be missing because `NOOP` or another action was selected, and may mix user utility, latency, privacy, and interruption. Residual sign persistence need not mean the same thing.

### 4.4 Scale-sensitivity experiment

**Protocol.** The authors rerun weight flipping at target magnitudes around \(0.1\), \(1\), and \(10\), holding other settings fixed. The best IDBD meta-step shifts by five orders of magnitude; the best Classic-SGD step does not shift materially ([§5, p. 7, Figure 4](https://arxiv.org/pdf/2401.17401)).

**DEMONSTRATED negative evidence.** Raw IDBD is not scale robust. Gradient, input, target, or update magnitudes can make a fixed $\theta$ unusable across otherwise equivalent scopes.

**Lucy implication.** Heterogeneous modules predicting probabilities, delays, costs, counts, and utility components would have radically different scales. A single raw IDBD meta-step across them is scientifically indefensible. Per-module tuning would spend scarce data and create selection degrees of freedom. A normalized meta-descent baseline is mandatory before any Lucy pilot.

## 5. Protocol, baselines, and replication quality

### 5.1 Strengths

- The generators isolate an exact conceptual distinction: normalization of update magnitude versus optimization of the update scale's effect on loss.
- Figure 1 plots loss in **step-size space**, making the meta-level claim inspectable rather than relying only on end performance.
- The 1D generator has an analytic optimum, so “tracks the right step” is not defined by whichever method wins.
- The privileged oracle in weight flipping identifies the best attainable constant per-coordinate pattern for that generator.
- The paper preserves a damaging result for its favored method: five-order meta-step sensitivity.

### 5.2 Missing protocol details

The paper does not state:

- number of random seeds or independent runs;
- uncertainty intervals or hypothesis tests;
- exact hyperparameter grids, endpoints, or resolution;
- whether the same random streams were paired across algorithms;
- whether reported “best” configurations were selected on the evaluated stream or on a separate chronological validation stream;
- initialization values for every method in every experiment;
- numerical final losses or machine-readable result tables;
- implementation repository, dependency versions, hardware, numeric precision, or random seeds; or
- failure counts for unstable hyperparameter configurations.

This prevents independent assessment of robustness and makes the “best hyperparameter” comparisons vulnerable to unequal search resolution and evaluation-set selection. Long streams reduce transient variance but do not substitute for independent replications when the generators themselves are stochastic and serially dependent.

### 5.3 Baseline weaknesses

1. **Adam is incompletely separated from RMSProp.** Momentum is disabled in the key plots, and Adam's supposedly similar Figure 1 behavior is not shown.
2. **No normalized meta-descent comparator.** Autostep is the direct answer to the discovered scale problem but is omitted.
3. **No modern broad meta-descent comparator.** AdaGain is discussed but not run.
4. **No delayed or sparse-target baseline.** Replay, batched delayed updates, and periodic offline retraining are absent.
5. **No representation or plasticity baseline.** The input representation is fixed; no method must relearn a formerly frozen feature.
6. **No compute-matched capacity test.** All methods share \(d\), but no larger cheap model or lower-frequency updater is compared at equal measured resource cost.
7. **Oracle is informative but privileged.** It knows exactly which coordinates are irrelevant and fixes their weights at the true optimum, so matching it establishes mechanism fit, not a deployable comparison.

### 5.4 Compute and memory audit

For \(d\) linear parameters, the pseudocode implies:

| Method | Persistent \(d\)-vectors | Asymptotic update time | Constant-factor observations |
|---|---:|---:|---|
| Classic SGD | \(w\): 1 | \(O(d)\) | multiply/add update |
| RMSProp | \(w,g\): 2 | \(O(d)\) | square, moving average, square root/division |
| Adam | \(w,m,g\): 3 | \(O(d)\) | two moving averages, correction, square root/division |
| IDBD | \(w,\beta,h\): 3 | \(O(d)\) | exponential, meta-update, trace update |

This supports the paper's asymptotic statement that IDBD, RMSProp, and Adam have the same linear time/memory class ([p. 3](https://arxiv.org/pdf/2401.17401)). It does **not** establish equal real cost. Sutton's original paper describes IDBD as roughly tripling memory and computation relative to plain LMS ([Sutton 1992, conclusion, p. 5](https://cdn.aaai.org/AAAI/1992/AAAI92-027.pdf)). Neither source reports measured runtime, peak resident bytes, cache traffic, energy, or p95 update latency.

For Lucy, governance adds costs absent from both analyses: immutable before/after optimizer state, update receipts, retained-capability replay, deletion propagation, and rollback artifacts. A future P11-B experiment must charge all of these, not only floating-point operations.

## 6. What the evidence says about nonstationarity and interference

### 6.1 Nonstationarity actually tested

The paper tests two narrow forms:

- **piecewise sign changes at a fixed relevance pattern**: the same five coordinates remain useful forever, with one sign flipped every twenty samples; and
- **piecewise changes in drift rate**: a 1D latent random walk changes \(\sigma_t\) every 50,000 steps.

These are useful because the optimal step is nonzero and, in the second case, time varying. They show IDBD need not converge its step to zero. They do not test changing feature identity, new task arrival, recurring old tasks after long absence, gradual semantic drift, covariate shift, label shift, policy-induced distribution shift, or adversarial/poisoned data.

### 6.2 Interference actually tested

The 20D experiment tests whether updates on fifteen noisy, permanently irrelevant coordinates increase prediction error for a five-coordinate signal. IDBD reduces those steps while retaining larger steps for the active coordinates. This is a primitive form of relevance-based interference control.

The paper does **not** test:

- interference through a shared nonlinear representation;
- degradation of an old capability after learning a new one;
- backward or forward transfer;
- module-to-module credit leakage;
- outcomes that touch overlapping scopes;
- long-delay updates applied to stale parameters;
- update ordering; or
- stability after rollback/deletion.

The distinction matters for DR-17. A per-parameter step vector inside one linear predictor does not establish that separately scoped Lucy modules can localize causal credit. Exposure eligibility and causal credit remain separate P11-B requirements.

### 6.3 Nearest competing explanations

1. **Generator–mechanism alignment.** IDBD wins because the generator's independent coordinates and persistent relevance pattern match its diagonal gradient-correlation statistic. A coupled representation could invalidate that statistic.
2. **RMSProp information insufficiency by construction.** Equal-variance inputs plus a global residual make its second moments similar. The result is a counterexample to normalization, not a broad Adam failure.
3. **Hyperparameter-selection advantage.** “Best configuration” is chosen without a documented separate validation protocol or equal sweep budget. Ranking uncertainty is unknown.
4. **Dense-label advantage.** Meta-gradients arrive every step. Sparse natural outcomes could make $\beta$ and $h$ too noisy or stale to adapt before the regime changes again.
5. **No relevance reversal.** Driving \(\alpha_i\) near zero looks like retention only because those coordinates never become useful again. The same behavior could become loss of plasticity under recurring Lucy tasks.
6. **Scale rather than nonstationarity.** Figure 4 shows target magnitude can dominate usable $\theta$. Apparent domain differences may be unit changes, not differences in learnability.
7. **Prediction rather than decision.** Lower supervised squared error does not imply better action merit, lower regret, or safer interventions. Lucy's downstream decision objective is constrained and multi-dimensional.
8. **Periodic isolated updates may suffice.** The paper never compares causal online updates with a batch/periodic learner using the same experience and compute.

## 7. Lucy phase mapping

The current Lucy direction is staged correctly. Nothing in this source justifies changing the mandatory `P6 → P7 → P8 → P9 → P10-A` sequence or selecting the optional modular track.

The mapping below is grounded in `project-direction.md`, Lucy `docs/REQUIREMENTS.md` requirements WM4/WM5/WM9/WM11, and `docs/architecture/cognitive-runtime-design.md` §§8 and DR-17. In particular, the current P10-B contract forbids local online updates, while P11-B freezes the bank/router/composer/action policy and tests one declared update rule with prequential and retained-capability gates.

| Lucy phase / requirement | Exact relevance | Adoption boundary | Disposition |
|---|---|---|---|
| **P6 — experience and measurement** | The paper reinforces that optimizer claims require chronological per-update measurements, not final loss alone. | Lucy has no authorized gradient learner here. Log outcome timing, feature/version identity, update eligibility, cost, and missing feedback; do not add IDBD state. | **ADOPT NOW — measurement principle only** |
| **P7 — typed graph state** | Stable typed features and versioned targets would be prerequisites for interpreting a coordinate step size. | Graph fields are semantic records, not automatically differentiable parameters. Never equate low \(\alpha\) with low canonical relevance or delete evidence because an optimizer suppresses it. | **DEFER mechanism** |
| **P8 — deterministic action/`NOOP` baseline** | Supplies the strong non-learning comparator later learned methods must beat. | IDBD offers no action semantics, feasibility mask, propensity, or `NOOP` model. | **NOT APPLICABLE** |
| **P9 / WM4 — attributable transitions and delayed outcomes** | This is the earliest point at which a supervised loss might be constructed from state/action/outcome records. | IDBD assumes immediate, dense, scalar targets. Missing outcomes must remain pending; observational exposure cannot be upgraded to causal credit. | **Prerequisite only** |
| **P10-A / WM5 — hierarchical Bayesian incumbent** | None as an implementation mechanism. Counts/posteriors and calibrated outcome distributions are not the linear differentiable learner evaluated in the paper. | Do not replace or decorate the cheap Bayesian incumbent with IDBD. A strong non-gradient model is a required baseline. | **REJECT for P10-A** |
| **P10-B / WM9 — fixed local module bank** | The paper supplies a possible future per-module optimizer baseline, but not evidence for factorization. | P10-B explicitly allows **no local online updates**. IDBD here would violate the phase contract. The bank must first beat P10-A and sham partitions while frozen. | **REJECT for P10-B** |
| **P10-C / WM10 — sparse router** | Potentially a learned router could have differentiable parameters, but the paper does not study routing, starvation, abstention, or selection bias. | Do not use IDBD to justify learned routing. Router evidence and oracle headroom must be established independently. | **DEFER** |
| **P11-A — learned retrieval/action merit** | Meta-descent could in principle tune a differentiable predictor inside a learned policy. | Contextual-bandit feedback is delayed, partial, off-policy, and constrained. The paper's supervised derivation is insufficient. | **DEFER** |
| **P11-B / WM11 — outcome-linked localized updates** | This is the sole direct landing zone: one frozen small differentiable module, one declared update rule, chronological prequential evaluation, and retained-scope checks. | Use IDBD as a baseline/challenger only after P10-B/C pass and after P9 supplies sufficient attributable targets. Require normalized meta-descent, constant-step, Adam/RMSProp, frozen, replay, periodic, and monolith controls. | **USE AS BASELINE** |
| **P12-B/C — composition/extra pass** | None. Step-size adaptation does not solve typed dependency error or multi-module credit. | No recursive or compositional claim follows from per-coordinate linear adaptation. | **REJECT as justification** |
| **P13-A/B / WM8/WM12 — governed lifecycle** | Optimizer state and every update would need immutable lineage, canary evaluation, rollback, and deletion propagation. | The paper contains no governance or rollback mechanism. No optimizer may self-promote or write canon. | **ADOPT governance boundary; reject autonomy** |

### 7.1 Adoption boundary

IDBD is admissible for Lucy only if **all** of these preconditions hold:

1. P10-B and any required routing gate have already established a useful fixed modular challenger.
2. P11-B has an approved RED-first specification naming one small differentiable module and one loss.
3. P9 provides a chronological stream with reconstructable feature, prediction, action, target/outcome, delay, attribution status, and model-version identity.
4. The update target is observed often enough that adaptation can occur before the target regime changes again.
5. Delayed outcomes are joined to the exact earlier feature/prediction record; stale gradients are either correctly reconstructed or explicitly excluded.
6. Output and feature scales are normalized, or raw IDBD is accompanied by Autostep/AdaGain-style controls.
7. A separate chronological validation prefix selects $\theta$; search cost and failures are charged.
8. Every update is versioned, reversible, deletion-aware, and shadow-only until retained-capability gates pass.

If any condition fails, IDBD is not merely “less ideal”; its meta-gradient no longer has the interpretation demonstrated by the paper.

### 7.2 What should be imported into the roadmap synthesis

**DEMONSTRATED prior:** normalization and objective-aligned step adaptation are different. Adam/RMSProp must not be treated as decisive adaptive-learning-rate controls when the question is continual tracking.

**INFERRED experimental requirement:** P11-B should add a step-size-method factor to its update-rule matrix **only if** the chosen module is differentiable. At minimum include tuned scalar SGD, RMSProp/Adam, raw IDBD, and a normalized meta-descent method; charge tuning and optimizer-state cost.

**PROPOSED Lucy recommendation:** preserve per-parameter or per-feature step traces as diagnostics. A persistently tiny step may indicate stable irrelevance, scale mismatch, stale credit, or plasticity collapse; it is evidence to inspect, not authority to prune a feature/module.

## 8. Cheapest decisive Lucy test

**Test: delayed-and-sparse prequential gain-control microbenchmark. Confidence that this is the cheapest decisive transfer test: high.**

Do not run it now. Run it only after P9 transition records exist and a P11-B RED-first spec names a small differentiable module. It requires no live actions, provider calls, deep network, or production promotion.

### 8.1 Frozen setup

1. Select one bounded P11-B candidate: preferably a linear or logistic predictor over frozen typed features for one declared outcome component. Keep architecture, features, router, composer, and action policy frozen.
2. Freeze one chronological stream of attributable P9 transition cases. Preserve natural target delays and missing outcomes. Choose a stream containing at least one factor-local distribution shift and a held-out unaffected scope.
3. Create a nested chronological protocol: tuning prefix, evaluation suffix, and periodic retention set. No future case may tune a past update.
4. Standardize feature and target units using statistics available only from the tuning prefix. Preserve a raw-scale arm to expose sensitivity.

### 8.2 Equal-budget arms

- frozen/no-update module;
- tuned constant scalar SGD;
- tuned fixed per-feature step vector, if support permits;
- RMSProp;
- Adam;
- raw IDBD;
- Autostep or an equivalently explicit normalized meta-descent implementation;
- selective replay with constant-step SGD;
- periodic isolated refit using the same revealed outcomes; and
- matched P10-A incumbent/full-monolith update where the phase contract requires it.

All arms receive identical examples at identical reveal times. Charge tuning trials, update compute, persistent bytes, replay bytes, version snapshots, retained-suite evaluation, and rollback artifacts.

### 8.3 Stress matrix

Run the same frozen stream under:

1. natural outcome density and delay;
2. an immediate-label oracle upper bound;
3. thinned feedback at preregistered rates;
4. delay-shuffled labels that preserve marginals but break correct temporal attribution;
5. target rescaling by \(0.1\times\), \(1\times\), and \(10\times\); and
6. a relevance reversal in which a formerly inactive feature/scope becomes predictive again.

The delay-shuffled arm distinguishes useful meta-credit from generic extra state. The relevance reversal tests the unmeasured risk that near-zero steps destroy later plasticity.

### 8.4 Metrics and decision rule

Primary metrics:

- prequential negative log loss or squared error, chosen before the run;
- Brier score/calibration where the outcome is probabilistic;
- samples and wall time to recover after the local shift;
- worst unaffected-scope regression and retained-capability forgetting;
- divergence/NaN rate and fraction of clipped trace updates;
- p50/p95 update latency, persistent bytes, replay bytes, and total evaluation cost; and
- sensitivity across $\theta$, target scales, delays, and stream order.

**Authorize further IDBD-family work only if** a meta-descent arm beats tuned constant-step and periodic/selective-replay controls by a preregistered minimum useful effect on the natural delayed stream; the confidence interval under a block/bootstrap or episode-cluster analysis excludes zero; unaffected capability meets non-inferiority floors; and total cost remains inside the P11-B budget.

**Prefer normalized meta-descent, not raw IDBD, if** it preserves the gain across the scale matrix with materially less tuning.

**Reject the prior for Lucy if** the advantage exists only with immediate dense labels, disappears at natural feedback density/delay, fails relevance reversal, harms the unaffected scope, or is matched by periodic isolated updates. Retain the frozen P10-A/P10-B incumbent.

This test is decisive because it targets the exact missing transfer assumptions without first building a deep continual-learning stack.

## 9. Limitations and failure modes relevant to Lucy

### 9.1 Scientific limitations of the source

- Only linear least-squares prediction is evaluated.
- Only two small synthetic generators and one scale variant are used.
- No seed count, confidence intervals, exact sweep grids, or separate selection protocol are reported.
- No deep-network, classification, benchmark, or real-data result appears.
- No source code, result table, or reproducibility package is linked.
- The comparison omits the normalized meta-descent method the authors themselves identify as a remedy.
- There is no theory for nonstationary lifetime-loss regret, stability, or convergence.
- Interference is limited to permanently irrelevant additive inputs.
- Target feedback is dense and immediate.
- The objective is a scalar prediction error with no feasibility constraints.

### 9.2 Algorithmic limitations

- Raw IDBD is highly meta-step sensitive and scale dependent.
- The diagonal sensitivity approximation ignores parameter coupling.
- Exponential steps can underflow or become impractically small/large; Sutton recommends practical lower bounds and per-step change limits, but the 2024 paper does not evaluate those safeguards ([Sutton 1992, p. 3](https://cdn.aaai.org/AAAI/1992/AAAI92-027.pdf)).
- The clipped trace recurrence changes the exact hypergradient when \(1-\alpha_i x_i^2<0\).
- A near-zero step can make future sensitivity accumulation slow, creating a plausible dormant-feature trap.
- Gradient correlation does not identify causal credit under delayed, confounded, policy-selected outcomes.
- Optimizing prediction loss need not improve constrained action utility.

### 9.3 Lucy-specific failure modes

- **Sparse feedback:** too few meta-updates to track change before the next change.
- **Delayed feedback:** \(h_t\) and \(w_t\) may no longer correspond to the earlier decision that produced the outcome.
- **Missing-not-neutral outcomes:** treating pending feedback as zero error would bias step adaptation.
- **Scale heterogeneity:** probability, duration, token cost, interruption, and user-value targets have incompatible units.
- **Attribution leakage:** updating every exposed module from a shared outcome reproduces the paper's global-residual problem at module scale.
- **Selection bias:** Lucy observes outcomes under its incumbent action policy, not an exogenous iid feature generator.
- **Policy constraints:** no step-size choice can legalize an infeasible or permission-blocked action.
- **Deletion/rollback:** learned $\beta,h,w$ state must be reversible when source experience is corrected or deleted.
- **Provider/model drift:** frozen feature semantics may change when the foundation model changes, invalidating accumulated sensitivity traces.

## 10. Negative evidence and work not run

### 10.1 Negative and contradictory evidence preserved

- IDBD's best meta-step shifts by five orders of magnitude under a 100-fold target-amplitude range; Classic SGD's best step does not show the same shift in the reported plot ([Figure 4, p. 7](https://arxiv.org/pdf/2401.17401)).
- The paper states that practical step-size optimization for deep neural networks in continual learning remains open ([§8, p. 8](https://arxiv.org/pdf/2401.17401)).
- Adam's claimed Figure 1 behavior is not shown, and the principal experiments disable momentum and label the result RMSProp.
- No experiment makes a formerly irrelevant coordinate relevant; retention and reacquisition are therefore untested.
- No experiment evaluates sparse or delayed targets, despite their centrality to Lucy.
- No experiment evaluates catastrophic forgetting, forward/backward transfer, or collateral capability loss.
- No experiment compares IDBD with Autostep, AdaGain, selective replay, periodic refitting, or a learned per-group step.
- Same asymptotic complexity is not evidence of same runtime or memory constant; neither is measured.
- The original 1992 IDBD study reported roughly a factor-three memory/compute increase over LMS and explicitly did not claim IDBD was the best or fastest method ([Sutton 1992, conclusion, p. 5](https://cdn.aaai.org/AAAI/1992/AAAI92-027.pdf)).

### 10.2 Not run

- No Lucy file, roadmap, requirement, policy, code, or git state was modified.
- No optimizer implementation, benchmark, replay, model training, provider call, or live interaction was run.
- No fetched code was executed and no package was installed.
- The proposed P11-B microbenchmark was not run because P11-B is not authorized and the review does not assert that P9 production transition data exists.
- The paper's plots were not numerically digitized; comparisons are limited to the authors' reported qualitative/relative claims.
- Autostep, AdaGain, SMD, TIDBD, and Metatrace were not independently reproduced; they are used only to identify missing direct comparator classes.
- No causal utility claim was inferred from supervised squared-error results.

## 11. Final assessment

This paper does not validate Lucy's continual-learning direction in general. It validates a narrower methodological warning: **an optimizer that normalizes gradients is not necessarily an optimizer of adaptation rates**, and a continual-learning experiment should include an objective-aligned step-size control when its learner is differentiable.

Lucy's roadmap is not wrong for omitting IDBD now. P6 measurement, P7 typed state, P8 action/`NOOP`, P9 attribution, and the cheap P10-A Bayesian incumbent must come first. P10-B must remain frozen. Only after the fixed modular bank and router earn their place should P11-B ask whether a local online update recovers faster than a matched monolith or periodic/replay alternatives.

At that point, raw IDBD is scientifically useful as a mechanistic baseline because it directly tests gradient-correlation gain control. It is not the presumptive winner. Autostep or another normalized meta-descent method is the more relevant candidate because Lucy's module outputs are heterogeneous and Figure 4 already falsifies scale portability for raw IDBD.

The paper should change one future experiment, not the architecture: add a preregistered optimizer arm and a delayed/sparse/relevance-reversal stress matrix to P11-B. If meta-descent cannot beat tuned constant-step, selective replay, and periodic isolated updates under Lucy's natural feedback delay and total governance cost, reject it and retain the simpler frozen/Bayesian incumbent.

## Primary references

1. Thomas Degris, Khurram Javed, Arsalan Sharifnassab, Yuxin Liu, and Richard S. Sutton, [“Step-size Optimization for Continual Learning”](https://arxiv.org/abs/2401.17401), arXiv:2401.17401v1, 2024.
2. Richard S. Sutton, [“Adapting Bias by Gradient Descent: An Incremental Version of Delta-Bar-Delta”](https://cdn.aaai.org/AAAI/1992/AAAI92-027.pdf), AAAI 1992, pp. 171–176.
3. Ashique Rupam Mahmood, Richard S. Sutton, Thomas Degris, and Patrick M. Pilarski, [“Tuning-Free Step-Size Adaptation”](https://sites.ualberta.ca/~pilarski/docs/papers/Mahmood_2012_Autostep_ICASSP.pdf), ICASSP 2012.
4. Andrew Jacobsen, Matthew Schlegel, Cameron Linke, Thomas Degris, Adam White, and Martha White, [“Meta-descent for Online, Continual Prediction”](https://arxiv.org/abs/1907.07751), AAAI 2019.

## Terminal report

- **Status:** complete
- **Exclusive output:** `reviews/05-step-size-optimization.md`
- **Subject verdict:** strong mechanistic toy evidence for objective-aligned per-coordinate gain adaptation; insufficient evidence for deep or Lucy-style continual learning
- **Lucy recommendation:** `USE AS BASELINE` only in a future authorized P11-B differentiable localized-update experiment; reject for P10-A/P10-B and do not adopt now
- **Cheapest decisive test:** delayed-and-sparse prequential gain-control microbenchmark with scale and relevance-reversal arms
- **Confidence:** high on the mathematical derivation, evidence limits, and Lucy phase boundary; moderate on whether normalized meta-descent will help a future Lucy module because no Lucy-matched replay has been run
- **Blockers:** no blocker for the review; implementation relevance is gated on P9 attributable targets, a successful fixed modular challenger, and an approved P11-B RED-first spec
- **External mutations/spend:** none
