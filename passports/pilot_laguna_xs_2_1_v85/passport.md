# Passport of `poolside/laguna-xs-2.1`

## How this passport was made

| Condition | Value |
|---|---|
| Model | `poolside/laguna-xs-2.1`, provider nvidia |
| Points purchased | from 2026-12-17 to 2026-12-23 |
| Passport built | 2026-12-23 by IEC 0.2.9 |
| Points | 3,033: 3,013 answered, 20 with a failed call |
| Tokens | 16,908,686 of the prompts, 103,533,484 of the answers |
| Cost | the tariff is not recorded |
| Trials | 14,216,780 of synchronization, 1,901,795 of replacements, 7,041,329 of background |
| Generation | temperature 0, top-p 1, seed 20260907, at most 131,072 tokens of an answer |
| Context window | 262,144 tokens |
| Tokenizer | poolside/Laguna-XS-2.1 |
| Protocol | 0.2 |
| Vocabulary | `v1_laguna`, sha256:bc837dad59699aea… |
| Measurement | `pilot_laguna_xs_2_1_v85` |
| License | the passport and the data: CC BY 4.0; the code: MIT |

The method is described in `docs/05-passport-model.md` of the repository.

## The main capacities

The instruction capacity is how many rules the model holds: at this number of rules the quality falls to one half. The fatigue capacity is how many words of the answer it holds: at this word the quality falls to one half.

|  | Instruction capacity, rules | Fatigue capacity, words |
|---|---|---|
| Synchronization: a word stands on its place | not determined | 17,835 ± 776 |
| Replacements: a rule word is replaced correctly | 10.9 ± 4.5 | 1,688 ± 2,995 |
| Background: no false replacements | (5.0 ± 470.3)·10²⁶ \* | not determined |

\* The number continues its law beyond the measured loads. An error larger than the number means that the capacity is known only roughly; its 95% interval stands in the section of the quantity.

## The standard stress test

The point of 50%: the task at which the combined error of the last word reaches one half for the median request.

| Quantity | Value |
|---|---|
| Text length, words | 1677 ± 100 |
| Number of rules | 33.5 ± 2.0 |
| Combined error of the last word, % | 50 |
| Combined error over the text for the median request, % | 40.3 ± 1.3 |

The errors at the point and the influence of the loads, by the kinds of errors. The errors of the background stand over the 100 errors; the influence is per 100 errors of the kind at the last word.

|  | Synchronization | Replacements | Background |
|---|---|---|---|
| Share of 100 errors at the point | 12.8 ± 6.4 | 87.2 ± 6.4 | 0.3 ± 0.2 |
| Errors over the text, % | 1.6 ± 0.8 | 39.4 ± 1.7 | 0.1 ± 0.1 |
| Influence of length | 46.4 ± 2.8 | 101.3 ± 19.1 | 17.6 ± 57.8 |
| Influence of density | 54.7 ± 3.2 | −49.7 ± 38.3 | 56.0 ± 37.5 |
| Influence of the number of rules | −1.1 ± 1.6 | 48.4 ± 27.4 | 26.4 ± 44.8 |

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
| Variance of the request shift, common to all requests | 21.58 ± 2.42 |
| Requests | 2,997 |
| Trials | 14,216,780 |
| Failures | 5,273,656 |
| Parameters | 141 |
| Removed bins | V1·S1, V1·S2 |

### The laws of the length grid

**The law of the length slices.** A slanted hyperbola, chosen by the smallest QAIC among 3 forms; $\chi^2 = 62.3$ over 75 cells.

$$\eta_v(\ell) = \mu + \frac{\kappa}{2}\left[(\ell - x_*) + \sqrt{(\ell - x_*)^2 + \omega^2}\,\right]$$

- $\eta_v(\ell)$ — the logit of a success of a word on its place in the slice of a text length;
- $\ell = \log_2 s$ — the binary logarithm of the word number $s$ in the answer;
- $\mu$ — the own level of the slice, the plateau of its curve at $s \to 0$, in the table of the slices.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $\kappa$ | the slope of the falling asymptote | −2.11 ± 0.24 |
| $x_*$ | the abscissa of the corner | 6.76 ± 0.27 |
| $\omega$ | the width of the corner | 0.62 ± 0.47 |

**The law of the plateau.** A slanted hyperbola, chosen by the smallest QAIC among 3 forms; $\chi^2 = 8.3$ over 10 slices.

$$\mu(u) = \mu + \frac{\kappa}{2}\left[(u - x_*) + \sqrt{(u - x_*)^2 + \omega^2}\,\right]$$

- $\mu(u)$ — the plateau of the length slices;
- $u = \log_2(v/20)$ — the binary logarithm of the text length $v$ counted from 20 words.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $\mu$ | the level | 11.29 ± 1.71 |
| $\kappa$ | the slope of the falling asymptote | −27.43 ± 30.96 |
| $x_*$ | the abscissa of the corner | 9.79 ± 0.00 |
| $\omega$ | the width of the corner | 0.41 ± 0.52 |

On the bound of its range: $x_*$.

### The laws of the grid of the number of rules and the density

**The law of the slices of the number of rules.** A binary exponential, chosen by the smallest QAIC among 2 forms; $\chi^2 = 58.4$ over 66 cells.

$$\eta_m(x) = \mu - A\cdot 2^{\gamma x}$$

- $\eta_m(x)$ — the logit of the contribution of the number of rules and the density, relative to the reference cell;
- $x = \log_2(p/2^{-10})$ — the binary logarithm of the density $p = m/D$ counted from $2^{-10}$;
- $\mu$ — the own plateau of the slice of the number of rules, the level at the vanishing density, in the table of the slices.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $A$ | the amplitude of the change | 0.49 ± 0.24 |
| $\gamma$ | the exponent of the change per unit of the abscissa | 0.49 ± 0.07 |

**The law of the number of rules.** A binary exponential, chosen by the smallest QAIC among 3 forms; $\chi^2 = 3.1$ over 9 slices.

$$M(x) = \mu - A\cdot 2^{\gamma x}$$

- $M(x)$ — the plateau of the slices of the number of rules;
- $x = \log_2 m$ — the binary logarithm of the number of rules $m$.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $\mu$ | the level | 10.11 ± 1.73 |
| $A$ | the amplitude of the change | −0.00089 ± 0.0037 |
| $\gamma$ | the exponent of the change per unit of the abscissa | 1.54 ± 0.78 |

### The level

$$\alpha = \delta_{VS} + \delta_M$$

- $\alpha$ — the level of the quantity, the logit at the zero point of the loads;
- $\delta_{VS}$ — the shift of the length grid: the law of the plateaus at the zero of its axis;
- $\delta_M$ — the shift of the grid of the number of rules and the density: the law of the plateaus of the slices at one rule.

| Term | Value ± half-width |
|---|---|
| $\alpha$ | 21.40 ± 1.25 |
| $\delta_{VS}$ | 11.29 ± 1.71 |
| $\delta_M$ | 10.11 ± 1.73 |

### The capacities

| Capacity | q | By the law | By the bins |
|---|---|---|---|
| instruction capacity, rules | 0.5 | none: the law gives no root | at least 256, reserve left 20.54 |
| fatigue capacity, words | 0.5 | 17,835 (17,076–18,628) | - |

The instruction capacity is the number of rules at which the law of the number of rules, the law of the plateaus of the slices of the grid of the number of rules and the density, brings the logit to zero, and next to it the walk along those plateaus; by the law it is none when that law does not fall over its slices within its 95% interval, and more than 10¹² when its root lies past 2⁴⁰ rules. The fatigue capacity is the word at which the full law of the length grid at one rule and the vanishing density reaches zero, on a text of the same length: by the curve of the law, as for $H$.

### The bins after the correction

#### The cells of the length grid

