---
schema_version: 1
goal_id: oak-priors-for-lucy
artifact_kind: source_review
owner: paper-06
source_id: 06
source_title: "Scalable Real-Time Recurrent Learning Using Columnar-Constructive Networks"
source_authors: "Khurram Javed, Haseeb Shah, Richard S. Sutton, Martha White"
source_year: 2023
reviewed_at: 2026-07-15
verdict: PILOT_LATER
confidence: high_on_reconstruction_moderate_on_lucy_transfer
---

# Columnar-Constructive Networks: exact-credit reconstruction and Lucy transfer audit

## Executive verdict

**Verdict: `PILOT LATER`, and only as a bounded recurrent-prediction challenger. Confidence: high on the paper reconstruction; moderate on transfer to Lucy.**

The paper makes a real and technically important trade: instead of approximating the gradient of a general dense recurrent network, it restricts the recurrent function class until forward-mode differentiation becomes cheap. A Columnar network makes every recurrent state coordinate an independent scalar recurrent cell. A Constructive network learns one new recurrent feature at a time and then freezes it. A Columnar-Constructive Network (CCN) learns several mutually independent scalar cells per stage, freezes them, and lets later stages consume earlier features. Within the parameters that remain plastic, its RTRL state Jacobians are exact rather than truncated or randomly compressed (Javed et al., pp. 3, 7-8, Figures 1-2, Equations 7-9).

That does **not** mean CCN recovers the exact gradient of a dense RNN at low cost. Cross-column recurrent paths are deleted, backward paths from later features to earlier ones do not exist, and old internal weights are removed from the optimization problem by freezing. Nor does “exact gradient” mean exact optimization of the paper's reported return-error objective: the experiments use bootstrapped TD(λ), so exactness concerns the recurrent prediction Jacobian used by the update, not an unbiased full gradient of Equation 1 (pp. 4-5, 18-19, Equations 1-6, Algorithm 1). The correct summary is **exact credit over a restricted and progressively frozen computation graph**.

The empirical result is promising but narrow. Under analytical per-step operation budgets, tiny CCNs outperform tuned truncated BPTT on trace patterning and on most of a 16×16 Atari fixed-policy value-prediction suite. The paper does not run dense exact RTRL, UORO, NoBackTrack, Diagonal-RTRL, or SnAp on its benchmarks; does not test control, action-conditioned modeling, task discovery, sparse delayed outcomes, or nonstationary user behavior; and does not empirically train anything remotely near the “billions of parameters” discussed in the conclusion. CCN's frozen-feature weakness, sensitivity to the stage schedule, divergence without normalization on some games, and unknown function class are acknowledged by the authors (pp. 14-17, 19-22, Figures 8-14).

For Lucy, the paper supports a **future test**, not an architecture decision. A CCN may be worth evaluating after P9 on one dense-enough, prequential typed-outcome stream, against Lucy's P10-A Bayesian incumbent and compute-matched recurrent baselines. It cannot replace P7 typed canonical state, justify DR-17 semantic modules, select actions, solve causal outcome attribution, or support P11-P13 learning and self-improvement claims.

## Evidence labels

- **DEMONSTRATED** — measured or mechanically verified in the paper, within the stated experiment.
- **INFERRED** — reconstructed consequence or Lucy transfer judgment; not directly established by the paper.
- **PROPOSED** — author future direction or reviewer recommendation not tested in the paper.
- **NOT RUN** — a comparison or condition material to interpretation that the paper did not evaluate.

No experiment or source code was executed for this review.

## 1. Problem and formal setup

The learner sees an online stream $x_t\in\mathbb{R}^n$, emits a scalar prediction $y_t$, and is evaluated against the discounted future sum of a cumulant $c_t$, where $c$ is a fixed coordinate of the observation. Equation 1 defines mean squared return error over a trailing window $[T-k,T]$. The prediction is scored at the time it was made, not recomputed later with final weights. Setting the cumulant to reward gives fixed-policy evaluation; setting γ=0 gives online supervised recurrent prediction (p. 4, Equation 1).

