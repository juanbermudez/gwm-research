# Recent Priors Integration Report

**Date:** 2026-07-17
**Scope:** Schema Harness, MorphoHDL, continual factual learning in model weights, and the 2026 Graph World Models survey
**Research question:** What do these sources actually contribute to a graph-world-model research program for continual learning and effective agent steering through a harness?

## Executive assessment

The four sources support a coherent but cautious research direction:

1. keep durable evidence and factual memory outside model weights;
2. represent relevant entities, relations, revisions, and provenance explicitly;
3. treat a graph as state or memory until action-conditioned prediction is demonstrated;
4. place any predictive model inside a harness that preserves evidence, verifies hypotheses, separates planning from action, monitors surprise, and supports rollback;
5. compare every sophisticated mechanism with a simpler incumbent under the same chronological stream and lifecycle budget.

This is a useful research program. It is not an empirically validated integrated architecture.

The sources do not jointly prove that graph structure is the best representation, that external memory solves continual learning, that program world models generalize to open-ended environments, or that learned graph growth is useful. They do sharpen the experimental burden for each claim.

## Source classification

| Source | Evidence class | Strongest justified contribution | Main limit |
|---|---|---|---|
| Schema Harness | Public-benchmark harness demonstration with released retained traces | Immutable history, executable hypotheses, complete replay, planning/commit separation, surprise-triggered abort | Public-set, fallback-and-retain results; no released reusable harness or held-out stochastic evaluation |
| MorphoHDL | Conceptual graph-rewrite hardware compiler prototype | Typed local rewrites, boundary ports, lineage, substitution, materialization, guarded pruning | No learning, environment, prediction, uncertainty, world-model objective, or graph-growth benchmark |
| Can a Language Model Learn Facts Continually in Its Weights? | Controlled synthetic factual-write study | Sequential weight writes can lose usable access and composition; correct context is a strong incumbent | Context is oracle supplied; no realistic retrieval system, skills, policies, or world dynamics |
| Graph World Models | Eight-page survey and taxonomy | Clear definition, relational-bias taxonomy, open problems, and graph-specific evaluation dimensions | No new model, experiment, baseline, ablation, implementation, or evidence of graph superiority |

## What Schema contributes

Schema is the most directly actionable harness prior.

Its loop can be summarized as:

```text
observe
  -> append immutable transition
  -> edit explicit state and transition hypothesis
  -> replay hypothesis against all recorded evidence
  -> search inside the certified hypothesis
  -> commit a bounded action queue
  -> compare each real transition with prediction
  -> abort and revise on the first surprise
```

This supports five general contracts.

### 1. Evidence outranks the model

The event timeline is append-only. Notes and `world_model.py` may change, but observations and committed actions do not.

The generalizable prior is not pixel storage. It is that a harness must preserve enough evidence to reconstruct what was known, predicted, and done at each decision.

### 2. A world hypothesis should be a first-class artifact

Schema's hypothesis is executable code. Another system might use a probabilistic graph, symbolic transition rules, or a hybrid model. The transferable property is explicit versioning, diffability, testability, and rollback.

### 3. Replay is an integrity gate, not a truth certificate

Replaying every recorded transition can expose contradictions and implementation mistakes. It cannot prove future validity. Many hypotheses can fit finite history.

Any broader system therefore needs:

- training-history replay;
- chronological held-out prediction;
- calibration or coverage for stochastic outcomes;
- explicit support boundaries;
- downstream decision evaluation.

### 4. Planning and action need separate channels

Internal simulation should be cheap and reversible. External action should pass through one commit boundary that reapplies feasibility, permissions, policy, and current state.

### 5. Surprise should invalidate the open-loop suffix

If the environment departs from the model, the rest of the plan is stale. A robust harness should stop, preserve the counterexample, and return to deliberation.

Schema's reported public-set results are unusually strong, and the released retained traces reproduce the published score arithmetic. That verifies log and manifest consistency only. It does not establish held-out generalization or isolate which harness component caused the gain.

## What MorphoHDL contributes

MorphoHDL is not evidence for a learned graph world model.

