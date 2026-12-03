# Passport of `gemini-3.1-flash-lite`

## How this passport was made

| Condition | Value |
|---|---|
| Model | `gemini-3.1-flash-lite`, provider gemini |
| Points purchased | from 2026-10-28 to 2026-11-12 |
| Passport built | 2026-12-03 by IEC 0.2.6 |
| Points | 6,002: 5,336 answered, 65 with an empty answer, 601 with a failed call |
| Tokens | 57,956,192 of the prompts, 104,592,510 of the answers; 65 points have no counter |
| Cost | the tariff is not recorded |
| Trials | 49,493,180 of synchronization, 4,320,726 of replacements, 25,717,845 of background |
| Generation | temperature 0, top-p 1, seed 20260907, at most 65,536 tokens of an answer |
| Context window | 1,048,576 tokens |
| Tokenizer | google/gemma-4-31B-it |
| Protocol | 0.2 |
| Vocabulary | `v1_gemma4`, sha256:9366b26b60a07149… |
| Measurement | `pilot_gemini3_1_flash_lite_v57` |
| License | the passport and the data: CC BY 4.0; the code: MIT |

The method is described in `docs/05-passport-model.md` of the repository.

## The main capacities

The instruction capacity is how many rules the model holds: at this number of rules the quality falls to one half. The fatigue capacity is how many words of the answer it holds: at this word the quality falls to one half.

|  | Instruction capacity, rules | Fatigue capacity, words |
|---|---|---|
| Synchronization: a word stands on its place | not determined | (1.2 ± 2.4)·10⁶ \* |
| Replacements: a rule word is replaced correctly | 20.1 ± 3.9 | 4,776 ± 416 |
| Background: no false replacements | 26,685 ± 35,575 \* | (6.2 ± 152.8)·10¹⁹ \* |

\* The number continues its law beyond the measured loads. An error larger than the number means that the capacity is known only roughly; its 95% interval stands in the section of the quantity.

## The standard stress test

The point of 50%: the task at which the combined error of the last word reaches one half for the median request.

| Quantity | Value |
|---|---|
| Text length, words | 3097 ± 149 |
| Number of rules | 61.9 ± 3.0 |
| Combined error of the last word, % | 50 |
| Combined error over the text for the median request, % | 11.7 ± 0.6 |

The errors at the point and the influence of the loads, by the kinds of errors. The errors of the background stand over the 100 errors; the influence is per 100 errors of the kind at the last word.

|  | Synchronization | Replacements | Background |
|---|---|---|---|
| Share of 100 errors at the point | 82.1 ± 5.1 | 17.9 ± 5.1 | 0.3 ± 0.1 |
| Errors over the text, % | 8.3 ± 0.7 | 4.3 ± 1.1 | 0.5 ± 0.1 |
| Influence of length | 33.3 ± 8.3 | 106.1 ± 4.2 | −14.4 ± 27.4 |
| Influence of density | 72.5 ± 12.4 | −79.6 ± 22.3 | 16.4 ± 4.2 |
| Influence of the number of rules | −5.8 ± 10.7 | 73.5 ± 19.6 | 98.0 ± 24.9 |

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
| Variance of the request shift, common to all requests | 34.98 ± 3.03 |
| Requests | 5,272 |
| Trials | 49,493,180 |
| Failures | 19,475,791 |
| Parameters | 146 |
| Removed bins | V1·S1, V1·S2, V2·S1, V2·S2, V2·S3, V3·S1, V3·S2, V3·S3, V3·S4, V4·S1, V4·S2, V4·S4, V4·S5, V5·S1, V5·S2, V5·S4, V6·S1, V6·S2, V6·S3, V6·S4, V7·S1, V7·S2, V7·S3 |

### The laws of the length grid

**The law of the length slices.** A slanted hyperbola, chosen by the smallest QAIC among 3 forms; $\chi^2 = 55.0$ over 66 cells.

$$\eta_v(\ell) = \mu + \frac{\kappa}{2}\left[(\ell - x_*) + \sqrt{(\ell - x_*)^2 + \omega^2}\,\right]$$

- $\eta_v(\ell)$ — the logit of a success of a word on its place in the slice of a text length;
- $\ell = \log_2 s$ — the binary logarithm of the word number $s$ in the answer;
- $\mu$ — the own level of the slice, the plateau of its curve at $s \to 0$, in the table of the slices.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $\kappa$ | the slope of the falling asymptote | −3.64 ± 0.30 |
| $x_*$ | the abscissa of the corner | 8.48 ± 0.18 |
| $\omega$ | the width of the corner | 0.33 ± 0.53 |

**The law of the plateau.** A line, chosen by the smallest QAIC among 3 forms; $\chi^2 = 1.2$ over 8 slices.

$$\mu(u) = a + b\,u$$

- $\mu(u)$ — the plateau of the length slices;
- $u = \log_2(v/20)$ — the binary logarithm of the text length $v$ counted from 20 words.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $a$ | the value of the law at the zero of the abscissa | 31.31 ± 3.68 |
| $b$ | the slope | −1.35 ± 0.28 |

### The laws of the grid of the number of rules and the density

**The law of the slices of the number of rules.** A two-asymptote hyperbola with a falling line shared by the slices, chosen by the smallest QAIC among 2 forms; $\chi^2 = 39.4$ over 72 cells.

$$\eta_m(x) = \frac{1}{2}\left[(\kappa\,x + \lambda) + \mu - \sqrt{(\kappa\,x + \lambda - \mu)^2 + \kappa^2\omega^2}\,\right]$$

- $\eta_m(x)$ — the logit of the contribution of the number of rules and the density, relative to the reference cell;
- $x = \log_2(p/2^{-10})$ — the binary logarithm of the density $p = m/D$ counted from $2^{-10}$;
- $\mu$ — the own plateau of the slice of the number of rules, the level at the vanishing density, in the table of the slices.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $\kappa$ | the slope of the falling asymptote | −2.83 ± 0.58 |
| $\lambda$ | the intercept of the falling asymptote at the zero of the abscissa | 19.47 ± 12.84 |
| $\omega$ | the width of the corner | 9.32 ± 7.96 |

**The law of the number of rules.** A line, chosen by the smallest QAIC among 3 forms; $\chi^2 = 4.1$ over 9 slices.

$$M(x) = a + b\,x$$

- $M(x)$ — the plateau of the slices of the number of rules;
- $x = \log_2 m$ — the binary logarithm of the number of rules $m$.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $a$ | the value of the law at the zero of the abscissa | 32.73 ± 14.49 |
| $b$ | the slope | 0.62 ± 1.13 |

### The level

$$\alpha = \delta_{VS} + \delta_M$$

- $\alpha$ — the level of the quantity, the logit at the zero point of the loads;
- $\delta_{VS}$ — the shift of the length grid: the law of the plateaus at the zero of its axis;
- $\delta_M$ — the shift of the grid of the number of rules and the density: the law of the plateaus of the slices at one rule.

| Term | Value ± half-width |
|---|---|
| $\alpha$ | 64.03 ± 13.86 |
| $\delta_{VS}$ | 31.31 ± 3.68 |
| $\delta_M$ | 32.73 ± 14.49 |

### The capacities

| Capacity | q | By the law | By the bins |
|---|---|---|---|
| instruction capacity, rules | 0.5 | none: the law gives no root | at least 512, reserve left 55.05 |
| fatigue capacity, words | 0.5 | 1.2·10⁶ (1.6·10⁵–9.1·10⁶), continuation of the law | - |

The instruction capacity is the number of rules at which the law of the number of rules, the law of the plateaus of the slices of the grid of the number of rules and the density, brings the logit to zero, and next to it the walk along those plateaus; by the law it is none when that law does not fall over its slices within its 95% interval, and more than 10¹² when its root lies past 2⁴⁰ rules. The fatigue capacity is the word at which the full law of the length grid at one rule and the vanishing density reaches zero, on a text of the same length: by the curve of the law, as for $H$.

### The bins after the correction

#### The cells of the length grid