This is a prequential formulation: each point is predicted before it is used for learning. The authors argue that a conventional held-out example set is unnecessary in this streaming evaluation regime (p. 4). That argument is valid for estimating the learner's within-stream prequential performance, but it does not remove the need to hold out tasks, games, time regimes, or users when selecting architectures and hyperparameters. The paper tunes methods on the same benchmark families it reports.

The recurrent predictor is

\[
h_t=f(h_{t-1},x_t,\theta),\qquad y_t=w_t^\top h_t.
\]

The difficult object is the state-to-parameter Jacobian \(\partial h_t/\partial\theta\). RTRL carries this Jacobian forward using

\[
\frac{\partial h_t}{\partial\theta}
=\frac{\partial h_t}{\partial g_t}\frac{\partial g_t}{\partial\theta}
+\frac{\partial h_t}{\partial h_{t-1}}\frac{\partial h_{t-1}}{\partial\theta},
\]

whereas BPTT expands the same chain backward through stored activations. For a dense RNN with hidden width \(|h|\) and parameter count \(|\theta|\), the paper gives RTRL cost as \(O(|h|^2|\theta|)\) operations and \(O(|h||\theta|)\) memory. Since a dense recurrent matrix makes \(|\theta|\sim |h|^2\), this is commonly described as quartic compute and cubic memory in hidden width. Full BPTT is given as \(O(|\theta|t)\) compute and memory for sequence length \(t\); for \(t<|h|^2\), it is cheaper than dense RTRL (pp. 5-6, Equations 2-6).

The paper's governing setting is stronger than “online data.” It assumes:

1. a continuous, fine-grained stream;
2. one update opportunity per time step;
3. a fixed per-step compute and memory envelope;
4. an under-parameterized learner relative to its environment; and
5. a differentiable recurrent state whose prediction error supplies useful learning credit (pp. 2, 4, §2.1).

Lucy satisfies the resource-bounded motivation but not yet the remaining assumptions. Its evidence is sparse, typed, asynchronous, permission-constrained, frequently missing outcomes, and mediated by retrieval and tools rather than a uniform sensor clock.

## 2. Architecture reconstruction

### 2.1 Columnar networks

For hidden coordinate $k$, a Columnar network imposes

\[
h_{t,k}=f_k(h_{t-1,k},x_t,\theta_k),
\]

with disjoint parameter sets \(\theta_i\cap\theta_j=\varnothing\) for \(i\ne j\). Each column sees the external input and its own scalar recurrent state, but no other recurrent feature. Therefore \(\partial h_{t,j}/\partial\theta_k=0\) whenever \(j\ne k\). RTRL needs only the vector \(\partial h_{t,k}/\partial\theta_k\) for each scalar cell, so compute and storage sum to \(O(\sum_k|\theta_k|)=O(|\theta|)\) (p. 7, Equations 7-9; Figure 1 left).

The implementation uses one-hidden-unit LSTM cells. Independence is architectural, not an approximation made after building a dense network. Columnar networks retain arbitrarily long temporal credit inside each cell, but cannot construct a recurrent feature from other recurrent features. Their output layer can combine columns, but this is not equivalent to hierarchical recurrent composition (pp. 2-3, 7).

### 2.2 Constructive networks

A Constructive network introduces one recurrent feature per stage. In stage 1, $h_1$ learns from the observation. Its incoming and recurrent weights are then frozen. Stage 2 learns $h_2$ from the observation plus $h_1$; stage 3 learns $h_3$ from the observation plus $h_1,h_2$, and so on. Later features can depend on earlier ones, but earlier features never depend on later ones. The output weights of old features remain plastic even after their internal weights freeze (pp. 7-8, Figure 1 right).

Only one newly introduced scalar recurrent unit is internally plastic at a time, so its forward-mode traces remain cheap. The added hyperparameter `steps-per-stage` determines when a feature is frozen. This construction resembles recurrent cascade-correlation, except the new unit is trained by prediction-error gradient on an online stream rather than by batch error-correlation maximization (p. 8, §3.2).

### 2.3 Columnar-Constructive networks

CCN combines the two constraints. Each stage learns $u$ independent scalar LSTM columns in parallel (`features-per-stage = u`). Those cells may consume the external input and all frozen features from earlier stages, but not one another. At the stage boundary, their internal weights freeze and a new independent block is added. Across stages, the graph is hierarchically feed-forward; through time, each scalar column is recurrent (pp. 6, 8, Figure 2).

