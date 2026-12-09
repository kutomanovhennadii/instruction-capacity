# Passport of `nvidia/nemotron-3.5-lightning-30b-a3b`

## How this passport was made

| Condition | Value |
|---|---|
| Model | `nvidia/nemotron-3.5-lightning-30b-a3b`, provider nvidia |
| Points purchased | from 2026-12-04 to 2026-12-09 |
| Passport built | 2026-12-09 by IEC 0.2.6 |
| Points | 2,801: 2,800 answered, 1 with a failed call |
| Tokens | 9,386,564 of the prompts, 39,589,367 of the answers |
| Cost | the tariff is not recorded |
| Trials | 7,740,200 of synchronization, 672,002 of replacements, 4,091,629 of background |
| Generation | temperature 0, top-p 1, seed 20260907, at most 36,000 tokens of an answer |
| Context window | 1,000,000 tokens |
| Tokenizer | nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 |
| Protocol | 0.2 |
| Vocabulary | `v1_nemotron`, sha256:f9c79f1c8cb8e26b… |
| Measurement | `pilot_nemotron3_5_lightning_reasoning_v74` |
| License | the passport and the data: CC BY 4.0; the code: MIT |

The method is described in `docs/05-passport-model.md` of the repository.

## The main capacities

The instruction capacity is how many rules the model holds: at this number of rules the quality falls to one half. The fatigue capacity is how many words of the answer it holds: at this word the quality falls to one half.

|  | Instruction capacity, rules | Fatigue capacity, words |
|---|---|---|
| Synchronization: a word stands on its place | not determined | 10,262 ± 4,975 |
| Replacements: a rule word is replaced correctly | 17.2 ± 3.3 | 2,549 ± 814 |
| Background: no false replacements | not determined | (8.8 ± 91.0)·10¹¹ \* |

\* The number continues its law beyond the measured loads. An error larger than the number means that the capacity is known only roughly; its 95% interval stands in the section of the quantity.

## The standard stress test

The point of 50%: the task at which the combined error of the last word reaches one half for the median request.

| Quantity | Value |
|---|---|
| Text length, words | 1271 ± 88 |
| Number of rules | 25.4 ± 1.8 |
| Combined error of the last word, % | 50 |
| Combined error over the text for the median request, % | 25.6 ± 1.1 |

The errors at the point and the influence of the loads, by the kinds of errors. The errors of the background stand over the 100 errors; the influence is per 100 errors of the kind at the last word.

|  | Synchronization | Replacements | Background |
|---|---|---|---|
| Share of 100 errors at the point | 35.5 ± 8.0 | 64.5 ± 8.0 | 0.4 ± 0.2 |
| Errors over the text, % | 8.0 ± 1.6 | 19.8 ± 1.9 | 0.2 ± 0.1 |
| Influence of length | 68.0 ± 9.3 | 85.0 ± 7.6 | 44.3 ± 8.9 |
| Influence of density | 41.2 ± 9.2 | −1.5 ± 10.5 | 68.2 ± 10.9 |
| Influence of the number of rules | −9.3 ± 3.3 | 16.4 ± 5.8 | −12.4 ± 10.3 |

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
| Variance of the request shift, common to all requests | 6.34 ± 0.55 |
| Requests | 2,800 |
| Trials | 7,740,200 |
| Failures | 2,975,882 |
| Parameters | 138 |
| Removed bins | none |

### The laws of the length grid

**The law of the length slices.** A two-asymptote hyperbola, chosen by the smallest QAIC among 3 forms; $\chi^2 = 27.5$ over 77 cells.

$$\eta_v(\ell) = \frac{1}{2}\left[(\kappa\,\ell + \lambda) + \mu - \sqrt{(\kappa\,\ell + \lambda - \mu)^2 + \kappa^2\omega^2}\,\right]$$

- $\eta_v(\ell)$ — the logit of a success of a word on its place in the slice of a text length;
- $\ell = \log_2 s$ — the binary logarithm of the word number $s$ in the answer;
- $\mu$ — the own level of the slice, the plateau of its curve at $s \to 0$, in the table of the slices.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $\kappa$ | the slope of the falling asymptote | −2.30 ± 0.66 |
| $\lambda$ | the intercept of the falling asymptote at the zero of the abscissa | 28.60 ± 10.11 |
| $\omega$ | the width of the corner | 3.61 ± 0.70 |

**The law of the plateau.** A line, chosen by the smallest QAIC among 3 forms; $\chi^2 = 10.3$ over 11 slices.

$$\mu(u) = a + b\,u$$

- $\mu(u)$ — the plateau of the length slices;
- $u = \log_2(v/20)$ — the binary logarithm of the text length $v$ counted from 20 words.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $a$ | the value of the law at the zero of the abscissa | 8.40 ± 1.18 |
| $b$ | the slope | −0.57 ± 0.13 |

### The laws of the grid of the number of rules and the density

**The law of the slices of the number of rules.** A binary exponential, chosen by the smallest QAIC among 2 forms; $\chi^2 = 38.8$ over 61 cells.

$$\eta_m(x) = \mu - A\cdot 2^{\gamma x}$$

- $\eta_m(x)$ — the logit of the contribution of the number of rules and the density, relative to the reference cell;
- $x = \log_2(p/2^{-10})$ — the binary logarithm of the density $p = m/D$ counted from $2^{-10}$;
- $\mu$ — the own plateau of the slice of the number of rules, the level at the vanishing density, in the table of the slices.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $A$ | the amplitude of the change | 0.94 ± 1.02 |
| $\gamma$ | the exponent of the change per unit of the abscissa | 0.25 ± 0.12 |

**The law of the number of rules.** A line, chosen by the smallest QAIC among 3 forms; $\chi^2 = 0.6$ over 8 slices.

$$M(x) = a + b\,x$$

- $M(x)$ — the plateau of the slices of the number of rules;
- $x = \log_2 m$ — the binary logarithm of the number of rules $m$.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $a$ | the value of the law at the zero of the abscissa | 4.29 ± 1.86 |
| $b$ | the slope | 0.22 ± 0.08 |

### The level

$$\alpha = \delta_{VS} + \delta_M$$

- $\alpha$ — the level of the quantity, the logit at the zero point of the loads;
- $\delta_{VS}$ — the shift of the length grid: the law of the plateaus at the zero of its axis;
- $\delta_M$ — the shift of the grid of the number of rules and the density: the law of the plateaus of the slices at one rule.

| Term | Value ± half-width |
|---|---|
| $\alpha$ | 12.69 ± 1.83 |
| $\delta_{VS}$ | 8.40 ± 1.18 |
| $\delta_M$ | 4.29 ± 1.86 |

### The capacities

| Capacity | q | By the law | By the bins |
|---|---|---|---|
| instruction capacity, rules | 0.5 | none: the law gives no root | at least 128, reserve left 12.55 |
| fatigue capacity, words | 0.5 | 10,262 (6,319–16,664) | - |

The instruction capacity is the number of rules at which the law of the number of rules, the law of the plateaus of the slices of the grid of the number of rules and the density, brings the logit to zero, and next to it the walk along those plateaus; by the law it is none when that law does not fall over its slices within its 95% interval, and more than 10¹² when its root lies past 2⁴⁰ rules. The fatigue capacity is the word at which the full law of the length grid at one rule and the vanishing density reaches zero, on a text of the same length: by the curve of the law, as for $H$.

