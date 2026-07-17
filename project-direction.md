# Lucy-01 Project Direction

**Snapshot date:** 2026-07-15  
**Confidence:** High on the documented direction; moderate on the exact live implementation state because the repository contains extensive uncommitted work and `docs/STATE.md` names an older checkpoint commit than current `HEAD`.

## Executive thesis

Lucy is a local-first personal-agent operating system, not a chatbot wrapper and not an autonomous self-improving agent. Its near-term product is a durable daemon (`lucyd`) plus native shell/browser surfaces. Its long-term research thesis is that useful personal intelligence should grow from a user-owned archive of experience, typed state, explicit actions and outcomes, and calibrated prediction—not from opaque prompt accumulation or ungoverned online training.

The cognitive destination is deliberately conditional. Lucy first builds an auditable data and evaluation substrate. It then tests a deterministic action-versus-`NOOP` baseline, followed by a cheap hierarchical Bayesian graph world model. Learned retrieval/action policies and bounded counterfactual planning are admitted only if earlier prediction and calibration gates pass. A network of small local predictive modules is an optional challenger, not the default architecture; it must beat a matched single-model incumbent after charging routing, storage, replay, and governance costs.

## Canonical sources and source-of-truth rule

The repository explicitly says to read, in order:

1. `docs/STATE.md` for the current resume point.
2. `docs/REQUIREMENTS.md` for the phase ledger.
3. Architecture guide §13 for the phase plan.
4. `docs/architecture/cognitive-runtime-design.md` for DR-13, DR-15, and DR-17 contracts.

The root `IMPLEMENTATION_PLAN.md` is stale and is explicitly forbidden as a parallel tracker by `AGENTS.md`; it is not used here as current project truth.

## What exists now

- P0/P1: the repository skeleton and Mastra-centered daemon spine are shipped and gate-green.
- P2/P5: memory, retrieval, shared workspace, dialog/executive split, worker orchestration, observability, and voice-side daemon contracts have meaningful implemented foundations.
- P3: the native shell shipped and passed its original gates.
- P6 cognitive foundation: deterministic Experience Archive, context-packet, eval-case, paired-runner, reporting, and gate machinery are built in the current tree. These prove interfaces and math, not yet production-path usefulness or overhead.
- P6-N0 / Native promotion: blocked. One performance run passed, but the mandatory repeat missed the 8.333 ms submit budget at 9.071 ms. The project correctly keeps N0/P6 unpromoted.
- P6-UI: a standalone browser/artifact lane and interactive research guide are substantially built and headlessly verified, but live host/detach/promotion claims remain gated.
- P7-P13: designed, not authorized as implemented. No world-model, module, router, reinforcement-learning, or automatic self-improvement claim is currently earned.

The checked-out repository is not clean. Current `HEAD` is `6b5756aef628`, while `docs/STATE.md` records checkpoint `5818488`, and many roadmap/cognitive files are untracked or modified. This research treats the current files as the requested planning snapshot but does not mistake them for committed, promoted product state.

## Architectural invariants

1. **One in-process agent framework:** Mastra is the only agent framework inside `lucyd`. Missing capabilities become thin, plain-data services rather than a second runtime.
2. **Local-first ownership:** the Experience Archive, state, memory, and policy artifacts are user-owned and portable. Cloud sync remains deferred until access, privacy, export, retention, and deletion semantics exist.
3. **Pointers, not payload floods:** large context is content-addressed; execution envelopes carry references and bounded previews.
4. **Observed state is not predicted state:** imagined deltas and module outputs cannot silently become canonical evidence.
5. **Action is explicit:** `NOOP`, observe, retrieve, ask, defer, and execute are first-class alternatives under feasibility and policy masks.
6. **Prediction is separate from decision:** the world model predicts action-conditioned consequences; a policy selects among feasible actions.
7. **No self-promotion:** challengers, learned policies, adapters, or modules cannot modify canon or promote themselves. Human approval, canarying, rollback, and immutable lineage are mandatory.
8. **Pre-registered gates:** every phase must pass integrity, capability, efficiency, and realistic-use usefulness gates before the project adopts the corresponding capability language.

## The mandatory cognitive roadmap

### P6 — Experience and measurement foundation

Instrument the shipped system before adding learning. Capture reconstructable turns, event-owned payloads, costs, latency, failures, outcome signals, versioned eval cases, and isolated incumbent/challenger replay. The goal is a trustworthy measuring instrument.

### P7 — Portable memory and typed graph state

Define revisioned memory records, current-state projections, typed state deltas, observations, actions, outcomes, provenance, confidence, expiry, correction, deletion, and portable export/import. This is the semantic substrate on which later prediction depends.

### P8 — Deterministic context and action baseline

Build bounded graph-conditioned context packets and a hard feasibility gate. Make intervention merit inspectable as the best feasible action’s advantage over `NOOP`. Record rejected actions, uncertainty, reason codes, and propensities. This baseline must be strong enough that later learning cannot win merely by replacing a straw man.

