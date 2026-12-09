# Passport of `nvidia/nemotron-3.5-super-vl:free`

## How this passport was made

| Condition | Value |
|---|---|
| Model | `nvidia/nemotron-3.5-super-vl:free`, provider openrouter |
| Points purchased | from 2026-11-16 to 2026-11-23 |
| Passport built | 2026-12-09 by IEC 0.2.6 |
| Points | 6,077: 6,066 answered, 11 with a failed call |
| Tokens | 101,906,472 of the prompts, 131,809,368 of the answers |
| Cost | the tariff is not recorded |
| Trials | 87,360,050 of synchronization, 12,558,466 of replacements, 72,834,908 of background |
| Generation | temperature 0, top-p 1, seed 20260907, at most 131,072 tokens of an answer |
| Context window | 1,000,000 tokens |
| Tokenizer | nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16 |
| Protocol | 0.2 |
| Vocabulary | `v1_nemotron`, sha256:f9c79f1c8cb8e26b… |
| Measurement | `pilot_nemotron3_5_super_vl_v61` |
| License | the passport and the data: CC BY 4.0; the code: MIT |

The method is described in `docs/05-passport-model.md` of the repository.

## The main capacities

The instruction capacity is how many rules the model holds: at this number of rules the quality falls to one half. The fatigue capacity is how many words of the answer it holds: at this word the quality falls to one half.

|  | Instruction capacity, rules | Fatigue capacity, words |
|---|---|---|
| Synchronization: a word stands on its place | not determined | not determined |
| Replacements: a rule word is replaced correctly | 88.6 ± 2.6 | 23.3 ± 17.3 |
| Background: no false replacements | (6.2 ± 5,920.3)·10²⁰⁴ \* | (9.5 ± 471.1)·10³⁶ \* |

\* The number continues its law beyond the measured loads. An error larger than the number means that the capacity is known only roughly; its 95% interval stands in the section of the quantity.

## The standard stress test

The point of 50%: the task at which the combined error of the last word reaches one half for the median request.

| Quantity | Value |
|---|---|
| Text length, words | 1346 ± 97 |
| Number of rules | 26.9 ± 1.9 |
| Combined error of the last word, % | 50 |
| Combined error over the text for the median request, % | 31.9 ± 0.2 |

The errors at the point and the influence of the loads, by the kinds of errors. The errors of the background stand over the 100 errors; the influence is per 100 errors of the kind at the last word.

|  | Synchronization | Replacements | Background |
|---|---|---|---|
| Share of 100 errors at the point | 1.7 ± 0.2 | 98.3 ± 0.2 | 0.6 ± 0.2 |
| Errors over the text, % | 0.7 ± 0.1 | 31.5 ± 0.2 | 0.1 ± 0.0 |
| Influence of length | 0.9 ± 2.8 | 101.9 ± 0.3 | 25.0 ± 4.3 |
| Influence of density | 99.4 ± 1.8 | −3.5 ± 0.3 | 73.9 ± 4.3 |
| Influence of the number of rules | −0.4 ± 1.0 | 1.6 ± 0.1 | 1.1 ± 2.3 |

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
| Variance of the request shift, common to all requests | 1.98 ± 0.37 |
| Requests | 6,066 |
| Trials | 87,360,050 |
| Failures | 1,966,084 |
| Parameters | 176 |
| Removed bins | V1·S1 |

### The laws of the length grid

**The law of the length slices.** A two-asymptote hyperbola, chosen by the smallest QAIC among 3 forms; $\chi^2 = 88.4$ over 102 cells.

$$\eta_v(\ell) = \frac{1}{2}\left[(\kappa\,\ell + \lambda) + \mu - \sqrt{(\kappa\,\ell + \lambda - \mu)^2 + \kappa^2\omega^2}\,\right]$$

- $\eta_v(\ell)$ — the logit of a success of a word on its place in the slice of a text length;
- $\ell = \log_2 s$ — the binary logarithm of the word number $s$ in the answer;
- $\mu$ — the own level of the slice, the plateau of its curve at $s \to 0$, in the table of the slices.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $\kappa$ | the slope of the falling asymptote | −4.99 ± 5.46 |
| $\lambda$ | the intercept of the falling asymptote at the zero of the abscissa | 88.53 ± 96.37 |
| $\omega$ | the width of the corner | 2.88 ± 1.26 |

**The law of the plateau.** A slanted hyperbola, chosen by the smallest QAIC among 3 forms; $\chi^2 = 3.7$ over 12 slices.

$$\mu(u) = \mu + \frac{\kappa}{2}\left[(u - x_*) + \sqrt{(u - x_*)^2 + \omega^2}\,\right]$$

- $\mu(u)$ — the plateau of the length slices;
- $u = \log_2(v/20)$ — the binary logarithm of the text length $v$ counted from 20 words.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $\mu$ | the level | 6.39 ± 0.69 |
| $\kappa$ | the slope of the falling asymptote | 2.87 ± 1.71 |
| $x_*$ | the abscissa of the corner | 10.41 ± 0.27 |
| $\omega$ | the width of the corner | 0.0010 ± 0.00 |

On the bound of its range: $\omega$.

### The laws of the grid of the number of rules and the density

**The law of the slices of the number of rules.** A binary exponential, chosen by the smallest QAIC among 2 forms; $\chi^2 = 63.8$ over 73 cells.

$$\eta_m(x) = \mu - A\cdot 2^{\gamma x}$$

- $\eta_m(x)$ — the logit of the contribution of the number of rules and the density, relative to the reference cell;
- $x = \log_2(p/2^{-10})$ — the binary logarithm of the density $p = m/D$ counted from $2^{-10}$;
- $\mu$ — the own plateau of the slice of the number of rules, the level at the vanishing density, in the table of the slices.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $A$ | the amplitude of the change | 164.77 ± 502.12 |
| $\gamma$ | the exponent of the change per unit of the abscissa | 0.0072 ± 0.02 |

**The law of the number of rules.** A line, chosen by the smallest QAIC among 3 forms; $\chi^2 = 0.0$ over 9 slices.

$$M(x) = a + b\,x$$

- $M(x)$ — the plateau of the slices of the number of rules;
- $x = \log_2 m$ — the binary logarithm of the number of rules $m$.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $a$ | the value of the law at the zero of the abscissa | 171.66 ± 502.20 |
| $b$ | the slope | 0.13 ± 0.03 |

### The level

$$\alpha = \delta_{VS} + \delta_M$$

- $\alpha$ — the level of the quantity, the logit at the zero point of the loads;
- $\delta_{VS}$ — the shift of the length grid: the law of the plateaus at the zero of its axis;
- $\delta_M$ — the shift of the grid of the number of rules and the density: the law of the plateaus of the slices at one rule.

| Term | Value ± half-width |
|---|---|
| $\alpha$ | 178.05 ± 502.09 |
| $\delta_{VS}$ | 6.39 ± 0.69 |
| $\delta_M$ | 171.66 ± 502.20 |

### The capacities

| Capacity | q | By the law | By the bins |
|---|---|---|---|
| instruction capacity, rules | 0.5 | none: the law gives no root | at least 256, reserve left 178.05 |
| fatigue capacity, words | 0.5 | none: the law gives no root | - |

The instruction capacity is the number of rules at which the law of the number of rules, the law of the plateaus of the slices of the grid of the number of rules and the density, brings the logit to zero, and next to it the walk along those plateaus; by the law it is none when that law does not fall over its slices within its 95% interval, and more than 10¹² when its root lies past 2⁴⁰ rules. The fatigue capacity is the word at which the full law of the length grid at one rule and the vanishing density reaches zero, on a text of the same length: by the curve of the law, as for $H$.

### The bins after the correction

#### The cells of the length grid

