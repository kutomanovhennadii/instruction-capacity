# Passport of `gpt-4o-mini-2024-07-18`

## How this passport was made

| Condition | Value |
|---|---|
| Model | `gpt-4o-mini-2024-07-18`, provider openai |
| Points purchased | from 2026-09-29 to 2026-11-05 |
| Passport built | 2026-12-03 by IEC 0.2.6 |
| Points | 5,183: 5,172 answered, 11 with an empty answer |
| Tokens | 18,114,420 of the prompts, 21,553,923 of the answers; 11 points have no counter |
| Cost | $15.65, at $0.15 and $0.60 per million tokens |
| Trials | 15,078,260 of synchronization, 1,152,598 of replacements, 10,212,207 of background |
| Generation | temperature 0, top-p 1, seed 20260907, at most 16,384 tokens of an answer |
| Context window | 128,000 tokens |
| Tokenizer | gpt-4o-mini |
| Protocol | 0.2 |
| Vocabulary | `v1_intersection`, sha256:5a91097540bec658… |
| Measurement | `pilot_gpt4o_mini_v55` |
| License | the passport and the data: CC BY 4.0, except the answers of the model: they may be used for checks and research, not to develop models that compete with OpenAI; the code: MIT |

The method is described in `docs/05-passport-model.md` of the repository.

## The main capacities

The instruction capacity is how many rules the model holds: at this number of rules the quality falls to one half. The fatigue capacity is how many words of the answer it holds: at this word the quality falls to one half.

|  | Instruction capacity, rules | Fatigue capacity, words |
|---|---|---|
| Synchronization: a word stands on its place | (1.2 ± 6.2)·10⁹ \* | 13,627 ± 1,932 \* |
| Replacements: a rule word is replaced correctly | 36.6 ± 3.8 | 18,537 ± 5,141 \* |
| Background: no false replacements | (5.4 ± 7.9)·10⁷ \* | (4.0 ± 3.5)·10⁶ \* |

\* The number continues its law beyond the measured loads. An error larger than the number means that the capacity is known only roughly; its 95% interval stands in the section of the quantity.

## The standard stress test

The point of 50%: the task at which the combined error of the last word reaches one half for the median request.

| Quantity | Value |
|---|---|
| Text length, words | 1078 ± 44 |
| Number of rules | 21.6 ± 0.9 |
| Combined error of the last word, % | 50 |
| Combined error over the text for the median request, % | 15.5 ± 0.5 |

The errors at the point and the influence of the loads, by the kinds of errors. The errors of the background stand over the 100 errors; the influence is per 100 errors of the kind at the last word.

|  | Synchronization | Replacements | Background |
|---|---|---|---|
| Share of 100 errors at the point | 92.8 ± 1.3 | 7.2 ± 1.3 | 1.0 ± 0.2 |
| Errors over the text, % | 13.3 ± 0.4 | 2.9 ± 0.5 | 0.7 ± 0.1 |
| Influence of length | 66.3 ± 1.9 | 83.3 ± 3.2 | 57.0 ± 2.5 |
| Influence of density | 24.7 ± 1.9 | 3.5 ± 3.4 | 16.6 ± 1.7 |
| Influence of the number of rules | 8.9 ± 1.8 | 13.1 ± 2.0 | 26.4 ± 2.5 |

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
| Variance of the request shift, common to all requests | 9.65 ± 0.61 |
| Requests | 5,162 |
| Trials | 15,078,260 |
| Failures | 3,752,796 |
| Parameters | 122 |
| Removed bins | V1·S1, V1·S2, V2·S2, V2·S3, V3·S1, V3·S2, V10·S2, V10·S4 |

### The laws of the length grid

**The law of the length slices.** A two-asymptote hyperbola, chosen by the smallest QAIC among 3 forms; $\chi^2 = 43.1$ over 56 cells.

$$\eta_v(\ell) = \frac{1}{2}\left[(\kappa\,\ell + \lambda) + \mu - \sqrt{(\kappa\,\ell + \lambda - \mu)^2 + \kappa^2\omega^2}\,\right]$$

- $\eta_v(\ell)$ — the logit of a success of a word on its place in the slice of a text length;
- $\ell = \log_2 s$ — the binary logarithm of the word number $s$ in the answer;
- $\mu$ — the own level of the slice, the plateau of its curve at $s \to 0$, in the table of the slices.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $\kappa$ | the slope of the falling asymptote | −3.68 ± 0.37 |
| $\lambda$ | the intercept of the falling asymptote at the zero of the abscissa | 45.25 ± 6.20 |
| $\omega$ | the width of the corner | 4.49 ± 0.85 |

**The law of the plateau.** A line, chosen by the smallest QAIC among 3 forms; $\chi^2 = 6.0$ over 8 slices.

$$\mu(u) = a + b\,u$$

- $\mu(u)$ — the plateau of the length slices;
- $u = \log_2(v/20)$ — the binary logarithm of the text length $v$ counted from 20 words.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $a$ | the value of the law at the zero of the abscissa | 25.84 ± 2.09 |
| $b$ | the slope | −1.85 ± 0.25 |

### The laws of the grid of the number of rules and the density

**The law of the slices of the number of rules.** A two-asymptote hyperbola with a falling line shared by the slices, chosen by the smallest QAIC among 2 forms; $\chi^2 = 52.6$ over 65 cells.

$$\eta_m(x) = \frac{1}{2}\left[(\kappa\,x + \lambda) + \mu - \sqrt{(\kappa\,x + \lambda - \mu)^2 + \kappa^2\omega^2}\,\right]$$

- $\eta_m(x)$ — the logit of the contribution of the number of rules and the density, relative to the reference cell;
- $x = \log_2(p/2^{-10})$ — the binary logarithm of the density $p = m/D$ counted from $2^{-10}$;
- $\mu$ — the own plateau of the slice of the number of rules, the level at the vanishing density, in the table of the slices.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $\kappa$ | the slope of the falling asymptote | −3.43 ± 0.26 |
| $\lambda$ | the intercept of the falling asymptote at the zero of the abscissa | 28.55 ± 2.53 |
| $\omega$ | the width of the corner | 0.83 ± 0.38 |

**The law of the number of rules.** A slanted hyperbola, chosen by the smallest QAIC among 3 forms; $\chi^2 = 3.6$ over 9 slices.

$$M(x) = \mu + \frac{\kappa}{2}\left[(x - x_*) + \sqrt{(x - x_*)^2 + \omega^2}\,\right]$$

- $M(x)$ — the plateau of the slices of the number of rules;
- $x = \log_2 m$ — the binary logarithm of the number of rules $m$.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $\mu$ | the level | 9.34 ± 1.29 |
| $\kappa$ | the slope of the falling asymptote | −1.24 ± 0.35 |
| $x_*$ | the abscissa of the corner | 1.90 ± 0.86 |
| $\omega$ | the width of the corner | 0.82 ± 2.44 |

### The level

$$\alpha = \delta_{VS} + \delta_M$$

- $\alpha$ — the level of the quantity, the logit at the zero point of the loads;
- $\delta_{VS}$ — the shift of the length grid: the law of the plateaus at the zero of its axis;
- $\delta_M$ — the shift of the grid of the number of rules and the density: the law of the plateaus of the slices at one rule.

| Term | Value ± half-width |
|---|---|
| $\alpha$ | 35.07 ± 2.12 |
| $\delta_{VS}$ | 25.84 ± 2.09 |
| $\delta_M$ | 9.23 ± 1.03 |

### The capacities