### The bins after the correction

#### The cells of the length grid

| Cell | Text from | Text to | Word from | Word to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|---|---|
| V1·S1 | 1 | 20 | 1 | 10 | 13 | −1.47 ± 1.53 | −1.06 |
| V1·S2 | 1 | 20 | 11 | 20 | 13 | −1.28 ± 2.43 | −1.37 |
| V2·S1 | 21 | 40 | 1 | 10 | 40 | −1.38 ± 1.92 | −1.59 |
| V2·S2 | 21 | 40 | 11 | 20 | 40 | −2.49 ± 1.09 | −1.88 |
| V2·S3 | 21 | 40 | 21 | 40 | 40 | −2.24 ± 1.13 | −2.12 |
| V3·S1 | 41 | 80 | 1 | 10 | 106 | −2.22 ± 1.01 | −2.10 |
| V3·S2 | 41 | 80 | 11 | 20 | 106 | −2.17 ± 1.12 | −2.38 |
| V3·S3 | 41 | 80 | 21 | 40 | 106 | −2.36 ± 1.16 | −2.60 |
| V3·S4 | 41 | 80 | 41 | 80 | 106 | −3.34 ± 1.01 | −2.91 |
| V4·S1 | 81 | 160 | 1 | 10 | 173 | −2.62 ± 1.10 | −2.59 |
| V4·S2 | 81 | 160 | 11 | 20 | 173 | −2.25 ± 1.20 | −2.85 |
| V4·S3 | 81 | 160 | 21 | 40 | 173 | −2.19 ± 1.07 | −3.06 |
| V4·S4 | 81 | 160 | 41 | 80 | 173 | −3.32 ± 0.99 | −3.35 |
| V4·S5 | 81 | 160 | 81 | 160 | 173 | −4.32 ± 1.00 | −3.75 |
| V5·S1 | 161 | 320 | 1 | 10 | 257 | −2.77 ± 0.89 | −3.11 |
| V5·S2 | 161 | 320 | 11 | 20 | 257 | −2.49 ± 0.93 | −3.35 |
| V5·S3 | 161 | 320 | 21 | 40 | 257 | −2.60 ± 0.88 | −3.55 |
| V5·S4 | 161 | 320 | 41 | 80 | 257 | −3.54 ± 0.93 | −3.81 |
| V5·S5 | 161 | 320 | 81 | 160 | 257 | −4.18 ± 1.02 | −4.18 |
| V5·S6 | 161 | 320 | 161 | 320 | 257 | −4.33 ± 0.86 | −4.71 |
| V6·S1 | 321 | 640 | 1 | 10 | 400 | −4.15 ± 0.90 | −3.62 |
| V6·S2 | 321 | 640 | 11 | 20 | 400 | −3.93 ± 0.91 | −3.85 |
| V6·S3 | 321 | 640 | 21 | 40 | 400 | −4.10 ± 0.91 | −4.03 |
| V6·S4 | 321 | 640 | 41 | 80 | 400 | −4.27 ± 0.88 | −4.28 |
| V6·S5 | 321 | 640 | 81 | 160 | 400 | −4.57 ± 0.87 | −4.62 |
| V6·S6 | 321 | 640 | 161 | 320 | 400 | −5.37 ± 0.88 | −5.10 |
| V6·S7 | 321 | 640 | 321 | 640 | 400 | −5.27 ± 0.87 | −5.78 |
| V7·S1 | 641 | 1,280 | 1 | 10 | 517 | −5.28 ± 0.94 | −4.12 |
| V7·S2 | 641 | 1,280 | 11 | 20 | 517 | −4.99 ± 0.97 | −4.34 |
| V7·S3 | 641 | 1,280 | 21 | 40 | 517 | −5.18 ± 0.95 | −4.51 |
| V7·S4 | 641 | 1,280 | 41 | 80 | 517 | −5.16 ± 0.94 | −4.74 |
| V7·S5 | 641 | 1,280 | 81 | 160 | 517 | −5.39 ± 0.92 | −5.06 |
| V7·S6 | 641 | 1,280 | 161 | 320 | 517 | −5.73 ± 0.91 | −5.50 |
| V7·S7 | 641 | 1,280 | 321 | 640 | 517 | −6.45 ± 0.91 | −6.14 |
| V7·S8 | 641 | 1,280 | 641 | 1,280 | 517 | −7.00 ± 0.91 | −7.00 |
| V8·S1 | 1,281 | 2,560 | 1 | 10 | 472 | −5.09 ± 1.20 | −4.70 |
| V8·S2 | 1,281 | 2,560 | 11 | 20 | 472 | −5.00 ± 1.21 | −4.90 |
| V8·S3 | 1,281 | 2,560 | 21 | 40 | 472 | −4.99 ± 1.20 | −5.06 |
| V8·S4 | 1,281 | 2,560 | 41 | 80 | 472 | −5.08 ± 1.18 | −5.27 |
| V8·S5 | 1,281 | 2,560 | 81 | 160 | 472 | −5.28 ± 1.14 | −5.56 |
| V8·S6 | 1,281 | 2,560 | 161 | 320 | 472 | −5.82 ± 1.08 | −5.97 |
| V8·S7 | 1,281 | 2,560 | 321 | 640 | 472 | −6.61 ± 1.00 | −6.55 |
| V8·S8 | 1,281 | 2,560 | 641 | 1,280 | 472 | −7.91 ± 0.97 | −7.37 |
| V8·S9 | 1,281 | 2,560 | 1,281 | 2,560 | 472 | −9.17 ± 0.97 | −8.45 |
| V9·S1 | 2,561 | 5,120 | 1 | 10 | 425 | −4.61 ± 1.37 | −5.20 |
| V9·S2 | 2,561 | 5,120 | 11 | 20 | 425 | −4.66 ± 1.34 | −5.39 |
| V9·S3 | 2,561 | 5,120 | 21 | 40 | 425 | −4.51 ± 1.38 | −5.54 |
| V9·S4 | 2,561 | 5,120 | 41 | 80 | 425 | −4.49 ± 1.36 | −5.74 |
| V9·S5 | 2,561 | 5,120 | 81 | 160 | 425 | −4.65 ± 1.32 | −6.01 |
| V9·S6 | 2,561 | 5,120 | 161 | 320 | 425 | −5.18 ± 1.24 | −6.39 |
| V9·S7 | 2,561 | 5,120 | 321 | 640 | 425 | −5.86 ± 1.11 | −6.92 |
| V9·S8 | 2,561 | 5,120 | 641 | 1,280 | 425 | −6.86 ± 1.04 | −7.68 |
| V9·S9 | 2,561 | 5,120 | 1,281 | 2,560 | 425 | −8.13 ± 1.01 | −8.73 |
| V9·S10 | 2,561 | 5,120 | 2,561 | 5,120 | 425 | −8.98 ± 1.00 | −10.03 |
| V10·S1 | 5,121 | 10,240 | 1 | 10 | 284 | −4.52 ± 1.99 | −5.73 |
| V10·S2 | 5,121 | 10,240 | 11 | 20 | 284 | −4.31 ± 2.07 | −5.92 |
| V10·S3 | 5,121 | 10,240 | 21 | 40 | 284 | −4.54 ± 1.96 | −6.06 |
| V10·S4 | 5,121 | 10,240 | 41 | 80 | 284 | −4.72 ± 1.88 | −6.24 |
| V10·S5 | 5,121 | 10,240 | 81 | 160 | 284 | −4.98 ± 1.71 | −6.49 |
| V10·S6 | 5,121 | 10,240 | 161 | 320 | 284 | −5.16 ± 1.57 | −6.84 |
| V10·S7 | 5,121 | 10,240 | 321 | 640 | 284 | −6.19 ± 1.30 | −7.33 |
| V10·S8 | 5,121 | 10,240 | 641 | 1,280 | 284 | −7.44 ± 1.16 | −8.03 |
| V10·S9 | 5,121 | 10,240 | 1,281 | 2,560 | 284 | −8.62 ± 1.04 | −9.01 |
| V10·S10 | 5,121 | 10,240 | 2,561 | 5,120 | 284 | −10.39 ± 1.01 | −10.30 |
| V10·S11 | 5,121 | 10,240 | 5,121 | 10,240 | 284 | −10.45 ± 1.00 | −11.78 |
| V11·S1 | 10,241 | 20,480 | 1 | 10 | 113 | −9.16 ± 1.62 | −6.21 |
| V11·S2 | 10,241 | 20,480 | 11 | 20 | 113 | −9.02 ± 1.67 | −6.39 |
| V11·S3 | 10,241 | 20,480 | 21 | 40 | 113 | −9.04 ± 1.66 | −6.52 |
| V11·S4 | 10,241 | 20,480 | 41 | 80 | 113 | −9.16 ± 1.60 | −6.70 |
| V11·S5 | 10,241 | 20,480 | 81 | 160 | 113 | −9.21 ± 1.57 | −6.93 |
| V11·S6 | 10,241 | 20,480 | 161 | 320 | 113 | −9.07 ± 1.61 | −7.25 |
| V11·S7 | 10,241 | 20,480 | 321 | 640 | 113 | −9.19 ± 1.58 | −7.70 |
| V11·S8 | 10,241 | 20,480 | 641 | 1,280 | 113 | −9.59 ± 1.50 | −8.35 |
| V11·S9 | 10,241 | 20,480 | 1,281 | 2,560 | 113 | −10.97 ± 1.44 | −9.27 |
| V11·S10 | 10,241 | 20,480 | 2,561 | 5,120 | 113 | −12.76 ± 1.45 | −10.49 |
| V11·S11 | 10,241 | 20,480 | 5,121 | 10,240 | 113 | −14.19 ± 1.45 | −12.01 |
| V11·S12 | 10,241 | 20,480 | 10,241 | 20,480 | 113 | −13.66 ± 1.43 | −13.55 |