| Cell | Text from | Text to | Word from | Word to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|---|---|
| V1·S1 | 1 | 20 | 1 | 10 | 25 | excluded | — |
| V1·S2 | 1 | 20 | 11 | 20 | 25 | 0.04 ± 2.16 | −0.81 |
| V2·S1 | 21 | 40 | 1 | 10 | 36 | −0.54 ± 1.35 | −0.72 |
| V2·S2 | 21 | 40 | 11 | 20 | 36 | −0.49 ± 1.29 | −0.81 |
| V2·S3 | 21 | 40 | 21 | 40 | 36 | −1.19 ± 0.70 | −0.88 |
| V3·S1 | 41 | 80 | 1 | 10 | 143 | −0.73 ± 1.04 | −0.72 |
| V3·S2 | 41 | 80 | 11 | 20 | 143 | −0.97 ± 0.89 | −0.81 |
| V3·S3 | 41 | 80 | 21 | 40 | 143 | −0.63 ± 0.71 | −0.88 |
| V3·S4 | 41 | 80 | 41 | 80 | 143 | −0.53 ± 0.65 | −0.96 |
| V4·S1 | 81 | 160 | 1 | 10 | 260 | −0.23 ± 0.77 | −0.72 |
| V4·S2 | 81 | 160 | 11 | 20 | 260 | −0.93 ± 0.63 | −0.81 |
| V4·S3 | 81 | 160 | 21 | 40 | 260 | −0.17 ± 0.68 | −0.88 |
| V4·S4 | 81 | 160 | 41 | 80 | 260 | −0.64 ± 0.60 | −0.96 |
| V4·S5 | 81 | 160 | 81 | 160 | 260 | −1.06 ± 0.64 | −1.05 |
| V5·S1 | 161 | 320 | 1 | 10 | 328 | −0.41 ± 0.95 | −0.72 |
| V5·S2 | 161 | 320 | 11 | 20 | 328 | −0.04 ± 1.01 | −0.81 |
| V5·S3 | 161 | 320 | 21 | 40 | 328 | −0.27 ± 0.82 | −0.88 |
| V5·S4 | 161 | 320 | 41 | 80 | 328 | −0.80 ± 0.55 | −0.96 |
| V5·S5 | 161 | 320 | 81 | 160 | 328 | −0.93 ± 0.54 | −1.06 |
| V5·S6 | 161 | 320 | 161 | 320 | 328 | −1.28 ± 0.53 | −1.17 |
| V6·S1 | 321 | 640 | 1 | 10 | 348 | 0.30 ± 1.17 | −0.72 |
| V6·S2 | 321 | 640 | 11 | 20 | 348 | −0.42 ± 0.94 | −0.81 |
| V6·S3 | 321 | 640 | 21 | 40 | 348 | −0.59 ± 0.69 | −0.88 |
| V6·S4 | 321 | 640 | 41 | 80 | 348 | −0.08 ± 0.68 | −0.96 |
| V6·S5 | 321 | 640 | 81 | 160 | 348 | −0.94 ± 0.59 | −1.06 |
| V6·S6 | 321 | 640 | 161 | 320 | 348 | −1.34 ± 0.55 | −1.17 |
| V6·S7 | 321 | 640 | 321 | 640 | 348 | −1.92 ± 0.54 | −1.31 |
| V7·S1 | 641 | 1,280 | 1 | 10 | 512 | −1.09 ± 0.77 | −0.72 |
| V7·S2 | 641 | 1,280 | 11 | 20 | 512 | −0.45 ± 0.81 | −0.81 |
| V7·S3 | 641 | 1,280 | 21 | 40 | 512 | −1.35 ± 0.75 | −0.88 |
| V7·S4 | 641 | 1,280 | 41 | 80 | 512 | −0.97 ± 0.65 | −0.96 |
| V7·S5 | 641 | 1,280 | 81 | 160 | 512 | −1.30 ± 0.53 | −1.06 |
| V7·S6 | 641 | 1,280 | 161 | 320 | 512 | −1.61 ± 0.52 | −1.17 |
| V7·S7 | 641 | 1,280 | 321 | 640 | 512 | −1.61 ± 0.50 | −1.32 |
| V7·S8 | 641 | 1,280 | 641 | 1,280 | 512 | −1.99 ± 0.53 | −1.49 |
| V8·S1 | 1,281 | 2,560 | 1 | 10 | 583 | 1.06 ± 1.98 | −0.72 |
| V8·S2 | 1,281 | 2,560 | 11 | 20 | 583 | 0.23 ± 1.59 | −0.81 |
| V8·S3 | 1,281 | 2,560 | 21 | 40 | 583 | −0.77 ± 1.05 | −0.88 |
| V8·S4 | 1,281 | 2,560 | 41 | 80 | 583 | −0.52 ± 0.72 | −0.96 |
| V8·S5 | 1,281 | 2,560 | 81 | 160 | 583 | −1.25 ± 0.65 | −1.06 |
| V8·S6 | 1,281 | 2,560 | 161 | 320 | 583 | −1.37 ± 0.57 | −1.17 |
| V8·S7 | 1,281 | 2,560 | 321 | 640 | 583 | −1.58 ± 0.55 | −1.32 |
| V8·S8 | 1,281 | 2,560 | 641 | 1,280 | 583 | −2.00 ± 0.58 | −1.50 |
| V8·S9 | 1,281 | 2,560 | 1,281 | 2,560 | 583 | −2.52 ± 0.57 | −1.73 |
| V9·S1 | 2,561 | 5,120 | 1 | 10 | 668 | −0.95 ± 1.73 | −0.72 |
| V9·S2 | 2,561 | 5,120 | 11 | 20 | 668 | 0.13 ± 2.99 | −0.81 |
| V9·S3 | 2,561 | 5,120 | 21 | 40 | 668 | −1.68 ± 0.75 | −0.88 |
| V9·S4 | 2,561 | 5,120 | 41 | 80 | 668 | −1.26 ± 0.62 | −0.96 |
| V9·S5 | 2,561 | 5,120 | 81 | 160 | 668 | −1.41 ± 0.54 | −1.06 |
| V9·S6 | 2,561 | 5,120 | 161 | 320 | 668 | −1.59 ± 0.53 | −1.17 |
| V9·S7 | 2,561 | 5,120 | 321 | 640 | 668 | −1.76 ± 0.51 | −1.32 |
| V9·S8 | 2,561 | 5,120 | 641 | 1,280 | 668 | −1.99 ± 0.53 | −1.50 |
| V9·S9 | 2,561 | 5,120 | 1,281 | 2,560 | 668 | −2.22 ± 0.52 | −1.75 |
| V9·S10 | 2,561 | 5,120 | 2,561 | 5,120 | 668 | −2.52 ± 0.53 | −2.05 |
| V10·S1 | 5,121 | 10,240 | 1 | 10 | 706 | 1.85 ± 4.10 | −0.72 |
| V10·S2 | 5,121 | 10,240 | 11 | 20 | 706 | 1.59 ± 4.34 | −0.81 |
| V10·S3 | 5,121 | 10,240 | 21 | 40 | 706 | 0.39 ± 2.88 | −0.88 |
| V10·S4 | 5,121 | 10,240 | 41 | 80 | 706 | −0.05 ± 1.48 | −0.96 |
| V10·S5 | 5,121 | 10,240 | 81 | 160 | 706 | −0.51 ± 0.78 | −1.06 |
| V10·S6 | 5,121 | 10,240 | 161 | 320 | 706 | −1.04 ± 0.74 | −1.17 |
| V10·S7 | 5,121 | 10,240 | 321 | 640 | 706 | −1.18 ± 0.72 | −1.32 |
| V10·S8 | 5,121 | 10,240 | 641 | 1,280 | 706 | −1.23 ± 0.71 | −1.50 |
| V10·S9 | 5,121 | 10,240 | 1,281 | 2,560 | 706 | −1.40 ± 0.71 | −1.75 |
| V10·S10 | 5,121 | 10,240 | 2,561 | 5,120 | 706 | −1.69 ± 0.67 | −2.07 |
| V10·S11 | 5,121 | 10,240 | 5,121 | 10,240 | 706 | −3.07 ± 0.70 | −2.50 |
| V11·S1 | 10,241 | 20,480 | 1 | 10 | 987 | 0.46 ± 6.33 | −0.72 |
| V11·S2 | 10,241 | 20,480 | 11 | 20 | 987 | 1.69 ± 6.28 | −0.81 |
| V11·S3 | 10,241 | 20,480 | 21 | 40 | 987 | −1.38 ± 1.40 | −0.88 |
| V11·S4 | 10,241 | 20,480 | 41 | 80 | 987 | −1.42 ± 0.68 | −0.96 |
| V11·S5 | 10,241 | 20,480 | 81 | 160 | 987 | −1.28 ± 0.67 | −1.06 |
| V11·S6 | 10,241 | 20,480 | 161 | 320 | 987 | −1.31 ± 0.63 | −1.17 |
| V11·S7 | 10,241 | 20,480 | 321 | 640 | 987 | −1.45 ± 0.60 | −1.32 |
| V11·S8 | 10,241 | 20,480 | 641 | 1,280 | 987 | −1.41 ± 0.60 | −1.50 |
| V11·S9 | 10,241 | 20,480 | 1,281 | 2,560 | 987 | −1.40 ± 0.60 | −1.75 |
| V11·S10 | 10,241 | 20,480 | 2,561 | 5,120 | 987 | −1.67 ± 0.58 | −2.07 |
| V11·S11 | 10,241 | 20,480 | 5,121 | 10,240 | 987 | −2.27 ± 0.69 | −2.53 |
| V11·S12 | 10,241 | 20,480 | 10,241 | 20,480 | 987 | −2.73 ± 0.69 | −3.15 |
| V12·S1 | 20,481 | 40,960 | 1 | 10 | 940 | 3.12 ± 4.64 | 0.06 |
| V12·S2 | 20,481 | 40,960 | 11 | 20 | 940 | 4.62 ± 2.02 | −0.04 |
| V12·S3 | 20,481 | 40,960 | 21 | 40 | 940 | 0.34 ± 5.21 | −0.11 |
| V12·S4 | 20,481 | 40,960 | 41 | 80 | 940 | −0.77 ± 0.69 | −0.19 |
| V12·S5 | 20,481 | 40,960 | 81 | 160 | 940 | −0.74 ± 0.72 | −0.29 |
| V12·S6 | 20,481 | 40,960 | 161 | 320 | 940 | −0.86 ± 0.63 | −0.41 |
| V12·S7 | 20,481 | 40,960 | 321 | 640 | 940 | −0.84 ± 0.62 | −0.57 |
| V12·S8 | 20,481 | 40,960 | 641 | 1,280 | 940 | −0.91 ± 0.62 | −0.76 |
| V12·S9 | 20,481 | 40,960 | 1,281 | 2,560 | 940 | −1.06 ± 0.75 | −1.01 |
| V12·S10 | 20,481 | 40,960 | 2,561 | 5,120 | 940 | −1.91 ± 0.99 | −1.35 |
| V12·S11 | 20,481 | 40,960 | 5,121 | 10,240 | 940 | −1.06 ± 0.68 | −1.84 |
| V12·S12 | 20,481 | 40,960 | 10,241 | 20,480 | 940 | −1.91 ± 0.70 | −2.57 |
| V12·S13 | 20,481 | 40,960 | 20,481 | 40,960 | 940 | −3.18 ± 0.64 | −3.21 |
| V13·S1 | 40,961 | 81,920 | 1 | 10 | 530 | 1.70 ± 2.36 | 2.80 |
| V13·S2 | 40,961 | 81,920 | 11 | 20 | 530 | 1.84 ± 2.15 | 2.69 |
| V13·S3 | 40,961 | 81,920 | 21 | 40 | 530 | 1.53 ± 1.69 | 2.62 |
| V13·S4 | 40,961 | 81,920 | 41 | 80 | 530 | 3.01 ± 2.03 | 2.53 |
| V13·S5 | 40,961 | 81,920 | 81 | 160 | 530 | 2.95 ± 1.82 | 2.42 |
| V13·S6 | 40,961 | 81,920 | 161 | 320 | 530 | 2.59 ± 1.81 | 2.28 |
| V13·S7 | 40,961 | 81,920 | 321 | 640 | 530 | 2.35 ± 1.80 | 2.11 |
| V13·S8 | 40,961 | 81,920 | 641 | 1,280 | 530 | 2.37 ± 1.83 | 1.89 |
| V13·S9 | 40,961 | 81,920 | 1,281 | 2,560 | 530 | 2.49 ± 1.80 | 1.59 |
| V13·S10 | 40,961 | 81,920 | 2,561 | 5,120 | 530 | 2.62 ± 1.84 | 1.17 |
| V13·S11 | 40,961 | 81,920 | 5,121 | 10,240 | 530 | 0.97 ± 2.10 | 0.56 |
| V13·S12 | 40,961 | 81,920 | 10,241 | 20,480 | 530 | −0.39 ± 2.73 | −0.36 |
| V13·S13 | 40,961 | 81,920 | 20,481 | 40,960 | 530 | −2.20 ± 0.83 | −1.80 |
| V13·S14 | 40,961 | 81,920 | 40,961 | 81,920 | 530 | −4.05 ± 0.63 | −3.50 |

