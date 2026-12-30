# IEC — instruction capacity of language models

IEC measures how the quality of a language model's answer declines as the load grows, and which errors appear along the way. The
model replaces words in a text without meaning by a list of simple independent rules such as "lake → stone", and a program checks
every replacement. The load is the size and the composition of such a task: the length of the text, the number of rules, the share
of words that must be replaced.

The repository holds seventeen passports of sixteen models and the code that computes them. For the models of OpenAI, Google and Baidu all
the answers are published as well, except those of GPT-4o, which follow in a later release (see the passports without points): one command recomputes any of these passports, without calling the model.

## Model passports

A passport describes a model by laws, that is, by formulas that compute the quality of the answer from the load. The table gives
three characteristics derived from these laws. All the models were measured under one protocol.

- **Instruction capacity** is the number of rules at which the quality of the replacements falls to one half. Only the list of rules
  grows; the other loads stay at their starting point: a text of 20 words, a word at the start of the answer.
- **Point of 50%** is the size of a task in which the text and the list of rules grow together: one rule per 50 words, half of the
  words to be replaced. At this point the probability of an error on the last word of the text reaches 50%.
- **Structure of the errors** is how many of 100 errors at the point of 50% belong to each kind. Loss of synchronization: a word is
  missing from the answer or is out of place. Wrong replacement: the word is in its place, but its rule is applied wrongly.

**How to read the table.** The capacity and the point of 50% mark the boundary at which half of the results are wrong. A task that
needs a correct answer has to be smaller, and the laws of the passport show by how much. Compare models within one column. The number
of rules at the point of 50% cannot be compared with the capacity: the capacity adds up the contributions of all the rules of the
list, while the point of 50% concerns the last word alone. This is why GPT-5.4 nano, whose capacity of 8.1 rules is the second smallest after that of Llama 3 8B Instruct, 5.6 rules, is
still eighth of seventeen by the size of the task at the point of 50%, counting from the largest. The structure of the errors shows how
a model fails, not which model is better. The uncertainties of the numbers are in the passport: click the name of a model to open it.

| Model | Instruction capacity, rules | Point of 50%, words / rules | Structure of the errors, %: loss of synchronization / wrong replacement |
|---|--:|--:|--:|
| [GPT-4o](passports/pilot_gpt4o_v42/passport.md) | 395 | 3,124 / 62 | 100 / 0 |
| [GPT-4o mini](artefacts/pilot_gpt4o_mini_v55/passport.md) | 36.6 | 1,078 / 22 | 93 / 7 |
| [GPT-4.1 mini](artefacts/pilot_gpt4_1_mini_v56/passport.md) | 24.8 | 2,688 / 54 | 98 / 2 |
| [GPT-5.4 nano](artefacts/pilot_gpt5_4_nano_v51/passport.md) | 8.1 | 2,543 / 51 | 13 / 87 |
| [GPT-5.4 mini](artefacts/pilot_gpt5_4_mini_v59/passport.md) | 32.4 | 4,068 / 81 | 94 / 6 |
| [Gemini 3.1 Flash Lite](artefacts/pilot_gemini3_1_flash_lite_v57/passport.md) | 20.1 | 3,097 / 62 | 82 / 18 |
| [Gemini 3.5 Flash Lite](artefacts/pilot_gemini3_5_flash_lite_v58/passport.md) | 14.4 | 560 / 11 | 1 / 99 |
| [ERNIE 5.5 Flash Preview](artefacts/pilot_ernie_5_5_flash_preview_v70/passport.md) | 37.5 | 12,343 / 247 | 26 / 74 |
| [Nemotron 3 Ultra](passports/pilot_nemotron3_ultra_550b_a55b_v60/passport.md) | 16.9 | 3,603 / 72 | 56 / 44 |
| [Nemotron 3 Nano Omni](passports/pilot_nemotron3_nano_omni_30b_a3b_reasoning_v45/passport.md) | 34.3 | 164 / 3 | 1 / 99 |
| [Nemotron 3.5 Super VL](passports/pilot_nemotron3_5_super_vl_v61/passport.md) | 88.6 | 1,346 / 27 | 2 / 98 |
| [Nemotron 3.5 Lightning](passports/pilot_nemotron3_5_lightning_v43/passport.md) | 10.0 | 199 / 4 | 18 / 82 |
| [Nemotron 3.5 Lightning, with reasoning](passports/pilot_nemotron3_5_lightning_reasoning_v74/passport.md) | 17.2 | 1,271 / 25 | 36 / 64 |
| [Nemotron 3.5 Bolt E4B](passports/pilot_nemotron3_5_bolt_e4b_v82/passport.md) | 63.7 | 2,381 / 48 | 89 / 11 |
| [Llama 3 8B Instruct](passports/pilot_llama3_8b_it_v84/passport.md) | 5.6 | 634 / 13 | 14 / 86 |
| [Laguna XS 2.1](passports/pilot_laguna_xs_2_1_v85/passport.md) | 10.9 | 1,677 / 34 | 13 / 87 |
| [Qwen 4 35B A3B](passports/pilot_qwen4_35b_a3b_v86/passport.md) | 18.3 | 8,517 / 170 | 49 / 51 |

