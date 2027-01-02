# Changelog

## 0.2.14

**Passport.** The note to the star in the table of the main capacities says how the number is obtained: by extrapolation of the law, with
the matrix computations performed with the BLAS library in a single thread. The passport of `pilot_gpt4o_v42` is published with this note;
its numbers and figures are the same. The other published passports keep their text.

**Commands.** `scripts/build_passport.py` and `scripts/verify.py` set one thread of BLAS, unless `OPENBLAS_NUM_THREADS` is set outside, so that
a passport is computed under the same condition on every machine. The laws and the formulas do not change.

## 0.2.13

**Measurements.** The passport of `pilot_qwen4_35b_a3b_v86` of `qwen/qwen4-35b-a3b` (5,144 answered points of 5,164) with the vocabulary
`v1_qwen4` is published in `passports/` without its points: the answers came from the API catalog of NVIDIA, whose NVIDIA API Trial
Terms of Service do not allow the generated content to be distributed. The model answered without reasoning. The context window of
the model is 1,048,576 tokens and the ceiling of an answer is 524,288 tokens; the longest text of the passport has 327,680 words.
The passport is computed by the code of 0.2.12, whose calculation this release does not change.

**Vocabularies.** The vocabulary `v1_qwen4`, the words of `v1_intersection` that are single tokens of the tokenizer of Qwen 4, without 54 obscene and offensive words that the model refuses to repeat, is published next to the
others with its build config in `config/vocab/`.

## 0.2.12

**Measurements.** The passport of `pilot_gpt4o_v42` of `gpt-4o-2024-08-06` (4,041 answered points of 4,083) with the vocabulary
`v1_intersection` is published in `passports/` without its points, although the terms of OpenAI allow them: the fit of the instruction
capacity `H` of this model is not determined by the data. Its likelihood is the same to three decimals for several values of the shape
parameter of the law, and the value that the optimizer returns depends on the number of BLAS threads, so a recomputation from the points
would not reproduce the numbers of the passport that lie beyond the measured loads. The point of 50% does not depend on it. The points
will be published when the calculation is made reproducible. The context window of the model is 128,000 tokens and the ceiling of an
answer is 16,384 tokens; the longest text of the passport has 10,240 words, the largest text whose answer the model can write. The
passport is computed by the code of 0.2.11, whose calculation this release does not change.

## 0.2.11