| Cell | Text from | Text to | Word from | Word to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|---|---|
| V1·S1 | 1 | 20 | 1 | 10 | 9 | excluded | — |
| V1·S2 | 1 | 20 | 11 | 20 | 9 | excluded | — |
| V2·S1 | 21 | 40 | 1 | 10 | 19 | excluded | — |
| V2·S2 | 21 | 40 | 11 | 20 | 19 | excluded | — |
| V2·S3 | 21 | 40 | 21 | 40 | 19 | excluded | — |
| V3·S1 | 41 | 80 | 1 | 10 | 36 | excluded | — |
| V3·S2 | 41 | 80 | 11 | 20 | 36 | excluded | — |
| V3·S3 | 41 | 80 | 21 | 40 | 36 | excluded | — |
| V3·S4 | 41 | 80 | 41 | 80 | 36 | excluded | — |
| V4·S1 | 81 | 160 | 1 | 10 | 64 | excluded | — |
| V4·S2 | 81 | 160 | 11 | 20 | 64 | excluded | — |
| V4·S3 | 81 | 160 | 21 | 40 | 64 | −3.53 ± 4.45 | −4.02 |
| V4·S4 | 81 | 160 | 41 | 80 | 64 | excluded | — |
| V4·S5 | 81 | 160 | 81 | 160 | 64 | excluded | — |
| V5·S1 | 161 | 320 | 1 | 10 | 111 | excluded | — |
| V5·S2 | 161 | 320 | 11 | 20 | 111 | excluded | — |
| V5·S3 | 161 | 320 | 21 | 40 | 111 | −7.51 ± 1.82 | −5.30 |
| V5·S4 | 161 | 320 | 41 | 80 | 111 | excluded | — |
| V5·S5 | 161 | 320 | 81 | 160 | 111 | −5.40 ± 2.23 | −5.34 |
| V5·S6 | 161 | 320 | 161 | 320 | 111 | −4.24 ± 2.17 | −5.50 |
| V6·S1 | 321 | 640 | 1 | 10 | 176 | excluded | — |
| V6·S2 | 321 | 640 | 11 | 20 | 176 | excluded | — |
| V6·S3 | 321 | 640 | 21 | 40 | 176 | excluded | — |
| V6·S4 | 321 | 640 | 41 | 80 | 176 | excluded | — |
| V6·S5 | 321 | 640 | 81 | 160 | 176 | −4.13 ± 2.36 | −6.71 |
| V6·S6 | 321 | 640 | 161 | 320 | 176 | −5.97 ± 2.09 | −6.80 |
| V6·S7 | 321 | 640 | 321 | 640 | 176 | −9.51 ± 1.87 | −8.31 |
| V7·S1 | 641 | 1,280 | 1 | 10 | 345 | excluded | — |
| V7·S2 | 641 | 1,280 | 11 | 20 | 345 | excluded | — |
| V7·S3 | 641 | 1,280 | 21 | 40 | 345 | excluded | — |
| V7·S4 | 641 | 1,280 | 41 | 80 | 345 | −6.87 ± 3.31 | −7.99 |
| V7·S5 | 641 | 1,280 | 81 | 160 | 345 | −5.15 ± 2.60 | −8.01 |
| V7·S6 | 641 | 1,280 | 161 | 320 | 345 | −8.41 ± 2.30 | −8.11 |
| V7·S7 | 641 | 1,280 | 321 | 640 | 345 | −11.68 ± 2.30 | −9.63 |
| V7·S8 | 641 | 1,280 | 641 | 1,280 | 345 | −13.57 ± 2.23 | −13.10 |
| V8·S1 | 1,281 | 2,560 | 1 | 10 | 848 | −11.55 ± 2.79 | −9.17 |
| V8·S2 | 1,281 | 2,560 | 11 | 20 | 848 | −8.37 ± 2.83 | −9.17 |
| V8·S3 | 1,281 | 2,560 | 21 | 40 | 848 | −7.72 ± 3.06 | −9.18 |
| V8·S4 | 1,281 | 2,560 | 41 | 80 | 848 | −8.51 ± 2.64 | −9.19 |
| V8·S5 | 1,281 | 2,560 | 81 | 160 | 848 | −8.34 ± 2.67 | −9.21 |
| V8·S6 | 1,281 | 2,560 | 161 | 320 | 848 | −11.06 ± 2.35 | −9.31 |
| V8·S7 | 1,281 | 2,560 | 321 | 640 | 848 | −12.60 ± 2.31 | −10.83 |
| V8·S8 | 1,281 | 2,560 | 641 | 1,280 | 848 | −15.41 ± 2.28 | −14.32 |
| V8·S9 | 1,281 | 2,560 | 1,281 | 2,560 | 848 | −17.43 ± 2.28 | −17.90 |
| V9·S1 | 2,561 | 5,120 | 1 | 10 | 1,110 | −15.14 ± 2.56 | −10.48 |
| V9·S2 | 2,561 | 5,120 | 11 | 20 | 1,110 | −13.04 ± 2.84 | −10.48 |
| V9·S3 | 2,561 | 5,120 | 21 | 40 | 1,110 | −11.39 ± 3.26 | −10.49 |
| V9·S4 | 2,561 | 5,120 | 41 | 80 | 1,110 | −10.31 ± 3.16 | −10.50 |
| V9·S5 | 2,561 | 5,120 | 81 | 160 | 1,110 | −9.56 ± 2.80 | −10.52 |
| V9·S6 | 2,561 | 5,120 | 161 | 320 | 1,110 | −10.74 ± 2.57 | −10.62 |
| V9·S7 | 2,561 | 5,120 | 321 | 640 | 1,110 | −12.24 ± 2.51 | −12.14 |
| V9·S8 | 2,561 | 5,120 | 641 | 1,280 | 1,110 | −15.45 ± 2.42 | −15.63 |
| V9·S9 | 2,561 | 5,120 | 1,281 | 2,560 | 1,110 | −18.74 ± 2.37 | −19.24 |
| V9·S10 | 2,561 | 5,120 | 2,561 | 5,120 | 1,110 | −20.79 ± 2.37 | −22.85 |
| V10·S1 | 5,121 | 10,240 | 1 | 10 | 1,115 | −14.55 ± 2.95 | −11.75 |
| V10·S2 | 5,121 | 10,240 | 11 | 20 | 1,115 | −12.68 ± 3.31 | −11.75 |
| V10·S3 | 5,121 | 10,240 | 21 | 40 | 1,115 | −11.64 ± 3.58 | −11.76 |
| V10·S4 | 5,121 | 10,240 | 41 | 80 | 1,115 | −10.99 ± 3.25 | −11.77 |
| V10·S5 | 5,121 | 10,240 | 81 | 160 | 1,115 | −10.47 ± 2.76 | −11.79 |
| V10·S6 | 5,121 | 10,240 | 161 | 320 | 1,115 | −11.42 ± 2.64 | −11.89 |
| V10·S7 | 5,121 | 10,240 | 321 | 640 | 1,115 | −13.63 ± 2.55 | −13.41 |
| V10·S8 | 5,121 | 10,240 | 641 | 1,280 | 1,115 | −17.03 ± 2.49 | −16.90 |
| V10·S9 | 5,121 | 10,240 | 1,281 | 2,560 | 1,115 | −20.14 ± 2.45 | −20.51 |
| V10·S10 | 5,121 | 10,240 | 2,561 | 5,120 | 1,115 | −22.78 ± 2.42 | −24.14 |
| V10·S11 | 5,121 | 10,240 | 5,121 | 10,240 | 1,115 | −24.14 ± 2.43 | −27.76 |
| V11·S1 | 10,241 | 20,480 | 1 | 10 | 890 | −16.51 ± 3.34 | −13.04 |
| V11·S2 | 10,241 | 20,480 | 11 | 20 | 890 | −14.23 ± 3.33 | −13.05 |
| V11·S3 | 10,241 | 20,480 | 21 | 40 | 890 | −13.42 ± 3.42 | −13.06 |
| V11·S4 | 10,241 | 20,480 | 41 | 80 | 890 | −11.12 ± 3.28 | −13.07 |
| V11·S5 | 10,241 | 20,480 | 81 | 160 | 890 | −8.41 ± 3.08 | −13.09 |
| V11·S6 | 10,241 | 20,480 | 161 | 320 | 890 | −11.65 ± 2.98 | −13.18 |
| V11·S7 | 10,241 | 20,480 | 321 | 640 | 890 | −13.10 ± 2.92 | −14.70 |
| V11·S8 | 10,241 | 20,480 | 641 | 1,280 | 890 | −16.17 ± 2.82 | −18.19 |
| V11·S9 | 10,241 | 20,480 | 1,281 | 2,560 | 890 | −20.23 ± 2.70 | −21.80 |
| V11·S10 | 10,241 | 20,480 | 2,561 | 5,120 | 890 | −24.30 ± 2.53 | −25.43 |
| V11·S11 | 10,241 | 20,480 | 5,121 | 10,240 | 890 | −27.89 ± 2.50 | −29.07 |
| V11·S12 | 10,241 | 20,480 | 10,241 | 20,480 | 890 | −30.05 ± 2.53 | −32.67 |
| V12·S1 | 20,481 | 40,960 | 1 | 10 | 613 | −16.48 ± 3.45 | −14.34 |
| V12·S2 | 20,481 | 40,960 | 11 | 20 | 613 | −15.92 ± 3.56 | −14.34 |
| V12·S3 | 20,481 | 40,960 | 21 | 40 | 613 | −14.79 ± 4.06 | −14.35 |
| V12·S4 | 20,481 | 40,960 | 41 | 80 | 613 | −12.45 ± 3.29 | −14.36 |
| V12·S5 | 20,481 | 40,960 | 81 | 160 | 613 | −13.36 ± 3.31 | −14.38 |
| V12·S6 | 20,481 | 40,960 | 161 | 320 | 613 | −14.17 ± 3.24 | −14.48 |
| V12·S7 | 20,481 | 40,960 | 321 | 640 | 613 | −17.35 ± 3.49 | −15.99 |
| V12·S8 | 20,481 | 40,960 | 641 | 1,280 | 613 | −19.57 ± 3.01 | −19.49 |
| V12·S9 | 20,481 | 40,960 | 1,281 | 2,560 | 613 | −22.55 ± 2.78 | −23.10 |
| V12·S10 | 20,481 | 40,960 | 2,561 | 5,120 | 613 | −27.70 ± 2.73 | −26.72 |
| V12·S11 | 20,481 | 40,960 | 5,121 | 10,240 | 613 | −33.52 ± 2.69 | −30.36 |
| V12·S12 | 20,481 | 40,960 | 10,241 | 20,480 | 613 | −38.26 ± 2.77 | −33.99 |
| V12·S13 | 20,481 | 40,960 | 20,481 | 40,960 | 613 | −40.55 ± 2.84 | −37.56 |

