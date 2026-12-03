# Passport of `nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free`

## How this passport was made

| Condition | Value |
|---|---|
| Model | `nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free`, provider openrouter |
| Points purchased | from 2026-11-09 to 2026-11-13 |
| Passport built | 2026-12-03 by IEC 0.2.6 |
| Points | 3,722: 3,695 answered, 27 with a failed call |
| Tokens | 17,346,209 of the prompts, 43,093,340 of the answers |
| Cost | the tariff is not recorded |
| Trials | 14,277,800 of synchronization, 829,924 of replacements, 7,690,262 of background |
| Generation | temperature 0, top-p 1, seed 20260907, at most 65,536 tokens of an answer |
| Context window | 256,000 tokens |
| Tokenizer | nvidia/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-BF16 |
| Protocol | 0.2 |
| Vocabulary | `v1_nemotron`, sha256:f9c79f1c8cb8e26b… |
| Measurement | `pilot_nemotron3_nano_omni_30b_a3b_reasoning_v45` |
| License | the passport and the data: CC BY 4.0; the code: MIT |

The method is described in `docs/05-passport-model.md` of the repository.

## The main capacities

The instruction capacity is how many rules the model holds: at this number of rules the quality falls to one half. The fatigue capacity is how many words of the answer it holds: at this word the quality falls to one half.

|  | Instruction capacity, rules | Fatigue capacity, words |
|---|---|---|
| Synchronization: a word stands on its place | more than 10¹² | 20,917 ± 10,506 \* |
| Replacements: a rule word is replaced correctly | 34.3 ± 4.9 | 838 ± 134 |
| Background: no false replacements | 30,470 ± 118,088 \* | not determined |

\* The number continues its law beyond the measured loads. An error larger than the number means that the capacity is known only roughly; its 95% interval stands in the section of the quantity.

## The standard stress test

The point of 50%: the task at which the combined error of the last word reaches one half for the median request.

| Quantity | Value |
|---|---|
| Text length, words | 164 ± 19 |
| Number of rules | 3.3 ± 0.4 |
| Combined error of the last word, % | 50 |
| Combined error over the text for the median request, % | 31.8 ± 0.7 |

The errors at the point and the influence of the loads, by the kinds of errors. The errors of the background stand over the 100 errors; the influence is per 100 errors of the kind at the last word.

|  | Synchronization | Replacements | Background |
|---|---|---|---|
| Share of 100 errors at the point | 0.7 ± 0.4 | 99.3 ± 0.4 | 0.2 ± 0.1 |
| Errors over the text, % | 0.3 ± 0.2 | 31.6 ± 0.7 | 0.3 ± 0.1 |
| Influence of length | 1.3 ± 1.4 | 76.5 ± 4.7 | not defined |
| Influence of density | 96.6 ± 2.7 | 23.9 ± 4.9 | not defined |
| Influence of the number of rules | 2.1 ± 2.1 | −0.3 ± 0.4 | not defined |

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
| Variance of the request shift, common to all requests | 25.89 ± 2.80 |
| Requests | 3,695 |
| Trials | 14,277,800 |
| Failures | 5,734,575 |
| Parameters | 150 |
| Removed bins | none |

### The laws of the length grid

**The law of the length slices.** A two-asymptote hyperbola, chosen by the smallest QAIC among 3 forms; $\chi^2 = 63.8$ over 77 cells.

$$\eta_v(\ell) = \frac{1}{2}\left[(\kappa\,\ell + \lambda) + \mu - \sqrt{(\kappa\,\ell + \lambda - \mu)^2 + \kappa^2\omega^2}\,\right]$$

- $\eta_v(\ell)$ — the logit of a success of a word on its place in the slice of a text length;
- $\ell = \log_2 s$ — the binary logarithm of the word number $s$ in the answer;
- $\mu$ — the own level of the slice, the plateau of its curve at $s \to 0$, in the table of the slices.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $\kappa$ | the slope of the falling asymptote | −3.40 ± 0.27 |
| $\lambda$ | the intercept of the falling asymptote at the zero of the abscissa | 38.65 ± 3.03 |
| $\omega$ | the width of the corner | 0.55 ± 0.30 |

**The law of the plateau.** A slanted hyperbola, chosen by the smallest QAIC among 3 forms; $\chi^2 = 12.1$ over 11 slices.

$$\mu(u) = \mu + \frac{\kappa}{2}\left[(u - x_*) + \sqrt{(u - x_*)^2 + \omega^2}\,\right]$$

- $\mu(u)$ — the plateau of the length slices;
- $u = \log_2(v/20)$ — the binary logarithm of the text length $v$ counted from 20 words.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $\mu$ | the level | 8.83 ± 1.06 |
| $\kappa$ | the slope of the falling asymptote | 0.68 ± 0.39 |
| $x_*$ | the abscissa of the corner | 3.83 ± 1.59 |
| $\omega$ | the width of the corner | 0.0010 ± 0.00 |

On the bound of its range: $\omega$.

### The laws of the grid of the number of rules and the density

**The law of the slices of the number of rules.** A binary exponential, chosen by the smallest QAIC among 2 forms; $\chi^2 = 71.5$ over 73 cells.

$$\eta_m(x) = \mu - A\cdot 2^{\gamma x}$$

- $\eta_m(x)$ — the logit of the contribution of the number of rules and the density, relative to the reference cell;
- $x = \log_2(p/2^{-10})$ — the binary logarithm of the density $p = m/D$ counted from $2^{-10}$;
- $\mu$ — the own plateau of the slice of the number of rules, the level at the vanishing density, in the table of the slices.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $A$ | the amplitude of the change | 3.34 ± 2.24 |
| $\gamma$ | the exponent of the change per unit of the abscissa | 0.22 ± 0.07 |

**The law of the number of rules.** A line, chosen by the smallest QAIC among 3 forms; $\chi^2 = 0.8$ over 9 slices.

$$M(x) = a + b\,x$$

- $M(x)$ — the plateau of the slices of the number of rules;
- $x = \log_2 m$ — the binary logarithm of the number of rules $m$.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $a$ | the value of the law at the zero of the abscissa | 10.19 ± 3.28 |
| $b$ | the slope | −0.16 ± 0.14 |

### The level

$$\alpha = \delta_{VS} + \delta_M$$

- $\alpha$ — the level of the quantity, the logit at the zero point of the loads;
- $\delta_{VS}$ — the shift of the length grid: the law of the plateaus at the zero of its axis;
- $\delta_M$ — the shift of the grid of the number of rules and the density: the law of the plateaus of the slices at one rule.

| Term | Value ± half-width |
|---|---|
| $\alpha$ | 19.02 ± 3.20 |
| $\delta_{VS}$ | 8.83 ± 1.06 |
| $\delta_M$ | 10.19 ± 3.28 |

### The capacities

| Capacity | q | By the law | By the bins |
|---|---|---|---|
| instruction capacity, rules | 0.5 | more than 10¹² | at least 256, reserve left 17.43 |
| fatigue capacity, words | 0.5 | 20,917 (12,658–34,566), continuation of the law | - |

The instruction capacity is the number of rules at which the law of the number of rules, the law of the plateaus of the slices of the grid of the number of rules and the density, brings the logit to zero, and next to it the walk along those plateaus; by the law it is none when that law does not fall over its slices within its 95% interval, and more than 10¹² when its root lies past 2⁴⁰ rules. The fatigue capacity is the word at which the full law of the length grid at one rule and the vanishing density reaches zero, on a text of the same length: by the curve of the law, as for $H$.

### The bins after the correction

#### The cells of the length grid

