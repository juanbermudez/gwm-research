---
assignment_version: 1
goal_id: oak-priors-for-lucy
generation: 0
role: planner
owner: lucy-priors-synthesizer
exclusive_path: priors/lucy-applicable-priors.md
prerequisites:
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
budget_limits: { wall_minutes: 40, model_calls: 1, tokens: 25000, tool_calls: 25, sources: 30, usd: 0 }
---

# Assignment: Cross-paper priors applicable to Lucy

Read all 11 completed reviews, `project-direction.md`, and the canonical Lucy plan inputs. Produce a separate evidence-traceable prior analysis at `priors/lucy-applicable-priors.md`.

Required outputs:

1. A mechanism-to-Lucy matrix with source, demonstrated claim, Lucy phase/requirement, transfer assumptions, adoption boundary, status (`ADOPT NOW`, `PILOT LATER`, `USE AS BASELINE`, `DEFER`, `REJECT`), and confidence.
2. A phase-by-phase P6-P13 analysis of what changes, what remains, and what is blocked.
3. A strict separation between OaK architectural vision and peer-reviewed mechanism evidence.
4. Missing baselines, falsifiers, metrics, and negative controls Lucy should add.
5. The smallest decisive experiments, ordered by information value and dependency.
6. Explicit non-applicable priors and reasons.
7. A claim ledger that traces every recommendation to review sections and primary sources.

Do not perform new broad research or edit Lucy. Preserve contradictions and negative results. Write only the exclusive output.