#### The plateaus of the length slices

| Slice | Text, words from | Text, words to | Cells | Level ± half-width | Law | Note |
|---|---|---|---|---|---|---|
| 1 | 1 | 20 | 1 | — | — | not determined: fewer than two cells |
| 2 | 21 | 40 | 3 | −0.06 ± 0.65 | 0.00 |  |
| 3 | 41 | 80 | 4 | 0.18 ± 0.49 | 0.00 |  |
| 4 | 81 | 160 | 5 | 0.26 ± 0.27 | 0.00 |  |
| 5 | 161 | 320 | 6 | 0.21 ± 0.25 | 0.00 |  |
| 6 | 321 | 640 | 7 | 0.12 ± 0.27 | 0.00 |  |
| 7 | 641 | 1,280 | 8 | −0.29 ± 0.21 | 0.00 |  |
| 8 | 1,281 | 2,560 | 9 | −0.16 ± 0.30 | 0.00 |  |
| 9 | 2,561 | 5,120 | 10 | −0.46 ± 0.23 | 0.00 |  |
| 10 | 5,121 | 10,240 | 11 | 0.23 ± 0.52 | 0.00 |  |
| 11 | 10,241 | 20,480 | 12 | 0.08 ± 0.45 | 0.00 |  |
| 12 | 20,481 | 40,960 | 13 | 0.82 ± 0.46 | 0.82 |  |
| 13 | 40,961 | 81,920 | 14 | 3.60 ± 1.58 | 3.60 |  |

#### The cells of the grid of the number of rules and the density

