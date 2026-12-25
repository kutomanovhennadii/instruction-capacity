# Passport of `gpt-5.4-mini-2026-03-17`

## How this passport was made

| Condition | Value |
|---|---|
| Model | `gpt-5.4-mini-2026-03-17`, provider openai |
| Points purchased | from 2026-10-28 to 2026-12-25 |
| Passport built | 2026-12-25 by IEC 0.2.10 |
| Points | 4,570: 4,422 answered, 116 with an empty answer, 32 with a failed call |
| Tokens | 86,559,392 of the prompts, 80,572,141 of the answers; 116 points have no counter |
| Cost | $427.49, at $0.75 and $4.50 per million tokens |
| Trials | 75,038,620 of synchronization, 3,579,363 of replacements, 61,774,452 of background |
| Generation | temperature 0, top-p 1, seed 20260907, at most 128,000 tokens of an answer |
| Context window | 272,000 tokens |
| Tokenizer | gpt-5-mini |
| Protocol | 0.2 |
| Vocabulary | `v1_intersection`, sha256:5a91097540bec658… |
| Measurement | `pilot_gpt5_4_mini_v59` |
| License | the passport and the data: CC BY 4.0, except the answers of the model: they may be used for checks and research, not to develop models that compete with OpenAI; the code: MIT |

The method is described in `docs/05-passport-model.md` of the repository.

## The main capacities

The instruction capacity is how many rules the model holds: at this number of rules the quality falls to one half. The fatigue capacity is how many words of the answer it holds: at this word the quality falls to one half.

|  | Instruction capacity, rules | Fatigue capacity, words |
|---|---|---|
| Synchronization: a word stands on its place | more than 10¹² | 244,896 ± 95,775 \* |
| Replacements: a rule word is replaced correctly | 32.4 ± 7.1 | 176,008 ± 163,756 \* |
| Background: no false replacements | 704,249 ± 620,344 \* | (3.0 ± 9.3)·10¹¹ \* |

\* The number continues its law beyond the measured loads. An error larger than the number means that the capacity is known only roughly; its 95% interval stands in the section of the quantity.

## The standard stress test

The point of 50%: the task at which the combined error of the last word reaches one half for the median request.

| Quantity | Value |
|---|---|
| Text length, words | 4068 ± 301 |
| Number of rules | 81.4 ± 6.0 |
| Combined error of the last word, % | 50 |
| Combined error over the text for the median request, % | 20.5 ± 1.1 |

The errors at the point and the influence of the loads, by the kinds of errors. The errors of the background stand over the 100 errors; the influence is per 100 errors of the kind at the last word.

|  | Synchronization | Replacements | Background |
|---|---|---|---|
| Share of 100 errors at the point | 94.4 ± 1.5 | 5.6 ± 1.5 | 0.1 ± 0.0 |
| Errors over the text, % | 16.7 ± 1.0 | 4.7 ± 1.2 | 0.1 ± 0.0 |
| Influence of length | 48.6 ± 3.7 | 107.7 ± 10.3 | 45.3 ± 4.0 |
| Influence of density | 49.3 ± 3.9 | −133.2 ± 65.0 | 1.7 ± 0.5 |
| Influence of the number of rules | 2.1 ± 1.7 | 125.5 ± 59.1 | 53.0 ± 3.7 |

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
| Requests | 4,392 |
| Trials | 75,038,620 |
| Failures | 9,766,485 |
| Parameters | 158 |
| Removed bins | V1·S1, V1·S2, V2·S1, V2·S2, V2·S3, V4·S1, V4·S2, V4·S3, V4·S4, V5·S2, V5·S3, V5·S4, V6·S1, V6·S2, V6·S3, V7·S2, V9·S3, V10·S2, V11·S2, V11·S3, V13·S1, V13·S2, V13·S3 |

### The laws of the length grid

**The law of the length slices.** A two-asymptote hyperbola, chosen by the smallest QAIC among 3 forms; $\chi^2 = 72.0$ over 80 cells.

$$\eta_v(\ell) = \frac{1}{2}\left[(\kappa\,\ell + \lambda) + \mu - \sqrt{(\kappa\,\ell + \lambda - \mu)^2 + \kappa^2\omega^2}\,\right]$$

- $\eta_v(\ell)$ — the logit of a success of a word on its place in the slice of a text length;
- $\ell = \log_2 s$ — the binary logarithm of the word number $s$ in the answer;
- $\mu$ — the own level of the slice, the plateau of its curve at $s \to 0$, in the table of the slices.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $\kappa$ | the slope of the falling asymptote | −2.09 ± 0.20 |
| $\lambda$ | the intercept of the falling asymptote at the zero of the abscissa | 27.52 ± 3.04 |
| $\omega$ | the width of the corner | 2.92 ± 0.80 |

**The law of the plateau.** A slanted hyperbola, chosen by the smallest QAIC among 3 forms; $\chi^2 = 6.8$ over 10 slices.

$$\mu(u) = \mu + \frac{\kappa}{2}\left[(u - x_*) + \sqrt{(u - x_*)^2 + \omega^2}\,\right]$$

- $\mu(u)$ — the plateau of the length slices;
- $u = \log_2(v/20)$ — the binary logarithm of the text length $v$ counted from 20 words.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $\mu$ | the level | 12.94 ± 1.50 |
| $\kappa$ | the slope of the falling asymptote | −1.94 ± 0.40 |
| $x_*$ | the abscissa of the corner | 6.37 ± 0.79 |
| $\omega$ | the width of the corner | 0.0010 ± 0.00 |

On the bound of its range: $\omega$.

### The laws of the grid of the number of rules and the density

**The law of the slices of the number of rules.** A binary exponential, chosen by the smallest QAIC among 2 forms; $\chi^2 = 79.7$ over 70 cells.

$$\eta_m(x) = \mu - A\cdot 2^{\gamma x}$$

- $\eta_m(x)$ — the logit of the contribution of the number of rules and the density, relative to the reference cell;
- $x = \log_2(p/2^{-10})$ — the binary logarithm of the density $p = m/D$ counted from $2^{-10}$;
- $\mu$ — the own plateau of the slice of the number of rules, the level at the vanishing density, in the table of the slices.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $A$ | the amplitude of the change | 1.11 ± 0.43 |
| $\gamma$ | the exponent of the change per unit of the abscissa | 0.38 ± 0.05 |

**The law of the number of rules.** A line, chosen by the smallest QAIC among 3 forms; $\chi^2 = 4.6$ over 8 slices.

$$M(x) = a + b\,x$$

- $M(x)$ — the plateau of the slices of the number of rules;
- $x = \log_2 m$ — the binary logarithm of the number of rules $m$.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $a$ | the value of the law at the zero of the abscissa | 10.82 ± 1.30 |
| $b$ | the slope | −0.08 ± 0.06 |

### The level

$$\alpha = \delta_{VS} + \delta_M$$

- $\alpha$ — the level of the quantity, the logit at the zero point of the loads;
- $\delta_{VS}$ — the shift of the length grid: the law of the plateaus at the zero of its axis;
- $\delta_M$ — the shift of the grid of the number of rules and the density: the law of the plateaus of the slices at one rule.

| Term | Value ± half-width |
|---|---|
| $\alpha$ | 23.76 ± 1.67 |
| $\delta_{VS}$ | 12.94 ± 1.50 |
| $\delta_M$ | 10.82 ± 1.30 |

### The capacities

| Capacity | q | By the law | By the bins |
|---|---|---|---|
| instruction capacity, rules | 0.5 | more than 10¹² | at least 128, reserve left 22.92 |
| fatigue capacity, words | 0.5 | 2.4·10⁵ (1.7·10⁵–3.6·10⁵), continuation of the law | - |

The instruction capacity is the number of rules at which the law of the number of rules, the law of the plateaus of the slices of the grid of the number of rules and the density, brings the logit to zero, and next to it the walk along those plateaus; by the law it is none when that law does not fall over its slices within its 95% interval, and more than 10¹² when its root lies past 2⁴⁰ rules. The fatigue capacity is the word at which the full law of the length grid at one rule and the vanishing density reaches zero, on a text of the same length: by the curve of the law, as for $H$.

### The bins after the correction

#### The cells of the length grid

