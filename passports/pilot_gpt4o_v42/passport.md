# Passport of `gpt-4o-2024-08-06`

## How this passport was made

| Condition | Value |
|---|---|
| Model | `gpt-4o-2024-08-06`, provider openai |
| Points purchased | from 2026-10-28 to 2026-12-27 |
| Passport built | 2026-12-27 by IEC 0.2.11 |
| Points | 4,083: 4,041 answered, 42 with a failed call |
| Tokens | 20,849,049 of the prompts, 31,482,209 of the answers |
| Cost | the tariff is not recorded |
| Trials | 16,481,880 of synchronization, 2,244,160 of replacements, 10,611,196 of background |
| Generation | temperature 0, top-p 1, seed 20260907, at most 16,384 tokens of an answer |
| Context window | 128,000 tokens |
| Tokenizer | gpt-4o |
| Protocol | 0.2 |
| Vocabulary | `v1_intersection`, sha256:5a91097540bec658… |
| Measurement | `pilot_gpt4o_v42` |
| License | the passport and the data: CC BY 4.0, except the answers of the model: they may be used for checks and research, not to develop models that compete with OpenAI; the code: MIT |

The method is described in `docs/05-passport-model.md` of the repository.

## The main capacities

The instruction capacity is how many rules the model holds: at this number of rules the quality falls to one half. The fatigue capacity is how many words of the answer it holds: at this word the quality falls to one half.

|  | Instruction capacity, rules | Fatigue capacity, words |
|---|---|---|
| Synchronization: a word stands on its place | 527 ± 295 \* | 119,802 ± 83,450 \* |
| Replacements: a rule word is replaced correctly | 395 ± 981 \* | 63,987 ± 49,150 \* |
| Background: no false replacements | 42,313 ± 52,841 \* | (2.1 ± 12.0)·10¹⁰ \* |

\* The number is obtained by extrapolation of the law. The matrix computations are performed with the BLAS library in a single thread. An error larger than the number means that the capacity is known only roughly; its 95% interval stands in the section of the quantity.

## The standard stress test

The point of 50%: the task at which the combined error of the last word reaches one half for the median request.

| Quantity | Value |
|---|---|
| Text length, words | 3124 ± 419 |
| Number of rules | 62.5 ± 8.4 |
| Combined error of the last word, % | 50 |
| Combined error over the text for the median request, % | 28.7 ± 1.7 |

The errors at the point and the influence of the loads, by the kinds of errors. The errors of the background stand over the 100 errors; the influence is per 100 errors of the kind at the last word.

|  | Synchronization | Replacements | Background |
|---|---|---|---|
| Share of 100 errors at the point | 99.9 ± 0.1 | 0.1 ± 0.1 | 1.2 ± 0.6 |
| Errors over the text, % | 28.6 ± 1.7 | 0.0 ± 0.0 | 1.0 ± 0.4 |
| Influence of length | 40.6 ± 7.9 | 66.4 ± 11.2 | 35.2 ± 7.6 |
| Influence of density | 19.8 ± 8.4 | 33.3 ± 11.2 | 12.7 ± 2.7 |
| Influence of the number of rules | 39.6 ± 8.4 | 0.3 ± 2.5 | 52.1 ± 7.8 |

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
| Method | the logit without the shift of a request: the shift did not converge, and the numbers are not comparable with other measurements |
| Variance of the request shift, common to all requests | none |
| Requests | 3,796 |
| Trials | 16,481,880 |
| Failures | 4,518,153 |
| Parameters | 118 |
| Removed bins | V1·S1, V1·S2, V2·S3, V3·S1, V3·S2, V3·S3, V3·S4, M1·P1, M1·P2, M1·P4, M2·P3, M2·P4, M2·P7, M2·P9, M3·P3, M3·P8, M4·P8, M5·P6, M6·P5, M6·P6, M6·P7 |

### The laws of the length grid

**The law of the length slices.** A slanted hyperbola, chosen by the smallest QAIC among 3 forms; $\chi^2 = 11.5$ over 58 cells.

$$\eta_v(\ell) = \mu + \frac{\kappa}{2}\left[(\ell - x_*) + \sqrt{(\ell - x_*)^2 + \omega^2}\,\right]$$

- $\eta_v(\ell)$ — the logit of a success of a word on its place in the slice of a text length;
- $\ell = \log_2 s$ — the binary logarithm of the word number $s$ in the answer;
- $\mu$ — the own level of the slice, the plateau of its curve at $s \to 0$, in the table of the slices.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $\kappa$ | the slope of the falling asymptote | −0.87 ± 0.12 |
| $x_*$ | the abscissa of the corner | 8.86 ± 0.21 |
| $\omega$ | the width of the corner | 0.44 ± 0.38 |

**The law of the plateau.** A line, chosen by the smallest QAIC among 3 forms; $\chi^2 = 8.3$ over 8 slices.

$$\mu(u) = a + b\,u$$

- $\mu(u)$ — the plateau of the length slices;
- $u = \log_2(v/20)$ — the binary logarithm of the text length $v$ counted from 20 words.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $a$ | the value of the law at the zero of the abscissa | 5.67 ± 1.40 |
| $b$ | the slope | −0.19 ± 0.16 |

### The laws of the grid of the number of rules and the density

**The law of the slices of the number of rules.** A two-asymptote hyperbola with a falling line shared by the slices, chosen by the smallest QAIC among 2 forms; $\chi^2 = 67.9$ over 52 cells.

$$\eta_m(x) = \frac{1}{2}\left[(\kappa\,x + \lambda) + \mu - \sqrt{(\kappa\,x + \lambda - \mu)^2 + \kappa^2\omega^2}\,\right]$$

- $\eta_m(x)$ — the logit of the contribution of the number of rules and the density, relative to the reference cell;
- $x = \log_2(p/2^{-10})$ — the binary logarithm of the density $p = m/D$ counted from $2^{-10}$;
- $\mu$ — the own plateau of the slice of the number of rules, the level at the vanishing density, in the table of the slices.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $\kappa$ | the slope of the falling asymptote | −2.24 ± 0.38 |
| $\lambda$ | the intercept of the falling asymptote at the zero of the abscissa | 19.00 ± 3.63 |
| $\omega$ | the width of the corner | 1.04 ± 0.54 |

**The law of the number of rules.** A binary exponential, chosen by the smallest QAIC among 3 forms; $\chi^2 = 8.4$ over 8 slices.

$$M(x) = \mu - A\cdot 2^{\gamma x}$$

- $M(x)$ — the plateau of the slices of the number of rules;
- $x = \log_2 m$ — the binary logarithm of the number of rules $m$.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $\mu$ | the level | 4.72 ± 1.77 |
| $A$ | the amplitude of the change | 1.03 ± 1.18 |
| $\gamma$ | the exponent of the change per unit of the abscissa | 0.37 ± 0.18 |

### The level

$$\alpha = \delta_{VS} + \delta_M$$

