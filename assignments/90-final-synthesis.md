---
assignment_version: 1
goal_id: oak-priors-for-lucy
generation: 0
role: planner
owner: final-synthesis
exclusive_path: synthesis/lucy-oak-research-report.md
prerequisites:
  - project-direction.md
  - reviews/01-learning-from-experience.md
  - reviews/02-oak-architecture.md
  - reviews/03-big-world-hypothesis.md
  - reviews/04-swifttd.md
  - reviews/05-step-size-optimization.md
  - reviews/06-columnar-constructive-rtrl.md
  - reviews/07-reward-respecting-subtasks.md
  - reviews/08-alberta-plan.md
  - reviews/09-meta-learning-representations.md
  - reviews/10-horde.md
  - reviews/11-incremental-delta-bar-delta.md
  - priors/lucy-applicable-priors.md
budget_limits: { wall_minutes: 50, model_calls: 1, tokens: 30000, tool_calls: 30, sources: 40, usd: 0 }
---

# Assignment: Final adversarial synthesis

Consume every prerequisite as evidence. Do not add new research except a narrow primary-source recheck needed to resolve a decisive contradiction. Write `synthesis/lucy-oak-research-report.md` only.

The report must answer directly:

- Is Lucy’s direction valid? Which parts are well-founded, weakly founded, or wrong?
- Does OaK research change the architecture, the roadmap order, the evaluation constitution, or only experimental details?
- Which mechanisms transfer now, later, only as baselines, or not at all?
- Where do the papers’ assumptions conflict with Lucy’s sparse, delayed, tool-mediated, permission-constrained experience?
- What is the strongest counterargument to Lucy’s graph-world-model and modular-challenger program?
- What evidence would change the verdict?

Required structure: executive verdict with explicit confidence; strongest case against; strongest case for; source-by-source synthesis; compatibility matrix; phase-by-phase recommendations; proposed roadmap corrections; experimental program with preregistered hypotheses, baselines, metrics, budgets, and stop rules; risks; rejected interpretations; final prioritized actions. Preserve all material contradictions, exclusions, and null/not-run evidence. Never confuse agreement among related OaK sources with independent replication.

