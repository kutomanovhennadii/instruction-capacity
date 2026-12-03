# Passport of `nvidia/nemotron-3-ultra-550b-a55b:free`

## How this passport was made

| Condition | Value |
|---|---|
| Model | `nvidia/nemotron-3-ultra-550b-a55b:free`, provider openrouter |
| Points purchased | from 2026-10-28 to 2026-11-15 |
| Passport built | 2026-12-03 by IEC 0.2.6 |
| Points | 6,895: 6,702 answered, 5 with an empty answer, 188 with a failed call |
| Tokens | 68,574,425 of the prompts, 110,912,885 of the answers; 5 points have no counter |
| Cost | the tariff is not recorded |
| Trials | 58,000,300 of synchronization, 3,591,444 of replacements, 41,866,494 of background |
| Generation | temperature 0, top-p 1, seed 20260907, at most 65,536 tokens of an answer |
| Context window | 1,000,000 tokens |
| Tokenizer | nvidia/NVIDIA-Nemotron-3-Ultra-550B-A55B-BF16 |
| Protocol | 0.2 |
| Vocabulary | `v1_nemotron`, sha256:f9c79f1c8cb8e26b… |
| Measurement | `pilot_nemotron3_ultra_550b_a55b_v60` |
| License | the passport and the data: CC BY 4.0; the code: MIT |

The method is described in `docs/05-passport-model.md` of the repository.

## The main capacities

The instruction capacity is how many rules the model holds: at this number of rules the quality falls to one half. The fatigue capacity is how many words of the answer it holds: at this word the quality falls to one half.

|  | Instruction capacity, rules | Fatigue capacity, words |
|---|---|---|
| Synchronization: a word stands on its place | not determined | 49,032 ± 11,037 \* |
| Replacements: a rule word is replaced correctly | 16.9 ± 1.1 | 41,274 ± 5,032 \* |
| Background: no false replacements | (1.4 ± 9.7)·10¹⁶ \* | (1.1 ± 2.4)·10¹⁰ \* |

\* The number continues its law beyond the measured loads. An error larger than the number means that the capacity is known only roughly; its 95% interval stands in the section of the quantity.

## The standard stress test

The point of 50%: the task at which the combined error of the last word reaches one half for the median request.

| Quantity | Value |
|---|---|
| Text length, words | 3603 ± 145 |
| Number of rules | 72.1 ± 2.9 |
| Combined error of the last word, % | 50 |
| Combined error over the text for the median request, % | 19.1 ± 0.8 |

The errors at the point and the influence of the loads, by the kinds of errors. The errors of the background stand over the 100 errors; the influence is per 100 errors of the kind at the last word.

|  | Synchronization | Replacements | Background |
|---|---|---|---|
| Share of 100 errors at the point | 55.9 ± 5.5 | 44.1 ± 5.5 | 1.6 ± 0.4 |
| Errors over the text, % | 7.8 ± 0.8 | 13.1 ± 1.3 | 0.4 ± 0.1 |
| Influence of length | 50.5 ± 3.2 | 62.5 ± 2.3 | 42.6 ± 2.6 |
| Influence of density | 51.7 ± 3.3 | −0.5 ± 3.1 | 42.9 ± 2.7 |
| Influence of the number of rules | −2.2 ± 1.1 | 38.0 ± 3.1 | 14.5 ± 2.9 |

### How the test is defined

The standard stress test describes how a model behaves as the complexity of a task with fixed proportions of the load increases step by step. The complexity increases until the probability of an error on the last word of the text reaches 50%. The density of replacements in the test is 0.5, and the text has one rule per 50 words: with $m$ rules the text has $T = 50\,m$ words and $D = 2\,m$ distinct words, each of them repeated 25 times. The length of the text and the number of rules increase together, keeping these proportions.

The point of 50% is set by the combined error of the last word of the median request:

$$E = 1 - P_{\mathrm{sync}}\cdot H = 0.5$$

- $P_{\mathrm{sync}}$ — the probability that the word keeps its place in the text;
- $H$ — the conditional probability that the replacement is made correctly on a kept place.

False replacements of background words do not enter the definition of the point, but they are measured at the point found.

The influence of each load is set by its price in the logit of the probability of the correct outcome of the last word. The influence keeps its sign: a negative value means that the load lowers the probability of an error of that kind. The three shares of the influence sum to 100; when the total price of the loads is zero or less, the influence is not defined. In the synchronization the number of rules and the density act together: the price of the rules is the fall of the law of the number of rules, and the price of the density the rest of the fall. The mean share of errors over the text is computed over all its words for the median request. Every number has a 95% confidence interval by the delta method; the parameters of the three quantities are taken independent, since the passport has no covariances between its sections.

## The formula

$$P_{\mathrm{correct}} = P_{\mathrm{sync}}\cdot\left[\pi\,H + (1 - \pi)(1 - F)\right]$$

- $P_{\mathrm{sync}}$ — the probability that a word of the text stands on its place;
- $H$ — the probability that a rule word on its place is replaced correctly;
- $F$ — the probability of a misfire on a background word on its place;
- $\pi = m/D$ — the replacement density: $m$ rules on $D$ distinct words.

The formula is the way to combine the three quantities: it has no law and no capacity of its own.

### The zero point and the level of the capacities

The zero point of a capacity is a text of 20 words, the start of the answer, the density at the maximum of its law (for $P_{\mathrm{sync}}$, the vanishing density) and one rule; every other axis of the capacity is set by its definition.

The capacities are taken at the level 0.5. At it the share of successes over all requests and the success of the median request reach one half at the same logit, zero, whatever the variance of the request shift: a capacity is the load at which the laws bring the logit of the median request to zero, and it does not depend on that variance.

## P_sync: a word of the text stands on its place

### The fit

| Fact | Value |
|---|---|
| Model | VS-MP |
| Weights of the requests | by the cube V × P × M |
| Method | GLMM with homogeneous random-intercept variance: one variance of the shift for all requests |
| Variance of the request shift, common to all requests | 9.55 ± 0.82 |
| Requests | 6,647 |
| Trials | 58,000,300 |
| Failures | 12,543,473 |
| Parameters | 153 |
| Removed bins | V1·S1, V1·S2, V2·S2, V3·S1, V3·S2, V3·S3, V3·S4, V4·S1, V5·S1, V7·S1 |

### The laws of the length grid

**The law of the length slices.** A binary exponential, chosen by the smallest QAIC among 3 forms; $\chi^2 = 67.5$ over 80 cells.

$$\eta_v(\ell) = \mu - A\cdot 2^{\gamma \ell}$$

- $\eta_v(\ell)$ — the logit of a success of a word on its place in the slice of a text length;
- $\ell = \log_2 s$ — the binary logarithm of the word number $s$ in the answer;
- $\mu$ — the own level of the slice, the plateau of its curve at $s \to 0$, in the table of the slices.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $A$ | the amplitude of the change | 0.80 ± 0.24 |
| $\gamma$ | the exponent of the change per unit of the abscissa | 0.32 ± 0.03 |

**The law of the plateau.** A line, chosen by the smallest QAIC among 3 forms; $\chi^2 = 3.7$ over 10 slices.

$$\mu(u) = a + b\,u$$

- $\mu(u)$ — the plateau of the length slices;
- $u = \log_2(v/20)$ — the binary logarithm of the text length $v$ counted from 20 words.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $a$ | the value of the law at the zero of the abscissa | 19.19 ± 1.72 |
| $b$ | the slope | −0.65 ± 0.19 |

### The laws of the grid of the number of rules and the density

**The law of the slices of the number of rules.** A binary exponential, chosen by the smallest QAIC among 2 forms; $\chi^2 = 62.0$ over 73 cells.

$$\eta_m(x) = \mu - A\cdot 2^{\gamma x}$$

- $\eta_m(x)$ — the logit of the contribution of the number of rules and the density, relative to the reference cell;
- $x = \log_2(p/2^{-10})$ — the binary logarithm of the density $p = m/D$ counted from $2^{-10}$;
- $\mu$ — the own plateau of the slice of the number of rules, the level at the vanishing density, in the table of the slices.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $A$ | the amplitude of the change | 3.42 ± 0.92 |
| $\gamma$ | the exponent of the change per unit of the abscissa | 0.25 ± 0.03 |

**The law of the number of rules.** A line, chosen by the smallest QAIC among 3 forms; $\chi^2 = 1.5$ over 9 slices.

$$M(x) = a + b\,x$$

- $M(x)$ — the plateau of the slices of the number of rules;
- $x = \log_2 m$ — the binary logarithm of the number of rules $m$.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $a$ | the value of the law at the zero of the abscissa | 12.69 ± 1.74 |
| $b$ | the slope | 0.11 ± 0.05 |

### The level

$$\alpha = \delta_{VS} + \delta_M$$

- $\alpha$ — the level of the quantity, the logit at the zero point of the loads;
- $\delta_{VS}$ — the shift of the length grid: the law of the plateaus at the zero of its axis;
- $\delta_M$ — the shift of the grid of the number of rules and the density: the law of the plateaus of the slices at one rule.