### P9 — Consolidation and attributable transitions

Segment episodes, attach delayed outcomes, reconcile memory candidates, and produce reconstructable state transitions: before state, trigger, decision, action, observation, after state, delayed outcome, and attribution status. Missing feedback stays pending; correlation is not silently upgraded to causal credit.

### P10-A — Calibrated graph-world-model incumbent

Start with a cheap hierarchical Bayesian model over typed state/action abstractions. Predict next-delta classes, outcome vectors, delay, uncertainty, and epistemic value for every feasible action and `NOOP`. Compare against flat frequency/recency and structural ablations. Lucy earns the term “world model” only if held-out predictive calibration passes and improves downstream decisions.

### P11-A — Learned retrieval and action-merit policy

Learn bounded retrieval choices and action merit on top of the calibrated model. Keep information-gathering actions explicit. Require safe exploration, propensity-aware evaluation, bounded history growth, and lower regret than deterministic and model-only baselines.

### P12-A — Bounded counterfactual planning

Begin with one-step action-versus-`NOOP` comparisons. Permit short rollouts only while calibration and value-aware error remain within preregistered limits. Preserve policy masks at every imagined step and keep a permanent model-exploitation failure gallery.

### P13-A — Governed improvement

Allow diagnostic systems to propose evals, prompts, policies, graph queries, or adapters as isolated challengers. Promotion requires complete lineage, held-out evaluation, human approval, canarying, and rollback. Portable policy remains the source of truth.

## Optional modular challenger track

The optional DR-17 branch is intentionally ordered so each mechanism must earn the next:

`P10-A → P10-B fixed module bank → P10-C sparse router → P11-B localized updates → P12-B typed one-pass composition → P12-C one extra bounded pass → P13-B governed lifecycle`

- P10-B asks whether manually declared local predictors add value over the monolith and sham partitions.
- P10-C asks whether sparse routing beats dense activation after total coordination cost.
- P11-B asks whether outcome-linked local updates adapt faster without harming unaffected capabilities.
- P12-B asks whether typed composition beats independent learners, a flat ensemble, and an equal-cost verifier.
- P12-C permits exactly one further pass for a frozen failure family; if it fails, “recursive” is removed from the claim.
- P13-B governs admission, merge, quarantine, retirement, rollback, count/byte budgets, and deletion propagation inside the existing Policy Registry.

Failure at any rung blocks dependent claims. The fallback is the simpler incumbent, not a broader story.

## Immediate direction and blockers

The immediate runway is not “train a world model.” It is:

1. Resolve the Native NF5 timing blocker without weakening the gate or casually changing the official SDK pin.
2. Finish P6 production-path instrumentation and measure the real incumbent, including p50/p95 latency, costs, resource growth, reliability, and paired usefulness.
3. Freeze the exact P7 semantic contracts only after P6 measurement is trustworthy.
4. Keep the browser/artifact and voice lanes separated from cognitive capability claims; headless trace proof is not physical or live-runtime proof.

## Research questions for the OaK paper review

The paper review should test—not assume—the following:

1. Does continual, online, experience-driven learning justify Lucy’s P7-P13 direction, or only a narrower prediction/evaluation substrate?
2. Which papers supply implementable mechanisms versus architectural aspiration?
3. Does Horde-style factorization support DR-17, or does it only justify a control baseline?
4. Which step-size, recurrent-credit, representation, and subtask mechanisms could survive Lucy’s sparse, delayed, partially observed, nonstationary experience stream?
5. What falsifiers, baselines, and measurement practices are missing from Lucy’s current roadmap?
6. Which ideas are premature because Lucy lacks dense sensorimotor streams, stable rewards, controlled online interaction, or safe causal credit?

## Bottom-line assessment before reading the papers

Lucy’s direction is scientifically defensible because it is staged, falsifiable, and prepared to retain a simpler incumbent. Its main risk is not that it lacks ambition; it is that the roadmap may import continual-RL machinery whose assumptions do not match a personal agent’s sparse, semantically mediated, delayed, permission-constrained experience. The correct research outcome may therefore be selective adoption: use the OaK lineage to improve online prediction, calibration, step-size adaptation, factorized evaluation, and experimental discipline while rejecting any leap from those mechanisms to a claim of general continual intelligence.

## Local evidence consulted

- `/Users/juanbermudez/Desktop/lucy-01/AGENTS.md`
- `/Users/juanbermudez/Desktop/lucy-01/docs/STATE.md`
- `/Users/juanbermudez/Desktop/lucy-01/docs/REQUIREMENTS.md`
- `/Users/juanbermudez/Desktop/lucy-01/docs/architecture/lucy-harness-guide.html` (§13)
- `/Users/juanbermudez/Desktop/lucy-01/docs/architecture/cognitive-runtime-design.md`
- `/Users/juanbermudez/Desktop/lucy-01/docs/architecture/impl-p6.md`