- $\alpha$ — the level of the quantity, the logit at the zero point of the loads;
- $\delta_{VS}$ — the shift of the length grid: the law of the plateaus at the zero of its axis;
- $\delta_M$ — the shift of the grid of the number of rules and the density: the law of the plateaus of the slices at one rule.

| Term | Value ± half-width |
|---|---|
| $\alpha$ | 9.36 ± 1.49 |
| $\delta_{VS}$ | 5.67 ± 1.40 |
| $\delta_M$ | 3.68 ± 0.92 |

### The capacities

| Capacity | q | By the law | By the bins |
|---|---|---|---|
| instruction capacity, rules | 0.5 | 527 (301–922), continuation of the law | at least 256, reserve left 3.41 |
| fatigue capacity, words | 0.5 | 1.2·10⁵ (59,696–2.4·10⁵), continuation of the law | - |

The instruction capacity is the number of rules at which the law of the number of rules, the law of the plateaus of the slices of the grid of the number of rules and the density, brings the logit to zero, and next to it the walk along those plateaus; by the law it is none when that law does not fall over its slices within its 95% interval, and more than 10¹² when its root lies past 2⁴⁰ rules. The fatigue capacity is the word at which the full law of the length grid at one rule and the vanishing density reaches zero, on a text of the same length: by the curve of the law, as for $H$.

### The bins after the correction

#### The cells of the length grid

| Cell | Text from | Text to | Word from | Word to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|---|---|
| V1·S1 | 1 | 20 | 1 | 10 | 9 | excluded | — |
| V1·S2 | 1 | 20 | 11 | 20 | 9 | excluded | — |
| V2·S1 | 21 | 40 | 1 | 10 | 25 | −1.34 ± 1.11 | −0.20 |
| V2·S2 | 21 | 40 | 11 | 20 | 25 | −1.34 ± 1.11 | −0.20 |
| V2·S3 | 21 | 40 | 21 | 40 | 25 | excluded | — |
| V3·S1 | 41 | 80 | 1 | 10 | 43 | excluded | — |
| V3·S2 | 41 | 80 | 11 | 20 | 43 | excluded | — |
| V3·S3 | 41 | 80 | 21 | 40 | 43 | excluded | — |
| V3·S4 | 41 | 80 | 41 | 80 | 43 | excluded | — |
| V4·S1 | 81 | 160 | 1 | 10 | 85 | −0.43 ± 1.43 | −0.57 |
| V4·S2 | 81 | 160 | 11 | 20 | 85 | −0.43 ± 1.43 | −0.58 |
| V4·S3 | 81 | 160 | 21 | 40 | 85 | −0.43 ± 1.43 | −0.58 |
| V4·S4 | 81 | 160 | 41 | 80 | 85 | −0.43 ± 1.43 | −0.58 |
| V4·S5 | 81 | 160 | 81 | 160 | 85 | −0.33 ± 1.41 | −0.59 |
| V5·S1 | 161 | 320 | 1 | 10 | 170 | 2.00 ± 1.53 | −0.76 |
| V5·S2 | 161 | 320 | 11 | 20 | 170 | 2.00 ± 1.53 | −0.77 |
| V5·S3 | 161 | 320 | 21 | 40 | 170 | 2.00 ± 1.53 | −0.77 |
| V5·S4 | 161 | 320 | 41 | 80 | 170 | 1.92 ± 1.46 | −0.77 |
| V5·S5 | 161 | 320 | 81 | 160 | 170 | 1.86 ± 1.41 | −0.78 |
| V5·S6 | 161 | 320 | 161 | 320 | 170 | 1.72 ± 1.35 | −0.80 |
| V6·S1 | 321 | 640 | 1 | 10 | 289 | −1.48 ± 1.25 | −0.95 |
| V6·S2 | 321 | 640 | 11 | 20 | 289 | −1.48 ± 1.25 | −0.95 |
| V6·S3 | 321 | 640 | 21 | 40 | 289 | −1.48 ± 1.25 | −0.95 |
| V6·S4 | 321 | 640 | 41 | 80 | 289 | −1.48 ± 1.25 | −0.96 |
| V6·S5 | 321 | 640 | 81 | 160 | 289 | −1.47 ± 1.25 | −0.97 |
| V6·S6 | 321 | 640 | 161 | 320 | 289 | −1.49 ± 1.25 | −0.98 |
| V6·S7 | 321 | 640 | 321 | 640 | 289 | −1.71 ± 1.27 | −1.14 |
| V7·S1 | 641 | 1,280 | 1 | 10 | 331 | −1.60 ± 1.26 | −1.14 |
| V7·S2 | 641 | 1,280 | 11 | 20 | 331 | −1.60 ± 1.26 | −1.15 |
| V7·S3 | 641 | 1,280 | 21 | 40 | 331 | −1.60 ± 1.26 | −1.15 |
| V7·S4 | 641 | 1,280 | 41 | 80 | 331 | −1.60 ± 1.26 | −1.15 |
| V7·S5 | 641 | 1,280 | 81 | 160 | 331 | −1.60 ± 1.26 | −1.16 |
| V7·S6 | 641 | 1,280 | 161 | 320 | 331 | −1.62 ± 1.25 | −1.18 |
| V7·S7 | 641 | 1,280 | 321 | 640 | 331 | −1.80 ± 1.23 | −1.33 |
| V7·S8 | 641 | 1,280 | 641 | 1,280 | 331 | −2.07 ± 1.23 | −2.05 |
| V8·S1 | 1,281 | 2,560 | 1 | 10 | 815 | −1.95 ± 1.23 | −1.32 |
| V8·S2 | 1,281 | 2,560 | 11 | 20 | 815 | −1.93 ± 1.23 | −1.33 |
| V8·S3 | 1,281 | 2,560 | 21 | 40 | 815 | −1.94 ± 1.23 | −1.33 |
| V8·S4 | 1,281 | 2,560 | 41 | 80 | 815 | −1.94 ± 1.23 | −1.33 |
| V8·S5 | 1,281 | 2,560 | 81 | 160 | 815 | −1.94 ± 1.23 | −1.34 |
| V8·S6 | 1,281 | 2,560 | 161 | 320 | 815 | −1.99 ± 1.22 | −1.36 |
| V8·S7 | 1,281 | 2,560 | 321 | 640 | 815 | −2.32 ± 1.21 | −1.51 |
| V8·S8 | 1,281 | 2,560 | 641 | 1,280 | 815 | −2.85 ± 1.19 | −2.24 |
| V8·S9 | 1,281 | 2,560 | 1,281 | 2,560 | 815 | −3.09 ± 1.20 | −3.07 |
| V9·S1 | 2,561 | 5,120 | 1 | 10 | 893 | −1.73 ± 1.31 | −1.51 |
| V9·S2 | 2,561 | 5,120 | 11 | 20 | 893 | −1.73 ± 1.31 | −1.52 |
| V9·S3 | 2,561 | 5,120 | 21 | 40 | 893 | −1.74 ± 1.31 | −1.52 |
| V9·S4 | 2,561 | 5,120 | 41 | 80 | 893 | −1.73 ± 1.31 | −1.52 |
| V9·S5 | 2,561 | 5,120 | 81 | 160 | 893 | −1.74 ± 1.31 | −1.53 |
| V9·S6 | 2,561 | 5,120 | 161 | 320 | 893 | −1.75 ± 1.31 | −1.55 |
| V9·S7 | 2,561 | 5,120 | 321 | 640 | 893 | −1.95 ± 1.29 | −1.71 |
| V9·S8 | 2,561 | 5,120 | 641 | 1,280 | 893 | −2.62 ± 1.26 | −2.43 |
| V9·S9 | 2,561 | 5,120 | 1,281 | 2,560 | 893 | −3.21 ± 1.25 | −3.27 |
| V9·S10 | 2,561 | 5,120 | 2,561 | 5,120 | 893 | −3.76 ± 1.26 | −4.11 |
| V10·S1 | 5,121 | 10,240 | 1 | 10 | 1,381 | −1.35 ± 1.46 | −1.69 |
| V10·S2 | 5,121 | 10,240 | 11 | 20 | 1,381 | −1.35 ± 1.46 | −1.69 |
| V10·S3 | 5,121 | 10,240 | 21 | 40 | 1,381 | −1.35 ± 1.46 | −1.69 |
| V10·S4 | 5,121 | 10,240 | 41 | 80 | 1,381 | −1.27 ± 1.42 | −1.69 |
| V10·S5 | 5,121 | 10,240 | 81 | 160 | 1,381 | −0.99 ± 1.34 | −1.70 |
| V10·S6 | 5,121 | 10,240 | 161 | 320 | 1,381 | −1.00 ± 1.34 | −1.72 |
| V10·S7 | 5,121 | 10,240 | 321 | 640 | 1,381 | −1.35 ± 1.30 | −1.88 |
| V10·S8 | 5,121 | 10,240 | 641 | 1,280 | 1,381 | −2.36 ± 1.26 | −2.60 |
| V10·S9 | 5,121 | 10,240 | 1,281 | 2,560 | 1,381 | −3.49 ± 1.25 | −3.44 |
| V10·S10 | 5,121 | 10,240 | 2,561 | 5,120 | 1,381 | −4.63 ± 1.26 | −4.30 |
| V10·S11 | 5,121 | 10,240 | 5,121 | 10,240 | 1,381 | −4.66 ± 1.27 | −5.14 |

