# Passport of `bartowski/Meta-Llama-3-8B-Instruct-GGUF/Meta-Llama-3-8B-Instruct-Q8_0.gguf`

## How this passport was made

| Condition | Value |
|---|---|
| Model | `bartowski/Meta-Llama-3-8B-Instruct-GGUF/Meta-Llama-3-8B-Instruct-Q8_0.gguf`, provider kaggle |
| Points purchased | from 2026-12-17 to 2026-12-20 |
| Passport built | 2026-12-20 by IEC 0.2.8 |
| Points | 2,393: 2,393 answered |
| Tokens | 2,862,046 of the prompts, 2,780,573 of the answers |
| Cost | the tariff is not recorded |
| Trials | 2,179,520 of synchronization, 373,899 of replacements, 1,544,228 of background |
| Generation | temperature 0, top-p 1, seed 20260907, at most 4,096 tokens of an answer |
| Context window | 8,192 tokens |
| Tokenizer | NousResearch/Meta-Llama-3-8B-Instruct |
| Protocol | 0.2 |
| Vocabulary | `v1_intersection`, sha256:5a91097540bec658… |
| Measurement | `pilot_llama3_8b_it_v84` |
| License | the passport and the data: CC BY 4.0; the code: MIT |

The method is described in `docs/05-passport-model.md` of the repository.

## The main capacities

The instruction capacity is how many rules the model holds: at this number of rules the quality falls to one half. The fatigue capacity is how many words of the answer it holds: at this word the quality falls to one half.

|  | Instruction capacity, rules | Fatigue capacity, words |
|---|---|---|
| Synchronization: a word stands on its place | not determined | 37,394 ± 35,485 \* |
| Replacements: a rule word is replaced correctly | 5.6 ± 1.2 | 538 ± 353 |
| Background: no false replacements | 143,834 ± 726,393 \* | (6.6 ± 1,008.3)·10²⁷ \* |

\* The number continues its law beyond the measured loads. An error larger than the number means that the capacity is known only roughly; its 95% interval stands in the section of the quantity.

## The standard stress test

The point of 50%: the task at which the combined error of the last word reaches one half for the median request.

| Quantity | Value |
|---|---|
| Text length, words | 634 ± 25 |
| Number of rules | 12.7 ± 0.5 |
| Combined error of the last word, % | 50 |
| Combined error over the text for the median request, % | 37.3 ± 0.9 |

The errors at the point and the influence of the loads, by the kinds of errors. The errors of the background stand over the 100 errors; the influence is per 100 errors of the kind at the last word.

|  | Synchronization | Replacements | Background |
|---|---|---|---|
| Share of 100 errors at the point | 13.7 ± 4.9 | 86.3 ± 4.9 | 0.6 ± 0.2 |
| Errors over the text, % | 2.5 ± 1.0 | 35.8 ± 1.5 | 0.4 ± 0.1 |
| Influence of length | 44.8 ± 8.6 | 112.8 ± 37.4 | −170.0 ± 484.3 |
| Influence of density | 60.4 ± 7.1 | −75.2 ± 59.0 | 99.4 ± 164.3 |
| Influence of the number of rules | −5.2 ± 3.6 | 62.4 ± 23.1 | 170.6 ± 329.3 |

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
| Variance of the request shift, common to all requests | 10.76 ± 1.69 |
| Requests | 2,393 |
| Trials | 2,179,520 |
| Failures | 261,733 |
| Parameters | 97 |
| Removed bins | V1·S1 |

### The laws of the length grid

**The law of the length slices.** A binary exponential, chosen by the smallest QAIC among 3 forms; $\chi^2 = 37.0$ over 42 cells.

$$\eta_v(\ell) = \mu - A\cdot 2^{\gamma \ell}$$

- $\eta_v(\ell)$ — the logit of a success of a word on its place in the slice of a text length;
- $\ell = \log_2 s$ — the binary logarithm of the word number $s$ in the answer;
- $\mu$ — the own level of the slice, the plateau of its curve at $s \to 0$, in the table of the slices.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $A$ | the amplitude of the change | 1.92 ± 1.28 |
| $\gamma$ | the exponent of the change per unit of the abscissa | 0.23 ± 0.08 |

**The law of the plateau.** A line, chosen by the smallest QAIC among 3 forms; $\chi^2 = 1.2$ over 7 slices.

$$\mu(u) = a + b\,u$$

- $\mu(u)$ — the plateau of the length slices;
- $u = \log_2(v/20)$ — the binary logarithm of the text length $v$ counted from 20 words.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $a$ | the value of the law at the zero of the abscissa | 16.27 ± 2.21 |
| $b$ | the slope | −0.77 ± 0.23 |

### The laws of the grid of the number of rules and the density

**The law of the slices of the number of rules.** A two-asymptote hyperbola with a falling line shared by the slices, chosen by the smallest QAIC among 2 forms; $\chi^2 = 42.3$ over 54 cells.

$$\eta_m(x) = \frac{1}{2}\left[(\kappa\,x + \lambda) + \mu - \sqrt{(\kappa\,x + \lambda - \mu)^2 + \kappa^2\omega^2}\,\right]$$

- $\eta_m(x)$ — the logit of the contribution of the number of rules and the density, relative to the reference cell;
- $x = \log_2(p/2^{-10})$ — the binary logarithm of the density $p = m/D$ counted from $2^{-10}$;
- $\mu$ — the own plateau of the slice of the number of rules, the level at the vanishing density, in the table of the slices.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $\kappa$ | the slope of the falling asymptote | −68825.45 ± 590406990.37 |
| $\lambda$ | the intercept of the falling asymptote at the zero of the abscissa | 941890.52 ± 8080075520.57 |
| $\omega$ | the width of the corner | 0.07 ± 288.65 |

**The law of the number of rules.** A line, chosen by the smallest QAIC among 3 forms; $\chi^2 = 0.2$ over 8 slices.

$$M(x) = a + b\,x$$

- $M(x)$ — the plateau of the slices of the number of rules;
- $x = \log_2 m$ — the binary logarithm of the number of rules $m$.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $a$ | the value of the law at the zero of the abscissa | 13.88 ± 4.74 |
| $b$ | the slope | 0.39 ± 0.23 |

### The level

$$\alpha = \delta_{VS} + \delta_M$$

