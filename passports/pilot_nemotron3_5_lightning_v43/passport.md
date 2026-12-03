# Passport of `nvidia/nemotron-3.5-lightning:free`

## How this passport was made

| Condition | Value |
|---|---|
| Model | `nvidia/nemotron-3.5-lightning:free`, provider openrouter |
| Points purchased | from 2026-11-03 to 2026-11-09 |
| Passport built | 2026-12-03 by IEC 0.2.6 |
| Points | 4,753: 4,753 answered |
| Tokens | 18,463,270 of the prompts, 52,555,322 of the answers |
| Cost | the tariff is not recorded |
| Trials | 15,128,220 of synchronization, 590,450 of replacements, 8,874,561 of background |
| Generation | temperature 0, top-p 1, seed 20260907, at most 65,536 tokens of an answer |
| Context window | 1,000,000 tokens |
| Tokenizer | nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 |
| Protocol | 0.2 |
| Vocabulary | `v1_nemotron`, sha256:f9c79f1c8cb8e26b… |
| Measurement | `pilot_nemotron3_5_lightning_v43` |
| License | the passport and the data: CC BY 4.0; the code: MIT |

The method is described in `docs/05-passport-model.md` of the repository.

## The main capacities

The instruction capacity is how many rules the model holds: at this number of rules the quality falls to one half. The fatigue capacity is how many words of the answer it holds: at this word the quality falls to one half.

|  | Instruction capacity, rules | Fatigue capacity, words |
|---|---|---|
| Synchronization: a word stands on its place | not determined | 10,462 ± 1,217 |
| Replacements: a rule word is replaced correctly | 10.0 ± 2.3 | 195 ± 60 |
| Background: no false replacements | not determined | not determined |

## The standard stress test

The point of 50%: the task at which the combined error of the last word reaches one half for the median request.

| Quantity | Value |
|---|---|
| Text length, words | 199 ± 14 |
| Number of rules | 4.0 ± 0.3 |
| Combined error of the last word, % | 50 |
| Combined error over the text for the median request, % | 35.5 ± 0.5 |

The errors at the point and the influence of the loads, by the kinds of errors. The errors of the background stand over the 100 errors; the influence is per 100 errors of the kind at the last word.

|  | Synchronization | Replacements | Background |
|---|---|---|---|
| Share of 100 errors at the point | 17.6 ± 2.8 | 82.4 ± 2.8 | 9.0 ± 1.8 |
| Errors over the text, % | 6.1 ± 0.9 | 31.4 ± 0.8 | 4.0 ± 0.7 |
| Influence of length | 33.0 ± 4.5 | 106.5 ± 12.5 | 7.9 ± 2.6 |
| Influence of density | 70.9 ± 5.3 | −15.4 ± 14.0 | 102.1 ± 3.7 |
| Influence of the number of rules | −4.0 ± 2.2 | 9.0 ± 4.3 | −10.0 ± 2.7 |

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
| Variance of the request shift, common to all requests | 6.19 ± 0.38 |
| Requests | 4,753 |
| Trials | 15,128,220 |
| Failures | 5,663,209 |
| Parameters | 128 |
| Removed bins | none |

### The laws of the length grid

**The law of the length slices.** A two-asymptote hyperbola, chosen by the smallest QAIC among 3 forms; $\chi^2 = 38.2$ over 77 cells.

$$\eta_v(\ell) = \frac{1}{2}\left[(\kappa\,\ell + \lambda) + \mu - \sqrt{(\kappa\,\ell + \lambda - \mu)^2 + \kappa^2\omega^2}\,\right]$$

- $\eta_v(\ell)$ — the logit of a success of a word on its place in the slice of a text length;
- $\ell = \log_2 s$ — the binary logarithm of the word number $s$ in the answer;
- $\mu$ — the own level of the slice, the plateau of its curve at $s \to 0$, in the table of the slices.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $\kappa$ | the slope of the falling asymptote | −1.83 ± 0.35 |
| $\lambda$ | the intercept of the falling asymptote at the zero of the abscissa | 22.31 ± 5.45 |
| $\omega$ | the width of the corner | 3.75 ± 0.59 |

**The law of the plateau.** A slanted hyperbola, chosen by the smallest QAIC among 3 forms; $\chi^2 = 8.9$ over 11 slices.

$$\mu(u) = \mu + \frac{\kappa}{2}\left[(u - x_*) + \sqrt{(u - x_*)^2 + \omega^2}\,\right]$$

- $\mu(u)$ — the plateau of the length slices;
- $u = \log_2(v/20)$ — the binary logarithm of the text length $v$ counted from 20 words.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $\mu$ | the level | 4.70 ± 0.85 |
| $\kappa$ | the slope of the falling asymptote | −11.32 ± 5.98 |
| $x_*$ | the abscissa of the corner | 9.51 ± 0.00 |
| $\omega$ | the width of the corner | 1.03 ± 0.55 |

On the bound of its range: $x_*$.

### The laws of the grid of the number of rules and the density

**The law of the slices of the number of rules.** A binary exponential, chosen by the smallest QAIC among 2 forms; $\chi^2 = 44.2$ over 51 cells.

$$\eta_m(x) = \mu - A\cdot 2^{\gamma x}$$

- $\eta_m(x)$ — the logit of the contribution of the number of rules and the density, relative to the reference cell;
- $x = \log_2(p/2^{-10})$ — the binary logarithm of the density $p = m/D$ counted from $2^{-10}$;
- $\mu$ — the own plateau of the slice of the number of rules, the level at the vanishing density, in the table of the slices.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $A$ | the amplitude of the change | 0.10 ± 0.06 |
| $\gamma$ | the exponent of the change per unit of the abscissa | 0.62 ± 0.09 |

**The law of the number of rules.** A line, chosen by the smallest QAIC among 3 forms; $\chi^2 = 1.3$ over 6 slices.

$$M(x) = a + b\,x$$

- $M(x)$ — the plateau of the slices of the number of rules;
- $x = \log_2 m$ — the binary logarithm of the number of rules $m$.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $a$ | the value of the law at the zero of the abscissa | 4.30 ± 0.80 |
| $b$ | the slope | 0.13 ± 0.07 |

### The level

$$\alpha = \delta_{VS} + \delta_M$$

- $\alpha$ — the level of the quantity, the logit at the zero point of the loads;
- $\delta_{VS}$ — the shift of the length grid: the law of the plateaus at the zero of its axis;
- $\delta_M$ — the shift of the grid of the number of rules and the density: the law of the plateaus of the slices at one rule.

| Term | Value ± half-width |
|---|---|
| $\alpha$ | 9.01 ± 0.73 |
| $\delta_{VS}$ | 4.70 ± 0.85 |
| $\delta_M$ | 4.30 ± 0.80 |

### The capacities

| Capacity | q | By the law | By the bins |
|---|---|---|---|
| instruction capacity, rules | 0.5 | none: the law gives no root | at least 32, reserve left 8.76 |
| fatigue capacity, words | 0.5 | 10,462 (9,313–11,752) | - |