#### The plateaus of the length slices

| Slice | Text, words from | Text, words to | Cells | Level ± half-width | Law | Note |
|---|---|---|---|---|---|---|
| 1 | 21 | 40 | 2 | −1.34 ± 1.11 | −0.19 |  |
| 2 | 81 | 160 | 5 | −0.40 ± 1.42 | −0.57 |  |
| 3 | 161 | 320 | 6 | 1.92 ± 1.45 | −0.76 |  |
| 4 | 321 | 640 | 7 | −1.47 ± 1.25 | −0.95 |  |
| 5 | 641 | 1,280 | 8 | −1.53 ± 1.25 | −1.14 |  |
| 6 | 1,281 | 2,560 | 9 | −1.88 ± 1.22 | −1.32 |  |
| 7 | 2,561 | 5,120 | 10 | −1.63 ± 1.30 | −1.51 |  |
| 8 | 5,121 | 10,240 | 11 | −1.38 ± 1.32 | −1.68 |  |

#### The cells of the grid of the number of rules and the density

| Cell | Rules from | Rules to | Density from | Density to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|---|---|
| M1·P1 | 1 | 1 | 0.000488 | 0.000977 | 3 | excluded | — |
| M1·P2 | 1 | 1 | 0.000977 | 0.00195 | 12 | excluded | — |
| M1·P3 | 1 | 1 | 0.00195 | 0.00391 | 9 | −2.30 ± 2.15 | −0.11 |
| M1·P4 | 1 | 1 | 0.00391 | 0.00781 | 15 | excluded | — |
| M1·P5 | 1 | 1 | 0.00781 | 0.0156 | 21 | −1.10 ± 1.95 | −0.16 |
| M1·P6 | 1 | 1 | 0.0156 | 0.0312 | 27 | −1.74 ± 1.99 | −0.22 |
| M1·P7 | 1 | 1 | 0.0312 | 0.0625 | 24 | −0.05 ± 1.63 | −0.35 |
| M1·P8 | 1 | 1 | 0.0625 | 0.125 | 33 | −3.12 ± 1.31 | −0.64 |
| M1·P9 | 1 | 1 | 0.125 | 0.25 | 47 | −2.95 ± 1.17 | −1.61 |
| M1·P10 | 1 | 1 | 0.25 | 0.5 | 73 | −3.68 ± 0.92, reference | −3.45 |
| M2·P2 | 2 | 2 | 0.000977 | 0.00195 | 12 | −1.38 ± 1.79 | −0.39 |
| M2·P3 | 2 | 2 | 0.00195 | 0.00391 | 6 | excluded | — |
| M2·P4 | 2 | 2 | 0.00391 | 0.00781 | 15 | excluded | — |
| M2·P5 | 2 | 2 | 0.00781 | 0.0156 | 23 | −1.66 ± 1.81 | −0.46 |
| M2·P6 | 2 | 2 | 0.0156 | 0.0312 | 23 | 0.92 ± 1.81 | −0.51 |
| M2·P7 | 2 | 2 | 0.0312 | 0.0625 | 36 | excluded | — |
| M2·P8 | 2 | 2 | 0.0625 | 0.125 | 24 | 6.14 ± 1.83 | −0.87 |
| M2·P9 | 2 | 2 | 0.125 | 0.25 | 27 | excluded | — |
| M2·P10 | 2 | 2 | 0.25 | 0.5 | 53 | −4.19 ± 0.79 | −3.48 |
| M2·P11 | 2 | 2 | 0.5 | 1 | 165 | −5.54 ± 0.68 | −5.42 |
| M3·P2 | 3 | 4 | 0.000977 | 0.00195 | 33 | −0.90 ± 1.43 | −0.72 |
| M3·P3 | 3 | 4 | 0.00195 | 0.00391 | 6 | excluded | — |
| M3·P4 | 3 | 4 | 0.00391 | 0.00781 | 30 | −1.34 ± 1.41 | −0.76 |
| M3·P5 | 3 | 4 | 0.00781 | 0.0156 | 24 | 5.92 ± 1.43 | −0.78 |
| M3·P6 | 3 | 4 | 0.0156 | 0.0312 | 44 | −1.57 ± 2.04 | −0.83 |
| M3·P7 | 3 | 4 | 0.0312 | 0.0625 | 34 | −2.36 ± 1.96 | −0.93 |
| M3·P8 | 3 | 4 | 0.0625 | 0.125 | 22 | excluded | — |
| M3·P9 | 3 | 4 | 0.125 | 0.25 | 36 | −1.16 ± 2.02 | −1.87 |
| M3·P10 | 3 | 4 | 0.25 | 0.5 | 52 | −3.96 ± 1.04 | −3.52 |
| M3·P11 | 3 | 4 | 0.5 | 1 | 180 | −5.91 ± 0.68 | −5.43 |
| M3·P12 | 3 | 4 | 1 | 1 | 162 | −6.22 ± 0.89 | −7.27 |
| M4·P3 | 5 | 8 | 0.00195 | 0.00391 | 3 | 0.91 ± 1.86 | −1.18 |
| M4·P4 | 5 | 8 | 0.00391 | 0.00781 | 71 | −1.75 ± 1.11 | −1.20 |
| M4·P5 | 5 | 8 | 0.00781 | 0.0156 | 130 | −1.41 ± 0.97 | −1.23 |
| M4·P6 | 5 | 8 | 0.0156 | 0.0312 | 109 | −0.81 ± 1.29 | −1.27 |
| M4·P7 | 5 | 8 | 0.0312 | 0.0625 | 66 | −3.34 ± 2.18 | −1.36 |
| M4·P8 | 5 | 8 | 0.0625 | 0.125 | 24 | excluded | — |
| M4·P9 | 5 | 8 | 0.125 | 0.25 | 35 | −0.99 ± 2.14 | −2.10 |
| M4·P10 | 5 | 8 | 0.25 | 0.5 | 41 | −3.44 ± 1.24 | −3.59 |
| M4·P11 | 5 | 8 | 0.5 | 1 | 132 | −5.91 ± 0.70 | −5.46 |
| M4·P12 | 5 | 8 | 1 | 1 | 191 | −6.43 ± 0.88 | −7.28 |
| M5·P4 | 9 | 16 | 0.00391 | 0.00781 | 13 | 6.63 ± 1.96 | −1.84 |
| M5·P5 | 9 | 16 | 0.00781 | 0.0156 | 6 | −2.67 ± 1.89 | −1.86 |
| M5·P6 | 9 | 16 | 0.0156 | 0.0312 | 9 | excluded | — |
| M5·P7 | 9 | 16 | 0.0312 | 0.0625 | 51 | −2.25 ± 1.93 | −1.97 |
| M5·P8 | 9 | 16 | 0.0625 | 0.125 | 18 | −3.58 ± 1.85 | −2.10 |
| M5·P9 | 9 | 16 | 0.125 | 0.25 | 23 | −3.66 ± 1.42 | −2.50 |
| M5·P10 | 9 | 16 | 0.25 | 0.5 | 38 | −3.55 ± 1.33 | −3.73 |
| M5·P11 | 9 | 16 | 0.5 | 1 | 106 | −5.42 ± 0.71 | −5.51 |
| M5·P12 | 9 | 16 | 1 | 1 | 82 | −6.73 ± 0.91 | −7.31 |
| M6·P5 | 17 | 32 | 0.00781 | 0.0156 | 3 | excluded | — |
| M6·P6 | 17 | 32 | 0.0156 | 0.0312 | 6 | excluded | — |
| M6·P7 | 17 | 32 | 0.0312 | 0.0625 | 12 | excluded | — |
| M6·P8 | 17 | 32 | 0.0625 | 0.125 | 12 | −3.31 ± 1.52 | −2.86 |
| M6·P9 | 17 | 32 | 0.125 | 0.25 | 21 | −2.86 ± 1.88 | −3.12 |
| M6·P10 | 17 | 32 | 0.25 | 0.5 | 43 | −5.16 ± 0.97 | −3.99 |
| M6·P11 | 17 | 32 | 0.5 | 1 | 59 | −5.78 ± 0.84 | −5.59 |
| M6·P12 | 17 | 32 | 1 | 1 | 167 | −7.50 ± 0.81 | −7.35 |
| M7·P6 | 33 | 64 | 0.0156 | 0.0312 | 3 | −3.99 ± 2.09 | −3.51 |
| M7·P7 | 33 | 64 | 0.0312 | 0.0625 | 41 | −3.48 ± 1.35 | −3.56 |
| M7·P8 | 33 | 64 | 0.0625 | 0.125 | 26 | −3.96 ± 1.16 | −3.63 |
| M7·P9 | 33 | 64 | 0.125 | 0.25 | 53 | −4.35 ± 0.94 | −3.81 |
| M7·P10 | 33 | 64 | 0.25 | 0.5 | 47 | −5.25 ± 0.95 | −4.38 |
| M7·P11 | 33 | 64 | 0.5 | 1 | 66 | −6.49 ± 0.82 | −5.72 |
| M7·P12 | 33 | 64 | 1 | 1 | 205 | −7.18 ± 0.81 | −7.40 |
| M8·P7 | 65 | 128 | 0.0312 | 0.0625 | 59 | −3.58 ± 0.79 | −4.62 |
| M8·P8 | 65 | 128 | 0.0625 | 0.125 | 134 | −4.49 ± 0.70 | −4.67 |
| M8·P9 | 65 | 128 | 0.125 | 0.25 | 98 | −4.83 ± 0.76 | −4.79 |
| M8·P10 | 65 | 128 | 0.25 | 0.5 | 103 | −5.72 ± 0.80 | −5.11 |
| M8·P11 | 65 | 128 | 0.5 | 1 | 86 | −6.68 ± 0.99 | −6.02 |
| M8·P12 | 65 | 128 | 1 | 1 | 87 | −6.67 ± 1.10 | −7.51 |
| M9·P9 | 129 | 256 | 0.125 | 0.25 | 62 | −6.17 ± 0.80 | −6.33 |
| M9·P10 | 129 | 256 | 0.25 | 0.5 | 57 | −6.34 ± 0.86 | −6.48 |
| M9·P11 | 129 | 256 | 0.5 | 1 | 42 | −6.83 ± 1.02 | −6.87 |
| M9·P12 | 129 | 256 | 1 | 1 | 130 | −7.81 ± 0.93 | −7.84 |

