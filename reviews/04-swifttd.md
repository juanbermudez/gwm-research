---
schema_version: 1
goal_id: oak-priors-for-lucy
artifact_kind: source_review
owner: paper-04
source_id: 04
source_title: "SwiftTD: A Fast and Robust Algorithm for Temporal Difference Learning"
source_year: 2024
reviewed_at: 2026-07-15
review_status: COMPLETE
verdict: USE_AS_BASELINE
confidence: high_on_paper_audit_moderate_low_on_lucy_transfer
---

# SwiftTD: algorithm derivation, evidence audit, and Lucy transfer boundary

## Executive verdict

**Verdict: `USE AS BASELINE`, narrowly at P10-A. Do not adopt it as Lucy's world model, policy learner, or continual-learning substrate.**

SwiftTD is a technically interesting online **scalar prediction** algorithm. It augments True Online TD(\(\lambda\)) with (1) a positive step size per input feature, (2) an approximate IDBD-style meta-gradient that changes those step sizes, (3) an NLMS/Autostep-like bound on the effective correction made by a new eligibility increment, and (4) feature-proportional step-size decay when that bound activates. On the paper's fixed-policy Atari prediction streams, this package is empirically much better than a tuned scalar-step True Online TD(\(\lambda\)) baseline across nearly all games, and the Pong ablations make a credible case that the bound and decay materially improve robustness.

The title's words **fast** and **robust** must be read narrowly. “Fast” means lower cumulative lifetime prediction error from a single pass, not measured wall-clock speed, memory efficiency, or compute-matched superiority to replay. “Robust” means no numerical divergence on the reported on-policy Atari sweeps, not a convergence theorem, robustness to off-policy sampling, robustness to censoring or missing outcomes, stability under heterogeneous heads, or safe use inside control. The paper contains no SwiftTD convergence theorem. Its only direct guarantee is a same-sample correction bound for a linear regression update; its TD extension relies on True Online TD's forward-view equivalence and a semi-gradient approximation that ignores how weights move the bootstrap target.

The evidence is therefore useful but much narrower than Lucy's P7-P13 problem. Lucy does not yet have a regular, completely observed scalar cumulant stream. Its outcomes are sparse, delayed, sometimes missing, semantically typed, action-dependent, permission-constrained, and heterogeneous in scale. SwiftTD does not solve any of those data-contract or causal-attribution problems. It also does not learn an action-conditioned transition model, a policy, a calibrated uncertainty distribution, a delay model, a representation, or a planner.

The warranted use is a **replay-only challenger baseline** after P9 has produced a sufficiently complete, attributable scalar outcome stream. Compare it against Lucy's P10-A hierarchical Bayesian incumbent, scalar-step True Online TD, an NLMS-style bounded variant, and a simple regularized online predictor under identical features, stream order, tuning budget, bytes, and CPU. If it cannot win that test—especially on the sparse/delayed and regime-change slices—reject it. Do not share its step sizes across heterogeneous prediction heads, do not update it from unresolved outcomes, and do not let it affect actions before propensity-aware evaluation exists.

**Confidence:** high on the derivation, experiment audit, and negative evidence; moderate-low that the mechanism transfers to Lucy, because the paper does not test Lucy's decisive conditions.

## Evidence labels and source identity

This review uses three labels strictly:

- **DEMONSTRATED** — measured or derived in the cited source, only within the reported setup. It does not mean independently replicated.
- **INFERRED** — a conclusion reconstructed from the source or from Lucy's plan; the authors did not directly establish it.
- **PROPOSED** — an architectural or experimental recommendation, whether made by the authors or by this review.

