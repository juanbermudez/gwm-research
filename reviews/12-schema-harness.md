---
schema_version: 1
goal_id: oak-priors-for-lucy
artifact_kind: paper_review
owner: schema-morpho-review
source_title: "Schema: Frontier Models with Our Harness Achieve ~99% on ARC-AGI-3 Public"
source_url: "https://schema-harness.github.io/"
source_year: 2026
reviewed_at: 2026-07-17
evidence_cutoff: 2026-07-17
overall_verdict: "ADOPT NOW for the immutable-history, executable-model, complete-replay, plan-commit, and fail-closed execution contracts; PILOT LATER as a narrow deterministic program-world-model challenger, not as Lucy's default world model"
confidence: "high on the released public-set score arithmetic and architecture; moderate on the controlled Claude harness effect; low on held-out transfer and Lucy usefulness"
---

# Schema: a critical review for Lucy

## Executive verdict

**Verdict: `ADOPT NOW` the harness contracts; `PILOT LATER` the program-world-model mechanism. Do not replace Lucy's calibrated typed graph model with Schema. Confidence: high on the contract recommendation, low-to-moderate on transfer.**

Schema is the most directly relevant recent prior in this review. It operationalizes several commitments already present in Lucy's P6-P13 plan:

1. preserve an append-only record of observations and actions;
2. make the current world hypothesis an explicit, versionable artifact;
3. replay that hypothesis against the full record;
4. plan in the model only after it passes a verifier;
5. send external actions through a separate commit boundary; and
6. abort the remaining plan on the first predictive surprise.

Those are strong harness contracts even if Schema's empirical result fails to transfer.

The strongest counterargument is that Schema is **not a research paper, not independently benchmark-verified, and not evaluated on held-out games**. Its 98.98% and 95.35% scores are self-reported on the 25 ARC-AGI-3 Public games. Each headline score retains the better result after a fixed fallback rerun, and the public games were available during development. The official release contains trajectories and a scorer, but no reusable implementation of the Schema harness. The result therefore supports the claim that an executable-model harness can work extremely well on this public deterministic benchmark. It does not establish general mechanism discovery, continual learning, a frozen-harness result, Semi-Private performance, or usefulness in Lucy's stochastic personal-agent environment ([project article, Figure 1 and “Verification status”](https://schema-harness.github.io/)).

I independently downloaded the official trajectory release at revision `0a0858a9e61a68d1e83142d9e4e3d66fc779c403` and ran its dependency-free scorer over all 50 released `events.jsonl` files. It reproduced 95.35% for GPT-5.6 Sol and 98.98% for Claude/Fable, with all event-derived scores matching both manifests. This validates the released score arithmetic and log consistency. It does **not** validate the environment observations, the human baselines, the missing harness code, or held-out performance.

## 1. Source integrity and evidence labels

Primary sources:

