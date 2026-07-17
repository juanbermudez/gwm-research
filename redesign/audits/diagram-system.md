# Diagram and visualization redesign system

## Design read

Reading this as a redesign of a technical research publication for a builder evaluating architecture decisions, with the LotIQ Valuation Lab's compact analytical clarity and Zef Builder's editorial notebook palette.

**Design dials:** `DESIGN_VARIANCE: 5`, `MOTION_INTENSITY: 3`, `VISUAL_DENSITY: 4`.

This is a visual overhaul on top of sound content and information architecture. Preserve the 11-paper order, paper anchors, visible explanations, citations, filtering, keyboard behavior, and the P6-P13 dependency logic. Replace the current diagram language completely.

## Executive judgment

**Confidence: high.** The diagrams look generated because every concept, regardless of its actual structure, has been translated into the same visual primitive: rounded boxes connected by arrows, with teal fill used as a generic signal for importance. That is not a color problem alone. It is a failure of visual semantics.

The redesign should make each figure function as a compact analytical instrument. A process should look like a process. A comparison should use aligned small multiples. A feedback algorithm should expose state and recurrence. An architecture should distinguish frozen from plastic parts. A roadmap should show gates and cancellation paths. The common system should live in typography, line weights, spacing, color semantics, and captions, not in forcing every idea into the same row of cards.

The right synthesis is:

- LotIQ supplies the analytical behavior: restrained axes, neutral surfaces, crisp lines, tabular numerals, compact legends, and visual priority given to the data rather than the container.
- Zef supplies the identity: paper and graphite themes, amber as the single chromatic accent, mono metadata, near-square geometry, hairline structure, and an editorial rather than SaaS tone.
- The guide supplies the epistemic grammar: observed versus inferred, incumbent versus challenger, frozen versus plastic, original objective versus discovery signal, and pass gate versus stop gate.

## Sources inspected

- Current guide: `site/oak-lucy-research-guide.html`
- Current desktop captures: `evidence/screenshots/desktop-light.png` and `evidence/screenshots/screenshot-1784147969938.png`
- Eleven local paper reviews in `reviews/`
- Final Lucy synthesis: `synthesis/lucy-oak-research-report.md`
- LotIQ reference: `apps/admin/src/app/(admin)/valuation-lab/page.tsx` and its chart panels under `components/`
- Zef reference: `/Users/juanbermudez/Desktop/zef-builder-site/DESIGN.md` and `/Users/juanbermudez/Desktop/zef-builder-site/styles/main.css`

## Current visual inventory

The page contains 12 research figures, seven inline SVG elements total, six HTML flow diagrams, one confidence meter, one comparison table, and a second roadmap ledger below the roadmap figure. One of the seven SVG elements is the search icon, so six SVGs communicate research content.

| Location | Current medium | Current encoding | Required new form |
|---|---|---|---|
| Search control | Hand-drawn inline SVG | Magnifier icon | Remove the icon or use the project's established icon family if one is bundled |
| Hero verdict | Filled meter on a background track | Unexplained 84 percent confidence | Plain evidence statement with confidence label and basis |
| Paper 1, Learning from experience | HTML flow boxes | Update agreement changes step size | Three aligned signal lanes with signed-update traces |
| Paper 2, OaK Architecture | HTML flow boxes | Two partial chains plus disclaimer | Dependency chain with explicit evidence breaks |
| Paper 3, Big World | HTML flow boxes | Static summary versus tracker | Equal-budget small-multiple comparison |
| Paper 4, SwiftTD | Inline SVG | TD loop and eligibility trace | Time-indexed prediction loop with separate credit rail |
| Paper 5, Step-size optimization | Inline SVG | Sign patterns to alpha changes | Three feature strips with update history and resulting plasticity |
| Paper 6, CCN | Inline SVG | Frozen columns and new plastic column | Column architecture with frozen hatch and a plastic sensitivity window |
| Paper 7, Reward-respecting subtasks | Inline SVG | Bonus to option to planner | Two-lane objective quarantine diagram with a hard boundary |
| Paper 8, Alberta Plan | HTML stack | Five ranges of numbered phases | Research staircase grouped by capability, with integration gates |
| Paper 9, Meta-learning representations | HTML flow boxes | Offline RLN then online PLN | Training and deployment swimlanes separated by a freeze boundary |
| Paper 10, Horde | Inline SVG | One stream fans to three demons | Broadcast bus feeding a fixed prediction bank |
| Paper 11, IDBD | HTML flow boxes | Circular update sequence | Register-level feedback loop with state cost called out |
| Lucy P6-P13 | Wide inline SVG plus phase cards | Linear phases plus two return arrows | Gated dependency route with explicit stop exits and one governed return |
| Source comparison | HTML table | Evidence and transfer matrix | Keep as a table, restyle as an analytical ledger |

