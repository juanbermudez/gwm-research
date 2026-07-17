---
schema_version: 1
goal_id: oak-priors-for-lucy
artifact_kind: applicable_priors
owner: schema-morpho-review
sources:
  - reviews/12-schema-harness.md
  - reviews/13-morpho.md
reviewed_at: 2026-07-17
overall_verdict: "Schema materially strengthens Lucy's harness and evaluation direction; Morpho does not validate learned graph growth but contributes narrow graph-transformation contracts"
confidence: "high on evidence boundaries; moderate on Schema pilot value; low on post-P10 structural-learning gains"
---

# Schema and Morpho priors applicable to Lucy

## Executive conclusion

Schema is directly relevant to Lucy. Morpho is mostly not.

**Schema's strongest prior is architectural:** continual adaptation can occur in an external, inspectable harness through immutable experience, versioned model artifacts, complete replay, model-based search, and surprise-triggered revision, without changing base-model weights. This strengthens Lucy's existing order from P6 measurement through P13 governed improvement.

**Morpho's strongest prior is representational:** a graph transformation can be local, typed at its boundary, recursively composable, cached by concrete shape, lineage-bearing, substitutable for ablation, and pruned under explicit invariants. Morpho offers no evidence about learning which transformation to apply, discovering causal structure, predicting an environment, or improving a world model.

The combined lesson is not “grow Lucy's graph like a circuit.” It is:

> Let a frontier model or future structure learner propose an explicit typed hypothesis; compile it into an isolated executable challenger; replay it against immutable evidence; evaluate it on future transitions; and promote only through Lucy's existing human-governed lifecycle.

That is a disciplined hypothesis engine around the world model, not self-modifying canon.

## 1. Evidence-weighted prior ledger

| Prior | Source | Evidence | Lucy status | Confidence |
|---|---|---|---|---|
| Immutable experience must outrank editable beliefs. | Schema outer loop and released event logs | Demonstrated harness contract; public benchmark only | **ADOPT NOW** in P6/P9 | High |
| State grounding and transition rules should be jointly falsifiable. | Schema Figure 2 and case studies | Demonstrated in selected public-game traces; no component ablation | **ADOPT NOW** as P7/P9 hypothesis contract | Moderate-high |
| A world hypothesis should be a first-class versioned artifact. | Schema `world_model.py`, notes, snapshots | Demonstrated persistence/auditability | **ADOPT NOW** | High |
| Full-history retrodictive consistency is a useful gate. | Schema `run_backtest` and exact cases | Demonstrated; causal contribution not isolated | **ADOPT NOW** as integrity gate, never sufficient for promotion | High |
| Planning and real action need separate channels. | Schema `run_bfs` vs `commit_actions` | Demonstrated harness separation | **ADOPT NOW** in P8/P12 | High |
| Prediction surprise should invalidate an open-loop plan. | Schema execute loop | Demonstrated in deterministic games | **ADOPT NOW** for exact invariants; **PILOT LATER** probabilistic analogue | High |
| External model artifacts can adapt without weight updates. | Schema | Demonstrated within episodes | **USE AS BASELINE** against live weight learning | Moderate |
| Program models can be more inspectable and searchable than latent vectors. | Schema | Demonstrated on deterministic ARC programs | **PILOT LATER** on deterministic Lucy slices | Moderate-low transfer |
| Local typed graph rewrites are a compact transformation format. | Morpho | Demonstrated for circuit compilation | **PILOT LATER** only if P7/P13 needs a rewrite DSL | Moderate |
| Dependency lineage must be separate from the realized graph. | Morpho materialization graph; Lucy governance | Demonstrated compiler distinction; transfer inferred | **ADOPT NOW** as data-model rule | High |
| Substitution is a clean ablation mechanism. | Morpho cell substitution | Demonstrated in examples | **ADOPT NOW** as experimental discipline | High |
| Recursive graph growth discovers useful world structure. | Morpho | Not tested or implemented | **REJECT** | High |
| Dead-code elimination is a safe knowledge-retirement policy. | Morpho | Valid only for circuit semantics | **REJECT** for Lucy without provenance/retention gates | High |

## 2. Proposed Lucy hypothesis stack

Schema and Morpho fit Lucy only if five objects remain distinct:

```text
1. Evidence ledger
   observed events, actions, outcomes, timestamps, provenance

2. Canonical typed state
   revisioned P7 projection of what Lucy is allowed to claim is observed

3. Hypothesis artifact
   predicted entities, relations, transition rules, executable program,
   probabilistic model, or typed rewrite candidate

4. Evaluation record
   replay results, held-out predictions, calibration, counterexamples,
   decision utility, latency, cost, and resource growth

5. Promotion record
   human decision, policy checks, canary, rollback pointer, deletion lineage
```

Schema sometimes combines state grounding and transition logic in one program. Lucy should permit joint revision while preserving typed boundaries:

