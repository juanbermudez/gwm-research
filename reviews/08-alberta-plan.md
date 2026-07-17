---
schema_version: 1
goal_id: oak-priors-for-lucy
artifact_kind: source_review
owner: paper-08
source_id: 08
source_title: "The Alberta Plan for AI Research"
source_authors: "Richard S. Sutton, Michael Bowling, Patrick M. Pilarski"
source_year: 2023
reviewed_at: 2026-07-15
verdict: USE_AS_BASELINE
confidence: high_on_reconstruction_moderate_on_transfer
---

# The Alberta Plan for AI Research: program reconstruction and Lucy transfer audit

## Executive verdict

**Verdict: `USE AS BASELINE`, specifically as a research-ordering and experimental-discipline prior—not as Lucy's runtime architecture. Confidence: high on the reconstruction; moderate on the transfer judgment because Lucy has not yet produced the P9 transition corpus needed for a matched test.**

The Alberta Plan is primarily a **programmatic research agenda**. It contains a base-agent architecture and strong philosophical commitments, but it is not an empirical paper: it reports no experiment, benchmark result, ablation, replication, or completed prototype. Its contribution is a 5–10 year decomposition of a difficult hypothesis—long-lived intelligence from continual experience—into twelve increasingly integrated research steps. The sequence begins with adaptive step sizes and normalization in nonstationary linear supervised learning; progresses through feature discovery, generalized value-function (GVF) prediction, actor-critic control, average-reward learning, and continual planning; and culminates in one-step model-based RL, STOMP temporal abstraction, Oak's resource-governed replacement processes, and intelligence amplification (Sutton, Bowling, & Pilarski, 2023, pp. 1, 5–11).

The plan's strongest scientific idea is methodological: attack the hard parts of continual intelligence first in the simplest setting where each appears, then integrate only after the component questions are better understood (pp. 5–6). This is strongly aligned with Lucy's staged gates. The plan also correctly treats state construction, prediction, control, model learning, planning, and temporal abstraction as distinct technical problems; insists that computation, reaction latency, and representation capacity are finite; and separates a fast foreground policy from slower continual planning (pp. 3–5). Those are useful priors for Lucy P6–P12.

Direct adoption is nevertheless **falsified at the problem-formulation level**. The Alberta Plan assumes one long-lived RL agent interacting through a fine-timescale observation–action–scalar-reward stream, with temporally uniform updates and reward/training information available each step. Lucy is a user-governed personal agent operating over irregular tool calls, conversations, documents, jobs, deadlines, and delayed or absent feedback. Its action set is masked by permissions and policy; its outcomes are multidimensional; `NOOP`, `OBSERVE`, `ASK`, `RETRIEVE`, and `DEFER` are first-class; and missing feedback must remain pending rather than become zero reward. Resampling this system into a uniform scalar-reward stream would introduce fictitious transitions and false credit. The paper is not intrinsically about physical embodiment—it explicitly includes other agents and human-machine intelligence amplification—but its central temporal assumptions still fit dense sensorimotor interaction far better than Lucy's sparse, semantically mediated event stream (pp. 2–3, 11–12).

Lucy's direction is therefore not wrong; it is more falsifiable and operationally specified than the Alberta Plan. Lucy should retain the plan's ordering discipline, prequential/continual prediction emphasis, compute accounting, constructed-state agenda, and separation of reactive action from planning. It should reject the implied universal scalarization, uniform-clock requirement, live actor-critic adoption, automatic feature/subtask replacement, and de-emphasis of human input. A later GVF or average-reward learner can enter only as a matched shadow baseline after P9, when Lucy can measure whether its actual evidence stream satisfies the assumptions.

## Evidence labels and claim boundary

- **DOCUMENTED PROGRAM** — a commitment, architecture, milestone, or proposed method stated by the authors.
- **DEMONSTRATED** — a result measured in this paper. There are **no claims in this category**.
- **INFERRED** — a consequence reconstructed from the paper or a comparison to Lucy; not shown by the paper.
- **PROPOSED FOR LUCY** — a bounded test or adoption recommendation in this review.
- **NOT RUN / NOT SPECIFIED** — evidence or engineering detail required to interpret or transfer the program that the paper does not supply.

The distinction matters. The paper cites substantial prior RL research, but a citation is not evidence that the integrated Alberta architecture works, that the twelve-step ordering is optimal, or that its assumptions hold for a personal agent. This review treats the plan as a hypothesis generator and research-design artifact.

## 1. What kind of document is this?

### Primary classification: empirical research program

The authors explicitly call the document a long-term plan for basic understanding over the next 5–10 years and distinguish a relatively stable research vision from a provisional path containing gaps and uncertainties (p. 1). They also call all research plans “suspect and provisional” and present the agenda as a collaboration mechanism rather than a limit on individual work (p. 3). The correct primary classification is therefore **research program**, not completed architecture or empirical study.

### Secondary classification: architecture

The plan specifies a base agent with four components connected by an internally constructed state:

1. perception/state construction;
2. reactive policies, including one primary reward-maximizing policy;
3. corresponding value functions for multiple policies; and
4. a learned transition model used for continual planning (pp. 4–5, Figure 2).

Later steps add subtasks, options, option models, search control, resource-aware feature replacement, and an option keyboard (pp. 9–11, Figure 3). This is a meaningful architectural hypothesis, but many interfaces and update laws remain open.

### Tertiary classification: philosophy of AI

The plan commits to experience over curated data, temporal uniformity over train/deploy separation, scalable learning and search over hand-engineered domain knowledge, continual nonstationary learning, limited computation, and intelligence amplification (pp. 1–3). Those are philosophical and methodological priorities. They constrain the research space but do not establish empirical superiority.