| Term | Value ± half-width |
|---|---|
| $\alpha$ | 31.88 ± 1.87 |
| $\delta_{VS}$ | 19.19 ± 1.72 |
| $\delta_M$ | 12.69 ± 1.74 |

### The capacities

| Capacity | q | By the law | By the bins |
|---|---|---|---|
| instruction capacity, rules | 0.5 | none: the law gives no root | at least 256, reserve left 31.19 |
| fatigue capacity, words | 0.5 | 49,032 (39,149–61,410), continuation of the law | - |

The instruction capacity is the number of rules at which the law of the number of rules, the law of the plateaus of the slices of the grid of the number of rules and the density, brings the logit to zero, and next to it the walk along those plateaus; by the law it is none when that law does not fall over its slices within its 95% interval, and more than 10¹² when its root lies past 2⁴⁰ rules. The fatigue capacity is the word at which the full law of the length grid at one rule and the vanishing density reaches zero, on a text of the same length: by the curve of the law, as for $H$.

### The bins after the correction

#### The cells of the length grid

| Cell | Text from | Text to | Word from | Word to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|---|---|
| V1·S1 | 1 | 20 | 1 | 10 | 12 | excluded | — |
| V1·S2 | 1 | 20 | 11 | 20 | 12 | excluded | — |
| V2·S1 | 21 | 40 | 1 | 10 | 75 | −2.66 ± 2.32 | −1.95 |
| V2·S2 | 21 | 40 | 11 | 20 | 75 | excluded | — |
| V2·S3 | 21 | 40 | 21 | 40 | 75 | −2.31 ± 2.41 | −3.01 |
| V3·S1 | 41 | 80 | 1 | 10 | 43 | excluded | — |
| V3·S2 | 41 | 80 | 11 | 20 | 43 | excluded | — |
| V3·S3 | 41 | 80 | 21 | 40 | 43 | excluded | — |
| V3·S4 | 41 | 80 | 41 | 80 | 43 | excluded | — |
| V4·S1 | 81 | 160 | 1 | 10 | 183 | excluded | — |
| V4·S2 | 81 | 160 | 11 | 20 | 183 | −2.14 ± 2.33 | −3.82 |
| V4·S3 | 81 | 160 | 21 | 40 | 183 | −2.55 ± 1.77 | −4.27 |
| V4·S4 | 81 | 160 | 41 | 80 | 183 | −3.87 ± 1.64 | −4.84 |
| V4·S5 | 81 | 160 | 81 | 160 | 183 | −4.30 ± 1.72 | −5.56 |
| V5·S1 | 161 | 320 | 1 | 10 | 275 | excluded | — |
| V5·S2 | 161 | 320 | 11 | 20 | 275 | −4.72 ± 1.89 | −4.42 |
| V5·S3 | 161 | 320 | 21 | 40 | 275 | −3.43 ± 1.78 | −4.87 |
| V5·S4 | 161 | 320 | 41 | 80 | 275 | −6.09 ± 1.51 | −5.44 |
| V5·S5 | 161 | 320 | 81 | 160 | 275 | −6.64 ± 1.35 | −6.16 |
| V5·S6 | 161 | 320 | 161 | 320 | 275 | −7.08 ± 1.35 | −7.06 |
| V6·S1 | 321 | 640 | 1 | 10 | 394 | −5.00 ± 2.24 | −4.44 |
| V6·S2 | 321 | 640 | 11 | 20 | 394 | −5.63 ± 1.77 | −5.05 |
| V6·S3 | 321 | 640 | 21 | 40 | 394 | −5.53 ± 1.57 | −5.51 |
| V6·S4 | 321 | 640 | 41 | 80 | 394 | −5.84 ± 1.46 | −6.08 |
| V6·S5 | 321 | 640 | 81 | 160 | 394 | −5.89 ± 1.45 | −6.79 |
| V6·S6 | 321 | 640 | 161 | 320 | 394 | −7.91 ± 1.41 | −7.68 |
| V6·S7 | 321 | 640 | 321 | 640 | 394 | −9.72 ± 1.30 | −8.79 |
| V7·S1 | 641 | 1,280 | 1 | 10 | 653 | excluded | — |
| V7·S2 | 641 | 1,280 | 11 | 20 | 653 | −6.67 ± 2.12 | −5.65 |
| V7·S3 | 641 | 1,280 | 21 | 40 | 653 | −6.35 ± 1.52 | −6.11 |
| V7·S4 | 641 | 1,280 | 41 | 80 | 653 | −6.87 ± 1.54 | −6.68 |
| V7·S5 | 641 | 1,280 | 81 | 160 | 653 | −6.25 ± 1.37 | −7.39 |
| V7·S6 | 641 | 1,280 | 161 | 320 | 653 | −8.60 ± 1.36 | −8.28 |
| V7·S7 | 641 | 1,280 | 321 | 640 | 653 | −10.96 ± 1.32 | −9.39 |
| V7·S8 | 641 | 1,280 | 641 | 1,280 | 653 | −11.89 ± 1.31 | −10.77 |
| V8·S1 | 1,281 | 2,560 | 1 | 10 | 730 | −3.27 ± 3.33 | −5.72 |
| V8·S2 | 1,281 | 2,560 | 11 | 20 | 730 | −4.47 ± 4.45 | −6.33 |
| V8·S3 | 1,281 | 2,560 | 21 | 40 | 730 | −7.60 ± 1.52 | −6.79 |
| V8·S4 | 1,281 | 2,560 | 41 | 80 | 730 | −7.45 ± 1.41 | −7.36 |
| V8·S5 | 1,281 | 2,560 | 81 | 160 | 730 | −8.09 ± 1.47 | −8.07 |
| V8·S6 | 1,281 | 2,560 | 161 | 320 | 730 | −8.45 ± 1.42 | −8.96 |
| V8·S7 | 1,281 | 2,560 | 321 | 640 | 730 | −11.02 ± 1.42 | −10.07 |
| V8·S8 | 1,281 | 2,560 | 641 | 1,280 | 730 | −12.73 ± 1.41 | −11.46 |
| V8·S9 | 1,281 | 2,560 | 1,281 | 2,560 | 730 | −13.33 ± 1.40 | −13.16 |
| V9·S1 | 2,561 | 5,120 | 1 | 10 | 1,173 | −7.69 ± 1.75 | −6.34 |
| V9·S2 | 2,561 | 5,120 | 11 | 20 | 1,173 | −6.66 ± 1.63 | −6.95 |
| V9·S3 | 2,561 | 5,120 | 21 | 40 | 1,173 | −8.23 ± 1.69 | −7.40 |
| V9·S4 | 2,561 | 5,120 | 41 | 80 | 1,173 | −8.10 ± 1.62 | −7.97 |
| V9·S5 | 2,561 | 5,120 | 81 | 160 | 1,173 | −7.69 ± 1.50 | −8.68 |
| V9·S6 | 2,561 | 5,120 | 161 | 320 | 1,173 | −9.08 ± 1.44 | −9.58 |
| V9·S7 | 2,561 | 5,120 | 321 | 640 | 1,173 | −11.91 ± 1.43 | −10.69 |
| V9·S8 | 2,561 | 5,120 | 641 | 1,280 | 1,173 | −13.47 ± 1.43 | −12.07 |
| V9·S9 | 2,561 | 5,120 | 1,281 | 2,560 | 1,173 | −14.72 ± 1.42 | −13.79 |
| V9·S10 | 2,561 | 5,120 | 2,561 | 5,120 | 1,173 | −15.44 ± 1.43 | −15.91 |
| V10·S1 | 5,121 | 10,240 | 1 | 10 | 1,337 | −7.15 ± 1.78 | −6.95 |
| V10·S2 | 5,121 | 10,240 | 11 | 20 | 1,337 | −7.79 ± 2.18 | −7.55 |
| V10·S3 | 5,121 | 10,240 | 21 | 40 | 1,337 | −7.89 ± 1.74 | −8.01 |
| V10·S4 | 5,121 | 10,240 | 41 | 80 | 1,337 | −7.74 ± 1.58 | −8.58 |
| V10·S5 | 5,121 | 10,240 | 81 | 160 | 1,337 | −8.48 ± 1.60 | −9.29 |
| V10·S6 | 5,121 | 10,240 | 161 | 320 | 1,337 | −9.07 ± 1.59 | −10.18 |
| V10·S7 | 5,121 | 10,240 | 321 | 640 | 1,337 | −12.08 ± 1.50 | −11.29 |
| V10·S8 | 5,121 | 10,240 | 641 | 1,280 | 1,337 | −13.47 ± 1.48 | −12.68 |
| V10·S9 | 5,121 | 10,240 | 1,281 | 2,560 | 1,337 | −14.52 ± 1.47 | −14.40 |
| V10·S10 | 5,121 | 10,240 | 2,561 | 5,120 | 1,337 | −15.91 ± 1.46 | −16.55 |
| V10·S11 | 5,121 | 10,240 | 5,121 | 10,240 | 1,337 | −17.65 ± 1.45 | −19.13 |
| V11·S1 | 10,241 | 20,480 | 1 | 10 | 1,139 | −10.56 ± 4.04 | −7.58 |
| V11·S2 | 10,241 | 20,480 | 11 | 20 | 1,139 | −10.56 ± 4.04 | −8.19 |
| V11·S3 | 10,241 | 20,480 | 21 | 40 | 1,139 | −10.56 ± 4.04 | −8.65 |
| V11·S4 | 10,241 | 20,480 | 41 | 80 | 1,139 | −10.75 ± 3.76 | −9.22 |
| V11·S5 | 10,241 | 20,480 | 81 | 160 | 1,139 | −10.90 ± 3.57 | −9.93 |
| V11·S6 | 10,241 | 20,480 | 161 | 320 | 1,139 | −10.99 ± 3.42 | −10.82 |
| V11·S7 | 10,241 | 20,480 | 321 | 640 | 1,139 | −11.39 ± 2.97 | −11.93 |
| V11·S8 | 10,241 | 20,480 | 641 | 1,280 | 1,139 | −11.77 ± 2.33 | −13.32 |
| V11·S9 | 10,241 | 20,480 | 1,281 | 2,560 | 1,139 | −13.80 ± 1.80 | −15.04 |
| V11·S10 | 10,241 | 20,480 | 2,561 | 5,120 | 1,139 | −15.81 ± 1.62 | −17.19 |
| V11·S11 | 10,241 | 20,480 | 5,121 | 10,240 | 1,139 | −18.86 ± 1.52 | −19.86 |
| V11·S12 | 10,241 | 20,480 | 10,241 | 20,480 | 1,139 | −21.38 ± 1.51 | −23.06 |
| V12·S1 | 20,481 | 40,960 | 1 | 10 | 688 | −8.93 ± 3.60 | −8.21 |
| V12·S2 | 20,481 | 40,960 | 11 | 20 | 688 | −8.93 ± 3.60 | −8.82 |
| V12·S3 | 20,481 | 40,960 | 21 | 40 | 688 | −8.93 ± 3.60 | −9.27 |
| V12·S4 | 20,481 | 40,960 | 41 | 80 | 688 | −8.93 ± 3.60 | −9.84 |
| V12·S5 | 20,481 | 40,960 | 81 | 160 | 688 | −9.41 ± 3.64 | −10.55 |
| V12·S6 | 20,481 | 40,960 | 161 | 320 | 688 | −11.12 ± 3.86 | −11.45 |
| V12·S7 | 20,481 | 40,960 | 321 | 640 | 688 | −9.74 ± 3.54 | −12.56 |
| V12·S8 | 20,481 | 40,960 | 641 | 1,280 | 688 | −10.59 ± 3.58 | −13.94 |
| V12·S9 | 20,481 | 40,960 | 1,281 | 2,560 | 688 | −14.73 ± 1.86 | −15.66 |
| V12·S10 | 20,481 | 40,960 | 2,561 | 5,120 | 688 | −18.62 ± 1.91 | −17.81 |
| V12·S11 | 20,481 | 40,960 | 5,121 | 10,240 | 688 | −20.96 ± 1.66 | −20.49 |
| V12·S12 | 20,481 | 40,960 | 10,241 | 20,480 | 688 | −24.67 ± 1.52 | −23.81 |
| V12·S13 | 20,481 | 40,960 | 20,481 | 40,960 | 688 | −27.62 ± 1.52 | −27.73 |

