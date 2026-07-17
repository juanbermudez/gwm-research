---
schema_version: 1
goal_id: oak-priors-for-lucy
artifact_kind: source_review
owner: paper-02
source_id: 02
source_title: "The OaK Architecture: A Vision of SuperIntelligence from Experience"
source_author: "Richard S. Sutton"
source_year: 2025
reviewed_at: 2026-07-15
verdict: PILOT_LATER
confidence: moderate
---

# The OaK Architecture: architecture reconstruction and Lucy transfer audit

## Bottom line

**Verdict: `PILOT LATER`, not `ADOPT NOW`. Confidence: moderate.**

OaK is an ambitious, internally coherent research program for continual model-based reinforcement learning. It is **not an implemented architecture with end-to-end evidence**, and the source under review is **not a paper**: the Oak Lab page contains only metadata and an embedded 61-minute RLC 2025 talk. Sutton’s more precise written specification is the earlier *Alberta Plan*, especially its base-agent description and Steps 8–11. The empirical foundation consists of separately tested pieces, not a tested whole.

The useful core is the FC-STOMP loop:

`Feature Construction → reward-respecting SubTask → learned Option → option Model → Planning`

All five stages are intended to run continually at runtime, with utility feedback deciding which features, subtasks, options, and models survive. The architecture adds state abstraction (constructed features), temporal abstraction (options), direct multi-step prediction (option models), and per-weight meta-learned step sizes to a conventional perception/policy/value/model agent.

That vision does **not** currently justify transplanting continual RL into Lucy. The strongest option evidence uses small episodic gridworlds, hand-chosen hallway features, dense step-level interaction, an explicit scalar reward, broad exploratory coverage, and mostly sequential rather than simultaneous STOMP stages. Lucy instead has sparse semantically mediated events, delayed or absent outcomes, user permission masks, non-repeatable contexts, and severe causal-attribution problems. The transfer-critical contracts—outcome definition, option initiation, interruption, permissions, missing feedback, model calibration, off-policy support, and rollback—are absent from OaK.

OaK does support Lucy’s **ordering**, not its later capability claims: build the archive and typed state first; benchmark a strong action-versus-`NOOP` incumbent; learn calibrated action-conditioned models before policies; and permit temporal abstractions only after they improve prediction or decision quality under matched compute and governance costs. The cheapest decisive test is a replay-only semi-Markov option-model challenger after P9 supplies attributable transitions. Until then, exact OaK adoption is premature.

## 1. Source identity and evidential status

### Primary source reviewed

