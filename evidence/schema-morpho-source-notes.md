# Schema and Morpho source and verification notes

**Retrieved:** 2026-07-17  
**Reviewer lane:** `schema-morpho-review`  
**Scope:** official project article, official artifact/repository, local score/test verification, and Lucy applicability. No third-party summaries were used as evidence.

## 1. Schema sources

### Official project article

- URL: https://schema-harness.github.io/
- Page title: `Frontier Models with Our Harness Achieve ~99% on ARC-AGI-3 Public — Schema`
- Publication line: `SCHEMA · 15 JUL 2026`
- Local HTML: `sources/html/12-schema-harness.html`
- Searchable extraction: `sources/text/12-schema-harness.txt`
- HTML SHA-256: `42ab614df7bf7ca79f4c3fb6ed797367130a7eb4ea730edcd7e6d21fb9ffab8c`
- Text SHA-256: `94c64b61b0132f33f0412ba3b4927f7b6f926c7158d368f2e9e21c3ab9379996`

The article is an interactive project report, not a PDF paper. Its decisive internal sections are:

- `ARC-AGI-3: games that don't tell you the rules`
- `Thinking like a physicist`
- `What the numbers say`
- `Case studies`
- `This is a new beginning`

Figures used:

- Figure 1: public/Semi-Private score context and self-reported status
- Figure 2: joint state grounding and mechanism discovery
- Figure 3: outer/inner control loop
- Figure 5: controlled Claude harness comparison versus contextual Sol comparison
- Figure 6: all 25 retained public-game trajectories
- Figures/case evidence 7 onward: representation change, full-history replay, and model search cases

### Official trajectory release

- Dataset: https://huggingface.co/datasets/schema-harness/arc-agi-3-schema-traces
- Dataset ID: `schema-harness/arc-agi-3-schema-traces`
- Immutable reviewed revision: `0a0858a9e61a68d1e83142d9e4e3d66fc779c403`
- API creation time: `2026-07-16T13:45:16Z`
- API last-modified time at retrieval: `2026-07-16T16:44:54Z`
- Official file inventory at review time: 1,058 paths

Durable local release metadata:

| Artifact | Local path | SHA-256 |
|---|---|---|
| Release README | `sources/text/12-schema-harness-hf-readme.md` | `1d1e2b3c3dfd48cad22cc7b5a1d1a3e07bf66a2b0df29e19a5a9bb91cf919c13` |
| Score implementation | `sources/text/12-schema-harness-score_trajectories.py` | `bb1c896c3f6c5952c479174c7050dd7e13c5692ef8c6d206ab6a31736572198c` |
| Sol manifest | `sources/text/12-schema-harness-gpt56-evaluation.csv` | `477da940fef6314013ed5e53221e0451fb3a58c5e75e81a9d0bee1a7dff55104` |
| Claude/Fable manifest | `sources/text/12-schema-harness-claude-fable-evaluation.csv` | `fb3e20b492339f29a6fd95e3beac91f8d415f57bc3dc6739f87ace495143d138` |
| Human baselines | `sources/text/12-schema-harness-human-baselines.csv` | `b4b373a7bd653509c5f7be6d54c8f447b874685740d1b67a4754050e7c98ab4d` |

The official inventory contains trajectory directories with `events.jsonl`, `run.json`, sanitized sessions, snapshots, notes, world-model programs, manifests, human baselines, and the scorer. Search of all 1,058 official paths found:

- no file path containing `harness`;
- no reusable `schema.py`;
- no generic server/tool implementation;
- one `README.md`;
- one `score_trajectories.py`.

Therefore the release supports trace and score auditing but not clean end-to-end harness reproduction.

## 2. Schema local score verification

### Download

The following official revision subset was downloaded with `huggingface_hub.snapshot_download`:

```text
README.md
score_trajectories.py
*/evaluation_results.csv
*/baseline_actions.csv
*/run.json
*/events.jsonl
```

Result:

- local size: 412 MB;
- 50 `events.jsonl`;
- 50 `run.json`;
- 316 downloaded files including cache metadata;
- 25 Sol trajectories;
- 25 Claude/Fable trajectories.

### Command

```bash
python3 score_trajectories.py --compact
```

Run from the downloaded release root with Python 3. The scorer uses the standard library only.

### Result

**PASS**

```text
gpt_5_6_sol:
  trajectories: 25
  wins: 24
  levels: 182/183
  mean RHAE: 95.35%

claude_fable_opus:
  trajectories: 25
  wins: 25
  levels: 183/183
  mean RHAE: 98.98%

all:
  trajectories: 50
  wins: 49
  levels: 365/366
  mean RHAE: 97.17%

Validation: all event-derived scores match both evaluation manifests.
```

### What passed

- JSON log parsing;
- contiguous action sequence checks;
- event-derived completed-level action counts;
- baseline lookup;
- RHAE calculation;
- exact agreement with both manifests;
- expected 25+25 trajectory count.

### What was not verified

- environment observations against the original ARC service;
- provenance of first-time-human baselines;
- generic Claude baseline generation;
- model/provider authenticity beyond release metadata;
- independent ARC Prize verification;
- Semi-Private or hidden-set transfer;
- clean trajectory generation using the Schema harness;
- causal contribution of each harness component.