The resulting dependency pattern is best understood as a block lower-triangular recurrent architecture:

```text
stage 1:  x --> {h1, h2}             mutually independent, then frozen
stage 2:  x,h1,h2 --> {h3, h4}       mutually independent, then frozen
stage 3:  x,h1,...,h4 --> {...}       and so on
output:   all h_i --> y               output weights remain learnable
```

This gives hierarchy without ever jointly training the full recurrent hierarchy. It also means that a later loss cannot revise an early representation that proved inadequate.

### 2.4 Online feature normalization

Because later cells receive progressively more inputs, feature scales differ. The paper maintains exponential running mean and variance estimates and normalizes each feature by

\[
\hat h_{t,j}=\frac{h_{t,j}-\mu_{t,j}}{\max(\epsilon,\sigma_{t,j})},
\]

using β=0.99999 and a tuned variance floor ε (pp. 8-9, Equation 10). **DEMONSTRATED:** normalization materially improves trace-patterning accuracy and stability; on Atari, the no-normalization arm performs worse and diverges on some games that are then excluded from Figure 13 (pp. 19-20, Figures 12-13). **INFERRED:** the extremely long running-statistics timescale and hard floor become additional adaptation and stability risks under abrupt Lucy regime changes.

## 3. What “exact gradient” does and does not mean

The paper's central phrase is defensible only with four qualifications.

| Credit path | CCN treatment | Interpretation |
|---|---|---|
| Through time within a currently plastic scalar LSTM column | Preserved recursively | Exact RTRL Jacobian for that column. |
| Between columns in the same stage | Structurally absent | No approximation error because the function class forbids the path. |
| From a later stage into earlier frozen internal weights | Forward dependency exists, reverse update is disabled | Earlier weights are outside the current optimization variables; missed joint credit is paid as restricted capacity/plasticity. |
| From all features into output weights | Preserved and continually updated | Exact ordinary output-weight credit. |

Appendix B derives two forward traces per LSTM parameter, for the hidden and cell state, and the authors compare their C++ derivatives with full untruncated PyTorch BPTT on random trajectories, reporting exact agreement (pp. 23-32, Equations 11-37; Appendix A.5, pp. 20-21). This is a useful implementation check.

However:

- **It is not the dense-RNN gradient.** CCN changes the hypothesis class before differentiating it.
- **It is not joint end-of-life credit.** Once a feature freezes, later evidence cannot change its internal weights.
- **It is not automatically the full gradient of Equation 1.** Experiments use the semi-gradient TD(λ) update $\delta=c+\gamma y'-y$, $z\leftarrow\lambda\gamma z+\nabla v_\theta(x)$ rather than differentiating the realized Monte Carlo return loss through all subsequent parameter changes (pp. 18-19, Algorithm 1).
- **It is not an exact-gradient claim for proposed slow updates to frozen features.** The authors say such gradients should remain “mostly accurate” if old features move slowly; they do not derive or test that variant (p. 16).

The paper therefore exchanges **estimator error** for **model and optimization restriction**. UORO/NoBackTrack preserve a general recurrent graph but use an unbiased noisy Jacobian estimate; T-BPTT preserves the dense graph but deterministically removes credit beyond its window; CCN preserves exact forward sensitivity only over the paths and weights it permits.

## 4. Complexity and scalability audit

Appendix A.7 makes the compute comparison explicit. Let $h$ be total hidden features, $x$ input width, $k$ T-BPTT truncation length, and $u$ CCN features learned per stage. The paper estimates:

| Method | Estimated per-step operations | Scaling interpretation |
|---|---:|---|
| Dense LSTM + T-BPTT | \((k+1)(4h^2+4hx+4h)\) | Forward plus a length-$k$ backward window. |
| Columnar RTRL | \(h(4x+8)+6h(4x+8)\) | Forward plus traces for all scalar columns; linear in columnar parameter count. |
| CCN | \(h(2h+4x+4)+6u(2h+4x+4)\) | All frozen/plastic features run forward; traces only for the active $u$ columns. |
| Constructive | CCN expression with $u=1$ | Lowest update overhead, slowest feature acquisition. |

