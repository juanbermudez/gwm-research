---
review_version: 1
goal_id: oak-priors-for-lucy
paper_id: 11
source_title: "Adapting Bias by Gradient Descent: An Incremental Version of Delta-Bar-Delta"
source_date: 1992
review_date: 2026-07-15
review_status: COMPLETE
verdict: USE_AS_BASELINE
confidence: high_on_original_scope_moderate_on_linear_lucy_pilot_low_on_broader_transfer
---

# Review: *Adapting Bias by Gradient Descent: An Incremental Version of Delta-Bar-Delta*

## Executive verdict

Sutton's 1992 paper establishes a real and still useful mechanism: in an online **linear**, immediately supervised least-squares predictor, a separate positive step size for each feature can itself be adapted by stochastic meta-gradient descent. The algorithm increases a feature's plasticity when successive updates agree in sign and decreases it when updates reverse. On one deliberately favorable drifting regression problem, this cut reported mean-squared tracking error from about 3.5 for the best shared-step LMS treatment to about 1.5 and recovered a near-oracle division between permanently relevant and irrelevant features ([Sutton 1992](http://www.incompleteideas.net/papers/sutton-92a.pdf), publication pp. 173-174, Figs. 3-5).

That result is neither a general continual-learning theorem nor evidence for Lucy's later RL direction. The paper uses dense independent unit-variance Gaussian features, an exact linear target, a label on every step, a fixed relevant-feature set, and no actions. Its derivation drops all cross-coordinate meta-derivatives, and its positive trace clipping is an extra stabilization heuristic rather than part of the gradient. The author explicitly leaves nonlinear extension outside scope, reports that both LMS and IDBD become unstable beyond the displayed parameter range, and concludes that the experiments do not establish IDBD as the best or fastest step-size method (publication pp. 173, 175).

The sharpest conclusion for Lucy is therefore:

- **`USE AS BASELINE`**, not as architecture. Preserve IDBD as an auditable P10-A challenger for low-dimensional or sparse **linear prediction heads** once P9 provides trustworthy outcome attribution.
- **Prefer a normalized descendant such as Autostep for any pilot.** Plain IDBD's meta-step size has physical units and can require orders-of-magnitude retuning when target scale changes; later experiments report a five-order shift across simple target rescalings ([Mahmood et al. 2012](https://armahmood.github.io/files/MSDP-Autostep-ICASSP-2012.pdf), §§2-4; [Degris et al. 2024](https://arxiv.org/pdf/2401.17401), §5, Fig. 4).
- **Reject direct transfer to nonlinear models, bootstrapped prediction, off-policy action learning, or sparse delayed outcomes.** Those are distinct algorithms and unearned safety claims. TIDBD supplies limited linear semi-gradient TD evidence, but not off-policy control, and it reports divergence with some trace/meta-step combinations ([Kearney et al. 2018](https://arxiv.org/pdf/1804.03334), §§3-8).
- **Do not advance Lucy's phase language.** IDBD does not justify DR-17 modularity, learned action policy, exploration, counterfactual planning, or self-improvement. It supplies one candidate optimizer and one experimental lesson: plasticity should be tested, normalized, and charged against strong fixed-step baselines.

**Confidence:** high on this scope judgment; moderate that normalized feature-wise plasticity could help a future Lucy linear prediction head; low that the mechanism will survive Lucy's sparse, delayed, censored, policy-dependent outcome stream.

## Evidence taxonomy and citation convention

This review uses four labels:

- **DEMONSTRATED** - directly reported by an experiment in the cited source, within that experiment's actual setup. It does not mean independently replicated.
- **INFERRED** - a conclusion derived here from equations, reported evidence, or Lucy's plan, but not directly tested by the source.
- **PROPOSED** - an author or reviewer research direction that has not earned an empirical claim.
- **NOT RUN / NEGATIVE** - an absent treatment, reported failure, instability, null result, or explicit limit that constrains the conclusion.

Page citations give the printed AAAI proceedings pages 171-176; the local PDF pages are 1-6. The primary artifact is the [original paper](http://www.incompleteideas.net/papers/sutton-92a.pdf), archived locally as `sources/pdf/11-incremental-delta-bar-delta.pdf` with extracted text at `sources/text/11-incremental-delta-bar-delta.txt`.

## 1. Claim under test

The paper's important claim is not merely that a learning rate can vary. It claims that an incremental learner can acquire an **inductive bias** from its prior update history by adapting one learning rate per input. In a linear model, small step sizes suppress attention to features whose apparent relationship to the target is unstable or noisy; large step sizes preserve rapid tracking for features whose target relationship changes coherently. The paper presents this as stochastic gradient descent in the space of log step sizes and as a prequential, incremental analogue of hold-one-out cross-validation (abstract; publication pp. 174-176).

The claim decomposes as follows:

| Claim | Evidence class | Audit |
|---|---|---|
| IDBD is fully incremental and processes each example once. | **DEMONSTRATED algorithmically** | Correct for the stated linear LMS setup; all state is updated online and no replay is required (Fig. 2). |
| Log step sizes provide positive, geometrically adjustable per-feature learning rates. | **DEMONSTRATED algebraically** | Correct: \(\alpha_i=e^{\beta_i}>0\), and additive changes in \(\beta_i\) are multiplicative changes in \(\alpha_i\) (p. 172, Eq. 4). |
| The meta-update follows the gradient of current squared error with respect to a persistent feature step size. | **INFERRED with approximations** | Directionally correct, but the derivation discards cross-coordinate derivatives and later clips a trace factor. It is a diagonal approximate stochastic meta-gradient, not the exact full hypergradient (pp. 174-175, Eqs. 9-12). |
| Correlated successive updates indicate too-small steps; alternating updates indicate overshoot. | **INFERRED mechanism** | Correct in the local linear tracking interpretation. It is not a semantic feature-relevance oracle and can be confounded by correlated inputs, delayed regime changes, or a wrong target. |
| IDBD distinguishes relevant from irrelevant features. | **DEMONSTRATED narrowly** | Shown on a constructed task in which the same five independent features are always relevant and the other fifteen are exactly absent from the target (Figs. 4-5). |
| IDBD finds optimal learning rates. | **DEMONSTRATED only for one special case** | Its learned relevant-feature rates cluster near the minimum of an oracle fixed-rate sweep. No general optimum theorem is given. |
| IDBD learns useful bias on continuing nonstationary tasks. | **DEMONSTRATED narrowly** | Supported for periodic random sign flips in a linear target. Not tested under changing feature relevance, covariance shift, sparse labels, or delayed outcomes. |
| IDBD extends naturally to nonlinear, bootstrapped, or RL learning. | **PROPOSED / not established** | The paper explicitly excludes nonlinear extension; later TD and nonlinear algorithms change the derivation and have separate evidence. |
| IDBD is stable because it is gradient descent. | **CONTRADICTED as a general claim** | The paper says gradient direction is necessary but not sufficient, identifies step-size as unresolved, and reports empirical instability for large settings (pp. 173, 175). |

The defensible headline is therefore: **IDBD learns a useful diagonal plasticity bias in one online linear tracking regime.** Everything broader requires new evidence.

## 2. Formal setup

At time \(t\), the learner receives a real feature vector \(x_t\in\mathbb{R}^n\), predicts with a linear model,

\[
\hat y_t = w_t^\top x_t = \sum_{i=1}^n w_{t,i}x_{t,i},
\]

observes an immediate desired output \(y_t^*\), and forms the signed prediction error

\[
\delta_t = y_t^* - \hat y_t.
\]

The objective is future squared prediction error. Plain LMS uses one constant positive step size \(\alpha\):

\[
w_{t+1,i}=w_{t,i}+\alpha\,\delta_t x_{t,i}.
\]

IDBD replaces that shared scalar with a positive per-feature vector. Each effective step size is represented in log space,

\[
\alpha_{t,i}=\exp(\beta_{t,i}),
\]

and a per-feature trace \(h_{t,i}\) estimates the sensitivity of the corresponding weight to its persistent log step size. The exact update order in the paper is:

\[
\begin{aligned}
\hat y_t &\leftarrow w_t^\top x_t,\\
\delta_t &\leftarrow y_t^*-\hat y_t,\\
\beta_{t+1,i} &\leftarrow \beta_{t,i}+\theta\,\delta_t x_{t,i}h_{t,i},\\
\alpha_{t+1,i} &\leftarrow \exp(\beta_{t+1,i}),\\
w_{t+1,i} &\leftarrow w_{t,i}+\alpha_{t+1,i}\delta_t x_{t,i},\\
h_{t+1,i} &\leftarrow h_{t,i}\left[1-\alpha_{t+1,i}x_{t,i}^2\right]^+
                  +\alpha_{t+1,i}\delta_t x_{t,i},
\end{aligned}
\]

where \([z]^+=\max(z,0)\), \(h_{0,i}=0\), and \(\theta>0\) is the global meta-step size (p. 172, Eqs. 3-6; p. 173, Fig. 2).

Two details matter operationally:

1. The current example is first scored by the **old** weights. The meta-update therefore asks how prior learning generalized to the newly arrived example before the base learner consumes that example. This supports the paper's incremental cross-validation interpretation (pp. 175-176).
2. A feature with \(x_{t,i}=0\) changes neither \(\beta_i\) nor \(h_i\). Its trace is indexed by occurrences of that feature rather than by wall-clock time. **INFERRED:** this makes a sparse implementation possible, but it also lets stale meta-credit survive a long absence - a dangerous property when Lucy's context can change between rare events.

## 3. Deriving IDBD precisely

### 3.1 Meta-gradient in log-step space

Use half squared sample loss

\[
L_t=\tfrac12\delta_t^2.
\]

Treat \(\beta_i\) as a persistent parameter whose infinitesimal change would have applied throughout the preceding learning history. A meta-gradient step is

\[
\beta_{t+1,i}=\beta_{t,i}-\theta\frac{\partial L_t}{\partial\beta_i}.
\]

By the chain rule,

\[
\frac{\partial L_t}{\partial\beta_i}
=\delta_t\frac{\partial\delta_t}{\partial\beta_i}
=-\delta_t\sum_j x_{t,j}\frac{\partial w_{t,j}}{\partial\beta_i}.
\]

The full expression couples every feature's step size to every weight. Sutton makes the decisive diagonal approximation

\[
\frac{\partial w_{t,j}}{\partial\beta_i}\approx 0\quad\text{for }j\ne i,
\]

and defines

\[
h_{t,i}:=\frac{\partial w_{t,i}}{\partial\beta_i}.
\]

This yields

\[
\frac{\partial L_t}{\partial\beta_i}\approx-\delta_t x_{t,i}h_{t,i},
\]

and therefore

\[
\boxed{\beta_{t+1,i}=\beta_{t,i}+\theta\delta_t x_{t,i}h_{t,i}}.
\]

This is Eq. 5/11. The approximation is cheap and exact only when cross-coordinate effects are negligible. The original experiment's independent, equal-variance inputs make that assumption unusually benign.

### 3.2 Deriving the sensitivity trace

Differentiate the base update

\[
w_{t+1,i}=w_{t,i}+e^{\beta_{t+1,i}}\delta_t x_{t,i}
\]

with respect to the persistent \(\beta_i\). Ignoring cross-coordinate effects as above and noting \(\partial e^{\beta_i}/\partial\beta_i=e^{\beta_i}=\alpha_i\),

\[
\begin{aligned}
h_{t+1,i}
&\approx h_{t,i}+\alpha_{t+1,i}\delta_t x_{t,i}
 +\alpha_{t+1,i}x_{t,i}\frac{\partial\delta_t}{\partial\beta_i},\\
\frac{\partial\delta_t}{\partial\beta_i}
&\approx -x_{t,i}h_{t,i}.
\end{aligned}
\]

Substitution gives the un-clipped recurrence

\[
h_{t+1,i}\approx
h_{t,i}\left(1-\alpha_{t+1,i}x_{t,i}^2\right)
+\alpha_{t+1,i}\delta_t x_{t,i}.
\]

The published algorithm replaces the multiplier with its positive part:

\[
\boxed{h_{t+1,i}=h_{t,i}\left[1-\alpha_{t+1,i}x_{t,i}^2\right]^+
+\alpha_{t+1,i}\delta_t x_{t,i}}.
\]

The first term retains and decays past sensitivity; the second is the current base-weight update. Thus \(h_i\) is not a simple fixed-window average of gradients. Its memory time scale is coupled to the learned \(\alpha_i\) and to feature occurrence through \(x_i^2\).

### 3.3 Why log step sizes

The exponential parameterization has two genuine benefits (p. 172):

- **Positivity:** \(\alpha_i\) cannot cross below zero.
- **Dynamic range:** a fixed additive change in \(\beta_i\) makes a proportional, geometric change in \(\alpha_i\). This is suitable when irrelevant features need near-zero plasticity while relevant features retain large plasticity.

It does **not** upper-bound \(\alpha_i\), normalize inputs, or guarantee convergence. In fact, exponentiation makes an erroneous positive meta-gradient capable of rapidly increasing the base step.

### 3.4 Update-correlation interpretation

The base update direction for coordinate \(i\) is \(g_{t,i}=\delta_t x_{t,i}\). The meta increment is proportional to \(g_{t,i}h_{t,i}\):

- If current and accumulated recent updates have the same sign, \(g_{t,i}h_{t,i}>0\), then \(\beta_i\) and \(\alpha_i\) increase. The learner infers that it has repeatedly moved in one direction and could have learned faster.
- If they have opposite signs, \(g_{t,i}h_{t,i}<0\), then \(\alpha_i\) decreases. The learner interprets reversals as overshoot or noise.
- If the feature is inactive or the trace is near zero, there is little meta-update.

This is a local optimizer diagnostic. It does not distinguish aleatoric noise from unmodeled latent state, label error, policy-induced censoring, or a genuine regime reversal. Calling \(\alpha_i\) “feature relevance” is justified only when those alternatives have been excluded.

## 4. Stability and conditioning audit

### 4.1 What the clipping does - and does not do

Without clipping, \(1-\alpha_i x_i^2\) becomes negative when a coordinate's instantaneous effective step exceeds one, flipping the sign of retained sensitivity. The \([\cdot]^+\) operation prevents that trace term from reversing. It is a plausible damping heuristic, but it is not derived from the smooth meta-objective.

For the vector base update, the residual on the **same** example after the weight update is

\[
\delta_t'=\delta_t\left(1-\sum_i\alpha_{t+1,i}x_{t,i}^2\right).
\]

Therefore, clipping each individual trace factor does not constrain the aggregate effective step \(\sum_i\alpha_i x_i^2\). Many individually small coordinate steps can still overshoot together. Autostep later adds exactly this missing sample-level normalization by scaling the vector so its effective step is at most one ([Mahmood et al. 2012](https://armahmood.github.io/files/MSDP-Autostep-ICASSP-2012.pdf), Table 1 and §3).

### 4.2 The paper's actual stability claim

The paper's derivation says that the method tends to reduce expected error away from local optima and tends to be stable at a local optimum, but immediately calls these properties necessary rather than sufficient and names step-size choice as unresolved (p. 175). Figure 3 reports that both LMS and IDBD can become unstable above the displayed ranges (p. 173).

The author suggests two practical guards:

- lower-bound \(\beta_i\), for example at \(-10\), to avoid arithmetic underflow;
- cap a one-step change in \(\beta_i\), for example to \(\pm2\), to avoid extreme geometric jumps.

Neither guard was needed for the paper's reported experiments, and neither is an upper bound on the eventual step size (p. 173). They are implementation advice, not a convergence result.

### 4.3 Conditioning and correlated features

For linear least squares, curvature is governed by the feature covariance \(R=\mathbb{E}[xx^\top]\). A scalar LMS step must respect the largest-eigenvalue direction and can converge slowly along smaller-eigenvalue directions. A learned diagonal step matrix can improve conditioning when poor conditioning is primarily due to unequal coordinate scales.

IDBD cannot in general whiten or rotate a correlated feature space. Its derivation explicitly drops cross-coordinate sensitivity, while off-diagonal terms of \(R\) are exactly what couple the coordinates. Two redundant or highly correlated Lucy features can receive misleading plasticity signals; the algorithm may distribute credit arbitrarily or oscillate while a covariance-aware method would treat their joint direction.

**NOT RUN:** the 1992 experiment chooses each input independently from \(\mathcal N(0,1)\), making \(R\approx I\). It does not test ill-conditioning, redundant features, unequal variances, collinearity, categorical sparsity, or changing representation scales.

### 4.4 Feature and target scaling

Plain LMS is sensitive to feature scale because the safe/effective step for a rescaled coordinate changes approximately as the inverse square of that scale. IDBD can eventually move different \(\alpha_i\), but it does not make the initialization or transient scale invariant. A feature rescaling can place \(\alpha_i x_i^2\) immediately in a slow or unstable regime before the meta-learner compensates.

There is a second, less obvious problem. The quantity \(\delta x_i h_i\) in the exponent has units of target squared, so \(\theta\) must have inverse-target-squared units. Changing the target magnitude changes the appropriate meta-step size. Autostep's primary unit analysis identifies this defect and normalizes the meta-update by a per-coordinate running maximum; it also caps the aggregate effective step ([Mahmood et al. 2012](https://armahmood.github.io/files/MSDP-Autostep-ICASSP-2012.pdf), §3). In later weight-flipping experiments, changing target weights from \(\pm0.1\) to \(\pm1\) to \(\pm10\) shifted IDBD's best meta-step by roughly five orders of magnitude ([Degris et al. 2024](https://arxiv.org/pdf/2401.17401), §5, Fig. 4).

For Lucy this is not peripheral. Different outcome channels - completion, latency, cost, user correction, and safety - have different units and changing empirical scales. A single plain-IDBD \(\theta\) across them is mathematically unjustified.

## 5. Computational and state complexity

For \(n\) dense features:

| Method | Persistent per-parameter state | Per-step asymptotic work | Important constant factor |
|---|---:|---:|---|
| LMS | \(w\): \(n\) scalars | \(O(n)\) | Dot product plus one update. |
| IDBD | \(w,\beta,h\): \(3n\) scalars | \(O(n)\) | Meta-update, exponentiation, weight update, and trace update per feature. |

Sutton estimates both memory and computation at roughly three times plain LMS (p. 175). That is an approximate operation-level accounting; exponentials, cache behavior, vectorization, serialization, observability, and deployment latency were not measured.

For a feature vector with \(k\ll n\) active entries, the algebra permits \(O(k)\) prediction and update work if sparse indexing is preserved: inactive coordinates have no update and their traces do not decay. This is **INFERRED**, not benchmarked. Persisting \(3n\) state can still be expensive for a large evolving feature vocabulary, and feature deletion must remove \(w_i,\beta_i,h_i\) together to preserve Lucy's deletion semantics.

IDBD is vastly cheaper than maintaining a full \(n\times n\) meta-Jacobian or covariance inverse, but that economy is purchased by the diagonal approximation. The relevant comparison for Lucy is not “linear versus quadratic” in the abstract; it is prequential accuracy and calibration per byte, microsecond, and retained feature state.

## 6. Experimental evidence

### 6.1 Experiment 1: tracking with fixed relevance and flipping signs

The task has 20 independent standard-normal inputs. The target is

\[
y_t^*=\sum_{i=1}^{5}s_{t,i}x_{t,i},\qquad s_{t,i}\in\{-1,+1\},
\]

with exactly zero coefficient on inputs 6-20. Every 20 examples, one of the first five signs is selected randomly and flipped. Thus the relevant set never changes; only the direction of its relationship to the target changes (pp. 173-174).

Protocol:

- plain LMS is swept over shared \(\alpha\);
- IDBD is swept over meta-step \(\theta\);
- all IDBD feature steps initialize at \(\alpha_i=0.05\);
- each treatment runs 20,000 transient steps and is scored by average squared error over the next 10,000 steps.

Reported result:

- best shared-step LMS: MSE about **3.5**;
- IDBD over a broad displayed \(\theta\) range: MSE about **1.5**;
- reported standard errors below 0.1;
- both algorithms become unstable beyond the displayed parameter ranges (Fig. 3).

**DEMONSTRATED:** on this generator, adapting a vector of steps cuts error by about 57% relative to the best shared-step LMS value shown; the paper rounds this to approximately 60%.

**Replication concern:** the text describes one long run and time-averaged asymptotic performance. It does not report independent seeds, the random generator, block-aware uncertainty for serially correlated errors, or a separate validation stream for hyperparameter selection. “Statistically significant” is therefore weaker than a modern multi-seed chronological evaluation.

### 6.2 Experiment 2: does IDBD recover the oracle vector?

With \(\theta=0.001\), IDBD is run for 250,000 examples. At the end:

- all 15 irrelevant-feature rates are below 0.007 and trending toward zero;
- the five relevant-feature rates are reported as \(0.13\pm0.015\) (Fig. 4).

An oracle control then fixes the irrelevant-feature rates at exactly zero and sweeps one shared rate for the known relevant coordinates from 0.05 to 0.25. After the same 20,000-step transient and 10,000-step score window, error is minimized near \(0.13\pm0.01\) (Fig. 5).

**DEMONSTRATED:** IDBD finds rates close to the oracle sweep optimum for this special symmetric task.

**Not demonstrated:** a global or general optimum; robustness to a changing relevant set; recovery under correlated or scaled features; faster adaptation than Autostep, NLMS, RLS, or other meta-gradient methods; or optimality after charging added computation.

### 6.3 What the experiment deliberately makes easy

The target is exactly linear and immediately known. Inputs are dense, independent, Gaussian, and equally scaled. Irrelevant coordinates are truly independent distractors. The relevant set is permanent. The drift process is stationary in distribution and changes one sign at a fixed 20-step interval. There is no observation censoring, delayed supervision, action selection, policy shift, capacity limit, semantic ambiguity, or safety constraint.

Those choices are appropriate for isolating the mechanism. They are inappropriate as direct evidence for Lucy.

## 7. Comparison with the required alternatives

### 7.1 Delta-Bar-Delta (DBD)

Jacobs' Delta-Bar-Delta uses each weight's current gradient and a smoothed history of earlier gradients to adjust its learning rate. Consistent signs increase the rate and reversals decrease it. The original method is designed for nonlinear networks and batch-by-batch presentation of a training set ([Jacobs 1988](https://web.cs.umass.edu/publication/docs/1987/UM-CS-1987-117.pdf)). Sutton identifies three practical differences (p. 173):

- IDBD works example by example without revisiting data;
- its trace decays when the corresponding feature is present, through \(x_i^2\), rather than through a separately chosen smoothing constant;
- it has one explicit meta-step parameter \(\theta\), whereas the DBD construction has three adaptation parameters.

DBD's heuristic ancestry explains the sign-correlation intuition; IDBD's contribution is the incremental sensitivity trace and meta-gradient derivation. **NOT RUN:** the 1992 paper does not directly compare IDBD against DBD on matched data, compute, or tuning budget. “Improves over” is architectural, not an empirical head-to-head result.

### 7.2 LMS and NLMS

LMS uses a fixed scalar \(\alpha\) and is the actual baseline in the paper. It is cheap and transparent but must compromise between fast adaptation on relevant drifting directions and low variance on irrelevant/noisy directions. IDBD's vector steps remove that compromise when the coordinate basis itself is useful.

Normalized LMS instead uses the current input norm to control the effective update, conventionally

\[
w_{t+1}=w_t+\frac{\mu}{\epsilon+\lVert x_t\rVert^2}\delta_t x_t.
\]

This directly reduces sensitivity to sample/input magnitude and gives a simple instantaneous overshoot control. It does not persistently learn that one feature is relevant and another is not; its normalization is generally shared across the vector. NLMS and IDBD therefore solve different parts of the problem: **normalization** versus **learned plasticity**. Autostep deliberately combines both ideas. See [Slock 1993](https://doi.org/10.1109/78.236504) for convergence comparison of LMS and NLMS.

**NOT RUN:** no NLMS arm appears in Sutton's experiment. Because the synthetic inputs are already independent and unit variance, the benchmark suppresses NLMS's principal advantage.

### 7.3 Autostep

Autostep is the most direct stronger descendant for the original linear setting. It retains IDBD's per-feature meta-gradient but adds:

1. a per-feature running maximum that normalizes \(\delta x_i h_i\), making the exponent increment dimensionless and bounded in magnitude; and
2. an aggregate effective-step normalization that scales \(\alpha\) whenever \(\sum_i\alpha_i x_i^2>1\), preventing single-sample overshoot in linear regression.

It remains \(O(n)\) in time and memory. Across two idealized and six robot sensor-prediction problems, the paper reports that one \(\mu\approx10^{-2}\) achieved near-best performance across problems, whereas IDBD's best meta-step shifted by orders of magnitude. However, “tuning-free” is overstated: Autostep still has \(\mu\), a time-scale parameter \(\tau\), and an initial step, and the authors explicitly say it remains unclear why \(10^{-2}\) works and whether it generalizes ([Mahmood et al. 2012](https://armahmood.github.io/files/MSDP-Autostep-ICASSP-2012.pdf), §§3-4).

For Lucy, plain IDBD should be the historical/mechanistic baseline; normalized IDBD/Autostep should be the serious linear challenger.

### 7.4 RMSProp and Adam

RMSProp maintains an exponential moving average of squared gradients and divides by its root. Adam adds a first-moment accumulator, bias correction, and a global learning-rate parameter ([Kingma & Ba 2014](https://arxiv.org/pdf/1412.6980)). Both provide per-parameter effective scaling and are practical for nonlinear networks.

Their control signal differs fundamentally from IDBD's:

- RMSProp/Adam ask, approximately, “how large or frequent has this coordinate's gradient been?” and normalize its magnitude.
- IDBD asks, approximately, “would a larger persistent step on this coordinate have reduced subsequent prediction error?” using signed update correlation.

Large gradients under faster target drift can cause RMSProp to **reduce** effective steps even when tracking requires larger steps. IDBD can increase them because the updates remain directionally consistent. Controlled continual-tracking experiments in Degris et al. report this difference and show IDBD outperforming Adam/RMSProp on their weight-flipping and rate-tracking generators ([Degris et al. 2024](https://arxiv.org/pdf/2401.17401), §§3-5).

The reverse caveat matters: Adam and RMSProp have extensive nonlinear optimization practice, while original IDBD does not. Adam's paper describes suitability for noisy, sparse gradients and nonstationary objectives, but that is not evidence for Lucy's sparse **outcomes**, causal credit, or safe online policy learning. **NOT RUN:** Sutton 1992 contains neither optimizer; any claim that original IDBD beats them is anachronistic.

### 7.5 Modern online hypergradient methods

Baydin et al.'s hypergradient descent adapts a global learning rate by differentiating the current loss through the preceding optimizer step. In the simplest SGD case, the update reduces to a dot product between successive gradients, making its family resemblance to DBD/IDBD explicit. It works with SGD, momentum, and Adam and adds only one stored gradient, but generally learns a scalar global rate rather than IDBD's persistent per-feature relevance structure ([Baydin et al. 2018](https://arxiv.org/pdf/1703.04782)).

Modern meta-gradient RL differentiates a later meta-objective through one or more inner learner updates to adapt return parameters such as discounting and bootstrapping. It is more general, supports nonlinear function approximators, and is far more expensive and objective-sensitive. Xu, van Hasselt, and Silver evaluate such an online method on 57 Atari games over 200 million frames; this is evidence for online meta-gradients under a specific dense game-learning regime, not for IDBD or Lucy's data regime ([Xu et al. 2018](https://proceedings.neurips.cc/paper_files/paper/2018/file/2715518c875999308842e3455eda2fe3-Paper.pdf)).

The most relevant negative result comes from nonstationary-environment analysis: without contextual information, meta-gradients do not consistently beat the baseline in highly nonstationary environments; contextualized meta-parameter functions adapt better ([Luketina et al. 2022](https://proceedings.mlr.press/v199/luketina22a.html)). That weakens the premise that update correlation alone will identify Lucy's regime changes. Lucy may need explicit typed context or regime state before a meta-gradient can be useful.

### 7.6 Summary comparison

| Method | Learns what? | Online? | Per-feature? | Scale/overshoot control | Nonlinear evidence | Closest Lucy use |
|---|---|---:|---:|---|---|---|
| LMS | Fixed user-chosen step | Yes | Usually no | None | Broad variants, but not adaptive | Mandatory simple baseline |
| NLMS | Input-normalized instantaneous step | Yes | Usually shared normalization | Stronger input-scale control | Extensions exist | Mandatory scale-robust baseline |
| DBD | Heuristic rate from smoothed gradient signs | Batch in Sutton's comparison | Yes | Separate tuned heuristics | Original nonlinear network setting | Historical comparator only |
| IDBD | Log step optimized from signed update trace | Yes | Yes | Trace clip only; no aggregate bound | **No, original paper linear only** | Mechanistic linear baseline |
| Autostep | Normalized IDBD plasticity | Yes | Yes | Per-coordinate meta normalization plus aggregate bound | Original evidence linear | Preferred future linear challenger |
| RMSProp | Inverse root second-moment scaling | Yes | Yes | Gradient-magnitude normalization | Extensive | Practical heuristic baseline |
| Adam | First/second moments plus bias correction | Yes | Yes | Gradient-magnitude normalization | Extensive | Practical nonlinear baseline |
| Hypergradient descent | Loss-gradient adjustment of optimizer hyperparameters | Yes | Often scalar, can generalize | Depends on base method | Yes | Broader optimizer research |
| Meta-gradient RL | Meta-objective through learning dynamics | Online in studied regimes | Parameterization-dependent | Requires bespoke safeguards | Yes | Premature P11+ research |

## 8. Boundary audit for Lucy's regime

### 8.1 Nonstationarity

**Supported narrowly:** IDBD can increase as well as decrease plasticity and tracks repeated sign changes better than a shared fixed step in the paper's generator.

**Unsupported:** changing relevant features, changing feature covariance or scale, abrupt latent contexts, recurring regimes separated by long gaps, adversarial drift, user preference revisions, and nonstationary label delay. The original trace persists while a feature is absent, so it has no explicit mechanism to forget a stale regime across wall-clock time.

**Lucy implication:** typed context and chronological regime stratification are prior requirements. IDBD cannot infer whether an update reversal means noise, overshoot, or a legitimate context switch.

### 8.2 Nonlinear representation learning

The paper says Jacobs' DBD was designed for nonlinear networks, but explicitly places an IDBD nonlinear extension beyond scope (p. 173). Schraudolph later derives stochastic meta-descent for general nonlinear loss and reports online neural-network experiments ([Schraudolph 1999](https://n.schraudolph.org/pubs/Schraudolph99b.pdf)). That is a separate algorithm with different sensitivity dynamics, not evidence that one can paste the linear \(h_i\) recurrence into a neural network.

Degris et al. still call practical step-size optimization in deep networks for continual learning an open problem in 2024 (§8). **Verdict:** nonlinear IDBD transfer is **REJECTED** on the authority of the 1992 paper and **DEFERRED** as a separate research program.

### 8.3 Bootstrapped prediction

Original IDBD has an external immediate target. A TD target contains the learner's own next-state estimate, creating a moving, biased target. TIDBD re-derives the meta-update using a TD semi-gradient and eligibility traces for linear value prediction. It reports gains on a tabular grid, a tile-coded Mountain Car prediction problem, and an offline real robot-gripper prediction dataset ([Kearney et al. 2018](https://arxiv.org/pdf/1804.03334), §§3-7).

But TIDBD also reports instability with accumulating traces at larger \(\lambda\) and \(\theta\), requires tuning of the meta-step, and states that control tasks remain future work (§8). It therefore supports **a bootstrapped linear prediction pilot**, not a general safe TD optimizer.

### 8.4 Off-policy learning and control

The original paper has no behavior policy, target policy, importance weighting, action values, or control. TIDBD's stated formal setup is a Markov reward process; its experiments evaluate predictions under fixed/equiprobable or recorded behavior and do not establish off-policy control. No correction is provided for the deadly interaction among bootstrapping, function approximation, and off-policy sampling.

**Verdict:** applying IDBD/TIDBD to Lucy's learned action-merit policy is **REJECTED** absent a separately derived, convergent off-policy base learner and matched policy-evaluation evidence. Step-size adaptation cannot repair unidentified counterfactuals or biased policy data.

### 8.5 Sparse features versus sparse outcomes

These are often conflated:

- IDBD can be computationally sparse when only a few features are active.
- The 1992 experiment does **not** have sparse supervision: every step has a complete target.
- TIDBD uses sparse tile-coded features in one experiment, but reward/prediction transitions remain dense in time.
- Lucy's difficult case is sparse, delayed, missing, and policy-dependent **outcomes**.

When labels are rare, \(\beta_i\) receives few meta-updates. When labels arrive late, the current \(x_i\) is not necessarily the decision-time feature deserving credit. When non-actions have no observed counterfactual, there is no unbiased error for the rejected action. IDBD offers no temporal attribution, propensity correction, censoring model, or causal identification.

**Verdict:** P9 attribution is a hard prerequisite. Updating on proxy outcomes before then would optimize metadata artifacts, not user utility.

### 8.6 Calibration and multi-objective outcomes

IDBD minimizes sample squared error. It does not produce a posterior, calibrated epistemic uncertainty, delay distribution, or action-conditioned outcome vector. A lower MSE can coexist with worse tail calibration or unsafe overconfidence. Per-feature step sizes also do not resolve conflicts between completion, latency, cost, correction, and safety outcomes.

**Lucy implication:** an IDBD arm must remain a prediction-head optimizer inside P10-A evaluation. It cannot replace Lucy's Bayesian uncertainty incumbent, feasibility masks, `NOOP`, or multi-outcome decision rules.

## 9. Contradictions, negative evidence, and replication debt

### 9.1 Internal tensions in the paper

1. **“Finds the optimal learning rates” versus special-case evidence.** The abstract states the stronger phrase; Experiment 2 says the general result may be difficult and verifies only one symmetric generator; the conclusion says the algorithm is not shown best or fastest.
2. **“Gradient descent” versus approximate, clipped dynamics.** The derivation drops cross-coordinate derivatives and adds a positive-part operator not produced by the differentiable meta-objective. The label is useful but should not be read as an exact convergence certificate.
3. **“One free parameter” versus practical choices.** Relative to DBD, IDBD has one explicit meta-step \(\theta\), but behavior still depends on initial \(\alpha_i=e^{\beta_i}\), optional \(\beta\) floors, optional per-step \(\Delta\beta\) caps, feature scaling, and preprocessing.
4. **Asymptotic initialization claim without an initialization study.** The text says initial \(\alpha_i=0.05\) does not affect asymptotic performance, but no sweep or convergence theorem is shown.
5. **Standard-error language on a time-correlated run.** The paper gives standard errors below 0.1 but describes one continuing run and does not document independent replications or serial-correlation adjustment.

### 9.2 Negative and not-run ledger

- **NEGATIVE:** both algorithms become unstable for larger displayed parameter settings (Fig. 3).
- **NEGATIVE:** the paper explicitly does not establish that IDBD is the best or fastest way to find step sizes (p. 175).
- **NOT RUN:** direct DBD comparison.
- **NOT RUN:** NLMS, RLS, Autostep, RMSProp, Adam, or modern hypergradient controls.
- **NOT RUN:** correlated, redundant, unequally scaled, or changing-scale features.
- **NOT RUN:** changing membership of the relevant-feature set.
- **NOT RUN:** label noise, missing labels, delayed labels, censored outcomes, or rare event targets.
- **NOT RUN:** nonlinear networks, classification, recurrent learning, or representation construction.
- **NOT RUN:** bootstrapped targets, off-policy evaluation, control, exploration, or action-conditioned counterfactuals.
- **NOT RUN:** calibration, proper scoring beyond squared error, tail risk, downstream decision utility, or `NOOP` comparison.
- **NOT RUN:** wall-clock latency, energy, storage growth, sparse implementation, or resource-matched comparison.
- **NOT RUN:** ablations for the positive trace clip, \(\beta\) lower bound, or \(\Delta\beta\) cap.
- **NOT RUN:** source code release, exact seeds, modern independent replication, or preregistered hyperparameter selection.

The old paper is not defective for omitting problems that were outside its question. The defect would be ours if we treated those omissions as positive evidence.

## 10. Lucy phase mapping

| Lucy phase | What transfers | Adoption boundary / falsifier | Disposition |
|---|---|---|---|
| **P6 - experience and measurement** | Record causal feature vectors, target availability time, target scale, update eligibility, and chronological prequential scores so a future plasticity test is possible. | Do not train. If production-path outcomes cannot be reconstructed without leakage, IDBD relevance is unidentifiable. | **ADOPT NOW** as instrumentation only |
| **P7 - typed graph state** | Give prediction features stable revisioned identities; track units, normalization, provenance, expiry, correction, and deletion. | A changed schema must not silently inherit old \(w,\beta,h\). Deleting a feature must delete all optimizer state. | **ADOPT NOW** as contract constraint |
| **P8 - deterministic baseline** | Include fixed-step LMS and NLMS/normalized SGD as cheap transparent baselines where linear prediction is meaningful. | IDBD does not get a weak shared-step straw man; tune all arms causally under equal budget. | **ADOPT NOW** for evaluation design |
| **P9 - attributable transitions** | Create explicit decision-time feature snapshots and attach outcomes only when attribution is valid; missing remains pending. | No update on mere temporal adjacency. If labels are too sparse/delayed for prequential learning, stop. | **HARD PREREQUISITE** |
| **P10-A - Bayesian graph incumbent** | Add IDBD and preferably Autostep as isolated linear-head optimizer baselines for typed next-delta/outcome prediction. | They must beat fixed LMS, NLMS, RMSProp/Adam, recency/frequency, and the Bayesian incumbent on held-out chronological calibration and total cost. No “world model” claim. | **USE AS BASELINE** |
| **P10-B/C - modules/router** | Per-feature \(\alpha_i\) may be logged as a plasticity diagnostic. | A small \(\alpha_i\) is not proof that a semantic feature/module is useless; correlated inputs and scale confound it. No module admission or retirement from IDBD alone. | **DEFER / REJECT as architecture evidence** |
| **P11-A - retrieval/action merit** | A normalized meta-step method could later optimize a supervised linear retrieval score if attributable labels are sufficiently dense. | No off-policy action learning, safe exploration, or policy update from this paper. Propensity-aware evaluation remains mandatory. | **PILOT LATER** for prediction only |
| **P11-B - localized updates** | Feature-wise plasticity is a simple localized-update baseline. | Must beat a matched single-model optimizer and show no stable-slice harm after scale and regime shifts. | **USE AS BASELINE**, not default |
| **P12 - planning** | None. | Step-size adaptation supplies neither an action-conditioned world model nor rollout calibration. | **REJECT as justification** |
| **P13 - governed improvement** | Learned optimizer state can be treated as a versioned challenger artifact with lineage and rollback. | No self-promotion, autonomous target choice, or canon mutation. | **ADOPT governance only; REJECT capability inference** |

### Adoption boundary

The maximum justified adoption is a **shadow, replay-only, normalized linear-prediction challenger** with immutable training lineage. It may update only when a P9 attribution record provides a valid target, must remain separate from canonical state, and must be compared against scale-normalized fixed-step and Bayesian baselines under identical chronological data and resource budgets.

Do not use raw \(\alpha_i\) as feature importance, delete or route modules from it, train the action policy with it, or let its predictions bypass calibration and feasibility masks. Plain IDBD should not be productionized before Autostep-style normalization or an equivalent aggregate effective-step guard is included as a comparator.

## 11. Cheapest decisive Lucy test

**Test: scale- and delay-stressed chronological shadow replay.** This is the cheapest test that addresses the actual transfer break. **Confidence: high.** It requires no live actions, provider spend, policy mutation, or nonlinear training.

### Preconditions

- P6/P9 can reconstruct a causal decision-time feature vector and a later attributable scalar outcome for at least one low-risk, reasonably frequent prediction target.
- The target's units and revisions are explicit.
- Missing outcomes remain missing; they are not imputed from future knowledge or from the action ultimately selected.

If those conditions do not exist, the experiment should not run. The current result is then **DEFER because supervision is unidentified**, not “IDBD failed.”

### Arms

Use the same chronological stream and the same linear feature representation for:

1. persistence/frequency or recency predictor;
2. fixed-step LMS with a causal tuning protocol;
3. NLMS;
4. RMSProp and Adam linear heads;
5. plain IDBD, retained as the historical baseline;
6. Autostep or equivalently normalized IDBD;
7. an oracle fixed per-feature rate selected only on a separate earlier development segment, as an upper-bound diagnostic rather than a deployable treatment.

All arms receive identical examples and outcome availability times. A delayed label updates the feature snapshot that generated the prediction, not the current context. There is no update when attribution is pending.

### Stress cells

Run every arm under the untouched stream and deterministic transformations that should not change semantics:

- feature rescaling by \(0.1\) and \(10\) with corresponding weight interpretation;
- target rescaling by \(0.1\) and \(10\);
- chronological regime blocks and recurring-context gaps;
- outcome thinning to the empirical label rate and to at least one sparser counterfactual rate;
- correlated/redundant feature duplicates;
- one feature-schema revision that resets or explicitly migrates optimizer state.

These are not synthetic substitutes for the real stream. They are invariance and failure tests on the same causal examples.

### Metrics

- prequential squared error and an appropriate proper score;
- calibration error and worst-slice calibration;
- adaptation regret after preregistered regime changes;
- error on stable and rare/high-consequence slices;
- divergence count, maximum effective step \(\sum_i\alpha_i x_i^2\), and frequency of guard activation;
- p50/p95 update latency, resident optimizer bytes, serialized-state growth, and replay time;
- sensitivity to initial \(\alpha\), \(\theta\), and permitted causal tuning budget.

Use block bootstrap intervals or repeated chronological blocks, not IID standard errors over adjacent steps.

### Decision rule

Authorize a later prediction-only pilot only if normalized IDBD:

1. beats the best simple fixed/normalized baseline by Lucy's preregistered minimum useful effect on untouched chronological data;
2. retains the gain after total compute and state cost are charged;
3. does not diverge or materially regress under any semantics-preserving scale cell;
4. improves adaptation after genuine regime change without harming stable or rare slices; and
5. improves calibration or at minimum does not degrade it.

If plain IDBD wins only after per-target retuning, classify the mechanism as scale-fragile and retain it only as a diagnostic baseline. If Autostep/normalized IDBD does not beat NLMS, RMSProp/Adam, or the Bayesian incumbent, reject feature-wise meta-plasticity for that target. If labels are too sparse for the meta-trace to adapt before the regime changes again, reject online weight adaptation and keep retrieval/periodic isolated updates.

This test does **not** authorize action learning. A separate off-policy evaluation and safety program would still be required.

## 12. Applicable prior, stated narrowly

**DEMONSTRATED prior:** a learner that must track some changing linear coordinates while ignoring independent distractors can benefit substantially from adapting plasticity per feature using the agreement between current and previous updates.

**INFERRED Lucy prior:** if P9 yields sufficiently dense, attributable, causally aligned outcomes, a normalized version of that mechanism may be a useful low-cost challenger for specific typed linear prediction heads. Its best role is to test whether Lucy needs heterogeneous plasticity at all.

**Not supported:** that raw experience supplies adequate labels; that step-size adaptation solves temporal or causal credit; that \(\alpha_i\) is semantic relevance; that linear results transfer to deep/recurrent models; that TIDBD is safe off-policy; that optimizer plasticity justifies modules, exploration, planning, or self-improvement.

## 13. Final assessment

The paper remains scientifically valuable because it isolates a clean mechanism and derives it from a useful question: can the learning process learn how plastic each feature should be from its own prior errors? The answer is yes in the studied linear tracker. The experiment is strong enough to justify a modern baseline and weak enough that any architectural extrapolation is indefensible.

For Lucy, the paper mostly validates the **ordering** already present in the roadmap. Experience capture and attribution must precede learning; a strong simple baseline must precede a challenger; observed and learned state must remain separate; scale, calibration, and resource gates must be preregistered; and failure returns the system to the simpler incumbent. It does not validate P11-P13 capability claims.

The right lesson is not “use IDBD.” It is: **test whether feature-wise plasticity earns its additional state under Lucy's actual causal stream, and expect plain IDBD to fail scale and delay stress unless normalized and contextually gated.**

## Terminal report

- **Exclusive output:** `reviews/11-incremental-delta-bar-delta.md`
- **Overall verdict:** `USE AS BASELINE`
- **Original-paper confidence:** high
- **Lucy linear-prediction transfer confidence:** moderate
- **Nonlinear / bootstrapped / off-policy / sparse-outcome transfer confidence:** low to unsupported
- **Demonstrated:** linear immediate-supervision tracking improvement; per-feature step separation; near-oracle rates on one special task; \(O(n)\) time/state scaling.
- **Inferred:** potential value as a normalized, shadow linear-head challenger after P9; sparse-active update implementation; stale-trace risk across rare-event gaps.
- **Proposed:** scale- and delay-stressed chronological replay with Autostep as the serious treatment.
- **Negative evidence preserved:** instability at large parameters; meta-step scale sensitivity; no theorem of best/fastest adaptation; TIDBD trace instability.
- **Not-run evidence preserved:** nonlinear, correlated/scaled features, missing/delayed outcomes, bootstrapped/off-policy control, calibration, decision utility, resource-matched modern baselines.
- **Phase authorization:** none. No Lucy roadmap, requirement, policy, canon, or implementation change is earned by this review.

## Primary references

1. Richard S. Sutton, [“Adapting Bias by Gradient Descent: An Incremental Version of Delta-Bar-Delta”](http://www.incompleteideas.net/papers/sutton-92a.pdf), AAAI 1992, pp. 171-176.
2. Robert A. Jacobs, [“Increased Rates of Convergence Through Learning Rate Adaptation”](https://web.cs.umass.edu/publication/docs/1987/UM-CS-1987-117.pdf), 1988.
3. Nicol N. Schraudolph, [“Local Gain Adaptation in Stochastic Gradient Descent”](https://n.schraudolph.org/pubs/Schraudolph99b.pdf), ICANN 1999.
4. Ashique Rupam Mahmood, Richard S. Sutton, Thomas Degris, and Patrick M. Pilarski, [“Tuning-Free Step-Size Adaptation”](https://armahmood.github.io/files/MSDP-Autostep-ICASSP-2012.pdf), ICASSP 2012.
5. Dirk T. M. Slock, [“On the Convergence Behavior of the LMS and the Normalized LMS Algorithms”](https://doi.org/10.1109/78.236504), IEEE Transactions on Signal Processing, 1993.
6. Diederik P. Kingma and Jimmy Ba, [“Adam: A Method for Stochastic Optimization”](https://arxiv.org/pdf/1412.6980), ICLR 2015.
7. Atilim Gunes Baydin et al., [“Online Learning Rate Adaptation with Hypergradient Descent”](https://arxiv.org/pdf/1703.04782), ICLR 2018.
8. Alex Kearney et al., [“TIDBD: Adapting Temporal-Difference Step-Sizes Through Stochastic Meta-Descent”](https://arxiv.org/pdf/1804.03334), 2018.
9. Zhongwen Xu, Hado van Hasselt, and David Silver, [“Meta-Gradient Reinforcement Learning”](https://proceedings.neurips.cc/paper_files/paper/2018/file/2715518c875999308842e3455eda2fe3-Paper.pdf), NeurIPS 2018.
10. Jelena Luketina et al., [“Meta-Gradients in Non-Stationary Environments”](https://proceedings.mlr.press/v199/luketina22a.html), CoLLAs 2022.
11. Thomas Degris, Alex Kearney, Maurits Bleeker, Veronica Chelu, and Richard S. Sutton, [“Step-Size Optimization for Continual Learning”](https://arxiv.org/pdf/2401.17401), 2024.