#### The plateaus of the length slices

| Slice | Text, words from | Text, words to | Cells | Level ± half-width | Law | Note |
|---|---|---|---|---|---|---|
| 1 | 21 | 40 | 2 | −0.67 ± 1.79 | −0.65 |  |
| 2 | 81 | 160 | 4 | −0.55 ± 1.38 | −1.92 |  |
| 3 | 161 | 320 | 5 | −2.59 ± 1.13 | −2.52 |  |
| 4 | 321 | 640 | 7 | −3.32 ± 1.16 | −3.15 |  |
| 5 | 641 | 1,280 | 7 | −4.25 ± 1.20 | −3.76 |  |
| 6 | 1,281 | 2,560 | 9 | −4.74 ± 1.30 | −4.43 |  |
| 7 | 2,561 | 5,120 | 10 | −5.40 ± 1.38 | −5.05 |  |
| 8 | 5,121 | 10,240 | 11 | −5.37 ± 1.48 | −5.66 |  |
| 9 | 10,241 | 20,480 | 12 | −5.53 ± 2.14 | −6.30 |  |
| 10 | 20,481 | 40,960 | 13 | −6.81 ± 2.33 | −6.92 |  |

#### The cells of the grid of the number of rules and the density

| Cell | Rules from | Rules to | Density from | Density to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|---|---|
| M1·P1 | 1 | 1 | 0.000488 | 0.000977 | 174 | −2.87 ± 1.26 | −3.03 |
| M1·P2 | 1 | 1 | 0.000977 | 0.00195 | 88 | −5.08 ± 1.54 | −3.63 |
| M1·P3 | 1 | 1 | 0.00195 | 0.00391 | 98 | −5.81 ± 1.66 | −4.37 |
| M1·P4 | 1 | 1 | 0.00391 | 0.00781 | 69 | −5.25 ± 1.81 | −5.19 |
| M1·P5 | 1 | 1 | 0.00781 | 0.0156 | 141 | −7.11 ± 2.07 | −6.16 |
| M1·P6 | 1 | 1 | 0.0156 | 0.0312 | 54 | −8.52 ± 1.62 | −7.23 |
| M1·P7 | 1 | 1 | 0.0312 | 0.0625 | 56 | −9.67 ± 1.85 | −8.51 |
| M1·P8 | 1 | 1 | 0.0625 | 0.125 | 56 | −10.30 ± 1.78 | −10.08 |
| M1·P9 | 1 | 1 | 0.125 | 0.25 | 65 | −11.88 ± 1.97 | −11.82 |
| M1·P10 | 1 | 1 | 0.25 | 0.5 | 61 | −12.69 ± 1.74, reference | −13.84 |
| M2·P2 | 2 | 2 | 0.000977 | 0.00195 | 90 | −4.50 ± 1.43 | −3.52 |
| M2·P3 | 2 | 2 | 0.00195 | 0.00391 | 107 | −4.39 ± 1.53 | −4.25 |
| M2·P4 | 2 | 2 | 0.00391 | 0.00781 | 85 | −5.15 ± 1.49 | −5.08 |
| M2·P5 | 2 | 2 | 0.00781 | 0.0156 | 78 | −6.19 ± 1.63 | −6.05 |
| M2·P6 | 2 | 2 | 0.0156 | 0.0312 | 60 | −6.41 ± 1.57 | −7.11 |
| M2·P7 | 2 | 2 | 0.0312 | 0.0625 | 65 | −8.81 ± 1.80 | −8.40 |
| M2·P8 | 2 | 2 | 0.0625 | 0.125 | 71 | −9.09 ± 1.62 | −9.97 |
| M2·P9 | 2 | 2 | 0.125 | 0.25 | 52 | −11.30 ± 1.71 | −11.70 |
| M2·P10 | 2 | 2 | 0.25 | 0.5 | 66 | −12.19 ± 1.81 | −13.73 |
| M2·P11 | 2 | 2 | 0.5 | 1 | 59 | −15.25 ± 1.68 | −16.70 |
| M3·P2 | 3 | 4 | 0.000977 | 0.00195 | 101 | −3.80 ± 1.33 | −3.43 |
| M3·P3 | 3 | 4 | 0.00195 | 0.00391 | 72 | −4.51 ± 1.62 | −4.17 |
| M3·P4 | 3 | 4 | 0.00391 | 0.00781 | 88 | −4.25 ± 1.61 | −4.99 |
| M3·P5 | 3 | 4 | 0.00781 | 0.0156 | 179 | −5.78 ± 1.40 | −5.96 |
| M3·P6 | 3 | 4 | 0.0156 | 0.0312 | 73 | −7.54 ± 1.58 | −7.03 |
| M3·P7 | 3 | 4 | 0.0312 | 0.0625 | 85 | −8.27 ± 1.53 | −8.31 |
| M3·P8 | 3 | 4 | 0.0625 | 0.125 | 34 | −9.29 ± 1.99 | −9.88 |
| M3·P9 | 3 | 4 | 0.125 | 0.25 | 43 | −10.47 ± 1.72 | −11.61 |
| M3·P10 | 3 | 4 | 0.25 | 0.5 | 89 | −13.75 ± 1.67 | −13.64 |
| M3·P11 | 3 | 4 | 0.5 | 1 | 82 | −16.09 ± 1.62 | −16.61 |
| M3·P12 | 3 | 4 | 1 | 1 | 109 | −19.02 ± 1.49 | −18.79 |
| M4·P3 | 5 | 8 | 0.00195 | 0.00391 | 92 | −2.06 ± 1.39 | −4.06 |
| M4·P4 | 5 | 8 | 0.00391 | 0.00781 | 99 | −4.26 ± 1.58 | −4.88 |
| M4·P5 | 5 | 8 | 0.00781 | 0.0156 | 77 | −5.99 ± 1.46 | −5.85 |
| M4·P6 | 5 | 8 | 0.0156 | 0.0312 | 65 | −6.90 ± 1.71 | −6.92 |
| M4·P7 | 5 | 8 | 0.0312 | 0.0625 | 131 | −7.90 ± 1.45 | −8.20 |
| M4·P8 | 5 | 8 | 0.0625 | 0.125 | 99 | −9.45 ± 1.46 | −9.77 |
| M4·P9 | 5 | 8 | 0.125 | 0.25 | 66 | −10.98 ± 1.70 | −11.51 |
| M4·P10 | 5 | 8 | 0.25 | 0.5 | 82 | −12.95 ± 1.61 | −13.53 |
| M4·P11 | 5 | 8 | 0.5 | 1 | 72 | −16.56 ± 1.59 | −16.50 |
| M4·P12 | 5 | 8 | 1 | 1 | 75 | −19.41 ± 1.51 | −18.69 |
| M5·P4 | 9 | 16 | 0.00391 | 0.00781 | 53 | −4.13 ± 1.71 | −4.76 |
| M5·P5 | 9 | 16 | 0.00781 | 0.0156 | 46 | −6.13 ± 1.78 | −5.73 |
| M5·P6 | 9 | 16 | 0.0156 | 0.0312 | 45 | −6.67 ± 1.55 | −6.80 |
| M5·P7 | 9 | 16 | 0.0312 | 0.0625 | 54 | −8.72 ± 1.68 | −8.08 |
| M5·P8 | 9 | 16 | 0.0625 | 0.125 | 74 | −9.62 ± 1.60 | −9.65 |
| M5·P9 | 9 | 16 | 0.125 | 0.25 | 87 | −12.03 ± 1.69 | −11.39 |
| M5·P10 | 9 | 16 | 0.25 | 0.5 | 96 | −14.04 ± 1.69 | −13.41 |
| M5·P11 | 9 | 16 | 0.5 | 1 | 131 | −15.22 ± 1.47 | −16.38 |
| M5·P12 | 9 | 16 | 1 | 1 | 72 | −19.97 ± 1.45 | −18.57 |
| M6·P5 | 17 | 32 | 0.00781 | 0.0156 | 37 | −4.46 ± 1.62 | −5.64 |
| M6·P6 | 17 | 32 | 0.0156 | 0.0312 | 77 | −5.80 ± 1.50 | −6.70 |
| M6·P7 | 17 | 32 | 0.0312 | 0.0625 | 91 | −7.96 ± 1.44 | −7.99 |
| M6·P8 | 17 | 32 | 0.0625 | 0.125 | 166 | −9.65 ± 1.49 | −9.55 |
| M6·P9 | 17 | 32 | 0.125 | 0.25 | 134 | −11.33 ± 1.46 | −11.29 |
| M6·P10 | 17 | 32 | 0.25 | 0.5 | 115 | −13.31 ± 1.51 | −13.31 |
| M6·P11 | 17 | 32 | 0.5 | 1 | 196 | −15.54 ± 1.45 | −16.29 |
| M6·P12 | 17 | 32 | 1 | 1 | 381 | −17.23 ± 1.41 | −18.47 |
| M7·P6 | 33 | 64 | 0.0156 | 0.0312 | 65 | −4.34 ± 1.57 | −6.59 |
| M7·P7 | 33 | 64 | 0.0312 | 0.0625 | 129 | −6.61 ± 1.44 | −7.88 |
| M7·P8 | 33 | 64 | 0.0625 | 0.125 | 80 | −10.38 ± 1.51 | −9.44 |
| M7·P9 | 33 | 64 | 0.125 | 0.25 | 154 | −11.85 ± 1.47 | −11.18 |
| M7·P10 | 33 | 64 | 0.25 | 0.5 | 64 | −13.60 ± 1.49 | −13.20 |
| M7·P11 | 33 | 64 | 0.5 | 1 | 44 | −16.08 ± 1.64 | −16.18 |
| M7·P12 | 33 | 64 | 1 | 1 | 113 | −18.44 ± 1.42 | −18.36 |
| M8·P8 | 65 | 128 | 0.0625 | 0.125 | 57 | −9.33 ± 1.49 | −9.34 |
| M8·P9 | 65 | 128 | 0.125 | 0.25 | 89 | −10.76 ± 1.47 | −11.07 |
| M8·P10 | 65 | 128 | 0.25 | 0.5 | 141 | −13.63 ± 1.46 | −13.10 |
| M8·P11 | 65 | 128 | 0.5 | 1 | 169 | −15.96 ± 1.45 | −16.07 |
| M8·P12 | 65 | 128 | 1 | 1 | 48 | −18.21 ± 1.44 | −18.25 |
| M9·P9 | 129 | 256 | 0.125 | 0.25 | 35 | −12.06 ± 1.99 | −10.96 |
| M9·P10 | 129 | 256 | 0.25 | 0.5 | 127 | −13.41 ± 1.52 | −12.99 |
| M9·P11 | 129 | 256 | 0.5 | 1 | 62 | −16.54 ± 1.55 | −15.96 |
| M9·P12 | 129 | 256 | 1 | 1 | 62 | −18.14 ± 1.47 | −18.14 |