These are analytical operation counts, not wall-clock, cache, memory-bandwidth, energy, or tail-latency measurements. The factor six for CCN gradient work is described as a conservative estimate, and the authors say empirical counts were close, but they do not report the measured comparison (pp. 21-22).

Two headline qualifications follow:

1. **Linear in parameters is not linear in hidden width.** CCN's hierarchical triangular connections give the forward term an $O(h^2+hx)$ component. That can still be linear in its own parameter count, but it is quadratic in the number of features.
2. **“Billions of parameters” is an asymptotic proposal, not a demonstrated scale result.** The reported networks are tiny: trace-patterning CCN has 16 features, and the Atari schedule implies only a handful of stages. No billion-parameter model, accelerator implementation, long-running memory audit, or deployment comparison is reported (pp. 10, 13, 16, 18).

The paper's more defensible systems claim is that with fixed $u$, online update overhead can remain on the same order as forward deployment cost because old parameters require no gradient traces. This saving is inseparable from freezing them.

## 5. Relation to alternatives

| Method | Recurrent function class | Credit estimate | Principal cost / failure mode | Tested head-to-head here? |
|---|---|---|---|---|
| Full BPTT | General differentiable recurrence | Exact for the unrolled sequence | Stores activations and requires sequential backward work proportional to sequence length. | No; only truncated BPTT is run. |
| Exact RTRL | General differentiable recurrence | Exact online forward Jacobian | Dense Jacobian is quartic compute/cubic memory in hidden width. | No. |
| T-BPTT | General dense recurrence | Biased by truncation | Cannot reliably assign credit beyond $k$; capacity and credit window compete under a fixed budget. | **Yes; the sole main external baseline.** |
| Diagonal-RTRL / SnAp-1 | General graph with sparse/diagonal influence approximation | Biased | Assumes feature-to-feature sensitivities are mostly absent; SnAp-(k>1) reduces bias at higher cost. | No. |
| NoBackTrack | General dynamical system, exploiting structure/sparsity | Unbiased stochastic low-rank Jacobian estimate | Gradient noise; practical behavior depends on variance control and step size. | No. |
| UORO | General recurrent computational graph | Unbiased stochastic rank-one-style estimate | High variance can require small steps; retains noisy rather than exact credit. | No. |
| Columnar / Constructive / CCN | Restricted recurrence and/or frozen parameter set | Exact for the allowed plastic graph | Reduced function class, frozen-feature staleness, stage-schedule sensitivity. | Columnar/Constructive/CCN are mutually compared. |

The paper's introduction accurately distinguishes deterministic truncation bias, sparse-Jacobian bias, and UORO noise (pp. 2-3). NoBackTrack is not named, but UORO is its general-graph modification. The NoBackTrack primary paper states that it maintains a stochastic unbiased low-rank estimate of the RTRL Jacobian and scales linearly with parameter count; UORO similarly emphasizes unbiased online estimates for general recurrent graphs ([Ollivier, Tallec, & Charpiat 2015](https://arxiv.org/abs/1507.07680); [Tallec & Ollivier 2018](https://arxiv.org/abs/1702.05043)).

The empirical scope is much narrower than the positioning: **UORO, NoBackTrack, Diagonal-RTRL, and SnAp were not run.** Thus the experiments demonstrate superiority to selected compute-matched T-BPTT configurations, not superiority to scalable online recurrent-learning methods as a class.

## 6. Experimental evidence

### 6.1 Trace patterning

The synthetic stream contains a six-bit conditional stimulus (exactly three active bits, giving 20 patterns), a scalar unconditional stimulus, and five random distractor features. Ten stimulus patterns are followed by US=1 after a uniformly random 24-36-step inter-stimulus interval; ten are not. The next trial begins 80-120 steps after the US. The learner predicts discounted future US with γ=0.90 and TD(λ) with λ=0.99 (pp. 9-10, Figure 3).

All methods use LSTM recurrence. The per-step budget is approximately 4,000 counted arithmetic operations, training lasts 10 million steps, and curves report trailing 100,000-step squared return error. Step size, normalization floor, stage schedule, features per stage, and T-BPTT truncation are tuned per method. Five seeds select hyperparameters; the selected configuration is then reported over 100 seeds (pp. 10, 18, Table 1).

