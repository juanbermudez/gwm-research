# Cross-paper priors applicable to Lucy

**Synthesis date:** 2026-07-15  
**Evidence set:** eleven completed reviews, their cited primary sources, `project-direction.md`, and the canonical Lucy `STATE`, `REQUIREMENTS`, guide phase ledger, `cognitive-runtime-design`, and P6 implementation spec  
**Overall verdict:** **Lucy’s direction is valid, but only conditionally.** The phase order and governance are stronger than the research program that inspired them. The research does not establish that Lucy’s eventual experience stream will support online TD learning, recurrent state construction, meta-learned representations, modular local updates, temporal abstraction, or recursive composition. Those remain hypotheses whose eligibility must be measured before their algorithms are compared.  
**Confidence:** high on the evidence boundary and P6–P9 ordering; moderate on the usefulness of any post-P9 prediction mechanism; low or unsupported for production online learning, autonomous exploration, modular continual intelligence, or self-improvement.

## 1. Executive conclusion

The strongest conclusion is negative: the reviewed literature is much less direct evidence for Lucy’s P10–P13 destination than its shared vocabulary suggests.

The OaK Architecture, the Big World essay, and the Alberta Plan are architectural or programmatic arguments. None reports an end-to-end OaK system, a matched architecture comparison, or a personal-agent deployment. The mechanism papers establish narrower results in regimes unlike Lucy’s: dense or immediately available scalar targets; regular sensorimotor steps; fixed policies or deliberately exploratory behavior; hand-chosen features or task families; low-dimensional linear prediction; controlled gridworlds; or offline meta-training. Their results justify controls and future pilots, not capability claims.

Lucy’s current mandatory order remains the right one:

`P6 measurement → P7 typed state → P8 deterministic action/NOOP → P9 attribution → P10-A calibrated prediction → P11-A learned merit → P12-A bounded planning → P13-A governed improvement`

The research makes that order stricter in four ways:

1. **Eligibility before algorithm choice.** Before any continual learner is built, Lucy must measure target density, outcome delay, missingness, censoring, attribution class, event-time coherence, target-policy support, propensity quality, and whether history adds predictive information.
2. **Retrieval adaptation before weight adaptation.** The cheapest direct test of “learning from experience” is a chronological, capacity-matched retrieval/cache experiment. If frozen models plus causal retrieval match online updates, online parameter learning has not earned its governance and failure cost.
3. **A mechanism tournament, not an OaK implementation.** If a narrow target is eligible, compare frequency/recency, direct supervision, the Bayesian incumbent, normalized linear adaptation, TD/GVF, recurrent prediction, replay, and periodic refitting under one chronological reveal schedule and total-cost budget. No paper establishes the presumptive winner for Lucy.
4. **Every architectural analogy gets a negative control.** Horde is the fixed independent-bank control, not proof of sparse routing; CCN is a restricted recurrent-head control, not proof of semantic modules; IDBD is a localized-plasticity control, not causal credit; reward-respecting subtasks are a macro-action control, not safe hierarchy; OML is a replay-trained representation control, not continual representation learning.

No paper changes the immediate runway. Native NF5 remains red, P6 production-path instrumentation remains incomplete, and the real 20-warmup/200-pair measurement has not passed. Research-derived learner work must not displace those blockers.

## 2. Evidence independence and correlation

Treating the eleven items as eleven independent votes would be a serious error.

| Evidence cluster | Items | Dependence | Synthesis treatment |
|---|---|---|---|
| **OaK vision/program cluster** | Learning from Experience, OaK Architecture, Big World, Alberta Plan | Shared authors, premises, vocabulary, and citations. OaK largely composes mechanisms from the other reviewed work. | Count as one correlated research program. Use it to generate hypotheses and ordering principles, not posterior confidence by repetition. |
| **Meta-step-size lineage** | IDBD, Step-size Optimization, SwiftTD, Learning from Experience | Step-size Optimization analyzes IDBD; SwiftTD extends the same meta-plasticity lineage to true-online TD; the Oak essay uses IDBD/NetworkIDBD as its key mechanism. | Evidence accumulates for the narrow claim that heterogeneous plasticity can help certain online predictors. It does not independently accumulate for causal credit, deep continual learning, or OaK. |
| **Continual recurrent prediction** | CCN, Big World, Alberta/OaK | Big World and OaK cite CCN as evidence for constrained online recurrence. | Count CCN’s experiments once. The essays add interpretation, not replication. |
| **GVF/temporal-abstraction lineage** | Horde, Reward-Respecting Subtasks, Alberta/OaK | Alberta/OaK explicitly build from GVFs, STOMP, options, and Horde-like parallel questions. | Separate demonstrated fixed-bank prediction/control from proposed composition and architecture. |
| **Representation meta-learning** | OML | Empirically distinct from the Alberta/OaK mechanism chain, though authored within the same research community. | Treat as independent evidence for same-family offline representation meta-learning, with its deployment and task-family limits intact. |

This correlation matters most for the broadest claim. There is no convergent, independent empirical confirmation that an OaK-style agent learns general intelligence from ordinary experience. There are several related demonstrations that carefully constrained online prediction mechanisms can outperform selected baselines.

## 3. Vision versus demonstrated mechanism evidence

### 3.1 Architectural vision and research programs

| Source | Epistemic status | What is useful | What is not established |
|---|---|---|---|
| **The OaK Architecture** | Architectural vision reconstructed from a talk and its mechanism lineage; no end-to-end implementation or benchmark. | Separation of prediction, options, models, planning, and resource-governed inventory; semi-Markov model questions; matched component tests. | Superintelligence, autonomous feature discovery, stable all-at-once continual updates, option-keyboard composition, safe automatic replacement, or superiority to Lucy’s simple incumbent. |
| **The Big World Hypothesis** | Broad heuristic/advocacy claim with indirect evidence and discriminating predictions, not a general falsified-or-confirmed law. | Resource envelopes, capacity sweeps, temporal-coherence tests, chronological versus shuffled controls, performance-cost frontiers. | A specific architecture, modules, online weights, recurrent networks, safe exploration, or self-improvement. |
| **The Alberta Plan** | A twelve-stage research program, not an empirical result paper. | Simplest-setting-first research order; distinguish representation, prediction, control, model learning, planning, and temporal abstraction; finite compute; fast foreground versus slow background. | Literal uniform-time scalar-reward transplantation, empirical support for Oak/STOMP, or autonomous component lifecycle. |
| **Learning from Experience essay** | An essay with two qualitative synthetic demonstrations and insufficient method disclosure. | Warning against indiscriminate plasticity; future per-feature/per-group adaptive-step controls. | Its title claim, a curated-versus-experience comparison, meaningful continual nonstationarity, action learning, or deep NetworkIDBD superiority. |

### 3.2 Peer-reviewed mechanism evidence