| Capacity | q | By the law | By the bins |
|---|---|---|---|
| instruction capacity, rules | 0.5 | 1.2·10⁹ (7.5·10⁶–2.0·10¹¹), continuation of the law | at least 256, reserve left 28.99 |
| fatigue capacity, words | 0.5 | 13,627 (11,826–15,703), continuation of the law | - |

The instruction capacity is the number of rules at which the law of the number of rules, the law of the plateaus of the slices of the grid of the number of rules and the density, brings the logit to zero, and next to it the walk along those plateaus; by the law it is none when that law does not fall over its slices within its 95% interval, and more than 10¹² when its root lies past 2⁴⁰ rules. The fatigue capacity is the word at which the full law of the length grid at one rule and the vanishing density reaches zero, on a text of the same length: by the curve of the law, as for $H$.

### The bins after the correction

#### The cells of the length grid

| Cell | Text from | Text to | Word from | Word to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|---|---|
| V1·S1 | 1 | 20 | 1 | 10 | 10 | excluded | — |
| V1·S2 | 1 | 20 | 11 | 20 | 10 | excluded | — |
| V2·S1 | 21 | 40 | 1 | 10 | 27 | −13.55 ± 5.46 | −5.83 |
| V2·S2 | 21 | 40 | 11 | 20 | 27 | excluded | — |
| V2·S3 | 21 | 40 | 21 | 40 | 27 | excluded | — |
| V3·S1 | 41 | 80 | 1 | 10 | 117 | excluded | — |
| V3·S2 | 41 | 80 | 11 | 20 | 117 | excluded | — |
| V3·S3 | 41 | 80 | 21 | 40 | 117 | −9.45 ± 1.81 | −9.77 |
| V3·S4 | 41 | 80 | 41 | 80 | 117 | −10.32 ± 1.67 | −11.25 |
| V4·S1 | 81 | 160 | 1 | 10 | 398 | −10.12 ± 1.90 | −8.70 |
| V4·S2 | 81 | 160 | 11 | 20 | 398 | −10.36 ± 1.91 | −9.90 |
| V4·S3 | 81 | 160 | 21 | 40 | 398 | −11.33 ± 1.77 | −10.88 |
| V4·S4 | 81 | 160 | 41 | 80 | 398 | −12.50 ± 1.69 | −12.20 |
| V4·S5 | 81 | 160 | 81 | 160 | 398 | −13.58 ± 1.72 | −13.88 |
| V5·S1 | 161 | 320 | 1 | 10 | 367 | −9.59 ± 2.31 | −10.30 |
| V5·S2 | 161 | 320 | 11 | 20 | 367 | −12.27 ± 2.16 | −11.34 |
| V5·S3 | 161 | 320 | 21 | 40 | 367 | −11.63 ± 1.86 | −12.19 |
| V5·S4 | 161 | 320 | 41 | 80 | 367 | −13.14 ± 1.87 | −13.34 |
| V5·S5 | 161 | 320 | 81 | 160 | 367 | −14.79 ± 1.78 | −14.84 |
| V5·S6 | 161 | 320 | 161 | 320 | 367 | −16.37 ± 1.78 | −16.73 |
| V6·S1 | 321 | 640 | 1 | 10 | 523 | −11.09 ± 2.40 | −11.84 |
| V6·S2 | 321 | 640 | 11 | 20 | 523 | −12.79 ± 2.02 | −12.76 |
| V6·S3 | 321 | 640 | 21 | 40 | 523 | −12.93 ± 1.91 | −13.50 |
| V6·S4 | 321 | 640 | 41 | 80 | 523 | −13.79 ± 1.87 | −14.50 |
| V6·S5 | 321 | 640 | 81 | 160 | 523 | −15.69 ± 1.85 | −15.82 |
| V6·S6 | 321 | 640 | 161 | 320 | 523 | −18.05 ± 1.84 | −17.54 |
| V6·S7 | 321 | 640 | 321 | 640 | 523 | −19.12 ± 1.84 | −19.61 |
| V7·S1 | 641 | 1,280 | 1 | 10 | 684 | −14.33 ± 2.00 | −13.43 |
| V7·S2 | 641 | 1,280 | 11 | 20 | 684 | −13.52 ± 2.08 | −14.24 |
| V7·S3 | 641 | 1,280 | 21 | 40 | 684 | −13.94 ± 2.04 | −14.89 |
| V7·S4 | 641 | 1,280 | 41 | 80 | 684 | −15.73 ± 2.03 | −15.76 |
| V7·S5 | 641 | 1,280 | 81 | 160 | 684 | −17.21 ± 2.03 | −16.92 |
| V7·S6 | 641 | 1,280 | 161 | 320 | 684 | −19.28 ± 1.98 | −18.44 |
| V7·S7 | 641 | 1,280 | 321 | 640 | 684 | −21.08 ± 1.96 | −20.37 |
| V7·S8 | 641 | 1,280 | 641 | 1,280 | 684 | −21.51 ± 1.96 | −22.60 |
| V8·S1 | 1,281 | 2,560 | 1 | 10 | 1,033 | −16.50 ± 2.26 | −15.02 |
| V8·S2 | 1,281 | 2,560 | 11 | 20 | 1,033 | −16.37 ± 2.37 | −15.74 |
| V8·S3 | 1,281 | 2,560 | 21 | 40 | 1,033 | −17.79 ± 2.16 | −16.30 |
| V8·S4 | 1,281 | 2,560 | 41 | 80 | 1,033 | −17.56 ± 2.06 | −17.06 |
| V8·S5 | 1,281 | 2,560 | 81 | 160 | 1,033 | −18.93 ± 2.13 | −18.07 |
| V8·S6 | 1,281 | 2,560 | 161 | 320 | 1,033 | −21.07 ± 2.07 | −19.41 |
| V8·S7 | 1,281 | 2,560 | 321 | 640 | 1,033 | −23.21 ± 2.04 | −21.15 |
| V8·S8 | 1,281 | 2,560 | 641 | 1,280 | 1,033 | −24.53 ± 2.03 | −23.29 |
| V8·S9 | 1,281 | 2,560 | 1,281 | 2,560 | 1,033 | −25.49 ± 2.03 | −25.65 |
| V9·S1 | 2,561 | 5,120 | 1 | 10 | 1,164 | −17.25 ± 2.36 | −16.68 |
| V9·S2 | 2,561 | 5,120 | 11 | 20 | 1,164 | −17.36 ± 2.77 | −17.32 |
| V9·S3 | 2,561 | 5,120 | 21 | 40 | 1,164 | −17.32 ± 2.31 | −17.82 |
| V9·S4 | 2,561 | 5,120 | 41 | 80 | 1,164 | −18.66 ± 2.22 | −18.47 |
| V9·S5 | 2,561 | 5,120 | 81 | 160 | 1,164 | −19.59 ± 2.40 | −19.35 |
| V9·S6 | 2,561 | 5,120 | 161 | 320 | 1,164 | −20.27 ± 2.36 | −20.52 |
| V9·S7 | 2,561 | 5,120 | 321 | 640 | 1,164 | −21.64 ± 2.15 | −22.06 |
| V9·S8 | 2,561 | 5,120 | 641 | 1,280 | 1,164 | −24.19 ± 2.08 | −24.00 |
| V9·S9 | 2,561 | 5,120 | 1,281 | 2,560 | 1,164 | −26.09 ± 2.06 | −26.33 |
| V9·S10 | 2,561 | 5,120 | 2,561 | 5,120 | 1,164 | −27.99 ± 2.06 | −28.86 |
| V10·S1 | 5,121 | 10,240 | 1 | 10 | 849 | −19.35 ± 2.45 | −18.38 |
| V10·S2 | 5,121 | 10,240 | 11 | 20 | 849 | excluded | — |
| V10·S3 | 5,121 | 10,240 | 21 | 40 | 849 | −17.95 ± 2.91 | −19.38 |
| V10·S4 | 5,121 | 10,240 | 41 | 80 | 849 | excluded | — |
| V10·S5 | 5,121 | 10,240 | 81 | 160 | 849 | −19.88 ± 2.27 | −20.72 |
| V10·S6 | 5,121 | 10,240 | 161 | 320 | 849 | −19.61 ± 2.24 | −21.73 |
| V10·S7 | 5,121 | 10,240 | 321 | 640 | 849 | −21.36 ± 2.32 | −23.08 |
| V10·S8 | 5,121 | 10,240 | 641 | 1,280 | 849 | −25.02 ± 2.17 | −24.82 |
| V10·S9 | 5,121 | 10,240 | 1,281 | 2,560 | 849 | −27.40 ± 2.11 | −26.96 |
| V10·S10 | 5,121 | 10,240 | 2,561 | 5,120 | 849 | −29.72 ± 2.07 | −29.47 |
| V10·S11 | 5,121 | 10,240 | 5,121 | 10,240 | 849 | −31.75 ± 2.06 | −32.12 |