The instruction capacity is the number of rules at which the law of the number of rules, the law of the plateaus of the slices of the grid of the number of rules and the density, brings the logit to zero, and next to it the walk along those plateaus; by the law it is none when that law does not fall over its slices within its 95% interval, and more than 10¹² when its root lies past 2⁴⁰ rules. The fatigue capacity is the word at which the full law of the length grid at one rule and the vanishing density reaches zero, on a text of the same length: by the curve of the law, as for $H$.

### The bins after the correction

#### The cells of the length grid

| Cell | Text from | Text to | Word from | Word to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|---|---|
| V1·S1 | 1 | 20 | 1 | 10 | 48 | 0.77 ± 1.26 | −1.11 |
| V1·S2 | 1 | 20 | 11 | 20 | 48 | −0.44 ± 0.95 | −1.31 |
| V2·S1 | 21 | 40 | 1 | 10 | 104 | 0.16 ± 0.82 | −1.14 |
| V2·S2 | 21 | 40 | 11 | 20 | 104 | −0.71 ± 0.77 | −1.35 |
| V2·S3 | 21 | 40 | 21 | 40 | 104 | −0.41 ± 0.78 | −1.50 |
| V3·S1 | 41 | 80 | 1 | 10 | 179 | −1.15 ± 0.70 | −1.19 |
| V3·S2 | 41 | 80 | 11 | 20 | 179 | −1.43 ± 0.63 | −1.39 |
| V3·S3 | 41 | 80 | 21 | 40 | 179 | −1.73 ± 0.57 | −1.54 |
| V3·S4 | 41 | 80 | 41 | 80 | 179 | −1.81 ± 0.57 | −1.75 |
| V4·S1 | 81 | 160 | 1 | 10 | 315 | −1.43 ± 0.65 | −1.23 |
| V4·S2 | 81 | 160 | 11 | 20 | 315 | −1.35 ± 0.61 | −1.43 |
| V4·S3 | 81 | 160 | 21 | 40 | 315 | −2.03 ± 0.55 | −1.59 |
| V4·S4 | 81 | 160 | 41 | 80 | 315 | −2.50 ± 0.55 | −1.80 |
| V4·S5 | 81 | 160 | 81 | 160 | 315 | −2.62 ± 0.55 | −2.07 |
| V5·S1 | 161 | 320 | 1 | 10 | 497 | −1.63 ± 0.62 | −1.30 |
| V5·S2 | 161 | 320 | 11 | 20 | 497 | −1.55 ± 0.60 | −1.50 |
| V5·S3 | 161 | 320 | 21 | 40 | 497 | −2.08 ± 0.57 | −1.65 |
| V5·S4 | 161 | 320 | 41 | 80 | 497 | −2.37 ± 0.57 | −1.86 |
| V5·S5 | 161 | 320 | 81 | 160 | 497 | −2.82 ± 0.56 | −2.15 |
| V5·S6 | 161 | 320 | 161 | 320 | 497 | −2.94 ± 0.58 | −2.52 |
| V6·S1 | 321 | 640 | 1 | 10 | 585 | −1.54 ± 0.68 | −1.39 |
| V6·S2 | 321 | 640 | 11 | 20 | 585 | −1.54 ± 0.67 | −1.59 |
| V6·S3 | 321 | 640 | 21 | 40 | 585 | −1.98 ± 0.62 | −1.74 |
| V6·S4 | 321 | 640 | 41 | 80 | 585 | −2.11 ± 0.61 | −1.95 |
| V6·S5 | 321 | 640 | 81 | 160 | 585 | −2.73 ± 0.60 | −2.23 |
| V6·S6 | 321 | 640 | 161 | 320 | 585 | −3.31 ± 0.61 | −2.62 |
| V6·S7 | 321 | 640 | 321 | 640 | 585 | −3.51 ± 0.62 | −3.13 |
| V7·S1 | 641 | 1,280 | 1 | 10 | 675 | −2.53 ± 0.87 | −1.54 |
| V7·S2 | 641 | 1,280 | 11 | 20 | 675 | −2.44 ± 0.89 | −1.73 |
| V7·S3 | 641 | 1,280 | 21 | 40 | 675 | −2.60 ± 0.83 | −1.88 |
| V7·S4 | 641 | 1,280 | 41 | 80 | 675 | −2.65 ± 0.81 | −2.08 |
| V7·S5 | 641 | 1,280 | 81 | 160 | 675 | −2.74 ± 0.78 | −2.35 |
| V7·S6 | 641 | 1,280 | 161 | 320 | 675 | −3.14 ± 0.72 | −2.73 |
| V7·S7 | 641 | 1,280 | 321 | 640 | 675 | −3.77 ± 0.65 | −3.28 |
| V7·S8 | 641 | 1,280 | 641 | 1,280 | 675 | −4.14 ± 0.78 | −3.95 |
| V8·S1 | 1,281 | 2,560 | 1 | 10 | 695 | −2.55 ± 0.97 | −1.77 |
| V8·S2 | 1,281 | 2,560 | 11 | 20 | 695 | −2.39 ± 0.99 | −1.96 |
| V8·S3 | 1,281 | 2,560 | 21 | 40 | 695 | −2.44 ± 0.98 | −2.10 |
| V8·S4 | 1,281 | 2,560 | 41 | 80 | 695 | −2.42 ± 0.98 | −2.29 |
| V8·S5 | 1,281 | 2,560 | 81 | 160 | 695 | −2.53 ± 0.96 | −2.55 |
| V8·S6 | 1,281 | 2,560 | 161 | 320 | 695 | −2.46 ± 0.83 | −2.92 |
| V8·S7 | 1,281 | 2,560 | 321 | 640 | 695 | −3.33 ± 0.76 | −3.44 |
| V8·S8 | 1,281 | 2,560 | 641 | 1,280 | 695 | −4.53 ± 0.71 | −4.16 |
| V8·S9 | 1,281 | 2,560 | 1,281 | 2,560 | 695 | −5.12 ± 0.71 | −5.02 |
| V9·S1 | 2,561 | 5,120 | 1 | 10 | 708 | −2.36 ± 1.04 | −2.21 |
| V9·S2 | 2,561 | 5,120 | 11 | 20 | 708 | −2.07 ± 1.11 | −2.39 |
| V9·S3 | 2,561 | 5,120 | 21 | 40 | 708 | −2.27 ± 1.06 | −2.52 |
| V9·S4 | 2,561 | 5,120 | 41 | 80 | 708 | −2.33 ± 1.02 | −2.70 |
| V9·S5 | 2,561 | 5,120 | 81 | 160 | 708 | −2.37 ± 1.00 | −2.94 |
| V9·S6 | 2,561 | 5,120 | 161 | 320 | 708 | −2.62 ± 0.95 | −3.28 |
| V9·S7 | 2,561 | 5,120 | 321 | 640 | 708 | −3.00 ± 0.89 | −3.75 |
| V9·S8 | 2,561 | 5,120 | 641 | 1,280 | 708 | −4.17 ± 0.82 | −4.42 |
| V9·S9 | 2,561 | 5,120 | 1,281 | 2,560 | 708 | −5.66 ± 0.75 | −5.31 |
| V9·S10 | 2,561 | 5,120 | 2,561 | 5,120 | 708 | −6.08 ± 0.74 | −6.37 |
| V10·S1 | 5,121 | 10,240 | 1 | 10 | 564 | −3.62 ± 1.34 | −3.27 |
| V10·S2 | 5,121 | 10,240 | 11 | 20 | 564 | −3.58 ± 1.36 | −3.42 |
| V10·S3 | 5,121 | 10,240 | 21 | 40 | 564 | −3.54 ± 1.37 | −3.53 |
| V10·S4 | 5,121 | 10,240 | 41 | 80 | 564 | −3.61 ± 1.35 | −3.69 |
| V10·S5 | 5,121 | 10,240 | 81 | 160 | 564 | −3.52 ± 1.38 | −3.89 |
| V10·S6 | 5,121 | 10,240 | 161 | 320 | 564 | −3.80 ± 1.27 | −4.16 |
| V10·S7 | 5,121 | 10,240 | 321 | 640 | 564 | −4.37 ± 1.10 | −4.55 |
| V10·S8 | 5,121 | 10,240 | 641 | 1,280 | 564 | −4.51 ± 0.92 | −5.09 |
| V10·S9 | 5,121 | 10,240 | 1,281 | 2,560 | 564 | −5.56 ± 0.80 | −5.84 |
| V10·S10 | 5,121 | 10,240 | 2,561 | 5,120 | 564 | −7.19 ± 0.77 | −6.84 |
| V10·S11 | 5,121 | 10,240 | 5,121 | 10,240 | 564 | −7.03 ± 0.77 | −8.02 |
| V11·S1 | 10,241 | 20,480 | 1 | 10 | 383 | −6.82 ± 0.88 | −6.31 |
| V11·S2 | 10,241 | 20,480 | 11 | 20 | 383 | −6.76 ± 0.89 | −6.42 |
| V11·S3 | 10,241 | 20,480 | 21 | 40 | 383 | −6.79 ± 0.88 | −6.50 |
| V11·S4 | 10,241 | 20,480 | 41 | 80 | 383 | −6.77 ± 0.89 | −6.59 |
| V11·S5 | 10,241 | 20,480 | 81 | 160 | 383 | −6.70 ± 0.89 | −6.72 |
| V11·S6 | 10,241 | 20,480 | 161 | 320 | 383 | −6.63 ± 0.90 | −6.88 |
| V11·S7 | 10,241 | 20,480 | 321 | 640 | 383 | −6.67 ± 0.91 | −7.10 |
| V11·S8 | 10,241 | 20,480 | 641 | 1,280 | 383 | −6.83 ± 0.90 | −7.40 |
| V11·S9 | 10,241 | 20,480 | 1,281 | 2,560 | 383 | −7.90 ± 0.89 | −7.83 |
| V11·S10 | 10,241 | 20,480 | 2,561 | 5,120 | 383 | −9.14 ± 0.89 | −8.42 |
| V11·S11 | 10,241 | 20,480 | 5,121 | 10,240 | 383 | −10.30 ± 0.88 | −9.24 |
| V11·S12 | 10,241 | 20,480 | 10,241 | 20,480 | 383 | −9.88 ± 0.87 | −10.77 |