| Mechanism | Demonstrated claim | Critical transfer break |
|---|---|---|
| **IDBD / normalized meta-step adaptation** | Per-feature meta-gradient plasticity beats tuned shared-step LMS on a constructed drifting linear task; later work shows objective-aligned step adaptation can outperform normalization-only optimizers on simple online problems. | Immediate dense scalar targets; severe scale sensitivity; diagonal approximation; no causal, delayed, off-policy, nonlinear, or multi-objective result. |
| **SwiftTD** | On fixed-policy Atari value-prediction streams, SwiftTD beats scalar-step True Online TD on nearly all reported games; bound/decay improve the Pong sensitivity surface. | No convergence theorem for SwiftTD; no off-policy/control result; regular scalar cumulants, fixed event clock, binary features, per-game tuning, no missing feedback. |
| **CCN** | Exact forward recurrent credit over a restricted/frozen graph can beat tuned truncated BPTT under analytical per-step operation budgets on trace patterning and most fixed-policy Atari predictions. | Exactness is for a restricted computation graph; features freeze; operation counts are not deployment latency; no control, sparse outcomes, semantics, uncertainty, or nonstationary personal-agent study. |
| **Reward-respecting subtasks** | Given hand-selected attainment features, reward-respecting options can accelerate early planning in small gridworlds while primitives preserve the parent optimum in the exact formulation. | One scalar reward, broad random support, hand-selected bottlenecks, no hard masks, no delayed causal attribution, incomplete lifecycle cost, and actions-only can eventually be best. |
| **Horde/GVFs** | Separate, manually declared policy-contingent scalar questions can share a dense exploratory behavior stream and learn useful real-time predictions and small control policies. | Dense 30–500 ms sensor data, engineered cumulants, deliberate random behavior, no matched monolith, no router, no composition, weak calibration evidence, and restrictive off-policy assumptions. |
| **OML** | An offline encoder meta-trained through ordered online head updates reduces same-family class/function interference and can complement replay. | The encoder is trained offline with repeated task-family access and frozen at deployment; clean labels/boundaries and closed task families; post-publication meta-gradient bug; no out-of-family or causal decision evidence. |

The correct scientific posture is therefore **selective adoption of experimental discipline plus conditional mechanism pilots**.

## 4. Mechanism-to-Lucy matrix

Status means what Lucy should do at the current documented checkpoint, not whether the mechanism is interesting in the abstract.

| Mechanism / source | Demonstrated claim | Lucy phase / requirement | Transfer assumptions | Adoption boundary | Status | Confidence |
|---|---|---|---|---|---|---|
| Chronological, reconstructable experience before learning — Alberta Plan; OaK program | Programmatic ordering, not an experiment; component questions become more falsifiable when isolated early. | P6 E1–E6; P9 CON1–CON8; L1–L8; M1–M3 | Actual event and label times can be reconstructed without leakage. | Preserve raw evidence and derived training views separately; no learning or phase advance. | **ADOPT NOW** | High |
| Resource-constrained, temporally coherent tracking — Big World | Indirect evidence suggests tracking can help under bounded capacity; no Lucy result. | P6/N2–N5; P9; P11-A | User activity has measurable recurrence within the useful working-set horizon. | Adopt only the chronological-vs-shuffled test and performance-cost frontier, not a tracker. | **ADOPT NOW** | High on test; moderate on mechanism |
| Selective per-feature plasticity — IDBD; Learning from Experience; Step-size Optimization | Linear predictors can suppress distractors and track changing relevant coordinates better than selected shared-step/normalization baselines. | Future P10-A scalar head; P11-B WM11 | Dense enough attributable scalar labels; stable features/units; adaptation faster than regime change. | Shadow/replay only; normalized meta-descent serious arm; never semantic importance or causal credit. | **USE AS BASELINE** | Moderate |
| SwiftTD true-online adaptive TD | Strong fixed-policy Atari scalar-prediction result against scalar-step True Online TD; robustness within tested sweep. | P10-A narrow temporal head | Meaningful event clock/discount; regular observed cumulant; on-policy or valid target support; sparse feature traces remain bounded. | One independent head after P9; compare against Bayesian, direct supervised, frequency/recency, normalized TD, and periodic replay. | **USE AS BASELINE** | Moderate-low transfer |
| CCN restricted exact recurrent credit | Restricted/frozen recurrent architecture beats T-BPTT under paper’s operation budgets on two prediction families. | P10-A challenger; P10-B structural control | History adds information beyond typed state/recency; label stream is frequent; frozen features tolerate drift. | Derived prediction only; measured native cost; include feed-forward, T-BPTT, approximate-RTRL, shuffle, and frozen-feature-reset controls. | **PILOT LATER** | Moderate |
| GVF question semantics — Horde | Explicit target-policy/cumulant/horizon questions give interpretable temporally extended predictions. | P7 semantic contracts; P10-A | A question has observable cumulant, termination, clock, and sufficient support. | Adopt semantic versioning only. Any learned GVF is a separate later pilot after support audit. | **ADOPT NOW** | High |
| Fixed independent GVF bank — Horde | Several independent questions/control demons can learn from one dense, exploratory stream. | P10-B WM9; required DR-17 controls | Shared logs cover each target policy with acceptable ratios/ESS and targets are reconstructable. | Fixed dense bank only; compare direct predictors, sham partition, flat multi-head/monolith, and P10-A; charge D×state cost. | **USE AS BASELINE** | High on boundary; moderate on eligibility |
| Sparse module routing | Horde does not demonstrate it; sparse features are not sparse module activation. | P10-C WM10 | P10-B already beats monolith/sham and oracle shows routing headroom. | Dense/rule/random/popularity/learned/oracle arms; no local updates during router test. Horde is rejected as supporting evidence. | **DEFER** | High |
| Outcome-linked localized module updates | IDBD demonstrates parameter-local plasticity; Horde demonstrates separate objectives, not causal module credit. | P11-B WM11 | P10-B/C pass; exact outcome linkage; replay/experimental credit; retention set; reversible updates. | Exposure means eligibility only; compare monolith, frozen, replay, periodic, and per-group-plastic monolith. | **DEFER** | High |
| Reward-respecting macro-actions/options | In small gridworlds, hand-featured options can improve early planning; primitives preserve parent action availability. | P7 ActionSchema foresight; P10-A macro model baseline; P12-A | Narrow stable utility projection; explicit termination/interruption; adequate action support; calibrated primitive model. | Keep outcome vector and hard masks; retain primitives/NOOP; compare human/fixed/shortest-time/sham options and prioritized search. | **PILOT LATER** | Moderate-low transfer |
| One-step before longer temporal abstraction — Reward-respecting; Alberta/OaK | Component evidence and theory favor separating model accuracy from planning use; no broad Lucy result. | P12-A WM7 | P10-A calibration and P11-A policy pass. | Adopt the ordering only: one-step action-vs-NOOP first; depth earned by realization error and utility, not backup speed. | **ADOPT NOW** | High |
| OML interference-aware representation | Offline same-family sequential meta-training produces a frozen representation whose head adapts with less interference. | P11-B representation control; P13 governed challenger | Stable task distribution p(T); enough clean labels/task families; differentiable narrow head; future-time split. | Stage-0 eligibility first; replay-only; compare pretraining, sparsity, MAML-Rep, replay; derived state only. | **DEFER** | High current ineligibility |
| Automatic component creation/deletion — OaK/Alberta | Proposed; not demonstrated by reviewed papers. | P13-A/B WM8/WM12 | Earlier mechanisms pass; marginal contribution measurable; complete dependency/deletion/rollback lineage. | Human approval, fixed proposal surface, canary, rollback, count/byte caps; no self-protection/promotion. | **REJECT** | High |
| Option keyboard / learned typed composition | Proposed in OaK; Horde composition is future work; no reviewed experiment. | P12-B/C WM10/WM12 | Independent modules already add decision value and typed dependencies are causally useful. | One-pass DAG against flat ensemble/equal-cost verifier; one extra pass only for preregistered failure. | **DEFER** | High |
| Recursive predictive composition | No demonstrated support in this set. | P12-C WM12 | P12-B passes and one-pass failure family is frozen. | Exactly one extra pass; shuffled-first-pass, extra-compute, verifier controls; delete claim if it fails. | **REJECT** | High |
| Uniform-clock, scalar-reward continual actor-critic — Alberta | A research target, not a demonstrated personal-agent mechanism. | No current authorized phase; possible late P11+ challenger | Natural stable timestep; meaningful scalar reward each step; broad safe coverage; identifiable counterfactuals. | Lucy’s irregular events, outcome vectors, pending feedback, and hard masks remain canonical. | **REJECT** | High |

