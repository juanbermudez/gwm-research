---
schema_version: 1
goal_id: oak-priors-for-lucy
artifact_kind: paper_review
owner: paper-03
source_title: "The Big World Hypothesis and its Ramifications for Artificial Intelligence"
source_url: "https://oaklab.ai/posts/the-big-world-hypothesis.html"
source_year: 2024
reviewed_at: 2026-07-15
evidence_cutoff: 2026-07-15
overall_verdict: "ADOPT NOW — measurement discipline only"
confidence: high
---

# The Big World Hypothesis: a critical review for Lucy

## Executive verdict

**Verdict: `ADOPT NOW` for budget-matched evaluation; `PILOT LATER` for tracking; reject the essay as an architectural mandate. Confidence: high.**

The strongest defensible conclusion is narrower than the title. A personal agent should be evaluated as a resource-bounded system on an experience stream too rich to store, retrieve, model, and optimize exhaustively at decision time. That is a useful experimental stance. It does **not** establish that online parameter learning is necessary for Lucy, that a particular representation or modular architecture is correct, or that continual reinforcement learning will outperform a strong deterministic retrieval-and-action baseline.

As written, the “big world hypothesis” is not a well-formed scientific hypothesis. The authors explicitly describe it as a choice about which problem class to study and note that benchmark designers can make it true or false by changing the environment or agent ([Javed & Sutton 2024, “The Big World Hypothesis,” paragraphs 1–3](https://oaklab.ai/posts/the-big-world-hypothesis.html)). Without a fixed task distribution, resource envelope, performance measure, and comparator, it is an underdetermined worldview. Its scientific content appears only after decomposition into testable claims about capacity scaling, temporal coherence, tracking, and equal-budget algorithm comparisons.

For Lucy, the paper validates the roadmap's insistence on P6 measurement, strong P8 baselines, and efficiency gates. It does not validate P10–P13 in advance. In particular, it provides no direct evidence from sparse, delayed, semantically mediated, permission-constrained personal-agent interactions.

## 1. What is actually being claimed?

### 1.1 The authors' thesis

The essay defines a “big world” as a decision problem in which the agent is orders of magnitude smaller than the environment, cannot fully observe world state, and cannot represent a value or optimal action for every state. It contrasts this with a world having a simple optimal solution that an over-parameterized agent can represent. The proposed consequences are:

1. prefer fast, useful approximation over exhaustive exactness;
2. continually track currently relevant knowledge and discard less useful knowledge;
3. optimize learning efficiency so more of the resource budget can be assigned to representational capacity; and
4. benchmark under explicit compute, memory, bandwidth, or energy constraints ([Javed & Sutton 2024, “Ramifications”](https://oaklab.ai/posts/the-big-world-hypothesis.html)).

The essay also advocates a permanence claim: increased compute will not eliminate the condition because sensors will generate higher-fidelity data and other compute-enabled agents will increase environmental complexity ([Javed & Sutton 2024, “The Big World Hypothesis and Exponentially Growing Computation”](https://oaklab.ai/posts/the-big-world-hypothesis.html)). That permanence claim is speculation, not a demonstrated law.

### 1.2 A falsifiable reconstruction

Let a deployment regime be fixed in advance:

- an interaction process \(E\) and task/reward functional \(R\);
- an agent resource envelope \(B=(C,M,L,W)\): compute per event, working memory, latency, and bandwidth;
- a feasible algorithm class \(\mathcal A_B\); and
- a horizon \(T\) and held-out performance functional \(J_T\), including resource cost.

A testable, Lucy-relevant version is the conjunction of three claims:

**H1 — binding capacity.** Within the deployment-relevant range of budgets, expanding at least one resource dimension produces a reproducible improvement in held-out, cost-adjusted performance:

\[
\sup_{a\in \mathcal A_{B'}} J_T(a) - \sup_{a\in \mathcal A_B} J_T(a) > \delta,
\qquad B' > B,
\]

where \(\delta\) is a preregistered minimum useful effect. If performance is already flat throughout Lucy's feasible range, the “big world” diagnosis has no operational force for this regime.

**H2 — exploitable temporal coherence.** At a fixed total budget, a causal tracker that reallocates capacity toward recently relevant state outperforms a matched static or time-shuffled control on a chronological stream. Its advantage should shrink or reverse when temporal order is destroyed. This interaction—not merely a tracker main effect—is the discriminating prediction.

**H3 — efficiency/capacity reversal.** Under equal end-to-end resource cost, a cheaper update or inference method can outperform a more exact but expensive method because saved resources can support a larger useful state or model. The ranking must reverse, or the gap materially change, when resource constraints are relaxed; otherwise “big world” is not the explanation.

Failure of H1, H2, or H3 would not refute the philosophical observation that reality is complex. It would refute the corresponding design implication for Lucy.

### 1.3 What is not specified

The essay provides no measure of “world size,” no definition of the task-relevant environment, no threshold for “orders of magnitude,” and no operational definition of agent capacity that is comparable across architectures. Raw environment description length, observed data volume, policy complexity, sufficient-statistic complexity, and computational cost are different quantities. A huge environment may admit a tiny task-sufficient policy; a small formal environment may require expensive long-horizon inference. The essay's binary contrast therefore collapses several independent axes.

## 2. Epistemic status: science, heuristic, and advocacy

| Component | Status | Why |
|---|---|---|
| Agents face finite compute, memory, latency, and bandwidth | Engineering fact | Directly measurable for a fixed deployment. |
| Some task-relevant mappings exceed a fixed agent's capacity | Scientific claim once task, budget, and performance are fixed | Testable through scaling and lower-bound experiments; not established generically by the essay. |
| Temporally coherent streams can reward tracking | Conditional empirical hypothesis | Requires coherence, recurrence, and feedback at a timescale the learner can exploit. |
| Online continual learning is required in big worlds | Architectural advocacy | Does not follow deductively: retrieval, external memory, periodic batch updates, in-context adaptation, or a fixed robust policy may win. |
| More compute causes the world to become proportionally more complex | Worldview/speculation | No invariant ratio or causal estimate is supplied. Sensor appetite and multi-agent complexity are contingent choices. |
| Constrained benchmarks are better proxies for bounded agents | Useful design heuristic | Strong when constraints match deployment bottlenecks; misleading when a synthetic constraint selects an irrelevant winner. |

**Classification:** useful design heuristic with falsifiable local consequences; underdetermined worldview at global scope; architectural advocacy when used to infer continual online learning.

## 3. Evidence audit

### 3.1 Evidence the essay itself labels indirect

#### Planning plus a learned value function

The essay argues that search improving a trained Go system is consistent with insufficient capacity in the value network. The cited AlphaZero paper, however, presents one system in which search and a neural network are co-designed; it does not compare a converged exact value function against search or establish a representational lower bound ([Silver et al. 2017, abstract and algorithm](https://arxiv.org/abs/1712.01815)). Search can help because of finite training, optimization error, distribution shift induced by play, policy error, or a favorable allocation of training compute versus decision-time compute. It is evidence that amortized prediction and local computation can complement one another, not evidence that the network cannot represent an adequate policy.

There is also a bibliographic imprecision: the essay's prose says the 2017 citation trained a value function “for the game of Go,” while the listed title is the AlphaZero chess-and-shogi paper (which also reports Go). Its Go example earlier calls an opponent “AlphaZero (Silver et al., 2015),” but AlphaZero is from 2017; the 2015 Nature paper is DQN ([Mnih et al. 2015](https://doi.org/10.1038/nature14236)). This does not overturn the argument, but it lowers confidence in fine-grained historical attribution.

#### Language-model scaling

GPT-3 trained eight model sizes from 125 million to 175 billion parameters and found generally smooth improvements on many language and few-shot tasks ([Brown et al. 2020, §§2.1, 3 and figures](https://proceedings.neurips.cc/paper_files/paper/2020/file/1457c0d6bfcb4967418bfb8ac142f64a-Paper.pdf)). Related scaling-law work found power-law test-loss relationships with model size, data, and training compute ([Kaplan et al. 2020, abstract and §§3–6](https://arxiv.org/abs/2001.08361)). These results show that larger models were useful in the measured range. They do not show that no compact decision rule exists, nor that models were not over-parameterized under standard interpolation-based meanings. Parameter count, effective function capacity, optimization, training data, training compute, and task coverage co-vary.

The camera comparison is rhetoric rather than evidence. At 3840×2160×60, a camera emits about 498 million pixel samples per second and about \(3.0\times10^{14}\) per week, but comparing raw pixel samples with GPT-3 training tokens has no information-theoretic meaning without encoding, entropy, redundancy, and task relevance. Even the older example, 640×420×30, is 8.06 million rather than about 7 million pixel samples per second. The order-of-magnitude intuition survives; the quantitative comparison does not.

### 3.2 The strongest cited mechanism: equal-budget recurrent prediction

The Columnar-Constructive Networks (CCN) paper is the essay's strongest empirical support for a resource-allocation trade-off, but the essay describes it too broadly. CCN restricts recurrent connectivity and/or freezes features in stages so that Real-Time Recurrent Learning's gradient can be computed linearly in the number of parameters. The gradient is exact **for the restricted architecture**; it is not a generic approximate algorithm beating a generic exact algorithm ([Javed et al. 2023, abstract and §§3–4](https://www.jmlr.org/papers/volume24/23-0367/23-0367.pdf)).

Under an estimated ~50,000-operation per-step budget on a 16×16 partially observable Atari policy-evaluation benchmark, CCN achieved lower return-prediction error than tuned truncated BPTT on most games; some games showed more than fivefold lower error, while Breakout was about 20% worse. Results used 20 seeds, 30 million steps, fixed pretrained policies, clipped rewards, and prediction—not action learning or end-to-end control (Javed et al. 2023, §5, Figures 8–10). The compute matching was based on analytical operation estimates that the authors say are approximate, not matched wall time, memory traffic, energy, or deployment latency (Appendix A.7). The paper itself notes frozen-feature and function-class limitations (§6).

This supports a precise prior: **compare algorithms at equal deployment-relevant cost and include representation capacity in the allocation.** It does not show that Lucy should use CCNs, online RTRL, or modular networks.

### 3.3 Theory with an arbitrarily complex environment

Dong, Van Roy, and Zhou give a valuable formal counterpoint. Their environment can be non-Markovian, non-episodic, and indefinitely experienced. Their optimistic Q-learning agent maintains an incrementally updated agent state rather than full history. Regret bounds depend on the finite situational-state and action sets, a fixed supplied state-update function, representation distortion, and the reward-averaging time of a reference policy—not the number of environment states ([Dong et al. 2022, §§1–2, equations 1–11](https://www.jmlr.org/papers/volume23/21-0773/21-0773.pdf)).

This is not “no assumptions about the environment” in the colloquial sense. The agent is given a fixed situational-state update \(f\) and a bounded reward function computed from that state; performance depends on distortion \(\Delta_\tau\) and the reference policy's averaging time. When distortion is nonzero, the asymptotic bound contains an irreducible term; when it is zero, the sublinear regret rate is roughly \(T^{4/5}\) up to other terms. Crucially, the paper does not learn the representation \(f\). For Lucy, representation construction, delayed outcome attribution, and reward semantics are exactly the unresolved problems. Thus the theory supports bounded agent state and explicit representation error, but not Lucy's later representation-learning plan.

### 3.4 Continual learning under computation constraints

Kumar et al. formulate continual learning as maximizing infinite-horizon average reward subject to a per-timestep computational constraint and use information capacity to analyze stability, plasticity, forgetting, and exploration ([Kumar et al. 2023, §§2–5, especially equation 2](https://arxiv.org/pdf/2307.04345)). This is a coherent framework plus theoretical examples and illustrative simulations. It is not a universal theorem that every computationally constrained RL problem requires continual learning. Indeed, a fixed policy is optimal whenever a small sufficient policy exists and the relevant process is stationary enough. The optimal behavior depends on recurrence, nonstationarity, feedback, capacity, and the reward definition.

Average reward is also a poor unmodified objective for some personal-agent failures: a finite catastrophic action can disappear asymptotically, delayed rewards may be unobserved, and user preferences are multi-objective and policy constrained. Lucy's feasibility masks, `NOOP`, human approval, rollback, and finite-horizon safety gates must dominate any average-reward objective.

### 3.5 Tracking evidence and transfer gap

The essay cites tracking and transient-memory results from small controlled environments and game search. Their relevance is conditional on temporal coherence: adjacent experience must predict which knowledge will be useful next. That condition is plausible for user sessions, projects, and routines, but has not been demonstrated in Lucy's stream. Sparse cross-day tasks, abrupt context switches, rare high-value obligations, and long delayed outcomes can make pure recency actively harmful. A cache analogy establishes a candidate mechanism, not an adoption decision.

## 4. Nearest competing explanations

1. **Optimization-limited, not capacity-limited.** Larger models or search may help because training failed to locate an already representable solution. Capacity scaling alone does not distinguish this.
2. **Data-limited or distribution-limited.** More parameters may improve use of more data or robustness over a broader task mixture without the environment being irreducibly “bigger” than the agent.
3. **Amortization versus deliberation.** Planning can improve an imperfect value estimate because local computation is the right resource allocation, even when a compact policy exists.
4. **Task-relevant compression.** The external world can be enormous while the sufficient statistic for a user's permitted action is small. Exact world modeling is unnecessary.
5. **Retrieval rather than learning.** A frozen foundation model plus a typed external archive and deterministic retrieval may adapt effectively without online parameter updates.
6. **Nonstationarity rather than size.** Tracking may win because targets drift, not because the world is large. The two require different tests and remedies.
7. **Constraint-induced benchmark artifact.** FLOP, memory, latency, bandwidth, and energy caps privilege different algorithms. A result under one artificial cap may not transfer to Lucy's native daemon.

## 5. Consequences by research dimension

### Data

The paper supports preserving temporal order, decision context, cost, and outcome timing in P6/P9 data. It does not support indiscriminate raw-data accumulation. Lucy should distinguish the durable user-owned Experience Archive from bounded *working* state: tracking may evict an item from a cache or active learner without deleting canonical evidence. Rare but high-consequence events must not be discarded merely because they are infrequent.

### Generalization

“Big world” predicts that exhaustive state memorization is inadequate, but it does not choose between typed abstractions, foundation-model representations, Bayesian graphs, recurrent state, retrieval, or programmatic rules. Generalization must be measured across time, task, and user-context shifts. A model's success on average can conceal failure on rare permission or safety strata.

### Online learning

Online updates are justified only if the stream contains learnable drift or recurrence, feedback arrives soon enough, and the gain survives total resource and governance cost. In Lucy's current sparse/delayed regime, causal retrieval-cache adaptation is a cheaper first test than weight updates. Periodic offline/isolated challenger training remains a serious comparator.

### Exploration

The essay offers no implementable exploration method. Resource scarcity can increase the value of information, but does not license autonomous intervention. Lucy's explicit `observe`, `retrieve`, `ask`, `defer`, execute, and `NOOP` actions and policy masks are the correct boundary. Information-gathering should first use reversible, permission-safe actions and be evaluated with propensities.

### Representation

The best prior is to expose representation distortion rather than assume a sufficient state. P7 typed graph state and P10 structural ablations do this. The Dong et al. result warns that a fixed lossy state abstraction can impose irreducible performance loss; it does not tell Lucy how to learn or revise that abstraction.

### System design

Adopt resource envelopes, bounded working sets, tiered retrieval, cost-adjusted scaling curves, and end-to-end measurements. Do not infer a module bank, sparse router, recurrent network, online optimizer, or self-improvement loop. The hypothesis is architecture-indifferent among those options.

## 6. Discriminating predictions for Lucy

| Prediction | Matched test | Evidence for the claim | Evidence against it |
|---|---|---|---|
| P1. Lucy is capacity-bound in its feasible operating range. | Sweep context bytes, retrieved records, model calls, and allowed decision latency on the same chronological P6 replay. Plot usefulness/calibration against total cost. | A reproducible non-flat Pareto frontier with useful gains as a binding resource is relaxed. | Performance plateaus before the current production budget, or a small fixed policy matches larger variants. |
| P2. Temporal coherence makes tracking useful. | Compare a causal recency/transition-aware working set with frequency-only, static, and capacity-matched random caches; repeat after block-preserving and full temporal shuffles. | Tracker wins chronologically, with advantage increasing by measured coherence stratum and shrinking under shuffle. | No tracker×order interaction; rare-task failures rise; frequency/static retrieval wins. |
| P3. Online adaptation, rather than retrieval alone, is needed. | Compare frozen model + adaptive retrieval, periodic isolated updates, and causal online updates under identical data, compute, memory, and latency budgets. | Online updates improve predeclared calibration/decision utility after drift without harming stable or rare slices. | Retrieval or periodic updates match the gain; online updates introduce forgetting, instability, or untraceable attribution. |
| P4. Cheap approximation buys useful capacity. | Compare candidate learners at equal measured p95 latency, resident bytes, energy proxy, and model-call cost, then rerun with relaxed budgets. | The cheaper/larger-capacity system wins under tight budgets and its advantage changes when constraints relax. | Ranking is invariant to constraint or disappears under end-to-end measurement. |
| P5. Decision-time planning fills localized model gaps. | At P12, stratify one-step planning gain by pre-action uncertainty and out-of-distribution score against a no-planning action/`NOOP` baseline. | Gain concentrates where model uncertainty/error is high and remains calibrated after planning cost. | Planning gain is absent, diffuse, or caused by extra model calls rather than structured prediction. |

These predictions discriminate the big-world mechanism from “more machinery usually helps.” They also prevent a benchmark designer from declaring victory merely by constructing an artificially tiny agent.

## 7. Lucy phase mapping and adoption boundary

| Lucy phase | Applicable prior | Boundary / stop gate | Disposition |
|---|---|---|---|
| **P6 — experience and measurement** | Record chronological streams and measure compute, memory, bytes, bandwidth/model calls, p50/p95 latency, and failure cost. Produce performance-resource curves, not accuracy alone. | No cognitive claim from deterministic trace proof or synthetic FLOP estimates. Use native end-to-end measurements. | **ADOPT NOW** |
| **P7 — typed graph state** | Treat agent state as a bounded, revisable abstraction; make provenance, expiry, correction, and representation gaps explicit. Separate archive retention from active-cache eviction. | Do not delete durable evidence or infer that recency equals relevance. No learned representation before contracts and deletion semantics are stable. | **ADOPT NOW** as design constraint |
| **P8 — deterministic baseline** | Make a capacity-matched static/retrieval incumbent and explicit action-versus-`NOOP` merit. | The baseline must receive the same context, model calls, latency, and storage budget as challengers. | **ADOPT NOW** |
| **P9 — transitions and attribution** | Estimate recurrence, drift, feedback delay, and temporal coherence by task/user-context strata before selecting a tracker. | If feedback is mostly missing or delays exceed useful adaptation timescales, online credit is not identified. | **ADOPT NOW** measurement only |
| **P10-A — Bayesian graph model** | Report performance across resource sweeps and explicit structural/recency ablations; model representation distortion and calibration. | “World model” remains unearned without held-out calibration and downstream decision improvement. The essay supplies no model-selection argument for Bayesian graphs. | **USE AS BASELINE discipline** |
| **P10-B/C — module bank/router** | None beyond generic resource accounting. | Big-world premises do not predict that modular or sparse routing beats a monolith, sham partitions, or retrieval. Charge routing, storage, and coordination cost. | **REJECT as an inference** |
| **P11-A — learned retrieval/action merit** | Pilot causal tracking and information-gathering actions if P9 demonstrates exploitable coherence and timely outcomes. | Require propensity-aware evaluation, rare-event retention, stable-slice non-regression, and matched retrieval-only/periodic-update baselines. | **PILOT LATER** |
| **P11-B — localized updates** | Equal-budget adaptation speed is a relevant test. | No support for locality from this essay. Must beat single-model, replay, and no-update controls without collateral forgetting. | **DEFER** |
| **P12 — bounded planning** | Learned predictions may be complemented by one-step decision-time computation. | AlphaZero is analogy only. No long rollout or real-world intervention without calibration, policy masks, and model-exploitation tests. | **PILOT LATER**, one step only |
| **P13 — governed improvement** | Continuous evaluation is consistent with a nonstationary world. | Nothing in the hypothesis supports self-promotion, autonomous code/model mutation, or bypassing human approval and rollback. | **REJECT as justification** |

### Adoption boundary

Adopt the **experimental constitution**, not the proposed destination:

- fixed, deployment-relevant resource envelopes;
- chronological and shuffled controls;
- performance–cost Pareto curves;
- bounded working state with a durable archive;
- explicit representation and attribution failures; and
- a permanent simple incumbent.

Do not adopt online weight learning until a retrieval-only tracker and periodic isolated updater fail under the same budget. Do not adopt DR-17 modularity, RL exploration, multistep planning, or governed improvement on the authority of this essay. None is discriminated by the hypothesis.

## 8. Cheapest decisive test

**Test: chronological-cache interaction replay. Confidence that this is the cheapest decisive Lucy test: high.**

After P6 has a sufficiently reconstructable production-path archive, freeze one contiguous historical stream and its outcome labels. No live actions or model training are required.

1. Define one bounded working-set budget in bytes/items and one p95 retrieval-latency ceiling from the actual daemon.
2. Run four causal retrieval policies over the same stream: static/frequency, pure recency, transition-aware recency, and capacity-matched random replacement. All receive the same base model/context builder and cannot see future events.
3. Score next-event/outcome log loss or Brier score, calibration error, retrieval hit utility, action-versus-`NOOP` decision utility where labeled, rare/high-consequence slice regressions, bytes, and p95 latency.
4. Repeat on (a) the original order, (b) order shuffled within broad task strata, and (c) fully shuffled order. Use block bootstrap intervals to preserve serial correlation.
5. Preregister success as both: the 95% block-bootstrap interval for the chronological tracker improvement excludes zero **and** exceeds Lucy's cost-equivalent minimum useful effect; additionally, the tracker advantage must significantly contract under temporal shuffling. Require no material regression on rare permission/safety strata.

**Decision rule:**

- If the tracker×temporal-order interaction passes, authorize a P11 retrieval-tracking pilot—not online parameter learning.
- If tracking wins equally on shuffled data, the gain is probably a generic cache-policy effect, not evidence for temporal-coherence-based continual learning.
- If no tracker wins, retain the deterministic P8/P10-A incumbent and reject the paper's direct continual-learning implication for Lucy's observed regime.
- Only after a tracking win should a second test compare retrieval-only adaptation, periodic isolated updating, and online weights at equal total cost.

This test is decisive about the paper's most transferable mechanism while avoiding unsafe exploration, causal action claims, and production mutation.

## 9. Assumptions, limitations, and replication concerns

### Assumptions required for transfer to Lucy

- User activity has recurrence and temporal locality at a timescale shorter than working-memory turnover.
- Outcome signals are observed soon and reliably enough to distinguish useful adaptation.
- A bounded state abstraction preserves safety- and value-relevant rare events.
- Deployment cost can be measured consistently across heterogeneous methods.
- The base model and external archive remain stable enough that a tracker effect is identifiable.
- Personal-agent utility can be represented by finite, policy-constrained metrics rather than an unconstrained scalar average reward.

### Limitations of the source

- It is an essay, not a paper with a formal model, experiment, preregistration, or original dataset.
- Its hypothesis is partly definitional and benchmark-selective.
- The cited evidence is explicitly circumstantial and comes from Go/chess/shogi, language-model scaling, Atari prediction, and stylized theory—not personal agents.
- It conflates environment scale, observation volume, policy complexity, representational capacity, and compute.
- It provides no treatment of permissions, irreversible actions, delayed credit, multi-objective preferences, privacy, deletion, or human approval.
- It advocates discarding knowledge without specifying the failure cost of forgetting rare high-value information.
- It does not compare online learning against external retrieval, in-context adaptation, or periodic batch challengers.

### Replication concerns

- Resource matching is outcome-determinative. FLOP estimates, wall time, memory bandwidth, resident bytes, energy, model calls, and p95 latency are not interchangeable.
- CCN's reported Atari result uses downsampled observations, fixed pretrained policies, clipped rewards, tuned hyperparameters, and analytic operation budgets. It should not be generalized to action selection or Lucy without a native matched-cost replication.
- Serial dependence invalidates iid error bars; Lucy replay should use block bootstrap or episode/project clusters.
- Hyperparameter/search cost and representation engineering must be charged, not only per-step inference.
- Temporal-shuffle controls must preserve marginal task frequency; otherwise they confound coherence with distribution change.
- Rare/high-impact strata need separate gates because average metrics can reward harmful forgetting.

## 10. Negative evidence and work not run

### Negative and contradictory evidence preserved

- The source itself concedes that many problems are not big worlds and that benchmark design can make the hypothesis true or false.
- AlphaZero planning and GPT-3 scaling have multiple non-capacity explanations; neither study tested the hypothesis.
- CCN is worse than truncated BPTT on at least one reported Atari game (Breakout, roughly 20% higher error) and both methods struggle on BeamRider; the result is prediction-only.
- CCN obtains exact gradients for a restricted architecture, contradicting the essay's broad wording that a cheaper “approximate” method beat an “exact” one.
- Dong et al.'s guarantees assume a fixed supplied state abstraction and bounded state-derived reward; they do not solve Lucy's representation or outcome-attribution problem.
- Kumar et al. frame and illustrate continual learning under computational constraints; they do not prove that all constrained agents must learn continually.
- No evidence in the source supports DR-17 modularity, safe exploration, learned causal attribution, recursive planning, or self-improvement.

### Not run

- No Lucy code, roadmap, requirements, policy, or git state was modified.
- No model training, online update, benchmark execution, live user interaction, provider call, fetched-code execution, or package installation was performed.
- The proposed chronological replay was not run because the assignment is a paper review and the project's P6 production-path measurement is not asserted ready here.
- The 2007/2008 tracking studies were not independently reproduced; conclusions about them are limited to mechanism-level transfer and the present source's characterization.
- No energy measurement was attempted; the source itself notes isolation difficulty.

## 11. Final assessment

Lucy is right to behave as though resources bind until measurement shows otherwise, and right to force every learned challenger to beat a simple incumbent under total cost. The Big World essay strengthens that experimental posture. It does not validate a cognitive architecture.

The roadmap's order is therefore sound: P6 instrumentation, P7 typed state, P8 deterministic action/`NOOP`, and P9 attribution must precede learned mechanisms. The paper adds one material improvement to that plan: **measure temporal coherence explicitly and include chronological-versus-shuffled cache controls before authorizing continual learning.** It also sharpens a missing gate: every algorithm comparison should expose a performance–resource frontier and test whether its ranking changes as the relevant constraint is relaxed.

If Lucy's stream shows no capacity scaling, no temporal-coherence interaction, or no equal-budget gain over frozen retrieval, the direct big-world argument for P11 online learning fails. The correct fallback is not a more elaborate continual-learning story. It is the existing deterministic or calibrated Bayesian incumbent with bounded retrieval and human-governed updates.

## Primary references

1. Khurram Javed and Richard S. Sutton, [“The Big World Hypothesis and its Ramifications for Artificial Intelligence”](https://oaklab.ai/posts/the-big-world-hypothesis.html), 2024.
2. Shi Dong, Benjamin Van Roy, and Zhengyuan Zhou, [“Simple Agent, Complex Environment: Efficient Reinforcement Learning with Agent States”](https://www.jmlr.org/papers/volume23/21-0773/21-0773.pdf), *JMLR* 23(255), 2022.
3. Khurram Javed, Haseeb Shah, Richard S. Sutton, and Martha White, [“Scalable Real-Time Recurrent Learning Using Columnar-Constructive Networks”](https://www.jmlr.org/papers/volume24/23-0367/23-0367.pdf), *JMLR* 24(256), 2023.
4. Saurabh Kumar et al., [“Continual Learning as Computationally Constrained Reinforcement Learning”](https://arxiv.org/pdf/2307.04345), 2023, later revised.
5. David Silver et al., [“Mastering Chess and Shogi by Self-Play with a General Reinforcement Learning Algorithm”](https://arxiv.org/abs/1712.01815), 2017.
6. Tom B. Brown et al., [“Language Models are Few-Shot Learners”](https://proceedings.neurips.cc/paper_files/paper/2020/file/1457c0d6bfcb4967418bfb8ac142f64a-Paper.pdf), NeurIPS 2020.
7. Jared Kaplan et al., [“Scaling Laws for Neural Language Models”](https://arxiv.org/abs/2001.08361), 2020.
8. Volodymyr Mnih et al., [“Human-level control through deep reinforcement learning”](https://doi.org/10.1038/nature14236), *Nature* 518, 2015.

## Terminal report

- **Status:** complete
- **Exclusive output:** `reviews/03-big-world-hypothesis.md`
- **Subject verdict:** operationally valuable as measurement discipline; not a scientific hypothesis at its original level of generality; not an architectural warrant
- **Lucy recommendation:** adopt budget-matched Pareto evaluation now; measure temporal coherence in P9; pilot retrieval tracking only after the replay interaction test; defer online weights; reject modularity or self-improvement claims derived from this source
- **Cheapest decisive test:** chronological versus temporally shuffled, capacity-matched cache-policy replay
- **Confidence:** high on the epistemic classification and Lucy adoption boundary; moderate on eventual tracker utility because Lucy-specific replay has not been run
- **Blockers:** none for this review
- **External mutations/spend:** none