| Cell | Text from | Text to | Word from | Word to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|---|---|
| V1·S1 | 1 | 20 | 1 | 10 | 16 | excluded | — |
| V1·S2 | 1 | 20 | 11 | 20 | 16 | excluded | — |
| V2·S1 | 21 | 40 | 1 | 10 | 78 | 4.33 ± 4.00 | −0.18 |
| V2·S2 | 21 | 40 | 11 | 20 | 78 | 5.32 ± 3.99 | −0.20 |
| V2·S3 | 21 | 40 | 21 | 40 | 78 | 3.15 ± 3.94 | −0.24 |
| V3·S1 | 41 | 80 | 1 | 10 | 112 | 0.47 ± 1.90 | −0.19 |
| V3·S2 | 41 | 80 | 11 | 20 | 112 | 0.58 ± 2.29 | −0.22 |
| V3·S3 | 41 | 80 | 21 | 40 | 112 | 2.03 ± 1.77 | −0.26 |
| V3·S4 | 41 | 80 | 41 | 80 | 112 | 0.95 ± 1.80 | −0.36 |
| V4·S1 | 81 | 160 | 1 | 10 | 140 | −0.16 ± 1.77 | −0.22 |
| V4·S2 | 81 | 160 | 11 | 20 | 140 | −0.06 ± 1.90 | −0.24 |
| V4·S3 | 81 | 160 | 21 | 40 | 140 | 0.20 ± 2.19 | −0.28 |
| V4·S4 | 81 | 160 | 41 | 80 | 140 | −0.33 ± 1.54 | −0.38 |
| V4·S5 | 81 | 160 | 81 | 160 | 140 | 0.68 ± 1.38 | −0.94 |
| V5·S1 | 161 | 320 | 1 | 10 | 166 | −0.14 ± 1.04 | −0.24 |
| V5·S2 | 161 | 320 | 11 | 20 | 166 | −1.41 ± 1.44 | −0.27 |
| V5·S3 | 161 | 320 | 21 | 40 | 166 | −0.28 ± 0.90 | −0.31 |
| V5·S4 | 161 | 320 | 41 | 80 | 166 | −1.03 ± 1.05 | −0.41 |
| V5·S5 | 161 | 320 | 81 | 160 | 166 | −1.16 ± 0.96 | −1.00 |
| V5·S6 | 161 | 320 | 161 | 320 | 166 | −2.22 ± 0.82 | −2.68 |
| V6·S1 | 321 | 640 | 1 | 10 | 341 | −2.29 ± 1.03 | −0.28 |
| V6·S2 | 321 | 640 | 11 | 20 | 341 | −2.27 ± 0.97 | −0.31 |
| V6·S3 | 321 | 640 | 21 | 40 | 341 | −1.84 ± 0.94 | −0.34 |
| V6·S4 | 321 | 640 | 41 | 80 | 341 | −2.27 ± 0.93 | −0.44 |
| V6·S5 | 321 | 640 | 81 | 160 | 341 | −2.37 ± 0.94 | −1.03 |
| V6·S6 | 321 | 640 | 161 | 320 | 341 | −2.90 ± 0.82 | −2.77 |
| V6·S7 | 321 | 640 | 321 | 640 | 341 | −5.04 ± 0.81 | −4.68 |
| V7·S1 | 641 | 1,280 | 1 | 10 | 367 | −2.79 ± 1.38 | −0.34 |
| V7·S2 | 641 | 1,280 | 11 | 20 | 367 | −1.74 ± 1.45 | −0.36 |
| V7·S3 | 641 | 1,280 | 21 | 40 | 367 | −2.56 ± 1.18 | −0.40 |
| V7·S4 | 641 | 1,280 | 41 | 80 | 367 | −3.34 ± 1.14 | −0.50 |
| V7·S5 | 641 | 1,280 | 81 | 160 | 367 | −3.76 ± 1.14 | −1.09 |
| V7·S6 | 641 | 1,280 | 161 | 320 | 367 | −4.64 ± 1.09 | −2.83 |
| V7·S7 | 641 | 1,280 | 321 | 640 | 367 | −6.17 ± 0.95 | −4.86 |
| V7·S8 | 641 | 1,280 | 641 | 1,280 | 367 | −7.51 ± 0.92 | −6.86 |
| V8·S1 | 1,281 | 2,560 | 1 | 10 | 442 | −0.53 ± 1.57 | −0.44 |
| V8·S2 | 1,281 | 2,560 | 11 | 20 | 442 | −0.19 ± 1.41 | −0.47 |
| V8·S3 | 1,281 | 2,560 | 21 | 40 | 442 | −1.41 ± 1.53 | −0.50 |
| V8·S4 | 1,281 | 2,560 | 41 | 80 | 442 | −1.65 ± 1.22 | −0.60 |
| V8·S5 | 1,281 | 2,560 | 81 | 160 | 442 | −2.10 ± 1.10 | −1.19 |
| V8·S6 | 1,281 | 2,560 | 161 | 320 | 442 | −3.06 ± 1.12 | −2.93 |
| V8·S7 | 1,281 | 2,560 | 321 | 640 | 442 | −5.14 ± 1.00 | −4.97 |
| V8·S8 | 1,281 | 2,560 | 641 | 1,280 | 442 | −6.38 ± 1.01 | −7.05 |
| V8·S9 | 1,281 | 2,560 | 1,281 | 2,560 | 442 | −7.07 ± 0.95 | −9.07 |
| V9·S1 | 2,561 | 5,120 | 1 | 10 | 553 | 0.66 ± 2.18 | −0.64 |
| V9·S2 | 2,561 | 5,120 | 11 | 20 | 553 | 1.23 ± 2.58 | −0.66 |
| V9·S3 | 2,561 | 5,120 | 21 | 40 | 553 | 0.70 ± 2.28 | −0.70 |
| V9·S4 | 2,561 | 5,120 | 41 | 80 | 553 | 0.07 ± 2.02 | −0.80 |
| V9·S5 | 2,561 | 5,120 | 81 | 160 | 553 | −0.61 ± 1.71 | −1.39 |
| V9·S6 | 2,561 | 5,120 | 161 | 320 | 553 | −2.29 ± 1.34 | −3.13 |
| V9·S7 | 2,561 | 5,120 | 321 | 640 | 553 | −5.46 ± 1.30 | −5.16 |
| V9·S8 | 2,561 | 5,120 | 641 | 1,280 | 553 | −7.26 ± 1.15 | −7.24 |
| V9·S9 | 2,561 | 5,120 | 1,281 | 2,560 | 553 | −8.41 ± 1.14 | −9.34 |
| V9·S10 | 2,561 | 5,120 | 2,561 | 5,120 | 553 | −8.91 ± 1.11 | −11.38 |
| V10·S1 | 5,121 | 10,240 | 1 | 10 | 464 | −1.76 ± 2.39 | −1.24 |
| V10·S2 | 5,121 | 10,240 | 11 | 20 | 464 | 0.04 ± 2.24 | −1.27 |
| V10·S3 | 5,121 | 10,240 | 21 | 40 | 464 | −0.46 ± 2.27 | −1.30 |
| V10·S4 | 5,121 | 10,240 | 41 | 80 | 464 | −1.04 ± 2.14 | −1.40 |
| V10·S5 | 5,121 | 10,240 | 81 | 160 | 464 | −1.81 ± 1.83 | −1.99 |
| V10·S6 | 5,121 | 10,240 | 161 | 320 | 464 | −3.38 ± 1.81 | −3.73 |
| V10·S7 | 5,121 | 10,240 | 321 | 640 | 464 | −6.15 ± 1.54 | −5.76 |
| V10·S8 | 5,121 | 10,240 | 641 | 1,280 | 464 | −9.03 ± 1.32 | −7.85 |
| V10·S9 | 5,121 | 10,240 | 1,281 | 2,560 | 464 | −10.78 ± 1.26 | −9.94 |
| V10·S10 | 5,121 | 10,240 | 2,561 | 5,120 | 464 | −11.94 ± 1.18 | −12.05 |
| V10·S11 | 5,121 | 10,240 | 5,121 | 10,240 | 464 | −13.11 ± 1.18 | −14.21 |
| V11·S1 | 10,241 | 20,480 | 1 | 10 | 334 | −2.89 ± 2.97 | −5.55 |
| V11·S2 | 10,241 | 20,480 | 11 | 20 | 334 | −1.42 ± 2.92 | −5.58 |
| V11·S3 | 10,241 | 20,480 | 21 | 40 | 334 | −2.94 ± 2.73 | −5.61 |
| V11·S4 | 10,241 | 20,480 | 41 | 80 | 334 | −1.88 ± 2.75 | −5.71 |
| V11·S5 | 10,241 | 20,480 | 81 | 160 | 334 | −4.39 ± 2.21 | −6.30 |
| V11·S6 | 10,241 | 20,480 | 161 | 320 | 334 | −7.62 ± 2.22 | −8.04 |
| V11·S7 | 10,241 | 20,480 | 321 | 640 | 334 | −11.58 ± 1.60 | −10.08 |
| V11·S8 | 10,241 | 20,480 | 641 | 1,280 | 334 | −14.21 ± 1.27 | −12.16 |
| V11·S9 | 10,241 | 20,480 | 1,281 | 2,560 | 334 | −16.22 ± 1.20 | −14.25 |
| V11·S10 | 10,241 | 20,480 | 2,561 | 5,120 | 334 | −17.69 ± 1.23 | −16.36 |
| V11·S11 | 10,241 | 20,480 | 5,121 | 10,240 | 334 | −19.19 ± 1.25 | −18.46 |
| V11·S12 | 10,241 | 20,480 | 10,241 | 20,480 | 334 | −20.42 ± 1.29 | −22.95 |