#### The plateaus of the length slices

| Slice | Text, words from | Text, words to | Cells | Level ± half-width | Law | Note |
|---|---|---|---|---|---|---|
| 1 | 81 | 160 | 1 | — | — | not determined: fewer than two cells |
| 2 | 161 | 320 | 3 | −5.68 ± 1.44 | −5.30 |  |
| 3 | 321 | 640 | 3 | −6.14 ± 1.75 | −6.67 |  |
| 4 | 641 | 1,280 | 5 | −7.96 ± 2.17 | −7.97 |  |
| 5 | 1,281 | 2,560 | 9 | −9.59 ± 2.32 | −9.17 |  |
| 6 | 2,561 | 5,120 | 10 | −10.87 ± 2.48 | −10.48 |  |
| 7 | 5,121 | 10,240 | 11 | −11.30 ± 2.61 | −11.76 |  |
| 8 | 10,241 | 20,480 | 12 | −11.83 ± 2.81 | −13.05 |  |
| 9 | 20,481 | 40,960 | 13 | −15.42 ± 3.03 | −14.34 |  |

#### The cells of the grid of the number of rules and the density

| Cell | Rules from | Rules to | Density from | Density to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|---|---|
| M1·P1 | 1 | 1 | 0.000488 | 0.000977 | 106 | −23.16 ± 13.23 | −20.10 |
| M1·P2 | 1 | 1 | 0.000977 | 0.00195 | 66 | −24.98 ± 13.97 | −22.33 |
| M1·P3 | 1 | 1 | 0.00195 | 0.00391 | 52 | −26.35 ± 14.27 | −24.40 |
| M1·P4 | 1 | 1 | 0.00391 | 0.00781 | 69 | −29.72 ± 14.41 | −26.49 |
| M1·P5 | 1 | 1 | 0.00781 | 0.0156 | 66 | −29.45 ± 14.52 | −28.69 |
| M1·P6 | 1 | 1 | 0.0156 | 0.0312 | 40 | −34.55 ± 14.64 | −31.17 |
| M1·P7 | 1 | 1 | 0.0312 | 0.0625 | 49 | −33.93 ± 14.46 | −33.49 |
| M1·P8 | 1 | 1 | 0.0625 | 0.125 | 41 | −38.13 ± 15.01 | −36.01 |
| M1·P9 | 1 | 1 | 0.125 | 0.25 | 46 | −40.50 ± 15.18 | −38.46 |
| M1·P10 | 1 | 1 | 0.25 | 0.5 | 29 | −32.73 ± 14.49, reference | −41.17 |
| M2·P2 | 2 | 2 | 0.000977 | 0.00195 | 67 | −21.68 ± 14.06 | −22.17 |
| M2·P3 | 2 | 2 | 0.00195 | 0.00391 | 74 | −24.11 ± 14.16 | −24.27 |
| M2·P4 | 2 | 2 | 0.00391 | 0.00781 | 70 | −27.30 ± 14.25 | −26.37 |
| M2·P5 | 2 | 2 | 0.00781 | 0.0156 | 63 | −28.72 ± 14.26 | −28.59 |
| M2·P6 | 2 | 2 | 0.0156 | 0.0312 | 51 | −31.65 ± 14.31 | −31.08 |
| M2·P7 | 2 | 2 | 0.0312 | 0.0625 | 37 | −31.49 ± 14.38 | −33.40 |
| M2·P8 | 2 | 2 | 0.0625 | 0.125 | 83 | −38.10 ± 14.32 | −35.94 |
| M2·P9 | 2 | 2 | 0.125 | 0.25 | 96 | −39.65 ± 14.53 | −38.40 |
| M2·P10 | 2 | 2 | 0.25 | 0.5 | 179 | −38.40 ± 14.24 | −41.11 |
| M2·P11 | 2 | 2 | 0.5 | 1 | 185 | −43.07 ± 14.29 | −43.62 |
| M3·P2 | 3 | 4 | 0.000977 | 0.00195 | 52 | −21.98 ± 14.11 | −22.04 |
| M3·P3 | 3 | 4 | 0.00195 | 0.00391 | 48 | −24.90 ± 14.20 | −24.15 |
| M3·P4 | 3 | 4 | 0.00391 | 0.00781 | 94 | −25.72 ± 14.24 | −26.28 |
| M3·P5 | 3 | 4 | 0.00781 | 0.0156 | 71 | −28.66 ± 14.39 | −28.50 |
| M3·P6 | 3 | 4 | 0.0156 | 0.0312 | 78 | −31.48 ± 14.26 | −31.00 |
| M3·P7 | 3 | 4 | 0.0312 | 0.0625 | 38 | −34.22 ± 14.28 | −33.34 |
| M3·P8 | 3 | 4 | 0.0625 | 0.125 | 65 | −36.09 ± 14.29 | −35.88 |
| M3·P9 | 3 | 4 | 0.125 | 0.25 | 30 | −36.54 ± 14.27 | −38.35 |
| M3·P10 | 3 | 4 | 0.25 | 0.5 | 31 | −38.50 ± 14.24 | −41.06 |
| M3·P11 | 3 | 4 | 0.5 | 1 | 69 | −41.85 ± 14.15 | −43.58 |
| M3·P12 | 3 | 4 | 1 | 1 | 93 | −46.28 ± 14.10 | −45.27 |
| M4·P3 | 5 | 8 | 0.00195 | 0.00391 | 53 | −23.01 ± 14.73 | −24.03 |
| M4·P4 | 5 | 8 | 0.00391 | 0.00781 | 45 | −22.75 ± 14.67 | −26.17 |
| M4·P5 | 5 | 8 | 0.00781 | 0.0156 | 78 | −26.16 ± 14.36 | −28.40 |
| M4·P6 | 5 | 8 | 0.0156 | 0.0312 | 59 | −29.51 ± 14.27 | −30.92 |
| M4·P7 | 5 | 8 | 0.0312 | 0.0625 | 75 | −32.41 ± 14.23 | −33.26 |
| M4·P8 | 5 | 8 | 0.0625 | 0.125 | 50 | −35.87 ± 14.22 | −35.81 |
| M4·P9 | 5 | 8 | 0.125 | 0.25 | 41 | −36.52 ± 14.20 | −38.29 |
| M4·P10 | 5 | 8 | 0.25 | 0.5 | 39 | −38.26 ± 14.19 | −41.01 |
| M4·P11 | 5 | 8 | 0.5 | 1 | 52 | −43.56 ± 14.18 | −43.53 |
| M4·P12 | 5 | 8 | 1 | 1 | 35 | −47.11 ± 13.99 | −45.22 |
| M5·P4 | 9 | 16 | 0.00391 | 0.00781 | 32 | −23.05 ± 14.49 | −26.06 |
| M5·P5 | 9 | 16 | 0.00781 | 0.0156 | 37 | −28.03 ± 14.44 | −28.31 |
| M5·P6 | 9 | 16 | 0.0156 | 0.0312 | 44 | −29.42 ± 14.31 | −30.83 |
| M5·P7 | 9 | 16 | 0.0312 | 0.0625 | 73 | −31.60 ± 14.34 | −33.19 |
| M5·P8 | 9 | 16 | 0.0625 | 0.125 | 73 | −33.90 ± 14.24 | −35.75 |
| M5·P9 | 9 | 16 | 0.125 | 0.25 | 44 | −38.46 ± 14.24 | −38.23 |
| M5·P10 | 9 | 16 | 0.25 | 0.5 | 31 | −40.14 ± 14.25 | −40.96 |
| M5·P11 | 9 | 16 | 0.5 | 1 | 68 | −42.42 ± 14.17 | −43.48 |
| M5·P12 | 9 | 16 | 1 | 1 | 51 | −48.04 ± 13.99 | −45.18 |
| M6·P5 | 17 | 32 | 0.00781 | 0.0156 | 21 | −24.67 ± 14.46 | −28.21 |
| M6·P6 | 17 | 32 | 0.0156 | 0.0312 | 26 | −29.02 ± 14.48 | −30.75 |
| M6·P7 | 17 | 32 | 0.0312 | 0.0625 | 37 | −33.87 ± 14.37 | −33.11 |
| M6·P8 | 17 | 32 | 0.0625 | 0.125 | 51 | −35.22 ± 14.28 | −35.68 |
| M6·P9 | 17 | 32 | 0.125 | 0.25 | 60 | −38.18 ± 14.25 | −38.17 |
| M6·P10 | 17 | 32 | 0.25 | 0.5 | 78 | −39.34 ± 14.25 | −40.91 |
| M6·P11 | 17 | 32 | 0.5 | 1 | 133 | −40.17 ± 14.27 | −43.44 |
| M6·P12 | 17 | 32 | 1 | 1 | 39 | −46.56 ± 14.05 | −45.13 |
| M7·P6 | 33 | 64 | 0.0156 | 0.0312 | 41 | −26.36 ± 14.48 | −30.68 |
| M7·P7 | 33 | 64 | 0.0312 | 0.0625 | 34 | −30.76 ± 14.38 | −33.05 |
| M7·P8 | 33 | 64 | 0.0625 | 0.125 | 59 | −33.75 ± 14.35 | −35.62 |
| M7·P9 | 33 | 64 | 0.125 | 0.25 | 60 | −38.03 ± 14.28 | −38.12 |
| M7·P10 | 33 | 64 | 0.25 | 0.5 | 74 | −39.39 ± 14.27 | −40.86 |
| M7·P11 | 33 | 64 | 0.5 | 1 | 129 | −41.60 ± 14.26 | −43.40 |
| M7·P12 | 33 | 64 | 1 | 1 | 206 | −42.62 ± 14.19 | −45.09 |
| M8·P7 | 65 | 128 | 0.0312 | 0.0625 | 76 | −31.25 ± 14.35 | −32.98 |
| M8·P8 | 65 | 128 | 0.0625 | 0.125 | 57 | −35.87 ± 14.42 | −35.56 |
| M8·P9 | 65 | 128 | 0.125 | 0.25 | 75 | −38.64 ± 14.27 | −38.07 |
| M8·P10 | 65 | 128 | 0.25 | 0.5 | 42 | −41.20 ± 14.26 | −40.81 |
| M8·P11 | 65 | 128 | 0.5 | 1 | 47 | −42.18 ± 14.22 | −43.35 |
| M8·P12 | 65 | 128 | 1 | 1 | 93 | −42.91 ± 14.20 | −45.05 |
| M9·P8 | 129 | 256 | 0.0625 | 0.125 | 81 | −36.63 ± 14.45 | −35.50 |
| M9·P9 | 129 | 256 | 0.125 | 0.25 | 96 | −39.37 ± 14.44 | −38.01 |
| M9·P10 | 129 | 256 | 0.25 | 0.5 | 37 | −41.20 ± 14.38 | −40.76 |
| M9·P11 | 129 | 256 | 0.5 | 1 | 86 | −42.31 ± 14.27 | −43.31 |
| M9·P12 | 129 | 256 | 1 | 1 | 157 | −44.15 ± 14.26 | −45.01 |
| M10·P9 | 257 | 512 | 0.125 | 0.25 | 51 | −39.88 ± 14.52 | −37.96 |
| M10·P10 | 257 | 512 | 0.25 | 0.5 | 77 | −40.36 ± 14.39 | −40.72 |
| M10·P11 | 257 | 512 | 0.5 | 1 | 82 | −44.32 ± 14.31 | −43.27 |
| M10·P12 | 257 | 512 | 1 | 1 | 113 | −46.12 ± 14.29 | −44.97 |

