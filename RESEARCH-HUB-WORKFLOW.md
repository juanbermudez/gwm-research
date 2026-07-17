# Research Hub Workflow

This workspace is the durable research layer for Lucy's continual learning, external memory, graph world model, and governed-agent work. It is separate from `/Users/juanbermudez/Desktop/lucy-01`: research may recommend an experiment, but it does not advance a Lucy phase or mutate Lucy's authoritative state.

## Artifact flow

Every new prior should produce this chain:

1. **Source snapshot**
   - HTML projects go in `sources/html/`.
   - Papers go in `sources/pdf/`.
   - Extracted or normalized text goes in `sources/text/`.
   - Add the source, retrieval date, and primary URL to `source-manifest.md`.
2. **Adversarial review**
   - Add one numbered file in `reviews/`.
   - Separate the source's claims from its evidence.
   - Identify the mechanism, assumptions, strongest result, closest alternative explanation, negative evidence, and missing test.
3. **Lucy prior**
   - Add or update a file in `priors/`.
   - State what transfers, the earliest Lucy phase where it could land, the incumbent it must beat, and the authority it does not receive.
4. **Library entry**
   - Add a searchable entry to `site/library.html`.
   - Include a plain-language example, a mechanism diagram with a text transcript, primary citation, local review, and explicit disposition.
5. **Integration experiment**
   - Add a bounded experiment to `site/integration-roadmap.html` only when the prior changes a hypothesis, control, measure, or falsifier.
   - Every experiment needs an incumbent, challenger, matched budget, decision-relevant metrics, and a permanent stop rule.
6. **Verification**
   - Regenerate source, review, and final-artifact SHA-256 files.
   - Check local links, anchors, search/filter behavior, both themes, keyboard access, mobile layout, and print behavior.

## Evidence classes

Use the strongest class the source actually earns:

- **Concept or vision:** useful for ontology and research questions, not adoption.
- **Survey or taxonomy:** useful for decomposing claims and designing ablations, not validation.
- **Synthetic mechanism result:** supports a bounded mechanism test under matched assumptions.
- **Controlled empirical result:** supports transfer only when Lucy's stream, labels, interventions, and budgets match.
- **Integrated system result:** still requires an independent Lucy-shaped reproduction before architecture adoption.

## Dispositions

- **Adopt discipline:** changes measurement, ontology, governance, or experimental design now.
- **Use as baseline:** becomes a required control.
- **Pilot later:** receives one bounded challenger arm after dependencies clear.
- **Defer:** potentially relevant but lacks an eligible target, matching assumptions, or sufficient evidence.
- **Reject claim:** a named claim fails its evidence burden. This does not imply the entire source is useless.

## Non-negotiable boundaries

- Proposal is not demonstration.
- Retrieval, prediction, decision, and authority are separate capabilities.
- Typed graph state is already useful for semantics and governance; predictive superiority remains an ablated hypothesis.
- Pending outcomes are not zeros. Permission is not negative reward.
- Simulated consequences never become observations.
- No learner, graph-growth rule, harness world model, or module may promote itself.
- A failed gate deletes dependent experiments and retains the simpler incumbent.

## Page map

- `site/index.html`: current stance and entry point.
- `site/library.html`: durable Prior Library.
- `site/integration-roadmap.html`: phase mapping, experiment register, and stop rules.