#### The plateaus of the length slices

| Slice | Text, words from | Text, words to | Cells | Level ± half-width | Law | Note |
|---|---|---|---|---|---|---|
| 1 | 21 | 40 | 3 | 4.33 ± 3.84 | −0.13 |  |
| 2 | 41 | 80 | 4 | 1.16 ± 1.57 | −0.15 |  |
| 3 | 81 | 160 | 5 | 0.43 ± 1.26 | −0.17 |  |
| 4 | 161 | 320 | 6 | −0.37 ± 0.74 | −0.20 |  |
| 5 | 321 | 640 | 7 | −1.50 ± 0.77 | −0.24 |  |
| 6 | 641 | 1,280 | 8 | −2.14 ± 0.90 | −0.30 |  |
| 7 | 1,281 | 2,560 | 9 | −0.36 ± 0.97 | −0.40 |  |
| 8 | 2,561 | 5,120 | 10 | 0.35 ± 1.25 | −0.60 |  |
| 9 | 5,121 | 10,240 | 11 | −1.16 ± 1.44 | −1.21 |  |
| 10 | 10,241 | 20,480 | 12 | −5.69 ± 1.43 | −5.68 |  |

#### The cells of the grid of the number of rules and the density

| Cell | Rules from | Rules to | Density from | Density to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|---|---|
| M1·P1 | 1 | 1 | 0.000977 | 0.00195 | 89 | −2.00 ± 1.05 | −0.51 |
| M1·P2 | 1 | 1 | 0.00195 | 0.00391 | 74 | −2.49 ± 1.28 | −0.77 |
| M1·P3 | 1 | 1 | 0.00391 | 0.00781 | 46 | −0.69 ± 1.49 | −1.09 |
| M1·P4 | 1 | 1 | 0.00781 | 0.0156 | 45 | 1.67 ± 1.53 | −1.43 |
| M1·P5 | 1 | 1 | 0.0156 | 0.0312 | 46 | 1.02 ± 2.60 | −2.03 |
| M1·P6 | 1 | 1 | 0.0312 | 0.0625 | 38 | −1.82 ± 1.95 | −2.85 |
| M1·P7 | 1 | 1 | 0.0625 | 0.125 | 46 | −3.82 ± 1.68 | −3.91 |
| M1·P8 | 1 | 1 | 0.125 | 0.25 | 55 | −6.87 ± 1.68 | −5.71 |
| M1·P9 | 1 | 1 | 0.25 | 0.5 | 46 | −10.11 ± 1.73, reference | −7.93 |
| M2·P2 | 2 | 2 | 0.00195 | 0.00391 | 41 | −3.16 ± 1.27 | −0.77 |
| M2·P3 | 2 | 2 | 0.00391 | 0.00781 | 22 | −4.46 ± 1.48 | −1.09 |
| M2·P4 | 2 | 2 | 0.00781 | 0.0156 | 18 | 1.02 ± 1.71 | −1.43 |
| M2·P5 | 2 | 2 | 0.0156 | 0.0312 | 27 | 4.01 ± 2.18 | −2.03 |
| M2·P6 | 2 | 2 | 0.0312 | 0.0625 | 39 | −1.80 ± 1.89 | −2.85 |
| M2·P7 | 2 | 2 | 0.0625 | 0.125 | 39 | 0.08 ± 2.92 | −3.91 |
| M2·P8 | 2 | 2 | 0.125 | 0.25 | 45 | −5.90 ± 1.40 | −5.71 |
| M2·P9 | 2 | 2 | 0.25 | 0.5 | 39 | −9.81 ± 1.62 | −7.93 |
| M2·P10 | 2 | 2 | 0.5 | 1 | 106 | −11.62 ± 1.37 | −11.53 |
| M3·P2 | 3 | 4 | 0.00195 | 0.00391 | 37 | 0.70 ± 1.32 | −0.76 |
| M3·P3 | 3 | 4 | 0.00391 | 0.00781 | 36 | −0.66 ± 1.66 | −1.08 |
| M3·P4 | 3 | 4 | 0.00781 | 0.0156 | 26 | −1.14 ± 1.89 | −1.43 |
| M3·P5 | 3 | 4 | 0.0156 | 0.0312 | 38 | −1.54 ± 1.80 | −2.02 |
| M3·P6 | 3 | 4 | 0.0312 | 0.0625 | 29 | −1.18 ± 1.90 | −2.84 |
| M3·P7 | 3 | 4 | 0.0625 | 0.125 | 28 | −1.85 ± 1.43 | −3.91 |
| M3·P8 | 3 | 4 | 0.125 | 0.25 | 42 | −5.38 ± 2.12 | −5.71 |
| M3·P9 | 3 | 4 | 0.25 | 0.5 | 44 | −7.45 ± 1.78 | −7.92 |
| M3·P10 | 3 | 4 | 0.5 | 1 | 49 | −10.04 ± 1.43 | −11.52 |
| M3·P11 | 3 | 4 | 1 | 1 | 77 | −13.98 ± 1.35 | −14.26 |
| M4·P3 | 5 | 8 | 0.00391 | 0.00781 | 27 | 0.23 ± 1.42 | −1.07 |
| M4·P4 | 5 | 8 | 0.00781 | 0.0156 | 23 | −2.78 ± 2.07 | −1.41 |
| M4·P5 | 5 | 8 | 0.0156 | 0.0312 | 29 | −1.83 ± 2.24 | −2.01 |
| M4·P6 | 5 | 8 | 0.0312 | 0.0625 | 22 | −5.23 ± 2.50 | −2.83 |
| M4·P7 | 5 | 8 | 0.0625 | 0.125 | 49 | −3.99 ± 1.65 | −3.89 |
| M4·P8 | 5 | 8 | 0.125 | 0.25 | 47 | −6.21 ± 1.61 | −5.70 |
| M4·P9 | 5 | 8 | 0.25 | 0.5 | 46 | −9.48 ± 1.57 | −7.91 |
| M4·P10 | 5 | 8 | 0.5 | 1 | 62 | −11.69 ± 1.38 | −11.51 |
| M4·P11 | 5 | 8 | 1 | 1 | 58 | −14.61 ± 1.37 | −14.25 |
| M5·P4 | 9 | 16 | 0.00781 | 0.0156 | 20 | −2.25 ± 1.86 | −1.38 |
| M5·P5 | 9 | 16 | 0.0156 | 0.0312 | 28 | −1.58 ± 1.90 | −1.98 |
| M5·P6 | 9 | 16 | 0.0312 | 0.0625 | 25 | −3.00 ± 1.71 | −2.80 |
| M5·P7 | 9 | 16 | 0.0625 | 0.125 | 23 | −3.81 ± 1.99 | −3.86 |
| M5·P8 | 9 | 16 | 0.125 | 0.25 | 40 | −6.48 ± 1.67 | −5.66 |
| M5·P9 | 9 | 16 | 0.25 | 0.5 | 50 | −8.89 ± 1.37 | −7.88 |
| M5·P10 | 9 | 16 | 0.5 | 1 | 80 | −11.43 ± 1.30 | −11.48 |
| M5·P11 | 9 | 16 | 1 | 1 | 46 | −13.47 ± 1.26 | −14.22 |
| M6·P5 | 17 | 32 | 0.0156 | 0.0312 | 17 | −4.04 ± 2.33 | −1.88 |
| M6·P6 | 17 | 32 | 0.0312 | 0.0625 | 23 | −4.14 ± 1.82 | −2.70 |
| M6·P7 | 17 | 32 | 0.0625 | 0.125 | 39 | −3.64 ± 1.56 | −3.76 |
| M6·P8 | 17 | 32 | 0.125 | 0.25 | 38 | −5.25 ± 1.49 | −5.56 |
| M6·P9 | 17 | 32 | 0.25 | 0.5 | 54 | −8.82 ± 1.54 | −7.78 |
| M6·P10 | 17 | 32 | 0.5 | 1 | 77 | −13.12 ± 1.32 | −11.38 |
| M6·P11 | 17 | 32 | 1 | 1 | 48 | −15.56 ± 1.09 | −14.12 |
| M7·P6 | 33 | 64 | 0.0312 | 0.0625 | 20 | −0.72 ± 1.91 | −2.40 |
| M7·P7 | 33 | 64 | 0.0625 | 0.125 | 12 | −4.00 ± 2.70 | −3.46 |
| M7·P8 | 33 | 64 | 0.125 | 0.25 | 26 | −5.87 ± 1.86 | −5.26 |
| M7·P9 | 33 | 64 | 0.25 | 0.5 | 56 | −7.59 ± 1.33 | −7.47 |
| M7·P10 | 33 | 64 | 0.5 | 1 | 101 | −11.31 ± 1.78 | −11.08 |
| M7·P11 | 33 | 64 | 1 | 1 | 72 | −14.75 ± 1.11 | −13.82 |
| M8·P7 | 65 | 128 | 0.0625 | 0.125 | 8 | −2.71 ± 3.24 | −2.71 |
| M8·P8 | 65 | 128 | 0.125 | 0.25 | 14 | −4.94 ± 1.79 | −4.51 |
| M8·P9 | 65 | 128 | 0.25 | 0.5 | 32 | −6.53 ± 1.74 | −6.72 |
| M8·P10 | 65 | 128 | 0.5 | 1 | 77 | −7.89 ± 1.67 | −10.33 |
| M8·P11 | 65 | 128 | 1 | 1 | 158 | −12.75 ± 1.34 | −13.07 |
| M9·P8 | 129 | 256 | 0.125 | 0.25 | 5 | −4.14 ± 4.62 | −1.94 |
| M9·P9 | 129 | 256 | 0.25 | 0.5 | 31 | −6.68 ± 1.74 | −4.16 |
| M9·P10 | 129 | 256 | 0.5 | 1 | 122 | −7.34 ± 1.59 | −7.76 |
| M9·P11 | 129 | 256 | 1 | 1 | 41 | −7.51 ± 2.18 | −10.50 |