### Not an empirical result paper

There is no methods/results division, benchmark protocol, dataset, numerical table, uncertainty estimate, comparison, ablation, or implementation report. Step 1 gives equations and a synthetic nonstationary supervised problem; Step 6 names candidate continuing-control domains; later steps call for targeted domains. None is executed here (pp. 6–9). **Any statement that “the Alberta Plan works” would be unsupported by this source.**

## 2. Central research thesis and agent–environment assumptions

### 2.1 The thesis

The program seeks long-lived computational agents whose initial design is simple, general, and scalable, and whose complexity arises through prolonged interaction with a much more complex world. Such agents should learn to predict and control their sensory signals; to adapt to change they should learn continually; and to adapt rapidly they should plan with a learned model (p. 1).

This thesis combines four commitments:

1. **Grounding:** knowledge and learning are grounded in the agent's own observable interaction stream.
2. **Continuality:** learning, representation construction, and planning do not occur in a special training phase.
3. **Resource realism:** every decision, update, and planning operation is constrained by finite computation and a reaction deadline.
4. **Integration:** prediction, control, state construction, models, and planning must eventually coexist in one working agent.

### 2.2 Formal interaction ontology

At the environment boundary, the plan recognizes only three signal sequences:

\[
o_t \quad \text{(observation)},\qquad a_t \quad \text{(action)},\qquad r_t\in\mathbb{R} \quad \text{(scalar reward)}.
\]

The observation is explicitly incomplete; the environment is effectively partially observable. Reward defines the ultimate goal, described initially as maximizing reward accumulated over time. All learning should be grounded in observation, action, and reward rather than privileged latent environment variables (p. 2, Figure 1). The agent's internal state is therefore a learned or designed summary of history, not a directly supplied world state.

This is a strong epistemic discipline and a useful warning for Lucy: derived state must remain traceable to experience. But it is not a complete ontology for Lucy. Lucy also has non-negotiable policies, permissions, privacy constraints, user corrections, artifact provenance, clocks, external identities, and unavailable outcomes. Some of these can be encoded in observations or state, but collapsing them into reward would erase the distinction between **what is allowed**, **what is desired**, and **what happened**.

### 2.3 Fine timescale and temporal uniformity

The plan assumes exchange on a fine timescale and introduces **temporal uniformity**: there are no special training periods; rewards are not weighted differently merely because of when they occur; learning and planning run every step; and representation/subtask meta-algorithms also operate every step. A learner may slow updates in stable regions and accelerate them after change, but the update mechanisms remain available at all times (pp. 2–3).

Temporal uniformity is partly a hypothesis and partly a deliberate restriction on the design space. The authors acknowledge that departures may sometimes be preferable (p. 2). That qualification prevents temporal uniformity from being an absolute universal claim.

For Lucy, two distinct ideas must not be conflated:

- **Warranted:** evaluate and update on a chronological stream without hiding adaptation inside periodic batch retraining; preserve historical label availability.
- **Unwarranted:** force irregular personal-agent events into equal-duration steps or interpret absent feedback as a reward observation.

Lucy can be continually *available* while remaining event-driven. A scheduler wakeup, a user correction, a tool result, and a month-long absent outcome are not semantically interchangeable timesteps.

### 2.4 One agent, other agents, and embodiment

The base formulation is a single primary agent with one environment. The authors then treat other intelligent agents—including competitors, cooperators, users, assistants, and prostheses—as a special case of that environment, culminating in intelligence amplification (pp. 3, 11). Robotics is described as a parallel research sequence, not a defining requirement of the formalism (p. 11).

Thus “embodied-agent assumption” needs precision. The paper does **not** require a robot body. It does require closed-loop action with environmental consequences and a continuing signal stream. Tool-mediated personal assistance qualifies abstractly as agent–environment interaction, but the practical distribution is radically different: sparse events, heterogeneous clocks, action permissions, human veto, unobserved counterfactuals, and delayed outcomes. The mismatch is temporal and causal more than metaphysical.

### 2.5 Ordinary experience versus curated or human-provided data

The paper deprioritizes special training sets, human assistance, domain knowledge, and human labels because the authors expect learning and search to scale better with computation (pp. 2–3). This follows the paper's “bitter lesson” commitment. It is a research prioritization, not a proof that human guidance is useless.

Direct transfer to Lucy would be wrong. Lucy's product value is conditional on the particular user's goals, corrections, permissions, and preferences. Human input is not merely an expensive label source; it defines the governed objective and action boundary. Lucy can prefer mechanisms that improve from ordinary experience while still treating user corrections and approvals as irreplaceable evidence.

## 3. Computational constraints and the base agent

### 3.1 Compute is part of the problem definition

The plan rejects unlimited computation. Methods should exploit increasing compute, but use it efficiently. Reaction time creates an unavoidable tradeoff with decision quality: a small uniform timestep may not leave enough time to identify the best action (p. 3). This is not a secondary optimization concern; it shapes the architecture.

The proposed response is a two-speed organization:

- **Foreground:** perception produces current state; the primary reactive policy produces the action; value functions evaluate the state and preceding decision; learning processes fully process the new event, aided by short-term traces.
- **Background:** model-based planning proceeds incrementally and asynchronously when it does not interfere with foreground work. Planning may improve the reactive policy over many steps; the current policy can choose a temporizing action meanwhile (pp. 3–5).

This separation is directly relevant to Lucy's immediate-text, background-work, and voice latency lanes. It supports the principle that deliberation must not block a bounded response path. It does **not** imply that Lucy should execute a “temporizing” external action without permission. Lucy's safe analogues are `NOOP`, acknowledge, `OBSERVE`, `ASK`, or `DEFER`.

### 3.2 Base-agent information flow

The architecture can be reconstructed as:

```text
observation/history
        |
        v
  perception/state construction -------> state s_t
        |                                  |     |
        |                                  |     +--> transition model --> imagined outcomes
        |                                  |                              --> planning updates
        |                                  +--------> reactive policies --> action a_t
        |                                  +--------> value functions
        |
reward r_t + previous action ----------------------> continual foreground learning
```

The transition model is learned from state, action, reward, and successor state. It may be one-step or temporally abstract over an option; planning uses predicted next state and reward to update policies and value functions (p. 4). The model is not identical to perception, value, or policy.

This separation supports Lucy DR-15's insistence that a graph store is not a world model and that prediction is separate from decision. But the Alberta Plan does not specify Lucy's crucial boundaries: predicted state versus observed state, canonical-write authority, policy masks, immutable lineage, deletion, or approval.

### 3.3 Known gaps are explicit

The authors say perception/state construction is perhaps least understood; planning with approximation, temporal abstraction, and stochasticity remains unclear; subtasks and search control are absent from the base diagram; average-reward, off-policy, and continual nonlinear learning need improvement; and world-model learning is conceptually clear but underexplored (p. 5). This candor is valuable negative evidence. The base architecture is a scaffold around open problems, not a completed design.

## 4. Online learning, representation, and prediction agenda

### 4.1 Step 1 — continual supervised learning with fixed features

The first step deliberately removes sequential control and feature discovery. It studies an infinite nonstationary stream of input/target pairs \((x_t,y_t^*)\) with an affine predictor

\[
y_t=w_t^\top x_t+b_t,
\]

where target weights, target bias, or the input distribution may drift. Conventional least-mean-squares learning is the baseline. The desired improvement is robust, efficient meta-learning of per-feature step sizes plus tracking normalization, without changing representational power or asymptotic order of computation (pp. 6–7, Equations 1–2).

The proposed weight update is of the form

\[
w_{t+1,i}=w_{t,i}+\alpha_{t,i}(y_t^*-y_t)\tilde{x}_{t,i},
\]

with each \(\alpha_{t,i}\) meta-learned. Per-feature step size doubles as a weak form of representation learning: useful features can adapt quickly and irrelevant ones slowly. The plan also proposes online mean/variance tracking because feature scaling can dominate learning efficiency (pp. 6–7).

**Evidence status:** precise proposed testbed and update family; no result. The claim that online normalization and step-size adaptation improve robustness is a research target here, not demonstrated by this paper.

### 4.2 Step 2 — supervised feature finding under a fixed resource budget

Step 2 adds multi-output tasks and the ability to construct nonlinear combinations of existing features. It asks how to generate candidates, estimate their likely future utility, introduce them without harming interim performance, assign credit through multiple layers/tasks, and discard weak features to make room for new ones. Capacity is explicitly finite: the learner can evaluate only a bounded number of candidates in parallel (pp. 7–8).

This is the earliest form of the later Oak lifecycle: generate, test, rank, retain, and replace. The important Lucy prior is not “automatically mutate representations”; it is “charge every representation against a finite budget and compare marginal utility.” Lucy P13-B already adds the missing governance, rollback, deletion propagation, poisoning checks, and human approval.

### 4.3 Step 3 — continual GVF prediction and learned state

Step 3 moves from i.i.d.-style supervised examples to sequential, real-time processes. The targets become generalized value functions: temporally extended expectations of future signals, potentially off-policy. Feature construction now includes recurrent history/traces. The desired implementation performs bounded processing per observation and explicitly addresses state construction (p. 8; note 12, p. 12).

This is the Alberta Plan's cleanest bridge from representation to predictive knowledge. GVFs can serve as falsifiable predictions grounded in future observation rather than opaque semantic claims. For Lucy, however, the discount/horizon must be tied to event or wall-clock semantics, label availability must be preserved, and each cumulant/outcome must retain its meaning. A bank of GVFs is not automatically a graph world model, a causal model, or a decision policy.

### 4.4 Steps 4–6 — control and continuing average reward

Step 4 extends the preceding ladder through k-armed bandits, contextual bandits, sequential control with fixed features, and sequential control with feature discovery. The intended endpoint is a robust continual actor-critic system (p. 8). Step 5 extends GVFs to continuing average-reward formulations, distinguishing differential values from conventional option values plus expected duration. Step 6 calls for continuing-control testbeds such as RiverSwim, access-control queuing, foraging/Jellybean World, GARNET, and continuing conversions of episodic environments (p. 8).

These are reasonable research questions but poor direct Lucy prescriptions. Lucy does not yet possess a defensible scalar reward, safe exploration regime, or sufficient propensity-supported outcome corpus. A user correction, task success, interruption cost, privacy breach, latency, and monetary cost cannot be silently projected onto one average reward. P8–P11's versioned outcome vector and hard constraints are necessary before any scalar utility projection is tested.

### 4.5 Prediction versus control versus representation

The plan's ordering implies three useful separations:

1. Representation quality is first studied through learning efficiency before automatic feature construction.
2. Prediction machinery is developed before being used as a critic in control.
3. Model-free continual learning is rebuilt before model learning and planning are integrated (pp. 5–9).

This is stronger than the common failure mode of calling any memory or graph a world model and immediately adding a learned policy. It supports Lucy's P7 state semantics → P8 deterministic decision baseline → P9 transition attribution → P10 prediction → P11 learned action merit order.

## 5. The twelve-stage roadmap reconstructed