#### The plateaus of the length slices

| Slice | Text, words from | Text, words to | Cells | Level ± half-width | Law | Note |
|---|---|---|---|---|---|---|
| 1 | 1 | 20 | 2 | −0.30 ± 1.47 | 0.00 |  |
| 2 | 21 | 40 | 3 | −0.85 ± 0.88 | −0.57 |  |
| 3 | 41 | 80 | 4 | −1.18 ± 0.73 | −1.11 |  |
| 4 | 81 | 160 | 5 | −1.50 ± 0.75 | −1.63 |  |
| 5 | 161 | 320 | 6 | −1.62 ± 0.72 | −2.18 |  |
| 6 | 321 | 640 | 7 | −2.79 ± 0.76 | −2.71 |  |
| 7 | 641 | 1,280 | 8 | −3.83 ± 0.87 | −3.24 |  |
| 8 | 1,281 | 2,560 | 9 | −3.97 ± 1.11 | −3.84 |  |
| 9 | 2,561 | 5,120 | 10 | −3.10 ± 1.26 | −4.37 |  |
| 10 | 5,121 | 10,240 | 11 | −3.34 ± 1.66 | −4.92 |  |
| 11 | 10,241 | 20,480 | 12 | −8.07 ± 1.72 | −5.42 |  |

#### The cells of the grid of the number of rules and the density