#### The plateaus of the slices of the number of rules

| Slice | Rules from | Rules to | Cells | Level ± half-width | Law | Note |
|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 8 | 0.24 ± 0.49 | 0.00 |  |
| 2 | 2 | 2 | 9 | 0.23 ± 0.45 | 0.00 |  |
| 3 | 3 | 4 | 10 | 0.93 ± 0.43 | 0.01 |  |
| 4 | 5 | 8 | 9 | −0.49 ± 0.47 | 0.02 |  |
| 5 | 9 | 16 | 8 | −0.15 ± 0.48 | 0.05 |  |
| 6 | 17 | 32 | 7 | −0.86 ± 0.52 | 0.15 |  |
| 7 | 33 | 64 | 6 | 0.28 ± 0.66 | 0.45 |  |
| 8 | 65 | 128 | 5 | 1.77 ± 0.86 | 1.20 |  |
| 9 | 129 | 256 | 4 | 3.64 ± 1.06 | 3.77 |  |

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
| Variance of the request shift, mean over the requests | 9.04 ± 1.72 |
| Requests | 2,993 |
| Trials | 1,901,795 |
| Failures | 1,342,085 |
| Parameters | 101 |
| Removed bins | V1·S1, V1·S2 |

### The variance of the request shift

The variance of the shift depends on the load:

$$\ln\sigma_j = z_j\cdot\gamma$$

- $\sigma_j$ — the standard deviation of the shift of the request $j$;
- $z_j$ — the row of the groups of the load of the request: its text length, density and number of rules;
- $\gamma$ — the parameters of the groups.

It has 26 parameters more than one variance, and $2\,\Delta\ln L$ = 654.1. The variance of the table above is the mean over the requests. A group is taken with the other two axes averaged over the requests.

| Axis | Group | From | To | Share of the requests | $\sigma^2$ |
|---|---|---|---|---|---|
| text length, words | 1 | 21 | 80 | 0.06 | 3.90 ± 1.62 |
| text length, words | 2 | 81 | 160 | 0.05 | 5.87 ± 3.19 |
| text length, words | 3 | 161 | 320 | 0.06 | 3.75 ± 1.37 |
| text length, words | 4 | 321 | 640 | 0.11 | 3.92 ± 1.26 |
| text length, words | 5 | 641 | 1,280 | 0.12 | 3.24 ± 0.86 |
| text length, words | 6 | 1,281 | 2,560 | 0.15 | 4.31 ± 1.29 |
| text length, words | 7 | 2,561 | 5,120 | 0.18 | 5.75 ± 2.06 |
| text length, words | 8 | 5,121 | 10,240 | 0.15 | 7.80 ± 2.90 |
| text length, words | 9 | 10,241 | 20,480 | 0.11 | 7.11 ± 2.74 |
| density | 1 | 0.000977 | 0.00195 | 0.03 | 10.16 ± 8.24 |
| density | 2 | 0.00195 | 0.00391 | 0.05 | 3.60 ± 2.10 |
| density | 3 | 0.00391 | 0.00781 | 0.04 | 5.35 ± 2.91 |
| density | 4 | 0.00781 | 0.0156 | 0.04 | 4.21 ± 2.23 |
| density | 5 | 0.0156 | 0.0312 | 0.06 | 6.84 ± 2.83 |
| density | 6 | 0.0312 | 0.0625 | 0.07 | 5.22 ± 2.51 |
| density | 7 | 0.0625 | 0.125 | 0.08 | 5.21 ± 2.45 |
| density | 8 | 0.125 | 0.25 | 0.10 | 5.13 ± 1.83 |
| density | 9 | 0.25 | 0.5 | 0.13 | 4.66 ± 1.41 |
| density | 10 | 0.5 | 1 | 0.22 | 4.85 ± 1.26 |
| density | 11 | 1 | 1 | 0.17 | 4.85 ± 1.22 |
| number of rules | 1 | 1 | 1 | 0.16 | 25.68 ± 9.71 |
| number of rules | 2 | 2 | 2 | 0.12 | 12.36 ± 4.09 |
| number of rules | 3 | 3 | 4 | 0.13 | 7.27 ± 1.89 |
| number of rules | 4 | 5 | 8 | 0.12 | 3.61 ± 1.15 |
| number of rules | 5 | 9 | 16 | 0.10 | 1.99 ± 0.71 |
| number of rules | 6 | 17 | 32 | 0.10 | 1.27 ± 0.45 |
| number of rules | 7 | 33 | 64 | 0.10 | 2.40 ± 1.61 |
| number of rules | 8 | 65 | 128 | 0.10 | 2.53 ± 1.23 |
| number of rules | 9 | 129 | 256 | 0.07 | 4.35 ± 2.05 |