| Step | Programmed milestone | Main unresolved question | Engineering specificity | Lucy relation |
|---|---|---|---|---|
| **1. Representation I** | Nonstationary affine supervised learner with tracking normalization and meta-learned per-feature step sizes. | Can one general online rule remain fast, robust, and efficient across drift without expert tuning? | **High for a research testbed:** equations and sources of nonstationarity are named; no metric or pass bar. | P6/P9 prequential baseline; potential later optimizer prior. |
| **2. Representation II** | Continual nonlinear feature generation, ranking, retention, and replacement under a capacity budget. | How is long-run feature utility credited across tasks and layers without interim harm? | **Medium:** lifecycle questions and budget are explicit; generator, utility estimator, and tests are open. | Analogy to P10-B/P13-B, not evidence for autonomous modules. |
| **3. Prediction I** | Continual real-time GVF prediction, recurrent state construction, ideally off-policy. | Can useful state and temporally extended predictions be learned with bounded work per event? | **Medium-low:** task family is clear; algorithm and acceptance criteria are open. | Candidate P10 baseline after P9; does not replace typed state. |
| **4. Control I** | Ladder from bandits to sequential continual actor-critic with feature discovery. | Can actor, critic, and supporting features co-adapt robustly? | **Medium-low:** progression is concrete; safe exploration and metrics are absent. | Defer beyond P11 attribution; no direct adoption. |
| **5. Prediction II** | Average-reward GVFs for differential values and option value/duration. | Can continuing prediction/control use a unified average-reward treatment? | **Medium:** two cases are sketched; derivation and validation remain. | Baseline only; Lucy must retain multidimensional outcomes and real time. |
| **6. Control II** | A suite of continuing control problems. | Which domains reveal failures of average-reward learning/planning? | **Medium:** example domains named; conversions and gates unspecified. | Prior to create continuing, nonstationary replay tests rather than episodic-only evals. |
| **7. Planning I** | Incremental asynchronous dynamic programming under average reward, tabular then function approximation. | Can planning remain continual and incorporate Steps 1–5? | **Medium-low:** family and order named; search-control and compute criteria open. | P12 baseline discipline; only after calibrated one-step P10/P11. |
| **8. Prototype-AI I** | Integrated one-step Dyna-like model-based RL with continual nonlinear approximation. | Can recursive state, model, feature ranking, search control, learning, and planning coexist? | **Medium-high as a component checklist; low as an executable contract.** | Closest conceptual analogue to P10-A–P12-A, but Lucy has stronger authority and gate boundaries. |
| **9. Planning II** | Search control and exploration for asynchronous value iteration with approximation. | Which states/model regions deserve limited planning compute? | **Medium-low:** known approaches named; uncertainty and exploration handling open. | Relevant to bounded branch allocation in P12, not authorization for search. |
| **10. Prototype-AI II** | STOMP: high-ranked feature → reward-respecting subtask → option → option model → planning. | Can learned state features induce useful temporal abstraction off-policy? | **Medium:** dependency chain is explicit; utility and safety criteria open. | Possible P12/P13 challenger only; feature attainment is not automatically a valid personal-agent subgoal. |
| **11. Prototype-AI III** | Oak adds ongoing utility assessment/replacement of features, subtasks, options, and models plus an option keyboard. | Can a bounded cognitive inventory improve itself without destabilization? | **Low-medium:** lifecycle intent is clear; admission, rollback, poisoning, lineage, and stopping rules absent. | P13-B supplies necessary governance; plan alone cannot justify self-modification. |
| **12. Prototype-IA** | An Oak-based system amplifies another agent/human, from predictive “exo-cerebellum” to planning “exo-cortex.” | Does the system measurably improve another decision maker's speed and capacity? | **Low:** target demonstration is broad; protocol, comparator, and metric absent. | Product-level fit with Lucy, but no evidence and no user-governance design. |

The roadmap is deliberately not a strict waterfall. The authors expect work on parts and integrated systems in parallel and acknowledge interdependencies beyond the numbered order (pp. 5–6). That flexibility is sensible for research, but it means the steps are **milestones, not gates**. There is no rule that failure at one step blocks a dependent claim.

## 6. From one-step models to STOMP, Oak, and intelligence amplification

### 6.1 Prototype-AI I

The first integrated prototype combines a recursive state update, one-step expectation/sample model, feature construction and ranking, feedback from model learning/planning into feature rank, and search control such as MCTS or prioritized sweeping. The authors explicitly predict weakness without temporal abstraction and admit that model learning, cyclic ranking, and search control may not be satisfactorily solved before options arrive (p. 9).

This is a useful anti-overclaim: a one-step model may be an intentionally limited intermediate. Lucy P10-A similarly begins with calibrated action-conditioned one-step consequences and P12-A earns deeper rollouts only after one-step gates. The Alberta Plan supplies the conceptual precedent; it does not validate Lucy's proposed Bayesian model or graph representation.

### 6.2 STOMP

The STOMP progression selects highly ranked state features, defines reward-respecting subtasks around attaining them, learns corresponding policies/termination conditions as options, learns option models, and uses them in planning (pp. 9–10, Figure 3). This connects state abstraction to temporal abstraction.

The transfer hazard is severe. A feature that is predictable or useful for function approximation is not necessarily a legitimate user goal. In Lucy, a subtask must additionally satisfy semantic typing, permissions, reversibility, policy, and user utility. Reward-respecting construction may prevent certain reward-diversion pathologies, but this paper provides no proof or experiment that it solves goal misgeneralization or safe task discovery.

### 6.3 Oak

Oak adds continual feedback that evaluates the utility of features, subtasks, options, and option models and replaces low-utility elements. If an option model is never useful to planning, its entire upstream chain may be deleted and a new feature tried. State and temporal abstractions therefore co-evolve under a finite resource budget (p. 10, Figure 3).

