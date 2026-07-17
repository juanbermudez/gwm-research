---
schema_version: 1
goal_id: oak-priors-for-lucy
artifact_kind: source_review
owner: paper-07
source_id: 07
source_title: "Reward-Respecting Subtasks for Model-Based Reinforcement Learning"
source_year: 2023
reviewed_at: 2026-07-15
review_status: COMPLETE
verdict: PILOT_LATER
confidence: high_on_paper_audit_low_on_lucy_transfer
---

# Reward-respecting subtasks: formal audit, objective-preservation boundary, and Lucy applicability

## Executive verdict

**Verdict: `PILOT LATER`, narrowly as a P12-A temporal-abstraction baseline after P9–P11 are earned. Do not adopt it as Lucy's reward model, world model, policy learner, or safety mechanism.**

The paper presents a coherent answer to a real model-based RL question: if an agent will plan with models of temporally extended actions, how should it construct those actions so that their models are likely to participate in good parent-task plans? Its answer is the **STOMP progression**—SubTask, Option, Model, Planning—and, within it, **reward-respecting subtasks**. A reward-respecting subtask accumulates the parent task's scalar reward while the option runs and adds an optimistic feature-attainment value only when the option stops. The resulting option is modeled using the *actual parent reward and actual discounted stopping-state consequences*, not the feature bonus, and its model is offered to the unchanged parent-task Bellman backup.

That last distinction is the important one. “Reward-respecting” does **not** mean that optimizing the subtask leaves the option's internal policy equal to the parent-optimal policy. The stopping bonus deliberately changes the option policy. Nor does the paper prove that every reward-respecting option is useful, safe, or policy invariant. Parent-objective preservation comes from a narrower construction: retain primitive actions, evaluate the option model with the original scalar reward, and let the parent planner select the option only when its backed-up parent value is maximal. With exact Markov models and exact dynamic programming, adding an option composed of primitive actions cannot improve the true optimal return beyond the primitive-action optimum or remove that optimum; it can only change planning speed. This is inherited from the options/SMDP framework, not established as a new reward-respecting theorem.

The empirical evidence is positive but extremely narrow. Reward-respecting hallway options accelerate early approximate value iteration in two small tabular gridworlds relative to shortest-path, eigenoption, and option-critic alternatives. The four-room actions-only planner ultimately slightly surpasses the option planners on the paper's estimated-value proxy, and the authors explicitly identify maximization bias, search-control mismatch, and poor option-critic state coverage. All experiments use one-hot features, stationary scalar rewards, short episodes, broad random-policy coverage, and either deterministic or simple stochastic Markov dynamics. The paper does not test learned features, partial observability, changing objectives, long delayed evidence, missing feedback, multidimensional outcomes, hard policy constraints, realistic model error, or a live planning-and-control loop.

Lucy has exactly those missing complications. Its canonical contract requires delayed multidimensional `OutcomeVector`s, versioned utility projections, first-class `NOOP`, logged propensities and attribution state, and hard policy/permission masks outside utility. Collapsing privacy, correctness, interruption, cost, reversibility, and long-horizon effects into one stationary reward would violate Lucy's explicit anti-“reward collapse” design. A feature bonus also cannot enforce permissions: an option must be rechecked against hard feasibility at every primitive step, including after the option starts.

The warranted transfer is therefore modest. Preserve the paper's separation between (1) discovering a candidate macro-action and (2) evaluating that macro-action under the unchanged parent decision criterion. Later, after P9 produces attributable transitions and P10-A/P11-A produce calibrated one-step predictions and a versioned utility policy, Lucy may test a **single bounded, reversible, human-declared option** in shadow planning. The option must be compared against primitive actions, `NOOP`, a hand-coded macro, and a shortest-path/time-minimizing macro under the same model, support, planning budget, hard masks, and utility versions. If the result is sensitive to plausible scalarizations, requires imputing pending outcomes, or fails to improve decision utility after wall-clock and governance cost, reject the mechanism.

**Confidence:** high on the formalism, experimental audit, and objective-preservation boundary; low that the mechanism transfers to Lucy before the proposed test, because the paper does not study Lucy's decisive data and governance conditions.

## Evidence labels and sources

This review uses the following labels:

- **DEMONSTRATED** — derived or measured in the cited source, only within its stated setting; not independently replicated here.
- **INFERRED** — follows from combining the source's formalism with the Lucy contracts or from reconstructing an unstated implication.
- **PROPOSED** — an author proposal or this review's recommendation; not demonstrated.