## 5. Phase-by-phase analysis: P6–P13

### P6 — Experience and measurement foundation

**What changes from the papers**

- Add learner-eligibility fields or report derivations for `target_available_at`, missing/censored/pending status, attribution class, update eligibility, feature/target units and versions, event clock, episode boundary, behavior propensity, and target-policy support.
- Add archive characterization outputs: event-gap distribution, burstiness, label-delay distribution, missingness by outcome dimension, recurrence by task/context family, and the fraction of events for which a valid scalar cumulant could be defined without imputation.
- Freeze raw Experience Events separately from derived, versioned training views. “Experience versus curated data” is a false binary; Lucy must curate auditable cases from experience.
- Preserve future semi-Markov measurement: primitive actions, duration, interruption/stopping reason, cumulative cost/outcome vector, terminal state delta, and policy/utility version.

**What remains unchanged**

- No learner, GVF, IDBD state, recurrent state, option, module, router, or policy update belongs in P6.
- Deterministic reconstruction, deletion, replay identity, latency, cost, reliability, and paired usefulness remain the gate.
- Headless trace proof remains distinct from live/physical/native proof.

**What is blocked**

- NF5 remains red at 9.071 ms submit versus 8.333 ms on the mandatory repeat.
- Production turn integration and the real 20+200 echo measurement are incomplete.
- Until those pass, even archive characterization is not evidence of production-path usefulness.

**Disposition:** adopt measurement refinements now; no phase advance. **Confidence: high.**

### P7 — Portable memory and typed graph state

**What changes**

- Make a future predictive question a versioned semantic object distinct from its learner: state scope, action/target policy, cumulant/outcome dimension, event/wall-time horizon, termination, censoring rule, and utility version.
- Treat learned/recurrent features as derived artifacts with source lineage, schema version, deletion propagation, and explicit `predicted` status. They never replace observed typed state.
- Ensure action schemas can represent macro-actions with initiation conditions, primitive policy/version, stopping, interruption, duration, reversibility, permissions, and terminal delta—schema foresight only.

**What remains**

- Typed graph state, provenance, correction, supersession, expiry, deletion, portable export/import, and policy/utility separation are stronger than every reviewed mechanism’s state model. Do not weaken them into a vector, recurrent state, or scalar reward.
- Graph structure is still a hypothesis; flat and hierarchy ablations remain mandatory.

**What is blocked**

- P7 implementation remains blocked on trustworthy P6 measurement and its own RED-first specification.
- No paper establishes the correct Lucy graph ontology or proves that similarity/analogy is causal.

**Disposition:** adopt question and macro schema foresight; reject learned state as canon. **Confidence: high.**

### P8 — Deterministic context and action baseline

**What changes**

- Strengthen the incumbent so a learner cannot win by replacing a straw man: tune deterministic retrieval, recency, transition-aware cache, and fixed-budget context variants causally.
- Freeze capacity-matched static/frequency, pure-recency, transition-aware, and random-cache controls for the later temporal-coherence test.
- Preserve rejected actions, propensities, `NOOP`, information actions, hard masks, and reason codes. No reviewed paper supplies an adequate alternative.

**What remains**

- Feasibility and policy masks are lexically prior to utility; prohibitions are not negative rewards.
- Intervention merit remains best feasible action advantage over `NOOP`.
- The same pre-turn state, generator, action set, and resource budget must be used across arms.

**What is blocked**

- Learning, exploration, macro-actions, and actor-critic remain unauthorized.
- JoyAI remains only an external timing/routing baseline; its annotations are actions, not outcomes.

**Disposition:** strengthen and preserve P8. **Confidence: high.**

### P9 — Consolidation and attributable transitions

**What changes**

- Add a mandatory **learner eligibility report** before P10 training: target density, time-to-label, censoring, deletion, attribution classes, action overlap, propensity calibration, importance-ratio tails, effective sample size, recurrence, drift, and history dependence by target/task family.
- Measure temporal coherence with block-preserving and shuffled controls, and test whether label availability is faster than the intended adaptation timescale.
- Audit whether any stable task generator `p(T)` exists before OML-style meta-learning, and whether any narrow scalar utility is defensible before TD/options.
- Record exposure separately from causal update credit. A module being active when an outcome occurs is not sufficient evidence to update it.

**What remains**

- Missing feedback stays pending. It is never zero reward.
- Observational correlation stays observational unless replay or experiment supports a stronger class.
- Chronological splits, decision-time feature snapshots, delayed outcome joins, and deletion/correction propagation remain mandatory.

**What is blocked**

- If the easy on-behavior question lacks reconstructable labels, no TD/GVF/IDBD/CCN study should run.
- If common interventions lack target-policy overlap or reliable propensities, off-policy action evaluation is unavailable; report that rather than inventing a causal estimate.

**Disposition:** P9 becomes the scientific eligibility gate for the entire continual-learning tail. **Confidence: high.**

### P10-A — Calibrated hierarchical Bayesian graph-world-model incumbent

**What changes**