#### The plateaus of the length slices

| Slice | Text, words from | Text, words to | Cells | Level ± half-width | Law | Note |
|---|---|---|---|---|---|---|
| 1 | 21 | 40 | 1 | — | — | not determined: fewer than two cells |
| 2 | 41 | 80 | 2 | −2.50 ± 1.46 | −3.64 |  |
| 3 | 81 | 160 | 5 | −5.94 ± 1.15 | −5.32 |  |
| 4 | 161 | 320 | 6 | −6.88 ± 1.27 | −7.17 |  |
| 5 | 321 | 640 | 7 | −8.46 ± 1.45 | −8.92 |  |
| 6 | 641 | 1,280 | 8 | −10.79 ± 1.69 | −10.71 |  |
| 7 | 1,281 | 2,560 | 9 | −14.12 ± 1.83 | −12.46 |  |
| 8 | 2,561 | 5,120 | 10 | −14.13 ± 1.94 | −14.28 |  |
| 9 | 5,121 | 10,240 | 9 | −15.04 ± 2.12 | −16.12 |  |

#### The cells of the grid of the number of rules and the density

| Cell | Rules from | Rules to | Density from | Density to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|---|---|
| M1·P1 | 1 | 1 | 0.000977 | 0.00195 | 107 | −0.25 ± 0.99 | −0.11 |
| M1·P2 | 1 | 1 | 0.00195 | 0.00391 | 75 | −0.77 ± 1.13 | −0.14 |
| M1·P3 | 1 | 1 | 0.00391 | 0.00781 | 105 | 0.84 ± 1.12 | −0.18 |
| M1·P4 | 1 | 1 | 0.00781 | 0.0156 | 52 | 0.35 ± 1.85 | −0.26 |
| M1·P5 | 1 | 1 | 0.0156 | 0.0312 | 50 | 1.58 ± 1.68 | −0.44 |
| M1·P6 | 1 | 1 | 0.0312 | 0.0625 | 57 | −2.15 ± 1.24 | −1.05 |
| M1·P7 | 1 | 1 | 0.0625 | 0.125 | 129 | −4.90 ± 0.90 | −2.95 |
| M1·P8 | 1 | 1 | 0.125 | 0.25 | 79 | −7.97 ± 1.56 | −5.87 |
| M1·P9 | 1 | 1 | 0.25 | 0.5 | 86 | −9.23 ± 1.03, reference | −8.96 |
| M2·P2 | 2 | 2 | 0.00195 | 0.00391 | 56 | 0.41 ± 1.47 | −0.23 |
| M2·P3 | 2 | 2 | 0.00391 | 0.00781 | 62 | −0.45 ± 1.38 | −0.27 |
| M2·P4 | 2 | 2 | 0.00781 | 0.0156 | 101 | −0.23 ± 1.17 | −0.35 |
| M2·P5 | 2 | 2 | 0.0156 | 0.0312 | 49 | −0.88 ± 1.76 | −0.52 |
| M2·P6 | 2 | 2 | 0.0312 | 0.0625 | 89 | −1.61 ± 1.19 | −1.11 |
| M2·P7 | 2 | 2 | 0.0625 | 0.125 | 80 | −3.85 ± 1.21 | −2.97 |
| M2·P8 | 2 | 2 | 0.125 | 0.25 | 88 | −6.71 ± 0.93 | −5.87 |
| M2·P9 | 2 | 2 | 0.25 | 0.5 | 63 | −7.88 ± 1.05 | −8.97 |
| M2·P10 | 2 | 2 | 0.5 | 1 | 126 | −12.63 ± 1.01 | −12.47 |
| M3·P2 | 3 | 4 | 0.00195 | 0.00391 | 35 | −0.20 ± 1.83 | −0.49 |
| M3·P3 | 3 | 4 | 0.00391 | 0.00781 | 80 | −2.22 ± 2.34 | −0.53 |
| M3·P4 | 3 | 4 | 0.00781 | 0.0156 | 50 | 0.22 ± 1.82 | −0.60 |
| M3·P5 | 3 | 4 | 0.0156 | 0.0312 | 60 | −1.14 ± 1.55 | −0.77 |
| M3·P6 | 3 | 4 | 0.0312 | 0.0625 | 83 | −1.53 ± 1.09 | −1.29 |
| M3·P7 | 3 | 4 | 0.0625 | 0.125 | 59 | −3.09 ± 1.35 | −3.02 |
| M3·P8 | 3 | 4 | 0.125 | 0.25 | 99 | −5.50 ± 0.82 | −5.89 |
| M3·P9 | 3 | 4 | 0.25 | 0.5 | 81 | −9.27 ± 0.92 | −8.97 |
| M3·P10 | 3 | 4 | 0.5 | 1 | 108 | −12.88 ± 1.12 | −12.47 |
| M3·P11 | 3 | 4 | 1 | 1 | 158 | −15.80 ± 1.11 | −15.09 |
| M4·P3 | 5 | 8 | 0.00391 | 0.00781 | 40 | −1.31 ± 1.66 | −1.32 |
| M4·P4 | 5 | 8 | 0.00781 | 0.0156 | 53 | −1.41 ± 1.46 | −1.39 |
| M4·P5 | 5 | 8 | 0.0156 | 0.0312 | 69 | 0.07 ± 1.31 | −1.52 |
| M4·P6 | 5 | 8 | 0.0312 | 0.0625 | 60 | −2.60 ± 1.07 | −1.89 |
| M4·P7 | 5 | 8 | 0.0625 | 0.125 | 97 | −3.90 ± 1.29 | −3.24 |
| M4·P8 | 5 | 8 | 0.125 | 0.25 | 120 | −4.80 ± 0.87 | −5.95 |
| M4·P9 | 5 | 8 | 0.25 | 0.5 | 164 | −8.82 ± 0.82 | −9.00 |
| M4·P10 | 5 | 8 | 0.5 | 1 | 186 | −12.49 ± 0.77 | −12.48 |
| M4·P11 | 5 | 8 | 1 | 1 | 95 | −16.39 ± 1.53 | −15.09 |
| M5·P4 | 9 | 16 | 0.00781 | 0.0156 | 28 | −2.13 ± 1.50 | −2.61 |
| M5·P5 | 9 | 16 | 0.0156 | 0.0312 | 35 | −2.03 ± 1.65 | −2.71 |
| M5·P6 | 9 | 16 | 0.0312 | 0.0625 | 52 | −2.55 ± 1.18 | −2.95 |
| M5·P7 | 9 | 16 | 0.0625 | 0.125 | 103 | −3.92 ± 0.98 | −3.77 |
| M5·P8 | 9 | 16 | 0.125 | 0.25 | 63 | −5.67 ± 1.01 | −6.08 |
| M5·P9 | 9 | 16 | 0.25 | 0.5 | 63 | −8.54 ± 0.78 | −9.04 |
| M5·P10 | 9 | 16 | 0.5 | 1 | 118 | −12.29 ± 0.85 | −12.51 |
| M5·P11 | 9 | 16 | 1 | 1 | 75 | −16.26 ± 0.92 | −15.11 |
| M6·P5 | 17 | 32 | 0.0156 | 0.0312 | 24 | −4.20 ± 1.12 | −3.74 |
| M6·P6 | 17 | 32 | 0.0312 | 0.0625 | 69 | −4.50 ± 0.86 | −3.90 |
| M6·P7 | 17 | 32 | 0.0625 | 0.125 | 74 | −4.14 ± 0.81 | −4.42 |
| M6·P8 | 17 | 32 | 0.125 | 0.25 | 93 | −5.61 ± 0.93 | −6.25 |
| M6·P9 | 17 | 32 | 0.25 | 0.5 | 108 | −8.22 ± 0.86 | −9.10 |
| M6·P10 | 17 | 32 | 0.5 | 1 | 123 | −12.07 ± 0.95 | −12.53 |
| M6·P11 | 17 | 32 | 1 | 1 | 63 | −16.39 ± 0.88 | −15.12 |
| M7·P7 | 33 | 64 | 0.0625 | 0.125 | 57 | −6.12 ± 0.91 | −5.33 |
| M7·P8 | 33 | 64 | 0.125 | 0.25 | 63 | −6.70 ± 0.93 | −6.58 |
| M7·P9 | 33 | 64 | 0.25 | 0.5 | 81 | −8.79 ± 0.78 | −9.19 |
| M7·P10 | 33 | 64 | 0.5 | 1 | 162 | −11.43 ± 0.80 | −12.56 |
| M7·P11 | 33 | 64 | 1 | 1 | 80 | −15.45 ± 0.87 | −15.14 |
| M8·P7 | 65 | 128 | 0.0625 | 0.125 | 11 | −7.15 ± 0.91 | −6.31 |
| M8·P8 | 65 | 128 | 0.125 | 0.25 | 42 | −6.52 ± 0.98 | −7.10 |
| M8·P9 | 65 | 128 | 0.25 | 0.5 | 110 | −8.68 ± 0.77 | −9.32 |
| M8·P10 | 65 | 128 | 0.5 | 1 | 94 | −11.54 ± 0.83 | −12.60 |
| M8·P11 | 65 | 128 | 1 | 1 | 78 | −15.54 ± 0.76 | −15.17 |
| M9·P8 | 129 | 256 | 0.125 | 0.25 | 24 | −7.59 ± 0.90 | −7.96 |
| M9·P9 | 129 | 256 | 0.25 | 0.5 | 58 | −8.49 ± 0.75 | −9.57 |
| M9·P10 | 129 | 256 | 0.5 | 1 | 43 | −11.38 ± 0.94 | −12.67 |
| M9·P11 | 129 | 256 | 1 | 1 | 27 | −15.74 ± 1.03 | −15.20 |