| Cell | Rules from | Rules to | Density from | Density to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|---|---|
| M1·P1 | 1 | 1 | 0.000488 | 0.000977 | 180 | −164.85 ± 502.10 | −164.25 |
| M1·P2 | 1 | 1 | 0.000977 | 0.00195 | 58 | −165.13 ± 502.18 | −165.15 |
| M1·P3 | 1 | 1 | 0.00195 | 0.00391 | 59 | −165.96 ± 502.21 | −165.90 |
| M1·P4 | 1 | 1 | 0.00391 | 0.00781 | 75 | −167.61 ± 502.35 | −166.71 |
| M1·P5 | 1 | 1 | 0.00781 | 0.0156 | 93 | −167.13 ± 502.27 | −167.46 |
| M1·P6 | 1 | 1 | 0.0156 | 0.0312 | 95 | −168.29 ± 502.35 | −168.29 |
| M1·P7 | 1 | 1 | 0.0312 | 0.0625 | 60 | −168.95 ± 502.34 | −169.11 |
| M1·P8 | 1 | 1 | 0.0625 | 0.125 | 75 | −169.84 ± 502.34 | −170.11 |
| M1·P9 | 1 | 1 | 0.125 | 0.25 | 82 | −169.83 ± 502.27 | −170.95 |
| M1·P10 | 1 | 1 | 0.25 | 0.5 | 87 | −171.66 ± 502.20, reference | −171.75 |
| M2·P2 | 2 | 2 | 0.000977 | 0.00195 | 75 | −164.87 ± 502.15 | −165.02 |
| M2·P3 | 2 | 2 | 0.00195 | 0.00391 | 46 | −165.44 ± 502.20 | −165.77 |
| M2·P4 | 2 | 2 | 0.00391 | 0.00781 | 60 | −166.73 ± 502.22 | −166.58 |
| M2·P5 | 2 | 2 | 0.00781 | 0.0156 | 128 | −167.39 ± 502.26 | −167.33 |
| M2·P6 | 2 | 2 | 0.0156 | 0.0312 | 62 | −167.95 ± 502.26 | −168.16 |
| M2·P7 | 2 | 2 | 0.0312 | 0.0625 | 66 | −169.29 ± 502.29 | −168.99 |
| M2·P8 | 2 | 2 | 0.0625 | 0.125 | 68 | −169.58 ± 502.28 | −169.98 |
| M2·P9 | 2 | 2 | 0.125 | 0.25 | 79 | −170.41 ± 502.26 | −170.82 |
| M2·P10 | 2 | 2 | 0.25 | 0.5 | 65 | −171.17 ± 502.23 | −171.62 |
| M2·P11 | 2 | 2 | 0.5 | 1 | 64 | −172.55 ± 502.16 | −172.49 |
| M3·P2 | 3 | 4 | 0.000977 | 0.00195 | 150 | −166.44 ± 501.95 | −164.91 |
| M3·P3 | 3 | 4 | 0.00195 | 0.00391 | 56 | −165.62 ± 502.20 | −165.65 |
| M3·P4 | 3 | 4 | 0.00391 | 0.00781 | 31 | −166.32 ± 502.27 | −166.47 |
| M3·P5 | 3 | 4 | 0.00781 | 0.0156 | 45 | −166.86 ± 502.25 | −167.21 |
| M3·P6 | 3 | 4 | 0.0156 | 0.0312 | 53 | −168.10 ± 502.31 | −168.05 |
| M3·P7 | 3 | 4 | 0.0312 | 0.0625 | 126 | −169.26 ± 502.29 | −168.87 |
| M3·P8 | 3 | 4 | 0.0625 | 0.125 | 90 | −169.78 ± 502.27 | −169.86 |
| M3·P9 | 3 | 4 | 0.125 | 0.25 | 100 | −171.01 ± 502.23 | −170.71 |
| M3·P10 | 3 | 4 | 0.25 | 0.5 | 74 | −171.54 ± 502.23 | −171.50 |
| M3·P11 | 3 | 4 | 0.5 | 1 | 135 | −172.47 ± 502.18 | −172.38 |
| M3·P12 | 3 | 4 | 1 | 1 | 47 | −173.65 ± 502.09 | −172.91 |
| M4·P3 | 5 | 8 | 0.00195 | 0.00391 | 83 | −165.16 ± 502.20 | −165.53 |
| M4·P4 | 5 | 8 | 0.00391 | 0.00781 | 55 | −165.63 ± 502.22 | −166.34 |
| M4·P5 | 5 | 8 | 0.00781 | 0.0156 | 30 | −166.92 ± 502.47 | −167.09 |
| M4·P6 | 5 | 8 | 0.0156 | 0.0312 | 29 | −167.70 ± 502.32 | −167.93 |
| M4·P7 | 5 | 8 | 0.0312 | 0.0625 | 83 | −169.43 ± 502.28 | −168.75 |
| M4·P8 | 5 | 8 | 0.0625 | 0.125 | 81 | −170.37 ± 502.25 | −169.74 |
| M4·P9 | 5 | 8 | 0.125 | 0.25 | 131 | −170.84 ± 502.25 | −170.59 |
| M4·P10 | 5 | 8 | 0.25 | 0.5 | 101 | −171.46 ± 502.24 | −171.38 |
| M4·P11 | 5 | 8 | 0.5 | 1 | 75 | −172.25 ± 502.20 | −172.25 |
| M4·P12 | 5 | 8 | 1 | 1 | 119 | −173.16 ± 502.16 | −172.78 |
| M5·P4 | 9 | 16 | 0.00391 | 0.00781 | 64 | −166.56 ± 502.16 | −166.22 |
| M5·P5 | 9 | 16 | 0.00781 | 0.0156 | 48 | −166.43 ± 502.25 | −166.97 |
| M5·P6 | 9 | 16 | 0.0156 | 0.0312 | 24 | −166.70 ± 502.30 | −167.80 |
| M5·P7 | 9 | 16 | 0.0312 | 0.0625 | 73 | −169.39 ± 502.27 | −168.62 |
| M5·P8 | 9 | 16 | 0.0625 | 0.125 | 83 | −170.13 ± 502.27 | −169.62 |
| M5·P9 | 9 | 16 | 0.125 | 0.25 | 57 | −170.63 ± 502.25 | −170.46 |
| M5·P10 | 9 | 16 | 0.25 | 0.5 | 132 | −170.99 ± 502.25 | −171.26 |
| M5·P11 | 9 | 16 | 0.5 | 1 | 106 | −172.26 ± 502.18 | −172.13 |
| M5·P12 | 9 | 16 | 1 | 1 | 138 | −172.53 ± 502.17 | −172.66 |
| M6·P5 | 17 | 32 | 0.00781 | 0.0156 | 58 | −166.38 ± 502.25 | −166.85 |
| M6·P6 | 17 | 32 | 0.0156 | 0.0312 | 60 | −167.22 ± 502.31 | −167.68 |
| M6·P7 | 17 | 32 | 0.0312 | 0.0625 | 76 | −168.93 ± 502.27 | −168.50 |
| M6·P8 | 17 | 32 | 0.0625 | 0.125 | 86 | −170.19 ± 502.25 | −169.50 |
| M6·P9 | 17 | 32 | 0.125 | 0.25 | 36 | −170.86 ± 502.24 | −170.34 |
| M6·P10 | 17 | 32 | 0.25 | 0.5 | 47 | −171.10 ± 502.23 | −171.14 |
| M6·P11 | 17 | 32 | 0.5 | 1 | 115 | −171.84 ± 502.19 | −172.01 |
| M6·P12 | 17 | 32 | 1 | 1 | 107 | −172.52 ± 502.15 | −172.54 |
| M7·P6 | 33 | 64 | 0.0156 | 0.0312 | 41 | −167.13 ± 502.26 | −167.55 |
| M7·P7 | 33 | 64 | 0.0312 | 0.0625 | 43 | −168.28 ± 502.29 | −168.37 |
| M7·P8 | 33 | 64 | 0.0625 | 0.125 | 69 | −170.19 ± 502.28 | −169.37 |
| M7·P9 | 33 | 64 | 0.125 | 0.25 | 132 | −170.78 ± 502.25 | −170.21 |
| M7·P10 | 33 | 64 | 0.25 | 0.5 | 45 | −171.16 ± 502.23 | −171.01 |
| M7·P11 | 33 | 64 | 0.5 | 1 | 62 | −171.66 ± 502.19 | −171.88 |
| M7·P12 | 33 | 64 | 1 | 1 | 59 | −172.15 ± 502.12 | −172.41 |
| M8·P8 | 65 | 128 | 0.0625 | 0.125 | 65 | −169.85 ± 502.27 | −169.25 |
| M8·P9 | 65 | 128 | 0.125 | 0.25 | 81 | −170.00 ± 502.26 | −170.09 |
| M8·P10 | 65 | 128 | 0.25 | 0.5 | 154 | −170.84 ± 502.25 | −170.89 |
| M8·P11 | 65 | 128 | 0.5 | 1 | 117 | −171.45 ± 502.22 | −171.76 |
| M8·P12 | 65 | 128 | 1 | 1 | 65 | −172.05 ± 502.18 | −172.29 |
| M9·P9 | 129 | 256 | 0.125 | 0.25 | 74 | −169.54 ± 502.28 | −169.96 |
| M9·P10 | 129 | 256 | 0.25 | 0.5 | 101 | −170.10 ± 502.26 | −170.76 |
| M9·P11 | 129 | 256 | 0.5 | 1 | 231 | −171.43 ± 502.22 | −171.63 |
| M9·P12 | 129 | 256 | 1 | 1 | 146 | −172.91 ± 502.15 | −172.16 |

#### The plateaus of the slices of the number of rules

| Slice | Rules from | Rules to | Cells | Level ± half-width | Law | Note |
|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 9 | 0.12 ± 0.12 | 0.00 |  |
| 2 | 2 | 2 | 10 | 0.28 ± 0.11 | 0.13 |  |
| 3 | 3 | 4 | 11 | 0.12 ± 0.13 | 0.24 |  |
| 4 | 5 | 8 | 10 | 0.24 ± 0.14 | 0.37 |  |
| 5 | 9 | 16 | 9 | 0.46 ± 0.15 | 0.49 |  |
| 6 | 17 | 32 | 8 | 0.51 ± 0.14 | 0.61 |  |
| 7 | 33 | 64 | 7 | 0.64 ± 0.17 | 0.74 |  |
| 8 | 65 | 128 | 5 | 0.88 ± 0.19 | 0.86 |  |
| 9 | 129 | 256 | 4 | 1.19 ± 0.27 | 0.99 |  |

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
| Variance of the request shift, mean over the requests | 5.96 ± 0.69 |
| Requests | 6,066 |
| Trials | 12,558,466 |
| Failures | 9,920,208 |
| Parameters | 130 |
| Removed bins | V2·S2 |

### The variance of the request shift

The variance of the shift depends on the load:

$$\ln\sigma_j = z_j\cdot\gamma$$

- $\sigma_j$ — the standard deviation of the shift of the request $j$;
- $z_j$ — the row of the groups of the load of the request: its text length, density and number of rules;
- $\gamma$ — the parameters of the groups.

It has 29 parameters more than one variance, and $2\,\Delta\ln L$ = 3500.4. The variance of the table above is the mean over the requests. A group is taken with the other two axes averaged over the requests.

| Axis | Group | From | To | Share of the requests | $\sigma^2$ |
|---|---|---|---|---|---|
| text length, words | 1 | 1 | 80 | 0.03 | 1.48 ± 0.64 |
| text length, words | 2 | 81 | 160 | 0.04 | 1.70 ± 0.56 |
| text length, words | 3 | 161 | 320 | 0.05 | 2.04 ± 0.57 |
| text length, words | 4 | 321 | 640 | 0.06 | 1.65 ± 0.51 |
| text length, words | 5 | 641 | 1,280 | 0.08 | 1.43 ± 0.33 |
| text length, words | 6 | 1,281 | 2,560 | 0.10 | 1.83 ± 0.69 |
| text length, words | 7 | 2,561 | 5,120 | 0.11 | 1.62 ± 0.28 |
| text length, words | 8 | 5,121 | 10,240 | 0.12 | 2.09 ± 0.43 |
| text length, words | 9 | 10,241 | 20,480 | 0.16 | 2.42 ± 0.44 |
| text length, words | 10 | 20,481 | 40,960 | 0.15 | 2.40 ± 0.42 |
| text length, words | 11 | 40,961 | 81,920 | 0.09 | 3.93 ± 0.87 |
| density | 1 | 0.000488 | 0.000977 | 0.03 | 1.92 ± 0.98 |
| density | 2 | 0.000977 | 0.00195 | 0.05 | 2.65 ± 1.10 |
| density | 3 | 0.00195 | 0.00391 | 0.04 | 2.82 ± 0.99 |
| density | 4 | 0.00391 | 0.00781 | 0.05 | 4.72 ± 1.67 |
| density | 5 | 0.00781 | 0.0156 | 0.07 | 4.56 ± 1.24 |
| density | 6 | 0.0156 | 0.0312 | 0.06 | 4.78 ± 1.17 |
| density | 7 | 0.0312 | 0.0625 | 0.09 | 2.75 ± 0.70 |
| density | 8 | 0.0625 | 0.125 | 0.10 | 1.90 ± 0.49 |
| density | 9 | 0.125 | 0.25 | 0.13 | 1.88 ± 0.30 |
| density | 10 | 0.25 | 0.5 | 0.13 | 1.85 ± 0.42 |
| density | 11 | 0.5 | 1 | 0.15 | 1.29 ± 0.23 |
| density | 12 | 1 | 1 | 0.11 | 1.01 ± 0.26 |
| number of rules | 1 | 1 | 1 | 0.14 | 11.90 ± 2.79 |
| number of rules | 2 | 2 | 2 | 0.12 | 6.86 ± 1.22 |
| number of rules | 3 | 3 | 4 | 0.15 | 4.93 ± 0.84 |
| number of rules | 4 | 5 | 8 | 0.13 | 2.56 ± 0.46 |
| number of rules | 5 | 9 | 16 | 0.12 | 1.25 ± 0.35 |
| number of rules | 6 | 17 | 32 | 0.10 | 0.49 ± 0.10 |
| number of rules | 7 | 33 | 64 | 0.07 | 0.35 ± 0.06 |
| number of rules | 8 | 65 | 128 | 0.08 | 0.46 ± 0.22 |
| number of rules | 9 | 129 | 256 | 0.09 | 0.72 ± 0.18 |