| Cell | Text from | Text to | Word from | Word to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|---|---|
| V1·S1 | 1 | 20 | 1 | 10 | 9 | excluded | — |
| V1·S2 | 1 | 20 | 11 | 20 | 9 | excluded | — |
| V2·S1 | 21 | 40 | 1 | 10 | 21 | excluded | — |
| V2·S2 | 21 | 40 | 11 | 20 | 21 | excluded | — |
| V2·S3 | 21 | 40 | 21 | 40 | 21 | excluded | — |
| V3·S1 | 41 | 80 | 1 | 10 | 37 | −3.29 ± 1.97 | −0.86 |
| V3·S2 | 41 | 80 | 11 | 20 | 37 | −3.71 ± 2.00 | −1.22 |
| V3·S3 | 41 | 80 | 21 | 40 | 37 | −4.01 ± 2.04 | −1.57 |
| V3·S4 | 41 | 80 | 41 | 80 | 37 | −3.15 ± 1.96 | −2.12 |
| V4·S1 | 81 | 160 | 1 | 10 | 72 | excluded | — |
| V4·S2 | 81 | 160 | 11 | 20 | 72 | excluded | — |
| V4·S3 | 81 | 160 | 21 | 40 | 72 | excluded | — |
| V4·S4 | 81 | 160 | 41 | 80 | 72 | excluded | — |
| V4·S5 | 81 | 160 | 81 | 160 | 72 | 0.53 ± 1.92 | −2.95 |
| V5·S1 | 161 | 320 | 1 | 10 | 184 | −2.23 ± 1.44 | −0.86 |
| V5·S2 | 161 | 320 | 11 | 20 | 184 | excluded | — |
| V5·S3 | 161 | 320 | 21 | 40 | 184 | excluded | — |
| V5·S4 | 161 | 320 | 41 | 80 | 184 | excluded | — |
| V5·S5 | 161 | 320 | 81 | 160 | 184 | −0.99 ± 1.75 | −2.95 |
| V5·S6 | 161 | 320 | 161 | 320 | 184 | 0.03 ± 1.85 | −4.11 |
| V6·S1 | 321 | 640 | 1 | 10 | 368 | excluded | — |
| V6·S2 | 321 | 640 | 11 | 20 | 368 | excluded | — |
| V6·S3 | 321 | 640 | 21 | 40 | 368 | excluded | — |
| V6·S4 | 321 | 640 | 41 | 80 | 368 | −1.80 ± 2.01 | −2.12 |
| V6·S5 | 321 | 640 | 81 | 160 | 368 | −1.68 ± 1.91 | −2.95 |
| V6·S6 | 321 | 640 | 161 | 320 | 368 | −2.67 ± 1.88 | −4.13 |
| V6·S7 | 321 | 640 | 321 | 640 | 368 | −4.23 ± 1.18 | −5.57 |
| V7·S1 | 641 | 1,280 | 1 | 10 | 291 | −2.37 ± 1.94 | −0.86 |
| V7·S2 | 641 | 1,280 | 11 | 20 | 291 | excluded | — |
| V7·S3 | 641 | 1,280 | 21 | 40 | 291 | −2.63 ± 1.93 | −1.57 |
| V7·S4 | 641 | 1,280 | 41 | 80 | 291 | −0.75 ± 1.61 | −2.12 |
| V7·S5 | 641 | 1,280 | 81 | 160 | 291 | −3.16 ± 1.46 | −2.95 |
| V7·S6 | 641 | 1,280 | 161 | 320 | 291 | −2.84 ± 1.97 | −4.13 |
| V7·S7 | 641 | 1,280 | 321 | 640 | 291 | −4.34 ± 1.30 | −5.62 |
| V7·S8 | 641 | 1,280 | 641 | 1,280 | 291 | −7.77 ± 1.21 | −7.27 |
| V8·S1 | 1,281 | 2,560 | 1 | 10 | 423 | −3.20 ± 1.60 | −1.74 |
| V8·S2 | 1,281 | 2,560 | 11 | 20 | 423 | −2.56 ± 2.31 | −2.05 |
| V8·S3 | 1,281 | 2,560 | 21 | 40 | 423 | −2.56 ± 2.31 | −2.34 |
| V8·S4 | 1,281 | 2,560 | 41 | 80 | 423 | −3.00 ± 1.80 | −2.79 |
| V8·S5 | 1,281 | 2,560 | 81 | 160 | 423 | −3.22 ± 1.68 | −3.48 |
| V8·S6 | 1,281 | 2,560 | 161 | 320 | 423 | −3.07 ± 1.73 | −4.50 |
| V8·S7 | 1,281 | 2,560 | 321 | 640 | 423 | −5.51 ± 1.27 | −5.86 |
| V8·S8 | 1,281 | 2,560 | 641 | 1,280 | 423 | −8.03 ± 1.23 | −7.48 |
| V8·S9 | 1,281 | 2,560 | 1,281 | 2,560 | 423 | −9.59 ± 1.24 | −9.22 |
| V9·S1 | 2,561 | 5,120 | 1 | 10 | 486 | −4.43 ± 2.05 | −3.52 |
| V9·S2 | 2,561 | 5,120 | 11 | 20 | 486 | −2.08 ± 2.28 | −3.75 |
| V9·S3 | 2,561 | 5,120 | 21 | 40 | 486 | excluded | — |
| V9·S4 | 2,561 | 5,120 | 41 | 80 | 486 | −2.48 ± 2.03 | −4.25 |
| V9·S5 | 2,561 | 5,120 | 81 | 160 | 486 | −4.33 ± 1.50 | −4.72 |
| V9·S6 | 2,561 | 5,120 | 161 | 320 | 486 | −3.85 ± 1.63 | −5.44 |
| V9·S7 | 2,561 | 5,120 | 321 | 640 | 486 | −7.09 ± 1.50 | −6.50 |
| V9·S8 | 2,561 | 5,120 | 641 | 1,280 | 486 | −9.51 ± 1.33 | −7.89 |
| V9·S9 | 2,561 | 5,120 | 1,281 | 2,560 | 486 | −10.84 ± 1.31 | −9.53 |
| V9·S10 | 2,561 | 5,120 | 2,561 | 5,120 | 486 | −11.33 ± 1.31 | −11.28 |
| V10·S1 | 5,121 | 10,240 | 1 | 10 | 779 | −4.78 ± 2.43 | −5.37 |
| V10·S2 | 5,121 | 10,240 | 11 | 20 | 779 | excluded | — |
| V10·S3 | 5,121 | 10,240 | 21 | 40 | 779 | −4.70 ± 2.40 | −5.69 |
| V10·S4 | 5,121 | 10,240 | 41 | 80 | 779 | −5.32 ± 1.70 | −5.90 |
| V10·S5 | 5,121 | 10,240 | 81 | 160 | 779 | −6.59 ± 1.73 | −6.22 |
| V10·S6 | 5,121 | 10,240 | 161 | 320 | 779 | −6.41 ± 1.87 | −6.70 |
| V10·S7 | 5,121 | 10,240 | 321 | 640 | 779 | −8.06 ± 1.47 | −7.44 |
| V10·S8 | 5,121 | 10,240 | 641 | 1,280 | 779 | −10.41 ± 1.46 | −8.53 |
| V10·S9 | 5,121 | 10,240 | 1,281 | 2,560 | 779 | −11.38 ± 1.45 | −9.94 |
| V10·S10 | 5,121 | 10,240 | 2,561 | 5,120 | 779 | −12.51 ± 1.39 | −11.59 |
| V10·S11 | 5,121 | 10,240 | 5,121 | 10,240 | 779 | −13.53 ± 1.37 | −13.35 |
| V11·S1 | 10,241 | 20,480 | 1 | 10 | 564 | −6.97 ± 1.72 | −7.19 |
| V11·S2 | 10,241 | 20,480 | 11 | 20 | 564 | excluded | — |
| V11·S3 | 10,241 | 20,480 | 21 | 40 | 564 | excluded | — |
| V11·S4 | 10,241 | 20,480 | 41 | 80 | 564 | −7.94 ± 2.09 | −7.59 |
| V11·S5 | 10,241 | 20,480 | 81 | 160 | 564 | −7.41 ± 1.68 | −7.81 |
| V11·S6 | 10,241 | 20,480 | 161 | 320 | 564 | −5.74 ± 1.92 | −8.14 |
| V11·S7 | 10,241 | 20,480 | 321 | 640 | 564 | −7.50 ± 2.18 | −8.64 |
| V11·S8 | 10,241 | 20,480 | 641 | 1,280 | 564 | −9.85 ± 1.76 | −9.42 |
| V11·S9 | 10,241 | 20,480 | 1,281 | 2,560 | 564 | −10.94 ± 1.57 | −10.54 |
| V11·S10 | 10,241 | 20,480 | 2,561 | 5,120 | 564 | −12.17 ± 1.47 | −11.98 |
| V11·S11 | 10,241 | 20,480 | 5,121 | 10,240 | 564 | −13.95 ± 1.42 | −13.65 |
| V11·S12 | 10,241 | 20,480 | 10,241 | 20,480 | 564 | −15.06 ± 1.44 | −15.40 |
| V12·S1 | 20,481 | 40,960 | 1 | 10 | 701 | −10.62 ± 1.65 | −8.87 |
| V12·S2 | 20,481 | 40,960 | 11 | 20 | 701 | −10.07 ± 1.93 | −8.98 |
| V12·S3 | 20,481 | 40,960 | 21 | 40 | 701 | −9.86 ± 2.03 | −9.07 |
| V12·S4 | 20,481 | 40,960 | 41 | 80 | 701 | −10.45 ± 1.85 | −9.19 |
| V12·S5 | 20,481 | 40,960 | 81 | 160 | 701 | −10.16 ± 1.82 | −9.35 |
| V12·S6 | 20,481 | 40,960 | 161 | 320 | 701 | −10.47 ± 1.75 | −9.58 |
| V12·S7 | 20,481 | 40,960 | 321 | 640 | 701 | −11.42 ± 1.69 | −9.93 |
| V12·S8 | 20,481 | 40,960 | 641 | 1,280 | 701 | −12.17 ± 1.59 | −10.48 |
| V12·S9 | 20,481 | 40,960 | 1,281 | 2,560 | 701 | −12.75 ± 1.56 | −11.31 |
| V12·S10 | 20,481 | 40,960 | 2,561 | 5,120 | 701 | −13.39 ± 1.52 | −12.49 |
| V12·S11 | 20,481 | 40,960 | 5,121 | 10,240 | 701 | −14.39 ± 1.49 | −13.98 |
| V12·S12 | 20,481 | 40,960 | 10,241 | 20,480 | 701 | −15.38 ± 1.48 | −15.68 |
| V12·S13 | 20,481 | 40,960 | 20,481 | 40,960 | 701 | −16.43 ± 1.49 | −17.42 |
| V13·S1 | 40,961 | 81,920 | 1 | 10 | 487 | excluded | — |
| V13·S2 | 40,961 | 81,920 | 11 | 20 | 487 | excluded | — |
| V13·S3 | 40,961 | 81,920 | 21 | 40 | 487 | excluded | — |
| V13·S4 | 40,961 | 81,920 | 41 | 80 | 487 | −10.52 ± 1.89 | −10.92 |
| V13·S5 | 40,961 | 81,920 | 81 | 160 | 487 | −10.63 ± 1.95 | −11.05 |
| V13·S6 | 40,961 | 81,920 | 161 | 320 | 487 | −9.25 ± 2.02 | −11.21 |
| V13·S7 | 40,961 | 81,920 | 321 | 640 | 487 | −11.60 ± 2.65 | −11.46 |
| V13·S8 | 40,961 | 81,920 | 641 | 1,280 | 487 | −11.79 ± 2.68 | −11.83 |
| V13·S9 | 40,961 | 81,920 | 1,281 | 2,560 | 487 | −12.95 ± 2.12 | −12.40 |
| V13·S10 | 40,961 | 81,920 | 2,561 | 5,120 | 487 | −13.68 ± 1.95 | −13.27 |
| V13·S11 | 40,961 | 81,920 | 5,121 | 10,240 | 487 | −14.14 ± 1.82 | −14.49 |
| V13·S12 | 40,961 | 81,920 | 10,241 | 20,480 | 487 | −15.06 ± 1.65 | −16.01 |
| V13·S13 | 40,961 | 81,920 | 20,481 | 40,960 | 487 | −16.33 ± 1.54 | −17.73 |
| V13·S14 | 40,961 | 81,920 | 40,961 | 81,920 | 487 | −19.00 ± 1.53 | −19.50 |