## Why the current visuals read as AI slop

### 1. One primitive is doing every job

The page treats pipelines, comparisons, architecture diagrams, optimization loops, module banks, and a research roadmap as interchangeable rows of rounded rectangles. Visual form should expose structure. Here it conceals it.

### 2. Accent means “the model wanted emphasis”

Teal fill sometimes means plastic, sometimes planning, sometimes a challenger, sometimes the first stage, and sometimes no clear semantic category. Amber is used for warnings in a few SVGs, while red and blue appear elsewhere in the page. The viewer cannot learn a stable legend.

### 3. The green is too pervasive

The light theme uses `#17685a` and the dark theme uses `#76c7b1` across links, focus states, fills, borders, navigation selection, and diagrams. This produces a green cast over the entire guide. It also ignores the user's established Zef amber identity.

### 4. Card nesting weakens the diagrams

Each paper is a rounded card. Each figure inside it is another rounded card. Each node inside the figure is another rounded card. The repeated nesting spends border, radius, and fill without adding hierarchy.

### 5. Text is being placed inside shapes instead of being visualized

Several figures are paragraphs broken into boxes. They make the reader parse prose and geometry at once. Nodes frequently hold two or three conceptual clauses, while the actual relationship is only an arrow.

### 6. Two incompatible drawing systems coexist

Six figures are CSS grid flows and six are SVG research figures. Their geometry, arrows, type scaling, and responsive behavior differ. The CSS flows rotate arrow glyphs on mobile. The SVGs shrink all labels with the canvas. Neither behavior produces a deliberate mobile diagram.

### 7. Small text fails first

The SVG secondary labels use `10.5px` before responsive scaling. At narrow widths they become substantially smaller. The long roadmap is especially vulnerable because a `980px` viewBox is compressed into a much narrower column.

### 8. Epistemic boundaries are written, not encoded

The guide's strongest intellectual contribution is separating demonstrated, inferred, proposed, blocked, and rejected claims. The diagrams mostly express those distinctions as footnotes. They should be visible in line type, boundaries, and layout.

### 9. The roadmap repeats itself

The P6-P13 SVG is followed by a complete phase ledger. The SVG adds little because it is just the same phase list in smaller type with two large return arrows. The redesign should let the visual show dependency and let the ledger carry detail, without duplicating the whole sequence twice.

### 10. The confidence meter is decorative precision

The 84 percent bar has no documented calibration. It reads as a dashboard flourish and violates the guide's own demand for evidence-bounded claims. Replace it with `Confidence: high` and a short basis such as `11 primary sources reviewed; integrated architecture not demonstrated`.

## Unified diagram grammar

### Component anatomy

Every research figure should use the same four-part anatomy:

1. A sentence-case title that names the mechanism, not the asset type. Example: `How temporal-difference credit moves` rather than `Diagram · temporal-difference prediction`.
2. One short orienting sentence, 18 words maximum. This states what to look for.
3. The visual canvas.
4. One compact boundary note labeled `What this does not establish` when the limitation is essential.