| Cell | Rules from | Rules to | Density from | Density to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|---|---|
| M1·P1 | 1 | 1 | 0.000977 | 0.00195 | 100 | −1.78 ± 1.27 | −1.00 |
| M1·P2 | 1 | 1 | 0.00195 | 0.00391 | 76 | −1.04 ± 1.57 | −1.19 |
| M1·P3 | 1 | 1 | 0.00391 | 0.00781 | 75 | −0.68 ± 1.55 | −1.46 |
| M1·P4 | 1 | 1 | 0.00781 | 0.0156 | 42 | −1.15 ± 1.79 | −1.70 |
| M1·P5 | 1 | 1 | 0.0156 | 0.0312 | 56 | −2.50 ± 1.66 | −2.01 |
| M1·P6 | 1 | 1 | 0.0312 | 0.0625 | 35 | −2.15 ± 2.21 | −2.42 |
| M1·P7 | 1 | 1 | 0.0625 | 0.125 | 59 | −3.16 ± 1.77 | −2.89 |
| M1·P8 | 1 | 1 | 0.125 | 0.25 | 39 | −4.31 ± 1.91 | −3.50 |
| M1·P9 | 1 | 1 | 0.25 | 0.5 | 31 | −4.29 ± 1.86, reference | −4.08 |
| M2·P2 | 2 | 2 | 0.00195 | 0.00391 | 22 | 0.19 ± 1.52 | −0.97 |
| M2·P3 | 2 | 2 | 0.00391 | 0.00781 | 34 | −1.76 ± 1.56 | −1.24 |
| M2·P4 | 2 | 2 | 0.00781 | 0.0156 | 40 | −0.76 ± 2.04 | −1.48 |
| M2·P5 | 2 | 2 | 0.0156 | 0.0312 | 36 | −1.82 ± 1.83 | −1.79 |
| M2·P6 | 2 | 2 | 0.0312 | 0.0625 | 35 | −1.89 ± 1.72 | −2.20 |
| M2·P7 | 2 | 2 | 0.0625 | 0.125 | 68 | −2.64 ± 1.72 | −2.67 |
| M2·P8 | 2 | 2 | 0.125 | 0.25 | 18 | −2.89 ± 2.28 | −3.27 |
| M2·P9 | 2 | 2 | 0.25 | 0.5 | 56 | −3.67 ± 1.79 | −3.86 |
| M2·P10 | 2 | 2 | 0.5 | 1 | 58 | −5.38 ± 1.69 | −4.77 |
| M3·P2 | 3 | 4 | 0.00195 | 0.00391 | 61 | −2.57 ± 1.39 | −0.78 |
| M3·P3 | 3 | 4 | 0.00391 | 0.00781 | 58 | −0.81 ± 1.52 | −1.05 |
| M3·P4 | 3 | 4 | 0.00781 | 0.0156 | 32 | −1.29 ± 1.60 | −1.29 |
| M3·P5 | 3 | 4 | 0.0156 | 0.0312 | 34 | −0.54 ± 1.66 | −1.61 |
| M3·P6 | 3 | 4 | 0.0312 | 0.0625 | 29 | −2.32 ± 1.78 | −2.01 |
| M3·P7 | 3 | 4 | 0.0625 | 0.125 | 30 | −2.59 ± 1.85 | −2.49 |
| M3·P8 | 3 | 4 | 0.125 | 0.25 | 41 | −3.04 ± 1.91 | −3.09 |
| M3·P9 | 3 | 4 | 0.25 | 0.5 | 40 | −4.03 ± 1.74 | −3.68 |
| M3·P10 | 3 | 4 | 0.5 | 1 | 70 | −4.72 ± 1.69 | −4.58 |
| M3·P11 | 3 | 4 | 1 | 1 | 43 | −4.03 ± 1.72 | −5.08 |
| M4·P3 | 5 | 8 | 0.00391 | 0.00781 | 33 | −0.85 ± 1.40 | −0.86 |
| M4·P4 | 5 | 8 | 0.00781 | 0.0156 | 45 | −0.82 ± 1.59 | −1.10 |
| M4·P5 | 5 | 8 | 0.0156 | 0.0312 | 29 | −1.09 ± 1.70 | −1.41 |
| M4·P6 | 5 | 8 | 0.0312 | 0.0625 | 38 | −1.36 ± 1.78 | −1.82 |
| M4·P7 | 5 | 8 | 0.0625 | 0.125 | 24 | −2.74 ± 1.80 | −2.29 |
| M4·P8 | 5 | 8 | 0.125 | 0.25 | 41 | −3.08 ± 1.95 | −2.89 |
| M4·P9 | 5 | 8 | 0.25 | 0.5 | 51 | −3.77 ± 1.63 | −3.48 |
| M4·P10 | 5 | 8 | 0.5 | 1 | 58 | −4.02 ± 1.66 | −4.39 |
| M4·P11 | 5 | 8 | 1 | 1 | 38 | −3.86 ± 1.76 | −4.89 |
| M5·P4 | 9 | 16 | 0.00781 | 0.0156 | 36 | −1.89 ± 1.55 | −0.87 |
| M5·P5 | 9 | 16 | 0.0156 | 0.0312 | 32 | −0.63 ± 1.75 | −1.19 |
| M5·P6 | 9 | 16 | 0.0312 | 0.0625 | 21 | −1.16 ± 1.68 | −1.59 |
| M5·P7 | 9 | 16 | 0.0625 | 0.125 | 21 | −1.36 ± 1.74 | −2.07 |
| M5·P8 | 9 | 16 | 0.125 | 0.25 | 48 | −3.23 ± 1.68 | −2.67 |
| M5·P9 | 9 | 16 | 0.25 | 0.5 | 44 | −2.94 ± 1.64 | −3.26 |
| M5·P10 | 9 | 16 | 0.5 | 1 | 85 | −3.86 ± 1.64 | −4.16 |
| M5·P11 | 9 | 16 | 1 | 1 | 51 | −4.47 ± 1.61 | −4.66 |
| M6·P5 | 17 | 32 | 0.0156 | 0.0312 | 5 | −1.21 ± 2.57 | −0.97 |
| M6·P6 | 17 | 32 | 0.0312 | 0.0625 | 8 | −0.19 ± 2.45 | −1.38 |
| M6·P7 | 17 | 32 | 0.0625 | 0.125 | 37 | −1.58 ± 1.82 | −1.85 |
| M6·P8 | 17 | 32 | 0.125 | 0.25 | 65 | −2.06 ± 1.73 | −2.45 |
| M6·P9 | 17 | 32 | 0.25 | 0.5 | 49 | −3.46 ± 1.66 | −3.04 |
| M6·P10 | 17 | 32 | 0.5 | 1 | 73 | −4.38 ± 1.65 | −3.94 |
| M6·P11 | 17 | 32 | 1 | 1 | 19 | −3.91 ± 1.60 | −4.45 |
| M7·P6 | 33 | 64 | 0.0312 | 0.0625 | 6 | −1.09 ± 2.73 | −1.16 |
| M7·P7 | 33 | 64 | 0.0625 | 0.125 | 18 | −2.07 ± 2.20 | −1.63 |
| M7·P8 | 33 | 64 | 0.125 | 0.25 | 30 | −2.12 ± 1.79 | −2.23 |
| M7·P9 | 33 | 64 | 0.25 | 0.5 | 81 | −3.58 ± 1.81 | −2.82 |
| M7·P10 | 33 | 64 | 0.5 | 1 | 98 | −4.78 ± 1.61 | −3.72 |
| M7·P11 | 33 | 64 | 1 | 1 | 78 | −5.41 ± 1.60 | −4.23 |
| M8·P8 | 65 | 128 | 0.125 | 0.25 | 29 | −1.25 ± 1.85 | −2.03 |
| M8·P9 | 65 | 128 | 0.25 | 0.5 | 51 | −2.71 ± 1.91 | −2.62 |
| M8·P10 | 65 | 128 | 0.5 | 1 | 97 | −2.90 ± 1.68 | −3.52 |
| M8·P11 | 65 | 128 | 1 | 1 | 43 | −3.82 ± 1.82 | −4.03 |

#### The plateaus of the slices of the number of rules

| Slice | Rules from | Rules to | Cells | Level ± half-width | Law | Note |
|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 8 | −0.14 ± 0.23 | 0.00 |  |
| 2 | 2 | 2 | 9 | 0.32 ± 0.29 | 0.22 |  |
| 3 | 3 | 4 | 10 | 0.39 ± 0.28 | 0.41 |  |
| 4 | 5 | 8 | 9 | 0.75 ± 0.34 | 0.60 |  |
| 5 | 9 | 16 | 8 | 0.96 ± 0.35 | 0.83 |  |
| 6 | 17 | 32 | 7 | 1.15 ± 0.44 | 1.04 |  |
| 7 | 33 | 64 | 6 | 0.56 ± 0.56 | 1.26 |  |
| 8 | 65 | 128 | 4 | 1.86 ± 0.74 | 1.46 |  |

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
| Method | GLMM with homogeneous random-intercept variance: one variance of the shift for all requests |
| Variance of the request shift, common to all requests | 9.59 ± 1.13 |
| Requests | 2,763 |
| Trials | 672,002 |
| Failures | 376,916 |
| Parameters | 96 |
| Removed bins | V1·S1, V1·S2, V2·S1, V2·S2, V11·S3 |

### The laws

**The law of the length slices.** A slanted hyperbola, chosen by the smallest QAIC among 3 forms; $\chi^2 = 28.5$ over 71 cells.

$$\eta_v(\ell) = \mu + \frac{\kappa}{2}\left[(\ell - x_*) + \sqrt{(\ell - x_*)^2 + \omega^2}\,\right]$$

- $\eta_v(\ell)$ — the logit of a success of a rule word on its place in the slice of a text length;
- $\ell = \log_2 s$ — the binary logarithm of the word number $s$ in the answer;
- $\mu$ — the own level of the slice, the plateau of its curve at $s \to 0$, in the table of the slices.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $\kappa$ | the slope of the falling asymptote | −1.15 ± 0.20 |
| $x_*$ | the abscissa of the corner | 7.65 ± 0.56 |
| $\omega$ | the width of the corner | 1.60 ± 0.76 |

**The law of the levels of the slices.** A line, chosen by the smallest QAIC among 3 forms; $\chi^2 = 7.7$ over 9 slices.

$$\mu(u) = a + b\,u$$

- $\mu(u)$ — the level of the slices;
- $u = \log_2(v/20)$ — the binary logarithm of the text length $v$ counted from 20 words.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $a$ | the value of the law at the zero of the abscissa | 15.39 ± 1.36 |
| $b$ | the slope | −1.34 ± 0.18 |

