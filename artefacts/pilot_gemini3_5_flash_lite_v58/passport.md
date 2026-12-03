# Passport of `gemini-3.5-flash-lite`

## How this passport was made

| Condition | Value |
|---|---|
| Model | `gemini-3.5-flash-lite`, provider gemini |
| Points purchased | from 2026-10-28 to 2026-11-08 |
| Passport built | 2026-12-03 by IEC 0.2.6 |
| Points | 3,825: 3,788 answered, 21 with an empty answer, 16 with a failed call |
| Tokens | 44,105,299 of the prompts, 48,273,526 of the answers; 21 points have no counter |
| Cost | the tariff is not recorded |
| Trials | 37,963,300 of synchronization, 7,895,143 of replacements, 24,229,266 of background |
| Generation | temperature 0, top-p 1, seed 20260907, at most 65,536 tokens of an answer |
| Context window | 1,048,576 tokens |
| Tokenizer | gemini-3.5-flash-lite |
| Protocol | 0.2 |
| Vocabulary | `v1_gemini35fl`, sha256:9366b26b60a07149… |
| Measurement | `pilot_gemini3_5_flash_lite_v58` |
| License | the passport and the data: CC BY 4.0; the code: MIT |

The method is described in `docs/05-passport-model.md` of the repository.

## The main capacities

The instruction capacity is how many rules the model holds: at this number of rules the quality falls to one half. The fatigue capacity is how many words of the answer it holds: at this word the quality falls to one half.

|  | Instruction capacity, rules | Fatigue capacity, words |
|---|---|---|
| Synchronization: a word stands on its place | not determined | (7.0 ± 39.5)·10¹⁰ \* |
| Replacements: a rule word is replaced correctly | 14.4 ± 1.3 | 932 ± 171 |
| Background: no false replacements | not determined | not determined |

\* The number continues its law beyond the measured loads. An error larger than the number means that the capacity is known only roughly; its 95% interval stands in the section of the quantity.

## The standard stress test

The point of 50%: the task at which the combined error of the last word reaches one half for the median request.

| Quantity | Value |
|---|---|
| Text length, words | 560 ± 71 |
| Number of rules | 11.2 ± 1.4 |
| Combined error of the last word, % | 50 |
| Combined error over the text for the median request, % | 23.9 ± 0.4 |

The errors at the point and the influence of the loads, by the kinds of errors. The errors of the background stand over the 100 errors; the influence is per 100 errors of the kind at the last word.

|  | Synchronization | Replacements | Background |
|---|---|---|---|
| Share of 100 errors at the point | 1.0 ± 0.5 | 99.0 ± 0.5 | 0.9 ± 0.2 |
| Errors over the text, % | 0.2 ± 0.1 | 23.8 ± 0.4 | 0.5 ± 0.2 |
| Influence of length | 28.0 ± 7.2 | 88.3 ± 4.6 | −405.8 ± 2101.4 |
| Influence of density | 84.9 ± 6.5 | −8.6 ± 6.5 | 512.4 ± 2128.3 |
| Influence of the number of rules | −12.9 ± 3.2 | 20.3 ± 3.4 | −6.7 ± 36.9 |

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
| Variance of the request shift, common to all requests | 10.75 ± 1.98 |
| Requests | 3,775 |
| Trials | 37,963,300 |
| Failures | 5,842,422 |
| Parameters | 163 |
| Removed bins | V1·S1, V1·S2, V2·S1, V2·S2, V3·S1, V6·S1 |

### The laws of the length grid

**The law of the length slices.** A slanted hyperbola, chosen by the smallest QAIC among 3 forms; $\chi^2 = 81.4$ over 83 cells.

$$\eta_v(\ell) = \mu + \frac{\kappa}{2}\left[(\ell - x_*) + \sqrt{(\ell - x_*)^2 + \omega^2}\,\right]$$

- $\eta_v(\ell)$ — the logit of a success of a word on its place in the slice of a text length;
- $\ell = \log_2 s$ — the binary logarithm of the word number $s$ in the answer;
- $\mu$ — the own level of the slice, the plateau of its curve at $s \to 0$, in the table of the slices.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $\kappa$ | the slope of the falling asymptote | −1.26 ± 0.21 |
| $x_*$ | the abscissa of the corner | 7.21 ± 0.75 |
| $\omega$ | the width of the corner | 2.26 ± 1.29 |

**The law of the plateau.** A slanted hyperbola, chosen by the smallest QAIC among 3 forms; $\chi^2 = 7.7$ over 10 slices.

$$\mu(u) = \mu + \frac{\kappa}{2}\left[(u - x_*) + \sqrt{(u - x_*)^2 + \omega^2}\,\right]$$

- $\mu(u)$ — the plateau of the length slices;
- $u = \log_2(v/20)$ — the binary logarithm of the text length $v$ counted from 20 words.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $\mu$ | the level | 7.88 ± 0.94 |
| $\kappa$ | the slope of the falling asymptote | 0.78 ± 0.18 |
| $x_*$ | the abscissa of the corner | 5.83 ± 0.78 |
| $\omega$ | the width of the corner | 0.0010 ± 0.00 |

On the bound of its range: $\omega$.

### The laws of the grid of the number of rules and the density

**The law of the slices of the number of rules.** A binary exponential, chosen by the smallest QAIC among 2 forms; $\chi^2 = 67.6$ over 79 cells.

$$\eta_m(x) = \mu - A\cdot 2^{\gamma x}$$

- $\eta_m(x)$ — the logit of the contribution of the number of rules and the density, relative to the reference cell;
- $x = \log_2(p/2^{-10})$ — the binary logarithm of the density $p = m/D$ counted from $2^{-10}$;
- $\mu$ — the own plateau of the slice of the number of rules, the level at the vanishing density, in the table of the slices.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $A$ | the amplitude of the change | 2.87 ± 1.81 |
| $\gamma$ | the exponent of the change per unit of the abscissa | 0.19 ± 0.06 |

**The law of the number of rules.** A line, chosen by the smallest QAIC among 3 forms; $\chi^2 = 0.4$ over 10 slices.

$$M(x) = a + b\,x$$

- $M(x)$ — the plateau of the slices of the number of rules;
- $x = \log_2 m$ — the binary logarithm of the number of rules $m$.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $a$ | the value of the law at the zero of the abscissa | 8.46 ± 2.37 |
| $b$ | the slope | 0.41 ± 0.06 |

### The level

$$\alpha = \delta_{VS} + \delta_M$$

- $\alpha$ — the level of the quantity, the logit at the zero point of the loads;
- $\delta_{VS}$ — the shift of the length grid: the law of the plateaus at the zero of its axis;
- $\delta_M$ — the shift of the grid of the number of rules and the density: the law of the plateaus of the slices at one rule.

| Term | Value ± half-width |
|---|---|
| $\alpha$ | 16.35 ± 2.52 |
| $\delta_{VS}$ | 7.88 ± 0.94 |
| $\delta_M$ | 8.46 ± 2.37 |

### The capacities

| Capacity | q | By the law | By the bins |
|---|---|---|---|
| instruction capacity, rules | 0.5 | none: the law gives no root | at least 512, reserve left 16.35 |
| fatigue capacity, words | 0.5 | 7.0·10¹⁰ (2.5·10⁸–1.9·10¹³), continuation of the law | - |

The instruction capacity is the number of rules at which the law of the number of rules, the law of the plateaus of the slices of the grid of the number of rules and the density, brings the logit to zero, and next to it the walk along those plateaus; by the law it is none when that law does not fall over its slices within its 95% interval, and more than 10¹² when its root lies past 2⁴⁰ rules. The fatigue capacity is the word at which the full law of the length grid at one rule and the vanishing density reaches zero, on a text of the same length: by the curve of the law, as for $H$.

### The bins after the correction

#### The cells of the length grid

