# LotIQ Prediction Playground reference audit

**Design read:** a compact analyst workbench for high consequence financial reasoning, with a neutral product UI, dense but legible controls, and visual emphasis reserved for active state and data.

**Confidence:** High on the local Valuation Lab implementation and LotIQ tokens. Moderate on whether it is the exact visual artifact the user means.

## What is actually in the repository

The exact titled artifact, **"LotIQ Prediction Playground," is not stored as a local HTML or application file** in the checked repository or its hidden worktrees. The only exact title occurrence is the valuation research handoff:

- `.claude/worktrees/valuation-eval-harness/docs/research/valuation-prediction/HANDOFF.md:123-125`

That handoff explicitly describes both the Prediction Playground and the Pricing Strategy reference as **Claude.ai interactive artifacts**, and says the playground still needed a restyle. That is important: do not claim pixel fidelity to a source artifact that is not present locally.

The nearest canonical local implementation is the live, read-only **Valuation Lab**. It contains the same playground subject matter and interaction model:

- `apps/admin/src/app/(admin)/valuation-lab/page.tsx`
- `apps/admin/src/app/(admin)/valuation-lab/components/value-over-time-panel.tsx`
- `apps/admin/src/app/(admin)/valuation-lab/components/depreciation-curves-panel.tsx`
- `apps/admin/src/app/(admin)/valuation-lab/components/check-estimator-panel.tsx`
- `apps/admin/src/app/(admin)/valuation-lab/components/bid-range-panel.tsx`
- `apps/admin/src/app/(admin)/valuation-lab/components/scenario-builder-panel.tsx`
- `apps/admin/src/app/(admin)/valuation-lab/components/searchable-select.tsx`
- `apps/admin/src/app/(admin)/valuation-lab/components/panel-states.tsx`

Secondary standalone references exist at:

- `.resources/data/exports/BANK_CHECK_PREDICTION_PROPOSAL.html`
- `.resources/data/exports/PREDICTIVE_ENGINE_V3_PROPOSAL.html`

Those standalone proposals use the same data language, but they also contain the card, chip, eyebrow, gradient, and shadow habits the OAK redesign should avoid. Treat them as content and interaction references, not as the target aesthetic.

## The transferable LotIQ system

### 1. Information architecture

The Valuation Lab opens with a direct page title and one factual provenance line, then immediately exposes the workbench. There is no marketing hero. The page is a `gap-6` vertical stack with:

1. one compact header,
2. a responsive 2 by 2 analytical grid,
3. one full-width scenario surface.

The exact structure is documented and implemented in `page.tsx:15-30` and `page.tsx:36-60`. The panel order is intentional:

- observe historical behavior,
- compare model behavior,
- manipulate an estimate,
- see the decision range,
- explore a richer scenario.

**Transfer to the OAK guide:** make the guide feel like an analytical instrument, not a magazine. Start with a concise thesis and a visible control surface. Let the paper reader and diagrams occupy the main canvas. Use the project comparison as the full-width synthesis layer.

### 2. Layout and spacing

The dominant spacing increments are:

- `gap-6` between primary page regions and major panels: 24 px,
- card header and content padding `p-6`: 24 px,
- `space-y-4` inside working panels: 16 px,
- `gap-3` in form and metric grids: 12 px,
- `gap-2` for compact control clusters: 8 px,
- `space-y-1` between labels and fields: 4 px.

Charts are fixed to a compact 260 px working height. Controls wrap rather than compress illegibly. The outer grid stays one column until `xl`, when it becomes two columns.

**Transfer to the OAK guide:** use a 4, 8, 12, 16, 24, 32 spacing ladder. Keep the reading column around 70 characters, but give diagrams the full canvas width. Use 24 px vertical rhythm between large regions and 12 to 16 px within one concept. Avoid the current guide's repeated large card gaps.

### 3. Typography

LotIQ uses a plain sans stack: `Arial, Helvetica, sans-serif` (`apps/admin/src/app/globals.css:126-129`). The hierarchy is compact:

- page title: `text-3xl`, bold, tight tracking,
- panel title: semibold with tight tracking,
- descriptions and secondary copy: `text-sm` and muted,
- labels and chart text: `text-xs`,
- identifiers, formulas, scenario details, and numeric output: monospace with tabular numerals,
- primary computed values: `text-lg` or `text-2xl`, semibold or bold.

The strongest move is not the exact font. It is the division of labor: sans for explanation, mono/tabular for evidence and computation.

**Transfer to the OAK guide:** use the Zef brand font selection, but preserve this division of labor. Paper titles and explanations should use one clean sans. Dates, citations, model symbols, evidence labels, and numeric comparisons should use mono. Remove the current guide's editorial serif display treatment.

### 4. Color behavior

The admin app is neutral first and token driven. Exact light tokens in `apps/admin/src/app/globals.css:8-43`:

- background and cards: white,
- foreground: very dark cool navy, `hsl(222.2 84% 4.9%)`,
- muted surface: cool slate, `hsl(210 40% 96.1%)`,
- muted text: `hsl(215.4 16.3% 46.9%)`,
- border: `hsl(214.3 31.8% 91.4%)`,
- primary: indigo, `hsl(239 84% 67%)`.

Dark mode becomes nearly monochrome at 7, 10, 15, and 20 percent lightness. The primary stays constant while chart colors switch to a dark-theme set (`globals.css:45-70`). This provides strong theme continuity.