#### The plateaus of the slices of the number of rules

| Slice | Rules from | Rules to | Cells | Level ± half-width | Law | Note |
|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 6 | −1.57 ± 0.59 | 0.00 |  |
| 2 | 2 | 2 | 6 | 0.86 ± 0.85 | −0.30 |  |
| 3 | 3 | 4 | 9 | 0.38 ± 0.75 | −0.63 |  |
| 4 | 5 | 8 | 9 | −0.99 ± 0.75 | −1.08 |  |
| 5 | 9 | 16 | 8 | — | — | not determined: all cells on the slope: the level of the slice is not seen |
| 6 | 17 | 32 | 5 | −3.14 ± 1.24 | −2.54 |  |
| 7 | 33 | 64 | 7 | −3.87 ± 0.85 | −3.37 |  |
| 8 | 65 | 128 | 6 | −4.28 ± 0.62 | −4.45 |  |
| 9 | 129 | 256 | 4 | −5.94 ± 0.71 | −6.09 |  |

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
| Variance of the request shift, mean over the requests | 14.17 ± 2.79 |
| Requests | 3,619 |
| Trials | 2,244,160 |
| Failures | 53,797 |
| Parameters | 58 |
| Removed bins | V1·S1, V1·S2, V2·S1, V2·S2, V2·S3, V3·S1, V3·S2, V3·S3, V3·S4, V4·S1, V4·S2, V4·S3, V4·S4, V4·S5, V5·S1, V5·S2, V5·S3, V5·S4, V5·S5, V6·S2, V6·S3, V7·S1, V7·S2, V7·S4, V8·S1, V8·S2, V9·S2, V9·S3, V10·S1, V10·S2, V10·S3, density 1, density 3, density 6 |