| Cell | Text from | Text to | Word from | Word to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|---|---|
| V1·S1 | 1 | 20 | 1 | 10 | 13 | excluded | — |
| V1·S2 | 1 | 20 | 11 | 20 | 13 | excluded | — |
| V2·S1 | 21 | 40 | 1 | 10 | 45 | excluded | — |
| V2·S2 | 21 | 40 | 11 | 20 | 45 | excluded | — |
| V2·S3 | 21 | 40 | 21 | 40 | 45 | 1.86 ± 1.58 | −0.58 |
| V3·S1 | 41 | 80 | 1 | 10 | 116 | excluded | — |
| V3·S2 | 41 | 80 | 11 | 20 | 116 | 2.28 ± 2.24 | −0.44 |
| V3·S3 | 41 | 80 | 21 | 40 | 116 | 1.19 ± 1.21 | −0.58 |
| V3·S4 | 41 | 80 | 41 | 80 | 116 | 0.94 ± 1.34 | −0.81 |
| V4·S1 | 81 | 160 | 1 | 10 | 145 | 0.36 ± 1.34 | −0.31 |
| V4·S2 | 81 | 160 | 11 | 20 | 145 | 0.24 ± 1.23 | −0.44 |
| V4·S3 | 81 | 160 | 21 | 40 | 145 | −1.59 ± 1.03 | −0.58 |
| V4·S4 | 81 | 160 | 41 | 80 | 145 | −1.16 ± 0.95 | −0.82 |
| V4·S5 | 81 | 160 | 81 | 160 | 145 | −1.20 ± 1.02 | −1.22 |
| V5·S1 | 161 | 320 | 1 | 10 | 186 | 0.51 ± 1.46 | −0.31 |
| V5·S2 | 161 | 320 | 11 | 20 | 186 | 1.57 ± 2.00 | −0.44 |
| V5·S3 | 161 | 320 | 21 | 40 | 186 | −1.44 ± 0.99 | −0.58 |
| V5·S4 | 161 | 320 | 41 | 80 | 186 | −1.78 ± 0.92 | −0.82 |
| V5·S5 | 161 | 320 | 81 | 160 | 186 | −1.67 ± 0.92 | −1.24 |
| V5·S6 | 161 | 320 | 161 | 320 | 186 | −1.95 ± 0.86 | −1.88 |
| V6·S1 | 321 | 640 | 1 | 10 | 234 | excluded | — |
| V6·S2 | 321 | 640 | 11 | 20 | 234 | 0.14 ± 1.48 | −0.44 |
| V6·S3 | 321 | 640 | 21 | 40 | 234 | −0.83 ± 1.02 | −0.58 |
| V6·S4 | 321 | 640 | 41 | 80 | 234 | −2.50 ± 0.92 | −0.82 |
| V6·S5 | 321 | 640 | 81 | 160 | 234 | −2.63 ± 0.90 | −1.24 |
| V6·S6 | 321 | 640 | 161 | 320 | 234 | −2.69 ± 0.85 | −1.91 |
| V6·S7 | 321 | 640 | 321 | 640 | 234 | −2.80 ± 0.82 | −2.79 |
| V7·S1 | 641 | 1,280 | 1 | 10 | 319 | −0.22 ± 1.41 | −0.29 |
| V7·S2 | 641 | 1,280 | 11 | 20 | 319 | −0.04 ± 1.53 | −0.43 |
| V7·S3 | 641 | 1,280 | 21 | 40 | 319 | 0.42 ± 1.37 | −0.57 |
| V7·S4 | 641 | 1,280 | 41 | 80 | 319 | −1.24 ± 1.23 | −0.81 |
| V7·S5 | 641 | 1,280 | 81 | 160 | 319 | −1.90 ± 1.18 | −1.22 |
| V7·S6 | 641 | 1,280 | 161 | 320 | 319 | −1.75 ± 1.11 | −1.90 |
| V7·S7 | 641 | 1,280 | 321 | 640 | 319 | −2.86 ± 0.92 | −2.82 |
| V7·S8 | 641 | 1,280 | 641 | 1,280 | 319 | −3.96 ± 0.83 | −3.77 |
| V8·S1 | 1,281 | 2,560 | 1 | 10 | 436 | −1.15 ± 2.26 | 0.46 |
| V8·S2 | 1,281 | 2,560 | 11 | 20 | 436 | 1.41 ± 1.35 | 0.32 |
| V8·S3 | 1,281 | 2,560 | 21 | 40 | 436 | 0.39 ± 1.35 | 0.18 |
| V8·S4 | 1,281 | 2,560 | 41 | 80 | 436 | 0.14 ± 1.26 | −0.06 |
| V8·S5 | 1,281 | 2,560 | 81 | 160 | 436 | −0.82 ± 1.14 | −0.47 |
| V8·S6 | 1,281 | 2,560 | 161 | 320 | 436 | −1.17 ± 1.25 | −1.15 |
| V8·S7 | 1,281 | 2,560 | 321 | 640 | 436 | −1.92 ± 1.20 | −2.07 |
| V8·S8 | 1,281 | 2,560 | 641 | 1,280 | 436 | −3.25 ± 0.97 | −3.13 |
| V8·S9 | 1,281 | 2,560 | 1,281 | 2,560 | 436 | −4.49 ± 0.87 | −4.14 |
| V9·S1 | 2,561 | 5,120 | 1 | 10 | 486 | −0.86 ± 1.88 | 1.24 |
| V9·S2 | 2,561 | 5,120 | 11 | 20 | 486 | 1.92 ± 1.93 | 1.10 |
| V9·S3 | 2,561 | 5,120 | 21 | 40 | 486 | 1.16 ± 1.62 | 0.96 |
| V9·S4 | 2,561 | 5,120 | 41 | 80 | 486 | 1.04 ± 1.36 | 0.72 |
| V9·S5 | 2,561 | 5,120 | 81 | 160 | 486 | 0.21 ± 1.23 | 0.31 |
| V9·S6 | 2,561 | 5,120 | 161 | 320 | 486 | 0.30 ± 1.18 | −0.37 |
| V9·S7 | 2,561 | 5,120 | 321 | 640 | 486 | −0.92 ± 1.08 | −1.29 |
| V9·S8 | 2,561 | 5,120 | 641 | 1,280 | 486 | −3.14 ± 1.07 | −2.35 |
| V9·S9 | 2,561 | 5,120 | 1,281 | 2,560 | 486 | −3.88 ± 0.93 | −3.50 |
| V9·S10 | 2,561 | 5,120 | 2,561 | 5,120 | 486 | −4.01 ± 0.91 | −4.54 |
| V10·S1 | 5,121 | 10,240 | 1 | 10 | 620 | 0.90 ± 1.89 | 2.01 |
| V10·S2 | 5,121 | 10,240 | 11 | 20 | 620 | 3.73 ± 1.70 | 1.88 |
| V10·S3 | 5,121 | 10,240 | 21 | 40 | 620 | 3.93 ± 1.61 | 1.74 |
| V10·S4 | 5,121 | 10,240 | 41 | 80 | 620 | 2.32 ± 1.61 | 1.50 |
| V10·S5 | 5,121 | 10,240 | 81 | 160 | 620 | 1.35 ± 1.06 | 1.08 |
| V10·S6 | 5,121 | 10,240 | 161 | 320 | 620 | 0.83 ± 1.08 | 0.41 |
| V10·S7 | 5,121 | 10,240 | 321 | 640 | 620 | −0.37 ± 1.07 | −0.51 |
| V10·S8 | 5,121 | 10,240 | 641 | 1,280 | 620 | −2.41 ± 1.02 | −1.58 |
| V10·S9 | 5,121 | 10,240 | 1,281 | 2,560 | 620 | −3.04 ± 0.98 | −2.72 |
| V10·S10 | 5,121 | 10,240 | 2,561 | 5,120 | 620 | −3.64 ± 0.95 | −3.91 |
| V10·S11 | 5,121 | 10,240 | 5,121 | 10,240 | 620 | −4.45 ± 0.94 | −4.97 |
| V11·S1 | 10,241 | 20,480 | 1 | 10 | 631 | −1.14 ± 1.68 | 2.81 |
| V11·S2 | 10,241 | 20,480 | 11 | 20 | 631 | 3.38 ± 1.38 | 2.67 |
| V11·S3 | 10,241 | 20,480 | 21 | 40 | 631 | 0.96 ± 2.58 | 2.53 |
| V11·S4 | 10,241 | 20,480 | 41 | 80 | 631 | 1.90 ± 1.57 | 2.30 |
| V11·S5 | 10,241 | 20,480 | 81 | 160 | 631 | 1.24 ± 1.19 | 1.88 |
| V11·S6 | 10,241 | 20,480 | 161 | 320 | 631 | 0.80 ± 1.13 | 1.20 |
| V11·S7 | 10,241 | 20,480 | 321 | 640 | 631 | 0.12 ± 1.07 | 0.29 |
| V11·S8 | 10,241 | 20,480 | 641 | 1,280 | 631 | −1.57 ± 1.18 | −0.78 |
| V11·S9 | 10,241 | 20,480 | 1,281 | 2,560 | 631 | −2.51 ± 0.98 | −1.92 |
| V11·S10 | 10,241 | 20,480 | 2,561 | 5,120 | 631 | −4.27 ± 1.13 | −3.11 |
| V11·S11 | 10,241 | 20,480 | 5,121 | 10,240 | 631 | −4.74 ± 0.99 | −4.32 |
| V11·S12 | 10,241 | 20,480 | 10,241 | 20,480 | 631 | −5.12 ± 1.00 | −5.42 |
| V12·S1 | 20,481 | 40,960 | 1 | 10 | 557 | −0.23 ± 1.94 | 3.52 |
| V12·S2 | 20,481 | 40,960 | 11 | 20 | 557 | 4.34 ± 1.93 | 3.38 |
| V12·S3 | 20,481 | 40,960 | 21 | 40 | 557 | 4.28 ± 1.91 | 3.24 |
| V12·S4 | 20,481 | 40,960 | 41 | 80 | 557 | 3.41 ± 1.52 | 3.01 |
| V12·S5 | 20,481 | 40,960 | 81 | 160 | 557 | 2.65 ± 1.43 | 2.59 |
| V12·S6 | 20,481 | 40,960 | 161 | 320 | 557 | 2.66 ± 1.34 | 1.91 |
| V12·S7 | 20,481 | 40,960 | 321 | 640 | 557 | 2.28 ± 1.27 | 1.00 |
| V12·S8 | 20,481 | 40,960 | 641 | 1,280 | 557 | 0.90 ± 1.35 | −0.07 |
| V12·S9 | 20,481 | 40,960 | 1,281 | 2,560 | 557 | −0.26 ± 1.30 | −1.21 |
| V12·S10 | 20,481 | 40,960 | 2,561 | 5,120 | 557 | −1.40 ± 1.20 | −2.40 |
| V12·S11 | 20,481 | 40,960 | 5,121 | 10,240 | 557 | −2.53 ± 1.19 | −3.61 |
| V12·S12 | 20,481 | 40,960 | 10,241 | 20,480 | 557 | −4.15 ± 1.13 | −4.83 |
| V12·S13 | 20,481 | 40,960 | 20,481 | 40,960 | 557 | −7.05 ± 1.18 | −5.88 |