| Cell | Text from | Text to | Word from | Word to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|---|---|
| V1·S1 | 1 | 20 | 1 | 10 | 37 | 4.10 ± 1.98 | −0.04 |
| V1·S2 | 1 | 20 | 11 | 20 | 37 | 1.12 ± 1.25 | −0.05 |
| V2·S1 | 21 | 40 | 1 | 10 | 66 | 2.22 ± 1.51 | −0.04 |
| V2·S2 | 21 | 40 | 11 | 20 | 66 | 1.96 ± 1.10 | −0.05 |
| V2·S3 | 21 | 40 | 21 | 40 | 66 | 1.04 ± 0.79 | −0.07 |
| V3·S1 | 41 | 80 | 1 | 10 | 102 | −1.08 ± 0.75 | −0.04 |
| V3·S2 | 41 | 80 | 11 | 20 | 102 | −1.51 ± 0.83 | −0.05 |
| V3·S3 | 41 | 80 | 21 | 40 | 102 | −1.27 ± 0.91 | −0.07 |
| V3·S4 | 41 | 80 | 41 | 80 | 102 | −1.17 ± 0.75 | −0.09 |
| V4·S1 | 81 | 160 | 1 | 10 | 179 | −0.75 ± 0.91 | −0.04 |
| V4·S2 | 81 | 160 | 11 | 20 | 179 | −1.22 ± 0.81 | −0.05 |
| V4·S3 | 81 | 160 | 21 | 40 | 179 | −1.64 ± 0.60 | −0.07 |
| V4·S4 | 81 | 160 | 41 | 80 | 179 | −1.84 ± 0.59 | −0.09 |
| V4·S5 | 81 | 160 | 81 | 160 | 179 | −1.58 ± 0.62 | −0.13 |
| V5·S1 | 161 | 320 | 1 | 10 | 326 | 1.25 ± 1.43 | −0.04 |
| V5·S2 | 161 | 320 | 11 | 20 | 326 | 0.08 ± 1.28 | −0.05 |
| V5·S3 | 161 | 320 | 21 | 40 | 326 | −1.38 ± 0.65 | −0.07 |
| V5·S4 | 161 | 320 | 41 | 80 | 326 | −1.63 ± 0.57 | −0.09 |
| V5·S5 | 161 | 320 | 81 | 160 | 326 | −1.34 ± 0.59 | −0.14 |
| V5·S6 | 161 | 320 | 161 | 320 | 326 | −0.86 ± 0.64 | −0.21 |
| V6·S1 | 321 | 640 | 1 | 10 | 505 | 0.35 ± 1.41 | 0.60 |
| V6·S2 | 321 | 640 | 11 | 20 | 505 | −1.41 ± 1.00 | 0.59 |
| V6·S3 | 321 | 640 | 21 | 40 | 505 | −1.71 ± 0.65 | 0.57 |
| V6·S4 | 321 | 640 | 41 | 80 | 505 | −1.65 ± 0.62 | 0.55 |
| V6·S5 | 321 | 640 | 81 | 160 | 505 | −1.52 ± 0.61 | 0.49 |
| V6·S6 | 321 | 640 | 161 | 320 | 505 | −1.64 ± 0.58 | 0.31 |
| V6·S7 | 321 | 640 | 321 | 640 | 505 | −1.85 ± 0.62 | −0.74 |
| V7·S1 | 641 | 1,280 | 1 | 10 | 568 | 3.39 ± 1.37 | 1.28 |
| V7·S2 | 641 | 1,280 | 11 | 20 | 568 | 1.50 ± 1.12 | 1.26 |
| V7·S3 | 641 | 1,280 | 21 | 40 | 568 | 1.53 ± 0.97 | 1.25 |
| V7·S4 | 641 | 1,280 | 41 | 80 | 568 | 1.58 ± 0.92 | 1.22 |
| V7·S5 | 641 | 1,280 | 81 | 160 | 568 | 1.42 ± 0.90 | 1.15 |
| V7·S6 | 641 | 1,280 | 161 | 320 | 568 | 0.87 ± 0.88 | 0.90 |
| V7·S7 | 641 | 1,280 | 321 | 640 | 568 | −1.65 ± 0.78 | −0.80 |
| V7·S8 | 641 | 1,280 | 641 | 1,280 | 568 | −3.43 ± 0.72 | −3.73 |
| V8·S1 | 1,281 | 2,560 | 1 | 10 | 487 | 5.17 ± 3.16 | 1.94 |
| V8·S2 | 1,281 | 2,560 | 11 | 20 | 487 | 3.57 ± 1.54 | 1.92 |
| V8·S3 | 1,281 | 2,560 | 21 | 40 | 487 | 2.91 ± 1.35 | 1.90 |
| V8·S4 | 1,281 | 2,560 | 41 | 80 | 487 | 4.21 ± 0.99 | 1.87 |
| V8·S5 | 1,281 | 2,560 | 81 | 160 | 487 | 4.38 ± 1.02 | 1.79 |
| V8·S6 | 1,281 | 2,560 | 161 | 320 | 487 | 3.00 ± 0.99 | 1.42 |
| V8·S7 | 1,281 | 2,560 | 321 | 640 | 487 | −0.22 ± 0.86 | −0.71 |
| V8·S8 | 1,281 | 2,560 | 641 | 1,280 | 487 | −4.51 ± 0.95 | −3.93 |
| V8·S9 | 1,281 | 2,560 | 1,281 | 2,560 | 487 | −6.57 ± 0.96 | −7.05 |
| V9·S1 | 2,561 | 5,120 | 1 | 10 | 587 | 3.41 ± 1.22 | 2.61 |
| V9·S2 | 2,561 | 5,120 | 11 | 20 | 587 | 3.81 ± 1.26 | 2.59 |
| V9·S3 | 2,561 | 5,120 | 21 | 40 | 587 | 3.54 ± 1.28 | 2.57 |
| V9·S4 | 2,561 | 5,120 | 41 | 80 | 587 | 3.52 ± 1.32 | 2.53 |
| V9·S5 | 2,561 | 5,120 | 81 | 160 | 587 | 3.61 ± 1.34 | 2.43 |
| V9·S6 | 2,561 | 5,120 | 161 | 320 | 587 | 2.71 ± 1.26 | 1.87 |
| V9·S7 | 2,561 | 5,120 | 321 | 640 | 587 | −0.36 ± 1.15 | −0.65 |
| V9·S8 | 2,561 | 5,120 | 641 | 1,280 | 587 | −4.85 ± 1.01 | −3.91 |
| V9·S9 | 2,561 | 5,120 | 1,281 | 2,560 | 587 | −8.52 ± 1.22 | −7.27 |
| V9·S10 | 2,561 | 5,120 | 2,561 | 5,120 | 587 | −9.39 ± 1.24 | −10.41 |
| V10·S1 | 5,121 | 10,240 | 1 | 10 | 497 | 4.35 ± 1.76 | 3.28 |
| V10·S2 | 5,121 | 10,240 | 11 | 20 | 497 | 4.34 ± 1.60 | 3.26 |
| V10·S3 | 5,121 | 10,240 | 21 | 40 | 497 | 4.16 ± 1.55 | 3.24 |
| V10·S4 | 5,121 | 10,240 | 41 | 80 | 497 | 5.02 ± 1.52 | 3.19 |
| V10·S5 | 5,121 | 10,240 | 81 | 160 | 497 | 4.68 ± 1.64 | 3.06 |
| V10·S6 | 5,121 | 10,240 | 161 | 320 | 497 | 4.07 ± 1.57 | 2.22 |
| V10·S7 | 5,121 | 10,240 | 321 | 640 | 497 | 1.26 ± 1.52 | −0.60 |
| V10·S8 | 5,121 | 10,240 | 641 | 1,280 | 497 | −3.51 ± 1.41 | −3.90 |
| V10·S9 | 5,121 | 10,240 | 1,281 | 2,560 | 497 | −8.59 ± 1.55 | −7.26 |
| V10·S10 | 5,121 | 10,240 | 2,561 | 5,120 | 497 | −10.57 ± 1.33 | −10.64 |
| V10·S11 | 5,121 | 10,240 | 5,121 | 10,240 | 497 | −11.65 ± 1.54 | −13.84 |
| V11·S1 | 10,241 | 20,480 | 1 | 10 | 341 | −1.39 ± 3.03 | 4.00 |
| V11·S2 | 10,241 | 20,480 | 11 | 20 | 341 | −0.73 ± 3.00 | 3.97 |
| V11·S3 | 10,241 | 20,480 | 21 | 40 | 341 | −0.35 ± 3.07 | 3.95 |
| V11·S4 | 10,241 | 20,480 | 41 | 80 | 341 | −0.19 ± 3.10 | 3.89 |
| V11·S5 | 10,241 | 20,480 | 81 | 160 | 341 | 0.02 ± 3.18 | 3.71 |
| V11·S6 | 10,241 | 20,480 | 161 | 320 | 341 | −0.20 ± 3.09 | 2.46 |
| V11·S7 | 10,241 | 20,480 | 321 | 640 | 341 | −1.71 ± 2.46 | −0.57 |
| V11·S8 | 10,241 | 20,480 | 641 | 1,280 | 341 | −5.39 ± 2.51 | −3.89 |
| V11·S9 | 10,241 | 20,480 | 1,281 | 2,560 | 341 | −9.41 ± 1.66 | −7.25 |
| V11·S10 | 10,241 | 20,480 | 2,561 | 5,120 | 341 | −11.50 ± 1.43 | −10.64 |
| V11·S11 | 10,241 | 20,480 | 5,121 | 10,240 | 341 | −13.30 ± 1.56 | −14.03 |
| V11·S12 | 10,241 | 20,480 | 10,241 | 20,480 | 341 | −17.49 ± 1.55 | −17.25 |