### The variance of the request shift

The variance of the shift depends on the load:

$$\ln\sigma_j = z_j\cdot\gamma$$

- $\sigma_j$ — the standard deviation of the shift of the request $j$;
- $z_j$ — the row of the groups of the load of the request: its text length, density and number of rules;
- $\gamma$ — the parameters of the groups.

It has 16 parameters more than one variance, and $2\,\Delta\ln L$ = 61.1. The variance of the table above is the mean over the requests. A group is taken with the other two axes averaged over the requests.

| Axis | Group | From | To | Share of the requests | $\sigma^2$ |
|---|---|---|---|---|---|
| text length, words | 1 | 161 | 640 | 0.12 | 16.58 ± 4.68 |
| text length, words | 2 | 641 | 1,280 | 0.09 | 12.65 ± 3.64 |
| text length, words | 3 | 1,281 | 2,560 | 0.22 | 6.95 ± 1.58 |
| text length, words | 4 | 2,561 | 5,120 | 0.24 | 6.86 ± 1.58 |
| text length, words | 5 | 5,121 | 10,240 | 0.33 | 4.77 ± 1.20 |
| density | 1 | 0.000977 | 0.0625 | 0.20 | 24.41 ± 9.70 |
| density | 2 | 0.0625 | 0.125 | 0.08 | 9.95 ± 5.21 |
| density | 3 | 0.125 | 0.25 | 0.11 | 11.00 ± 5.34 |
| density | 4 | 0.25 | 0.5 | 0.13 | 11.02 ± 3.36 |
| density | 5 | 0.5 | 1 | 0.22 | 5.70 ± 0.96 |
| density | 6 | 1 | 1 | 0.27 | 2.20 ± 0.60 |
| number of rules | 1 | 1 | 2 | 0.14 | 5.38 ± 1.51 |
| number of rules | 2 | 3 | 4 | 0.15 | 5.75 ± 1.19 |
| number of rules | 3 | 5 | 8 | 0.18 | 5.61 ± 1.20 |
| number of rules | 4 | 9 | 16 | 0.09 | 7.70 ± 2.47 |
| number of rules | 5 | 17 | 32 | 0.08 | 6.46 ± 2.21 |
| number of rules | 6 | 33 | 64 | 0.12 | 10.14 ± 2.99 |
| number of rules | 7 | 65 | 128 | 0.16 | 8.41 ± 3.28 |
| number of rules | 8 | 129 | 256 | 0.08 | 14.17 ± 4.65 |

The approximations through the groups, by the residuals in $\ln\sigma^2$, serve the eye.

| Axis | Approximation | Parameters | $\chi^2$ |
|---|---|---|---|
| text length, words | $a + b\,\log_2 v$ | $a$ = 34.01, $b$ = −2.28 | 7.1 over 5 groups |
| density | $a + b\,\log_2 p$ | $a$ = 2.34, $b$ = −3.85 | 6.0 over 6 groups |
| number of rules | $c + \frac{A}{m}$ | $c$ = 6.96, $A$ = 1.6·10⁻²⁰ | 36.2 over 8 groups |

### The laws

**The law of the length slices.** A binary exponential, chosen by the smallest QAIC among 3 forms; $\chi^2 = 33.0$ over 33 cells.

$$\eta_v(\ell) = \mu - A\cdot 2^{\gamma \ell}$$

- $\eta_v(\ell)$ — the logit of a success of a rule word on its place in the slice of a text length;
- $\ell = \log_2 s$ — the binary logarithm of the word number $s$ in the answer;
- $\mu$ — the own level of the slice, the plateau of its curve at $s \to 0$, in the table of the slices.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $A$ | the amplitude of the change | 1.45 ± 1.22 |
| $\gamma$ | the exponent of the change per unit of the abscissa | 0.24 ± 0.08 |

**The law of the levels of the slices.** A line, chosen by the smallest QAIC among 3 forms; $\chi^2 = 0.1$ over 5 slices.

$$\mu(u) = a + b\,u$$

- $\mu(u)$ — the level of the slices;
- $u = \log_2(v/20)$ — the binary logarithm of the text length $v$ counted from 20 words.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $a$ | the value of the law at the zero of the abscissa | 33.89 ± 3.55 |
| $b$ | the slope | −1.66 ± 0.27 |

**The law of the density.** A slanted hyperbola, chosen by the smallest QAIC among 4 forms; $\chi^2 = 8.8$ over 8 bins.

$$P(x) = \mu + \frac{\kappa}{2}\left[(x - x_*) + \sqrt{(x - x_*)^2 + \omega^2}\,\right]$$

- $P(x)$ — the contribution of the density to the logit of a success;
- $x = \log_2(p/2^{-10})$ — the binary logarithm of the density $p = m/D$ counted from $2^{-10}$.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $\mu$ | the level | 7.60 ± 5.14 |
| $\kappa$ | the slope of the falling asymptote | −10.53 ± 9.00 |
| $x_*$ | the abscissa of the corner | 9.11 ± 2.23 |
| $\omega$ | the width of the corner | 2.21 ± 1.28 |

**The law of the number of rules.** A line, chosen by the smallest QAIC among 3 forms; $\chi^2 = 6.9$ over 8 bins.

$$M(x) = a + b\,x$$

- $M(x)$ — the contribution of the number of rules to the logit of a success;
- $x = \log_2 m$ — the binary logarithm of the number of rules $m$.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $a$ | the value of the law at the zero of the abscissa | −1.56 ± 1.41 |
| $b$ | the slope | −0.0036 ± 0.14 |

**The law of the rule number.** A line, chosen by the smallest QAIC among 3 forms; $\chi^2 = 1.8$ over 8 bins.

$$R(x) = a + b\,x$$

- $R(x)$ — the contribution of the rule number to the logit of a success;
- $x = \log_2 r$ — the binary logarithm of the number $r$ of the rule in the list.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $a$ | the value of the law at the zero of the abscissa | −0.03 ± 0.17 |
| $b$ | the slope | −0.01 ± 0.04 |

### The level

$$\alpha = \mu_0 + \mu_P + \lambda_M + \lambda_R$$