**The law of the density.** A two-slope hyperbola, chosen by the smallest QAIC among 4 forms; $\chi^2 = 6.9$ over 10 bins.

$$P(x) = \mu + \beta\,(x - x_*) + \frac{\kappa}{2}\left[(x - x_*) + \sqrt{(x - x_*)^2 + \omega^2}\,\right]$$

- $P(x)$ — the contribution of the density to the logit of a success;
- $x = \log_2(p/2^{-10})$ — the binary logarithm of the density $p = m/D$ counted from $2^{-10}$.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $\mu$ | the level at the crossing of the asymptotes | 1.90 ± 0.72 |
| $\kappa$ | the change of the slope at the corner | −0.69 ± 0.36 |
| $x_*$ | the abscissa of the corner | 4.42 ± 1.24 |
| $\omega$ | the width of the corner | 0.0010 ± 0.00 |
| $\beta$ | the slope of the left asymptote | 0.37 ± 0.34 |

On the bound of its range: $\omega$.

**The law of the number of rules.** A line, chosen by the smallest QAIC among 3 forms; $\chi^2 = 4.0$ over 7 bins.

$$M(x) = a + b\,x$$

- $M(x)$ — the contribution of the number of rules to the logit of a success;
- $x = \log_2 m$ — the binary logarithm of the number of rules $m$.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $a$ | the value of the law at the zero of the abscissa | −1.77 ± 0.88 |
| $b$ | the slope | −0.27 ± 0.14 |

**The law of the rule number.** A binary exponential, chosen by the smallest QAIC among 3 forms; $\chi^2 = 3.2$ over 7 bins.

$$R(x) = \mu - A\cdot 2^{\gamma x}$$

- $R(x)$ — the contribution of the rule number to the logit of a success;
- $x = \log_2 r$ — the binary logarithm of the number $r$ of the rule in the list.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $\mu$ | the level | 1.58 ± 2.46 |
| $A$ | the amplitude of the change | 1.68 ± 2.27 |
| $\gamma$ | the exponent of the change per unit of the abscissa | 0.19 ± 0.16 |

### The level

$$\alpha = \mu_0 + \mu_P + \lambda_M + \lambda_R$$

- $\alpha$ — the level of the quantity, the logit at the zero point of the loads;
- $\mu_0$ — the law of the levels of the slices at 20 words;
- $\mu_P$ — the law of the density at $p = 2^{-10}$;
- $\lambda_M$ — the law of the number of rules at one rule;
- $\lambda_R$ — the law of the rule number at the first rule of the list.

| Term | Value ± half-width |
|---|---|
| $\alpha$ | 13.77 ± 1.82 |
| $\mu_0$ | 15.39 ± 1.36 |
| $\mu_P$ | 0.25 ± 1.40 |
| $\lambda_M$ | −1.77 ± 0.88 |
| $\lambda_R$ | −0.10 ± 0.30 |

### The capacities

| Capacity | q | By the law | By the bins |
|---|---|---|---|
| instruction capacity, rules | 0.5 | 17.2 (14.2–20.8) | 14.8 |
| fatigue capacity, words | 0.5 | 2,549 (1,852–3,508) | - |

The instruction capacity is the number of rules at which the price of the list of rules, the number of rules and the rule numbers together, spends the level. The fatigue capacity is the word at which the full law of the length grid spends it, on a text of the same length.

### The bins after the correction

#### The cells of the length grid