#### The plateaus of the length slices

| Slice | Text, words from | Text, words to | Cells | Level ± half-width | Law | Note |
|---|---|---|---|---|---|---|
| 1 | 41 | 80 | 4 | −2.48 ± 2.17 | −0.00 |  |
| 2 | 81 | 160 | 1 | — | — | not determined: fewer than two cells |
| 3 | 161 | 320 | 3 | 0.73 ± 1.36 | −0.00 |  |
| 4 | 321 | 640 | 4 | 2.39 ± 3.26 | −0.00 |  |
| 5 | 641 | 1,280 | 7 | −0.05 ± 1.14 | −0.00 |  |
| 6 | 1,281 | 2,560 | 9 | −1.36 ± 1.91 | −0.97 |  |
| 7 | 2,561 | 5,120 | 9 | −2.32 ± 1.44 | −2.85 |  |
| 8 | 5,121 | 10,240 | 10 | −5.12 ± 1.64 | −4.79 |  |
| 9 | 10,241 | 20,480 | 10 | −6.09 ± 1.46 | −6.67 |  |
| 10 | 20,481 | 40,960 | 13 | −9.84 ± 1.64 | −8.40 |  |
| 11 | 40,961 | 81,920 | 11 | −9.61 ± 1.73 | −10.26 |  |

#### The cells of the grid of the number of rules and the density

| Cell | Rules from | Rules to | Density from | Density to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|---|---|
| M1·P1 | 1 | 1 | 0.000488 | 0.000977 | 137 | −4.52 ± 1.02 | −0.89 |
| M1·P2 | 1 | 1 | 0.000977 | 0.00195 | 58 | −2.22 ± 1.84 | −1.21 |
| M1·P3 | 1 | 1 | 0.00195 | 0.00391 | 113 | −1.80 ± 1.13 | −1.61 |
| M1·P4 | 1 | 1 | 0.00391 | 0.00781 | 92 | −4.42 ± 0.96 | −2.14 |
| M1·P5 | 1 | 1 | 0.00781 | 0.0156 | 54 | −3.80 ± 1.47 | −2.70 |
| M1·P6 | 1 | 1 | 0.0156 | 0.0312 | 47 | 0.74 ± 1.93 | −3.47 |
| M1·P7 | 1 | 1 | 0.0312 | 0.0625 | 44 | −3.92 ± 1.08 | −4.42 |
| M1·P8 | 1 | 1 | 0.0625 | 0.125 | 38 | −5.47 ± 1.98 | −5.65 |
| M1·P9 | 1 | 1 | 0.125 | 0.25 | 65 | −8.22 ± 1.19 | −7.23 |
| M1·P10 | 1 | 1 | 0.25 | 0.5 | 60 | −10.82 ± 1.30, reference | −9.55 |
| M2·P2 | 2 | 2 | 0.000977 | 0.00195 | 49 | −1.19 ± 1.78 | −1.29 |
| M2·P3 | 2 | 2 | 0.00195 | 0.00391 | 27 | 2.09 ± 2.00 | −1.68 |
| M2·P4 | 2 | 2 | 0.00391 | 0.00781 | 110 | 3.04 ± 1.51 | −2.22 |
| M2·P5 | 2 | 2 | 0.00781 | 0.0156 | 56 | −4.02 ± 1.25 | −2.78 |
| M2·P6 | 2 | 2 | 0.0156 | 0.0312 | 53 | −1.32 ± 1.60 | −3.54 |
| M2·P7 | 2 | 2 | 0.0312 | 0.0625 | 71 | −4.49 ± 1.50 | −4.50 |
| M2·P8 | 2 | 2 | 0.0625 | 0.125 | 36 | −5.14 ± 1.31 | −5.73 |
| M2·P9 | 2 | 2 | 0.125 | 0.25 | 44 | −8.27 ± 1.27 | −7.31 |
| M2·P10 | 2 | 2 | 0.25 | 0.5 | 33 | −9.33 ± 1.65 | −9.62 |
| M2·P11 | 2 | 2 | 0.5 | 1 | 63 | −12.00 ± 1.26 | −12.42 |
| M3·P2 | 3 | 4 | 0.000977 | 0.00195 | 56 | −0.57 ± 1.93 | −1.36 |
| M3·P3 | 3 | 4 | 0.00195 | 0.00391 | 58 | −2.67 ± 1.50 | −1.75 |
| M3·P4 | 3 | 4 | 0.00391 | 0.00781 | 56 | −2.33 ± 1.73 | −2.28 |
| M3·P5 | 3 | 4 | 0.00781 | 0.0156 | 42 | 6.70 ± 1.37 | −2.84 |
| M3·P6 | 3 | 4 | 0.0156 | 0.0312 | 39 | −5.06 ± 1.10 | −3.61 |
| M3·P7 | 3 | 4 | 0.0312 | 0.0625 | 33 | −5.66 ± 1.10 | −4.56 |
| M3·P8 | 3 | 4 | 0.0625 | 0.125 | 44 | −5.63 ± 1.38 | −5.79 |
| M3·P9 | 3 | 4 | 0.125 | 0.25 | 61 | −7.45 ± 1.17 | −7.38 |
| M3·P10 | 3 | 4 | 0.25 | 0.5 | 59 | −10.13 ± 1.19 | −9.69 |
| M3·P11 | 3 | 4 | 0.5 | 1 | 24 | −13.60 ± 1.52 | −12.48 |
| M3·P12 | 3 | 4 | 1 | 1 | 105 | −14.50 ± 1.21 | −15.29 |
| M4·P3 | 5 | 8 | 0.00195 | 0.00391 | 183 | −2.97 ± 0.95 | −1.81 |
| M4·P4 | 5 | 8 | 0.00391 | 0.00781 | 83 | −2.74 ± 1.27 | −2.35 |
| M4·P5 | 5 | 8 | 0.00781 | 0.0156 | 52 | −2.85 ± 2.05 | −2.91 |
| M4·P6 | 5 | 8 | 0.0156 | 0.0312 | 42 | −4.44 ± 1.18 | −3.68 |
| M4·P7 | 5 | 8 | 0.0312 | 0.0625 | 45 | −5.65 ± 0.97 | −4.63 |
| M4·P8 | 5 | 8 | 0.0625 | 0.125 | 46 | −6.35 ± 1.31 | −5.86 |
| M4·P9 | 5 | 8 | 0.125 | 0.25 | 27 | −6.47 ± 1.79 | −7.44 |
| M4·P10 | 5 | 8 | 0.25 | 0.5 | 24 | −9.01 ± 1.48 | −9.75 |
| M4·P11 | 5 | 8 | 0.5 | 1 | 27 | −13.03 ± 1.45 | −12.55 |
| M4·P12 | 5 | 8 | 1 | 1 | 49 | −16.48 ± 1.27 | −15.36 |
| M5·P4 | 9 | 16 | 0.00391 | 0.00781 | 40 | −3.76 ± 1.14 | −2.43 |
| M5·P5 | 9 | 16 | 0.00781 | 0.0156 | 24 | −3.97 ± 1.03 | −2.99 |
| M5·P6 | 9 | 16 | 0.0156 | 0.0312 | 44 | −4.64 ± 1.17 | −3.76 |
| M5·P7 | 9 | 16 | 0.0312 | 0.0625 | 48 | −4.44 ± 1.27 | −4.71 |
| M5·P8 | 9 | 16 | 0.0625 | 0.125 | 56 | −6.86 ± 1.22 | −5.94 |
| M5·P9 | 9 | 16 | 0.125 | 0.25 | 56 | −5.95 ± 1.38 | −7.52 |
| M5·P10 | 9 | 16 | 0.25 | 0.5 | 27 | −10.43 ± 1.35 | −9.83 |
| M5·P11 | 9 | 16 | 0.5 | 1 | 27 | −12.69 ± 1.31 | −12.63 |
| M5·P12 | 9 | 16 | 1 | 1 | 36 | −17.39 ± 1.27 | −15.44 |
| M6·P5 | 17 | 32 | 0.00781 | 0.0156 | 40 | −1.63 ± 1.41 | −3.06 |
| M6·P6 | 17 | 32 | 0.0156 | 0.0312 | 40 | −5.52 ± 1.19 | −3.83 |
| M6·P7 | 17 | 32 | 0.0312 | 0.0625 | 42 | −5.77 ± 1.22 | −4.78 |
| M6·P8 | 17 | 32 | 0.0625 | 0.125 | 42 | −7.14 ± 1.35 | −6.01 |
| M6·P9 | 17 | 32 | 0.125 | 0.25 | 59 | −7.41 ± 1.46 | −7.60 |
| M6·P10 | 17 | 32 | 0.25 | 0.5 | 68 | −10.11 ± 1.38 | −9.91 |
| M6·P11 | 17 | 32 | 0.5 | 1 | 71 | −12.27 ± 1.58 | −12.70 |
| M6·P12 | 17 | 32 | 1 | 1 | 47 | −15.98 ± 1.32 | −15.51 |
| M7·P6 | 33 | 64 | 0.0156 | 0.0312 | 45 | −4.40 ± 1.62 | −3.90 |
| M7·P7 | 33 | 64 | 0.0312 | 0.0625 | 56 | −5.18 ± 1.34 | −4.85 |
| M7·P8 | 33 | 64 | 0.0625 | 0.125 | 72 | −6.83 ± 1.14 | −6.08 |
| M7·P9 | 33 | 64 | 0.125 | 0.25 | 52 | −8.11 ± 1.23 | −7.67 |
| M7·P10 | 33 | 64 | 0.25 | 0.5 | 55 | −8.89 ± 1.35 | −9.98 |
| M7·P11 | 33 | 64 | 0.5 | 1 | 117 | −11.39 ± 1.31 | −12.77 |
| M7·P12 | 33 | 64 | 1 | 1 | 42 | −14.33 ± 1.38 | −15.58 |
| M8·P7 | 65 | 128 | 0.0312 | 0.0625 | 53 | −5.76 ± 1.29 | −4.92 |
| M8·P8 | 65 | 128 | 0.0625 | 0.125 | 62 | −6.24 ± 1.21 | −6.16 |
| M8·P9 | 65 | 128 | 0.125 | 0.25 | 52 | −7.83 ± 1.53 | −7.74 |
| M8·P10 | 65 | 128 | 0.25 | 0.5 | 54 | −9.62 ± 1.72 | −10.05 |
| M8·P11 | 65 | 128 | 0.5 | 1 | 98 | −12.40 ± 1.39 | −12.85 |
| M8·P12 | 65 | 128 | 1 | 1 | 40 | −14.36 ± 1.28 | −15.65 |
| M9·P9 | 129 | 256 | 0.125 | 0.25 | 36 | −7.36 ± 1.54 | −7.82 |
| M9·P10 | 129 | 256 | 0.25 | 0.5 | 67 | −9.58 ± 1.45 | −10.13 |
| M9·P11 | 129 | 256 | 0.5 | 1 | 77 | −11.09 ± 1.64 | −12.92 |
| M9·P12 | 129 | 256 | 1 | 1 | 28 | −15.03 ± 1.46 | −15.73 |
| M10·P10 | 257 | 512 | 0.25 | 0.5 | 80 | −9.08 ± 1.17 | −10.20 |
| M10·P11 | 257 | 512 | 0.5 | 1 | 129 | −10.78 ± 1.28 | −13.00 |
| M10·P12 | 257 | 512 | 1 | 1 | 35 | −15.12 ± 1.59 | −15.80 |