#### The plateaus of the slices of the number of rules

| Slice | Rules from | Rules to | Cells | Level ± half-width | Law | Note |
|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 9 | −0.70 ± 0.28 | 0.00 |  |
| 2 | 2 | 2 | 10 | 0.50 ± 0.29 | 0.11 |  |
| 3 | 3 | 4 | 11 | 0.34 ± 0.28 | 0.20 |  |
| 4 | 5 | 8 | 10 | 0.62 ± 0.31 | 0.31 |  |
| 5 | 9 | 16 | 9 | 0.23 ± 0.36 | 0.43 |  |
| 6 | 17 | 32 | 8 | 0.98 ± 0.34 | 0.52 |  |
| 7 | 33 | 64 | 7 | 0.74 ± 0.35 | 0.63 |  |
| 8 | 65 | 128 | 5 | 0.72 ± 0.37 | 0.74 |  |
| 9 | 129 | 256 | 4 | 0.41 ± 0.51 | 0.85 |  |

![P_sync: S after correction](figures/P_sync/S-after-correction.png)

![P_sync: plateau after correction](figures/P_sync/plateau-after-correction.png)

![P_sync: rules S after correction](figures/P_sync/rules-S-after-correction.png)

![P_sync: rules plateau after correction](figures/P_sync/rules-plateau-after-correction.png)

## H: a rule word on its place is replaced correctly

### The fit

| Fact | Value |
|---|---|
| Model | VS-PMR |
| Weights of the requests | by the cube V × P × M |
| Method | GLMM with heterogeneous random-intercept variance, that is with the shift of a request whose variance depends on the load |
| Variance of the request shift, mean over the requests | 3.37 ± 0.61 |
| Requests | 6,632 |
| Trials | 3,591,444 |
| Failures | 958,475 |
| Parameters | 103 |
| Removed bins | V1·S1, V1·S2, V2·S1, V2·S2, V3·S1, V3·S2, V3·S3, V3·S4, V4·S1, V4·S2, V5·S1, V5·S2, V6·S2, V12·S2 |

### The variance of the request shift

The variance of the shift depends on the load:

$$\ln\sigma_j = z_j\cdot\gamma$$

- $\sigma_j$ — the standard deviation of the shift of the request $j$;
- $z_j$ — the row of the groups of the load of the request: its text length, density and number of rules;
- $\gamma$ — the parameters of the groups.

It has 26 parameters more than one variance, and $2\,\Delta\ln L$ = 960.9. The variance of the table above is the mean over the requests. A group is taken with the other two axes averaged over the requests.

