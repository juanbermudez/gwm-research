---
assignment_version: 1
goal_id: oak-priors-for-lucy
generation: 0
role: thread
owner: paper-04
exclusive_path: reviews/04-swifttd.md
source_path: sources/pdf/04-swifttd.pdf
text_path: sources/text/04-swifttd.txt
source_url: https://rlj.cs.umass.edu/2024/papers/RLJ_RLC_2024_111.pdf
budget_limits: { wall_minutes: 30, model_calls: 1, tokens: 20000, tool_calls: 30, sources: 12, usd: 0 }
---

# Assignment: SwiftTD

Derive SwiftTD’s update rule and the motivation for its step-size/normalization behavior. Compare it with TD, normalized LMS-style updates, and other adaptive step-size methods. Audit theorems, computational complexity, experiments, sensitivity, and failure modes. Falsify Lucy relevance if its assumptions or benefits do not survive sparse delayed outcomes, nonstationarity, function approximation, off-policy data, or multiple heterogeneous prediction heads.

Read `00-charter.md`, `project-direction.md`, the PDF/text, and decisive references. Write only `reviews/04-swifttd.md`.