**DEMONSTRATED:**

- CCN attains the lowest reported error; Columnar also beats the selected T-BPTT arm; Constructive roughly matches it (p. 11, Figure 4).
- Under the operation budget, T-BPTT performs poorly when a larger network forces $k\ll 36$. Its best allocation is a four-feature network with $k=15$, still shorter than the maximum dependency (pp. 11-12, Figure 5).
- With ten hidden units and extra compute, T-BPTT improves monotonically with truncation length; at $k=15$ it nearly matches CCN while using about seven times the estimated per-step compute (p. 13, Figure 6).

The result supports the paper's resource-allocation thesis: under a tight arithmetic budget, exact long temporal credit in a restricted network can beat a denser network trained through a short window.

### 6.2 Atari fixed-policy value prediction

Pretrained Chainer-RL Rainbow-DQN policies generate 50 million interactions per game. Rewards are clipped to (-1,+1), observations are downscaled to 16×16, and the learner receives 256 pixels plus an 18-way one-hot action and previous reward, for 275 inputs. The benchmark removes frame stacking to increase partial observability. The text says the pretrained policies use action repeat/frame skipping and then says the prediction setup does not employ frame skipping; the precise relationship between collection cadence and learner cadence is under-specified (pp. 12-14, Figure 7).

Each learner is allocated approximately 50,000 counted operations per step, uses γ=0.98 and λ=0.99, trains for 30 million steps, and is scored on the last 500,000. Hyperparameters are selected by average performance over the game suite rather than per game. Errors are normalized per game by T-BPTT's error, and results use 20 seeds (pp. 13-14, 18).

**DEMONSTRATED:**

- CCN has lower normalized return-prediction error than T-BPTT on most plotted games, with more than fivefold lower error in some; its worst relative result, Breakout, is about 20% worse (p. 14, Figure 8).
- Columnar and Constructive also improve the average normalized score over T-BPTT; CCN is best among the four (p. 15, Figure 9).
- CCN is qualitatively much better on Pong and Freeway; T-BPTT is slightly better on CrazyClimber and Krull; both struggle on BeamRider (pp. 15-16, Figure 10).
- Increasing either T-BPTT hidden width at fixed $k=8$ or truncation at fixed width eight improves its average result, confirming that capacity and credit horizon both bind (pp. 16-17, Figure 11).

This is fixed-policy scalar value prediction from an offline-collected stream. It is not action-conditioned transition modeling, policy learning, exploration, control, or a learned decision system.

### 6.3 Sensitivity and negative evidence

- Online normalization is essential; removing it worsens trace results and causes divergence on some Atari games. Figure 13 excludes those divergent games rather than assigning them a finite failure score (pp. 19-20, Figures 12-13).
- More features per stage improves trace performance monotonically over the tested 1-6 range at fixed step size. Stage duration is non-monotonic: short stages learn quickly early but 0.5 million steps per stage harms asymptotic performance, plausibly because features freeze too soon (pp. 19, 21, Figure 14).
- Most features in Constructive/CCN are frozen as training proceeds. The authors propose slow updates or prune-and-replace, but run neither (p. 16).
- The learnable function class is not characterized. Prior results show related recurrent cascade-correlation networks cannot learn some finite-state automata; whether LSTM CCNs share those limits is open (pp. 16-17).

## 7. Rigor and replication audit

### Strengths

- Prequential online scoring measures learning during the stream, not only final weights.
- Resource allocation is made explicit; T-BPTT is swept across multiple width/window allocations rather than represented by one default.
- Five tuning seeds are separated from 100 trace and 20 Atari reporting seeds.
- The paper reports sensitivity to truncation, stage width, stage duration, and normalization.
- Derived gradients are checked against untruncated PyTorch BPTT.
- The official JMLR page links a public C++ repository and the Atari dataset. The repository exposes experiment configs and requires C++11, MariaDB/MySQL, and OpenCV.

### Replication concerns