| Axis | Group | From | To | Share of the requests | $\sigma^2$ |
|---|---|---|---|---|---|
| text length, words | 1 | 21 | 320 | 0.08 | 2.49 ± 1.46 |
| text length, words | 2 | 321 | 640 | 0.06 | 1.38 ± 0.47 |
| text length, words | 3 | 641 | 1,280 | 0.10 | 2.09 ± 0.54 |
| text length, words | 4 | 1,281 | 2,560 | 0.11 | 1.84 ± 0.43 |
| text length, words | 5 | 2,561 | 5,120 | 0.18 | 2.07 ± 0.31 |
| text length, words | 6 | 5,121 | 10,240 | 0.20 | 2.70 ± 0.55 |
| text length, words | 7 | 10,241 | 20,480 | 0.17 | 2.42 ± 0.59 |
| text length, words | 8 | 20,481 | 40,960 | 0.10 | 1.63 ± 0.41 |
| density | 1 | 0.000488 | 0.000977 | 0.03 | 2.84 ± 2.13 |
| density | 2 | 0.000977 | 0.00195 | 0.04 | 1.58 ± 0.84 |
| density | 3 | 0.00195 | 0.00391 | 0.06 | 2.90 ± 1.39 |
| density | 4 | 0.00391 | 0.00781 | 0.06 | 1.46 ± 0.67 |
| density | 5 | 0.00781 | 0.0156 | 0.08 | 1.06 ± 0.32 |
| density | 6 | 0.0156 | 0.0312 | 0.07 | 1.44 ± 0.78 |
| density | 7 | 0.0312 | 0.0625 | 0.09 | 1.35 ± 0.39 |
| density | 8 | 0.0625 | 0.125 | 0.10 | 1.37 ± 0.31 |
| density | 9 | 0.125 | 0.25 | 0.11 | 1.66 ± 0.35 |
| density | 10 | 0.25 | 0.5 | 0.12 | 2.10 ± 0.44 |
| density | 11 | 0.5 | 1 | 0.12 | 4.83 ± 1.14 |
| density | 12 | 1 | 1 | 0.13 | 5.26 ± 1.30 |
| number of rules | 1 | 1 | 1 | 0.13 | 4.59 ± 1.53 |
| number of rules | 2 | 2 | 2 | 0.11 | 3.89 ± 1.20 |
| number of rules | 3 | 3 | 4 | 0.14 | 4.49 ± 1.00 |
| number of rules | 4 | 5 | 8 | 0.13 | 4.66 ± 0.97 |
| number of rules | 5 | 9 | 16 | 0.10 | 2.79 ± 0.62 |
| number of rules | 6 | 17 | 32 | 0.18 | 2.22 ± 0.62 |
| number of rules | 7 | 33 | 64 | 0.10 | 0.70 ± 0.22 |
| number of rules | 8 | 65 | 128 | 0.08 | 0.23 ± 0.07 |
| number of rules | 9 | 129 | 256 | 0.04 | 0.13 ± 0.04 |

The approximations through the groups, by the residuals in $\ln\sigma^2$, serve the eye.

| Axis | Approximation | Parameters | $\chi^2$ |
|---|---|---|---|
| text length, words | $a + b\,\log_2 v$ | $a$ = 1.48, $b$ = 0.05 | 17.4 over 8 groups |
| density | $a + b\,\log_2 p$ | $a$ = 2.71, $b$ = 0.16 | 112.5 over 12 groups |
| number of rules | $c + \frac{A}{1 + m/m_0}$ | $c$ = 1.7·10⁻³³, $A$ = 7.23, $m_0$ = 6.13 | 49.5 over 9 groups |

### The laws

**The law of the length slices.** A two-asymptote hyperbola, chosen by the smallest QAIC among 3 forms; $\chi^2 = 65.7$ over 72 cells.

$$\eta_v(\ell) = \frac{1}{2}\left[(\kappa\,\ell + \lambda) + \mu - \sqrt{(\kappa\,\ell + \lambda - \mu)^2 + \kappa^2\omega^2}\,\right]$$

- $\eta_v(\ell)$ — the logit of a success of a rule word on its place in the slice of a text length;
- $\ell = \log_2 s$ — the binary logarithm of the word number $s$ in the answer;
- $\mu$ — the own level of the slice, the plateau of its curve at $s \to 0$, in the table of the slices.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $\kappa$ | the slope of the falling asymptote | −1.23 ± 0.05 |
| $\lambda$ | the intercept of the falling asymptote at the zero of the abscissa | 20.84 ± 0.68 |
| $\omega$ | the width of the corner | 1.63 ± 0.39 |

**The law of the levels of the slices.** A binary exponential, chosen by the smallest QAIC among 3 forms; $\chi^2 = 7.7$ over 8 slices.

$$\mu(u) = \mu - A\cdot 2^{\gamma u}$$

- $\mu(u)$ — the level of the slices;
- $u = \log_2(v/20)$ — the binary logarithm of the text length $v$ counted from 20 words.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $\mu$ | the level | 13.57 ± 0.69 |
| $A$ | the amplitude of the change | 0.00088 ± 0.0025 |
| $\gamma$ | the exponent of the change per unit of the abscissa | 1.25 ± 0.39 |

**The law of the density.** A two-slope hyperbola, chosen by the smallest QAIC among 4 forms; $\chi^2 = 7.5$ over 11 bins.

$$P(x) = \mu + \beta\,(x - x_*) + \frac{\kappa}{2}\left[(x - x_*) + \sqrt{(x - x_*)^2 + \omega^2}\,\right]$$

- $P(x)$ — the contribution of the density to the logit of a success;
- $x = \log_2(p/2^{-10})$ — the binary logarithm of the density $p = m/D$ counted from $2^{-10}$.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $\mu$ | the level at the crossing of the asymptotes | 9.56 ± 3.48 |
| $\kappa$ | the change of the slope at the corner | −5.01 ± 0.37 |
| $x_*$ | the abscissa of the corner | 10.00 ± 0.00 |
| $\omega$ | the width of the corner | 4.77 ± 1.25 |
| $\beta$ | the slope of the left asymptote | 0.78 ± 0.23 |

On the bound of its range: $x_*$.

**The law of the number of rules.** A line, chosen by the smallest QAIC among 3 forms; $\chi^2 = 7.6$ over 8 bins.

$$M(x) = a + b\,x$$

- $M(x)$ — the contribution of the number of rules to the logit of a success;
- $x = \log_2 m$ — the binary logarithm of the number of rules $m$.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $a$ | the value of the law at the zero of the abscissa | −0.18 ± 0.39 |
| $b$ | the slope | −0.56 ± 0.04 |

**The law of the rule number.** A line, chosen by the smallest QAIC among 3 forms; $\chi^2 = 5.6$ over 8 bins.

$$R(x) = a + b\,x$$

- $R(x)$ — the contribution of the rule number to the logit of a success;
- $x = \log_2 r$ — the binary logarithm of the number $r$ of the rule in the list.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $a$ | the value of the law at the zero of the abscissa | 0.31 ± 0.19 |
| $b$ | the slope | −0.23 ± 0.02 |

### The level

$$\alpha = \mu_0 + \mu_P + \lambda_M + \lambda_R$$

- $\alpha$ — the level of the quantity, the logit at the zero point of the loads;
- $\mu_0$ — the law of the levels of the slices at 20 words;
- $\mu_P$ — the law of the density at $p = 2^{-10}$;
- $\lambda_M$ — the law of the number of rules at one rule;
- $\lambda_R$ — the law of the rule number at the first rule of the list.

| Term | Value ± half-width |
|---|---|
| $\alpha$ | 12.72 ± 0.72 |
| $\mu_0$ | 13.57 ± 0.69 |
| $\mu_P$ | −0.98 ± 0.37 |
| $\lambda_M$ | −0.18 ± 0.39 |
| $\lambda_R$ | 0.31 ± 0.19 |

### The capacities

| Capacity | q | By the law | By the bins |
|---|---|---|---|
| instruction capacity, rules | 0.5 | 16.9 (15.8–18.1) | 16.5 |
| fatigue capacity, words | 0.5 | 41,274 (36,537–46,626), continuation of the law | - |

The instruction capacity is the number of rules at which the price of the list of rules, the number of rules and the rule numbers together, spends the level. The fatigue capacity is the word at which the full law of the length grid spends it, on a text of the same length.

### The bins after the correction

#### The cells of the length grid