#### The plateaus of the slices of the number of rules

| Slice | Rules from | Rules to | Cells | Level ± half-width | Law | Note |
|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 8 | 0.12 ± 0.30 | 0.00 |  |
| 2 | 2 | 2 | 9 | −0.19 ± 0.64 | −0.09 |  |
| 3 | 3 | 4 | 10 | −0.52 ± 0.99 | −0.36 |  |
| 4 | 5 | 8 | 9 | −0.94 ± 0.89 | −1.16 |  |
| 5 | 9 | 16 | 8 | −1.94 ± 0.92 | −2.42 |  |
| 6 | 17 | 32 | 7 | −3.70 ± 0.73 | −3.48 |  |
| 7 | 33 | 64 | 5 | −5.35 ± 0.97 | −4.67 |  |
| 8 | 65 | 128 | 5 | −6.02 ± 0.96 | −5.81 |  |
| 9 | 129 | 256 | 4 | −6.08 ± 1.44 | −7.13 |  |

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
| Variance of the request shift, mean over the requests | 3.04 ± 0.39 |
| Requests | 5,135 |
| Trials | 1,152,598 |
| Failures | 119,630 |
| Parameters | 82 |
| Removed bins | V1·S1, V1·S2, V2·S1, V2·S2, V2·S3, V3·S1, V3·S2, V4·S1, V10·S2 |

### The variance of the request shift

The variance of the shift depends on the load:

$$\ln\sigma_j = z_j\cdot\gamma$$

- $\sigma_j$ — the standard deviation of the shift of the request $j$;
- $z_j$ — the row of the groups of the load of the request: its text length, density and number of rules;
- $\gamma$ — the parameters of the groups.

It has 24 parameters more than one variance, and $2\,\Delta\ln L$ = 719.3. The variance of the table above is the mean over the requests. A group is taken with the other two axes averaged over the requests.

| Axis | Group | From | To | Share of the requests | $\sigma^2$ |
|---|---|---|---|---|---|
| text length, words | 1 | 41 | 160 | 0.10 | 1.90 ± 0.72 |
| text length, words | 2 | 161 | 320 | 0.07 | 1.86 ± 0.51 |
| text length, words | 3 | 321 | 640 | 0.10 | 1.52 ± 0.35 |
| text length, words | 4 | 641 | 1,280 | 0.13 | 1.70 ± 0.35 |
| text length, words | 5 | 1,281 | 2,560 | 0.20 | 1.67 ± 0.28 |
| text length, words | 6 | 2,561 | 5,120 | 0.23 | 1.61 ± 0.27 |
| text length, words | 7 | 5,121 | 10,240 | 0.17 | 1.39 ± 0.24 |
| density | 1 | 0.000977 | 0.00195 | 0.02 | 0.47 ± 0.36 |
| density | 2 | 0.00195 | 0.00391 | 0.03 | 0.70 ± 0.42 |
| density | 3 | 0.00391 | 0.00781 | 0.06 | 1.24 ± 0.41 |
| density | 4 | 0.00781 | 0.0156 | 0.06 | 1.28 ± 0.39 |
| density | 5 | 0.0156 | 0.0312 | 0.06 | 1.13 ± 0.35 |
| density | 6 | 0.0312 | 0.0625 | 0.08 | 1.35 ± 0.37 |
| density | 7 | 0.0625 | 0.125 | 0.12 | 1.31 ± 0.29 |
| density | 8 | 0.125 | 0.25 | 0.13 | 1.73 ± 0.34 |
| density | 9 | 0.25 | 0.5 | 0.16 | 1.53 ± 0.27 |
| density | 10 | 0.5 | 1 | 0.18 | 2.20 ± 0.47 |
| density | 11 | 1 | 1 | 0.11 | 3.66 ± 0.96 |
| number of rules | 1 | 1 | 1 | 0.14 | 7.99 ± 1.72 |
| number of rules | 2 | 2 | 2 | 0.14 | 5.28 ± 1.03 |
| number of rules | 3 | 3 | 4 | 0.16 | 3.17 ± 0.57 |
| number of rules | 4 | 5 | 8 | 0.17 | 1.63 ± 0.33 |
| number of rules | 5 | 9 | 16 | 0.10 | 0.93 ± 0.23 |
| number of rules | 6 | 17 | 32 | 0.11 | 0.69 ± 0.16 |
| number of rules | 7 | 33 | 64 | 0.09 | 0.42 ± 0.13 |
| number of rules | 8 | 65 | 128 | 0.07 | 0.16 ± 0.05 |
| number of rules | 9 | 129 | 256 | 0.03 | 0.13 ± 0.05 |