- $\alpha$ — the level of the quantity, the logit at the zero point of the loads;
- $\delta_{VS}$ — the shift of the length grid: the law of the plateaus at the zero of its axis;
- $\delta_M$ — the shift of the grid of the number of rules and the density: the law of the plateaus of the slices at one rule.

| Term | Value ± half-width |
|---|---|
| $\alpha$ | 30.14 ± 5.17 |
| $\delta_{VS}$ | 16.27 ± 2.21 |
| $\delta_M$ | 13.88 ± 4.74 |

### The capacities

| Capacity | q | By the law | By the bins |
|---|---|---|---|
| instruction capacity, rules | 0.5 | none: the law gives no root | at least 128, reserve left 30.14 |
| fatigue capacity, words | 0.5 | 37,394 (14,477–96,588), continuation of the law | - |

The instruction capacity is the number of rules at which the law of the number of rules, the law of the plateaus of the slices of the grid of the number of rules and the density, brings the logit to zero, and next to it the walk along those plateaus; by the law it is none when that law does not fall over its slices within its 95% interval, and more than 10¹² when its root lies past 2⁴⁰ rules. The fatigue capacity is the word at which the full law of the length grid at one rule and the vanishing density reaches zero, on a text of the same length: by the curve of the law, as for $H$.

### The bins after the correction

#### The cells of the length grid

| Cell | Text from | Text to | Word from | Word to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|---|---|
| V1·S1 | 1 | 20 | 1 | 10 | 34 | excluded | — |
| V1·S2 | 1 | 20 | 11 | 20 | 34 | −3.88 ± 3.13 | −3.59 |
| V2·S1 | 21 | 40 | 1 | 10 | 83 | −3.58 ± 2.08 | −3.48 |
| V2·S2 | 21 | 40 | 11 | 20 | 83 | −3.39 ± 2.34 | −4.36 |
| V2·S3 | 21 | 40 | 21 | 40 | 83 | −3.39 ± 2.28 | −4.97 |
| V3·S1 | 41 | 80 | 1 | 10 | 170 | −5.61 ± 2.05 | −4.20 |
| V3·S2 | 41 | 80 | 11 | 20 | 170 | −5.34 ± 2.09 | −5.08 |
| V3·S3 | 41 | 80 | 21 | 40 | 170 | −5.43 ± 2.05 | −5.69 |
| V3·S4 | 41 | 80 | 41 | 80 | 170 | −6.50 ± 2.00 | −6.41 |
| V4·S1 | 81 | 160 | 1 | 10 | 208 | −5.71 ± 1.99 | −4.92 |
| V4·S2 | 81 | 160 | 11 | 20 | 208 | −5.42 ± 2.05 | −5.79 |
| V4·S3 | 81 | 160 | 21 | 40 | 208 | −6.33 ± 2.06 | −6.40 |
| V4·S4 | 81 | 160 | 41 | 80 | 208 | −7.17 ± 2.09 | −7.12 |
| V4·S5 | 81 | 160 | 81 | 160 | 208 | −8.48 ± 2.08 | −7.97 |
| V5·S1 | 161 | 320 | 1 | 10 | 283 | −6.39 ± 2.03 | −5.63 |
| V5·S2 | 161 | 320 | 11 | 20 | 283 | −6.67 ± 2.11 | −6.51 |
| V5·S3 | 161 | 320 | 21 | 40 | 283 | −7.10 ± 2.08 | −7.11 |
| V5·S4 | 161 | 320 | 41 | 80 | 283 | −8.20 ± 2.09 | −7.83 |
| V5·S5 | 161 | 320 | 81 | 160 | 283 | −9.85 ± 2.09 | −8.68 |
| V5·S6 | 161 | 320 | 161 | 320 | 283 | −10.53 ± 2.09 | −9.69 |
| V6·S1 | 321 | 640 | 1 | 10 | 422 | −6.12 ± 2.08 | −6.35 |
| V6·S2 | 321 | 640 | 11 | 20 | 422 | −7.20 ± 2.18 | −7.23 |
| V6·S3 | 321 | 640 | 21 | 40 | 422 | −7.10 ± 2.16 | −7.84 |
| V6·S4 | 321 | 640 | 41 | 80 | 422 | −8.22 ± 2.14 | −8.56 |
| V6·S5 | 321 | 640 | 81 | 160 | 422 | −10.11 ± 2.16 | −9.40 |
| V6·S6 | 321 | 640 | 161 | 320 | 422 | −11.09 ± 2.15 | −10.40 |
| V6·S7 | 321 | 640 | 321 | 640 | 422 | −11.21 ± 2.15 | −11.59 |
| V7·S1 | 641 | 1,280 | 1 | 10 | 605 | −9.02 ± 2.38 | −7.12 |
| V7·S2 | 641 | 1,280 | 11 | 20 | 605 | −8.25 ± 2.25 | −8.00 |
| V7·S3 | 641 | 1,280 | 21 | 40 | 605 | −7.98 ± 2.26 | −8.61 |
| V7·S4 | 641 | 1,280 | 41 | 80 | 605 | −9.26 ± 2.29 | −9.32 |
| V7·S5 | 641 | 1,280 | 81 | 160 | 605 | −11.25 ± 2.35 | −10.17 |
| V7·S6 | 641 | 1,280 | 161 | 320 | 605 | −11.80 ± 2.24 | −11.17 |
| V7·S7 | 641 | 1,280 | 321 | 640 | 605 | −12.15 ± 2.16 | −12.34 |
| V7·S8 | 641 | 1,280 | 641 | 1,280 | 605 | −12.81 ± 2.14 | −13.73 |
| V8·S1 | 1,281 | 2,560 | 1 | 10 | 588 | −8.02 ± 2.98 | −7.86 |
| V8·S2 | 1,281 | 2,560 | 11 | 20 | 588 | −7.71 ± 3.02 | −8.74 |
| V8·S3 | 1,281 | 2,560 | 21 | 40 | 588 | −8.16 ± 3.01 | −9.35 |
| V8·S4 | 1,281 | 2,560 | 41 | 80 | 588 | −8.58 ± 2.97 | −10.07 |
| V8·S5 | 1,281 | 2,560 | 81 | 160 | 588 | −10.93 ± 3.11 | −10.92 |
| V8·S6 | 1,281 | 2,560 | 161 | 320 | 588 | −12.68 ± 2.83 | −11.91 |
| V8·S7 | 1,281 | 2,560 | 321 | 640 | 588 | −12.86 ± 2.61 | −13.08 |
| V8·S8 | 1,281 | 2,560 | 641 | 1,280 | 588 | −14.19 ± 2.21 | −14.46 |
| V8·S9 | 1,281 | 2,560 | 1,281 | 2,560 | 588 | −15.51 ± 2.16 | −16.11 |