| Cell | Text from | Text to | Word from | Word to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|---|---|
| V1·S1 | 1 | 20 | 1 | 10 | 12 | excluded | — |
| V1·S2 | 1 | 20 | 11 | 20 | 12 | excluded | — |
| V2·S1 | 21 | 40 | 1 | 10 | 70 | excluded | — |
| V2·S2 | 21 | 40 | 11 | 20 | 75 | excluded | — |
| V2·S3 | 21 | 40 | 21 | 40 | 75 | 2.08 ± 4.02 | −0.56 |
| V3·S1 | 41 | 80 | 1 | 10 | 40 | excluded | — |
| V3·S2 | 41 | 80 | 11 | 20 | 42 | excluded | — |
| V3·S3 | 41 | 80 | 21 | 40 | 41 | excluded | — |
| V3·S4 | 41 | 80 | 41 | 80 | 43 | excluded | — |
| V4·S1 | 81 | 160 | 1 | 10 | 173 | excluded | — |
| V4·S2 | 81 | 160 | 11 | 20 | 175 | excluded | — |
| V4·S3 | 81 | 160 | 21 | 40 | 177 | 2.08 ± 2.36 | −0.57 |
| V4·S4 | 81 | 160 | 41 | 80 | 183 | 1.55 ± 1.62 | −1.00 |
| V4·S5 | 81 | 160 | 81 | 160 | 183 | 1.08 ± 1.46 | −1.75 |
| V5·S1 | 161 | 320 | 1 | 10 | 251 | excluded | — |
| V5·S2 | 161 | 320 | 11 | 20 | 255 | excluded | — |
| V5·S3 | 161 | 320 | 21 | 40 | 267 | −0.47 ± 0.97 | −0.83 |
| V5·S4 | 161 | 320 | 41 | 80 | 272 | −1.58 ± 0.74 | −1.18 |
| V5·S5 | 161 | 320 | 81 | 160 | 274 | −1.84 ± 0.60 | −1.87 |
| V5·S6 | 161 | 320 | 161 | 320 | 275 | −2.69 ± 0.56 | −2.78 |
| V6·S1 | 321 | 640 | 1 | 10 | 355 | −0.43 ± 1.37 | −0.91 |
| V6·S2 | 321 | 640 | 11 | 20 | 351 | excluded | — |
| V6·S3 | 321 | 640 | 21 | 40 | 375 | −0.86 ± 1.08 | −1.16 |
| V6·S4 | 321 | 640 | 41 | 80 | 382 | −1.37 ± 0.73 | −1.43 |
| V6·S5 | 321 | 640 | 81 | 160 | 390 | −2.56 ± 0.64 | −2.00 |
| V6·S6 | 321 | 640 | 161 | 320 | 391 | −3.52 ± 0.57 | −2.90 |
| V6·S7 | 321 | 640 | 321 | 640 | 394 | −4.15 ± 0.60 | −3.89 |
| V7·S1 | 641 | 1,280 | 1 | 10 | 539 | −1.36 ± 0.79 | −0.93 |
| V7·S2 | 641 | 1,280 | 11 | 20 | 526 | −0.37 ± 1.04 | −1.04 |
| V7·S3 | 641 | 1,280 | 21 | 40 | 576 | −0.80 ± 0.86 | −1.17 |
| V7·S4 | 641 | 1,280 | 41 | 80 | 619 | −1.39 ± 0.72 | −1.45 |
| V7·S5 | 641 | 1,280 | 81 | 160 | 628 | −2.36 ± 0.63 | −2.01 |
| V7·S6 | 641 | 1,280 | 161 | 320 | 645 | −3.41 ± 0.60 | −2.90 |
| V7·S7 | 641 | 1,280 | 321 | 640 | 652 | −4.56 ± 0.59 | −3.97 |
| V7·S8 | 641 | 1,280 | 641 | 1,280 | 646 | −5.53 ± 0.60 | −5.03 |
| V8·S1 | 1,281 | 2,560 | 1 | 10 | 580 | −0.63 ± 1.01 | −0.16 |
| V8·S2 | 1,281 | 2,560 | 11 | 20 | 582 | −0.29 ± 1.33 | −0.31 |
| V8·S3 | 1,281 | 2,560 | 21 | 40 | 635 | −0.31 ± 0.99 | −0.52 |
| V8·S4 | 1,281 | 2,560 | 41 | 80 | 682 | −0.53 ± 0.86 | −0.97 |
| V8·S5 | 1,281 | 2,560 | 81 | 160 | 706 | −1.63 ± 0.80 | −1.77 |
| V8·S6 | 1,281 | 2,560 | 161 | 320 | 715 | −2.67 ± 0.74 | −2.80 |
| V8·S7 | 1,281 | 2,560 | 321 | 640 | 722 | −4.25 ± 0.64 | −3.91 |
| V8·S8 | 1,281 | 2,560 | 641 | 1,280 | 721 | −5.55 ± 0.61 | −5.08 |
| V8·S9 | 1,281 | 2,560 | 1,281 | 2,560 | 721 | −6.14 ± 0.62 | −6.21 |
| V9·S1 | 2,561 | 5,120 | 1 | 10 | 809 | −0.58 ± 0.94 | 0.00 |
| V9·S2 | 2,561 | 5,120 | 11 | 20 | 811 | −0.32 ± 1.05 | −0.17 |
| V9·S3 | 2,561 | 5,120 | 21 | 40 | 927 | 0.04 ± 0.99 | −0.40 |
| V9·S4 | 2,561 | 5,120 | 41 | 80 | 983 | −0.44 ± 0.90 | −0.89 |
| V9·S5 | 2,561 | 5,120 | 81 | 160 | 1,048 | −1.09 ± 0.86 | −1.73 |
| V9·S6 | 2,561 | 5,120 | 161 | 320 | 1,087 | −2.27 ± 0.80 | −2.77 |
| V9·S7 | 2,561 | 5,120 | 321 | 640 | 1,137 | −4.32 ± 0.71 | −3.90 |
| V9·S8 | 2,561 | 5,120 | 641 | 1,280 | 1,138 | −6.01 ± 0.63 | −5.08 |
| V9·S9 | 2,561 | 5,120 | 1,281 | 2,560 | 1,143 | −6.64 ± 0.63 | −6.28 |
| V9·S10 | 2,561 | 5,120 | 2,561 | 5,120 | 1,137 | −7.25 ± 0.63 | −7.40 |
| V10·S1 | 5,121 | 10,240 | 1 | 10 | 605 | −0.30 ± 1.32 | 0.90 |
| V10·S2 | 5,121 | 10,240 | 11 | 20 | 582 | 0.23 ± 1.33 | 0.62 |
| V10·S3 | 5,121 | 10,240 | 21 | 40 | 760 | 1.22 ± 1.21 | 0.19 |
| V10·S4 | 5,121 | 10,240 | 41 | 80 | 885 | 0.76 ± 1.17 | −0.56 |
| V10·S5 | 5,121 | 10,240 | 81 | 160 | 999 | 0.26 ± 1.06 | −1.58 |
| V10·S6 | 5,121 | 10,240 | 161 | 320 | 1,126 | −0.78 ± 0.96 | −2.70 |
| V10·S7 | 5,121 | 10,240 | 321 | 640 | 1,208 | −3.86 ± 0.87 | −3.86 |
| V10·S8 | 5,121 | 10,240 | 641 | 1,280 | 1,256 | −6.19 ± 0.68 | −5.06 |
| V10·S9 | 5,121 | 10,240 | 1,281 | 2,560 | 1,289 | −7.05 ± 0.64 | −6.26 |
| V10·S10 | 5,121 | 10,240 | 2,561 | 5,120 | 1,319 | −7.53 ± 0.63 | −7.48 |
| V10·S11 | 5,121 | 10,240 | 5,121 | 10,240 | 1,286 | −7.89 ± 0.64 | −8.55 |
| V11·S1 | 10,241 | 20,480 | 1 | 10 | 277 | −6.23 ± 0.96 | −5.95 |
| V11·S2 | 10,241 | 20,480 | 11 | 20 | 276 | −5.93 ± 1.01 | −5.97 |
| V11·S3 | 10,241 | 20,480 | 21 | 40 | 423 | −5.66 ± 1.03 | −5.99 |
| V11·S4 | 10,241 | 20,480 | 41 | 80 | 553 | −5.94 ± 0.87 | −6.02 |
| V11·S5 | 10,241 | 20,480 | 81 | 160 | 697 | −5.57 ± 0.86 | −6.06 |
| V11·S6 | 10,241 | 20,480 | 161 | 320 | 836 | −5.87 ± 0.72 | −6.12 |
| V11·S7 | 10,241 | 20,480 | 321 | 640 | 927 | −6.33 ± 0.68 | −6.24 |
| V11·S8 | 10,241 | 20,480 | 641 | 1,280 | 1,002 | −7.00 ± 0.66 | −6.49 |
| V11·S9 | 10,241 | 20,480 | 1,281 | 2,560 | 1,076 | −7.68 ± 0.66 | −7.01 |
| V11·S10 | 10,241 | 20,480 | 2,561 | 5,120 | 1,112 | −8.18 ± 0.65 | −7.86 |
| V11·S11 | 10,241 | 20,480 | 5,121 | 10,240 | 1,107 | −8.51 ± 0.66 | −8.90 |
| V11·S12 | 10,241 | 20,480 | 10,241 | 20,480 | 1,016 | −8.84 ± 0.66 | −9.88 |
| V12·S1 | 20,481 | 40,960 | 1 | 10 | 86 | −7.55 ± 1.14 | −6.90 |
| V12·S2 | 20,481 | 40,960 | 11 | 20 | 90 | excluded | — |
| V12·S3 | 20,481 | 40,960 | 21 | 40 | 137 | −6.32 ± 1.41 | −6.94 |
| V12·S4 | 20,481 | 40,960 | 41 | 80 | 194 | −6.69 ± 1.14 | −6.96 |
| V12·S5 | 20,481 | 40,960 | 81 | 160 | 298 | −6.45 ± 1.10 | −6.99 |
| V12·S6 | 20,481 | 40,960 | 161 | 320 | 383 | −6.95 ± 0.80 | −7.04 |
| V12·S7 | 20,481 | 40,960 | 321 | 640 | 494 | −6.77 ± 0.76 | −7.11 |
| V12·S8 | 20,481 | 40,960 | 641 | 1,280 | 562 | −7.47 ± 0.71 | −7.25 |
| V12·S9 | 20,481 | 40,960 | 1,281 | 2,560 | 623 | −8.07 ± 0.68 | −7.54 |
| V12·S10 | 20,481 | 40,960 | 2,561 | 5,120 | 662 | −8.72 ± 0.67 | −8.14 |
| V12·S11 | 20,481 | 40,960 | 5,121 | 10,240 | 671 | −9.23 ± 0.67 | −9.04 |
| V12·S12 | 20,481 | 40,960 | 10,241 | 20,480 | 615 | −9.68 ± 0.66 | −10.06 |
| V12·S13 | 20,481 | 40,960 | 20,481 | 40,960 | 385 | −9.99 ± 0.66 | −10.99 |