#### The plateaus of the length slices

| Slice | Text, words from | Text, words to | Cells | Level ± half-width | Law | Note |
|---|---|---|---|---|---|---|
| 1 | 1 | 20 | 2 | 1.02 ± 0.87 | −0.32 |  |
| 2 | 21 | 40 | 3 | 0.75 ± 0.60 | −0.35 |  |
| 3 | 41 | 80 | 4 | −0.47 ± 0.44 | −0.40 |  |
| 4 | 81 | 160 | 5 | −0.88 ± 0.41 | −0.45 |  |
| 5 | 161 | 320 | 6 | −0.99 ± 0.43 | −0.52 |  |
| 6 | 321 | 640 | 7 | −0.98 ± 0.50 | −0.62 |  |
| 7 | 641 | 1,280 | 8 | −1.45 ± 0.74 | −0.77 |  |
| 8 | 1,281 | 2,560 | 9 | −1.22 ± 0.86 | −1.02 |  |
| 9 | 2,561 | 5,120 | 10 | −1.06 ± 0.95 | −1.49 |  |
| 10 | 5,121 | 10,240 | 11 | −2.36 ± 1.24 | −2.61 |  |
| 11 | 10,241 | 20,480 | 12 | −5.88 ± 0.91 | −5.84 |  |

#### The cells of the grid of the number of rules and the density

