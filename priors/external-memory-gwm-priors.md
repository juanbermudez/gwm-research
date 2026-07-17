# External-memory and graph-world-model priors for Lucy

**Synthesis date:** 2026-07-17  
**Sources:** Charles O'Neill, [*Can a Language Model Learn Facts Continually in Its Weights?*](https://arxiv.org/abs/2607.11020) and Jiawei Liu et al., [*Graph World Models: Concepts, Taxonomy, and Future Directions*](https://arxiv.org/abs/2604.27895), audited in `reviews/14-external-memory-continual-learning.md` and `reviews/15-graph-world-model.md`  
**Overall verdict:** **Adopt external, addressable, revisioned memory as Lucy's factual system of record now. Use graph structure as a typed state and evaluation interface now. Pilot learned graph dynamics only after P9, against simpler matched baselines.**  
**Confidence:** high on system-of-record and claim boundaries; moderate on graph-conditioned retrieval; low-to-moderate on learned graph-dynamics gains.

## 1. The combined prior

The two papers become more useful when read together:

- The Baseten paper shows that a weight write can leave content stored but make it unreachable, and that two written facts can fail joint use even before subsequent writes. Supplying the correct facts in context restores a usable address.
- The graph-world-model survey says graph structure can represent entities and relations, but a graph becomes a world model only when it supports action-conditioned relational transition. It also identifies correction, probabilistic futures, verification, and graph-specific evaluation as unresolved.

The resulting architecture is not “put a graph neural network in Lucy.” It is:

1. **Canonical external record layer:** immutable events and revisioned typed memories, with provenance, confidence, temporal validity, permissions, correction, and deletion.
2. **Address layer:** deterministic or learned retrieval that selects a bounded, inspectable subgraph and its source records.
3. **State layer:** a current graph projection derived from records, never from an unverified model assertion alone.
4. **Prediction layer:** an isolated world model that predicts action-conditioned distributions over typed deltas, outcomes, delays, and uncertainty.
5. **Decision layer:** a policy compares feasible actions and `NOOP`; policy masks remain external and authoritative.
6. **Governance layer:** challengers cannot overwrite canon, promote themselves, or bypass deletion, lineage, canary, and rollback.

This cleanly separates **memory**, **retrieval**, **prediction**, and **decision**. Most “agent world model” designs blur them. Lucy should not.

## 2. Priors to adopt

### Prior A: weights are not the system of record

**Evidence:** In arXiv:2607.11020, forgotten facts retain 57–67% of drift-corrected statement-likelihood lift while their questions fail; joint use is 32% with both facts in weights versus 91% with both in context (§5, Figures 9–10).

**Lucy rule:** facts, preferences, constraints, permissions, and corrections remain in an external portable store. A parameter update may compress a stable pattern, but canonical truth and deletion authority remain external.

**Verdict:** `ADOPT NOW`  
**Confidence:** high for factual memory, low for skills or policies.

### Prior B: continual factual learning is primarily an addressing problem

**Evidence:** Later weight writes redirect old questions toward newer facts, while supplied context restores forgotten study facts to 77–80%. The paper calls this “question-keyed” storage (§5 and §9).

**Lucy rule:** every retrieved item must have an explicit record ID, retrieval score, temporal filter, permission decision, and provenance path. The system must log relevant records that were rejected as well as selected.

**Verdict:** `ADOPT NOW`  
**Confidence:** moderate-to-high.

### Prior C: the oracle-context gap is the real retrieval benchmark

**Evidence:** The Baseten comparator supplies the correct fact. It does not evaluate retrieval.

**Lucy rule:** always report:

\[
\text{retrieval gap}
=\text{oracle-context performance}
-\text{actual-retrieval performance}.
\]

Split the gap into:

- retrieval miss;
- stale/conflicting selection;
- permission-filter rejection;
- context interference;
- answer/reasoning failure despite correct retrieval.

**Verdict:** `ADOPT NOW`  
**Confidence:** high.

### Prior D: a graph is state structure, not proof of a world model

**Evidence:** arXiv:2604.27895 defines structural abstraction \(G_t=\psi(o_t)\) and relational transition \(G_{t+1}=T_G(G_t,a_t,h_t)\). The paper is a survey with no new experiment.

**Lucy rule:** P7 may call its artifact typed graph state or memory graph. Lucy earns “graph world model” only when a model predicts calibrated action-conditioned node, edge, attribute, outcome, and delay distributions on chronological held-out data.

**Verdict:** `ADOPT NOW` as terminology discipline  
**Confidence:** high.

### Prior E: graph advantage requires relational negative controls