#### The plateaus of the length slices

| Slice | Text, words from | Text, words to | Cells | Level ± half-width | Law | Note |
|---|---|---|---|---|---|---|
| 1 | 21 | 40 | 1 | — | — | not determined: fewer than two cells |
| 2 | 41 | 80 | 3 | 1.93 ± 1.04 | 0.00 |  |
| 3 | 81 | 160 | 5 | −0.12 ± 0.64 | 0.00 |  |
| 4 | 161 | 320 | 6 | −0.25 ± 0.46 | 0.00 |  |
| 5 | 321 | 640 | 6 | −0.70 ± 0.42 | 0.00 |  |
| 6 | 641 | 1,280 | 8 | 0.01 ± 0.71 | 0.02 |  |
| 7 | 1,281 | 2,560 | 9 | 0.76 ± 0.73 | 0.77 |  |
| 8 | 2,561 | 5,120 | 10 | 1.58 ± 0.71 | 1.55 |  |
| 9 | 5,121 | 10,240 | 11 | 2.59 ± 0.68 | 2.33 |  |
| 10 | 10,241 | 20,480 | 12 | 2.56 ± 0.76 | 3.12 |  |
| 11 | 20,481 | 40,960 | 13 | 4.25 ± 1.09 | 3.84 |  |

#### The cells of the grid of the number of rules and the density