| Cell | Text from | Text to | Word from | Word to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|---|---|
| V1·S1 | 1 | 20 | 1 | 10 | 13 | excluded | — |
| V1·S2 | 1 | 20 | 11 | 20 | 13 | excluded | — |
| V2·S1 | 21 | 40 | 1 | 10 | 35 | excluded | — |
| V2·S2 | 21 | 40 | 11 | 20 | 40 | excluded | — |
| V2·S3 | 21 | 40 | 21 | 40 | 40 | −4.88 ± 2.52 | −1.59 |
| V3·S1 | 41 | 80 | 1 | 10 | 100 | −3.27 ± 1.80 | −3.64 |
| V3·S2 | 41 | 80 | 11 | 20 | 103 | −2.59 ± 2.14 | −3.69 |
| V3·S3 | 41 | 80 | 21 | 40 | 104 | −3.94 ± 1.27 | −3.75 |
| V3·S4 | 41 | 80 | 41 | 80 | 106 | −4.35 ± 1.10 | −3.86 |
| V4·S1 | 81 | 160 | 1 | 10 | 161 | −3.60 ± 1.24 | −3.98 |
| V4·S2 | 81 | 160 | 11 | 20 | 161 | −3.74 ± 1.54 | −4.04 |
| V4·S3 | 81 | 160 | 21 | 40 | 164 | −4.05 ± 1.19 | −4.10 |
| V4·S4 | 81 | 160 | 41 | 80 | 172 | −4.48 ± 1.10 | −4.20 |
| V4·S5 | 81 | 160 | 81 | 160 | 173 | −4.62 ± 1.01 | −4.41 |
| V5·S1 | 161 | 320 | 1 | 10 | 220 | −5.23 ± 1.18 | −4.99 |
| V5·S2 | 161 | 320 | 11 | 20 | 226 | −5.00 ± 1.14 | −5.05 |
| V5·S3 | 161 | 320 | 21 | 40 | 242 | −5.36 ± 1.07 | −5.11 |
| V5·S4 | 161 | 320 | 41 | 80 | 251 | −5.14 ± 1.04 | −5.22 |
| V5·S5 | 161 | 320 | 81 | 160 | 256 | −5.39 ± 1.02 | −5.44 |
| V5·S6 | 161 | 320 | 161 | 320 | 256 | −5.66 ± 1.01 | −5.88 |
| V6·S1 | 321 | 640 | 1 | 10 | 298 | −5.62 ± 1.62 | −5.50 |
| V6·S2 | 321 | 640 | 11 | 20 | 302 | −5.61 ± 1.26 | −5.55 |
| V6·S3 | 321 | 640 | 21 | 40 | 348 | −5.58 ± 1.24 | −5.61 |
| V6·S4 | 321 | 640 | 41 | 80 | 363 | −5.89 ± 1.15 | −5.72 |
| V6·S5 | 321 | 640 | 81 | 160 | 379 | −5.61 ± 1.20 | −5.94 |
| V6·S6 | 321 | 640 | 161 | 320 | 389 | −6.15 ± 1.18 | −6.42 |
| V6·S7 | 321 | 640 | 321 | 640 | 397 | −7.45 ± 1.13 | −7.15 |
| V7·S1 | 641 | 1,280 | 1 | 10 | 303 | −8.27 ± 1.35 | −7.24 |
| V7·S2 | 641 | 1,280 | 11 | 20 | 297 | −7.66 ± 1.29 | −7.29 |
| V7·S3 | 641 | 1,280 | 21 | 40 | 352 | −7.57 ± 1.26 | −7.35 |
| V7·S4 | 641 | 1,280 | 41 | 80 | 408 | −7.57 ± 1.24 | −7.46 |
| V7·S5 | 641 | 1,280 | 81 | 160 | 440 | −7.67 ± 1.23 | −7.68 |
| V7·S6 | 641 | 1,280 | 161 | 320 | 472 | −8.00 ± 1.21 | −8.16 |
| V7·S7 | 641 | 1,280 | 321 | 640 | 483 | −8.53 ± 1.20 | −8.96 |
| V7·S8 | 641 | 1,280 | 641 | 1,280 | 480 | −9.17 ± 1.20 | −9.83 |
| V8·S1 | 1,281 | 2,560 | 1 | 10 | 239 | −9.18 ± 1.29 | −9.15 |
| V8·S2 | 1,281 | 2,560 | 11 | 20 | 220 | −8.90 ± 1.30 | −9.20 |
| V8·S3 | 1,281 | 2,560 | 21 | 40 | 275 | −9.14 ± 1.28 | −9.26 |
| V8·S4 | 1,281 | 2,560 | 41 | 80 | 325 | −9.53 ± 1.28 | −9.37 |
| V8·S5 | 1,281 | 2,560 | 81 | 160 | 344 | −9.93 ± 1.28 | −9.59 |
| V8·S6 | 1,281 | 2,560 | 161 | 320 | 380 | −10.32 ± 1.28 | −10.07 |
| V8·S7 | 1,281 | 2,560 | 321 | 640 | 394 | −10.81 ± 1.27 | −10.87 |
| V8·S8 | 1,281 | 2,560 | 641 | 1,280 | 411 | −11.64 ± 1.27 | −11.85 |
| V8·S9 | 1,281 | 2,560 | 1,281 | 2,560 | 373 | −12.73 ± 1.28 | −12.84 |
| V9·S1 | 2,561 | 5,120 | 1 | 10 | 165 | −11.73 ± 1.46 | −12.01 |
| V9·S2 | 2,561 | 5,120 | 11 | 20 | 164 | −11.71 ± 1.47 | −12.06 |
| V9·S3 | 2,561 | 5,120 | 21 | 40 | 192 | −11.93 ± 1.45 | −12.12 |
| V9·S4 | 2,561 | 5,120 | 41 | 80 | 237 | −12.35 ± 1.44 | −12.23 |
| V9·S5 | 2,561 | 5,120 | 81 | 160 | 279 | −12.55 ± 1.45 | −12.46 |
| V9·S6 | 2,561 | 5,120 | 161 | 320 | 305 | −13.23 ± 1.44 | −12.93 |
| V9·S7 | 2,561 | 5,120 | 321 | 640 | 352 | −13.96 ± 1.44 | −13.72 |
| V9·S8 | 2,561 | 5,120 | 641 | 1,280 | 370 | −14.78 ± 1.44 | −14.70 |
| V9·S9 | 2,561 | 5,120 | 1,281 | 2,560 | 364 | −15.88 ± 1.45 | −15.78 |
| V9·S10 | 2,561 | 5,120 | 2,561 | 5,120 | 344 | −16.63 ± 1.50 | −16.78 |
| V10·S1 | 5,121 | 10,240 | 1 | 10 | 107 | −11.93 ± 1.54 | −12.66 |
| V10·S2 | 5,121 | 10,240 | 11 | 20 | 92 | −11.71 ± 1.54 | −12.72 |
| V10·S3 | 5,121 | 10,240 | 21 | 40 | 116 | −12.56 ± 1.53 | −12.78 |
| V10·S4 | 5,121 | 10,240 | 41 | 80 | 133 | −12.56 ± 1.52 | −12.88 |
| V10·S5 | 5,121 | 10,240 | 81 | 160 | 171 | −12.99 ± 1.53 | −13.11 |
| V10·S6 | 5,121 | 10,240 | 161 | 320 | 186 | −13.57 ± 1.53 | −13.59 |
| V10·S7 | 5,121 | 10,240 | 321 | 640 | 221 | −14.68 ± 1.53 | −14.39 |
| V10·S8 | 5,121 | 10,240 | 641 | 1,280 | 241 | −16.08 ± 1.54 | −15.37 |
| V10·S9 | 5,121 | 10,240 | 1,281 | 2,560 | 244 | −17.05 ± 1.54 | −16.43 |
| V10·S10 | 5,121 | 10,240 | 2,561 | 5,120 | 227 | −18.07 ± 1.60 | −17.53 |
| V10·S11 | 5,121 | 10,240 | 5,121 | 10,240 | 236 | −18.88 ± 1.65 | −18.49 |
| V11·S1 | 10,241 | 20,480 | 1 | 10 | 8 | −12.94 ± 4.67 | −11.20 |
| V11·S2 | 10,241 | 20,480 | 11 | 20 | 4 | −15.57 ± 3.18 | −11.26 |
| V11·S3 | 10,241 | 20,480 | 21 | 40 | 9 | excluded | — |
| V11·S4 | 10,241 | 20,480 | 41 | 80 | 10 | −11.25 ± 2.63 | −11.42 |
| V11·S5 | 10,241 | 20,480 | 81 | 160 | 28 | −10.85 ± 2.37 | −11.62 |
| V11·S6 | 10,241 | 20,480 | 161 | 320 | 36 | −12.10 ± 2.06 | −12.16 |
| V11·S7 | 10,241 | 20,480 | 321 | 640 | 61 | −13.06 ± 1.99 | −12.93 |
| V11·S8 | 10,241 | 20,480 | 641 | 1,280 | 73 | −13.84 ± 1.99 | −13.92 |
| V11·S9 | 10,241 | 20,480 | 1,281 | 2,560 | 81 | −15.03 ± 1.97 | −14.98 |
| V11·S10 | 10,241 | 20,480 | 2,561 | 5,120 | 70 | −15.80 ± 1.97 | −16.02 |
| V11·S11 | 10,241 | 20,480 | 5,121 | 10,240 | 61 | −17.15 ± 1.99 | −17.27 |
| V11·S12 | 10,241 | 20,480 | 10,241 | 20,480 | 68 | −17.45 ± 2.19 | −18.23 |

#### The levels of the length slices

| Slice | Text, words from | Text, words to | Cells | Level ± half-width | Law | Note |
|---|---|---|---|---|---|---|
| 1 | 21 | 40 | 1 | — | — | not determined: fewer than two cells |
| 2 | 41 | 80 | 4 | −3.50 ± 1.63 | −2.61 |  |
| 3 | 81 | 160 | 5 | −3.85 ± 1.37 | −3.84 |  |
| 4 | 161 | 320 | 6 | −4.86 ± 1.11 | −5.14 |  |
| 5 | 321 | 640 | 7 | −5.37 ± 1.10 | −6.40 |  |
| 6 | 641 | 1,280 | 8 | −7.10 ± 1.02 | −7.65 |  |
| 7 | 1,281 | 2,560 | 9 | −9.02 ± 1.05 | −9.09 |  |
| 8 | 2,561 | 5,120 | 10 | −11.88 ± 1.21 | −10.28 |  |
| 9 | 5,121 | 10,240 | 11 | −12.53 ± 1.30 | −11.36 |  |
| 10 | 10,241 | 20,480 | 11 | −11.08 ± 1.59 | −12.75 |  |

#### The density

