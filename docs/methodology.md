# Scope and methodology

[← Model list](../README.md#models)

This is a curated research snapshot of System One decision models: models that take a state (text or JSON, sometimes images, audio or video) and typed questions, and return calibrated probabilities in a single forward pass instead of generating text. The class starts with Jev, announced on 2026-09-15 by TypeSafe AI. It is not a claim to enumerate every private model, fine-tune or community checkpoint.

## Inclusion and grouping

Each entry is a Jev-like model: a named family or a distinct unnamed architecture whose requests carry a state and typed questions with declared options, whose primary sources document at least yes/no (`noul`) and multiple-choice (`choice`) questions, and whose default answer is a probability per option read out in a single forward pass (optional thinking or fallback modes are allowed). It answers typed questions about a state with probabilities, has its readout mechanism described in a primary source (paper, model card, official README or documentation) and reports its own evaluation. The following are outside this catalog:

- quantizations and format conversions (GGUF, ONNX, MLX, CoreML)
- task fine-tunes of another family
- smoke tests and empty cards
- fixed-label classifiers, rerankers, reward models and LLM-as-judge setups
- general text-generating LLMs, general embedding or retrieval models, and decision systems that only support multiple choice

Papers are screened systematically through the [arXiv collection](decision-arxiv-daily.md). Releases without a paper are selected: an open-weight family without a paper or technical report enters when, on the review date, its main Hugging Face repository has at least 10 likes or its main GitHub repository has at least 100 stars, and undisclosed commercial interfaces are added editorially. Like and star counts are dated, reproducible proxies for community adoption, not a quality judgment. Sizes and quantizations of a family are variants. An open-weight model whose readout is not described in any primary source stays out until a source describes it. An undisclosed commercial interface goes under API.

Groups are navigation aids, not mutually exclusive technical claims. Most follow the readout mechanism; multimodality is not a group and is expressed through inputs.

| Group | Organizing feature |
| --- | --- |
| Precursors | Pre-Jev zero-shot models that take label or option text as input and return per-label probabilities |
| Decoder head | Decoder-only backbone with a trained decision head (slot, pointer, typed or scalar-score heads) replacing or bypassing the LM head |
| LM logit | Answers read from the language-model logits of option tokens or codes |
| Encoder | Bidirectional encoders and cross-encoders, e.g. per-option mask tokens or label-attention heads |
| Compact | Releases centered on small models or on-device/CPU inference |
| API | Commercial interfaces with undisclosed internals |

A hybrid is placed by its primary feature. For example, a small slot-head decoder released for on-device use goes under Compact only if its sources center on deployment; otherwise it stays under Decoder head. Compact and API are deployment groups. Inclusion does not establish that weights are available or that a model runs on every local device. Precursor cards require their own name, a primary source and their own evaluation.

## Inputs, outputs and interaction

- **T:** the text of the state (including JSON), always present. The question itself is always text.
- **I / A / V:** image, audio or video as part of the state. Listed only when the source documents them as inference inputs. Training-only data is not an inference input.
- **noul:** a yes/no question, answered with P(yes).
- **choice:** one of N options, answered with a probability per option.
- **score:** an ordinal scale, answered with level probabilities and an expected level.
- **systemone:** the source documents a request format compatible with `/v1/systemone`.
- **custom:** any other interface.

Every card's notes state two facts from its sources: the calibration method (for example temperature scaling or training against a proper scoring rule), or that the sources describe none; and how questions are processed, that is, whether several questions can be sent in one request and whether they are answered independently or jointly. Calibration is recorded, not required: a probability that the sources do not call calibrated is still listed.

Output sets summarize the family and list only question types the source documents. They do not promise all combinations for all variants. The readout mechanism, base model, whether the model was distilled from Jev outputs, the calibration method, maximum option count, context length, languages and caveats are described in the architecture sentence, notes and variants rather than as separate fields.

## Sources, dates, licenses and figures

Architecture and capability statements use linked papers, developer repositories, model cards and official documentation. Surveys, awesome lists and leaderboards are discovery aids only. Review levels distinguish abstracts, READMEs and other source types; they do not imply reproducing results or running model weights. Source dates mean arXiv v1 submission dates or explicitly dated announcements, not release dates. Hugging Face upload dates and repository commits are not release dates. Missing dates remain blank. Claims that cannot be tied to a primary source are left out rather than guessed.

The optional `license` field records code and weight licenses exactly as the developer's repository or model card states them, as reviewed on the source's `reviewed_on` date. A missing license field means it was not established, not that the model is unlicensed. Variant-specific terms belong in the notes.

Every card has a local image, chosen in this order:

1. **Source figure:** an architecture or overview figure from the paper, model card or official README. Sample outputs, benchmark plots and screenshots do not qualify.
2. **Source-based architecture diagram:** authored nodes and edges with section-level evidence. Official repository files such as `config.json` may support structural facts (head size, slot count, layer count), never behavioral claims.
3. **Input/output diagram:** for undisclosed internals, showing the state and typed question in and probabilities out.

Paper or developer figures retain attribution and their original download URL in [figure credits](../assets/architectures/CREDITS.md). Multi-panel figures and PDF excerpts preserve the technical content; figures drawn inline in arXiv HTML are cropped from the PDF. Third-party figures are included for architectural comparison and scholarly commentary and are not covered by the repository license; see the [figure notice](../assets/architectures/FIGURE_NOTICE.md).

## arXiv collection from 2026-09-15

The [collection](decision-arxiv-daily.md) screens every paper returned by a pinned arXiv API query first submitted **on or after 2026-09-15**, the date of the Jev announcement. The query is:

`abs:"Jev" OR abs:"System One" OR abs:"typed decision" OR abs:"decision model" OR ti:"calibrated decision" OR abs:"systemone"`

The [ledger](../data/decision-arxiv-daily.json) records the query, retrieval date, a checksum over every snapshot row, and a decision and reason for each paper. Matches from the "System 1/System 2 thinking" literature are expected and excluded as outside scope. Earlier work can be added later by lowering the threshold, which is a maintainer decision.

Screening runs in two passes. A first pass classifies every paper from its title and abstract; papers proposed for inclusion are then reviewed against the full paper, and only reviewed papers enter the catalog. Evaluation papers are excluded as `data-or-evaluation` but may be cited as sources on cards. Releases without an arXiv paper enter through the curated catalog. Repository links are checked against the paper, author-linked project pages or a matching author repository; `author-linked` means a GitHub source was identified, and `not-found` is a review result, not a claim that no code exists.

## Background

Zero-shot models that take label text as input and return per-label scores predate this class. Examples are entailment-based zero-shot text classification ([Yin et al., 2019](https://arxiv.org/abs/1909.00161)), the task-aware sentence representations of [Halder et al., 2020](https://aclanthology.org/2020.coling-main.285/) and [GLiClass](https://arxiv.org/abs/2508.07662), a lightweight generalist sequence classifier. Such models can be listed under Precursors when they meet the inclusion bar.

The catalog format, validation approach and figure policy are adapted from [Awesome Text-to-Image Architectures](https://github.com/gorkemgul/awesome-text-to-image-architectures) and [Awesome TTS Architectures](https://github.com/kadirnar/awesome-tts-architectures) (Apache-2.0). Model-level claims cite their own primary sources.

## Maintenance

[data/models.json](../data/models.json), [data/figures.json](../data/figures.json) and [the arXiv screening ledger](../data/decision-arxiv-daily.json) are the sources of truth. Run `python3 scripts/catalog.py --check` to verify the catalog offline. See [CONTRIBUTING.md](../CONTRIBUTING.md) for updates and corrections, and [model descriptions](model-descriptions.md) for the longer card texts.