#### The plateaus of the length slices

| Slice | Text, words from | Text, words to | Cells | Level ± half-width | Law | Note |
|---|---|---|---|---|---|---|
| 1 | 1 | 20 | 1 | — | — | not determined: fewer than two cells |
| 2 | 21 | 40 | 3 | 0.02 ± 0.79 | −0.77 |  |
| 3 | 41 | 80 | 4 | −1.76 ± 0.88 | −1.50 |  |
| 4 | 81 | 160 | 5 | −2.40 ± 0.93 | −2.21 |  |
| 5 | 161 | 320 | 6 | −3.52 ± 1.01 | −2.93 |  |
| 6 | 321 | 640 | 7 | −3.67 ± 1.19 | −3.66 |  |
| 7 | 641 | 1,280 | 8 | −4.53 ± 1.26 | −4.42 |  |
| 8 | 1,281 | 2,560 | 9 | −4.77 ± 1.70 | −5.17 |  |

#### The cells of the grid of the number of rules and the density

| Cell | Rules from | Rules to | Density from | Density to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|---|---|
| M1·P1 | 1 | 1 | 0.00195 | 0.00391 | 57 | −6.52 ± 4.26 | −6.18 |
| M1·P2 | 1 | 1 | 0.00391 | 0.00781 | 52 | −6.18 ± 4.50 | −6.95 |
| M1·P3 | 1 | 1 | 0.00781 | 0.0156 | 50 | −5.84 ± 4.62 | −7.62 |
| M1·P4 | 1 | 1 | 0.0156 | 0.0312 | 27 | −6.34 ± 4.94 | −8.33 |
| M1·P5 | 1 | 1 | 0.0312 | 0.0625 | 73 | −9.40 ± 5.09 | −9.38 |
| M1·P6 | 1 | 1 | 0.0625 | 0.125 | 49 | −11.58 ± 5.41 | −10.55 |
| M1·P7 | 1 | 1 | 0.125 | 0.25 | 28 | −13.74 ± 5.23 | −12.18 |
| M1·P8 | 1 | 1 | 0.25 | 0.5 | 83 | −13.88 ± 4.74, reference | −14.58 |
| M2·P2 | 2 | 2 | 0.00391 | 0.00781 | 19 | −7.37 ± 4.63 | −6.56 |
| M2·P3 | 2 | 2 | 0.00781 | 0.0156 | 21 | −1.30 ± 5.00 | −7.23 |
| M2·P4 | 2 | 2 | 0.0156 | 0.0312 | 38 | −7.75 ± 4.88 | −7.94 |
| M2·P5 | 2 | 2 | 0.0312 | 0.0625 | 23 | −8.85 ± 6.39 | −8.99 |
| M2·P6 | 2 | 2 | 0.0625 | 0.125 | 26 | −9.66 ± 5.05 | −10.16 |
| M2·P7 | 2 | 2 | 0.125 | 0.25 | 33 | −10.68 ± 5.45 | −11.79 |
| M2·P8 | 2 | 2 | 0.25 | 0.5 | 43 | −14.25 ± 4.87 | −14.18 |
| M2·P9 | 2 | 2 | 0.5 | 1 | 100 | −18.23 ± 4.75 | −17.91 |
| M3·P2 | 3 | 4 | 0.00391 | 0.00781 | 43 | −6.35 ± 4.24 | −6.23 |
| M3·P3 | 3 | 4 | 0.00781 | 0.0156 | 28 | −7.95 ± 4.51 | −6.90 |
| M3·P4 | 3 | 4 | 0.0156 | 0.0312 | 28 | −7.73 ± 4.72 | −7.61 |
| M3·P5 | 3 | 4 | 0.0312 | 0.0625 | 30 | −10.92 ± 5.14 | −8.66 |
| M3·P6 | 3 | 4 | 0.0625 | 0.125 | 25 | −10.96 ± 4.90 | −9.83 |
| M3·P7 | 3 | 4 | 0.125 | 0.25 | 51 | −11.42 ± 4.72 | −11.46 |
| M3·P8 | 3 | 4 | 0.25 | 0.5 | 75 | −14.08 ± 4.70 | −13.85 |
| M3·P9 | 3 | 4 | 0.5 | 1 | 65 | −17.95 ± 4.79 | −17.58 |
| M3·P10 | 3 | 4 | 1 | 1 | 81 | −20.56 ± 4.89 | −20.43 |
| M4·P3 | 5 | 8 | 0.00781 | 0.0156 | 16 | −7.12 ± 4.44 | −6.54 |
| M4·P4 | 5 | 8 | 0.0156 | 0.0312 | 34 | −8.60 ± 4.54 | −7.24 |
| M4·P5 | 5 | 8 | 0.0312 | 0.0625 | 40 | −7.96 ± 4.86 | −8.29 |
| M4·P6 | 5 | 8 | 0.0625 | 0.125 | 37 | −9.14 ± 4.82 | −9.46 |
| M4·P7 | 5 | 8 | 0.125 | 0.25 | 34 | −11.72 ± 4.79 | −11.09 |
| M4·P8 | 5 | 8 | 0.25 | 0.5 | 78 | −13.17 ± 4.75 | −13.49 |
| M4·P9 | 5 | 8 | 0.5 | 1 | 125 | −17.91 ± 4.73 | −17.21 |
| M4·P10 | 5 | 8 | 1 | 1 | 49 | −20.43 ± 4.88 | −20.06 |
| M5·P4 | 9 | 16 | 0.0156 | 0.0312 | 14 | −7.57 ± 4.97 | −6.86 |
| M5·P5 | 9 | 16 | 0.0312 | 0.0625 | 32 | −8.72 ± 4.76 | −7.91 |
| M5·P6 | 9 | 16 | 0.0625 | 0.125 | 20 | −8.72 ± 5.16 | −9.08 |
| M5·P7 | 9 | 16 | 0.125 | 0.25 | 28 | −11.15 ± 4.82 | −10.71 |
| M5·P8 | 9 | 16 | 0.25 | 0.5 | 55 | −12.47 ± 4.79 | −13.10 |
| M5·P9 | 9 | 16 | 0.5 | 1 | 90 | −16.81 ± 4.68 | −16.82 |
| M5·P10 | 9 | 16 | 1 | 1 | 45 | −19.85 ± 4.78 | −19.68 |
| M6·P5 | 17 | 32 | 0.0312 | 0.0625 | 20 | −7.72 ± 4.86 | −7.53 |
| M6·P6 | 17 | 32 | 0.0625 | 0.125 | 11 | −9.91 ± 5.94 | −8.70 |
| M6·P7 | 17 | 32 | 0.125 | 0.25 | 30 | −9.80 ± 5.07 | −10.33 |
| M6·P8 | 17 | 32 | 0.25 | 0.5 | 47 | −12.59 ± 4.71 | −12.72 |
| M6·P9 | 17 | 32 | 0.5 | 1 | 90 | −16.36 ± 4.64 | −16.45 |
| M6·P10 | 17 | 32 | 1 | 1 | 36 | −20.66 ± 4.74 | −19.30 |
| M7·P6 | 33 | 64 | 0.0625 | 0.125 | 11 | −9.48 ± 5.28 | −8.32 |
| M7·P7 | 33 | 64 | 0.125 | 0.25 | 17 | −12.07 ± 5.88 | −9.94 |
| M7·P8 | 33 | 64 | 0.25 | 0.5 | 42 | −12.07 ± 4.78 | −12.34 |
| M7·P9 | 33 | 64 | 0.5 | 1 | 66 | −14.98 ± 4.59 | −16.06 |
| M7·P10 | 33 | 64 | 1 | 1 | 28 | −18.68 ± 4.64 | −18.91 |
| M8·P7 | 65 | 128 | 0.125 | 0.25 | 6 | −10.17 ± 7.05 | −9.56 |
| M8·P8 | 65 | 128 | 0.25 | 0.5 | 19 | −11.27 ± 5.59 | −11.95 |
| M8·P9 | 65 | 128 | 0.5 | 1 | 63 | −15.08 ± 4.71 | −15.67 |
| M8·P10 | 65 | 128 | 1 | 1 | 62 | −17.91 ± 4.71 | −18.53 |

