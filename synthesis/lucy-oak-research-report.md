# Lucy after OaK: adversarial research verdict and experimental program

**Synthesis date:** 2026-07-15  
**Evidence cutoff:** 2026-07-15  
**Project snapshot:** [`project-direction.md`](../project-direction.md)  
**Evidence base:** all eleven completed source reviews plus the cross-paper prior analysis  
**Scope boundary:** research and roadmap judgment only; no Lucy phase, implementation, model, or policy was advanced

## Executive verdict

**Direct answer: Lucy's direction is valid, but only because its current roadmap treats the interesting architecture as a falsifiable challenger rather than an established destination. Confidence: high.** The sequence

`P6 measurement -> P7 typed state -> P8 deterministic action/NOOP -> P9 attribution -> P10-A calibrated prediction -> P11-A learned merit -> P12-A bounded planning -> P13-A governed improvement`

is well founded. It is more empirically disciplined than the OaK research program that partly motivates it: Lucy requires reconstructable evidence, explicit action feasibility, calibrated comparisons, a simple incumbent, immutable lineage, human approval, rollback, and terminal stop gates. None of the reviewed sources supplies that complete constitution.

**The graph-world-model choice is plausible but weakly founded. Confidence: moderate.** Typed graph state is strongly justified as an auditable product and data contract. A hierarchical Bayesian action-conditioned graph predictor is a sensible cheap incumbent. But no reviewed source demonstrates that a graph is the best predictive representation for Lucy, that the graph is sufficiently Markov, or that graph structure improves held-out decisions over flat frequency, recency, direct supervision, retrieval, or simpler Bayesian controls. Lucy should retain the graph model as the first serious hypothesis, not treat it as the empirically selected architecture.

**The modular-challenger program is scientifically legitimate but empirically unsupported. Confidence: high on the lack of support; low-to-moderate on eventual utility.** Horde validates a fixed bank of manually declared independent questions in a dense exploratory robot stream. CCN validates exact recurrent credit over a restricted, staged, partly frozen graph. IDBD validates coordinate-local plasticity in linear immediate-supervision tasks. None validates semantic modules, sparse routing, causal local updates, typed composition, recursion, or autonomous lifecycle. DR-17 is defensible only as a cancellation ladder in which every rung can permanently fail and return Lucy to P10-A.

**Lucy is not presently implementing the wrong thing. It would become wrong under any of four moves:**

1. treating the existence of an Experience Archive as evidence that a learnable continual stream exists;
2. treating related OaK sources as independent replication of a general architecture;
3. manufacturing dense scalar rewards from pending, censored, multidimensional, or permission-constrained outcomes; or
4. building modules, routing, online updates, or recursion before a simple prediction incumbent and a no-training eligibility audit have shown headroom.

**What the research changes:** it does not change Lucy's core architecture or immediate phase order. It strengthens the evaluation constitution, inserts an explicit learner-eligibility gate into P9, makes adaptive retrieval the first continual-learning test, expands the P10 baseline ladder, and tightens cancellation rules for every optional mechanism. **Confidence: high.**