The numbers are those of release 0.2.13 of this repository. Nemotron 3.5 Lightning has two passports, without reasoning and with it. Llama 3 8B Instruct is the 8-bit quantization Q8_0 of the model in the GGUF format, run on a GPU of Kaggle; its context window is 8,192 tokens. Laguna XS 2.1 of Poolside has a context window of 262,144 tokens; the longest text of its passport has 20,480 words, where the model loses the structure of the answer. GPT-5.4 mini of OpenAI has a context window of 272,000 tokens; the longest text of its passport has 81,920 words. GPT-4o is the version `gpt-4o-2024-08-06` with a context window of 128,000 tokens and an answer of at most 16,384 tokens, so the longest text of its passport has 10,240 words, the largest text whose answer the model can write; its capacity of 395 rules continues the law beyond the measured loads, with an interval from 33 to 4,747 rules, and the point of 50% is the number to compare. Qwen 4 35B A3B of Alibaba answered without reasoning; it has a context window of 1,048,576 tokens and an answer of at most 524,288 tokens, and the longest text of its passport has 327,680 words; the model loses the place of a word in the answer at about 40,000 words.

## Support the project

Instruction Capacity (IEC) is an independent research project that I run on my own. Its goal is an open catalog of passports of language
models, all studied under one protocol, so that their capabilities and limits can be compared objectively.

An experimental study of one model takes roughly 50–300 million tokens. So far all the measurements have run on free API quotas, and the
availability of these quotas limits the pace of the project.

I will be grateful for any support that helps extend the catalog:

- access to an API or unused token quotas;
- computing resources for studying open-weight models;
- funding for the experiments;
- other kinds of help with the project.

### A study of your model

If your company develops a language model or uses one in its products, I am ready to study it free of charge. Each new model widens the
comparison and has scientific value for the project.

The experiments require access to the model. You will be the first to receive its passport, and the decision to publish the results is yours.

All models are studied under one protocol, whatever the kind and the amount of support.

### Contact

Proposals to collaborate, to study a model or to support the project are welcome by email, at
[kutomanov.hennadii@gmail.com](mailto:kutomanov.hennadii@gmail.com?subject=Instruction%20Capacity) or
[hkutomanov@gmail.com](mailto:hkutomanov@gmail.com?subject=Instruction%20Capacity),
or in the Issues section of this repository.

Please do not send API keys or passwords. We will agree separately on a safe way to provide access.

<a name="article"></a>

## Articles