#### The plateaus of the slices of the number of rules

| Slice | Rules from | Rules to | Cells | Level ± half-width | Law | Note |
|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 7 | 0.32 ± 0.58 | 0.00 |  |
| 2 | 2 | 2 | 8 | 0.76 ± 0.66 | 0.39 |  |
| 3 | 3 | 4 | 9 | 0.33 ± 0.53 | 0.72 |  |
| 4 | 5 | 8 | 8 | 0.67 ± 0.58 | 1.09 |  |
| 5 | 9 | 16 | 7 | 1.34 ± 0.80 | 1.47 |  |
| 6 | 17 | 32 | 6 | 1.52 ± 0.93 | 1.85 |  |
| 7 | 33 | 64 | 5 | 2.30 ± 1.31 | 2.24 |  |
| 8 | 65 | 128 | 4 | 2.98 ± 1.94 | 2.62 |  |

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
| Variance of the request shift, mean over the requests | 2.59 ± 0.48 |
| Requests | 2,390 |
| Trials | 373,899 |
| Failures | 225,937 |
| Parameters | 67 |
| Removed bins | none |

### The variance of the request shift

The variance of the shift depends on the load:

$$\ln\sigma_j = z_j\cdot\gamma$$

- $\sigma_j$ — the standard deviation of the shift of the request $j$;
- $z_j$ — the row of the groups of the load of the request: its text length, density and number of rules;
- $\gamma$ — the parameters of the groups.

It has 22 parameters more than one variance, and $2\,\Delta\ln L$ = 480.1. The variance of the table above is the mean over the requests. A group is taken with the other two axes averaged over the requests.

| Axis | Group | From | To | Share of the requests | $\sigma^2$ |
|---|---|---|---|---|---|
| text length, words | 1 | 1 | 40 | 0.05 | 4.10 ± 2.13 |
| text length, words | 2 | 41 | 80 | 0.07 | 1.92 ± 0.78 |
| text length, words | 3 | 81 | 160 | 0.09 | 1.71 ± 0.64 |
| text length, words | 4 | 161 | 320 | 0.12 | 1.03 ± 0.30 |
| text length, words | 5 | 321 | 640 | 0.18 | 1.18 ± 0.29 |
| text length, words | 6 | 641 | 1,280 | 0.25 | 1.33 ± 0.33 |
| text length, words | 7 | 1,281 | 2,560 | 0.25 | 1.52 ± 0.33 |
| density | 1 | 0.00195 | 0.00391 | 0.02 | 0.24 ± 0.31 |
| density | 2 | 0.00391 | 0.00781 | 0.05 | 1.06 ± 0.51 |
| density | 3 | 0.00781 | 0.0156 | 0.05 | 1.31 ± 0.53 |
| density | 4 | 0.0156 | 0.0312 | 0.06 | 1.72 ± 0.88 |
| density | 5 | 0.0312 | 0.0625 | 0.09 | 2.19 ± 0.68 |
| density | 6 | 0.0625 | 0.125 | 0.07 | 1.94 ± 0.87 |
| density | 7 | 0.125 | 0.25 | 0.09 | 1.28 ± 0.41 |
| density | 8 | 0.25 | 0.5 | 0.18 | 1.73 ± 0.40 |
| density | 9 | 0.5 | 1 | 0.25 | 1.44 ± 0.32 |
| density | 10 | 1 | 1 | 0.13 | 1.17 ± 0.41 |
| number of rules | 1 | 1 | 1 | 0.18 | 4.80 ± 1.92 |
| number of rules | 2 | 2 | 2 | 0.13 | 3.26 ± 0.79 |
| number of rules | 3 | 3 | 4 | 0.18 | 2.08 ± 0.50 |
| number of rules | 4 | 5 | 8 | 0.17 | 1.07 ± 0.30 |
| number of rules | 5 | 9 | 16 | 0.12 | 0.55 ± 0.15 |
| number of rules | 6 | 17 | 32 | 0.10 | 0.48 ± 0.18 |
| number of rules | 7 | 33 | 64 | 0.07 | 0.39 ± 0.18 |
| number of rules | 8 | 65 | 128 | 0.06 | 1.20 ± 0.53 |

The approximations through the groups, by the residuals in $\ln\sigma^2$, serve the eye.