- [Oak Lab source page](https://oaklab.ai/posts/the-oak-architecture): title, author, year, and an embedded video; no article body, methods, equations, experiments, or reference list.
- [Official RLC 2025 talk](https://www.youtube.com/watch?v=gEbbGyNkR2U): the actual 2025 OaK presentation. Useful anchors are the design goals at [03:35](https://www.youtube.com/watch?v=gEbbGyNkR2U&t=215s), base architecture at [27:01](https://www.youtube.com/watch?v=gEbbGyNkR2U&t=1621s), eight parallel processes at [30:34](https://www.youtube.com/watch?v=gEbbGyNkR2U&t=1834s), feature-based subproblems at [38:04](https://www.youtube.com/watch?v=gEbbGyNkR2U&t=2284s), the STOMP learning processes at [42:47](https://www.youtube.com/watch?v=gEbbGyNkR2U&t=2567s), planning with option models at [47:51](https://www.youtube.com/watch?v=gEbbGyNkR2U&t=2871s), and continual feature generation/curation at [52:34](https://www.youtube.com/watch?v=gEbbGyNkR2U&t=3154s).

### Decisive primary supporting work

1. Sutton, Bowling, and Pilarski, [*The Alberta Plan for AI Research*](https://arxiv.org/pdf/2208.11173), especially pp. 1–5 and 9–11. This is the most precise written OaK specification.
2. Sutton et al., [*Reward-Respecting Subtasks for Model-Based Reinforcement Learning*](http://www.incompleteideas.net/papers/RRS-aij.pdf), especially §§2–8 and Appendix B. This supplies the formal subtask/option/model/planning mechanism and the closest empirical evidence.
3. Javed et al., [*Scalable Real-Time Recurrent Learning Using Columnar-Constructive Networks*](https://www.jmlr.org/papers/volume24/23-0367/23-0367.pdf), especially §§4–6. This is component evidence for online state construction, not for OaK control or planning.
4. Degris et al., [*Step-size Optimization for Continual Learning*](https://arxiv.org/pdf/2401.17401), especially §§3–5 and §8. This audits the per-parameter step-size claim and its limits.
5. Sutton, [*Adapting Bias by Gradient Descent: An Incremental Version of Delta-Bar-Delta*](http://www.incompleteideas.net/papers/sutton-92a.pdf), pp. 1–6. This is the original linear IDBD evidence.
6. Javed and Sutton, [*The Big World Hypothesis and its Ramifications for Artificial Intelligence*](https://oaklab.ai/posts/the-big-world-hypothesis), used only for the resource-bounded motivation and its stated temporal-coherence assumption.

### Evidence labels used below

- **Implemented mechanism:** an algorithm or experiment actually run in cited work.
- **Demonstrated result:** a measured result from that implementation, within its test domain.
- **Author proposal:** a component or claim described as a future architecture without end-to-end evidence.
- **Reviewer inference:** my transfer or falsification judgment for Lucy.

The distinction matters: most of what makes OaK an architecture rather than a collection of algorithms remains an **author proposal**.

## 2. Problem formulation and design commitments

### 2.1 Agent–environment setting

The Alberta Plan defines a long-lived agent receiving observations and a scalar reward and emitting actions on a fine, uniform time scale. The observation is explicitly partial; experience is the observation/action/reward stream; learning is to be grounded in that stream rather than privileged environment state or curated training data. The agent is computationally bounded and seeks to maximize reward online (pp. 1–3).

The three core design goals in the talk are:

1. **Domain-general:** no world-specific knowledge in the initial architecture.
2. **Experiential:** intelligence grows from runtime experience rather than a privileged training phase.
3. **Open-ended:** state and time abstractions can grow in sophistication, limited by computational resources.

These goals are normative constraints, not empirical findings. The Big World argument supplies the motivation: if the agent is much smaller than its environment, all of its values, policies, state summaries, and models remain approximate and must track changing relevance. Importantly, the Big World essay itself says this is a choice of problem class, not a universal fact, and says tracking depends on **temporal coherence**.

### 2.2 Objective

For the main episodic task used by the STOMP paper, a policy \(\pi\) maximizes expected discounted reward:

\[
v^\pi(s)=\mathbb{E}_\pi\!\left[\sum_{j=1}^{L}\gamma^{j-1}R_j\mid S_0=s\right].
\]

The Alberta Plan’s target is more often a **continuing, average-reward** setting, but the published reward-respecting-option experiments are episodic and discounted. That mismatch is material: the demonstrated mechanism has not crossed even the authors’ intended continuing-control boundary, much less Lucy’s sparse delayed-outcome regime.

### 2.3 Temporal uniformity and online/offline boundary

The architecture’s distinctive training boundary is **no boundary**: perception, policy/value learning, model learning, planning, representation construction, subtask construction, and meta-learning are intended to operate on every time step. Foreground perception, action selection, value update, and recent-event learning must meet the environment’s cadence; planning proceeds asynchronously in the background without blocking action (*Alberta Plan*, pp. 2, 4–5).

This is an **author proposal** at architecture scale. The main STOMP experiments do not implement that regime. They learn options, then models, then plan; §8 explicitly calls simultaneous operation future work. The experiments also sample states for approximate value iteration, use random behavior for off-policy learning, and evaluate in closed gridworlds. Therefore:

- **Claim supported:** the individual learning problems can be expressed online/off-policy in the studied finite setting.
- **Claim not supported:** a full OaK system can keep every component learning stably, safely, and usefully in parallel over a long deployment.

## 3. Precise architecture

### 3.1 Base agent: four foreground/background components

The base agent has four learned components (*Alberta Plan*, pp. 4–5):

| Component | Input and output | Learning role | Runtime role |
|---|---|---|---|
| **Perception / state construction** | history and current observation → feature vector \(x_t\) | learns a compact, generally non-Markov summary of experience | foreground; every step |
| **Reactive policies** | \(x_t\) → primitive action, and later action/option choice | main policy maximizes reward; auxiliary policies solve subtasks | foreground for the primary policy |
| **Value functions** | \(x_t\), policy/subtask → expected return | critic for main policy and each subtask/option | foreground evaluation and learning |
| **Transition model** | \(x_t\), action or option → cumulative reward and terminal-state features | learns action and option consequences | background planning substrate |

The central information flow is:

```mermaid
flowchart LR
  E["Environment"] -->|"observation, reward"| P["Perception / state features"]
  P -->|"x_t"| RP["Reactive policy + options"]
  RP -->|"primitive action"| E
  P --> VF["Main and subtask value functions"]
  VF -->|"TD / policy-learning signal"| RP
  P --> TM["Action and option transition models"]
  TM --> PL["Asynchronous planning"]
  PL -->|"value and policy updates"| VF
  PL -->|"search-control / utility evidence"| U["Metadata, ranking, curation"]
  U --> P
```

**Observed state is not the environment’s state.** It is a feature vector constructed from the observation history. That is compatible with Lucy’s “observed is not predicted” invariant only if imagined terminal features and planned transitions remain separate from canonical evidence. OaK itself does not specify such a storage/provenance boundary.

### 3.2 Options and knowledge

OaK means **Options and Knowledge**.

An option is a temporally extended way of behaving, represented in the reviewed sources as a policy and stopping rule, \(o=(\pi_o,\beta_o)\). Primitive actions are one-step options. “Knowledge” is the model of what happens if the option is followed until it stops.

For each option \(o\), the ideal model contains:

- \(r(s,o)\): expected cumulative discounted reward during the option;
- \(p(s'\mid s,o)\): discounted probability mass over the state at option termination.

With feature approximation, the studied expectation model predicts a reward scalar \(\hat r(x,o)\) and expected discounted terminal feature vector \(\hat n(x,o)\). Approximate planning uses:

\[
\hat v(x,w) \leftarrow \max_{o\in O(x)}
\left[\hat r(x,o)+\hat v(\hat n(x,o),w)\right].
\]

This is a direct multi-step model: it predicts the option’s aggregate consequence rather than recursively applying a one-step model for every primitive action. Its appeal is lower planning depth and potentially less compounding error. But it introduces a different error surface: the model is policy-, initiation-, termination-, and coverage-dependent, and any change to the option invalidates or shifts its model.

### 3.3 Reward-respecting subtasks

A generalized value function (GVF) subtask is defined by:

- cumulant \(c\), the per-step signal accumulated;
- stopping value \(z\), received when the option stops;
- policy \(\pi\) and stopping function \(\beta\), which together are the learned solution.

For a **reward-respecting** subtask, the cumulant is the original reward, not an unrelated intrinsic signal. For feature-attainment subtask \(i\), the stopping value uses the current approximate main-task value but replaces feature \(i\)’s current weight with an optimistic “bonus weight”:

\[
z^i(s)=w^\top x(s)-w_i x_i(s)+\bar w_i x_i(s).
\]

The learned option is therefore encouraged to collect real task reward while stopping where feature \(x_i\) is high. This is narrower and safer than “maximize an interesting feature regardless of cost,” but it does **not** solve reward misspecification. It respects whatever scalar reward was supplied.

### 3.4 FC-STOMP progression

The architecture’s abstraction engine is:

1. **Feature Construction (FC):** propose new nonlinear/recurrent state features from existing features and history.
2. **SubTask (S):** select a high-ranked feature and define a reward-respecting attainment subtask for it.
3. **Option (O):** learn a policy and stopping rule that solve the subtask, generally off-policy.
4. **Model (M):** learn expected cumulative reward and terminal-feature consequences of following that option.
5. **Planning (P):** add the option model to the planner’s action/option set and update main policy/value estimates.

Later-stage utility flows backward: if an option model is never selected or never improves planning, delete it and its option/subtask; if features are not useful to value learning, model learning, or planning, demote and replace them. The *Alberta Plan* calls STOMP Step 10 and adds this continual utility feedback to create OaK in Step 11 (pp. 9–11).

### 3.5 Eight concurrent runtime processes

The talk’s full outline comprises eight processes intended to run in parallel:

1. learn the main reward-maximizing policy and value function;
2. generate new state features;
3. rank features by utility;
4. create subtasks for highly ranked features;
5. learn option policies, stopping rules, and subtask value functions;
6. learn models for primitive actions and options;
7. plan with those models;
8. maintain utility metadata and curate all elements.

Only parts 1, 5, 6, and 7 have recognizable algorithmic instantiations in the cited work, and even those have not been validated together under continual non-linear learning. Feature generation, comparable cross-component utility, safe deletion, dependency repair, and stable end-to-end concurrency are unresolved.

### 3.6 Per-weight meta-learned step sizes

OaK proposes a distinct step size for every learned weight, adjusted by online meta-gradient/cross-validation rather than a fixed global learning rate. The motivation is sensible: frequently changing features should adapt quickly; stable or irrelevant ones should update slowly.

The evidence boundary is sharp:

- Original IDBD found relevant versus irrelevant inputs and near-optimal learning rates on small linear incremental tracking tasks; reported squared-error reduction was about 60%, at roughly 3× LMS memory and computation (Sutton 1992, conclusion).
- The 2024 study shows IDBD outperforming classic SGD, RMSProp, and Adam on simple weight-flipping and one-dimensional noisy-tracking regression, with matched asymptotic complexity (§§3–4).
- The same paper reports that IDBD’s best meta-step-size shifts by **five orders of magnitude** when target scale changes, and says practical step-size optimization in deep neural networks remains open (§5, §8).

Therefore “each weight has a meta-learned step size” is an architecture aspiration with useful linear precedents, not a solved stability mechanism for OaK.

### 3.7 Option keyboard

Step 11 of the *Alberta Plan* proposes an “option keyboard”: a real-valued vector names either a blend of component options or a compound subtask whose terminal value combines several feature targets (pp. 10–11). This would allow chords of temporal abstractions.

This is **pure proposal**. The reviewed evidence supplies no general composition law, feasibility preservation, interference analysis, model-identifiability result, or experiment for keyboard chords. Lucy should not treat it as evidence for DR-17 composition.

## 4. What has actually been demonstrated

### 4.1 Reward-respecting STOMP components

The 2023 paper is the closest empirical precursor. Its strongest results are:

- In a two-room gridworld, planning with an accurately learned reward-respecting hallway option reached good value estimates faster than primitive actions alone or a shortest-path hallway option (Fig. 1; Appendix B repeats with Monte Carlo policy-value estimates).
- The option value/policy and option models were learned off-policy; the option-learning curve is averaged over 100 runs (Fig. 2), while larger stochastic experiments and appendix curves generally use 30 runs.
- In a stochastic four-room gridworld, reward-respecting hallway options improved early planning more than shortest-path options, eigenoptions, or tested option-critic options (Fig. 8).
- However, the **actions-only planner ultimately slightly surpassed all option methods on the paper’s estimated-value proxy**; the authors state that this may be insignificant and note maximization bias. Their Monte Carlo appendix provides a less biased but noisier view.

The most important negative evidence is in §8:

- STOMP stages were run **sequentially**, not simultaneously.
- State features were one-hot; general linear features, eligibility traces in this setting, and deep nonlinear approximation were not exercised.
- Feedback from planning to feature construction, the mechanism that would make STOMP into OaK, remained future work.
- The paper calls feature-attainment subtasks “arguably both the most novel and the most unproved” of its ideas.

### 4.2 Continual state construction

Columnar-Constructive Networks (CCNs) constrain recurrent connectivity so exact RTRL scales linearly with parameter count, then build hierarchical recurrent features in stages. Under a fixed per-step compute budget:

- CCNs beat the best tuned truncated-BPTT configuration on the trace-patterning benchmark; an equal-size T-BPTT model needed about 7× more per-step computation to approach CCN performance (Figs. 4–6).
- On 49 Atari policy-evaluation tasks using 30 million steps and 20 seeds per game, CCNs had lower prediction error on most games; in some, over 5× lower, while the worst reported relative result was about 20% worse than T-BPTT (Figs. 8–10).
- The task was **prediction under pretrained fixed policies**, not action learning, option learning, world-model learning, or end-to-end OaK.
- Most previously learned features freeze. The authors name slow updates or prune-and-replace as future remedies (§6).

This supports a possible online representation challenger, not the claim that open-ended feature construction and continual curation are solved.

### 4.3 Evidence matrix

| OaK claim | Status | Best evidence | What the evidence does not show |
|---|---|---|---|
| continual policy/value learning | partial mechanism | established TD/actor-critic lineage; Alberta Plan Steps 3–6 | stable deep control over long nonstationary deployment |
| continual state construction | component result | CCN prediction experiments | task-relevant feature invention under changing policy/reward |
| per-weight step-size meta-learning | component result | IDBD linear tracking | robust deep, recurrent, off-policy, coupled OaK updates |
| feature ranking | proposal | Step 1 relevance weights; Step 2 generate-and-test program | common utility measure across prediction, control, model, and planning |
| feature-derived reward-respecting subtask | implemented in toy domains | two-/four-room gridworlds | discovery without hand-picked bottleneck features |
| off-policy option learning | implemented in tabular/linear setting | reward-respecting subtask experiments | safe coverage under sparse logged behavior |
| option model learning | implemented in toy domains | learned expectation models | calibrated multi-step models under option drift and partial observability |
| planning with option models | implemented in toy domains | approximate value iteration | reliable advantage over strong action-only baseline at scale |
| all stages in parallel | proposal | none | concurrency, nonstationary targets, or stability |
| utility-driven deletion/replacement | proposal | none | dependency cleanup, regressions, or safety |
| option-keyboard composition | proposal | none | sound compositional semantics |
| superintelligence from OaK | vision | no direct evidence | necessity, sufficiency, scaling, safety, or comparative superiority |

## 5. Evidence audit, counterarguments, and nearest competing explanations

### 5.1 No end-to-end OaK baseline

There is no reported OaK implementation, benchmark suite, ablation, matched-compute comparison, or longitudinal deployment. Consequently, there is no evidence that the proposed loop is more capable than:

- a single recurrent predictive model plus model-predictive control;
- a flat action-conditioned model with search;
- a large sequence model with learned latent state and in-context adaptation;
- a fixed library of hand-authored macros;
- Lucy’s proposed hierarchical Bayesian graph model and deterministic `NOOP` baseline.

The architecture may be a productive decomposition while being an inefficient implementation. That competing explanation remains live.

### 5.2 Hand-selected features explain much of the option result

The gridworld experiments do not discover their critical features. Researchers choose hallway one-hot features that are already known bottlenecks. Thus, the result tests “given a useful bottleneck feature, can reward-respecting option construction accelerate early planning?” It does not test OaK’s hardest claim: autonomous discovery and ranking of useful features.

A simpler explanation for the planning gain is that the option injects a good long-range backup chosen with privileged topology. A sham-feature and randomly terminated macro baseline is required before attributing the gain to the reward-respecting FC-STOMP principle.

### 5.3 Early planning speed is not final decision quality

The paper emphasizes planning-update efficiency. Yet the action-only baseline eventually slightly exceeds all option variants on the estimated start-state value in the stochastic four-room experiment, and the estimate can exceed the true optimum because of maximization bias. The Monte Carlo appendix helps, but no downstream wall-clock, regret, energy, or safety result establishes net benefit after the cost of learning and maintaining options and models.

For Lucy, total cost must include option detection, eligibility, interruption handling, model storage, replay, routing, provenance, and governance—not just look-ahead operations.

### 5.4 Stable option models are an assumption, not a result

The reward-respecting paper explicitly presumes option models are relatively accurate and stable while value estimates still need planning (§5). In full OaK, however, option policies, stopping functions, state features, and model parameters all change continually. This makes model targets nonstationary at multiple levels. No cited stability argument bounds the resulting error or ensures planning converges faster than the target moves.

### 5.5 Off-policy learning requires support

OaK wants many subtask policies learned from one behavior stream. The experiments obtain broad coverage from random behavior in small finite grids. Lucy cannot safely randomize high-impact actions and may rarely observe counterfactual alternatives. Without logged propensities and overlap, off-policy value/model estimates can be unidentified. OaK does not supply a solution for sparse permission-constrained support.

### 5.6 Reward reduction is a major mismatch

The architecture assumes a distinguished scalar reward can express ultimate purpose, while auxiliary tasks preserve that reward. Lucy’s outcomes are multidimensional and partially ordered: task success, user correction, preference, latency, monetary cost, reversibility, privacy, interruption burden, and permission compliance. Scalarization is itself a policy decision and can change over time.

Reward-respecting subtasks constrain behavior only relative to the supplied reward. They do not preserve hard feasibility masks, legal/permission constraints, or unmodeled user preferences. Lucy’s explicit policy mask must remain lexically prior to learned option merit.

### 5.7 Structure-versus-meta-learning tension

OaK invokes the Bitter Lesson while prescribing substantial built-in structure: four base components, GVFs, feature-attainment subtasks, options, expectation models, asynchronous value iteration, per-weight meta-learning, and a utility/deletion loop. This is not fatal—domain-general inductive bias is unavoidable—but it weakens the rhetorical claim that the system contains only scalable learning methods. The right empirical question is whether this particular structure beats a less structured matched baseline, not whether it is philosophically domain-general.

## 6. Assumptions and failure conditions

| Assumption | OaK dependence | Lucy compatibility | Consequence if false |
|---|---|---|---|
| frequent, ordered interaction steps | every component updates continually | low-to-moderate; many Lucy outcomes are sparse/asynchronous | meta-gradients and TD traces become noisy or stale |
| scalar, sufficiently observed reward | defines main task and reward-respecting subtasks | low | learned options optimize a proxy or nothing measurable |
| temporal coherence | justifies tracking and local resource allocation | unknown; must be measured by task family | discard/relearn churn can dominate |
| repeated state/action abstractions | needed to estimate values and option models | moderate only after P7/P9 canonicalization | insufficient support for calibration |
| exploratory coverage | required by off-policy subtask/model learning | low for consequential actions | unidentified counterfactuals and extrapolation |
| option termination is observable and meaningful | defines model target and temporal abstraction | possible for workflow milestones, not generic turns | ambiguous duration and terminal state |
| option policy changes slowly relative to model learning | used by planning | not established | stale models corrupt planning |
| constructed features preserve decision-relevant state | supports GVFs and models | unproven | aliasing and hidden-confounder error |
| planning compute fits the interaction budget | continual background planning | plausible only with strict budgets | resource use harms product latency/reliability |
| deleting a low-utility element is locally safe | curation enables open-ended growth | low without dependency/lineage registry | silent regressions and non-reproducibility |

## 7. Replication concerns

1. **Primary OaK artifact:** there is no archival paper, code, formal pseudocode, evaluation protocol, or versioned specification for the 2025 talk. The source page embeds a video only.
2. **Transcription:** YouTube auto-captions were visible to indexed transcript services but the signed caption endpoint returned an empty response during this review. Architecture claims were cross-checked against the official talk’s chapter times and the primary *Alberta Plan*, not inferred from a third-party summary alone.
3. **STOMP code/data:** the 2023 paper says no dataset was used and does not provide a canonical end-to-end reproduction package in the artifact reviewed. The option-critic comparison uses a reimplementation from a software suite; poor coverage is later identified as a likely reason for its weak performance.
4. **Feature selection leakage:** hallway features encode useful topology by construction. No autonomous feature-discovery replication is possible from the reported experiment because that step was not run.
5. **Metric sensitivity:** early estimated values are biased and may exceed the true optimum; Monte Carlo returns are noisier. A reproduction should preregister both predictive and realized-return metrics.
6. **Hyperparameter and compute matching:** bonus weight, step size, training duration, planning update selection, and behavior distribution affect results. End-to-end compute and storage costs were not matched.
7. **CCN generalization:** the strongest representation result is fixed-policy prediction on downsampled Atari, not continual control. Most features freeze; no OaK feedback loop is evaluated.
8. **IDBD scale:** linear-task success does not establish stability for deep coupled networks. The reported five-order sensitivity of the meta-step-size is a direct replication risk.
9. **No long-horizon stress:** none of the component evidence tests months-long drift, deletion/relearning cycles, delayed outcomes, policy changes, or adversarial feedback.

## 8. Lucy phase mapping

### P6 — Experience and measurement foundation

**Recommendation: `ADOPT NOW` only as measurement discipline. Confidence: high.**

OaK strengthens the reason to capture ordered observation/action/outcome traces, action propensities, model/policy versions, and compute spent on learning and planning. It does not change P6’s immediate gate: production-path usefulness and overhead must be measured before any learning architecture. Add no OaK learner in P6.

### P7 — Portable memory and typed graph state

**Recommendation: `ADOPT NOW` as an interface requirement, not an algorithm. Confidence: high.**

Define features/state deltas so an eventual learner can distinguish observed, inferred, and imagined values; retain provenance, expiry, correction, and deletion. OaK’s feature vectors do not supply these semantic contracts. Lucy’s typed state is a necessary adaptation, not a deviation to remove.

### P8 — Deterministic context/action baseline

**Recommendation: `ADOPT NOW`; make it stronger. Confidence: high.**

OaK’s component evidence is vulnerable to weak baselines. Lucy should retain explicit `NOOP`, ask, retrieve, defer, and execute alternatives and log rejected/feasible actions. Any later option model must beat primitive-action and fixed-macro baselines under equal data, compute, latency, and storage.

### P9 — Consolidation and attributable transitions

**Recommendation: `ADOPT NOW` as a prerequisite. Confidence: high.**

Do not create reward-respecting subtasks until delayed outcomes and attribution are reconstructable. Missing feedback must remain pending. A reward synthesized from mere task continuation or user silence would make “reward-respecting” meaningless.

### P10-A — Calibrated graph world model

**Recommendation: keep Lucy’s Bayesian incumbent; use OaK as a later challenger. Confidence: high.**

OaK supports learning action-conditioned consequence models and separating prediction from decision. It does not support replacing Lucy’s cheap hierarchical Bayesian model with deep continual RL. Add duration/cumulative-cost/terminal-delta targets so the incumbent can later be compared to semi-Markov option models.

### P10-B / P10-C — Fixed module bank and sparse router

**Recommendation: `USE AS BASELINE`, not evidence for DR-17. Confidence: high.**

An option is a policy-plus-stopping-rule; it is not the same thing as a local predictive module. FC-STOMP therefore does not validate modular predictors or sparse routing. If DR-17 reaches this rung, include feature-attainment options as one temporal-abstraction baseline and sham partitions/options as controls.

### P11-A / P11-B — Learned merit and localized updates

**Recommendation: `DEFER`. Confidence: high.**

Per-weight step-size optimization is scientifically relevant to localized adaptation but not production-ready at Lucy’s scale. First test a low-dimensional linear/GLM predictor with normalized meta-descent against fixed, recency-tuned, and Bayesian updates. No deep online policy update should be authorized from this source.

### P12-A — Bounded counterfactual planning

**Recommendation: `PILOT LATER`. Confidence: moderate.**

Option models are directly relevant here because they predict macro-transitions and may reduce compounding error. Start only after one-step action-versus-`NOOP` calibration passes. Preserve masks at every imagined step, model interruption explicitly, and require realized utility—not backup speed alone.

### P12-B / P12-C — Composition and one extra pass

**Recommendation: `REJECT` the option-keyboard prior for now. Confidence: high.**

The option keyboard has no validating evidence. It must not be used to justify typed one-pass composition or recursive planning. Lucy’s existing rule—one bounded extra pass only after a frozen failure family—is stricter and should remain.

### P13-A / P13-B — Governed improvement and lifecycle

**Recommendation: preserve Lucy’s governance; constrain OaK curation inside it. Confidence: high.**

OaK proposes automatic utility-driven replacement. Lucy must treat generation, ranking, retirement, and deletion as challenger operations with immutable lineage, dependency checks, canaries, rollback, and human approval. No learned utility score may modify canon or policy directly.

## 9. Adoption boundary

Lucy may borrow OaK only within the following boundary:

### In scope now

- Log the data needed to evaluate action and later option models.
- Keep prediction separate from decision and imagined state separate from evidence.
- Treat macro-actions as semi-Markov objects with initiation, policy/version, stopping, interruption, duration, cumulative cost/reward vector, terminal delta, uncertainty, and provenance.
- Require explicit matched baselines and total-cost accounting.
- Preserve feature/model/option lineage so utility and deletion can be audited.

### Out of scope until prior gates pass

- continual online weight updates in the production agent;
- autonomous feature generation or deletion;
- learned reward scalarization;
- off-policy option learning from low-support logs;
- option-keyboard composition;
- self-generated subtasks that can invoke external actions;
- any “superintelligence,” “open-ended,” or “self-improving” capability claim.

### Hard promotion gates

An OaK-derived challenger should advance only if it:

1. uses P9-attributable transitions with measured support and missingness;
2. reports temporal held-out calibration for duration, terminal delta, outcome, and cost;
3. beats primitive-action, deterministic `NOOP`, fixed-macro, and one-step-model baselines under matched compute/data;
4. improves realized decision utility or regret, not merely estimated backup speed;
5. survives feature-shuffle, sham-option, no-option, and no-planning ablations;
6. respects policy masks and interruption in every run;
7. shows no unacceptable regression on low-frequency task families;
8. can be disabled and rolled back without changing canonical evidence.

## 10. Cheapest decisive Lucy test

**Test: replay-only semi-Markov option-model ablation. Do not run before P9 data exists.**

### Dataset

Select two repetitive, low-risk Lucy workflow families with:

- at least dozens of comparable completed episodes each;
- explicit primitive decisions including `NOOP`/ask/defer where applicable;
- reconstructable before/after typed state;
- delayed outcomes and costs attached by P9;
- no external exploration required.

### Challenger construction

Using only the training prefix:

1. nominate 1–3 **manual** candidate terminal features per family (manual selection isolates temporal abstraction from feature discovery);
2. define each option’s initiation, primitive-action policy, termination, interruption, and version;
3. estimate a semi-Markov model predicting duration, cumulative outcome/cost vector, and terminal typed-state delta;
4. let a one-step bounded planner compare primitive actions, `NOOP`, fixed macros, and learned option models.

### Baselines and falsifiers

- **B0:** existing deterministic P8 action-versus-`NOOP` policy.
- **B1:** P10-A one-step Bayesian action model with the same features.
- **B2:** fixed macros with empirical average outcomes but no state-conditioned option model.
- **Sham:** options with shuffled terminal features or matched random durations.
- **Ablations:** no-option, no-planning, and equal-number-of-backups.

Use blocked temporal splits and equalize training events, inference latency, planning backups, and storage budget. Score predictive calibration, negative log score/Brier score as appropriate, realized utility/regret, abstention quality, policy violations, and p50/p95 latency.

### Decision rule

The OaK prior transfers only if the option-model challenger improves both held-out calibration **and** realized decision utility over B0/B1, survives the sham and fixed-macro controls, and does so without policy violations or material tail-latency/resource regressions. If it improves only backup speed, only a single task family, or only under hand-picked hindsight features, reject the transfer and retain the simpler incumbent.

This test is decisive because it isolates OaK’s distinctive claim—useful direct multi-step models of temporally extended behavior—without prematurely testing unsolved feature discovery, meta-step sizes, autonomous curation, or production exploration.

## 11. Final validity judgment

### Is Lucy’s direction valid?

**Yes, conditionally. Confidence: high.** Lucy’s staged P6→P13 plan is better disciplined than OaK as presented because it demands a trusted archive, typed state, explicit `NOOP`, calibration, matched baselines, governance, and rollback before granting learning or planning claims. OaK reinforces the value of continual prediction and temporal abstraction but does not warrant skipping those gates.

### Is Lucy’s approach wrong?

**No.** The main risk is over-reading architectural analogy as evidence. A personal agent is not a dense sensorimotor gridworld. Lucy should reject OaK’s scalar-reward and broad-exploration assumptions unless its own data demonstrates they hold. It should also resist identifying options with DR-17 modules or option keyboards with compositional reasoning.

### What should change?

Only three roadmap-level refinements are justified by this review:

1. Specify future world-model records so they can represent **semi-Markov** consequences: cumulative outcome/cost, duration, terminal delta, interruption, and option version.
2. Add **fixed macro** and **sham option** baselines to any later temporal-abstraction gate.
3. Require utility/curation metadata to include total maintenance cost and dependency lineage; a model’s occasional selection in planning is not enough to keep it.

No phase advancement, online learner, or OaK-specific implementation is justified now.

## 12. Terminal report

- **Exclusive output written:** `reviews/02-oak-architecture.md`
- **Lucy files modified:** none
- **Other research files modified:** none
- **Fetched code executed / packages installed / training run:** none
- **Primary local source reopened:** `sources/html/02-oak-architecture.html` and `sources/text/02-oak-architecture.txt`; both contain only page shell/metadata plus the YouTube embed, not a paper or transcript.
- **Local source integrity:** SHA-256 `9a52898c76b82521769743f063155a2a1e54a36845794942cfecc0b836ed8ee6` for `sources/html/02-oak-architecture.html`, as recorded in `evidence/source-sha256.txt`.
- **Decisive primary evidence reopened:** *The Alberta Plan* pp. 1–11; *Reward-Respecting Subtasks* §§2–8 and Appendices B–C; CCN §§4–6; step-size optimization §§3–5 and §8; IDBD conclusion; Big World hypothesis/temporal-coherence discussion.
- **Inaccessible evidence:** complete official YouTube caption export. The video and chapter structure were accessible; the caption-track URL was discoverable, but its timed-text response was empty. No claim depends solely on an unverified transcript.
- **Not run:** OaK code (none supplied), STOMP reproduction, CCN reproduction, IDBD reproduction, Lucy replay test, live provider/runtime checks, model training, statistical recomputation, or external-action experiments.

## References

- Sutton, R. S. (2025). [*The OaK Architecture: A Vision of SuperIntelligence from Experience*](https://www.youtube.com/watch?v=gEbbGyNkR2U). RLC 2025 invited talk.
- Sutton, R. S., Bowling, M., & Pilarski, P. M. (2023). [*The Alberta Plan for AI Research*](https://arxiv.org/abs/2208.11173).
- Sutton, R. S., Machado, M. C., Holland, G. Z., et al. (2023). [*Reward-Respecting Subtasks for Model-Based Reinforcement Learning*](https://doi.org/10.1016/j.artint.2023.104001). *Artificial Intelligence*, 324, 104001.
- Javed, K., Shah, H., Sutton, R. S., & White, M. (2023). [*Scalable Real-Time Recurrent Learning Using Columnar-Constructive Networks*](https://www.jmlr.org/papers/v24/23-0367.html). *JMLR*, 24.
- Degris, T., Jackson, B., Kearney, A., et al. (2024). [*Step-size Optimization for Continual Learning*](https://arxiv.org/abs/2401.17401).
- Sutton, R. S. (1992). [*Adapting Bias by Gradient Descent: An Incremental Version of Delta-Bar-Delta*](http://www.incompleteideas.net/papers/sutton-92a.pdf). AAAI-92.
- Javed, K., & Sutton, R. S. (2024). [*The Big World Hypothesis and its Ramifications for Artificial Intelligence*](https://oaklab.ai/posts/the-big-world-hypothesis).