| Cell | Rules from | Rules to | Density from | Density to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|---|---|
| M1·P1 | 1 | 1 | 0.000488 | 0.000977 | 108 | −3.67 ± 2.13 | −2.70 |
| M1·P2 | 1 | 1 | 0.000977 | 0.00195 | 62 | −5.26 ± 2.35 | −3.01 |
| M1·P3 | 1 | 1 | 0.00195 | 0.00391 | 53 | −3.12 ± 2.28 | −3.41 |
| M1·P4 | 1 | 1 | 0.00391 | 0.00781 | 33 | −2.63 ± 2.23 | −3.86 |
| M1·P5 | 1 | 1 | 0.00781 | 0.0156 | 40 | −3.27 ± 2.35 | −4.38 |
| M1·P6 | 1 | 1 | 0.0156 | 0.0312 | 23 | −4.12 ± 2.33 | −5.01 |
| M1·P7 | 1 | 1 | 0.0312 | 0.0625 | 30 | −3.87 ± 2.49 | −5.66 |
| M1·P8 | 1 | 1 | 0.0625 | 0.125 | 25 | −7.30 ± 2.71 | −6.45 |
| M1·P9 | 1 | 1 | 0.125 | 0.25 | 41 | −7.97 ± 2.52 | −7.38 |
| M1·P10 | 1 | 1 | 0.25 | 0.5 | 65 | −8.46 ± 2.37, reference | −8.37 |
| M2·P2 | 2 | 2 | 0.000977 | 0.00195 | 46 | −3.14 ± 2.36 | −2.61 |
| M2·P3 | 2 | 2 | 0.00195 | 0.00391 | 40 | −4.10 ± 2.70 | −3.00 |
| M2·P4 | 2 | 2 | 0.00391 | 0.00781 | 44 | −2.46 ± 2.20 | −3.45 |
| M2·P5 | 2 | 2 | 0.00781 | 0.0156 | 24 | −4.83 ± 2.47 | −3.98 |
| M2·P6 | 2 | 2 | 0.0156 | 0.0312 | 27 | −5.12 ± 3.44 | −4.61 |
| M2·P7 | 2 | 2 | 0.0312 | 0.0625 | 33 | −5.19 ± 2.53 | −5.25 |
| M2·P8 | 2 | 2 | 0.0625 | 0.125 | 62 | −7.49 ± 3.36 | −6.04 |
| M2·P9 | 2 | 2 | 0.125 | 0.25 | 47 | −7.02 ± 2.52 | −6.97 |
| M2·P10 | 2 | 2 | 0.25 | 0.5 | 110 | −8.37 ± 2.44 | −7.96 |
| M2·P11 | 2 | 2 | 0.5 | 1 | 34 | −8.92 ± 2.52 | −9.31 |
| M3·P2 | 3 | 4 | 0.000977 | 0.00195 | 20 | −1.76 ± 2.23 | −2.24 |
| M3·P3 | 3 | 4 | 0.00195 | 0.00391 | 32 | −3.64 ± 2.29 | −2.64 |
| M3·P4 | 3 | 4 | 0.00391 | 0.00781 | 28 | −3.63 ± 3.06 | −3.09 |
| M3·P5 | 3 | 4 | 0.00781 | 0.0156 | 28 | −3.85 ± 2.51 | −3.61 |
| M3·P6 | 3 | 4 | 0.0156 | 0.0312 | 33 | −5.51 ± 4.01 | −4.24 |
| M3·P7 | 3 | 4 | 0.0312 | 0.0625 | 48 | −5.08 ± 2.42 | −4.89 |
| M3·P8 | 3 | 4 | 0.0625 | 0.125 | 37 | −5.55 ± 2.55 | −5.68 |
| M3·P9 | 3 | 4 | 0.125 | 0.25 | 84 | −7.60 ± 2.42 | −6.61 |
| M3·P10 | 3 | 4 | 0.25 | 0.5 | 98 | −8.25 ± 2.41 | −7.60 |
| M3·P11 | 3 | 4 | 0.5 | 1 | 82 | −9.56 ± 2.44 | −8.95 |
| M3·P12 | 3 | 4 | 1 | 1 | 91 | −10.33 ± 2.33 | −9.89 |
| M4·P3 | 5 | 8 | 0.00195 | 0.00391 | 20 | −2.86 ± 3.53 | −2.25 |
| M4·P4 | 5 | 8 | 0.00391 | 0.00781 | 33 | −2.46 ± 2.27 | −2.70 |
| M4·P5 | 5 | 8 | 0.00781 | 0.0156 | 26 | −2.74 ± 2.42 | −3.22 |
| M4·P6 | 5 | 8 | 0.0156 | 0.0312 | 36 | −4.36 ± 2.36 | −3.85 |
| M4·P7 | 5 | 8 | 0.0312 | 0.0625 | 33 | −5.17 ± 2.67 | −4.50 |
| M4·P8 | 5 | 8 | 0.0625 | 0.125 | 24 | −4.98 ± 2.41 | −5.29 |
| M4·P9 | 5 | 8 | 0.125 | 0.25 | 38 | −6.48 ± 2.57 | −6.22 |
| M4·P10 | 5 | 8 | 0.25 | 0.5 | 106 | −6.84 ± 2.45 | −7.21 |
| M4·P11 | 5 | 8 | 0.5 | 1 | 100 | −8.92 ± 2.40 | −8.56 |
| M4·P12 | 5 | 8 | 1 | 1 | 63 | −9.35 ± 2.38 | −9.50 |
| M5·P4 | 9 | 16 | 0.00391 | 0.00781 | 9 | −2.57 ± 2.17 | −2.31 |
| M5·P5 | 9 | 16 | 0.00781 | 0.0156 | 40 | −2.85 ± 2.30 | −2.84 |
| M5·P6 | 9 | 16 | 0.0156 | 0.0312 | 36 | −3.11 ± 2.36 | −3.47 |
| M5·P7 | 9 | 16 | 0.0312 | 0.0625 | 45 | −4.38 ± 2.30 | −4.12 |
| M5·P8 | 9 | 16 | 0.0625 | 0.125 | 30 | −5.49 ± 2.36 | −4.91 |
| M5·P9 | 9 | 16 | 0.125 | 0.25 | 28 | −5.40 ± 2.44 | −5.84 |
| M5·P10 | 9 | 16 | 0.25 | 0.5 | 93 | −7.10 ± 2.38 | −6.82 |
| M5·P11 | 9 | 16 | 0.5 | 1 | 149 | −8.21 ± 2.32 | −8.17 |
| M5·P12 | 9 | 16 | 1 | 1 | 51 | −8.83 ± 2.38 | −9.12 |
| M6·P5 | 17 | 32 | 0.00781 | 0.0156 | 21 | −2.40 ± 2.29 | −2.41 |
| M6·P6 | 17 | 32 | 0.0156 | 0.0312 | 27 | −3.79 ± 3.08 | −3.04 |
| M6·P7 | 17 | 32 | 0.0312 | 0.0625 | 21 | −3.19 ± 2.44 | −3.69 |
| M6·P8 | 17 | 32 | 0.0625 | 0.125 | 24 | −4.37 ± 2.42 | −4.48 |
| M6·P9 | 17 | 32 | 0.125 | 0.25 | 23 | −5.43 ± 2.39 | −5.41 |
| M6·P10 | 17 | 32 | 0.25 | 0.5 | 74 | −6.88 ± 2.59 | −6.39 |
| M6·P11 | 17 | 32 | 0.5 | 1 | 83 | −7.47 ± 2.36 | −7.74 |
| M6·P12 | 17 | 32 | 1 | 1 | 102 | −7.85 ± 2.31 | −8.69 |
| M7·P6 | 33 | 64 | 0.0156 | 0.0312 | 15 | −1.74 ± 2.38 | −2.64 |
| M7·P7 | 33 | 64 | 0.0312 | 0.0625 | 12 | −2.48 ± 2.45 | −3.29 |
| M7·P8 | 33 | 64 | 0.0625 | 0.125 | 21 | −4.51 ± 2.71 | −4.08 |
| M7·P9 | 33 | 64 | 0.125 | 0.25 | 32 | −4.63 ± 2.42 | −5.01 |
| M7·P10 | 33 | 64 | 0.25 | 0.5 | 56 | −6.73 ± 2.41 | −5.99 |
| M7·P11 | 33 | 64 | 0.5 | 1 | 74 | −6.55 ± 2.32 | −7.34 |
| M7·P12 | 33 | 64 | 1 | 1 | 53 | −7.18 ± 2.33 | −8.29 |
| M8·P7 | 65 | 128 | 0.0312 | 0.0625 | 12 | −2.20 ± 2.41 | −2.93 |
| M8·P8 | 65 | 128 | 0.0625 | 0.125 | 24 | −3.58 ± 2.38 | −3.72 |
| M8·P9 | 65 | 128 | 0.125 | 0.25 | 30 | −4.06 ± 2.38 | −4.65 |
| M8·P10 | 65 | 128 | 0.25 | 0.5 | 52 | −6.21 ± 2.34 | −5.63 |
| M8·P11 | 65 | 128 | 0.5 | 1 | 65 | −6.40 ± 2.31 | −6.98 |
| M8·P12 | 65 | 128 | 1 | 1 | 57 | −7.65 ± 2.32 | −7.93 |
| M9·P8 | 129 | 256 | 0.0625 | 0.125 | 15 | −3.39 ± 3.62 | −3.28 |
| M9·P9 | 129 | 256 | 0.125 | 0.25 | 26 | −6.21 ± 4.70 | −4.21 |
| M9·P10 | 129 | 256 | 0.25 | 0.5 | 46 | −5.62 ± 2.71 | −5.20 |
| M9·P11 | 129 | 256 | 0.5 | 1 | 61 | −6.87 ± 2.39 | −6.55 |
| M9·P12 | 129 | 256 | 1 | 1 | 73 | −7.56 ± 2.33 | −7.49 |
| M10·P9 | 257 | 512 | 0.125 | 0.25 | 16 | −3.93 ± 3.70 | −3.84 |
| M10·P10 | 257 | 512 | 0.25 | 0.5 | 24 | −3.27 ± 2.44 | −4.83 |
| M10·P11 | 257 | 512 | 0.5 | 1 | 98 | −6.88 ± 2.54 | −6.18 |
| M10·P12 | 257 | 512 | 1 | 1 | 63 | −9.51 ± 2.66 | −7.12 |

#### The plateaus of the slices of the number of rules

| Slice | Rules from | Rules to | Cells | Level ± half-width | Law | Note |
|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 9 | 0.32 ± 0.27 | 0.00 |  |
| 2 | 2 | 2 | 10 | 0.29 ± 0.30 | 0.41 |  |
| 3 | 3 | 4 | 11 | 0.30 ± 0.32 | 0.77 |  |
| 4 | 5 | 8 | 10 | 1.13 ± 0.34 | 1.16 |  |
| 5 | 9 | 16 | 9 | 1.47 ± 0.32 | 1.54 |  |
| 6 | 17 | 32 | 8 | 2.11 ± 0.41 | 1.98 |  |
| 7 | 33 | 64 | 7 | 2.78 ± 0.45 | 2.38 |  |
| 8 | 65 | 128 | 6 | 2.98 ± 0.47 | 2.74 |  |
| 9 | 129 | 256 | 5 | 2.87 ± 0.69 | 3.17 |  |
| 10 | 257 | 512 | 4 | 3.44 ± 0.83 | 3.54 |  |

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
| Variance of the request shift, common to all requests | 3.01 ± 0.29 |
| Requests | 3,769 |
| Trials | 7,895,143 |
| Failures | 6,894,664 |
| Parameters | 116 |
| Removed bins | V1·S1, V2·S1, V4·S1 |

The variance by the load turned bins against the median request of the data, so the quantity keeps one variance: the variance by the load turns bins against the median request: p_bin_2: passport +0.77, median request -3.27 ± 1.99; p_bin_3: passport +0.70, median request -1.92 ± 1.53; p_bin_4: passport +0.86, median request -1.95 ± 0.75; p_bin_5: passport +0.46, median request -2.46 ± 0.78; p_bin_6: passport +0.62, median request -1.43 ± 0.41; p_bin_7: passport +0.42, median request -1.30 ± 0.43; p_bin_8: passport +0.32, median request -0.97 ± 0.42.

### The laws

**The law of the length slices.** A two-asymptote hyperbola, chosen by the smallest QAIC among 3 forms; $\chi^2 = 91.3$ over 86 cells.

$$\eta_v(\ell) = \frac{1}{2}\left[(\kappa\,\ell + \lambda) + \mu - \sqrt{(\kappa\,\ell + \lambda - \mu)^2 + \kappa^2\omega^2}\,\right]$$