| Axis | Approximation | Parameters | $\chi^2$ |
|---|---|---|---|
| text length, words | $a + b\,\log_2 v$ | $a$ = 2.24, $b$ = −0.09 | 22.4 over 7 groups |
| density | $a + b\,\log_2 p$ | $a$ = 1.54, $b$ = 0.01 | 21.9 over 10 groups |
| number of rules | $c + \frac{A}{m}$ | $c$ = 0.42, $A$ = 4.90 | 29.3 over 8 groups |

### The laws

**The law of the length slices.** A binary exponential, chosen by the smallest QAIC among 3 forms; $\chi^2 = 13.3$ over 44 cells.

$$\eta_v(\ell) = \mu - A\cdot 2^{\gamma \ell}$$

- $\eta_v(\ell)$ — the logit of a success of a rule word on its place in the slice of a text length;
- $\ell = \log_2 s$ — the binary logarithm of the word number $s$ in the answer;
- $\mu$ — the own level of the slice, the plateau of its curve at $s \to 0$, in the table of the slices.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $A$ | the amplitude of the change | 0.00034 ± 0.00022 |
| $\gamma$ | the exponent of the change per unit of the abscissa | 1.22 ± 0.09 |

**The law of the levels of the slices.** A line, chosen by the smallest QAIC among 3 forms; $\chi^2 = 3.0$ over 8 slices.

$$\mu(u) = a + b\,u$$

- $\mu(u)$ — the level of the slices;
- $u = \log_2(v/20)$ — the binary logarithm of the text length $v$ counted from 20 words.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $a$ | the value of the law at the zero of the abscissa | 8.19 ± 0.67 |
| $b$ | the slope | −0.62 ± 0.09 |

**The law of the density.** A two-slope hyperbola, chosen by the smallest QAIC among 4 forms; $\chi^2 = 3.2$ over 9 bins.

$$P(x) = \mu + \beta\,(x - x_*) + \frac{\kappa}{2}\left[(x - x_*) + \sqrt{(x - x_*)^2 + \omega^2}\,\right]$$

- $P(x)$ — the contribution of the density to the logit of a success;
- $x = \log_2(p/2^{-10})$ — the binary logarithm of the density $p = m/D$ counted from $2^{-10}$.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $\mu$ | the level at the crossing of the asymptotes | 1.85 ± 2.77 |
| $\kappa$ | the change of the slope at the corner | −1.32 ± 0.99 |
| $x_*$ | the abscissa of the corner | 4.90 ± 1.39 |
| $\omega$ | the width of the corner | 2.12 ± 3.19 |
| $\beta$ | the slope of the left asymptote | 0.90 ± 0.74 |

**The law of the number of rules.** A line, chosen by the smallest QAIC among 3 forms; $\chi^2 = 10.3$ over 7 bins.

$$M(x) = a + b\,x$$

- $M(x)$ — the contribution of the number of rules to the logit of a success;
- $x = \log_2 m$ — the binary logarithm of the number of rules $m$.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $a$ | the value of the law at the zero of the abscissa | −1.72 ± 0.59 |
| $b$ | the slope | −0.34 ± 0.06 |

**The law of the rule number.** A line, chosen by the smallest QAIC among 3 forms; $\chi^2 = 6.3$ over 7 bins.

$$R(x) = a + b\,x$$

- $R(x)$ — the contribution of the rule number to the logit of a success;
- $x = \log_2 r$ — the binary logarithm of the number $r$ of the rule in the list.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $a$ | the value of the law at the zero of the abscissa | 0.05 ± 0.20 |
| $b$ | the slope | −0.39 ± 0.03 |

### The level

$$\alpha = \mu_0 + \mu_P + \lambda_M + \lambda_R$$

- $\alpha$ — the level of the quantity, the logit at the zero point of the loads;
- $\mu_0$ — the law of the levels of the slices at 20 words;
- $\mu_P$ — the law of the density at $p = 2^{-10}$;
- $\lambda_M$ — the law of the number of rules at one rule;
- $\lambda_R$ — the law of the rule number at the first rule of the list.

| Term | Value ± half-width |
|---|---|
| $\alpha$ | 3.67 ± 1.25 |
| $\mu_0$ | 8.19 ± 0.67 |
| $\mu_P$ | −2.84 ± 1.15 |
| $\lambda_M$ | −1.72 ± 0.59 |
| $\lambda_R$ | 0.05 ± 0.20 |

### The capacities

| Capacity | q | By the law | By the bins |
|---|---|---|---|
| instruction capacity, rules | 0.5 | 5.6 (4.5–6.9) | 3.3 |
| fatigue capacity, words | 0.5 | 538 (280–1,037) | - |

The instruction capacity is the number of rules at which the price of the list of rules, the number of rules and the rule numbers together, spends the level. The fatigue capacity is the word at which the full law of the length grid spends it, on a text of the same length.

### The bins after the correction

#### The cells of the length grid