#### The plateaus of the slices of the number of rules

| Slice | Rules from | Rules to | Cells | Level ± half-width | Law | Note |
|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 9 | −0.60 ± 0.28 | 0.00 |  |
| 2 | 2 | 2 | 10 | 0.87 ± 0.34 | −0.08 |  |
| 3 | 3 | 4 | 11 | 0.35 ± 0.33 | −0.14 |  |
| 4 | 5 | 8 | 10 | −0.61 ± 0.34 | −0.21 |  |
| 5 | 9 | 16 | 9 | −0.83 ± 0.34 | −0.29 |  |
| 6 | 17 | 32 | 8 | −0.69 ± 0.41 | −0.36 |  |
| 7 | 33 | 64 | 7 | −0.15 ± 0.43 | −0.43 |  |
| 8 | 65 | 128 | 6 | −0.29 ± 0.49 | −0.50 |  |
| 9 | 129 | 256 | 4 | — | — | not determined: all cells on the slope: the level of the slice is not seen |
| 10 | 257 | 512 | 3 | — | — | not determined: all cells on the slope: the level of the slice is not seen |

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
| Variance of the request shift, mean over the requests | 10.11 ± 1.57 |
| Requests | 4,391 |
| Trials | 3,579,363 |
| Failures | 857,586 |
| Parameters | 123 |
| Removed bins | V1·S1, V1·S2, V2·S1, V2·S2, V2·S3, V3·S1, V3·S2, V3·S3, V4·S1, V4·S2 |

### The variance of the request shift

The variance of the shift depends on the load:

$$\ln\sigma_j = z_j\cdot\gamma$$

- $\sigma_j$ — the standard deviation of the shift of the request $j$;
- $z_j$ — the row of the groups of the load of the request: its text length, density and number of rules;
- $\gamma$ — the parameters of the groups.

It has 28 parameters more than one variance, and $2\,\Delta\ln L$ = 1565.6. The variance of the table above is the mean over the requests. A group is taken with the other two axes averaged over the requests.

| Axis | Group | From | To | Share of the requests | $\sigma^2$ |
|---|---|---|---|---|---|
| text length, words | 1 | 41 | 320 | 0.07 | 5.50 ± 2.57 |
| text length, words | 2 | 321 | 640 | 0.08 | 3.09 ± 0.81 |
| text length, words | 3 | 641 | 1,280 | 0.07 | 3.99 ± 1.04 |
| text length, words | 4 | 1,281 | 2,560 | 0.10 | 2.70 ± 0.61 |
| text length, words | 5 | 2,561 | 5,120 | 0.11 | 3.50 ± 0.67 |
| text length, words | 6 | 5,121 | 10,240 | 0.18 | 3.59 ± 0.62 |
| text length, words | 7 | 10,241 | 20,480 | 0.13 | 3.88 ± 0.89 |
| text length, words | 8 | 20,481 | 40,960 | 0.16 | 4.24 ± 0.89 |
| text length, words | 9 | 40,961 | 81,920 | 0.11 | 4.30 ± 0.94 |
| density | 1 | 0.000488 | 0.000977 | 0.03 | 4.90 ± 3.22 |
| density | 2 | 0.000977 | 0.00195 | 0.04 | 1.45 ± 0.66 |
| density | 3 | 0.00195 | 0.00391 | 0.09 | 3.26 ± 1.22 |
| density | 4 | 0.00391 | 0.00781 | 0.09 | 2.00 ± 0.54 |
| density | 5 | 0.00781 | 0.0156 | 0.06 | 2.07 ± 0.62 |
| density | 6 | 0.0156 | 0.0312 | 0.07 | 3.03 ± 0.81 |
| density | 7 | 0.0312 | 0.0625 | 0.09 | 3.50 ± 0.78 |
| density | 8 | 0.0625 | 0.125 | 0.09 | 4.33 ± 0.95 |
| density | 9 | 0.125 | 0.25 | 0.10 | 4.21 ± 1.16 |
| density | 10 | 0.25 | 0.5 | 0.12 | 4.84 ± 0.98 |
| density | 11 | 0.5 | 1 | 0.14 | 5.01 ± 1.16 |
| density | 12 | 1 | 1 | 0.08 | 7.71 ± 1.71 |
| number of rules | 1 | 1 | 1 | 0.16 | 18.14 ± 4.87 |
| number of rules | 2 | 2 | 2 | 0.12 | 21.65 ± 4.64 |
| number of rules | 3 | 3 | 4 | 0.13 | 11.16 ± 2.40 |
| number of rules | 4 | 5 | 8 | 0.13 | 7.39 ± 1.47 |
| number of rules | 5 | 9 | 16 | 0.08 | 4.26 ± 1.11 |
| number of rules | 6 | 17 | 32 | 0.09 | 1.71 ± 0.60 |
| number of rules | 7 | 33 | 64 | 0.10 | 0.38 ± 0.09 |
| number of rules | 8 | 65 | 128 | 0.08 | 0.28 ± 0.07 |
| number of rules | 9 | 129 | 256 | 0.05 | 0.64 ± 0.31 |
| number of rules | 10 | 257 | 512 | 0.06 | 0.64 ± 0.21 |