| Cell | Rules from | Rules to | Density from | Density to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|---|---|
| M1·P1 | 1 | 1 | 0.000977 | 0.00195 | 197 | −0.96 ± 0.85 | −0.11 |
| M1·P2 | 1 | 1 | 0.00195 | 0.00391 | 217 | −0.59 ± 0.56 | −0.18 |
| M1·P3 | 1 | 1 | 0.00391 | 0.00781 | 48 | 0.44 ± 0.93 | −0.29 |
| M1·P4 | 1 | 1 | 0.00781 | 0.0156 | 141 | 0.19 ± 0.76 | −0.41 |
| M1·P5 | 1 | 1 | 0.0156 | 0.0312 | 86 | −0.62 ± 0.69 | −0.65 |
| M1·P6 | 1 | 1 | 0.0312 | 0.0625 | 106 | −1.54 ± 0.67 | −0.97 |
| M1·P7 | 1 | 1 | 0.0625 | 0.125 | 117 | −1.67 ± 0.79 | −1.48 |
| M1·P8 | 1 | 1 | 0.125 | 0.25 | 89 | −3.22 ± 0.64 | −2.24 |
| M1·P9 | 1 | 1 | 0.25 | 0.5 | 83 | −4.30 ± 0.80, reference | −3.36 |
| M2·P2 | 2 | 2 | 0.00195 | 0.00391 | 50 | −1.04 ± 0.86 | −0.06 |
| M2·P3 | 2 | 2 | 0.00391 | 0.00781 | 39 | 0.69 ± 0.95 | −0.16 |
| M2·P4 | 2 | 2 | 0.00781 | 0.0156 | 133 | 1.18 ± 0.84 | −0.29 |
| M2·P5 | 2 | 2 | 0.0156 | 0.0312 | 57 | 0.06 ± 0.84 | −0.53 |
| M2·P6 | 2 | 2 | 0.0312 | 0.0625 | 85 | −0.66 ± 0.74 | −0.84 |
| M2·P7 | 2 | 2 | 0.0625 | 0.125 | 63 | −0.93 ± 0.63 | −1.35 |
| M2·P8 | 2 | 2 | 0.125 | 0.25 | 83 | −2.24 ± 0.63 | −2.12 |
| M2·P9 | 2 | 2 | 0.25 | 0.5 | 77 | −2.98 ± 0.68 | −3.24 |
| M2·P10 | 2 | 2 | 0.5 | 1 | 104 | −5.30 ± 0.63 | −4.87 |
| M3·P2 | 3 | 4 | 0.00195 | 0.00391 | 112 | −0.44 ± 0.55 | 0.04 |
| M3·P3 | 3 | 4 | 0.00391 | 0.00781 | 131 | 0.21 ± 0.73 | −0.06 |
| M3·P4 | 3 | 4 | 0.00781 | 0.0156 | 40 | −1.50 ± 1.20 | −0.19 |
| M3·P5 | 3 | 4 | 0.0156 | 0.0312 | 75 | −0.35 ± 0.71 | −0.43 |
| M3·P6 | 3 | 4 | 0.0312 | 0.0625 | 78 | 0.03 ± 0.80 | −0.75 |
| M3·P7 | 3 | 4 | 0.0625 | 0.125 | 55 | −1.31 ± 0.92 | −1.25 |
| M3·P8 | 3 | 4 | 0.125 | 0.25 | 101 | −2.33 ± 0.60 | −2.02 |
| M3·P9 | 3 | 4 | 0.25 | 0.5 | 55 | −3.27 ± 0.71 | −3.14 |
| M3·P10 | 3 | 4 | 0.5 | 1 | 95 | −5.22 ± 0.59 | −4.77 |
| M3·P11 | 3 | 4 | 1 | 1 | 74 | −5.68 ± 0.64 | −6.68 |
| M4·P3 | 5 | 8 | 0.00391 | 0.00781 | 56 | −0.58 ± 0.53 | 0.05 |
| M4·P4 | 5 | 8 | 0.00781 | 0.0156 | 121 | 0.14 ± 0.66 | −0.07 |
| M4·P5 | 5 | 8 | 0.0156 | 0.0312 | 60 | 0.32 ± 0.63 | −0.31 |
| M4·P6 | 5 | 8 | 0.0312 | 0.0625 | 70 | −0.33 ± 0.75 | −0.63 |
| M4·P7 | 5 | 8 | 0.0625 | 0.125 | 104 | −0.48 ± 0.56 | −1.14 |
| M4·P8 | 5 | 8 | 0.125 | 0.25 | 141 | −1.98 ± 0.55 | −1.90 |
| M4·P9 | 5 | 8 | 0.25 | 0.5 | 126 | −2.57 ± 0.57 | −3.02 |
| M4·P10 | 5 | 8 | 0.5 | 1 | 97 | −4.47 ± 0.59 | −4.66 |
| M4·P11 | 5 | 8 | 1 | 1 | 47 | −6.02 ± 0.61 | −6.57 |
| M5·P4 | 9 | 16 | 0.00781 | 0.0156 | 38 | −0.67 ± 0.78 | 0.05 |
| M5·P5 | 9 | 16 | 0.0156 | 0.0312 | 26 | 0.49 ± 1.12 | −0.19 |
| M5·P6 | 9 | 16 | 0.0312 | 0.0625 | 81 | −0.52 ± 0.67 | −0.51 |
| M5·P7 | 9 | 16 | 0.0625 | 0.125 | 112 | −1.12 ± 0.62 | −1.01 |
| M5·P8 | 9 | 16 | 0.125 | 0.25 | 76 | −1.41 ± 0.60 | −1.78 |
| M5·P9 | 9 | 16 | 0.25 | 0.5 | 167 | −2.89 ± 0.51 | −2.90 |
| M5·P10 | 9 | 16 | 0.5 | 1 | 166 | −4.37 ± 0.56 | −4.53 |
| M5·P11 | 9 | 16 | 1 | 1 | 35 | −6.43 ± 0.69 | −6.44 |
| M6·P5 | 17 | 32 | 0.0156 | 0.0312 | 10 | 0.16 ± 1.45 | −0.07 |
| M6·P6 | 17 | 32 | 0.0312 | 0.0625 | 41 | −1.63 ± 0.76 | −0.39 |
| M6·P7 | 17 | 32 | 0.0625 | 0.125 | 66 | −0.78 ± 0.68 | −0.90 |
| M6·P8 | 17 | 32 | 0.125 | 0.25 | 91 | −1.36 ± 0.59 | −1.66 |
| M6·P9 | 17 | 32 | 0.25 | 0.5 | 235 | −2.73 ± 0.53 | −2.78 |
| M6·P10 | 17 | 32 | 0.5 | 1 | 106 | −4.75 ± 0.71 | −4.42 |
| M6·P11 | 17 | 32 | 1 | 1 | 90 | −7.26 ± 0.69 | −6.33 |

#### The plateaus of the slices of the number of rules

| Slice | Rules from | Rules to | Cells | Level ± half-width | Law | Note |
|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 8 | −0.25 ± 0.15 | 0.00 |  |
| 2 | 2 | 2 | 9 | 0.34 ± 0.21 | 0.13 |  |
| 3 | 3 | 4 | 10 | 0.21 ± 0.23 | 0.22 |  |
| 4 | 5 | 8 | 9 | 0.60 ± 0.25 | 0.34 |  |
| 5 | 9 | 16 | 8 | 0.51 ± 0.30 | 0.46 |  |
| 6 | 17 | 32 | 7 | 0.31 ± 0.37 | 0.58 |  |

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
| Variance of the request shift, common to all requests | 1.38 ± 0.13 |
| Requests | 4,680 |
| Trials | 590,450 |
| Failures | 448,842 |
| Parameters | 97 |
| Removed bins | none |

The variance by the load turned bins against the median request of the data, so the quantity keeps one variance: the variance by the load turns bins against the median request: p_bin_5: passport +0.22, median request -1.22 ± 1.03.

### The laws

**The law of the length slices.** A slanted hyperbola, chosen by the smallest QAIC among 3 forms; $\chi^2 = 106.8$ over 77 cells.

$$\eta_v(\ell) = \mu + \frac{\kappa}{2}\left[(\ell - x_*) + \sqrt{(\ell - x_*)^2 + \omega^2}\,\right]$$

- $\eta_v(\ell)$ — the logit of a success of a rule word on its place in the slice of a text length;
- $\ell = \log_2 s$ — the binary logarithm of the word number $s$ in the answer;
- $\mu$ — the own level of the slice, the plateau of its curve at $s \to 0$, in the table of the slices.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $\kappa$ | the slope of the falling asymptote | −1.17 ± 0.20 |
| $x_*$ | the abscissa of the corner | 7.45 ± 0.88 |
| $\omega$ | the width of the corner | 4.26 ± 0.78 |

**The law of the levels of the slices.** A line, chosen by the smallest QAIC among 3 forms; $\chi^2 = 6.6$ over 11 slices.

$$\mu(u) = a + b\,u$$

- $\mu(u)$ — the level of the slices;
- $u = \log_2(v/20)$ — the binary logarithm of the text length $v$ counted from 20 words.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $a$ | the value of the law at the zero of the abscissa | 6.03 ± 0.47 |
| $b$ | the slope | −0.33 ± 0.04 |

**The law of the density.** A two-slope hyperbola, chosen by the smallest QAIC among 4 forms; $\chi^2 = 4.7$ over 10 bins.

$$P(x) = \mu + \beta\,(x - x_*) + \frac{\kappa}{2}\left[(x - x_*) + \sqrt{(x - x_*)^2 + \omega^2}\,\right]$$