#### The plateaus of the slices of the number of rules

| Slice | Rules from | Rules to | Cells | Level ± half-width | Law | Note |
|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 9 | −8.98 ± 10.86 | 0.00 |  |
| 2 | 2 | 2 | 10 | 0.92 ± 3.71 | 0.62 |  |
| 3 | 3 | 4 | 11 | 2.11 ± 3.23 | 1.13 |  |
| 4 | 5 | 8 | 10 | 14.33 ± 28.32 | 1.73 |  |
| 5 | 9 | 16 | 9 | 11.77 ± 21.63 | 2.33 |  |
| 6 | 17 | 32 | 8 | 16.94 ± 35.41 | 2.96 |  |
| 7 | 33 | 64 | 7 | — | — | not determined: all cells on the slope: the level of the slice is not seen |
| 8 | 65 | 128 | 6 | 12.28 ± 23.18 | 4.13 |  |
| 9 | 129 | 256 | 5 | 2.30 ± 9.33 | 4.76 |  |
| 10 | 257 | 512 | 4 | −4.69 ± 14.34 | 5.36 |  |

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
| Variance of the request shift, mean over the requests | 5.99 ± 1.00 |
| Requests | 5,176 |
| Trials | 4,320,726 |
| Failures | 1,901,662 |
| Parameters | 97 |
| Removed bins | V1·S1, V1·S2, V2·S1, V2·S2, V2·S3, V3·S1, V3·S2, V3·S3, V3·S4, V4·S1, V4·S2, V4·S3, V4·S4, V4·S5, V5·S1, V5·S2, V5·S3, V5·S4, V5·S6, V6·S2, V6·S3, V6·S4 |

### The variance of the request shift

The variance of the shift depends on the load:

$$\ln\sigma_j = z_j\cdot\gamma$$

- $\sigma_j$ — the standard deviation of the shift of the request $j$;
- $z_j$ — the row of the groups of the load of the request: its text length, density and number of rules;
- $\gamma$ — the parameters of the groups.

It has 26 parameters more than one variance, and $2\,\Delta\ln L$ = 1223.3. The variance of the table above is the mean over the requests. A group is taken with the other two axes averaged over the requests.

| Axis | Group | From | To | Share of the requests | $\sigma^2$ |
|---|---|---|---|---|---|
| text length, words | 1 | 161 | 640 | 0.06 | 2.58 ± 1.18 |
| text length, words | 2 | 641 | 1,280 | 0.07 | 2.43 ± 0.90 |
| text length, words | 3 | 1,281 | 2,560 | 0.16 | 2.19 ± 0.50 |
| text length, words | 4 | 2,561 | 5,120 | 0.21 | 2.67 ± 0.42 |
| text length, words | 5 | 5,121 | 10,240 | 0.21 | 3.68 ± 0.53 |
| text length, words | 6 | 10,241 | 20,480 | 0.17 | 4.87 ± 1.04 |
| text length, words | 7 | 20,481 | 40,960 | 0.12 | 3.83 ± 0.68 |
| density | 1 | 0.000488 | 0.000977 | 0.02 | 0.25 ± 0.12 |
| density | 2 | 0.000977 | 0.00195 | 0.04 | 0.61 ± 0.25 |
| density | 3 | 0.00195 | 0.00391 | 0.04 | 0.76 ± 0.28 |
| density | 4 | 0.00391 | 0.00781 | 0.06 | 0.75 ± 0.21 |
| density | 5 | 0.00781 | 0.0156 | 0.06 | 0.86 ± 0.24 |
| density | 6 | 0.0156 | 0.0312 | 0.07 | 1.31 ± 0.38 |
| density | 7 | 0.0312 | 0.0625 | 0.08 | 1.45 ± 0.61 |
| density | 8 | 0.0625 | 0.125 | 0.10 | 1.63 ± 0.49 |
| density | 9 | 0.125 | 0.25 | 0.11 | 3.16 ± 0.90 |
| density | 10 | 0.25 | 0.5 | 0.11 | 6.30 ± 1.57 |
| density | 11 | 0.5 | 1 | 0.16 | 12.67 ± 2.12 |
| density | 12 | 1 | 1 | 0.15 | 16.19 ± 2.64 |
| number of rules | 1 | 1 | 1 | 0.10 | 29.84 ± 9.38 |
| number of rules | 2 | 2 | 2 | 0.17 | 9.38 ± 2.18 |
| number of rules | 3 | 3 | 4 | 0.12 | 6.17 ± 1.33 |
| number of rules | 4 | 5 | 8 | 0.10 | 4.43 ± 0.93 |
| number of rules | 5 | 9 | 16 | 0.09 | 3.45 ± 0.76 |
| number of rules | 6 | 17 | 32 | 0.09 | 2.36 ± 0.53 |
| number of rules | 7 | 33 | 64 | 0.12 | 1.59 ± 0.35 |
| number of rules | 8 | 65 | 128 | 0.07 | 0.73 ± 0.30 |
| number of rules | 9 | 129 | 256 | 0.09 | 0.30 ± 0.12 |
| number of rules | 10 | 257 | 512 | 0.06 | 0.44 ± 0.18 |

