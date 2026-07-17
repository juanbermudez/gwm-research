# Verification Record

**Date:** 2026-07-17
**Artifact:** Graph World Model Research multipage hub

## Research packet

- Fifteen source-specific reviews are present.
- Four new primary-source reviews are integrated:
  - Schema Harness;
  - MorphoHDL;
  - Can a Language Model Learn Facts Continually in Its Weights?;
  - Graph World Models: Concepts, Taxonomy, and Future Directions.
- New combined prior files are present:
  - `priors/schema-morpho-priors.md`;
  - `priors/external-memory-gwm-priors.md`.
- The broader integrated report is present at `synthesis/recent-priors-integration-report.md`.
- The source manifest contains fifteen primary-source rows.
- All four public pages passed local target and anchor checks.

## Source and artifact verification

### Schema Harness

- Official retained trace release audited at the revision recorded in `evidence/schema-morpho-source-notes.md`.
- Official scorer reproduced:
  - 95.35% for the Sol pairing;
  - 98.98% for the Claude/Fable pairing;
  - 49 of 50 retained trajectories ending in wins;
  - 365 of 366 total levels.
- This verifies released score arithmetic and trace/manifest consistency only.
- It does not verify environment observations, held-out performance, component causality, or the unreleased reusable harness.

### MorphoHDL

- Official repository snapshot recorded in `evidence/schema-morpho-source-notes.md`.
- Python reference tests passed.
- All eleven JavaScript compiler test groups passed.
- These checks verify the compiler prototype examples, not learned graph growth or world-model performance.

### Continual factual weight writes

- PDF validated at 33 pages.
- Primary source links returned HTTP 200 during the review.
- The paper's claimed GitHub repository returned 404.
- The claimed Hugging Face dataset returned 401.
- No model experiment was independently reproduced.

### Graph World Models survey

- PDF validated at 8 pages.
- Primary source links returned HTTP 200 during the review.
- The source is a survey and taxonomy with no new algorithm or experiment to reproduce.

## Interface integrity

- Pages:
  - `site/index.html`;
  - `site/library.html`;
  - `site/integration-roadmap.html`;
  - legacy redirect at `site/oak-lucy-research-guide.html`.
- Fifteen paper records detected.
- No duplicate IDs detected on public pages.
- No missing local page or artifact targets detected.
- The legacy library URL preserves its hash and redirects to `site/library.html`.
- Search for `Schema` returns exactly `paper-12` and reports `Showing 1 of 15 sources`.
- The `Defer / reject` filter returns exactly `paper-09` and `paper-13`.
- Both light and dark themes remain available.

## Browser verification

Verified in Chrome through `agent-browser` against local files.

### Desktop at 1440 x 1000

- Home, Prior Library, and Integration Roadmap render in the paper, graphite, and amber system.
- The Home page presents the broad GWM research framing without a project-specific product claim.
- The library contains all fifteen papers and exposes Home and Roadmap navigation.
- The roadmap exposes seven research stages and five falsifiable experiment contracts.
- Search and evidence filters update the visible cards and count correctly.
- The old library URL redirects to `library.html#comparison` while preserving the anchor.

### Mobile at 390 x 844

- Home has no horizontal overflow: `scrollWidth` equals `clientWidth`.
- Prior Library has no horizontal overflow: `scrollWidth` equals `clientWidth`.
- Navigation remains readable.
- Home ledgers, the five-gate flow, source rows, and page choices collapse cleanly.
- Library sidebar navigation becomes a compact top navigation.

## Visual evidence

- `evidence/screenshots/2026-07-17/home-desktop.png`
- `evidence/screenshots/2026-07-17/home-mobile.png`
- `evidence/screenshots/2026-07-17/library-mobile.png`
- `evidence/screenshots/2026-07-17/roadmap-desktop.png`

## Result

**PASS.** The research packet, source boundaries, multipage information architecture, search/filter behavior, navigation, responsive layout, and legacy redirect are intact. The public framing is Graph World Model Research, with no claim that an integrated continual-learning world model has been validated.