The approximations through the groups, by the residuals in $\ln\sigma^2$, serve the eye.

| Axis | Approximation | Parameters | $\chi^2$ |
|---|---|---|---|
| text length, words | $a + b\,\log_2 v$ | $a$ = 1.36, $b$ = 0.32 | 15.5 over 9 groups |
| density | $a + b\,\log_2 p$ | $a$ = 4.80, $b$ = −0.08 | 6.6 over 11 groups |
| number of rules | $c + \frac{A}{m}$ | $c$ = 1.69, $A$ = 18.27 | 36.2 over 9 groups |

### The laws

**The law of the length slices.** A binary exponential, chosen by the smallest QAIC among 3 forms; $\chi^2 = 32.9$ over 75 cells.

$$\eta_v(\ell) = \mu - A\cdot 2^{\gamma \ell}$$

- $\eta_v(\ell)$ — the logit of a success of a rule word on its place in the slice of a text length;
- $\ell = \log_2 s$ — the binary logarithm of the word number $s$ in the answer;
- $\mu$ — the own level of the slice, the plateau of its curve at $s \to 0$, in the table of the slices.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $A$ | the amplitude of the change | 4.90 ± 5.20 |
| $\gamma$ | the exponent of the change per unit of the abscissa | 0.05 ± 0.04 |

**The law of the levels of the slices.** A line, chosen by the smallest QAIC among 3 forms; $\chi^2 = 0.1$ over 10 slices.

$$\mu(u) = a + b\,u$$

- $\mu(u)$ — the level of the slices;
- $u = \log_2(v/20)$ — the binary logarithm of the text length $v$ counted from 20 words.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $a$ | the value of the law at the zero of the abscissa | 17.67 ± 5.47 |
| $b$ | the slope | −0.49 ± 0.08 |

**The law of the density.** A two-slope hyperbola, chosen by the smallest QAIC among 4 forms; $\chi^2 = 3.2$ over 10 bins.

$$P(x) = \mu + \beta\,(x - x_*) + \frac{\kappa}{2}\left[(x - x_*) + \sqrt{(x - x_*)^2 + \omega^2}\,\right]$$

- $P(x)$ — the contribution of the density to the logit of a success;
- $x = \log_2(p/2^{-10})$ — the binary logarithm of the density $p = m/D$ counted from $2^{-10}$.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $\mu$ | the level at the crossing of the asymptotes | 4.45 ± 25.94 |
| $\kappa$ | the change of the slope at the corner | −3.46 ± 16.50 |
| $x_*$ | the abscissa of the corner | 1.11 ± 17.45 |
| $\omega$ | the width of the corner | 4.42 ± 8.51 |
| $\beta$ | the slope of the left asymptote | 3.15 ± 15.54 |

**The law of the number of rules.** A line, chosen by the smallest QAIC among 3 forms; $\chi^2 = 6.9$ over 8 bins.

$$M(x) = a + b\,x$$

- $M(x)$ — the contribution of the number of rules to the logit of a success;
- $x = \log_2 m$ — the binary logarithm of the number of rules $m$.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $a$ | the value of the law at the zero of the abscissa | −2.00 ± 0.65 |
| $b$ | the slope | −0.69 ± 0.08 |

**The law of the rule number.** A binary exponential, chosen by the smallest QAIC among 3 forms; $\chi^2 = 3.9$ over 8 bins.

$$R(x) = \mu - A\cdot 2^{\gamma x}$$

- $R(x)$ — the contribution of the rule number to the logit of a success;
- $x = \log_2 r$ — the binary logarithm of the number $r$ of the rule in the list.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $\mu$ | the level | 1.68 ± 1.71 |
| $A$ | the amplitude of the change | 2.09 ± 1.53 |
| $\gamma$ | the exponent of the change per unit of the abscissa | 0.19 ± 0.09 |

### The level

$$\alpha = \mu_0 + \mu_P + \lambda_M + \lambda_R$$

- $\alpha$ — the level of the quantity, the logit at the zero point of the loads;
- $\mu_0$ — the law of the levels of the slices at 20 words;
- $\mu_P$ — the law of the density at $p = 2^{-10}$;
- $\lambda_M$ — the law of the number of rules at one rule;
- $\lambda_R$ — the law of the rule number at the first rule of the list.

| Term | Value ± half-width |
|---|---|
| $\alpha$ | 10.25 ± 5.69 |
| $\mu_0$ | 17.67 ± 5.47 |
| $\mu_P$ | −5.01 ± 1.89 |
| $\lambda_M$ | −2.00 ± 0.65 |
| $\lambda_R$ | −0.41 ± 0.32 |

### The capacities

| Capacity | q | By the law | By the bins |
|---|---|---|---|
| instruction capacity, rules | 0.5 | 10.9 (7.2–16.4) | 8.7 |
| fatigue capacity, words | 0.5 | 1,688 (286–9,950) | - |

The instruction capacity is the number of rules at which the price of the list of rules, the number of rules and the rule numbers together, spends the level. The fatigue capacity is the word at which the full law of the length grid spends it, on a text of the same length.

### The bins after the correction

#### The cells of the length grid