The approximations through the groups, by the residuals in $\ln\sigma^2$, serve the eye.

| Axis | Approximation | Parameters | $\chi^2$ |
|---|---|---|---|
| text length, words | $a + b\,\log_2 v$ | $a$ = −1.64, $b$ = 0.39 | 15.0 over 7 groups |
| density | $a + b\,\log_2 p$ | $a$ = 6.56, $b$ = 0.60 | 418.4 over 12 groups |
| number of rules | $c + \frac{A}{1 + m/m_0}$ | $c$ = 0.29, $A$ = 20.37, $m_0$ = 2.36 | 53.6 over 10 groups |

### The laws

**The law of the length slices.** A two-asymptote hyperbola, chosen by the smallest QAIC among 3 forms; $\chi^2 = 74.2$ over 67 cells.

$$\eta_v(\ell) = \frac{1}{2}\left[(\kappa\,\ell + \lambda) + \mu - \sqrt{(\kappa\,\ell + \lambda - \mu)^2 + \kappa^2\omega^2}\,\right]$$

- $\eta_v(\ell)$ — the logit of a success of a rule word on its place in the slice of a text length;
- $\ell = \log_2 s$ — the binary logarithm of the word number $s$ in the answer;
- $\mu$ — the own level of the slice, the plateau of its curve at $s \to 0$, in the table of the slices.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $\kappa$ | the slope of the falling asymptote | −1.98 ± 0.08 |
| $\lambda$ | the intercept of the falling asymptote at the zero of the abscissa | 33.04 ± 1.08 |
| $\omega$ | the width of the corner | 0.12 ± 0.32 |

**The law of the levels of the slices.** A line, chosen by the smallest QAIC among 3 forms; $\chi^2 = 6.0$ over 7 slices.

$$\mu(u) = a + b\,u$$

- $\mu(u)$ — the level of the slices;
- $u = \log_2(v/20)$ — the binary logarithm of the text length $v$ counted from 20 words.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $a$ | the value of the law at the zero of the abscissa | 18.55 ± 2.11 |
| $b$ | the slope | −0.11 ± 0.26 |

**The law of the density.** A two-slope hyperbola, chosen by the smallest QAIC among 4 forms; $\chi^2 = 4.8$ over 11 bins.

$$P(x) = \mu + \beta\,(x - x_*) + \frac{\kappa}{2}\left[(x - x_*) + \sqrt{(x - x_*)^2 + \omega^2}\,\right]$$

- $P(x)$ — the contribution of the density to the logit of a success;
- $x = \log_2(p/2^{-10})$ — the binary logarithm of the density $p = m/D$ counted from $2^{-10}$.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $\mu$ | the level at the crossing of the asymptotes | 5.14 ± 1.06 |
| $\kappa$ | the change of the slope at the corner | −7.74 ± 1.20 |
| $x_*$ | the abscissa of the corner | 10.00 ± 0.00 |
| $\omega$ | the width of the corner | 1.88 ± 0.47 |
| $\beta$ | the slope of the left asymptote | 1.12 ± 0.10 |

On the bound of its range: $x_*$.

**The law of the number of rules.** A line, chosen by the smallest QAIC among 3 forms; $\chi^2 = 7.6$ over 9 bins.

$$M(x) = a + b\,x$$

- $M(x)$ — the contribution of the number of rules to the logit of a success;
- $x = \log_2 m$ — the binary logarithm of the number of rules $m$.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $a$ | the value of the law at the zero of the abscissa | −1.90 ± 0.51 |
| $b$ | the slope | −0.88 ± 0.05 |

**The law of the rule number.** A binary exponential, chosen by the smallest QAIC among 3 forms; $\chi^2 = 6.0$ over 9 bins.

$$R(x) = \mu - A\cdot 2^{\gamma x}$$

- $R(x)$ — the contribution of the rule number to the logit of a success;
- $x = \log_2 r$ — the binary logarithm of the number $r$ of the rule in the list.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $\mu$ | the level | −0.11 ± 0.15 |
| $A$ | the amplitude of the change | 0.15 ± 0.04 |
| $\gamma$ | the exponent of the change per unit of the abscissa | 0.50 ± 0.05 |

### The level

$$\alpha = \mu_0 + \mu_P + \lambda_M + \lambda_R$$

- $\alpha$ — the level of the quantity, the logit at the zero point of the loads;
- $\mu_0$ — the law of the levels of the slices at 20 words;
- $\mu_P$ — the law of the density at $p = 2^{-10}$;
- $\lambda_M$ — the law of the number of rules at one rule;
- $\lambda_R$ — the law of the rule number at the first rule of the list.

| Term | Value ± half-width |
|---|---|
| $\alpha$ | 9.69 ± 2.06 |
| $\mu_0$ | 18.55 ± 2.11 |
| $\mu_P$ | −6.70 ± 0.40 |
| $\lambda_M$ | −1.90 ± 0.51 |
| $\lambda_R$ | −0.26 ± 0.13 |

### The capacities

| Capacity | q | By the law | By the bins |
|---|---|---|---|
| instruction capacity, rules | 0.5 | 20.1 (16.6–24.5) | 16.4 |
| fatigue capacity, words | 0.5 | 4,776 (4,378–5,211) | - |

The instruction capacity is the number of rules at which the price of the list of rules, the number of rules and the rule numbers together, spends the level. The fatigue capacity is the word at which the full law of the length grid spends it, on a text of the same length.

### The bins after the correction

#### The cells of the length grid