#### The levels of the length slices

| Slice | Text, words from | Text, words to | Cells | Level ± half-width | Law | Note |
|---|---|---|---|---|---|---|
| 1 | 21 | 40 | 1 | — | — | not determined: fewer than two cells |
| 2 | 81 | 160 | 3 | — | — | not determined: all cells on the slope: the level of the slice is not seen |
| 3 | 161 | 320 | 4 | −0.34 ± 1.30 | −0.02 |  |
| 4 | 321 | 640 | 6 | −0.73 ± 0.90 | −0.05 |  |
| 5 | 641 | 1,280 | 8 | −0.75 ± 0.76 | −0.12 |  |
| 6 | 1,281 | 2,560 | 9 | 0.05 ± 1.14 | −0.30 |  |
| 7 | 2,561 | 5,120 | 10 | 0.22 ± 0.92 | −0.67 |  |
| 8 | 5,121 | 10,240 | 11 | 1.17 ± 1.33 | −1.55 |  |
| 9 | 10,241 | 20,480 | 12 | −5.85 ± 0.54 | −3.36 |  |
| 10 | 20,481 | 40,960 | 12 | −6.82 ± 0.61 | −7.41 |  |

#### The density

| Bin | Density from | Density to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 0.000488 | 0.000977 | 173 | −0.14 ± 0.55 | −0.33 |
| 2 | 0.000977 | 0.00195 | 278 | 0.17 ± 0.27 | 0.24 |
| 3 | 0.00195 | 0.00391 | 367 | 0.98 ± 0.35 | 0.77 |
| 4 | 0.00391 | 0.00781 | 393 | 0.98 ± 0.32 | 1.20 |
| 5 | 0.00781 | 0.0156 | 557 | 1.55 ± 0.37 | 1.55 |
| 6 | 0.0156 | 0.0312 | 439 | 1.86 ± 0.36 | 1.77 |
| 7 | 0.0312 | 0.0625 | 609 | 1.95 ± 0.36 | 1.86 |
| 8 | 0.0625 | 0.125 | 637 | 1.71 ± 0.36 | 1.77 |
| 9 | 0.125 | 0.25 | 720 | 1.42 ± 0.36 | 1.46 |
| 10 | 0.25 | 0.5 | 841 | 0.98 ± 0.37, reference | 0.87 |
| 11 | 0.5 | 1 | 815 | −0.31 ± 0.40 | −0.41 |
| 12 | 1 | 1 | 858 | −1.48 ± 0.44 | −1.40 |

#### The number of rules

| Bin | Rules from | Rules to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 1 | 1 | 855 | 0.18 ± 0.39, reference | 0.00 |
| 2 | 2 | 2 | 732 | −0.32 ± 0.20 | −0.56 |
| 3 | 3 | 4 | 954 | −0.76 ± 0.21 | −1.07 |
| 4 | 5 | 8 | 858 | −1.50 ± 0.24 | −1.60 |
| 5 | 9 | 16 | 657 | −2.50 ± 0.25 | −2.12 |
| 6 | 17 | 32 | 1,195 | −3.20 ± 0.26 | −2.65 |
| 7 | 33 | 64 | 647 | −3.52 ± 0.26 | −3.24 |
| 8 | 65 | 128 | 504 | −3.62 ± 0.27 | −3.75 |
| 9 | 129 | 256 | 285 | −3.82 ± 0.28 | −4.30 |

#### The rule number

| Bin | Rule number from | Rule number to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 1 | 1 | 6,682 | −0.31 ± 0.19, reference | 0.00 |
| 2 | 2 | 2 | 5,829 | −0.24 ± 0.09 | −0.23 |
| 3 | 3 | 4 | 5,098 | −0.40 ± 0.09 | −0.40 |
| 4 | 5 | 8 | 4,143 | −0.54 ± 0.10 | −0.60 |
| 5 | 9 | 16 | 3,287 | −0.78 ± 0.09 | −0.81 |
| 6 | 17 | 32 | 2,631 | −1.05 ± 0.10 | −1.02 |
| 7 | 33 | 64 | 1,436 | −1.31 ± 0.11 | −1.25 |
| 8 | 65 | 128 | 789 | −1.49 ± 0.13 | −1.47 |
| 9 | 129 | 256 | 285 | −1.61 ± 0.15 | −1.69 |

![H: S after correction](figures/H/S-after-correction.png)

![H: plateau after correction](figures/H/plateau-after-correction.png)

![H: P after correction](figures/H/P-after-correction.png)

![H: M after correction](figures/H/M-after-correction.png)

![H: R after correction](figures/H/R-after-correction.png)

![H: spread V](figures/H/spread-V.png)

![H: spread P](figures/H/spread-P.png)

![H: spread M](figures/H/spread-M.png)

## F: a misfire on a background word on its place

### The fit

| Fact | Value |
|---|---|
| Model | V-(s/v)-PM |
| Weights of the requests | by the cube V × P × M |
| Method | GLMM with heterogeneous random-intercept variance, that is with the shift of a request whose variance depends on the load |
| Variance of the request shift, mean over the requests | 4.21 ± 0.65 |
| Requests | 5,762 |
| Trials | 41,866,494 |
| Failures | 16,911 |
| Parameters | 36 |
| Removed bins | text length 1, text length 2, text length 3 |

### The variance of the request shift

The variance of the shift depends on the load:

$$\ln\sigma_j = z_j\cdot\gamma$$

- $\sigma_j$ — the standard deviation of the shift of the request $j$;
- $z_j$ — the row of the groups of the load of the request: its text length, density and number of rules;
- $\gamma$ — the parameters of the groups.

It has 22 parameters more than one variance, and $2\,\Delta\ln L$ = 309.4. The variance of the table above is the mean over the requests. A group is taken with the other two axes averaged over the requests.

| Axis | Group | From | To | Share of the requests | $\sigma^2$ |
|---|---|---|---|---|---|
| text length, words | 1 | 81 | 1,280 | 0.16 | 3.10 ± 1.10 |
| text length, words | 2 | 1,281 | 2,560 | 0.11 | 3.45 ± 1.01 |
| text length, words | 3 | 2,561 | 5,120 | 0.19 | 3.87 ± 0.74 |
| text length, words | 4 | 5,121 | 10,240 | 0.22 | 3.79 ± 0.61 |
| text length, words | 5 | 10,241 | 20,480 | 0.20 | 2.34 ± 0.48 |
| text length, words | 6 | 20,481 | 40,960 | 0.12 | 2.46 ± 0.76 |
| density | 1 | 0.000488 | 0.00195 | 0.08 | 5.04 ± 2.78 |
| density | 2 | 0.00195 | 0.00391 | 0.06 | 5.69 ± 3.48 |
| density | 3 | 0.00391 | 0.00781 | 0.07 | 2.80 ± 1.15 |
| density | 4 | 0.00781 | 0.0156 | 0.10 | 4.45 ± 1.68 |
| density | 5 | 0.0156 | 0.0312 | 0.08 | 2.44 ± 0.77 |
| density | 6 | 0.0312 | 0.0625 | 0.11 | 1.77 ± 0.51 |
| density | 7 | 0.0625 | 0.125 | 0.11 | 2.15 ± 0.50 |
| density | 8 | 0.125 | 0.25 | 0.12 | 2.72 ± 0.60 |
| density | 9 | 0.25 | 0.5 | 0.14 | 3.10 ± 0.69 |
| density | 10 | 0.5 | 1 | 0.14 | 4.28 ± 1.15 |
| number of rules | 1 | 1 | 1 | 0.15 | 4.82 ± 1.36 |
| number of rules | 2 | 2 | 2 | 0.12 | 5.59 ± 2.02 |
| number of rules | 3 | 3 | 4 | 0.14 | 7.10 ± 2.48 |
| number of rules | 4 | 5 | 8 | 0.13 | 2.72 ± 0.69 |
| number of rules | 5 | 9 | 16 | 0.10 | 3.54 ± 0.89 |
| number of rules | 6 | 17 | 32 | 0.14 | 2.19 ± 0.52 |
| number of rules | 7 | 33 | 64 | 0.09 | 2.13 ± 0.66 |
| number of rules | 8 | 65 | 128 | 0.08 | 1.09 ± 0.33 |
| number of rules | 9 | 129 | 256 | 0.04 | 0.49 ± 0.31 |

The approximations through the groups, by the residuals in $\ln\sigma^2$, serve the eye.

