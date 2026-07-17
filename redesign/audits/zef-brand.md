# Zef brand-system audit for the OAK × Lucy research guide

**Audit posture:** source-derived, read-only. The Zef repository was not modified.

**Overall confidence:** high. The recommendations below come from the repository's explicit design-system contract and live CSS/component implementation. The only low-confidence input is `public/preview.png`, which is a stale starter image and should not be treated as a current visual reference.

## Executive direction

The Zef system is not green-led. Its identity is built from warm paper or graphite, quiet ink, hairline structure, serif editorial headings, monospace evidence labels, and a narrowly used amber signal. Green exists as `--jade`, but it is a secondary semantic color. Making every active state, line, badge, node, and diagram green is a direct inversion of the source system.

For the OAK guide, use Zef's warm paper and graphite families as the environmental color, amber as the only recurring interactive accent, and jade only when a diagram literally means “validated,” “learning,” or “positive state.” Most hierarchy should be typographic or structural, not chromatic.

The strongest transferable characteristics are:

- one disciplined reading column with wider diagram breakouts;
- near-square controls and panels, usually 2px radius;
- no card shadows and no floating-card page composition;
- body copy in a neutral sans, editorial headings in a restrained serif, evidence metadata in compact mono;
- thin rules, dashed section cuts, and low-fill artifact surfaces;
- amber for selected, linked, or inspected states, never as a page wash;
- motion that communicates focus or state and disappears under reduced motion;
- copy that distinguishes proposal, evidence, and current capability.

## Source hierarchy

1. `AGENTS.md:1-55` is the repository-level operating contract. It requires `DESIGN.md` before UI work and defines the site as square-cornered, shadowless, grid-aligned, mono-heavy, artifact-led, and token-driven. It expressly rejects generic purple gradients, oversized rounded cards, marketing hero cards, decorative blobs, and fake product authority.
2. `DESIGN.md:1-222` is the declared source of truth. It defines the Hex-inspired editorial-software grammar, the palette intent, typography, layout, component behavior, motion posture, and writing voice.
3. `styles/main.css:15-218` is the live light/dark token implementation. `styles/main.css:242-548` sets base typography, motion, texture, header, link, focus, and theme-toggle behavior. `styles/main.css:987-1422` defines article rhythm, tables, citations, links, diagrams, and footnotes.
4. `app/layout.tsx:14-35` binds Inter, Newsreader, and JetBrains Mono to the three typography roles. `app/layout.tsx:43-50` enforces the centered 720px reading shell.
5. `components/site-header/index.tsx:5-20`, `components/theme-toggle/index.tsx:9-31`, `components/posts/index.tsx:25-103`, and `components/screens/posts/index.tsx:149-201` show how the tokens become a minimal header, ledger-like index, article header, citations, and simple controls.

## Exact palette

### Light mode: warm paper

Source: `styles/main.css:15-132`.

| Role | Token | Hex | Use in the guide |
|---|---|---:|---|
| Page | `--gray-1`, `--bg` | `#fdfbf4` | The default canvas. Warm, not white. |
| Quiet surface | `--gray-2` | `#f9f5ea` | Search strip, diagram field, selected paper detail wash. |
| Raised/strong surface | `--gray-3` | `#f1ebdd` | Table heads or explicit comparison bands only. |
| Primary divider | `--gray-4`, `--border` | `#e8e1d0` | Hairlines and section boundaries. |
| Secondary divider | `--gray-6` | `#d6cdb8` | Stronger rules and diagram axes. |
| Muted text | `--gray-10` | `#7b7463` | Dates, paper venue, minor metadata. |
| Readable secondary text | `--gray-11` | `#5e5747` | Body copy and long captions. |
| Primary ink | `--gray-12`, `--fg` | `#221f18` | Titles, values, conclusions. |
| Zef accent | `--rose-quartz` | `#a26b18` | Rules, large labels, icon state, selection wash. |
| Secondary semantic green | `--jade` | `#1e7a60` | Exceptional positive/validated state only. |
| Secondary gold | `--citrine` | `#a98423` | Distinguish a second evidence channel, sparingly. |
| Violet family | `--amethyst` / `--violet-topaz` / `--minsk` | `#9e86d9` / `#6f5bb8` / `#4b3b86` | Optional categorical encoding in data graphics, not interface chrome. |

The light ink-to-paper contrast is 15.88:1; secondary text `#5e5747` is 6.92:1. The exact Zef amber `#a26b18` is 4.36:1 against `#fdfbf4`, just below the 4.5:1 WCAG AA threshold for normal text. Keep it for non-text signal and large type, or introduce a guide-only `--accent-text: #955f14` at 5.17:1 for small linked text. This is an accessibility refinement, not a change in palette family.