- $P(x)$ — the contribution of the density to the logit of a success;
- $x = \log_2(p/2^{-10})$ — the binary logarithm of the density $p = m/D$ counted from $2^{-10}$.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $\mu$ | the level at the crossing of the asymptotes | 0.94 ± 0.40 |
| $\kappa$ | the change of the slope at the corner | −0.86 ± 0.19 |
| $x_*$ | the abscissa of the corner | 6.54 ± 0.35 |
| $\omega$ | the width of the corner | 0.68 ± 0.98 |
| $\beta$ | the slope of the left asymptote | 0.30 ± 0.10 |

**The law of the number of rules.** A line, chosen by the smallest QAIC among 3 forms; $\chi^2 = 4.4$ over 5 bins.

$$M(x) = a + b\,x$$

- $M(x)$ — the contribution of the number of rules to the logit of a success;
- $x = \log_2 m$ — the binary logarithm of the number of rules $m$.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $a$ | the value of the law at the zero of the abscissa | −1.28 ± 0.25 |
| $b$ | the slope | −0.07 ± 0.05 |

**The law of the rule number.** A binary exponential, chosen by the smallest QAIC among 3 forms; $\chi^2 = 0.2$ over 5 bins.

$$R(x) = \mu - A\cdot 2^{\gamma x}$$

- $R(x)$ — the contribution of the rule number to the logit of a success;
- $x = \log_2 r$ — the binary logarithm of the number $r$ of the rule in the list.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $\mu$ | the level | 0.48 ± 1.22 |
| $A$ | the amplitude of the change | 0.56 ± 1.05 |
| $\gamma$ | the exponent of the change per unit of the abscissa | 0.32 ± 0.35 |

### The level

$$\alpha = \mu_0 + \mu_P + \lambda_M + \lambda_R$$

- $\alpha$ — the level of the quantity, the logit at the zero point of the loads;
- $\mu_0$ — the law of the levels of the slices at 20 words;
- $\mu_P$ — the law of the density at $p = 2^{-10}$;
- $\lambda_M$ — the law of the number of rules at one rule;
- $\lambda_R$ — the law of the rule number at the first rule of the list.

| Term | Value ± half-width |
|---|---|
| $\alpha$ | 3.66 ± 0.61 |
| $\mu_0$ | 6.03 ± 0.47 |
| $\mu_P$ | −1.01 ± 0.39 |
| $\lambda_M$ | −1.28 ± 0.25 |
| $\lambda_R$ | −0.08 ± 0.22 |

### The capacities

| Capacity | q | By the law | By the bins |
|---|---|---|---|
| instruction capacity, rules | 0.5 | 10.0 (7.9–12.6) | 7.1 |
| fatigue capacity, words | 0.5 | 195 (143–264) | - |

The instruction capacity is the number of rules at which the price of the list of rules, the number of rules and the rule numbers together, spends the level. The fatigue capacity is the word at which the full law of the length grid spends it, on a text of the same length.

### The bins after the correction

#### The cells of the length grid