The approximations through the groups, by the residuals in $\ln\sigma^2$, serve the eye.

| Axis | Approximation | Parameters | $\chi^2$ |
|---|---|---|---|
| text length, words | $a + b\,\log_2 v$ | $a$ = 2.36, $b$ = 0.10 | 13.3 over 9 groups |
| density | $a + b\,\log_2 p$ | $a$ = 5.44, $b$ = 0.37 | 39.1 over 12 groups |
| number of rules | $c + \frac{A}{1 + m/m_0}$ | $c$ = 0.18, $A$ = 111.16, $m_0$ = 0.34 | 139.4 over 10 groups |

### The laws

**The law of the length slices.** A binary exponential, chosen by the smallest QAIC among 3 forms; $\chi^2 = 60.0$ over 93 cells.

$$\eta_v(\ell) = \mu - A\cdot 2^{\gamma \ell}$$

- $\eta_v(\ell)$ — the logit of a success of a rule word on its place in the slice of a text length;
- $\ell = \log_2 s$ — the binary logarithm of the word number $s$ in the answer;
- $\mu$ — the own level of the slice, the plateau of its curve at $s \to 0$, in the table of the slices.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $A$ | the amplitude of the change | 2.54 ± 2.37 |
| $\gamma$ | the exponent of the change per unit of the abscissa | 0.06 ± 0.04 |

**The law of the levels of the slices.** A line, chosen by the smallest QAIC among 3 forms; $\chi^2 = 2.6$ over 10 slices.

$$\mu(u) = a + b\,u$$

- $\mu(u)$ — the level of the slices;
- $u = \log_2(v/20)$ — the binary logarithm of the text length $v$ counted from 20 words.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $a$ | the value of the law at the zero of the abscissa | 18.41 ± 2.74 |
| $b$ | the slope | −0.26 ± 0.11 |

**The law of the density.** A two-slope hyperbola, chosen by the smallest QAIC among 4 forms; $\chi^2 = 10.8$ over 11 bins.

$$P(x) = \mu + \beta\,(x - x_*) + \frac{\kappa}{2}\left[(x - x_*) + \sqrt{(x - x_*)^2 + \omega^2}\,\right]$$

- $P(x)$ — the contribution of the density to the logit of a success;
- $x = \log_2(p/2^{-10})$ — the binary logarithm of the density $p = m/D$ counted from $2^{-10}$.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $\mu$ | the level at the crossing of the asymptotes | −1.01 ± 0.28 |
| $\kappa$ | the change of the slope at the corner | −0.82 ± 0.15 |
| $x_*$ | the abscissa of the corner | 5.38 ± 0.42 |
| $\omega$ | the width of the corner | 0.18 ± 0.59 |
| $\beta$ | the slope of the left asymptote | 1.18 ± 0.14 |

**The law of the number of rules.** A line, chosen by the smallest QAIC among 3 forms; $\chi^2 = 14.3$ over 9 bins.

$$M(x) = a + b\,x$$

- $M(x)$ — the contribution of the number of rules to the logit of a success;
- $x = \log_2 m$ — the binary logarithm of the number of rules $m$.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $a$ | the value of the law at the zero of the abscissa | −1.50 ± 0.86 |
| $b$ | the slope | −1.03 ± 0.07 |

**The law of the rule number.** A slanted hyperbola, chosen by the smallest QAIC among 3 forms; $\chi^2 = 6.8$ over 9 bins.

$$R(x) = \mu + \frac{\kappa}{2}\left[(x - x_*) + \sqrt{(x - x_*)^2 + \omega^2}\,\right]$$

- $R(x)$ — the contribution of the rule number to the logit of a success;
- $x = \log_2 r$ — the binary logarithm of the number $r$ of the rule in the list.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $\mu$ | the level | −0.97 ± 0.57 |
| $\kappa$ | the slope of the falling asymptote | −0.70 ± 0.04 |
| $x_*$ | the abscissa of the corner | 4.40 ± 0.16 |
| $\omega$ | the width of the corner | 0.26 ± 0.49 |

### The level

$$\alpha = \mu_0 + \mu_P + \lambda_M + \lambda_R$$

- $\alpha$ — the level of the quantity, the logit at the zero point of the loads;
- $\mu_0$ — the law of the levels of the slices at 20 words;
- $\mu_P$ — the law of the density at $p = 2^{-10}$;
- $\lambda_M$ — the law of the number of rules at one rule;
- $\lambda_R$ — the law of the rule number at the first rule of the list.

| Term | Value ± half-width |
|---|---|
| $\alpha$ | 8.60 ± 2.73 |
| $\mu_0$ | 18.41 ± 2.74 |
| $\mu_P$ | −7.34 ± 0.52 |
| $\lambda_M$ | −1.50 ± 0.86 |
| $\lambda_R$ | −0.97 ± 0.57 |

### The capacities

| Capacity | q | By the law | By the bins |
|---|---|---|---|
| instruction capacity, rules | 0.5 | 32.4 (26.1–40.3) | 25.2 |
| fatigue capacity, words | 0.5 | 1.8·10⁵ (69,417–4.5·10⁵), continuation of the law | - |

The instruction capacity is the number of rules at which the price of the list of rules, the number of rules and the rule numbers together, spends the level. The fatigue capacity is the word at which the full law of the length grid spends it, on a text of the same length.

### The bins after the correction

#### The cells of the length grid

