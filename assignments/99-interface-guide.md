---
assignment_version: 1
goal_id: oak-priors-for-lucy
generation: 0
role: implementation
owner: interface-guide
exclusive_path: site/oak-lucy-research-guide.html
prerequisites:
  - project-direction.md
  - source-manifest.md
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
  - synthesis/lucy-oak-research-report.md
budget_limits: { wall_minutes: 60, model_calls: 1, tokens: 30000, tool_calls: 40, sources: 0, usd: 0 }
---

# Assignment: Interactive OaK × Lucy research guide

Use the `interface-design` skill. Read its `SKILL.md` and the relevant visual-craft, interaction-design, motion-and-behavior, and working-with-ai references before writing. Create one self-contained, offline-capable HTML file at `site/oak-lucy-research-guide.html`. Write no other file.

Audience: an intelligent reader without reinforcement-learning training. Use plain language first, with optional technical depth.

Required experience:

- Overview with honest final verdict and confidence.
- Search/filter/navigation across all 11 sources.
- One rich section per source: question, core idea, mechanism diagram, practical example, evidence, limitations, Lucy relevance, adoption verdict, and direct primary-source link.
- Accessible inline SVG/CSS diagrams for TD prediction, adaptive step sizes, columnar recurrence, reward-respecting subtasks, Horde/GVFs, and Lucy’s phased decision loop.
- Comparison matrix and dependency-aware P6-P13 roadmap.
- Recommendations and “what would change our mind” guide.
- Citations that open the primary source and local review paths where browser-safe.
- Light/dark theme, responsive layout, keyboard operation, visible focus, reduced-motion support, and print styling.
- No external runtime, CDN, framework, font, or network dependency; no decorative gradients; no fabricated results.

Use progressive disclosure so the default view is approachable and technical detail is available. Motion must explain state changes, not decorate them.