**Evidence:** The survey offers no graph-versus-flat ablation.

**Lucy rule:** every P10 graph challenger must include:

- edge-shuffled sham;
- node-only ablation;
- graph versus engineered relational features;
- action-hidden ablation;
- history-hidden ablation;
- equal compute, storage, and tuning budget.

If edge shuffling preserves the gain, the mechanism is not relational.

**Verdict:** `ADOPT NOW` for the evaluation contract; `PILOT LATER` for the model  
**Confidence:** high.

### Prior F: graph correction must remain evidence-led

**Evidence:** The survey calls lifetime topology correction an open problem and warns that LLM-generated semantic edges can be plausible but invalid (§6.1 and §6.3).

**Lucy rule:** observed edges come from event contracts or approved user corrections. LLMs may propose candidates. Inferred edges retain confidence, provenance, expiry, and never become observed state without a valid transition.

**Verdict:** `ADOPT NOW`  
**Confidence:** high.

### Prior G: probabilistic relational prediction comes before planning

**Evidence:** The survey criticizes deterministic next-graph models as overconfident and calls for multiple plausible futures (§6.2).

**Lucy rule:** P10-A should estimate:

\[
p(\Delta G,y,\tau\mid G,a,c)
\]

for every feasible action and `NOOP`, not emit one imagined future. P12 may roll forward only while one-step calibration, value-aware error, and policy-mask invariants hold.

**Verdict:** `ADOPT NOW` as a P10/P12 contract; `DEFER` implementation until eligible data exists  
**Confidence:** high on the contract, low-to-moderate on feasible estimation.

## 3. What these papers do not justify

| Tempting conclusion | Why it is unsupported | Disposition |
|---|---|---|
| “External memory solves continual learning.” | The Baseten paper evaluates oracle factual context, not real retrieval, skills, policies, representations, or delayed outcomes. | `REJECT` |
| “Never update model weights.” | Broad study data and frozen-teacher writes create usable knowledge and can act as caches; the paper's boundary is canonical, composable, durable facts. | `REJECT` |
| “Lucy already has a graph world model.” | A typed graph without calibrated action-conditioned transitions is state/memory, not a world model. | `REJECT` |
| “Graphs improve prediction.” | The survey runs no such comparison. | `REJECT` until tested |
| “Graph edges are causal.” | Semantic association, temporal order, and causal effect are different. The survey itself treats causal discovery as a separate subclass. | `REJECT` |
| “Dynamic learned topology should replace deterministic revisions.” | The survey calls dynamic topology an open problem. | `DEFER` |
| “Graph rollouts make planning safe.” | Structural fidelity does not imply calibrated outcomes or policy compliance. | `REJECT` |
| “Parameter conflict metrics can protect memory.” | One-step gradient prediction in the Baseten paper does not forecast final forgetting, and targeted projection matches random projection. | `REJECT` as default |

## 4. Revised Lucy phase map

### P6: make the channels observable

Add fields to the Experience Archive and paired-run report:

- `knowledge_channel`: observation, canonical memory, retrieved context, parametric prior, user statement, oracle-only;
- selected record IDs and rejected candidate IDs;
- context tokens and retrieval latency;
- graph construction/update bytes and time;
- correction/deletion lineage;
- whether a prediction used observed, retrieved, or inferred edges.

**Gate:** every reported memory or world-model gain can be decomposed by channel and cost.

### P7: external typed graph is canonical

Minimum record semantics:

- stable identity;
- entity and relation type;
- valid time and recorded time;
- source provenance;
- confidence;
- permission scope;
- supersedes/retracts links;
- expiry;
- correction and deletion tombstones;
- portable export.

The graph projection is derived and rebuildable. Predicted or LLM-proposed edges are separate candidate records.

**Gate:** exact reconstruction, correction, permission, deletion, and export/import tests pass before learned graph updates.

### P8: prove addressing

Build a deterministic retriever that returns:

- bounded record/subgraph packet;
- source pointers;
- reason codes;
- temporal and permission decisions;
- rejected candidates;
- estimated uncertainty.

Run EM-1 from review 14.

**Gate:** actual retrieval closes a preregistered fraction of the oracle-context gap and has zero permission leakage.

### P9: make transitions learnable

Construct:

\[
(G_t,\ a_t,\ \text{observation}_{t+1},\ \Delta G_{t+1},\
y_{t+\tau},\ \tau,\ \text{attribution status})
\]

without future leakage. Missing feedback remains pending or censored. Corrections preserve old and new versions.

**Gate:** enough attributable transitions exist for each target; target density, delay, missingness, and action support are reported before model selection.