#### The plateaus of the length slices

| Slice | Text, words from | Text, words to | Cells | Level ± half-width | Law | Note |
|---|---|---|---|---|---|---|
| 1 | 1 | 20 | 2 | 2.29 ± 1.20 | 0.00 |  |
| 2 | 21 | 40 | 3 | 1.66 ± 0.68 | 0.00 |  |
| 3 | 41 | 80 | 4 | −1.19 ± 0.59 | 0.00 |  |
| 4 | 81 | 160 | 5 | −1.39 ± 0.50 | 0.00 |  |
| 5 | 161 | 320 | 6 | −0.85 ± 0.52 | 0.00 |  |
| 6 | 321 | 640 | 7 | −1.34 ± 0.57 | 0.65 |  |
| 7 | 641 | 1,280 | 8 | 1.77 ± 0.91 | 1.33 |  |
| 8 | 1,281 | 2,560 | 9 | 4.14 ± 1.21 | 1.99 |  |
| 9 | 2,561 | 5,120 | 10 | 3.72 ± 1.28 | 2.67 |  |
| 10 | 5,121 | 10,240 | 11 | 4.73 ± 1.64 | 3.34 |  |
| 11 | 10,241 | 20,480 | 12 | −0.48 ± 3.17 | 4.05 |  |

#### The cells of the grid of the number of rules and the density