| Cell | Text from | Text to | Word from | Word to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|---|---|
| V1·S1 | 1 | 20 | 1 | 10 | 16 | excluded | — |
| V1·S2 | 1 | 20 | 11 | 20 | 16 | excluded | — |
| V2·S1 | 21 | 40 | 1 | 10 | 76 | −6.25 ± 5.34 | −6.23 |
| V2·S2 | 21 | 40 | 11 | 20 | 75 | −6.43 ± 5.49 | −6.57 |
| V2·S3 | 21 | 40 | 21 | 40 | 78 | −6.86 ± 5.44 | −6.76 |
| V3·S1 | 41 | 80 | 1 | 10 | 109 | −7.30 ± 5.29 | −6.34 |
| V3·S2 | 41 | 80 | 11 | 20 | 108 | −6.56 ± 5.44 | −6.68 |
| V3·S3 | 41 | 80 | 21 | 40 | 112 | −6.29 ± 5.46 | −6.88 |
| V3·S4 | 41 | 80 | 41 | 80 | 112 | −6.95 ± 5.45 | −7.08 |
| V4·S1 | 81 | 160 | 1 | 10 | 135 | −6.82 ± 5.25 | −6.48 |
| V4·S2 | 81 | 160 | 11 | 20 | 129 | −7.17 ± 5.30 | −6.82 |
| V4·S3 | 81 | 160 | 21 | 40 | 135 | −6.75 ± 5.39 | −7.02 |
| V4·S4 | 81 | 160 | 41 | 80 | 138 | −7.19 ± 5.37 | −7.22 |
| V4·S5 | 81 | 160 | 81 | 160 | 139 | −7.37 ± 5.42 | −7.43 |
| V5·S1 | 161 | 320 | 1 | 10 | 141 | −7.48 ± 5.23 | −6.77 |
| V5·S2 | 161 | 320 | 11 | 20 | 150 | −7.28 ± 5.30 | −7.10 |
| V5·S3 | 161 | 320 | 21 | 40 | 157 | −6.93 ± 5.39 | −7.30 |
| V5·S4 | 161 | 320 | 41 | 80 | 162 | −7.45 ± 5.40 | −7.50 |
| V5·S5 | 161 | 320 | 81 | 160 | 166 | −7.59 ± 5.40 | −7.72 |
| V5·S6 | 161 | 320 | 161 | 320 | 166 | −7.84 ± 5.41 | −7.93 |
| V6·S1 | 321 | 640 | 1 | 10 | 264 | −8.42 ± 5.36 | −7.76 |
| V6·S2 | 321 | 640 | 11 | 20 | 279 | −8.14 ± 5.38 | −8.09 |
| V6·S3 | 321 | 640 | 21 | 40 | 310 | −8.27 ± 5.40 | −8.29 |
| V6·S4 | 321 | 640 | 41 | 80 | 324 | −8.27 ± 5.40 | −8.49 |
| V6·S5 | 321 | 640 | 81 | 160 | 328 | −8.54 ± 5.40 | −8.70 |
| V6·S6 | 321 | 640 | 161 | 320 | 338 | −8.73 ± 5.41 | −8.92 |
| V6·S7 | 321 | 640 | 321 | 640 | 338 | −9.09 ± 5.40 | −9.13 |
| V7·S1 | 641 | 1,280 | 1 | 10 | 278 | −8.31 ± 5.34 | −7.91 |
| V7·S2 | 641 | 1,280 | 11 | 20 | 274 | −8.34 ± 5.37 | −8.23 |
| V7·S3 | 641 | 1,280 | 21 | 40 | 318 | −8.32 ± 5.39 | −8.43 |
| V7·S4 | 641 | 1,280 | 41 | 80 | 332 | −8.54 ± 5.40 | −8.64 |
| V7·S5 | 641 | 1,280 | 81 | 160 | 342 | −8.68 ± 5.41 | −8.85 |
| V7·S6 | 641 | 1,280 | 161 | 320 | 350 | −8.91 ± 5.41 | −9.07 |
| V7·S7 | 641 | 1,280 | 321 | 640 | 353 | −9.32 ± 5.41 | −9.30 |
| V7·S8 | 641 | 1,280 | 641 | 1,280 | 346 | −9.58 ± 5.40 | −9.52 |
| V8·S1 | 1,281 | 2,560 | 1 | 10 | 273 | −8.13 ± 5.34 | −8.25 |
| V8·S2 | 1,281 | 2,560 | 11 | 20 | 286 | −8.46 ± 5.38 | −8.58 |
| V8·S3 | 1,281 | 2,560 | 21 | 40 | 304 | −8.60 ± 5.40 | −8.78 |
| V8·S4 | 1,281 | 2,560 | 41 | 80 | 345 | −8.95 ± 5.43 | −8.98 |
| V8·S5 | 1,281 | 2,560 | 81 | 160 | 368 | −9.09 ± 5.42 | −9.20 |
| V8·S6 | 1,281 | 2,560 | 161 | 320 | 382 | −9.33 ± 5.42 | −9.42 |
| V8·S7 | 1,281 | 2,560 | 321 | 640 | 397 | −9.80 ± 5.42 | −9.64 |
| V8·S8 | 1,281 | 2,560 | 641 | 1,280 | 412 | −10.10 ± 5.41 | −9.88 |
| V8·S9 | 1,281 | 2,560 | 1,281 | 2,560 | 409 | −10.31 ± 5.41 | −10.12 |
| V9·S1 | 2,561 | 5,120 | 1 | 10 | 327 | −9.03 ± 5.37 | −9.07 |
| V9·S2 | 2,561 | 5,120 | 11 | 20 | 333 | −9.54 ± 5.40 | −9.40 |
| V9·S3 | 2,561 | 5,120 | 21 | 40 | 362 | −9.59 ± 5.40 | −9.60 |
| V9·S4 | 2,561 | 5,120 | 41 | 80 | 405 | −9.87 ± 5.41 | −9.80 |
| V9·S5 | 2,561 | 5,120 | 81 | 160 | 431 | −10.09 ± 5.41 | −10.01 |
| V9·S6 | 2,561 | 5,120 | 161 | 320 | 469 | −10.16 ± 5.42 | −10.23 |
| V9·S7 | 2,561 | 5,120 | 321 | 640 | 487 | −10.41 ± 5.43 | −10.46 |
| V9·S8 | 2,561 | 5,120 | 641 | 1,280 | 489 | −10.69 ± 5.42 | −10.70 |
| V9·S9 | 2,561 | 5,120 | 1,281 | 2,560 | 500 | −10.90 ± 5.41 | −10.95 |
| V9·S10 | 2,561 | 5,120 | 2,561 | 5,120 | 513 | −11.13 ± 5.40 | −11.18 |
| V10·S1 | 5,121 | 10,240 | 1 | 10 | 240 | −9.29 ± 5.37 | −9.92 |
| V10·S2 | 5,121 | 10,240 | 11 | 20 | 245 | −9.93 ± 5.44 | −10.25 |
| V10·S3 | 5,121 | 10,240 | 21 | 40 | 281 | −10.42 ± 5.45 | −10.45 |
| V10·S4 | 5,121 | 10,240 | 41 | 80 | 312 | −10.92 ± 5.45 | −10.65 |
| V10·S5 | 5,121 | 10,240 | 81 | 160 | 347 | −11.10 ± 5.44 | −10.86 |
| V10·S6 | 5,121 | 10,240 | 161 | 320 | 380 | −11.16 ± 5.44 | −11.08 |
| V10·S7 | 5,121 | 10,240 | 321 | 640 | 393 | −11.47 ± 5.43 | −11.31 |
| V10·S8 | 5,121 | 10,240 | 641 | 1,280 | 386 | −11.66 ± 5.43 | −11.55 |
| V10·S9 | 5,121 | 10,240 | 1,281 | 2,560 | 393 | −11.89 ± 5.42 | −11.80 |
| V10·S10 | 5,121 | 10,240 | 2,561 | 5,120 | 392 | −12.05 ± 5.41 | −12.05 |
| V10·S11 | 5,121 | 10,240 | 5,121 | 10,240 | 388 | −12.18 ± 5.41 | −12.30 |
| V11·S1 | 10,241 | 20,480 | 1 | 10 | 151 | −9.19 ± 5.40 | −10.22 |
| V11·S2 | 10,241 | 20,480 | 11 | 20 | 159 | −10.59 ± 5.49 | −10.55 |
| V11·S3 | 10,241 | 20,480 | 21 | 40 | 185 | −10.60 ± 5.50 | −10.75 |
| V11·S4 | 10,241 | 20,480 | 41 | 80 | 220 | −11.14 ± 5.50 | −10.95 |
| V11·S5 | 10,241 | 20,480 | 81 | 160 | 249 | −11.38 ± 5.50 | −11.16 |
| V11·S6 | 10,241 | 20,480 | 161 | 320 | 268 | −11.54 ± 5.49 | −11.38 |
| V11·S7 | 10,241 | 20,480 | 321 | 640 | 270 | −11.89 ± 5.46 | −11.61 |
| V11·S8 | 10,241 | 20,480 | 641 | 1,280 | 272 | −12.07 ± 5.42 | −11.85 |
| V11·S9 | 10,241 | 20,480 | 1,281 | 2,560 | 235 | −12.23 ± 5.41 | −12.09 |
| V11·S10 | 10,241 | 20,480 | 2,561 | 5,120 | 231 | −12.46 ± 5.39 | −12.35 |
| V11·S11 | 10,241 | 20,480 | 5,121 | 10,240 | 209 | −12.49 ± 5.39 | −12.61 |
| V11·S12 | 10,241 | 20,480 | 10,241 | 20,480 | 208 | −12.52 ± 5.36 | −12.84 |

#### The levels of the length slices

| Slice | Text, words from | Text, words to | Cells | Level ± half-width | Law | Note |
|---|---|---|---|---|---|---|
| 1 | 21 | 40 | 3 | −0.95 ± 5.46 | −0.49 |  |
| 2 | 41 | 80 | 4 | −1.06 ± 5.45 | −0.95 |  |
| 3 | 81 | 160 | 5 | −1.20 ± 5.52 | −1.42 |  |
| 4 | 161 | 320 | 6 | −1.48 ± 5.47 | −1.90 |  |
| 5 | 321 | 640 | 7 | −2.47 ± 5.43 | −2.34 |  |
| 6 | 641 | 1,280 | 8 | −2.62 ± 5.44 | −2.83 |  |
| 7 | 1,281 | 2,560 | 9 | −2.96 ± 5.42 | −3.34 |  |
| 8 | 2,561 | 5,120 | 10 | −3.78 ± 5.42 | −3.81 |  |
| 9 | 5,121 | 10,240 | 11 | −4.63 ± 5.41 | −4.31 |  |
| 10 | 10,241 | 20,480 | 12 | −4.93 ± 5.39 | −4.72 |  |