| Cell | Text from | Text to | Word from | Word to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|---|---|
| V1·S1 | 1 | 20 | 1 | 10 | 9 | excluded | — |
| V1·S2 | 1 | 20 | 11 | 20 | 9 | excluded | — |
| V2·S1 | 21 | 40 | 1 | 10 | 14 | excluded | — |
| V2·S2 | 21 | 40 | 11 | 20 | 19 | excluded | — |
| V2·S3 | 21 | 40 | 21 | 40 | 19 | excluded | — |
| V3·S1 | 41 | 80 | 1 | 10 | 33 | excluded | — |
| V3·S2 | 41 | 80 | 11 | 20 | 36 | excluded | — |
| V3·S3 | 41 | 80 | 21 | 40 | 36 | excluded | — |
| V3·S4 | 41 | 80 | 41 | 80 | 36 | excluded | — |
| V4·S1 | 81 | 160 | 1 | 10 | 58 | excluded | — |
| V4·S2 | 81 | 160 | 11 | 20 | 54 | excluded | — |
| V4·S3 | 81 | 160 | 21 | 40 | 59 | excluded | — |
| V4·S4 | 81 | 160 | 41 | 80 | 63 | excluded | — |
| V4·S5 | 81 | 160 | 81 | 160 | 64 | excluded | — |
| V5·S1 | 161 | 320 | 1 | 10 | 95 | excluded | — |
| V5·S2 | 161 | 320 | 11 | 20 | 95 | excluded | — |
| V5·S3 | 161 | 320 | 21 | 40 | 102 | excluded | — |
| V5·S4 | 161 | 320 | 41 | 80 | 108 | excluded | — |
| V5·S5 | 161 | 320 | 81 | 160 | 111 | 1.71 ± 3.54 | −0.42 |
| V5·S6 | 161 | 320 | 161 | 320 | 111 | excluded | — |
| V6·S1 | 321 | 640 | 1 | 10 | 142 | 0.72 ± 1.91 | 1.06 |
| V6·S2 | 321 | 640 | 11 | 20 | 141 | excluded | — |
| V6·S3 | 321 | 640 | 21 | 40 | 158 | excluded | — |
| V6·S4 | 321 | 640 | 41 | 80 | 165 | excluded | — |
| V6·S5 | 321 | 640 | 81 | 160 | 171 | 2.76 ± 2.68 | 0.81 |
| V6·S6 | 321 | 640 | 161 | 320 | 175 | 1.94 ± 2.30 | −1.11 |
| V6·S7 | 321 | 640 | 321 | 640 | 175 | −1.12 ± 2.00 | −3.02 |
| V7·S1 | 641 | 1,280 | 1 | 10 | 277 | −1.28 ± 2.56 | −0.16 |
| V7·S2 | 641 | 1,280 | 11 | 20 | 264 | −0.62 ± 2.08 | −0.16 |
| V7·S3 | 641 | 1,280 | 21 | 40 | 293 | 1.79 ± 2.56 | −0.16 |
| V7·S4 | 641 | 1,280 | 41 | 80 | 310 | −0.64 ± 2.05 | −0.16 |
| V7·S5 | 641 | 1,280 | 81 | 160 | 321 | 0.22 ± 1.97 | −0.17 |
| V7·S6 | 641 | 1,280 | 161 | 320 | 337 | −1.74 ± 1.97 | −1.11 |
| V7·S7 | 641 | 1,280 | 321 | 640 | 341 | −2.62 ± 1.95 | −3.08 |
| V7·S8 | 641 | 1,280 | 641 | 1,280 | 340 | −4.74 ± 1.97 | −4.95 |
| V8·S1 | 1,281 | 2,560 | 1 | 10 | 663 | −2.43 ± 1.99 | −1.27 |
| V8·S2 | 1,281 | 2,560 | 11 | 20 | 672 | −0.75 ± 2.01 | −1.28 |
| V8·S3 | 1,281 | 2,560 | 21 | 40 | 723 | −0.96 ± 1.99 | −1.28 |
| V8·S4 | 1,281 | 2,560 | 41 | 80 | 766 | −0.68 ± 1.99 | −1.28 |
| V8·S5 | 1,281 | 2,560 | 81 | 160 | 789 | −0.99 ± 1.98 | −1.28 |
| V8·S6 | 1,281 | 2,560 | 161 | 320 | 815 | −1.73 ± 1.97 | −1.33 |
| V8·S7 | 1,281 | 2,560 | 321 | 640 | 832 | −2.57 ± 1.98 | −3.08 |
| V8·S8 | 1,281 | 2,560 | 641 | 1,280 | 840 | −5.06 ± 2.00 | −5.02 |
| V8·S9 | 1,281 | 2,560 | 1,281 | 2,560 | 806 | −7.27 ± 2.03 | −6.85 |
| V9·S1 | 2,561 | 5,120 | 1 | 10 | 767 | −3.04 ± 2.05 | −1.23 |
| V9·S2 | 2,561 | 5,120 | 11 | 20 | 780 | −0.62 ± 2.09 | −1.23 |
| V9·S3 | 2,561 | 5,120 | 21 | 40 | 863 | −0.82 ± 2.09 | −1.23 |
| V9·S4 | 2,561 | 5,120 | 41 | 80 | 946 | −0.54 ± 2.07 | −1.23 |
| V9·S5 | 2,561 | 5,120 | 81 | 160 | 1,001 | −0.82 ± 2.05 | −1.23 |
| V9·S6 | 2,561 | 5,120 | 161 | 320 | 1,027 | −1.45 ± 2.04 | −1.29 |
| V9·S7 | 2,561 | 5,120 | 321 | 640 | 1,058 | −2.54 ± 2.04 | −3.08 |
| V9·S8 | 2,561 | 5,120 | 641 | 1,280 | 1,084 | −5.27 ± 2.03 | −5.03 |
| V9·S9 | 2,561 | 5,120 | 1,281 | 2,560 | 1,050 | −7.73 ± 2.04 | −6.98 |
| V9·S10 | 2,561 | 5,120 | 2,561 | 5,120 | 995 | −9.00 ± 2.05 | −8.81 |
| V10·S1 | 5,121 | 10,240 | 1 | 10 | 614 | −3.21 ± 2.17 | −1.68 |
| V10·S2 | 5,121 | 10,240 | 11 | 20 | 627 | −0.80 ± 2.42 | −1.68 |
| V10·S3 | 5,121 | 10,240 | 21 | 40 | 743 | −0.63 ± 2.33 | −1.68 |
| V10·S4 | 5,121 | 10,240 | 41 | 80 | 833 | −1.14 ± 2.25 | −1.68 |
| V10·S5 | 5,121 | 10,240 | 81 | 160 | 909 | −1.60 ± 2.15 | −1.68 |
| V10·S6 | 5,121 | 10,240 | 161 | 320 | 967 | −2.02 ± 2.14 | −1.70 |
| V10·S7 | 5,121 | 10,240 | 321 | 640 | 1,003 | −3.25 ± 2.11 | −3.08 |
| V10·S8 | 5,121 | 10,240 | 641 | 1,280 | 1,017 | −5.69 ± 2.07 | −5.03 |
| V10·S9 | 5,121 | 10,240 | 1,281 | 2,560 | 995 | −7.60 ± 2.05 | −6.99 |
| V10·S10 | 5,121 | 10,240 | 2,561 | 5,120 | 960 | −8.90 ± 2.05 | −8.96 |
| V10·S11 | 5,121 | 10,240 | 5,121 | 10,240 | 904 | −10.42 ± 2.06 | −10.79 |
| V11·S1 | 10,241 | 20,480 | 1 | 10 | 359 | −1.87 ± 2.57 | −0.72 |
| V11·S2 | 10,241 | 20,480 | 11 | 20 | 359 | 0.15 ± 2.84 | −0.72 |
| V11·S3 | 10,241 | 20,480 | 21 | 40 | 465 | −0.30 ± 2.76 | −0.72 |
| V11·S4 | 10,241 | 20,480 | 41 | 80 | 557 | −0.57 ± 2.69 | −0.72 |
| V11·S5 | 10,241 | 20,480 | 81 | 160 | 642 | −0.63 ± 2.68 | −0.72 |
| V11·S6 | 10,241 | 20,480 | 161 | 320 | 699 | −1.47 ± 2.47 | −1.13 |
| V11·S7 | 10,241 | 20,480 | 321 | 640 | 744 | −2.52 ± 2.32 | −3.08 |
| V11·S8 | 10,241 | 20,480 | 641 | 1,280 | 800 | −5.19 ± 2.15 | −5.03 |
| V11·S9 | 10,241 | 20,480 | 1,281 | 2,560 | 806 | −7.42 ± 2.06 | −6.99 |
| V11·S10 | 10,241 | 20,480 | 2,561 | 5,120 | 756 | −9.04 ± 2.06 | −8.97 |
| V11·S11 | 10,241 | 20,480 | 5,121 | 10,240 | 678 | −11.12 ± 2.06 | −10.95 |
| V11·S12 | 10,241 | 20,480 | 10,241 | 20,480 | 615 | −12.62 ± 2.07 | −12.71 |
| V12·S1 | 20,481 | 40,960 | 1 | 10 | 176 | −2.10 ± 3.31 | 0.28 |
| V12·S2 | 20,481 | 40,960 | 11 | 20 | 176 | 1.28 ± 3.43 | 0.27 |
| V12·S3 | 20,481 | 40,960 | 21 | 40 | 232 | 0.77 ± 3.25 | 0.27 |
| V12·S4 | 20,481 | 40,960 | 41 | 80 | 285 | 0.77 ± 3.19 | 0.27 |
| V12·S5 | 20,481 | 40,960 | 81 | 160 | 365 | 0.62 ± 3.19 | 0.26 |
| V12·S6 | 20,481 | 40,960 | 161 | 320 | 421 | −1.29 ± 2.72 | −1.10 |
| V12·S7 | 20,481 | 40,960 | 321 | 640 | 487 | −3.34 ± 2.48 | −3.05 |
| V12·S8 | 20,481 | 40,960 | 641 | 1,280 | 509 | −6.03 ± 2.21 | −5.00 |
| V12·S9 | 20,481 | 40,960 | 1,281 | 2,560 | 529 | −7.50 ± 2.07 | −6.99 |
| V12·S10 | 20,481 | 40,960 | 2,561 | 5,120 | 513 | −8.98 ± 2.06 | −8.95 |
| V12·S11 | 20,481 | 40,960 | 5,121 | 10,240 | 420 | −10.95 ± 2.05 | −10.91 |
| V12·S12 | 20,481 | 40,960 | 10,241 | 20,480 | 309 | −12.70 ± 2.06 | −12.91 |
| V12·S13 | 20,481 | 40,960 | 20,481 | 40,960 | 253 | −13.16 ± 2.09 | −14.58 |