- Guanning Zeng et al., [Schema project article](https://schema-harness.github.io/), Impossible Research, 15 July 2026.
- [Official ARC-AGI-3 Schema Gameplay Trajectories](https://huggingface.co/datasets/schema-harness/arc-agi-3-schema-traces), revision `0a0858a9e61a68d1e83142d9e4e3d66fc779c403`, uploaded 16 July 2026.
- The release's [README and scoring contract](https://huggingface.co/datasets/schema-harness/arc-agi-3-schema-traces/blob/0a0858a9e61a68d1e83142d9e4e3d66fc779c403/README.md).

This review uses:

- **DEMONSTRATED**: reported result within the public benchmark and released artifacts.
- **RECOMPUTED**: reproduced locally from the official release.
- **INFERRED**: a transfer claim supported by the mechanism but not tested.
- **PROPOSED**: a Lucy experiment or architecture recommendation.

## 2. Claim ledger

| Claim | Status | Exact boundary |
|---|---|---|
| Schema reaches 98.98% with the Claude/Fable pairing and 95.35% with the Sol pairing on ARC-AGI-3 Public. | **RECOMPUTED** | The official scorer reproduced both means from 50 released event logs. This is a public-set, retained-run result, not independent ARC Prize verification or held-out evaluation. |
| The harness, rather than changed model weights, causes a large gain. | **DEMONSTRATED partially** | The matched Claude row changes the process around the same Opus/Fable pairing and reports 42.83% for the final generic Claude Code scratch snapshot versus 98.98% for Schema. This is the strongest causal evidence, but it is one benchmark/configuration and not a factorial ablation of each harness component ([Figure 5](https://schema-harness.github.io/)). |
| The Sol result is an 82.02-point harness improvement over the official baseline. | **REJECTED as a controlled effect** | The article explicitly labels the comparison contextual: Schema retains xhigh/max runs; the official 13.33% Public reference is a best single Sol-max variant under a different harness. |
| Exact full-history replay improves action efficiency. | **DEMONSTRATED associationally** | The article reports exact induced programs in 14/25 games and 1.6-5.0x fewer actions than the human reference, with detailed cases. There is no randomized ablation that disables full-history replay while holding all else fixed. |
| A verified program is a trustworthy world model. | **DEMONSTRATED only retrodictively** | `run_backtest` establishes consistency with recorded transitions. Many programs can fit finite history yet fail out of sample; exact replay is necessary, not sufficient. |
| Jointly revising the state representation and transition rule is useful. | **DEMONSTRATED in selected traces** | WA30, DC22, LF52, and FT09 show representation changes preceding useful models. The mechanism is agent-authored code revision, not an identified learning algorithm or guaranteed search procedure. |
| Schema continually learns. | **TRUE only as external artifact adaptation** | The base-model weights remain fixed. Persistent code, notes, and history change during an episode. This is continual adaptation in the harness, not continual weight learning or long-term personal-agent learning. |
| Schema is reproducible end to end. | **NOT YET** | Trajectories, snapshots, session data, world-model files, manifests, and a scorer are released. The reusable harness and evaluation driver are not present in the official file inventory; Semi-Private artifacts are absent. |

## 3. Formal mechanism

Schema has no learned parametric world-model objective. Its “world model” is a program synthesized and edited by a frontier coding model.

Let the immutable timeline after time \(t\) be

\[
\mathcal D_t = \{(o_i,a_i,o_{i+1},m_{i+1})\}_{i=0}^{t-1},
\]

where \(o_i\) is the raw 64x64 color grid, \(a_i\) is a legal action, and \(m_{i+1}\) includes terminal flags such as `level_up`, `dead`, or `win`.

The editable theory contains:

\[
g_\phi:o\rightarrow s,\qquad
f_\theta:(s,a)\rightarrow(\hat s',\hat m'),\qquad
q_\psi:s\rightarrow\{0,1\},
\]

corresponding to state grounding, `step(state, action)`, and `is_goal`. In practice these pieces can be entangled in one Python program. The verifier evaluates the candidate against every checkable transition:

\[
C(\phi,\theta;\mathcal D_t)
=
\bigwedge_{i<t}
\left[
\operatorname{render}\!\left(f_\theta(g_\phi(o_i),a_i)\right)
= o_{i+1}
\land
\hat m_{i+1}=m_{i+1}
\right].
\]

If certification fails, the mismatch is returned as a concrete counterexample. The model may revise either the state abstraction \(g_\phi\) or transition rule \(f_\theta\), then rerun the complete backtest. This is the substantive point in Figure 2: state grounding and mechanism discovery are coupled because a persistent transition failure can falsify the ontology, not just a rule.

When certification passes, breadth-first search explores the simulator:

\[
\pi_{\text{plan}}
=
\operatorname{BFS}(s_t,f_\theta,q_\psi).
\]

Only `commit_actions` can alter the real environment. After every committed action, Schema compares the observation with the model prediction. A mismatch invalidates the unexecuted suffix and returns control to deliberation. The complete loop is:

```text
observe
  -> edit state/transition program
  -> replay all history
  -> search certified program
  -> commit bounded action queue
  -> compare every real transition
  -> on mismatch: abort queue, append evidence, revise
```

The article also describes active experimentation: if multiple hypotheses fit history, choose an action on which they disagree. Formally, a useful experiment could maximize model disagreement or expected information gain per real-action cost:

\[
a^\*=\arg\max_{a\in A_{\text{safe}}}
\frac{\mathbb E[\Delta I(H;O_{t+1}\mid a)]}{c(a)}.
\]

Schema does not specify or benchmark this objective as an algorithm. The frontier model chooses the probe through reasoning.

## 4. Evaluation and ablations

### 4.1 Metric

For completed level \(i\), human actions \(h_i\), and agent actions \(a_i\):

\[
\ell_i=\min\left(115,\;100(h_i/a_i)^2\right).
\]

Levels are weighted by one-based level index. Incomplete levels score zero, and a completion cap prevents an incomplete game from reaching 100:

\[
\mathrm{RHAE}
=
\min\left(
\frac{\sum_i i\ell_i}{\sum_i i},
\;100\frac{\sum_{i\in\text{completed}}i}{\sum_i i}
\right).
\]

The benchmark mean is the unweighted mean across 25 games ([release README, “Scoring”](https://huggingface.co/datasets/schema-harness/arc-agi-3-schema-traces/blob/0a0858a9e61a68d1e83142d9e4e3d66fc779c403/README.md)).

### 4.2 Reported results

| Configuration | Public games | Result | Evidential status |
|---|---:|---:|---|
| Schema, Opus 4.8 first; Fable 5 fallback below 80; retain better game score | 25 | 98.98% | Self-reported; locally recomputed from released logs |
| Schema, GPT-5.6 Sol xhigh first; Sol max fallback below 80; retain better game score | 25 | 95.35% | Self-reported; locally recomputed from released logs |
| Generic Claude Code scratch snapshot with same Opus/Fable pairing | 25 | 42.83% | Controlled harness comparison reported in Figure 5; raw baseline artifact was not part of the trajectory release reviewed here |
| Official Sol max reference | 25 Public / Semi-Private | 13.33% / 7.78% | Contextual calibration, not a matched ablation |

The official release contains 50 retained trajectories: 49 wins and 365/366 levels. The Sol collection has 24 wins and 182/183 levels; the Claude/Fable collection has 25 wins and 183/183 levels.

### 4.3 What is missing

There is no reported component ablation for:

- append-only history versus bounded context alone;
- exact replay versus recent-window replay;
- program model versus a structured non-executable graph;
- BFS versus direct model-generated plans;
- fail-closed step checking versus open-loop execution;
- active discriminating probes versus generic exploration;
- explicit state grounding versus pixel-to-transition code;
- fixed single run versus fallback-and-retain selection.

There is also no frozen-harness evaluation on Semi-Private games, no stochastic environment, no delayed or censored outcomes, no permission-constrained action space, no model-calibration curve, and no total compute/cost comparison. These omissions are decisive for Lucy.

## 5. World-model semantics and lifecycle

Schema's model is:

- **symbolic and executable**: a Python transition simulator;
- **retrodictively verifiable**: every recorded transition can be replayed;
- **searchable**: BFS can enumerate modeled successors;
- **editable**: model revisions are ordinary code diffs;
- **persistent outside model weights**: code, notes, and timeline survive context compaction.

It is not:

- probabilistic or calibrated;
- guaranteed minimal or identifiable;
- typed at the Lucy graph-schema level;
- guaranteed to distinguish observed from inferred state internally;
- learned by a fixed algorithm;
- safe to execute outside a sandbox;
- deletion-aware or multi-user-governed;
- a graph world model by construction.

Its lifecycle is informal but useful: propose code, backtest, install as the live candidate, plan, monitor, and revise on surprise. Lucy must strengthen this with immutable version IDs, training/evaluation separation, typed provenance, held-out transitions, canarying, permissions, and rollback.

## 6. Replication audit

### What passed locally

- Downloaded the official release at immutable revision `0a0858a9e61a68d1e83142d9e4e3d66fc779c403`.
- Selected the 50 `events.jsonl`, 50 `run.json`, manifests, baselines, README, and scorer: 412 MB.
- Ran `python3 score_trajectories.py --compact`.
- Recomputed all 50 trajectory scores.
- Matched both manifests exactly.
- Reproduced 95.35%, 98.98%, 49/50 wins, and 365/366 levels.

### What this does not reproduce

- generation of a trajectory from a clean environment;
- Schema's model-editing and tool-control harness;
- the generic Claude baseline;
- official ARC Prize verification;
- any Semi-Private or held-out score;
- environment correctness or human-baseline provenance;
- the claim that exact world models caused the aggregate gain.

**Replication status: score-level reproduction passed; system-level reproduction blocked by missing harness implementation. Confidence: high.**

## 7. Applicability to Lucy

| Lucy phase | Warranted implication | Boundary | Disposition |
|---|---|---|---|
| **P6** | Preserve append-only observations/actions and make every model claim replayable against exact evidence. | Lucy's events are irregular and may have pending outcomes; replay integrity is not usefulness. | **ADOPT NOW** |
| **P7** | Version state-grounding schemas and transition hypotheses together; let counterexamples challenge the ontology. | Candidate abstractions remain derived, never canonical observations. | **ADOPT NOW** as schema/governance contract |
| **P8** | Separate deliberation from the only action-commit channel; discard an open-loop plan after surprise. | Keep feasibility, policy masks, `NOOP`, ask, defer, and information actions. | **ADOPT NOW** |
| **P9** | Create a mismatch/counterexample ledger with exact pre-state, action, predicted delta, observed delta, model/schema version, and attribution status. | Delayed/censored outcomes require later joins, not immediate exact equality. | **ADOPT NOW** |
| **P10-A** | Add an executable program-model arm for deterministic, well-instrumented task families. | It is a challenger to frequency/recency and the Bayesian typed graph incumbent, not a replacement. | **PILOT LATER** |
| **P11** | External memory and artifact revision can provide adaptation without live weight updates. | Schema does not compare external adaptation with weight updates or establish long-term retention. | **USE AS BASELINE** |
| **P12-A** | Search only inside a certified model; check predictions during real execution and abort on surprise. | Exact certification must become calibrated coverage/tolerance for stochastic workflows. | **PILOT LATER** after P10-A |
| **P13-A** | Treat model/schema edits as isolated proposals with lineage, replay, held-out gates, canary, and rollback. | No automatic promotion from retrodictive fit. | **ADOPT NOW** as governance design |

### The crucial transfer modification

Lucy cannot require pixel-exact deterministic replay for most personal workflows. A useful analogue is a typed predictive contract:

\[
\Pr(\Delta S,O,\tau\mid S,A,M_v)
\]

with proper scores, interval coverage, explicit unmodeled fields, and hard invariants for deterministic subcomponents. “Backtest green” should mean:

1. exact agreement on declared deterministic invariants;
2. calibrated probabilistic coverage on stochastic outcomes;
3. no future leakage;
4. held-out predictive value beyond replay fit; and
5. acceptable downstream decision utility and total cost.

## 8. Cheapest decisive Lucy experiment

**Experiment: executable-model harness on one deterministic tool workflow.**

Choose a bounded workflow with exact state and safe reversible actions, such as manipulating a synthetic file/task graph or a sandboxed calendar replica. Freeze 60 mechanism families with chronological levels and introduce representation-changing rules in later levels.

Arms:

1. strong deterministic retrieval/rule baseline;
2. frontier model with generic tools and the same context budget;
3. Schema-like harness with immutable timeline, editable `step`, full replay, bounded search, and fail-closed execution;
4. Lucy's typed hierarchical Bayesian graph model;
5. Schema-like harness without complete-history replay;
6. Schema-like harness without stepwise surprise abort.

Pre-register:

- held-out mechanism families and future levels;
- exact next-state accuracy and unmodeled-field rate;
- plan success, unsafe/invalid action rate, and action efficiency;
- discovery actions, model-edit count, wall time, model calls, tokens, bytes, and p95 latency;
- replay-to-heldout generalization gap;
- recovery time after an ontology-changing counterexample.

**Promotion criterion:** the program arm must improve held-out task utility or action efficiency over both the generic harness and Bayesian incumbent while respecting cost and safety limits. Retrodictive exactness alone does not count.

**Falsifiers:**

- exact-history programs do not generalize to future levels;
- representation revisions are frequent but not predictively useful;
- search exploits model bugs faster than stepwise checking catches them;
- stochastic or partially observed state makes executable certification brittle;
- the Bayesian graph model or retrieval-only baseline matches utility at lower cost;
- program synthesis/editing latency violates Lucy's interaction budget.

## Bottom line

Schema validates a central Lucy intuition: **adaptation can live in an auditable external harness rather than in opaque weight changes**. Its most valuable contribution is not the near-ceiling number. It is the architecture of immutable evidence, explicit hypothesis, full replay, bounded model search, a separate commit channel, and surprise-triggered invalidation.

Adopt those contracts now. Pilot executable program models only on deterministic slices after P9. Do not generalize a public-grid result into evidence for Lucy's graph ontology, probabilistic world model, continual learning, or autonomous model promotion.