- $\alpha$ — the level of the quantity, the logit at the zero point of the loads;
- $\mu_0$ — the law of the levels of the slices at 20 words;
- $\mu_P$ — the law of the density at $p = 2^{-10}$;
- $\lambda_M$ — the law of the number of rules at one rule;
- $\lambda_R$ — the law of the rule number at the first rule of the list.

| Term | Value ± half-width |
|---|---|
| $\alpha$ | 39.90 ± 5.78 |
| $\mu_0$ | 33.89 ± 3.55 |
| $\mu_P$ | 7.60 ± 5.14 |
| $\lambda_M$ | −1.56 ± 1.41 |
| $\lambda_R$ | −0.03 ± 0.17 |

### The capacities

| Capacity | q | By the law | By the bins |
|---|---|---|---|
| instruction capacity, rules | 0.5 | 395 (32.8–4,747), continuation of the law | at least 256, reserve left 16.81 |
| fatigue capacity, words | 0.5 | 63,987 (29,683–1.4·10⁵), continuation of the law | - |

The instruction capacity is the number of rules at which the price of the list of rules, the number of rules and the rule numbers together, spends the level. The fatigue capacity is the word at which the full law of the length grid spends it, on a text of the same length.

### The bins after the correction

#### The cells of the length grid

| Cell | Text from | Text to | Word from | Word to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|---|---|
| V1·S1 | 1 | 20 | 1 | 10 | 9 | excluded | — |
| V1·S2 | 1 | 20 | 11 | 20 | 9 | excluded | — |
| V2·S1 | 21 | 40 | 1 | 10 | 20 | excluded | — |
| V2·S2 | 21 | 40 | 11 | 20 | 23 | excluded | — |
| V2·S3 | 21 | 40 | 21 | 40 | 25 | excluded | — |
| V3·S1 | 41 | 80 | 1 | 10 | 40 | excluded | — |
| V3·S2 | 41 | 80 | 11 | 20 | 39 | excluded | — |
| V3·S3 | 41 | 80 | 21 | 40 | 43 | excluded | — |
| V3·S4 | 41 | 80 | 41 | 80 | 43 | excluded | — |
| V4·S1 | 81 | 160 | 1 | 10 | 74 | excluded | — |
| V4·S2 | 81 | 160 | 11 | 20 | 76 | excluded | — |
| V4·S3 | 81 | 160 | 21 | 40 | 80 | excluded | — |
| V4·S4 | 81 | 160 | 41 | 80 | 83 | excluded | — |
| V4·S5 | 81 | 160 | 81 | 160 | 85 | excluded | — |
| V5·S1 | 161 | 320 | 1 | 10 | 144 | excluded | — |
| V5·S2 | 161 | 320 | 11 | 20 | 154 | excluded | — |
| V5·S3 | 161 | 320 | 21 | 40 | 161 | excluded | — |
| V5·S4 | 161 | 320 | 41 | 80 | 164 | excluded | — |
| V5·S5 | 161 | 320 | 81 | 160 | 167 | excluded | — |
| V5·S6 | 161 | 320 | 161 | 320 | 170 | −13.07 ± 3.19 | −11.86 |
| V6·S1 | 321 | 640 | 1 | 10 | 236 | −13.04 ± 2.52 | −10.26 |
| V6·S2 | 321 | 640 | 11 | 20 | 234 | excluded | — |
| V6·S3 | 321 | 640 | 21 | 40 | 257 | excluded | — |
| V6·S4 | 321 | 640 | 41 | 80 | 258 | −11.81 ± 2.95 | −12.05 |
| V6·S5 | 321 | 640 | 81 | 160 | 263 | −12.38 ± 3.07 | −12.74 |
| V6·S6 | 321 | 640 | 161 | 320 | 265 | −13.18 ± 2.90 | −13.56 |
| V6·S7 | 321 | 640 | 321 | 640 | 287 | −14.15 ± 2.93 | −14.48 |
| V7·S1 | 641 | 1,280 | 1 | 10 | 253 | excluded | — |
| V7·S2 | 641 | 1,280 | 11 | 20 | 242 | excluded | — |
| V7·S3 | 641 | 1,280 | 21 | 40 | 258 | −12.21 ± 3.16 | −12.56 |
| V7·S4 | 641 | 1,280 | 41 | 80 | 277 | excluded | — |
| V7·S5 | 641 | 1,280 | 81 | 160 | 283 | −13.33 ± 3.05 | −13.84 |
| V7·S6 | 641 | 1,280 | 161 | 320 | 294 | −14.14 ± 3.09 | −14.66 |
| V7·S7 | 641 | 1,280 | 321 | 640 | 302 | −16.06 ± 3.07 | −15.62 |
| V7·S8 | 641 | 1,280 | 641 | 1,280 | 324 | −17.28 ± 3.08 | −16.72 |
| V8·S1 | 1,281 | 2,560 | 1 | 10 | 596 | excluded | — |
| V8·S2 | 1,281 | 2,560 | 11 | 20 | 599 | excluded | — |
| V8·S3 | 1,281 | 2,560 | 21 | 40 | 624 | −14.19 ± 3.39 | −14.69 |
| V8·S4 | 1,281 | 2,560 | 41 | 80 | 652 | −13.08 ± 3.36 | −15.28 |
| V8·S5 | 1,281 | 2,560 | 81 | 160 | 685 | −14.86 ± 3.22 | −15.98 |
| V8·S6 | 1,281 | 2,560 | 161 | 320 | 721 | −16.94 ± 3.21 | −16.80 |
| V8·S7 | 1,281 | 2,560 | 321 | 640 | 701 | −18.68 ± 3.20 | −17.75 |
| V8·S8 | 1,281 | 2,560 | 641 | 1,280 | 667 | −19.83 ± 3.20 | −18.90 |
| V8·S9 | 1,281 | 2,560 | 1,281 | 2,560 | 695 | −20.23 ± 3.20 | −20.17 |
| V9·S1 | 2,561 | 5,120 | 1 | 10 | 657 | −17.55 ± 2.98 | −14.98 |
| V9·S2 | 2,561 | 5,120 | 11 | 20 | 672 | excluded | — |
| V9·S3 | 2,561 | 5,120 | 21 | 40 | 709 | excluded | — |
| V9·S4 | 2,561 | 5,120 | 41 | 80 | 733 | −16.99 ± 3.41 | −16.76 |
| V9·S5 | 2,561 | 5,120 | 81 | 160 | 761 | −15.63 ± 3.45 | −17.45 |
| V9·S6 | 2,561 | 5,120 | 161 | 320 | 764 | −17.66 ± 3.27 | −18.27 |
| V9·S7 | 2,561 | 5,120 | 321 | 640 | 781 | −18.88 ± 3.26 | −19.24 |
| V9·S8 | 2,561 | 5,120 | 641 | 1,280 | 743 | −20.81 ± 3.27 | −20.37 |
| V9·S9 | 2,561 | 5,120 | 1,281 | 2,560 | 697 | −22.08 ± 3.27 | −21.73 |
| V9·S10 | 2,561 | 5,120 | 2,561 | 5,120 | 766 | −23.23 ± 3.24 | −23.18 |
| V10·S1 | 5,121 | 10,240 | 1 | 10 | 674 | excluded | — |
| V10·S2 | 5,121 | 10,240 | 11 | 20 | 668 | excluded | — |
| V10·S3 | 5,121 | 10,240 | 21 | 40 | 819 | excluded | — |
| V10·S4 | 5,121 | 10,240 | 41 | 80 | 974 | −18.29 ± 4.17 | −18.09 |
| V10·S5 | 5,121 | 10,240 | 81 | 160 | 1,080 | −17.97 ± 4.13 | −18.78 |
| V10·S6 | 5,121 | 10,240 | 161 | 320 | 1,211 | −19.50 ± 3.64 | −19.60 |
| V10·S7 | 5,121 | 10,240 | 321 | 640 | 1,272 | −20.61 ± 3.56 | −20.57 |
| V10·S8 | 5,121 | 10,240 | 641 | 1,280 | 1,312 | −22.52 ± 3.43 | −21.70 |
| V10·S9 | 5,121 | 10,240 | 1,281 | 2,560 | 1,299 | −23.65 ± 3.40 | −23.03 |
| V10·S10 | 5,121 | 10,240 | 2,561 | 5,120 | 1,268 | −24.69 ± 3.33 | −24.64 |
| V10·S11 | 5,121 | 10,240 | 5,121 | 10,240 | 1,283 | −25.20 ± 3.31 | −26.39 |