- $\eta_v(\ell)$ — the logit of a success of a rule word on its place in the slice of a text length;
- $\ell = \log_2 s$ — the binary logarithm of the word number $s$ in the answer;
- $\mu$ — the own level of the slice, the plateau of its curve at $s \to 0$, in the table of the slices.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $\kappa$ | the slope of the falling asymptote | −1.40 ± 0.07 |
| $\lambda$ | the intercept of the falling asymptote at the zero of the abscissa | 16.08 ± 1.09 |
| $\omega$ | the width of the corner | 3.78 ± 0.68 |

**The law of the levels of the slices.** A binary exponential, chosen by the smallest QAIC among 3 forms; $\chi^2 = 10.3$ over 11 slices.

$$\mu(u) = \mu - A\cdot 2^{\gamma u}$$

- $\mu(u)$ — the level of the slices;
- $u = \log_2(v/20)$ — the binary logarithm of the text length $v$ counted from 20 words.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $\mu$ | the level | 9.03 ± 0.74 |
| $A$ | the amplitude of the change | 0.00029 ± 0.0015 |
| $\gamma$ | the exponent of the change per unit of the abscissa | 1.23 ± 0.69 |

**The law of the density.** A two-slope hyperbola, chosen by the smallest QAIC among 4 forms; $\chi^2 = 7.3$ over 11 bins.

$$P(x) = \mu + \beta\,(x - x_*) + \frac{\kappa}{2}\left[(x - x_*) + \sqrt{(x - x_*)^2 + \omega^2}\,\right]$$

- $P(x)$ — the contribution of the density to the logit of a success;
- $x = \log_2(p/2^{-10})$ — the binary logarithm of the density $p = m/D$ counted from $2^{-10}$.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $\mu$ | the level at the crossing of the asymptotes | −0.31 ± 0.27 |
| $\kappa$ | the change of the slope at the corner | 1.28 ± 0.40 |
| $x_*$ | the abscissa of the corner | 8.44 ± 0.42 |
| $\omega$ | the width of the corner | 0.0010 ± 0.00 |
| $\beta$ | the slope of the left asymptote | −0.0059 ± 0.06 |

On the bound of its range: $\omega$.

**The law of the number of rules.** A line, chosen by the smallest QAIC among 3 forms; $\chi^2 = 6.9$ over 9 bins.

$$M(x) = a + b\,x$$

- $M(x)$ — the contribution of the number of rules to the logit of a success;
- $x = \log_2 m$ — the binary logarithm of the number of rules $m$.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $a$ | the value of the law at the zero of the abscissa | −0.82 ± 0.39 |
| $b$ | the slope | −0.33 ± 0.05 |

**The law of the rule number.** A line, chosen by the smallest QAIC among 3 forms; $\chi^2 = 6.7$ over 9 bins.

$$R(x) = a + b\,x$$

- $R(x)$ — the contribution of the rule number to the logit of a success;
- $x = \log_2 r$ — the binary logarithm of the number $r$ of the rule in the list.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $a$ | the value of the law at the zero of the abscissa | −0.26 ± 0.19 |
| $b$ | the slope | −0.18 ± 0.01 |

### The level

$$\alpha = \mu_0 + \mu_P + \lambda_M + \lambda_R$$

- $\alpha$ — the level of the quantity, the logit at the zero point of the loads;
- $\mu_0$ — the law of the levels of the slices at 20 words;
- $\mu_P$ — the law of the density at $p = 2^{-10}$;
- $\lambda_M$ — the law of the number of rules at one rule;
- $\lambda_R$ — the law of the rule number at the first rule of the list.

| Term | Value ± half-width |
|---|---|
| $\alpha$ | 7.70 ± 0.80 |
| $\mu_0$ | 9.03 ± 0.74 |
| $\mu_P$ | −0.26 ± 0.41 |
| $\lambda_M$ | −0.82 ± 0.39 |
| $\lambda_R$ | −0.26 ± 0.19 |

### The capacities

| Capacity | q | By the law | By the bins |
|---|---|---|---|
| instruction capacity, rules | 0.5 | 14.4 (13.2–15.7) | 12.9 |
| fatigue capacity, words | 0.5 | 932 (775–1,119) | - |

The instruction capacity is the number of rules at which the price of the list of rules, the number of rules and the rule numbers together, spends the level. The fatigue capacity is the word at which the full law of the length grid spends it, on a text of the same length.

### The bins after the correction

#### The cells of the length grid