The primary source is Sutton et al., [*Reward-respecting subtasks for model-based reinforcement learning*](http://www.incompleteideas.net/papers/RRS-aij.pdf), *Artificial Intelligence* 324 (2023), article 104001, DOI [10.1016/j.artint.2023.104001](https://doi.org/10.1016/j.artint.2023.104001). Citations use the 17-page article PDF. The reviewed archival copy is `sources/pdf/07-reward-respecting-subtasks.pdf`, SHA-256 `526c9f87c2d8ac3d0f9a0c239e60284e0ca85e13bd72aa8ffcc9a2f0e055d883`; extracted text is `sources/text/07-reward-respecting-subtasks.txt`.

Decisive primary comparisons are:

1. Sutton, Precup, and Singh, [*Between MDPs and semi-MDPs: A framework for temporal abstraction in reinforcement learning*](https://www.sciencedirect.com/science/article/pii/S0004370299000521), *Artificial Intelligence* 112 (1999), for option semantics and the equivalence of planning with primitive actions and temporally extended options.
2. Sutton et al., [*Horde: A Scalable Real-Time Architecture for Learning Knowledge from Unsupervised Sensorimotor Interaction*](http://www.incompleteideas.net/papers/horde-aamas-11.pdf), AAMAS 2011, for the broader GVF program in which cumulants, policies, and termination functions express many predictive questions.
3. Ng, Harada, and Russell, [*Policy Invariance Under Reward Transformations: Theory and Application to Reward Shaping*](https://people.eecs.berkeley.edu/~russell/papers/icml99-shaping.pdf), ICML 1999, for the distinct potential-based condition under which modifying training reward preserves optimal policies.
4. Jaderberg et al., [*Reinforcement Learning with Unsupervised Auxiliary Tasks*](https://arxiv.org/abs/1611.05397), ICLR 2017, for auxiliary pseudo-reward tasks whose main role is representation learning rather than production of option models for planning.
5. Bacon, Harb, and Precup, [*The Option-Critic Architecture*](https://arxiv.org/abs/1609.05140), AAAI 2017, for end-to-end learning of intra-option policies and termination functions against the main return without explicit feature-attainment subtasks.
6. Machado et al., [*Temporal Abstraction in Reinforcement Learning with the Successor Representation*](https://www.jmlr.org/papers/v24/21-1213.html), JMLR 24 (2023), for eigenoptions and representation-driven option discovery.

Lucy comparisons use the frozen snapshot `project-direction.md` and the current planning contracts in `/Users/juanbermudez/Desktop/lucy-01/docs/REQUIREMENTS.md` (especially L6, M3–M7, WM2, and WM4–WM8) and `/Users/juanbermudez/Desktop/lucy-01/docs/architecture/cognitive-runtime-design.md` (§§5.8, 8, and 12). No experiment was rerun, and no fetched code was executed.

## 1. The problem the paper actually solves

The paper is about **temporal abstraction for planning**, not hierarchical task decomposition in the general AI-planning sense and not reward learning. In model-based RL, an option can compress a variable-length sequence of primitive actions into one planning choice. This can propagate value across distant states in fewer planning updates. But an arbitrary option may be useless: its option model can consume lookahead compute without ever attaining the maximum in the planner's Bellman backup.

The authors identify a common failure in option discovery. Many discovery objectives optimize a signal unrelated to the parent task's reward—for example:

- shortest path to a bottleneck;
- state-visitation diffusion or graph eigenfunctions;
- pixel-control or other intrinsic cumulants.

Such a subtask may yield a behavior that reaches an interesting state while accumulating terrible parent reward along the way. The two-room example makes this concrete: a shortest path to the hallway crosses a field with reward −1 per step, whereas the reward-respecting option takes a longer route around it. When their learned models are added to value iteration, the reward-respecting option accelerates planning; the shortest-path option can make planning slower than using primitive actions alone (primary paper, Fig. 1 and pp. 2–3).

The paper calls the full pipeline **STOMP**:

1. define a **SubTask**;
2. solve it to obtain an **Option**;
3. learn the option's **Model**;
4. use that model in **Planning**.

**DEMONSTRATED:** the paper implements these stages sequentially in two tabular gridworlds and shows that all four stages can be expressed using TD-style updates and GVFs (pp. 3–12).

**PROPOSED by the authors:** all stages could ultimately operate simultaneously and influence one another; feature construction could also be placed in the loop, producing “FCSTOMP” or the OaK architecture (p. 12).

**Not demonstrated:** simultaneous STOMP, feature construction, a changing environment, a large learned state representation, or a deployed planning-and-control loop.

## 2. Formal setup

### 2.1 Parent task

The environment is a finite episodic MDP with states $S_t\in\mathcal S$, actions $A_t\in\mathcal A$, scalar rewards $R_{t+1}\in\mathbb R$, terminal state $\bot$, transition law $p(s',r\mid s,a)$, and discount $\gamma\in[0,1)$. The parent objective is

\[
v^\pi(s)
=\mathbb E_\pi\!\left[\sum_{j=1}^{L}\gamma^{j-1}R_j\mid S_0=s\right].
\]

The parent task is to find a policy maximizing this one scalar discounted return (Eq. 1, p. 3).

This assumption is not cosmetic. Every later meaning of “respect” is respect for **this exact scalar reward stream and discount**, not for an unordered set of goals, constraints, rights, or outcome dimensions.

### 2.2 GVF subtask

A general value function replaces the reward with a **cumulant** $C_t=c(S_t)$, allows stochastic stopping according to $\beta:S\to[0,1]$, and adds a state-dependent **stopping value** $z(S_K)$ at stopping time $K\le L$:

\[
v^{c,z}_{\pi,\beta}(s)
=\mathbb E_{\pi,\beta}\!\left[
\sum_{j=1}^{K}\gamma^{j-1}c(S_j)
+\gamma^{K-1}z(S_K)
\mid S_0=s
\right].
\]

This is Eq. 2 (p. 3). The task-defining objects are $c,z$; the candidate solution is an option $(\pi,\beta)$, consisting of an intra-option policy and a stopping function. The paper omits the initiation set from the original options definition and treats options as available everywhere for simplicity (footnote 2, p. 4).

Solving a subtask means choosing $\pi,\beta$ to maximize its GVF. The main task is a special case with $c=R$ and no early stopping. A shortest-path subtask instead uses $c=-1$, stopping value zero at the subgoal, and prohibits stopping elsewhere (pp. 3–4).

The GVF formalism is therefore a **question language**. It does not itself say which question is useful. Horde exploits that breadth by learning many predictions with independent cumulants and policies. This paper deliberately narrows it: a useful planning option should normally accumulate the parent reward, not an arbitrary cumulant.

### 2.3 Reward-respecting feature-attainment subtask

A reward-respecting subtask imposes

\[
c(S_t)=R_t,
\]

and chooses a stopping value related to, but intentionally not identical to, the parent value estimate. If stopping value exactly equaled the current parent value, the subtask would simply approximate the parent task and would be unlikely to create a distinct useful behavior (p. 4).

For feature attainment, the paper assumes state features $x(s)\in\mathbb R^d$ and a linear parent value estimate

\[
\hat v(x(s),w)=w^\top x(s).
\]

For feature $i$, let $\bar w_i$ be an optimistic “bonus weight,” selected as one of the larger values the feature's parent-value weight has taken. The stopping value is

\[
z_i(s)
=w^\top x(s)-w_i x_i(s)+\bar w_i x_i(s),
\]

so the extra incentive for stopping is

\[
(\bar w_i-w_i)x_i(s).
\]

These are Eqs. 3–4 (p. 4). Informally, the option earns the real parent reward while it runs, but is encouraged to stop in a state where feature $i$ is high and parent value is otherwise promising.

The construction assumes the parent-value contribution $w_i$ varies: if it never varies, the authors argue that planning need not repeatedly revise it, so an attainment option for that feature is unlikely to help (p. 4). This is motivation, not a theorem or discovery algorithm. The authors still hand-select hallway-state features in the experiments.

### 2.4 What “respect” constrains—and what it does not

The constraint is:

> During option learning, use the original reward as cumulant; use optimism only in the terminal stopping value; during model learning and parent planning, model and back up the actual original reward, not the bonus.

It does **not** require:

- that the option policy be parent-optimal from every state;
- that every option be useful in planning;
- that the bonus be potential-based;
- that an option remain feasible after it starts;
- that multiple objectives or hard constraints be preserved;
- that approximate planning cannot degrade a policy;
- that the feature or bonus weight be discovered correctly.

The bonus is a bias for constructing candidate behavior. It is not parent reward and is not a safety guarantee.

## 3. Option learning

The paper introduces one notation for several TD updates. Its generic TD error is

\[
\delta(c,z,v,v',\beta)
=c+\beta z+\gamma(1-\beta)v'-v,
\]

Eq. 5 (p. 5). The UWT procedure updates eligibility traces and weights using a gradient, step size, importance-sampling ratio, and trace decay. This notation covers main-task TD, actor-critic option learning, and later model learning.

For each subtask $i$, the learned stopping function is deterministic:

\[
\beta^i(s)=
\begin{cases}
1,& z_i(s)\ge \hat v(x(s),w^i),\\
0,& \text{otherwise},
\end{cases}
\]

with $\beta^i(\bot)=1$ (Eq. 9, p. 5). The option stops when stopping now is estimated to be at least as valuable for the subtask as continuing.

The value and actor updates are learned off-policy with importance ratio

\[
\rho_t^i=\frac{\pi^i(A_t\mid S_t)}{\mu(A_t\mid S_t)},
\]

where $\mu$ is the behavior policy. The critic and actor use the same reward-respecting TD error and option-specific traces (Eq. 10, p. 5).

**DEMONSTRATED:** in the 72-state two-room tabular problem, with a uniform random behavior policy, one-hot state/action features, softmax option policy, $\alpha=\alpha'=0.1$, and $\lambda=\lambda'=0$, the learned hallway-option value RMSE approaches zero and the start-state subtask value approaches its optimum over 100 runs (Fig. 2, p. 6).

**Author claim, not proved in the paper:** in the tabular case, the approximations become exact given sufficient exploration and appropriately decreasing step sizes (p. 5). The article supplies no convergence theorem for the coupled off-policy actor, critic, stopping rule, and changing parent-value estimate. Its experiment uses a fixed, full-support random behavior distribution and constant step sizes.

Important transfer limits follow:

1. Importance sampling requires support: if Lucy's behavior policy never takes an action because it is prohibited or simply rare, the paper cannot learn its option policy from observational data.
2. Exposure is not causal attribution: a reward occurring while an option is active is credited through the return, but the method does not distinguish whether the option caused it.
3. A delayed outcome arriving after option termination influences the option only through the learned terminal state value or later planning. The paper does not attach delayed evidence to causal action sequences.
4. The experiments use $\lambda=0$; long-horizon eligibility-trace credit is part of the notation but not exercised.

## 4. Option-model construction

An option $o=(\pi_o,\beta_o)$ receives a standard semi-MDP model with two parts.

The reward part is the expected discounted **parent reward actually accumulated** until stopping:

\[
r(s,o)=\mathbb E_{\pi_o,\beta_o}\!\left[
\sum_{t=1}^{K}\gamma^{t-1}R_t\mid S_0=s
\right].
\]

The transition part is the discounted stopping-state occupancy:

\[
p(s'\mid s,o)
=\sum_{k=1}^{\infty}\gamma^k
\Pr(K=k,S_k=s'\mid S_0=s,o).
\]

These are Eqs. 12–13 (pp. 6–7). For $\gamma<1$, $p(\cdot\mid s,o)$ is not a probability distribution despite the notation; discount and duration are folded into it.

With agent features (x(s)), the paper learns an expectation model

\[
\hat n(x(s),o)
\approx \mathbb E_o[\gamma^K x(S_K)\mid S_0=s]
\]

and reward model $\hat r(x(s),o)$ (Eqs. 14–16, p. 7). Both are linear in the one-hot experiments and are learned off-policy through TD updates (Eq. 17).

**DEMONSTRATED:** after 50,000 random-policy transitions in the two-room task, option-model error falls close to zero and later model checkpoints support better planning; near-optimal planning appears after roughly 20,000 model-learning steps, even though model error continues improving (Fig. 3, pp. 7–8).

**Theoretical claim with a sharp boundary:** if the planned value function is linear in state features, an expectation model introduces no additional loss relative to a distribution model for computing expected value (p. 8, citing the original expectation-model result). This does not mean the model retains uncertainty, multimodal outcomes, joint outcome correlations, tail risk, or enough information for nonlinear value functions. Lucy explicitly needs calibrated outcome distributions, delay, uncertainty, and value-aware errors, so this expectation model is at most a baseline.

The paper assumes that option models will normally be accurate and stable while the planned value function remains inaccurate and changing (p. 9). That premise is favorable to temporal abstraction: a stable option model can repeatedly accelerate replanning as goals or values change. It is not tested under concept drift, policy updates, changing tools, changing permissions, or a nonstationary personal environment.

## 5. Planning use

For an exact option model, asynchronous value iteration becomes

\[
V(s)\leftarrow
\max_{o\in\mathcal O(s)}
\left[r(s,o)+\sum_{s'}p(s'\mid s,o)V(s')\right].
\]

With a linear value function and expectation model, the approximate update is

\[
w\leftarrow w+\alpha
\left[
\max_{o\in\mathcal O(x)}
\{\hat r(x,o)+\hat v(\hat n(x,o),w)\}
-\hat v(x,w)
\right]\nabla_w\hat v(x,w).
\]

These are Eqs. 18–19 (p. 8). The expression inside the maximum is an option's backed-up parent value. Each such evaluation counts as one planning lookahead in the experiments.

The planning criterion reveals the paper's actual definition of usefulness: an option is useful if its model attains the maximum in the Bellman backup somewhere and therefore changes planning (p. 9). Reward-respecting option learning is intended to make both backup terms large:

- large accumulated parent reward (r(s,o));
- termination in states whose parent value is sometimes high.

### Objective-preservation proof sketch

**INFERRED from the options formalism, high confidence:** suppose:

1. the parent objective is a fixed scalar discounted return;
2. the environment is Markov in the planning state;
3. every primitive action remains in $\mathcal O(s)$;
4. each option is composed only of those primitive actions;
5. the option model exactly represents its discounted original rewards, duration, and stopping state;
6. planning solves the resulting Bellman equations exactly.

Then adding options cannot lower or raise the true optimal value relative to planning over primitive actions alone. It cannot lower it because all primitive policies remain available. It cannot raise it because every option execution expands to a primitive-action trajectory already available to the original MDP. Options can change the *rate* at which dynamic programming propagates value, not the attainable parent optimum.

This preservation result does **not** depend on the option being reward-respecting. An arbitrary option also cannot change the exact optimum under these conditions. Reward-respecting discovery is instead a heuristic for making an option more likely to be selected during planning and therefore to accelerate it.

The result fails as an operational guarantee when any premise fails:

- primitive actions or `NOOP` are removed;
- an option is forced rather than selected by the parent backup;
- its internal actions bypass updated policy masks;
- reward or utility version changes without relearning/remodeling;
- state is non-Markov;
- option or primitive models are biased;
- approximate value iteration generalizes errors across states;
- maximization selects an overestimated option;
- delayed outcomes are imputed or misattributed.

The paper itself exhibits approximate overestimation: in the stochastic four-room task, estimated values can exceed the largest possible actual value, which the authors attribute to maximization bias (p. 11).

## 6. Relationship to neighboring ideas

| Family | Objective / artifact | Parent-objective relationship | How this paper differs |
|---|---|---|---|
| **Options** | An initiation set, intra-option policy, and termination condition define a temporally extended action; its SMDP model supports learning and planning. | Exact planning with primitives retained preserves the primitive MDP optimum. | Reward-respecting subtasks are an **option-discovery rule** inside the existing framework. The paper omits initiation sets and focuses on making option models useful to a planner. |
| **GVFs / Horde** | A cumulant, policy, discount/termination, and terminal value define a predictive or control question. Many questions may be learned off-policy in parallel. | GVF cumulants need not match the parent reward; knowledge questions can be unrelated to control utility. | The paper uses GVFs as the subtask language, then sharply restricts planning-option cumulants to the parent reward. It is narrower than Horde, not a replacement. |
| **Unsupervised auxiliary tasks** | Extra pseudo-reward or prediction/control losses shape a shared representation and improve sample efficiency. | Auxiliary objectives may conflict with the main loss; parent alignment is empirical or mediated by shared representation. | STOMP expects the subtask solution to become an executable option, then an option model, then a planning operator. No shared deep representation is learned in the experiments. |
| **Reward shaping** | Modify per-transition reward to speed learning. Potential-based shaping uses $F(s,a,s')=\gamma\Phi(s')-\Phi(s)$ to preserve optimal policies under stated conditions. | Policy invariance is the central theorem for potential-based shaping. | The feature stopping bonus is not shown to be potential-based and deliberately changes the subtask policy. Parent preservation comes from excluding the bonus from the option model and parent backup, not from a shaping invariance theorem. |
| **Option-critic** | Directly optimize intra-option policies and termination functions against expected parent return, jointly with a policy over options. | Uses parent reward but can collapse to redundant options and is sensitive to visitation distribution. | Reward-respecting feature subtasks assign distinct stopping values to induce distinct options; the paper learns them off-policy before model-based planning. Its option-critic baseline is on-policy and poorly trained outside visited states. |
| **Eigenoptions / successor-representation discovery** | Derive intrinsic rewards/directions from state-visitation structure, often for exploration or diverse temporal abstractions. | Structural diversity does not ensure parent-task reward alignment. | Reward-respecting discovery sacrifices task-agnostic diversity to bias options toward high parent return and high-value stopping features. |
| **Shortest-path subgoals** | Reach a designated state quickly, commonly via cumulant −1. | Ignores parent rewards encountered en route unless explicitly added. | The negative-reward field is constructed to expose this mismatch. Very large stopping bonuses make reward-respecting options converge toward shortest-path behavior (Figs. 4–5). |
| **Hierarchical planning** | Decompose planning across several abstraction levels, symbolic tasks, subtasks, or recursive controllers. | Varies by formalism; often includes task-specific constraints and abstraction consistency. | This paper demonstrates one flat set of options added beside primitive actions. It does not build a task hierarchy, recursive planner, symbolic abstraction, or multi-level consistency proof. Higher-level model composition is future work (p. 12). |

### The reward-shaping distinction is decisive

It would be incorrect to cite this paper as a policy-invariance result. Potential-based shaping adds a telescoping potential difference to *training reward* under conditions that preserve the optimal policies of the shaped MDP. Reward-respecting feature attainment instead adds a terminal bonus to a **subsidiary GVF** to create a behavior that differs from the parent-optimal behavior. The bonus may be optimistic, stale, or arbitrarily large. Figure 4 shows that increasing it to 100 makes the option resemble a shortest-path policy; Figure 5 shows that bonus choice materially changes planning dynamics (pp. 9–10).

The clean boundary is architectural: the bonus is quarantined in option construction. The learned option model reports original reward and transition consequences. The parent planner remains free to reject the option.

## 7. Theoretical claims: established, inherited, and absent

### Established or inherited

1. **Option/action interchangeability in Bellman planning** is inherited from the options/SMDP framework when option reward and discounted transition models have the stated form (Eqs. 12–13 and 18).
2. **Expectation-model sufficiency for linear value functions** is inherited from prior expectation-model theory and follows because expectation commutes with a linear value function (pp. 7–8).
3. **Generic TD target structure** is algebraically demonstrated: policy/value learning and reward/transition-model learning can be written with the shared TD error and UWT procedure (Eqs. 5–10 and 17).
4. **Tabular convergence** is asserted under sufficient exploration and decreasing step sizes (p. 5), but the article does not present a theorem or proof for its full coupled procedure.

### Not established

The paper proves none of the following:

- reward-respecting options accelerate planning in general;
- the best stopping feature or bonus weight can be discovered;
- reward-respecting discovery preserves optimal policies under approximate models;
- options remain safe under time-varying constraints;
- off-policy learning remains stable with large importance ratios and function approximation;
- a linear expectation model is calibrated or preserves nonlinear/vector utility;
- simultaneous STOMP converges;
- option models improve real wall-clock planning or end-to-end control;
- feature attainment scales to learned representations;
- the mechanism handles non-Markov state, despite allowing non-Markov feature vectors in the setup;
- scalar reward represents user intent without distortion.

The article's strongest general language—reward-respecting subtasks “may be the most important” subset of subtasks and provide a “partial solution” to option discovery—is explicitly a conjectural conclusion, not theorem-level evidence (p. 12). The feature itself and its optimistic weight remain externally chosen, leaving a large part of discovery unsolved.

## 8. Experimental evidence

### 8.1 Two-room illustrative gridworld

The environment has 72 nonterminal cells, four deterministic actions, terminal goal reward +1, a gray region yielding −1 per transition, otherwise zero reward, and $\gamma=0.99$. The hallway is a hand-selected bottleneck/feature.

**DEMONSTRATED:**

- With accurate primitive and option models, approximate value iteration using the reward-respecting hallway option reaches high start-state estimated value much faster than actions alone or a shortest-path hallway option (Fig. 1, pp. 2–3).
- The shortest-path option is slower than actions alone on this planning metric. It is rarely part of a good trajectory because it crosses the negative-reward region (p. 3).
- The off-policy actor-critic learns the tabular reward-respecting option and value from uniform random behavior (Fig. 2, pp. 5–6).
- Its linear reward and transition model becomes accurate enough for near-optimal planning after about 20,000 of 50,000 random transitions (Fig. 3, pp. 7–8).
- Bonus weights (0.1,1,10,100) produce materially different options. A very large bonus approximates shortest path; a small bonus initially speeds planning but later retards it by the paper's metric (Figs. 4–5, pp. 9–10).

This is a useful mechanistic demonstration, but the environment is designed so reward alignment matters visibly: a human-selected bottleneck sits behind an avoidable negative-reward field. It does not show automatic discovery or robustness to feature misspecification.

### 8.2 Four-room stochastic gridworld

The larger problem has four rooms, four hand-selected hallway features/options, terminal reward +1, the same −1 region, and stochastic motion: intended direction with probability (2/3), each other direction with probability (1/9) (p. 10). Reward-respecting options use bonus weight 1.

The paper compares planning with:

- four reward-respecting hallway options;
- four shortest-path hallway options;
- four eigenoptions derived from approximate graph-Laplacian eigenvectors;
- option-critic options learned from main-task experience;
- primitive actions only.

**DEMONSTRATED:** reward-respecting option models produce the fastest early improvement in start-state estimated value, followed by shortest-path, eigenoptions, and option-critic (Fig. 8, pp. 10–12).

**Negative result retained:** the actions-only planner eventually becomes slightly better than every option condition on the estimated-value proxy. The authors caution that this asymptotic difference may be insignificant and that several curves exceed the maximum possible true value because of maximization bias (p. 11).

**Alternative measurement:** Appendix B recomputes planning progress with Monte Carlo return from the policy induced by the current planner. This is closer to actual control value but noisier. It uses one trajectory after each planning update, truncates trajectories after 1,000 steps, averages over 30 runs and bins, clips the negative early region from the plots, and does not eliminate the small-domain limitation (pp. 13–15).

**Baseline confound acknowledged by the authors:** option-critic is on-policy and learns useful behavior mainly on states its policy visits, whereas the planner samples states uniformly across the full grid. Inaccurate values in poorly visited states hinder planning despite accurate learned option models. The authors state that better search control could help and that search control remains open (Appendix C, pp. 15–16). Thus Figure 8 does not establish that reward-respecting subtasks dominate option-critic under matched data coverage.

### 8.3 What was not run

- No continuous, high-dimensional, or realistic environment.
- No learned or general linear features; all experimental state features are one-hot.
- No nonlinear function approximation.
- No partial-observability stress test.
- No nonstationary dynamics or reward.
- No changing bonus weights during continual learning.
- No simultaneous subtask, option, model, and planning updates.
- No multi-step eligibility-trace experiment; reported option/model experiments use $\lambda=0$.
- No hard constraints, action masks, irreversible actions, or interruption test.
- No delayed, censored, contradicted, or missing outcome evidence.
- No multidimensional or lexicographic objective.
- No propensity-quality or causal-attribution evaluation.
- No planning wall-clock, p95 latency, memory, or end-to-end interaction-cost comparison.
- No prioritized-sweeping or matched search-control baseline.
- No automatic feature discovery or bonus-weight selection baseline.
- No independent replication was found or performed for this review.

## 9. Rigor and replication audit

### Strengths

- The paper separates option learning, option-model learning, and planning instead of treating a discovered skill as automatically useful.
- Equations 12–19 make the crucial objective boundary auditable: the stopping bonus does not enter the option reward model or parent backup.
- The authors include actions-only, shortest-path, eigenoption, and option-critic comparisons rather than only an unstructured control.
- Bonus-weight sensitivity exposes a real failure mode instead of presenting one tuned setting as universal.
- Learned-model planning is compared at different model-training checkpoints.
- The estimated-value proxy's maximization bias is acknowledged and an alternate Monte Carlo analysis is supplied.
- Option-critic's poor coverage and the search-control mismatch are investigated rather than hidden.
- Negative and mixed results remain visible: shortest-path can hurt, small bonus can retard later planning, and actions-only can be asymptotically best.

### Weaknesses and reconstruction risks

1. **Task breadth is far below claim breadth.** Two related gridworlds cannot support a general option-discovery conclusion.
2. **Features are supplied by the experimenter.** “Feature attainment” moves discovery from option space to feature/bonus selection but does not solve the latter problem.
3. **The environments favor the thesis.** Hand-picked hallway features plus a localized negative-reward field make reward-unaware options predictably bad.
4. **The closest baseline is mismatched.** Option-critic's on-policy coverage is evaluated with a planner that updates uniformly over all states; the authors acknowledge this harms it.
5. **Search control is uncontrolled.** Uniform state sampling is simple but unrealistic. A better update-priority method may recover much of the planning-speed advantage without adding options.
6. **The primary metric is internal.** Estimated start-state value is not realized return and is biased by maximization. Appendix B improves this but remains noisy, binned, and clipped.
7. **Compute accounting is incomplete.** A lookahead count charges model evaluations but not option discovery, option-model training, storage, search-control, or deployment latency.
8. **Algorithmic generality is not exercised.** General features, traces, nonlinear networks, and simultaneous STOMP are deferred.
9. **Statistical reporting is limited.** Several figures show standard-error shading, but the paper provides no numerical effect table, preregistered hypotheses, confidence intervals for method differences, or multiple-comparison treatment.
10. **No complete public reproduction package is cited in the article.** The paper mentions a DeepMind option-critic implementation but does not provide a repository, environment manifest, seeds, or machine-readable result tables for the full experiment.
11. **“Data availability: No data was used” is a publisher-style statement, not a reproducibility account.** Simulated trajectories and learned artifacts generated the figures; they are not archived through the article.

### Nearest competing explanations

- The advantage may come from injecting correct domain knowledge—“the hallway matters, but the gray region is costly”—rather than from reward-respecting discovery as a general principle.
- The bonus weight may act as a manual curriculum or value heuristic; automatic selection could be substantially harder.
- Uniform random behavior gives unusually broad support. A permission-constrained policy may not identify the same options.
- Faster value propagation may be obtainable through prioritized sweeping, better search control, or a learned state-sampling distribution rather than temporal abstraction.
- The option-critic result may primarily measure state-distribution mismatch.
- Since actions-only eventually catches up, the value of options may be transient planning speed, not better decisions; whether the up-front learning/modeling cost amortizes is unmeasured.

## 10. Scalar reward, delayed credit, and constraint audit

### 10.1 Scalarization is the principal Lucy mismatch

The paper assumes one scalar reward $R_t$ and one fixed discount $\gamma$. Feature attainment adds one scalar terminal bonus. This can represent Lucy only if a versioned utility projection converts all relevant outcomes into a scalar ordering without unacceptable loss.

Lucy explicitly rejects that as a universal representation. Its `OutcomeVector` keeps task success, correctness, acceptance/rework, latency, cost, privacy, interruption, reversibility, and goal progress separate. Utility is a versioned projection, and policies/permissions constrain feasibility rather than acting as negative reward (`cognitive-runtime-design.md`, §5.8; requirements L6, WM2, WM4, WM6).

**INFERRED:** a separate reward-respecting option can be learned for each utility version or narrow outcome dimension, but then there is no single “parent reward” to respect. Option rankings may flip across users, contexts, time horizons, or utility versions. Vector-valued GVFs could predict the dimensions, but the paper's option-learning maximum, stopping test, and parent Bellman backup would need a specified multi-objective ordering. That extension is not in the paper.

**Falsifier:** if plausible, preregistered Lucy utility projections choose different options or reverse the claimed planning lift, the mechanism is not suitable as a general Lucy subtask principle. It may remain usable only inside a narrow scope with a stable scalar success criterion.

### 10.2 Hard policy cannot be encoded as reward

A privacy prohibition, missing permission, or irreversible-action restriction is not an expensive but available action. It is infeasible. The paper's $\mathcal O(s)$ can in principle exclude unavailable options, but it does not model dynamic permission changes during an option or reapply masks to every primitive internal action.

**INFERRED:** any Lucy option must be interruptible and must pass WM2 feasibility and policy checks at every actual and imagined primitive step. A terminal penalty or large negative reward is insufficient because it permits the violation before learning its cost. This requirement is compatible with the options framework but absent from the paper's method and experiments.

### 10.3 Delayed evidence is represented weakly, not attributed

Discounted return can mathematically include a delayed reward. The feature stopping value can also summarize expected reward after termination. That is not the same as Lucy's delayed-evidence contract.

The experiments provide immediate per-step cost and an episode-terminal reward. They contain no:

- feedback arriving hours or days after the option;
- unknown outcome delay distribution;
- pending/missing feedback;
- later correction or contradiction;
- competing actions between cause and outcome;
- censoring;
- causal attribution status.

The paper's off-policy ratio corrects action-distribution mismatch under support assumptions. It does not identify the causal contribution of an option to a delayed user outcome. Lucy's P9 explicitly keeps missing feedback pending and labels attribution `unattributed`, `observational`, `replay_supported`, or `experimental`; P9 also requires propensities sufficient for a declared estimator or an explicit report that causal evaluation is unavailable.

**Adoption boundary:** never convert pending evidence to zero reward, never credit every active option from mere temporal overlap, and never let a reward-respecting update strengthen canon or execute actions without P9 attribution support.

## 11. Applicability to Lucy's roadmap

| Lucy phase / requirement | Warranted implication | Boundary | Disposition |
|---|---|---|---|
| **P6 — experience and measurement** | If Lucy may later model macro-actions, archive primitive steps, cumulative costs, duration, stopping reason, utility version, and termination state so an option model is reconstructable. | This is schema foresight, not authorization to learn options. Charge discovery, model learning, storage, and planning—not only lookaheads. | **ADOPT NOW** as measurement discipline only. |
| **P7 / L6 / WM1–WM2 — typed state, outcomes, action semantics** | Define any macro-action as an explicit action schema with preconditions, interruptibility, reversibility, permission scope, and terminal record. Keep predicted terminal state separate from observed state. | No scalar bonus can override a hard mask. Recheck masks on every internal step. | **ADOPT NOW** as a contract constraint; **REJECT** the paper's scalar reward as canon. |
| **P8 / WM6 — deterministic action-vs-`NOOP` baseline** | Retain primitive actions and `NOOP` whenever a macro option is added. This preserves the simpler incumbent and makes option value inspectable. | The paper has no `NOOP`, information actions, reason codes, or dynamic feasibility gate. | **ADOPT NOW** as baseline design. |
| **P9 / M3 / WM4 — attributable transitions** | An option-learning case needs ordered internal actions, before/after state, delayed outcomes, behavior propensity, support, and attribution status. | Random-policy gridworld coverage does not transfer. No update from unresolved or merely observational outcomes. | **DEFER** learning until P9 passes. |
| **P10-A / WM5 — calibrated graph world model** | The linear option expectation model is a useful low-cost **macro-transition baseline**: expected cumulative cost/reward plus discounted terminal features. | It lacks distributions, uncertainty, vector outcomes, delay calibration, tail risk, and nonlinear utility. It cannot replace P10-A. | **USE AS BASELINE** after P9. |
| **P11-A / M5–M6 — learned action merit** | A parent selector may compare a macro option with primitives and `NOOP` under one versioned utility. | Reward-respecting option learning supplies neither causal policy evaluation nor safe exploration. Promotion still requires propensity-aware evidence and matched baselines. | **DEFER**. |
| **P12-A / WM7 — bounded planning** | This is the paper's direct relevance. A learned or declared option can be one extra temporally abstract planning edge after one-step planning is calibrated. | P12 begins one-step; option horizons expand only if prediction/value-aware error remains gated. Enforce masks at every imagined primitive step. | **PILOT LATER**. |
| **P13-A / M7 / WM8 — governed improvement** | Option definitions, policies, bonus/utility versions, models, and eval runs should be immutable lineage-bearing challengers with rollback. | The paper has no registry, canary, deletion propagation, human approval, or self-promotion control. | **ADOPT governance boundary**, not method. |
| **DR-17 modular challenger** | GVF option models could be one module kind or a matched control for temporal abstraction. | Options are temporally extended policies; Lucy's predictive modules are bounded predictors. The concepts are not interchangeable, and this paper gives no routing/composition evidence. | **REJECT** as support for WM9–WM12. |

### What the paper validates in Lucy's direction

**INFERRED, moderate confidence:**

1. Lucy is right to separate world-model prediction from action selection. The paper separately learns option consequences and lets a planner decide whether to use them.
2. Lucy is right to require a strong primitive/`NOOP` incumbent. An option can be useless or harmful to approximate planning; actions-only remains a meaningful baseline.
3. Lucy is right to stage one-step planning before longer rollouts. Temporally extended models amplify model, duration, and termination error.
4. Lucy is right to log rejected candidates and model use. The practical criterion for an option is whether it wins a planning backup and improves decisions, not whether its subtask loss is low.
5. Lucy should preserve utility/model version lineage. Reward-respecting behavior is defined relative to a particular parent reward estimate and bonus weight; changing utility changes the meaning of “respecting.”

### What the paper does not validate

- It does not validate P10-A's Bayesian graph world model.
- It does not validate learned action merit or exploration in P11-A.
- It does not validate DR-17's modular bank, router, localized updates, or composition.
- It does not justify collapsing Lucy outcomes to reward.
- It does not solve attribution of personal-agent experience.
- It does not justify planning before P9 transition quality and P10-A calibration gates.
- It does not show that temporal abstraction pays after full lifecycle and compute cost.

## 12. Cheapest decisive Lucy test

**Test: one replay-only, shadow-planning macro-action tournament after P9. Confidence that this is the cheapest decisive test: high.**

### Preconditions

Run nothing until one narrow action family has:

1. reconstructable primitive steps and explicit option termination;
2. a safe, reversible scope with hard masks enforceable at every step;
3. enough support for the relevant primitive actions;
4. delayed outcomes whose availability times and attribution states are preserved;
5. one defensible, versioned scalar utility *within that scope*, plus the underlying outcome vector;
6. a calibrated actions-only P10-A model and a P11-A shadow selector.

If no action family meets these conditions, the result is **not ready**, not a license to synthesize rewards.

### Treatments

On the same chronological held-out transition set or small audited simulator, compare:

1. primitive feasible actions + `NOOP` only;
2. primitive actions + a human-declared macro;
3. primitive actions + a shortest-time/shortest-step macro;
4. primitive actions + a reward-respecting feature-attainment option;
5. primitive actions + the same option with bonus removed;
6. an oracle option/model bracket where the environment is exact enough to provide it.

Use identical state features, outcome evidence, utility version, model class, state-sampling/search-control rule, planning lookahead budget, and option count. Separately compare uniform search with at least one reasonable prioritized/search-control baseline. Keep the option's discovery bonus out of parent utility and all option models.

### Scalar-distortion stress test

Pre-register a small set of plausible utility projections over the retained outcome vector. Also evaluate lexicographic hard constraints first, then scalar utility only among feasible choices. Report:

- whether option selection flips across utility versions;
- Pareto regressions by outcome dimension;
- privacy, permission, reversibility, and policy-mask violations (must remain zero);
- results with delayed/pending outcomes excluded rather than imputed;
- results stratified by attribution status and support.

If the apparent lift exists only under one convenient scalarization or disappears when pending evidence is kept pending, reject general adoption.

### Metrics and gate

Measure:

- realized held-out task success/regret and advantage over `NOOP`;
- proper prediction score and calibration for terminal state, duration, outcome vector, and cumulative cost;
- planning updates and actual p50/p95 latency;
- model calls, CPU, bytes, archive growth, and model/option storage;
- option selection frequency and fraction of states where it wins the backup;
- false interventions and missed critical interventions;
- model-exploitation and constraint-interruption cases;
- sensitivity to utility version, bonus weight, state sampler, and model checkpoint.

**Pass only if** the reward-respecting arm improves held-out realized decision utility or regret over primitive, human-macro, and shortest-time baselines; preserves every hard constraint; remains directionally beneficial across preregistered utility projections; survives a matched search-control baseline; and pays for its full discovery/model/storage/latency cost. Faster convergence of the internal value estimate alone is insufficient.

**Stop / reject if** any of the following occurs:

- no narrow scalar utility is defensible without hiding outcome trade-offs;
- outcome support or attribution is insufficient;
- benefit depends on imputing missing feedback;
- the option bypasses a dynamic policy mask;
- a hand-coded macro or prioritized primitive planner matches it;
- actions-only catches up before the option's lifecycle cost amortizes;
- utility-version changes make the option unstable;
- model maximization selects optimistic but worse realized outcomes.

## 13. Final assessment

The paper's core insight is sound and useful: **candidate temporal abstractions should be constructed with their eventual use in parent-task planning in mind.** If an option is trained to chase an unrelated signal, its model may be an expensive distraction. The STOMP decomposition is also an excellent audit device because it forces four separate questions: Was the subtask well posed? Was the option learned? Was its model accurate? Did planning actually use it and improve?

The stronger interpretation is unsupported. Reward-respecting subtasks do not solve alignment, reward learning, multi-objective control, causal credit, or safe hierarchical planning. They respect only a specified scalar reward and only through a particular separation of bonus, option model, and parent backup. Exact parent-optimum preservation is supplied by retaining primitives and planning with faithful original-reward option models; it is not a special guarantee of the discovered option and does not survive arbitrary approximation or constraint failures.

For Lucy, the paper is a **conditional P12 prior**, not a reason to alter the current phase order. Lucy should keep its outcome vectors, versioned utility projections, hard masks, `NOOP`, attribution state, calibration gates, and governance exactly as planned. The immediate transferable lesson is to make future macro-actions auditable and to require them to beat primitive and search-control baselines under full cost. The learning mechanism itself should remain deferred until one narrow, reversible, well-supported task makes scalar reward legitimate and the proposed shadow test passes.

**Terminal report**

- **Source health:** healthy; 17-page primary PDF readable, extracted text complete, DOI/article metadata verified, and local SHA-256 matches the source manifest
- **Verdict:** `PILOT LATER`
- **Primary Lucy phase:** P12-A, with P9, P10-A, and P11-A as hard prerequisites
- **Adopt now:** option/macro lineage fields, primitive + `NOOP` retention, full-cost baseline discipline, and separation of discovery bonus from parent utility
- **Do not adopt:** universal scalar reward, feature bonuses as safety, the linear expectation model as Lucy's world model, or STOMP as evidence for DR-17
- **Cheapest decisive test:** one replay-only shadow macro-action tournament with scalarization, support, attribution, search-control, and hard-mask stress tests
- **Confidence:** high on formal and empirical audit; low on transfer before that test
- **Contradiction status:** no contradiction with Lucy's staged direction if treated as a late baseline; direct contradiction with any proposal to collapse Lucy's canonical outcome vector and hard policies into one learned reward
- **Experiment status:** paper experiments audited; no independent reproduction or Lucy experiment run