### Dark mode: graphite with a faint green cast

Source: `styles/main.css:135-218`.

| Role | Token | Hex | Use in the guide |
|---|---|---:|---|
| Page | `--gray-1`, `--bg` | `#0f1110` | Default dark canvas. |
| Quiet surface | `--gray-2` | `#161917` | Paper detail and diagram fields. |
| Strong surface | `--gray-3` | `#1c211e` | Selected row or comparison band. |
| Primary divider | `--gray-4` | `#262d29` | Hairline structure. |
| Strong divider | `--gray-6` | `#37423b` | Table grid, diagram axes. |
| Muted text | `--gray-10` | `#78887e` | Low-priority metadata. |
| Secondary text | `--gray-11` | `#aeb8b0` | Body/caption text. |
| Primary ink | `--gray-12` | `#eef2ed` | Titles, conclusions, numeric values. |
| Zef accent | `--rose-quartz` | `#f0b35a` | Selection, focus, active evidence, links. |
| Secondary semantic green | `--jade` | `#78c6a3` | Verified/positive semantics only. |
| Secondary gold | `--citrine` | `#e7bd66` | Optional second data series. |

The dark ramp is technically green-cast, but it reads as graphite because chroma stays very low. Do not amplify that cast with green borders, badges, highlights, or SVG fills. The amber-to-dark contrast is 10.20:1; primary ink is 16.75:1; secondary body text is 9.28:1.

### Existing derived surfaces

Source: `styles/main.css:85-129` and `styles/main.css:173-217`.

Zef does not use flat brand-colored panels. It derives low-chroma surfaces through `color-mix`:

- `--zef-surface-panel`: gray surface with only 4% amber;
- `--zef-surface-panel-strong`: stronger gray surface with only 5% amber;
- `--zef-surface-border`: border gray with 16% amber;
- `--zef-code-surface`: nearly pure gray surface;
- `--zef-diagram-bg`: nearly pure paper/graphite;
- `--zef-diagram-line`: gray line with only 6% amber;
- `--zef-diagram-accent`: amber mixed with foreground for legibility.

That ratio is the useful lesson: the accent modulates neutral structure; it does not become the structure.

## Typography

Sources: `DESIGN.md:67-81`, `app/layout.tsx:14-35`, `styles/main.css:242-306`, `styles/main.css:394-400`, and `styles/main.css:987-1029`.

| Role | Face | Live behavior | Guide translation |
|---|---|---|---|
| Display/editorial | Newsreader | Weight 500; restrained; 38px page heading; 44px article H1; tight leading | Research title and major finding headings only. Avoid a huge magazine hero. |
| Body/UI | Inter | 16px/26px base; 17px/1.72 article copy | Explanations, controls, summaries, recommendations. |
| Evidence/metadata | JetBrains Mono | Usually 10–12px, uppercase, 0.06–0.10em tracking | Dates, methods, paper IDs, confidence, implementation status, key commands. |

Use the serif to mark ideas, not every label. The guide should look like a product tool because most operational UI stays in Inter and mono. One italic amber phrase in a major heading is allowed by `DESIGN.md`, but it is not mandatory and should not recur section by section.

Recommended guide scale:

- title: `clamp(2.25rem, 4.2vw, 4.25rem)`, Newsreader 500, 0.98–1.04 line-height;
- section heading: 28–34px, Newsreader 500;
- paper title in index: 16–18px, Inter 500 or Newsreader 500 only when expanded;
- body: 16–17px, Inter 400, 1.6–1.72 line-height;
- meta: 10–11px, JetBrains Mono 500, 0.06–0.08em tracking;
- diagram labels: 11px mono for categories, 13–14px Inter for explanations.

## Border, radius, and shadow rules

Sources: `AGENTS.md:11-18`, `DESIGN.md:21-39`, `DESIGN.md:120-139`, `styles/main.css:575-705`, `styles/main.css:1063-1102`, `styles/main.css:1127-1150`, and `styles/main.css:1544-1559`.

- Default border: 1px hairline using `--border` or `--zef-surface-border`.
- Typical component radius: 2px. Live examples include menu triggers, menus, buttons, code blocks, figures, citations, and diagrams.
- Token radii exist at 4/8/12px (`styles/main.css:130-132`), but the editorial implementation overwhelmingly uses 2px for content surfaces. Do not blindly apply the generic radius tokens.
- Default shadow: none. Depth comes from tone and borders.
- Popovers may use a low, tight ambient shadow because they need layer separation. Do not transfer this exception to paper rows or diagram cards.
- Section boundaries: dashed rule where the content shifts from argument to references or another major phase (`styles/main.css:1354-1360`).