The approximations through the groups, by the residuals in $\ln\sigma^2$, serve the eye.

| Axis | Approximation | Parameters | $\chi^2$ |
|---|---|---|---|
| text length, words | $a + b\,\log_2 v$ | $a$ = 2.34, $b$ = −0.07 | 2.3 over 7 groups |
| density | $a + b\,\log_2 p$ | $a$ = 2.18, $b$ = 0.16 | 28.0 over 11 groups |
| number of rules | $c + \frac{A}{1 + m/m_0}$ | $c$ = 0.06, $A$ = 18.68, $m_0$ = 0.73 | 8.0 over 9 groups |

### The laws

**The law of the length slices.** A two-asymptote hyperbola, chosen by the smallest QAIC among 3 forms; $\chi^2 = 43.5$ over 56 cells.

$$\eta_v(\ell) = \frac{1}{2}\left[(\kappa\,\ell + \lambda) + \mu - \sqrt{(\kappa\,\ell + \lambda - \mu)^2 + \kappa^2\omega^2}\,\right]$$

- $\eta_v(\ell)$ — the logit of a success of a rule word on its place in the slice of a text length;
- $\ell = \log_2 s$ — the binary logarithm of the word number $s$ in the answer;
- $\mu$ — the own level of the slice, the plateau of its curve at $s \to 0$, in the table of the slices.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $\kappa$ | the slope of the falling asymptote | −1.29 ± 0.10 |
| $\lambda$ | the intercept of the falling asymptote at the zero of the abscissa | 20.37 ± 1.37 |
| $\omega$ | the width of the corner | 3.91 ± 0.68 |

**The law of the levels of the slices.** A line, chosen by the smallest QAIC among 3 forms; $\chi^2 = 5.9$ over 8 slices.

$$\mu(u) = a + b\,u$$

- $\mu(u)$ — the level of the slices;
- $u = \log_2(v/20)$ — the binary logarithm of the text length $v$ counted from 20 words.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $a$ | the value of the law at the zero of the abscissa | 20.06 ± 1.77 |
| $b$ | the slope | −1.42 ± 0.23 |

**The law of the density.** A two-slope hyperbola, chosen by the smallest QAIC among 4 forms; $\chi^2 = 4.7$ over 10 bins.

$$P(x) = \mu + \beta\,(x - x_*) + \frac{\kappa}{2}\left[(x - x_*) + \sqrt{(x - x_*)^2 + \omega^2}\,\right]$$

- $P(x)$ — the contribution of the density to the logit of a success;
- $x = \log_2(p/2^{-10})$ — the binary logarithm of the density $p = m/D$ counted from $2^{-10}$.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $\mu$ | the level at the crossing of the asymptotes | 2.92 ± 2.06 |
| $\kappa$ | the change of the slope at the corner | −1.75 ± 0.78 |
| $x_*$ | the abscissa of the corner | 6.77 ± 0.76 |
| $\omega$ | the width of the corner | 2.11 ± 1.74 |
| $\beta$ | the slope of the left asymptote | 0.42 ± 0.25 |

**The law of the number of rules.** A line, chosen by the smallest QAIC among 3 forms; $\chi^2 = 6.5$ over 8 bins.

$$M(x) = a + b\,x$$

- $M(x)$ — the contribution of the number of rules to the logit of a success;
- $x = \log_2 m$ — the binary logarithm of the number of rules $m$.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $a$ | the value of the law at the zero of the abscissa | −0.75 ± 0.48 |
| $b$ | the slope | −0.44 ± 0.05 |

**The law of the rule number.** A slanted hyperbola, chosen by the smallest QAIC among 3 forms; $\chi^2 = 4.5$ over 8 bins.

$$R(x) = \mu + \frac{\kappa}{2}\left[(x - x_*) + \sqrt{(x - x_*)^2 + \omega^2}\,\right]$$

- $R(x)$ — the contribution of the rule number to the logit of a success;
- $x = \log_2 r$ — the binary logarithm of the number $r$ of the rule in the list.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $\mu$ | the level | 0.09 ± 0.22 |
| $\kappa$ | the slope of the falling asymptote | −0.51 ± 0.04 |
| $x_*$ | the abscissa of the corner | 3.29 ± 0.23 |
| $\omega$ | the width of the corner | 0.57 ± 0.65 |

### The level

$$\alpha = \mu_0 + \mu_P + \lambda_M + \lambda_R$$

- $\alpha$ — the level of the quantity, the logit at the zero point of the loads;
- $\mu_0$ — the law of the levels of the slices at 20 words;
- $\mu_P$ — the law of the density at $p = 2^{-10}$;
- $\lambda_M$ — the law of the number of rules at one rule;
- $\lambda_R$ — the law of the rule number at the first rule of the list.

| Term | Value ± half-width |
|---|---|
| $\alpha$ | 19.19 ± 1.79 |
| $\mu_0$ | 20.06 ± 1.77 |
| $\mu_P$ | −0.20 ± 0.52 |
| $\lambda_M$ | −0.75 ± 0.48 |
| $\lambda_R$ | 0.08 ± 0.21 |

### The capacities

| Capacity | q | By the law | By the bins |
|---|---|---|---|
| instruction capacity, rules | 0.5 | 36.6 (33.0–40.7) | 35.5 |
| fatigue capacity, words | 0.5 | 18,537 (14,047–24,462), continuation of the law | - |

The instruction capacity is the number of rules at which the price of the list of rules, the number of rules and the rule numbers together, spends the level. The fatigue capacity is the word at which the full law of the length grid spends it, on a text of the same length.

### The bins after the correction

#### The cells of the length grid