#### The levels of the length slices

| Slice | Text, words from | Text, words to | Cells | Level ± half-width | Law | Note |
|---|---|---|---|---|---|---|
| 1 | 161 | 320 | 1 | — | — | not determined: fewer than two cells |
| 2 | 321 | 640 | 5 | −8.19 ± 2.88 | −8.03 |  |
| 3 | 641 | 1,280 | 5 | −9.28 ± 2.82 | −9.67 |  |
| 4 | 1,281 | 2,560 | 7 | −11.42 ± 2.73 | −11.20 |  |
| 5 | 2,561 | 5,120 | 8 | −12.89 ± 2.72 | −12.79 |  |
| 6 | 5,121 | 10,240 | 8 | −14.22 ± 2.65 | −14.31 |  |

#### The density

| Bin | Density from | Density to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 0.000488 | 0.000977 | 3 | excluded | — |
| 2 | 0.000977 | 0.00195 | 57 | −3.60 ± 3.80 | −1.46 |
| 3 | 0.00195 | 0.00391 | 23 | excluded | — |
| 4 | 0.00391 | 0.00781 | 142 | −2.73 ± 3.74 | −1.87 |
| 5 | 0.00781 | 0.0156 | 205 | 1.36 ± 3.69 | −2.14 |
| 6 | 0.0156 | 0.0312 | 219 | excluded | — |
| 7 | 0.0312 | 0.0625 | 320 | −3.04 ± 4.50 | −3.13 |
| 8 | 0.0625 | 0.125 | 289 | −4.60 ± 5.22 | −3.94 |
| 9 | 0.125 | 0.25 | 402 | −5.10 ± 5.48 | −5.36 |
| 10 | 0.25 | 0.5 | 507 | −7.60 ± 5.14, reference | −7.89 |
| 11 | 0.5 | 1 | 835 | −11.99 ± 5.03 | −11.99 |
| 12 | 1 | 1 | 1,024 | −17.22 ± 4.99 | −17.22 |

#### The number of rules

| Bin | Rules from | Rules to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 1 | 1 | 261 | 1.56 ± 1.41, reference | 0.00 |
| 2 | 2 | 2 | 384 | 0.69 ± 0.45 | −0.00 |
| 3 | 3 | 4 | 622 | −0.83 ± 0.48 | −0.01 |
| 4 | 5 | 8 | 798 | −0.99 ± 0.47 | −0.01 |
| 5 | 9 | 16 | 345 | 0.08 ± 0.56 | −0.01 |
| 6 | 17 | 32 | 323 | 1.24 ± 0.71 | −0.02 |
| 7 | 33 | 64 | 438 | 1.28 ± 0.91 | −0.02 |
| 8 | 65 | 128 | 564 | −1.18 ± 1.11 | −0.02 |
| 9 | 129 | 256 | 291 | −0.45 ± 1.25 | −0.03 |

#### The rule number

| Bin | Rule number from | Rule number to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 1 | 1 | 3,776 | 0.03 ± 0.17, reference | 0.00 |
| 2 | 2 | 2 | 3,515 | 0.03 ± 0.13 | −0.01 |
| 3 | 3 | 4 | 3,174 | −0.07 ± 0.11 | −0.03 |
| 4 | 5 | 8 | 2,595 | −0.03 ± 0.10 | −0.04 |
| 5 | 9 | 16 | 1,835 | −0.05 ± 0.19 | −0.05 |
| 6 | 17 | 32 | 1,553 | −0.07 ± 0.22 | −0.06 |
| 7 | 33 | 64 | 1,266 | −0.08 ± 0.32 | −0.08 |
| 8 | 65 | 128 | 831 | −0.12 ± 0.35 | −0.09 |
| 9 | 129 | 256 | 271 | −0.07 ± 0.43 | −0.10 |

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
| Method | GLMM with homogeneous random-intercept variance: one variance of the shift for all requests |
| Variance of the request shift, common to all requests | 6.91 ± 1.07 |
| Requests | 2,952 |
| Trials | 10,611,196 |
| Failures | 53,264 |
| Parameters | 34 |
| Removed bins | text length 1, text length 2, text length 3 |

The variance by the load turned bins against the median request of the data, so the quantity keeps one variance: the variance by the load turns bins against the median request: p_bin_11: passport +0.06, median request -0.28 ± 0.16.

### The laws

The laws run through the bins without the poorly determined ones; a bin weighs $1/(\sigma_i^2 + \tau^2)$, its own variance and the scatter of the bins around the law, and the errors are carried by the full covariance of the bins.

**The law of the length.** A line, chosen by the smallest QAIC among 3 forms; $\chi^2 = 6.8$ over 7 bins.

$$V(u) = a + b\,u$$

- $V(u)$ — the contribution of the text length to the logit of no misfire;
- $u = \log_2(v/20)$ — the binary logarithm of the text length $v$ counted from 20 words.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $a$ | the value of the law at the zero of the abscissa | 16.59 ± 2.01 |
| $b$ | the slope | −0.56 ± 0.21 |

**The law of the share of the answer.** A line, chosen by the smallest QAIC among 2 forms; $\chi^2 = 7.7$ over 9 bins.

$$Q(q) = a + b\,q$$

- $Q(q)$ — the contribution of the share of the answer to the logit of no misfire;
- $q = s/v$ — the share of the answer already written.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $a$ | the value of the law at the zero of the abscissa | 0.47 ± 0.11 |
| $b$ | the slope | −0.44 ± 0.14 |