### P10-A: flat incumbent first, graph challenger second

Tournament:

1. frequency/recency;
2. hierarchical Bayesian flat model;
3. Bayesian model plus explicit relational features;
4. graph transition model;
5. edge-shuffled graph;
6. node-only and action-hidden ablations.

Run GWM-1 from review 15.

**Gate:** graph structure improves chronological calibration and downstream one-step decision value after cost matching. Otherwise retain the flat incumbent.

### P11-A: learn retrieval before live weight updates

The first learned policy should improve what evidence enters context, with safe abstention and propensity-aware evaluation. It should not write user facts into weights.

**Gate:** learned retrieval beats deterministic retrieval without permission, correction, calibration, or cost regressions.

### P12-A: bounded relational counterfactuals

One-step action-versus-`NOOP` first. A predicted graph delta remains hypothetical. Short rollouts are admitted only while:

- per-step graph and outcome calibration passes;
- policy masks are reapplied;
- model exploitation tests remain below thresholds;
- corrections and deleted records cannot reappear.

### P13-A: governed compression and learning

Only here should Lucy test whether stable repeated patterns deserve:

- cached adapters;
- distilled representations;
- localized modules;
- other parameter updates.

Every challenger retains a frozen reference, immutable training-data manifest, deletion audit, canary, rollback, and capacity budget. Canonical records remain external.

## 5. Three decisive experiment cards

### EM-1: Does external typed memory work without an oracle?

**Question:** Can a bounded retriever find the right factual records, compose them, obey time/permission rules, and approach the oracle-context ceiling?

**Primary comparison:** typed graph retrieval versus lexical, embedding, no-memory, and oracle context.

**Win:** better strict composition/correction accuracy and calibration at zero permission leaks and bounded p95 latency.

**Kill:** graph retrieval matches simple retrieval only by using more tokens or future metadata; any permission/deletion failure; oracle gap remains dominated by retrieval errors.

**Cost:** lowest; P7/P8 artifact-level test; no model training required.

### GWM-1: Does relation structure improve prediction?

**Question:** Does graph structure improve action-conditioned prediction beyond flat features?

**Primary comparison:** calibrated graph challenger versus hierarchical Bayesian flat incumbent, engineered relational features, and edge-shuffled sham.

**Win:** improved chronological log loss, Brier score, calibration, unseen-recombination performance, and one-step decision regret after equal cost.

**Kill:** shuffled edges retain the gain; graph fidelity rises without outcome value; calibration or cost worsens.

**Cost:** medium; only after P9 target eligibility.

### JOINT-1: Does predictive graph retrieval beat memory-only reasoning?

**Question:** Is a learned transition model useful after the correct subgraph is already retrieved?

**Conditions:**

1. retrieved facts + frozen LLM;
2. retrieved facts + flat predictor;
3. retrieved facts + graph predictor;
4. oracle subgraph + each predictor;
5. wrong-but-plausible retrieved subgraph stress test.

**Win:** graph predictor adds calibrated action/outcome value beyond correct retrieval and fails safely under wrong context.

**Kill:** frozen LLM or flat predictor matches it; graph predictor confidently amplifies retrieval errors; predicted edges contaminate canonical state.

**Cost:** medium-high; P10-A/P12-A boundary.

## 6. Decision matrix

| Decision | Recommendation | Confidence |
|---|---|---|
| Canonical factual memory location | External revisioned store | High |
| Retrieval representation at P8 | Typed graph plus simpler lexical/embedding baselines | Moderate |
| Continual factual weight updates | Not default; isolated late challenger only | High |
| P10 incumbent | Hierarchical Bayesian flat model | Moderate |
| Graph model | Relation-preserving challenger with shams | Moderate |
| Learned dynamic topology | Defer until deterministic revision baseline fails | High |
| LLM-authored edges | Candidate-only, verified before admission | High |
| Probabilistic next-state prediction | Required contract | High |
| Multi-step graph planning | Defer until one-step calibration and value gates pass | High |

## 7. Final recommendation

The new evidence makes Lucy's existing staged direction stronger, not more exotic.

The near-term proof of concept should be an **addressed, typed, external experience graph feeding bounded context**, evaluated against an oracle-context ceiling. The later world-model proof should be a **calibrated predictor over that graph**, evaluated against flat and relation-ablated controls. These are separate demonstrations.

If addressed memory alone produces useful continual adaptation, Lucy should keep that simpler system. If relational prediction adds measurable calibrated decision value, the graph world model earns a pilot. If it does not, the graph remains a valuable state and provenance interface without becoming a learned cognitive architecture.