| Cell | Text from | Text to | Word from | Word to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|---|---|
| V1·S1 | 1 | 20 | 1 | 10 | 9 | excluded | — |
| V1·S2 | 1 | 20 | 11 | 20 | 9 | excluded | — |
| V2·S1 | 21 | 40 | 1 | 10 | 16 | excluded | — |
| V2·S2 | 21 | 40 | 11 | 20 | 21 | excluded | — |
| V2·S3 | 21 | 40 | 21 | 40 | 21 | excluded | — |
| V3·S1 | 41 | 80 | 1 | 10 | 34 | excluded | — |
| V3·S2 | 41 | 80 | 11 | 20 | 33 | excluded | — |
| V3·S3 | 41 | 80 | 21 | 40 | 37 | excluded | — |
| V3·S4 | 41 | 80 | 41 | 80 | 37 | −4.20 ± 5.68 | −3.75 |
| V4·S1 | 81 | 160 | 1 | 10 | 63 | excluded | — |
| V4·S2 | 81 | 160 | 11 | 20 | 63 | excluded | — |
| V4·S3 | 81 | 160 | 21 | 40 | 67 | −2.38 ± 3.61 | −1.96 |
| V4·S4 | 81 | 160 | 41 | 80 | 72 | −1.79 ± 3.01 | −2.09 |
| V4·S5 | 81 | 160 | 81 | 160 | 72 | −2.30 ± 2.98 | −2.22 |
| V5·S1 | 161 | 320 | 1 | 10 | 160 | −3.73 ± 2.45 | −3.66 |
| V5·S2 | 161 | 320 | 11 | 20 | 169 | −3.29 ± 2.50 | −3.87 |
| V5·S3 | 161 | 320 | 21 | 40 | 175 | −3.87 ± 2.74 | −3.99 |
| V5·S4 | 161 | 320 | 41 | 80 | 180 | −4.48 ± 2.59 | −4.12 |
| V5·S5 | 161 | 320 | 81 | 160 | 184 | −4.37 ± 2.59 | −4.25 |
| V5·S6 | 161 | 320 | 161 | 320 | 184 | −4.26 ± 2.73 | −4.39 |
| V6·S1 | 321 | 640 | 1 | 10 | 319 | −4.60 ± 2.54 | −4.46 |
| V6·S2 | 321 | 640 | 11 | 20 | 323 | −4.13 ± 2.60 | −4.67 |
| V6·S3 | 321 | 640 | 21 | 40 | 349 | −4.30 ± 2.64 | −4.79 |
| V6·S4 | 321 | 640 | 41 | 80 | 359 | −4.93 ± 2.69 | −4.92 |
| V6·S5 | 321 | 640 | 81 | 160 | 363 | −5.29 ± 2.67 | −5.05 |
| V6·S6 | 321 | 640 | 161 | 320 | 366 | −5.42 ± 2.67 | −5.19 |
| V6·S7 | 321 | 640 | 321 | 640 | 367 | −5.50 ± 2.67 | −5.33 |
| V7·S1 | 641 | 1,280 | 1 | 10 | 240 | −5.26 ± 2.57 | −4.75 |
| V7·S2 | 641 | 1,280 | 11 | 20 | 229 | −4.36 ± 2.62 | −4.96 |
| V7·S3 | 641 | 1,280 | 21 | 40 | 254 | −4.62 ± 2.65 | −5.08 |
| V7·S4 | 641 | 1,280 | 41 | 80 | 275 | −4.92 ± 2.65 | −5.21 |
| V7·S5 | 641 | 1,280 | 81 | 160 | 280 | −5.34 ± 2.66 | −5.34 |
| V7·S6 | 641 | 1,280 | 161 | 320 | 288 | −5.60 ± 2.67 | −5.48 |
| V7·S7 | 641 | 1,280 | 321 | 640 | 290 | −5.84 ± 2.66 | −5.63 |
| V7·S8 | 641 | 1,280 | 641 | 1,280 | 289 | −6.16 ± 2.67 | −5.77 |
| V8·S1 | 1,281 | 2,560 | 1 | 10 | 316 | −6.02 ± 2.60 | −5.38 |
| V8·S2 | 1,281 | 2,560 | 11 | 20 | 320 | −5.34 ± 2.62 | −5.59 |
| V8·S3 | 1,281 | 2,560 | 21 | 40 | 336 | −5.31 ± 2.64 | −5.71 |
| V8·S4 | 1,281 | 2,560 | 41 | 80 | 360 | −5.48 ± 2.65 | −5.83 |
| V8·S5 | 1,281 | 2,560 | 81 | 160 | 392 | −5.75 ± 2.66 | −5.97 |
| V8·S6 | 1,281 | 2,560 | 161 | 320 | 405 | −6.05 ± 2.66 | −6.11 |
| V8·S7 | 1,281 | 2,560 | 321 | 640 | 415 | −6.46 ± 2.66 | −6.25 |
| V8·S8 | 1,281 | 2,560 | 641 | 1,280 | 410 | −6.64 ± 2.66 | −6.40 |
| V8·S9 | 1,281 | 2,560 | 1,281 | 2,560 | 388 | −6.71 ± 2.66 | −6.55 |
| V9·S1 | 2,561 | 5,120 | 1 | 10 | 325 | −5.89 ± 2.62 | −5.44 |
| V9·S2 | 2,561 | 5,120 | 11 | 20 | 327 | −5.49 ± 2.63 | −5.64 |
| V9·S3 | 2,561 | 5,120 | 21 | 40 | 364 | −5.44 ± 2.65 | −5.76 |
| V9·S4 | 2,561 | 5,120 | 41 | 80 | 381 | −5.52 ± 2.65 | −5.89 |
| V9·S5 | 2,561 | 5,120 | 81 | 160 | 422 | −5.66 ± 2.67 | −6.02 |
| V9·S6 | 2,561 | 5,120 | 161 | 320 | 438 | −6.04 ± 2.67 | −6.16 |
| V9·S7 | 2,561 | 5,120 | 321 | 640 | 462 | −6.52 ± 2.67 | −6.30 |
| V9·S8 | 2,561 | 5,120 | 641 | 1,280 | 462 | −6.75 ± 2.67 | −6.45 |
| V9·S9 | 2,561 | 5,120 | 1,281 | 2,560 | 446 | −6.84 ± 2.67 | −6.61 |
| V9·S10 | 2,561 | 5,120 | 2,561 | 5,120 | 425 | −6.86 ± 2.67 | −6.77 |
| V10·S1 | 5,121 | 10,240 | 1 | 10 | 300 | −5.90 ± 2.59 | −5.35 |
| V10·S2 | 5,121 | 10,240 | 11 | 20 | 284 | −5.60 ± 2.61 | −5.55 |
| V10·S3 | 5,121 | 10,240 | 21 | 40 | 347 | −5.38 ± 2.62 | −5.67 |
| V10·S4 | 5,121 | 10,240 | 41 | 80 | 400 | −5.50 ± 2.65 | −5.80 |
| V10·S5 | 5,121 | 10,240 | 81 | 160 | 462 | −5.51 ± 2.67 | −5.93 |
| V10·S6 | 5,121 | 10,240 | 161 | 320 | 561 | −5.85 ± 2.68 | −6.07 |
| V10·S7 | 5,121 | 10,240 | 321 | 640 | 636 | −6.41 ± 2.67 | −6.21 |
| V10·S8 | 5,121 | 10,240 | 641 | 1,280 | 689 | −6.63 ± 2.67 | −6.36 |
| V10·S9 | 5,121 | 10,240 | 1,281 | 2,560 | 724 | −6.71 ± 2.67 | −6.52 |
| V10·S10 | 5,121 | 10,240 | 2,561 | 5,120 | 731 | −6.72 ± 2.67 | −6.68 |
| V10·S11 | 5,121 | 10,240 | 5,121 | 10,240 | 709 | −6.79 ± 2.67 | −6.84 |
| V11·S1 | 10,241 | 20,480 | 1 | 10 | 242 | −5.59 ± 2.62 | −5.19 |
| V11·S2 | 10,241 | 20,480 | 11 | 20 | 242 | −5.64 ± 2.65 | −5.40 |
| V11·S3 | 10,241 | 20,480 | 21 | 40 | 280 | −5.40 ± 2.66 | −5.52 |
| V11·S4 | 10,241 | 20,480 | 41 | 80 | 330 | −5.38 ± 2.67 | −5.65 |
| V11·S5 | 10,241 | 20,480 | 81 | 160 | 381 | −5.25 ± 2.67 | −5.78 |
| V11·S6 | 10,241 | 20,480 | 161 | 320 | 419 | −5.57 ± 2.68 | −5.92 |
| V11·S7 | 10,241 | 20,480 | 321 | 640 | 437 | −6.28 ± 2.67 | −6.06 |
| V11·S8 | 10,241 | 20,480 | 641 | 1,280 | 506 | −6.55 ± 2.67 | −6.21 |
| V11·S9 | 10,241 | 20,480 | 1,281 | 2,560 | 520 | −6.65 ± 2.67 | −6.37 |
| V11·S10 | 10,241 | 20,480 | 2,561 | 5,120 | 541 | −6.67 ± 2.67 | −6.53 |
| V11·S11 | 10,241 | 20,480 | 5,121 | 10,240 | 534 | −6.63 ± 2.67 | −6.70 |
| V11·S12 | 10,241 | 20,480 | 10,241 | 20,480 | 497 | −6.66 ± 2.67 | −6.87 |
| V12·S1 | 20,481 | 40,960 | 1 | 10 | 234 | −5.81 ± 2.63 | −5.17 |
| V12·S2 | 20,481 | 40,960 | 11 | 20 | 223 | −5.57 ± 2.69 | −5.38 |
| V12·S3 | 20,481 | 40,960 | 21 | 40 | 325 | −5.50 ± 2.68 | −5.50 |
| V12·S4 | 20,481 | 40,960 | 41 | 80 | 414 | −5.39 ± 2.68 | −5.63 |
| V12·S5 | 20,481 | 40,960 | 81 | 160 | 478 | −5.25 ± 2.69 | −5.76 |
| V12·S6 | 20,481 | 40,960 | 161 | 320 | 540 | −5.57 ± 2.69 | −5.90 |
| V12·S7 | 20,481 | 40,960 | 321 | 640 | 602 | −6.23 ± 2.68 | −6.04 |
| V12·S8 | 20,481 | 40,960 | 641 | 1,280 | 653 | −6.54 ± 2.68 | −6.19 |
| V12·S9 | 20,481 | 40,960 | 1,281 | 2,560 | 669 | −6.66 ± 2.67 | −6.35 |
| V12·S10 | 20,481 | 40,960 | 2,561 | 5,120 | 674 | −6.66 ± 2.67 | −6.51 |
| V12·S11 | 20,481 | 40,960 | 5,121 | 10,240 | 654 | −6.63 ± 2.67 | −6.68 |
| V12·S12 | 20,481 | 40,960 | 10,241 | 20,480 | 637 | −6.62 ± 2.67 | −6.86 |
| V12·S13 | 20,481 | 40,960 | 20,481 | 40,960 | 617 | −6.67 ± 2.67 | −7.03 |
| V13·S1 | 40,961 | 81,920 | 1 | 10 | 96 | −5.31 ± 2.65 | −5.17 |
| V13·S2 | 40,961 | 81,920 | 11 | 20 | 94 | −6.08 ± 2.76 | −5.36 |
| V13·S3 | 40,961 | 81,920 | 21 | 40 | 125 | −5.02 ± 2.77 | −5.48 |
| V13·S4 | 40,961 | 81,920 | 41 | 80 | 246 | −5.57 ± 2.76 | −5.61 |
| V13·S5 | 40,961 | 81,920 | 81 | 160 | 273 | −5.45 ± 2.77 | −5.74 |
| V13·S6 | 40,961 | 81,920 | 161 | 320 | 346 | −5.32 ± 2.73 | −5.88 |
| V13·S7 | 40,961 | 81,920 | 321 | 640 | 399 | −6.13 ± 2.70 | −6.02 |
| V13·S8 | 40,961 | 81,920 | 641 | 1,280 | 430 | −6.59 ± 2.68 | −6.18 |
| V13·S9 | 40,961 | 81,920 | 1,281 | 2,560 | 454 | −6.76 ± 2.68 | −6.33 |
| V13·S10 | 40,961 | 81,920 | 2,561 | 5,120 | 474 | −6.74 ± 2.68 | −6.50 |
| V13·S11 | 40,961 | 81,920 | 5,121 | 10,240 | 475 | −6.76 ± 2.68 | −6.67 |
| V13·S12 | 40,961 | 81,920 | 10,241 | 20,480 | 471 | −6.74 ± 2.68 | −6.85 |
| V13·S13 | 40,961 | 81,920 | 20,481 | 40,960 | 465 | −6.77 ± 2.68 | −7.03 |
| V13·S14 | 40,961 | 81,920 | 40,961 | 81,920 | 422 | −6.82 ± 2.68 | −7.18 |