Status colors are used semantically, not decoratively: green for favorable, amber for conditional, red for unfavorable. The scenario and bid-range panels use faint 10 percent fills and 30 percent borders. Those colors should never become the global page accent.

**Transfer to the OAK guide:** source the actual accent from Zef, not LotIQ indigo, but copy LotIQ's neutral-first behavior. The accent should mark active navigation, focus, one critical comparison, and diagram emphasis. Paper categories should not each become a colored badge. Reserve green, amber, and red for explicit applicability or risk states only.

### 5. Radius, borders, and elevation

The base radius is `0.6rem`, about 9.6 px (`globals.css:33`). Derived control radii are roughly 5.6 to 9.6 px. Cards use `rounded-xl`, a one-pixel border, and `shadow-sm` (`components/ui/card.tsx:4-16`). Inputs and buttons use `rounded-md` and compact heights of 32 to 40 px.

This is a restrained soft system, but the Valuation Lab nests many bordered rounded rectangles inside bordered rounded cards. That works for an internal dashboard, not for a long research publication.

**Transfer to the OAK guide:** keep one radius rule. Recommended: 6 px for controls, 8 px for the few true containers, and 0 px for diagrams and document sections. Use hairline dividers and whitespace for most grouping. No drop shadows on the research canvas. A selected paper may use one inset border or accent rule, not elevation.

### 6. Controls and interaction patterns

The most useful patterns are:

- compact 32 px select and input controls,
- searchable comboboxes with explicit empty and custom-entry behavior,
- filters live in the chart or panel header where their effect is visible,
- results update immediately as inputs change,
- dependent panels share one small result contract,
- controls disable when prerequisite context is absent,
- every chart has a tooltip and legend,
- numeric results use tabular numerals,
- loading, empty, and error states match the final chart footprint,
- empty states say what the user must do next,
- reduced motion is supported by the surrounding design system.

The `CheckEstimatorPanel` to `BidRangePanel` relationship is especially relevant: one manipulation updates a downstream conclusion without adding a second navigation step (`page.tsx:32-59`).

**Transfer to the OAK guide:** selecting a paper should update the summary, diagram, implications, and citations in place. Filters should never take the reader to a new page. Search, paper families, and applicability should be compact controls in a single toolbar. Preserve keyboard search and explicit empty results. Diagram legends should be adjacent and use plain labels.

### 7. Data visualization language

LotIQ charts are quiet and utilitarian:

- no enclosing decoration beyond the panel,
- 260 px working height,
- horizontal gridlines only,
- axes without visible tick lines or axis lines,
- two-pixel primary strokes,
- no point markers on continuous lines,
- muted volume bars at 30 percent opacity,
- direct tooltip formatting with label left and tabular value right,
- legends map human labels to semantic token colors,
- accessible chart layers are enabled.

**Transfer to the OAK guide:** diagrams should use the same economy. One strong stroke for the causal path, hairline neutral context, no gradient fills, no decorative glow, no rounded-node soup. Each figure should answer one question and expose a plain-language caption plus a deeper technical note.

## What not to copy

The reference implementation also contains several patterns that would recreate the problem the user identified:

- repeated `Card` wrappers for every analytical region,
- many nested rounded metric boxes,
- traffic-light cards used as repeated visual punctuation,
- uppercase tracking labels inside most result blocks,
- badges for provenance, panel identity, segments, and status,
- large amounts of faint tinted background,
- the standalone proposal's repeated hero eyebrow, chips, stat cards, take-away cards, panels, tags, gradients, and shadows.

These are acceptable in a dense internal tool when they encode state. They become visual noise in an eleven-paper guide. The OAK redesign should take LotIQ's **compact workbench hierarchy, sans plus mono typography, immediate state propagation, quiet charts, and token discipline**, while discarding its dashboard card density.

## Concrete redesign recipe for the OAK guide

1. Use a narrow left index and a broad single research canvas, not a field of paper cards.
2. Replace the hero with a compact document masthead: title, one-sentence verdict, corpus count, and last review date.
3. Put search and filters on one 40 px toolbar row. Use square or 6 px controls with one-pixel borders.
4. Show one selected paper at a time in the main reader. Use a divided index for the rest.
5. Structure the selected paper as: thesis, mechanism diagram, evidence, limitations, Lucy prior, citations.
6. Use typography and rules before containers. Only the diagram canvas and active comparison need a visible box.
7. Use one Zef-derived accent consistently. Do not reuse the current guide's green as a page identity.
8. Give numbers, symbols, dates, and evidence grades mono/tabular styling.
9. Keep each diagram quiet: neutral grid, one accent path, one state color only when meaning requires it.
10. Preserve fast state changes, keyboard search, empty states, theme continuity, responsive collapse, and reduced-motion behavior.

## Uncertainty that must remain explicit

I could not inspect the exact Claude.ai Prediction Playground artifact from the filesystem. Repository evidence says it lives outside the repository and was still awaiting a restyle. Therefore:

- **High confidence:** the interaction model, data hierarchy, spacing scale, control density, typography behavior, tokens, and chart treatment above are canonical LotIQ patterns.
- **Moderate confidence:** these patterns match the exact external artifact's visual composition.
- **Low confidence:** any claim about the external artifact's precise palette, sidebar width, or unique decorative details.

If the exact artifact is later exported or attached, the final visual comparison should be repeated against that source. Until then, the live Valuation Lab is the defensible local reference.