#### The density

| Bin | Density from | Density to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 0.000977 | 0.00195 | 87 | 0.33 ± 0.57 | 0.42 |
| 2 | 0.00195 | 0.00391 | 152 | 2.48 ± 1.97 | 2.38 |
| 3 | 0.00391 | 0.00781 | 131 | 3.42 ± 2.01 | 3.46 |
| 4 | 0.00781 | 0.0156 | 132 | 4.00 ± 1.92 | 4.06 |
| 5 | 0.0156 | 0.0312 | 185 | 4.59 ± 1.86 | 4.57 |
| 6 | 0.0312 | 0.0625 | 196 | 4.77 ± 1.85 | 4.89 |
| 7 | 0.0625 | 0.125 | 244 | 5.20 ± 1.88 | 5.04 |
| 8 | 0.125 | 0.25 | 311 | 5.09 ± 1.90 | 5.10 |
| 9 | 0.25 | 0.5 | 398 | 5.01 ± 1.89, reference | 5.07 |
| 10 | 0.5 | 1 | 674 | 4.82 ± 1.88 | 4.98 |
| 11 | 1 | 1 | 499 | 5.07 ± 1.88 | 4.92 |

#### The number of rules

| Bin | Rules from | Rules to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 1 | 1 | 482 | 2.00 ± 0.65, reference | 0.00 |
| 2 | 2 | 2 | 376 | −0.38 ± 0.48 | −0.69 |
| 3 | 3 | 4 | 406 | −1.18 ± 0.39 | −1.32 |
| 4 | 5 | 8 | 363 | −2.21 ± 0.36 | −1.98 |
| 5 | 9 | 16 | 312 | −2.88 ± 0.38 | −2.65 |
| 6 | 17 | 32 | 296 | −3.27 ± 0.41 | −3.32 |
| 7 | 33 | 64 | 287 | −3.78 ± 0.49 | −4.01 |
| 8 | 65 | 128 | 288 | −4.44 ± 0.53 | −4.62 |
| 9 | 129 | 256 | 199 | −5.72 ± 0.70 | −5.38 |

#### The rule number

| Bin | Rule number from | Rule number to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 1 | 1 | 2,972 | 0.41 ± 0.32, reference | 0.00 |
| 2 | 2 | 2 | 2,480 | −0.16 ± 0.22 | −0.30 |
| 3 | 3 | 4 | 2,135 | −0.57 ± 0.20 | −0.57 |
| 4 | 5 | 8 | 1,734 | −0.95 ± 0.20 | −0.90 |
| 5 | 9 | 16 | 1,375 | −1.32 ± 0.23 | −1.31 |
| 6 | 17 | 32 | 1,067 | −1.79 ± 0.26 | −1.78 |
| 7 | 33 | 64 | 773 | −2.31 ± 0.26 | −2.33 |
| 8 | 65 | 128 | 487 | −2.92 ± 0.25 | −2.95 |
| 9 | 129 | 256 | 199 | −3.81 ± 0.29 | −3.67 |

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
| Variance of the request shift, mean over the requests | 6.98 ± 0.91 |
| Requests | 2,487 |
| Trials | 7,041,329 |
| Failures | 16,550 |
| Parameters | 36 |
| Removed bins | text length 1 |

### The variance of the request shift

The variance of the shift depends on the load:

$$\ln\sigma_j = z_j\cdot\gamma$$

- $\sigma_j$ — the standard deviation of the shift of the request $j$;
- $z_j$ — the row of the groups of the load of the request: its text length, density and number of rules;
- $\gamma$ — the parameters of the groups.

It has 24 parameters more than one variance, and $2\,\Delta\ln L$ = 206.2. The variance of the table above is the mean over the requests. A group is taken with the other two axes averaged over the requests.

| Axis | Group | From | To | Share of the requests | $\sigma^2$ |
|---|---|---|---|---|---|
| text length, words | 1 | 21 | 160 | 0.09 | 2.35 ± 1.63 |
| text length, words | 2 | 161 | 320 | 0.05 | 3.04 ± 2.21 |
| text length, words | 3 | 321 | 640 | 0.11 | 5.39 ± 2.22 |
| text length, words | 4 | 641 | 1,280 | 0.12 | 5.04 ± 1.48 |
| text length, words | 5 | 1,281 | 2,560 | 0.15 | 4.34 ± 1.18 |
| text length, words | 6 | 2,561 | 5,120 | 0.20 | 6.22 ± 1.29 |
| text length, words | 7 | 5,121 | 10,240 | 0.16 | 8.23 ± 2.02 |
| text length, words | 8 | 10,241 | 20,480 | 0.12 | 9.97 ± 2.66 |
| density | 1 | 0.000977 | 0.00195 | 0.04 | 0.54 ± 0.27 |
| density | 2 | 0.00195 | 0.00391 | 0.06 | 1.83 ± 0.79 |
| density | 3 | 0.00391 | 0.00781 | 0.05 | 1.74 ± 0.73 |
| density | 4 | 0.00781 | 0.0156 | 0.05 | 2.67 ± 1.17 |
| density | 5 | 0.0156 | 0.0312 | 0.07 | 3.24 ± 1.50 |
| density | 6 | 0.0312 | 0.0625 | 0.08 | 4.67 ± 1.47 |
| density | 7 | 0.0625 | 0.125 | 0.10 | 4.91 ± 1.40 |
| density | 8 | 0.125 | 0.25 | 0.13 | 4.89 ± 1.27 |
| density | 9 | 0.25 | 0.5 | 0.16 | 7.64 ± 1.70 |
| density | 10 | 0.5 | 1 | 0.26 | 16.00 ± 4.95 |
| number of rules | 1 | 1 | 1 | 0.19 | 20.43 ± 4.51 |
| number of rules | 2 | 2 | 2 | 0.15 | 9.73 ± 2.69 |
| number of rules | 3 | 3 | 4 | 0.13 | 7.53 ± 2.19 |
| number of rules | 4 | 5 | 8 | 0.12 | 4.55 ± 1.33 |
| number of rules | 5 | 9 | 16 | 0.11 | 3.33 ± 0.99 |
| number of rules | 6 | 17 | 32 | 0.10 | 2.16 ± 0.72 |
| number of rules | 7 | 33 | 64 | 0.09 | 2.05 ± 0.84 |
| number of rules | 8 | 65 | 128 | 0.05 | 1.78 ± 1.02 |
| number of rules | 9 | 129 | 256 | 0.06 | 1.98 ± 1.63 |

The approximations through the groups, by the residuals in $\ln\sigma^2$, serve the eye.

| Axis | Approximation | Parameters | $\chi^2$ |
|---|---|---|---|
| text length, words | $c + \frac{A}{v}$ | $c$ = 6.21, $A$ = 1.0·10⁻²⁸ | 37.5 over 8 groups |
| density | $a + b\,\log_2 p$ | $a$ = 8.67, $b$ = 0.83 | 26.9 over 10 groups |
| number of rules | $c + \frac{A}{1 + m/m_0}$ | $c$ = 1.66, $A$ = 334.15, $m_0$ = 0.06 | 1.8 over 9 groups |

### The laws

The laws run through the bins without the poorly determined ones; a bin weighs $1/(\sigma_i^2 + \tau^2)$, its own variance and the scatter of the bins around the law, and the errors are carried by the full covariance of the bins.

**The law of the length.** A binary exponential, chosen by the smallest QAIC among 3 forms; $\chi^2 = 9.1$ over 10 bins.