A fall of 0.44 over the whole answer.

**The law of the density.** A logarithm plus a line, chosen by the smallest QAIC among 4 forms; $\chi^2 = 6.7$ over 10 bins.

$$P(x) = a + b\,x + c\,p$$

- $P(x)$ — the contribution of the density to the logit of no misfire;
- $x = \log_2(p/2^{-10})$ — the binary logarithm of the density $p = m/D$ counted from $2^{-10}$, and $p$ the density itself.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $a$ | the value of the law at the zero of the abscissa | −0.63 ± 0.84 |
| $b$ | the coefficient of the logarithm of the load | 0.18 ± 0.16 |
| $c$ | the coefficient of the load | −4.99 ± 1.80 |

**The law of the number of rules.** A line, chosen by the smallest QAIC among 3 forms; $\chi^2 = 5.6$ over 8 bins.

$$M(x) = a + b\,x$$

- $M(x)$ — the contribution of the number of rules to the logit of no misfire;
- $x = \log_2 m$ — the binary logarithm of the number of rules $m$.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $a$ | the value of the law at the zero of the abscissa | 0.05 ± 1.15 |
| $b$ | the slope | −1.12 ± 0.09 |

### The level

$$\alpha_F = V(20) + Q(0) + \delta_P + M(1)$$

- $\alpha_F$ — the level of the quantity, the logit at the zero point of the loads;
- $V(20)$ — the law of the length at 20 words;
- $Q(0)$ — the law of the share of the answer at its start;
- $\delta_P$ — the maximum of the law of the density;
- $M(1)$ — the law of the number of rules at one rule.

| Term | Value ± half-width |
|---|---|
| $\alpha_F$ | 17.28 ± 1.87 |
| $V(20)$ | 16.59 ± 2.01 |
| $Q(0)$ | 0.47 ± 0.11 |
| $\delta_P$ | 0.17 ± 0.55 |
| $M(1)$ | 0.05 ± 1.15 |

The maximum of the law of the density stands at the density 0.0534. The edge of the measured area: 256 rules and 10,240 words.

### The capacities

| Capacity | q | By the law | By the bins |
|---|---|---|---|
| instruction capacity, rules | 0.5 | 42,313 (12,137–1.5·10⁵), continuation of the law | at least 256, reserve left 9.10 |
| fatigue capacity, words | 0.5 | 2.1·10¹⁰ (6.5·10⁷–6.6·10¹²), continuation of the law | - |

The instruction capacity is the number of rules at the zero point. The fatigue capacity is the number of the last word of a text of the same length at the zero point.

### The bins after the correction

#### The text length

| Bin | Text, words from | Text, words to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 1 | 20 | 6 | excluded | — |
| 2 | 21 | 40 | 19 | excluded | — |
| 3 | 41 | 80 | 34 | excluded | — |
| 4 | 81 | 160 | 56 | −2.02 ± 2.27 | −1.67 |
| 5 | 161 | 320 | 78 | −1.02 ± 2.71 | −2.23 |
| 6 | 321 | 640 | 120 | −3.87 ± 1.32 | −2.78 |
| 7 | 641 | 1,280 | 142 | −2.78 ± 1.53 | −3.35 |
| 8 | 1,281 | 2,560 | 474 | −3.32 ± 1.65 | −3.89 |
| 9 | 2,561 | 5,120 | 707 | −4.63 ± 1.75 | −4.44 |
| 10 | 5,121 | 10,240 | 1,375 | −5.09 ± 1.77 | −4.95 |

#### The share of the answer

| Bin | Share from | Share to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 0 | 0.1 | 2,830 | −0.10 ± 0.06 | −0.02 |
| 2 | 0.1 | 0.2 | 2,824 | 0.02 ± 0.06 | −0.07 |
| 3 | 0.2 | 0.3 | 2,755 | −0.06 ± 0.06 | −0.11 |
| 4 | 0.3 | 0.4 | 2,644 | −0.23 ± 0.07 | −0.15 |
| 5 | 0.4 | 0.5 | 2,580 | −0.16 ± 0.10 | −0.20 |
| 6 | 0.5 | 0.6 | 2,538 | −0.30 ± 0.10 | −0.24 |
| 7 | 0.6 | 0.7 | 2,506 | −0.26 ± 0.10 | −0.29 |
| 8 | 0.7 | 0.8 | 2,521 | −0.34 ± 0.11 | −0.33 |
| 9 | 0.8 | 0.9 | 2,578 | −0.36 ± 0.11 | −0.37 |
| 10 | 0.9 | 1 | 2,719 | −0.47 ± 0.11, reference | −0.42 |

#### The density

| Bin | Density from | Density to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 0.000488 | 0.000977 | 3 | −1.22 ± 4.13 | −0.99 |
| 2 | 0.000977 | 0.00195 | 57 | −0.10 ± 0.97 | −0.74 |
| 3 | 0.00195 | 0.00391 | 24 | −1.14 ± 1.16 | −0.59 |
| 4 | 0.00391 | 0.00781 | 144 | −1.15 ± 0.97 | −0.39 |
| 5 | 0.00781 | 0.0156 | 206 | 0.07 ± 0.99 | −0.25 |
| 6 | 0.0156 | 0.0312 | 221 | −0.01 ± 0.67 | −0.12 |
| 7 | 0.0312 | 0.0625 | 321 | −0.09 ± 0.60 | −0.02 |
| 8 | 0.0625 | 0.125 | 291 | −0.18 ± 0.55 | −0.01 |
| 9 | 0.125 | 0.25 | 402 | 0.02 ± 0.44 | −0.17 |
| 10 | 0.25 | 0.5 | 507 | −0.17 ± 0.55, reference | −0.68 |
| 11 | 0.5 | 1 | 835 | −1.78 ± 0.51 | −1.76 |

#### The number of rules

| Bin | Rules from | Rules to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 1 | 1 | 264 | −0.05 ± 1.15, reference | 0.00 |
| 2 | 2 | 2 | 384 | −1.00 ± 0.53 | −1.12 |
| 3 | 3 | 4 | 461 | −2.25 ± 0.50 | −2.09 |
| 4 | 5 | 8 | 610 | −3.17 ± 0.61 | −3.13 |
| 5 | 9 | 16 | 264 | −4.01 ± 0.63 | −4.31 |
| 6 | 17 | 32 | 156 | −5.14 ± 0.65 | −5.47 |
| 7 | 33 | 64 | 233 | −6.72 ± 0.64 | −6.32 |
| 8 | 65 | 128 | 478 | −7.32 ± 0.69 | −7.25 |
| 9 | 129 | 256 | 161 | −8.18 ± 0.77 | −8.40 |

![F: V after correction](figures/F/V-after-correction.png)

![F: answer share after correction](figures/F/answer-share-after-correction.png)

![F: P after correction](figures/F/P-after-correction.png)

![F: M after correction](figures/F/M-after-correction.png)
