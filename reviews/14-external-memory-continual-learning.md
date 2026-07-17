---
schema_version: 1
goal_id: oak-priors-for-lucy
artifact_kind: source_review
owner: memory-gwm-review
source_id: 14
source_title: "Can a Language Model Learn Facts Continually in Its Weights?"
source_year: 2026
reviewed_at: 2026-07-17
review_status: COMPLETE
verdict: ADOPT_NOW
confidence: high_on_paper_audit_moderate_on_external_memory_transfer_low_on_skill_or_policy_transfer
---

# Can a Language Model Learn Facts Continually in Its Weights?

## Executive verdict

**Verdict: `ADOPT NOW`, but only the system-of-record boundary. Keep durable, correctable facts outside model weights and retrieve them into bounded context. Treat any later weight update as a disposable cache or challenger, never as Lucy's canonical memory.**

The user's characterization is directionally correct but too broad. This Baseten paper does **not** show that external memory is generally superior to continual weight updates for skills, policies, representations, or world-model dynamics. It shows something narrower and highly relevant: in Qwen3-4B, facts written through sequential LoRA or full fine-tuning often become behaviorally unreachable, fail composition even before later writes, and remain less reliable than the same facts supplied in the prompt. The paper's best evidence supports **external canonical factual memory plus context delivery**, not “never update weights.”

The crucial result is not ordinary catastrophic forgetting. Forgotten facts retain much of the log-probability lift produced by their original write, while later questions route to newer facts. The failure is therefore consistent with **lost access to stored content**, not literal erasure. This matters for Lucy because its P7 typed memory and P8 context packets provide explicit addresses, provenance, correction, deletion, and permission filtering that parametric storage does not.

The paper still leaves a major hole: its context comparator is an oracle that supplies the correct fact. It does not implement retrieval, rank memories under ambiguity, measure stale or conflicting records, enforce permissions, or charge context-window, latency, and storage costs. Lucy must earn the practical result with a chronological retrieval evaluation.

**Confidence:** high that the paper establishes an access and composition problem for sequential factual weight writes in its tested regime; moderate that external typed memory will be Lucy's best continual factual channel; low that the result transfers to learned skills, action policies, representations, or transition dynamics.

## 1. What was actually tested

The primary source is Charles O'Neill, [*Can a Language Model Learn Facts Continually in Its Weights?*](https://arxiv.org/abs/2607.11020), arXiv:2607.11020v2 (2026). The reviewed local copies are `sources/pdf/14-continual-facts-in-weights.pdf` and `sources/text/14-continual-facts-in-weights.txt`.

The paper compares two channels for newly invented facts:

1. **Weight channel:** train an adapter on a fact, merge it into the running Qwen3 model, then repeat for later facts.
2. **Context channel:** keep the original weights frozen and place the fact statement in the prompt at evaluation time.

The primary evaluation uses 247 synthetic one-sentence facts about invented entities, usually contradicting a familiar default. It asks five types of held-out questions:

- recall;
- paraphrase;
- one-step application;
- composition with unstated world knowledge;
- counterfactual override of the pretrained prior.

The untrained model is the floor. The original model with the relevant fact in its prompt is the ceiling. Questions are kept only when the floor fails; evaluation uses deterministic checks plus model judges, with a second-family confirmation policy for passes. The paper predefines floor, ceiling, truncation, leak-audit, and pass-audit gates (§2 and Appendix A.4, PDF pp. 3–4 and 25–26).

This is a strong apparatus for the question “can the model use and retain these discrete synthetic facts?” It is not an evaluation of:

- real user memories;
- multi-user or permission-scoped retrieval;
- evolving beliefs with explicit supersession;
- continuous sensorimotor learning;
- skills or policies;
- action-conditioned world dynamics;
- a deployed retrieval system.

## 2. Formal setup and measurements

### 2.1 Supervised factual write

For fact-specific training data \(D_s\), supervised fine-tuning minimizes token-level negative log likelihood:

\[
\mathcal{L}_{\mathrm{SFT}}(\theta)
=-\mathbb{E}_{(x,y)\sim D_s}\sum_t \log \pi_\theta(y_t\mid x,y_{<t}).
\]

The paper contrasts two data regimes:

- **bare statement:** the same fact in two trivial framings;
- **study data:** 24 paraphrases, question-answer pairs, implications, and contrasts.