| Cell | Text from | Text to | Word from | Word to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|---|---|
| V1·S1 | 1 | 20 | 1 | 10 | 13 | excluded | — |
| V1·S2 | 1 | 20 | 11 | 20 | 13 | −3.77 ± 2.40 | −1.98 |
| V2·S1 | 21 | 40 | 1 | 10 | 40 | excluded | — |
| V2·S2 | 21 | 40 | 11 | 20 | 45 | −2.50 ± 1.11 | −3.02 |
| V2·S3 | 21 | 40 | 21 | 40 | 45 | −3.98 ± 1.10 | −3.42 |
| V3·S1 | 41 | 80 | 1 | 10 | 111 | −2.13 ± 1.30 | −2.46 |
| V3·S2 | 41 | 80 | 11 | 20 | 114 | −1.42 ± 1.04 | −2.94 |
| V3·S3 | 41 | 80 | 21 | 40 | 116 | −3.90 ± 0.80 | −3.36 |
| V3·S4 | 41 | 80 | 41 | 80 | 116 | −4.59 ± 0.76 | −3.91 |
| V4·S1 | 81 | 160 | 1 | 10 | 134 | excluded | — |
| V4·S2 | 81 | 160 | 11 | 20 | 131 | 0.52 ± 1.94 | −2.45 |
| V4·S3 | 81 | 160 | 21 | 40 | 139 | −3.06 ± 0.80 | −2.95 |
| V4·S4 | 81 | 160 | 41 | 80 | 143 | −4.21 ± 0.71 | −3.62 |
| V4·S5 | 81 | 160 | 81 | 160 | 145 | −4.64 ± 0.70 | −4.44 |
| V5·S1 | 161 | 320 | 1 | 10 | 164 | −0.43 ± 1.54 | −1.25 |
| V5·S2 | 161 | 320 | 11 | 20 | 166 | 0.17 ± 1.50 | −1.93 |
| V5·S3 | 161 | 320 | 21 | 40 | 172 | −2.88 ± 0.99 | −2.52 |
| V5·S4 | 161 | 320 | 41 | 80 | 181 | −3.86 ± 0.74 | −3.29 |
| V5·S5 | 161 | 320 | 81 | 160 | 186 | −4.80 ± 0.70 | −4.23 |
| V5·S6 | 161 | 320 | 161 | 320 | 186 | −5.66 ± 0.71 | −5.25 |
| V6·S1 | 321 | 640 | 1 | 10 | 195 | 0.47 ± 1.91 | −0.69 |
| V6·S2 | 321 | 640 | 11 | 20 | 197 | 1.54 ± 2.04 | −1.50 |
| V6·S3 | 321 | 640 | 21 | 40 | 212 | −2.54 ± 0.85 | −2.17 |
| V6·S4 | 321 | 640 | 41 | 80 | 220 | −3.73 ± 0.73 | −3.03 |
| V6·S5 | 321 | 640 | 81 | 160 | 229 | −4.57 ± 0.69 | −4.06 |
| V6·S6 | 321 | 640 | 161 | 320 | 234 | −5.27 ± 0.68 | −5.18 |
| V6·S7 | 321 | 640 | 321 | 640 | 232 | −6.30 ± 0.69 | −6.32 |
| V7·S1 | 641 | 1,280 | 1 | 10 | 254 | −0.38 ± 1.27 | −0.21 |
| V7·S2 | 641 | 1,280 | 11 | 20 | 250 | −0.26 ± 1.01 | −1.15 |
| V7·S3 | 641 | 1,280 | 21 | 40 | 265 | −2.62 ± 0.79 | −1.92 |
| V7·S4 | 641 | 1,280 | 41 | 80 | 289 | −3.30 ± 0.71 | −2.85 |
| V7·S5 | 641 | 1,280 | 81 | 160 | 302 | −3.92 ± 0.69 | −3.92 |
| V7·S6 | 641 | 1,280 | 161 | 320 | 312 | −4.69 ± 0.69 | −5.08 |
| V7·S7 | 641 | 1,280 | 321 | 640 | 316 | −5.76 ± 0.68 | −6.31 |
| V7·S8 | 641 | 1,280 | 641 | 1,280 | 318 | −7.57 ± 0.70 | −7.50 |
| V8·S1 | 1,281 | 2,560 | 1 | 10 | 313 | −1.45 ± 0.79 | −0.71 |
| V8·S2 | 1,281 | 2,560 | 11 | 20 | 314 | −1.10 ± 0.93 | −1.51 |
| V8·S3 | 1,281 | 2,560 | 21 | 40 | 337 | −2.26 ± 0.80 | −2.19 |
| V8·S4 | 1,281 | 2,560 | 41 | 80 | 373 | −2.99 ± 0.74 | −3.05 |
| V8·S5 | 1,281 | 2,560 | 81 | 160 | 385 | −3.61 ± 0.73 | −4.06 |
| V8·S6 | 1,281 | 2,560 | 161 | 320 | 401 | −4.53 ± 0.71 | −5.18 |
| V8·S7 | 1,281 | 2,560 | 321 | 640 | 418 | −5.55 ± 0.70 | −6.38 |
| V8·S8 | 1,281 | 2,560 | 641 | 1,280 | 428 | −7.47 ± 0.70 | −7.63 |
| V8·S9 | 1,281 | 2,560 | 1,281 | 2,560 | 432 | −9.27 ± 0.74 | −8.84 |
| V9·S1 | 2,561 | 5,120 | 1 | 10 | 287 | −2.09 ± 0.80 | −1.13 |
| V9·S2 | 2,561 | 5,120 | 11 | 20 | 286 | −1.68 ± 0.85 | −1.84 |
| V9·S3 | 2,561 | 5,120 | 21 | 40 | 327 | −2.03 ± 0.82 | −2.44 |
| V9·S4 | 2,561 | 5,120 | 41 | 80 | 366 | −3.03 ± 0.78 | −3.24 |
| V9·S5 | 2,561 | 5,120 | 81 | 160 | 391 | −3.75 ± 0.75 | −4.19 |
| V9·S6 | 2,561 | 5,120 | 161 | 320 | 413 | −4.54 ± 0.75 | −5.28 |
| V9·S7 | 2,561 | 5,120 | 321 | 640 | 444 | −5.61 ± 0.75 | −6.45 |
| V9·S8 | 2,561 | 5,120 | 641 | 1,280 | 466 | −7.65 ± 0.73 | −7.68 |
| V9·S9 | 2,561 | 5,120 | 1,281 | 2,560 | 465 | −9.51 ± 0.74 | −8.97 |
| V9·S10 | 2,561 | 5,120 | 2,561 | 5,120 | 465 | −10.43 ± 0.79 | −10.21 |
| V10·S1 | 5,121 | 10,240 | 1 | 10 | 339 | −2.54 ± 0.81 | −1.80 |
| V10·S2 | 5,121 | 10,240 | 11 | 20 | 332 | −1.85 ± 0.87 | −2.37 |
| V10·S3 | 5,121 | 10,240 | 21 | 40 | 382 | −2.71 ± 0.82 | −2.88 |
| V10·S4 | 5,121 | 10,240 | 41 | 80 | 417 | −3.55 ± 0.80 | −3.57 |
| V10·S5 | 5,121 | 10,240 | 81 | 160 | 450 | −4.16 ± 0.79 | −4.43 |
| V10·S6 | 5,121 | 10,240 | 161 | 320 | 485 | −5.15 ± 0.79 | −5.45 |
| V10·S7 | 5,121 | 10,240 | 321 | 640 | 517 | −6.11 ± 0.79 | −6.57 |
| V10·S8 | 5,121 | 10,240 | 641 | 1,280 | 545 | −7.90 ± 0.76 | −7.78 |
| V10·S9 | 5,121 | 10,240 | 1,281 | 2,560 | 575 | −9.78 ± 0.76 | −9.04 |
| V10·S10 | 5,121 | 10,240 | 2,561 | 5,120 | 591 | −10.80 ± 0.78 | −10.33 |
| V10·S11 | 5,121 | 10,240 | 5,121 | 10,240 | 585 | −11.36 ± 0.79 | −11.56 |
| V11·S1 | 10,241 | 20,480 | 1 | 10 | 399 | −3.25 ± 0.79 | −2.97 |
| V11·S2 | 10,241 | 20,480 | 11 | 20 | 407 | −3.28 ± 0.80 | −3.39 |
| V11·S3 | 10,241 | 20,480 | 21 | 40 | 444 | −3.53 ± 0.80 | −3.75 |
| V11·S4 | 10,241 | 20,480 | 41 | 80 | 496 | −4.25 ± 0.79 | −4.26 |
| V11·S5 | 10,241 | 20,480 | 81 | 160 | 512 | −4.95 ± 0.79 | −4.95 |
| V11·S6 | 10,241 | 20,480 | 161 | 320 | 525 | −5.66 ± 0.79 | −5.82 |
| V11·S7 | 10,241 | 20,480 | 321 | 640 | 555 | −6.61 ± 0.79 | −6.85 |
| V11·S8 | 10,241 | 20,480 | 641 | 1,280 | 587 | −8.27 ± 0.77 | −7.97 |
| V11·S9 | 10,241 | 20,480 | 1,281 | 2,560 | 579 | −9.86 ± 0.76 | −9.18 |
| V11·S10 | 10,241 | 20,480 | 2,561 | 5,120 | 591 | −10.87 ± 0.77 | −10.44 |
| V11·S11 | 10,241 | 20,480 | 5,121 | 10,240 | 590 | −11.78 ± 0.77 | −11.73 |
| V11·S12 | 10,241 | 20,480 | 10,241 | 20,480 | 595 | −12.06 ± 0.79 | −12.96 |
| V12·S1 | 20,481 | 40,960 | 1 | 10 | 283 | −3.55 ± 0.76 | −3.39 |
| V12·S2 | 20,481 | 40,960 | 11 | 20 | 302 | −3.77 ± 0.82 | −3.77 |
| V12·S3 | 20,481 | 40,960 | 21 | 40 | 316 | −3.91 ± 0.81 | −4.09 |
| V12·S4 | 20,481 | 40,960 | 41 | 80 | 358 | −4.48 ± 0.79 | −4.55 |
| V12·S5 | 20,481 | 40,960 | 81 | 160 | 410 | −5.13 ± 0.78 | −5.18 |
| V12·S6 | 20,481 | 40,960 | 161 | 320 | 432 | −5.91 ± 0.78 | −5.99 |
| V12·S7 | 20,481 | 40,960 | 321 | 640 | 454 | −6.79 ± 0.79 | −6.96 |
| V12·S8 | 20,481 | 40,960 | 641 | 1,280 | 489 | −8.30 ± 0.78 | −8.06 |
| V12·S9 | 20,481 | 40,960 | 1,281 | 2,560 | 497 | −9.82 ± 0.81 | −9.24 |
| V12·S10 | 20,481 | 40,960 | 2,561 | 5,120 | 518 | −11.04 ± 0.80 | −10.48 |
| V12·S11 | 20,481 | 40,960 | 5,121 | 10,240 | 520 | −12.23 ± 0.81 | −11.76 |
| V12·S12 | 20,481 | 40,960 | 10,241 | 20,480 | 519 | −12.84 ± 0.82 | −13.07 |
| V12·S13 | 20,481 | 40,960 | 20,481 | 40,960 | 501 | −13.30 ± 0.86 | −14.29 |

#### The levels of the length slices

| Slice | Text, words from | Text, words to | Cells | Level ± half-width | Law | Note |
|---|---|---|---|---|---|---|
| 1 | 1 | 20 | 1 | — | — | not determined: fewer than two cells |
| 2 | 21 | 40 | 2 | −1.46 ± 1.48 | −0.00 |  |
| 3 | 41 | 80 | 4 | −1.36 ± 1.03 | −0.00 |  |
| 4 | 81 | 160 | 4 | −0.70 ± 1.02 | −0.00 |  |
| 5 | 161 | 320 | 6 | 0.09 ± 1.13 | −0.01 |  |
| 6 | 321 | 640 | 7 | 0.82 ± 1.13 | −0.02 |  |
| 7 | 641 | 1,280 | 8 | 1.45 ± 1.12 | −0.04 |  |
| 8 | 1,281 | 2,560 | 9 | 0.79 ± 0.89 | −0.10 |  |
| 9 | 2,561 | 5,120 | 10 | 0.25 ± 0.92 | −0.23 |  |
| 10 | 5,121 | 10,240 | 11 | −0.58 ± 0.91 | −0.54 |  |
| 11 | 10,241 | 20,480 | 12 | −1.96 ± 0.74 | −1.22 |  |
| 12 | 20,481 | 40,960 | 13 | −2.44 ± 0.75 | −2.70 |  |

