# Catalog design: Awesome Decision Architectures

Status: approved design, 2026-10-21. Implementation follows a separate plan.

## Purpose

A visual, source-checked catalog of "System One" decision models: models that take a *state* (text or JSON, sometimes images, audio or video) and typed questions, and return calibrated probabilities in a single forward pass instead of generating text. The class starts with TypeSafe AI's Jev (announced 2026-09-15; `POST /v1/systemone`, route `jev-latest`). The three question types are:

- `noul`: yes/no, answered with P(yes)
- `choice`: one of N options, answered with a probability per option
- `score`: an ordinal scale, answered with level probabilities and an expected level

Very different mechanisms sit behind the same interface. The catalog's organizing axis is therefore **how the answer is read out of the model**, i.e. the architecture.

All facts about specific models in this document are discovery notes. Each one is verified against a primary source when its card is written.

## Lineage and reuse

The repository reuses the structure and tooling of [Awesome Text-to-Image Architectures](https://github.com/gorkemgul/awesome-text-to-image-architectures), which is itself adapted from [Awesome TTS Architectures](https://github.com/kadirnar/awesome-tts-architectures) by Kadir Nar (Apache-2.0). That structure is: JSON sources of truth, generated Markdown views, primary-source figures with credits, and a screened arXiv collection. The README keeps an Acknowledgements section that credits Awesome TTS Architectures as the original project (with its BibTeX entry) and the text-to-image catalog as the direct source of the adapted scripts. Script headers keep their attribution lines.

The text-to-image repository is not modified.

## Repository layout

Identical to the text-to-image catalog:

```
data/models.json                 authored
data/figures.json                authored
data/decision-arxiv-daily.json   authored (screening ledger)
scripts/catalog.py merge.py daily.py fetch_arxiv.py figures.py add_figure.py net.py
README.md, models/*.md, docs/timeline.md, docs/model-descriptions.md,
docs/decision-arxiv-daily.md, assets/architectures/CREDITS.md, generated SVGs   generated
docs/methodology.md, CONTRIBUTING.md, assets/architectures/FIGURE_NOTICE.md   authored
work/, CLAUDE.md, local tooling directories   gitignored (fragments, scratch, local agent rules)
```

## Schema

The model record schema is the same as in the text-to-image and TTS catalogs (`schema_version: 1`):

- required: `id, name, category, inputs, outputs, interaction, architecture, notes, variants, source_date, source_date_kind, sources`
- optional: `description, github_status, license`

Only the value sets change:

| Field | Values | Meaning |
| --- | --- | --- |
| `inputs` | subset of `T, I, A, V` | Modalities of the state. The question itself is always text. `I`, `A` and `V` are listed only when the source documents them as inference inputs. |
| `outputs` | subset of `noul, choice, score` | Question types the source documents. |
| `interaction` | `systemone` or `custom` | `systemone`: the source documents a request format compatible with `/v1/systemone`. `custom`: any other interface. |

Validation rule replacing "text in, image out": `T` must be in `inputs`, and `outputs` must contain at least one question type.

Everything else is free text, as in the earlier catalogs:

- `architecture` (one sentence) names the readout mechanism and backbone.
- `notes` record the base model, whether the model was distilled from Jev outputs, the calibration method, maximum option count, context length, languages and caveats.
- `variants` lists sizes and quantizations.

Each fact appears only when a primary source states it.

README index rows read like `tau-4b | Decoder head | T → noul, choice, score`.

## Groups

Groups are navigation aids, not mutually exclusive technical claims. Most follow the readout mechanism; Compact and API are deployment groups. Multimodality is not a group: it is expressed through `inputs`.

| Key | Group | Organizing feature |
| --- | --- | --- |
| `precursors` | Precursors | Pre-Jev zero-shot models that take label or option text as input and return per-label probabilities (e.g. NLI-based zero-shot classification, TARS, GLiClass) |
| `decoder-head` | Decoder head | Decoder-only backbone with a trained decision head (slot, pointer, typed or scalar-score heads) replacing or bypassing the LM head |
| `lm-logit` | LM logit | Answers read from the language-model logits of option tokens or codes |
| `encoder` | Encoder | Bidirectional encoders and cross-encoders, e.g. per-option mask tokens or label-attention heads |
| `compact` | Compact | Releases centered on small models or on-device/CPU inference |
| `api` | API | Commercial interfaces with undisclosed internals |

A hybrid is placed by its primary feature, and the methodology explains the placement with an example, as the earlier catalogs do (e.g. a 0.8B slot-head decoder released for on-device use goes under Compact only if its sources center on deployment).

Precursors may remain empty in the first stages. Precursor cards require their own name, a primary source and their own evaluation.

## Scope

Included: Jev-like named families and distinct unnamed architectures (added 2026-10-21): a request carries a state and typed questions with declared options, sources document at least `noul` and `choice`, and the default answer is a per-option probability from one forward pass. They answer typed questions about a state with probabilities, have their readout mechanism described in a primary source (paper, model card, official README or documentation) and report their own evaluation.

Excluded:

- quantizations and format conversions (GGUF, ONNX, MLX, CoreML)
- task fine-tunes of another family
- smoke tests and empty cards
- fixed-label classifiers, rerankers, reward models and LLM-as-judge setups
- general text-generating LLMs

Papers are screened systematically through the arXiv ledger. Releases without a paper are selected, as in the TTS catalog: an open-weight family without a paper or technical report enters only when, on the review date, its main Hugging Face repository has at least 10 likes or its main GitHub repository has at least 100 stars (added 2026-10-26); undisclosed commercial interfaces are added editorially.

Sizes and quantizations of a family are variants. An open-weight model whose readout is not described in any primary source stays out until a source describes it. An undisclosed commercial interface goes under API.

## Evidence rules

The same rules as the text-to-image catalog:

- Every claim is tied to a linked primary source. Surveys, awesome lists and leaderboards are discovery aids only.
- No guessing: unknown facts are left out (`source_date: null`, no `license` field, no parameter counts in notes).
- `source_date` is the arXiv v1 submission date or an explicitly dated announcement. Hugging Face upload dates and repository commits are not release dates.
- `license` copies the exact name from the repository LICENSE or the model card metadata. Code and weights are recorded separately, with `null` for the unknown one.
- `review_level` records what was actually read.
- No architecture is inferred from a product name or API behavior.

## arXiv screening ledger

- Pinned query: `abs:"Jev" OR abs:"System One" OR abs:"typed decision" OR abs:"decision model" OR ti:"calibrated decision" OR abs:"systemone"`.
- `min_first_submission_date`: 2026-09-15 (the Jev announcement). Earlier work can be added later by lowering the threshold; that is a maintainer decision.
- The term list is checked once against the first fetch before the snapshot is pinned. Matches from the "System 1/System 2 thinking" literature are expected and excluded as `outside-scope`.

Reasons (adapted from `REASONS`):

| Reason | Meaning |
| --- | --- |
| `distinct-decision-system` | Decision model, readout architecture or named decision system |
| `data-or-evaluation` | Dataset, benchmark, evaluation or analysis without a distinct system |
| `component-or-training-method` | Calibration, distillation, prompting or training method applied to existing models |
| `outside-scope` | Dual-process reasoning, general LLMs, applications using a decision model as a tool |
| `no-distinct-decision-system` | No distinct decision system identified in the reviewed source |
| `before-jev` | First submission predates 2026-09-15 |

Evaluation papers (e.g. 2609.37647, 2609.33209, 2609.30243, 2609.24052, 2609.28940) are excluded as `data-or-evaluation` but may be cited as sources on cards. Screening runs in two passes, as before: a first pass over titles and abstracts, then full-paper review of proposed inclusions. Releases without a paper enter through the curated catalog.

## Figures

Every card has a local image, chosen in this order:

1. **Source figure:** an architecture or overview figure from the paper, model card or official README. Sample outputs, benchmark plots and screenshots do not qualify.
2. **Source-based architecture diagram:** authored nodes and edges in `data/figures.json` with section-level evidence. Official repository files such as `config.json` may support structural facts (head size, slot count, layer count), never behavioral claims.
3. **Input/output diagram:** for undisclosed internals. `render_interface` is adapted to show state and typed question in, probabilities out.

## Script changes

All other behavior is kept. Changes per script:

- `catalog.py`: `CATEGORIES`, `MODALITIES` (split into input codes and output question types), `INTERACTIONS`, legend text, the I/O validation rule, README title, intro and acknowledgements, and file names for the ledger and its page.
- `daily.py`: `REASONS`, the minimum date (2026-09-15), and page wording.
- `fetch_arxiv.py`: the query, the date window and the ledger path.
- `figures.py`: interface diagram labels; diagram node kinds suited to decision models (state encoder, backbone, readout head, calibration).
- `add_figure.py`, `merge.py`, `net.py`: names and paths only.

Gate: `python3 scripts/catalog.py --check` passes on the seed catalog before the first data stage is committed.

## Stages

Each stage uses two to four parallel workers, each owning one fragment in `work/`. Each stage ends with `merge.py`, `catalog.py --check` and a commit.

1. **Skeleton:** adapt the scripts; add seed cards (Jev, tau-4b, Laya) with figures; check passes.
2. **Authored docs:** methodology, CONTRIBUTING, figure notice, and the local (gitignored) agent working rules.
3. **Discovery inventory:** Hugging Face API queries (`jev`, `systemone`, `system-one`, `typed-decision`, `decision-model`, `noul`) and the candidate list from the discovery round. The output is a raw table of card metadata (license tag, `base_model`, linked paper, stated dates) with no inclusion judgments.
4. **Category waves:** first `decoder-head` and `api`, then `encoder` and `lm-logit`, then `compact`.
5. **arXiv:** fetch and pin the snapshot, first-pass screening, full-paper review of inclusions.
6. **Figure gaps:** replace input/output diagrams wherever a source figure or a documented architecture exists.
7. **Audit:** a card-versus-source consistency pre-check, then an independent audit for broken links, wrong dates, license errors and duplicate families; `catalog.py --check --strict` passes.

## Out of scope for this design

Pre-Jev arXiv screening, running or benchmarking models, and any change to the text-to-image repository.