The approximations through the groups, by the residuals in $\ln\sigma^2$, serve the eye.

| Axis | Approximation | Parameters | $\chi^2$ |
|---|---|---|---|
| text length, words | $a + b\,\log_2 v$ | $a$ = 0.51, $b$ = 0.13 | 31.6 over 11 groups |
| density | $a + b\,\log_2 p$ | $a$ = 1.07, $b$ = −0.35 | 45.7 over 12 groups |
| number of rules | $c + \frac{A}{m}$ | $c$ = 0.28, $A$ = 12.75 | 83.3 over 9 groups |

### The laws

**The law of the length slices.** A binary exponential, chosen by the smallest QAIC among 3 forms; $\chi^2 = 94.0$ over 103 cells.

$$\eta_v(\ell) = \mu - A\cdot 2^{\gamma \ell}$$

- $\eta_v(\ell)$ — the logit of a success of a rule word on its place in the slice of a text length;
- $\ell = \log_2 s$ — the binary logarithm of the word number $s$ in the answer;
- $\mu$ — the own level of the slice, the plateau of its curve at $s \to 0$, in the table of the slices.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $A$ | the amplitude of the change | 189.37 ± 3.62 |
| $\gamma$ | the exponent of the change per unit of the abscissa | 0.0050 ± 0.00 |

On the bound of its range: $\gamma$.

**The law of the levels of the slices.** A line, chosen by the smallest QAIC among 3 forms; $\chi^2 = 0.2$ over 13 slices.

$$\mu(u) = a + b\,u$$

- $\mu(u)$ — the level of the slices;
- $u = \log_2(v/20)$ — the binary logarithm of the text length $v$ counted from 20 words.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $a$ | the value of the law at the zero of the abscissa | 201.32 ± 3.74 |
| $b$ | the slope | 0.05 ± 0.06 |

**The law of the density.** A two-slope hyperbola, chosen by the smallest QAIC among 4 forms; $\chi^2 = 9.4$ over 11 bins.

$$P(x) = \mu + \beta\,(x - x_*) + \frac{\kappa}{2}\left[(x - x_*) + \sqrt{(x - x_*)^2 + \omega^2}\,\right]$$

- $P(x)$ — the contribution of the density to the logit of a success;
- $x = \log_2(p/2^{-10})$ — the binary logarithm of the density $p = m/D$ counted from $2^{-10}$.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $\mu$ | the level at the crossing of the asymptotes | 5.16 ± 4.19 |
| $\kappa$ | the change of the slope at the corner | −2.97 ± 0.98 |
| $x_*$ | the abscissa of the corner | 5.07 ± 0.50 |
| $\omega$ | the width of the corner | 3.27 ± 1.92 |
| $\beta$ | the slope of the left asymptote | 2.08 ± 0.60 |

**The law of the number of rules.** A line, chosen by the smallest QAIC among 3 forms; $\chi^2 = 18.2$ over 8 bins.

$$M(x) = a + b\,x$$

- $M(x)$ — the contribution of the number of rules to the logit of a success;
- $x = \log_2 m$ — the binary logarithm of the number of rules $m$.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $a$ | the value of the law at the zero of the abscissa | −2.66 ± 0.42 |
| $b$ | the slope | −0.33 ± 0.03 |

**The law of the rule number.** A line, chosen by the smallest QAIC among 3 forms; $\chi^2 = 6.1$ over 8 bins.

$$R(x) = a + b\,x$$

- $R(x)$ — the contribution of the rule number to the logit of a success;
- $x = \log_2 r$ — the binary logarithm of the number $r$ of the rule in the list.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $a$ | the value of the law at the zero of the abscissa | 0.52 ± 0.17 |
| $b$ | the slope | −0.43 ± 0.01 |

### The level

$$\alpha = \mu_0 + \mu_P + \lambda_M + \lambda_R$$

- $\alpha$ — the level of the quantity, the logit at the zero point of the loads;
- $\mu_0$ — the law of the levels of the slices at 20 words;
- $\mu_P$ — the law of the density at $p = 2^{-10}$;
- $\lambda_M$ — the law of the number of rules at one rule;
- $\lambda_R$ — the law of the rule number at the first rule of the list.

| Term | Value ± half-width |
|---|---|
| $\alpha$ | 192.36 ± 3.77 |
| $\mu_0$ | 201.32 ± 3.74 |
| $\mu_P$ | −6.83 ± 0.48 |
| $\lambda_M$ | −2.66 ± 0.42 |
| $\lambda_R$ | 0.52 ± 0.17 |

### The capacities

| Capacity | q | By the law | By the bins |
|---|---|---|---|
| instruction capacity, rules | 0.5 | 88.6 (86.0–91.3) | 84.7 |
| fatigue capacity, words | 0.5 | 23.3 (11.1–49.0) | - |

The instruction capacity is the number of rules at which the price of the list of rules, the number of rules and the rule numbers together, spends the level. The fatigue capacity is the word at which the full law of the length grid spends it, on a text of the same length.

### The bins after the correction

#### The cells of the length grid