#### The density

| Bin | Density from | Density to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 0.000488 | 0.000977 | 108 | −0.05 ± 0.38 | 0.00 |
| 2 | 0.000977 | 0.00195 | 126 | −0.13 ± 0.35 | −0.00 |
| 3 | 0.00195 | 0.00391 | 143 | −0.10 ± 0.30 | −0.01 |
| 4 | 0.00391 | 0.00781 | 146 | 0.05 ± 0.30 | −0.01 |
| 5 | 0.00781 | 0.0156 | 179 | −0.11 ± 0.32 | −0.02 |
| 6 | 0.0156 | 0.0312 | 193 | 0.12 ± 0.30 | −0.03 |
| 7 | 0.0312 | 0.0625 | 233 | 0.00 ± 0.43 | −0.03 |
| 8 | 0.0625 | 0.125 | 259 | 0.15 ± 0.42 | −0.04 |
| 9 | 0.125 | 0.25 | 360 | −0.27 ± 0.43 | −0.04 |
| 10 | 0.25 | 0.5 | 724 | 0.26 ± 0.41, reference | −0.05 |
| 11 | 0.5 | 1 | 746 | 1.19 ± 0.41 | 1.19 |
| 12 | 1 | 1 | 552 | 1.94 ± 0.42 | 1.94 |

#### The number of rules

| Bin | Rules from | Rules to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 1 | 1 | 480 | 0.82 ± 0.39, reference | 0.00 |
| 2 | 2 | 2 | 461 | −0.16 ± 0.18 | −0.33 |
| 3 | 3 | 4 | 578 | −0.59 ± 0.16 | −0.63 |
| 4 | 5 | 8 | 477 | −1.11 ± 0.20 | −0.96 |
| 5 | 9 | 16 | 481 | −1.37 ± 0.23 | −1.27 |
| 6 | 17 | 32 | 374 | −1.60 ± 0.28 | −1.59 |
| 7 | 33 | 64 | 263 | −1.86 ± 0.35 | −1.93 |
| 8 | 65 | 128 | 240 | −2.08 ± 0.42 | −2.23 |
| 9 | 129 | 256 | 215 | −2.42 ± 0.48 | −2.58 |
| 10 | 257 | 512 | 200 | −3.10 ± 0.59 | −2.88 |

#### The rule number

| Bin | Rule number from | Rule number to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 1 | 1 | 3,745 | 0.26 ± 0.19, reference | 0.00 |
| 2 | 2 | 2 | 3,264 | −0.03 ± 0.17 | −0.18 |
| 3 | 3 | 4 | 2,807 | −0.29 ± 0.13 | −0.32 |
| 4 | 5 | 8 | 2,235 | −0.47 ± 0.09 | −0.48 |
| 5 | 9 | 16 | 1,763 | −0.64 ± 0.08 | −0.64 |
| 6 | 17 | 32 | 1,287 | −0.82 ± 0.08 | −0.81 |
| 7 | 33 | 64 | 913 | −1.04 ± 0.09 | −0.99 |
| 8 | 65 | 128 | 653 | −1.20 ± 0.10 | −1.16 |
| 9 | 129 | 256 | 415 | −1.31 ± 0.10 | −1.34 |
| 10 | 257 | 512 | 200 | −1.47 ± 0.12 | −1.51 |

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
| Variance of the request shift, mean over the requests | 1.46 ± 0.19 |
| Requests | 3,200 |
| Trials | 24,229,266 |
| Failures | 37,043 |
| Parameters | 39 |
| Removed bins | text length 1 |

### The variance of the request shift

The variance of the shift depends on the load:

$$\ln\sigma_j = z_j\cdot\gamma$$

- $\sigma_j$ — the standard deviation of the shift of the request $j$;
- $z_j$ — the row of the groups of the load of the request: its text length, density and number of rules;
- $\gamma$ — the parameters of the groups.

It has 26 parameters more than one variance, and $2\,\Delta\ln L$ = 283.6. The variance of the table above is the mean over the requests. A group is taken with the other two axes averaged over the requests.

| Axis | Group | From | To | Share of the requests | $\sigma^2$ |
|---|---|---|---|---|---|
| text length, words | 1 | 21 | 160 | 0.07 | 0.10 ± 0.31 |
| text length, words | 2 | 161 | 320 | 0.05 | 0.55 ± 0.63 |
| text length, words | 3 | 321 | 640 | 0.06 | 0.48 ± 0.36 |
| text length, words | 4 | 641 | 1,280 | 0.08 | 0.75 ± 0.45 |
| text length, words | 5 | 1,281 | 2,560 | 0.11 | 1.29 ± 0.47 |
| text length, words | 6 | 2,561 | 5,120 | 0.13 | 1.53 ± 0.48 |
| text length, words | 7 | 5,121 | 10,240 | 0.17 | 1.83 ± 0.53 |
| text length, words | 8 | 10,241 | 20,480 | 0.17 | 1.92 ± 0.42 |
| text length, words | 9 | 20,481 | 40,960 | 0.15 | 2.53 ± 0.75 |
| density | 1 | 0.000488 | 0.00195 | 0.07 | 0.38 ± 0.37 |
| density | 2 | 0.00195 | 0.00391 | 0.04 | 0.50 ± 0.47 |
| density | 3 | 0.00391 | 0.00781 | 0.05 | 0.79 ± 0.58 |
| density | 4 | 0.00781 | 0.0156 | 0.06 | 0.89 ± 0.59 |
| density | 5 | 0.0156 | 0.0312 | 0.06 | 0.46 ± 0.31 |
| density | 6 | 0.0312 | 0.0625 | 0.07 | 0.59 ± 0.35 |
| density | 7 | 0.0625 | 0.125 | 0.08 | 0.62 ± 0.33 |
| density | 8 | 0.125 | 0.25 | 0.11 | 1.20 ± 0.48 |
| density | 9 | 0.25 | 0.5 | 0.22 | 1.53 ± 0.52 |
| density | 10 | 0.5 | 1 | 0.23 | 3.49 ± 1.28 |
| number of rules | 1 | 1 | 1 | 0.15 | 1.59 ± 0.91 |
| number of rules | 2 | 2 | 2 | 0.14 | 1.24 ± 0.63 |
| number of rules | 3 | 3 | 4 | 0.15 | 2.30 ± 0.73 |
| number of rules | 4 | 5 | 8 | 0.13 | 1.31 ± 0.50 |
| number of rules | 5 | 9 | 16 | 0.13 | 1.14 ± 0.49 |
| number of rules | 6 | 17 | 32 | 0.09 | 0.73 ± 0.42 |
| number of rules | 7 | 33 | 64 | 0.07 | 0.80 ± 0.39 |
| number of rules | 8 | 65 | 128 | 0.06 | 0.67 ± 0.36 |
| number of rules | 9 | 129 | 256 | 0.04 | 0.32 ± 0.27 |
| number of rules | 10 | 257 | 512 | 0.04 | 0.93 ± 0.70 |

The approximations through the groups, by the residuals in $\ln\sigma^2$, serve the eye.

| Axis | Approximation | Parameters | $\chi^2$ |
|---|---|---|---|
| text length, words | $a + b\,\log_2 v$ | $a$ = −1.66, $b$ = 0.26 | 3.0 over 9 groups |
| density | $a + b\,\log_2 p$ | $a$ = 1.79, $b$ = 0.15 | 30.6 over 10 groups |
| number of rules | $c + \frac{A}{1 + m/m_0}$ | $c$ = 0.53, $A$ = 1.58, $m_0$ = 8.64 | 11.5 over 10 groups |

### The laws

The laws run through the bins without the poorly determined ones; a bin weighs $1/(\sigma_i^2 + \tau^2)$, its own variance and the scatter of the bins around the law, and the errors are carried by the full covariance of the bins.

**The law of the length.** A binary exponential, chosen by the smallest QAIC among 3 forms; $\chi^2 = 6.2$ over 10 bins.