| Cell | Text from | Text to | Word from | Word to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|---|---|
| V1·S1 | 1 | 20 | 1 | 10 | 10 | excluded | — |
| V1·S2 | 1 | 20 | 11 | 20 | 10 | excluded | — |
| V2·S1 | 21 | 40 | 1 | 10 | 22 | excluded | — |
| V2·S2 | 21 | 40 | 11 | 20 | 27 | excluded | — |
| V2·S3 | 21 | 40 | 21 | 40 | 27 | excluded | — |
| V3·S1 | 41 | 80 | 1 | 10 | 114 | excluded | — |
| V3·S2 | 41 | 80 | 11 | 20 | 113 | excluded | — |
| V3·S3 | 41 | 80 | 21 | 40 | 117 | −6.59 ± 2.77 | −7.00 |
| V3·S4 | 41 | 80 | 41 | 80 | 117 | −8.34 ± 2.20 | −8.08 |
| V4·S1 | 81 | 160 | 1 | 10 | 387 | excluded | — |
| V4·S2 | 81 | 160 | 11 | 20 | 389 | −6.75 ± 1.96 | −6.51 |
| V4·S3 | 81 | 160 | 21 | 40 | 393 | −7.53 ± 1.93 | −7.42 |
| V4·S4 | 81 | 160 | 41 | 80 | 398 | −8.33 ± 1.73 | −8.43 |
| V4·S5 | 81 | 160 | 81 | 160 | 398 | −9.28 ± 1.72 | −9.43 |
| V5·S1 | 161 | 320 | 1 | 10 | 339 | −8.03 ± 1.82 | −6.92 |
| V5·S2 | 161 | 320 | 11 | 20 | 351 | −6.56 ± 2.29 | −7.68 |
| V5·S3 | 161 | 320 | 21 | 40 | 359 | −7.76 ± 1.77 | −8.29 |
| V5·S4 | 161 | 320 | 41 | 80 | 363 | −9.02 ± 1.71 | −9.06 |
| V5·S5 | 161 | 320 | 81 | 160 | 367 | −10.14 ± 1.70 | −9.97 |
| V5·S6 | 161 | 320 | 161 | 320 | 366 | −11.10 ± 1.69 | −10.91 |
| V6·S1 | 321 | 640 | 1 | 10 | 482 | −7.73 ± 1.41 | −7.67 |
| V6·S2 | 321 | 640 | 11 | 20 | 482 | −7.06 ± 1.51 | −8.25 |
| V6·S3 | 321 | 640 | 21 | 40 | 511 | −8.87 ± 1.66 | −8.76 |
| V6·S4 | 321 | 640 | 41 | 80 | 514 | −9.46 ± 1.67 | −9.42 |
| V6·S5 | 321 | 640 | 81 | 160 | 518 | −10.51 ± 1.69 | −10.23 |
| V6·S6 | 321 | 640 | 161 | 320 | 521 | −11.45 ± 1.71 | −11.16 |
| V6·S7 | 321 | 640 | 321 | 640 | 522 | −12.22 ± 1.71 | −12.13 |
| V7·S1 | 641 | 1,280 | 1 | 10 | 587 | −8.83 ± 1.64 | −8.83 |
| V7·S2 | 641 | 1,280 | 11 | 20 | 571 | −8.99 ± 1.72 | −9.25 |
| V7·S3 | 641 | 1,280 | 21 | 40 | 619 | −9.39 ± 1.68 | −9.61 |
| V7·S4 | 641 | 1,280 | 41 | 80 | 661 | −10.36 ± 1.70 | −10.09 |
| V7·S5 | 641 | 1,280 | 81 | 160 | 669 | −11.12 ± 1.70 | −10.74 |
| V7·S6 | 641 | 1,280 | 161 | 320 | 678 | −11.71 ± 1.70 | −11.54 |
| V7·S7 | 641 | 1,280 | 321 | 640 | 673 | −12.41 ± 1.71 | −12.49 |
| V7·S8 | 641 | 1,280 | 641 | 1,280 | 652 | −12.87 ± 1.71 | −13.43 |
| V8·S1 | 1,281 | 2,560 | 1 | 10 | 664 | −10.86 ± 1.73 | −10.65 |
| V8·S2 | 1,281 | 2,560 | 11 | 20 | 670 | −10.38 ± 1.75 | −10.90 |
| V8·S3 | 1,281 | 2,560 | 21 | 40 | 772 | −11.14 ± 1.73 | −11.11 |
| V8·S4 | 1,281 | 2,560 | 41 | 80 | 870 | −11.42 ± 1.73 | −11.40 |
| V8·S5 | 1,281 | 2,560 | 81 | 160 | 940 | −12.21 ± 1.73 | −11.82 |
| V8·S6 | 1,281 | 2,560 | 161 | 320 | 986 | −12.66 ± 1.73 | −12.37 |
| V8·S7 | 1,281 | 2,560 | 321 | 640 | 1,005 | −13.12 ± 1.73 | −13.08 |
| V8·S8 | 1,281 | 2,560 | 641 | 1,280 | 1,002 | −13.47 ± 1.73 | −13.95 |
| V8·S9 | 1,281 | 2,560 | 1,281 | 2,560 | 980 | −14.12 ± 1.74 | −14.86 |
| V9·S1 | 2,561 | 5,120 | 1 | 10 | 543 | −12.43 ± 1.78 | −11.82 |
| V9·S2 | 2,561 | 5,120 | 11 | 20 | 548 | −11.24 ± 1.83 | −12.01 |
| V9·S3 | 2,561 | 5,120 | 21 | 40 | 720 | −11.86 ± 1.78 | −12.17 |
| V9·S4 | 2,561 | 5,120 | 41 | 80 | 815 | −12.44 ± 1.77 | −12.39 |
| V9·S5 | 2,561 | 5,120 | 81 | 160 | 923 | −12.99 ± 1.76 | −12.68 |
| V9·S6 | 2,561 | 5,120 | 161 | 320 | 990 | −13.49 ± 1.76 | −13.09 |
| V9·S7 | 2,561 | 5,120 | 321 | 640 | 1,083 | −13.74 ± 1.76 | −13.65 |
| V9·S8 | 2,561 | 5,120 | 641 | 1,280 | 1,123 | −14.04 ± 1.75 | −14.36 |
| V9·S9 | 2,561 | 5,120 | 1,281 | 2,560 | 1,115 | −14.70 ± 1.75 | −15.23 |
| V9·S10 | 2,561 | 5,120 | 2,561 | 5,120 | 1,045 | −15.82 ± 1.75 | −16.13 |
| V10·S1 | 5,121 | 10,240 | 1 | 10 | 269 | −12.68 ± 2.28 | −12.30 |
| V10·S2 | 5,121 | 10,240 | 11 | 20 | 273 | excluded | — |
| V10·S3 | 5,121 | 10,240 | 21 | 40 | 401 | −12.87 ± 2.08 | −12.61 |
| V10·S4 | 5,121 | 10,240 | 41 | 80 | 484 | −11.51 ± 2.52 | −12.79 |
| V10·S5 | 5,121 | 10,240 | 81 | 160 | 596 | −13.05 ± 1.96 | −13.06 |
| V10·S6 | 5,121 | 10,240 | 161 | 320 | 672 | −13.33 ± 1.93 | −13.42 |
| V10·S7 | 5,121 | 10,240 | 321 | 640 | 748 | −13.66 ± 1.86 | −13.92 |
| V10·S8 | 5,121 | 10,240 | 641 | 1,280 | 798 | −14.28 ± 1.81 | −14.57 |
| V10·S9 | 5,121 | 10,240 | 1,281 | 2,560 | 807 | −15.45 ± 1.76 | −15.38 |
| V10·S10 | 5,121 | 10,240 | 2,561 | 5,120 | 769 | −16.92 ± 1.75 | −16.32 |
| V10·S11 | 5,121 | 10,240 | 5,121 | 10,240 | 648 | −18.26 ± 1.75 | −17.25 |

#### The levels of the length slices

| Slice | Text, words from | Text, words to | Cells | Level ± half-width | Law | Note |
|---|---|---|---|---|---|---|
| 1 | 41 | 80 | 2 | −0.50 ± 14.49 | −2.77 |  |
| 2 | 81 | 160 | 4 | −2.90 ± 3.78 | −3.98 |  |
| 3 | 161 | 320 | 6 | −5.50 ± 1.46 | −5.40 |  |
| 4 | 321 | 640 | 7 | −6.44 ± 1.10 | −6.70 |  |
| 5 | 641 | 1,280 | 8 | −7.84 ± 0.74 | −8.12 |  |
| 6 | 1,281 | 2,560 | 9 | −9.86 ± 0.62 | −9.50 |  |
| 7 | 2,561 | 5,120 | 10 | −11.14 ± 0.61 | −10.84 |  |
| 8 | 5,121 | 10,240 | 10 | −11.65 ± 0.81 | −12.29 |  |

#### The density