This is an architectural proposal, not a demonstrated self-organizing system. The paper does not define immutable versions, data lineage, causal credit, minimum support, adversarial/poisoning tests, rollback, deletion propagation, or human approval. Lucy's DR-17 P13-B is correctly downstream of fixed-bank, routing, local-update, and composition gates. Importing Oak's automatic replacement process earlier would violate Lucy's governance constitution.

### 6.4 Option keyboard and IA

The option keyboard composes option/subtask references using real-valued vectors or “chords.” The paper sketches two designs: fixed blends of independently learned component options, or learning a new option for a multi-component terminal-value objective (pp. 10–11). No composition result is reported. Lucy's P12-B flat ensemble, independent-bank, equal-cost verifier, disagreement, covariance, and edge-ablation controls are exactly the sort of tests missing here.

The final IA milestone aims to improve the decision speed and capacity of another human or agent, first through prediction and feature construction, then through planning and policy (p. 11). This is the closest product-level fit with Lucy. Yet “amplify intelligence” is not operationalized. Lucy needs task utility, false-intervention rate, missed critical events, user correction, interruption cost, latency, policy compliance, and rollback—not a single broad capacity claim.

## 7. Evidence, falsifiability, and engineering audit

### 7.1 What is falsifiable now?

At the **component level**, several research questions are falsifiable once protocols are supplied:

- adaptive per-feature step sizes may fail to outperform a tuned fixed step size under nonstationarity;
- constructed features may fail to improve prequential loss after capacity and selection costs;
- GVFs may fail to predict held-out future signals or build useful state;
- average-reward methods may fail on continuing controls;
- planning may fail to improve control under equal compute;
- STOMP options may fail to improve planning;
- Oak replacement may fail to beat a fixed inventory;
- IA may fail to improve a partner's decision outcomes.

The paper's “simplest setting first” strategy makes these questions more testable than an end-to-end AGI claim.

At the **program level**, falsifiability is weak. The destination is not attached to numeric criteria, deadlines per step, preregistered baselines, or a stop rule. The roadmap may be reordered, entered at any point, edited as research progresses, and the final steps are expected to evolve substantially (pp. 5, 11). That flexibility is productive management but makes failure of the overall program difficult to recognize.

### 7.2 Specificity gradient

Engineering specificity declines sharply along the roadmap:

- **Step 1:** explicit stream, affine model, drift sources, normalization, per-weight update family.
- **Steps 2–7:** explicit problem classes and dependencies, mostly open algorithmic questions.
- **Steps 8–11:** named components and information flow, but no stable interfaces, data schemas, budgets, or promotion rules.
- **Step 12:** aspirational demonstration language.

The paper also lacks a precise operational definition of “long-lived,” “vastly more complex,” “rapid,” “robust,” “efficient,” “useful,” “intelligence,” and “amplification.” These are research directions, not acceptance tests.

### 7.3 Nearest competing explanations

Because there are no results, competing explanations concern the program's premises rather than an observed effect:

1. **Temporal uniformity may be a useful regularizer, not a property of intelligence.** Its benefits could arise from simplifying implementation while better event-driven or multi-timescale systems outperform it.
2. **The proposed progress may depend on strong human-engineered structure.** The plan de-emphasizes human insight while choosing GVFs, actor-critic, Dyna, average reward, options, STOMP, feature utility, and an option keyboard—substantial inductive commitments.
3. **Scalar reward may hide rather than solve objective complexity.** Apparent control improvement could trade away safety, privacy, interruption, reversibility, or long-horizon user value.
4. **A dense stream may manufacture learnability.** Performance on continuing sensorimotor tasks would not establish usefulness on sparse, selectively observed personal-agent outcomes.
5. **Integrated lift may come from extra compute/capacity.** Without matched baselines, Oak's larger inventory and search process could win merely by using more resources.
6. **Human assistance may dominate experience-only learning in personal systems.** Corrections and explicit preferences may be more informative and safer than inferring them from behavior.

### 7.4 Internal tensions and resolutions

| Tension | Assessment |
|---|---|
| The agent should be initially simple, yet the roadmap embeds extensive RL structure. | Not a logical contradiction; “simple” means general and scalable relative to the world, not assumption-free. It does weaken any claim that complexity comes only from experience. |
| All times are uniform, yet foreground and background processes run at different speeds and options span time. | Reconciliable if uniformity means no privileged training phase, not identical computation or timescale. The paper could state this more formally. |
| Human assistance is deprioritized, yet the endpoint is human intelligence amplification. | Research-input policy and deployment partner are distinct, but a personal assistant still needs human-defined objectives and evaluation. |
| The overall objective is summed reward, while later stages adopt continuing average reward. | A shift in formalization rather than a resolved derivation. The paper treats average reward as a needed continuing formulation. |
| All learning is grounded in observation/action/reward, while the model learns over internal state. | Consistent only if state remains a history-derived construction. It creates a need for provenance and observation/prediction separation that the plan does not specify. |
| The plan claims computational realism but gives no end-to-end compute budgets. | Conceptual commitment is strong; executable budget gates are absent. |

### 7.5 Reproducibility and replication status

There is nothing in this paper to reproduce experimentally. A reader can reconstruct the Step 1 test family and broad component graph, but not an integrated implementation. The official arXiv record identifies v1 on 2022-08-23 and the reviewed v3 revision on 2023-03-21. The PDF is a 14-page roadmap. No experiment, code revision, environment version, seed, dataset, or result artifact is specified.

## 8. Alberta Plan versus Lucy's gate-based roadmap

### 8.1 Shared structure

The programs agree on several deep points:

1. **Experience before abstraction.** Internal state and prediction should be grounded in interaction history.
2. **Prediction before ambitious planning.** A learned model should earn value through predictive/control utility.
3. **Continual nonstationarity matters.** Final batch accuracy is an inadequate evaluation for a long-lived agent.
4. **Computation is finite.** Representation, update, and planning costs belong in the objective.
5. **Integrated prototypes must be built.** Component success alone does not establish a coherent agent.
6. **Temporal abstraction is downstream.** One-step prediction/planning comes before options and compositional abstraction.
7. **A bounded inventory needs lifecycle rules.** Features and higher abstractions must justify their resource consumption.

These similarities make the Alberta Plan a meaningful intellectual prior for Lucy's P7–P13 sequence.

### 8.2 Lucy is more falsifiable

Lucy converts broad milestones into capability gates:

- P6 E1–E6 require reconstructable experience, restart/idempotency, deletion, deterministic replay, overhead budgets, and regression proof.
- P7 MRP1–MRP8 require typed state/action/outcome semantics, portable rebuild, time-correct state, deterministic deltas, policy/utility separation, and reported growth cost.
- P8 CP1–CP9 establish deterministic action-versus-`NOOP`, feasibility masks, propensities, reason codes, negative suites, and identical pre-turn state.
- P9 CON1–CON8 forbid upgrading missing feedback to neutral reward and require attributable chronological transitions or an explicit report that causal evaluation is unavailable.
- P10-A WM1–WM8 demand held-out proper scores and calibration against flat frequency/recency, hierarchy, and analogy ablations before using “world model.”
- P11-A RP1–RP8 require improvement over deterministic and model-only baselines plus propensity-aware evaluation.
- P12-A PLAN1–PLAN7 begin with one-step counterfactuals and expand depth only while calibration, value-aware error, policy compliance, and cost pass.
- P13-A/B require immutable lineage, approval, canary, rollback, bounded growth, marginal contribution, and deletion propagation.

The Alberta Plan names many corresponding mechanisms but no acceptance constitution. Lucy also makes failure terminal for dependent claims: if a challenger cannot beat the simpler incumbent under matched costs, the incumbent remains and later rungs stay blocked. That is a major scientific improvement.

### 8.3 Lucy is addressing a different environment

| Dimension | Alberta Plan core assumption | Lucy documented contract | Transfer consequence |
|---|---|---|---|
| Time | Fine, uniform interaction steps. | Irregular events plus scheduled reevaluation; distinct immediate/background/voice lanes. | Use chronological prequential evaluation; reject forced uniform resampling by default. |
| Feedback | Scalar reward/training information each step. | Delayed multidimensional outcomes; missing feedback remains pending. | Scalar average reward is a challenger projection only, never canonical evidence. |
| Action | Agent continually acts to maximize reward. | Explicit feasible actions including `NOOP`; permissions, policy, privacy, and reversibility mask actions. | Actor-critic cannot bypass deterministic feasibility. |
| State | Internal summary constructed from history. | Typed, versioned graph state with provenance, confidence, expiry, correction, deletion. | Predictive/recurrent state may be derived, not canonical observed state. |
| Human role | Human labels/domain assistance deprioritized. | User owns goals, approvals, corrections, canon, export, and promotion. | Reject de-emphasis of human authority. |
| Compute | Limited per-step compute; fast foreground and background planning. | Explicit p50/p95, tokens/calls/USD, bytes/growth, lane-specific budgets. | Adopt the principle; measure actual total operational cost. |
| Learning | Continual online meta-learning and control. | Shadow challengers; attribution first; human-gated promotion and rollback. | Online update availability does not imply live deployment authority. |
| Architecture | One base RL agent; other agents are environmental special case. | One Mastra runtime plus deterministic services, tools, workers, and user-governed policy. | Conceptual mapping only; no second RL runtime. |

### 8.4 Direct-adoption falsifier

The assignment's direct-adoption hypothesis is rejected if Alberta's single-stream assumptions are incompatible with tool-mediated personal-agent work. They are incompatible in their literal form.

The decisive contradictions are:

1. **No natural timestep:** Lucy events have heterogeneous wall-clock durations and semantics.
2. **No reward each step:** most tool results and conversations have no validated outcome; zero is not neutral evidence.
3. **No sufficient scalar:** privacy, permission, irreversible harm, interruption, cost, and user utility cannot be safely traded through one learned reward without a versioned projection and hard constraints.
4. **No unrestricted action loop:** many actions require approval, and `NOOP`/information gathering may be optimal.
5. **No clean online causal credit:** the incumbent policy chooses what gets observed, outcomes arrive late, and counterfactuals are missing.
6. **No acceptable autonomous replacement:** learned components cannot rewrite canonical memory, policies, or their own lifecycle.

These do not refute the Alberta Plan for its target research setting. They refute **literal transplantation into Lucy**.

## 9. Warranted priors for Lucy