$$V(u) = \mu - A\cdot 2^{\gamma u}$$

- $V(u)$ — the contribution of the text length to the logit of no misfire;
- $u = \log_2(v/20)$ — the binary logarithm of the text length $v$ counted from 20 words.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $\mu$ | the level | 5.22 ± 0.61 |
| $A$ | the amplitude of the change | −0.12 ± 0.14 |
| $\gamma$ | the exponent of the change per unit of the abscissa | 0.45 ± 0.14 |

**The law of the share of the answer.** An exponential, chosen by the smallest QAIC among 2 forms; $\chi^2 = 0.8$ over 9 bins.

$$Q(q) = c + A\,e^{-q/\tau}$$

- $Q(q)$ — the contribution of the share of the answer to the logit of no misfire;
- $q = s/v$ — the share of the answer already written.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $c$ | the level far from the zero of the abscissa | 0.08 ± 0.06 |
| $A$ | the change from the zero of the abscissa | −2.59 ± 3.01 |
| $\tau$ | the length of the decay | 0.04 ± 0.04 |

A fall of −2.59 over the whole answer.

**The law of the density.** A binary exponential, chosen by the smallest QAIC among 4 forms; $\chi^2 = 5.6$ over 10 bins.

$$P(x) = \mu - A\cdot 2^{\gamma x}$$

- $P(x)$ — the contribution of the density to the logit of no misfire;
- $x = \log_2(p/2^{-10})$ — the binary logarithm of the density $p = m/D$ counted from $2^{-10}$, and $p$ the density itself.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $\mu$ | the level | 4.24 ± 1.44 |
| $A$ | the amplitude of the change | 1.09 ± 0.97 |
| $\gamma$ | the exponent of the change per unit of the abscissa | 0.24 ± 0.10 |

**The law of the number of rules.** A line, chosen by the smallest QAIC among 3 forms; $\chi^2 = 6.4$ over 9 bins.

$$M(x) = a + b\,x$$

- $M(x)$ — the contribution of the number of rules to the logit of no misfire;
- $x = \log_2 m$ — the binary logarithm of the number of rules $m$.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $a$ | the value of the law at the zero of the abscissa | 0.16 ± 0.39 |
| $b$ | the slope | 0.01 ± 0.05 |

### The level

$$\alpha_F = V(20) + Q(0) + \delta_P + M(1)$$

- $\alpha_F$ — the level of the quantity, the logit at the zero point of the loads;
- $V(20)$ — the law of the length at 20 words;
- $Q(0)$ — the law of the share of the answer at its start;
- $\delta_P$ — the maximum of the law of the density;
- $M(1)$ — the law of the number of rules at one rule.

| Term | Value ± half-width |
|---|---|
| $\alpha_F$ | 6.15 ± 3.14 |
| $V(20)$ | 5.34 ± 0.52 |
| $Q(0)$ | −2.50 ± 3.00 |
| $\delta_P$ | 3.15 ± 0.56 |
| $M(1)$ | 0.16 ± 0.39 |

The maximum of the law of the density stands at the density 0.0010. The edge of the measured area: 512 rules and 40,960 words.

### The capacities

| Capacity | q | By the law | By the bins |
|---|---|---|---|
| instruction capacity, rules | 0.5 | none: the law gives no root | at least 512, reserve left 5.99 |
| fatigue capacity, words | 0.5 | none: the law gives no root | - |

The instruction capacity is the number of rules at the zero point. The fatigue capacity is the number of the last word of a text of the same length at the zero point.

### The bins after the correction

#### The text length

| Bin | Text, words from | Text, words to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 1 | 20 | 10 | excluded | — |
| 2 | 21 | 40 | 35 | 1.09 ± 1.91, outside the law | 0.04 |
| 3 | 41 | 80 | 80 | −0.05 ± 0.56 | 0.10 |
| 4 | 81 | 160 | 122 | −0.10 ± 0.46 | 0.18 |
| 5 | 161 | 320 | 156 | 0.54 ± 0.46 | 0.29 |
| 6 | 321 | 640 | 205 | 0.68 ± 0.48 | 0.43 |
| 7 | 641 | 1,280 | 270 | 0.61 ± 0.41 | 0.64 |
| 8 | 1,281 | 2,560 | 362 | 0.77 ± 0.41 | 0.90 |
| 9 | 2,561 | 5,120 | 426 | 1.36 ± 0.45 | 1.27 |
| 10 | 5,121 | 10,240 | 532 | 1.76 ± 0.49 | 1.78 |
| 11 | 10,241 | 20,480 | 531 | 2.51 ± 0.49 | 2.50 |
| 12 | 20,481 | 40,960 | 481 | 3.38 ± 0.44 | 3.39 |

#### The share of the answer

| Bin | Share from | Share to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 0 | 0.1 | 3,156 | 1.87 ± 3.13 | 1.87 |
| 2 | 0.1 | 0.2 | 3,145 | 2.53 ± 3.15 | 2.53 |
| 3 | 0.2 | 0.3 | 3,127 | 2.60 ± 3.08 | 2.58 |
| 4 | 0.3 | 0.4 | 3,097 | 2.60 ± 3.05 | 2.59 |
| 5 | 0.4 | 0.5 | 3,085 | 2.59 ± 3.03 | 2.59 |
| 6 | 0.5 | 0.6 | 3,071 | 2.58 ± 3.01 | 2.59 |
| 7 | 0.6 | 0.7 | 3,053 | 2.59 ± 3.01 | 2.59 |
| 8 | 0.7 | 0.8 | 3,040 | 2.57 ± 2.99 | 2.59 |
| 9 | 0.8 | 0.9 | 3,057 | 2.60 ± 3.00 | 2.59 |
| 10 | 0.9 | 1 | 3,091 | 2.50 ± 3.00, reference | 2.59 |

#### The density

| Bin | Density from | Density to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 0.000488 | 0.000977 | 107 | −0.12 ± 0.34 | 0.08 |
| 2 | 0.000977 | 0.00195 | 126 | 0.17 ± 0.39 | −0.07 |
| 3 | 0.00195 | 0.00391 | 143 | −0.09 ± 0.52 | −0.26 |
| 4 | 0.00391 | 0.00781 | 146 | −0.39 ± 0.51 | −0.50 |
| 5 | 0.00781 | 0.0156 | 179 | −0.67 ± 0.54 | −0.77 |
| 6 | 0.0156 | 0.0312 | 193 | −1.39 ± 0.41 | −1.13 |
| 7 | 0.0312 | 0.0625 | 233 | −1.43 ± 0.50 | −1.49 |
| 8 | 0.0625 | 0.125 | 258 | −1.97 ± 0.53 | −1.96 |
| 9 | 0.125 | 0.25 | 359 | −2.43 ± 0.61 | −2.51 |
| 10 | 0.25 | 0.5 | 722 | −3.15 ± 0.56, reference | −3.13 |
| 11 | 0.5 | 1 | 744 | −3.92 ± 0.61 | −3.89 |

#### The number of rules

| Bin | Rules from | Rules to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 1 | 1 | 479 | −0.16 ± 0.39, reference | 0.00 |
| 2 | 2 | 2 | 461 | −0.12 ± 0.19 | 0.01 |
| 3 | 3 | 4 | 483 | 0.07 ± 0.23 | 0.03 |
| 4 | 5 | 8 | 414 | 0.20 ± 0.25 | 0.04 |
| 5 | 9 | 16 | 430 | 0.05 ± 0.29 | 0.05 |
| 6 | 17 | 32 | 272 | −0.00 ± 0.34 | 0.07 |
| 7 | 33 | 64 | 210 | 0.16 ± 0.40 | 0.08 |
| 8 | 65 | 128 | 183 | 0.00 ± 0.44 | 0.09 |
| 9 | 129 | 256 | 143 | −0.01 ± 0.46 | 0.11 |
| 10 | 257 | 512 | 135 | 0.48 ± 0.65 | 0.12 |

![F: V after correction](figures/F/V-after-correction.png)

![F: answer share after correction](figures/F/answer-share-after-correction.png)

![F: P after correction](figures/F/P-after-correction.png)

![F: M after correction](figures/F/M-after-correction.png)

![F: spread V](figures/F/spread-V.png)

![F: spread P](figures/F/spread-P.png)

![F: spread M](figures/F/spread-M.png)