| Bin | Density from | Density to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 0.000977 | 0.00195 | 95 | 1.03 ± 0.70 | 0.18 |
| 2 | 0.00195 | 0.00391 | 152 | 0.35 ± 0.93 | 0.54 |
| 3 | 0.00391 | 0.00781 | 195 | 0.50 ± 1.08 | 0.96 |
| 4 | 0.00781 | 0.0156 | 192 | 0.63 ± 1.34 | 1.29 |
| 5 | 0.0156 | 0.0312 | 191 | 2.54 ± 1.42 | 1.65 |
| 6 | 0.0312 | 0.0625 | 170 | 1.63 ± 1.29 | 1.32 |
| 7 | 0.0625 | 0.125 | 257 | 0.93 ± 1.30 | 1.00 |
| 8 | 0.125 | 0.25 | 311 | 0.19 ± 1.32 | 0.66 |
| 9 | 0.25 | 0.5 | 403 | −0.25 ± 1.40, reference | 0.38 |
| 10 | 0.5 | 1 | 538 | −0.20 ± 1.45 | 0.03 |
| 11 | 1 | 1 | 272 | 0.43 ± 1.51 | −0.12 |

#### The number of rules

| Bin | Rules from | Rules to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 1 | 1 | 501 | 1.77 ± 0.88, reference | 0.00 |
| 2 | 2 | 2 | 362 | 0.07 ± 0.59 | −0.27 |
| 3 | 3 | 4 | 433 | −0.47 ± 0.42 | −0.51 |
| 4 | 5 | 8 | 356 | −0.86 ± 0.51 | −0.76 |
| 5 | 9 | 16 | 338 | −1.24 ± 0.63 | −1.01 |
| 6 | 17 | 32 | 256 | −1.29 ± 0.73 | −1.28 |
| 7 | 33 | 64 | 311 | −1.28 ± 0.83 | −1.54 |
| 8 | 65 | 128 | 219 | −1.92 ± 1.04 | −1.80 |

#### The rule number

| Bin | Rule number from | Rule number to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 1 | 1 | 2,716 | 0.10 ± 0.30, reference | 0.00 |
| 2 | 2 | 2 | 2,218 | −0.17 ± 0.19 | −0.23 |
| 3 | 3 | 4 | 1,875 | −0.45 ± 0.20 | −0.43 |
| 4 | 5 | 8 | 1,460 | −0.67 ± 0.24 | −0.69 |
| 5 | 9 | 16 | 1,114 | −1.04 ± 0.26 | −0.99 |
| 6 | 17 | 32 | 782 | −1.32 ± 0.28 | −1.34 |
| 7 | 33 | 64 | 528 | −1.72 ± 0.28 | −1.74 |
| 8 | 65 | 128 | 216 | −2.27 ± 0.27 | −2.18 |

![H: S after correction](figures/H/S-after-correction.png)

![H: plateau after correction](figures/H/plateau-after-correction.png)

![H: P after correction](figures/H/P-after-correction.png)

![H: M after correction](figures/H/M-after-correction.png)

![H: R after correction](figures/H/R-after-correction.png)

## F: a misfire on a background word on its place

### The fit

| Fact | Value |
|---|---|
| Model | V-(s/v)-PM |
| Weights of the requests | by the cube V × P × M |
| Method | GLMM with heterogeneous random-intercept variance, that is with the shift of a request whose variance depends on the load |
| Variance of the request shift, mean over the requests | 3.12 ± 0.53 |
| Requests | 2,506 |
| Trials | 4,091,629 |
| Failures | 5,715 |
| Parameters | 35 |
| Removed bins | text length 1 |

### The variance of the request shift

The variance of the shift depends on the load:

$$\ln\sigma_j = z_j\cdot\gamma$$

- $\sigma_j$ — the standard deviation of the shift of the request $j$;
- $z_j$ — the row of the groups of the load of the request: its text length, density and number of rules;
- $\gamma$ — the parameters of the groups.

It has 21 parameters more than one variance, and $2\,\Delta\ln L$ = 65.9. The variance of the table above is the mean over the requests. A group is taken with the other two axes averaged over the requests.

| Axis | Group | From | To | Share of the requests | $\sigma^2$ |
|---|---|---|---|---|---|
| text length, words | 1 | 21 | 320 | 0.19 | 1.59 ± 0.97 |
| text length, words | 2 | 321 | 640 | 0.14 | 3.17 ± 1.51 |
| text length, words | 3 | 641 | 1,280 | 0.18 | 2.24 ± 0.91 |
| text length, words | 4 | 1,281 | 2,560 | 0.18 | 3.50 ± 0.98 |
| text length, words | 5 | 2,561 | 5,120 | 0.15 | 5.20 ± 1.73 |
| text length, words | 6 | 5,121 | 10,240 | 0.11 | 4.82 ± 2.23 |
| text length, words | 7 | 10,241 | 20,480 | 0.04 | 6.21 ± 6.30 |
| density | 1 | 0.000977 | 0.00391 | 0.10 | 1.26 ± 1.03 |
| density | 2 | 0.00391 | 0.00781 | 0.08 | 1.72 ± 0.99 |
| density | 3 | 0.00781 | 0.0156 | 0.08 | 3.38 ± 2.00 |
| density | 4 | 0.0156 | 0.0312 | 0.08 | 2.38 ± 1.38 |
| density | 5 | 0.0312 | 0.0625 | 0.07 | 1.36 ± 0.66 |
| density | 6 | 0.0625 | 0.125 | 0.10 | 2.75 ± 1.13 |
| density | 7 | 0.125 | 0.25 | 0.12 | 3.04 ± 1.02 |
| density | 8 | 0.25 | 0.5 | 0.16 | 4.30 ± 1.61 |
| density | 9 | 0.5 | 1 | 0.21 | 7.07 ± 3.01 |
| number of rules | 1 | 1 | 1 | 0.20 | 5.78 ± 2.42 |
| number of rules | 2 | 2 | 2 | 0.14 | 3.25 ± 1.26 |
| number of rules | 3 | 3 | 4 | 0.16 | 3.28 ± 1.27 |
| number of rules | 4 | 5 | 8 | 0.13 | 2.21 ± 1.00 |
| number of rules | 5 | 9 | 16 | 0.11 | 3.18 ± 1.35 |
| number of rules | 6 | 17 | 32 | 0.09 | 1.57 ± 0.81 |
| number of rules | 7 | 33 | 64 | 0.09 | 2.82 ± 1.78 |
| number of rules | 8 | 65 | 128 | 0.07 | 2.06 ± 1.26 |

The approximations through the groups, by the residuals in $\ln\sigma^2$, serve the eye.

| Axis | Approximation | Parameters | $\chi^2$ |
|---|---|---|---|
| text length, words | $c + \frac{A}{v}$ | $c$ = 3.53, $A$ = 6.1·10⁻²³ | 19.7 over 7 groups |
| density | $a + b\,\log_2 p$ | $a$ = 4.53, $b$ = 0.38 | 17.9 over 9 groups |
| number of rules | $c + \frac{A}{m}$ | $c$ = 2.13, $A$ = 3.20 | 5.6 over 8 groups |

### The laws

The laws run through the bins without the poorly determined ones; a bin weighs $1/(\sigma_i^2 + \tau^2)$, its own variance and the scatter of the bins around the law, and the errors are carried by the full covariance of the bins.

**The law of the length.** A line, chosen by the smallest QAIC among 3 forms; $\chi^2 = 6.7$ over 10 bins.

$$V(u) = a + b\,u$$

- $V(u)$ — the contribution of the text length to the logit of no misfire;
- $u = \log_2(v/20)$ — the binary logarithm of the text length $v$ counted from 20 words.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $a$ | the value of the law at the zero of the abscissa | 8.50 ± 1.26 |
| $b$ | the slope | −0.34 ± 0.18 |

