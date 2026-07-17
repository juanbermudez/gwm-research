---
schema_version: 1
goal_id: oak-priors-for-lucy
artifact_kind: paper_review
owner: schema-morpho-review
source_title: "MorphoHDL: a minimalistic language for growing circuits"
source_url: "https://paradigms-of-intelligence.github.io/morpho/"
source_year: 2026
reviewed_at: 2026-07-17
evidence_cutoff: 2026-07-17
overall_verdict: "REJECT as empirical evidence for learning or growing a graph world model; retain its typed local rewrite, lineage, materialization, substitution, and pruning ideas as engineering design priors"
confidence: "high"
---

# MorphoHDL: a critical review for Lucy

## Executive verdict

**Verdict: `REJECT` MorphoHDL as a prior for learning or growing Lucy's graph world model. It is a graph-rewrite hardware-description prototype, not a world-model learner. Confidence: high.**

MorphoHDL is technically interesting and locally reproducible. Its Python reference tests and JavaScript compiler tests both passed. It demonstrates that compact recursive cell definitions can expand into correct combinational circuits and varied graph topologies, with inferred bus widths, fallback base cases, on-demand materialization, constant propagation, dead-code elimination, and explicit fanout management.

It does **not** observe an environment, infer entities, predict transitions, estimate uncertainty, attach outcomes, learn rewrite rules, select graph growth from data, or test a growing model on a benchmark. Its graph is a compiled artifact generated from a human-written recursive program. The article explicitly calls the system a “conceptual sketch,” says the compilers are experimental and omit corner cases and export, and labels recurrent circuits and evolutionary discovery future work ([Introduction; Conclusion and future directions](https://paradigms-of-intelligence.github.io/morpho/)).

The user's proposed analogy therefore fails in its strong form:

```text
Morpho graph growth != learned world-model growth
```

The useful residue is narrower. Morpho supplies good engineering metaphors for a **typed graph-transformation layer**: local rewrites with explicit boundary ports, base/fallback cases, dependency lineage, substitution-based ablations, cached materializations, and pruning only under checkable invariants. Those ideas may help Lucy implement P7 schema migrations or P13 challenger transformations. They supply no growth policy and no evidence that structural growth improves prediction.

## 1. Source integrity

Primary sources:

- Alexander Mordvintsev, [“MorphoHDL: a minimalistic language for growing circuits”](https://paradigms-of-intelligence.github.io/morpho/), Paradigms of Intelligence / Google, 2026.
- Official [Morpho repository](https://github.com/paradigms-of-intelligence/morpho) at commit [`b3a4c0a85ac187cd928bc3ece761f3f8a26c94aa`](https://github.com/paradigms-of-intelligence/morpho/tree/b3a4c0a85ac187cd928bc3ece761f3f8a26c94aa), dated 3 July 2026.
- [`tiny_morpho.py`](https://github.com/paradigms-of-intelligence/morpho/blob/b3a4c0a85ac187cd928bc3ece761f3f8a26c94aa/tiny_morpho.py), the standalone Python runner/compiler/tests.
- [`js/compiler.js`](https://github.com/paradigms-of-intelligence/morpho/blob/b3a4c0a85ac187cd928bc3ece761f3f8a26c94aa/js/compiler.js) and [`scratch/test_compiler.js`](https://github.com/paradigms-of-intelligence/morpho/blob/b3a4c0a85ac187cd928bc3ece761f3f8a26c94aa/scratch/test_compiler.js), the progressive graph compiler and systematic tests.

There is no associated paper, peer-review record, tagged release, benchmark dataset, or independent reproduction in the official source set. The repository contained one commit at review time.

## 2. Claim ledger

| Claim | Status | Exact boundary |
|---|---|---|
| MorphoHDL is a graph rewrite system. | **DEMONSTRATED** | A cell call replaces a parent cell with a subgraph whose named/indexed ports are wired to the parent boundary; local constant propagation and DCE are also graph rewrites ([“Interpreting MorphoHDL programs”](https://paradigms-of-intelligence.github.io/morpho/#interpreting-morphohdl-programs)). |
| Recursive definitions generate size-agnostic circuits. | **DEMONSTRATED** | Ripple/Brent-Kung adders, mux, shifter, Wallace multiplier, grid, tube, chain, tree, and medusa are generated for concrete bus widths. Python and JS tests cover arithmetic and structural invariants. |
| The compiler grows a graph progressively. | **DEMONSTRATED as compilation** | Cells are materialized on demand and cached by concrete input dimensions. Expansion order can be DFS, BFS, or largest-first. This is evaluation scheduling, not learning. |
| The final graph is independent of expansion order. | **CLAIMED for the current deterministic rewrite setting** | The article states order-independence; tests compare linear versus heap-based expansion for selected cases. No general confluence proof is supplied, particularly with interleaved optimization. |
| MorphoHDL supports recurrent/stateful graphs. | **NOT IMPLEMENTED** | Forward references, `REG`, latches, and cellular automata appear only in a future design discussion. The article says none of these mechanisms currently runs. |
| MorphoHDL evolves useful structures. | **PROPOSED** | “Evolving functions and structures” suggests using its representation as a genotype. No evolutionary algorithm, fitness function, search run, or result is reported. |
| MorphoHDL grows a graph world model from experience. | **REJECTED** | It has no experience stream, state estimator, action-conditioned predictor, outcome, likelihood/loss, uncertainty, or data-driven rewrite selection. |
| MorphoHDL supports Lucy's modular continual-learning thesis. | **REJECTED empirically** | It supplies representation/compiler patterns only. It does not test prediction, continual adaptation, interference, routing, composition utility, or lifecycle governance. |

## 3. Formal mechanism

### 3.1 Graph and rewrite semantics

Let a concrete circuit graph be

\[
G=(V,E,P_{\mathrm{in}},P_{\mathrm{out}},\tau),
\]

where nodes are cells, edges are variable-width buses, ports are named/indexed boundaries, and \(\tau\) describes primitive/cell type.

A cell definition \(r_c\) is a parameterized rewrite:

\[
r_c(v;\mathbf w):
v
\Rightarrow
H_c(\mathbf w),
\]

where \(\mathbf w\) are resolved input-bus widths, \(H_c\) is a subgraph, and a boundary map reconnects the parent inputs/outputs to child ports. A function call instantiates another cell. Primitive LUT operations terminate expansion.

The language avoids explicit width declarations. `SPLIT`, `LSLICE`, `HSLICE`, `CAT`, and `REPEAT` manipulate bus shapes. If a split, slice, port access, or nonempty-input requirement fails, an `IndexError` unwinds to a declared fallback:

\[
r_c(\mathbf w)=
\begin{cases}
H_c(\mathbf w), & \text{if all structural operations are valid},\\
r_{\mathrm{fallback}}(\mathbf w), & \text{otherwise}.
\end{cases}
\]

This is a compact base-case mechanism for structural recursion. It is not uncertainty handling: an invalid structural operation deterministically selects another definition.

### 3.2 Progressive materialization

To wire a child, the compiler must know its output width. It therefore:

1. resolves the child's input dimensions;
2. pauses parent compilation;
3. compiles/materializes a child specialized to those dimensions;
4. records its output dimensions;
5. caches the specialization by cell definition and input shape;
6. resumes parent wiring.

The resulting dependency graph records which concrete materializations depend on which others ([“On-the-fly materialization and progressive growth,” Wallace dependency graph](https://paradigms-of-intelligence.github.io/morpho/#on-the-fly-materialization-and-progressive-growth)).

### 3.3 Expansion schedules

The same pending cell set can be expanded:

- depth first, corresponding to traced execution;
- breadth first, producing a localized wave;
- largest estimated final size first, growing parts more uniformly.

The article says the final graph is order-independent in its current deterministic system, while intermediate geometry differs. This distinction is directly useful to Lucy: **construction schedule, dependency lineage, and realized semantic graph are different objects**. But any learned, stateful, budget-limited rewrite system would lose automatic order-independence; Lucy would need an explicit confluence or canonicalization test.

### 3.4 Optimization

Between expansions, the compiler performs:

- constant propagation;
- LUT simplification;
- dead-code elimination for zero-fanout outputs;
- buffer insertion when fanout exceeds a configured limit.

These transformations preserve circuit semantics under digital-logic assumptions. The analogy to a knowledge graph is dangerous. In Lucy, an apparently unused node may still be required for provenance, correction, deletion propagation, legal retention, or future replay. Fanout zero is not sufficient evidence for semantic deletion.

## 4. What is actually demonstrated

### Classical circuits

The article constructs:

- a recursive ripple-carry adder;
- a Brent-Kung parallel-prefix adder;
- recursive word-wide multiplexers;
- a logarithmic right shifter;
- a carry-save/Wallace-style multiplier.

These examples show expressiveness and width inference. They do not compare area, power, timing closure, or synthesis quality with Verilog, Chisel, Amaranth, Lava, or commercial tools. Big-O depth claims come from the known circuit topologies, not a Morpho benchmark.

### Generative graph topologies

Triangle, grid, ring, tube, chain, tree, and medusa examples demonstrate that structural recursion can generate visually organic graphs. Different expansion schedules change intermediate layout. Cell substitution can replace a base cell without duplicating the recursive chain; compiler optimization then removes pass-through structure.

These are constructed visual/topological examples, not learned graphs and not functional world models.

### Local verification

I ran the official artifacts:

| Command | Result |
|---|---|
| `python3 tiny_morpho.py` | **PASS**: LUT reduction, optimization, mux, shifter, grid, triangle, dynamic/JIT adders, and dynamic/JIT multiplier tests |
| `node scratch/test_compiler.js` from repository root | **PASS**: 11 systematic groups including exhaustive 4x4 multiplication, 8-bit Brent-Kung correctness, graph integrity, expansion scheduling, fanout buffering, and medusa slicing |

The Python report compiled a 16x16 multiplier to 872 gates versus 1,086 unoptimized, with 113 constants eliminated, 82 buffers eliminated, 86 gates reduced/simplified, and 19 DCE-pruned gates. This is credible evidence that the prototype examples work. It is not a performance benchmark or independent replication.

## 5. Limitations and replication status

1. **Single-author conceptual prototype.** The article repeatedly calls it an early sketch; the official repo had one commit.
2. **No peer review or comparative benchmark.** Correctness examples replace an empirical language/tool evaluation.
3. **No circuit export.** The article states that the compilers lack export capabilities.
4. **Corner cases omitted.** The tools are primarily designed for article examples.
5. **Recurrent/stateful semantics absent.** The future section proposes two forward-reference designs and a `REG` abstraction, but none runs.
6. **No rewrite confluence proof.** Selected schedule tests are not a proof for arbitrary substitutions and optimization.
7. **No learned structural search.** Evolution is aspirational.
8. **No world-model semantics.** There is no observed state, prediction target, action, outcome, uncertainty, or calibration.
9. **No graph lifecycle governance.** There are no admission, quarantine, rollback, correction, deletion, or retained-evidence contracts.
10. **No independent reproduction located or performed.** My local test run is artifact verification by this review, not an independent research replication.

**Replication status: official example tests pass; scientific claim of learned graph growth does not exist to replicate. Confidence: high.**

## 6. Exact relevance to Lucy

### Useful engineering priors

| Morpho pattern | Lucy translation | Boundary |
|---|---|---|
| Named/indexed boundary ports | Typed node/edge contracts and explicit action/outcome interfaces | Do not infer that port typing discovers the ontology. |
| Local parent-to-subgraph rewrite | Versioned schema migration or isolated challenger transformation | Every rewrite needs source lineage, inverse/rollback, and replay proof. |
| Fallback base cases | Total transformation semantics for small/degenerate graph shapes | Fallback is a declared rule, not uncertainty or error swallowing. |
| Cell substitution | Component ablation and sham-rewrite controls | Use it to test whether a structure matters, not to promote variants automatically. |
| Concrete materialization cache | Cache compiled graph queries/models by schema and input-shape version | Invalidate on evidence, schema, policy, or deletion changes. |
| Dependency graph | Preserve transformation lineage separately from the semantic world graph | Dependency ancestry is not causal world structure. |
| Expansion schedule | Make budget/order effects explicit and test canonical outcomes | Learned/stateful growth may be order-dependent. |
| DCE and pruning | Require contribution and dependency tests before retirement | Zero fanout is inadequate for evidence/provenance deletion. |
| Fanout buffers | Bound coordination/fanout costs in modular systems | A software knowledge edge has different semantics from an electrical load. |

### Phase mapping

| Lucy phase | Warranted implication | Disposition |
|---|---|---|
| **P6** | None beyond recording transformation/resource costs if a rewrite layer is later built. | **REJECT** as a P6 capability |
| **P7** | A tiny typed, versioned graph-rewrite format could make schema migrations and derived-view construction auditable. | **PILOT LATER**, only if ordinary migrations become insufficient |
| **P8-P9** | Preserve exact pre/post graph, action, transform version, fallback path, and counterexample lineage. | **ADOPT NOW** as a future contract, no implementation required |
| **P10-A** | No evidence for model induction, structure learning, calibration, or prediction. | **REJECT** as world-model algorithm |
| **P10-B/C** | Cell substitution and schedule controls inspire sham partitions and order/budget ablations. | **USE AS BASELINE discipline** |
| **P11-B** | No online learning, local credit, or retention result. | **REJECT** |
| **P12-B/C** | Recursive graph construction is not predictive composition or recurrent reasoning. | **REJECT** |
| **P13-A/B** | Versioned local rewrites, dependency lineage, substitution, and guarded pruning may help encode governed component proposals. | **DEFER** until prior phases earn a lifecycle problem |

## 7. Cheapest decisive tests

### Test A: is a rewrite DSL useful engineering?

Implement no learner. On a synthetic copy of Lucy's typed state graph, express five known schema migrations in:

1. ordinary explicit migration functions;
2. a minimal Morpho-like typed rewrite representation.

Property-test:

- port/type preservation;
- deterministic output;
- idempotence where declared;
- expansion-order invariance;
- exact lineage and rollback;
- deletion/correction propagation;
- bounded node/edge growth;
- equivalence with an oracle graph.

Measure implementation size, review time, failure localization, runtime, bytes, and migration defects.

**Falsifier:** if the DSL adds indirection without reducing defects or making lineage/rollback materially clearer, reject it.

### Test B: does structural growth improve a world model?

Morpho provides no algorithm for this question. If Lucy later tests one, compare:

1. fixed typed ontology;
2. hand-authored schema expansions;
3. proposed typed rewrites selected by a separate structure learner;
4. untyped node growth;
5. the P10-A hierarchical Bayesian incumbent.

Use chronological held-out transitions, proper predictive scores, calibration, graph-delta error, decision value, and total lifecycle cost. Freeze the rewrite proposal budget and include random/sham rewrites.

**Falsifiers:**

- proposed growth fits history but worsens future prediction;
- structure count grows without decision value;
- results depend materially on rewrite order;
- pruning breaks provenance/deletion/replay;
- the fixed ontology or Bayesian incumbent matches accuracy at lower cost.

This test would evaluate Lucy's structure learner, not MorphoHDL.

## Bottom line

MorphoHDL should remain in the library as a **representation and compiler prior**, not a continual-learning or world-model prior. Its useful lesson is that graph transformation can be local, typed, inspectable, compositional, cached, and property-tested. Its non-lesson is that recursive graph expansion discovers the world's causal structure.

Do not cite Morpho as evidence for Lucy's P10 graph-world-model direction. If Lucy eventually needs a governed schema-rewrite layer, borrow the contracts and run the small engineering test. Otherwise, leave it as an analogy.