For the guide, replace rounded paper cards with ledger rows separated by horizontal rules. Expanded paper content can be a contiguous detail field with a single 1px boundary, not another floating card.

## Grid, width, and spacing

Sources: `DESIGN.md:83-105`, `app/layout.tsx:43-50`, `styles/main.css:60-66`, `styles/main.css:407-416`, `styles/main.css:707-773`, and `styles/main.css:987-1000`.

- Declared system: 12 columns, 1064px maximum content width, 20px gutter.
- Current live reading shell: 720px maximum, with width `calc(100% - 48px)` on desktop and `calc(100% - 32px)` under 640px.
- Wide artifacts: 864px maximum and never closer than 24px to the viewport edge.
- Header and article share the 720px line, producing strong vertical alignment.
- Major section separation: 40–64px.
- Article H2 separation: 56px; H3: 36px; paragraph/figure rhythm: 24px.
- Ledger rows: 12px vertical padding, thin separators, title/description/date aligned without cards.

The OAK guide has more navigational complexity than a post, so use a wider shell without abandoning the reading line:

- outer shell: 1180–1240px;
- rail: 220–248px, sticky, separated by one vertical rule;
- main reading line: 680–760px;
- diagrams/comparison matrices: break out to 880–960px;
- mobile: one column, 16px side gutter, horizontal paper-index scroller or native details list.

This preserves the product-tool posture of the LotIQ reference while retaining Zef's measured article widths.

## Motion and state

Sources: `AGENTS.md:26-43`, `styles/main.css:57-66`, `styles/main.css:273-282`, `styles/main.css:324-376`, `styles/main.css:480-535`, and `styles/main.css:795-844`.

- Easing: `cubic-bezier(0.16, 1, 0.3, 1)`.
- Canonical soft duration in code: 520ms; list hover: 680ms; compact overlays and media controls: 150–180ms.
- Repository guidance says user-initiated motion should usually finish under 300ms even though some current live tokens are slower. For this dense guide, follow the guidance, not the slowest implementation.
- Useful movement is 1–3px translation, underline reveal, color/opacity transition, or height expansion tied to user state.
- Do not animate decorative backgrounds or run stagger on every paper row.
- Respect `prefers-reduced-motion`; make every state legible without transition.

Recommended guide motion:

- hover/focus: 140–180ms;
- filter/search result transition: 180–220ms;
- paper detail open/close: 220–260ms, opacity plus 4px translation at most;
- nav underline/progress: 180ms;
- diagram step reveal only on explicit user action, never autoplay;
- reduced motion: transitions set to 1ms or removed.

## Tone and evidence posture

Sources: `AGENTS.md:19-26`, `DESIGN.md:181-202`, `app/page-content/home.md:1-5`, and `components/screens/posts/index.tsx:149-201`.

Zef's writing system is unusually relevant to this research guide:

- concrete and technical;
- curious before authoritative;
- claim size must match evidence;
- sources belong next to the claim they support;
- distinguish a proposal from an implemented capability;
- expose dates, reading time, tags, and source notes as operational metadata;
- avoid lab-brand theatricality, hype, and vague “future of AI” claims.

The guide should label conclusions as `supported`, `plausible`, `untested`, `contradicted`, or `not applicable`, with a source and rationale. That is more faithful to Zef than rows of colorful “insight” badges.

## Proposed OAK guide token mapping

This mapping stays visibly Zef while removing green dominance. Values marked “derived” intentionally use `color-mix` so the theme remains coherent.

```css
:root {
  color-scheme: light;

  --guide-bg: #fdfbf4;
  --guide-surface: #f9f5ea;
  --guide-surface-strong: #f1ebdd;
  --guide-ink: #221f18;
  --guide-body: #5e5747;
  --guide-muted: #7b7463;
  --guide-line: #e8e1d0;
  --guide-line-strong: #d6cdb8;

  --guide-accent: #a26b18;
  --guide-accent-text: #955f14;
  --guide-accent-soft: color-mix(in srgb, var(--guide-accent) 8%, transparent);
  --guide-focus: #a26b18;

  --guide-positive: #1e7a60;
  --guide-caution: #a98423;
  --guide-category-violet: #6f5bb8;
  --guide-negative: #a1483c;

  --guide-radius: 2px;
  --guide-reading: 720px;
  --guide-wide: 920px;
  --guide-shell: 1220px;
  --guide-ease: cubic-bezier(0.16, 1, 0.3, 1);
  --guide-fast: 160ms;
  --guide-medium: 240ms;
}

[data-theme="dark"] {
  color-scheme: dark;

  --guide-bg: #0f1110;
  --guide-surface: #161917;
  --guide-surface-strong: #1c211e;
  --guide-ink: #eef2ed;
  --guide-body: #aeb8b0;
  --guide-muted: #78887e;
  --guide-line: #262d29;
  --guide-line-strong: #37423b;

  --guide-accent: #f0b35a;
  --guide-accent-text: #f0b35a;
  --guide-accent-soft: color-mix(in srgb, var(--guide-accent) 8%, transparent);
  --guide-focus: #f0b35a;

  --guide-positive: #78c6a3;
  --guide-caution: #e7bd66;
  --guide-category-violet: #9e86d9;
  --guide-negative: #e58b7d;
}
```