**Measurements.** The measurement `pilot_gpt5_4_mini_v59` of `gpt-5.4-mini-2026-03-17` (4,422 answered points of 4,570) with the vocabulary
`v1_intersection` is published in `artefacts/` with its points, which are split into eight files `points-001.jsonl.gz` … `points-008.jsonl.gz`
to stay under the size limit of a file on GitHub; `measurement.json` lists their checksums. The context window of the model is 272,000
tokens and the ceiling of an answer is 128,000 tokens; the longest text of the passport has 81,920 words. The answers came through the
OpenAI API, so their terms are those of the other OpenAI measurements ([license](README.md#license)). The passport is computed by the
code of 0.2.10, whose calculation this release does not change.

## 0.2.10

**Measurements.** The passport of `pilot_laguna_xs_2_1_v85` of `poolside/laguna-xs-2.1` (3,013 answered points) with the vocabulary
`v1_laguna` is published in `passports/` without its points: the answers came from the API catalog of NVIDIA, whose NVIDIA API Trial
Terms of Service do not allow the generated content to be distributed. The context window of the model is 262,144 tokens and the
ceiling of an answer is 131,072 tokens; the longest text of the passport has 20,480 words, where the model loses the structure of the
answer. The passport is computed by the code of 0.2.9, whose calculation this release does not change.

**Vocabularies.** The vocabulary `v1_laguna`, single tokens of the tokenizer of `poolside/Laguna-XS-2.1` (1,916 words), is published
next to the others with its build config in `config/vocab/`.

## 0.2.9

**Measurements.** The passport of `pilot_llama3_8b_it_v84` of `bartowski/Meta-Llama-3-8B-Instruct-GGUF/Meta-Llama-3-8B-Instruct-Q8_0.gguf` (2,393 answered points) with the vocabulary
`v1_intersection` is published in `passports/` without its points. The model is the 8-bit quantization Q8_0 of Meta Llama 3 8B Instruct
in the GGUF format, run on a GPU of Kaggle; its context window is 8,192 tokens, and the longest text of the passport has 5,120 words.
The points are not published: the Meta Llama 3 Community License does not say that the outputs of the model may be redistributed and
forbids using them to improve any other large language model (section 1.b.v). The passport is computed by the code of 0.2.8, whose
calculation this release does not change. Built with Meta Llama 3.

## 0.2.8

**Measurements.** The passport of `pilot_nemotron3_5_bolt_e4b_v82` of `nvidia/nemotron-3.5-bolt-e4b` (3,444 answered points) with the
vocabulary `v1_gemma4` is published in `passports/` without its points: the answers came from the API catalog of NVIDIA, whose NVIDIA
API Trial Terms of Service do not allow the generated content to be distributed. The endpoint had cut off 71 long answers; these
points were asked again under the same conditions with streamed answers, so every point of the passport has its answer. Of these 71
answers 49 ran to the limit of 32,768 tokens. The passport is computed by the code of 0.2.7, whose calculation this release does not
change.

**Licence.** The answers of `gpt-4o-mini-2024-07-18`, `gpt-4.1-mini-2025-04-14` and `gpt-5.4-nano-2026-03-17` are set apart from the
licence of the data: they may be used for checks of the passports and for research, not to develop AI models that compete with the
products and services of OpenAI (OpenAI Services Agreement, section 3.3(e)). The line "License" of these three passports and of every
new passport of a measurement through the OpenAI API says so. The numbers of the passports do not change.

**OpenAI client.** GPT-5.6 and GPT-6 Luna are called without the sampling parameters and with the reasoning effort `none`.

**Vocabulary.** The config of a vocabulary may have `excluded_words`, words that are left out of the vocabulary after all the filters.

## 0.2.7

**Measurements.** Two measurements are published: `pilot_gpt5_4_nano_v51` of `gpt-5.4-nano-2026-03-17` with the vocabulary
`v1_intersection` (5,633 answered points), its points in five numbered parts, and `pilot_ernie_5_5_flash_preview_v70` of
`baidu/ernie-5.5-flash-preview:free` with the vocabulary `v1_ernie` (4,113 answered points), its points in six numbered parts.
Two passports are published in `passports/` without their points: `pilot_nemotron3_5_super_vl_v61` of
`nvidia/nemotron-3.5-super-vl:free` (6,066 answered points) and `pilot_nemotron3_5_lightning_reasoning_v74` of
`nvidia/nemotron-3.5-lightning-30b-a3b` (2,800 answered points), both with the vocabulary `v1_nemotron`: their answers came from
endpoints that NVIDIA serves, the free endpoint on OpenRouter and its API catalog, whose NVIDIA API Trial Terms of Service do not
allow the generated content to be distributed. The model of `pilot_nemotron3_5_lightning_reasoning_v74` answered with its
reasoning on and at most 18,000 tokens of reasoning a request. The four passports are computed by the code of 0.2.6, which this
release does not change.

**Vocabularies.** The vocabulary `v1_ernie`, single tokens of the tokenizer of `baidu/ERNIE-5.5-Flash-Preview` (2,335 words),
is published with its build config and its reference.

## 0.2.6

**Synchronization.** The model of `P_sync` no longer adds the law of the density and the law of the number of rules: the two
loads act together, and the passport gives one grid "number of rules × density". A slice is a bin of the number of rules, its cells
stand over the density, and the form of the slices is chosen between a two-asymptote hyperbola with an own plateau of every slice and a
falling line shared by the slices, and the binary exponential. The law of the number of rules goes through the plateaus of the slices.
The level is the sum of the plateau of the length grid and the plateau of one rule, and the instruction capacity is the number of
rules at which the fall of that law reaches the level; a root past 2⁴⁰ rules is written as more than 10¹². `P_sync` is fitted with one
variance of the request shift for every model, so that the numbers of the models are comparable; the check against the median
request is not applied to it. The standard stress test is computed from the new model: the price of the rules is the fall of the law of
the number of rules, the price of the density the rest of the fall.

**H.** A length slice of the grid is determined by the rule of `P_sync`: at least two cells, and the level of the slice seen in one of them. The law
of the levels goes through the determined slices, the others are named with their reason. The fits of `H` and `F` are unchanged.

**Document.** The passport opens with how it was made - the model, the days of the purchase and of the build, the points, the tokens, the cost,
the trials, the licence - and with one table of the main capacities, each with its error, before the standard stress test; the zero point, the
level and the capacities with their intervals and by the bins stand in the part for a specialist. The stress test is two tables. The formulas are written
as mathematics, each on a line of its own with a legend and a table of its parameters. The bins are in the text: every axis and every grid has its table
of the bounds of the bins, the requests, the value after the correction and the law; the groups of the variance of the request shift have their bounds. The
figures are drawn after the shift correction only, the plateaus of the grids with them; `P_sync` has the figure of the slices of the grid "number of rules ×
density" and of the law of the number of rules. The PDF has its own template.

**Passport data.** `format_version` 4: the section `P_sync` has the laws `rules_grid` and `rules_plateau`, the shifts `delta_VS` and `delta_M`, the
bins `rules_grid` and `rules_slices` and the `reference_cell`; the bins of the axes have `lower`, `upper` and `points` (the requests in the bin), the cells `s_words`
or `rules` and `density`; the groups of the variance have `bounds`; the slices of `H` have `determined`. A capacity may have the status `beyond_range`. The passport has
`conditions` and `built`; `verify` does not compare the facts of the build. The description of a measurement may have `purchased`, the days of the purchase.
The saved fit has `format_version` 2.

**Passports.** The seven published passports are rebuilt, and the descriptions of the published measurements have the days of the purchase. The numbers of `P_sync`
change for every model; the fits of `H` and `F` are those of 0.2.5, and the law of the levels of `H` changes for the models with undetermined slices.

## 0.2.5

**Alignment.** The anchors - pairs of an answer line and a text line taken for one and the same line - are found by the
background words of the lines. Lines are compared in the canonical form. An answer line is recognized by the strongest evidence
that exists: a text line equal to it; otherwise a text line with the same skeleton - the line with the left-hand words of the
rules masked - where more than half of the places agree, as after a wrong replacement; otherwise a text line of the same length
that keeps every background word of the answer line on its place, with more than half of the places agreeing, as after a
misfire. Of all recognized pairs the anchors are the longest chain that goes forward both in the text and in the answer - the
longest common subsequence of the standard comparison of texts, with the equality of lines judged by these rules; of equal
chains, the one with the earlier answer lines. Before, only exactly equal lines were anchors, so a line with one wrong
replacement lost its anchor, and an answer that rewrote the text several times could be matched by a later, cleaner pass. The
gaps between anchors are decided as before.

**Trials.** A trial of `P_sync` is a word of the text: a word standing on its place is a success, a word without a place is a
failure on its own word number. A word the model wrote beyond the text is no trial of any quantity. Before, every such word was
a failure of `P_sync` numbered by the next word of the text, so an answer that rewrote the text many times put thousands of
failures into one cell of the grid, where an ordinary answer puts ten or twenty. Now `P_sync = (n₊ + n₋)/(n₊ + n₋ + n_del)`,
and a point has as many trials of `P_sync` as its text has words.

**Speed.** The alignment of the 5172 answers of GPT-4o mini takes 39.2 s on one process instead of 68.7 s, and the trials of `F`
are counted on the arrays of the alignment, about twenty times faster. The hot loops of the validator are compiled by numba
when it is installed - the exact versions of `requirements.txt` include it, or `pip install "iec[numba]"`; without numba the
same loops run as plain Python with the same result, slower, and a warning advises to install it.

**Passports.** The seven published passports are rebuilt. The numbers of `P_sync` change for every model; those of `H` and `F`
change a little where the model rewrote the text. The format of the passport data is that of 0.2.4.

**Checks.** `verify` does not compare the number of steps of a fit: it is the path of the optimizer, not its result, and a fit
near its stopping rule takes a step more or less on another machine with the same numbers. The check of GPT-4.1 mini on the
Linux runner stopped the fit of `P_sync` one step later than the published passport.

## 0.2.4

**Passport.** The standard stress test replaces the measure of the density. The task has the density 0.5 and one rule per 50
words of the text and grows, text and rules together, until the combined error of the last word of the text, `1 − P_sync·H`
(the rule word lost its place or was replaced wrong), reaches one half for the median request. The section `stress_test` gives
that task in words and rules; the structure of the errors of the last word per 100 combined errors, synchronization and
replacements, and the misfires on background words over them; for every kind of error its share over the text and the
influence of length, density and rules; and the combined error over the text, every number with its 95% interval by the delta
method ([stress test](docs/08-stress-test.md)). The capacity rows `density_odds_factor` and the field `density_loss_at_one` are
removed.

**Passport data.** `format_version` 3: every section with laws publishes `law_covariance`, the parameters of its laws and their
covariance, and the passport has the section `stress_test`. The laws, the levels and the capacities of the published passports
are those of 0.2.3.

**Document.** `passport.md` opens with the capacities of the three quantities and the standard stress test, before the sections
of the quantities. The seven published passports are rebuilt; their laws and numbers are unchanged.

## 0.2.3

**Measurements.** The points of `pilot_nemotron3_5_lightning_v43` and `pilot_nemotron3_nano_omni_30b_a3b_reasoning_v45` are
no longer published, and their passports move to `passports/` next to that of `pilot_nemotron3_ultra_550b_a55b_v60`: the
answers of the three Nemotron models came from the free endpoints that NVIDIA serves on OpenRouter, whose NVIDIA API Trial
Terms of Service do not allow the generated content to be distributed. The passports, statistics of the answers, stay.
The README gives the instruction capacity of `H` of `pilot_nemotron3_ultra_550b_a55b_v60` as its passport does, 17.0
(15.8–18.1); release 0.2.2 rounded the lower bound twice.

## 0.2.2

**Measurements.** The measurement `pilot_gpt4_1_mini_v56` of `gpt-4.1-mini-2025-04-14` with the vocabulary
`v1_intersection` (6,961 answered points) is published, its points in four numbered parts. The passport of
`pilot_nemotron3_ultra_550b_a55b_v60` of `nvidia/nemotron-3-ultra-550b-a55b:free` with the vocabulary `v1_nemotron`
(6,702 answered points) is published in `passports/` without its points: the answers came from the free endpoint that
NVIDIA serves on OpenRouter, whose NVIDIA API Trial Terms of Service do not allow the generated content to be distributed.

**Commands.** `build_passport.py --save-fits <file>` also writes the saved fit of a passport, the fits of its three
quantities; `--from-fits <file>` computes the passport from it in seconds, to the last digit that of the full build. The
passport goes in two stages, the fits and the laws over them ([data format](docs/06-data-format.md#saved-fit)).

**Checks.** `verify` compares the record of a candidate form that a law did not choose by the name of the form alone: a
fit at the edge of its convergence converged on one machine and not on another, and the check of a published measurement
failed although the chosen law and its numbers agreed. An approximation of the spread whose hyperbola runs flat over its
groups is published as the line: the `A` and `x₀` of such a hyperbola are not determined and came out differently on
different machines. This changes the approximation of the spread of `F` by the text length of
`pilot_gemini3_5_flash_lite_v58`; no law and no capacity changes.

## 0.2.1

The passport chooses and fits its laws anew. The points of the published measurements are the same, and their passports are
recomputed.

**Laws.** Every law takes the form with the smallest `QAIC = χ²/ĉ + 2k` among the candidates of its block, and a replacement no
longer needs a margin of 10. The established form, the first of the block, wins a tie; an alternative with a parameter held on a
bound of its range does not replace it. `ĉ` is the smallest `χ²` per degree of freedom among the converged forms, not below one.
The slices of the grids of `P_sync` and `H` choose their form in the same way among the two-asymptote hyperbola, the slanted
hyperbola and the binary exponential: the curve is shared by the slices, and every slice has its own level `μ_v`. A point of a law
weighs `1/(σᵢ² + τ²)`: `σᵢ²` is its own variance and `τ²` the scatter of the points beyond their own variances, by the estimate of
DerSimonian and Laird around the candidate with the smallest `χ²` per degree of freedom; the errors are still carried by the full
covariance. The amplitude of the exponential and of the binary exponential and the slope of the slanted hyperbola take either
sign, so a law can rise along its axis. The simple hyperbola `c + A/x` is no longer a candidate: every law defines the level of
its block at the zero of its abscissa, and that hyperbola has its pole there.

**Spread.** A quantity fitted with the variance by the load is checked against the median request of the data on the axes
constant within a request. When the variance turns a bin to the other side of the reference bin beyond the error of the
comparison, the quantity is fitted with one variance, and the passport names the bins (`SPREAD_AGAINST_DATA`).

**Capacities.** A capacity beyond the largest floating-point number is `null` in `passport_data.json` and "more than 10³⁰⁸" in the
text. The fatigue capacity of `P_sync` is none when the full law of the grid stays above zero up to 2⁴⁰ words, as when its plateau
rises with the length faster than its slices fall; before, the end of the search stood in its place.

**Passport data.** `passport_data.json` has `format_version` 2: the law of the slices of a grid is a law with its chosen form, its
shared parameters and the record of its candidates.

**Checks.** The checks of a reader recompute every published measurement in a job of its own, so that every one fits the time
limit of a job, and a failed recomputation shows the end of its log.

**Measurements.** The points of the five published measurements are the same; their passports are recomputed by this version.

## 0.2.0

The instrument now reads an answer by the alignment of places and describes behavior and degradation by three
quantities instead of one outcome.

**Answer validation.** A validator that matched an answer line by line is replaced by an alignment by places. Skipped pieces
of text, returns, repeats, glued and split lines are now seen and counted in words. Words that matched by chance after the
model lost its text are no longer counted as successes ([answer validation](docs/04-answer-validation.md)). The alignment
works on numeric arrays and whole matrices, so a badly damaged answer takes seconds instead of minutes, with the same result.

**Three quantities.** One outcome, a right replacement on a rule word, is replaced by `P_sync`, the answer word stands against
its reference word; `H`, a rule word on its place is replaced correctly; `F`, a background word on its place gets the replacement
of a rule. The formula `P_correct = P_sync · [π · H + (1 − π) · (1 − F)]` combines them. The passport now shows the behavior and
degradation not only of the words a rule covers but also of the background words.

**Models and laws.** Every quantity has its own model, laws, level and capacities ([passport model](docs/05-passport-model.md)):
`P_sync` — model VS-PM; `H` — model VS-PMR with an exponent on the slices of the grid; `F` — model V-(s/v)-PM. All answered points
enter the fit, so the area of analysis and the laws of the collapse of the answer are gone: the loss of the place is `P_sync`. The new
laws are in [empirical laws](docs/07-empirical-laws.md). The law of the density of `H` is a two-slope hyperbola, a hyperbola on two
slanted asymptotes of any slope: the profile of the density can fall from a top to both sides or rise at one end, and the slanted
hyperbola with a horizontal asymptote stays among its alternatives. Its shift is the law at `p = 2⁻¹⁰`.

**The spread by the load.** The fit is now a GLMM with heterogeneous random-intercept variance: the variance of the shift of a request depends on the load, `ln σ_j = z_j·γ`, with the free bins of the
length, the density and the number of rules; the fit finds it together with the coefficients and falls back on one variance if it does
not converge. The passport has a new part: the variance by the groups
of the three axes, with its table and figures.

**Capacities.** The measure of the density, `e^(−P̂(1))` - how many times the full density multiplies the odds of an error,
below one when it lowers them - replaces the guaranteed capacities; for `F` it is a conditional quantity, because a text has no background words at full density.
All three quantities have the instruction and the fatigue capacities and the measure of the density. The fatigue capacity of
`P_sync` is the root of the full law of its grid at a density going to zero. All capacities are taken at the level 0.5: there the threshold of the logit of the median request is zero whatever the spread, so the capacities do not depend on it.

**The passport standard.** One fit, one rule of the laws and one set of capacities for every model. The Newton step of the GLMM
takes the total derivative of the likelihood, with the moving nodes of the quadrature, and the moduli of the eigenvalues; a group
of the spread pushed to its lower bound is merged with its neighbour. Every law goes through every bin with a coefficient, and a
bin leaves a law only as an outlier: farther than three standard deviations of the residuals from their median, by the
procedure of astropy. Every block has its established form; an alternative - the line, the hyperbola, the slanted hyperbola or
the exponential - replaces it only when it is better by more than 10 of `QAIC = χ²/ĉ + 2k`. A call that does not fit the time
limit is retried once with 600 s, and an answer without a word is asked once more; a second failure is `api_error` with the code
of its reason, and the passport skips the empty answers of the measurements bought before.
A spelling term in the model of `F` was tested and is not in the passport: it barely moves the fit and takes
out of the law of the number of rules what adding a rule really does to a text.

**Measurement.** The measurement `pilot_gpt4o_mini_v55` with 5,172 answered points replaces `pilot_gpt4o_mini_v34`: its points are a part of the
new measurement, and the new points were measured for the new quantities. Four more measurements are published: `pilot_gemini3_5_flash_lite_v58`
of `gemini-3.5-flash-lite` with the vocabulary `v1_gemini35fl` (3,788 answered points), `pilot_gemini3_1_flash_lite_v57` of
`gemini-3.1-flash-lite` with the vocabulary `v1_gemma4` (5,336 answered points), `pilot_nemotron3_5_lightning_v43` of
`nvidia/nemotron-3.5-lightning:free` with the vocabulary `v1_nemotron` (4,753 answered points) and
`pilot_nemotron3_nano_omni_30b_a3b_reasoning_v45` of `nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free` with the vocabulary
`v1_nemotron` (3,695 answered points).

**Commands.** `build_passport.py` and `verify.py` work with the new passport: `passport_data.json` has a new composition, and the tolerance
of `verify` is measured anew. `measure_point.py` prints the counts of the alignment. The protocol version is `0.2`: the prompt and the text
are those of `0.1`, and the point records have the same format. `build_passport.py` and `verify.py` take the forms of the laws from
`config/passport_laws.yaml` (`--laws`), `build_passport.py` takes the plan of the figures from `config/passport_figures.yaml`
(`--figures`), and both compute in a pool of processes (`--workers`, one per processor by default) with the same result as in one
process. `passport_data.json` carries its `format_version`. Both commands read the points of a measurement from `points.jsonl.gz`
or from its numbered parts `points-001.jsonl.gz`, `points-002.jsonl.gz` and so on, in the order of their numbers: points that would
make one file larger than the 100 MiB limit of a file on GitHub are kept in parts, as those of `pilot_gemini3_5_flash_lite_v58` and
`pilot_gemini3_1_flash_lite_v57`.

**Code.** The package is a tree of folders by responsibility, every folder with a README. The forms of the laws of the passport
are a collection of their own, and `config/passport_laws.yaml` assigns a form to every block of every quantity; the figures are
drawn by kinds of figures, and `config/passport_figures.yaml` says which figures every quantity gets. Files are written whole or
not at all, through a temporary file and a rename. The telemetry of the bench goes to a file, the console or OpenTelemetry
(`pip install "iec[opentelemetry]"`). `poetry.lock` holds the versions of `requirements.txt` and `requirements-test.txt` for
Poetry, and the checks of a reader run on every push.

**Vocabularies.** Three vocabularies for other families of models are published next to `v1_intersection`: `v1_nemotron`, `v1_gemma4` and
`v1_gemini35fl`, with their build configs in `config/vocab/`. The tokenizers `hfjson` and `gemini_count` are in the package, and `build_vocab.py`
writes the reference of a version, so anyone can rebuild a vocabulary and compare its hash with the reference ([vocabulary](docs/02-vocabulary.md)).

**The article.** The article arXiv:2610.36095 describes version 0.1.0; the tag `v0.1.0` reproduces its numbers.