**Current status remains unchanged:** Native NF5 is still red after a mandatory repeat exceeded the 8.333 ms submit budget (9.071 ms); P6 production-path instrumentation and the real 20-warmup/200-pair measurement remain incomplete; P7-P13 are designed, not authorized as implemented. No result in this corpus overrides those gates. ([project snapshot](../project-direction.md#what-exists-now))

## Strongest case against Lucy

The strongest case against Lucy is not that OaK is too radical. It is that Lucy may be committing early to an elaborate ontology and experimental tail before establishing that personal-agent experience supports prediction learning at all.

### 1. The archive may not be a training distribution

Lucy records semantically rich events, but event richness is not statistical support. Personal-agent interactions are sparse, bursty, heterogeneous, policy-selected, and often one-off. Outcomes may arrive hours or days later, remain permanently unknown, or be changed by later corrections. Consequential alternatives are often prohibited or never attempted, so their counterfactual outcomes are unidentified. Under those conditions, a large archive can still contain too few repeated, attributable examples for any online learner to beat recency, direct supervision, periodic refitting, or retrieval.

This is the decisive mismatch with the mechanism literature. IDBD receives a scalar label on every linear example; Step-size Optimization uses dense Gaussian regression targets; SwiftTD sees a well-defined Atari cumulant on every event of a fixed-policy stream; CCN receives millions of regularly timed prediction transitions; Horde receives 30–500 ms sensorimotor data under deliberately exploratory behavior; OML receives clean task-family labels and offline meta-training; reward-respecting subtasks receive a stationary scalar reward in small gridworlds. None studies Lucy's actual evidence regime. ([IDBD audit](../reviews/11-incremental-delta-bar-delta.md#8-boundary-audit-for-lucys-regime); [Horde transfer audit](../reviews/10-horde.md#10-transfer-to-lucy); [OML eligibility](../reviews/09-meta-learning-representations.md#9-applicability-to-lucys-p6-p13-direction))

If P9 cannot exhibit even one common target with historical label availability, defensible attribution, adequate recurrence, and useful adaptation timescale, then the entire online-learning tail is not merely premature; it is inapplicable to the observed product regime.

### 2. The graph may be an expensive semantic prior, not a world model

Typed graphs are excellent for provenance, correction, deletion, export, and inspectability. Those product properties do not establish predictive sufficiency. A graph assembled from user, tool, document, task, and memory records may omit latent conversational state, unrecorded external changes, provider behavior, and other users' decisions. It may also encode ontology decisions that drift faster than the learner can be evaluated.

The strongest alternative is simpler: a foundation model with a bounded user-owned archive, deterministic retrieval, explicit action schemas, and calibrated marginal predictors may capture nearly all decision value. The Big World hypothesis is architecture-indifferent; capacity pressure could favor retrieval, compression, rules, or a small sufficient state just as easily as graphs or continual weights. The essay itself supplies no graph-model evidence. ([Big World review](../reviews/03-big-world-hypothesis.md#4-nearest-competing-explanations); [primary essay](https://oaklab.ai/posts/the-big-world-hypothesis.html))

If graph hierarchy and analogy ablations do not beat flat frequency/recency and direct predictors on untouched time blocks, Lucy should keep the graph as an auditable state interface but stop calling its predictive layer a graph-world-model advantage.

### 3. Prediction may not identify action value

Historical outcomes are produced under Lucy's incumbent policies, user approvals, and tool availability. A calibrated predictor of what usually follows an action does not identify what would have happened under an unchosen action. Permission masks make the most consequential alternatives least likely to have support. A model can therefore improve observational prediction while making counterfactual action choice worse.

Horde's off-policy premise requires behavior support wherever a target policy acts; broad random Critterbot behavior helps satisfy that premise. Lucy cannot safely randomize high-impact tools. SwiftTD is on-policy fixed-policy prediction, not counterfactual evaluation. Reward-respecting options use broad random gridworld coverage and do not solve delayed causal attribution. ([Horde support audit](../reviews/10-horde.md#11-cheapest-decisive-test); [SwiftTD boundary](../reviews/04-swifttd.md#76-multiple-heterogeneous-heads); [reward-respecting delayed-credit audit](../reviews/07-reward-respecting-subtasks.md#103-delayed-evidence-is-represented-weakly-not-attributed))

Without propensity quality, overlap, effective sample size, and agreement between defensible estimators, P11 action learning should report `CAUSAL EVALUATION UNAVAILABLE`, not hide the gap behind a world-model score.

### 4. Modularity can multiply uncertainty and governance cost

The modular branch introduces extra boundaries, schemas, routers, abstention policies, serialization, optimizer state, replay joins, version graphs, deletion propagation, and evaluation degrees of freedom. Each boundary can misroute evidence or conceal system-level regressions. If modules share an upstream representation, their supposed independence is incomplete; if they do not, they duplicate data and capacity. Sparse routing can starve rare modules. Local updates can mistake exposure for causal credit. Composition can turn calibrated marginal errors into uncalibrated joint behavior.

Horde has no matched monolith comparison, no learned router, no composition result, and no lifecycle. CCN columns are scalar recurrent cells created to simplify Jacobians, not semantic predictors. Per-feature IDBD plasticity can make a monolith look locally adaptive without any module boundaries. These facts make the null hypothesis strong: a matched monolith or flat multi-head model will equal or beat the modular system after total coordination cost. ([Horde DR-17 matrix](../reviews/10-horde.md#9-dr-17-falsification-matrix); [CCN transfer boundary](../reviews/06-columnar-constructive-rtrl.md#9-lucy-applicability); [step-size phase map](../reviews/05-step-size-optimization.md#7-lucy-phase-mapping))

### 5. The apparent literature consensus is correlated

Learning from Experience, The OaK Architecture, The Big World Hypothesis, and The Alberta Plan share authors, vocabulary, premises, and citations. OaK explicitly composes ideas from the Alberta program, reward-respecting options, continual recurrent prediction, and meta-step-size learning. SwiftTD, Step-size Optimization, IDBD, and the 2026 essay are a related meta-plasticity lineage. Big World and OaK cite CCN; Alberta and OaK build on GVFs and STOMP.

This is one coherent research program with several component demonstrations, not eleven independent confirmations. No reviewed work implements end-to-end OaK, evaluates a personal agent, or independently replicates general intelligence from ordinary experience. ([independence audit](../priors/lucy-applicable-priors.md#2-evidence-independence-and-correlation))

### 6. The opportunity cost is real now

Lucy already has a red Native timing gate and incomplete production measurement. Building learner infrastructure before those are resolved would divert effort from the measuring instrument needed to judge the learner. The correct negative conclusion may be durable: Lucy's best system could remain a strong deterministic/retrieval layer plus calibrated Bayesian marginals and governed periodic challengers. That outcome would be a success of the roadmap, not a failure of ambition.

## Strongest case for Lucy

The strongest case for Lucy is that the roadmap already anticipates most of the preceding objections and makes them empirically actionable.

### 1. Lucy is not actually committed to online continual learning

The mandatory path starts with evidence quality, typed semantics, a deterministic incumbent, and attribution. P10-A begins with a cheap hierarchical Bayesian model. P11 and P12 are admitted only after calibrated prediction and decision gates. P13 governs proposals rather than authorizing autonomous promotion. This is much stronger than implementing an OaK-style all-at-once continual learner.

Negative results have architectural force: P10-A can remain the incumbent; P10-B failure cancels routing; routing failure cancels local updates; one-pass composition failure cancels recursion; failure of one extra pass deletes the recursive claim. The fallback is simpler machinery, not a rewritten story. ([project direction](../project-direction.md#the-mandatory-cognitive-roadmap))

### 2. Typed graph state solves governance problems the papers ignore

None of the reviewed mechanisms supplies correction, expiry, deletion, provenance, observed-versus-predicted separation, portable export, policy/utility versioning, or user ownership. Lucy's graph contract does. Even if the graph never proves to be the best predictive representation, it can remain the canonical semantic and audit substrate from which flat, sequential, Bayesian, or neural derived views are generated.

That separation is crucial: opaque recurrent or learned features may become useful prediction inputs without becoming facts. Model outputs may improve decisions without rewriting observed state. Deleted experience can propagate through derived artifacts. The research therefore strengthens P7's semantic role even while leaving its predictive advantage open.

### 3. The evaluation constitution is unusually falsifiable

Lucy requires identical pre-turn evidence, explicit `NOOP`, feasibility masks, rejected actions, propensities, chronological splits, proper scores, calibration, resource budgets, rare-slice gates, and rollback. The literature repeatedly shows why those controls matter:

- the 2026 essay's SGD baseline is underspecified and its title comparison is not run;
- SwiftTD's broad result is against a scalar-step baseline, with an unresolved configuration-count discrepancy;
- CCN's compute match uses analytical operations rather than deployment latency;
- reward-respecting options benefit from hand-selected bottleneck features and actions-only eventually slightly surpasses option methods on the paper's estimated-value proxy;
- Horde does not compare its bank with a monolith or direct predictors;
- OML's offline meta-training cost and task-family assumptions are easy to omit.

Lucy can avoid repeating these errors by making the simple control a permanent constituent of the product evaluation. ([Learning from Experience limitations](../reviews/01-learning-from-experience.md#5-assumptions-limitations-and-replication-concerns); [SwiftTD experiment audit](../reviews/04-swifttd.md#6-experiment-audit); [reward-respecting evidence](../reviews/07-reward-respecting-subtasks.md#8-experimental-evidence))

### 4. Several narrow mechanisms are genuinely testable

The evidence does support bounded hypotheses:

- coordinate-wise meta-plasticity can outperform shared-step linear tracking on constructed changing targets;
- SwiftTD can strongly improve fixed-policy Atari scalar prediction over scalar-step True Online TD in the reported protocol;
- restricted exact recurrent credit can beat compute-constrained truncated BPTT on specific prediction tasks;
- explicit GVF question semantics can ground policy-contingent predictions;
- reward-aware macro-actions can accelerate early planning in small tasks;
- sequentially aware offline representation meta-training can reduce same-family interference.

These are not reasons to adopt OaK. They are a useful menu of future controls. Lucy's staged archive makes it possible to test them on one target at a time, under real label delays and total cost, without granting them action or canonical-write authority.

### 5. Lucy's local-first and human-governed stance is a necessary adaptation

The Alberta/OaK program deemphasizes curated human assistance and centers a scalar reward stream. Lucy's user defines goals, corrections, permissions, and promotion authority. Human input is not merely expensive supervision; it is part of the system's constitution. Local ownership, portable evidence, immutable lineage, and explicit approval repair a major gap in the source program rather than contradicting its useful prediction research.

## Source-by-source synthesis

The verdicts below distinguish what each source actually demonstrates from what its authors propose and what Lucy may infer. Related sources are not counted as independent votes.

### 1. Learning from experience instead of curated datasets (2026)

**What survives:** a warning against allowing every observed co-occurrence to drive every parameter, and a future adaptive-plasticity baseline.

**What fails:** the essay does not compare experiential learning with curated datasets, does not test a changing continual task, and does not report an acting agent. Its linear and NoisyMNIST illustrations have immediate privileged targets, known distractor structure, underspecified baselines, no uncertainty, and no complete NetworkIDBD method. Weight localization is not endpoint performance. The nearest explanation is ordinary variance control by shrinking noisy-coordinate steps. **Disposition: `PILOT LATER` only as a narrow optimizer control; reject the title claim as demonstrated evidence.** ([review](../reviews/01-learning-from-experience.md); [primary essay](https://oaklab.ai/posts/learning-from-experience-instead-of-curated-datasets))

### 2. The OaK Architecture (2025)

**What survives:** the FC-STOMP decomposition; separation of features, subtasks, options, option models, and planning; resource-bounded component inventories; direct semi-Markov option models as a late temporal-abstraction idea.

**What fails:** the source page is metadata plus a talk, not an archival paper. No end-to-end OaK system, matched baseline, stable simultaneous learner, automatic utility lifecycle, or option-keyboard composition has been demonstrated. The closest STOMP work runs stages sequentially and depends on hand-selected features and broad gridworld support. **Disposition: `PILOT LATER` for a replay-only semi-Markov option-model ablation; reject architecture transplantation.** ([review](../reviews/02-oak-architecture.md); [source page](https://oaklab.ai/posts/the-oak-architecture.html))

### 3. The Big World Hypothesis (2024)

**What survives:** fixed deployment-relevant resource envelopes, performance-cost frontiers, capacity sweeps, chronological-versus-shuffled controls, and the testable question of whether temporal coherence rewards tracking.

**What fails:** the essay's global claim is underdetermined until task, budget, horizon, comparator, and effect floor are fixed. Larger models and search have optimization, data, amortization, and distribution-shift explanations. A huge world may still admit a small task-sufficient policy. Nothing in the hypothesis selects graphs, modules, recurrence, RL, or online weights. **Disposition: `ADOPT NOW` as measurement discipline; `PILOT LATER` for retrieval tracking.** ([review](../reviews/03-big-world-hypothesis.md); [primary essay](https://oaklab.ai/posts/the-big-world-hypothesis.html))

### 4. SwiftTD (2024)

**What survives:** a concrete true-online TD baseline combining per-feature meta-steps, an effective-correction bound, and selective decay; strong reported fixed-policy Atari lifetime-error results against scalar-step True Online TD.

**What fails:** no SwiftTD convergence theorem, off-policy evaluation, control, uncertainty distribution, action-conditioned delta model, missingness model, or heterogeneous-head result exists. "Fast" is sample-lifetime error, not measured deployment speed; "robust" is finite behavior on reported sweeps, not general stability. The full benchmark omits normalized/adaptive competitors, and its search-budget accounting is internally ambiguous. **Disposition: `USE AS BASELINE` for one eligible scalar head after P9, never as the world model.** ([review](../reviews/04-swifttd.md); [primary paper](https://rlj.cs.umass.edu/2024/papers/RLJ_RLC_2024_111.pdf))

### 5. Step-size Optimization for Continual Learning (2024)

**What survives:** normalization and objective-aligned step adaptation are different; raw IDBD can allocate plasticity better than Adam/RMSProp on deliberately simple online linear problems.

**What fails:** no deep, recurrent, RL, delayed, sparse-label, or personal-agent experiment was run. A 100-fold target-amplitude change moves the best raw-IDBD meta-step by roughly five orders of magnitude, and the paper calls practical deep step-size optimization open. The stable/irrelevant coordinates never later become relevant, so reacquisition is not tested. **Disposition: `USE AS BASELINE` only in a future differentiable localized-update experiment, with normalized meta-descent, replay, periodic refit, and relevance-reversal controls.** ([review](../reviews/05-step-size-optimization.md); [primary paper](https://arxiv.org/pdf/2401.17401))

### 6. Columnar-Constructive Networks (2023)

**What survives:** a rigorous trade between recurrent function class and online credit cost; exact forward sensitivity for the allowed currently plastic graph; promising fixed-policy prediction results under the paper's analytical operation budgets.

**What fails:** exactness is not the gradient of a dense RNN and not joint credit through frozen earlier features. The external comparison is primarily T-BPTT; approximate RTRL families are not run. Some no-normalization Atari runs diverge and are excluded from that ablation plot; CCN is worse on some games; features freeze; control, sparse outcomes, semantics, uncertainty, and changing user tasks are absent. **Disposition: `PILOT LATER` for one derived recurrent head only if P9 first proves history adds information.** ([review](../reviews/06-columnar-constructive-rtrl.md); [primary paper](https://www.jmlr.org/papers/volume24/23-0367/23-0367.pdf))

### 7. Reward-Respecting Subtasks (2023)

**What survives:** discovery bonus and parent utility should be separated; candidate macros should be modeled under the unchanged parent objective; primitives should remain available; temporal abstraction should be evaluated by downstream planning utility, not option loss.

**What fails:** "reward-respecting" means respecting one supplied scalar reward, not alignment, permission safety, or invariant user values. Hallway features are hand-selected. STOMP is sequential, not simultaneous. In the four-room result, actions-only ultimately slightly surpasses all option methods on the estimated-value proxy, whose maximization bias the authors acknowledge. Search-control and lifecycle costs are not matched. **Disposition: `PILOT LATER` as one shadow macro-action baseline after P10/P11, with hard masks and vector-outcome stress.** ([review](../reviews/07-reward-respecting-subtasks.md); [primary paper](https://doi.org/10.1016/j.artint.2023.104001))

### 8. The Alberta Plan (2023)

**What survives:** simplest-setting-first research order; separation of representation, prediction, control, model learning, planning, and temporal abstraction; finite compute; fast foreground versus slow background; one-step models before options.

**What fails:** this is a program, not a results paper. It reports no original experiment or integrated prototype. Its fine, uniform observation-action-scalar-reward stream is not a faithful model of irregular tool-mediated assistance. Literal transfer would create fictitious idle transitions, false neutral rewards, and unsafe scalarization. Automatic component replacement and option keyboards are proposals. **Disposition: `USE AS BASELINE` for research ordering; reject literal runtime adoption.** ([review](../reviews/08-alberta-plan.md); [primary paper](https://arxiv.org/pdf/2208.11173))

### 9. Meta-Learning Representations for Continual Learning (2019)

**What survives:** train and evaluate representations through the sequential update process that will actually be deployed; measure forward learning and damage to earlier tasks separately; representation priors and replay can be complementary.

**What fails:** OML meta-trains an encoder offline with repeated access to a stable same-family task distribution, then freezes the encoder and adapts only a head. Clean labels and block structure dominate the experiments; out-of-family transfer, changing ontology, sparse delayed outcomes, control, uncertainty, and online encoder learning are absent. The official implementation record later disclosed a major meta-gradient bug, making lineage and reruns essential. **Disposition: `DEFER`; first run a no-training stable-task-family audit, then at most a replay-only representation challenger.** ([review](../reviews/09-meta-learning-representations.md); [primary paper](https://papers.nips.cc/paper_files/paper/2019/file/f4dd765c12f2ef67f98f3558c282a9cd-Paper.pdf))

### 10. Horde (2011)

**What survives:** versioned GVF question semantics; question/answer separation; explicit target policy, cumulant, continuation/termination, and terminal outcome; a fixed independent prediction bank as a control.

**What fails:** the detailed multi-demon experiment has eight control demons, not an audited million-scale system. Every demon consumes the same dense exploratory stream. No learned routing, matched monolith, cross-demon interference study, composition experiment, planning system, causal module credit, or lifecycle exists. The convergence rhetoric is narrower than the fixed-step changing-control experiments. **Disposition: `USE AS BASELINE` for a fixed prediction bank; reject Horde as evidence for DR-17 beyond that bank.** ([review](../reviews/10-horde.md); [primary paper](http://www.incompleteideas.net/papers/horde-aamas-11.pdf))

### 11. Incremental Delta-Bar-Delta (1992)

**What survives:** the cleanest demonstrated prior for heterogeneous plasticity—per-feature step adaptation cuts error substantially versus shared-step LMS on one drifting linear problem and recovers near-oracle rates for permanently relevant versus irrelevant coordinates.

**What fails:** inputs are independent, equally scaled, dense, and immediately supervised; relevance membership never changes; cross-coordinate meta-derivatives are dropped; clipping is heuristic; instability appears at large settings; nonlinear and RL extensions are outside scope. The author explicitly does not claim IDBD is best or fastest. **Disposition: `USE AS BASELINE`, preferably through a normalized descendant, for one linear shadow head after P9.** ([review](../reviews/11-incremental-delta-bar-delta.md); [primary paper](http://www.incompleteideas.net/papers/sutton-92a.pdf))

## Compatibility matrix

| Mechanism or prior | Source evidence | Required source regime | Lucy regime conflict | Earliest admissible landing | Status now | Promotion boundary |
|---|---|---|---|---|---|---|
| Chronological, resource-matched evaluation | Big World, Alberta, CCN | Any ordered stream with measurable resources | None; deployment costs must be native rather than analytic | P6 | **ADOPT NOW** | Report performance-cost frontier, chronological and shuffled controls, and rare-slice effects |
| Raw experience plus curated evidence views | Lucy inference; essay exposes false dichotomy | Reconstructable raw events and versioned derived cases | Outcome joins may leak future information | P6/P9 | **ADOPT NOW** | Raw evidence immutable; derived view versioned; historical label reveal preserved |
| Versioned predictive questions | Horde/GVF | Observable cumulant, horizon, policy, termination, support | Many Lucy outcomes are pending, vector-valued, or not policy-supported | P7 | **ADOPT NOW** for semantics | Learning requires P9 support/observability pass; question version separate from learner |
| Hierarchical Bayesian graph predictor | Lucy incumbent, not selected by papers | Repeated typed transitions and useful graph structure | Graph may be non-Markov or add no predictive value | P10-A | **RETAIN AS INCUMBENT HYPOTHESIS** | Beat flat frequency/recency, direct supervision, hierarchy/analogy ablations, and improve decisions |
| Retrieval/cache tracking | Big World local hypothesis | Temporal coherence and recurrence within working-set horizon | Rare cross-day tasks may make recency harmful | P8/P9 then P11-A | **PILOT FIRST** | Tracker x order interaction; no rare/high-consequence regression; equal cost |
| IDBD / normalized meta-descent | IDBD, Step-size, 2026 essay | Small differentiable head; dense attributable scalar labels; stable units | Sparse/delayed labels, scale heterogeneity, feature correlation | P10-A baseline or P11-B | **USE AS BASELINE** | Beat tuned constant/NLMS/Adam, replay, periodic refit, Bayesian; survive scale and reversal stress |
| SwiftTD | SwiftTD | Meaningful clock/discount, regular scalar cumulant, fixed/on-policy stream | Irregular events, missing outcomes, off-policy actions, heterogeneous heads | P10-A narrow head | **USE AS BASELINE** | Beat normalized TD and direct/Bayesian controls; natural-delay and alternate-clock robustness |
| CCN recurrence | CCN | History-dependent dense prediction; staged frozen features | Sparse labels, drift, opaque state, stage sensitivity | P10-A challenger | **PILOT LATER** | P9 proves history value; beat feed-forward/T-BPTT/recency under native cost; derived state only |
| Fixed independent GVF bank | Horde | Shared stream supports every declared target policy and cumulant | Permission constraints and sparse support can make questions unidentified | P10-B | **USE AS BASELINE** | Support/ESS pass; beat direct predictors, flat multi-head, sham bank, and P10-A after D x state cost |
| Sparse module routing | No positive evidence in set | Fixed bank already useful; oracle routing headroom | Starvation, coordination cost, rare-module failure | P10-C | **DEFER** | Dense/rule/random/popularity/learned/oracle tournament; better Pareto frontier; no collapse |
| Outcome-linked local updates | Analogy from IDBD/Horde only | Valid module-level causal credit, stable bank/router, retention set | Exposure is not causation; delayed shared outcomes | P11-B | **DEFER** | Beat monolith update, per-group-plastic monolith, replay, periodic refit; unaffected-scope non-inferiority |
| Reward-respecting macro-actions | Reward-Respecting Subtasks | Narrow stable scalar utility, repeated reversible workflow, support, calibrated models | Vector outcomes, hard masks, delayed attribution, changing utility | P12-A | **PILOT LATER** | Beat primitives+NOOP, human/fixed macro, shortest-time, sham, and better search control on realized utility |
| OML representation | OML | Stable task family, dense labels, offline repeated meta-training, differentiable head | No established p(T), changing semantics, sparse delayed outcomes | P11-B/P13 | **DEFER** | Stage-0 eligibility; future-time and out-of-family win over pretraining, MAML-Rep, sparsity, replay |
| Typed one-pass composition | OaK/Horde proposals only | Useful fixed modules and causal typed dependencies | Joint error and semantics unvalidated | P12-B | **DEFER** | Beat independent bank, flat ensemble, permuted-edge control, equal-cost verifier |
| One extra recursive pass | No demonstrated support | P12-B passes; frozen one-pass failure family | Compounding error; predicted state may be mistaken for evidence | P12-C | **REJECT NOW** | Exactly one extra pass beats verifier and extra-compute controls; otherwise delete claim |
| Autonomous component lifecycle | OaK/Alberta proposal only | Reliable marginal contribution, complete dependencies, safe rollback | Self-protection, deletion, poisoning, governance failure | P13-B | **REJECT** as literature-derived mechanism | Human approval, canary, rollback, count/byte caps remain mandatory; no self-promotion |
| Uniform-clock scalar-reward actor-critic | Alberta target program | Natural clock, complete scalar reward, safe broad coverage | Irregular events, pending vector outcomes, permission masks | No authorized current phase | **REJECT** | Reopen only in a narrow domain where all assumptions are empirically satisfied |

## Phase-by-phase recommendations

### P6 — Experience and measurement foundation

**Keep phase order and current gate. Add measurement fields, not learners. Confidence: high.**

Add or derive:

- `target_available_at`, pending/censored/corrected/deleted status, attribution class, and update eligibility;
- event clock, wall-clock gap, burstiness, episode boundary, action propensity, and target-policy support;
- feature/target units, schema versions, and decision-time snapshots;
- primitive action duration, interruption/stopping reason, cumulative outcome/cost vector, terminal delta, and policy/utility version for future semi-Markov tests;
- performance-resource curves that include p50/p95 latency, CPU, peak RSS, persistent bytes, replay bytes, tuning trials, model calls, and growth.

Do not add IDBD state, TD traces, recurrent state, GVFs, options, modules, routers, or online updates. First resolve or explicitly isolate NF5, complete production turn instrumentation, and run the real P6 measurement fence.

### P7 — Portable memory and typed graph state

**Retain the graph as canonical semantics; keep predictive advantage falsifiable. Confidence: high on semantics, moderate on predictive structure.**

Add a versioned `PredictiveQuestion`-like contract separate from any learner: state scope, action/target policy, outcome dimension/cumulant, event or wall-time horizon, termination, censoring, utility version, and support requirements. Treat learned embeddings and recurrent features as derived artifacts with provenance, schema version, deletion propagation, and explicit `predicted` status.

Ensure `ActionSchema` can describe macro initiation, primitive policy/version, stopping, interruption, duration, reversibility, permission scope, and terminal delta. This is schema foresight only. Do not weaken typed state into a learned vector, and do not claim the graph is predictively superior before P10 ablations.

### P8 — Deterministic context and action baseline

**Strengthen it. Confidence: high.**

Freeze capacity-matched controls for later experiments: static/frequency retrieval, pure recency, transition-aware cache, and random replacement. Preserve `NOOP`, observe, retrieve, ask, defer, and execute as explicit alternatives. Feasibility and policy masks remain lexically prior to utility. Every later arm must receive identical pre-turn evidence, action set, model-call allowance, and resource budget.

This phase should produce a baseline difficult enough that learned methods cannot win by replacing an untuned retrieval or action policy.

### P9 — Consolidation and attributable transitions

**Make P9 the learner-eligibility gate for the entire P10-P13 tail. Confidence: high.**

Add a mandatory no-training report by target/task family:

- target availability, density, reveal delay, missingness, censoring, correction, deletion;
- attribution class and the fraction eligible for supervised, replay-supported, or experimental update;
- behavior-propensity calibration, action overlap, importance-ratio tails, and effective sample size;
- recurrence, drift, event-gap distribution, temporal coherence, and history incremental information;
- existence of a defensible scalar utility and event clock;
- existence of a stable task generator `p(T)` for any OML-like study;
- whether adaptation can occur faster than labels arrive or regimes change.

If the easiest on-behavior target cannot be reconstructed at historical availability time, stop all learner pilots. If intervention support is inadequate, mark off-policy evaluation unavailable. Missing remains pending; module exposure remains eligibility, not causal credit.

### P10-A — Calibrated graph-world-model incumbent

**Keep the Bayesian graph model first, but run an eligibility-conditioned tournament. Confidence: high on order; moderate on eventual winner.**

Baseline ladder:

1. persistence, frequency, recency, and direct supervision;
2. flat Bayesian and hierarchical graph Bayesian models;
3. graph hierarchy, analogy, and flat-feature ablations;
4. fixed GVF/Horde bank only where support exists;
5. normalized TD/SwiftTD only where a meaningful clock and cumulant exist;
6. IDBD/Autostep only for a small differentiable dense-enough head;
7. CCN only where history has measurable incremental value.

Every target requires proper score, calibration/coverage, delay error, downstream action/`NOOP` lift, rare-slice analysis, and total cost. A scalar TD or recurrent head is never "the world model." If direct supervision or the simple Bayesian arm matches a challenger, stop the challenger. If graph ablations do not hurt, keep graph semantics but drop the graph-specific predictive claim.

### P10-B / P10-C — Fixed modules and sparse routing

**Treat the branch as an explicit cancellation ladder. Confidence: high.**

P10-B must compare a fixed typed bank against:

- P10-A;
- independent direct predictors;
- a flat shared multi-head/monolithic model;
- equal-capacity sham partitions;
- a dense fixed Horde/GVF bank;
- a per-group-plastic monolith control.

No online updates, creation, retirement, composition, or recursion are allowed. Only a system-level improvement in calibration, decision utility, adaptation, retention, or total cost opens P10-C.

P10-C then freezes the bank and compares dense, fixed-rule, random, popularity, learned, and oracle-bracketed routing. If oracle routing has no headroom, cancel routing before building a learner. If the learned router collapses, starves rare modules, or loses after coordination cost, return permanently to the fixed bank or P10-A.

### P11-A / P11-B — Learned retrieval, action merit, and local updates

**Adaptive retrieval comes before adaptive weights. Confidence: high.**

P11-A first compares frozen model plus transition-aware retrieval, periodic isolated refit, selective replay, and causal online updating under identical reveal times and total cost. Learned action merit remains shadow-only and requires propensity-aware evaluation, estimator agreement, safe information actions, and explicit `NOOP`.

P11-B may test one declared differentiable update rule only after modules and routing independently pass. Include frozen, full-monolith update, per-group-plastic monolith, replay, periodic refit, tuned constant step, NLMS, Adam/RMSProp, raw IDBD, and normalized meta-descent. Stress natural delay/density, scale, correlated features, relevance reversal, task order, poisoned/deleted evidence, and unaffected-scope retention. If retrieval or periodic refit matches online weights, reject live continual updating.

### P12-A / P12-B / P12-C — Planning, composition, and recursion

**Keep one-step action-versus-`NOOP` first. Confidence: high.**

Only after P10 calibration and P11 shadow policy gates should P12-A add narrow reversible macros. Compare primitives+`NOOP`, human-declared macro, shortest-time macro, reward-respecting option, bonus-removed/sham option, prioritized primitive search, and oracle bracket. Retain the full outcome vector; evaluate several preregistered utility projections; apply policy masks to every actual and imagined primitive step. Realized held-out utility/regret and model calibration matter; backup speed does not suffice.

P12-B is not supported by this literature. It must compare independent bank, flat ensemble, typed DAG, permuted-edge/sham DAG, and equal-cost verifier. P12-C remains rejected unless one frozen failure family survives P12-B and exactly one extra pass beats both verifier and extra-compute-without-recursion controls. Failure deletes the recursive claim.

### P13-A / P13-B — Governed improvement

**Do not change authority. Confidence: high.**

The papers add artifacts to lineage—optimizer state, question definitions, utility projections, task generators, checkpoints, support diagnostics, and dependency graphs—but no authority. Human approval, held-out evaluation, canary, rollback, bounded growth, deletion propagation, and no self-promotion remain mandatory. Small step size, low routing frequency, or low selection frequency is never enough to delete a component.

## Proposed roadmap corrections

These are documentation/spec corrections for the next authorized planning pass, not phase advancement.

1. **Add a P9 `LearnerEligibilityReport`.** Make it a hard prerequisite for every P10+ target/mechanism pair. It must be allowed to conclude `INELIGIBLE`, `OFF_POLICY_UNIDENTIFIED`, `NO_STABLE_CLOCK`, `NO_STABLE_TASK_FAMILY`, or `UNDERPOWERED`.
2. **Move the first direct continual-learning test to retrieval.** Freeze the chronological-cache interaction before any online weight study. A null tracker x order interaction weakens the central temporal-coherence premise at very low cost.
3. **Explicitly separate canonical graph value from predictive graph value.** P7 can pass for semantic, deletion, and governance reasons even if P10 graph hierarchy adds no prediction lift. Do not let product-contract value bootstrap a world-model claim.
4. **Add an eligibility-conditioned P10 baseline ladder.** Do not run every mechanism. A target enters TD, recurrence, GVF, or meta-plasticity arms only if its clock, support, history dependence, and label process qualify.
5. **Add three permanent negative controls to DR-17.** A flat shared multi-head/monolith, equal-capacity sham partitions, and a per-group-plastic monolith must persist through relevant rungs.
6. **Add an oracle-headroom gate before learned routing.** If oracle routing cannot improve the frozen bank at the serving budget, cancel P10-C without training a router.
7. **Define local-update credit separately from activation.** `module_was_active` may establish exposure, never causal eligibility. P11-B requires replay-supported or experimental credit, or it does not run.
8. **Add utility-projection sensitivity before macro-action learning.** If plausible projections reverse option ranking or hide Pareto regressions, no general reward-respecting option is eligible.
9. **Make total lifecycle cost a first-class metric.** Tuning, ingestion, update, serving, storage, replay, serialization, routing, evaluation, canary, rollback, and deletion cost all count.
10. **Keep the immediate runway untouched.** NF5 and the P6 production measurement remain ahead of all research-derived learner construction.

## Experimental program

### Common preregistration constitution

Before any model result is inspected, freeze:

- one immutable chronological archive snapshot and its deletion/correction state;
- event and label-availability times;
- training prefix, validation block, untouched final time block, and task/user/environment slices;
- primary metric, minimum useful effect, non-inferiority floors, and rare/high-consequence gates;
- the same input evidence, action set, outcome definitions, and utility/policy versions for all arms;
- an equal hyperparameter-search budget per arm and a report of every attempted configuration;
- two cost views: equal algorithmic opportunity and equal total deployment resources;
- native resource ceilings derived from the passed P6 lane, denoted `B_serve` (p95 latency, CPU/RSS, bytes, calls, USD) and `B_update` (background update budget and persistent growth);
- zero live external exploration unless a later phase separately authorizes it;
- block-bootstrap, episode, or project-cluster uncertainty rather than IID intervals over adjacent events.

No experiment may weaken P6 budgets to make a challenger pass. If exact numeric serving budgets are not yet established, the experiment is `NOT READY`; relative cost accounting is not a substitute for the production gate.

### Experiment 0 — Finish and characterize the measuring instrument

**Hypothesis:** P6 can reconstruct production turns, costs, outcomes, corrections, deletion, and historical availability without violating latency/reliability gates.

**Procedure and baselines:** resolve or explicitly isolate NF5; complete production `turn-runtime` instrumentation; run the real 20-warmup/200-pair lane and required repeated regressions; compare archived reconstruction with source events.

**Metrics:** deterministic replay identity, missing event rate, join error, p50/p95 latency, CPU/RSS, bytes per event, restart/idempotency, deletion correctness, paired usefulness.

**Budget:** existing P6 and NF5 budgets; no learner state; no training.

**Stop rule:** any integrity failure, repeated resource-gate miss, or unresolved production-path gap blocks Experiments 1–10.

### Experiment 1 — No-training learner-eligibility audit

**Hypothesis H1:** at least one common target has sufficient historical labels, attribution, recurrence, and adaptation horizon to support a causal prediction experiment.

**Procedure:** report target availability, delay, pending/censoring/correction/deletion, attribution, recurrence, drift, event-clock candidates, action overlap, propensity calibration, importance-ratio tails, ESS, history value, and stable task-family evidence for several candidate targets. No model is trained.

**Budget:** one frozen archive scan; bounded derived reports only; zero provider calls and zero action effects.

**Pass:** at least one target meets preregistered minimum support and label-delay requirements without imputation.

**Stop:** if the easiest on-behavior target is not reconstructable, stop all learner work and improve P6/P9. If intervention ESS or propensities fail, block off-policy/action evaluation for that target.

### Experiment 2 — Chronological-cache interaction

**Hypothesis H2:** temporal coherence, not generic cache quality, makes causal tracking useful.

**Arms:** static/frequency, pure recency, transition-aware cache, capacity-matched random replacement. Repeat in original order, block-preserving shuffle, and full shuffle.

**Metrics:** proper next-event/outcome score, calibration, retrieval utility, action/`NOOP` shadow lift, tracker x order interaction, rare-task retention, bytes, p95 latency.

**Budget:** identical working-set bytes and `B_serve`; no weight updates; one frozen base model/context builder.

**Pass:** improvement exceeds the frozen minimum useful effect and its block-bootstrap interval excludes zero; the advantage materially contracts under temporal shuffle; rare/high-consequence non-inferiority passes.

**Stop:** no interaction means no temporal-coherence claim and no online-weight experiment justified by Big World. A main effect that survives shuffling is only a cache-policy result.

### Experiment 3 — One eligible scalar-head tournament

**Hypothesis H3:** an online adaptive predictor adds value beyond direct, Bayesian, retrieval, and periodic controls under natural reveal times.

**Arms:** frequency/recency; direct supervised predictor; Bayesian marginal; fixed-step SGD/LMS; NLMS; Adam/RMSProp; raw IDBD; normalized meta-descent/Autostep; scalar True Online TD; normalized TD; SwiftTD; selective replay; periodic isolated refit. Include only TD arms if clock/cumulant eligibility passes.

**Stress cells:** natural versus immediate-label oracle; natural versus thinned feedback; scale 0.1/1/10; correlated features; relevance reversal; alternate event clock; stable and shifted blocks; pending outcomes excluded, never zero-filled.

**Metrics:** prequential log/Brier/squared score as appropriate; calibration/coverage; adaptation regret; samples-to-recovery; stable and rare-slice retention; step-size/trace diagnostics; update/inference p50/p95; persistent/replay bytes; full tuning cost; shadow decision lift.

**Budget:** same reveal schedule and tuning configurations per arm; `B_serve` and `B_update`; independent state per heterogeneous head.

**Pass:** one arm beats simple/Bayesian and periodic/replay controls on proper score and calibration by the minimum useful effect, survives natural delay/scale/shift, and improves the frozen downstream decision.

**Stop:** if simple/Bayesian/periodic wins, stop online meta-plasticity for this target. If gains occur only with immediate labels, fence the method out of natural personal outcomes. If semantics-preserving rescaling changes the winner, reject unnormalized production use.

### Experiment 4 — History-value and recurrent-head tournament

**Hypothesis H4:** past event order contains predictive information beyond typed current state and cheap recency features, and CCN is a cost-effective way to use it.

**Prerequisite:** Experiment 1 shows history information; Experiment 3 leaves material headroom.

**Arms:** typed current state; feed-forward head; hand-built recency/history features; dense LSTM with several T-BPTT windows; Columnar; Constructive; CCN; trustworthy approximate-RTRL arm; tiny exact-RTRL oracle where feasible.

**Ablations:** shuffled order, no normalization, sham columns, fixed/adaptive stage boundary, frozen-feature reset after shift, equal-capacity and equal-cost views.

**Metrics:** proper prequential score, calibration, shift recovery, stable-slice retention, history incremental information, trace/state bytes, native p95 latency, shadow decision lift.

**Budget:** same `B_serve`/`B_update`, training history, feature view, and tuning count; no canonical writes.

**Stop:** feed-forward/recency/Bayesian match, order shuffle leaves advantage unchanged, frozen features fail after drift, or decision lift is null. A pass promotes one derived head only.

### Experiment 5 — Fixed-bank factorization

**Hypothesis H5:** explicit factorization improves calibrated system decisions or cost beyond a matched monolith, not merely local head scores.

**Prerequisite:** P10-A passes on several eligible questions.

**Arms:** P10-A; direct per-question predictors; flat shared multi-head/monolith; equal-capacity sham partitions; fixed dense Horde/GVF bank; fixed typed module bank; per-group-plastic monolith control. No learned router or local updates.

**Metrics:** per-question and joint proper scores, calibration, abstention, marginal decision lift, interference, adaptation, rare-question retention, D x state bytes, update/serving cost, serialization/replay/governance overhead.

**Budget:** equal total parameters/storage/update compute and a second equal-serving-cost view; all banks frozen in structure.

**Pass:** typed factorization improves a preregistered system endpoint or Pareto frontier over monolith, sham, fixed GVF, and P10-A, with full overhead charged.

**Stop:** no endpoint gain cancels P10-C, P11-B, P12-B/C, and P13-B modular claims. Retain P10-A.

### Experiment 6 — Sparse routing

**Hypothesis H6:** only a subset of the proven fixed bank is needed per case, and learned selection beats simple routing after total cost.

**Arms:** dense, fixed-rule, random, popularity, learned, and oracle routing over the unchanged fixed bank; no module updates.

**Metrics:** endpoint score/calibration, cost frontier, oracle headroom, router precision/coverage, abstention, rare-module starvation, collapse/concentration, p95 latency, routing receipts.

**Budget:** same bank and evidence; learned router gets no extra module capacity; `B_serve` includes router cost.

**Stop:** no oracle headroom cancels training. Learned routing must beat rule/popularity and dense frontiers without starvation. Otherwise keep dense/fixed routing and cancel localized-update dependence on P10-C.

### Experiment 7 — Localized-update tournament

**Hypothesis H7:** outcome-linked local updates recover faster after local drift without harming unaffected capabilities, beyond optimizer locality and replay.

**Prerequisite:** Experiments 5 and 6 pass; replay-supported or experimental module credit exists.

**Arms:** frozen; full-monolith update; indiscriminate replay; selective replay; periodic refit; per-group-plastic monolith; raw IDBD local update; normalized meta-descent local update. Freeze router, composer, and action policy.

**Stress:** natural delay/density, delay shuffle, scale, correlated features, relevance reversal, poison, deletion, task order, shared-outcome ambiguity.

**Metrics:** prequential loss, recovery samples/time, unaffected-scope non-inferiority, forgetting, calibration, update cost, rollback/deletion correctness.

**Budget:** identical revealed outcomes and retained-suite evaluations; `B_update`; complete version snapshot per update rule.

**Stop:** exposure without causal credit blocks the test. Periodic/replay or per-group monolith match cancels the local-module claim. Any material unaffected-scope or permission-sensitive regression rejects live local updates.

### Experiment 8 — Replay-only macro-action shadow tournament

**Hypothesis H8:** a narrow reward-aware macro improves realized decisions over primitives, fixed macros, and better search control after full lifecycle cost.

**Prerequisite:** calibrated P10-A, green P11-A shadow selector, narrow reversible workflow, support, interruption semantics, and defensible versioned utility.

**Arms:** primitives+`NOOP`; human macro; shortest-time macro; reward-respecting option; bonus-removed/sham option; prioritized primitive search; oracle option/model bracket.

**Metrics:** realized held-out utility/regret, action/`NOOP` advantage, terminal-delta/duration/outcome/cost calibration, policy interruptions, utility-projection reversals, per-dimension Pareto regressions, model exploitation, full discovery/model/storage/latency cost and amortization horizon.

**Budget:** identical model class, support, planning backups, state sampler, utility version, and `B_serve`; no live exploration.

**Stop:** no stable scalar utility, insufficient support/attribution, any hard-policy violation, pending-outcome imputation, fixed macro/prioritized search match, or lifecycle cost not amortized. A pass authorizes only the narrow macro family.

### Experiment 9 — OML eligibility and representation tournament

**Hypothesis H9:** a stable task family exists and a sequentially aware offline representation improves adaptation and retention beyond ordinary pretraining and replay.

**Stage 0:** without training, establish stable `p(T)`, enough attributable labels for disjoint meta-train/validation/future-time task families, a meaningful differentiable head, and an out-of-family failure slice.

**Stage 1 arms:** typed/raw features; random encoder; IID pretraining; sparsity regularization; MAML-Rep; OML; replay; OML+replay.

**Metrics:** prequential proper score/calibration, samples-to-threshold, forward transfer, backward forgetting, hidden/interleaved-boundary performance, future-time and out-of-family performance, meta-training plus serving cost, downstream shadow lift.

**Budget:** equal architecture/search/replay budget; full code/checkpoint lineage; no online encoder mutation.

**Stop:** no stable task family or labels ends the study at Stage 0. Ordinary pretraining/raw features/replay match, or gains vanish out of family/future time, rejects OML for Lucy.

### Experiment 10 — Typed composition and one-extra-pass falsification

**Hypothesis H10a:** typed dependencies add decision value beyond independent or flat combination.  
**Hypothesis H10b:** exactly one additional pass repairs a frozen one-pass failure more efficiently than an equal-cost verifier or generic extra compute.

**Prerequisite:** fixed modules and P12-A independently pass.

**Arms for H10a:** independent bank, flat ensemble, typed DAG, permuted/shuffled dependency edges, equal-cost verifier.

**Arms for H10b:** one-pass typed DAG, exactly two passes, one pass plus equal generic compute, one pass plus verifier, shuffled first-pass outputs.

**Metrics:** joint calibration, decision lift, value-aware error, dependency error attribution, model-exploitation failures, cost/latency, predicted-versus-observed boundary violations.

**Budget:** unchanged evidence and module bank; exactly one optional extra pass; no canonical writes.

**Stop:** H10a failure cancels recursion. H10b must beat verifier and extra-compute controls on the frozen failure family. Otherwise delete "recursive" from the capability claim permanently.

## Risks and mitigations

| Risk | Why it is material | Required mitigation / stop rule |
|---|---|---|
| Label leakage | Delayed outcomes can be joined into earlier features or tuning decisions | Historical availability timestamps, decision-time snapshots, untouched final block, deterministic replay audits |
| Reward collapse | Scalarization can hide privacy, interruption, cost, reversibility, or correctness regressions | Canonical `OutcomeVector`, versioned utility projections, per-dimension reports, hard masks outside utility |
| Off-policy identification failure | Unchosen consequential actions lack support | Propensity calibration, overlap, importance ratios, ESS; report unavailable rather than extrapolate |
| Temporal mis-specification | Turn, event, task, and wall-clock returns differ | Event-index, wall-bin, and semi-Markov sensitivity; no promotion if clock choice reverses conclusions |
| Graph ontology lock-in | Typed structure may encode wrong abstractions | Flat/hierarchy/analogy ablations; keep graph as semantic contract even if predictive claim fails |
| Correlated evidence inflation | OaK sources share authors and mechanisms | Cluster evidence; do not count essays as replications of cited component papers |
| Optimizer scale fragility | Raw IDBD/TD meta-steps depend on units and correlated features | Normalized controls, rescaling stress, independent target state, effective-step diagnostics |
| Recurrent staleness | CCN freezes features and uses sensitive stage schedules | Frozen-reset/adaptive-stage ablations; derived-state only; stop on drift failure |
| Router starvation | Sparse routing can erase rare-module learning/evidence | Oracle headroom first; coverage and starvation floors; fixed/dense fallback |
| False local credit | Active module is blamed or rewarded for shared delayed outcome | Replay-supported/experimental credit only; exposure logged separately |
| Composition overconfidence | Marginally calibrated modules can be jointly wrong | Joint calibration, permuted-edge and verifier controls, model-exploitation gallery |
| Lifecycle self-protection | Learned components can optimize the metrics deciding their survival | External held-out evaluator, immutable lineage, human approval, rollback, no self-promotion |
| Average gains hide rare harm | Personal-agent risk is concentrated in low-frequency actions | Rare/high-consequence non-inferiority gates; zero hard-policy violations |
| Opportunity-cost drift | Learner work can displace production reliability | NF5/P6 remain schedule gates; failed eligibility cancels downstream construction |

## Rejected interpretations

1. **"The papers validate Lucy's architecture."** Rejected. They validate narrow mechanisms and research principles, not Lucy, graph models, or end-to-end OaK.
2. **"Eleven sources independently agree."** Rejected. The OaK vision cluster and meta-step lineage are heavily correlated.
3. **"Learning from experience beats curated datasets."** Rejected as untested. Lucy should curate versioned evidence views from raw experience.
4. **"A large Experience Archive implies online learning is ready."** Rejected. Eligibility is an empirical property of each target.
5. **"Big World implies continual weights, modules, or planning."** Rejected. Retrieval, compression, rules, or small sufficient state are equally compatible.
6. **"Horde validates DR-17."** Rejected beyond the fixed independent-bank control. It does not validate routing, composition, causal local updates, or lifecycle.
7. **"CCN columns are Lucy modules."** Rejected. They are restricted scalar recurrent cells, not semantic governed predictors.
8. **"Exact CCN gradients mean exact dense-RNN learning."** Rejected. Exactness holds for the allowed plastic computation graph.
9. **"IDBD step size is feature importance or causal credit."** Rejected. It is basis-, scale-, correlation-, target-, and history-dependent optimizer state.
10. **"SwiftTD is a world model or safe controller."** Rejected. It is a scalar fixed-policy prediction method without uncertainty, action models, or safety authority.
11. **"Reward-respecting means aligned or permission-safe."** Rejected. It respects one supplied scalar reward; hard constraints remain external.
12. **"OML demonstrates continual representation learning."** Rejected. The encoder is meta-trained offline on repeated same-family tasks and frozen online.
13. **"Options or an option keyboard validate typed composition."** Rejected. No reviewed source demonstrates Lucy-style composition.
14. **"A recursive predictive network is supported."** Rejected. No reviewed experiment validates it; P12-C remains a future one-extra-pass falsification only.
15. **"Meta-learning or lifecycle scores can authorize self-improvement."** Rejected. Algorithms supply no governance authority.
16. **"Null or not-run evidence is neutral."** Rejected. Missing comparisons, unrun target regimes, and current phase ineligibility sharply constrain what may be claimed.

## Evidence that would change this verdict

The verdict should become more favorable if a frozen Lucy corpus shows all of the following:

1. at least one important target has high historical observability, timely labels, defensible attribution, recurrence, and support;
2. temporal tracking shows a preregistered tracker x order interaction beyond generic cache quality;
3. graph hierarchy or analogy improves untouched-time calibration and downstream decisions beyond flat/simple controls;
4. online adaptive prediction beats retrieval, periodic refit, replay, direct supervision, and Bayesian controls under natural delays and total cost;
5. a fixed typed module bank beats a monolith, sham partitions, and fixed GVF bank on a system endpoint;
6. oracle routing shows material headroom and a learned router captures it without starvation;
7. outcome-linked local updates improve recovery while unaffected capabilities meet non-inferiority floors;
8. macro-actions improve realized utility across plausible projections after lifecycle cost and zero policy violations;
9. typed composition beats flat combination and an equal-cost verifier; and
10. every positive result reproduces across separated chronological blocks or task families with complete lineage.

The verdict should become more negative if P9 finds no eligible targets, if temporal-order interactions are null, if flat/simple controls match graph models, if periodic updates match live weights, or if coordination/governance costs reverse modular gains. Any of those results should delete dependent roadmap claims rather than trigger a search for a more favorable benchmark.

## Final prioritized actions

1. **Resolve or explicitly isolate NF5 and finish P6 production-path measurement.** This is the only immediate implementation priority affected by none of the papers.
2. **Specify and produce the P9 `LearnerEligibilityReport`.** Make ineligibility an accepted first-class result.
3. **Freeze the P8 retrieval/cache controls and run the chronological-cache interaction before online weights.** This is the cheapest decisive test of the most transferable Big World premise.
4. **Clarify the P7/P10 claim boundary:** graph state is canonical for semantics; graph predictive superiority remains an ablated hypothesis.
5. **Amend the P10-A evaluation matrix with the conditional baseline ladder.** Add mechanisms only when their target assumptions pass.
6. **Strengthen DR-17 with monolith, sham-partition, fixed-GVF, and per-group-plastic controls plus an oracle-routing gate.** Do not build the optional branch until P10-A passes.
7. **Keep adaptive retrieval, replay, and periodic isolated refits ahead of live parameter updates.** Reject live weights if simpler adaptation matches them.
8. **Retain SwiftTD, normalized meta-descent/IDBD, CCN, Horde, reward-respecting options, and OML as named bounded controls—not roadmap commitments.**
9. **Preserve one-step planning and vector outcomes.** Do not import uniform-clock scalar-reward RL or temporal abstraction early.
10. **Keep P13 authority unchanged.** No learned artifact may write canon, execute outside policy, promote itself, or decide its own survival.

## Bottom line

Lucy is pointed in a defensible direction, but the evidence supports the **method of getting there** more than the destination. The strongest research-backed assets are chronological measurement, explicit question semantics, strong simple baselines, resource matching, prequential evaluation, narrow adaptive-prediction controls, and terminal stop rules. The graph-world model is a reasonable incumbent hypothesis. The modular challenger is an admissible experimental branch. Neither is established by this literature.

The most likely useful transfer is modest: better archive characterization, adaptive retrieval, calibrated narrow prediction heads, and stronger negative controls. The most likely mistake would be to interpret that modest evidence as a mandate for continual RL or modular self-improvement. Lucy should remain willing to discover that the best personal agent is a user-owned semantic archive, deterministic action gate, bounded retrieval system, calibrated simple predictor, and human-governed periodic improvement loop. The current roadmap is valid precisely because it can end there.

**Final confidence:** high on evidence classification, phase order, and adoption boundaries; moderate on the graph-world-model as the best P10 incumbent; low-to-moderate on any future online-learning gain; low/unsupported for modular continual intelligence, recursive composition, or autonomous improvement.