| Prior | Lucy phase / requirement | Adoption boundary | Disposition | Confidence |
|---|---|---|---|---|
| Build the measuring instrument and chronological stream before training. | P6 E1–E6; P9 CON4/CON7/CON8. | Preserve actual event and label times; do not fabricate dense rewards. | **ADOPT NOW**; already aligned. | High |
| Attack each continual-learning problem in its simplest adequate setting before integration. | Entire P7 → P13 order; required P10-A before DR-17 challengers. | A simpler setting must retain the failure mode under study and use matched baselines. | **ADOPT NOW** as research discipline. | High |
| State is constructed from experience rather than privileged environment internals. | P7 WM1/MRP7; P10 prediction lineage. | Derived state cannot erase provenance or become canonical observation without governed projection. | **ADOPT NOW** with Lucy's stronger typing. | High |
| Per-feature adaptation/normalization is a first-line continual baseline. | Possible post-P9 prediction optimizer study. | It is an optimizer baseline, not evidence for representation discovery or world modeling. | **USE AS BASELINE**. | Moderate |
| GVFs provide falsifiable temporally extended predictive knowledge. | P10-A/B challenger suite after attributable transitions. | Use event/wall-clock horizons, typed cumulants, calibrated uncertainty, and pending outcomes; no causal/world-model claim from GVFs alone. | **PILOT LATER**. | Moderate |
| Fast reactive behavior and slower background planning should be separated. | P8 deterministic gate; P12 bounded planning; lane SLOs. | Safe fast actions are `NOOP`/observe/ask/defer or preauthorized actions; policy masks always win. | **ADOPT NOW** as scheduling prior. | High |
| Planning/search-control compute must be budgeted. | P12 PLAN3/PLAN5; DR-17 routing/composition cost gates. | Charge orchestration, storage, replay, governance, and p95—not only arithmetic. | **ADOPT NOW**. | High |
| Finite feature/subtask/model inventories need marginal-utility retirement. | P13-B LIFE1–LIFE7. | No automatic lifecycle before lineage, poisoning, deletion, rollback, and approval gates. | **DEFER** mechanism; retain as design prior. | High |
| One-step models should precede temporal abstraction. | P10-A → P12-A; P12-B/C challengers. | Prediction and calibration must beat simple controls before options or recursive composition. | **ADOPT NOW** as ordering. | High |
| Intelligence amplification is an appropriate end task. | Product-level P13 evaluation. | Replace broad “capacity” claims with task utility, intervention, latency, policy, and user-control metrics. | **PILOT LATER** as evaluation framing. | Moderate |
| Continual actor-critic with average scalar reward is the natural controller. | Potentially P11+, if ever. | Blocked until outcome projection, attribution, safe exploration, propensities, and hard-constraint separation are proven. | **REJECT NOW / DEFER INDEFINITELY**. | High |
| Human assistance and labels should be deprioritized. | Conflicts with user-owned goals/corrections/promotion. | User authority is constitutive, not optional supervision overhead. | **REJECT** for Lucy. | High |

## 10. Adoption boundary

The Alberta Plan may influence Lucy at three levels only:

1. **Research sequencing:** preserve the current order from measurement and typed state through deterministic decisions, attribution, prediction, policy, planning, and governed improvement.
2. **Evaluation:** use chronological/prequential tests, natural and synthetic nonstationarity, fixed resource budgets, and simpler component testbeds before integration.
3. **Bounded challengers:** after P9, consider GVF, average-reward, per-feature meta-step-size, or incremental planning arms against Lucy's deterministic/Bayesian incumbents.

It must not authorize:

- a second agent framework or autonomous RL loop;
- uniform-clock resampling as canonical experience;
- treating missing feedback as zero reward;
- collapsing outcome vectors and hard policy constraints into one reward;
- live exploration or actor-critic updates before causal/propensity gates;
- learned recurrent/GVF state replacing P7 typed state;
- feature attainment automatically becoming a user subtask;
- model predictions becoming observations;
- automatic creation, deletion, routing, promotion, or protection of components;
- a claim that a feature/GVF bank is a graph world model or that Oak has been empirically validated.

## 11. Cheapest decisive Lucy test

### Test: event-time versus Alberta-style uniform-stream prediction tournament

**Proposed timing:** after P9 produces a frozen chronological transition corpus; replay/shadow only. **Confidence that this is the cheapest decisive transfer test: high.**

The cheapest question is not whether an Oak agent can control Lucy. It is whether Alberta's core stream assumptions add predictive value on Lucy's actual data before control is attempted.

1. **Select one narrow, sufficiently supported target.** Use one typed next-`StateDelta` class and, separately, one delayed outcome component with known historical availability. Exclude any target whose missingness or attribution remains unresolved.
2. **Freeze the evidence.** Split chronologically by time and, if possible, user/task/environment family. Reveal each observation and label only when it historically became available. Pending feedback stays pending.
3. **Compare four time treatments under identical inputs and measured cost:**
   - Lucy flat frequency/recency or P10-A Bayesian baseline;
   - event-index GVF with eligibility traces and no fictitious idle steps;
   - fixed wall-clock-bin GVF approximating Alberta temporal uniformity, with explicit “no event” observations and no invented rewards;
   - event-time/semi-Markov or hazard-aware predictor using actual durations.
4. **Add decisive ablations.** Shuffle inter-event durations while preserving event order; shuffle event order while preserving marginals; remove history/traces; replace typed state with flat features; compare fixed versus adaptive step sizes; vary bin width; report performance on long-idle, bursty, delayed-outcome, permission-masked, and environment-shift slices.
5. **Score what matters.** Prequential log loss/Brier score, calibration and interval coverage, adaptation after shifts, rare-event recall, pending-label behavior, downstream shadow action-versus-`NOOP` utility, p50/p95 inference/update latency, bytes, and growth. Charge all resampling and trace storage.
6. **Preregister the decision.** An Alberta-style stream earns only a bounded prediction-baseline role if it improves held-out proper score and calibration over the best flat and event-time controls, survives duration/order ablations in the expected direction, fits P6 budgets, and produces downstream shadow-decision lift. A statistical prediction win without decision lift does not advance P11.

**Falsifiers:** reject the uniform-stream/GVF transfer if fixed binning is unstable; if improvements vanish when idle bins are removed; if event-time or flat Bayesian controls match it; if the method requires treating unknown outcomes as zero; if event order/history carries no incremental information; if delay shuffling has no effect; or if predictive lift does not improve the shadow decision under matched costs.

A positive result promotes only the tested prediction head. It does not validate scalar reward, actor-critic, STOMP, Oak lifecycle, planning, or intelligence amplification.

### Immediate zero-training precursor