The controlled factorization later isolates prompt breadth: 24 diverse recall/paraphrase prompts reduce the conclusion-type entailment gap without containing the conclusions themselves (§3.1, §7.1, Eqs. 3.1; PDF pp. 4–5 and 17).

### 2.2 Context distillation

The teacher is the original model with fact \(s\) in context:

\[
\pi_T(\cdot\mid x,y_{<t})=\pi_0(\cdot\mid s\oplus x,y_{<t}).
\]

Offline distillation matches the teacher on teacher-sampled sequences:

\[
\mathcal{L}_{\mathrm{offline}}(\theta)
=\mathbb{E}_{x,y\sim\pi_T}\sum_t
\mathrm{KL}\bigl(\pi_T(\cdot\mid x,y_{<t})\Vert\pi_\theta(\cdot\mid x,y_{<t})\bigr).
\]

Online conditions sample from the current student and minimize forward or reverse token-level KL. These are operating-point comparisons: steps are matched, but generation work and token throughput are not (§3.2, Eqs. 3.2 and discussion, PDF p. 5).

### 2.3 Entailment gap

Each answer receives a strict grade, requiring the requested conclusion, and a lenient grade, crediting an underlying fact that entails it:

\[
\text{entailment gap}
=\text{lenient accuracy}-\text{strict accuracy}.
\]

This distinguishes recitation from use. It is useful but judge-dependent. The policies are evaluated independently, so tiny negative gaps can occur (§2.2, Eq. 2.1, PDF p. 4).

### 2.4 Retention, storage, and drift

Sequential retention re-asks earlier facts after later adapters have been merged.

To distinguish lost access from erased storage, the authors track the fraction of the original statement-likelihood gain that remains:

\[
R(k)=
\frac{\log p_{\theta_{j+k}}(s)-\log p_{\theta_0}(s)}
{\log p_{\theta_j}(s)-\log p_{\theta_0}(s)}.
\]

They also subtract a never-written-statement drift control (§5.1, Eq. 5.1, PDF pp. 10–11).

General capability damage is compared with per-token KL from the original model on held-out prompts:

\[
\mathrm{drift}(\theta)=
\mathbb{E}_{x\sim P}\frac{1}{|x|}\sum_t
\mathrm{KL}\bigl(\pi_\theta(\cdot\mid x_{<t})\Vert
\pi_0(\cdot\mid x_{<t})\bigr).
\]

This is an association and cost coordinate, not a sufficient causal explanation (§6.1–6.3, Eq. 6.1, PDF pp. 13–15).

## 3. Mechanisms and evidence

### 3.1 Breadth changes the kind of written knowledge

**DEMONSTRATED:** At 96 steps, study training beats bare-statement training under strict grading by 10.1 points, while bare-statement training wins under lenient grading by 13.6 points. Study training improves application, composition, and counterfactual use, while additional bare-statement optimization does not (§3.1, Figures 2–3, PDF pp. 4–5).

The controlled factorization is more probative:

- bare-statement entailment gap: **27.4 points**;
- 24 diverse recall/paraphrase prompts, with no derived conclusions: **5.4 points**;
- contrast: 22 points, with the paper reporting a 95% interval of [20.2, 35.1] for the bare condition's gap and [1.8, 8.8] for diverse recitation (§7.1, Figure 16, PDF p. 17).

**Interpretation:** A narrow weight write creates question-keyed recitation. Broader surface coverage makes more routes reach the fact. This does not prove semantic understanding, but it causally weakens the idea that extra steps on the same sentence are enough.

### 3.2 Sequential factual writes lose access

After twenty one-fact writes at 192 steps per fact:

- bare-statement facts retain **1%** strict accuracy;
- study-written facts retain **46%**;
- paired difference: **45.6 points**, 95% CI [38.8, 52.6], \(n=57\) fact-seed cells (§4.1, Figure 5b, PDF p. 8).

At a lighter 24-step bare-statement budget, retention is still only 6%, even while held-out capability is less damaged. In a 100-write descriptive extension:

- bare-statement SFT ends around 8.6–11.7%;
- study SFT around 33.0–37.7%;
- offline-distillation conditions are higher, but all lose substantial access (§4.3 and Appendix B.3, Figures 7–8, PDF pp. 9–10 and 27).