It compiles a human-written recursive circuit definition into a graph. The compiler does not observe an environment, select a rewrite from data, predict a transition, measure uncertainty, or optimize a world-model objective.

Its useful residue is engineering discipline:

- typed input and output boundaries;
- local parent-to-subgraph replacement;
- explicit base and fallback cases;
- dependency lineage separate from the realized semantic graph;
- cached concrete materializations;
- substitution as an ablation mechanism;
- explicit expansion schedules;
- pruning under checkable invariants.

These patterns may help implement a small schema-migration or graph-transformation layer. They do not imply that recursive growth discovers useful causal structure.

The decisive test is an engineering comparison:

1. implement the same known graph migrations as ordinary explicit functions;
2. implement them in a minimal typed rewrite format;
3. property-test type preservation, determinism, order invariance, lineage, rollback, correction, deletion, and bounded growth;
4. compare defects, review time, runtime, and code size.

If the rewrite layer adds indirection without clearer lineage, rollback, or fewer defects, it should be rejected.

## What the factual-write study contributes

The paper's strongest result is an access problem, not simple erasure.

In the tested Qwen3 regime:

- broad study data makes facts more usable than repeated bare statements;
- sequential writes substantially reduce access to earlier facts;
- forgotten facts retain part of their original statement-likelihood change;
- later answers can be redirected toward the newest fact;
- two facts supplied in context compose far more reliably than the same facts written into weights;
- supplying a forgotten fact in context recovers much of its use.

The practical implication is narrow:

> Durable factual truth should begin as an external, revisioned, addressable record.

This does not imply that all weight learning is bad. Weights may remain useful for skills, representations, stable patterns, compression, or disposable caches. The paper does not test those cases.

It also does not test a real memory system. The context comparator supplies the correct fact. A deployed system must retrieve under:

- aliases and paraphrases;
- stale and conflicting records;
- temporal validity;
- permission boundaries;
- correction and deletion;
- bounded context;
- distractors with similar entities and predicates.

The central metric should be:

```text
retrieval gap
= oracle-context performance
- actual-retrieval performance
```

The gap should then be decomposed into retrieval misses, stale selection, permission filtering, context interference, and reasoning failure despite correct retrieval.

## What the Graph World Models survey contributes

The survey usefully separates three relational biases.

### Graph as connector

Nodes are landmarks or experience fragments. Edges encode reachability, traversability, or association.

For agent systems, the nearest analogue is structured retrieval and episode linkage. This does not establish causal or predictive relevance.

### Graph as simulator

Nodes represent entities and edges represent interactions. The model predicts how structured state changes under action.

This is the core graph-world-model claim:

\[
G_{t+1} \sim T_G(G_t, a_t, h_t)
\]

A practical system should predict a distribution over typed node, edge, attribute, outcome, and delay changes, not one confident graph.

### Graph as reasoner

Nodes and edges encode semantic, episodic, or causal relations.

This is close to a knowledge or memory graph. The survey itself warns that generated relations may be plausible but invalid. Model-proposed edges should therefore remain candidates until grounded in evidence or approved correction.

The most important terminology rule is:

> A graph becomes a world model only when it supports evaluated action-conditioned relational transition.

A graph that improves provenance, correction, deletion, retrieval, or explanation can be valuable without meeting that definition.

## Combined architecture hypothesis

The sources suggest six separable layers:

```text
1. Evidence
   immutable observations, actions, outcomes, timing, costs

2. Canonical memory
   revisioned records with identity, provenance, validity, permission,
   correction, deletion, and export

3. Retrieval and state
   bounded context plus an explicit relational projection

4. Prediction
   isolated model over action-conditioned deltas, outcomes, delays,
   uncertainty, and support

5. Harness steering
   verify, search, compare with NOOP, commit, monitor, abort, recover

6. Governance
   evaluate challengers, canary, approve, roll back, and propagate deletion
```

This decomposition matters because each layer can fail independently.

- Good memory does not imply good retrieval.
- Good retrieval does not imply a world model is necessary.
- Good prediction does not imply a safe policy.
- Good planning does not grant action authority.
- A graph that governs well may not predict better.
- A model that fits history may not generalize.