The result is properly described as **score-level reproduction of the official public trace release**, not end-to-end replication.

## 3. Morpho sources

### Official article

- URL: https://paradigms-of-intelligence.github.io/morpho/
- Title: `MorphoHDL: a minimalistic language for growing circuits`
- Author: Alexander Mordvintsev, Paradigms of Intelligence / Google
- Local HTML shell: `sources/html/13-morpho.html`
- Local complete article Markdown: `sources/text/13-morpho.txt`
- HTML SHA-256: `bc94c530da10c0a334ecd26b613afb16cfb252d724744bbe6dd030b558664858`
- Article SHA-256: `9b2733e7cd7d3595f7b582a24bf6d1f535496bc66b523f23e89bb9b547b058a9`

The deployed HTML loads `article.md` dynamically. `sources/text/13-morpho.txt` is the complete official Markdown body captured from:

```text
https://paradigms-of-intelligence.github.io/morpho/article.md
```

### Official repository

- URL: https://github.com/paradigms-of-intelligence/morpho
- Reviewed commit: `b3a4c0a85ac187cd928bc3ece761f3f8a26c94aa`
- Commit date: `2026-07-03 17:22:36 +0200`
- Commit subject: `init`
- Commit count in the official history at review: 1
- License: Apache-2.0

Durable local sources:

| Artifact | Local path | SHA-256 |
|---|---|---|
| Standalone implementation/tests | `sources/text/13-morpho-tiny.py` | `53eb39ecc44d80ed18ed55c76c4a179617de4f428af1fc7a61c9688abe32dd8e` |
| Repository README | `sources/text/13-morpho-repo-readme.md` | `dc0dd07a6de283ebd651032909106468791ac884702e8f237523351ecf4338d0` |

Key official repository files reviewed:

- `article.md`
- `tiny_morpho.py`
- `js/compiler.js`
- `js/grower.js`
- `js/parser.js`
- `scratch/test_compiler.js`
- `README.md`
- `AGENTS.md`

## 4. Morpho local verification

### Python reference

Command:

```bash
python3 tiny_morpho.py
```

**PASS**

Passed:

- LUT input reduction;
- circuit optimization;
- mux;
- right shifter;
- collapsing grid;
- triangle;
- dynamic and JIT ripple adder;
- dynamic and JIT Brent-Kung adder;
- dynamic and JIT Wallace multiplier.

Reported 16x16 multiplier compilation:

```text
total gates: 872
unoptimized gates: 1086
constants eliminated: 113
buffers eliminated: 82
gates reduced/simplified: 86
DCE-pruned gates: 19
max logic depth: 17
```

### JavaScript progressive compiler

Initial execution from the research project root failed because the test utility resolves `tiny_morpho.py` and `graphs_engine/main.wasm` relative to the current working directory. This was an invocation error, not a code defect.

Correct command from the cloned Morpho repository root:

```bash
node scratch/test_compiler.js
```

**PASS: all 11 systematic groups**

1. LUT optimizations
2. mock/DCE optimizations
3. multi-output LUT splitting
4. mux compiler expansion
5. exhaustive 4x4 Wallace multiplication
6. 8-bit Brent-Kung correctness
7. 16x16 Wallace structural integrity/gate oracle
8. linear versus largest-first grower
9. fanout buffer insertion/integrity
10. 16x16 linear growth with buffering
11. medusa compilation/slicing

### Verification boundary

These tests support correctness of the official combinational circuit examples and graph invariants. They do not test:

- a world model;
- environment interaction;
- learned rewrite selection;
- continual learning;
- graph-structure discovery;
- recurrent/stateful circuits;
- synthesis quality against another HDL;
- physical timing, area, power, or place-and-route;
- independent replication.

## 5. Artifact verification

Assigned review artifacts:

```text
reviews/12-schema-harness.md
reviews/13-morpho.md
priors/schema-morpho-priors.md
evidence/schema-morpho-source-notes.md
```

Required source captures:

```text
sources/html/12-schema-harness.html
sources/text/12-schema-harness.txt
sources/text/12-schema-harness-hf-readme.md
sources/text/12-schema-harness-score_trajectories.py
sources/text/12-schema-harness-gpt56-evaluation.csv
sources/text/12-schema-harness-claude-fable-evaluation.csv
sources/text/12-schema-harness-human-baselines.csv
sources/html/13-morpho.html
sources/text/13-morpho.txt
sources/text/13-morpho-tiny.py
sources/text/13-morpho-repo-readme.md
```

## 6. Evidence conclusions

1. **Schema score arithmetic:** verified from official public traces.
2. **Schema independent benchmark verification:** absent.
3. **Schema end-to-end reproducibility:** blocked by missing reusable harness/evaluation implementation.
4. **Schema applicability:** strong for harness contracts; conditional for a deterministic program-world-model pilot.
5. **Morpho artifact correctness:** official example tests pass.
6. **Morpho as graph-world-model evidence:** rejected; the system is a deterministic compiler/generator.
7. **Morpho applicability:** narrow typed graph-transformation and lifecycle design prior only.