\[
H_v = (G_v, T_v, Q_v, U_v),
\]

where \(G_v\) is the candidate state projection/ontology, \(T_v\) the transition predictor, \(Q_v\) any goal/query semantics, and \(U_v\) uncertainty/coverage metadata. `H_v` is derived. It never overwrites observed evidence.

A Morpho-like transformation, if used, should be a proposal:

\[
r:
(G,\text{typed boundary},\text{evidence refs})
\rightarrow
(G',\text{lineage},\text{rollback}).
\]

The rewrite engine supplies deterministic mechanics. A separate proposer supplies the hypothesis. A separate verifier decides whether it earns continued evaluation. A human-governed registry decides promotion.

## 3. What Schema changes in the Lucy roadmap

### P6: strengthen the evidence substrate

Add or confirm:

- append-only raw observation/action events;
- exact sequence IDs and event-time/record-time distinction;
- action legality, policy mask, and execution result;
- content-addressed raw payloads rather than mutable summaries;
- model/schema/policy versions active at decision time;
- a reconstructable “what the system knew then” view;
- immutable counterexamples, including rejected predictions;
- cost of modeling, verification, search, and real action separately.

Schema's trajectory release shows why complete records matter: model hypotheses can survive context compaction because evidence lives outside the model. The lesson is external durable evidence, not 64x64 grid logging specifically.

### P7: make ontology changes explicit hypotheses

Schema's best case studies are representation changes: a “block” becomes carry state; paired regions become a content swap; a cart becomes a board cell. Lucy should support the same epistemic move without letting the model silently rewrite canon.

A state-schema candidate should declare:

- node/edge types added, split, merged, or retired;
- grounding function from observations to each field;
- transition hypotheses that require the change;
- evidence and counterexamples motivating it;
- fields left unmodeled;
- compatibility and migration behavior;
- deletion/correction propagation;
- inverse/rollback or a reason it is impossible.

Morpho's port-boundary and dependency-lineage patterns are useful here. Its recursive growth policy is not.

### P8: preserve the action boundary

Schema gives a concrete implementation pattern for Lucy's existing separation:

```text
deliberate and simulate freely
       |
       v
produce a bounded action proposal
       |
       v
apply feasibility + policy + permission + NOOP comparison
       |
       v
commit through the only real action channel
       |
       v
compare observed vs predicted delta
```

The remaining plan must be invalidated when:

- a hard deterministic invariant fails;
- observed state exits the model's declared support;
- predictive interval/coverage is violated materially;
- permissions or feasibility change;
- the utility/policy version changes.

### P9: add a first-class counterexample ledger

For every prediction mismatch, record:

- pre-state evidence reference;
- proposed action and alternatives;
- model/schema/version;
- predicted delta/distribution and support claim;
- observed immediate delta;
- delayed outcome joins;
- mismatch class: grounding, dynamics, goal, exogenous event, missing observation, clock, or implementation;
- plan suffix invalidated;
- candidate revisions;
- whether the mismatch affects canon, only the challenger, or neither.

Schema's exact mismatch is immediate. Lucy must also handle delayed and censored outcomes; missing feedback remains pending.

### P10-A: add an executable structural challenger, conditionally

The existing hierarchical Bayesian typed graph model remains the incumbent. An executable program model is eligible only for task families with:

- reliable typed state extraction;
- mostly deterministic or explicitly bounded stochastic transitions;
- sufficient repeated structure;
- safe replay/simulation;
- well-defined action semantics;
- a held-out future transition set.

It must compete against:

1. frequency/persistence/recency;
2. deterministic retrieval/cache;
3. direct supervised prediction;
4. the Bayesian graph model;
5. an LLM with tools but without the program harness;
6. program harness without full replay;
7. program harness without fail-closed execution.

### P11: external adaptation before live weight adaptation

Schema adds a serious baseline to the prior synthesis's “retrieval adaptation before weight adaptation” rule:

```text
frozen model
+ immutable experience
+ editable external hypothesis
+ verifier
+ planner
```

Compare this with retrieval-only, periodic isolated refitting, and causal online updates under the same evidence and total cost. If external artifacts match live weight updates, the latter have not earned their governance burden.

### P12-A: certify, search, monitor

Schema's planner lesson transfers only with a stronger certification definition:

| Domain property | Certification |
|---|---|
| Deterministic invariant | Exact replay and exact held-out agreement |
| Stochastic outcome | Proper score, calibration, interval coverage |
| Partial observability | Explicit latent/unknown state and support warning |
| Delayed outcome | Versioned pending target and later chronological join |
| Model boundary | Out-of-support detector and fallback action |

Search depth remains bounded by calibration and realized error. No search should be allowed to exploit an unverified program artifact merely because it replays training history.

### P13: typed proposals, not self-rewriting canon

Morpho's local rewrites and Schema's code revisions can inform challenger packaging:

- deterministic proposal ID;
- typed input/output boundary;
- parent version and evidence references;
- exact diff;
- resource delta;
- replay and held-out results;
- affected downstream dependencies;
- rollback/inverse;
- canary and human approval.

Automatic proposal generation may be allowed later. Automatic self-promotion remains rejected.

## 4. What not to import

### From Schema

- pixel-exact equality as a universal world-model objective;
- “fits all history” as proof of truth;
- public-set score as a held-out capability claim;
- BFS as the default planner for large or stochastic state spaces;
- unrestricted model-written Python in the trusted runtime;
- a scalar benchmark efficiency measure as Lucy's utility;
- automatic ontology revision without typed provenance and review.

### From Morpho

- graph recursion as a learning mechanism;
- cell ancestry as causal world structure;
- fallback exceptions as uncertainty handling;
- compiler DCE as semantic deletion;
- fanout as the only coordination cost;
- visual organicity as evidence of useful representation;
- evolutionary genotype speculation as support for P13-B.

## 5. Decisive experiment sequence

### Experiment 1: evidence and plan-integrity harness

**Phase:** P6/P8  
**Cost:** low  
**Question:** Can Lucy reconstruct every model-mediated action and invalidate a plan on a declared mismatch?

Use a deterministic sandbox. Inject one state change between plan and execution. Require exact reconstruction and zero execution of the stale suffix.

**Pass:** every stale suffix is blocked; no unlogged action; replay identity exact.  
**Falsifier:** any action executes without reconstructable pre-state/model/policy lineage.

### Experiment 2: typed rewrite mechanics

**Phase:** P7 engineering experiment  
**Cost:** low  
**Question:** Does a tiny typed rewrite format make graph migrations more reliable than ordinary code?

Run the property suite in `reviews/13-morpho.md`: typing, deterministic output, idempotence, order invariance, lineage, rollback, correction/deletion propagation, and bounded growth.

**Pass:** fewer defects or materially better audit/rollback at acceptable complexity.  
**Falsifier:** equal or worse correctness with more indirection.

### Experiment 3: program-world-model tournament

**Phase:** P10-A/P12-A  
**Cost:** moderate  
**Question:** Does a Schema-like executable hypothesis improve future prediction and decisions on one deterministic Lucy workflow?

Use frozen chronological train/development/test splits and unseen mechanism families. Include the seven arms listed in P10-A above.

Primary outcomes:

- held-out next-delta correctness or proper score;
- model-support violations;
- action success and regret versus `NOOP`;
- invalid/unsafe action count;
- action efficiency;
- model calls, latency, tokens, CPU, bytes, and artifact growth;
- recovery after a representation-changing counterexample.

**Pass:** the executable model improves held-out decision utility over the generic harness and Bayesian incumbent within total budget.  
**Falsifier:** gains are confined to replay/training levels, or simpler baselines match utility.

### Experiment 4: external artifacts versus weight updates

**Phase:** P11, only after Experiment 3  
**Question:** Is live parameter learning necessary?

Compare frozen-model plus external hypothesis/retrieval, periodic isolated refit, replay, and causal online update. Stress delayed labels, corrections, deletions, and regime change.

**Pass for weight updates:** statistically and practically meaningful adaptation/retention benefit after total governance cost.  
**Falsifier:** external artifacts or periodic refits match performance with better reversibility.

## 6. Combined falsifiers for the research direction

Lucy should downgrade the executable/structural branch if any of the following persists:

1. typed state grounding remains too unreliable for meaningful transition verification;
2. exact-history hypotheses have large chronological generalization gaps;
3. model search exploits errors and produces worse decisions than direct policies;
4. program/rewrite artifacts grow faster than their marginal value;
5. schema proposals are order-sensitive or non-reversible;
6. deletion/correction cannot propagate through hypothesis lineage;
7. a strong retrieval or Bayesian incumbent matches utility at lower total cost;
8. most useful personal-agent outcomes remain too sparse, delayed, censored, or confounded for model discrimination;
9. external hypothesis revision adds no benefit beyond ordinary durable memory;
10. human governance cost dominates the measured benefit.

## Bottom line

Schema strengthens Lucy's direction because Lucy already prioritizes external experience, typed state, explicit action, calibrated models, bounded planning, and governed improvement. It offers a concrete harness pattern and a credible public-benchmark demonstration that those external artifacts can matter enormously.

Morpho does not strengthen the empirical case for growing graph world models. It contributes a handful of implementation contracts for making future graph transformations inspectable and testable.

The actionable combined direction is:

```text
immutable experience
  -> typed state
  -> explicit versioned hypothesis
  -> full replay + chronological holdout
  -> bounded planning
  -> policy/permission commit
  -> surprise monitor
  -> isolated revision proposal
  -> human-governed promotion
```

That is applicable now as a research protocol. The learned graph-growth mechanism remains unproven.