The primary source is Javed, Sharifnassab, and Sutton, [*SwiftTD: A Fast and Robust Algorithm for Temporal Difference Learning*](https://rlj.cs.umass.edu/2024/papers/RLJ_RLC_2024_111.pdf), *Reinforcement Learning Journal* 2 (2024), pp. 840-863. Citations below give the 24-page paper-PDF page first and the journal page in parentheses; PDF p. 1 is journal p. 840. The local archival copies reviewed were `sources/pdf/04-swifttd.pdf` and `sources/text/04-swifttd.txt`.

Decisive primary comparisons are:

1. van Seijen et al., [*True Online Temporal-Difference Learning*](https://www.jmlr.org/papers/volume17/15-599/15-599.pdf), JMLR 17 (2016), for the exact online forward-view substrate.
2. Sutton, [*Adapting Bias by Gradient Descent: An Incremental Version of Delta-Bar-Delta*](https://cdn.aaai.org/AAAI/1992/AAAI92-027.pdf), AAAI 1992, for IDBD.
3. Mahmood et al., [*Tuning-Free Step-Size Adaptation*](https://sites.ualberta.ca/~pilarski/docs/papers/Mahmood_2012_Autostep_ICASSP.pdf), ICASSP 2012, for Autostep's normalization and effective-step bound.
4. Degris et al., [*Step-size Optimization for Continual Learning*](https://arxiv.org/pdf/2401.17401), 2024, for the optimization-versus-normalization distinction and IDBD scale sensitivity.

No experiment was rerun. No fetched code was executed.

## 1. Problem actually solved

At each step \(t\), the learner receives features \(\phi_t\in\mathbb{R}^n\), observes a scalar cumulant \(r_t\), and predicts a discounted sum of future cumulants with a linear function

\[
v_t=w_{t-1}^{\top}\phi_t.
\]

The target is the infinite-horizon discounted return, approximated during learning with the \(\lambda\)-return

\[
G_t^\lambda=(1-\lambda)\sum_{k=1}^{\infty}\lambda^{k-1}G_{t:t+k},
\qquad
G_{t:t+k}=r_{t+1}+\gamma r_{t+2}+\cdots+\gamma^{k-1}r_{t+k}+\gamma^k v_{t+k}.
\]

These are the paper's Eqs. 1-2; the linear predictor is Eq. 4 ([SwiftTD](https://rlj.cs.umass.edu/2024/papers/RLJ_RLC_2024_111.pdf), PDF pp. 3 and 5, journal pp. 842 and 844).

The evaluation criterion is **lifetime error**:

\[
\mathcal{E}_T=\frac{1}{T}\sum_{t=1}^{T}
\left(v_t-\sum_{j=t+1}^{T}\gamma^{j-t-1}r_j\right)^2.
\]

This is a prequential cumulative squared error: a prediction is scored before its future target is known, and early adaptation matters as much as late accuracy ([SwiftTD](https://rlj.cs.umass.edu/2024/papers/RLJ_RLC_2024_111.pdf), Eq. 3, PDF pp. 3-4, journal pp. 842-843). It is not a held-out generalization metric, a calibrated likelihood, or a control objective.

### Atari instantiation

The behavior stream comes from pretrained Rainbow-DQN policies acting in Atari. Each frame is reduced to 105x80 pixels, each RGB channel is binned into eight one-hot intensity bins, and the result is flattened. The previous one-hot action and current cumulant are appended, yielding **201,619 features**. Positive rewards become \(+1\), negative rewards \(-1\), and zero rewards remain zero. All games use \(\gamma=0.98\) and \(T=210{,}000\), about two hours at 30 frames/s ([SwiftTD](https://rlj.cs.umass.edu/2024/papers/RLJ_RLC_2024_111.pdf), §4, PDF pp. 4-5, journal pp. 843-844).

This is fixed-policy **on-policy prediction**: the learner predicts returns generated by the same behavior stream it observes. The prediction learner does not choose the actions. The paper does not evaluate policy improvement, counterfactual actions, or off-policy value estimation.

## 2. Deriving SwiftTD

### 2.1 Starting point: True Online TD(\(\lambda\))

Ordinary TD(\(\lambda\)) uses a decaying eligibility trace to approximate online learning toward \(\lambda\)-returns. That approximation is close only at small step sizes. True Online TD(\(\lambda\)) instead uses a Dutch trace and a prediction-correction term so that its backward-view updates exactly match the online forward view at every step. That equivalence—not a general convergence result—is why SwiftTD can reinterpret a trace increment as the step size applied to a particular evolving \(\lambda\)-return target. See [van Seijen et al.](https://www.jmlr.org/papers/volume17/15-599/15-599.pdf), §§3-4, especially Theorem 1 and the true-online derivation; SwiftTD summarizes this dependence in §2.2 and Appendix B.

SwiftTD's implementation computes

\[
\delta'_t=r_t+\gamma v_t-v^{\mathrm{old}},
\]

then applies the true-online correction using the stored scaled Dutch trace \(z\), the previous trace increment \(z^\delta\), and the previous prediction change \(v^\delta\):

\[
\Delta w_i=\delta'_t z_i-z_i^\delta v^\delta,
\qquad
w_i\leftarrow w_i+\Delta w_i.
\]

The paper's full update ordering is Algorithm 1; the corresponding true-online equations are Eqs. 24-32 ([SwiftTD](https://rlj.cs.umass.edu/2024/papers/RLJ_RLC_2024_111.pdf), PDF pp. 9 and 17-18, journal pp. 848 and 856-857). The unusual variables are necessary because the authors differentiate the true-online update with respect to each feature's log step size.

### 2.2 Per-feature positive step sizes and meta-gradient optimization

Each feature gets a positive step size

\[
\alpha_{t,i}=e^{\beta_{t,i}}.
\]

The intended meta-objective is the same squared \(\lambda\)-return error as the base learner. In ideal form,

\[
\beta_{t,i}leftarrow \beta_{t-1,i}
-\frac{\theta}{e^{\beta_{t-1,i}}}
\frac{\partial (v_t-G_t^\lambda)^2}{\partial \beta_i}.
\]

This is Eq. 5; the \(\theta/e^{\beta_i}\) factor normalizes the meta-step because the meta-gradient's scale is proportional to \(e^{\beta_i}\) ([SwiftTD](https://rlj.cs.umass.edu/2024/papers/RLJ_RLC_2024_111.pdf), PDF pp. 5-6, journal pp. 844-845 and footnote 1).

The exact derivative would track how every \(\beta_i\) influences every \(w_j\). That is expensive. SwiftTD adopts IDBD's diagonal approximation:

\[
\frac{\partial w_j}{\partial \beta_i}\approx 0\quad\text{for }j\neq i,
\qquad
h_{t,i}\approx\frac{\partial w_{t,i}}{\partial\beta_i}.
\]

Auxiliary traces \(h, h^{\mathrm{old}}, h^{\mathrm{temp}},p,\bar z\) propagate this approximate sensitivity online. In Algorithm 1 the operational meta-update is proportional to

\[
\frac{\theta}{\alpha_i}(\delta'_t-v^\delta)p_i,
\]

followed by clipping. Positive correlation between current return error and the stored weight-sensitivity trace raises \(\beta_i\); repeated reversals lower it. Appendix A derives the TD(\(\lambda\)) case in Eqs. 13-23 and the true-online extension in Eqs. 24-32 ([SwiftTD](https://rlj.cs.umass.edu/2024/papers/RLJ_RLC_2024_111.pdf), PDF pp. 15-18, journal pp. 854-857).

This is **step-size optimization**, not merely gradient normalization: the update tries to reduce the prediction loss through the effect a step size has on later weights and errors. Degris et al. formalize the distinction: RMSProp and Adam normalize update magnitudes from gradient statistics, whereas IDBD-like methods optimize meta-parameters against the base loss ([Degris et al.](https://arxiv.org/pdf/2401.17401), §§1-4).

### 2.3 Correction ratio and overshoot bound

For direct linear regression with target \(y^*\), prediction \(v=w^\top\phi\), error \(e=y^*-v\), and per-feature update

\[
w'_i=w_i+\alpha_i e\phi_i,
\]

the new prediction is

\[
v'=v+e\sum_i\alpha_i\phi_i^2.
\]

Therefore the fraction of the old error corrected on the same sample is

\[
\tau=\frac{v'-v}{y^*-v}=\sum_i\alpha_i\phi_i^2.
\]

This is the paper's correction ratio, Eqs. 6-7 and Appendix B Eqs. 33-35 ([SwiftTD](https://rlj.cs.umass.edu/2024/papers/RLJ_RLC_2024_111.pdf), PDF pp. 7 and 19, journal pp. 846 and 858). If \(0<\tau\le1\), the direct regression prediction moves toward, but not past, the current target. To cap the fraction at a configurable \(\eta\), define

\[
c_t=\min\left(1,\frac{\eta}{\tau_t}\right),
\qquad
q_{t,i}=c_t\alpha_{t,i}\phi_{t,i}.
\]

SwiftTD does **not** simply multiply the eventual TD weight update by \(c_t\). It inserts \(q_t\) into the Dutch eligibility trace. After decaying the old trace, let \(T_t=z^\top\phi_t\); then the new increment and trace are

\[
z^delta_{t,i}=q_{t,i},
\qquad
z_{t,i}\leftarrow z_{t,i}+q_{t,i}(1-T_t).
\]

True Online TD's forward-view equivalence is the argument that makes this a bound on each effective online \(\lambda\)-return update rather than merely a one-step TD-error rescaling. Algorithms 5-6 show the regression and TD forms ([SwiftTD](https://rlj.cs.umass.edu/2024/papers/RLJ_RLC_2024_111.pdf), PDF p. 21, journal p. 860).

### 2.4 Selective decay and clipping

The hard cap prevents an oversized effective update but, because clipping is nondifferentiable, the meta-gradient alone does not learn from the event cleanly. When raw \(\tau_t>\eta\), SwiftTD directly decays the active features' step sizes:

\[
\alpha_{t+1,i}=\alpha_{t,i}\epsilon^{\phi_{t,i}^2},
\qquad 0<\epsilon<1,
\]

or equivalently

\[
\beta_{t+1,i}=\beta_{t,i}+\phi_{t,i}^2\ln\epsilon.
\]

It also resets selected meta-sensitivity traces for those active features. This is Eq. 8 and the purple branch of Algorithm 1 ([SwiftTD](https://rlj.cs.umass.edu/2024/papers/RLJ_RLC_2024_111.pdf), PDF p. 9, journal p. 848). Finally,

\[
\beta_i\in[\ln\eta_{\min},\ln\eta],
\]

so step sizes remain positive and bounded. Algorithm 1 lists defaults \(\epsilon=0.99\), \(\eta=0.1\), \(\eta_{\min}=e^{-15}\), and \(\alpha_{\mathrm{init}}=10^{-7}\), while \(\lambda,\gamma,\theta\) remain problem parameters.

The complete mechanism is therefore:

1. True-online \(\lambda\)-return credit assignment.
2. Approximate diagonal meta-gradient to raise or lower each feature's plasticity.
3. Effective-step normalization to cap a new correction.
4. Direct decay when the cap says the learned step sizes are too large.
5. Hard lower and upper clamps.

The authors' central empirical claim is that no single one of these additions suffices; their combination does.

## 3. Comparison with the relevant algorithm families

| Method | What adapts | What it responds to | Overshoot/stability mechanism | Relation to SwiftTD |
|---|---|---|---|---|
| TD(\(\lambda\)) | Usually one scalar \(\alpha\) | Current TD error and eligibility | None intrinsic | Approximates the online \(\lambda\)-return; large \(\alpha\) can make the approximation poor or diverge. |
| True Online TD(\(\lambda\)) | Usually one scalar \(\alpha\) | Current TD error, Dutch trace, correction term | Exact forward/backward-view equivalence, not an overshoot cap | SwiftTD's base algorithm. It removes the finite-step forward-view mismatch but does not choose good step sizes. |
| NLMS-style update | One normalized scalar effective step | Current feature norm | Divide by \(\epsilon+\|\phi\|^2\), bounding the current direct-regression correction | SwiftTD generalizes the correction-ratio idea to per-feature \(\alpha_i\) and inserts it into the true-online trace. NLMS does not learn which features deserve lasting plasticity. |
| RMSProp / Adam | Coordinate-wise normalized weight updates; Adam also uses momentum | Recent squared gradients, plus first moment for Adam | Denominator normalization and numerical \(\epsilon\) | Controls gradient scale but does not estimate how a step size affects future base loss. The distinction is real, but SwiftTD does not compare against either on Atari. |
| IDBD | Per-feature \(\alpha_i=e^{\beta_i}\) | Correlation of current and recent weight changes | Positive parameterization; optional implementation clamps | SwiftTD inherits its diagonal meta-gradient logic, changes the objective to \(\lambda\)-return prediction, and adds the true-online bound/decay machinery. |
| TIDBD / prior TD meta-gradient variants | Per-feature step sizes | Approximate TD meta-gradient | Varies | SwiftTD says Young et al.'s TD(\(\lambda\)) extension is correct, Thill's derivation is wrong, and Kearney et al. use a TD(0) meta-objective even when the base learner uses traces. SwiftTD's True Online TD extension is its novel meta-gradient contribution (§5.1.1). |
| Autostep | Per-feature supervised-LMS step sizes | Normalized IDBD meta-gradient | Directly rescales the step vector so effective step is at most one | Closest conceptual predecessor. SwiftTD moves the effective-step bound into a true-online eligibility increment and uses gradual feature-proportional decay; it does not report an Autostep-TD baseline. |

The strongest distinction is not “adaptive” versus “non-adaptive.” NLMS, RMSProp, Adam, IDBD, and Autostep are all adaptive. The distinction is what quantity drives adaptation. SwiftTD combines **loss-aware meta-optimization** with **instantaneous norm-aware normalization**. That combination is plausible because the two mechanisms solve different problems: meta-gradient history allocates plasticity; the instantaneous correction ratio prevents one proposed allocation from causing an oversized current update.

The paper nevertheless leaves the nearest alternative under-tested. Autostep already combines an IDBD-style step-size learner with meta-update normalization and an effective-step cap for supervised LMS. Mahmood et al. derive \(\sum_i\alpha_i x_i^2\) as the effective step and directly rescale it to at most one; they show linear time and memory complexity and report that a common meta-step worked across eight idealized/robot prediction problems ([Autostep](https://sites.ualberta.ca/~pilarski/docs/papers/Mahmood_2012_Autostep_ICASSP.pdf), Table 1, §§3-4). SwiftTD's meaningful contribution is the true-online TD adaptation, not invention of the correction geometry itself.

## 4. Theory audit: what is and is not guaranteed

### 4.1 What is established

**DEMONSTRATED / derived:** For a direct linear regression update on one sample, \(0<\tau\le1\) makes the new prediction lie between the old prediction and that sample's fixed target. Appendix B derives this algebraically (PDF pp. 19-21, journal pp. 858-860).

**DEMONSTRATED by prior theory:** True Online TD(\(\lambda\)) exactly matches its online \(\lambda\)-return forward view at all times. This legitimizes applying a step-size intervention at trace construction rather than pretending ordinary TD(\(\lambda\)) is exact at large steps.

**DEMONSTRATED empirically:** In the reported Atari sweeps, the bound prevents the observed large-step divergence of True Online TD, whereas applying the analogous bound to ordinary TD(\(\lambda\)) still diverges in several games (Fig. 4, PDF p. 8, journal p. 847).

### 4.2 What is not established

There is **no numbered SwiftTD theorem** and no proof of any of the following:

- convergence of \(w_t\), \(\beta_t\), or the coupled auxiliary traces;
- bounded lifetime error;
- convergence to the TD fixed point;
- consistency under nonstationarity;
- stability with nonlinear function approximation;
- stability under off-policy sampling;
- robustness to unbounded cumulants or adversarial feature scales;
- convergence or non-interference with several heterogeneous heads;
- improvement over a compute-matched replay learner.

The direct-regression bound is local. It does not bound the norm of the total accumulated trace, the movement of later bootstrap targets, error on other samples, or the global TD operator. For TD, the authors explicitly ignore the dependence of the bootstrap target on the weights—the semi-gradient assumption (§5.2, PDF p. 7). Appendix E reports that the semi-gradient variant performs better on average than their full-gradient variant, but that is an Atari experiment, not a proof (Fig. 10, PDF p. 24, journal p. 863).

The positive lower clamp on \(\alpha_i\) also means SwiftTD is designed for persistent tracking, not classical vanishing-step stochastic approximation. It will retain nonzero steady-state variance under persistent noise. That can be desirable in a changing world, but “continual” does not imply “convergent.”

Appendix B contains at least one presentation defect: the Case 2 inequality printed in Eq. 40 is internally impossible as written (it ends with a positive lower bound and a negative upper bound). The surrounding argument and Case 1 make the intended no-overshoot result recoverable, but the typo is a reason to rely on the simple derivation above rather than treat the appendix as a polished formal proof.

## 5. Computational complexity and systems cost

Let \(n\) be feature count, \(k_\phi\) the number of active current features, and \(k_z\) the number of nonzero trace entries.

- **Worst-case time:** \(O(n)\) per step. Algorithm 1 loops over nonzero traces and current nonzero features, so a sparse implementation is approximately \(O(k_z+k_\phi)\), but an exact exponentially decayed trace can remain nonzero after a feature first activates. Without pruning or episode resets, \(k_z\) can approach \(n\).
- **Memory:** \(O(n)\). Algorithm 1 initializes at least nine length-\(n\) arrays: \(w,h^{old},h^{temp},z^\delta,p,h,z,\bar z,\beta\), plus scalars and sparse-index bookkeeping.
- **Atari scale:** nine dense arrays for 201,619 features require about 6.9 MiB at float32 or 13.8 MiB at float64 per scalar head, before containers, indices, and allocator overhead.
- **Multiple heads:** \(H\) independent scalar predictions cost \(O(Hn)\) state and \(O(H(k_z+k_\phi))\) update work. The paper supplies no justified way to share \(\beta\) or meta-traces across heads with different target scales and delays.

These are **INFERRED** from Algorithm 1, because the paper provides no runtime, throughput, allocation, energy, or trace-density measurements. It calls the method computationally efficient because it uses one update per sample and no replay, but it never compares elapsed time or bytes against replay, scalar-step TD, or an adaptive optimizer. The current author-maintained [SwiftTD package](https://github.com/kjaved0/swifttd) provides dense, sparse-binary, and sparse-valued linear implementations, but its landing page does not provide the Atari reproduction harness. Its displayed defaults also differ from Algorithm 1 (for example, initial \(\alpha=10^{-2}\) and \(\eta_{\min}=10^{-10}\) versus \(10^{-7}\) and \(e^{-15}\) in the paper), so publication and current-package behavior must be versioned separately.

## 6. Experiment audit

### 6.1 Step-size optimization alone

The authors sweep 55 values each of initial step size and meta-step size on Pong, using \(0.7^x\) for \(x=0,\ldots,54\). Step-size optimization improves both TD(\(\lambda\)) and True Online TD up to a point, but settings above roughly \(10^{-2}\) meta-step or \(10^{-4}\) initial step diverge. The two base algorithms look similar when only step-size optimization is added (Fig. 3 and §5.1.2, PDF pp. 6-7, journal pp. 845-846).

**DEMONSTRATED:** per-feature meta-optimization can lower Pong lifetime error.

**DEMONSTRATED:** it does not by itself make tuning robust.

### 6.2 Overshoot bound

On a randomly selected subset of Atari games, True Online TD with the bound remains finite across the displayed scalar-step range and the bound activates only beyond the best-performing step. Ordinary TD(\(\lambda\)) with the analogous bound performs poorly or diverges in several games, including reported divergence in Video Pinball, Demon Attack, and Battle Zone (Fig. 4 and §5.2.2, PDF p. 8, journal p. 847).

This is the clearest ablation for using the true-online substrate. But the subset-selection seed and numerical divergence criterion are not reported, and the comparison still does not include normalized/adaptive competitors.

### 6.3 Decay and full SwiftTD

On the Pong hyperparameter surface, SwiftTD without decay does not visibly diverge but performs poorly when initial or meta step sizes are large. Full SwiftTD remains finite and has a broad low-error region. Figure 5 uses \(\eta=0.1\) and \(\epsilon=0.999\) (§6, PDF p. 10, journal p. 849).

**DEMONSTRATED:** decay repairs poor capped behavior in this Pong grid.

**Not demonstrated:** that all three additions are necessary on other games, feature scales, or cumulant regimes. The full factorial ablation is only shown on Pong; the bound-only comparison uses a subset; the all-game comparison does not include every ablation.

### 6.4 All-game linear comparison

The main comparison tunes every method per game and plots the best configuration. SwiftTD's lifetime error is as good as or better than scalar-step True Online TD on nearly all games, sometimes by an order of magnitude (Figs. 6-7, PDF pp. 11-12, journal pp. 850-851). Figure 1's final 3,000-step traces show much closer return tracking for SwiftTD on four examples.

This is a strong **within-benchmark algorithm-selection result**, but weaker than a deployment claim:

- The baseline is only scalar-step True Online TD.
- No NLMS-style true-online baseline, RMSProp, Adam, TIDBD, Autostep-TD, ridge/weight-decay baseline, Monte Carlo learner, or replay learner is run on the full benchmark.
- Hyperparameters are selected separately for every game, using the same lifetime metric later reported. The authors say a shared-setting analysis is qualitatively similar but provide no table, plot, selection split, or effect sizes for it (§6.1).
- Linear experiments are called deterministic and use one run per configuration (Appendix D, PDF p. 23). There is therefore no uncertainty over stream/policy/environment variation.
- Reward sign clipping, binary pixel coding, and fixed pretrained behavior make the feature and target scale unusually controlled.

There is also a concrete reporting inconsistency. Appendix D's Table 1 lists, for linear SwiftTD, 2 initial step sizes x 5 lambdas x 3 meta steps x 2 \(\eta\) values x 2 decay values = **120 configurations**. The True Online TD list contains 12 scalar steps x 5 lambdas = **60 configurations**. Yet the caption says the numbers of configurations are the same. The neural comparison multiplies both by the same four convolutional-kernel step sizes, so the 2:1 discrepancy remains. Either unreported combinations were omitted, the table is incomplete, or the equal-budget statement is wrong. This does not erase the reported performance gap, but it prevents auditing the claimed fairness of the search budget.

### 6.5 Neural-network experiment

The nonlinear experiment uses one convolutional layer with 25 kernels of size 3x3x24 and stride 2, followed by ReLU and a 52,000-dimensional flattened last layer. SwiftTD updates **only the last linear layer**. The convolutional kernels are trained with TD(\(\lambda\)) in both treatments, with their scalar step size tuned independently. The best configuration is selected using five runs, then evaluated with 15 additional runs; Figure 8 reports ±2 standard errors (PDF p. 12, journal p. 851; Appendix D, PDF p. 23).

**DEMONSTRATED:** putting SwiftTD in this particular last layer improves the reported Atari lifetime error over putting scalar-step True Online TD in that layer.

**Not demonstrated:** end-to-end SwiftTD meta-learning, a deep architecture, recurrent state, control, representation learning, or general compatibility with modern deep-RL optimizers. The conclusion that SwiftTD could improve “existing Deep-RL systems” is **PROPOSED**, not tested.

### 6.6 Credit visualization

Appendix C defines feature credit as

\[
\mathrm{Credit}_{T,i}=\sum_{t=1}^{T}e^{\beta_{t,i}}\phi_{t,i}^2
\]

and visualizes its spatial sum. Highlighted regions align qualitatively with balls, enemies, bullets, and reward-relevant objects (Eq. 41 and Fig. 9, PDF pp. 22-23, journal pp. 861-862).

This is a useful mechanistic diagnostic, not causal feature attribution. Frequently active or correlated pixels can accumulate credit without being causally necessary. There is no feature-removal intervention, sham map, localization metric, or uncertainty estimate.

## 7. Sensitivity, assumptions, and failure modes

### 7.1 Hyperparameter sensitivity remains, though the tested surface is flatter

SwiftTD adds \(\alpha_{init},\theta,\eta,\epsilon,\eta_{min},\lambda\), and \(\gamma\), with feature preprocessing and cumulant scale acting as implicit parameters. Bounds and decay flatten the Pong surface, but the all-game results still use per-game tuning. Defaults are inconsistent across Algorithm 1, Figure 5, Appendix D, and the current package:

- Algorithm 1: \(\epsilon=0.99,\eta=0.1,\alpha_{init}=10^{-7},\eta_{min}=e^{-15}\).
- Figure 5: \(\epsilon=0.999,\eta=0.1\).
- Appendix D all-game sweep: \(\epsilon\in\{0.9,0.8\}\), \(\eta\in\{1.0,0.5\}\), \(\alpha_{init}\in\{10^{-4},10^{-5}\}\).
- Current package example: decay 0.999, \(\eta=0.1\), initial \(\alpha=10^{-2}\), \(\eta_{min}=10^{-10}\).

This may reflect sensible evolution, but it defeats any claim of a single established “default SwiftTD.”

### 7.2 Sparse and delayed outcomes

Atari rewards are often sparse and the return is delayed, so the paper is not a purely dense-supervision test. But it does not vary reward sparsity or delay, report performance by time-to-cumulant, or test censoring. Every stream has a well-defined reward at every frame, including meaningful zeros, and complete future trajectories exist for scoring.

Lucy has a more severe distinction: **pending or unobserved feedback is not zero reward**. Encoding unresolved outcomes as zero would train the wrong cumulant; dropping unresolved steps breaks the regular event-time dynamics; waiting for complete windows delays learning and selects a biased subset. SwiftTD offers no missingness model, censoring correction, or outcome-attribution rule. P9 must solve those semantics first.

### 7.3 Nonstationarity

The Atari state visitation distribution changes during gameplay, but environment dynamics, reward transformation, discount, feature map, and pretrained behavior policy are fixed. There is no controlled regime shift, target flip, sensor failure, feature addition/deletion, recovery-time measure, or recurring-context test.

IDBD's original evidence is more explicitly nonstationary but still small: in a 20-input linear task, five relevant coefficients flip signs over time; IDBD reports MSE about 1.5 versus 3.5 for the best shared-step LMS and drives irrelevant step sizes toward zero ([Sutton 1992](https://cdn.aaai.org/AAAI/1992/AAAI92-027.pdf), Experiments 1-2, pp. 173-174). Degris et al. show that IDBD can track ideal step sizes in simple synthetic problems, but its best meta-step shifts by five orders of magnitude when target scale changes (§5, Fig. 4). SwiftTD's normalized meta-step, bounds, and clamps are motivated by that fragility; the paper does not establish that they eliminate it under arbitrary scale or drift.

### 7.4 Function approximation

The strongest evidence is linear. The convolutional result adapts only a linear last layer while its representation is trained by ordinary TD. The diagonal meta-gradient ignores cross-feature and cross-weight sensitivity. Correlated, redundant, rescaled, or learned features can therefore make “per-feature relevance” basis-dependent. A rotation of the feature basis can change the learned \(\alpha_i\) without changing the represented function.

SwiftTD should not be interpreted as representation learning. It changes plasticity attached to a supplied coordinate system.

### 7.5 Off-policy data and the deadly triad

The Atari learner evaluates the fixed behavior that generated its data. No importance ratios, emphatic weighting, gradient-TD objective, coverage diagnostic, or target-policy shift appears in Algorithm 1. The local correction ratio does not repair off-policy bootstrapping. A sample can be corrected without overshoot and the global off-policy semi-gradient process can still move toward the wrong or unstable fixed point.

**Lucy boundary:** historical logs generated by older policies are off-policy for a proposed new action policy. SwiftTD may predict returns of the logged behavior, but it cannot by itself estimate what a challenger action policy would have done. P11-A requires propensities and safe off-policy evaluation for exactly this reason.

### 7.6 Multiple heterogeneous heads

The paper learns one scalar cumulant per game. It does not jointly learn reward, delay, cost, permission risk, user satisfaction, and state deltas. Independent heads are mechanically possible but multiply state and compute. Sharing meta-step state is scientifically unjustified: a dense small-scale latency target and a rare large-scale user-correction target should not use the same \(\beta_i\), trace, or overshoot statistic. Gradient sign cancellation could make a shared step size look “irrelevant” even when a feature is crucial to one head.

For Lucy, each typed target must initially have independent normalization, traces, step sizes, missingness rules, and evaluation. Grouped or shared plasticity is a separate challenger requiring an interference ablation.

### 7.7 Other practical failure modes

1. **Feature-scale dependence:** \(\tau\), decay, and meta-gradients all contain \(\phi_i^2\). Binary Atari coding minimizes this issue; Lucy's typed continuous features will not.
2. **Trace growth:** long \(\lambda\) and recurring sparse features can make the active trace set nearly dense, erasing the promised sparse-update advantage.
3. **Persistent floor:** \(\eta_{min}>0\) prevents full freezing of irrelevant noisy features.
4. **Abrupt relevance reversal:** a feature whose step size was decayed near the floor may recover too slowly when it becomes useful; no recovery experiment is reported.
5. **Correlated distractors:** per-coordinate meta-gradients can distribute or oscillate credit among correlated features; no correlated-feature stress test is reported.
6. **Heavy-tailed cumulants:** sign-clipped Atari rewards avoid outlier scale; the bound caps the current effective correction but does not model heavy-tail uncertainty.
7. **Event-clock ambiguity:** TD assumes a meaningful step and discount. Lucy's seconds, turns, tasks, and outcome-resolution events induce different returns. The paper supplies no event-time formulation.
8. **Safety and permissions:** predictive update stability says nothing about whether an action is feasible or allowed.

## 8. Nearest competing explanation

The simplest explanation for the result is narrower than “better temporal-difference learning.” SwiftTD gives a high-dimensional sparse linear learner a powerful coordinate-wise regularizer: it can keep large plasticity on a small subset of repeatedly useful binary pixels, suppress noisy coordinates, and cap the aggregate update when many features are simultaneously active. The scalar-step baseline cannot express that allocation. Under 201,619 mostly binary features, that asymmetry is substantial.

If that explanation is right, much of the gain may survive without the full SwiftTD meta-gradient—or disappear against a stronger control. A normalized true-online learner, groupwise step sizes, regularized online least squares, Autostep-style TD, or a coordinate-adaptive baseline might close the gap. The paper does not tell us. Per-game hyperparameter selection and a 2:1 configuration-count ambiguity further confound algorithmic gain with tuning budget.

The scientifically safe conclusion is:

> **DEMONSTRATED:** SwiftTD beats a strong scalar-step true-online baseline on the selected Atari protocol.
>
> **NOT DEMONSTRATED:** SwiftTD is the best adaptive, normalized, regularized, or replay-free predictor for that protocol, much less for Lucy.

## 9. Lucy phase mapping

| Lucy phase | Warranted implication | Boundary / rejection |
|---|---|---|
| P6 — experience and measurement | **PROPOSED:** log prequential error, update latency, trace population, overshoot-trigger rate, step-size quantiles, update norm, target missingness, bytes, and head count so an adaptive learner can later be audited. | Do not train SwiftTD in production. P6's current task is trustworthy instrumentation and the Native blocker, not a learner. |
| P7 — typed graph state | Define versioned numeric feature units, target scales, event clock, reset boundaries, and deletion propagation. | SwiftTD does not define semantics, provenance, confidence, expiry, correction, or deletion. Per-coordinate state is not a portable memory record. |
| P8 — deterministic action baseline | None beyond preserving `NOOP` and feasibility as external controls. | SwiftTD predicts a scalar return; it does not enumerate feasible actions or enforce policy masks. |
| P9 — consolidation and attribution | **Mandatory prerequisite:** produce completed, attributable cumulant sequences; preserve pending/missing outcomes as such. | Do not encode missing feedback as zero. Do not update from mere temporal correlation or unresolved outcomes. |
| P10-A — Bayesian graph-world-model incumbent | **`USE AS BASELINE`:** one independent SwiftTD head can challenge a simple scalar temporal-prediction slice under frozen replay. | It is not the incumbent world model: no action-conditioned typed delta distribution, uncertainty, delay distribution, or epistemic value. It must beat frequency/recency, normalized TD, and the Bayesian incumbent after cost. |
| P10-B/C — module bank/router | At most, per-feature step sizes are a diagnostic of coordinate plasticity. | They do not justify modules, sparse routing, sham partitions, or a network architecture. |
| P11-A — learned retrieval/action merit | A validated on-policy predictor could later be a critic feature. | SwiftTD is not a policy optimizer and supplies no propensity-aware off-policy evaluation or exploration rule. |
| P11-B — localized updates | **PROPOSED later control:** independent per-head SwiftTD can test whether localized plasticity adapts faster than one scalar step. | No shared-step multi-head adoption; no claim of unaffected-capability protection without explicit interference tests. |
| P12-A/B/C — planning/composition | None. | A scalar return predictor is not an action-conditioned transition model; no counterfactual rollout, composition, or recursive pass is supported. |
| P13-A/B — governed improvement | Treat SwiftTD only as an isolated, versioned challenger with rollback and immutable lineage. | Meta-learning a step size is not self-improvement governance and cannot authorize self-promotion. |

SwiftTD therefore supports Lucy's **experimental discipline** more than its architecture: online prequential scoring, strong adaptive baselines, explicit sensitivity surfaces, and ablations. It does not validate P11-P13.

## 10. Cheapest decisive Lucy test

**PROPOSED test: a frozen, replay-only P10-A scalar-head bake-off after P9.**

### Prerequisites

1. Select the highest-support typed scalar outcome for which P9 can reconstruct chronological transitions and distinguish observed zero, pending, censored, corrected, and deleted outcomes.
2. Freeze one event clock and discount definition. Report an alternative clock as a sensitivity check; if conclusions reverse, reject the mechanism as under-specified.
3. Freeze a sparse, versioned feature map from P7. Standardize continuous feature units using past-only statistics.
4. Require enough resolved positive and negative outcomes in a final chronological holdout. If this support threshold is not met, record `NOT RUN / UNDERPOWERED`; do not substitute synthetic labels.

### Arms

Use identical features and chronological examples:

1. P10-A hierarchical Bayesian incumbent or its simplest available scalar marginal.
2. frequency/recency predictor;
3. scalar-step True Online TD(\(\lambda\));
4. NLMS-style bounded True Online TD;
5. SwiftTD;
6. optional regularized online linear regression upper-control if targets can be revealed at resolution without bootstrapping.

Give every arm the same tuning history and final untouched time block. Do not tune per user, regime, or outcome slice using final lifetime error. Charge wall time, peak bytes, serialized bytes, and model-selection trials.

### Stress slices

- dense/short-delay versus sparse/long-delay outcomes;
- stable versus naturally shifted time blocks;
- observed zero versus unresolved/censored feedback;
- common versus rare high-consequence outcomes;
- one head alone, then two independently parameterized heterogeneous heads to measure linear cost and interference;
- in-policy logged prediction only. Do **not** interpret the result as off-policy challenger value.

### Metrics and instrumentation

- chronological prequential squared error and, where the target is probabilistic, Brier/log score after a separately frozen calibration map;
- calibration error and interval coverage for the Bayesian arm;
- adaptation lag after detected regime changes;
- overshoot-trigger rate, \(\alpha_i\) floor/ceiling saturation, recovery from near-floor step sizes, trace density, and update norms;
- p50/p95 update latency, peak memory, serialized bytes, and total tuning trials;
- rare/high-consequence slice regression and deletion/replay correctness.

### Preregistered decision rule

Authorize a later isolated pilot only if SwiftTD:

1. improves the primary prequential score over **both** scalar-step and normalized True Online TD with a block-bootstrap interval excluding zero;
2. exceeds Lucy's preregistered minimum useful effect after compute/storage cost;
3. does not materially regress the sparse/long-delay or rare/high-consequence slices;
4. remains within P6 p95 latency and resource-growth gates;
5. shows stable results under the alternate reasonable event clock;
6. does not rely on treating pending feedback as zero; and
7. still provides value beyond the P10-A Bayesian incumbent on the selected slice.

If it only beats scalar-step TD, retain it as a diagnostic baseline. If normalized TD matches it, reject the meta-gradient complexity. If it wins dense/short-delay but loses sparse/long-delay, fence it to dense telemetry predictions and reject it for personal-outcome learning. If no outcome stream satisfies the prerequisites, defer; absence of clean cumulants is evidence against current applicability, not a reason to weaken P9.

## 11. Adoption boundary and final assessment

### Adopt now

- The **measurement ideas**, not the learner: prequential lifetime scoring, adaptive-baseline sweeps, overshoot diagnostics, step-size saturation, and explicit ablations can strengthen P6/P10 evaluation design.
- Record SwiftTD as a future named baseline with publication and implementation versions pinned separately.

### Pilot later

- One replay-only, independent scalar head after P9, under the decisive test above.
- Potentially one dense operational telemetry target where zeros are genuinely observed and the event clock is unambiguous.

### Reject

- Replacing the P10-A hierarchical Bayesian world-model incumbent.
- Using SwiftTD as evidence for DR-17 modules or routing.
- Sharing step sizes or meta-traces across heterogeneous heads without a dedicated interference experiment.
- Off-policy action evaluation, learned action merit, exploration, or control from historical logs.
- Treating local overshoot prevention as a safety, convergence, or calibration guarantee.
- Any P12 planning or P13 self-improvement claim.
- Encoding missing, pending, censored, or permission-blocked outcomes as zero cumulants.

### Terminal verdict

SwiftTD is one of the more implementable papers in the reviewed lineage, but applicability is not architectural. It supplies a concrete, falsifiable adaptive linear predictor and a useful way to separate **plasticity allocation** from **instantaneous update normalization**. It does not supply Lucy's semantics, causal credit, uncertainty model, action model, policy, or governance.

Lucy's direction remains valid: P6-P9 are logically prior, and the simple P10-A incumbent must remain primary. SwiftTD should enter only as a costed baseline that is expected to fail unless Lucy can first exhibit a regular, well-observed scalar temporal-prediction problem. That is the correct adoption boundary.

**Final confidence:**

- Algorithm reconstruction: **high**.
- Evidence and fairness audit: **high**, except that raw experiment artifacts were not available to resolve Appendix D's configuration-count inconsistency.
- Claim that SwiftTD is robust on the reported fixed-policy Atari protocol: **moderate-high**.
- Claim that it will help Lucy's sparse delayed personal outcomes: **moderate-low**.
- Claim that it supports off-policy learning, heterogeneous heads, planning, or modular continual intelligence: **low / unsupported**.

## References

- Javed, K., Sharifnassab, A., and Sutton, R. S. (2024). [*SwiftTD: A Fast and Robust Algorithm for Temporal Difference Learning*](https://rlj.cs.umass.edu/2024/papers/RLJ_RLC_2024_111.pdf). Reinforcement Learning Journal 2:840-863.
- van Seijen, H., Mahmood, A. R., Pilarski, P. M., Machado, M. C., and Sutton, R. S. (2016). [*True Online Temporal-Difference Learning*](https://www.jmlr.org/papers/volume17/15-599/15-599.pdf). JMLR 17(145):1-40.
- Sutton, R. S. (1992). [*Adapting Bias by Gradient Descent: An Incremental Version of Delta-Bar-Delta*](https://cdn.aaai.org/AAAI/1992/AAAI92-027.pdf). AAAI.
- Mahmood, A. R., Sutton, R. S., Degris, T., and Pilarski, P. M. (2012). [*Tuning-Free Step-Size Adaptation*](https://sites.ualberta.ca/~pilarski/docs/papers/Mahmood_2012_Autostep_ICASSP.pdf). ICASSP.
- Degris, T., Javed, K., Sharifnassab, A., Liu, Y., and Sutton, R. S. (2024). [*Step-size Optimization for Continual Learning*](https://arxiv.org/pdf/2401.17401).
- Javed, K. (maintainer). [SwiftTD reference implementation](https://github.com/kjaved0/swifttd), inspected 2026-07-15; not executed.