Do not place the figure inside a second rounded panel. Within each paper, separate the visual from the prose with spacing and one top hairline. Use transparent canvas backgrounds by default. A faint theme surface is allowed only where it distinguishes a true region such as training versus deployment.

### Visual families

Use five visual families. This gives consistency without flattening every mechanism into the same picture.

| Family | Use | Reading direction | Examples |
|---|---|---|---|
| Process | Ordered transformation | Left to right on desktop, top to bottom on mobile | SwiftTD, reward-respecting subtasks |
| Feedback | State updated by an error signal | Clockwise loop with a clearly marked state register | IDBD, learning from experience |
| Comparison | Same input or budget, different method | Aligned small multiples sharing a scale | Big World, step-size optimization |
| Architecture | Components and allowed information flow | Left to right with vertical grouping | CCN, Horde, OML, OaK |
| Dependency | A result permits or cancels later work | Top to bottom, with explicit stop exits | Alberta Plan, Lucy P6-P13 |

### Geometry

- Base desktop canvas: a 12-column grid, usually `720 x 320`. Use `960 x 300` only for the full-width Lucy roadmap.
- Node radius: `4px` maximum. Full-width regions and buses should have no radius.
- Primary node size: at least `120 x 48px` desktop. Nodes may grow for content; do not shrink type to preserve a forced size.
- Primary stroke: `1.25px` with `vector-effect="non-scaling-stroke"` on SVG paths.
- Active or selected stroke: `2px` amber.
- Secondary relationship: `1px` dashed, `5 4` dash array.
- Boundary or quarantine rule: `2px` double line or two adjacent `1px` rules with an 3px gap.
- Arrowhead: compact `5 x 5px`. Do not use large filled triangles.
- Connector shape: straight orthogonal segments for information flow; a single rounded elbow only for feedback. No decorative curves.
- Internal padding: `12px 14px` desktop, `10px 12px` mobile.
- Gap between same-level nodes: `16px`. Gap between conceptual regions: `32px`.
- Maximum node label: two lines and roughly 32 visible characters. Move qualifications to the note below the canvas.
- No decorative grids or crosshairs. A grid is allowed only when it encodes time, quantity, or a shared comparison scale.

### Shape semantics

Do not use color as the only distinction.

| Meaning | Shape and line treatment |
|---|---|
| Observed event or measured state | Solid border, neutral surface |
| Current focal mechanism | Amber left edge or amber 2px outline, no saturated fill |
| Frozen or inherited component | Neutral 45-degree hatch, solid outer border |
| Plastic or updated component | Amber outline plus a small `updates` label |
| Proposed or unvalidated connection | Dashed connector |
| Imagined or model-generated state | Dashed outer border |
| Hard policy boundary | Double rule with direct label |
| Gate passed | Solid continuation line plus `continue` text |
| Gate failed | Terminal T-junction and `stop` label, not a red box |
| Incumbent | Neutral solid line |
| Challenger | Amber line with distinct point shape or small `challenger` label |

### Color tokens

Use one chromatic accent across all diagrams: Zef amber. Do not use green in the research diagrams.

```css
:root {
  --diagram-bg: #fdfbf4;
  --diagram-surface: #f9f5ea;
  --diagram-surface-strong: #f1ebdd;
  --diagram-ink: #221f18;
  --diagram-muted: #5e5747;
  --diagram-faint: #7b7463;
  --diagram-line: #d6cdb8;
  --diagram-line-strong: #b1a78f;
  --diagram-accent: #a26b18;
  --diagram-accent-wash: color-mix(in srgb, #a26b18 8%, transparent);
}

html[data-theme="dark"] {
  --diagram-bg: #0f1110;
  --diagram-surface: #161917;
  --diagram-surface-strong: #1c211e;
  --diagram-ink: #eef2ed;
  --diagram-muted: #aeb8b0;
  --diagram-faint: #78887e;
  --diagram-line: #37423b;
  --diagram-line-strong: #5b6a60;
  --diagram-accent: #f0b35a;
  --diagram-accent-wash: color-mix(in srgb, #f0b35a 10%, transparent);
}
```