| Bin | Density from | Density to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 0.000977 | 0.00195 | 107 | −0.39 ± 0.56 | 0.09 |
| 2 | 0.00195 | 0.00391 | 166 | 0.79 ± 0.45 | 0.52 |
| 3 | 0.00391 | 0.00781 | 287 | 0.89 ± 0.49 | 0.90 |
| 4 | 0.00781 | 0.0156 | 284 | 1.26 ± 0.54 | 1.20 |
| 5 | 0.0156 | 0.0312 | 287 | 1.39 ± 0.56 | 1.44 |
| 6 | 0.0312 | 0.0625 | 410 | 1.47 ± 0.53 | 1.54 |
| 7 | 0.0625 | 0.125 | 610 | 1.46 ± 0.49 | 1.41 |
| 8 | 0.125 | 0.25 | 671 | 0.93 ± 0.50 | 0.95 |
| 9 | 0.25 | 0.5 | 814 | 0.20 ± 0.52, reference | 0.16 |
| 10 | 0.5 | 1 | 960 | −0.87 ± 0.58 | −0.91 |
| 11 | 1 | 1 | 576 | −1.77 ± 0.63 | −1.73 |

#### The number of rules

| Bin | Rules from | Rules to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 1 | 1 | 740 | 0.75 ± 0.48, reference | 0.00 |
| 2 | 2 | 2 | 714 | −0.10 ± 0.24 | −0.44 |
| 3 | 3 | 4 | 813 | −0.87 ± 0.21 | −0.83 |
| 4 | 5 | 8 | 884 | −1.32 ± 0.21 | −1.24 |
| 5 | 9 | 16 | 537 | −1.74 ± 0.23 | −1.69 |
| 6 | 17 | 32 | 554 | −2.11 ± 0.25 | −2.09 |
| 7 | 33 | 64 | 443 | −2.67 ± 0.31 | −2.50 |
| 8 | 65 | 128 | 335 | −2.94 ± 0.31 | −2.92 |
| 9 | 129 | 256 | 152 | −3.16 ± 0.33 | −3.34 |

#### The rule number

| Bin | Rule number from | Rule number to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 1 | 1 | 5,155 | −0.08 ± 0.21, reference | 0.00 |
| 2 | 2 | 2 | 4,419 | −0.11 ± 0.15 | −0.01 |
| 3 | 3 | 4 | 3,714 | −0.03 ± 0.09 | −0.01 |
| 4 | 5 | 8 | 2,904 | 0.02 ± 0.11 | −0.04 |
| 5 | 9 | 16 | 2,021 | −0.27 ± 0.14 | −0.23 |
| 6 | 17 | 32 | 1,484 | −0.63 ± 0.11 | −0.66 |
| 7 | 33 | 64 | 930 | −1.14 ± 0.11 | −1.14 |
| 8 | 65 | 128 | 487 | −1.65 ± 0.12 | −1.63 |
| 9 | 129 | 256 | 152 | −2.08 ± 0.14 | −2.10 |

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
| Variance of the request shift, mean over the requests | 6.08 ± 1.00 |
| Requests | 4,571 |
| Trials | 10,212,207 |
| Failures | 76,562 |
| Parameters | 34 |
| Removed bins | text length 1, text length 2 |

### The variance of the request shift

The variance of the shift depends on the load:

$$\ln\sigma_j = z_j\cdot\gamma$$

- $\sigma_j$ — the standard deviation of the shift of the request $j$;
- $z_j$ — the row of the groups of the load of the request: its text length, density and number of rules;
- $\gamma$ — the parameters of the groups.

It has 22 parameters more than one variance, and $2\,\Delta\ln L$ = 1315.6. The variance of the table above is the mean over the requests. A group is taken with the other two axes averaged over the requests.

| Axis | Group | From | To | Share of the requests | $\sigma^2$ |
|---|---|---|---|---|---|
| text length, words | 1 | 41 | 320 | 0.11 | 6.62 ± 1.80 |
| text length, words | 2 | 321 | 640 | 0.09 | 3.98 ± 1.09 |
| text length, words | 3 | 641 | 1,280 | 0.13 | 2.60 ± 0.50 |
| text length, words | 4 | 1,281 | 2,560 | 0.23 | 1.50 ± 0.19 |
| text length, words | 5 | 2,561 | 5,120 | 0.25 | 1.07 ± 0.13 |
| text length, words | 6 | 5,121 | 10,240 | 0.19 | 0.96 ± 0.13 |
| density | 1 | 0.000977 | 0.00195 | 0.02 | 0.44 ± 0.19 |
| density | 2 | 0.00195 | 0.00391 | 0.04 | 0.67 ± 0.21 |
| density | 3 | 0.00391 | 0.00781 | 0.06 | 1.07 ± 0.26 |
| density | 4 | 0.00781 | 0.0156 | 0.06 | 1.50 ± 0.34 |
| density | 5 | 0.0156 | 0.0312 | 0.06 | 1.63 ± 0.37 |
| density | 6 | 0.0312 | 0.0625 | 0.09 | 1.61 ± 0.30 |
| density | 7 | 0.0625 | 0.125 | 0.13 | 1.51 ± 0.26 |
| density | 8 | 0.125 | 0.25 | 0.15 | 1.77 ± 0.31 |
| density | 9 | 0.25 | 0.5 | 0.18 | 2.14 ± 0.32 |
| density | 10 | 0.5 | 1 | 0.21 | 2.90 ± 0.56 |
| number of rules | 1 | 1 | 1 | 0.16 | 6.76 ± 1.11 |
| number of rules | 2 | 2 | 2 | 0.15 | 4.73 ± 0.86 |
| number of rules | 3 | 3 | 4 | 0.14 | 3.64 ± 0.54 |
| number of rules | 4 | 5 | 8 | 0.17 | 2.38 ± 0.34 |
| number of rules | 5 | 9 | 16 | 0.10 | 0.95 ± 0.19 |
| number of rules | 6 | 17 | 32 | 0.11 | 0.57 ± 0.14 |
| number of rules | 7 | 33 | 64 | 0.08 | 0.29 ± 0.08 |
| number of rules | 8 | 65 | 128 | 0.06 | 0.18 ± 0.05 |
| number of rules | 9 | 129 | 256 | 0.03 | 0.13 ± 0.05 |

The approximations through the groups, by the residuals in $\ln\sigma^2$, serve the eye.

| Axis | Approximation | Parameters | $\chi^2$ |
|---|---|---|---|
| text length, words | $c + \frac{A}{1 + v/v_0}$ | $c$ = 0.67, $A$ = 14.37, $v_0$ = 133.94 | 3.3 over 6 groups |
| density | $a + b\,\log_2 p$ | $a$ = 2.58, $b$ = 0.21 | 16.4 over 10 groups |
| number of rules | $c + \frac{A}{1 + m/m_0}$ | $c$ = 0.03, $A$ = 12.45, $m_0$ = 1.31 | 11.3 over 9 groups |

### The laws

The laws run through the bins without the poorly determined ones; a bin weighs $1/(\sigma_i^2 + \tau^2)$, its own variance and the scatter of the bins around the law, and the errors are carried by the full covariance of the bins.

**The law of the length.** A line, chosen by the smallest QAIC among 3 forms; $\chi^2 = 31.9$ over 8 bins.

$$V(u) = a + b\,u$$

- $V(u)$ — the contribution of the text length to the logit of no misfire;
- $u = \log_2(v/20)$ — the binary logarithm of the text length $v$ counted from 20 words.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $a$ | the value of the law at the zero of the abscissa | 11.53 ± 0.63 |
| $b$ | the slope | −0.71 ± 0.09 |