#### The levels of the length slices

| Slice | Text, words from | Text, words to | Cells | Level ± half-width | Law | Note |
|---|---|---|---|---|---|---|
| 1 | 41 | 80 | 1 | — | — | not determined: fewer than two cells |
| 2 | 81 | 160 | 3 | 1.13 ± 3.20 | −0.78 |  |
| 3 | 161 | 320 | 6 | −0.90 ± 2.70 | −1.03 |  |
| 4 | 321 | 640 | 7 | −1.70 ± 2.63 | −1.26 |  |
| 5 | 641 | 1,280 | 8 | −1.99 ± 2.63 | −1.53 |  |
| 6 | 1,281 | 2,560 | 9 | −2.61 ± 2.62 | −1.79 |  |
| 7 | 2,561 | 5,120 | 10 | −2.66 ± 2.62 | −2.04 |  |
| 8 | 5,121 | 10,240 | 11 | −2.57 ± 2.62 | −2.30 |  |
| 9 | 10,241 | 20,480 | 12 | −2.42 ± 2.62 | −2.56 |  |
| 10 | 20,481 | 40,960 | 13 | −2.40 ± 2.61 | −2.79 |  |
| 11 | 40,961 | 81,920 | 14 | −2.38 ± 2.60 | −3.04 |  |

#### The density

| Bin | Density from | Density to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 0.000488 | 0.000977 | 137 | 0.15 ± 0.70 | −0.97 |
| 2 | 0.000977 | 0.00195 | 163 | −0.25 ± 0.52 | 0.50 |
| 3 | 0.00195 | 0.00391 | 381 | 1.78 ± 0.45 | 1.75 |
| 4 | 0.00391 | 0.00781 | 381 | 2.78 ± 0.54 | 3.04 |
| 5 | 0.00781 | 0.0156 | 268 | 4.10 ± 0.60 | 4.10 |
| 6 | 0.0156 | 0.0312 | 309 | 5.36 ± 0.56 | 5.21 |
| 7 | 0.0312 | 0.0625 | 392 | 6.26 ± 0.52 | 6.27 |
| 8 | 0.0625 | 0.125 | 396 | 6.56 ± 0.51 | 6.64 |
| 9 | 0.125 | 0.25 | 452 | 7.14 ± 0.51 | 6.99 |
| 10 | 0.25 | 0.5 | 527 | 7.34 ± 0.52, reference | 7.36 |
| 11 | 0.5 | 1 | 633 | 7.56 ± 0.52 | 7.69 |
| 12 | 1 | 1 | 382 | 8.03 ± 0.55 | 7.95 |

#### The number of rules

| Bin | Rules from | Rules to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 1 | 1 | 708 | 1.50 ± 0.86, reference | 0.00 |
| 2 | 2 | 2 | 542 | 0.26 ± 0.40 | −1.03 |
| 3 | 3 | 4 | 577 | −1.39 ± 0.43 | −1.99 |
| 4 | 5 | 8 | 578 | −3.27 ± 0.43 | −2.97 |
| 5 | 9 | 16 | 358 | −4.57 ± 0.46 | −3.95 |
| 6 | 17 | 32 | 409 | −6.11 ± 0.48 | −4.92 |
| 7 | 33 | 64 | 438 | −6.97 ± 0.45 | −5.91 |
| 8 | 65 | 128 | 359 | −7.23 ± 0.46 | −6.87 |
| 9 | 129 | 256 | 208 | −7.37 ± 0.48 | −7.88 |
| 10 | 257 | 512 | 244 | −7.46 ± 0.50 | −8.77 |

#### The rule number

| Bin | Rule number from | Rule number to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 1 | 1 | 4,394 | 0.97 ± 0.57, reference | 0.00 |
| 2 | 2 | 2 | 3,688 | 0.43 ± 0.36 | −0.00 |
| 3 | 3 | 4 | 3,155 | −0.10 ± 0.15 | −0.00 |
| 4 | 5 | 8 | 2,591 | −0.15 ± 0.14 | −0.00 |
| 5 | 9 | 16 | 2,015 | 0.04 ± 0.13 | −0.01 |
| 6 | 17 | 32 | 1,657 | −0.17 ± 0.14 | −0.16 |
| 7 | 33 | 64 | 1,248 | −0.74 ± 0.12 | −0.80 |
| 8 | 65 | 128 | 810 | −1.47 ± 0.12 | −1.48 |
| 9 | 129 | 256 | 451 | −2.36 ± 0.13 | −2.18 |
| 10 | 257 | 512 | 244 | −2.67 ± 0.15 | −2.80 |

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
| Variance of the request shift, mean over the requests | 8.34 ± 1.55 |
| Requests | 3,930 |
| Trials | 61,774,452 |
| Failures | 118,755 |
| Parameters | 37 |
| Removed bins | text length 1, text length 2, text length 3, text length 4 |

### The variance of the request shift

The variance of the shift depends on the load:

$$\ln\sigma_j = z_j\cdot\gamma$$

- $\sigma_j$ — the standard deviation of the shift of the request $j$;
- $z_j$ — the row of the groups of the load of the request: its text length, density and number of rules;
- $\gamma$ — the parameters of the groups.

It has 25 parameters more than one variance, and $2\,\Delta\ln L$ = 823.4. The variance of the table above is the mean over the requests. A group is taken with the other two axes averaged over the requests.

| Axis | Group | From | To | Share of the requests | $\sigma^2$ |
|---|---|---|---|---|---|
| text length, words | 1 | 161 | 1,280 | 0.17 | 4.34 ± 1.90 |
| text length, words | 2 | 1,281 | 2,560 | 0.08 | 4.75 ± 2.10 |
| text length, words | 3 | 2,561 | 5,120 | 0.11 | 3.86 ± 0.93 |
| text length, words | 4 | 5,121 | 10,240 | 0.19 | 3.74 ± 0.68 |
| text length, words | 5 | 10,241 | 20,480 | 0.14 | 2.80 ± 0.51 |
| text length, words | 6 | 20,481 | 40,960 | 0.18 | 2.82 ± 0.50 |
| text length, words | 7 | 40,961 | 81,920 | 0.12 | 2.55 ± 0.58 |
| density | 1 | 0.000488 | 0.000977 | 0.03 | 1.47 ± 0.92 |
| density | 2 | 0.000977 | 0.00195 | 0.04 | 1.35 ± 0.55 |
| density | 3 | 0.00195 | 0.00391 | 0.10 | 1.76 ± 0.52 |
| density | 4 | 0.00391 | 0.00781 | 0.10 | 1.85 ± 0.50 |
| density | 5 | 0.00781 | 0.0156 | 0.07 | 2.86 ± 0.95 |
| density | 6 | 0.0156 | 0.0312 | 0.08 | 3.33 ± 0.92 |
| density | 7 | 0.0312 | 0.0625 | 0.10 | 2.34 ± 0.62 |
| density | 8 | 0.0625 | 0.125 | 0.10 | 3.14 ± 0.75 |
| density | 9 | 0.125 | 0.25 | 0.11 | 4.68 ± 1.12 |
| density | 10 | 0.25 | 0.5 | 0.13 | 5.66 ± 1.33 |
| density | 11 | 0.5 | 1 | 0.15 | 9.41 ± 2.38 |
| number of rules | 1 | 1 | 1 | 0.17 | 19.64 ± 5.70 |
| number of rules | 2 | 2 | 2 | 0.13 | 11.57 ± 2.77 |
| number of rules | 3 | 3 | 4 | 0.11 | 6.61 ± 1.37 |
| number of rules | 4 | 5 | 8 | 0.13 | 5.51 ± 1.24 |
| number of rules | 5 | 9 | 16 | 0.08 | 2.73 ± 0.74 |
| number of rules | 6 | 17 | 32 | 0.09 | 1.29 ± 0.41 |
| number of rules | 7 | 33 | 64 | 0.10 | 0.78 ± 0.22 |
| number of rules | 8 | 65 | 128 | 0.08 | 0.72 ± 0.23 |
| number of rules | 9 | 129 | 256 | 0.05 | 0.36 ± 0.16 |
| number of rules | 10 | 257 | 512 | 0.05 | 0.37 ± 0.14 |