| Cell | Text from | Text to | Word from | Word to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|---|---|
| V1·S1 | 1 | 20 | 1 | 10 | 25 | −190.93 ± 4.03 | −191.39 |
| V1·S2 | 1 | 20 | 11 | 20 | 25 | −192.92 ± 3.94 | −192.59 |
| V2·S1 | 21 | 40 | 1 | 10 | 31 | −190.38 ± 4.01 | −191.08 |
| V2·S2 | 21 | 40 | 11 | 20 | 36 | excluded | — |
| V2·S3 | 21 | 40 | 21 | 40 | 36 | −193.11 ± 3.79 | −192.86 |
| V3·S1 | 41 | 80 | 1 | 10 | 138 | −189.05 ± 3.84 | −190.49 |
| V3·S2 | 41 | 80 | 11 | 20 | 140 | −191.40 ± 3.76 | −191.63 |
| V3·S3 | 41 | 80 | 21 | 40 | 141 | −192.63 ± 3.76 | −192.29 |
| V3·S4 | 41 | 80 | 41 | 80 | 143 | −193.33 ± 3.73 | −192.92 |
| V4·S1 | 81 | 160 | 1 | 10 | 248 | −189.77 ± 3.77 | −190.33 |
| V4·S2 | 81 | 160 | 11 | 20 | 247 | −190.49 ± 3.73 | −191.49 |
| V4·S3 | 81 | 160 | 21 | 40 | 254 | −191.80 ± 3.72 | −192.13 |
| V4·S4 | 81 | 160 | 41 | 80 | 260 | −193.21 ± 3.72 | −192.79 |
| V4·S5 | 81 | 160 | 81 | 160 | 259 | −194.29 ± 3.72 | −193.41 |
| V5·S1 | 161 | 320 | 1 | 10 | 282 | −189.91 ± 3.67 | −190.46 |
| V5·S2 | 161 | 320 | 11 | 20 | 294 | −190.73 ± 3.70 | −191.64 |
| V5·S3 | 161 | 320 | 21 | 40 | 312 | −191.83 ± 3.72 | −192.28 |
| V5·S4 | 161 | 320 | 41 | 80 | 321 | −193.00 ± 3.72 | −192.94 |
| V5·S5 | 161 | 320 | 81 | 160 | 327 | −194.15 ± 3.72 | −193.61 |
| V5·S6 | 161 | 320 | 161 | 320 | 326 | −195.11 ± 3.73 | −194.23 |
| V6·S1 | 321 | 640 | 1 | 10 | 295 | −190.21 ± 3.68 | −190.40 |
| V6·S2 | 321 | 640 | 11 | 20 | 293 | −190.39 ± 3.72 | −191.55 |
| V6·S3 | 321 | 640 | 21 | 40 | 318 | −191.55 ± 3.72 | −192.21 |
| V6·S4 | 321 | 640 | 41 | 80 | 332 | −192.91 ± 3.73 | −192.86 |
| V6·S5 | 321 | 640 | 81 | 160 | 343 | −193.87 ± 3.73 | −193.53 |
| V6·S6 | 321 | 640 | 161 | 320 | 339 | −194.88 ± 3.73 | −194.20 |
| V6·S7 | 321 | 640 | 321 | 640 | 346 | −195.41 ± 3.73 | −194.83 |
| V7·S1 | 641 | 1,280 | 1 | 10 | 381 | −190.30 ± 3.68 | −190.42 |
| V7·S2 | 641 | 1,280 | 11 | 20 | 365 | −190.73 ± 3.71 | −191.59 |
| V7·S3 | 641 | 1,280 | 21 | 40 | 414 | −191.98 ± 3.72 | −192.24 |
| V7·S4 | 641 | 1,280 | 41 | 80 | 459 | −192.81 ± 3.72 | −192.90 |
| V7·S5 | 641 | 1,280 | 81 | 160 | 471 | −193.75 ± 3.72 | −193.57 |
| V7·S6 | 641 | 1,280 | 161 | 320 | 495 | −194.64 ± 3.72 | −194.24 |
| V7·S7 | 641 | 1,280 | 321 | 640 | 507 | −195.39 ± 3.73 | −194.92 |
| V7·S8 | 641 | 1,280 | 641 | 1,280 | 502 | −195.69 ± 3.73 | −195.54 |
| V8·S1 | 1,281 | 2,560 | 1 | 10 | 400 | −190.44 ± 3.67 | −190.38 |
| V8·S2 | 1,281 | 2,560 | 11 | 20 | 398 | −190.84 ± 3.70 | −191.57 |
| V8·S3 | 1,281 | 2,560 | 21 | 40 | 447 | −191.82 ± 3.72 | −192.23 |
| V8·S4 | 1,281 | 2,560 | 41 | 80 | 496 | −192.91 ± 3.72 | −192.88 |
| V8·S5 | 1,281 | 2,560 | 81 | 160 | 524 | −193.78 ± 3.72 | −193.55 |
| V8·S6 | 1,281 | 2,560 | 161 | 320 | 552 | −194.65 ± 3.73 | −194.22 |
| V8·S7 | 1,281 | 2,560 | 321 | 640 | 564 | −195.32 ± 3.73 | −194.90 |
| V8·S8 | 1,281 | 2,560 | 641 | 1,280 | 576 | −195.72 ± 3.73 | −195.57 |
| V8·S9 | 1,281 | 2,560 | 1,281 | 2,560 | 574 | −195.90 ± 3.73 | −196.19 |
| V9·S1 | 2,561 | 5,120 | 1 | 10 | 388 | −190.31 ± 3.64 | −190.34 |
| V9·S2 | 2,561 | 5,120 | 11 | 20 | 397 | −191.27 ± 3.68 | −191.51 |
| V9·S3 | 2,561 | 5,120 | 21 | 40 | 459 | −192.16 ± 3.71 | −192.16 |
| V9·S4 | 2,561 | 5,120 | 41 | 80 | 510 | −192.89 ± 3.72 | −192.82 |
| V9·S5 | 2,561 | 5,120 | 81 | 160 | 566 | −193.74 ± 3.72 | −193.49 |
| V9·S6 | 2,561 | 5,120 | 161 | 320 | 588 | −194.50 ± 3.72 | −194.16 |
| V9·S7 | 2,561 | 5,120 | 321 | 640 | 625 | −195.21 ± 3.72 | −194.83 |
| V9·S8 | 2,561 | 5,120 | 641 | 1,280 | 651 | −195.65 ± 3.73 | −195.51 |
| V9·S9 | 2,561 | 5,120 | 1,281 | 2,560 | 654 | −195.94 ± 3.73 | −196.19 |
| V9·S10 | 2,561 | 5,120 | 2,561 | 5,120 | 662 | −196.09 ± 3.73 | −196.80 |
| V10·S1 | 5,121 | 10,240 | 1 | 10 | 286 | −190.28 ± 3.62 | −190.31 |
| V10·S2 | 5,121 | 10,240 | 11 | 20 | 282 | −191.19 ± 3.68 | −191.44 |
| V10·S3 | 5,121 | 10,240 | 21 | 40 | 336 | −191.90 ± 3.72 | −192.10 |
| V10·S4 | 5,121 | 10,240 | 41 | 80 | 393 | −192.89 ± 3.72 | −192.75 |
| V10·S5 | 5,121 | 10,240 | 81 | 160 | 460 | −193.61 ± 3.72 | −193.41 |
| V10·S6 | 5,121 | 10,240 | 161 | 320 | 526 | −194.43 ± 3.72 | −194.09 |
| V10·S7 | 5,121 | 10,240 | 321 | 640 | 602 | −195.25 ± 3.72 | −194.76 |
| V10·S8 | 5,121 | 10,240 | 641 | 1,280 | 640 | −195.84 ± 3.73 | −195.44 |
| V10·S9 | 5,121 | 10,240 | 1,281 | 2,560 | 675 | −196.19 ± 3.73 | −196.12 |
| V10·S10 | 5,121 | 10,240 | 2,561 | 5,120 | 695 | −196.42 ± 3.73 | −196.80 |
| V10·S11 | 5,121 | 10,240 | 5,121 | 10,240 | 662 | −196.61 ± 3.74 | −197.43 |
| V11·S1 | 10,241 | 20,480 | 1 | 10 | 451 | −190.45 ± 3.63 | −190.50 |
| V11·S2 | 10,241 | 20,480 | 11 | 20 | 428 | −191.28 ± 3.68 | −191.64 |
| V11·S3 | 10,241 | 20,480 | 21 | 40 | 543 | −192.01 ± 3.69 | −192.29 |
| V11·S4 | 10,241 | 20,480 | 41 | 80 | 644 | −193.12 ± 3.71 | −192.95 |
| V11·S5 | 10,241 | 20,480 | 81 | 160 | 732 | −193.92 ± 3.72 | −193.62 |
| V11·S6 | 10,241 | 20,480 | 161 | 320 | 781 | −194.73 ± 3.73 | −194.29 |
| V11·S7 | 10,241 | 20,480 | 321 | 640 | 848 | −195.62 ± 3.73 | −194.96 |
| V11·S8 | 10,241 | 20,480 | 641 | 1,280 | 910 | −196.24 ± 3.73 | −195.64 |
| V11·S9 | 10,241 | 20,480 | 1,281 | 2,560 | 954 | −196.68 ± 3.74 | −196.32 |
| V11·S10 | 10,241 | 20,480 | 2,561 | 5,120 | 974 | −196.91 ± 3.74 | −197.00 |
| V11·S11 | 10,241 | 20,480 | 5,121 | 10,240 | 981 | −197.04 ± 3.74 | −197.69 |
| V11·S12 | 10,241 | 20,480 | 10,241 | 20,480 | 956 | −197.16 ± 3.74 | −198.30 |
| V12·S1 | 20,481 | 40,960 | 1 | 10 | 450 | −190.19 ± 3.64 | −190.41 |
| V12·S2 | 20,481 | 40,960 | 11 | 20 | 450 | −191.33 ± 3.66 | −191.58 |
| V12·S3 | 20,481 | 40,960 | 21 | 40 | 551 | −192.14 ± 3.69 | −192.23 |
| V12·S4 | 20,481 | 40,960 | 41 | 80 | 622 | −193.19 ± 3.71 | −192.89 |
| V12·S5 | 20,481 | 40,960 | 81 | 160 | 710 | −193.93 ± 3.72 | −193.56 |
| V12·S6 | 20,481 | 40,960 | 161 | 320 | 763 | −194.65 ± 3.73 | −194.23 |
| V12·S7 | 20,481 | 40,960 | 321 | 640 | 820 | −195.55 ± 3.73 | −194.90 |
| V12·S8 | 20,481 | 40,960 | 641 | 1,280 | 847 | −196.27 ± 3.73 | −195.58 |
| V12·S9 | 20,481 | 40,960 | 1,281 | 2,560 | 899 | −196.82 ± 3.74 | −196.26 |
| V12·S10 | 20,481 | 40,960 | 2,561 | 5,120 | 927 | −197.12 ± 3.74 | −196.95 |
| V12·S11 | 20,481 | 40,960 | 5,121 | 10,240 | 929 | −197.28 ± 3.74 | −197.63 |
| V12·S12 | 20,481 | 40,960 | 10,241 | 20,480 | 931 | −197.39 ± 3.74 | −198.32 |
| V12·S13 | 20,481 | 40,960 | 20,481 | 40,960 | 925 | −197.52 ± 3.74 | −198.92 |
| V13·S1 | 40,961 | 81,920 | 1 | 10 | 242 | −190.00 ± 3.48 | −190.66 |
| V13·S2 | 40,961 | 81,920 | 11 | 20 | 254 | −191.02 ± 3.56 | −191.78 |
| V13·S3 | 40,961 | 81,920 | 21 | 40 | 317 | −192.21 ± 3.63 | −192.44 |
| V13·S4 | 40,961 | 81,920 | 41 | 80 | 366 | −193.27 ± 3.67 | −193.10 |
| V13·S5 | 40,961 | 81,920 | 81 | 160 | 396 | −193.98 ± 3.69 | −193.77 |
| V13·S6 | 40,961 | 81,920 | 161 | 320 | 452 | −194.71 ± 3.71 | −194.45 |
| V13·S7 | 40,961 | 81,920 | 321 | 640 | 475 | −195.52 ± 3.73 | −195.11 |
| V13·S8 | 40,961 | 81,920 | 641 | 1,280 | 494 | −196.42 ± 3.74 | −195.79 |
| V13·S9 | 40,961 | 81,920 | 1,281 | 2,560 | 511 | −197.27 ± 3.76 | −196.47 |
| V13·S10 | 40,961 | 81,920 | 2,561 | 5,120 | 526 | −197.84 ± 3.77 | −197.16 |
| V13·S11 | 40,961 | 81,920 | 5,121 | 10,240 | 528 | −198.09 ± 3.77 | −197.84 |
| V13·S12 | 40,961 | 81,920 | 10,241 | 20,480 | 526 | −198.29 ± 3.77 | −198.53 |
| V13·S13 | 40,961 | 81,920 | 20,481 | 40,960 | 525 | −198.45 ± 3.78 | −199.22 |
| V13·S14 | 40,961 | 81,920 | 40,961 | 81,920 | 514 | −198.66 ± 3.78 | −199.79 |