1. **The main comparison is too narrow.** Only T-BPTT is an external experimental baseline; approximate online RTRL methods central to the motivation are absent.
2. **Operation matching is modeled, not deployment-measured.** Add, multiply, divide, and subtract each count as one operation. Memory traffic, vectorization, cache locality, compiler effects, and p95 latency are not included (pp. 10, 13, 21-22).
3. **Architecture selection is not task-held-out.** Hyperparameters are chosen on the reported benchmark families. Prequential example scoring does not protect against benchmark-suite overfitting.
4. **A configuration inconsistency blocks exact reconstruction.** Section 4.1 says trace Columnar, Constructive, and CCN have 10, 5, and 16 features. Appendix Table 1 lists five Columnar features, while one million steps per Constructive stage over ten million steps does not transparently yield the stated five-feature total (pp. 10, 18). The paper or code must resolve which configuration generated Figure 4.
5. **Atari cadence is ambiguous.** The collection policies are described as using action repeat/frame skipping, followed by a claim that frame skipping is not employed for the prediction benchmark (pp. 12-13).
6. **Ablation failures are censored.** Games on which no-normalization CCN diverges are excluded from Figure 13 (p. 20 caption), weakening quantitative comparison of stability.
7. **No numerical result table or hypothesis test is supplied.** Most claims rely on plots with standard errors; exact per-game effects and paired uncertainty are not recoverable from the PDF.
8. **No independent reproduction was found or run.** The public repository improves auditability but is not itself replication evidence.

The authors report that trace runs take about one CPU-minute, Atari runs about two CPU-hours, each uses under 2 GB RAM, and sweeps used roughly 1,000 cluster CPUs (pp. 20-21). Those figures describe reproducibility cost, not production efficiency.

## 8. Assumptions and failure modes

| Assumption / failure mode | Paper evidence | Lucy consequence |
|---|---|---|
| Dense, ordered events support one update per step | Both benchmarks provide millions of uniform transitions. | Lucy cannot infer usefulness from this until P9 measures label density and delay. |
| A scalar cumulant is meaningful | US or clipped reward supplies every target. | Lucy has multi-objective outcomes, costs, permissions, and missing feedback; scalarization would erase essential constraints. |
| Fixed-policy prediction is the intended task | Atari evaluates pretrained policies. | No evidence transfers directly to action merit, exploration, or counterfactual planning. |
| Early features remain useful | Constructive hierarchy freezes them. | Personal routines, tools, and preferences drift; stale early features can poison every downstream stage. |
| Ordered hierarchy is discoverable by a fixed stage clock | Stage duration is tuned and sensitive. | Lucy needs evidence-triggered admission/retirement, not a blind event-count schedule. |
| Opaque recurrent state is acceptable | Accuracy is the primary state criterion. | It cannot replace provenance-bearing P7 canonical state or silently become observed evidence. |
| Arithmetic count predicts operational cost | Benchmarks use approximate FLOP-like budgets. | Lucy must charge resident bytes, archival growth, model calls, p50/p95 latency, rollback, and governance overhead. |

Nearest competing explanations for the reported advantage are: a favorable match between trace-patterning hierarchy and CCN's staged bias; under-tuned or capacity-starved T-BPTT under the selected operation model; normalization rather than exact credit as a substantial source of stability; and fixed-policy value regularities that do not require a general recurrent state constructor. The paper's ablations reduce but do not eliminate these explanations.

## 9. Lucy applicability

### Phase mapping