The 100-write extension was reduced after partial records existed, uses post hoc endpoint contrasts, and misses the paper's own context-ceiling certification threshold. It is trajectory evidence, not confirmatory estimation.

### 3.3 Behavioral forgetting is not equivalent to storage erasure

For facts that fail every strict question at write 20, median retained statement-likelihood lift is:

- 69% bare statement and 79% study before drift correction;
- 57% and 67% after drift correction.

No measured fact approaches the erased floor. Under bare-statement streams, 70% of wrong answers about forgotten facts contain the newest fact's content, versus 1% under study streams (§5.1, Figure 9, PDF pp. 10–11).

This supports an access-interference account. It does not prove that the full semantic fact remains intact: the probe measures the original statement's likelihood, not every use relation. Still, study facts demonstrably supported use before later writes, making the retained trace more informative than a pure string-memory observation.

### 3.4 Composition can fail before later writes

On 14 fact pairs and 47 two-fact questions:

- both facts in weights: **32%**;
- both facts in context: **91%**;
- paired difference: −58.1 points, 95% CI [−76.8, −35.4].

The model can directly state a written fact only 34% of the time when asked to retrieve it. Feeding its own retrievals into context closes only about one-sixth of the deficit. Supplying the true statements recovers to 63%; an unrelated-write control scores 66%, attributing the remaining gap mostly to generic write damage (§5.2, Figure 10, PDF pp. 11–12).

This is the paper's strongest direct argument for explicit addresses. It is also based on only 14 pairs, and the context condition receives the correct facts rather than retrieving them.

### 3.5 Context survives better, but it is an oracle

Across twenty study writes, strict accuracy on fresh in-context facts falls from 83% to 74%, less than the held-out capability tests fall on the same models. Supplying forgotten study facts in context restores 77–80% accuracy (§5.3, Figure 11, PDF pp. 12–13).

**Demonstrated:** Context remains a reliable content channel under this update regime.

**Not demonstrated:** Any retriever can identify the correct fact under realistic ambiguity, stale records, conflicts, permission filters, or bounded context. The result is an oracle upper bound for external memory.

### 3.6 General capability and factual retention are separate problems

Across twelve conditions, capability damage correlates with KL from the original model at Spearman \(\rho=0.83\); in the factorial, endpoint KL correlates at \(\rho=0.946\). Yet an explicit KL penalty restores much capability without systematically reducing the measured KL, so KL orders conditions but is not a complete causal handle (§6.1 and §6.3, Figures 12 and 14, PDF pp. 13–15).

A frozen original-model teacher is substantially safer than a teacher containing accumulated merges:

- frozen teacher after 20 sequential writes: +2 capability points, KL 0.48, 54% retention;
- moving merged teacher: −31 capability points, KL 1.70, 21% retention including capped outputs.

The paired retention difference is 33.0 points, 95% CI [24.6, 41.0] (§6.2, Figure 13, PDF pp. 14–15).

Even the best tested sequential write loses nearly half its facts. Capability preservation does not solve address preservation.

### 3.7 Local measurements do not control long-horizon interference

The authors linearize a measured Adam update against earlier-fact use loss:

\[
\widehat{\Delta \mathcal{L}}_{\mathrm{use}}
=g_{\mathrm{use}}^\top \Delta\theta.
\]

It correlates 0.795 with the next update's immediate effect but −0.258 with eventual forgetting. Projecting an update away from the measured conflicting gradient:

\[
\Delta\theta_\perp=
\Delta\theta-
\max(0,\hat g_{\mathrm{use}}^\top\Delta\theta)\hat g_{\mathrm{use}}
\]

improves retention by only 1.4 points, 95% CI [−2.1, 5.0], and performs no better than a norm-matched random projection. Bridging data and activation-guided interventions also miss preregistered conjunctions (§7.3, Eqs. 7.1–7.2, Figures 16 and 18, PDF pp. 17–18 and 28).

This is strong negative evidence against using one-step gradient conflict as a sufficient control signal for Lucy's long-horizon learning.

## 4. Baseline and ablation audit

### Strengths