## Is the direction valid?

**As a research direction: yes.** The decomposition is falsifiable, preserves simpler incumbents, and assigns each source a bounded role.

**As an architectural conclusion: not yet.** Four large uncertainties remain.

### Uncertainty 1: Does graph structure add predictive value?

Required controls:

- flat frequency or recency;
- hierarchical Bayesian or other calibrated flat model;
- engineered relational features;
- relation-preserving graph;
- edge-shuffled sham;
- node-only graph;
- action-hidden and history-hidden ablations.

If shuffled edges preserve the gain, the useful mechanism was not relational structure.

### Uncertainty 2: Does practical retrieval approach oracle context?

External memory is only useful if the right records arrive with correct temporal and permission filters at acceptable latency and token cost.

### Uncertainty 3: Do executable models generalize?

Complete replay may reward retrodiction. A program model must improve future state prediction or decision utility on held-out mechanisms, not merely fit recorded transitions.

### Uncertainty 4: Is continual weight learning necessary?

External records, retrieval adaptation, editable model artifacts, replay, and periodic isolated refits may capture most of the value with better reversibility. Live weight updates should enter only as a matched late challenger.

## Recommended experiment sequence

| Order | Experiment | Incumbent | Challenger | Decisive failure |
|---:|---|---|---|---|
| 1 | Addressed memory | lexical, embedding, and temporal retrieval | typed graph retrieval | no oracle-gap reduction, permission leak, or cost-only gain |
| 2 | Relational prediction | calibrated flat model plus engineered relations | relation-preserving graph model | edge shuffle preserves gain or decision value does not improve |
| 3 | Harness world model | strong tool harness with event-log retrieval | executable hypothesis, replay, search, surprise abort | replay fit does not improve held-out task utility |
| 4 | Typed rewrites | ordinary explicit graph migrations | local rewrite format | more indirection without fewer defects or clearer rollback |
| 5 | Continual weight update | frozen model plus external memory and periodic refit | isolated sequential weight update | no value gain after retention, correction, deletion, and lifecycle cost |

## Recommendations

1. Treat external, revisioned factual memory as the default system of record.
2. Evaluate retrieval separately from reasoning and prediction.
3. Call the graph a state or memory graph until action-conditioned transition is demonstrated.
4. Use the Graph World Models taxonomy to separate connector, simulator, and reasoner claims.
5. Adopt Schema's evidence, replay, commit, monitoring, and counterexample contracts.
6. Pilot executable models only on deterministic or explicitly bounded slices.
7. Reject MorphoHDL as evidence for learned world-model growth.
8. Use typed graph rewrites only if they beat ordinary migrations as an engineering tool.
9. Keep predicted and model-proposed relations separate from observed or approved records.
10. Preserve a simple incumbent and a permanent stop rule at every stage.

## Final boundary

The recent work strengthens a disciplined way to study graph world models. It does not establish a final architecture.

The most defensible near-term system is an external evidence and memory layer feeding bounded context through an inspectable harness. A learned graph world model should be added only if relation-preserving prediction improves calibration and decisions beyond strong flat and retrieval baselines. Continual weight learning should be added only if external adaptation and periodic refitting leave measurable value on the table.

That is enough to justify the research program. It is not enough to claim that the program has succeeded.

## Primary sources

- [Schema Harness](https://schema-harness.github.io/)
- [MorphoHDL](https://paradigms-of-intelligence.github.io/morpho/)
- [Can a Language Model Learn Facts Continually in Its Weights?](https://arxiv.org/abs/2607.11020)
- [Graph World Models: Concepts, Taxonomy, and Future Directions](https://arxiv.org/abs/2604.27895)

## Local audits

- [Schema review](../reviews/12-schema-harness.md)
- [MorphoHDL review](../reviews/13-morpho.md)
- [Continual factual weight-write review](../reviews/14-external-memory-continual-learning.md)
- [Graph World Models review](../reviews/15-graph-world-model.md)
- [Schema and Morpho priors](../priors/schema-morpho-priors.md)
- [External-memory and graph-world-model priors](../priors/external-memory-gwm-priors.md)