**The law of the share of the answer.** A line, chosen by the smallest QAIC among 2 forms; $\chi^2 = 8.9$ over 9 bins.

$$Q(q) = a + b\,q$$

- $Q(q)$ — the contribution of the share of the answer to the logit of no misfire;
- $q = s/v$ — the share of the answer already written.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $a$ | the value of the law at the zero of the abscissa | 0.94 ± 0.33 |
| $b$ | the slope | −1.11 ± 0.41 |

A fall of 1.11 over the whole answer.

**The law of the density.** A binary exponential, chosen by the smallest QAIC among 4 forms; $\chi^2 = 6.1$ over 9 bins.

$$P(x) = \mu - A\cdot 2^{\gamma x}$$

- $P(x)$ — the contribution of the density to the logit of no misfire;
- $x = \log_2(p/2^{-10})$ — the binary logarithm of the density $p = m/D$ counted from $2^{-10}$, and $p$ the density itself.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $\mu$ | the level | 7.99 ± 7.12 |
| $A$ | the amplitude of the change | 3.63 ± 6.14 |
| $\gamma$ | the exponent of the change per unit of the abscissa | 0.14 ± 0.14 |

**The law of the number of rules.** A line, chosen by the smallest QAIC among 3 forms; $\chi^2 = 4.5$ over 7 bins.

$$M(x) = a + b\,x$$

- $M(x)$ — the contribution of the number of rules to the logit of no misfire;
- $x = \log_2 m$ — the binary logarithm of the number of rules $m$.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $a$ | the value of the law at the zero of the abscissa | −0.77 ± 0.66 |
| $b$ | the slope | 0.19 ± 0.17 |

### The level

$$\alpha_F = V(20) + Q(0) + \delta_P + M(1)$$

- $\alpha_F$ — the level of the quantity, the logit at the zero point of the loads;
- $V(20)$ — the law of the length at 20 words;
- $Q(0)$ — the law of the share of the answer at its start;
- $\delta_P$ — the maximum of the law of the density;
- $M(1)$ — the law of the number of rules at one rule.

| Term | Value ± half-width |
|---|---|
| $\alpha_F$ | 13.04 ± 1.68 |
| $V(20)$ | 8.50 ± 1.26 |
| $Q(0)$ | 0.94 ± 0.33 |
| $\delta_P$ | 4.37 ± 1.25 |
| $M(1)$ | −0.77 ± 0.66 |

The maximum of the law of the density stands at the density 0.0010. The edge of the measured area: 128 rules and 20,480 words.

### The capacities

| Capacity | q | By the law | By the bins |
|---|---|---|---|
| instruction capacity, rules | 0.5 | none: the law gives no root | at least 128, reserve left 13.04 |
| fatigue capacity, words | 0.5 | 8.8·10¹¹ (2.8·10⁷–2.8·10¹⁶), continuation of the law | - |

The instruction capacity is the number of rules at the zero point. The fatigue capacity is the number of the last word of a text of the same length at the zero point.

### The bins after the correction

#### The text length

| Bin | Text, words from | Text, words to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 1 | 20 | 10 | excluded | — |
| 2 | 21 | 40 | 34 | −0.03 ± 1.88 | −0.34 |
| 3 | 41 | 80 | 85 | −0.29 ± 0.98 | −0.67 |
| 4 | 81 | 160 | 142 | −1.26 ± 0.83 | −0.99 |
| 5 | 161 | 320 | 209 | −0.88 ± 0.89 | −1.32 |
| 6 | 321 | 640 | 351 | −1.14 ± 1.21 | −1.64 |
| 7 | 641 | 1,280 | 459 | −2.36 ± 1.19 | −1.96 |
| 8 | 1,281 | 2,560 | 445 | −3.19 ± 1.34 | −2.31 |
| 9 | 2,561 | 5,120 | 388 | −3.34 ± 1.42 | −2.63 |
| 10 | 5,121 | 10,240 | 284 | −2.32 ± 1.54 | −2.95 |
| 11 | 10,241 | 20,480 | 109 | −2.34 ± 1.85 | −3.23 |

#### The share of the answer

| Bin | Share from | Share to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 0 | 0.1 | 2,396 | −0.67 ± 0.15 | −0.06 |
| 2 | 0.1 | 0.2 | 2,376 | 0.21 ± 0.13 | −0.17 |
| 3 | 0.2 | 0.3 | 2,299 | −0.17 ± 0.17 | −0.28 |
| 4 | 0.3 | 0.4 | 2,203 | −0.13 ± 0.17 | −0.39 |
| 5 | 0.4 | 0.5 | 2,097 | −0.35 ± 0.21 | −0.50 |
| 6 | 0.5 | 0.6 | 2,087 | −0.73 ± 0.24 | −0.61 |
| 7 | 0.6 | 0.7 | 2,046 | −0.74 ± 0.31 | −0.72 |
| 8 | 0.7 | 0.8 | 2,058 | −1.03 ± 0.39 | −0.83 |
| 9 | 0.8 | 0.9 | 2,078 | −0.96 ± 0.36 | −0.94 |
| 10 | 0.9 | 1 | 2,189 | −0.94 ± 0.33, reference | −1.06 |

#### The density

| Bin | Density from | Density to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 0.000977 | 0.00195 | 98 | −0.08 ± 0.62 | −0.13 |
| 2 | 0.00195 | 0.00391 | 158 | −0.35 ± 0.47 | −0.49 |
| 3 | 0.00391 | 0.00781 | 200 | −1.44 ± 0.72 | −0.95 |
| 4 | 0.00781 | 0.0156 | 194 | −0.69 ± 1.02 | −1.34 |
| 5 | 0.0156 | 0.0312 | 192 | −1.55 ± 0.94 | −1.82 |
| 6 | 0.0312 | 0.0625 | 172 | −2.49 ± 1.08 | −2.38 |
| 7 | 0.0625 | 0.125 | 257 | −2.90 ± 1.07 | −2.98 |
| 8 | 0.125 | 0.25 | 311 | −3.72 ± 1.21 | −3.65 |
| 9 | 0.25 | 0.5 | 403 | −4.37 ± 1.25, reference | −4.28 |
| 10 | 0.5 | 1 | 531 | −4.94 ± 1.26 | −4.98 |

#### The number of rules

| Bin | Rules from | Rules to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 1 | 1 | 510 | 0.77 ± 0.66, reference | 0.00 |
| 2 | 2 | 2 | 367 | 0.02 ± 0.40 | 0.19 |
| 3 | 3 | 4 | 394 | 0.40 ± 0.44 | 0.35 |
| 4 | 5 | 8 | 318 | 0.77 ± 0.58 | 0.51 |
| 5 | 9 | 16 | 286 | 0.78 ± 0.75 | 0.71 |
| 6 | 17 | 32 | 237 | 0.51 ± 0.80 | 0.88 |
| 7 | 33 | 64 | 232 | 1.02 ± 1.10 | 1.07 |
| 8 | 65 | 128 | 172 | 1.63 ± 1.22 | 1.23 |

![F: V after correction](figures/F/V-after-correction.png)

![F: answer share after correction](figures/F/answer-share-after-correction.png)

![F: P after correction](figures/F/P-after-correction.png)

![F: M after correction](figures/F/M-after-correction.png)

![F: spread V](figures/F/spread-V.png)

![F: spread P](figures/F/spread-P.png)

![F: spread M](figures/F/spread-M.png)
