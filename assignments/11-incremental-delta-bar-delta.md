---
assignment_version: 1
goal_id: oak-priors-for-lucy
generation: 0
role: thread
owner: paper-11
exclusive_path: reviews/11-incremental-delta-bar-delta.md
source_path: sources/pdf/11-incremental-delta-bar-delta.pdf
text_path: sources/text/11-incremental-delta-bar-delta.txt
source_url: http://www.incompleteideas.net/papers/sutton-92a.pdf
budget_limits: { wall_minutes: 30, model_calls: 1, tokens: 20000, tool_calls: 30, sources: 12, usd: 0 }
---

# Assignment: Incremental Delta-Bar-Delta

Derive the IDBD algorithm, per-feature log step sizes, meta-gradient trace, stability rationale, and empirical evidence. Compare with Delta-Bar-Delta, LMS/NLMS, Autostep, Adam/RMSProp, and modern online meta-gradient methods. Audit conditioning, feature scaling, nonstationarity, and computational cost. Falsify Lucy relevance if IDBD does not extend safely to nonlinear, bootstrapped, off-policy, sparse-event prediction.

Read `00-charter.md`, `project-direction.md`, the PDF/text, and decisive references. Write only `reviews/11-incremental-delta-bar-delta.md`.