| Cell | Rules from | Rules to | Density from | Density to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|---|---|
| M1·P1 | 1 | 1 | 0.000488 | 0.000977 | 58 | −2.95 ± 2.49 | −2.98 |
| M1·P2 | 1 | 1 | 0.000977 | 0.00195 | 27 | −4.92 ± 3.03 | −3.55 |
| M1·P3 | 1 | 1 | 0.00195 | 0.00391 | 26 | −7.89 ± 3.66 | −4.10 |
| M1·P4 | 1 | 1 | 0.00391 | 0.00781 | 55 | −9.41 ± 3.53 | −4.78 |
| M1·P5 | 1 | 1 | 0.00781 | 0.0156 | 66 | −9.12 ± 3.73 | −5.52 |
| M1·P6 | 1 | 1 | 0.0156 | 0.0312 | 44 | −9.36 ± 3.72 | −6.52 |
| M1·P7 | 1 | 1 | 0.0312 | 0.0625 | 72 | −6.40 ± 3.44 | −7.29 |
| M1·P8 | 1 | 1 | 0.0625 | 0.125 | 48 | −5.98 ± 3.86 | −8.71 |
| M1·P9 | 1 | 1 | 0.125 | 0.25 | 39 | −7.10 ± 3.35 | −10.21 |
| M1·P10 | 1 | 1 | 0.25 | 0.5 | 55 | −10.19 ± 3.28, reference | −11.65 |
| M2·P2 | 2 | 2 | 0.000977 | 0.00195 | 48 | −3.22 ± 2.57 | −3.71 |
| M2·P3 | 2 | 2 | 0.00195 | 0.00391 | 49 | −3.98 ± 2.75 | −4.26 |
| M2·P4 | 2 | 2 | 0.00391 | 0.00781 | 31 | −1.30 ± 3.01 | −4.94 |
| M2·P5 | 2 | 2 | 0.00781 | 0.0156 | 39 | −10.21 ± 3.69 | −5.68 |
| M2·P6 | 2 | 2 | 0.0156 | 0.0312 | 38 | −9.65 ± 3.88 | −6.69 |
| M2·P7 | 2 | 2 | 0.0312 | 0.0625 | 36 | −9.71 ± 3.94 | −7.45 |
| M2·P8 | 2 | 2 | 0.0625 | 0.125 | 50 | −8.01 ± 3.31 | −8.87 |
| M2·P9 | 2 | 2 | 0.125 | 0.25 | 51 | −7.27 ± 3.25 | −10.38 |
| M2·P10 | 2 | 2 | 0.25 | 0.5 | 48 | −7.97 ± 3.26 | −11.81 |
| M2·P11 | 2 | 2 | 0.5 | 1 | 48 | −11.86 ± 3.26 | −13.79 |
| M3·P2 | 3 | 4 | 0.000977 | 0.00195 | 58 | −3.60 ± 2.56 | −3.85 |
| M3·P3 | 3 | 4 | 0.00195 | 0.00391 | 20 | −3.59 ± 2.86 | −4.40 |
| M3·P4 | 3 | 4 | 0.00391 | 0.00781 | 26 | −4.23 ± 3.40 | −5.08 |
| M3·P5 | 3 | 4 | 0.00781 | 0.0156 | 43 | −6.58 ± 3.22 | −5.82 |
| M3·P6 | 3 | 4 | 0.0156 | 0.0312 | 65 | −6.89 ± 3.34 | −6.83 |
| M3·P7 | 3 | 4 | 0.0312 | 0.0625 | 62 | −10.54 ± 4.15 | −7.59 |
| M3·P8 | 3 | 4 | 0.0625 | 0.125 | 64 | −9.31 ± 3.57 | −9.01 |
| M3·P9 | 3 | 4 | 0.125 | 0.25 | 39 | −9.02 ± 3.43 | −10.52 |
| M3·P10 | 3 | 4 | 0.25 | 0.5 | 35 | −10.40 ± 3.35 | −11.95 |
| M3·P11 | 3 | 4 | 0.5 | 1 | 84 | −13.22 ± 3.22 | −13.93 |
| M3·P12 | 3 | 4 | 1 | 1 | 78 | −14.28 ± 3.24 | −15.38 |
| M4·P3 | 5 | 8 | 0.00195 | 0.00391 | 7 | −0.65 ± 2.90 | −4.56 |
| M4·P4 | 5 | 8 | 0.00391 | 0.00781 | 12 | −3.55 ± 2.92 | −5.24 |
| M4·P5 | 5 | 8 | 0.00781 | 0.0156 | 24 | −4.07 ± 3.36 | −5.98 |
| M4·P6 | 5 | 8 | 0.0156 | 0.0312 | 12 | −5.84 ± 3.20 | −6.99 |
| M4·P7 | 5 | 8 | 0.0312 | 0.0625 | 27 | −10.55 ± 3.77 | −7.75 |
| M4·P8 | 5 | 8 | 0.0625 | 0.125 | 55 | −13.13 ± 3.48 | −9.17 |
| M4·P9 | 5 | 8 | 0.125 | 0.25 | 71 | −11.03 ± 3.35 | −10.68 |
| M4·P10 | 5 | 8 | 0.25 | 0.5 | 41 | −9.99 ± 3.37 | −12.11 |
| M4·P11 | 5 | 8 | 0.5 | 1 | 99 | −11.93 ± 3.19 | −14.09 |
| M4·P12 | 5 | 8 | 1 | 1 | 50 | −14.27 ± 3.20 | −15.54 |
| M5·P4 | 9 | 16 | 0.00391 | 0.00781 | 24 | −3.18 ± 2.93 | −5.39 |
| M5·P5 | 9 | 16 | 0.00781 | 0.0156 | 30 | −5.33 ± 4.21 | −6.13 |
| M5·P6 | 9 | 16 | 0.0156 | 0.0312 | 47 | −4.98 ± 3.01 | −7.14 |
| M5·P7 | 9 | 16 | 0.0312 | 0.0625 | 39 | −9.52 ± 3.96 | −7.90 |
| M5·P8 | 9 | 16 | 0.0625 | 0.125 | 37 | −13.11 ± 3.73 | −9.32 |
| M5·P9 | 9 | 16 | 0.125 | 0.25 | 46 | −13.47 ± 3.50 | −10.83 |
| M5·P10 | 9 | 16 | 0.25 | 0.5 | 54 | −11.49 ± 3.33 | −12.26 |
| M5·P11 | 9 | 16 | 0.5 | 1 | 96 | −12.79 ± 3.25 | −14.24 |
| M5·P12 | 9 | 16 | 1 | 1 | 73 | −14.21 ± 3.19 | −15.69 |
| M6·P5 | 17 | 32 | 0.00781 | 0.0156 | 22 | −3.89 ± 2.95 | −6.30 |
| M6·P6 | 17 | 32 | 0.0156 | 0.0312 | 54 | −5.55 ± 3.16 | −7.31 |
| M6·P7 | 17 | 32 | 0.0312 | 0.0625 | 31 | −7.22 ± 3.19 | −8.07 |
| M6·P8 | 17 | 32 | 0.0625 | 0.125 | 42 | −12.15 ± 3.67 | −9.49 |
| M6·P9 | 17 | 32 | 0.125 | 0.25 | 38 | −13.65 ± 3.49 | −11.00 |
| M6·P10 | 17 | 32 | 0.25 | 0.5 | 66 | −14.89 ± 3.59 | −12.43 |
| M6·P11 | 17 | 32 | 0.5 | 1 | 94 | −15.19 ± 3.30 | −14.41 |
| M6·P12 | 17 | 32 | 1 | 1 | 89 | −16.34 ± 3.21 | −15.86 |
| M7·P6 | 33 | 64 | 0.0156 | 0.0312 | 23 | −2.75 ± 2.77 | −7.46 |
| M7·P7 | 33 | 64 | 0.0312 | 0.0625 | 27 | −6.88 ± 4.55 | −8.23 |
| M7·P8 | 33 | 64 | 0.0625 | 0.125 | 80 | −7.53 ± 3.16 | −9.64 |
| M7·P9 | 33 | 64 | 0.125 | 0.25 | 72 | −13.39 ± 3.18 | −11.15 |
| M7·P10 | 33 | 64 | 0.25 | 0.5 | 41 | −14.99 ± 3.33 | −12.59 |
| M7·P11 | 33 | 64 | 0.5 | 1 | 69 | −14.76 ± 3.31 | −14.56 |
| M7·P12 | 33 | 64 | 1 | 1 | 40 | −18.88 ± 3.42 | −16.02 |
| M8·P8 | 65 | 128 | 0.0625 | 0.125 | 15 | −10.03 ± 4.51 | −9.78 |
| M8·P9 | 65 | 128 | 0.125 | 0.25 | 92 | −9.04 ± 3.09 | −11.29 |
| M8·P10 | 65 | 128 | 0.25 | 0.5 | 56 | −12.53 ± 3.47 | −12.73 |
| M8·P11 | 65 | 128 | 0.5 | 1 | 71 | −17.35 ± 3.27 | −14.70 |
| M8·P12 | 65 | 128 | 1 | 1 | 76 | −18.06 ± 3.25 | −16.16 |
| M9·P9 | 129 | 256 | 0.125 | 0.25 | 30 | −6.76 ± 3.41 | −11.48 |
| M9·P10 | 129 | 256 | 0.25 | 0.5 | 67 | −12.90 ± 3.39 | −12.91 |
| M9·P11 | 129 | 256 | 0.5 | 1 | 61 | −17.01 ± 3.32 | −14.89 |
| M9·P12 | 129 | 256 | 1 | 1 | 93 | −17.40 ± 3.30 | −16.34 |

#### The plateaus of the slices of the number of rules

| Slice | Rules from | Rules to | Cells | Level ± half-width | Law | Note |
|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 9 | −0.91 ± 0.44 | 0.00 |  |
| 2 | 2 | 2 | 10 | 0.49 ± 0.46 | −0.16 |  |
| 3 | 3 | 4 | 11 | 0.00 ± 0.51 | −0.30 |  |
| 4 | 5 | 8 | 10 | 0.21 ± 0.63 | −0.46 |  |
| 5 | 9 | 16 | 9 | −0.49 ± 0.72 | −0.62 |  |
| 6 | 17 | 32 | 8 | −1.32 ± 0.78 | −0.78 |  |
| 7 | 33 | 64 | 7 | −0.96 ± 0.92 | −0.94 |  |
| 8 | 65 | 128 | 5 | −1.59 ± 1.06 | −1.08 |  |
| 9 | 129 | 256 | 4 | −0.97 ± 1.25 | −1.26 |  |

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
| Variance of the request shift, common to all requests | 1.05 ± 0.12 |
| Requests | 3,656 |
| Trials | 829,924 |
| Failures | 714,453 |
| Parameters | 103 |
| Removed bins | V11·S11 |

The variance by the load turned bins against the median request of the data, so the quantity keeps one variance: the variance by the load turns bins against the median request: m_bin_3: passport -0.20, median request +0.74 ± 0.66; m_bin_4: passport -0.00, median request +0.92 ± 0.76.

### The laws

**The law of the length slices.** A two-asymptote hyperbola, chosen by the smallest QAIC among 3 forms; $\chi^2 = 78.4$ over 76 cells.

$$\eta_v(\ell) = \frac{1}{2}\left[(\kappa\,\ell + \lambda) + \mu - \sqrt{(\kappa\,\ell + \lambda - \mu)^2 + \kappa^2\omega^2}\,\right]$$