Rules:

- Amber identifies the one mechanism currently under inspection. It never means success by itself.
- Use `--diagram-accent-wash` only for a selected region, never for every highlighted node.
- Warnings, failure, and stop conditions should use words, double rules, hatching, or terminal line shapes. Do not introduce red merely to decorate risk.
- If a figure needs multiple plotted series, keep the incumbent neutral, use amber for the challenger, and distinguish any additional series with dash pattern and point shape.
- Small light-theme amber text must be contrast-tested against the exact surface. If it misses WCAG AA, darken it for text while retaining `#a26b18` for borders and marks.

### Typography

- Diagram titles: body sans, `14px`, `600`, sentence case.
- Primary node labels: body sans, `13px`, `600`, left aligned.
- Secondary labels: body sans, `12px`, `400`, never below 12 rendered pixels.
- Variables, equations, phase codes, and numeric values: mono, `12px`, tabular numerals.
- Legends and boundary labels: mono, `11px`, `600`, sentence case or restrained uppercase only when it functions as metadata.
- No serif type inside diagrams. Reserve Newsreader for editorial headings outside the visual.
- Avoid centered text except for single symbols or values. Left alignment is more legible and closer to LotIQ's analytical panels.
- Write mathematical symbols visibly but provide a plain-language expansion in the accessible description. Example: `alpha increases` for `α ↑`.
- Remove middle-dot caption syntax and all em dash or en dash characters from visible diagram copy.

### Line and data behavior borrowed from LotIQ

The Valuation Lab charts are effective when they use horizontal gridlines only, suppress tick and axis lines, keep series strokes near `2px`, remove decorative dots, and place precise values in a mono treatment. Apply the same restraint here:

- Background structure recedes.
- The focal mechanism gets the strongest line, not the largest container.
- Labels sit adjacent to the thing they describe.
- Legends are compact and explanatory.
- Numbers use tabular alignment.
- Containers do not cast shadows.

## Responsive behavior

### Desktop, 900px and wider

- Keep the diagram in the paper's visual column or allow it to span the paper when the mechanism needs width.
- Use left-to-right processes, aligned small multiples, and horizontal buses.
- Keep titles and boundary notes outside the canvas.

### Tablet, 640px to 899px

- Reduce conceptual regions from side by side to two stacked bands.
- Preserve relation direction. Do not rotate arrow glyphs to imply a different flow.
- Move legends below the canvas.
- For OaK and Lucy, retain only the dependency spine in the first view and place evidence details directly below.

### Mobile, below 640px

- Reflow the actual DOM into reading order. Do not scale a wide SVG until labels become unreadable.
- Process diagrams become vertical ordered sequences with down connectors.
- Comparison diagrams become stacked small multiples with one shared legend.
- Architecture diagrams become source, bus, and module groups stacked vertically.
- Feedback loops become a four-step vertical cycle plus a labeled return connector at the left edge.
- The Lucy roadmap becomes a vertical dependency spine. Stop exits sit to the right of each gate. The governed return is explained below the final node rather than drawn across the entire viewport.
- If a relation cannot survive reflow, provide a horizontally scrollable canvas with a visible `aria-label`, but do not use a decorative scroll cue.
- Maintain at least 12px rendered text and 44px interaction targets for any reveal or legend control.

## Accessibility contract

Prefer hybrid diagrams: semantic HTML for labels and nodes, with SVG connectors marked `aria-hidden="true"`. This prevents text from shrinking, keeps labels searchable, and lets mobile layouts reflow naturally.

For any all-SVG figure:

- Use `<figure>` and a visible `<figcaption>`.
- Give the SVG `role="img"` and unique `aria-labelledby` IDs.
- Include both `<title>` and `<desc>`. The description must state the reading order, relationship, and conclusion, not merely repeat the title.
- Set `vector-effect="non-scaling-stroke"` on strokes.
- Do not make static nodes keyboard focusable.
- If a node reveals detail, use a real `<button>` outside or over the canvas with `aria-expanded` and a 44px target.
- Provide a compact transcript under a `<details>` element titled `Diagram transcript` when the relationship cannot be described adequately in one sentence.
- Encode status through label, shape, and line pattern in addition to color.
- Define print styles that keep hatching and dashed connections visible in grayscale.
- Test at 200 percent zoom, 400 percent zoom, light theme, dark theme, and high contrast mode.
- Equations should have a plain-language equivalent in the transcript. Do not rely on a screen reader to pronounce symbolic notation correctly.

## Per-diagram redesign plan

### 1. Learning from experience: update agreement

**Visual family:** feedback plus comparison.

Replace the three rows of prose boxes with three aligned feature lanes. Each lane has a short sequence of signed update marks, a small sensitivity trace, and the resulting step-size direction.

```text
feature A   +  +  +  +     trace stays positive     alpha increases
feature B   +  -  +  -     trace crosses zero       alpha decreases
feature C   -  -  -  -     trace stays negative     alpha increases
```

Use amber only on the current step-size change, not on every “good” lane. End with a boundary note: agreement indicates optimizer consistency, not semantic relevance or causal credit. This figure should let the reader see correlation over time, which the current box flow fails to encode.

### 2. OaK Architecture: components are distinct claims

**Visual family:** architecture dependency.

Draw one left-to-right chain:

`experience -> state features -> subtask discovery -> option policy -> option model -> planning`

Place a small evidence marker below each component. Use solid connectors only where the reviewed lineage demonstrates the relationship. Use dashed connectors for the proposed integrated chain. Insert narrow vertical “evidence break” rules between state construction, option learning, and planning. The most important visual fact is not that the components exist. It is that no end-to-end result validates all transitions together.

At mobile width, show the chain vertically with `demonstrated component` or `integration untested` beneath each segment.

### 3. Big World: equal-budget comparison

**Visual family:** aligned small multiples.

Use two equal-width panels with an identical budget bar at the top:

- `Static summary`: capacity filled once, old and current regimes mixed.
- `Continual tracker`: same capacity, older entries decay or are replaced as regimes change.

Below them, add a three-condition test strip: `chronological`, `block shuffled`, `fully shuffled`. The expected discriminating result is an interaction between method and temporal order. Do not show the continual tracker as inherently better. Amber marks the hypothesis under test, not the winner.

### 4. SwiftTD: temporal-difference credit

**Visual family:** time-indexed process with feedback rail.

Use a top timeline with `state t`, `reward at t+1`, and `state t+1`. Place the TD error equation directly below the transition. A separate lower rail represents eligibility traces carrying the error backward to prior features. A compact side register shows `per-feature alpha` and the aggregate correction cap.

The diagram should distinguish three things currently collapsed together:

1. Bootstrapped prediction target.
2. Backward credit through eligibility.
3. Adaptive step size with an overshoot bound.

Solid lines represent the observed transition. Dashed lines represent bootstrapped value. Amber marks the correction being applied now.

### 5. Step-size optimization: scale sensitivity

**Visual family:** aligned feature strips.

Keep three feature rows, but replace boxed sign strings with miniature zero-centered traces. The first and third stay mostly on one side of zero; the middle oscillates. At the right of each row, show the resulting `alpha up` or `alpha down` as a mono value and arrow.

Add one shared scale ruler across all rows. Then show a second faint ruler with a different scale to make the paper's sensitivity problem explicit. The key learning is not merely “agreement changes alpha.” It is that the meta-update's behavior depends heavily on scale and normalization.

### 6. Columnar-Constructive Networks: restricted exact credit

**Visual family:** architecture.

Draw three vertical columns on a shared input baseline. Columns 1 and 2 use neutral hatch and the label `frozen`. The new column uses an amber outline and a narrow sensitivity rail alongside it labeled `exact within this plastic subgraph`. Show feed-forward features from older columns into the new one. Show recurrence only inside each column.