- Keep the Bayesian incumbent first, but add an **eligibility-conditioned baseline ladder** rather than running every paper mechanism:
  1. frequency/persistence/recency and flat direct-supervision controls;
  2. hierarchical Bayesian graph model and structural ablations;
  3. fixed independent GVF/Horde bank only where support exists;
  4. normalized TD/SwiftTD only where a meaningful cumulant and event clock exist;
  5. IDBD/Autostep only where a small differentiable scalar head and sufficiently dense attributable labels exist;
  6. CCN only where past-only tests show history carries material information beyond typed current state.
- Add event-index, wall-clock-bin, and semi-Markov/hazard-aware time treatments if the target’s clock is ambiguous.
- For possible macro-actions, predict duration, interruption, cumulative outcome/cost vector, and terminal delta; do not reduce the world model to expected scalar reward.

**What remains**

- Proper scores, calibration, interval coverage, graph-delta error, downstream decision value, `NOOP`, hierarchy/analogy ablations, and total p95/bytes/cost gates remain decisive.
- A scalar TD/GVF/recurrent head is a slice-level challenger, not “the world model.”
- Prediction remains shadow-only and cannot write canon or execute.

**What is blocked**

- P10-A is blocked until P9 yields adequate chronological transition support.
- If direct supervision or the Bayesian model matches TD/recurrent arms, reject the extra machinery.
- If event-clock choice changes the conclusion, the temporal target is under-specified and cannot promote.

**Disposition:** retain the planned incumbent; add mechanisms only as conditional baselines. **Confidence: high on ordering, moderate on eventual mechanism selection.**

### P10-B / P10-C — Fixed modules and sparse routing

**What changes**

- Make Horde’s dense, fixed, independent GVF bank an explicit negative control, not a positive modular architecture result.
- Add a flat shared-representation multi-head/monolith and equal-capacity sham partitions. Include a per-group-plastic monolith so “local updates” cannot win merely through heterogeneous learning rates.
- Require Stage-0 support/observability per module question. A module with no reconstructable target or adequate policy support is ineligible, not merely low-confidence.
- Keep routing a separate P10-C experiment with dense, frozen-rule, random, popularity, learned, and oracle-bracketed arms.

**What remains**

- P10-B has no online updates, module creation/retirement, composition, or recursion.
- A module must improve decision utility, adaptation, retention, or total cost after routing, serialization, storage, replay, and governance—not only its own prediction score.
- Failure returns to P10-A and blocks the entire modular tail.

**What is blocked**

- Horde supplies no evidence for routing; CCN columns supply no evidence for semantic modules.
- No module bank is eligible until P10-A passes and a matched factorization advantage survives monolith and sham controls.

**Disposition:** use fixed-bank mechanisms as controls; defer routing and reject any inference from “many predictors” to “modular intelligence.” **Confidence: high.**

### P11-A / P11-B — Learned retrieval, action merit, and localized updates

**What changes**

- Test **adaptive retrieval before adaptive weights**. Compare frozen model + transition-aware retrieval, periodic isolated refit, replay, and causal online updates under the same evidence and total budget.
- For a differentiable localized-update study, add tuned constant step, NLMS, Adam/RMSProp, raw IDBD, normalized IDBD/Autostep, frozen, selective replay, periodic refit, and matched monolith controls.
- Stress natural label delay/density, scale changes, correlated features, relevance reversal, task order, poisoned/deleted evidence, and unaffected-capability retention.
- OML may enter only after a no-training audit establishes a stable task family and sufficient clean labels. Ordinary pretraining, MAML-Rep, sparsity, and replay remain mandatory controls.

**What remains**

- P11-A action learning still requires propensities, doubly robust/held-out agreement, safe exploration, and explicit `NOOP`/information actions.
- P11-B freezes bank, router, composer, and policy while testing one declared update rule.
- Every update is versioned, reversible, deletion-aware, shadow-first, and blocked from canon.

**What is blocked**

- IDBD/SwiftTD do not solve off-policy action evaluation.
- OML does not establish continual encoder learning or out-of-family transfer.
- If periodic isolated updates or retrieval-only adaptation match online updates, reject live continual weights.

**Disposition:** P11-A remains conditional; P11-B is a later controlled experiment, not a default architecture. **Confidence: high on boundaries, low-to-moderate on gains.**

### P12-A / P12-B / P12-C — Bounded planning and composition

**What changes**

- Add macro-action baselines only for narrow, reversible, well-supported workflows: human-declared macro, shortest-time macro, reward-respecting option, bonus-removed option, sham termination, and oracle bracket.
- Compare option/model planning against better primitive search control such as prioritized search, not only uniform lookahead. Charge option discovery, model learning, storage, routing, and maintenance.
- Run plausible utility projections over the same outcome vector and report choice reversals/Pareto regressions. Hard constraints remain outside all scalar utilities.
- P12-B keeps independent Horde bank, flat ensemble/vote, and equal-cost verifier controls. P12-C keeps extra-compute-without-recursion and shuffled-first-pass controls.

**What remains**

- One-step action-versus-`NOOP` is first.
- Realized held-out utility/regret and calibration matter; planning-update speed does not suffice.
- Policy masks apply to every actual and imagined primitive step; predicted state never becomes observed state.
- Exactly one additional pass is allowed only for a preregistered one-pass failure.

**What is blocked**

- No reviewed paper validates typed module composition or recursive prediction.
- Reward-respecting options require a defensible narrow scalar utility, support, termination, and calibrated primitive model; absent those, the experiment stops.

**Disposition:** retain P12-A’s order; pilot macro-actions late; defer P12-B and reject P12-C now. **Confidence: high on ordering; low on option/recursion transfer.**

### P13-A / P13-B — Governed improvement and lifecycle

**What changes**

- None to authority. The papers add reasons to retain immutable optimizer state, code/checkpoint versions, task definitions, utility projections, question semantics, and dependency lineage.
- Add explicit total-maintenance-cost and uniqueness evidence to retirement/admission reports; low selection frequency or small learned step size is never sufficient authority to delete a component.

**What remains**

- Human approval, held-out evaluation, canary, rollback, bounded growth, deletion propagation, and no self-promotion are mandatory.
- TRACE/GEPA-style proposal generation remains proposal generation, not training or promotion authority.
- A failure anywhere in the modular ladder retains the simpler incumbent.

**What is blocked**

- The reviewed OaK/Alberta sources propose automatic resource-governed replacement but demonstrate none of its safety, marginal-value, dependency, rollback, or long-run stability properties.

**Disposition:** preserve Lucy’s stricter governance; reject the literature as evidence for autonomous lifecycle. **Confidence: high.**

## 6. Missing baselines, falsifiers, metrics, and negative controls

Lucy’s current evaluation constitution is unusually strong. The following are additions or sharpenings required specifically by this review.

### 6.1 Baselines to add or make explicit