- $\eta_v(\ell)$ — the logit of a success of a rule word on its place in the slice of a text length;
- $\ell = \log_2 s$ — the binary logarithm of the word number $s$ in the answer;
- $\mu$ — the own level of the slice, the plateau of its curve at $s \to 0$, in the table of the slices.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $\kappa$ | the slope of the falling asymptote | −19.03 ± 74.68 |
| $\lambda$ | the intercept of the falling asymptote at the zero of the abscissa | 353.29 ± 1479.48 |
| $\omega$ | the width of the corner | 4.55 ± 7.48 |

**The law of the levels of the slices.** A line, chosen by the smallest QAIC among 3 forms; $\chi^2 = 0.1$ over 11 slices.

$$\mu(u) = a + b\,u$$

- $\mu(u)$ — the level of the slices;
- $u = \log_2(v/20)$ — the binary logarithm of the text length $v$ counted from 20 words.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $a$ | the value of the law at the zero of the abscissa | 10.05 ± 1.96 |
| $b$ | the slope | −0.39 ± 0.07 |

**The law of the density.** A binary exponential, chosen by the smallest QAIC among 4 forms; $\chi^2 = 4.8$ over 11 bins.

$$P(x) = \mu - A\cdot 2^{\gamma x}$$

- $P(x)$ — the contribution of the density to the logit of a success;
- $x = \log_2(p/2^{-10})$ — the binary logarithm of the density $p = m/D$ counted from $2^{-10}$.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $\mu$ | the level | 2.65 ± 0.42 |
| $A$ | the amplitude of the change | 0.20 ± 0.12 |
| $\gamma$ | the exponent of the change per unit of the abscissa | 0.44 ± 0.08 |

**The law of the number of rules.** A line, chosen by the smallest QAIC among 3 forms; $\chi^2 = 10.5$ over 8 bins.

$$M(x) = a + b\,x$$

- $M(x)$ — the contribution of the number of rules to the logit of a success;
- $x = \log_2 m$ — the binary logarithm of the number of rules $m$.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $a$ | the value of the law at the zero of the abscissa | 0.52 ± 0.28 |
| $b$ | the slope | 0.05 ± 0.03 |

**The law of the rule number.** A binary exponential, chosen by the smallest QAIC among 3 forms; $\chi^2 = 1.0$ over 8 bins.

$$R(x) = \mu - A\cdot 2^{\gamma x}$$

- $R(x)$ — the contribution of the rule number to the logit of a success;
- $x = \log_2 r$ — the binary logarithm of the number $r$ of the rule in the list.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $\mu$ | the level | −0.15 ± 0.19 |
| $A$ | the amplitude of the change | 0.08 ± 0.04 |
| $\gamma$ | the exponent of the change per unit of the abscissa | 0.64 ± 0.10 |

### The level

$$\alpha = \mu_0 + \mu_P + \lambda_M + \lambda_R$$

- $\alpha$ — the level of the quantity, the logit at the zero point of the loads;
- $\mu_0$ — the law of the levels of the slices at 20 words;
- $\mu_P$ — the law of the density at $p = 2^{-10}$;
- $\lambda_M$ — the law of the number of rules at one rule;
- $\lambda_R$ — the law of the rule number at the first rule of the list.

| Term | Value ± half-width |
|---|---|
| $\alpha$ | 12.99 ± 1.90 |
| $\mu_0$ | 10.05 ± 1.96 |
| $\mu_P$ | 2.65 ± 0.42 |
| $\lambda_M$ | 0.52 ± 0.28 |
| $\lambda_R$ | −0.23 ± 0.17 |

### The capacities

| Capacity | q | By the law | By the bins |
|---|---|---|---|
| instruction capacity, rules | 0.5 | 34.3 (29.7–39.5) | 34.9 |
| fatigue capacity, words | 0.5 | 838 (714–983) | - |

The instruction capacity is the number of rules at which the price of the list of rules, the number of rules and the rule numbers together, spends the level. The fatigue capacity is the word at which the full law of the length grid spends it, on a text of the same length.

### The bins after the correction

#### The cells of the length grid

