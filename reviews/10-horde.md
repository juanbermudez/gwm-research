---
schema_version: 1
goal_id: oak-priors-for-lucy
artifact_kind: paper_review
owner: paper-10
source_title: "Horde: A Scalable Real-Time Architecture for Learning Knowledge from Unsupervised Sensorimotor Interaction"
source_url: "http://www.incompleteideas.net/papers/horde-aamas-11.pdf"
source_year: 2011
reviewed_at: 2026-07-15
evidence_cutoff: 2026-07-15
overall_verdict: "USE AS BASELINE — Horde supports a fixed independent GVF bank, not DR-17 routing, causal local credit, learned composition, recursion, or lifecycle claims"
confidence: "high on the paper and DR-17 claim boundary; moderate on modern algorithm selection"
---

# Horde: a critical review for Lucy

## Executive verdict

**Verdict: `USE AS BASELINE`. Horde is a legitimate prior for Lucy's P10-B independent-predictor control arm and, more narrowly, for policy-contingent scalar prediction questions in P10-A. It is not evidence for P10-C sparse routing, P11-B causal localized updates, P12-B learned typed composition, P12-C recursive world models, or P13-B module lifecycle. Confidence: high.**

The strongest counterargument to invoking Horde in support of Lucy's DR-17 modular track is that Horde's modules are **not routed, composed, causally credited, or learned as modules**. A fixed set of manually specified demons all consumes the same dense stream and updates separate linear value functions. The 2011 paper demonstrates two single-demon predictions, eight independently learned sensor-maximizing control policies, and one light-seeking controller. It does not compare a module bank against a matched monolith, does not learn which demon to activate, does not measure cross-demon interference, and does not experimentally compose demon outputs. The paper itself calls multi-demon fusion and option-model planning future work ([Sutton et al. 2011, §6, pp. 7–8](http://www.incompleteideas.net/papers/horde-aamas-11.pdf#page=7)).

What Horde does establish is narrower and still important:

1. A predictive question can be given explicit sensorimotor semantics as a **general value function** (GVF): an expected, policy-contingent, temporally extended return defined by a target policy, cumulant/reward, continuation or termination rule, and terminal outcome.
2. Many such questions can be learned from one behavior stream by separate off-policy learners, provided the stream gives adequate support for their target policies.
3. With linear approximation and sparse binary features, each learner can update incrementally with bounded work for a fixed architecture.
4. Prediction, control, and planning are distinct. Horde demonstrates prediction and single-demon control; it does not demonstrate planning or a learned modular intelligence.

For Lucy, this justifies preserving an **independent GVF bank as a baseline**, not adopting Horde as the architecture. Lucy's experience is sparse, irregular, censored, delayed, semantically mediated, and permission-constrained. Critterbot produced dense sensor/action data every 30–500 ms under deliberately exploratory behavior with immediate, engineered pseudo-rewards. The transfer assumption is therefore unproven and may fail before algorithm choice matters.

The decisive near-term test is not to build demons. It is to run a **support-and-observability audit** over P6/P9 experience: predeclare three candidate policy-contingent questions, then measure whether their cumulants, termination events, behavior propensities, and target-policy actions are actually observed with enough effective support. If not, Horde is ineligible for Lucy even as a learning method. If support is adequate after P9, run a fixed-bank replay baseline under the same data, storage, and update-compute budget as P10-A and a sham partition.

## 1. Source integrity and evidence labels

The primary source is Richard S. Sutton, Joseph Modayil, Michael Delp, Thomas Degris, Patrick M. Pilarski, Adam White, and Doina Precup, [*Horde: A Scalable Real-Time Architecture for Learning Knowledge from Unsupervised Sensorimotor Interaction*](http://www.incompleteideas.net/papers/horde-aamas-11.pdf), AAMAS 2011, pp. 761–768. The archived local PDF matches the manifest SHA-256 `debfbe7c1d72cb4105b9732d2c439067aadbb09a7b6d21a93fa6e59bdaed868e`.

Decisive algorithmic qualifications were checked against:

- Maei and Sutton, [*GQ(λ): A General Gradient Algorithm for Temporal-Difference Prediction Learning with Eligibility Traces*](https://www.atlantis-press.com/article/1920.pdf), 2010.
- Maei et al., [*Toward Off-Policy Learning Control with Function Approximation*](https://icml.cc/Conferences/2010/papers/627.pdf), 2010.
- Geist and Scherrer, [*Off-Policy Learning with Eligibility Traces: A Survey*](https://www.jmlr.org/papers/volume15/geist14a/geist14a.pdf), 2014, used only as a retrospective pointer to a proof limitation.
- Sutton, Mahmood, and White, [*An Emphatic Approach to the Problem of Off-Policy Temporal-Difference Learning*](https://jmlr.org/papers/volume17/14-488/14-488.pdf), 2016.
- Yu, [*On Convergence of Some Gradient-Based Temporal-Differences Algorithms for Off-Policy Learning*](https://arxiv.org/pdf/1712.09652), 2017/2018.
- Yu, Mahmood, and Sutton, [*On Generalized Bellman Equations and Temporal-Difference Learning*](https://www.jmlr.org/papers/volume19/17-283/17-283.pdf), 2018.
- Wang and Zou, [*Finite-Sample Analysis of Greedy-GQ with Linear Function Approximation under Markovian Noise*](https://proceedings.mlr.press/v124/wang20a/wang20a.pdf), 2020.

This review uses evidence labels strictly:

- **DEMONSTRATED** — reported formal or empirical result inside its actual assumptions; not independently replicated here.
- **INFERRED** — analysis supported by the evidence but not tested by the paper.
- **PROPOSED** — author aspiration or this review's recommendation; not established by the reported results.

## 2. Claim ledger

| Claim | Status | Exact boundary |
|---|---|---|
| GVFs give explicit numerical semantics to policy-contingent predictive questions. | **DEMONSTRATED formally** | The question is defined by `(π, γ, r, z)` and its answer by an expected return, under an MDP-style state/action process ([§§2–3, pp. 2–3](http://www.incompleteideas.net/papers/horde-aamas-11.pdf#page=2)). This is semantics for a chosen question, not automatic question discovery or semantic completeness. |
| Multiple target policies can learn from one behavior stream. | **DEMONSTRATED on small robot experiments** | Eight control demons learned in parallel from one stationary random behavior stream; two prediction examples each used one demon ([§§5.1–5.2, pp. 5–6](http://www.incompleteideas.net/papers/horde-aamas-11.pdf#page=5)). |
| Horde is stable under off-policy function approximation. | **DEMONSTRATED only under restricted theory; empirically suggestive outside it** | GQ(λ)'s theorem is linear policy evaluation with strong stationarity, coverage, trace-moment, matrix, and diminishing-step-size assumptions. Horde uses fixed step sizes; control changes the greedy target policy. See §7. |
| Horde learns useful knowledge "unsupervised." | **DEMONSTRATED only in the narrow no-external-label sense** | Sensor consequences provide targets, but the experimenter manually chooses features, actions, behavior, target policies, pseudo-rewards, thresholds, termination rules, λ, and two step sizes. No question or module is discovered. |
| Horde runs in constant time and memory per environment step. | **TRUE only for a fixed finite bank and fixed representation** | Per demon, dense work is linear in feature dimension and sparse work can track active features. Total time grows with demon count; total parameter memory grows with demon count × feature dimension. "Constant" means independent of elapsed stream length, not independent of architecture size ([§4, p. 4](http://www.incompleteideas.net/papers/horde-aamas-11.pdf#page=4)). |
| Thousands or millions of demons are empirically established. | **NOT DEMONSTRATED at the claimed scale** | The paper says the authors had run thousands of demons with billions of binary features and suggests millions were possible, but supplies no benchmark table, latency distribution, memory accounting, accuracy curves, or matched scaling experiment ([§4, p. 4; §5.2, p. 6](http://www.incompleteideas.net/papers/horde-aamas-11.pdf#page=4)). The detailed multi-demon experiment uses eight. |
| Horde demonstrates modular intelligence. | **REJECTED** | It demonstrates parameter-separated questions and single-demon policies. It does not demonstrate routing, learned interfaces, module formation, cross-module credit, or system-level intelligence. |
| Horde demonstrates learned composition or predictions of predictions. | **PROPOSED, not tested** | The paper sketches putting one demon's answer into another's terminal reward and mentions temporal-difference networks, but reports no such experiment ([§4, p. 4](http://www.incompleteideas.net/papers/horde-aamas-11.pdf#page=4)). |
| Horde demonstrates a world model usable for planning. | **REJECTED for this paper** | Option models and planning via dynamic programming, MCTS, or Dyna are explicitly future work ([§6, pp. 7–8](http://www.incompleteideas.net/papers/horde-aamas-11.pdf#page=7)). |
| Horde supports Lucy DR-17 as written. | **PARTIAL: baseline only** | It supports the need for an independent fixed-bank control in P12-B and motivates P10-B's testable capability cards. It supplies no evidence for the mechanisms that make DR-17 more than an independent bank. |

## 3. Problem and formal setup

### 3.1 The representation problem

The paper starts from a real tension. High-level rule or Bayes-network languages can be expressive but expensive to learn and use; low-level transition matrices or differential equations can be grounded and learnable but do not directly answer temporally extended questions such as "If I keep moving, when will I hit something?" Horde proposes a language of many approximate value functions, each answering one operational question ([§1, pp. 1–2](http://www.incompleteideas.net/papers/horde-aamas-11.pdf#page=1)).

This is not a full solution to knowledge representation. It moves the hard semantic design problem into the choice of question functions, state features, and policy. That is still valuable: once the question is declared, prediction error has a precise meaning.

### 3.2 Conventional return and value semantics

Let `S_t` be state, `A_t` action, `r(S_t)` a per-step signal, `γ(S_t) ∈ [0,1]` a continuation probability, and `z(S_T)` a terminal signal. If pseudo-termination occurs at `T`, the paper defines

\[
G_t = \sum_{k=t+1}^{T} r(S_k) + z(S_T).
\]

The corresponding action value under policy `π` is

\[
Q^\pi(s,a)
= \mathbb E\!\left[G_t \mid S_t=s,A_t=a,
A_{t+1:T-1}\sim\pi,T\sim\gamma\right].
\]

An approximation is accurate to the extent that it matches this mathematically defined answer. The semantics are therefore **procedural and counterfactual**: what cumulative signal would be expected if, after the current state–action pair, the target policy were followed until its question-specific termination ([§2, Eq. 1, pp. 2–3](http://www.incompleteideas.net/papers/horde-aamas-11.pdf#page=2)).

### 3.3 General value functions

Horde removes the privileged status of the environment's base reward and termination. A GVF is

\[
q(s,a;\pi,\gamma,r,z)
= \mathbb E\!\left[G_t \mid S_t=s,A_t=a,
A_{t+1:T-1}\sim\pi,T\sim\gamma\right],
\]

where the four **question functions** are:

- `π`: the target policy — "if I behave this way";
- `γ`: continuation/pseudo-termination — "over this horizon or until this event";
- `r`: per-step cumulant/pseudo-reward — "accumulate this signal";
- `z`: terminal cumulant — "report this outcome at termination."

The later GVF literature often uses *cumulant* to avoid implying that every predicted signal is the agent's objective. That distinction matters for Lucy. A latency, rejection, correction, or user-interruption signal can be predicted without being collapsed into a scalar product reward.

Pseudo-termination does not reset the real environment. It merely defines the boundary of the question. This permits many overlapping horizons and target policies over the same stream ([§3, p. 3](http://www.incompleteideas.net/papers/horde-aamas-11.pdf#page=3)).

### 3.4 What a demon is

A **demon** is an independent sub-agent that approximates one declared GVF. In the paper, every demon has its own question `(π, γ, r, z)` and its own learned vectors, while all experiments share the feature map `Φ`, behavior policy `b`, and a constant λ within each run ([§4, pp. 3–4](http://www.incompleteideas.net/papers/horde-aamas-11.pdf#page=3)).

"Independent" has a limited meaning:

- parameter updates are separate;
- each demon can define a different question and target policy;
- all demons receive the same transition stream;
- they share the representation and behavior policy in these experiments;
- their outputs are not experimentally routed or composed;
- independence does not establish causal modularity or low interference in a shared upstream representation.

The paper distinguishes:

- a **prediction demon**, whose target policy is given, representing a policy-contingent declarative prediction;
- a **control demon**, whose target policy is greedy with respect to its own estimated GVF, representing how to maximize a question-specific signal.

That division is conceptually clean. A prediction answers what would happen; a control demon supplies one policy for making a specified cumulant large. Neither by itself chooses among the system's heterogeneous goals or policy constraints.

## 4. Off-policy learning: behavior versus target policy

### 4.1 Why off-policy is central

The robot can execute only one behavior policy `b` at a time, while Horde wants to learn about many target policies `π_i`. If `b ≠ π_i`, demon `i` is off-policy. Horde uses partial matching snippets rather than waiting for a complete trajectory whose every action matches a demon's target until pseudo-termination ([§4, p. 3](http://www.incompleteideas.net/papers/horde-aamas-11.pdf#page=3)).

The necessary coverage condition is easy to state and easy to ignore:

\[
b(s,a) > 0 \quad \text{whenever} \quad \pi_i(s,a)>0.
\]

The importance ratio

\[
\rho_t = \frac{\pi(S_t,A_t)}{b(S_t,A_t)}
\]

corrects action-selection mismatch in the eligibility trace. If behavior almost never takes a target action, `ρ_t` becomes large or support disappears. No stable algorithm manufactures counterfactual evidence that the behavior stream did not collect.

This is the core transfer risk for Lucy. A personal assistant cannot randomly execute high-impact actions just to excite every target policy. Permission masks, user veto, rare tasks, and missing outcomes may make the required support structurally unavailable.

### 4.2 GQ(λ) mechanism

With linear approximation

\[
\hat q(s,a;\theta)=\theta^\top\phi(s,a),
\]

GQ(λ) maintains a primary weight vector `θ`, a secondary correction vector `w`, and an eligibility trace `e`. It computes the target-policy expected next feature

\[
\bar\phi_t=\sum_a \pi(S_{t+1},a)\phi(S_{t+1},a)
\]

and TD error

\[
\delta_t = r(S_{t+1}) + (1-\gamma(S_{t+1}))z(S_{t+1})
+ \gamma(S_{t+1})\theta^\top\bar\phi_t
- \theta^\top\phi(S_t,A_t).
\]

The paper's update is

\[
\theta_{t+1}=\theta_t+\alpha_\theta
\left[\delta_t e_t-\gamma_{t+1}(1-\lambda_{t+1})
(w_t^\top e_t)\bar\phi_t\right],
\]

\[
w_{t+1}=w_t+\alpha_w
\left[\delta_t e_t-(w_t^\top\phi_t)\phi_t\right],
\]

\[
e_t=\phi_t+\gamma_t\lambda_t\rho_t e_{t-1}.
\]

The second vector supplies the gradient correction needed to minimize a projected Bellman-error objective rather than follow the potentially divergent ordinary off-policy semi-gradient TD update ([Horde §4, Eqs. 2–6, pp. 3–4](http://www.incompleteideas.net/papers/horde-aamas-11.pdf#page=3); [Maei & Sutton 2010, Eqs. 2–5, pp. 2–3](https://www.atlantis-press.com/article/1920.pdf#page=2)).

### 4.3 Question functions versus answer functions

The paper usefully distinguishes what is asked from how it is approximated:

| Layer | Components | Meaning |
|---|---|---|
| **Question** | `π, γ, r, z` | Defines the policy-contingent return whose expectation is the semantic target. |
| **Answer** | feature map `Φ`, behavior `b`, trace rule `λ` | Determines the data distribution, approximation class, and projected fixed point actually learned. |

This prevents a common category error: a precisely defined question can still receive a poor answer because features alias states, behavior lacks support, traces have high variance, or the projected objective weights the wrong regions. Lucy should preserve this separation in any GVF baseline by versioning question definitions independently from learner/feature versions.

## 5. Scaling and computational complexity

### 5.1 What the paper proves and claims

For one demon with `n` features, dense GQ(λ) has `O(n)` update work and stores three `n`-vectors (`θ`, `w`, `e`), hence `O(n)` learned state. With binary sparse features and `k ≪ n` active entries, the authors say careful implementation can reduce update work to a small multiple of `k` ([§4, p. 4](http://www.incompleteideas.net/papers/horde-aamas-11.pdf#page=4)). Computing `\bar φ` may additionally require the target-policy expectation across actions, so the exact cost depends on feature encoding and action count.

For `D` demons, the honest architecture-level accounting is approximately:

\[
\text{update time} = O(Dk) \;\text{(sparse idealization)},
\qquad
\text{parameter memory} = O(Dn),
\]

plus shared feature construction, action expectation, cumulant computation, scheduling, and output storage. If demons use dense traces, memory and update costs follow `Dn` directly.

Thus the abstract's "constant time and memory per time step" means:

- no replay buffer whose size grows with elapsed time;
- a fixed amount of state and work for a **fixed** bank and representation;
- not constant cost as the number of demons or features grows.

### 5.2 How scaling is achieved

Horde scales by a simple form of embarrassingly parallel factorization:

1. Share one behavior stream.
2. Share feature construction and, in the experiments, the behavior policy.
3. Give each question independent weights and traces.
4. Update every demon incrementally from every applicable transition.
5. Use sparse binary tile coding so only a small part of a huge logical feature space is active.

This is **dense activation over modules with sparse activation inside a feature vector**. It is not Lucy's P10-C sparse module routing. The paper does not skip most demons on a decision, learn activation, report routing precision, or include routing overhead.

### 5.3 Scaling evidence is weak relative to the rhetoric

The paper reports that the architecture had run in real time with thousands of demons, billions of binary features, and a few thousand active features on laptops. It provides no corresponding experiment section, workload specification, latency, processor, memory, demon accuracy, or failure rate. The controlled robot evidence scales only to eight simultaneous control demons. The statement that the same stream "could potentially have learned thousands or millions more" is extrapolation, not a measured result ([§4, p. 4; §5.2, p. 6](http://www.incompleteideas.net/papers/horde-aamas-11.pdf#page=4)).

For Lucy, coordination, lineage, calibration, deletion propagation, and policy checks are not free. Any DR-17 comparison must charge these costs; raw linear parameter updates are an incomplete cost model.

## 6. Critterbot evidence

### 6.1 Platform

Critterbot is a durable three-wheel omnidirectional robot with dense exteroceptive and proprioceptive sensors: light, heat, infrared, magnetic field, sound, voltages, acceleration, rotational velocity, wheel velocity, currents, and temperatures. It has ten proximity sensors, can tolerate hours of wall collisions, dock, and operate for roughly twelve hours ([§5, p. 4](http://www.incompleteideas.net/papers/horde-aamas-11.pdf#page=4)).

This platform is unusually well matched to Horde: dense synchronous signals, a small discrete action set in most experiments, cheap repeated exploration, immediate observable sensor outcomes, and hardware designed to survive unsafe-looking random behavior. Lucy has almost the inverse regime.

### 6.2 Time-to-obstacle prediction

**DEMONSTRATED:** One prediction demon learned the number of 30 ms time steps until the front IR sensor crossed a threshold, conditional on always driving forward. Behavior cycled among forward, reverse, and rest. The state representation was a single tiling of the front IR sensor into 26 regions; `λ=0.4`, `αθ=0.3`, and `αw=0.00001`. Figure 2 overlays predictions and realized returns for three hand-selected IR ranges ([§5.1, Figure 2, p. 5](http://www.incompleteideas.net/papers/horde-aamas-11.pdf#page=5)).

**Limit:** The plot is descriptive. There is no aggregate RMSE, calibration error, confidence interval, held-out trajectory, alternative predictor, or test of varying speeds and unobserved obstacle types. The target policy is deterministic and behavior explicitly includes forward motion.

### 6.3 Time-to-stop adaptation

**DEMONSTRATED:** One prediction demon estimated steps to wheel velocity falling below a threshold under an always-stop target policy. Behavior alternated between full-speed spin and rest. The representation used one eight-region wheel-velocity tiling; `λ=0.1`, `αθ=0.1`, `αw=0.001`. The surface changed after visits 338 and 534 from carpet to suspension in air to wood, and the plotted prediction adapted ([§5.1, Figure 3, p. 5](http://www.incompleteideas.net/papers/horde-aamas-11.pdf#page=5)).

**Limit:** This is a useful nonstationarity demonstration but not a controlled drift study. There are only two regime switches, no adaptation-delay metric or forgetting/retention test, no repeated switch order, and no comparison to a recency estimator. Fixed steps permit tracking but do not satisfy the diminishing-step theorem for almost-sure convergence.

### 6.4 Eight off-policy control demons

**DEMONSTRATED:** Eight control demons learned policies to maximize eight different sensors from one random spinning behavior stream. The action set was `{rotate-right, rotate-left, stop}`; the behavior repeated the previous action with 50% probability and otherwise explored. Features comprised four overlapping joint tilings over magnetometer, IR, and wheel velocity: 6,144 binary tile features plus a bias and three previous-action indicators. The environment step was about 100 ms. All demons used `γ=0.98`, `z=0`, `λ=0.4`, `αθ=0.1`, and `αw=0.001`; each demon used a different scaled sensor value as `r` ([§5.2, pp. 6–7](http://www.incompleteideas.net/papers/horde-aamas-11.pdf#page=6)).

The authors trained online for 100,000 behavior steps. At checkpoints, they stopped learning and ran each learned policy on-policy for 250 steps, ten times from each of three starting orientations, producing 30 return measurements per demon per checkpoint. Figure 5 reports the averaged learning curves; the final policies visibly spin or orient to maximize their sensor ([Figures 4–5, p. 6](http://www.incompleteideas.net/papers/horde-aamas-11.pdf#page=6)).

They compare this with separate runs in which one demon required about 25,000 on-policy steps to learn a similarly competent policy: eight off-policy demons in 100,000 steps versus a rough sequential total of 200,000 on-policy steps.

**Limits:**

- "Near optimal" is asserted from sensor return, not established against a computed optimum.
- The on-policy comparison is approximate, not a matched randomized comparison with uncertainty.
- There is no monolithic multi-head baseline, sham partition, shared-parameter baseline, or ablation of off-policy correction.
- All reward signals are dense sensor readings; there is no delayed or ambiguous credit.
- Each policy is evaluated separately. No system learns when to use which policy.
- Eight concurrent learners do not validate thousands or millions.

### 6.5 Light-seeking control

**DEMONSTRATED:** One control demon learned to maximize a front light sensor from random three-wheel velocity commands. There were 27 actions and 27,675 binary features, 129 active per step. The step duration was about 500 ms. The dataset contained 61,200 transitions (about 8.5 hours), and the demon was trained **offline for two passes**. In seven paired tests, its target policy yielded higher front-light readings than the random behavior and typically turned toward the light ([§5.3, Figure 6, pp. 7–8](http://www.incompleteideas.net/papers/horde-aamas-11.pdf#page=7)).

**Limit and internal tension:** This establishes off-policy reuse of a broad logged behavior set, but it is not a real-time online-learning result. The paper's overall conclusion that the robot learns knowledge "in real time" is supported by the earlier experiments, not this final one. The light experiment has seven evaluation pairs, no uncertainty bars or train/test environment variation, and no alternative controller beyond random behavior.

### 6.6 What was not run

The paper reports no:

- matched monolith or ensemble baseline;
- sparse router, oracle router, or activation-cost experiment;
- cross-demon interference or positive-transfer measurement;
- learned question generation, module formation, retirement, or budget allocation;
- delayed sparse reward, censoring, permissions, or human feedback;
- propensity-estimation error test;
- uncertainty or calibration evaluation;
- ablation of features, λ, step sizes, correction vector, or importance ratios;
- planning experiment;
- multi-demon composition experiment;
- deletion, correction, poisoning, rollback, or audit-lineage test;
- public replication package or hardware-independent reproduction result identified in the paper.

These absences are decisive for DR-17, not cosmetic omissions.

## 7. Stability audit and later qualifications

### 7.1 The theorem's actual scope

The original GQ(λ) theorem is for **policy evaluation**, not unrestricted continual control. It assumes ([Maei & Sutton 2010, Theorem 3, p. 6](https://www.atlantis-press.com/article/1920.pdf#page=6)):

1. positive, diminishing step-size sequences with divergent sums and square-summable squares;
2. a two-timescale condition `αθ,t / αw,t → 0`;
3. a Markov feature process with a unique invariant distribution;
4. uniformly bounded second moments for features, traces, rewards, and terminal outcomes;
5. nonsingular `A` and feature covariance `C`;
6. a fixed, exciting behavior policy with positive probability for all needed state–action pairs;
7. finite state–action MDP analysis and linear approximation, with extensions only under additional conditions.

The paper says the proof follows a prior lemma and omits it for brevity. The result is convergence to the TD(λ) **projected fixed point**, which depends on features, behavior distribution, and λ. It is not convergence to the true GVF unless the approximation and weighting happen to make that so.

### 7.2 Horde's experiments are outside parts of the theorem

Horde uses constant `αθ` and `αw`, selected separately for each experiment. That is appropriate for tracking a changing environment, but it does not meet the theorem's diminishing, square-summable, asymptotically separated step-size conditions. More pointedly, the reported ratios `αθ/αw` are 30,000 for time-to-obstacle and 100 for the time-to-stop and spinning-control runs, whereas the theorem requires that ratio to tend to zero. The stop-surface experiment deliberately changes the transition regime, violating stationarity and a single invariant target process during the whole run.

Prediction demons with fixed target policies are closest to the GQ theorem. Control demons use `π = greedy(q̂θ)`, so the target changes with the weights. Their justification belongs to Greedy-GQ, not fixed-policy GQ(λ). The original control paper analyzes a stationary-behavior **latent learning** setting and itself notes that its constant-step experiment goes beyond its theoretical conditions ([Maei et al. 2010, abstract and §4–5](https://icml.cc/Conferences/2010/papers/627.pdf)).

This does not invalidate the robot evidence. It invalidates any statement that the empirical control runs inherit an unconditional off-policy stability guarantee.

### 7.3 Eligibility-trace variance weakened the early convergence story

The most important retrospective correction is not an erratum to the update equation; it is a correction to the breadth of the convergence claim. GQ(λ)'s importance-weighted traces can have very high or even infinite variance when behavior and target policies differ substantially. Geist and Scherrer's 2014 analysis notes that the theorem's uniformly bounded trace second-moment assumption is restrictive and that a full convergence proof under general off-policy traces remained open at that point ([§4.2, pp. 22–23](https://www.jmlr.org/papers/volume15/geist14a/geist14a.pdf#page=22)).

Yu's later primary analysis makes the qualification sharper: much early gradient-TD convergence work covered `λ=0` with i.i.d. transitions; i.i.d. data are unrealistic for RL, and positive λ requires analysis of the joint state–trace Markov process. The later results cover broader Markov data and step-size regimes, but only under explicit conditions and with trace-control schemes ([Yu 2017/2018, §1, pp. 3–5](https://arxiv.org/pdf/1712.09652#page=3)). Yu, Mahmood, and Sutton propose history-dependent λ choices that keep traces bounded, explicitly trading the question's generalized Bellman operator against variance control ([2018 abstract and §§3–4](https://www.jmlr.org/papers/volume19/17-283/17-283.pdf)).

The engineering implication is direct: Lucy must log importance ratios, trace norms, effective sample size, and update magnitude. "Uses a convergent algorithm" is not an acceptable stability gate.

### 7.4 Later alternatives do not erase the problem

Emphatic TD supplies a different weighting construction whose expected linear TD update is stable off-policy and reduces the implementation to one learned vector and one step size, but it introduces follow-on emphasis and its own variance/practical issues ([Sutton, Mahmood & White 2016, abstract and §7](https://jmlr.org/papers/volume17/14-488/14-488.pdf)). This is a competing algorithmic prior, not a retrofit proof for Horde's exact GQ(λ) runs.

For control, later finite-sample work characterizes Greedy-GQ as a nonlinear two-timescale method minimizing a **non-convex** objective, under a fixed behavior chain assumed uniformly ergodic and smooth/Lipschitz target-policy parameterization. The guarantee is convergence toward stationary behavior of that objective with explicit sample-complexity tradeoffs; greedier policies require more samples ([Wang & Zou 2020, §§1–3, pp. 1–4](https://proceedings.mlr.press/v124/wang20a/wang20a.pdf#page=1)). This is much more limited than "many off-policy control demons reliably converge to optimal policies" in arbitrary continual environments.

### 7.5 Stability verdict

| Layer | Warranted conclusion | Unwarranted conclusion |
|---|---|---|
| Linear fixed-policy prediction | Gradient correction addresses the classic divergence of ordinary off-policy TD under specified coverage, stationarity, feature, trace, matrix, and step-size conditions. | Any GVF learned from arbitrary logged data will be stable or accurate. |
| Constant-step tracking | The Critterbot stop demon visibly adapts after two environment changes. | Constant steps converge, or adaptation remains stable under recurrent drift. |
| Control | Eight Greedy-GQ-style demons learned useful sensor-maximizing policies under stationary random behavior. | Global optimality, safe exploration, or stability for changing/permission-masked behavior. |
| Many questions | Separate linear learners can share one well-supported dense stream. | A sparse personal-agent archive supports many counterfactual target policies. |

## 8. Knowledge, control, planning, and modular intelligence are different claims

### 8.1 Knowledge representation

Horde's main contribution is a representation language: many approximate answers to explicitly grounded predictive questions. It is strongest when the semantics can be reduced to a scalar expected return under a declared policy and horizon.

A GVF bank is not automatically complete knowledge. It contains only the questions designers chose, under the state representation and behavior support available. Two distinct environments can agree on all queried GVFs while differing on an unqueried consequence.

### 8.2 Control

Control demons turn one question's estimated action values into a greedy policy. The paper demonstrates handing the robot to one demon at a time. It does not solve arbitration across competing cumulants, hard constraints, permissions, or user objectives. For Lucy, feasibility masks and `NOOP` remain outside and prior to any learned value comparison.

### 8.3 Planning and world models

Horde does not learn a generative transition model in this paper. A collection of policy-contingent scalar predictions can be model-like, but it cannot generally simulate arbitrary action sequences, produce typed state deltas, or answer novel queries. The authors explicitly defer multi-scale option models and planning through dynamic programming, MCTS, or Dyna to future work ([§6, p. 8](http://www.incompleteideas.net/papers/horde-aamas-11.pdf#page=8)).

Thus Horde cannot validate Lucy's P12 planning or earn Lucy's graph-world-model label. At most it is a partial predictive baseline over predeclared questions.

### 8.4 Modular intelligence

Horde factorizes **learning targets and parameters**. It does not establish the broader package implied by modular intelligence:

- no learned specialization boundaries;
- no sparse selection;
- no communication protocol or typed compatibility contract;
- no joint decision composer;
- no causal attribution of system outcomes to modules;
- no module lifecycle;
- no evidence that factorization beats a shared or monolithic learner.

The term "sub-agent" should not obscure this. In modern systems language, a Horde demon is closer to an independently parameterized online prediction/control head than to an autonomous agent.

## 9. DR-17 falsification matrix

| Lucy rung | Does Horde support it? | Evidence and boundary | Verdict |
|---|---|---|---|
| **P10-A calibrated world-model incumbent** | **Weak prior only** | GVFs supply explicit action/policy-conditioned prediction targets. Horde predicts scalar returns, not typed next-state deltas, delay distributions, epistemic uncertainty, or calibrated multi-outcome vectors. | `USE AS BASELINE`, not incumbent architecture. |
| **P10-B fixed local predictive-module bank** | **Partial support** | Fixed, manually declared, independently parameterized questions learned from one stream are exactly Horde's core. But Horde has no matched monolith/sham comparison, module cards, uncertainty, abstention, or heterogeneous scopes. | `USE AS BASELINE`; DR-17's stronger gate is necessary. |
| **P10-C sparse router** | **No** | All demons are updated from the common stream; sparse tile features are not sparse module activation. No routing experiment or cost accounting. | `REJECT` Horde as supporting evidence. |
| **P11-B outcome-linked localized updates** | **Mechanistic analogy only** | Updates are parameter-local because each demon has its own return. The return definition, not system outcome attribution, decides credit. No multiple-module causal credit, delayed outcome, or unaffected-capability retention. | `DEFER`; Horde does not validate the claim. |
| **P12-B typed one-pass composition** | **No demonstrated support** | One demon consuming another's answer is suggested, not tested. No typed DAG, flat-ensemble control, error attribution, or decision lift. | `REJECT` as evidence; retain independent Horde bank as the required control. |
| **P12-C bounded recursive composition** | **No** | A predictions-of-predictions sketch is not an evaluated second pass, and no recursive world model is built. | `REJECT`. |
| **P13-B governed lifecycle** | **No** | Demon questions are manually fixed. No admission, merge, retirement, rollback, count/byte governance, lineage, or deletion propagation. | `REJECT`. |

### 9.1 Direct answer: does Horde support DR-17?

**Only in the deliberately limited sense already encoded by Lucy's roadmap:** Horde is a credible **independent fixed-bank baseline**. It supports the proposition that many bounded policy-contingent questions can share one sufficiently exploratory stream and maintain separate learned weights. It does not support the proposition that Lucy's intended module boundaries are correct, that sparse routing saves cost, that outcomes can be causally assigned locally, that modules compose usefully, or that a bounded recursive pass improves a world model.

If DR-17 cited Horde as positive evidence for those later mechanisms, the citation would be wrong. DR-17 is valid precisely because it treats Horde as a control and makes every additional mechanism earn itself independently.

## 10. Transfer to Lucy

### 10.1 Applicable priors

1. **Question/answer separation — `ADOPT NOW` as evaluation language.** Version the semantic prediction target separately from the learner, features, data distribution, and trace rule. This fits P7 provenance and P10 evaluation without authorizing learning.
2. **Policy-contingent predictions — `PILOT LATER`.** When P9 has attributable transitions, define a few explicit questions such as "if Lucy asks for clarification now, what is the probability of correction within the next two user events?" Preserve censoring and real-time/event-time semantics.
3. **Independent GVF bank — `USE AS BASELINE`.** P10-B/P12-B should compare against a dense fixed bank with no learned router or composition. This is the paper's defensible architectural contribution.
4. **Prequential tracking metrics — `ADOPT NOW` in test design.** Evaluate error before update, adaptation lag after drift, importance ratios, trace norms, support, and resource cost. Horde itself underreports several of these; Lucy should not repeat that weakness.
5. **Off-policy reuse — `DEFER` until support audit passes.** Logged experience is reusable only where behavior propensities and target support are defensible. The rarest high-impact Lucy actions are likely the least eligible.

### 10.2 Mismatched assumptions

| Horde/Critterbot | Lucy |
|---|---|
| 30–500 ms dense synchronous steps | Sparse, irregular events across multiple clocks |
| Sensor outcomes observed immediately and repeatedly | Delayed, missing, censored, semantically disputed outcomes |
| Random behavior is cheap and robot is collision-tolerant | Exploration is permission-constrained and may affect users or external systems |
| Small discrete actions and stationary engineered behavior | Large typed action space under changing feasibility and policy masks |
| Manually engineered scalar sensor cumulants | Multi-dimensional utility, cost, privacy, correctness, interruption, and user preference |
| Shared tile-coded state–action features | Typed graph state, text/tool observations, partial observability, versioned semantics |
| Repeated physical regimes | Many one-off or low-support personal contexts |
| Every demon can update each step | Outcomes may make only a subset of hypotheses eligible, not causally credited |

### 10.3 Adoption boundary

Do not adopt Horde before all of the following hold:

- P6 instrumentation is production-path trustworthy;
- P7 defines immutable question, cumulant, horizon, action, outcome, and deletion semantics;
- P9 can reconstruct transitions and represent censored/pending outcomes without treating absence as zero;
- behavior propensities or a defensible logging-policy model exist;
- target-policy support and effective sample size meet predeclared floors;
- the baseline can run in shadow/offline mode with no policy-mask bypass;
- every reported gain is charged for parameters, trace memory, replay, update compute, serving compute, and governance receipts.

Even then, start with **prediction only**. Do not let a control demon select external actions until P8's feasibility gate and P11's safe-policy evaluation requirements independently pass.

## 11. Cheapest decisive test

### Stage 0: support-and-observability audit — cheapest and first

Using only P6/P9 replay records, predeclare three questions spanning easy to difficult support:

1. **On-behavior prediction:** probability of a user correction within the next two user events after a response, under the incumbent response policy.
2. **Common intervention:** expected completion/latency vector if Lucy asks one clarification question versus `NOOP`/proceeding.
3. **Rare action:** expected outcome of a tool action that policy often masks or the user rarely authorizes.

For each, report:

- fraction of starts with a reconstructable target;
- censoring/pending fraction;
- target-action coverage by state/action family;
- propensity availability and calibration;
- importance-ratio distribution and maximum;
- effective sample size `(Σw)^2 / Σw²`;
- horizon in both event count and wall time;
- stationarity/drift slices;
- whether the signal is an observation, proxy, or attributed outcome.

**Stop rule:** if the easy on-behavior question lacks reconstructable outcomes, or the intervention questions lack overlap, do not implement off-policy TD. Improve instrumentation or restrict the question. This can falsify transfer more cheaply than an algorithm comparison.

### Stage 1: fixed-bank baseline — only after Stage 0 passes

Run a chronological, offline, shadow-only comparison with identical train/eval splits:

- flat recency/frequency baseline;
- simple direct supervised predictor per question;
- fixed independent linear GVF bank;
- sham-partition bank with equal parameter count;
- P10-A incumbent when available.

Predeclare equal data, active-feature, parameter, storage, update-compute, and serving-compute budgets. Evaluate prequential proper score, calibration, selective risk/coverage, adaptation lag, retained performance after drift, decision lift in a frozen downstream scorer, and total cost. Sweep or adapt step sizes only within a sealed validation stream; report all arms, not the best retrospectively.

**Promotion rule:** Horde earns only the phrase "useful fixed predictive bank" if it beats simple per-question and sham controls and provides marginal decision value beyond P10-A at matched total cost. It still does not promote routing, local causal updates, composition, or recursion.

## 12. Nearest competing explanations and baselines

The Critterbot results admit simpler explanations that the paper does not eliminate:

- **Recency tracking:** The stopping prediction may adapt because a constant-step estimator tracks the latest regime, not because GVF factorization is essential.
- **Direct supervised prediction:** Time-to-threshold targets can be computed after each visit; a direct regression baseline may match the single-demon results.
- **Reward/feature alignment:** Sensor-maximizing policies may be easy because rewards and state features include the same small sensor set and behavior explores all three actions densely.
- **Independent heads, not modularity:** Eight separate objectives naturally avoid parameter interference because no weights are shared. That says nothing about whether module boundaries improve sample efficiency versus a matched multi-head model.
- **Behavior coverage:** The gains over eight sequential on-policy learners may come from a behavior policy deliberately chosen to cover every spinning objective, not from a generally reusable off-policy architecture.

Lucy therefore needs at minimum: recency, direct-supervision, flat multi-head, sham partition, dense fixed bank, and P10-A controls. Without those, a positive GVF result would not identify the causal value of factorization.

## 13. Contradictions, negative evidence, and replication concerns

### 13.1 Internal tensions

- **"Unsupervised" versus designer supervision:** no external labels are used, but the semantic questions and all major learner knobs are manually specified.
- **"Constant time" versus scale:** fixed-bank work is bounded over stream length, but linear in active features per demon and linear in demon count overall.
- **"Real-time" versus light experiment:** the final light controller is trained offline for two passes over logged data.
- **"General knowledge" versus selected questions:** the architecture gives generality of question form, not evidence that its chosen question set is sufficient.
- **Stable learning versus experimental regime:** the theorem's diminishing-step stationary assumptions do not describe the fixed-step, regime-changing robot runs.

### 13.2 Missing negative results

The paper does not say how many questions, feature maps, step sizes, or reward scalings failed before the displayed examples. It gives no demon divergence rate, no trace explosion cases, no unsupported target-policy cases, and no cost/accuracy degradation curve as demons are added. Absence of such failures from the report is not evidence they did not occur.

### 13.3 Reproducibility limits

- custom hardware and sensor thresholds;
- no code or logged dataset linked in the paper;
- hand-tuned, experiment-specific step sizes spanning orders of magnitude;
- plot-based prediction evidence without machine-readable metrics;
- small numbers of regime switches and paired light evaluations;
- no seeds, full variance reporting, or selection protocol;
- no throughput/memory benchmark for the headline thousands-of-demons claim.

The paper is a credible architecture demonstration, not a definitive comparative evaluation.

## 14. Final assessment

Horde's durable contribution is intellectual discipline: define knowledge as answers to explicit, grounded, policy-contingent questions; distinguish the question from the approximation; and exploit one stream to learn many answers without storing an ever-growing replay history. The Critterbot work shows that this can produce useful real-time predictions and simple control policies in a dense embodied stream.

The paper does **not** validate a network of intelligent modules. It validates a bank of independent online value learners. Every mechanism Lucy adds beyond that bank—heterogeneous local scopes, sparse routing, causal update eligibility, typed composition, bounded recomputation, lifecycle governance—remains an independent hypothesis.

Lucy should therefore keep its direction. DR-17 is not wrong; it is correctly skeptical. The roadmap already places a fixed Horde/GVF-style bank as a control and blocks later claims behind matched gates. The only change warranted by this review is to make the off-policy preconditions more explicit: before any GVF pilot, require a support/censoring audit, importance-ratio and trace diagnostics, and a direct-supervision/recency baseline. If Lucy's sparse permission-constrained archive cannot support those questions, retain the calibrated P10-A incumbent and reject Horde transfer rather than forcing the analogy.

**Terminal report**

- **Subject verdict:** `USE AS BASELINE`.
- **DR-17 verdict:** valid as a falsifiable challenger ladder; Horde supports only its independent-bank control.
- **Adopt now:** question/answer separation, explicit target-policy semantics, support diagnostics, prequential evaluation language.
- **Pilot later:** a tiny fixed prediction-only GVF bank after P9 and only if coverage passes.
- **Reject:** using Horde as evidence for sparse routing, causal local credit, learned composition, recursion, world-model sufficiency, or autonomous lifecycle.
- **Cheapest test:** Stage-0 support/censoring/propensity audit on three predeclared Lucy questions.
- **Key falsifier:** effective target-policy support is inadequate or a direct supervised/recency baseline matches the GVF bank at lower total cost.
- **Confidence:** high on paper interpretation and claim boundary; moderate on which modern off-policy algorithm would be best if a Lucy pilot eventually becomes eligible.

## References

1. Sutton, R. S., Modayil, J., Delp, M., Degris, T., Pilarski, P. M., White, A., & Precup, D. (2011). [Horde: A Scalable Real-Time Architecture for Learning Knowledge from Unsupervised Sensorimotor Interaction](http://www.incompleteideas.net/papers/horde-aamas-11.pdf). AAMAS, 761–768.
2. Maei, H. R., & Sutton, R. S. (2010). [GQ(λ): A General Gradient Algorithm for Temporal-Difference Prediction Learning with Eligibility Traces](https://www.atlantis-press.com/article/1920.pdf). AGI 2010, 100–105.
3. Maei, H. R., Szepesvári, C., Bhatnagar, S., & Sutton, R. S. (2010). [Toward Off-Policy Learning Control with Function Approximation](https://icml.cc/Conferences/2010/papers/627.pdf). ICML, 719–726.
4. Geist, M., & Scherrer, B. (2014). [Off-Policy Learning with Eligibility Traces: A Survey](https://www.jmlr.org/papers/volume15/geist14a/geist14a.pdf). JMLR 15, 289–333.
5. Sutton, R. S., Mahmood, A. R., & White, M. (2016). [An Emphatic Approach to the Problem of Off-Policy Temporal-Difference Learning](https://jmlr.org/papers/volume17/14-488/14-488.pdf). JMLR 17(73), 1–29.
6. Yu, H. (2017/2018). [On Convergence of Some Gradient-Based Temporal-Differences Algorithms for Off-Policy Learning](https://arxiv.org/pdf/1712.09652).
7. Yu, H., Mahmood, A. R., & Sutton, R. S. (2018). [On Generalized Bellman Equations and Temporal-Difference Learning](https://www.jmlr.org/papers/volume19/17-283/17-283.pdf). JMLR 19(48), 1–49.
8. Wang, Y., & Zou, S. (2020). [Finite-Sample Analysis of Greedy-GQ with Linear Function Approximation under Markovian Noise](https://proceedings.mlr.press/v124/wang20a/wang20a.pdf). PMLR 124, 11–20.