| Cell | Text from | Text to | Word from | Word to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|---|---|
| V1·S1 | 1 | 20 | 1 | 10 | 47 | 0.80 ± 1.10 | −0.46 |
| V1·S2 | 1 | 20 | 11 | 20 | 46 | −1.42 ± 0.80 | −0.76 |
| V2·S1 | 21 | 40 | 1 | 10 | 92 | −0.65 ± 0.49 | −1.22 |
| V2·S2 | 21 | 40 | 11 | 20 | 96 | −1.90 ± 0.55 | −1.52 |
| V2·S3 | 21 | 40 | 21 | 40 | 102 | −1.94 ± 0.50 | −1.76 |
| V3·S1 | 41 | 80 | 1 | 10 | 158 | −0.96 ± 0.44 | −1.44 |
| V3·S2 | 41 | 80 | 11 | 20 | 159 | −2.09 ± 0.45 | −1.73 |
| V3·S3 | 41 | 80 | 21 | 40 | 170 | −1.98 ± 0.45 | −1.97 |
| V3·S4 | 41 | 80 | 41 | 80 | 171 | −2.36 ± 0.44 | −2.28 |
| V4·S1 | 81 | 160 | 1 | 10 | 270 | −1.58 ± 0.42 | −1.94 |
| V4·S2 | 81 | 160 | 11 | 20 | 262 | −2.50 ± 0.44 | −2.24 |
| V4·S3 | 81 | 160 | 21 | 40 | 283 | −2.53 ± 0.43 | −2.48 |
| V4·S4 | 81 | 160 | 41 | 80 | 296 | −2.90 ± 0.43 | −2.80 |
| V4·S5 | 81 | 160 | 81 | 160 | 290 | −3.14 ± 0.43 | −3.21 |
| V5·S1 | 161 | 320 | 1 | 10 | 394 | −2.16 ± 0.43 | −2.32 |
| V5·S2 | 161 | 320 | 11 | 20 | 408 | −2.72 ± 0.44 | −2.62 |
| V5·S3 | 161 | 320 | 21 | 40 | 452 | −2.90 ± 0.44 | −2.85 |
| V5·S4 | 161 | 320 | 41 | 80 | 470 | −3.34 ± 0.44 | −3.18 |
| V5·S5 | 161 | 320 | 81 | 160 | 477 | −3.63 ± 0.43 | −3.62 |
| V5·S6 | 161 | 320 | 161 | 320 | 471 | −3.97 ± 0.43 | −4.14 |
| V6·S1 | 321 | 640 | 1 | 10 | 386 | −2.48 ± 0.44 | −2.46 |
| V6·S2 | 321 | 640 | 11 | 20 | 398 | −2.96 ± 0.46 | −2.75 |
| V6·S3 | 321 | 640 | 21 | 40 | 479 | −3.08 ± 0.46 | −2.99 |
| V6·S4 | 321 | 640 | 41 | 80 | 513 | −3.48 ± 0.45 | −3.32 |
| V6·S5 | 321 | 640 | 81 | 160 | 538 | −3.79 ± 0.45 | −3.76 |
| V6·S6 | 321 | 640 | 161 | 320 | 540 | −4.24 ± 0.45 | −4.34 |
| V6·S7 | 321 | 640 | 321 | 640 | 535 | −4.56 ± 0.45 | −4.96 |
| V7·S1 | 641 | 1,280 | 1 | 10 | 336 | −3.05 ± 0.47 | −2.78 |
| V7·S2 | 641 | 1,280 | 11 | 20 | 341 | −3.26 ± 0.49 | −3.09 |
| V7·S3 | 641 | 1,280 | 21 | 40 | 415 | −3.40 ± 0.47 | −3.33 |
| V7·S4 | 641 | 1,280 | 41 | 80 | 523 | −3.81 ± 0.47 | −3.65 |
| V7·S5 | 641 | 1,280 | 81 | 160 | 577 | −4.24 ± 0.47 | −4.10 |
| V7·S6 | 641 | 1,280 | 161 | 320 | 617 | −4.67 ± 0.46 | −4.67 |
| V7·S7 | 641 | 1,280 | 321 | 640 | 647 | −5.15 ± 0.46 | −5.38 |
| V7·S8 | 641 | 1,280 | 641 | 1,280 | 638 | −5.53 ± 0.46 | −6.09 |
| V8·S1 | 1,281 | 2,560 | 1 | 10 | 311 | −3.27 ± 0.50 | −2.83 |
| V8·S2 | 1,281 | 2,560 | 11 | 20 | 335 | −3.30 ± 0.52 | −3.13 |
| V8·S3 | 1,281 | 2,560 | 21 | 40 | 408 | −3.33 ± 0.50 | −3.37 |
| V8·S4 | 1,281 | 2,560 | 41 | 80 | 482 | −3.75 ± 0.50 | −3.70 |
| V8·S5 | 1,281 | 2,560 | 81 | 160 | 559 | −4.26 ± 0.49 | −4.14 |
| V8·S6 | 1,281 | 2,560 | 161 | 320 | 629 | −4.77 ± 0.49 | −4.71 |
| V8·S7 | 1,281 | 2,560 | 321 | 640 | 648 | −5.42 ± 0.49 | −5.42 |
| V8·S8 | 1,281 | 2,560 | 641 | 1,280 | 641 | −6.05 ± 0.49 | −6.24 |
| V8·S9 | 1,281 | 2,560 | 1,281 | 2,560 | 608 | −6.44 ± 0.49 | −7.02 |
| V9·S1 | 2,561 | 5,120 | 1 | 10 | 224 | −3.37 ± 0.53 | −3.01 |
| V9·S2 | 2,561 | 5,120 | 11 | 20 | 213 | −3.53 ± 0.55 | −3.30 |
| V9·S3 | 2,561 | 5,120 | 21 | 40 | 293 | −3.28 ± 0.56 | −3.53 |
| V9·S4 | 2,561 | 5,120 | 41 | 80 | 367 | −3.79 ± 0.51 | −3.86 |
| V9·S5 | 2,561 | 5,120 | 81 | 160 | 438 | −4.38 ± 0.50 | −4.31 |
| V9·S6 | 2,561 | 5,120 | 161 | 320 | 486 | −4.94 ± 0.50 | −4.88 |
| V9·S7 | 2,561 | 5,120 | 321 | 640 | 567 | −5.71 ± 0.49 | −5.58 |
| V9·S8 | 2,561 | 5,120 | 641 | 1,280 | 600 | −6.60 ± 0.49 | −6.40 |
| V9·S9 | 2,561 | 5,120 | 1,281 | 2,560 | 630 | −7.23 ± 0.50 | −7.32 |
| V9·S10 | 2,561 | 5,120 | 2,561 | 5,120 | 555 | −7.54 ± 0.51 | −8.14 |
| V10·S1 | 5,121 | 10,240 | 1 | 10 | 207 | −3.94 ± 0.56 | −3.61 |
| V10·S2 | 5,121 | 10,240 | 11 | 20 | 201 | −3.61 ± 0.62 | −3.88 |
| V10·S3 | 5,121 | 10,240 | 21 | 40 | 257 | −3.66 ± 0.58 | −4.13 |
| V10·S4 | 5,121 | 10,240 | 41 | 80 | 314 | −4.35 ± 0.54 | −4.45 |
| V10·S5 | 5,121 | 10,240 | 81 | 160 | 372 | −4.73 ± 0.53 | −4.90 |
| V10·S6 | 5,121 | 10,240 | 161 | 320 | 401 | −5.45 ± 0.53 | −5.47 |
| V10·S7 | 5,121 | 10,240 | 321 | 640 | 445 | −6.45 ± 0.52 | −6.17 |
| V10·S8 | 5,121 | 10,240 | 641 | 1,280 | 474 | −7.48 ± 0.52 | −7.00 |
| V10·S9 | 5,121 | 10,240 | 1,281 | 2,560 | 469 | −8.35 ± 0.54 | −7.90 |
| V10·S10 | 5,121 | 10,240 | 2,561 | 5,120 | 459 | −8.75 ± 0.55 | −8.88 |
| V10·S11 | 5,121 | 10,240 | 5,121 | 10,240 | 440 | −9.24 ± 0.59 | −9.71 |
| V11·S1 | 10,241 | 20,480 | 1 | 10 | 19 | −2.59 ± 1.52 | −4.30 |
| V11·S2 | 10,241 | 20,480 | 11 | 20 | 17 | −1.64 ± 1.90 | −4.57 |
| V11·S3 | 10,241 | 20,480 | 21 | 40 | 43 | −2.39 ± 1.10 | −4.82 |
| V11·S4 | 10,241 | 20,480 | 41 | 80 | 59 | −3.66 ± 0.93 | −5.14 |
| V11·S5 | 10,241 | 20,480 | 81 | 160 | 85 | −5.36 ± 0.79 | −5.58 |
| V11·S6 | 10,241 | 20,480 | 161 | 320 | 151 | −6.09 ± 0.72 | −6.16 |
| V11·S7 | 10,241 | 20,480 | 321 | 640 | 230 | −7.43 ± 0.69 | −6.89 |
| V11·S8 | 10,241 | 20,480 | 641 | 1,280 | 258 | −8.56 ± 0.76 | −7.69 |
| V11·S9 | 10,241 | 20,480 | 1,281 | 2,560 | 286 | −9.66 ± 0.82 | −8.60 |
| V11·S10 | 10,241 | 20,480 | 2,561 | 5,120 | 286 | −10.50 ± 0.93 | −9.57 |
| V11·S11 | 10,241 | 20,480 | 5,121 | 10,240 | 274 | −10.84 ± 1.02 | −10.62 |
| V11·S12 | 10,241 | 20,480 | 10,241 | 20,480 | 270 | −12.19 ± 1.27 | −11.50 |

#### The levels of the length slices

| Slice | Text, words from | Text, words to | Cells | Level ± half-width | Law | Note |
|---|---|---|---|---|---|---|
| 1 | 1 | 20 | 2 | 0.41 ± 0.78 | 0.00 |  |
| 2 | 21 | 40 | 3 | −0.34 ± 0.54 | −0.33 |  |
| 3 | 41 | 80 | 4 | −0.56 ± 0.48 | −0.62 |  |
| 4 | 81 | 160 | 5 | −1.06 ± 0.45 | −0.92 |  |
| 5 | 161 | 320 | 6 | −1.44 ± 0.44 | −1.22 |  |
| 6 | 321 | 640 | 7 | −1.58 ± 0.43 | −1.53 |  |
| 7 | 641 | 1,280 | 8 | −1.91 ± 0.44 | −1.84 |  |
| 8 | 1,281 | 2,560 | 9 | −1.95 ± 0.45 | −2.15 |  |
| 9 | 2,561 | 5,120 | 10 | −2.12 ± 0.47 | −2.45 |  |
| 10 | 5,121 | 10,240 | 11 | −2.71 ± 0.51 | −2.75 |  |
| 11 | 10,241 | 20,480 | 12 | −3.41 ± 0.57 | −3.07 |  |

#### The density