| Cell | Text from | Text to | Word from | Word to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|---|---|
| V1·S1 | 1 | 20 | 1 | 10 | 37 | −5.48 ± 1.99 | −5.87 |
| V1·S2 | 1 | 20 | 11 | 20 | 35 | −6.92 ± 1.97 | −6.62 |
| V2·S1 | 21 | 40 | 1 | 10 | 61 | −6.08 ± 1.96 | −6.61 |
| V2·S2 | 21 | 40 | 11 | 20 | 65 | −7.24 ± 1.98 | −7.33 |
| V2·S3 | 21 | 40 | 21 | 40 | 64 | −8.22 ± 1.95 | −7.80 |
| V3·S1 | 41 | 80 | 1 | 10 | 97 | −6.08 ± 1.95 | −6.91 |
| V3·S2 | 41 | 80 | 11 | 20 | 98 | −7.67 ± 1.95 | −7.61 |
| V3·S3 | 41 | 80 | 21 | 40 | 100 | −8.35 ± 1.94 | −8.08 |
| V3·S4 | 41 | 80 | 41 | 80 | 102 | −8.88 ± 1.95 | −8.62 |
| V4·S1 | 81 | 160 | 1 | 10 | 166 | −6.49 ± 1.93 | −7.23 |
| V4·S2 | 81 | 160 | 11 | 20 | 161 | −7.78 ± 1.94 | −7.94 |
| V4·S3 | 81 | 160 | 21 | 40 | 163 | −8.67 ± 1.94 | −8.41 |
| V4·S4 | 81 | 160 | 41 | 80 | 173 | −9.30 ± 1.94 | −8.97 |
| V4·S5 | 81 | 160 | 81 | 160 | 173 | −9.69 ± 1.94 | −9.56 |
| V5·S1 | 161 | 320 | 1 | 10 | 244 | −7.03 ± 1.92 | −7.52 |
| V5·S2 | 161 | 320 | 11 | 20 | 257 | −8.24 ± 1.94 | −8.24 |
| V5·S3 | 161 | 320 | 21 | 40 | 277 | −8.90 ± 1.94 | −8.71 |
| V5·S4 | 161 | 320 | 41 | 80 | 292 | −9.55 ± 1.94 | −9.26 |
| V5·S5 | 161 | 320 | 81 | 160 | 302 | −10.00 ± 1.94 | −9.90 |
| V5·S6 | 161 | 320 | 161 | 320 | 303 | −10.37 ± 1.94 | −10.59 |
| V6·S1 | 321 | 640 | 1 | 10 | 387 | −7.48 ± 1.92 | −7.77 |
| V6·S2 | 321 | 640 | 11 | 20 | 377 | −8.29 ± 1.93 | −8.49 |
| V6·S3 | 321 | 640 | 21 | 40 | 416 | −9.17 ± 1.93 | −8.97 |
| V6·S4 | 321 | 640 | 41 | 80 | 437 | −9.81 ± 1.93 | −9.52 |
| V6·S5 | 321 | 640 | 81 | 160 | 454 | −10.36 ± 1.93 | −10.16 |
| V6·S6 | 321 | 640 | 161 | 320 | 461 | −10.89 ± 1.93 | −10.91 |
| V6·S7 | 321 | 640 | 321 | 640 | 460 | −11.47 ± 1.93 | −11.71 |
| V7·S1 | 641 | 1,280 | 1 | 10 | 418 | −8.32 ± 1.92 | −8.16 |
| V7·S2 | 641 | 1,280 | 11 | 20 | 393 | −8.79 ± 1.93 | −8.88 |
| V7·S3 | 641 | 1,280 | 21 | 40 | 428 | −9.45 ± 1.94 | −9.35 |
| V7·S4 | 641 | 1,280 | 41 | 80 | 476 | −10.09 ± 1.93 | −9.90 |
| V7·S5 | 641 | 1,280 | 81 | 160 | 484 | −10.64 ± 1.94 | −10.54 |
| V7·S6 | 641 | 1,280 | 161 | 320 | 484 | −11.22 ± 1.93 | −11.28 |
| V7·S7 | 641 | 1,280 | 321 | 640 | 464 | −12.04 ± 1.92 | −12.17 |
| V7·S8 | 641 | 1,280 | 641 | 1,280 | 438 | −12.81 ± 1.91 | −13.13 |
| V8·S1 | 1,281 | 2,560 | 1 | 10 | 291 | −8.85 ± 1.93 | −8.53 |
| V8·S2 | 1,281 | 2,560 | 11 | 20 | 289 | −9.03 ± 1.95 | −9.25 |
| V8·S3 | 1,281 | 2,560 | 21 | 40 | 331 | −9.66 ± 1.95 | −9.72 |
| V8·S4 | 1,281 | 2,560 | 41 | 80 | 391 | −10.30 ± 1.96 | −10.27 |
| V8·S5 | 1,281 | 2,560 | 81 | 160 | 420 | −10.84 ± 1.95 | −10.91 |
| V8·S6 | 1,281 | 2,560 | 161 | 320 | 445 | −11.59 ± 1.95 | −11.64 |
| V8·S7 | 1,281 | 2,560 | 321 | 640 | 434 | −12.62 ± 1.93 | −12.50 |
| V8·S8 | 1,281 | 2,560 | 641 | 1,280 | 362 | −13.68 ± 1.90 | −13.59 |
| V8·S9 | 1,281 | 2,560 | 1,281 | 2,560 | 335 | −14.52 ± 1.85 | −14.73 |
| V9·S1 | 2,561 | 5,120 | 1 | 10 | 310 | −9.39 ± 1.92 | −8.96 |
| V9·S2 | 2,561 | 5,120 | 11 | 20 | 320 | −9.62 ± 1.94 | −9.64 |
| V9·S3 | 2,561 | 5,120 | 21 | 40 | 377 | −10.16 ± 1.95 | −10.11 |
| V9·S4 | 2,561 | 5,120 | 41 | 80 | 431 | −10.67 ± 1.96 | −10.65 |
| V9·S5 | 2,561 | 5,120 | 81 | 160 | 468 | −11.20 ± 1.96 | −11.29 |
| V9·S6 | 2,561 | 5,120 | 161 | 320 | 493 | −12.11 ± 1.95 | −12.02 |
| V9·S7 | 2,561 | 5,120 | 321 | 640 | 524 | −12.98 ± 1.94 | −12.87 |
| V9·S8 | 2,561 | 5,120 | 641 | 1,280 | 426 | −13.90 ± 1.92 | −13.93 |
| V9·S9 | 2,561 | 5,120 | 1,281 | 2,560 | 343 | −14.96 ± 1.85 | −15.25 |
| V9·S10 | 2,561 | 5,120 | 2,561 | 5,120 | 333 | −16.04 ± 1.81 | −16.65 |
| V10·S1 | 5,121 | 10,240 | 1 | 10 | 184 | −10.03 ± 1.86 | −9.42 |
| V10·S2 | 5,121 | 10,240 | 11 | 20 | 166 | −10.30 ± 1.91 | −10.08 |
| V10·S3 | 5,121 | 10,240 | 21 | 40 | 238 | −10.43 ± 1.92 | −10.56 |
| V10·S4 | 5,121 | 10,240 | 41 | 80 | 266 | −10.82 ± 1.93 | −11.09 |
| V10·S5 | 5,121 | 10,240 | 81 | 160 | 338 | −11.49 ± 1.93 | −11.71 |
| V10·S6 | 5,121 | 10,240 | 161 | 320 | 374 | −12.25 ± 1.94 | −12.46 |
| V10·S7 | 5,121 | 10,240 | 321 | 640 | 406 | −13.03 ± 1.94 | −13.32 |
| V10·S8 | 5,121 | 10,240 | 641 | 1,280 | 389 | −14.34 ± 1.94 | −14.36 |
| V10·S9 | 5,121 | 10,240 | 1,281 | 2,560 | 371 | −16.00 ± 1.94 | −15.63 |
| V10·S10 | 5,121 | 10,240 | 2,561 | 5,120 | 334 | −17.75 ± 2.03 | −17.25 |
| V10·S11 | 5,121 | 10,240 | 5,121 | 10,240 | 299 | −18.74 ± 2.45 | −19.07 |
| V11·S1 | 10,241 | 20,480 | 1 | 10 | 56 | −10.52 ± 1.71 | −9.84 |
| V11·S2 | 10,241 | 20,480 | 11 | 20 | 55 | −10.92 ± 1.87 | −10.60 |
| V11·S3 | 10,241 | 20,480 | 21 | 40 | 101 | −11.29 ± 1.94 | −11.03 |
| V11·S4 | 10,241 | 20,480 | 41 | 80 | 137 | −10.99 ± 1.95 | −11.59 |
| V11·S5 | 10,241 | 20,480 | 81 | 160 | 195 | −11.94 ± 1.98 | −12.24 |
| V11·S6 | 10,241 | 20,480 | 161 | 320 | 243 | −12.44 ± 1.97 | −12.96 |
| V11·S7 | 10,241 | 20,480 | 321 | 640 | 269 | −13.41 ± 1.96 | −13.82 |
| V11·S8 | 10,241 | 20,480 | 641 | 1,280 | 284 | −14.75 ± 1.97 | −14.86 |
| V11·S9 | 10,241 | 20,480 | 1,281 | 2,560 | 268 | −16.96 ± 2.03 | −16.14 |
| V11·S10 | 10,241 | 20,480 | 2,561 | 5,120 | 268 | −19.62 ± 2.21 | −17.71 |
| V11·S11 | 10,241 | 20,480 | 5,121 | 10,240 | 256 | excluded | — |
| V11·S12 | 10,241 | 20,480 | 10,241 | 20,480 | 164 | −19.65 ± 3.35 | −21.40 |

#### The levels of the length slices

| Slice | Text, words from | Text, words to | Cells | Level ± half-width | Law | Note |
|---|---|---|---|---|---|---|
| 1 | 1 | 20 | 2 | 0.17 ± 2.04 | 0.00 |  |
| 2 | 21 | 40 | 3 | −0.55 ± 2.05 | −0.39 |  |
| 3 | 41 | 80 | 4 | −0.84 ± 2.05 | −0.76 |  |
| 4 | 81 | 160 | 5 | −1.18 ± 2.08 | −1.10 |  |
| 5 | 161 | 320 | 6 | −1.48 ± 2.10 | −1.48 |  |
| 6 | 321 | 640 | 7 | −1.75 ± 2.12 | −1.85 |  |
| 7 | 641 | 1,280 | 8 | −2.14 ± 2.15 | −2.22 |  |
| 8 | 1,281 | 2,560 | 9 | −2.53 ± 2.20 | −2.58 |  |
| 9 | 2,561 | 5,120 | 10 | −2.92 ± 2.27 | −2.95 |  |
| 10 | 5,121 | 10,240 | 11 | −3.36 ± 2.37 | −3.37 |  |
| 11 | 10,241 | 20,480 | 11 | −3.88 ± 2.47 | −3.76 |  |

#### The density