The approximations through the groups, by the residuals in $\ln\sigma^2$, serve the eye.

| Axis | Approximation | Parameters | $\chi^2$ |
|---|---|---|---|
| text length, words | $c + \frac{A}{1 + v/v_0}$ | $c$ = 2.21, $A$ = 2.69, $v_0$ = 8002.17 | 2.0 over 7 groups |
| density | $a + b\,\log_2 p$ | $a$ = 5.72, $b$ = 0.45 | 39.7 over 11 groups |
| number of rules | $c + \frac{A}{1 + m/m_0}$ | $c$ = 0.28, $A$ = 44.70, $m_0$ = 0.69 | 7.4 over 10 groups |

### The laws

The laws run through the bins without the poorly determined ones; a bin weighs $1/(\sigma_i^2 + \tau^2)$, its own variance and the scatter of the bins around the law, and the errors are carried by the full covariance of the bins.

**The law of the length.** A line, chosen by the smallest QAIC among 3 forms; $\chi^2 = 8.4$ over 9 bins.

$$V(u) = a + b\,u$$

- $V(u)$ — the contribution of the text length to the logit of no misfire;
- $u = \log_2(v/20)$ — the binary logarithm of the text length $v$ counted from 20 words.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $a$ | the value of the law at the zero of the abscissa | 18.50 ± 1.07 |
| $b$ | the slope | −0.49 ± 0.09 |

**The law of the share of the answer.** An exponential, chosen by the smallest QAIC among 2 forms; $\chi^2 = 4.7$ over 9 bins.

$$Q(q) = c + A\,e^{-q/\tau}$$

- $Q(q)$ — the contribution of the share of the answer to the logit of no misfire;
- $q = s/v$ — the share of the answer already written.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $c$ | the level far from the zero of the abscissa | −0.19 ± 0.15 |
| $A$ | the change from the zero of the abscissa | 1.39 ± 0.13 |
| $\tau$ | the length of the decay | 0.50 ± 0.15 |

A fall of 1.20 over the whole answer.

**The law of the density.** A line, chosen by the smallest QAIC among 4 forms; $\chi^2 = 7.2$ over 10 bins.

$$P(x) = a + b\,x$$

- $P(x)$ — the contribution of the density to the logit of no misfire;
- $x = \log_2(p/2^{-10})$ — the binary logarithm of the density $p = m/D$ counted from $2^{-10}$, and $p$ the density itself.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $a$ | the value of the law at the zero of the abscissa | −1.78 ± 0.50 |
| $b$ | the slope | 0.19 ± 0.06 |

**The law of the number of rules.** A line, chosen by the smallest QAIC among 3 forms; $\chi^2 = 13.2$ over 9 bins.

$$M(x) = a + b\,x$$

- $M(x)$ — the contribution of the number of rules to the logit of no misfire;
- $x = \log_2 m$ — the binary logarithm of the number of rules $m$.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $a$ | the value of the law at the zero of the abscissa | −2.18 ± 0.81 |
| $b$ | the slope | −0.91 ± 0.06 |

### The level

$$\alpha_F = V(20) + Q(0) + \delta_P + M(1)$$

- $\alpha_F$ — the level of the quantity, the logit at the zero point of the loads;
- $V(20)$ — the law of the length at 20 words;
- $Q(0)$ — the law of the share of the answer at its start;
- $\delta_P$ — the maximum of the law of the density;
- $M(1)$ — the law of the number of rules at one rule.

| Term | Value ± half-width |
|---|---|
| $\alpha_F$ | 17.60 ± 0.97 |
| $V(20)$ | 18.50 ± 1.07 |
| $Q(0)$ | 1.20 ± 0.12 |
| $\delta_P$ | 0.08 ± 0.29 |
| $M(1)$ | −2.18 ± 0.81 |

The maximum of the law of the density stands at the density 1.0000. The edge of the measured area: 512 rules and 81,920 words.

### The capacities

| Capacity | q | By the law | By the bins |
|---|---|---|---|
| instruction capacity, rules | 0.5 | 7.0·10⁵ (2.9·10⁵–1.7·10⁶), continuation of the law | at least 512, reserve left 10.54 |
| fatigue capacity, words | 0.5 | 3.0·10¹¹ (1.3·10¹⁰–6.9·10¹²), continuation of the law | - |

The instruction capacity is the number of rules at the zero point. The fatigue capacity is the number of the last word of a text of the same length at the zero point.

### The bins after the correction

#### The text length

| Bin | Text, words from | Text, words to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 1 | 20 | 6 | excluded | — |
| 2 | 21 | 40 | 15 | excluded | — |
| 3 | 41 | 80 | 27 | excluded | — |
| 4 | 81 | 160 | 60 | excluded | — |
| 5 | 161 | 320 | 149 | −2.19 ± 1.85 | −1.92 |
| 6 | 321 | 640 | 272 | −1.90 ± 0.79 | −2.40 |
| 7 | 641 | 1,280 | 237 | −2.17 ± 0.74 | −2.88 |
| 8 | 1,281 | 2,560 | 317 | −3.09 ± 0.82 | −3.36 |
| 9 | 2,561 | 5,120 | 438 | −3.99 ± 0.82 | −3.84 |
| 10 | 5,121 | 10,240 | 766 | −4.48 ± 0.85 | −4.32 |
| 11 | 10,241 | 20,480 | 564 | −4.96 ± 0.88 | −4.79 |
| 12 | 20,481 | 40,960 | 700 | −5.28 ± 0.90 | −5.23 |
| 13 | 40,961 | 81,920 | 487 | −5.39 ± 0.94 | −5.68 |

#### The share of the answer

| Bin | Share from | Share to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 0 | 0.1 | 3,998 | −0.07 ± 0.06 | −0.13 |
| 2 | 0.1 | 0.2 | 3,936 | −0.36 ± 0.09 | −0.36 |
| 3 | 0.2 | 0.3 | 3,880 | −0.56 ± 0.10 | −0.54 |
| 4 | 0.3 | 0.4 | 3,823 | −0.70 ± 0.11 | −0.70 |
| 5 | 0.4 | 0.5 | 3,760 | −0.80 ± 0.13 | −0.82 |
| 6 | 0.5 | 0.6 | 3,717 | −0.93 ± 0.13 | −0.92 |
| 7 | 0.6 | 0.7 | 3,638 | −1.00 ± 0.12 | −1.01 |
| 8 | 0.7 | 0.8 | 3,575 | −1.09 ± 0.11 | −1.08 |
| 9 | 0.8 | 0.9 | 3,514 | −1.13 ± 0.11 | −1.13 |
| 10 | 0.9 | 1 | 3,506 | −1.20 ± 0.12, reference | −1.18 |

#### The density

| Bin | Density from | Density to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 0.000488 | 0.000977 | 137 | −2.14 ± 1.57 | −2.01 |
| 2 | 0.000977 | 0.00195 | 163 | −1.98 ± 0.80 | −1.79 |
| 3 | 0.00195 | 0.00391 | 381 | −1.90 ± 0.64 | −1.59 |
| 4 | 0.00391 | 0.00781 | 381 | −1.39 ± 0.52 | −1.39 |
| 5 | 0.00781 | 0.0156 | 268 | −0.91 ± 0.46 | −1.22 |
| 6 | 0.0156 | 0.0312 | 309 | −0.76 ± 0.36 | −1.05 |
| 7 | 0.0312 | 0.0625 | 392 | −1.02 ± 0.32 | −0.87 |
| 8 | 0.0625 | 0.125 | 396 | −0.88 ± 0.31 | −0.70 |
| 9 | 0.125 | 0.25 | 452 | −0.30 ± 0.29 | −0.52 |
| 10 | 0.25 | 0.5 | 527 | −0.08 ± 0.29, reference | −0.33 |
| 11 | 0.5 | 1 | 632 | −0.34 ± 0.24 | −0.17 |

#### The number of rules

| Bin | Rules from | Rules to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 1 | 1 | 708 | 2.18 ± 0.81, reference | 0.00 |
| 2 | 2 | 2 | 542 | 0.17 ± 0.39 | −0.91 |
| 3 | 3 | 4 | 472 | −1.59 ± 0.31 | −1.66 |
| 4 | 5 | 8 | 529 | −2.69 ± 0.39 | −2.45 |
| 5 | 9 | 16 | 322 | −4.00 ± 0.38 | −3.41 |
| 6 | 17 | 32 | 362 | −4.79 ± 0.40 | −4.25 |
| 7 | 33 | 64 | 396 | −5.28 ± 0.40 | −5.09 |
| 8 | 65 | 128 | 319 | −5.82 ± 0.40 | −5.96 |
| 9 | 129 | 256 | 180 | −6.89 ± 0.49 | −6.85 |
| 10 | 257 | 512 | 208 | −7.06 ± 0.54 | −7.66 |

![F: V after correction](figures/F/V-after-correction.png)

![F: answer share after correction](figures/F/answer-share-after-correction.png)

![F: P after correction](figures/F/P-after-correction.png)

![F: M after correction](figures/F/M-after-correction.png)

![F: spread V](figures/F/spread-V.png)

![F: spread P](figures/F/spread-P.png)

![F: spread M](figures/F/spread-M.png)