| Cell | Text from | Text to | Word from | Word to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|---|---|
| V1·S1 | 1 | 20 | 1 | 10 | 34 | 0.27 ± 1.27 | 0.91 |
| V1·S2 | 1 | 20 | 11 | 20 | 34 | 1.72 ± 1.51 | 0.91 |
| V2·S1 | 21 | 40 | 1 | 10 | 78 | −0.22 ± 0.88 | −0.15 |
| V2·S2 | 21 | 40 | 11 | 20 | 83 | −0.17 ± 0.81 | −0.16 |
| V2·S3 | 21 | 40 | 21 | 40 | 83 | −0.11 ± 0.77 | −0.17 |
| V3·S1 | 41 | 80 | 1 | 10 | 166 | −1.59 ± 0.45 | −1.42 |
| V3·S2 | 41 | 80 | 11 | 20 | 163 | −1.42 ± 0.45 | −1.43 |
| V3·S3 | 41 | 80 | 21 | 40 | 170 | −1.32 ± 0.42 | −1.44 |
| V3·S4 | 41 | 80 | 41 | 80 | 170 | −1.44 ± 0.43 | −1.47 |
| V4·S1 | 81 | 160 | 1 | 10 | 191 | −1.73 ± 0.48 | −1.85 |
| V4·S2 | 81 | 160 | 11 | 20 | 193 | −1.59 ± 0.49 | −1.85 |
| V4·S3 | 81 | 160 | 21 | 40 | 201 | −1.68 ± 0.46 | −1.86 |
| V4·S4 | 81 | 160 | 41 | 80 | 207 | −1.96 ± 0.43 | −1.89 |
| V4·S5 | 81 | 160 | 81 | 160 | 207 | −2.36 ± 0.43 | −1.95 |
| V5·S1 | 161 | 320 | 1 | 10 | 248 | −2.75 ± 0.45 | −2.54 |
| V5·S2 | 161 | 320 | 11 | 20 | 256 | −2.36 ± 0.46 | −2.55 |
| V5·S3 | 161 | 320 | 21 | 40 | 267 | −2.31 ± 0.44 | −2.56 |
| V5·S4 | 161 | 320 | 41 | 80 | 274 | −2.52 ± 0.43 | −2.59 |
| V5·S5 | 161 | 320 | 81 | 160 | 279 | −2.76 ± 0.42 | −2.65 |
| V5·S6 | 161 | 320 | 161 | 320 | 276 | −2.95 ± 0.43 | −2.78 |
| V6·S1 | 321 | 640 | 1 | 10 | 328 | −3.26 ± 0.47 | −2.94 |
| V6·S2 | 321 | 640 | 11 | 20 | 330 | −3.00 ± 0.47 | −2.94 |
| V6·S3 | 321 | 640 | 21 | 40 | 377 | −2.89 ± 0.46 | −2.96 |
| V6·S4 | 321 | 640 | 41 | 80 | 398 | −2.92 ± 0.45 | −2.98 |
| V6·S5 | 321 | 640 | 81 | 160 | 398 | −2.97 ± 0.45 | −3.05 |
| V6·S6 | 321 | 640 | 161 | 320 | 402 | −3.14 ± 0.44 | −3.19 |
| V6·S7 | 321 | 640 | 321 | 640 | 401 | −3.38 ± 0.44 | −3.49 |
| V7·S1 | 641 | 1,280 | 1 | 10 | 373 | −3.91 ± 0.48 | −3.53 |
| V7·S2 | 641 | 1,280 | 11 | 20 | 368 | −3.70 ± 0.48 | −3.53 |
| V7·S3 | 641 | 1,280 | 21 | 40 | 426 | −3.53 ± 0.47 | −3.55 |
| V7·S4 | 641 | 1,280 | 41 | 80 | 504 | −3.41 ± 0.46 | −3.57 |
| V7·S5 | 641 | 1,280 | 81 | 160 | 522 | −3.51 ± 0.46 | −3.64 |
| V7·S6 | 641 | 1,280 | 161 | 320 | 546 | −3.70 ± 0.46 | −3.78 |
| V7·S7 | 641 | 1,280 | 321 | 640 | 568 | −4.10 ± 0.45 | −4.13 |
| V7·S8 | 641 | 1,280 | 641 | 1,280 | 560 | −4.68 ± 0.46 | −4.80 |
| V8·S1 | 1,281 | 2,560 | 1 | 10 | 253 | −4.25 ± 0.53 | −3.99 |
| V8·S2 | 1,281 | 2,560 | 11 | 20 | 267 | −3.95 ± 0.52 | −3.99 |
| V8·S3 | 1,281 | 2,560 | 21 | 40 | 331 | −3.89 ± 0.51 | −4.01 |
| V8·S4 | 1,281 | 2,560 | 41 | 80 | 397 | −3.90 ± 0.50 | −4.03 |
| V8·S5 | 1,281 | 2,560 | 81 | 160 | 439 | −3.90 ± 0.49 | −4.10 |
| V8·S6 | 1,281 | 2,560 | 161 | 320 | 480 | −4.15 ± 0.49 | −4.24 |
| V8·S7 | 1,281 | 2,560 | 321 | 640 | 521 | −4.70 ± 0.48 | −4.59 |
| V8·S8 | 1,281 | 2,560 | 641 | 1,280 | 552 | −5.66 ± 0.49 | −5.37 |
| V8·S9 | 1,281 | 2,560 | 1,281 | 2,560 | 526 | −6.91 ± 0.53 | −6.98 |

#### The levels of the length slices

| Slice | Text, words from | Text, words to | Cells | Level ± half-width | Law | Note |
|---|---|---|---|---|---|---|
| 1 | 1 | 20 | 2 | 0.91 ± 1.60 | 0.00 |  |
| 2 | 21 | 40 | 3 | −0.15 ± 1.11 | −0.62 |  |
| 3 | 41 | 80 | 4 | −1.42 ± 0.63 | −1.21 |  |
| 4 | 81 | 160 | 5 | −1.84 ± 0.62 | −1.77 |  |
| 5 | 161 | 320 | 6 | −2.54 ± 0.58 | −2.37 |  |
| 6 | 321 | 640 | 7 | −2.94 ± 0.58 | −2.96 |  |
| 7 | 641 | 1,280 | 8 | −3.52 ± 0.59 | −3.55 |  |
| 8 | 1,281 | 2,560 | 9 | −3.98 ± 0.60 | −4.11 |  |

#### The density

| Bin | Density from | Density to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 0.00195 | 0.00391 | 57 | 0.97 ± 0.61 | 0.91 |
| 2 | 0.00391 | 0.00781 | 114 | 2.04 ± 1.13 | 2.07 |
| 3 | 0.00781 | 0.0156 | 115 | 2.67 ± 1.26 | 2.72 |
| 4 | 0.0156 | 0.0312 | 141 | 3.18 ± 1.18 | 3.15 |
| 5 | 0.0312 | 0.0625 | 217 | 3.43 ± 1.10 | 3.39 |
| 6 | 0.0625 | 0.125 | 179 | 3.31 ± 1.10 | 3.35 |
| 7 | 0.125 | 0.25 | 226 | 3.10 ± 1.16 | 3.14 |
| 8 | 0.25 | 0.5 | 441 | 2.84 ± 1.15, reference | 2.83 |
| 9 | 0.5 | 1 | 599 | 2.51 ± 1.16 | 2.47 |
| 10 | 1 | 1 | 301 | 2.18 ± 1.16 | 2.29 |

#### The number of rules

