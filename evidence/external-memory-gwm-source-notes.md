# Source notes: continual factual writes and graph world models

**Audit date:** 2026-07-17  
**Scope:** Primary sources only for arXiv:2607.11020 and arXiv:2604.27895, plus the official paper/code page for the specific ICML 2025 Graph World Model that the survey cites as reference 13.  
**Execution boundary:** No downloaded research code was executed. No model experiment was rerun.

## 1. Source 14: Can a Language Model Learn Facts Continually in Its Weights?

### Identity

- **Title:** *Can a Language Model Learn Facts Continually in Its Weights?*
- **Author:** Charles O'Neill
- **Affiliation printed in paper:** Baseten
- **Primary record:** [arXiv:2607.11020](https://arxiv.org/abs/2607.11020)
- **Version reviewed:** v2, submitted 2026-07-14; arXiv records v1 on 2026-07-13 and v2 on 2026-07-14.
- **Primary PDF:** [arXiv PDF](https://arxiv.org/pdf/2607.11020)
- **License linked by arXiv:** CC BY 4.0
- **Local PDF:** `sources/pdf/14-continual-facts-in-weights.pdf`
- **Local text:** `sources/text/14-continual-facts-in-weights.txt`
- **PDF length:** 33 pages

### Integrity

| Artifact | SHA-256 |
|---|---|
| PDF | `3d7fde31817d293afd64066174293fe6a925ce2650331550d66c38af3d6b3702` |
| Extracted text | `3366c68f6e9de4dea9748db8b550c73eae6fc8f54a0a77a96e582ebe9490151b` |

### Claimed code and data availability, checked live

The paper's first page says:

- code, training conditions, and run records: `https://github.com/basetenlabs/cortex`
- evaluation datasets: `https://huggingface.co/datasets/baseten/cortex`

Checks on 2026-07-17:

- GitHub repository page and GitHub REST API both returned **404 Not Found**.
- Hugging Face page and dataset API returned **401 Authentication required**.

Therefore, the paper is **not publicly reproducible from its claimed artifacts at the time of this audit**. This may be a release-timing or access-control error rather than permanent non-release, but the present status is unambiguous. The paper also says its runs used a frozen dependency lockfile but explicitly reports that the exact Qwen3 base-model revision was not recorded in the run rows (Appendix A.3, PDF pp. 25–26). Hardware, wall-clock runtime, total tokens, energy, and total monetary compute are not reported.

### Page map

| Topic | Location |
|---|---|
| Setup, five question types, validity gate | §§1–2, PDF pp. 1–4 |
| Training-data breadth and objectives | §3, PDF pp. 4–7 |
| Sequential retention and 100-write extension | §4, PDF pp. 8–10 |
| Storage-versus-access, joint use, context recovery | §5, PDF pp. 10–13 |
| Capability damage, KL, frozen teacher | §6, PDF pp. 13–16 |
| Factorization, crossed interference, failed controls | §7, PDF pp. 17–18 |
| Limits and conclusions | §9, PDF pp. 19–20 |
| Exact training apparatus and certification | Appendix A, PDF pp. 24–26 |
| Supplementary results and post-scope-change disclosure | Appendix B, PDF pp. 26–27 |
| Causal experiments and controls | Appendix C, PDF pp. 27–28 |
| Prior-conflict evaluation and cue analysis | Appendix D, PDF pp. 29–33 |

## 2. Source 15: Graph World Models: Concepts, Taxonomy, and Future Directions

### Identity

- **Title:** *Graph World Models: Concepts, Taxonomy, and Future Directions*
- **Authors:** Jiawei Liu, Senqiao Yang, Mingjun Wang, Yu Wang, Bei Yu
- **Affiliations printed in paper:** The Chinese University of Hong Kong and Tsinghua University
- **Primary record:** [arXiv:2604.27895](https://arxiv.org/abs/2604.27895)
- **Version reviewed:** v1, submitted 2026-04-30
- **Primary PDF:** [arXiv PDF](https://arxiv.org/pdf/2604.27895)
- **License linked by arXiv:** CC BY 4.0
- **Local PDF:** `sources/pdf/15-graph-world-models-survey.pdf`
- **Local text:** `sources/text/15-graph-world-models-survey.txt`
- **PDF length:** 8 pages

### Integrity

| Artifact | SHA-256 |
|---|---|
| PDF | `36bde5b12493d6fb3ffdd92f5793b49cf1a8d7db1dbf654ebf01faba29975adf` |
| Extracted text | `fbe6119ab4dfb4bdc00d4318576842343ce2896016090357fe37d74f03b25adc` |

### Source type and evidence status

This is a **survey and proposed taxonomy**, not a paper introducing and evaluating a new graph-world-model algorithm. It contains:

- two high-level definitions;
- a connector/simulator/reasoner taxonomy based on relational inductive bias;
- brief descriptions of 43 representative methods;
- five proposed future-research directions.

It contains **no new dataset, training run, baseline comparison, ablation, statistical test, compute accounting, or released implementation**. “Replication” is not applicable to its own taxonomy; validating the survey's many performance summaries would require auditing the cited primary papers individually, which was outside this paper-specific assignment. Its practical claims must therefore be treated as literature synthesis, not demonstrated results.

### Page map

| Topic | Location |
|---|---|
| Motivation and claimed limitations of flat world models | §1, PDF pp. 1–2 |
| Formal definitions and taxonomy | §2, PDF pp. 2–3 |
| Graph as connector / experiential memory | §3, PDF pp. 3–4 |
| Graph as simulator | §4, PDF pp. 4–5 |
| Graph as reasoner | §5, PDF pp. 5–6 |
| Dynamic topology, probabilistic dynamics, verification, multi-granularity, benchmarks | §6, PDF pp. 6–7 |
| References | PDF pp. 7–8 |

### Closely named primary method, kept distinct

The survey cites a different work as reference 13: Tao Feng et al., *Graph World Model*, ICML 2025. It is not arXiv:2604.27895.

- **Official proceedings:** [PMLR, volume 267](https://proceedings.mlr.press/v267/feng25p.html)
- **Official paper:** [PMLR PDF](https://raw.githubusercontent.com/mlresearch/v267/main/assets/feng25p/feng25p.pdf)
- **Author repository:** [ulab-uiuc/GWM](https://github.com/ulab-uiuc/GWM)

Repository metadata checked on 2026-07-17:

- public and not archived;
- MIT license;
- last push reported as 2025-09-20;
- README describes a three-GPU DeepSpeed command;
- README's dataset download is still a literal placeholder link, so the published method is not turnkey reproducible from the README alone.

This check helps disambiguate names. It does not transfer the ICML paper's empirical results to the 2026 survey or to Lucy.

## 3. Acquisition and verification commands

```text
curl -L --fail --retry 3 https://arxiv.org/pdf/2607.11020 \
  -o sources/pdf/14-continual-facts-in-weights.pdf
curl -L --fail --retry 3 https://arxiv.org/pdf/2604.27895 \
  -o sources/pdf/15-graph-world-models-survey.pdf
pdftotext -layout sources/pdf/14-continual-facts-in-weights.pdf \
  sources/text/14-continual-facts-in-weights.txt
pdftotext -layout sources/pdf/15-graph-world-models-survey.pdf \
  sources/text/15-graph-world-models-survey.txt
pdfinfo sources/pdf/14-continual-facts-in-weights.pdf
pdfinfo sources/pdf/15-graph-world-models-survey.pdf
sha256sum sources/pdf/14-continual-facts-in-weights.pdf \
  sources/pdf/15-graph-world-models-survey.pdf \
  sources/text/14-continual-facts-in-weights.txt \
  sources/text/15-graph-world-models-survey.txt
```

**Result:** PASS for PDF download, PDF validation, text extraction, page count, and SHA-256 recording.  
**Result:** FAIL for public access to source 14's claimed code and dataset.  
**Result:** NOT APPLICABLE for a source 15 implementation, because source 15 proposes a survey taxonomy rather than an algorithm.

## 4. Evidence-handling rules used in the reviews

- `DEMONSTRATED` means directly measured or derived in the named primary paper, only inside its protocol.
- `AUTHOR CLAIM` means an interpretation or synthesis stated by the source without a new validating experiment.
- `INFERRED` means this review's conclusion from the paper and Lucy's documented plan.
- `PROPOSED` means a Lucy experiment or architecture recommendation that has not yet been run.
- The fact-in-prompt condition in source 14 is an **oracle context ceiling**, not evidence that a practical retriever will find the correct fact.
- A stored typed graph is not a world model until it supports and passes action-conditioned prediction tests.
- A graph-shaped model is not evidence that relational structure helps; an edge-shuffled or relation-ablated control is required.