| Bin | Density from | Density to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 0.000977 | 0.00195 | 181 | 0.15 ± 0.31 | 0.16 |
| 2 | 0.00195 | 0.00391 | 351 | 0.47 ± 0.26 | 0.48 |
| 3 | 0.00391 | 0.00781 | 269 | 0.86 ± 0.40 | 0.77 |
| 4 | 0.00781 | 0.0156 | 467 | 1.01 ± 0.37 | 1.02 |
| 5 | 0.0156 | 0.0312 | 312 | 1.24 ± 0.41 | 1.33 |
| 6 | 0.0312 | 0.0625 | 460 | 1.63 ± 0.41 | 1.56 |
| 7 | 0.0625 | 0.125 | 515 | 1.63 ± 0.37 | 1.67 |
| 8 | 0.125 | 0.25 | 581 | 1.38 ± 0.38 | 1.35 |
| 9 | 0.25 | 0.5 | 737 | 1.01 ± 0.39, reference | 0.86 |
| 10 | 0.5 | 1 | 564 | 0.32 ± 0.42 | 0.38 |
| 11 | 1 | 1 | 243 | 0.09 ± 0.44 | −0.01 |

#### The number of rules

| Bin | Rules from | Rules to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 1 | 1 | 1,042 | 1.28 ± 0.25, reference | 0.00 |
| 2 | 2 | 2 | 687 | 0.14 ± 0.11 | −0.07 |
| 3 | 3 | 4 | 808 | −0.23 ± 0.16 | −0.13 |
| 4 | 5 | 8 | 816 | −0.30 ± 0.19 | −0.19 |
| 5 | 9 | 16 | 697 | −0.31 ± 0.21 | −0.26 |
| 6 | 17 | 32 | 630 | −0.20 ± 0.25 | −0.32 |

#### The rule number

| Bin | Rule number from | Rule number to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 1 | 1 | 4,615 | 0.08 ± 0.22, reference | 0.00 |
| 2 | 2 | 2 | 3,569 | −0.13 ± 0.11 | −0.14 |
| 3 | 3 | 4 | 2,919 | −0.28 ± 0.16 | −0.27 |
| 4 | 5 | 8 | 2,131 | −0.46 ± 0.20 | −0.45 |
| 5 | 9 | 16 | 1,326 | −0.68 ± 0.20 | −0.68 |
| 6 | 17 | 32 | 629 | −0.97 ± 0.18 | −0.96 |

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
| Variance of the request shift, mean over the requests | 2.92 ± 0.29 |
| Requests | 4,470 |
| Trials | 8,874,561 |
| Failures | 29,368 |
| Parameters | 34 |
| Removed bins | none |

### The variance of the request shift

The variance of the shift depends on the load:

$$\ln\sigma_j = z_j\cdot\gamma$$

- $\sigma_j$ — the standard deviation of the shift of the request $j$;
- $z_j$ — the row of the groups of the load of the request: its text length, density and number of rules;
- $\gamma$ — the parameters of the groups.

It has 23 parameters more than one variance, and $2\,\Delta\ln L$ = 223.4. The variance of the table above is the mean over the requests. A group is taken with the other two axes averaged over the requests.

| Axis | Group | From | To | Share of the requests | $\sigma^2$ |
|---|---|---|---|---|---|
| text length, words | 1 | 1 | 40 | 0.02 | 1.50 ± 1.12 |
| text length, words | 2 | 41 | 80 | 0.03 | 1.31 ± 0.59 |
| text length, words | 3 | 81 | 160 | 0.06 | 1.56 ± 0.57 |
| text length, words | 4 | 161 | 320 | 0.10 | 1.48 ± 0.41 |
| text length, words | 5 | 321 | 640 | 0.12 | 1.49 ± 0.31 |
| text length, words | 6 | 641 | 1,280 | 0.15 | 2.35 ± 0.59 |
| text length, words | 7 | 1,281 | 2,560 | 0.16 | 2.77 ± 0.54 |
| text length, words | 8 | 2,561 | 5,120 | 0.16 | 3.91 ± 0.74 |
| text length, words | 9 | 5,121 | 10,240 | 0.12 | 4.94 ± 1.25 |
| text length, words | 10 | 10,241 | 20,480 | 0.08 | 3.63 ± 2.28 |
| density | 1 | 0.000977 | 0.00195 | 0.04 | 0.28 ± 0.19 |
| density | 2 | 0.00195 | 0.00391 | 0.08 | 1.07 ± 0.42 |
| density | 3 | 0.00391 | 0.00781 | 0.06 | 2.04 ± 0.86 |
| density | 4 | 0.00781 | 0.0156 | 0.11 | 2.78 ± 1.17 |
| density | 5 | 0.0156 | 0.0312 | 0.07 | 2.47 ± 0.71 |
| density | 6 | 0.0312 | 0.0625 | 0.10 | 2.78 ± 0.60 |
| density | 7 | 0.0625 | 0.125 | 0.12 | 2.75 ± 0.56 |
| density | 8 | 0.125 | 0.25 | 0.13 | 3.15 ± 0.54 |
| density | 9 | 0.25 | 0.5 | 0.16 | 3.70 ± 0.70 |
| density | 10 | 0.5 | 1 | 0.12 | 4.37 ± 1.28 |
| number of rules | 1 | 1 | 1 | 0.24 | 5.62 ± 0.99 |
| number of rules | 2 | 2 | 2 | 0.15 | 2.88 ± 0.54 |
| number of rules | 3 | 3 | 4 | 0.17 | 3.33 ± 0.76 |
| number of rules | 4 | 5 | 8 | 0.17 | 1.85 ± 0.34 |
| number of rules | 5 | 9 | 16 | 0.15 | 1.40 ± 0.34 |
| number of rules | 6 | 17 | 32 | 0.12 | 1.05 ± 0.30 |

The approximations through the groups, by the residuals in $\ln\sigma^2$, serve the eye.

| Axis | Approximation | Parameters | $\chi^2$ |
|---|---|---|---|
| text length, words | $c + \frac{A}{v}$ | $c$ = 2.48, $A$ = 5.0·10⁻¹⁶ | 105.7 over 10 groups |
| density | $a + b\,\log_2 p$ | $a$ = 4.58, $b$ = 0.42 | 13.6 over 10 groups |
| number of rules | $c + \frac{A}{1 + m/m_0}$ | $c$ = 0.82, $A$ = 11.16, $m_0$ = 0.66 | 10.5 over 6 groups |

### The laws

The laws run through the bins without the poorly determined ones; a bin weighs $1/(\sigma_i^2 + \tau^2)$, its own variance and the scatter of the bins around the law, and the errors are carried by the full covariance of the bins.

**The law of the length.** A binary exponential, chosen by the smallest QAIC among 3 forms; $\chi^2 = 11.0$ over 10 bins.

$$V(u) = \mu - A\cdot 2^{\gamma u}$$

- $V(u)$ — the contribution of the text length to the logit of no misfire;
- $u = \log_2(v/20)$ — the binary logarithm of the text length $v$ counted from 20 words.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $\mu$ | the level | 3.22 ± 0.33 |
| $A$ | the amplitude of the change | −0.00070 ± 0.0017 |
| $\gamma$ | the exponent of the change per unit of the abscissa | 1.26 ± 0.37 |

**The law of the share of the answer.** A line, chosen by the smallest QAIC among 2 forms; $\chi^2 = 10.4$ over 9 bins.