| Question | Required baselines | Why they are decisive |
|---|---|---|
| Does temporal coherence help? | Static/frequency cache, pure recency, transition-aware cache, capacity-matched random replacement; chronological, block-shuffled, fully shuffled order | Distinguishes ordinary cache quality from a genuine time-order interaction. |
| Is online weight adaptation needed? | Frozen model + adaptive retrieval, selective replay, periodic isolated refit, causal online updates | Prevents governance-heavy live learning from winning against no-update alternatives it was never compared with in the papers. |
| Does meta-step adaptation help? | Tuned scalar LMS/SGD, NLMS, Adam, RMSProp, raw IDBD, normalized IDBD/Autostep, oracle fixed per-feature rates | Separates normalization, tuning, and heterogeneous plasticity; exposes scale fragility. |
| Does TD add value? | Direct supervised predictor at historical label reveal, frequency/recency, normalized True Online TD, SwiftTD, Bayesian marginal | TD should not win merely because direct-label or normalized controls are absent. |
| Does recurrent state add value? | Typed current state, feed-forward head, recency/history features, T-BPTT across windows, CCN, approximate-RTRL where feasible, tiny exact-RTRL oracle | Tests whether recurrence adds information and whether CCN’s restricted exactness beats real alternatives. |
| Does a GVF bank add value? | Direct per-question predictors, flat shared multi-head model, sham partition, fixed independent Horde bank, P10-A | Separates question semantics from off-policy TD and independent parameters from useful factorization. |
| Do modules add value? | Matched monolith under equal parameters/storage/update/serving compute, sham partitions, dense fixed bank, fixed-rule router | Prevents extra capacity and labels from masquerading as modularity. |
| Does sparse routing add value? | Dense, rule, random, popularity, learned, oracle-bracketed routing | Measures router headroom, collapse, and total coordination cost. |
| Do local updates add value? | Frozen bank, full-monolith update, indiscriminate replay, selective replay, periodic refit, per-group-plastic monolith | Separates causal locality from optimizer locality and replay selection. |
| Do macro-options help planning? | Primitive+NOOP, human macro, shortest-time macro, reward-respecting option, bonus-removed/sham option, better search control, oracle option/model | Distinguishes privileged features, search control, and transient backup speed from decision lift. |
| Does representation meta-learning help? | Typed/raw features, random encoder, IID pretraining, sparsity regularization, MAML-Rep, OML, replay and OML+replay | Isolates sequential meta-objective, sparsity, and prior training cost. |
| Does composition/recursion help? | Independent bank, flat ensemble, typed one-pass, equal-cost verifier, extra compute without recursion, shuffled/permuted dependency edges | Prevents added compute or graph labels from masquerading as compositional reasoning. |

### 6.2 Falsifiers and stop rules

1. **No reconstructable easy target:** if even a common on-behavior outcome cannot be joined at historical availability time, stop all prediction-learning pilots and improve instrumentation.
2. **No temporal-order interaction:** if transition-aware retrieval wins equally after shuffling, do not cite temporal coherence as the mechanism.
3. **No history value:** if feed-forward typed state matches recurrence, reject CCN/RTRL for that target.
4. **No target-policy support:** if importance ratios are extreme, ESS is below the preregistered floor, or propensities are unavailable, stop off-policy GVF/action evaluation.
5. **No stable scalar target:** if plausible utility projections reverse option ranking or hide outcome regressions, reject general reward-based options; retain vector outcomes.
6. **Scale fragility:** if semantics-preserving feature/target rescaling changes the winning meta-step method, reject production use or require normalized treatment.
7. **Delay/density failure:** if adaptive methods win only with immediate/dense oracle labels, reject transfer to Lucy’s natural stream.
8. **Relevance-reversal failure:** if suppressed/frozen features cannot reacquire importance after a recurring regime, reject the plasticity/freezing mechanism.
9. **Simple-control match:** if recency, direct supervision, Bayesian prediction, periodic refit, fixed macro, prioritized search, or equal-cost verifier matches the challenger, retain the simpler control.
10. **No downstream decision lift:** prediction or calibration improvement without cost-adjusted action/`NOOP` improvement does not advance P11 or P12.
11. **Rare/high-consequence regression:** average gains cannot offset material regression on privacy, permission, deletion, or rare high-value slices.
12. **Any hard-policy violation:** zero tolerance; scalar penalties or better average reward cannot compensate.
13. **Coordination-cost reversal:** if routing, storage, replay, and governance erase a module bank’s local gains, return to the monolith.
14. **Second-pass failure:** if recursion does not beat both equal-cost verifier and extra-compute control, delete “recursive” from the capability claim.

### 6.3 Metrics to add to existing reports

The current plan already covers proper scores, calibration, action regret, false/missed interventions, forward/backward transfer, forgetting, routing, latency, cost, reliability, and growth. Add these mechanism-eligibility and diagnostic metrics:

- target availability rate and historical reveal delay distribution;
- pending, censored, corrected, deleted, and attributable fractions by target;
- event-gap distribution, burstiness, recurrence interval, and task/context transition entropy;
- valid cumulant fraction under each candidate event clock;
- behavior-propensity calibration, importance-ratio quantiles/max, and effective sample size;
- history incremental information and tracker × temporal-order interaction;
- prequential loss before update, adaptation regret, samples-to-recovery, and stable-slice retention;
- update/inference p50/p95, CPU, peak RSS, optimizer/trace bytes, replay bytes, serialized-version growth, and full tuning/search cost;
- step-size quantiles, maximum effective step, floor/ceiling saturation, guard/overshoot activation, trace density/norm, and recovery from near-zero plasticity;
- label-density/delay sensitivity and relevance-reversal recovery;
- utility-projection sensitivity, per-dimension Pareto regression, option amortization horizon, and policy-mask interruption count;
- task-family shift, hidden/interleaved-boundary performance, and out-of-family failure visibility for OML;
- module support/abstention, cross-module contamination, router starvation/collapse, marginal decision lift, and total coordination overhead.

Use block bootstrap, episode/project clusters, or repeated chronological blocks for dependent streams. IID confidence intervals over adjacent events are invalid.

## 7. Smallest decisive experiments, ordered by information value and dependency

The order below minimizes construction cost and makes negative results useful. A failed rung cancels dependent experiments.