- Original-model floor and fact-in-prompt ceiling run on every fact.
- Five use types separate recitation, application, composition, and prior override.
- Bare statement, broader SFT, offline distillation, online forward/reverse KL, transcript ablation, full fine-tuning, LoRA ranks, batch/sequential schedules, frozen/moving teachers, KL penalties, consolidation, and optimizer controls cover a broad method space.
- The controlled breadth factorization and crossed incoming/stored-write experiments address major confounds.
- Confirmatory thresholds, paired bootstraps, censoring disclosure, manual endpoint audit, and negative results are reported unusually clearly.
- The paper explicitly distinguishes operating-point comparisons from causal identification.

### Weaknesses

- No implemented retrieval baseline. The external-memory comparator is the right fact placed in context.
- No continual-learning methods with replay buffers, explicit key-value memory, parameter isolation, mixture-of-experts routing, or dedicated edit memories are run.
- No compute-matched comparison of prompt tokens, retrieval latency, storage bytes, GPU time, or energy.
- Synthetic facts use a narrow invented-entity style; most primary facts conflict with a familiar default.
- One main model family, Qwen3, with 8B only replicating the entailment-gap result.
- Several causal analyses have only 5 or 24 unique stored facts; joint composition uses 14 pairs.
- Model-generated training data, questions, and model judging share a complex pipeline. The authors detect and repair six instrument defects, which increases credibility but also shows how fragile the apparatus is.
- Some conditions fail the paper's own truncation or context-ceiling gates and are retained with disclosure.
- The exact base-model revision is absent from run rows.

## 5. Leakage and evaluation-risk audit

The paper explicitly identifies:

- shared-generator leakage between training and questions;
- answer caps that bind differently by answer style;
- negation failures in deterministic checks;
- numeric sign normalization errors;
- unpinned judge temperature and environments;
- silent judge abstention.

The final primary instrument reports floor 3%, ceiling 84%, leak 1/30, and pass audit 29/30. However, floor and bare-24 conditions exceed the <5% truncation criterion at 23% and 11%. A later tier evaluation originally produced inconsistent leak counts, changed the ceiling screen, and uses a different surviving-fraction rule (Appendix A.2–A.5, PDF pp. 24–26).

The right reading is not “evaluation invalid.” It is: the headline primary contrast has meaningful safeguards, while some auxiliary analyses are weaker and should not be pooled as equally confirmatory.

For Lucy, the direct analogue is severe: if the same model generates memories, retrieval aliases, test questions, and judgments, apparent memory gains can be an artifact of shared phrasing. Lucy's eval cases need generator-family separation, human or deterministic outcome anchors where possible, and chronological held-out paraphrases that were never used in memory formation.

## 6. Compute, memory, and replication

### Reported

- Qwen3-4B, bf16, thinking disabled.
- Frozen base with LoRA rank 16 or 4, \(\alpha=32\), dropout 0.
- LoRA on attention q/k/v/o and MLP gate/up/down.
- AdamW, learning rate \(2\times10^{-4}\), answer-token loss, batch size 1.
- Single-fact conditions generally use 24–192 optimizer steps.
- A dependency lockfile reportedly pins torch 2.12.1, transformers 5.13.0, and peft 0.19.1.

### Missing

- hardware;
- wall-clock runtime;
- total training and generated tokens;
- GPU-hours and monetary cost;
- adapter and merged-checkpoint storage;
- inference/context token costs;
- retrieval/storage cost, because no retrieval system exists;
- exact base-model revision in run rows.

### Replication status

No experiment was rerun. As checked on 2026-07-17, the paper's claimed GitHub repository returns 404 and the Hugging Face dataset requires authentication. Independent replication is therefore blocked from the claimed artifacts. See `evidence/external-memory-gwm-source-notes.md`.

## 7. Transfer to Lucy

### Strong transfer

1. **P7 canonical records must remain external.** Facts, preferences, permissions, corrections, and provenance belong in a revisioned user-owned store, not only in a model's weights.
2. **P8 retrieval is an addressing problem.** Context packets should contain explicit record IDs, temporal validity, provenance, and the query path that caused retrieval.
3. **Composition must be tested separately from recall.** A memory system that repeats two records but cannot answer a question requiring both has not demonstrated usable memory.
4. **Correction and deletion cannot rely on overwriting.** Stored-but-inaccessible traces make weight-only deletion and correction scientifically and operationally suspect.
5. **Weight updates must have a frozen reference and rollback.** If later pilots update weights, the frozen incumbent, immutable lineage, isolated challenger, and replay gates in P13 are non-negotiable.

### Weak or unsupported transfer