| Bin | Rules from | Rules to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 1 | 1 | 419 | 1.72 ± 0.59, reference | 0.00 |
| 2 | 2 | 2 | 302 | 0.36 ± 0.23 | −0.34 |
| 3 | 3 | 4 | 426 | −0.83 ± 0.22 | −0.63 |
| 4 | 5 | 8 | 413 | −1.24 ± 0.25 | −0.95 |
| 5 | 9 | 16 | 284 | −1.58 ± 0.28 | −1.29 |
| 6 | 17 | 32 | 234 | −1.58 ± 0.30 | −1.60 |
| 7 | 33 | 64 | 163 | −1.81 ± 0.33 | −1.94 |
| 8 | 65 | 128 | 149 | −2.10 ± 0.45 | −2.27 |

#### The rule number

| Bin | Rule number from | Rule number to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 1 | 1 | 2,358 | −0.05 ± 0.20, reference | 0.00 |
| 2 | 2 | 2 | 1,938 | −0.41 ± 0.13 | −0.39 |
| 3 | 3 | 4 | 1,647 | −0.81 ± 0.11 | −0.69 |
| 4 | 5 | 8 | 1,227 | −0.93 ± 0.10 | −1.04 |
| 5 | 9 | 16 | 824 | −1.38 ± 0.12 | −1.40 |
| 6 | 17 | 32 | 545 | −1.77 ± 0.15 | −1.78 |
| 7 | 33 | 64 | 312 | −2.14 ± 0.18 | −2.16 |
| 8 | 65 | 128 | 147 | −2.61 ± 0.23 | −2.53 |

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
| Variance of the request shift, mean over the requests | 3.88 ± 0.75 |
| Requests | 2,081 |
| Trials | 1,544,228 |
| Failures | 6,284 |
| Parameters | 32 |
| Removed bins | none |

### The variance of the request shift

The variance of the shift depends on the load:

$$\ln\sigma_j = z_j\cdot\gamma$$

- $\sigma_j$ — the standard deviation of the shift of the request $j$;
- $z_j$ — the row of the groups of the load of the request: its text length, density and number of rules;
- $\gamma$ — the parameters of the groups.

It has 18 parameters more than one variance, and $2\,\Delta\ln L$ = 203.3. The variance of the table above is the mean over the requests. A group is taken with the other two axes averaged over the requests.

| Axis | Group | From | To | Share of the requests | $\sigma^2$ |
|---|---|---|---|---|---|
| text length, words | 1 | 1 | 160 | 0.17 | 2.13 ± 1.06 |
| text length, words | 2 | 161 | 320 | 0.11 | 1.92 ± 0.77 |
| text length, words | 3 | 321 | 640 | 0.17 | 2.37 ± 0.68 |
| text length, words | 4 | 641 | 1,280 | 0.27 | 2.97 ± 0.64 |
| text length, words | 5 | 1,281 | 2,560 | 0.28 | 3.50 ± 0.88 |
| density | 1 | 0.00195 | 0.00781 | 0.08 | 0.40 ± 0.20 |
| density | 2 | 0.00781 | 0.0156 | 0.06 | 0.59 ± 0.40 |
| density | 3 | 0.0156 | 0.0312 | 0.07 | 0.56 ± 0.33 |
| density | 4 | 0.0312 | 0.0625 | 0.10 | 1.88 ± 0.61 |
| density | 5 | 0.0625 | 0.125 | 0.09 | 1.54 ± 0.66 |
| density | 6 | 0.125 | 0.25 | 0.11 | 3.06 ± 0.83 |
| density | 7 | 0.25 | 0.5 | 0.21 | 3.90 ± 0.93 |
| density | 8 | 0.5 | 1 | 0.28 | 8.95 ± 2.53 |
| number of rules | 1 | 1 | 1 | 0.20 | 5.98 ± 1.93 |
| number of rules | 2 | 2 | 2 | 0.15 | 5.73 ± 1.77 |
| number of rules | 3 | 3 | 4 | 0.17 | 4.61 ± 1.41 |
| number of rules | 4 | 5 | 8 | 0.17 | 2.39 ± 0.67 |
| number of rules | 5 | 9 | 16 | 0.11 | 1.80 ± 0.62 |
| number of rules | 6 | 17 | 32 | 0.10 | 0.70 ± 0.28 |
| number of rules | 7 | 33 | 64 | 0.06 | 0.60 ± 0.29 |
| number of rules | 8 | 65 | 128 | 0.04 | 0.48 ± 0.39 |

The approximations through the groups, by the residuals in $\ln\sigma^2$, serve the eye.

| Axis | Approximation | Parameters | $\chi^2$ |
|---|---|---|---|
| text length, words | $c + \frac{A}{v}$ | $c$ = 2.77, $A$ = 1.0·10⁻²³ | 9.1 over 5 groups |
| density | $a + b\,\log_2 p$ | $a$ = 4.79, $b$ = 0.56 | 49.3 over 8 groups |
| number of rules | $c + \frac{A}{1 + m/m_0}$ | $c$ = 0.18, $A$ = 9.58, $m_0$ = 2.23 | 5.2 over 8 groups |

### The laws

The laws run through the bins without the poorly determined ones; a bin weighs $1/(\sigma_i^2 + \tau^2)$, its own variance and the scatter of the bins around the law, and the errors are carried by the full covariance of the bins.

**The law of the length.** A line, chosen by the smallest QAIC among 3 forms; $\chi^2 = 10.5$ over 8 bins.

$$V(u) = a + b\,u$$

- $V(u)$ — the contribution of the text length to the logit of no misfire;
- $u = \log_2(v/20)$ — the binary logarithm of the text length $v$ counted from 20 words.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $a$ | the value of the law at the zero of the abscissa | 7.62 ± 1.28 |
| $b$ | the slope | −0.09 ± 0.25 |

**The law of the share of the answer.** An exponential, chosen by the smallest QAIC among 2 forms; $\chi^2 = 6.6$ over 9 bins.

$$Q(q) = c + A\,e^{-q/\tau}$$

- $Q(q)$ — the contribution of the share of the answer to the logit of no misfire;
- $q = s/v$ — the share of the answer already written.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $c$ | the level far from the zero of the abscissa | 0.29 ± 0.20 |
| $A$ | the change from the zero of the abscissa | −1.85 ± 0.75 |
| $\tau$ | the length of the decay | 0.07 ± 0.05 |

A fall of −1.85 over the whole answer.

**The law of the density.** A logarithm plus a line, chosen by the smallest QAIC among 4 forms; $\chi^2 = 7.2$ over 8 bins.

$$P(x) = a + b\,x + c\,p$$