Place a hard bracket around the active derivative path. Outside the bracket, label the omitted cross-column sensitivity. This makes the real tradeoff legible: exact credit is bought by freezing most of the graph.

### 7. Reward-respecting subtasks: objective quarantine

**Visual family:** two-lane process.

Use two horizontal lanes separated by a double rule:

- Upper lane, `discovery signal`: feature bonus -> option policy and termination.
- Lower lane, `parent objective`: original reward -> option model -> parent planner.

Allow one downward crossing from the learned option into the option model. Do not allow the feature bonus to cross the boundary. Label the double rule `bonus cannot rewrite parent reward`. End the lower lane with `primitive actions`, `NOOP`, and `option` as planner choices.

This should be the clearest firewall diagram in the guide. The current flow makes the separation look like an ordinary sequence.

### 8. Alberta Plan: capability staircase

**Visual family:** dependency.

Replace the five stacked rounded boxes with a staircase grouped into four capability bands:

1. `Prediction`: adaptive linear prediction, features, GVF state.
2. `Control`: policies and continuing average reward.
3. `Models`: one-step models and planning.
4. `Temporal abstraction`: options, OaK integration, amplification.

Use the paper's phase ranges as mono metadata, not as the primary labels. Each stair ends at a narrow integration gate. The final band remains dashed to indicate programmatic intent rather than an integrated result. Do not imply the research program itself demonstrates the architecture.

### 9. Meta-learning representations: train, freeze, deploy

**Visual family:** architecture swimlanes.

Use two horizontal bands:

- `Offline meta-training`: task sequences -> RLN representation -> repeated PLN online updates -> meta-gradient into RLN.
- `Deployment`: frozen RLN -> features -> small PLN head that updates online.

Separate the bands with a vertical freeze boundary. The RLN should visibly cross the boundary but change from amber outline to neutral hatch at deployment. The PLN should not cross; a new head appears on the deployment side. Add a direct note: `online head, fixed representation`.

### 10. Horde: shared stream, fixed bank

**Visual family:** broadcast architecture.

Draw the behavior stream as a horizontal bus. Attach three compact GVF modules to the bus with identical solid taps. Inside each module, show the four question fields in a two-column mini-ledger: `target policy`, `cumulant`, `horizon`, `answer weights`.

Do not show a router, selection arrow, or modules feeding each other. Add a terminal annotation beneath the bus: `all modules update from the shared stream`. A second note should state `bank does not imply composition`.

### 11. IDBD: register-level feedback

**Visual family:** feedback.

Use a four-part clockwise loop:

`prediction -> error delta -> beta meta-update -> alpha-scaled weight update`

Place the sensitivity trace `h` as a small persistent register in the center of the loop because it mediates the meta-gradient. Show the state footprint below as three aligned cells per feature: `w`, `beta`, `h`. This makes the approximately three-scalars-per-feature cost concrete without turning it into another prose box.

Use dashed connectors for ignored cross-feature meta-effects. End with `diagonal approximation: O(n)` as a mono note.

### 12. Lucy P6-P13: gated research route

**Visual family:** dependency with cancellation exits.

The desktop view should be a horizontal sequence of eight compact phase stations grouped into four bands:

- Foundation: P6-P9.
- Prediction: P10.
- Policy and planning: P11-P12.
- Governance: P13.

Each station has a downward gate exit labeled with the actual stop condition, not a generic failure icon. Example: P9 exits to `learner ineligible`. A failed gate terminates its dependent branch. It does not loop to a friendlier benchmark.

Show exactly one return path: a thin line from the governed P13 challenger back to P6 measurement, labeled `approved challenger enters observation`. Use a dashed line from P12 imagined consequences to P10 prediction, labeled `decision input only`. It must not connect to observed state.

The detailed phase ledger below can remain, but it should no longer repeat the diagram's full wording. It should carry evidence, gate criteria, and current status. On mobile, use a vertical spine with stop exits to the right and place the governed return as a sentence after P13.

## Comparison table treatment

The evidence matrix is a real data table and should remain one. It should not become a deck of 11 cards.

