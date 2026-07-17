# Multipage research hub brief

## Product job

This artifact is an ongoing research operating system for Lucy, not a one-time paper report. It has three distinct jobs:

1. **Home** explains the current thesis, evidence boundary, and how to use the hub.
2. **Prior Library** stores source-grounded reviews and makes individual mechanisms legible.
3. **Integration Roadmap** converts priors into bounded, falsifiable experiments tied to Lucy's P6 through P13 sequence.

## Information architecture

| Page | File | Primary question |
|---|---|---|
| Home | `site/index.html` | What do we currently believe, and where should I go next? |
| Prior Library | `site/library.html` | What does each source actually show, fail to show, and earn for the research program? |
| Integration Roadmap | `site/integration-roadmap.html` | Which hypothesis should we test, against what control, and what result stops the branch? |

The library uses a neutral public path that matches the broader Graph World Model Research framing.

## Visual direction

- LotIQ-clean information density with the paper, graphite, and amber palette used by the Zef site.
- Sans and mono typography, strong spacing, thin rules, restrained radius, no gradients.
- One warm accent. Red and blue are reserved for semantic evidence states.
- Diagrams use lines, nodes, labels, and explicit legends, not decorative illustration.
- Light and dark themes must both work.
- Motion dial: 3/10. Density dial: 4/10. Visual variance dial: 5/10.

## Interaction model

- Persistent three-page navigation on every page.
- Theme preference stored locally.
- The library retains search, evidence filters, keyboard navigation, expandable technical depth, print support, and direct review links.
- The roadmap is organized by decision gates, not by paper chronology.
- Every proposed integration includes an incumbent, challenger, measurement, and stop rule.

## Evidence boundary

- A source may justify an experiment without justifying an architecture.
- Survey taxonomies organize tests but do not validate Lucy's graph claim.
- A failure mode for weight-based fact acquisition supports an external-memory-first research direction, but does not by itself compare production memory systems.
- Framework and language projects are priors only where their artifacts establish concrete mechanisms.