#### The levels of the length slices

| Slice | Text, words from | Text, words to | Cells | Level ± half-width | Law | Note |
|---|---|---|---|---|---|---|
| 1 | 161 | 320 | 1 | — | — | not determined: fewer than two cells |
| 2 | 321 | 640 | 4 | 1.06 ± 2.25 | −0.52 |  |
| 3 | 641 | 1,280 | 8 | −0.15 ± 0.87 | −0.62 |  |
| 4 | 1,281 | 2,560 | 9 | −1.27 ± 0.78 | −0.71 |  |
| 5 | 2,561 | 5,120 | 10 | −1.22 ± 0.74 | −0.81 |  |
| 6 | 5,121 | 10,240 | 11 | −1.68 ± 0.84 | −0.91 |  |
| 7 | 10,241 | 20,480 | 12 | −0.72 ± 1.24 | −1.02 |  |
| 8 | 20,481 | 40,960 | 13 | 0.28 ± 1.72 | −1.12 |  |

#### The density

| Bin | Density from | Density to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 0.000488 | 0.000977 | 106 | −0.53 ± 0.52 | −0.59 |
| 2 | 0.000977 | 0.00195 | 184 | 0.74 ± 0.26 | 0.64 |
| 3 | 0.00195 | 0.00391 | 227 | 1.58 ± 0.27 | 1.60 |
| 4 | 0.00391 | 0.00781 | 309 | 2.37 ± 0.29 | 2.57 |
| 5 | 0.00781 | 0.0156 | 335 | 3.40 ± 0.32 | 3.50 |
| 6 | 0.0156 | 0.0312 | 338 | 4.57 ± 0.37 | 4.49 |
| 7 | 0.0312 | 0.0625 | 419 | 5.46 ± 0.38 | 5.28 |
| 8 | 0.0625 | 0.125 | 550 | 6.13 ± 0.37 | 6.02 |
| 9 | 0.125 | 0.25 | 585 | 6.35 ± 0.38 | 6.57 |
| 10 | 0.25 | 0.5 | 614 | 6.70 ± 0.40, reference | 6.68 |
| 11 | 0.5 | 1 | 850 | 5.93 ± 0.40 | 5.83 |
| 12 | 1 | 1 | 787 | 4.50 ± 0.47 | 4.55 |

#### The number of rules

| Bin | Rules from | Rules to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 1 | 1 | 564 | 1.90 ± 0.51, reference | 0.00 |
| 2 | 2 | 2 | 905 | −0.36 ± 0.22 | −0.88 |
| 3 | 3 | 4 | 666 | −1.41 ± 0.21 | −1.69 |
| 4 | 5 | 8 | 527 | −2.61 ± 0.23 | −2.57 |
| 5 | 9 | 16 | 453 | −3.58 ± 0.28 | −3.39 |
| 6 | 17 | 32 | 445 | −4.67 ± 0.33 | −4.23 |
| 7 | 33 | 64 | 600 | −5.79 ± 0.34 | −5.04 |
| 8 | 65 | 128 | 387 | −6.27 ± 0.37 | −5.89 |
| 9 | 129 | 256 | 440 | −6.57 ± 0.35 | −6.72 |
| 10 | 257 | 512 | 317 | −6.75 ± 0.39 | −7.62 |

#### The rule number

| Bin | Rule number from | Rule number to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 1 | 1 | 5,246 | 0.26 ± 0.13, reference | 0.00 |
| 2 | 2 | 2 | 4,689 | −0.07 ± 0.10 | −0.06 |
| 3 | 3 | 4 | 3,815 | −0.17 ± 0.06 | −0.12 |
| 4 | 5 | 8 | 3,160 | −0.24 ± 0.06 | −0.22 |
| 5 | 9 | 16 | 2,633 | −0.33 ± 0.06 | −0.36 |
| 6 | 17 | 32 | 2,185 | −0.56 ± 0.07 | −0.56 |
| 7 | 33 | 64 | 1,738 | −0.83 ± 0.08 | −0.84 |
| 8 | 65 | 128 | 1,142 | −1.26 ± 0.09 | −1.24 |
| 9 | 129 | 256 | 757 | −1.81 ± 0.09 | −1.80 |
| 10 | 257 | 512 | 317 | −2.54 ± 0.10 | −2.56 |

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
| Variance of the request shift, mean over the requests | 5.19 ± 1.31 |
| Requests | 4,469 |
| Trials | 25,717,845 |
| Failures | 91,715 |
| Parameters | 37 |
| Removed bins | text length 1, text length 2, text length 3 |

### The variance of the request shift

The variance of the shift depends on the load:

$$\ln\sigma_j = z_j\cdot\gamma$$

- $\sigma_j$ — the standard deviation of the shift of the request $j$;
- $z_j$ — the row of the groups of the load of the request: its text length, density and number of rules;
- $\gamma$ — the parameters of the groups.

It has 24 parameters more than one variance, and $2\,\Delta\ln L$ = 1037.3. The variance of the table above is the mean over the requests. A group is taken with the other two axes averaged over the requests.

| Axis | Group | From | To | Share of the requests | $\sigma^2$ |
|---|---|---|---|---|---|
| text length, words | 1 | 81 | 1,280 | 0.10 | 2.88 ± 1.12 |
| text length, words | 2 | 1,281 | 2,560 | 0.13 | 1.82 ± 0.42 |
| text length, words | 3 | 2,561 | 5,120 | 0.22 | 1.46 ± 0.22 |
| text length, words | 4 | 5,121 | 10,240 | 0.23 | 2.08 ± 0.28 |
| text length, words | 5 | 10,241 | 20,480 | 0.19 | 2.65 ± 0.42 |
| text length, words | 6 | 20,481 | 40,960 | 0.12 | 2.56 ± 0.45 |
| density | 1 | 0.000488 | 0.000977 | 0.02 | 0.35 ± 0.18 |
| density | 2 | 0.000977 | 0.00195 | 0.04 | 0.59 ± 0.22 |
| density | 3 | 0.00195 | 0.00391 | 0.05 | 0.58 ± 0.19 |
| density | 4 | 0.00391 | 0.00781 | 0.07 | 0.75 ± 0.24 |
| density | 5 | 0.00781 | 0.0156 | 0.07 | 1.06 ± 0.24 |
| density | 6 | 0.0156 | 0.0312 | 0.08 | 1.18 ± 0.26 |
| density | 7 | 0.0312 | 0.0625 | 0.09 | 1.66 ± 0.38 |
| density | 8 | 0.0625 | 0.125 | 0.12 | 1.61 ± 0.30 |
| density | 9 | 0.125 | 0.25 | 0.13 | 2.69 ± 0.50 |
| density | 10 | 0.25 | 0.5 | 0.13 | 3.76 ± 0.80 |
| density | 11 | 0.5 | 1 | 0.19 | 8.97 ± 1.95 |
| number of rules | 1 | 1 | 1 | 0.12 | 7.31 ± 2.10 |
| number of rules | 2 | 2 | 2 | 0.20 | 5.93 ± 1.25 |
| number of rules | 3 | 3 | 4 | 0.13 | 6.97 ± 1.54 |
| number of rules | 4 | 5 | 8 | 0.11 | 3.83 ± 0.76 |
| number of rules | 5 | 9 | 16 | 0.09 | 2.66 ± 0.51 |
| number of rules | 6 | 17 | 32 | 0.09 | 1.02 ± 0.23 |
| number of rules | 7 | 33 | 64 | 0.09 | 0.58 ± 0.13 |
| number of rules | 8 | 65 | 128 | 0.07 | 0.27 ± 0.09 |
| number of rules | 9 | 129 | 256 | 0.06 | 0.17 ± 0.04 |
| number of rules | 10 | 257 | 512 | 0.05 | 0.13 ± 0.04 |

The approximations through the groups, by the residuals in $\ln\sigma^2$, serve the eye.

| Axis | Approximation | Parameters | $\chi^2$ |
|---|---|---|---|
| text length, words | $c + \frac{A}{v}$ | $c$ = 2.08, $A$ = 7.9·10⁻¹⁶ | 39.0 over 6 groups |
| density | $a + b\,\log_2 p$ | $a$ = 3.36, $b$ = 0.30 | 141.0 over 11 groups |
| number of rules | $c + \frac{A}{1 + m/m_0}$ | $c$ = 0.02, $A$ = 11.77, $m_0$ = 2.88 | 25.4 over 10 groups |

