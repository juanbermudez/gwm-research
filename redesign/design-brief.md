# OAK x Lucy guide redesign brief

## Design read

An interactive research workbench for a technical founder. It should combine LotIQ's compact analytical product language with Zef's authored field-note palette and evidence grammar.

This is a visual overhaul with content, information architecture, anchors, citations, accessibility, and reader interactions preserved.

## Dials

- Design variance: 5
- Motion intensity: 3
- Visual density: 4

## System

Native HTML, CSS, and JavaScript. No external framework or dependency. Light and dark themes use semantic CSS tokens. Motion is limited to focus, hover, and state changes and is removed under reduced motion.

## Visual contracts

- Warm paper `#fdfbf4` and ink `#221f18` in light mode.
- Neutral graphite `#11110f` and ink `#f0eee8` in dark mode. Avoid amplifying Zef's faint green cast.
- Amber is the sole recurring accent: `#955f14` for small light-theme text, `#a26b18` for marks, and `#f0b35a` in dark mode.
- Sans for all titles, body copy, and controls. Mono only for year, evidence class, paper index, phase code, formulas, and measured metadata.
- Hairlines and whitespace do most grouping. No drop shadows. Controls use 4px radius. True document surfaces and diagrams use 0-2px radius.
- No green interface chrome. No decorative status dots. No progress or confidence bars. No section-number eyebrows. No repeated rounded paper cards.
- Paper records form a divided research ledger. Each selected record still exposes mechanism, evidence, Lucy relevance, technical depth, and citations.
- Diagram semantics are stable: neutral solid for observed/incumbent, amber edge for the focal mechanism, dashed for proposed or imagined, hatch for frozen, double line for a hard policy or objective boundary, explicit `stop` text for failed gates.
- All visible em dashes and en dashes are replaced with punctuation or regular hyphens.

## Layout

- Wide desktop: 248px sticky index and a broad analytical canvas capped near 1180px.
- Hero: compact asymmetric document masthead, max two-line title, one short thesis, verdict block below the fold boundary only when viewport height requires it.
- Controls: one compact sticky command row.
- Paper: sharp full-width ledger record; title and metadata above, prose and diagram split at wide widths, strict single-column below 840px.
- Major comparison and roadmap break wider than the reading column.
- Mobile: top document header, horizontal primary index, hidden paper index, one-column research records, diagrams reflow or remain legibly scrollable.

## Interactions preserved

- Search and `/` shortcut.
- Evidence disposition filters.
- Expand and collapse technical depth.
- `j` and `k` source navigation.
- Active navigation tracking.
- Manual theme toggle with system default and local persistence.
- Empty results, print expansion, reduced motion, focus visibility, and source anchors.

## Reference boundary

The exact external Prediction Playground could not be inspected locally. LotIQ transfer is grounded in the repository's Valuation Lab and standalone research artifacts. Zef transfer is grounded in `DESIGN.md`, live theme tokens, and current article/index components.