| Order | Experiment | Prerequisite | Arms / intervention | Decision and downstream effect |
|---:|---|---|---|---|
| **0** | **Finish the measuring instrument** | Current P6 | Resolve/explicitly isolate NF5; complete `turn-runtime` instrumentation; run real 20+200 echo lane and regressions ×2 | Until this passes, no production-stream research conclusion is admissible. |
| **1** | **No-training learner-eligibility audit** | P9 frozen chronological corpus | No model. Report clocks, event gaps, label density/delay/missingness, attribution, recurrence/drift, action overlap, propensity quality, ESS, stable task families, valid scalar targets | Eliminates ineligible target/mechanism pairs before code is built. Highest expected information per unit cost. |
| **2** | **Chronological cache interaction test** | Eligible archive target; no training needed | Static/frequency, recency, transition-aware, random; chronological/block-shuffled/full-shuffled | A positive tracker×order interaction authorizes only a P11 retrieval-tracking pilot. A null result weakens the direct Big World/continual-learning premise. |
| **3** | **One scalar-head prediction tournament** | One sufficiently supported target from #1 | Frequency/recency, direct supervision, Bayesian marginal, normalized TD, SwiftTD, fixed SGD/NLMS, raw and normalized IDBD, replay/periodic refit; same reveal times and budget | Selects a narrow prediction baseline. If simple/Bayesian/periodic wins, stop online meta-plasticity for that target. |
| **4** | **History-value/recurrent-head tournament** | #1 shows history dependence and #3 leaves headroom | Feed-forward, T-BPTT windows, CCN, approximate-RTRL if trustworthy, tiny exact oracle; order shuffle, no-normalization, frozen-reset after shift | A positive result promotes one derived recurrent head only. If history/order ablation fails, stop recurrence. |
| **5** | **Fixed-bank factorization test** | P10-A green; several eligible explicit questions | Matched monolith/multi-head, sham partitions, direct predictors, fixed dense Horde/GVF bank, fixed typed bank; equal budget views | Only a matched endpoint lift opens P10-C. Otherwise retain P10-A and cancel modular tail. |
| **6** | **Sparse-router test** | #5 passes | Dense/rule/random/popularity/learned/oracle routing; unchanged bank, no updates | Only a better Pareto frontier and noncollapsed support open P11-B. |
| **7** | **Localized-update tournament** | #6 passes; replay/experimental credit exists | Frozen, monolith update, replay, periodic refit, per-group-plastic monolith, normalized meta-descent local update; delay/scale/reversal/poison/deletion stress | Must improve recovery with unaffected-scope non-inferiority. Otherwise freeze bank permanently. |
| **8** | **Replay-only macro-action shadow tournament** | P10-A calibration and P11-A shadow policy green; narrow reversible workflow | Primitive+NOOP, human macro, shortest-time, reward-respecting, sham/bonus-removed, prioritized search, oracle; utility projection matrix | Only held-out realized utility/regret after total lifecycle cost opens longer temporal abstraction. |
| **9** | **OML eligibility, then tiny representation tournament** | #1 identifies stable `p(T)` and enough task-family labels | Stage 0 no-training audit; if eligible, raw/pretrained/sparse/MAML-Rep/OML/replay with future-time and out-of-family splits | A win promotes one derived representation challenger, not online encoder learning or a world model. |
| **10** | **Typed composition and one-extra-pass test** | Fixed modules and P12-A both independently pass | Independent bank, flat ensemble, typed DAG, verifier; only then second pass versus verifier and extra-compute controls | Failure at one pass cancels recursion. Failure at second pass removes the recursive claim. |

Experiments 3 and 4 should not be run merely because implementations exist. Their eligibility is an empirical output of Experiment 1.

## 8. Explicitly non-applicable priors

| Prior or inference | Why it does not apply now | What evidence could reopen it |
|---|---|---|
| **“Experience instead of curated datasets”** | No reviewed experiment compares those treatments; Lucy requires derived, versioned, governed cases from raw experience. | Equal-data/equal-compute chronological comparison of raw-online, curated periodic, and hybrid treatments on a supported Lucy target. |
| **NetworkIDBD as a deep learner** | No complete primary specification or endpoint result; original IDBD is linear and deep step-size optimization remains open. | Reproducible implementation, strong deep controls, natural delay/missingness, calibration and retained-capability gains. |
| **Raw IDBD as semantic relevance** | Step sizes are basis-, scale-, correlation-, and target-dependent; small plasticity can mean noise, bad scaling, stale credit, or collapse. | Causal feature interventions and scale/correlation invariance; even then it remains diagnostic, not deletion authority. |
| **SwiftTD as world model or controller** | It is a scalar fixed-policy predictor with no uncertainty distribution, typed delta, action model, policy evaluation, or safety contract. | Separate action-conditioned calibrated model and off-policy/control evidence; that would be a new mechanism, not current SwiftTD evidence. |
| **CCN as canonical state** | Opaque recurrent features lack Lucy provenance/correction/deletion semantics and freeze under drift. | Derived-head win under chronological replay; canonical state remains typed regardless. |
| **CCN columns as DR-17 modules** | Columns are independent scalar recurrence cells chosen to simplify Jacobians, not semantic bounded predictors with routing/contracts. | Matched factorization experiment under Lucy module contracts. |
| **Horde as sparse routing or compositional intelligence** | Every demon consumes the common stream; composition and multi-demon arbitration were not tested. | Independent P10-C/P12-B experiments with dense/router/flat/verifier controls. |
| **Horde’s convergence rhetoric as production stability** | Theorems require restrictive stationarity, support, trace, and diminishing/two-timescale conditions not met by constant-step changing robot runs. | Diagnostics and guarantees for the exact Lucy estimator/data regime plus empirical stress tests. |
| **Reward-respecting = aligned or safe** | The method respects a supplied scalar reward; it does not preserve unmodeled values or hard permissions. | Narrow versioned utility, hard masks at every primitive step, vector-outcome stress, held-out decision lift. |
| **Option keyboard as typed composition** | No validating evidence; option policies are not predictive modules and arbitrary composition semantics are unspecified. | P12-B typed DAG win over independent/flat/verifier controls. |
| **OML as continual representation learning** | Representation is learned offline from recurring same-family tasks and frozen online. | Out-of-family, future-time, changing-ontology results with controlled online encoder updates and rollback. |
| **Big World implies modules, RL, or planning** | It is architecture-indifferent; capacity pressure can favor retrieval, compression, rules, or small sufficient state. | Mechanism-specific matched experiments, not another analogy. |
| **Uniform-time scalar-reward Alberta agent** | Lucy has irregular events, pending multidimensional outcomes, permissions, and first-class information/NOOP actions. | A narrow domain with a natural clock, complete scalar target, safe coverage, and superiority to event/semi-Markov controls. |
| **Automatic OaK feature/module replacement** | No reviewed experiment establishes safe marginal utility, dependency cleanup, correction/deletion, rollback, or self-governance. | P13 lifecycle gate with human approval and complete replay; self-promotion remains excluded. |
| **Recursive world-model network** | No reviewed paper demonstrates it; predicted-state reuse risks compounding error and evidence confusion. | P12-C’s exact one-extra-pass test after P12-B success. |

## 9. Recommendation claim ledger

Review links identify the specific audit section; primary links identify the evidence that the review interpreted. `Lucy` means the recommendation is also constrained by the canonical phase contracts, not inferred from the paper alone.