Usage budget:

- amber: active navigation, text links, focus outline, one diagram focal node, and selected comparison cell;
- jade: no more than one semantic series and only where positive meaning is explicit;
- violet: optional paper-family encoding in diagrams, never controls;
- red: only invalidated/contradicted/risk states;
- all other UI: neutral paper/graphite ramp.

## Component translation for the OAK guide

### Header and navigation

Use a 48–56px sticky header aligned to the shell. The left mark can read `OAK / LUCY` in compact mono or Inter semibold. Keep the theme toggle borderless. Put search in the page command row, not inside the brand header. Active section state should be one amber underline or 1px left rule, not a filled pill.

### Hero

Treat the hero as a research briefing, not a magazine cover. Use one constrained Newsreader title, a plain-language deck, and a narrow monospace evidence line such as `11 papers / 1 project plan / reviewed 2026-07-15`. No gradient, giant serif wordmark, floating statistics, or eyebrow plus badge stack.

### Paper index

Use the live Zef post list as the strongest reference: one row per paper, separators, title and short claim on the left, year and applicability state on the right. Expand or select a row to reveal details in a continuous article field. Tags should be plain slash-delimited metadata where possible, not filled capsules.

### Diagrams

Use warm/graphite fields, 1px boundaries, small mono labels, Inter explanation copy, and one amber focal edge or node. Keep jade for validated outcomes only. Prefer direct labels over legends. Avoid rounded node collections, glow, green flows, and decorative grids.

### Comparison and recommendations

Comparison belongs in a real table with a mono header and subtle alternating rows, matching `styles/main.css:1063-1102`. Recommendations should look like an ordered decision ledger with evidence strength, owner, prerequisite, and next test. Do not turn each recommendation into a card.

### Citations

Follow Zef's source-note posture: inline source markers and a dashed-rule source ledger at the end. Keep citation previews square and quiet. Source links become amber on hover/focus, but their default color should stay readable secondary ink.

## Explicit rejection list

Do not carry these elements from the current green guide into the redesign:

- green as the default accent for every control and diagram;
- paper summaries as an uninterrupted grid of rounded cards;
- section-number eyebrows repeated above every title;
- pills for years, methods, tags, confidence, and applicability at the same time;
- gradient fills, ambient glows, or decorative green status dots;
- rounded SVG nodes with a green outline as the universal diagram grammar;
- three equal “insight” boxes where one hierarchy or comparison table is clearer;
- serif typography in controls or metadata;
- a huge editorial hero that pushes the first useful interaction below the fold;
- motion that runs without user intent.

## Confidence ledger

| Finding | Confidence | Basis |
|---|---|---|
| Amber, not green, is the primary Zef interaction accent | High | Explicit `DESIGN.md` language and live `--rose-quartz` use throughout `styles/main.css`. |
| Warm paper and graphite are the correct guide environments | High | Exact light/dark ramps in `styles/main.css:15-218`. |
| Jade must be secondary semantic color | High | `DESIGN.md` calls it secondary; live CSS uses amber for link/focus/selection and jade mainly in the isometric color family. |
| 2px radius and hairline rules are the transferable component grammar | High | Repeated live implementation across buttons, menus, figures, citations, code, and diagrams. |
| 720px reading line with 864–920px wide artifacts will fit the research content | High | Live site uses 720px/864px; guide recommendation widens only the diagram breakout. |
| The stale `public/preview.png` represents the current Zef site | Low / rejected | Image still says `next-sylph-portfolio`, conflicting with current source and explicit design contract. |

## Bottom line

The correct Zef-like redesign is visually quieter than the current guide: warm paper or near-black graphite, an amber signal, neutral readable copy, thin rules, compact evidence labels, and artifacts that break out only when they carry real explanatory weight. The project should feel like a research instrument written by a builder, not a themed AI research microsite.