- $P(x)$ — the contribution of the density to the logit of no misfire;
- $x = \log_2(p/2^{-10})$ — the binary logarithm of the density $p = m/D$ counted from $2^{-10}$, and $p$ the density itself.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $a$ | the value of the law at the zero of the abscissa | −0.21 ± 0.93 |
| $b$ | the coefficient of the logarithm of the load | 0.14 ± 0.14 |
| $c$ | the coefficient of the load | −2.78 ± 1.19 |

**The law of the number of rules.** A line, chosen by the smallest QAIC among 3 forms; $\chi^2 = 5.2$ over 7 bins.

$$M(x) = a + b\,x$$

- $M(x)$ — the contribution of the number of rules to the logit of no misfire;
- $x = \log_2 m$ — the binary logarithm of the number of rules $m$.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $a$ | the value of the law at the zero of the abscissa | −0.02 ± 0.51 |
| $b$ | the slope | −0.38 ± 0.12 |

### The level

$$\alpha_F = V(20) + Q(0) + \delta_P + M(1)$$

- $\alpha_F$ — the level of the quantity, the logit at the zero point of the loads;
- $V(20)$ — the law of the length at 20 words;
- $Q(0)$ — the law of the share of the answer at its start;
- $\delta_P$ — the maximum of the law of the density;
- $M(1)$ — the law of the number of rules at one rule.

| Term | Value ± half-width |
|---|---|
| $\alpha_F$ | 6.48 ± 1.49 |
| $V(20)$ | 7.62 ± 1.28 |
| $Q(0)$ | −1.56 ± 0.71 |
| $\delta_P$ | 0.44 ± 0.34 |
| $M(1)$ | −0.02 ± 0.51 |

The maximum of the law of the density stands at the density 0.0713. The edge of the measured area: 128 rules and 2,560 words.

### The capacities

| Capacity | q | By the law | By the bins |
|---|---|---|---|
| instruction capacity, rules | 0.5 | 1.4·10⁵ (922–2.2·10⁷), continuation of the law | at least 128, reserve left 4.31 |
| fatigue capacity, words | 0.5 | 6.6·10²⁷ (0.0–1.3·10⁹⁴), continuation of the law | - |

The instruction capacity is the number of rules at the zero point. The fatigue capacity is the number of the last word of a text of the same length at the zero point.

### The bins after the correction

#### The text length

| Bin | Text, words from | Text, words to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 1 | 20 | 17 | 2.34 ± 2.26 | 0.00 |
| 2 | 21 | 40 | 51 | 0.83 ± 1.94 | −0.09 |
| 3 | 41 | 80 | 127 | 0.69 ± 0.94 | −0.19 |
| 4 | 81 | 160 | 161 | −1.33 ± 0.96 | −0.28 |
| 5 | 161 | 320 | 229 | −1.26 ± 1.32 | −0.36 |
| 6 | 321 | 640 | 358 | −1.01 ± 1.38 | −0.46 |
| 7 | 641 | 1,280 | 555 | −0.47 ± 1.42 | −0.55 |
| 8 | 1,281 | 2,560 | 583 | 0.28 ± 1.50 | −0.64 |

#### The share of the answer

| Bin | Share from | Share to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 0 | 0.1 | 2,034 | 0.97 ± 0.86 | 0.96 |
| 2 | 0.1 | 0.2 | 2,001 | 1.59 ± 0.94 | 1.65 |
| 3 | 0.2 | 0.3 | 1,997 | 1.84 ± 0.89 | 1.80 |
| 4 | 0.3 | 0.4 | 1,964 | 1.91 ± 0.83 | 1.84 |
| 5 | 0.4 | 0.5 | 1,950 | 1.88 ± 0.80 | 1.85 |
| 6 | 0.5 | 0.6 | 1,930 | 1.89 ± 0.78 | 1.85 |
| 7 | 0.6 | 0.7 | 1,924 | 1.92 ± 0.75 | 1.85 |
| 8 | 0.7 | 0.8 | 1,903 | 1.67 ± 0.70 | 1.85 |
| 9 | 0.8 | 0.9 | 1,909 | 1.70 ± 0.70 | 1.85 |
| 10 | 0.9 | 1 | 1,906 | 1.56 ± 0.71, reference | 1.85 |

#### The density

| Bin | Density from | Density to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 0.00195 | 0.00391 | 57 | 0.33 ± 0.76 | −0.51 |
| 2 | 0.00391 | 0.00781 | 114 | −0.79 ± 0.53 | −0.33 |
| 3 | 0.00781 | 0.0156 | 115 | −0.75 ± 0.48 | −0.21 |
| 4 | 0.0156 | 0.0312 | 141 | −0.04 ± 0.38 | −0.11 |
| 5 | 0.0312 | 0.0625 | 217 | −0.08 ± 0.31 | −0.03 |
| 6 | 0.0625 | 0.125 | 179 | 0.25 ± 0.25 | −0.00 |
| 7 | 0.125 | 0.25 | 226 | 0.04 ± 0.30 | −0.08 |
| 8 | 0.25 | 0.5 | 441 | −0.44 ± 0.34, reference | −0.36 |
| 9 | 0.5 | 1 | 591 | −1.03 ± 0.47 | −0.97 |

#### The number of rules

| Bin | Rules from | Rules to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 1 | 1 | 419 | 0.02 ± 0.51, reference | 0.00 |
| 2 | 2 | 2 | 302 | −0.08 ± 0.33 | −0.38 |
| 3 | 3 | 4 | 345 | −0.63 ± 0.38 | −0.69 |
| 4 | 5 | 8 | 364 | −1.05 ± 0.41 | −1.05 |
| 5 | 9 | 16 | 239 | −1.58 ± 0.57 | −1.41 |
| 6 | 17 | 32 | 198 | −2.05 ± 0.62 | −1.78 |
| 7 | 33 | 64 | 132 | −2.17 ± 0.70 | −2.13 |
| 8 | 65 | 128 | 82 | −2.06 ± 0.81 | −2.48 |

![F: V after correction](figures/F/V-after-correction.png)

![F: answer share after correction](figures/F/answer-share-after-correction.png)

![F: P after correction](figures/F/P-after-correction.png)

![F: M after correction](figures/F/M-after-correction.png)

![F: spread V](figures/F/spread-V.png)

![F: spread P](figures/F/spread-P.png)

![F: spread M](figures/F/spread-M.png)