| ID | Recommendation / claim | Review trace | Primary-source trace | Evidence class |
|---|---|---|---|---|
| **R1** | Keep P6 measurement before all learning and P9 attribution before updates. | [Alberta §8–10](../reviews/08-alberta-plan.md#8-alberta-plan-versus-lucys-gate-based-roadmap); [Learning from Experience §6–7](../reviews/01-learning-from-experience.md#6-lucy-transfer-analysis); [SwiftTD §9–11](../reviews/04-swifttd.md#9-lucy-phase-mapping) | [Alberta Plan, pp. 5–11](https://arxiv.org/pdf/2208.11173); [SwiftTD](https://rlj.cs.umass.edu/2024/papers/RLJ_RLC_2024_111.pdf) | Programmatic prior plus Lucy-specific inference; high confidence. |
| **R2** | Preserve pending/missing/censored outcomes; never convert them to zero reward. | [SwiftTD §7.2](../reviews/04-swifttd.md#72-sparse-and-delayed-outcomes); [Reward-Respecting §10.3](../reviews/07-reward-respecting-subtasks.md#103-delayed-evidence-is-represented-weakly-not-attributed); [Horde §10](../reviews/10-horde.md#10-transfer-to-lucy) | The primary experiments use regular rewards/targets: [SwiftTD](https://rlj.cs.umass.edu/2024/papers/RLJ_RLC_2024_111.pdf), [RRS](https://doi.org/10.1016/j.artint.2023.104001), [Horde](http://www.incompleteideas.net/papers/horde-aamas-11.pdf) | Transfer boundary from mismatch plus Lucy contract; high confidence. |
| **R3** | Test chronological retrieval adaptation before online parameter updates. | [Big World §6–8](../reviews/03-big-world-hypothesis.md#6-discriminating-predictions-for-lucy); [Learning from Experience §4.5](../reviews/01-learning-from-experience.md#45-experience-versus-curation-is-a-false-dichotomy) | [Big World essay](https://oaklab.ai/posts/the-big-world-hypothesis.html) | Proposed decisive test, not demonstrated mechanism; moderate confidence in utility, high in test value. |
| **R4** | Report performance-resource frontiers and charge tuning, serving, replay, storage, routing, and governance. | [Big World §5–8](../reviews/03-big-world-hypothesis.md#5-consequences-by-research-dimension); [CCN §4](../reviews/06-columnar-constructive-rtrl.md#4-complexity-and-scalability-audit); [OaK §5.3](../reviews/02-oak-architecture.md#53-early-planning-speed-is-not-final-decision-quality) | [CCN, Appendix A.7](https://www.jmlr.org/papers/volume24/23-0367/23-0367.pdf); [Big World](https://oaklab.ai/posts/the-big-world-hypothesis.html) | Demonstrated analytical-budget sensitivity plus systems inference; high confidence. |
| **R5** | Use IDBD/Autostep/normalized meta-descent only as future narrow-head controls. | [IDBD §10–12](../reviews/11-incremental-delta-bar-delta.md#10-lucy-phase-mapping); [Step-size Optimization §7–8](../reviews/05-step-size-optimization.md#7-lucy-phase-mapping); [Learning from Experience §6](../reviews/01-learning-from-experience.md#6-lucy-transfer-analysis) | [Sutton 1992](http://www.incompleteideas.net/papers/sutton-92a.pdf); [Degris et al. 2024](https://arxiv.org/pdf/2401.17401); [Autostep](https://armahmood.github.io/files/MSDP-Autostep-ICASSP-2012.pdf) | Demonstrated narrow linear prior; moderate Lucy transfer. |
| **R6** | Include scale, delay, sparse-label, correlated-feature, and relevance-reversal stress. | [IDBD §8–11](../reviews/11-incremental-delta-bar-delta.md#8-boundary-audit-for-lucys-regime); [Step-size Optimization §9–10](../reviews/05-step-size-optimization.md#9-limitations-and-failure-modes-relevant-to-lucy); [SwiftTD §7](../reviews/04-swifttd.md#7-sensitivity-assumptions-and-failure-modes) | [Degris et al., Fig. 4 and §8](https://arxiv.org/pdf/2401.17401); [Sutton 1992](http://www.incompleteideas.net/papers/sutton-92a.pdf) | Negative evidence plus untested-failure inference; high confidence in need for stress controls. |
| **R7** | Treat SwiftTD as a replay-only scalar TD baseline, not a world model. | [SwiftTD §9–11](../reviews/04-swifttd.md#9-lucy-phase-mapping) | [SwiftTD](https://rlj.cs.umass.edu/2024/papers/RLJ_RLC_2024_111.pdf); [True Online TD](https://www.jmlr.org/papers/volume17/15-599/15-599.pdf) | Demonstrated fixed-policy prediction result; moderate-low Lucy transfer. |
| **R8** | Pilot CCN only if history adds information; keep recurrent state derived. | [CCN §9–11](../reviews/06-columnar-constructive-rtrl.md#9-lucy-applicability) | [Javed et al. 2023](https://www.jmlr.org/papers/volume24/23-0367/23-0367.pdf) | Demonstrated restricted recurrent result; moderate transfer. |
| **R9** | Version predictive questions separately from algorithms and audit target-policy support before GVFs. | [Horde §3–4, §10–11](../reviews/10-horde.md#10-transfer-to-lucy) | [Horde §§3–5](http://www.incompleteideas.net/papers/horde-aamas-11.pdf); [GQ(lambda)](https://www.atlantis-press.com/article/1920.pdf) | Demonstrated question semantics; support requirement from theory/audit; high confidence. |
| **R10** | Use a fixed independent Horde/GVF bank as P10-B’s control, not evidence for routing/composition. | [Horde §9](../reviews/10-horde.md#9-dr-17-falsification-matrix) | [Horde §§4–6](http://www.incompleteideas.net/papers/horde-aamas-11.pdf) | Demonstrated fixed-bank precedent; high confidence boundary. |
| **R11** | Preserve primitives, NOOP, hard masks, vector outcomes, and use macros only as late shadow planning arms. | [Reward-Respecting §10–13](../reviews/07-reward-respecting-subtasks.md#10-scalar-reward-delayed-credit-and-constraint-audit); [OaK §8–10](../reviews/02-oak-architecture.md#8-lucy-phase-mapping) | [Reward-Respecting Subtasks, §§2–8](https://doi.org/10.1016/j.artint.2023.104001) | Demonstrated toy planning mechanism plus strong transfer boundary; moderate-low transfer. |
| **R12** | Compare options against fixed macros, sham options, and better search control; score realized utility, not backup speed. | [Reward-Respecting §8–12](../reviews/07-reward-respecting-subtasks.md#8-experimental-evidence); [OaK §5.2–5.3](../reviews/02-oak-architecture.md#52-hand-selected-features-explain-much-of-the-option-result) | [Reward-Respecting Subtasks](https://doi.org/10.1016/j.artint.2023.104001) | Negative/mixed result and competing-explanation control; high confidence. |
| **R13** | OML is a conditional replay-trained representation control only after a stable task-family audit. | [OML §9–11](../reviews/09-meta-learning-representations.md#9-applicability-to-lucys-p6-p13-direction) | [Javed & White 2019](https://papers.nips.cc/paper_files/paper/2019/file/f4dd765c12f2ef67f98f3558c282a9cd-Paper.pdf); [official bug-fix record](https://github.com/kjaved0/mrcl#05-july-2020-major-bug-fix-and-refactoring-log) | Demonstrated same-family offline meta-learning; current eligibility rejected with high confidence. |
| **R14** | Reject uniform-clock scalar-reward transplantation; test event-time versus bins versus semi-Markov time only on eligible targets. | [Alberta §8.3–11](../reviews/08-alberta-plan.md#83-lucy-is-addressing-a-different-environment) | [Alberta Plan, pp. 2–6](https://arxiv.org/pdf/2208.11173) | Program mismatch and proposed falsifier; high confidence. |
| **R15** | Keep one-step planning before options, composition, or recursion. | [Alberta §8–10](../reviews/08-alberta-plan.md#8-alberta-plan-versus-lucys-gate-based-roadmap); [RRS §11–13](../reviews/07-reward-respecting-subtasks.md#11-applicability-to-lucys-roadmap); [OaK §8](../reviews/02-oak-architecture.md#8-lucy-phase-mapping) | [Alberta Plan](https://arxiv.org/pdf/2208.11173); [RRS](https://doi.org/10.1016/j.artint.2023.104001) | Programmatic order plus component evidence; high confidence. |
| **R16** | Do not infer sparse routing, local causal credit, composition, recursion, or lifecycle from Horde/OaK. | [Horde §9](../reviews/10-horde.md#9-dr-17-falsification-matrix); [OaK §4–6](../reviews/02-oak-architecture.md#4-what-has-actually-been-demonstrated) | [Horde](http://www.incompleteideas.net/papers/horde-aamas-11.pdf); [OaK talk](https://www.youtube.com/watch?v=gEbbGyNkR2U) | Explicit not-demonstrated ledger; high confidence. |
| **R17** | Preserve human approval, canary, rollback, lineage, deletion, and no self-promotion. | [OaK §9](../reviews/02-oak-architecture.md#9-adoption-boundary); [Alberta §10](../reviews/08-alberta-plan.md#10-adoption-boundary); [Horde §14](../reviews/10-horde.md#14-final-assessment) | The primary sources do not demonstrate governance; the authority comes from Lucy’s canonical DR-13/15/17 contracts. | Lucy requirement plus absence-of-evidence boundary; high confidence. |
| **R18** | Treat OaK-family sources as correlated, not independent validation. | [OaK §1, §4–5](../reviews/02-oak-architecture.md#1-source-identity-and-evidential-status); [Alberta §6–7](../reviews/08-alberta-plan.md#6-from-one-step-models-to-stomp-oak-and-intelligence-amplification); [Learning from Experience §3.3](../reviews/01-learning-from-experience.md#33-support-from-the-cited-idbd-lineage) | The OaK talk explicitly builds from [Alberta](https://arxiv.org/pdf/2208.11173), [RRS](https://doi.org/10.1016/j.artint.2023.104001), [CCN](https://www.jmlr.org/papers/volume24/23-0367/23-0367.pdf), and step-size work. | Evidence-dependence analysis; high confidence. |

## 10. Bottom-line validity judgment

### Is Lucy’s direction valid?

**Yes, conditionally. Confidence: high.** Its ordering is more scientifically defensible than a direct OaK implementation. It builds the measuring instrument, semantics, deterministic control, attribution, calibrated prediction, policy, planning, and governance in dependency order. It preserves a simpler incumbent and makes negative results block dependent claims.

### Is Lucy’s approach wrong?

**Not in its order or current contracts.** It would become wrong if the existence of the Experience Archive were treated as evidence that a trainable continual-learning stream exists, or if the OaK lineage were treated as independent empirical confirmation of P10–P13. The roadmap currently avoids those errors, but P9 should explicitly own the learner-eligibility audit so later phases cannot evade the issue by fabricating scalar rewards or dense labels.

### What should Lucy actually learn from this research?

1. Experience must be **measured and semantically curated**, not merely accumulated.
2. Predictive questions must be explicit, versioned, and separable from the algorithms that answer them.
3. Temporal order, label reveal time, target-policy support, and resource limits are experimental variables, not background details.
4. Heterogeneous plasticity, TD, recurrence, GVFs, meta-representations, modules, and options are different hypotheses. Test one mechanism per rung.
5. The simplest credible control is often the most important result: recency, direct supervision, Bayesian updates, periodic refits, fixed macros, a matched monolith, or an equal-cost verifier.
6. Prediction improvement is insufficient without calibration, downstream decision value, stable-slice retention, and total operational cost.
7. Governance is not supplied by the learning algorithm. No optimizer, module, router, or planner earns authority over canon, actions, or its own lifecycle.

The likely successful transfer is modest but valuable: stronger chronological evaluation, better eligibility reporting, explicit GVF/question semantics, resource-matched mechanism tournaments, and a disciplined set of adaptive-prediction baselines. The research does **not** presently justify a production continual learner or a network of self-improving local models.

## Terminal report

- **Status:** complete
- **Exclusive output:** `priors/lucy-applicable-priors.md`
- **Sources synthesized:** all eleven completed reviews plus canonical Lucy P6–P13 planning inputs
- **Primary conclusion:** Lucy’s staged direction is valid; broad OaK capability claims are unsupported; selective mechanism pilots are conditional on a post-P9 eligibility audit
- **Immediate project effect:** none—NF5 and P6 production measurement remain the active blockers
- **Highest-value addition:** make P9 emit a no-training learner-eligibility report and require the chronological retrieval/cache interaction before online weight adaptation
- **Mechanisms suitable now:** measurement discipline, question/answer versioning, stronger baselines, negative controls, and governance boundaries
- **Mechanisms suitable later as baselines/pilots:** normalized meta-step adaptation, SwiftTD, CCN, fixed Horde/GVF bank, reward-respecting macro-action, and OML—each only within the narrow gates above
- **Rejected inferences:** curated-versus-experience dichotomy; scalar reward as canon; Horde→routing/composition; CCN→semantic modules; IDBD→causal credit; options→safety; OML→continual representation learning; OaK→autonomous lifecycle; any current recursion claim
- **Confidence:** high on evidence classification and phase boundaries; moderate on future narrow prediction gains; low/unsupported on production online learning and modular continual intelligence
- **External actions/training/spend:** none