$$V(u) = \mu - A\cdot 2^{\gamma u}$$

- $V(u)$ — the contribution of the text length to the logit of no misfire;
- $u = \log_2(v/20)$ — the binary logarithm of the text length $v$ counted from 20 words.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $\mu$ | the level | 8.32 ± 1.71 |
| $A$ | the amplitude of the change | −0.06 ± 0.43 |
| $\gamma$ | the exponent of the change per unit of the abscissa | 0.48 ± 0.91 |

**The law of the share of the answer.** A line, chosen by the smallest QAIC among 2 forms; $\chi^2 = 8.7$ over 9 bins.

$$Q(q) = a + b\,q$$

- $Q(q)$ — the contribution of the share of the answer to the logit of no misfire;
- $q = s/v$ — the share of the answer already written.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $a$ | the value of the law at the zero of the abscissa | 0.88 ± 0.31 |
| $b$ | the slope | −0.75 ± 0.38 |

A fall of 0.75 over the whole answer.

**The law of the density.** A logarithm plus a line, chosen by the smallest QAIC among 4 forms; $\chi^2 = 6.2$ over 9 bins.

$$P(x) = a + b\,x + c\,p$$

- $P(x)$ — the contribution of the density to the logit of no misfire;
- $x = \log_2(p/2^{-10})$ — the binary logarithm of the density $p = m/D$ counted from $2^{-10}$, and $p$ the density itself.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $a$ | the value of the law at the zero of the abscissa | −0.66 ± 0.84 |
| $b$ | the coefficient of the logarithm of the load | 0.24 ± 0.12 |
| $c$ | the coefficient of the load | −3.82 ± 1.59 |

**The law of the number of rules.** A line, chosen by the smallest QAIC among 3 forms; $\chi^2 = 8.1$ over 8 bins.

$$M(x) = a + b\,x$$

- $M(x)$ — the contribution of the number of rules to the logit of no misfire;
- $x = \log_2 m$ — the binary logarithm of the number of rules $m$.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $a$ | the value of the law at the zero of the abscissa | −1.80 ± 0.75 |
| $b$ | the slope | −0.09 ± 0.14 |

### The level

$$\alpha_F = V(20) + Q(0) + \delta_P + M(1)$$

- $\alpha_F$ — the level of the quantity, the logit at the zero point of the loads;
- $V(20)$ — the law of the length at 20 words;
- $Q(0)$ — the law of the share of the answer at its start;
- $\delta_P$ — the maximum of the law of the density;
- $M(1)$ — the law of the number of rules at one rule.

| Term | Value ± half-width |
|---|---|
| $\alpha_F$ | 8.03 ± 1.17 |
| $V(20)$ | 8.38 ± 1.33 |
| $Q(0)$ | 0.88 ± 0.31 |
| $\delta_P$ | 0.56 ± 0.45 |
| $M(1)$ | −1.80 ± 0.75 |

The maximum of the law of the density stands at the density 0.0906. The edge of the measured area: 256 rules and 20,480 words.

### The capacities

| Capacity | q | By the law | By the bins |
|---|---|---|---|
| instruction capacity, rules | 0.5 | 5.0·10²⁶ (0.0–3.7·10⁶⁷), continuation of the law | at least 256, reserve left 6.66 |
| fatigue capacity, words | 0.5 | none: the law gives no root | - |

The instruction capacity is the number of rules at the zero point. The fatigue capacity is the number of the last word of a text of the same length at the zero point.

### The bins after the correction

#### The text length

| Bin | Text, words from | Text, words to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 1 | 20 | 13 | excluded | — |
| 2 | 21 | 40 | 52 | −0.49 ± 2.35 | 0.02 |
| 3 | 41 | 80 | 73 | 0.54 ± 1.40 | 0.06 |
| 4 | 81 | 160 | 102 | 0.13 ± 0.90 | 0.10 |
| 5 | 161 | 320 | 123 | 0.37 ± 1.23 | 0.16 |
| 6 | 321 | 640 | 265 | 0.60 ± 1.13 | 0.24 |
| 7 | 641 | 1,280 | 307 | 0.38 ± 1.20 | 0.37 |
| 8 | 1,281 | 2,560 | 377 | 0.14 ± 1.25 | 0.54 |
| 9 | 2,561 | 5,120 | 489 | 0.81 ± 1.30 | 0.77 |
| 10 | 5,121 | 10,240 | 408 | 1.60 ± 1.36 | 1.10 |
| 11 | 10,241 | 20,480 | 291 | 1.19 ± 1.27 | 1.52 |

#### The share of the answer

| Bin | Share from | Share to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 0 | 0.1 | 2,421 | −0.26 ± 0.09 | −0.04 |
| 2 | 0.1 | 0.2 | 2,335 | −0.02 ± 0.08 | −0.11 |
| 3 | 0.2 | 0.3 | 2,248 | −0.05 ± 0.09 | −0.19 |
| 4 | 0.3 | 0.4 | 2,231 | −0.17 ± 0.14 | −0.26 |
| 5 | 0.4 | 0.5 | 2,164 | −0.35 ± 0.25 | −0.34 |
| 6 | 0.5 | 0.6 | 2,143 | −0.46 ± 0.24 | −0.41 |
| 7 | 0.6 | 0.7 | 2,134 | −0.47 ± 0.26 | −0.49 |
| 8 | 0.7 | 0.8 | 2,124 | −0.55 ± 0.27 | −0.56 |
| 9 | 0.8 | 0.9 | 2,144 | −0.70 ± 0.31 | −0.64 |
| 10 | 0.9 | 1 | 2,160 | −0.88 ± 0.31, reference | −0.71 |

#### The density

| Bin | Density from | Density to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 0.000977 | 0.00195 | 89 | −1.90 ± 0.86 | −1.18 |
| 2 | 0.00195 | 0.00391 | 152 | −0.69 ± 0.84 | −0.89 |
| 3 | 0.00391 | 0.00781 | 131 | −0.44 ± 0.63 | −0.66 |
| 4 | 0.00781 | 0.0156 | 132 | −0.12 ± 0.72 | −0.48 |
| 5 | 0.0156 | 0.0312 | 185 | −0.28 ± 0.59 | −0.28 |
| 6 | 0.0312 | 0.0625 | 196 | 0.11 ± 0.42 | −0.10 |
| 7 | 0.0625 | 0.125 | 244 | −0.07 ± 0.34 | −0.01 |
| 8 | 0.125 | 0.25 | 311 | −0.29 ± 0.28 | −0.05 |
| 9 | 0.25 | 0.5 | 398 | −0.56 ± 0.45, reference | −0.38 |
| 10 | 0.5 | 1 | 662 | −0.99 ± 0.58 | −1.10 |

#### The number of rules

| Bin | Rules from | Rules to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 1 | 1 | 484 | 1.80 ± 0.75, reference | 0.00 |
| 2 | 2 | 2 | 376 | 0.57 ± 0.48 | −0.09 |
| 3 | 3 | 4 | 329 | 0.18 ± 0.52 | −0.17 |
| 4 | 5 | 8 | 305 | −0.28 ± 0.57 | −0.25 |
| 5 | 9 | 16 | 266 | −0.81 ± 0.65 | −0.35 |
| 6 | 17 | 32 | 247 | −1.36 ± 0.69 | −0.43 |
| 7 | 33 | 64 | 214 | −0.92 ± 0.83 | −0.52 |
| 8 | 65 | 128 | 131 | −0.65 ± 1.05 | −0.61 |
| 9 | 129 | 256 | 148 | 0.76 ± 1.35 | −0.71 |

![F: V after correction](figures/F/V-after-correction.png)

![F: answer share after correction](figures/F/answer-share-after-correction.png)

![F: P after correction](figures/F/P-after-correction.png)

![F: M after correction](figures/F/M-after-correction.png)

![F: spread V](figures/F/spread-V.png)

![F: spread P](figures/F/spread-P.png)

![F: spread M](figures/F/spread-M.png)
