---
assignment_version: 1
goal_id: oak-priors-for-lucy
generation: 0
role: thread
owner: paper-05
exclusive_path: reviews/05-step-size-optimization.md
source_path: sources/pdf/05-step-size-optimization.pdf
text_path: sources/text/05-step-size-optimization.txt
source_url: https://arxiv.org/pdf/2401.17401
budget_limits: { wall_minutes: 30, model_calls: 1, tokens: 20000, tool_calls: 30, sources: 12, usd: 0 }
---

# Assignment: Step-size Optimization for Continual Learning

Explain the meta-objective, stochastic-meta-descent derivation, parameterization, optimizer variants, and empirical regimes. Assess whether the method actually improves continual adaptation, what it costs, and how it behaves under interference and changing targets. Falsify Lucy relevance if the method needs gradients through a stable differentiable learner, dense targets, or compute/memory unavailable to Lucy’s proposed local modules.

Read `00-charter.md`, `project-direction.md`, the PDF/text, and decisive references. Write only `reviews/05-step-size-optimization.md`.