| Bin | Density from | Density to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 0.000488 | 0.000977 | 58 | −0.02 ± 0.84 | −0.17 |
| 2 | 0.000977 | 0.00195 | 130 | −0.02 ± 0.44 | −0.25 |
| 3 | 0.00195 | 0.00391 | 101 | −0.15 ± 0.44 | −0.32 |
| 4 | 0.00391 | 0.00781 | 146 | −0.39 ± 0.33 | −0.43 |
| 5 | 0.00781 | 0.0156 | 221 | −0.75 ± 0.31 | −0.58 |
| 6 | 0.0156 | 0.0312 | 281 | −0.88 ± 0.35 | −0.80 |
| 7 | 0.0312 | 0.0625 | 289 | −0.99 ± 0.37 | −1.02 |
| 8 | 0.0625 | 0.125 | 389 | −1.36 ± 0.42 | −1.41 |
| 9 | 0.125 | 0.25 | 476 | −1.97 ± 0.44 | −1.98 |
| 10 | 0.25 | 0.5 | 462 | −2.65 ± 0.42, reference | −2.56 |
| 11 | 0.5 | 1 | 613 | −3.55 ± 0.44 | −3.53 |
| 12 | 1 | 1 | 493 | −4.18 ± 0.43 | −4.19 |

#### The number of rules

| Bin | Rules from | Rules to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 1 | 1 | 485 | −0.52 ± 0.28, reference | 0.00 |
| 2 | 2 | 2 | 435 | −0.27 ± 0.13 | 0.05 |
| 3 | 3 | 4 | 571 | −0.11 ± 0.14 | 0.10 |
| 4 | 5 | 8 | 397 | 0.15 ± 0.16 | 0.15 |
| 5 | 9 | 16 | 441 | 0.49 ± 0.17 | 0.20 |
| 6 | 17 | 32 | 431 | 0.61 ± 0.18 | 0.25 |
| 7 | 33 | 64 | 346 | 0.68 ± 0.21 | 0.30 |
| 8 | 65 | 128 | 306 | 0.52 ± 0.24 | 0.36 |
| 9 | 129 | 256 | 247 | −0.30 ± 0.28 | 0.42 |

#### The rule number

| Bin | Rule number from | Rule number to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 1 | 1 | 3,480 | 0.23 ± 0.17, reference | 0.00 |
| 2 | 2 | 2 | 2,998 | 0.03 ± 0.18 | −0.04 |
| 3 | 3 | 4 | 2,637 | −0.11 ± 0.11 | −0.10 |
| 4 | 5 | 8 | 2,108 | −0.19 ± 0.08 | −0.18 |
| 5 | 9 | 16 | 1,745 | −0.32 ± 0.09 | −0.31 |
| 6 | 17 | 32 | 1,322 | −0.51 ± 0.11 | −0.52 |
| 7 | 33 | 64 | 891 | −0.84 ± 0.13 | −0.84 |
| 8 | 65 | 128 | 545 | −1.36 ± 0.14 | −1.35 |
| 9 | 129 | 256 | 246 | −2.09 ± 0.16 | −2.10 |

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
| Variance of the request shift, mean over the requests | 2.27 ± 0.54 |
| Requests | 3,146 |
| Trials | 7,690,262 |
| Failures | 4,193 |
| Parameters | 38 |
| Removed bins | none |

### The variance of the request shift

The variance of the shift depends on the load:

$$\ln\sigma_j = z_j\cdot\gamma$$

- $\sigma_j$ — the standard deviation of the shift of the request $j$;
- $z_j$ — the row of the groups of the load of the request: its text length, density and number of rules;
- $\gamma$ — the parameters of the groups.

It has 23 parameters more than one variance, and $2\,\Delta\ln L$ = 331.8. The variance of the table above is the mean over the requests. A group is taken with the other two axes averaged over the requests.

| Axis | Group | From | To | Share of the requests | $\sigma^2$ |
|---|---|---|---|---|---|
| text length, words | 1 | 1 | 160 | 0.09 | 1.29 ± 0.80 |
| text length, words | 2 | 161 | 320 | 0.08 | 0.86 ± 0.48 |
| text length, words | 3 | 321 | 640 | 0.12 | 0.96 ± 0.44 |
| text length, words | 4 | 641 | 1,280 | 0.11 | 1.14 ± 0.50 |
| text length, words | 5 | 1,281 | 2,560 | 0.15 | 1.06 ± 0.53 |
| text length, words | 6 | 2,561 | 5,120 | 0.19 | 1.40 ± 0.51 |
| text length, words | 7 | 5,121 | 10,240 | 0.16 | 0.95 ± 0.43 |
| text length, words | 8 | 10,241 | 20,480 | 0.11 | 1.08 ± 0.83 |
| density | 1 | 0.000488 | 0.00391 | 0.09 | 0.09 ± 0.12 |
| density | 2 | 0.00391 | 0.00781 | 0.05 | 0.40 ± 0.34 |
| density | 3 | 0.00781 | 0.0156 | 0.07 | 0.72 ± 0.44 |
| density | 4 | 0.0156 | 0.0312 | 0.09 | 0.40 ± 0.26 |
| density | 5 | 0.0312 | 0.0625 | 0.09 | 0.48 ± 0.23 |
| density | 6 | 0.0625 | 0.125 | 0.12 | 1.28 ± 0.47 |
| density | 7 | 0.125 | 0.25 | 0.15 | 2.30 ± 0.65 |
| density | 8 | 0.25 | 0.5 | 0.15 | 2.11 ± 1.08 |
| density | 9 | 0.5 | 1 | 0.19 | 4.11 ± 1.81 |
| number of rules | 1 | 1 | 1 | 0.16 | 3.21 ± 1.46 |
| number of rules | 2 | 2 | 2 | 0.14 | 2.57 ± 1.09 |
| number of rules | 3 | 3 | 4 | 0.16 | 2.24 ± 0.75 |
| number of rules | 4 | 5 | 8 | 0.11 | 1.38 ± 0.49 |
| number of rules | 5 | 9 | 16 | 0.12 | 0.66 ± 0.24 |
| number of rules | 6 | 17 | 32 | 0.11 | 0.79 ± 0.61 |
| number of rules | 7 | 33 | 64 | 0.10 | 0.32 ± 0.17 |
| number of rules | 8 | 65 | 128 | 0.07 | 0.17 ± 0.12 |
| number of rules | 9 | 129 | 256 | 0.05 | 0.20 ± 0.26 |

The approximations through the groups, by the residuals in $\ln\sigma^2$, serve the eye.

| Axis | Approximation | Parameters | $\chi^2$ |
|---|---|---|---|
| text length, words | $c + \frac{A}{v}$ | $c$ = 1.10, $A$ = 3.29 | 3.5 over 8 groups |
| density | $a + b\,\log_2 p$ | $a$ = 2.34, $b$ = 0.24 | 35.2 over 9 groups |
| number of rules | $c + \frac{A}{1 + m/m_0}$ | $c$ = 0.10, $A$ = 4.79, $m_0$ = 2.27 | 3.8 over 9 groups |

### The laws

The laws run through the bins without the poorly determined ones; a bin weighs $1/(\sigma_i^2 + \tau^2)$, its own variance and the scatter of the bins around the law, and the errors are carried by the full covariance of the bins.

**The law of the length.** A binary exponential, chosen by the smallest QAIC among 3 forms; $\chi^2 = 21.7$ over 11 bins.

$$V(u) = \mu - A\cdot 2^{\gamma u}$$

- $V(u)$ — the contribution of the text length to the logit of no misfire;
- $u = \log_2(v/20)$ — the binary logarithm of the text length $v$ counted from 20 words.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $\mu$ | the level | 5.96 ± 2.07 |
| $A$ | the amplitude of the change | −0.91 ± 1.29 |
| $\gamma$ | the exponent of the change per unit of the abscissa | 0.26 ± 0.15 |

**The law of the share of the answer.** An exponential, chosen by the smallest QAIC among 2 forms; $\chi^2 = 2.9$ over 9 bins.