$$Q(q) = a + b\,q$$

- $Q(q)$ — the contribution of the share of the answer to the logit of no misfire;
- $q = s/v$ — the share of the answer already written.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $a$ | the value of the law at the zero of the abscissa | 0.54 ± 0.12 |
| $b$ | the slope | −0.45 ± 0.16 |

A fall of 0.45 over the whole answer.

**The law of the density.** A logarithm plus a line, chosen by the smallest QAIC among 4 forms; $\chi^2 = 5.9$ over 9 bins.

$$P(x) = a + b\,x + c\,p$$

- $P(x)$ — the contribution of the density to the logit of no misfire;
- $x = \log_2(p/2^{-10})$ — the binary logarithm of the density $p = m/D$ counted from $2^{-10}$, and $p$ the density itself.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $a$ | the value of the law at the zero of the abscissa | 4.51 ± 0.51 |
| $b$ | the coefficient of the logarithm of the load | −0.45 ± 0.08 |
| $c$ | the coefficient of the load | −3.12 ± 0.72 |

**The law of the number of rules.** A line, chosen by the smallest QAIC among 3 forms; $\chi^2 = 2.7$ over 5 bins.

$$M(x) = a + b\,x$$

- $M(x)$ — the contribution of the number of rules to the logit of no misfire;
- $x = \log_2 m$ — the binary logarithm of the number of rules $m$.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $a$ | the value of the law at the zero of the abscissa | 0.19 ± 0.32 |
| $b$ | the slope | 0.28 ± 0.07 |

### The level

$$\alpha_F = V(20) + Q(0) + \delta_P + M(1)$$

- $\alpha_F$ — the level of the quantity, the logit at the zero point of the loads;
- $V(20)$ — the law of the length at 20 words;
- $Q(0)$ — the law of the share of the answer at its start;
- $\delta_P$ — the maximum of the law of the density;
- $M(1)$ — the law of the number of rules at one rule.

| Term | Value ± half-width |
|---|---|
| $\alpha_F$ | 8.46 ± 0.49 |
| $V(20)$ | 3.22 ± 0.33 |
| $Q(0)$ | 0.54 ± 0.12 |
| $\delta_P$ | 4.51 ± 0.51 |
| $M(1)$ | 0.19 ± 0.32 |

The maximum of the law of the density stands at the density 0.0010. The edge of the measured area: 32 rules and 20,480 words.

### The capacities

| Capacity | q | By the law | By the bins |
|---|---|---|---|
| instruction capacity, rules | 0.5 | none: the law gives no root | at least 32, reserve left 8.26 |
| fatigue capacity, words | 0.5 | none: the law gives no root | - |

The instruction capacity is the number of rules at the zero point. The fatigue capacity is the number of the last word of a text of the same length at the zero point.

### The bins after the correction

#### The text length

| Bin | Text, words from | Text, words to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 1 | 20 | 29 | 1.72 ± 1.35, outside the law | 0.00 |
| 2 | 21 | 40 | 72 | 0.87 ± 0.93 | 0.00 |
| 3 | 41 | 80 | 128 | 0.50 ± 0.41 | 0.00 |
| 4 | 81 | 160 | 264 | 0.20 ± 0.30 | 0.01 |
| 5 | 161 | 320 | 445 | −0.17 ± 0.18 | 0.02 |
| 6 | 321 | 640 | 536 | 0.01 ± 0.18 | 0.04 |
| 7 | 641 | 1,280 | 671 | −0.16 ± 0.21 | 0.10 |
| 8 | 1,281 | 2,560 | 693 | 0.21 ± 0.25 | 0.24 |
| 9 | 2,561 | 5,120 | 707 | 0.42 ± 0.31 | 0.56 |
| 10 | 5,121 | 10,240 | 555 | 1.57 ± 0.39 | 1.27 |
| 11 | 10,241 | 20,480 | 370 | 2.62 ± 0.51 | 2.77 |

#### The share of the answer

| Bin | Share from | Share to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 0 | 0.1 | 4,254 | −0.26 ± 0.08 | −0.02 |
| 2 | 0.1 | 0.2 | 4,225 | 0.08 ± 0.07 | −0.07 |
| 3 | 0.2 | 0.3 | 4,113 | −0.03 ± 0.08 | −0.11 |
| 4 | 0.3 | 0.4 | 3,936 | −0.10 ± 0.08 | −0.16 |
| 5 | 0.4 | 0.5 | 3,786 | −0.23 ± 0.10 | −0.20 |
| 6 | 0.5 | 0.6 | 3,689 | −0.29 ± 0.13 | −0.24 |
| 7 | 0.6 | 0.7 | 3,644 | −0.25 ± 0.11 | −0.29 |
| 8 | 0.7 | 0.8 | 3,636 | −0.31 ± 0.12 | −0.33 |
| 9 | 0.8 | 0.9 | 3,736 | −0.45 ± 0.14 | −0.38 |
| 10 | 0.9 | 1 | 3,988 | −0.54 ± 0.12, reference | −0.42 |

#### The density

| Bin | Density from | Density to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 0.000977 | 0.00195 | 190 | −0.44 ± 0.28 | −0.21 |
| 2 | 0.00195 | 0.00391 | 368 | −0.35 ± 0.30 | −0.71 |
| 3 | 0.00391 | 0.00781 | 274 | −1.11 ± 0.39 | −1.17 |
| 4 | 0.00781 | 0.0156 | 473 | −1.48 ± 0.39 | −1.56 |
| 5 | 0.0156 | 0.0312 | 314 | −2.24 ± 0.42 | −2.09 |
| 6 | 0.0312 | 0.0625 | 461 | −2.82 ± 0.45 | −2.57 |
| 7 | 0.0625 | 0.125 | 516 | −3.11 ± 0.48 | −3.13 |
| 8 | 0.125 | 0.25 | 581 | −3.62 ± 0.50 | −3.80 |
| 9 | 0.25 | 0.5 | 737 | −4.51 ± 0.51, reference | −4.68 |
| 10 | 0.5 | 1 | 556 | −5.84 ± 0.54 | −5.79 |

#### The number of rules

| Bin | Rules from | Rules to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 1 | 1 | 1,066 | −0.19 ± 0.32, reference | 0.00 |
| 2 | 2 | 2 | 690 | 0.21 ± 0.15 | 0.28 |
| 3 | 3 | 4 | 742 | 0.52 ± 0.23 | 0.49 |
| 4 | 5 | 8 | 775 | 0.72 ± 0.24 | 0.74 |
| 5 | 9 | 16 | 662 | 1.14 ± 0.29 | 1.00 |
| 6 | 17 | 32 | 535 | 1.13 ± 0.34 | 1.25 |

![F: V after correction](figures/F/V-after-correction.png)

![F: answer share after correction](figures/F/answer-share-after-correction.png)

![F: P after correction](figures/F/P-after-correction.png)

![F: M after correction](figures/F/M-after-correction.png)

![F: spread V](figures/F/spread-V.png)

![F: spread P](figures/F/spread-P.png)

![F: spread M](figures/F/spread-M.png)