### The laws

The laws run through the bins without the poorly determined ones; a bin weighs $1/(\sigma_i^2 + \tau^2)$, its own variance and the scatter of the bins around the law, and the errors are carried by the full covariance of the bins.

**The law of the length.** A line, chosen by the smallest QAIC among 3 forms; $\chi^2 = 39.8$ over 9 bins.

$$V(u) = a + b\,u$$

- $V(u)$ — the contribution of the text length to the logit of no misfire;
- $u = \log_2(v/20)$ — the binary logarithm of the text length $v$ counted from 20 words.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $a$ | the value of the law at the zero of the abscissa | 12.08 ± 1.23 |
| $b$ | the slope | −0.20 ± 0.13 |

**The law of the share of the answer.** An exponential, chosen by the smallest QAIC among 2 forms; $\chi^2 = 5.5$ over 9 bins.

$$Q(q) = c + A\,e^{-q/\tau}$$

- $Q(q)$ — the contribution of the share of the answer to the logit of no misfire;
- $q = s/v$ — the share of the answer already written.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $c$ | the level far from the zero of the abscissa | 0.13 ± 0.09 |
| $A$ | the change from the zero of the abscissa | −2.05 ± 0.15 |
| $\tau$ | the length of the decay | 0.23 ± 0.03 |

A fall of −2.02 over the whole answer.

**The law of the density.** A logarithm plus a line, chosen by the smallest QAIC among 4 forms; $\chi^2 = 8.3$ over 10 bins.

$$P(x) = a + b\,x + c\,p$$

- $P(x)$ — the contribution of the density to the logit of no misfire;
- $x = \log_2(p/2^{-10})$ — the binary logarithm of the density $p = m/D$ counted from $2^{-10}$, and $p$ the density itself.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $a$ | the value of the law at the zero of the abscissa | −0.21 ± 0.33 |
| $b$ | the coefficient of the logarithm of the load | 0.16 ± 0.05 |
| $c$ | the coefficient of the load | −2.64 ± 0.55 |

**The law of the number of rules.** A line, chosen by the smallest QAIC among 3 forms; $\chi^2 = 10.3$ over 9 bins.

$$M(x) = a + b\,x$$

- $M(x)$ — the contribution of the number of rules to the logit of no misfire;
- $x = \log_2 m$ — the binary logarithm of the number of rules $m$.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $a$ | the value of the law at the zero of the abscissa | −0.78 ± 0.40 |
| $b$ | the slope | −0.68 ± 0.04 |

### The level

$$\alpha_F = V(20) + Q(0) + \delta_P + M(1)$$

- $\alpha_F$ — the level of the quantity, the logit at the zero point of the loads;
- $V(20)$ — the law of the length at 20 words;
- $Q(0)$ — the law of the share of the answer at its start;
- $\delta_P$ — the maximum of the law of the density;
- $M(1)$ — the law of the number of rules at one rule.

| Term | Value ± half-width |
|---|---|
| $\alpha_F$ | 10.01 ± 1.19 |
| $V(20)$ | 12.08 ± 1.23 |
| $Q(0)$ | −1.91 ± 0.16 |
| $\delta_P$ | 0.62 ± 0.14 |
| $M(1)$ | −0.78 ± 0.40 |

The maximum of the law of the density stands at the density 0.0897. The edge of the measured area: 512 rules and 40,960 words.

### The capacities

| Capacity | q | By the law | By the bins |
|---|---|---|---|
| instruction capacity, rules | 0.5 | 26,685 (7,035–1.0·10⁵), continuation of the law | at least 512, reserve left 4.87 |
| fatigue capacity, words | 0.5 | 6.2·10¹⁹ (1.0·10⁹–3.6·10³⁰), continuation of the law | - |

The instruction capacity is the number of rules at the zero point. The fatigue capacity is the number of the last word of a text of the same length at the zero point.

### The bins after the correction

#### The text length

| Bin | Text, words from | Text, words to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 1 | 20 | 6 | excluded | — |
| 2 | 21 | 40 | 15 | excluded | — |
| 3 | 41 | 80 | 26 | excluded | — |
| 4 | 81 | 160 | 48 | 3.65 ± 4.46 | −0.58 |
| 5 | 161 | 320 | 82 | 3.32 ± 1.78 | −0.77 |
| 6 | 321 | 640 | 103 | 0.83 ± 0.82 | −0.97 |
| 7 | 641 | 1,280 | 220 | −0.90 ± 0.88 | −1.16 |
| 8 | 1,281 | 2,560 | 603 | −2.47 ± 1.19 | −1.34 |
| 9 | 2,561 | 5,120 | 974 | −2.30 ± 1.20 | −1.53 |
| 10 | 5,121 | 10,240 | 1,044 | −1.99 ± 1.21 | −1.72 |
| 11 | 10,241 | 20,480 | 847 | −1.45 ± 1.22 | −1.90 |
| 12 | 20,481 | 40,960 | 548 | −1.43 ± 1.23 | −2.07 |

#### The share of the answer

| Bin | Share from | Share to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 0 | 0.1 | 4,499 | 0.37 ± 0.05 | 0.40 |
| 2 | 0.1 | 0.2 | 4,370 | 1.04 ± 0.08 | 0.99 |
| 3 | 0.2 | 0.3 | 4,105 | 1.35 ± 0.10 | 1.36 |
| 4 | 0.3 | 0.4 | 3,882 | 1.56 ± 0.12 | 1.61 |
| 5 | 0.4 | 0.5 | 3,714 | 1.77 ± 0.12 | 1.76 |
| 6 | 0.5 | 0.6 | 3,572 | 1.88 ± 0.12 | 1.86 |
| 7 | 0.6 | 0.7 | 3,472 | 1.94 ± 0.14 | 1.93 |
| 8 | 0.7 | 0.8 | 3,445 | 2.01 ± 0.13 | 1.97 |
| 9 | 0.8 | 0.9 | 3,455 | 1.96 ± 0.15 | 2.00 |
| 10 | 0.9 | 1 | 3,613 | 1.91 ± 0.16, reference | 2.02 |

#### The density

| Bin | Density from | Density to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 0.000488 | 0.000977 | 106 | −1.32 ± 0.54 | −0.94 |
| 2 | 0.000977 | 0.00195 | 184 | −0.59 ± 0.41 | −0.76 |
| 3 | 0.00195 | 0.00391 | 227 | −0.89 ± 0.33 | −0.60 |
| 4 | 0.00391 | 0.00781 | 309 | −0.34 ± 0.31 | −0.45 |
| 5 | 0.00781 | 0.0156 | 335 | −0.04 ± 0.22 | −0.31 |
| 6 | 0.0156 | 0.0312 | 338 | 0.01 ± 0.15 | −0.16 |
| 7 | 0.0312 | 0.0625 | 419 | 0.04 ± 0.11 | −0.06 |
| 8 | 0.0625 | 0.125 | 550 | −0.08 ± 0.09 | −0.00 |
| 9 | 0.125 | 0.25 | 585 | −0.34 ± 0.10 | −0.04 |
| 10 | 0.25 | 0.5 | 614 | −0.62 ± 0.14, reference | −0.27 |
| 11 | 0.5 | 1 | 849 | −0.71 ± 0.18 | −0.80 |

#### The number of rules

| Bin | Rules from | Rules to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 1 | 1 | 564 | 0.78 ± 0.40, reference | 0.00 |
| 2 | 2 | 2 | 905 | −0.21 ± 0.19 | −0.68 |
| 3 | 3 | 4 | 573 | −0.98 ± 0.22 | −1.22 |
| 4 | 5 | 8 | 492 | −1.60 ± 0.22 | −1.87 |
| 5 | 9 | 16 | 402 | −3.00 ± 0.27 | −2.52 |
| 6 | 17 | 32 | 406 | −3.84 ± 0.27 | −3.23 |
| 7 | 33 | 64 | 394 | −4.31 ± 0.28 | −3.83 |
| 8 | 65 | 128 | 294 | −4.67 ± 0.28 | −4.49 |
| 9 | 129 | 256 | 283 | −4.98 ± 0.28 | −5.14 |
| 10 | 257 | 512 | 203 | −5.13 ± 0.30 | −5.81 |

![F: V after correction](figures/F/V-after-correction.png)

![F: answer share after correction](figures/F/answer-share-after-correction.png)

![F: P after correction](figures/F/P-after-correction.png)

![F: M after correction](figures/F/M-after-correction.png)

![F: spread V](figures/F/spread-V.png)

![F: spread P](figures/F/spread-P.png)

![F: spread M](figures/F/spread-M.png)
