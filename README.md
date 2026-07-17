# Graph World Model Research

An accumulating, source-grounded research library on graph world models as an approach to continual learning and effective agent steering through a harness.

The project studies a practical question:

> Can an agent remain useful over long periods by combining external memory, explicit relational state, predictive world models, and a harness that tests and governs what the agent believes before it acts?

This repository does not assume the answer is yes. It separates proposals from demonstrations, preserves negative results, and turns useful priors into experiments with strong controls and explicit stop rules.

## Research scope

The library currently covers:

- continual learning from experience;
- external memory versus factual updates in model weights;
- graph-structured state and action-conditioned relational prediction;
- harness-level world models and executable hypotheses;
- temporal-difference learning and adaptive step sizes;
- recurrent and modular prediction;
- model-based planning and reusable subtasks;
- graph rewrite systems as possible engineering tools;
- evaluation, calibration, lifecycle governance, rollback, and deletion.

## Start here

1. [Research hub](site/index.html) - entry point and current evidence boundary.
2. [Prior Library](site/library.html) - searchable guide to all fifteen sources, with diagrams, evidence limits, and dispositions.
3. [Integration Roadmap](site/integration-roadmap.html) - a staged proof program for memory, graph structure, harness world models, prediction, and governed steering.
4. [Recent-priors synthesis](synthesis/recent-priors-integration-report.md) - integrated assessment of Schema, MorphoHDL, continual factual weight updates, and the 2026 Graph World Models survey.
5. [Research workflow](RESEARCH-HUB-WORKFLOW.md) - how new sources are captured, reviewed, integrated, and verified.
6. [Source manifest](source-manifest.md) - primary URLs and local source snapshots.

## Current evidence boundary

The available research supports a cautious architecture of separable layers:

1. immutable or revisioned external evidence;
2. bounded retrieval and context construction;
3. explicit relational state;
4. an isolated predictive model;
5. a harness that verifies, plans, commits, monitors, and rolls back;
6. human-governed promotion of any learned challenger.

It does not yet establish that:

- graph structure is predictively superior to strong flat or relational-feature baselines;
- external memory solves continual learning beyond factual knowledge and context delivery;
- executable program models generalize beyond deterministic settings;
- learned graph growth is beneficial;
- online weight updates are necessary for durable agent improvement;
- a self-modifying agent can safely promote its own models or structure.

Those remain experimental questions.

## Recent additions

- **Schema Harness:** strong harness and evaluation contracts; public-set results and released traces, but no held-out system-level reproduction.
- **MorphoHDL:** useful typed graph-rewrite engineering patterns; no evidence for learned graph-world-model growth.
- **Can a Language Model Learn Facts Continually in Its Weights?:** strong evidence that sequential factual writes can lose usable access; oracle context makes external memory the incumbent but does not test a real retriever.
- **Graph World Models: Concepts, Taxonomy, and Future Directions:** useful vocabulary and ablation checklist; it is a survey, not a new model or empirical validation.

## Reviews

- [Learning from experience instead of curated datasets](reviews/01-learning-from-experience.md)
- [The OaK Architecture](reviews/02-oak-architecture.md)
- [The Big World Hypothesis](reviews/03-big-world-hypothesis.md)
- [SwiftTD](reviews/04-swifttd.md)
- [Step-size Optimization for Continual Learning](reviews/05-step-size-optimization.md)
- [Columnar-Constructive Networks](reviews/06-columnar-constructive-rtrl.md)
- [Reward-Respecting Subtasks](reviews/07-reward-respecting-subtasks.md)
- [The Alberta Plan](reviews/08-alberta-plan.md)
- [Meta-Learning Representations for Continual Learning](reviews/09-meta-learning-representations.md)
- [Horde](reviews/10-horde.md)
- [Incremental Delta-Bar-Delta](reviews/11-incremental-delta-bar-delta.md)
- [Schema Harness](reviews/12-schema-harness.md)
- [MorphoHDL](reviews/13-morpho.md)
- [Can a Language Model Learn Facts Continually in Its Weights?](reviews/14-external-memory-continual-learning.md)
- [Graph World Models](reviews/15-graph-world-model.md)

## Repository structure

```text
site/          interactive research hub
reviews/       one adversarial review per source
priors/        cross-source transferable priors
synthesis/     integrated reports
sources/       local HTML, PDF, text, code, and data snapshots
evidence/      replication notes, hashes, and verification records
assignments/   original review briefs
redesign/      design decisions and interface audit artifacts
```

## Research standard

Every source is classified by what it actually contributes: concept, taxonomy, mechanism result, controlled empirical result, or integrated system result. Each integration claim must name:

- the incumbent;
- the challenger;
- the assumptions required for transfer;
- the measurement;
- the closest alternative explanation;
- the decisive falsifier;
- the authority the source does not receive.

The repository is a research accumulation, not a claim that an integrated graph world model has already been validated.