$$Q(q) = c + A\,e^{-q/\tau}$$

- $Q(q)$ — the contribution of the share of the answer to the logit of no misfire;
- $q = s/v$ — the share of the answer already written.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $c$ | the level far from the zero of the abscissa | 0.03 ± 0.21 |
| $A$ | the change from the zero of the abscissa | −3.57 ± 0.41 |
| $\tau$ | the length of the decay | 0.13 ± 0.03 |

A fall of −3.57 over the whole answer.

**The law of the density.** A logarithm plus a line, chosen by the smallest QAIC among 4 forms; $\chi^2 = 7.7$ over 10 bins.

$$P(x) = a + b\,x + c\,p$$

- $P(x)$ — the contribution of the density to the logit of no misfire;
- $x = \log_2(p/2^{-10})$ — the binary logarithm of the density $p = m/D$ counted from $2^{-10}$, and $p$ the density itself.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $a$ | the value of the law at the zero of the abscissa | −0.12 ± 0.53 |
| $b$ | the coefficient of the logarithm of the load | 0.10 ± 0.08 |
| $c$ | the coefficient of the load | −2.17 ± 0.79 |

**The law of the number of rules.** A line, chosen by the smallest QAIC among 3 forms; $\chi^2 = 7.7$ over 8 bins.

$$M(x) = a + b\,x$$

- $M(x)$ — the contribution of the number of rules to the logit of no misfire;
- $x = \log_2 m$ — the binary logarithm of the number of rules $m$.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $a$ | the value of the law at the zero of the abscissa | −0.02 ± 0.39 |
| $b$ | the slope | −0.25 ± 0.07 |

### The level

$$\alpha_F = V(20) + Q(0) + \delta_P + M(1)$$

- $\alpha_F$ — the level of the quantity, the logit at the zero point of the loads;
- $V(20)$ — the law of the length at 20 words;
- $Q(0)$ — the law of the share of the answer at its start;
- $\delta_P$ — the maximum of the law of the density;
- $M(1)$ — the law of the number of rules at one rule.

| Term | Value ± half-width |
|---|---|
| $\alpha_F$ | 3.68 ± 0.89 |
| $V(20)$ | 6.87 ± 0.86 |
| $Q(0)$ | −3.54 ± 0.41 |
| $\delta_P$ | 0.37 ± 0.27 |
| $M(1)$ | −0.02 ± 0.39 |

The maximum of the law of the density stands at the density 0.0690. The edge of the measured area: 256 rules and 20,480 words.

### The capacities

| Capacity | q | By the law | By the bins |
|---|---|---|---|
| instruction capacity, rules | 0.5 | 30,470 (632–1.5·10⁶), continuation of the law | at least 256, reserve left 1.88 |
| fatigue capacity, words | 0.5 | none: the law gives no root | - |

The instruction capacity is the number of rules at the zero point. The fatigue capacity is the number of the last word of a text of the same length at the zero point.

### The bins after the correction

#### The text length

| Bin | Text, words from | Text, words to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 1 | 20 | 19 | 2.41 ± 2.18 | 0.00 |
| 2 | 21 | 40 | 41 | 1.46 ± 2.17 | 0.18 |
| 3 | 41 | 80 | 75 | 1.99 ± 1.53 | 0.39 |
| 4 | 81 | 160 | 136 | 1.24 ± 0.87 | 0.62 |
| 5 | 161 | 320 | 264 | 1.05 ± 0.75 | 0.92 |
| 6 | 321 | 640 | 374 | 0.97 ± 0.79 | 1.27 |
| 7 | 641 | 1,280 | 356 | 1.51 ± 0.85 | 1.70 |
| 8 | 1,281 | 2,560 | 467 | 2.15 ± 0.90 | 2.19 |
| 9 | 2,561 | 5,120 | 585 | 2.87 ± 0.96 | 2.79 |
| 10 | 5,121 | 10,240 | 492 | 3.70 ± 0.96 | 3.53 |
| 11 | 10,241 | 20,480 | 337 | 4.11 ± 0.94 | 4.35 |

#### The share of the answer

| Bin | Share from | Share to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 0 | 0.1 | 3,099 | 1.13 ± 0.29 | 1.16 |
| 2 | 0.1 | 0.2 | 2,966 | 2.57 ± 0.39 | 2.47 |
| 3 | 0.2 | 0.3 | 2,661 | 3.08 ± 0.45 | 3.07 |
| 4 | 0.3 | 0.4 | 2,490 | 3.23 ± 0.50 | 3.34 |
| 5 | 0.4 | 0.5 | 2,417 | 3.42 ± 0.46 | 3.47 |
| 6 | 0.5 | 0.6 | 2,342 | 3.51 ± 0.46 | 3.53 |
| 7 | 0.6 | 0.7 | 2,280 | 3.62 ± 0.40 | 3.55 |
| 8 | 0.7 | 0.8 | 2,236 | 3.60 ± 0.44 | 3.56 |
| 9 | 0.8 | 0.9 | 2,205 | 3.63 ± 0.45 | 3.57 |
| 10 | 0.9 | 1 | 2,262 | 3.54 ± 0.41, reference | 3.57 |

#### The density

| Bin | Density from | Density to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 0.000488 | 0.000977 | 58 | −0.66 ± 0.64 | −0.56 |
| 2 | 0.000977 | 0.00195 | 133 | −0.65 ± 0.47 | −0.44 |
| 3 | 0.00195 | 0.00391 | 102 | −0.53 ± 0.45 | −0.35 |
| 4 | 0.00391 | 0.00781 | 148 | 0.23 ± 0.45 | −0.25 |
| 5 | 0.00781 | 0.0156 | 222 | 0.01 ± 0.38 | −0.16 |
| 6 | 0.0156 | 0.0312 | 282 | 0.16 ± 0.27 | −0.08 |
| 7 | 0.0312 | 0.0625 | 289 | −0.18 ± 0.17 | −0.02 |
| 8 | 0.0625 | 0.125 | 389 | −0.02 ± 0.18 | −0.00 |
| 9 | 0.125 | 0.25 | 476 | −0.20 ± 0.19 | −0.08 |
| 10 | 0.25 | 0.5 | 462 | −0.37 ± 0.27, reference | −0.27 |
| 11 | 0.5 | 1 | 585 | −0.68 ± 0.31 | −0.74 |

#### The number of rules

| Bin | Rules from | Rules to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 1 | 1 | 488 | 0.02 ± 0.39, reference | 0.00 |
| 2 | 2 | 2 | 438 | 0.12 ± 0.24 | −0.25 |
| 3 | 3 | 4 | 494 | −0.40 ± 0.24 | −0.45 |
| 4 | 5 | 8 | 347 | −0.64 ± 0.32 | −0.69 |
| 5 | 9 | 16 | 367 | −1.25 ± 0.31 | −0.91 |
| 6 | 17 | 32 | 339 | −1.29 ± 0.36 | −1.16 |
| 7 | 33 | 64 | 300 | −1.73 ± 0.40 | −1.39 |
| 8 | 65 | 128 | 222 | −1.80 ± 0.46 | −1.60 |
| 9 | 129 | 256 | 151 | −1.20 ± 0.56 | −1.89 |

![F: V after correction](figures/F/V-after-correction.png)

![F: answer share after correction](figures/F/answer-share-after-correction.png)

![F: P after correction](figures/F/P-after-correction.png)

![F: M after correction](figures/F/M-after-correction.png)

![F: spread V](figures/F/spread-V.png)

![F: spread P](figures/F/spread-P.png)

![F: spread M](figures/F/spread-M.png)