| Lucy phase | Warranted implication | Boundary | Disposition |
|---|---|---|---|
| **P6 — experience and measurement** | Preserve chronological prequential evaluation and compare methods under a fixed per-event resource envelope. | Use measured latency, bytes, CPU, and reliability, not analytical arithmetic counts alone. | **ADOPT NOW** as evaluation discipline. |
| **P7 — typed graph state** | Recurrent state is a possible derived feature, not canonical evidence. | It must be versioned, provenance-linked, deletable, and kept separate from observed state. | **REJECT** as a replacement for typed state. |
| **P8 — deterministic baseline** | A recurrent learner must beat a strong nonlearned/recency baseline and explicit `NOOP` decision layer. | The paper has no action feasibility, permissions, or `NOOP`. | **USE AS BASELINE discipline**, not architecture. |
| **P9 — attributable transitions** | Estimate event cadence, target delay, missingness, recurrence, and drift before recurrent training. | If targets are sparse or attribution remains pending, the CCN learning problem is unidentified. | **ADOPT NOW** measurement only. |
| **P10-A — Bayesian graph incumbent** | Add a small recurrent challenger only for a target where history measurably improves prequential prediction. | It must beat frequency/recency, Bayesian, feed-forward, and compute-matched recurrent controls on calibration and utility. | **PILOT LATER**. |
| **P10-B/C — module bank/router** | Columnar and CCN arms can serve as structural baselines for factorization. | Scalar LSTM columns are not Lucy semantic modules; hierarchy is fixed by birth order, not typed contracts or routing. Include sham partitions and a monolith. | **USE AS BASELINE**, not support for DR-17. |
| **P11 — learned retrieval/action merit** | None directly beyond possible recurrent features. | Fixed-policy scalar prediction does not establish action credit, safe exploration, propensities, or decision improvement. | **DEFER**. |
| **P12 — planning** | None. | CCN is a state/value predictor, not an action-conditioned world model or rollout planner. | **REJECT** as justification. |
| **P13 — governed improvement** | Freezing demonstrates one conservative plasticity boundary. | No admission, retirement, rollback, deletion propagation, human approval, or self-promotion mechanism is tested. | **REJECT** as justification. |

### Adoption boundary

The only warranted architectural pilot is a **derived recurrent prediction head** behind Lucy's existing archive, typed-state, and policy boundaries. It may read a versioned event sequence and emit a calibrated prediction plus uncertainty. It may not write canonical state, choose or execute actions, reinterpret missing outcomes, create modules, promote itself, or bypass the Bayesian incumbent. Frozen CCN features must remain derived artifacts with lineage and deletion propagation.

Do not call CCN evidence for Lucy's optional DR-17 modules. CCN columns are scalar differentiable recurrent units whose independence exists to simplify a Jacobian. Lucy modules are proposed typed predictive components with routing, storage, replay, and governance costs. The shared word “modular” is an analogy, not a mechanism transfer.

## 10. Cheapest decisive Lucy test

**Test: one replay-only prequential recurrent-head tournament after P9. Confidence that this is the cheapest decisive test: high.**

Choose one narrow target only if P9 shows sufficiently frequent, historically timestamped labels and a measurable history dependence—for example, one next typed-delta class or one bounded delayed-outcome component. Do not begin with aggregate user utility, actions, or live exploration.

1. Freeze a chronological replay and reveal each label only at its historical availability time. Keep pending/missing labels missing. Use a training prefix, temporal validation block, and final untouched time block; include at least one natural or synthetic regime shift.
2. Give every treatment the same typed input view and measured p95 update/inference budget. Treatments: frequency/recency, P10-A Bayesian incumbent, feed-forward model without recurrence, dense LSTM T-BPTT at several windows, Columnar, Constructive, CCN, and—if a trustworthy implementation is available—a NoBackTrack/UORO or SnAp arm. Run tiny full RTRL as a gradient oracle where computationally feasible.
3. Add ablations: shuffled event order, sham columns with matched parameter count, no normalization, fixed versus adaptive stage boundary, frozen-feature reset after shift, and equal-capacity versus equal-cost comparisons.
4. Score proper prequential loss, calibration/coverage, adaptation samples after shift, stable-slice retention, missing-label behavior, prediction-to-decision utility in shadow action-versus-`NOOP` replay, resident bytes, archive/trace growth, and p50/p95 latency.
5. Preregister promotion as improvement over the best simple/Bayesian and recurrent baseline on both proper score and calibration, survival of the temporal holdout and regime shift, no material regression on rare permission/safety slices, and a positive cost-adjusted shadow-decision effect.

**Falsifier:** reject CCN for Lucy if history shuffling does not remove its advantage; if a feed-forward, recency, Bayesian, or T-BPTT arm matches it under measured cost; if frozen features fail after drift; if improvement requires labels earlier than Lucy actually receives them; or if prediction lift does not improve the downstream shadow decision. A positive result promotes only this derived prediction head—not P10 generally, DR-17, online action learning, or planning.

## 11. Final judgment

### Is Lucy's direction valid in light of this paper?