**The law of the share of the answer.** An exponential, chosen by the smallest QAIC among 2 forms; $\chi^2 = 9.7$ over 9 bins.

$$Q(q) = c + A\,e^{-q/\tau}$$

- $Q(q)$ — the contribution of the share of the answer to the logit of no misfire;
- $q = s/v$ — the share of the answer already written.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $c$ | the level far from the zero of the abscissa | −0.23 ± 0.20 |
| $A$ | the change from the zero of the abscissa | 1.13 ± 0.19 |
| $\tau$ | the length of the decay | 0.62 ± 0.23 |

A fall of 0.90 over the whole answer.

**The law of the density.** A logarithm plus a line, chosen by the smallest QAIC among 4 forms; $\chi^2 = 11.4$ over 9 bins.

$$P(x) = a + b\,x + c\,p$$

- $P(x)$ — the contribution of the density to the logit of no misfire;
- $x = \log_2(p/2^{-10})$ — the binary logarithm of the density $p = m/D$ counted from $2^{-10}$, and $p$ the density itself.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $a$ | the value of the law at the zero of the abscissa | 0.87 ± 0.25 |
| $b$ | the coefficient of the logarithm of the load | 0.02 ± 0.04 |
| $c$ | the coefficient of the load | −3.22 ± 0.49 |

**The law of the number of rules.** A line, chosen by the smallest QAIC among 3 forms; $\chi^2 = 7.0$ over 8 bins.

$$M(x) = a + b\,x$$

- $M(x)$ — the contribution of the number of rules to the logit of no misfire;
- $x = \log_2 m$ — the binary logarithm of the number of rules $m$.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $a$ | the value of the law at the zero of the abscissa | −0.02 ± 0.28 |
| $b$ | the slope | −0.52 ± 0.03 |

### The level

$$\alpha_F = V(20) + Q(0) + \delta_P + M(1)$$

- $\alpha_F$ — the level of the quantity, the logit at the zero point of the loads;
- $V(20)$ — the law of the length at 20 words;
- $Q(0)$ — the law of the share of the answer at its start;
- $\delta_P$ — the maximum of the law of the density;
- $M(1)$ — the law of the number of rules at one rule.

| Term | Value ± half-width |
|---|---|
| $\alpha_F$ | 13.32 ± 0.71 |
| $V(20)$ | 11.53 ± 0.63 |
| $Q(0)$ | 0.90 ± 0.10 |
| $\delta_P$ | 0.92 ± 0.14 |
| $M(1)$ | −0.02 ± 0.28 |

The maximum of the law of the density stands at the density 0.0104. The edge of the measured area: 256 rules and 10,240 words.

### The capacities

| Capacity | q | By the law | By the bins |
|---|---|---|---|
| instruction capacity, rules | 0.5 | 5.4·10⁷ (1.3·10⁷–2.3·10⁸), continuation of the law | at least 256, reserve left 9.94 |
| fatigue capacity, words | 0.5 | 4.0·10⁶ (1.7·10⁶–9.6·10⁶), continuation of the law | - |

The instruction capacity is the number of rules at the zero point. The fatigue capacity is the number of the last word of a text of the same length at the zero point.

### The bins after the correction

#### The text length

| Bin | Text, words from | Text, words to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 1 | 20 | 7 | excluded | — |
| 2 | 21 | 40 | 18 | excluded | — |
| 3 | 41 | 80 | 59 | 1.73 ± 2.47 | −1.40 |
| 4 | 81 | 160 | 226 | 1.66 ± 1.59 | −2.08 |
| 5 | 161 | 320 | 232 | −2.30 ± 0.57 | −2.77 |
| 6 | 321 | 640 | 392 | −3.95 ± 0.55 | −3.45 |
| 7 | 641 | 1,280 | 616 | −4.43 ± 0.63 | −4.12 |
| 8 | 1,281 | 2,560 | 1,033 | −5.07 ± 0.66 | −4.78 |
| 9 | 2,561 | 5,120 | 1,164 | −5.38 ± 0.68 | −5.47 |
| 10 | 5,121 | 10,240 | 849 | −5.81 ± 0.70 | −6.16 |

#### The share of the answer

| Bin | Share from | Share to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 0 | 0.1 | 4,568 | −0.17 ± 0.03 | −0.09 |
| 2 | 0.1 | 0.2 | 4,568 | −0.11 ± 0.06 | −0.24 |
| 3 | 0.2 | 0.3 | 4,426 | −0.37 ± 0.08 | −0.37 |
| 4 | 0.3 | 0.4 | 4,271 | −0.53 ± 0.09 | −0.49 |
| 5 | 0.4 | 0.5 | 4,127 | −0.60 ± 0.09 | −0.58 |
| 6 | 0.5 | 0.6 | 4,008 | −0.69 ± 0.09 | −0.66 |
| 7 | 0.6 | 0.7 | 3,920 | −0.73 ± 0.10 | −0.73 |
| 8 | 0.7 | 0.8 | 3,865 | −0.77 ± 0.09 | −0.79 |
| 9 | 0.8 | 0.9 | 3,822 | −0.83 ± 0.09 | −0.84 |
| 10 | 0.9 | 1 | 3,758 | −0.90 ± 0.10, reference | −0.88 |

#### The density

| Bin | Density from | Density to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 0.000977 | 0.00195 | 107 | −0.39 ± 0.30 | −0.05 |
| 2 | 0.00195 | 0.00391 | 166 | −0.15 ± 0.22 | −0.02 |
| 3 | 0.00391 | 0.00781 | 287 | 0.12 ± 0.22 | −0.01 |
| 4 | 0.00781 | 0.0156 | 284 | 0.30 ± 0.20 | −0.00 |
| 5 | 0.0156 | 0.0312 | 287 | 0.29 ± 0.17 | −0.01 |
| 6 | 0.0312 | 0.0625 | 410 | −0.13 ± 0.14 | −0.05 |
| 7 | 0.0625 | 0.125 | 610 | −0.24 ± 0.12 | −0.15 |
| 8 | 0.125 | 0.25 | 671 | −0.53 ± 0.12 | −0.35 |
| 9 | 0.25 | 0.5 | 814 | −0.92 ± 0.14, reference | −0.76 |
| 10 | 0.5 | 1 | 960 | −1.54 ± 0.20 | −1.60 |

#### The number of rules

| Bin | Rules from | Rules to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 1 | 1 | 740 | 0.02 ± 0.28, reference | 0.00 |
| 2 | 2 | 2 | 714 | −0.32 ± 0.14 | −0.52 |
| 3 | 3 | 4 | 655 | −0.45 ± 0.15 | −0.93 |
| 4 | 5 | 8 | 789 | −1.53 ± 0.18 | −1.41 |
| 5 | 9 | 16 | 462 | −2.38 ± 0.19 | −1.98 |
| 6 | 17 | 32 | 491 | −2.80 ± 0.19 | −2.43 |
| 7 | 33 | 64 | 363 | −3.27 ± 0.19 | −2.92 |
| 8 | 65 | 128 | 257 | −3.38 ± 0.20 | −3.38 |
| 9 | 129 | 256 | 125 | −3.38 ± 0.21 | −3.97 |

![F: V after correction](figures/F/V-after-correction.png)

![F: answer share after correction](figures/F/answer-share-after-correction.png)

![F: P after correction](figures/F/P-after-correction.png)

![F: M after correction](figures/F/M-after-correction.png)

![F: spread V](figures/F/spread-V.png)

![F: spread P](figures/F/spread-P.png)

![F: spread M](figures/F/spread-M.png)