| Axis | Approximation | Parameters | $\chi^2$ |
|---|---|---|---|
| text length, words | $c + \frac{A}{1 + v/v_0}$ | $c$ = 0.02, $A$ = 3.97, $v_0$ = 38635.51 | 9.2 over 6 groups |
| density | $a + b\,\log_2 p$ | $a$ = 2.84, $b$ = −0.0081 | 41.0 over 10 groups |
| number of rules | $c + \frac{A}{1 + m/m_0}$ | $c$ = 0.13, $A$ = 5.00, $m_0$ = 22.75 | 21.0 over 9 groups |

### The laws

The laws run through the bins without the poorly determined ones; a bin weighs $1/(\sigma_i^2 + \tau^2)$, its own variance and the scatter of the bins around the law, and the errors are carried by the full covariance of the bins.

**The law of the length.** A line, chosen by the smallest QAIC among 3 forms; $\chi^2 = 3.1$ over 9 bins.

$$V(u) = a + b\,u$$

- $V(u)$ — the contribution of the text length to the logit of no misfire;
- $u = \log_2(v/20)$ — the binary logarithm of the text length $v$ counted from 20 words.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $a$ | the value of the law at the zero of the abscissa | 12.46 ± 0.85 |
| $b$ | the slope | −0.67 ± 0.11 |

**The law of the share of the answer.** A line, chosen by the smallest QAIC among 2 forms; $\chi^2 = 8.5$ over 9 bins.

$$Q(q) = a + b\,q$$

- $Q(q)$ — the contribution of the share of the answer to the logit of no misfire;
- $q = s/v$ — the share of the answer already written.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $a$ | the value of the law at the zero of the abscissa | 2.44 ± 0.26 |
| $b$ | the slope | −2.39 ± 0.30 |

A fall of 2.39 over the whole answer.

**The law of the density.** A logarithm plus a line, chosen by the smallest QAIC among 4 forms; $\chi^2 = 4.2$ over 10 bins.

$$P(x) = a + b\,x + c\,p$$

- $P(x)$ — the contribution of the density to the logit of no misfire;
- $x = \log_2(p/2^{-10})$ — the binary logarithm of the density $p = m/D$ counted from $2^{-10}$, and $p$ the density itself.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $a$ | the value of the law at the zero of the abscissa | 6.12 ± 0.78 |
| $b$ | the coefficient of the logarithm of the load | −0.61 ± 0.12 |
| $c$ | the coefficient of the load | −4.01 ± 1.07 |

**The law of the number of rules.** A line, chosen by the smallest QAIC among 3 forms; $\chi^2 = 6.0$ over 8 bins.

$$M(x) = a + b\,x$$

- $M(x)$ — the contribution of the number of rules to the logit of no misfire;
- $x = \log_2 m$ — the binary logarithm of the number of rules $m$.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $a$ | the value of the law at the zero of the abscissa | 0.86 ± 0.62 |
| $b$ | the slope | −0.41 ± 0.07 |

### The level

$$\alpha_F = V(20) + Q(0) + \delta_P + M(1)$$

- $\alpha_F$ — the level of the quantity, the logit at the zero point of the loads;
- $V(20)$ — the law of the length at 20 words;
- $Q(0)$ — the law of the share of the answer at its start;
- $\delta_P$ — the maximum of the law of the density;
- $M(1)$ — the law of the number of rules at one rule.

| Term | Value ± half-width |
|---|---|
| $\alpha_F$ | 21.87 ± 1.32 |
| $V(20)$ | 12.46 ± 0.85 |
| $Q(0)$ | 2.44 ± 0.26 |
| $\delta_P$ | 6.11 ± 0.78 |
| $M(1)$ | 0.86 ± 0.62 |

The maximum of the law of the density stands at the density 0.0010. The edge of the measured area: 256 rules and 40,960 words.

### The capacities

| Capacity | q | By the law | By the bins |
|---|---|---|---|
| instruction capacity, rules | 0.5 | 1.4·10¹⁶ (1.3·10¹³–1.5·10¹⁹), continuation of the law | at least 256, reserve left 18.89 |
| fatigue capacity, words | 0.5 | 1.1·10¹⁰ (1.4·10⁹–9.3·10¹⁰), continuation of the law | - |

The instruction capacity is the number of rules at the zero point. The fatigue capacity is the number of the last word of a text of the same length at the zero point.

### The bins after the correction

#### The text length

| Bin | Text, words from | Text, words to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 1 | 20 | 7 | excluded | — |
| 2 | 21 | 40 | 29 | excluded | — |
| 3 | 41 | 80 | 34 | excluded | — |
| 4 | 81 | 160 | 64 | −2.26 ± 2.38 | −1.99 |
| 5 | 161 | 320 | 155 | −1.62 ± 1.33 | −2.63 |
| 6 | 321 | 640 | 228 | −3.25 ± 0.91 | −3.29 |
| 7 | 641 | 1,280 | 503 | −4.06 ± 0.68 | −3.91 |
| 8 | 1,281 | 2,560 | 629 | −4.63 ± 0.79 | −4.61 |
| 9 | 2,561 | 5,120 | 1,093 | −5.19 ± 0.83 | −5.25 |
| 10 | 5,121 | 10,240 | 1,270 | −5.91 ± 0.94 | −5.87 |
| 11 | 10,241 | 20,480 | 1,134 | −6.52 ± 1.03 | −6.52 |
| 12 | 20,481 | 40,960 | 686 | −7.09 ± 1.11 | −7.12 |

#### The share of the answer

| Bin | Share from | Share to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 0 | 0.1 | 5,815 | −0.33 ± 0.11 | −0.12 |
| 2 | 0.1 | 0.2 | 5,809 | −0.19 ± 0.11 | −0.36 |
| 3 | 0.2 | 0.3 | 5,739 | −0.57 ± 0.11 | −0.60 |
| 4 | 0.3 | 0.4 | 5,625 | −0.82 ± 0.13 | −0.83 |
| 5 | 0.4 | 0.5 | 5,517 | −1.08 ± 0.15 | −1.07 |
| 6 | 0.5 | 0.6 | 5,336 | −1.32 ± 0.19 | −1.31 |
| 7 | 0.6 | 0.7 | 5,250 | −1.55 ± 0.22 | −1.55 |
| 8 | 0.7 | 0.8 | 5,152 | −1.80 ± 0.23 | −1.79 |
| 9 | 0.8 | 0.9 | 5,122 | −2.03 ± 0.26 | −2.03 |
| 10 | 0.9 | 1 | 5,204 | −2.44 ± 0.26, reference | −2.27 |

#### The density

| Bin | Density from | Density to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 0.000488 | 0.000977 | 174 | 0.52 ± 0.79 | 0.41 |
| 2 | 0.000977 | 0.00195 | 279 | −0.08 ± 1.09 | −0.23 |
| 3 | 0.00195 | 0.00391 | 368 | −0.76 ± 1.36 | −0.89 |
| 4 | 0.00391 | 0.00781 | 393 | −1.44 ± 0.51 | −1.50 |
| 5 | 0.00781 | 0.0156 | 557 | −2.08 ± 0.61 | −2.13 |
| 6 | 0.0156 | 0.0312 | 439 | −2.75 ± 0.56 | −2.73 |
| 7 | 0.0312 | 0.0625 | 609 | −3.53 ± 0.61 | −3.38 |
| 8 | 0.0625 | 0.125 | 637 | −4.03 ± 0.69 | −4.13 |
| 9 | 0.125 | 0.25 | 720 | −4.99 ± 0.76 | −4.95 |
| 10 | 0.25 | 0.5 | 841 | −6.11 ± 0.78, reference | −6.01 |
| 11 | 0.5 | 1 | 815 | −7.73 ± 0.86 | −7.71 |

#### The number of rules

| Bin | Rules from | Rules to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 1 | 1 | 857 | −0.86 ± 0.62, reference | 0.00 |
| 2 | 2 | 2 | 733 | −0.11 ± 0.55 | −0.41 |
| 3 | 3 | 4 | 845 | −0.20 ± 0.62 | −0.73 |
| 4 | 5 | 8 | 783 | −1.13 ± 0.28 | −1.12 |
| 5 | 9 | 16 | 585 | −1.67 ± 0.35 | −1.55 |
| 6 | 17 | 32 | 816 | −1.94 ± 0.34 | −1.91 |
| 7 | 33 | 64 | 534 | −2.28 ± 0.38 | −2.31 |
| 8 | 65 | 128 | 456 | −2.76 ± 0.47 | −2.70 |
| 9 | 129 | 256 | 223 | −2.98 ± 0.51 | −3.10 |

![F: V after correction](figures/F/V-after-correction.png)

![F: answer share after correction](figures/F/answer-share-after-correction.png)

![F: P after correction](figures/F/P-after-correction.png)

![F: M after correction](figures/F/M-after-correction.png)

![F: spread V](figures/F/spread-V.png)

![F: spread P](figures/F/spread-P.png)

![F: spread M](figures/F/spread-M.png)