1. The paper does not study sparse delayed action outcomes.
2. It does not learn an action-conditioned world model.
3. It does not compare retrieval policies, graph retrieval, or context selection.
4. It does not establish that weights are bad for procedural skills, representations, compression, or repeated stable patterns.
5. Its invented fact sequence has clean ground truth; Lucy has conflicting users, uncertain outcomes, evolving beliefs, censoring, and permission constraints.
6. The context oracle does not face Lucy's most important failure mode: retrieving the wrong but plausible memory.

## 8. Cheapest decisive Lucy experiment

### Test EM-1: Addressed memory versus factual weight writes

**Eligibility:** Run only after P7 record identity, revision, permission, correction, deletion, and export contracts exist and P8 can build deterministic bounded context packets.

**Dataset:**

- 100–300 synthetic but Lucy-shaped user facts, preferences, constraints, and corrections;
- chronological reveal with 20–100 later records;
- aliases and paraphrases held out from memory creation;
- pairs and triples requiring composition;
- explicit supersession and deletion cases;
- permission-scoped records that must not be retrieved;
- distractors sharing entities or predicates.

**Compared channels under one frozen base model:**

1. no memory;
2. lexical retrieval;
3. embedding retrieval;
4. typed-graph retrieval with temporal and permission filters;
5. oracle correct-record context ceiling;
6. optional isolated LoRA write challenger, only if training is authorized;
7. retrieval plus the LoRA challenger.

**Metrics:**

- strict factual accuracy by recall/application/composition/correction/deletion;
- retrieval recall@k and precision@k;
- permission-leak rate, which must remain zero;
- stale-record and superseded-record error;
- calibration and abstention;
- p50/p95 latency;
- context tokens, storage bytes, CPU/GPU time, and cost;
- performance after 20, 50, and 100 later records;
- recovery after explicit correction or deletion.

**Required negative controls:**

- shuffled record-to-entity links;
- timestamps hidden;
- permission filters removed in a sealed offline audit;
- same retrieved token budget with irrelevant records;
- oracle fact supplied without retrieval.

**Success criterion:** typed external memory beats lexical and embedding-only retrieval on composition, correction, and permission-safe accuracy; stays within the P8 packet and latency budgets; and closes a meaningful preregistered fraction of the oracle-context gap.

**Falsifiers:**

- a bounded flat retrieval index matches the typed graph on every Lucy-relevant slice after equal-cost tuning;
- retrieval error dominates answer error and cannot be calibrated or safely deferred;
- context interference makes additional correct memories reduce performance below the deterministic incumbent;
- permission or deletion errors are nonzero;
- a weight-write challenger retains and composes facts better at equal total cost without governance regressions.

### Disposition by phase

| Lucy phase | Recommendation | Verdict |
|---|---|---|
| P6 | Add channel labels and cost accounting: parametric, retrieved, in-turn observation, and oracle-only. | `ADOPT NOW` |
| P7 | Make external revisioned records canonical; attach provenance, confidence, validity, permissions, correction, and deletion. | `ADOPT NOW` |
| P8 | Treat retrieval and context construction as explicit addressing; log selected and rejected records. | `ADOPT NOW` |
| P9 | Preserve chronological reveal and supersession so later evaluation cannot leak future state. | `ADOPT NOW` |
| P10-A | Use frozen model + retrieval as the mandatory baseline for any learned predictor or memory challenger. | `USE AS BASELINE` |
| P11-A | Learn retrieval only after deterministic retrieval has calibrated failure/abstention metrics. | `PILOT LATER` |
| P11-B/P13 | Parameter updates remain isolated, reversible challengers with frozen references and deletion tests. | `DEFER` |
| P12 | Do not treat retrieved factual correctness as proof of action-value or rollout accuracy. | `REJECT` as a shortcut |

## 9. Bottom line

This paper strengthens Lucy's existing direction, but it does not redirect Lucy toward a generic RAG system. Its strongest lesson is architectural separation:

- the external archive is the system of record;
- retrieval provides an explicit address;
- context carries selected facts into computation;
- weights may compress stable regularities but must not own canonical truth;
- the world model predicts consequences from typed state and actions; it does not replace memory provenance.

The paper earns an immediate design invariant and a mandatory baseline. It does not earn continual factual fine-tuning, graph retrieval superiority, learned policies, or online world-model updates.