- Use a transparent table surface with one enclosing top rule and row separators only.
- Keep the first column sticky on wide but scrollable views.
- Use mono for disposition and earliest phase; use body sans for source and rationale.
- Use amber text or a 2px left mark only for the currently selected paper, if selection is added.
- Do not color every disposition. Write `adopt`, `baseline`, `pilot`, `defer`, or `reject` explicitly.
- Do not use progress bars or scores.
- At mobile widths, expose each row as a definition list only if horizontal comparison becomes impossible. Preserve column labels in every item.

## Motion and interaction

`MOTION_INTENSITY: 3` means no automatic diagram animation.

- Hover or focus may emphasize a path by changing opacity and stroke width over `160ms`.
- Clicking a legend item may isolate a relationship if the control is implemented as a real button.
- Do not animate arrows, pulse nodes, draw paths on scroll, or run looping particles.
- Any transition must communicate selection or state change and must be disabled under `prefers-reduced-motion: reduce`.
- The guide should remain fully understandable in a static screenshot and in print.

## Implementation architecture

For the self-contained HTML artifact, define one diagram shell and a small set of reusable primitives rather than duplicating styling in every figure:

```text
figure.research-figure
  header.figure-heading
    figcaption
    p.figure-orientation
  div.diagram-canvas[data-family]
    div.diagram-region
    div.diagram-node[data-state]
    svg.diagram-connectors[aria-hidden=true]
  p.figure-boundary
  details.diagram-transcript
```

Recommended state attributes:

```text
data-state="observed | active | frozen | plastic | proposed | imagined | gate | stop"
data-line="observed | proposed | feedback | blocked"
```

Avoid encoding semantics in ad hoc classes such as `.accent` or `.warn`. Those names describe appearance, not meaning, and caused the current inconsistency.

## Mechanical acceptance criteria

- All 12 research figures have been redesigned or deliberately replaced with a more suitable form.
- Zero research figures use the old `.flow`, `.flow-row`, `.flow-node`, `.svg-box`, `.svg-box-accent`, or `.svg-box-warn` grammar.
- Green is absent from research diagrams.
- Amber is the only chromatic accent.
- No figure is a rounded card inside a rounded paper card.
- No figure uses a generic three-box arrow chain when another visual family better fits the mechanism.
- All visible diagram text renders at 12px or larger at the smallest supported viewport.
- All figures work in both Zef light and dark themes.
- Solid, dashed, hatched, and double-rule semantics remain distinguishable in grayscale.
- Every SVG has a unique title and description, or the figure uses semantic HTML nodes with decorative connectors hidden from assistive technology.
- Every diagram has a plain-language transcript or an equivalent readable DOM order.
- P6-P13 is legible on mobile without shrinking the desktop SVG.
- The confidence meter is removed.
- The search icon is removed or comes from the project's established icon family.
- No visible diagram copy contains section-number eyebrows, middle-dot caption syntax, em dash characters, or en dash characters.
- No auto-running animation is present.
- Print output preserves the diagrams without clipped labels or low-contrast fills.

## Priority order

1. Rebuild the common tokens, figure shell, node states, connectors, and mobile rules.
2. Redesign the Lucy roadmap, reward-respecting subtasks, CCN, and OML. These gain the most from clearer boundaries.
3. Redesign SwiftTD, IDBD, and learning from experience as actual feedback mechanisms.
4. Redesign Big World and step-size optimization as comparisons rather than flows.
5. Redesign OaK, Alberta, and Horde as architecture and dependency views.
6. Remove the fake-precision confidence meter and tune the comparison ledger.
7. Verify light, dark, 1440px, 1024px, 768px, 390px, keyboard navigation, 200 percent zoom, reduced motion, and print.

The final test is simple: if all labels were hidden, the reader should still be able to distinguish a feedback loop from a comparison, a frozen architecture from a plastic one, and a gated research plan from a linear product roadmap. The current guide fails that test. This system is designed to pass it.