P6/P9 reporting should already calculate event-gap distributions, burstiness, outcome delay, feedback missingness, action propensity coverage, and the fraction of steps for which a semantically valid cumulant exists. If no stable clock or sufficiently dense target exists, the tournament should not be run. That negative result is itself decisive against near-term direct adoption.

## 12. Final judgment

### Is Lucy's direction valid?

**Yes. Confidence: high.** Lucy follows the Alberta Plan's strongest methodological principle—simple falsifiable components before integrated intelligence—while adding evidence boundaries the plan lacks. P6 measurement before learning, P7 typed state, P8 deterministic action/`NOOP`, P9 attribution, P10 calibrated one-step prediction, P11 learned policy, P12 bounded planning, and P13 governed promotion are scientifically coherent.

### Is Lucy's approach wrong?

**Not in its ordering, but it would become wrong if it imported Alberta's interaction model literally. Confidence: high.** The failure mode would be turning irregular human/tool events into dense RL steps, inventing scalar rewards, learning from missing outcomes, or granting online learners action and promotion authority. Lucy's documented contracts explicitly prevent these errors; they should not be weakened in the name of continual learning.

### What should Lucy learn from this source?

1. Preserve the current staged dependency graph and make every component earn integration.
2. Add a prequential continual-prediction baseline suite after P9, including GVFs and adaptive step sizes where target density permits.
3. Treat real-time and resource constraints as first-class, including fast safe foreground behavior and bounded background planning.
4. Keep representation capacity finite and require marginal value, but defer automatic replacement to governed P13.
5. Use continuing/nonstationary test streams rather than only episodic benchmark resets.
6. State explicitly which Alberta assumptions Lucy rejects: uniform clock, reward each step, one scalar objective, unrestricted action, and de-emphasized human authority.
7. Do not cite the Alberta Plan as empirical support for Oak, STOMP, or general continual intelligence. Cite it as a research agenda.

No Lucy phase advance, model training, roadmap mutation, or runtime implementation is justified by this review.

## 13. Evidence audit and terminal report

### Primary sources consulted

1. Sutton, Bowling, and Pilarski, [*The Alberta Plan for AI Research*](https://arxiv.org/abs/2208.11173), arXiv:2208.11173v3, 2023. Local 14-page PDF and extracted text reviewed in full. The official arXiv record confirms initial submission on 2022-08-23 and v3 revision on 2023-03-21.
2. Sutton, [*The Quest for a Common Model of the Intelligent Decision Maker*](https://arxiv.org/abs/2202.13252), 2022. Official abstract consulted to verify the base-agent lineage: input/output/goal plus perception, decision, internal evaluation, and world-model components. It does not provide evidence for the Alberta roadmap.
3. Lucy local sources: `project-direction.md`; `docs/STATE.md`; `docs/REQUIREMENTS.md`; and `docs/architecture/cognitive-runtime-design.md` §§0–8, 12–13, read-only, for the P6–P13 comparison.
4. `00-charter.md` and `assignments/08-alberta-plan.md` for the review contract, evidence labels, transfer question, and falsifier.

The local Alberta Plan PDF SHA-256 is `a2c24807408183960d1f56e0373744add2e7ba04b18edede3fc7a8ef48779b46`, matching `evidence/source-sha256.txt`.

### Negative, contradictory, and not-run evidence preserved

- The paper reports **no original experiment or result**.
- No twelve-step integrated prototype, Prototype-AI I/II/III, Oak system, option keyboard, or IA demonstration is built or evaluated.
- No numeric success criteria, effect-size floor, confidence interval, preregistered baseline, deadline per step, or program-level stop rule is given.
- No privacy, permission, irreversible-action, deletion, poisoning, lineage, human-approval, canary, rollback, or self-promotion contract is specified.
- No empirical comparison tests temporal uniformity against event-driven, semi-Markov, episodic, or multi-timescale alternatives.
- No evidence establishes that scalar average reward is adequate for heterogeneous personal-agent outcomes.
- No evidence establishes that GVFs supply causal models, that feature utility identifies legitimate subtasks, or that STOMP abstractions improve planning.
- No evidence establishes that automatic replacement of features/subtasks/options/models is stable under nonstationarity.
- The plan explicitly identifies perception, continual nonlinear/off-policy learning, world-model learning, stochastic approximate planning, subtasks, and search control as open or underexplored.
- The roadmap is intentionally provisional and reorderable; later steps are acknowledged to be less concrete.
- The paper's de-emphasis of human assistance conflicts with literal adoption in a user-owned personal agent, even though intelligence amplification is an intended endpoint.
- This review did not run code, train a model, execute a benchmark, resample Lucy events, recompute any result, install a package, or modify the Lucy repository.

### Terminal report

- **Status:** `COMPLETE`
- **Exclusive output:** `reviews/08-alberta-plan.md`
- **Paper classification:** empirical research program first; architecture and AI philosophy second; not an empirical result paper.
- **Paper-level verdict:** `USE AS BASELINE`
- **Strongest contribution:** a coherent simplest-setting-first progression from continual representation and prediction to model-based control, temporal abstraction, bounded component lifecycle, and intelligence amplification.
- **Strongest limitation:** no stage has an empirical result or acceptance gate here, and the core fine-timescale scalar-reward stream is not a faithful model of Lucy's irregular, delayed, permission-constrained work.
- **Lucy applicability:** adopt sequencing, chronological evaluation, compute discipline, constructed-state provenance, and reactive/planning separation; test GVFs/adaptive step sizes later; reject literal uniform-stream RL and autonomous Oak lifecycle.
- **Cheapest decisive test:** post-P9 replay-only event-time versus uniform-bin GVF tournament with flat/Bayesian and semi-Markov controls.
- **Lucy files modified:** none.
- **Other research files modified:** none.
- **Fetched code executed / packages installed / training run:** none.