**Yes. Confidence: high.** Lucy's ordering is more cautious than the paper's target regime: archive and measurement first, typed state second, attribution before learning, a simple calibrated world-model incumbent before recurrent challengers, and governance before promotion. CCN reinforces the value of chronological evaluation and equal-resource comparison, but supplies no reason to reorder P6-P10.

### Is Lucy's approach wrong?

**No, but a likely category error must be blocked.** A personal-agent event graph is not a dense sensor stream, and typed predictive modules are not scalar LSTM columns. Treating CCN as proof for general continual intelligence, DR-17 modularity, or autonomous online learning would be wrong. Treating it as a later recurrent state-construction baseline is scientifically reasonable.

### What should be learned?

1. Compare learning algorithms under the same measured deployment resource envelope, including the capacity each algorithm can afford.
2. State explicitly whether an “exact” method is exact for the same function class and objective as its comparator.
3. Add frozen-feature and temporal-order ablations to any future recurrent challenger.
4. Require a simple nonrecurrent incumbent: history may not add enough information in Lucy's sparse regime to justify recurrent credit machinery.

No phase advance, learner implementation, or roadmap mutation is justified by this review.

## 12. Evidence audit and terminal report

### Primary sources consulted

1. Javed, Shah, Sutton, and White, [*Scalable Real-Time Recurrent Learning Using Columnar-Constructive Networks*](https://www.jmlr.org/papers/volume24/23-0367/23-0367.pdf), *Journal of Machine Learning Research* 24(256), 1-34, 2023. Local PDF and extracted text reviewed in full; architecture and result pages were also visually rendered.
2. [Official JMLR landing page](https://www.jmlr.org/papers/v24/23-0367.html), including its linked [official implementation repository](https://github.com/kjaved0/columnar-constructive-networks). Repository metadata/README only; code was not downloaded or executed.
3. Ollivier, Tallec, and Charpiat, [*Training recurrent networks online without backtracking*](https://arxiv.org/abs/1507.07680), 2015, for the NoBackTrack unbiased stochastic-Jacobian comparison.
4. Tallec and Ollivier, [*Unbiased Online Recurrent Optimization*](https://arxiv.org/abs/1702.05043), ICLR 2018, for UORO's relation to NoBackTrack and general recurrent graphs.
5. `project-direction.md`, `00-charter.md`, and `assignments/06-columnar-constructive-rtrl.md` for the Lucy plan, review contract, and falsifier.

The local PDF SHA-256 is `e5d8e1644f5e123a0882c39df22b129b4786a88f6aff8013c149f801de42cfbc`, matching `evidence/source-sha256.txt`.

### Negative and not-run evidence preserved

- No dense exact RTRL, full BPTT, UORO, NoBackTrack, Diagonal-RTRL, or SnAp benchmark was run in the paper.
- No control, exploration, action-conditioned transition model, learned policy, multi-objective outcome, sparse delayed-label, user, or nonstationary task was tested.
- No billion-parameter CCN or deployment-scale learner was built.
- T-BPTT is better on CrazyClimber and Krull; CCN is about 20% worse on Breakout; both struggle on BeamRider.
- Some no-normalization Atari runs diverged and were excluded from the ablation plot.
- Slow updates to frozen features, prune-and-replace, adaptive freezing, and the CCN function-class analysis are future work.
- The trace architecture counts conflict between §4.1 and Appendix Table 1.
- This review did not execute the official code, download the dataset, rerun experiments, recompute plots/statistics, train a model, or run a Lucy replay.

### Terminal report

- **Status:** `COMPLETE`
- **Exclusive output:** `reviews/06-columnar-constructive-rtrl.md`
- **Paper-level verdict:** `PILOT LATER`
- **Strongest demonstrated result:** exact forward recurrent credit in a restricted staged architecture can outperform tuned T-BPTT under the paper's analytical per-step budgets on two fixed-policy prediction benchmarks.
- **Strongest limitation:** the result trades estimator error for restricted connectivity and frozen features, and was not compared experimentally with the approximate RTRL family it discusses.
- **Lucy applicability:** evaluation discipline now; one derived recurrent prediction-head tournament after P9; no canonical-state, action-learning, planning, modularity, or self-improvement claim.
- **Lucy files modified:** none.
- **Other research files modified:** none.
- **Fetched code executed / packages installed / training run:** none.