H. Kutomanov. *Instruction Capacity: Behavior and Degradation of Language Models under
Controlled Load.* arXiv:2610.36095, 2026. [arXiv page](https://arxiv.org/abs/2610.36095) ·
[PDF](articles/instruction-capacity.pdf)

It introduces the instruction capacity and the method of measuring it.
The article describes version 0.1.0 of the instrument; the tag `v0.1.0` of this repository
reproduces its numbers, and [Version 0.2.13](#version-0213) below says what this version changes.

H. Kutomanov. *Degradation of Language Models under Controlled Load: Synchronization, Rule Execution and Misfires on the
Background.* arXiv:2611.27404, 2026. [arXiv page](https://arxiv.org/abs/2611.27404)

It separates the errors into three kinds and gives the passports of seven models, built by version 0.2.

## Citation

If you use the instrument or the passports, please cite the articles.

```bibtex
@article{kutomanov2026instruction,
  title         = {Instruction Capacity: Behavior and Degradation of Language Models under Controlled Load},
  author        = {Kutomanov, Hennadii},
  year          = {2026},
  eprint        = {2610.36095},
  archivePrefix = {arXiv},
  primaryClass  = {cs.LG}
}

@article{kutomanov2026degradation,
  title         = {Degradation of Language Models under Controlled Load: Synchronization, Rule Execution and Misfires on the Background},
  author        = {Kutomanov, Hennadii},
  year          = {2026},
  eprint        = {2611.27404},
  archivePrefix = {arXiv},
  primaryClass  = {cs.LG}
}
```

## About the instrument

IEC studies the behavior and degradation of a language model under controlled load. The load
is set by the simplest independent instructions a program can check: *replace word A with
word B*. A task gives the model a list of such rules and a text without meaning, made of words
from a fixed vocabulary; the model rewrites the text. Each kind of load is set separately: the
text length, the word position in the answer, the replacement density (the share of words in
the text that must be replaced), the number of rules and the position of a rule in the list.
The answer is aligned with the reference by places, and three quantities are counted on the words
of the text: `P_sync`, a word of the text stands on its place in the answer; `H`, a rule word on
its place is replaced correctly; `F`, a background word on its place gets the replacement of a
rule. Every such word is a Bernoulli trial. From many trials a statistical model recovers the laws by which each
quantity depends on each kind of load. The laws and the parameters derived from them with
uncertainties — the instruction capacity (the IEC), the fatigue capacity and the standard stress
test, the size of a task of typical proportions at which the last word fails in half of the cases
and what its errors consist of — form the **passport** of the model under measurement, together
with the way the spread of difficulty between requests depends on the load.

This repository is the public part of the instrument, version 0.2.13. With it you can

- recompute the passports of the published measurements from their points and check that the
  published files are intact and reproducible;
- rebuild the vocabulary of the published measurements and check it against its reference;
- measure points on your own model and compute its passport.

The points of the published measurement were chosen by an adaptive planning technology
developed by the author: it decides **which points to measure** from the results of the points
already measured. This technology is the closed part of the instrument and is not disclosed:
neither its design nor its rules for choosing points are published. A passport does not depend
on it: it is computed from the published points alone, whoever chose them, so every number of a
published passport can be checked without the closed part.

## Quick start: recompute a published passport

Python 3.11 or newer.

```bash
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt    # the exact library versions the passports were checked with
pip install --no-deps .

python scripts/build_passport.py artefacts/pilot_gpt4o_mini_v55 --out-dir my_passport
python scripts/verify.py artefacts/pilot_gpt4o_mini_v55
```

The exact versions include numba, which compiles the hot loops of the validator; without it the validator runs slower with
the same result.

`requirements.txt` pins every library to the version in which the published passports were
recomputed; `pyproject.toml` gives the ranges the code is written against. With other versions
the recomputation may differ in the last digits, which is what the tolerance of `verify` is for.

`poetry.lock` holds the same versions for Poetry: `poetry install --with test` builds the same
environment and installs the package.

`build_passport.py` reads the published points (`points.jsonl.gz`, or its numbered parts
`points-001.jsonl.gz`, `points-002.jsonl.gz` and so on when one file would exceed the 100 MiB limit of a
file on GitHub) and the description of the
measurement (`measurement.json`), aligns every answer, writes `passport_data.json`, `passport.md`
and the figures of the three quantities into `my_passport/` and prints the capacities it computed.
The numbers equal the published `artefacts/pilot_gpt4o_mini_v55/passport_data.json` up to the rounding of
floating-point arithmetic. `verify.py` runs four checks and prints `RESULT: PASSED`: the SHA-256 of
the files listed in `measurement.json`; the vocabulary against its reference; the rule list and the
source text of every point rebuilt from its seeds; the passport recomputed from the points against
the published one, within the [tolerance of computation](docs/05-passport-model.md#9-verification).
The model is not called; a recomputation takes a few minutes and runs a process per processor,
which `--workers` changes; the result is the same with any number of processes. `--save-fits fits.json`
also keeps the fits of the three quantities in a file, and `--from-fits fits.json` recomputes the laws,
the capacities and the document from it in seconds, for instance after a change of
`config/passport_laws.yaml` ([data format](docs/06-data-format.md#saved-fit)).

## Published measurements

| Measurement | Model | Points | Trials of `P_sync` · `H` · `F` | Instruction capacity of `H` at q = 0.5, rules: by law · binned |
|---|---|---|---|---|
| [`pilot_gpt4o_mini_v55`](artefacts/pilot_gpt4o_mini_v55/passport.md) | `gpt-4o-mini-2024-07-18` | 5,172 | 15,078,260 · 1,152,598 · 10,212,207 | 36.6 (33.0–40.7) · 35.5 |
| [`pilot_gemini3_5_flash_lite_v58`](artefacts/pilot_gemini3_5_flash_lite_v58/passport.md) | `gemini-3.5-flash-lite` | 3,788 | 37,963,300 · 7,895,143 · 24,229,266 | 14.4 (13.2–15.7) · 12.9 |
| [`pilot_gemini3_1_flash_lite_v57`](artefacts/pilot_gemini3_1_flash_lite_v57/passport.md) | `gemini-3.1-flash-lite` | 5,336 | 49,493,180 · 4,320,726 · 25,717,845 | 20.1 (16.6–24.5) · 16.4 |
| [`pilot_gpt4_1_mini_v56`](artefacts/pilot_gpt4_1_mini_v56/passport.md) | `gpt-4.1-mini-2025-04-14` | 6,961 | 48,872,410 · 3,834,716 · 37,034,621 | 24.8 (22.8–27.0) · 22.0 |
| [`pilot_gpt5_4_nano_v51`](artefacts/pilot_gpt5_4_nano_v51/passport.md) | `gpt-5.4-nano-2026-03-17` | 5,633 | 77,492,890 · 6,416,234 · 27,779,001 | 8.1 (7.5–8.8) · 8.1 |
| [`pilot_gpt5_4_mini_v59`](artefacts/pilot_gpt5_4_mini_v59/passport.md) | `gpt-5.4-mini-2026-03-17` | 4,422 | 75,038,620 · 3,579,363 · 61,774,452 | 32.4 (26.1–40.3) · 25.2 |
| [`pilot_ernie_5_5_flash_preview_v70`](artefacts/pilot_ernie_5_5_flash_preview_v70/passport.md) | `baidu/ernie-5.5-flash-preview:free` | 4,113 | 85,723,560 · 8,345,568 · 55,011,896 | 37.5 (32.4–43.5) · 35.9 |

Intervals are 95%. The measurement of `gpt-4o-mini-2024-07-18` is the evidence base of the
[empirical laws](docs/07-empirical-laws.md). The directory of every measurement holds the points, the description,
the passport (`passport_data.json`, `passport.md`, `figures/`) and `passport.pdf` — the same passport as a PDF.

### What each request carried

Every request is one user message with the prompt of the task: no system text, no tools. The table gives what the adapter
of each model sends. The `generation` field of a `measurement.json` lists the settings of the series (temperature 0,
top-p 1, seed 20260907, the ceiling of the answer); it is the configuration, not always the request.

| Model | Endpoint | Temperature · top-p | Seed | Reasoning | Ceiling of the answer, tokens |
|---|---|---|---|---|--:|
| `gpt-4o-mini-2024-07-18` | OpenAI Chat Completions | 0 · 1 | 20260907 | the model does not reason | 16,384 |
| `gpt-4.1-mini-2025-04-14` | OpenAI Chat Completions | 0 · 1 | 20260907 | the model does not reason | 32,768 |
| `gpt-5.4-nano-2026-03-17` | OpenAI Chat Completions | not sent: the gpt-5 family rejects both and sets them itself | 20260907 | `reasoning_effort: "none"` | 128,000 |
| `gpt-5.4-mini-2026-03-17` | OpenAI Chat Completions | not sent: the gpt-5 family rejects both and sets them itself | 20260907 | `reasoning_effort: "none"` | 128,000 |
| `gemini-3.5-flash-lite` | Google `generateContent` | 0 · 1 | 20260907 | `thinkingLevel: "minimal"`, the lowest level | 65,536 |
| `gemini-3.1-flash-lite` | Google `generateContent` | 0 · 1 | 20260907 | `thinkingLevel: "minimal"`, the lowest level | 65,536 |
| `baidu/ernie-5.5-flash-preview:free` | OpenRouter | 0 · 1 | 20260907 | `reasoning: {"effort": "none"}` | 921,600 |

The ceiling of ERNIE is 90% of its context window. OpenAI describes the seed as best-effort determinism. A call that
returned no answer is a point with the status `api_error`: it stays in the published points and is not counted among the
answered points of the table above.

Ten passports are published without their points in `passports/`. Eight of them are passports of models whose answers were generated through
endpoints that NVIDIA serves, the free endpoints on OpenRouter and its API catalog, and the NVIDIA API Trial Terms of Service
of these endpoints do not allow the generated content to be distributed; six of them are passports of Nemotron models, one is the passport of Laguna XS 2.1 of Poolside and one is the passport of Qwen 4 35B A3B of Alibaba. The ninth is the passport of Llama 3 8B Instruct, built with Meta Llama 3: the Meta Llama 3 Community License
does not say that the outputs of the model may be redistributed and forbids using them to improve any other large language model (section 1.b.v). The tenth is the passport of GPT-4o of OpenAI, whose answers may be published: its points stay unpublished for now, because the fit of the instruction capacity `H` of this model is not determined by the data. The likelihood of the fit is the same to three decimals for several values of the shape parameter of the law, and the value that the optimizer returns depends on the number of BLAS threads (38.5 with two or four threads, 39.9 with one, 49.9 with eight), so that a recomputation from the points would not reproduce the numbers of the passport that lie beyond the measured loads. The point of 50% does not depend on it (62.4–62.5 rules). The points will follow when the calculation is made reproducible. These passports cannot be recomputed from
published points.

| Passport | Model | Points | Trials of `P_sync` · `H` · `F` | Instruction capacity of `H` at q = 0.5, rules: by law · binned |
|---|---|---|---|---|
| [`pilot_nemotron3_5_lightning_v43`](passports/pilot_nemotron3_5_lightning_v43/passport.md) | `nvidia/nemotron-3.5-lightning:free` | 4,753 | 15,128,220 · 590,450 · 8,874,561 | 10.0 (7.9–12.6) · 7.1 |
| [`pilot_nemotron3_nano_omni_30b_a3b_reasoning_v45`](passports/pilot_nemotron3_nano_omni_30b_a3b_reasoning_v45/passport.md) | `nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free` | 3,695 | 14,277,800 · 829,924 · 7,690,262 | 34.3 (29.7–39.5) · 34.9 |
| [`pilot_nemotron3_ultra_550b_a55b_v60`](passports/pilot_nemotron3_ultra_550b_a55b_v60/passport.md) | `nvidia/nemotron-3-ultra-550b-a55b:free` | 6,702 | 58,000,300 · 3,591,444 · 41,866,494 | 16.9 (15.8–18.1) · 16.5 |
| [`pilot_nemotron3_5_super_vl_v61`](passports/pilot_nemotron3_5_super_vl_v61/passport.md) | `nvidia/nemotron-3.5-super-vl:free` | 6,066 | 87,360,050 · 12,558,466 · 72,834,908 | 88.6 (86.0–91.3) · 84.7 |
| [`pilot_nemotron3_5_lightning_reasoning_v74`](passports/pilot_nemotron3_5_lightning_reasoning_v74/passport.md) | `nvidia/nemotron-3.5-lightning-30b-a3b` | 2,800 | 7,740,200 · 672,002 · 4,091,629 | 17.2 (14.2–20.8) · 14.8 |
| [`pilot_nemotron3_5_bolt_e4b_v82`](passports/pilot_nemotron3_5_bolt_e4b_v82/passport.md) | `nvidia/nemotron-3.5-bolt-e4b` | 3,444 | 16,331,620 · 878,052 · 13,948,524 | 63.7 (40.6–100) · at least 64 |
| [`pilot_laguna_xs_2_1_v85`](passports/pilot_laguna_xs_2_1_v85/passport.md) | `poolside/laguna-xs-2.1` | 3,013 | 14,216,780 · 1,901,795 · 7,041,329 | 10.9 (7.2–16.4) · 8.7 |
| [`pilot_qwen4_35b_a3b_v86`](passports/pilot_qwen4_35b_a3b_v86/passport.md) | `qwen/qwen4-35b-a3b` | 5,144 | 105,891,420 · 3,912,571 · 37,718,251 | 18.3 (15.2–22.0) · 18.1 |
| [`pilot_llama3_8b_it_v84`](passports/pilot_llama3_8b_it_v84/passport.md) | `bartowski/Meta-Llama-3-8B-Instruct-GGUF/Meta-Llama-3-8B-Instruct-Q8_0.gguf` | 2,393 | 2,179,520 · 373,899 · 1,544,228 | 5.6 (4.5–6.9) · 3.3 |
| [`pilot_gpt4o_v42`](passports/pilot_gpt4o_v42/passport.md) | `gpt-4o-2024-08-06` | 4,041 | 16,481,880 · 2,244,160 · 10,611,196 | 395 (33–4,747) · — |

The model of `pilot_nemotron3_5_lightning_reasoning_v74` answered with its reasoning on and at most 18,000 tokens of
reasoning a request. This is a condition of the measurement, and a comparison of this passport with the others keeps it in
view.

## Measure your own model

A point is one call of the model. Six numbers fix its task together with the vocabulary: `D`
(distinct words of the text), `n` (occurrences of each word), `m` (rules) and the seeds
`seed_rules`, `seed_text`, `seed_order` ([task construction](docs/03-task-construction.md)).

```bash
export OPENAI_API_KEY=...          # or put the key into a .env file
python scripts/measure_point.py --model gpt-4o-mini-2024-07-18 --tokenizer gpt-4o-mini \
    --max-tokens 16384 --context-window 128000 --response-ceiling 16384 \
    --D 16 --n 5 --m 8 --seed-rules 1 --seed-text 2 --out my_points.jsonl
```

The command builds the task, checks the limits of the model before the call, calls the model,
appends the record of the point to `my_points.jsonl` and prints the counts of the alignment of its
answer. A dry run of the whole chain without a network or a key: `--provider mock --model echo
--max-tokens 4096` (the mock model echoes the prompt back, so its record is not a measurement).

To compute the passport of your model:

1. choose the points: a model fits a free coefficient per cell of its grid and per bin of its axes,
   and the bins and weights come from the points you give ([passport model](docs/05-passport-model.md));
2. measure them, one record per point;
3. make a measurement directory with the records compressed by gzip as `points.jsonl.gz` and a
   `measurement.json` ([data format](docs/06-data-format.md));
4. run `python scripts/build_passport.py <directory>`.

The bundled adapter speaks the OpenAI API. Another provider is one adapter class and one entry
in the provider registry ([`src/iec/model_client/`](src/iec/model_client/README.md)).

## The vocabulary

`assets/vocab/v1_intersection.json` holds 2220 English words, each a single token for the
tokenizers of gpt-4o, gpt-4o-mini, gpt-3.5-turbo and Qwen2.5 ([vocabulary](docs/02-vocabulary.md)).
Six more vocabularies are built by the same pipeline for other families of models:
`v1_nemotron`, `v1_gemma4`, `v1_gemini35fl`, `v1_ernie`, `v1_laguna` and `v1_qwen4`.

```bash
python scripts/verify_vocab.py                         # the file matches its reference
python scripts/build_vocab.py --assets-dir my_vocab    # rebuild it from the corpora
python scripts/build_vocab.py --config config/vocab/v1_nemotron.yaml --assets-dir my_vocab
```

A rebuild prints the hash of the vocabulary: it must equal the hash in
`assets/vocab/<vocab_id>.reference.yaml`. The rebuild downloads the NLTK corpora and the tokenizer
files on first use. A vocabulary read from the count of a Gemini model needs `GEMINI_API_KEY`.

## Version 0.2.13

This is the second version of the instrument, release 0.2.13. The first, 0.1.0, is the version the
article describes; the tag `v0.1.0` of this repository holds it and reproduces the numbers of the
article. Release 0.2.13 publishes the passport of Qwen 4 35B A3B without its points; the calculation of a passport is that of 0.2.12, which this release does not change. Release 0.2.12 publishes the passport of GPT-4o without its points, for the reason given with the table of the passports without points; the calculation of a passport is that of 0.2.11, which this release does not change. Release 0.2.11 publishes the measurement of GPT-5.4 mini with its points; the calculation of a passport is that of 0.2.10, which this release does not change. Release 0.2.10 publishes the passport of Laguna XS 2.1 without its points; the calculation of a passport is that of 0.2.9, which this release does not change. Release 0.2.9 publishes the passport of Llama 3 8B Instruct without its points; the calculation of a passport is that of 0.2.8, which this release does not change. Release 0.2.8 published the passport of Nemotron 3.5 Bolt E4B without its points and set the
answers generated through the OpenAI API apart from the licence of the rest of the data
([license](#license)); the calculation of a passport is that of 0.2.6, and the numbers of the other
passports do not change ([changelog](CHANGELOG.md)). Release 0.2.7 published the measurements of
GPT-5.4 nano and ERNIE 5.5 Flash Preview and, without their points, the passports of Nemotron 3.5
Super VL and Nemotron 3.5 Lightning with its reasoning on; the code is that of 0.2.6, by which the
four passports are computed ([changelog](CHANGELOG.md)). Release 0.2.6 changed the model of the
synchronization: the number of rules and the density act on `P_sync`
together, so they form one grid, the law of the number of rules goes through the plateaus of its slices, and the level
and the instruction capacity of `P_sync` come from that law; `P_sync` has one variance of the request shift for every
model, so that the models are comparable ([passport model](docs/05-passport-model.md)). A passport opens with how it was
made, the main capacities with their errors and the standard stress test as tables; then come the formulas as
mathematics, the tables of all the bins with their bounds and the figures after the correction. The seven passports are
rebuilt ([changelog](CHANGELOG.md)). Release 0.2.5 changed how the anchors of lines are found and how `P_sync` is counted. An
answer line now stands on a text line by its background words, and of all such pairs the anchors
are the longest chain going forward in both texts ([answer validation](docs/04-answer-validation.md));
a trial of `P_sync` is a word of the text, and a word the model wrote beyond the text is no trial.
Before, an answer that rewrote the text many times put thousands of failures into one cell of the
grid. The alignment is faster, and the seven passports are rebuilt ([changelog](CHANGELOG.md)).
Release 0.2.4 replaced the measure of the density by the standard stress test
([stress test](docs/08-stress-test.md)): at the density 0.5 and one rule per 50 words of the text the
task grows until the combined error of the last word, a lost place or a wrong replacement of a rule
word, reaches one half for the median request, and the passport gives the size of that task, the
structure of its errors and the influence of the loads on every kind of them, with 95% intervals.
Every section of a quantity publishes the covariance of the parameters of its laws, from which the
stress test takes its intervals; the laws, levels and
capacities of the passports are those of 0.2.3. Release 0.2.3 removed the points of Nemotron 3.5
Lightning and Nemotron 3 Nano Omni 30B A3B Reasoning, whose answers the terms of their endpoints do
not allow to distribute, and kept their passports in `passports/`. Release 0.2.2 published the measurement of GPT-4.1 mini and the passport of
Nemotron 3 Ultra 550B A55B without its points, keeps the fits of a passport in a file so that a change of the laws
recomputes it in seconds, and checks a published measurement so that a fit at the edge of its
convergence does not decide the check. Release 0.2.1 corrected how the passport of 0.2.0 chooses and fits its laws: every law takes
the form with the smallest `QAIC` among its candidates, the slices of the grids choose their form too,
a point of a law weighs `1/(σᵢ² + τ²)`, the amplitudes and slopes of the curves take either sign, a
quantity whose variance by the load turns a bin against the median request of the data is fitted with
one variance, and a capacity beyond the largest floating-point number is written as such. The points of
the published measurements are those of 0.2.0, and their passports are recomputed.

Version 0.2 keeps the task: the prompt, the text, the vocabulary `v1_intersection` and the format
of the point records are those of 0.1.0, and the protocol version is `0.2`. It changes how an answer
is read and what the passport describes:

- **Reading of an answer.** Version 0.1.0 matched an answer with the reference line by line; version
  0.2 aligns it by places, so skipped pieces of text, returns, repeats, glued and split lines are seen
  and counted in words ([answer validation](docs/04-answer-validation.md)).
- **Quantities.** Version 0.1.0 counted one outcome, a right replacement on a rule word; version 0.2
  counts three, `P_sync`, `H` and `F`, which combine as `P_correct = P_sync · [π · H + (1 − π) · (1 − F)]`.
- **Models and laws.** Every quantity has its own model, laws, level and capacities
  ([passport model](docs/05-passport-model.md), [empirical laws](docs/07-empirical-laws.md)). The
  loss of the place in the text is `P_sync`, so the laws of the collapse of the answer are gone.
- **Spread of request difficulty.** Version 0.1.0 had one variance of the shift of a request. In
  version 0.2 the model is a GLMM with heterogeneous random-intercept variance: the variance depends on
  the load of the request, its text length, density and number of rules, and its groups are a part
  of the passport; `P_sync` keeps one variance for every model.
- **Capacities.** All three quantities have the instruction and the fatigue capacities, taken at
  the level 0.5, where they do not depend on the spread of request difficulty; the guaranteed
  capacities of 0.1.0 are gone. The standard stress test describes how the model fails a task of
  typical proportions: the size of the task at which the last word fails in half of the cases and
  the structure of the errors there.
- **One standard of the passport.** Every law goes through every bin with a coefficient, each bin
  weighing `1/(σᵢ² + τ²)`; a bin leaves a law only as an outlier beyond three standard deviations of
  the residuals (the procedure of astropy). Every law takes the form with the smallest
  `QAIC = χ²/ĉ + 2k` among the candidates of its block, and the established form of the block wins a
  tie ([passport model](docs/05-passport-model.md)). A call that does not fit the time limit is retried
  once with twice the limit, an answer without a word once; a second failure is `api_error` with the
  code of its reason.
- **Measurements, vocabularies, commands.** The published measurement of GPT-4o mini is new and
  contains the points of the measurement of 0.1.0; the measurements of Gemini 3.5 Flash Lite,
  Gemini 3.1 Flash Lite and GPT-4.1 mini are published with it, and the passports of Nemotron 3.5
  Lightning, Nemotron 3 Nano Omni 30B A3B Reasoning and Nemotron 3 Ultra 550B A55B without their points. Three more vocabularies are published with their build configs and
  tokenizers. `build_passport.py` and `verify.py` work with the new `passport_data.json`.

The numbers of a passport of version 0.2 are not those of the article: the answer is read differently and
the quantities are others. The full list of changes is in the [CHANGELOG](CHANGELOG.md).

## Documentation

1. [Instruction capacity: the unit and the experiment](docs/01-instruction-capacity.md)
2. [The vocabulary](docs/02-vocabulary.md)
3. [Task construction](docs/03-task-construction.md)
4. [Answer validation](docs/04-answer-validation.md)
5. [The passport model](docs/05-passport-model.md)
6. [Data format](docs/06-data-format.md)
7. [Empirical laws](docs/07-empirical-laws.md)
8. [The standard stress test](docs/08-stress-test.md)

## Repository layout

```text
src/iec/        the package; every folder has a README
requirements.txt, requirements-test.txt, poetry.lock   exact library versions (runtime, test runner)
scripts/        measure_point.py, build_passport.py, verify.py, build_vocab.py, verify_vocab.py
tests/          tests of the package, mirroring src/iec/; tests/speed/ times the long operations
config/         vocab.yaml and vocab/ - how the vocabularies are built; passport_laws.yaml and
                passport_figures.yaml - the forms of the laws and the figures of the passport;
                observability.yaml - the telemetry of the bench
assets/vocab/   the vocabularies and their references
artefacts/      the published measurements
passports/      the passports published without their points
articles/       the article as a PDF
docs/           the method
.github/        the checks of a reader on every push
CHANGELOG.md    what changed between versions
```

Tests: `pip install -r requirements-test.txt`, then `python -m pytest`. Tests that call a live
provider or download tokenizer files are marked `network`, and the timing tests of the long
operations are marked `speed`; both are excluded by default.

## License

- Code — `src/`, `scripts/`, `tests/`, `config/`, `pyproject.toml`: MIT License, see
  [LICENSE](LICENSE).
- Data and documents — `artefacts/` (except the answers of the OpenAI models, see below), `passports/`,
  `articles/`, `assets/vocab/`, `docs/`, this README: Creative
  Commons Attribution 4.0 International, see [LICENSE-CC-BY-4.0.txt](LICENSE-CC-BY-4.0.txt).
- The vocabulary is derived from the CMU Pronouncing Dictionary and WordNet; their notices are
  in [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md). The corpora are not redistributed: the
  build code downloads them through NLTK.
- The model answers in `artefacts/` are published here as part of the data. Those of
  `gpt-4o-mini-2024-07-18`, `gpt-4.1-mini-2025-04-14`, `gpt-5.4-nano-2026-03-17` and `gpt-5.4-mini-2026-03-17` were generated through the OpenAI API: under OpenAI's terms for API
  customers the customer owns the output (OpenAI Services Agreement, section 4.1), but the output may not be used to
  develop AI models that compete with the products and services of OpenAI (section 3.3(e)). These answers are
  therefore not under CC BY 4.0: they are published for checks of the passports and for research, not for training
  such models. Those of
  `gemini-3.5-flash-lite` and `gemini-3.1-flash-lite` were generated through the Gemini API: under
  the Gemini API Additional Terms of Service, Google won't claim ownership over generated content
  (section "Use of Generated Content"). Those of `baidu/ernie-5.5-flash-preview:free` were generated through the free
  endpoint that Baidu Qianfan serves on OpenRouter: under the Baidu AI Cloud International Product and Service Terms,
  outputs generated through its AI services constitute the content of the customer (section 3A.2).
- The answers of the Nemotron models, of Laguna XS 2.1 and of Qwen 4 35B A3B are not published. They were generated through endpoints that NVIDIA serves, the free
  endpoints on OpenRouter and its API catalog, and the NVIDIA API Trial Terms of Service of these endpoints do not allow the
  generated content to be distributed (section 4.2). Their passports, which hold statistics of the answers and no answer, are
  in `passports/`.
- The answers of GPT-4o are not published yet, for the reason given with the table of the passports without points.
- The answers of Llama 3 8B Instruct are not published. The Meta Llama 3 Community License does not say that the outputs of the
  model may be redistributed and forbids using them to improve any other large language model (section 1.b.v). Its passport,
  which holds statistics of the answers and no answer, is in `passports/`. Built with Meta Llama 3.