#### The levels of the length slices

| Slice | Text, words from | Text, words to | Cells | Level ± half-width | Law | Note |
|---|---|---|---|---|---|---|
| 1 | 1 | 20 | 2 | −0.64 ± 4.01 | 0.00 |  |
| 2 | 21 | 40 | 2 | −0.27 ± 3.82 | 0.05 |  |
| 3 | 41 | 80 | 4 | 0.33 ± 3.75 | 0.09 |  |
| 4 | 81 | 160 | 5 | 0.48 ± 3.75 | 0.13 |  |
| 5 | 161 | 320 | 6 | 0.33 ± 3.75 | 0.17 |  |
| 6 | 321 | 640 | 7 | 0.41 ± 3.74 | 0.22 |  |
| 7 | 641 | 1,280 | 8 | 0.37 ± 3.74 | 0.26 |  |
| 8 | 1,281 | 2,560 | 9 | 0.39 ± 3.75 | 0.30 |  |
| 9 | 2,561 | 5,120 | 10 | 0.46 ± 3.76 | 0.35 |  |
| 10 | 5,121 | 10,240 | 11 | 0.53 ± 3.77 | 0.39 |  |
| 11 | 10,241 | 20,480 | 12 | 0.32 ± 3.77 | 0.44 |  |
| 12 | 20,481 | 40,960 | 13 | 0.38 ± 3.77 | 0.48 |  |
| 13 | 40,961 | 81,920 | 14 | 0.17 ± 3.80 | 0.52 |  |

#### The density

| Bin | Density from | Density to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 0.000488 | 0.000977 | 180 | −1.16 ± 0.40 | −1.00 |
| 2 | 0.000977 | 0.00195 | 283 | 0.75 ± 0.57 | 1.02 |
| 3 | 0.00195 | 0.00391 | 244 | 3.11 ± 0.56 | 2.67 |
| 4 | 0.00391 | 0.00781 | 285 | 4.25 ± 0.60 | 4.27 |
| 5 | 0.00781 | 0.0156 | 402 | 5.49 ± 0.55 | 5.49 |
| 6 | 0.0156 | 0.0312 | 364 | 6.29 ± 0.51 | 6.59 |
| 7 | 0.0312 | 0.0625 | 527 | 7.39 ± 0.47 | 7.26 |
| 8 | 0.0625 | 0.125 | 617 | 7.65 ± 0.47 | 7.53 |
| 9 | 0.125 | 0.25 | 772 | 7.28 ± 0.48 | 7.37 |
| 10 | 0.25 | 0.5 | 806 | 6.83 ± 0.48, reference | 7.01 |
| 11 | 0.5 | 1 | 905 | 6.34 ± 0.48 | 6.45 |
| 12 | 1 | 1 | 681 | 6.24 ± 0.49 | 6.13 |

#### The number of rules

| Bin | Rules from | Rules to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 1 | 1 | 864 | 2.66 ± 0.42, reference | 0.00 |
| 2 | 2 | 2 | 713 | 0.81 ± 0.18 | −0.33 |
| 3 | 3 | 4 | 907 | −0.63 ± 0.19 | −0.63 |
| 4 | 5 | 8 | 787 | −1.47 ± 0.20 | −0.94 |
| 5 | 9 | 16 | 725 | −1.95 ± 0.21 | −1.26 |
| 6 | 17 | 32 | 585 | −2.09 ± 0.20 | −1.58 |
| 7 | 33 | 64 | 451 | −2.05 ± 0.21 | −1.91 |
| 8 | 65 | 128 | 482 | −1.94 ± 0.22 | −2.22 |
| 9 | 129 | 256 | 552 | −1.96 ± 0.23 | −2.54 |

#### The rule number

| Bin | Rule number from | Rule number to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 1 | 1 | 6,040 | −0.52 ± 0.17, reference | 0.00 |
| 2 | 2 | 2 | 5,173 | −0.50 ± 0.14 | −0.43 |
| 3 | 3 | 4 | 4,464 | −0.70 ± 0.10 | −0.76 |
| 4 | 5 | 8 | 3,566 | −1.06 ± 0.08 | −1.13 |
| 5 | 9 | 16 | 2,787 | −1.52 ± 0.08 | −1.53 |
| 6 | 17 | 32 | 2,065 | −2.00 ± 0.08 | −1.95 |
| 7 | 33 | 64 | 1,484 | −2.47 ± 0.09 | −2.36 |
| 8 | 65 | 128 | 1,034 | −2.82 ± 0.09 | −2.78 |
| 9 | 129 | 256 | 551 | −3.05 ± 0.11 | −3.17 |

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
| Variance of the request shift, mean over the requests | 3.00 ± 0.46 |
| Requests | 5,338 |
| Trials | 72,834,908 |
| Failures | 93,190 |
| Parameters | 38 |
| Removed bins | text length 1, text length 2 |

### The variance of the request shift

The variance of the shift depends on the load:

$$\ln\sigma_j = z_j\cdot\gamma$$

- $\sigma_j$ — the standard deviation of the shift of the request $j$;
- $z_j$ — the row of the groups of the load of the request: its text length, density and number of rules;
- $\gamma$ — the parameters of the groups.

It has 26 parameters more than one variance, and $2\,\Delta\ln L$ = 319.6. The variance of the table above is the mean over the requests. A group is taken with the other two axes averaged over the requests.

| Axis | Group | From | To | Share of the requests | $\sigma^2$ |
|---|---|---|---|---|---|
| text length, words | 1 | 41 | 320 | 0.09 | 2.83 ± 2.21 |
| text length, words | 2 | 321 | 640 | 0.04 | 2.70 ± 1.35 |
| text length, words | 3 | 641 | 1,280 | 0.08 | 2.50 ± 0.90 |
| text length, words | 4 | 1,281 | 2,560 | 0.09 | 2.36 ± 0.64 |
| text length, words | 5 | 2,561 | 5,120 | 0.12 | 1.98 ± 0.38 |
| text length, words | 6 | 5,121 | 10,240 | 0.13 | 2.04 ± 0.48 |
| text length, words | 7 | 10,241 | 20,480 | 0.18 | 2.46 ± 0.43 |
| text length, words | 8 | 20,481 | 40,960 | 0.17 | 2.89 ± 0.52 |
| text length, words | 9 | 40,961 | 81,920 | 0.10 | 4.45 ± 1.11 |
| density | 1 | 0.000488 | 0.000977 | 0.03 | 3.27 ± 2.32 |
| density | 2 | 0.000977 | 0.00195 | 0.05 | 2.62 ± 2.14 |
| density | 3 | 0.00195 | 0.00391 | 0.05 | 3.04 ± 1.77 |
| density | 4 | 0.00391 | 0.00781 | 0.05 | 2.41 ± 1.17 |
| density | 5 | 0.00781 | 0.0156 | 0.08 | 3.44 ± 1.35 |
| density | 6 | 0.0156 | 0.0312 | 0.07 | 4.22 ± 1.23 |
| density | 7 | 0.0312 | 0.0625 | 0.10 | 2.41 ± 0.57 |
| density | 8 | 0.0625 | 0.125 | 0.12 | 1.64 ± 0.32 |
| density | 9 | 0.125 | 0.25 | 0.14 | 1.80 ± 0.34 |
| density | 10 | 0.25 | 0.5 | 0.15 | 2.01 ± 0.42 |
| density | 11 | 0.5 | 1 | 0.16 | 4.28 ± 1.02 |
| number of rules | 1 | 1 | 1 | 0.16 | 4.23 ± 1.18 |
| number of rules | 2 | 2 | 2 | 0.13 | 3.75 ± 0.82 |
| number of rules | 3 | 3 | 4 | 0.16 | 2.79 ± 0.67 |
| number of rules | 4 | 5 | 8 | 0.13 | 2.50 ± 0.61 |
| number of rules | 5 | 9 | 16 | 0.11 | 2.16 ± 0.56 |
| number of rules | 6 | 17 | 32 | 0.09 | 2.11 ± 0.48 |
| number of rules | 7 | 33 | 64 | 0.07 | 1.55 ± 0.46 |
| number of rules | 8 | 65 | 128 | 0.08 | 1.37 ± 0.37 |
| number of rules | 9 | 129 | 256 | 0.07 | 2.25 ± 0.65 |

The approximations through the groups, by the residuals in $\ln\sigma^2$, serve the eye.

| Axis | Approximation | Parameters | $\chi^2$ |
|---|---|---|---|
| text length, words | $c + \frac{A}{v}$ | $c$ = 2.54, $A$ = 3.0·10⁻¹⁴ | 32.0 over 9 groups |
| density | $a + b\,\log_2 p$ | $a$ = 2.25, $b$ = −0.04 | 66.5 over 11 groups |
| number of rules | $c + \frac{A}{1 + m/m_0}$ | $c$ = 1.68, $A$ = 4.49, $m_0$ = 1.43 | 8.6 over 9 groups |

### The laws

The laws run through the bins without the poorly determined ones; a bin weighs $1/(\sigma_i^2 + \tau^2)$, its own variance and the scatter of the bins around the law, and the errors are carried by the full covariance of the bins.

**The law of the length.** A line, chosen by the smallest QAIC among 3 forms; $\chi^2 = 28.3$ over 11 bins.

$$V(u) = a + b\,u$$

- $V(u)$ — the contribution of the text length to the logit of no misfire;
- $u = \log_2(v/20)$ — the binary logarithm of the text length $v$ counted from 20 words.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $a$ | the value of the law at the zero of the abscissa | 6.66 ± 0.69 |
| $b$ | the slope | −0.11 ± 0.08 |

**The law of the share of the answer.** A line, chosen by the smallest QAIC among 2 forms; $\chi^2 = 10.2$ over 9 bins.

$$Q(q) = a + b\,q$$

- $Q(q)$ — the contribution of the share of the answer to the logit of no misfire;
- $q = s/v$ — the share of the answer already written.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $a$ | the value of the law at the zero of the abscissa | 1.69 ± 0.27 |
| $b$ | the slope | −1.65 ± 0.26 |

A fall of 1.65 over the whole answer.

**The law of the density.** A logarithm plus a line, chosen by the smallest QAIC among 4 forms; $\chi^2 = 5.8$ over 10 bins.

$$P(x) = a + b\,x + c\,p$$

- $P(x)$ — the contribution of the density to the logit of no misfire;
- $x = \log_2(p/2^{-10})$ — the binary logarithm of the density $p = m/D$ counted from $2^{-10}$, and $p$ the density itself.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $a$ | the value of the law at the zero of the abscissa | 6.50 ± 0.59 |
| $b$ | the coefficient of the logarithm of the load | −0.87 ± 0.10 |
| $c$ | the coefficient of the load | 1.78 ± 0.96 |

**The law of the number of rules.** A line, chosen by the smallest QAIC among 3 forms; $\chi^2 = 6.4$ over 8 bins.

$$M(x) = a + b\,x$$

- $M(x)$ — the contribution of the number of rules to the logit of no misfire;
- $x = \log_2 m$ — the binary logarithm of the number of rules $m$.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $a$ | the value of the law at the zero of the abscissa | 0.32 ± 0.36 |
| $b$ | the slope | −0.02 ± 0.04 |

### The level

$$\alpha_F = V(20) + Q(0) + \delta_P + M(1)$$

- $\alpha_F$ — the level of the quantity, the logit at the zero point of the loads;
- $V(20)$ — the law of the length at 20 words;
- $Q(0)$ — the law of the share of the answer at its start;
- $\delta_P$ — the maximum of the law of the density;
- $M(1)$ — the law of the number of rules at one rule.

| Term | Value ± half-width |
|---|---|
| $\alpha_F$ | 15.18 ± 0.94 |
| $V(20)$ | 6.66 ± 0.69 |
| $Q(0)$ | 1.69 ± 0.27 |
| $\delta_P$ | 6.50 ± 0.59 |
| $M(1)$ | 0.32 ± 0.36 |

The maximum of the law of the density stands at the density 0.0010. The edge of the measured area: 256 rules and 81,920 words.

### The capacities

| Capacity | q | By the law | By the bins |
|---|---|---|---|
| instruction capacity, rules | 0.5 | 6.2·10²⁰⁴ (0.0–more than 10³⁰⁸), continuation of the law | at least 256, reserve left 14.70 |
| fatigue capacity, words | 0.5 | 9.5·10³⁶ (2.7·10¹⁵–3.3·10⁵⁸), continuation of the law | - |

The instruction capacity is the number of rules at the zero point. The fatigue capacity is the number of the last word of a text of the same length at the zero point.

### The bins after the correction

#### The text length

| Bin | Text, words from | Text, words to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 1 | 20 | 22 | excluded | — |
| 2 | 21 | 40 | 17 | excluded | — |
| 3 | 41 | 80 | 82 | 1.81 ± 1.64 | −0.22 |
| 4 | 81 | 160 | 145 | 1.15 ± 1.17 | −0.34 |
| 5 | 161 | 320 | 240 | 0.50 ± 0.75 | −0.44 |
| 6 | 321 | 640 | 233 | −0.05 ± 0.74 | −0.56 |
| 7 | 641 | 1,280 | 422 | −0.95 ± 0.66 | −0.67 |
| 8 | 1,281 | 2,560 | 506 | −1.24 ± 0.68 | −0.78 |
| 9 | 2,561 | 5,120 | 653 | −1.37 ± 0.69 | −0.89 |
| 10 | 5,121 | 10,240 | 672 | −1.17 ± 0.70 | −1.01 |
| 11 | 10,241 | 20,480 | 942 | −1.20 ± 0.72 | −1.12 |
| 12 | 20,481 | 40,960 | 914 | −1.35 ± 0.74 | −1.23 |
| 13 | 40,961 | 81,920 | 529 | −0.39 ± 0.83 | −1.34 |

#### The share of the answer

| Bin | Share from | Share to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 0 | 0.1 | 5,339 | −0.34 ± 0.14 | −0.08 |
| 2 | 0.1 | 0.2 | 5,343 | −0.16 ± 0.12 | −0.25 |
| 3 | 0.2 | 0.3 | 5,336 | −0.38 ± 0.13 | −0.41 |
| 4 | 0.3 | 0.4 | 5,326 | −0.55 ± 0.14 | −0.58 |
| 5 | 0.4 | 0.5 | 5,326 | −0.67 ± 0.11 | −0.74 |
| 6 | 0.5 | 0.6 | 5,323 | −0.86 ± 0.14 | −0.91 |
| 7 | 0.6 | 0.7 | 5,323 | −1.04 ± 0.16 | −1.07 |
| 8 | 0.7 | 0.8 | 5,315 | −1.33 ± 0.23 | −1.24 |
| 9 | 0.8 | 0.9 | 5,309 | −1.50 ± 0.27 | −1.40 |
| 10 | 0.9 | 1 | 5,319 | −1.69 ± 0.27, reference | −1.57 |

#### The density

| Bin | Density from | Density to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 0.000488 | 0.000977 | 180 | 0.03 ± 1.07 | 0.56 |
| 2 | 0.000977 | 0.00195 | 283 | −0.23 ± 1.00 | −0.39 |
| 3 | 0.00195 | 0.00391 | 244 | −1.16 ± 0.65 | −1.19 |
| 4 | 0.00391 | 0.00781 | 285 | −2.29 ± 0.59 | −2.04 |
| 5 | 0.00781 | 0.0156 | 402 | −2.33 ± 0.61 | −2.81 |
| 6 | 0.0156 | 0.0312 | 364 | −3.37 ± 0.58 | −3.66 |
| 7 | 0.0312 | 0.0625 | 527 | −4.78 ± 0.55 | −4.48 |
| 8 | 0.0625 | 0.125 | 617 | −5.64 ± 0.55 | −5.41 |
| 9 | 0.125 | 0.25 | 772 | −5.94 ± 0.56 | −6.13 |
| 10 | 0.25 | 0.5 | 806 | −6.50 ± 0.59, reference | −6.66 |
| 11 | 0.5 | 1 | 897 | −6.97 ± 0.61 | −6.95 |

#### The number of rules

| Bin | Rules from | Rules to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 1 | 1 | 864 | −0.32 ± 0.36, reference | 0.00 |
| 2 | 2 | 2 | 713 | −0.02 ± 0.18 | −0.02 |
| 3 | 3 | 4 | 860 | 0.08 ± 0.22 | −0.04 |
| 4 | 5 | 8 | 668 | 0.08 ± 0.24 | −0.06 |
| 5 | 9 | 16 | 587 | 0.02 ± 0.26 | −0.08 |
| 6 | 17 | 32 | 478 | −0.44 ± 0.28 | −0.11 |
| 7 | 33 | 64 | 392 | −0.49 ± 0.27 | −0.13 |
| 8 | 65 | 128 | 417 | −0.26 ± 0.31 | −0.15 |
| 9 | 129 | 256 | 398 | 0.32 ± 0.40 | −0.17 |

![F: V after correction](figures/F/V-after-correction.png)

![F: answer share after correction](figures/F/answer-share-after-correction.png)

![F: P after correction](figures/F/P-after-correction.png)

![F: M after correction](figures/F/M-after-correction.png)

![F: spread V](figures/F/spread-V.png)

![F: spread P](figures/F/spread-P.png)

![F: spread M](figures/F/spread-M.png)
