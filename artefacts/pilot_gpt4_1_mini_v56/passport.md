# Passport of `gpt-4.1-mini-2025-04-14`

## How this passport was made

| Condition | Value |
|---|---|
| Model | `gpt-4.1-mini-2025-04-14`, provider openai |
| Points purchased | from 2026-10-28 to 2026-11-16 |
| Passport built | 2026-12-03 by IEC 0.2.6 |
| Points | 6,969: 6,961 answered, 7 with an empty answer, 1 with a failed call |
| Tokens | 57,085,723 of the prompts, 88,336,829 of the answers; 7 points have no counter |
| Cost | the tariff is not recorded |
| Trials | 48,872,410 of synchronization, 3,834,716 of replacements, 37,034,621 of background |
| Generation | temperature 0, top-p 1, seed 20260907, at most 32,768 tokens of an answer |
| Context window | 1,047,576 tokens |
| Tokenizer | gpt-4.1-mini |
| Protocol | 0.2 |
| Vocabulary | `v1_intersection`, sha256:5a91097540bec658… |
| Measurement | `pilot_gpt4_1_mini_v56` |
| License | the passport and the data: CC BY 4.0, except the answers of the model: they may be used for checks and research, not to develop models that compete with OpenAI; the code: MIT |

The method is described in `docs/05-passport-model.md` of the repository.

## The main capacities

The instruction capacity is how many rules the model holds: at this number of rules the quality falls to one half. The fatigue capacity is how many words of the answer it holds: at this word the quality falls to one half.

|  | Instruction capacity, rules | Fatigue capacity, words |
|---|---|---|
| Synchronization: a word stands on its place | 47,256 ± 86,922 \* | 111,974 ± 21,534 \* |
| Replacements: a rule word is replaced correctly | 24.8 ± 2.1 | 144,176 ± 78,173 \* |
| Background: no false replacements | 67,558 ± 64,917 \* | (3.0 ± 14.9)·10¹¹ \* |

\* The number continues its law beyond the measured loads. An error larger than the number means that the capacity is known only roughly; its 95% interval stands in the section of the quantity.

## The standard stress test

The point of 50%: the task at which the combined error of the last word reaches one half for the median request.

| Quantity | Value |
|---|---|
| Text length, words | 2688 ± 143 |
| Number of rules | 53.8 ± 2.9 |
| Combined error of the last word, % | 50 |
| Combined error over the text for the median request, % | 12.5 ± 0.5 |

The errors at the point and the influence of the loads, by the kinds of errors. The errors of the background stand over the 100 errors; the influence is per 100 errors of the kind at the last word.

|  | Synchronization | Replacements | Background |
|---|---|---|---|
| Share of 100 errors at the point | 98.1 ± 0.4 | 1.9 ± 0.4 | 2.1 ± 0.5 |
| Errors over the text, % | 11.4 ± 0.4 | 1.4 ± 0.3 | 1.8 ± 0.4 |
| Influence of length | 60.3 ± 1.7 | 66.5 ± 6.2 | 30.7 ± 5.2 |
| Influence of density | 24.3 ± 1.6 | −1.8 ± 8.4 | 20.6 ± 1.8 |
| Influence of the number of rules | 15.4 ± 1.7 | 35.3 ± 5.2 | 48.6 ± 5.4 |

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
| Variance of the request shift, common to all requests | 16.34 ± 3.15 |
| Requests | 6,908 |
| Trials | 48,872,410 |
| Failures | 8,018,035 |
| Parameters | 137 |
| Removed bins | V1·S1, V1·S2, V2·S2, V2·S3, V3·S1, V3·S2, V3·S3, V3·S4, V4·S1, V4·S3, V5·S2, V6·S1, V6·S2, V7·S2 |

### The laws of the length grid

**The law of the length slices.** A two-asymptote hyperbola, chosen by the smallest QAIC among 3 forms; $\chi^2 = 52.3$ over 62 cells.

$$\eta_v(\ell) = \frac{1}{2}\left[(\kappa\,\ell + \lambda) + \mu - \sqrt{(\kappa\,\ell + \lambda - \mu)^2 + \kappa^2\omega^2}\,\right]$$

- $\eta_v(\ell)$ — the logit of a success of a word on its place in the slice of a text length;
- $\ell = \log_2 s$ — the binary logarithm of the word number $s$ in the answer;
- $\mu$ — the own level of the slice, the plateau of its curve at $s \to 0$, in the table of the slices.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $\kappa$ | the slope of the falling asymptote | −3.82 ± 0.24 |
| $\lambda$ | the intercept of the falling asymptote at the zero of the abscissa | 50.56 ± 3.30 |
| $\omega$ | the width of the corner | 2.54 ± 0.36 |

**The law of the plateau.** A line, chosen by the smallest QAIC among 3 forms; $\chi^2 = 6.1$ over 8 slices.

$$\mu(u) = a + b\,u$$

- $\mu(u)$ — the plateau of the length slices;
- $u = \log_2(v/20)$ — the binary logarithm of the text length $v$ counted from 20 words.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $a$ | the value of the law at the zero of the abscissa | 35.51 ± 2.54 |
| $b$ | the slope | −2.40 ± 0.28 |

### The laws of the grid of the number of rules and the density

**The law of the slices of the number of rules.** A two-asymptote hyperbola with a falling line shared by the slices, chosen by the smallest QAIC among 2 forms; $\chi^2 = 67.8$ over 74 cells.

$$\eta_m(x) = \frac{1}{2}\left[(\kappa\,x + \lambda) + \mu - \sqrt{(\kappa\,x + \lambda - \mu)^2 + \kappa^2\omega^2}\,\right]$$

- $\eta_m(x)$ — the logit of the contribution of the number of rules and the density, relative to the reference cell;
- $x = \log_2(p/2^{-10})$ — the binary logarithm of the density $p = m/D$ counted from $2^{-10}$;
- $\mu$ — the own plateau of the slice of the number of rules, the level at the vanishing density, in the table of the slices.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $\kappa$ | the slope of the falling asymptote | −5.48 ± 0.27 |
| $\lambda$ | the intercept of the falling asymptote at the zero of the abscissa | 44.21 ± 2.78 |
| $\omega$ | the width of the corner | 0.49 ± 0.29 |

**The law of the number of rules.** A binary exponential, chosen by the smallest QAIC among 3 forms; $\chi^2 = 2.2$ over 9 slices.

$$M(x) = \mu - A\cdot 2^{\gamma x}$$

- $M(x)$ — the plateau of the slices of the number of rules;
- $x = \log_2 m$ — the binary logarithm of the number of rules $m$.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $\mu$ | the level | 20.60 ± 4.62 |
| $A$ | the amplitude of the change | 5.98 ± 4.12 |
| $\gamma$ | the exponent of the change per unit of the abscissa | 0.21 ± 0.09 |

### The level

$$\alpha = \delta_{VS} + \delta_M$$

- $\alpha$ — the level of the quantity, the logit at the zero point of the loads;
- $\delta_{VS}$ — the shift of the length grid: the law of the plateaus at the zero of its axis;
- $\delta_M$ — the shift of the grid of the number of rules and the density: the law of the plateaus of the slices at one rule.

| Term | Value ± half-width |
|---|---|
| $\alpha$ | 50.13 ± 2.41 |
| $\delta_{VS}$ | 35.51 ± 2.54 |
| $\delta_M$ | 14.62 ± 1.36 |

### The capacities

| Capacity | q | By the law | By the bins |
|---|---|---|---|
| instruction capacity, rules | 0.5 | 47,256 (7,510–3.0·10⁵), continuation of the law | at least 256, reserve left 38.07 |
| fatigue capacity, words | 0.5 | 1.1·10⁵ (92,384–1.4·10⁵), continuation of the law | - |

The instruction capacity is the number of rules at which the law of the number of rules, the law of the plateaus of the slices of the grid of the number of rules and the density, brings the logit to zero, and next to it the walk along those plateaus; by the law it is none when that law does not fall over its slices within its 95% interval, and more than 10¹² when its root lies past 2⁴⁰ rules. The fatigue capacity is the word at which the full law of the length grid at one rule and the vanishing density reaches zero, on a text of the same length: by the curve of the law, as for $H$.

### The bins after the correction

#### The cells of the length grid

| Cell | Text from | Text to | Word from | Word to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|---|---|
| V1·S1 | 1 | 20 | 1 | 10 | 10 | excluded | — |
| V1·S2 | 1 | 20 | 11 | 20 | 10 | excluded | — |
| V2·S1 | 21 | 40 | 1 | 10 | 59 | −17.96 ± 3.93 | −4.49 |
| V2·S2 | 21 | 40 | 11 | 20 | 59 | excluded | — |
| V2·S3 | 21 | 40 | 21 | 40 | 59 | excluded | — |
| V3·S1 | 41 | 80 | 1 | 10 | 43 | excluded | — |
| V3·S2 | 41 | 80 | 11 | 20 | 43 | excluded | — |
| V3·S3 | 41 | 80 | 21 | 40 | 43 | excluded | — |
| V3·S4 | 41 | 80 | 41 | 80 | 43 | excluded | — |
| V4·S1 | 81 | 160 | 1 | 10 | 138 | excluded | — |
| V4·S2 | 81 | 160 | 11 | 20 | 138 | −12.78 ± 2.15 | −9.52 |
| V4·S3 | 81 | 160 | 21 | 40 | 138 | excluded | — |
| V4·S4 | 81 | 160 | 41 | 80 | 138 | −12.05 ± 2.11 | −12.11 |
| V4·S5 | 81 | 160 | 81 | 160 | 138 | −11.41 ± 2.40 | −14.40 |
| V5·S1 | 161 | 320 | 1 | 10 | 430 | −12.87 ± 2.20 | −10.64 |
| V5·S2 | 161 | 320 | 11 | 20 | 430 | excluded | — |
| V5·S3 | 161 | 320 | 21 | 40 | 430 | −11.80 ± 2.47 | −12.08 |
| V5·S4 | 161 | 320 | 41 | 80 | 430 | −14.06 ± 2.21 | −13.30 |
| V5·S5 | 161 | 320 | 81 | 160 | 430 | −14.30 ± 2.14 | −15.21 |
| V5·S6 | 161 | 320 | 161 | 320 | 430 | −16.37 ± 1.98 | −17.73 |
| V6·S1 | 321 | 640 | 1 | 10 | 537 | excluded | — |
| V6·S2 | 321 | 640 | 11 | 20 | 537 | excluded | — |
| V6·S3 | 321 | 640 | 21 | 40 | 537 | −11.72 ± 2.39 | −13.92 |
| V6·S4 | 321 | 640 | 41 | 80 | 537 | −14.63 ± 2.13 | −14.82 |
| V6·S5 | 321 | 640 | 81 | 160 | 537 | −14.49 ± 2.09 | −16.28 |
| V6·S6 | 321 | 640 | 161 | 320 | 537 | −18.07 ± 2.02 | −18.47 |
| V6·S7 | 321 | 640 | 321 | 640 | 537 | −19.92 ± 2.03 | −21.19 |
| V7·S1 | 641 | 1,280 | 1 | 10 | 682 | −15.37 ± 2.31 | −14.98 |
| V7·S2 | 641 | 1,280 | 11 | 20 | 682 | excluded | — |
| V7·S3 | 641 | 1,280 | 21 | 40 | 682 | −15.87 ± 2.14 | −15.83 |
| V7·S4 | 641 | 1,280 | 41 | 80 | 682 | −15.15 ± 2.17 | −16.49 |
| V7·S5 | 641 | 1,280 | 81 | 160 | 682 | −16.96 ± 2.11 | −17.59 |
| V7·S6 | 641 | 1,280 | 161 | 320 | 682 | −20.05 ± 2.07 | −19.35 |
| V7·S7 | 641 | 1,280 | 321 | 640 | 682 | −22.75 ± 2.07 | −21.82 |
| V7·S8 | 641 | 1,280 | 641 | 1,280 | 682 | −24.54 ± 2.08 | −24.71 |
| V8·S1 | 1,281 | 2,560 | 1 | 10 | 786 | −19.03 ± 2.70 | −17.31 |
| V8·S2 | 1,281 | 2,560 | 11 | 20 | 786 | −18.93 ± 2.76 | −17.66 |
| V8·S3 | 1,281 | 2,560 | 21 | 40 | 786 | −18.99 ± 2.72 | −17.97 |
| V8·S4 | 1,281 | 2,560 | 41 | 80 | 786 | −19.21 ± 2.62 | −18.46 |
| V8·S5 | 1,281 | 2,560 | 81 | 160 | 786 | −19.23 ± 2.60 | −19.26 |
| V8·S6 | 1,281 | 2,560 | 161 | 320 | 786 | −20.91 ± 2.28 | −20.58 |
| V8·S7 | 1,281 | 2,560 | 321 | 640 | 786 | −24.16 ± 2.29 | −22.60 |
| V8·S8 | 1,281 | 2,560 | 641 | 1,280 | 786 | −27.25 ± 2.29 | −25.29 |
| V8·S9 | 1,281 | 2,560 | 1,281 | 2,560 | 786 | −28.76 ± 2.30 | −28.31 |
| V9·S1 | 2,561 | 5,120 | 1 | 10 | 1,071 | −19.35 ± 2.73 | −19.49 |
| V9·S2 | 2,561 | 5,120 | 11 | 20 | 1,071 | −19.35 ± 2.72 | −19.77 |
| V9·S3 | 2,561 | 5,120 | 21 | 40 | 1,071 | −21.06 ± 2.82 | −20.03 |
| V9·S4 | 2,561 | 5,120 | 41 | 80 | 1,071 | −19.99 ± 2.54 | −20.40 |
| V9·S5 | 2,561 | 5,120 | 81 | 160 | 1,071 | −19.89 ± 2.51 | −21.00 |
| V9·S6 | 2,561 | 5,120 | 161 | 320 | 1,071 | −21.60 ± 2.36 | −21.98 |
| V9·S7 | 2,561 | 5,120 | 321 | 640 | 1,071 | −24.82 ± 2.32 | −23.57 |
| V9·S8 | 2,561 | 5,120 | 641 | 1,280 | 1,071 | −27.63 ± 2.31 | −25.89 |
| V9·S9 | 2,561 | 5,120 | 1,281 | 2,560 | 1,071 | −29.53 ± 2.31 | −28.79 |
| V9·S10 | 2,561 | 5,120 | 2,561 | 5,120 | 1,071 | −30.45 ± 2.31 | −31.90 |
| V10·S1 | 5,121 | 10,240 | 1 | 10 | 1,406 | −20.83 ± 2.81 | −21.74 |
| V10·S2 | 5,121 | 10,240 | 11 | 20 | 1,406 | −22.58 ± 3.13 | −21.98 |
| V10·S3 | 5,121 | 10,240 | 21 | 40 | 1,406 | −22.83 ± 2.85 | −22.19 |
| V10·S4 | 5,121 | 10,240 | 41 | 80 | 1,406 | −21.91 ± 2.87 | −22.48 |
| V10·S5 | 5,121 | 10,240 | 81 | 160 | 1,406 | −20.14 ± 2.80 | −22.93 |
| V10·S6 | 5,121 | 10,240 | 161 | 320 | 1,406 | −22.48 ± 2.71 | −23.65 |
| V10·S7 | 5,121 | 10,240 | 321 | 640 | 1,406 | −24.71 ± 2.76 | −24.84 |
| V10·S8 | 5,121 | 10,240 | 641 | 1,280 | 1,406 | −27.73 ± 2.47 | −26.72 |
| V10·S9 | 5,121 | 10,240 | 1,281 | 2,560 | 1,406 | −30.73 ± 2.42 | −29.29 |
| V10·S10 | 5,121 | 10,240 | 2,561 | 5,120 | 1,406 | −32.74 ± 2.40 | −32.35 |
| V10·S11 | 5,121 | 10,240 | 5,121 | 10,240 | 1,406 | −33.99 ± 2.38 | −35.50 |
| V11·S1 | 10,241 | 20,480 | 1 | 10 | 1,799 | −24.40 ± 2.78 | −24.05 |
| V11·S2 | 10,241 | 20,480 | 11 | 20 | 1,799 | −27.13 ± 3.47 | −24.25 |
| V11·S3 | 10,241 | 20,480 | 21 | 40 | 1,799 | −25.95 ± 3.01 | −24.41 |
| V11·S4 | 10,241 | 20,480 | 41 | 80 | 1,799 | −25.05 ± 3.15 | −24.65 |
| V11·S5 | 10,241 | 20,480 | 81 | 160 | 1,799 | −25.04 ± 2.84 | −24.99 |
| V11·S6 | 10,241 | 20,480 | 161 | 320 | 1,799 | −24.68 ± 2.71 | −25.52 |
| V11·S7 | 10,241 | 20,480 | 321 | 640 | 1,799 | −24.63 ± 2.74 | −26.40 |
| V11·S8 | 10,241 | 20,480 | 641 | 1,280 | 1,799 | −27.86 ± 2.66 | −27.83 |
| V11·S9 | 10,241 | 20,480 | 1,281 | 2,560 | 1,799 | −31.15 ± 2.49 | −29.99 |
| V11·S10 | 10,241 | 20,480 | 2,561 | 5,120 | 1,799 | −33.65 ± 2.44 | −32.77 |
| V11·S11 | 10,241 | 20,480 | 5,121 | 10,240 | 1,799 | −35.71 ± 2.43 | −35.97 |
| V11·S12 | 10,241 | 20,480 | 10,241 | 20,480 | 1,799 | −37.66 ± 2.40 | −39.21 |

#### The plateaus of the length slices

| Slice | Text, words from | Text, words to | Cells | Level ± half-width | Law | Note |
|---|---|---|---|---|---|---|
| 1 | 21 | 40 | 1 | — | — | not determined: fewer than two cells |
| 2 | 81 | 160 | 3 | −8.27 ± 1.89 | −7.09 |  |
| 3 | 161 | 320 | 5 | −9.79 ± 1.68 | −9.31 |  |
| 4 | 321 | 640 | 5 | −9.50 ± 1.95 | −11.66 |  |
| 5 | 641 | 1,280 | 7 | −13.72 ± 1.92 | −13.94 |  |
| 6 | 1,281 | 2,560 | 9 | −17.66 ± 2.72 | −16.36 |  |
| 7 | 2,561 | 5,120 | 10 | −18.63 ± 2.50 | −18.62 |  |
| 8 | 5,121 | 10,240 | 11 | −20.37 ± 2.67 | −20.95 |  |
| 9 | 10,241 | 20,480 | 12 | −23.61 ± 2.70 | −23.32 |  |

#### The cells of the grid of the number of rules and the density

| Cell | Rules from | Rules to | Density from | Density to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|---|---|
| M1·P1 | 1 | 1 | 0.000488 | 0.000977 | 206 | −0.94 ± 0.83 | −0.05 |
| M1·P2 | 1 | 1 | 0.000977 | 0.00195 | 74 | −0.30 ± 0.83 | −0.06 |
| M1·P3 | 1 | 1 | 0.00195 | 0.00391 | 61 | −11.44 ± 5.70 | −0.08 |
| M1·P4 | 1 | 1 | 0.00391 | 0.00781 | 48 | 0.54 ± 2.82 | −0.11 |
| M1·P5 | 1 | 1 | 0.00781 | 0.0156 | 45 | 2.17 ± 3.32 | −0.16 |
| M1·P6 | 1 | 1 | 0.0156 | 0.0312 | 39 | 0.16 ± 1.79 | −0.29 |
| M1·P7 | 1 | 1 | 0.0312 | 0.0625 | 65 | −0.48 ± 1.35 | −1.12 |
| M1·P8 | 1 | 1 | 0.0625 | 0.125 | 80 | −7.64 ± 1.73 | −5.05 |
| M1·P9 | 1 | 1 | 0.125 | 0.25 | 152 | −8.47 ± 0.94 | −10.40 |
| M1·P10 | 1 | 1 | 0.25 | 0.5 | 135 | −14.62 ± 1.36, reference | −15.56 |
| M2·P2 | 2 | 2 | 0.000977 | 0.00195 | 48 | −1.92 ± 1.78 | −0.99 |
| M2·P3 | 2 | 2 | 0.00195 | 0.00391 | 61 | −1.64 ± 1.53 | −1.01 |
| M2·P4 | 2 | 2 | 0.00391 | 0.00781 | 25 | 0.69 ± 1.51 | −1.03 |
| M2·P5 | 2 | 2 | 0.00781 | 0.0156 | 32 | 2.91 ± 3.25 | −1.08 |
| M2·P6 | 2 | 2 | 0.0156 | 0.0312 | 69 | −1.35 ± 1.78 | −1.18 |
| M2·P7 | 2 | 2 | 0.0312 | 0.0625 | 39 | −2.61 ± 2.21 | −1.74 |
| M2·P8 | 2 | 2 | 0.0625 | 0.125 | 46 | −7.50 ± 1.49 | −5.12 |
| M2·P9 | 2 | 2 | 0.125 | 0.25 | 88 | −11.22 ± 1.06 | −10.42 |
| M2·P10 | 2 | 2 | 0.25 | 0.5 | 125 | −15.71 ± 1.54 | −15.56 |
| M2·P11 | 2 | 2 | 0.5 | 1 | 254 | −19.55 ± 1.03 | −21.25 |
| M3·P2 | 3 | 4 | 0.000977 | 0.00195 | 75 | −2.98 ± 1.27 | −1.89 |
| M3·P3 | 3 | 4 | 0.00195 | 0.00391 | 129 | −1.42 ± 0.90 | −1.90 |
| M3·P4 | 3 | 4 | 0.00391 | 0.00781 | 57 | −1.73 ± 1.63 | −1.92 |
| M3·P5 | 3 | 4 | 0.00781 | 0.0156 | 43 | −2.18 ± 2.25 | −1.97 |
| M3·P6 | 3 | 4 | 0.0156 | 0.0312 | 49 | −0.55 ± 2.05 | −2.05 |
| M3·P7 | 3 | 4 | 0.0312 | 0.0625 | 39 | −2.33 ± 2.13 | −2.44 |
| M3·P8 | 3 | 4 | 0.0625 | 0.125 | 57 | −6.21 ± 1.61 | −5.22 |
| M3·P9 | 3 | 4 | 0.125 | 0.25 | 45 | −9.74 ± 1.37 | −10.44 |
| M3·P10 | 3 | 4 | 0.25 | 0.5 | 163 | −15.36 ± 0.95 | −15.57 |
| M3·P11 | 3 | 4 | 0.5 | 1 | 169 | −20.84 ± 0.99 | −21.25 |
| M3·P12 | 3 | 4 | 1 | 1 | 197 | −25.30 ± 1.08 | −25.29 |
| M4·P3 | 5 | 8 | 0.00195 | 0.00391 | 112 | −2.42 ± 1.00 | −3.07 |
| M4·P4 | 5 | 8 | 0.00391 | 0.00781 | 154 | −4.59 ± 1.09 | −3.09 |
| M4·P5 | 5 | 8 | 0.00781 | 0.0156 | 20 | −2.87 ± 2.18 | −3.13 |
| M4·P6 | 5 | 8 | 0.0156 | 0.0312 | 48 | −1.37 ± 1.96 | −3.20 |
| M4·P7 | 5 | 8 | 0.0312 | 0.0625 | 41 | −2.49 ± 1.76 | −3.46 |
| M4·P8 | 5 | 8 | 0.0625 | 0.125 | 67 | −3.76 ± 1.09 | −5.43 |
| M4·P9 | 5 | 8 | 0.125 | 0.25 | 86 | −9.43 ± 1.40 | −10.47 |
| M4·P10 | 5 | 8 | 0.25 | 0.5 | 72 | −15.65 ± 1.16 | −15.58 |
| M4·P11 | 5 | 8 | 0.5 | 1 | 135 | −21.31 ± 1.02 | −21.26 |
| M4·P12 | 5 | 8 | 1 | 1 | 186 | −26.36 ± 1.29 | −25.30 |
| M5·P4 | 9 | 16 | 0.00391 | 0.00781 | 154 | −4.62 ± 0.82 | −4.39 |
| M5·P5 | 9 | 16 | 0.00781 | 0.0156 | 54 | −4.36 ± 1.24 | −4.43 |
| M5·P6 | 9 | 16 | 0.0156 | 0.0312 | 56 | −5.01 ± 1.45 | −4.48 |
| M5·P7 | 9 | 16 | 0.0312 | 0.0625 | 39 | −5.28 ± 1.70 | −4.66 |
| M5·P8 | 9 | 16 | 0.0625 | 0.125 | 40 | −8.21 ± 2.64 | −5.85 |
| M5·P9 | 9 | 16 | 0.125 | 0.25 | 87 | −9.86 ± 1.04 | −10.52 |
| M5·P10 | 9 | 16 | 0.25 | 0.5 | 130 | −15.77 ± 0.91 | −15.60 |
| M5·P11 | 9 | 16 | 0.5 | 1 | 79 | −20.03 ± 1.20 | −21.27 |
| M5·P12 | 9 | 16 | 1 | 1 | 82 | −26.49 ± 1.07 | −25.30 |
| M6·P5 | 17 | 32 | 0.00781 | 0.0156 | 48 | −6.89 ± 1.16 | −6.04 |
| M6·P6 | 17 | 32 | 0.0156 | 0.0312 | 46 | −6.18 ± 1.25 | −6.08 |
| M6·P7 | 17 | 32 | 0.0312 | 0.0625 | 40 | −5.35 ± 1.73 | −6.20 |
| M6·P8 | 17 | 32 | 0.0625 | 0.125 | 39 | −5.49 ± 1.59 | −6.79 |
| M6·P9 | 17 | 32 | 0.125 | 0.25 | 115 | −10.02 ± 1.19 | −10.61 |
| M6·P10 | 17 | 32 | 0.25 | 0.5 | 168 | −15.12 ± 0.93 | −15.63 |
| M6·P11 | 17 | 32 | 0.5 | 1 | 236 | −22.37 ± 1.12 | −21.28 |
| M6·P12 | 17 | 32 | 1 | 1 | 121 | −25.45 ± 1.09 | −25.31 |
| M7·P6 | 33 | 64 | 0.0156 | 0.0312 | 34 | −8.36 ± 1.20 | −7.85 |
| M7·P7 | 33 | 64 | 0.0312 | 0.0625 | 42 | −8.59 ± 1.32 | −7.93 |
| M7·P8 | 33 | 64 | 0.0625 | 0.125 | 63 | −8.85 ± 1.16 | −8.23 |
| M7·P9 | 33 | 64 | 0.125 | 0.25 | 103 | −10.85 ± 1.06 | −10.81 |
| M7·P10 | 33 | 64 | 0.25 | 0.5 | 145 | −15.29 ± 0.96 | −15.67 |
| M7·P11 | 33 | 64 | 0.5 | 1 | 151 | −20.55 ± 1.03 | −21.29 |
| M7·P12 | 33 | 64 | 1 | 1 | 154 | −25.36 ± 0.99 | −25.32 |
| M8·P7 | 65 | 128 | 0.0312 | 0.0625 | 47 | −8.26 ± 1.17 | −9.84 |
| M8·P8 | 65 | 128 | 0.0625 | 0.125 | 79 | −9.92 ± 0.91 | −10.00 |
| M8·P9 | 65 | 128 | 0.125 | 0.25 | 126 | −12.26 ± 1.09 | −11.32 |
| M8·P10 | 65 | 128 | 0.25 | 0.5 | 136 | −15.95 ± 0.89 | −15.74 |
| M8·P11 | 65 | 128 | 0.5 | 1 | 187 | −22.86 ± 0.90 | −21.32 |
| M8·P12 | 65 | 128 | 1 | 1 | 160 | −25.39 ± 0.92 | −25.33 |
| M9·P9 | 129 | 256 | 0.125 | 0.25 | 60 | −12.79 ± 0.92 | −12.61 |
| M9·P10 | 129 | 256 | 0.25 | 0.5 | 111 | −15.70 ± 0.86 | −15.88 |
| M9·P11 | 129 | 256 | 0.5 | 1 | 136 | −22.31 ± 0.96 | −21.35 |
| M9·P12 | 129 | 256 | 1 | 1 | 57 | −24.38 ± 1.06 | −25.35 |

#### The plateaus of the slices of the number of rules

| Slice | Rules from | Rules to | Cells | Level ± half-width | Law | Note |
|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 9 | −0.28 ± 0.44 | 0.00 |  |
| 2 | 2 | 2 | 10 | −0.68 ± 0.68 | −0.93 |  |
| 3 | 3 | 4 | 11 | −1.73 ± 0.69 | −1.83 |  |
| 4 | 5 | 8 | 10 | −2.62 ± 0.77 | −3.00 |  |
| 5 | 9 | 16 | 9 | −4.73 ± 0.80 | −4.31 |  |
| 6 | 17 | 32 | 8 | −5.77 ± 0.93 | −5.93 |  |
| 7 | 33 | 64 | 7 | −8.33 ± 0.92 | −7.72 |  |
| 8 | 65 | 128 | 6 | −9.05 ± 0.91 | −9.66 |  |
| 9 | 129 | 256 | 4 | −12.06 ± 1.28 | −11.86 |  |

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
| Variance of the request shift, mean over the requests | 5.64 ± 1.27 |
| Requests | 6,849 |
| Trials | 3,834,716 |
| Failures | 263,563 |
| Parameters | 92 |
| Removed bins | V1·S1, V1·S2, V2·S1, V2·S2, V2·S3, V3·S1, V3·S2, V3·S3, V3·S4, V4·S1, V4·S2, V4·S3 |

### The variance of the request shift

The variance of the shift depends on the load:

$$\ln\sigma_j = z_j\cdot\gamma$$

- $\sigma_j$ — the standard deviation of the shift of the request $j$;
- $z_j$ — the row of the groups of the load of the request: its text length, density and number of rules;
- $\gamma$ — the parameters of the groups.

It has 24 parameters more than one variance, and $2\,\Delta\ln L$ = 1080.6. The variance of the table above is the mean over the requests. A group is taken with the other two axes averaged over the requests.

| Axis | Group | From | To | Share of the requests | $\sigma^2$ |
|---|---|---|---|---|---|
| text length, words | 1 | 81 | 320 | 0.08 | 2.59 ± 0.85 |
| text length, words | 2 | 321 | 640 | 0.08 | 2.87 ± 0.67 |
| text length, words | 3 | 641 | 1,280 | 0.10 | 3.00 ± 0.68 |
| text length, words | 4 | 1,281 | 2,560 | 0.11 | 3.13 ± 0.57 |
| text length, words | 5 | 2,561 | 5,120 | 0.16 | 3.99 ± 0.71 |
| text length, words | 6 | 5,121 | 10,240 | 0.21 | 3.37 ± 0.53 |
| text length, words | 7 | 10,241 | 20,480 | 0.26 | 2.80 ± 0.49 |
| density | 1 | 0.000488 | 0.00195 | 0.06 | 2.17 ± 0.94 |
| density | 2 | 0.00195 | 0.00391 | 0.05 | 2.03 ± 1.25 |
| density | 3 | 0.00391 | 0.00781 | 0.06 | 2.23 ± 1.00 |
| density | 4 | 0.00781 | 0.0156 | 0.04 | 1.71 ± 0.77 |
| density | 5 | 0.0156 | 0.0312 | 0.05 | 1.92 ± 0.50 |
| density | 6 | 0.0312 | 0.0625 | 0.05 | 1.65 ± 0.43 |
| density | 7 | 0.0625 | 0.125 | 0.07 | 2.00 ± 0.52 |
| density | 8 | 0.125 | 0.25 | 0.12 | 1.99 ± 0.35 |
| density | 9 | 0.25 | 0.5 | 0.17 | 3.41 ± 0.57 |
| density | 10 | 0.5 | 1 | 0.19 | 4.96 ± 0.88 |
| density | 11 | 1 | 1 | 0.13 | 8.03 ± 1.73 |
| number of rules | 1 | 1 | 1 | 0.13 | 20.34 ± 11.95 |
| number of rules | 2 | 2 | 2 | 0.11 | 6.65 ± 1.44 |
| number of rules | 3 | 3 | 4 | 0.14 | 6.35 ± 1.15 |
| number of rules | 4 | 5 | 8 | 0.13 | 6.42 ± 1.23 |
| number of rules | 5 | 9 | 16 | 0.10 | 4.81 ± 1.03 |
| number of rules | 6 | 17 | 32 | 0.12 | 2.86 ± 0.60 |
| number of rules | 7 | 33 | 64 | 0.10 | 0.82 ± 0.18 |
| number of rules | 8 | 65 | 128 | 0.11 | 0.27 ± 0.07 |
| number of rules | 9 | 129 | 256 | 0.05 | 0.15 ± 0.05 |

The approximations through the groups, by the residuals in $\ln\sigma^2$, serve the eye.

| Axis | Approximation | Parameters | $\chi^2$ |
|---|---|---|---|
| text length, words | $a + b\,\log_2 v$ | $a$ = 2.51, $b$ = 0.06 | 10.7 over 7 groups |
| density | $a + b\,\log_2 p$ | $a$ = 3.86, $b$ = 0.27 | 113.0 over 11 groups |
| number of rules | $c + \frac{A}{1 + m/m_0}$ | $c$ = 1.0·10⁻³³, $A$ = 14.34, $m_0$ = 3.66 | 92.9 over 9 groups |

### The laws

**The law of the length slices.** A binary exponential, chosen by the smallest QAIC among 3 forms; $\chi^2 = 8.6$ over 65 cells.

$$\eta_v(\ell) = \mu - A\cdot 2^{\gamma \ell}$$

- $\eta_v(\ell)$ — the logit of a success of a rule word on its place in the slice of a text length;
- $\ell = \log_2 s$ — the binary logarithm of the word number $s$ in the answer;
- $\mu$ — the own level of the slice, the plateau of its curve at $s \to 0$, in the table of the slices.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $A$ | the amplitude of the change | 0.73 ± 0.38 |
| $\gamma$ | the exponent of the change per unit of the abscissa | 0.20 ± 0.04 |

**The law of the levels of the slices.** A line, chosen by the smallest QAIC among 3 forms; $\chi^2 = 5.3$ over 8 slices.

$$\mu(u) = a + b\,u$$

- $\mu(u)$ — the level of the slices;
- $u = \log_2(v/20)$ — the binary logarithm of the text length $v$ counted from 20 words.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $a$ | the value of the law at the zero of the abscissa | 20.50 ± 2.48 |
| $b$ | the slope | −0.70 ± 0.15 |

**The law of the density.** A two-slope hyperbola, chosen by the smallest QAIC among 4 forms; $\chi^2 = 5.4$ over 11 bins.

$$P(x) = \mu + \beta\,(x - x_*) + \frac{\kappa}{2}\left[(x - x_*) + \sqrt{(x - x_*)^2 + \omega^2}\,\right]$$

- $P(x)$ — the contribution of the density to the logit of a success;
- $x = \log_2(p/2^{-10})$ — the binary logarithm of the density $p = m/D$ counted from $2^{-10}$.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $\mu$ | the level at the crossing of the asymptotes | 4.42 ± 9.69 |
| $\kappa$ | the change of the slope at the corner | −1.70 ± 2.99 |
| $x_*$ | the abscissa of the corner | 2.81 ± 6.02 |
| $\omega$ | the width of the corner | 3.98 ± 6.19 |
| $\beta$ | the slope of the left asymptote | 1.11 ± 2.61 |

**The law of the number of rules.** A line, chosen by the smallest QAIC among 3 forms; $\chi^2 = 5.0$ over 8 bins.

$$M(x) = a + b\,x$$

- $M(x)$ — the contribution of the number of rules to the logit of a success;
- $x = \log_2 m$ — the binary logarithm of the number of rules $m$.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $a$ | the value of the law at the zero of the abscissa | −3.37 ± 2.13 |
| $b$ | the slope | −0.56 ± 0.06 |

**The law of the rule number.** A slanted hyperbola, chosen by the smallest QAIC among 3 forms; $\chi^2 = 3.6$ over 8 bins.

$$R(x) = \mu + \frac{\kappa}{2}\left[(x - x_*) + \sqrt{(x - x_*)^2 + \omega^2}\,\right]$$

- $R(x)$ — the contribution of the rule number to the logit of a success;
- $x = \log_2 r$ — the binary logarithm of the number $r$ of the rule in the list.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $\mu$ | the level | 5.4·10⁻⁵ ± 0.18 |
| $\kappa$ | the slope of the falling asymptote | −0.76 ± 0.04 |
| $x_*$ | the abscissa of the corner | 2.86 ± 0.19 |
| $\omega$ | the width of the corner | 0.0010 ± 0.00 |

On the bound of its range: $\omega$.

### The level

$$\alpha = \mu_0 + \mu_P + \lambda_M + \lambda_R$$

- $\alpha$ — the level of the quantity, the logit at the zero point of the loads;
- $\mu_0$ — the law of the levels of the slices at 20 words;
- $\mu_P$ — the law of the density at $p = 2^{-10}$;
- $\lambda_M$ — the law of the number of rules at one rule;
- $\lambda_R$ — the law of the rule number at the first rule of the list.

| Term | Value ± half-width |
|---|---|
| $\alpha$ | 16.68 ± 1.70 |
| $\mu_0$ | 20.50 ± 2.48 |
| $\mu_P$ | −0.45 ± 1.03 |
| $\lambda_M$ | −3.37 ± 2.13 |
| $\lambda_R$ | 0.00 ± 0.18 |

### The capacities

| Capacity | q | By the law | By the bins |
|---|---|---|---|
| instruction capacity, rules | 0.5 | 24.8 (22.8–27.0) | 22.0 |
| fatigue capacity, words | 0.5 | 1.4·10⁵ (83,833–2.5·10⁵), continuation of the law | - |

The instruction capacity is the number of rules at which the price of the list of rules, the number of rules and the rule numbers together, spends the level. The fatigue capacity is the word at which the full law of the length grid spends it, on a text of the same length.

### The bins after the correction

#### The cells of the length grid

| Cell | Text from | Text to | Word from | Word to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|---|---|
| V1·S1 | 1 | 20 | 1 | 10 | 10 | excluded | — |
| V1·S2 | 1 | 20 | 11 | 20 | 10 | excluded | — |
| V2·S1 | 21 | 40 | 1 | 10 | 54 | excluded | — |
| V2·S2 | 21 | 40 | 11 | 20 | 59 | excluded | — |
| V2·S3 | 21 | 40 | 21 | 40 | 59 | excluded | — |
| V3·S1 | 41 | 80 | 1 | 10 | 40 | excluded | — |
| V3·S2 | 41 | 80 | 11 | 20 | 39 | excluded | — |
| V3·S3 | 41 | 80 | 21 | 40 | 43 | excluded | — |
| V3·S4 | 41 | 80 | 41 | 80 | 43 | excluded | — |
| V4·S1 | 81 | 160 | 1 | 10 | 127 | excluded | — |
| V4·S2 | 81 | 160 | 11 | 20 | 129 | excluded | — |
| V4·S3 | 81 | 160 | 21 | 40 | 133 | excluded | — |
| V4·S4 | 81 | 160 | 41 | 80 | 138 | −0.70 ± 1.55 | −0.60 |
| V4·S5 | 81 | 160 | 81 | 160 | 138 | −0.73 ± 1.53 | −0.83 |
| V5·S1 | 161 | 320 | 1 | 10 | 405 | −4.46 ± 1.16 | −3.89 |
| V5·S2 | 161 | 320 | 11 | 20 | 415 | −4.05 ± 1.48 | −4.17 |
| V5·S3 | 161 | 320 | 21 | 40 | 423 | −3.74 ± 1.27 | −4.35 |
| V5·S4 | 161 | 320 | 41 | 80 | 426 | −4.29 ± 1.23 | −4.55 |
| V5·S5 | 161 | 320 | 81 | 160 | 429 | −4.72 ± 1.20 | −4.80 |
| V5·S6 | 161 | 320 | 161 | 320 | 430 | −5.48 ± 1.20 | −5.05 |
| V6·S1 | 321 | 640 | 1 | 10 | 504 | −5.55 ± 1.33 | −5.25 |
| V6·S2 | 321 | 640 | 11 | 20 | 502 | −5.54 ± 1.33 | −5.52 |
| V6·S3 | 321 | 640 | 21 | 40 | 525 | −5.23 ± 1.33 | −5.70 |
| V6·S4 | 321 | 640 | 41 | 80 | 528 | −5.38 ± 1.37 | −5.91 |
| V6·S5 | 321 | 640 | 81 | 160 | 532 | −5.88 ± 1.32 | −6.15 |
| V6·S6 | 321 | 640 | 161 | 320 | 536 | −6.69 ± 1.31 | −6.42 |
| V6·S7 | 321 | 640 | 321 | 640 | 537 | −7.38 ± 1.32 | −6.72 |
| V7·S1 | 641 | 1,280 | 1 | 10 | 626 | −6.40 ± 1.32 | −5.71 |
| V7·S2 | 641 | 1,280 | 11 | 20 | 608 | −5.45 ± 1.37 | −5.97 |
| V7·S3 | 641 | 1,280 | 21 | 40 | 641 | −5.71 ± 1.33 | −6.15 |
| V7·S4 | 641 | 1,280 | 41 | 80 | 662 | −5.75 ± 1.32 | −6.36 |
| V7·S5 | 641 | 1,280 | 81 | 160 | 668 | −6.20 ± 1.32 | −6.60 |
| V7·S6 | 641 | 1,280 | 161 | 320 | 680 | −6.74 ± 1.32 | −6.88 |
| V7·S7 | 641 | 1,280 | 321 | 640 | 677 | −7.63 ± 1.32 | −7.19 |
| V7·S8 | 641 | 1,280 | 641 | 1,280 | 662 | −8.50 ± 1.33 | −7.52 |
| V8·S1 | 1,281 | 2,560 | 1 | 10 | 673 | −6.77 ± 1.33 | −6.21 |
| V8·S2 | 1,281 | 2,560 | 11 | 20 | 678 | −6.39 ± 1.35 | −6.49 |
| V8·S3 | 1,281 | 2,560 | 21 | 40 | 720 | −6.53 ± 1.33 | −6.67 |
| V8·S4 | 1,281 | 2,560 | 41 | 80 | 744 | −6.28 ± 1.32 | −6.87 |
| V8·S5 | 1,281 | 2,560 | 81 | 160 | 767 | −6.70 ± 1.32 | −7.12 |
| V8·S6 | 1,281 | 2,560 | 161 | 320 | 778 | −7.17 ± 1.32 | −7.39 |
| V8·S7 | 1,281 | 2,560 | 321 | 640 | 777 | −7.74 ± 1.32 | −7.70 |
| V8·S8 | 1,281 | 2,560 | 641 | 1,280 | 731 | −8.42 ± 1.34 | −8.07 |
| V8·S9 | 1,281 | 2,560 | 1,281 | 2,560 | 695 | −8.97 ± 1.36 | −8.46 |
| V9·S1 | 2,561 | 5,120 | 1 | 10 | 813 | −6.80 ± 1.35 | −6.23 |
| V9·S2 | 2,561 | 5,120 | 11 | 20 | 818 | −5.99 ± 1.43 | −6.50 |
| V9·S3 | 2,561 | 5,120 | 21 | 40 | 877 | −6.51 ± 1.37 | −6.68 |
| V9·S4 | 2,561 | 5,120 | 41 | 80 | 920 | −6.36 ± 1.36 | −6.89 |
| V9·S5 | 2,561 | 5,120 | 81 | 160 | 974 | −6.67 ± 1.35 | −7.13 |
| V9·S6 | 2,561 | 5,120 | 161 | 320 | 992 | −7.17 ± 1.35 | −7.40 |
| V9·S7 | 2,561 | 5,120 | 321 | 640 | 1,042 | −7.73 ± 1.35 | −7.72 |
| V9·S8 | 2,561 | 5,120 | 641 | 1,280 | 1,030 | −8.43 ± 1.35 | −8.08 |
| V9·S9 | 2,561 | 5,120 | 1,281 | 2,560 | 1,006 | −9.02 ± 1.35 | −8.50 |
| V9·S10 | 2,561 | 5,120 | 2,561 | 5,120 | 965 | −9.32 ± 1.35 | −8.95 |
| V10·S1 | 5,121 | 10,240 | 1 | 10 | 793 | −7.61 ± 1.41 | −6.79 |
| V10·S2 | 5,121 | 10,240 | 11 | 20 | 782 | −6.87 ± 1.44 | −7.06 |
| V10·S3 | 5,121 | 10,240 | 21 | 40 | 970 | −7.15 ± 1.41 | −7.24 |
| V10·S4 | 5,121 | 10,240 | 41 | 80 | 1,089 | −7.05 ± 1.39 | −7.45 |
| V10·S5 | 5,121 | 10,240 | 81 | 160 | 1,152 | −7.52 ± 1.38 | −7.69 |
| V10·S6 | 5,121 | 10,240 | 161 | 320 | 1,249 | −8.12 ± 1.37 | −7.96 |
| V10·S7 | 5,121 | 10,240 | 321 | 640 | 1,308 | −8.45 ± 1.37 | −8.28 |
| V10·S8 | 5,121 | 10,240 | 641 | 1,280 | 1,347 | −8.80 ± 1.36 | −8.64 |
| V10·S9 | 5,121 | 10,240 | 1,281 | 2,560 | 1,338 | −9.09 ± 1.36 | −9.06 |
| V10·S10 | 5,121 | 10,240 | 2,561 | 5,120 | 1,313 | −9.36 ± 1.36 | −9.54 |
| V10·S11 | 5,121 | 10,240 | 5,121 | 10,240 | 1,289 | −9.75 ± 1.36 | −10.04 |
| V11·S1 | 10,241 | 20,480 | 1 | 10 | 574 | −7.88 ± 1.59 | −7.15 |
| V11·S2 | 10,241 | 20,480 | 11 | 20 | 576 | −7.65 ± 1.62 | −7.41 |
| V11·S3 | 10,241 | 20,480 | 21 | 40 | 730 | −7.32 ± 1.50 | −7.59 |
| V11·S4 | 10,241 | 20,480 | 41 | 80 | 869 | −7.56 ± 1.51 | −7.80 |
| V11·S5 | 10,241 | 20,480 | 81 | 160 | 1,051 | −7.88 ± 1.46 | −8.04 |
| V11·S6 | 10,241 | 20,480 | 161 | 320 | 1,197 | −8.59 ± 1.42 | −8.32 |
| V11·S7 | 10,241 | 20,480 | 321 | 640 | 1,375 | −8.97 ± 1.39 | −8.64 |
| V11·S8 | 10,241 | 20,480 | 641 | 1,280 | 1,542 | −9.30 ± 1.37 | −9.00 |
| V11·S9 | 10,241 | 20,480 | 1,281 | 2,560 | 1,661 | −9.53 ± 1.37 | −9.42 |
| V11·S10 | 10,241 | 20,480 | 2,561 | 5,120 | 1,707 | −9.74 ± 1.36 | −9.89 |
| V11·S11 | 10,241 | 20,480 | 5,121 | 10,240 | 1,721 | −10.00 ± 1.36 | −10.45 |
| V11·S12 | 10,241 | 20,480 | 10,241 | 20,480 | 1,638 | −10.42 ± 1.36 | −11.03 |

#### The levels of the length slices

| Slice | Text, words from | Text, words to | Cells | Level ± half-width | Law | Note |
|---|---|---|---|---|---|---|
| 1 | 81 | 160 | 2 | 1.04 ± 3.20 | −2.05 |  |
| 2 | 161 | 320 | 6 | −2.92 ± 2.29 | −2.66 |  |
| 3 | 321 | 640 | 7 | −4.27 ± 2.21 | −3.35 |  |
| 4 | 641 | 1,280 | 8 | −4.73 ± 2.21 | −3.98 |  |
| 5 | 1,281 | 2,560 | 9 | −5.24 ± 2.20 | −4.71 |  |
| 6 | 2,561 | 5,120 | 10 | −5.25 ± 2.21 | −5.37 |  |
| 7 | 5,121 | 10,240 | 11 | −5.81 ± 2.20 | −6.03 |  |
| 8 | 10,241 | 20,480 | 12 | −6.16 ± 2.21 | −6.77 |  |

#### The density

| Bin | Density from | Density to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 0.000488 | 0.000977 | 206 | −0.70 ± 0.93 | −0.59 |
| 2 | 0.000977 | 0.00195 | 197 | 0.30 ± 0.63 | 0.31 |
| 3 | 0.00195 | 0.00391 | 363 | 1.15 ± 1.22 | 0.96 |
| 4 | 0.00391 | 0.00781 | 438 | 1.27 ± 1.15 | 1.38 |
| 5 | 0.00781 | 0.0156 | 242 | 1.77 ± 1.12 | 1.62 |
| 6 | 0.0156 | 0.0312 | 341 | 1.56 ± 1.03 | 1.64 |
| 7 | 0.0312 | 0.0625 | 352 | 1.52 ± 1.01 | 1.51 |
| 8 | 0.0625 | 0.125 | 471 | 1.29 ± 1.02 | 1.27 |
| 9 | 0.125 | 0.25 | 862 | 0.96 ± 1.02 | 0.93 |
| 10 | 0.25 | 0.5 | 1,185 | 0.45 ± 1.03, reference | 0.53 |
| 11 | 0.5 | 1 | 1,347 | −0.08 ± 1.05 | 0.08 |
| 12 | 1 | 1 | 957 | −0.08 ± 1.07 | −0.24 |

#### The number of rules

| Bin | Rules from | Rules to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 1 | 1 | 905 | 3.37 ± 2.13, reference | 0.00 |
| 2 | 2 | 2 | 787 | −0.47 ± 0.32 | −0.56 |
| 3 | 3 | 4 | 1,023 | −1.07 ± 0.35 | −1.08 |
| 4 | 5 | 8 | 921 | −1.34 ± 0.38 | −1.62 |
| 5 | 9 | 16 | 721 | −1.90 ± 0.40 | −2.13 |
| 6 | 17 | 32 | 813 | −3.18 ± 0.39 | −2.69 |
| 7 | 33 | 64 | 692 | −3.82 ± 0.39 | −3.25 |
| 8 | 65 | 128 | 735 | −3.89 ± 0.39 | −3.79 |
| 9 | 129 | 256 | 364 | −3.65 ± 0.40 | −4.26 |

#### The rule number

| Bin | Rule number from | Rule number to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 1 | 1 | 6,942 | −0.00 ± 0.18, reference | 0.00 |
| 2 | 2 | 2 | 6,045 | 0.04 ± 0.12 | −0.00 |
| 3 | 3 | 4 | 5,267 | −0.03 ± 0.10 | −0.00 |
| 4 | 5 | 8 | 4,246 | −0.01 ± 0.11 | −0.00 |
| 5 | 9 | 16 | 3,324 | −0.51 ± 0.16 | −0.55 |
| 6 | 17 | 32 | 2,603 | −1.13 ± 0.14 | −1.28 |
| 7 | 33 | 64 | 1,791 | −2.24 ± 0.15 | −2.02 |
| 8 | 65 | 128 | 1,099 | −2.96 ± 0.16 | −2.76 |
| 9 | 129 | 256 | 364 | −3.21 ± 0.17 | −3.44 |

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
| Variance of the request shift, common to all requests | 4.07 ± 0.39 |
| Requests | 5,860 |
| Trials | 37,034,621 |
| Failures | 165,634 |
| Parameters | 34 |
| Removed bins | text length 1, text length 2, text length 3, text length 4 |

The variance by the load turned bins against the median request of the data, so the quantity keeps one variance: the variance by the load turns bins against the median request: p_bin_2: passport -2.41, median request +0.73 ± 0.35; p_bin_3: passport -1.88, median request +0.55 ± 0.27; p_bin_4: passport -1.31, median request +0.34 ± 0.17; p_bin_5: passport -0.92, median request +0.25 ± 0.13; p_bin_6: passport -0.29, median request +0.20 ± 0.12.

### The laws

The laws run through the bins without the poorly determined ones; a bin weighs $1/(\sigma_i^2 + \tau^2)$, its own variance and the scatter of the bins around the law, and the errors are carried by the full covariance of the bins.

**The law of the length.** A line, chosen by the smallest QAIC among 3 forms; $\chi^2 = 5.7$ over 7 bins.

$$V(u) = a + b\,u$$

- $V(u)$ — the contribution of the text length to the logit of no misfire;
- $u = \log_2(v/20)$ — the binary logarithm of the text length $v$ counted from 20 words.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $a$ | the value of the law at the zero of the abscissa | 13.72 ± 1.21 |
| $b$ | the slope | −0.42 ± 0.12 |

**The law of the share of the answer.** A line, chosen by the smallest QAIC among 2 forms; $\chi^2 = 7.2$ over 9 bins.

$$Q(q) = a + b\,q$$

- $Q(q)$ — the contribution of the share of the answer to the logit of no misfire;
- $q = s/v$ — the share of the answer already written.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $a$ | the value of the law at the zero of the abscissa | 0.31 ± 0.06 |
| $b$ | the slope | −0.32 ± 0.07 |

A fall of 0.32 over the whole answer.

**The law of the density.** A logarithm plus a line, chosen by the smallest QAIC among 4 forms; $\chi^2 = 4.2$ over 10 bins.

$$P(x) = a + b\,x + c\,p$$

- $P(x)$ — the contribution of the density to the logit of no misfire;
- $x = \log_2(p/2^{-10})$ — the binary logarithm of the density $p = m/D$ counted from $2^{-10}$, and $p$ the density itself.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $a$ | the value of the law at the zero of the abscissa | −0.88 ± 0.36 |
| $b$ | the coefficient of the logarithm of the load | 0.34 ± 0.07 |
| $c$ | the coefficient of the load | −7.44 ± 1.01 |

**The law of the number of rules.** A line, chosen by the smallest QAIC among 3 forms; $\chi^2 = 4.4$ over 8 bins.

$$M(x) = a + b\,x$$

- $M(x)$ — the contribution of the number of rules to the logit of no misfire;
- $x = \log_2 m$ — the binary logarithm of the number of rules $m$.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $a$ | the value of the law at the zero of the abscissa | −0.08 ± 0.62 |
| $b$ | the slope | −0.91 ± 0.04 |

### The level

$$\alpha_F = V(20) + Q(0) + \delta_P + M(1)$$

- $\alpha_F$ — the level of the quantity, the logit at the zero point of the loads;
- $V(20)$ — the law of the length at 20 words;
- $Q(0)$ — the law of the share of the answer at its start;
- $\delta_P$ — the maximum of the law of the density;
- $M(1)$ — the law of the number of rules at one rule.

| Term | Value ± half-width |
|---|---|
| $\alpha_F$ | 14.67 ± 1.05 |
| $V(20)$ | 13.72 ± 1.21 |
| $Q(0)$ | 0.31 ± 0.06 |
| $\delta_P$ | 0.72 ± 0.25 |
| $M(1)$ | −0.08 ± 0.62 |

The maximum of the law of the density stands at the density 0.0665. The edge of the measured area: 256 rules and 20,480 words.

### The capacities

| Capacity | q | By the law | By the bins |
|---|---|---|---|
| instruction capacity, rules | 0.5 | 67,558 (25,844–1.8·10⁵), continuation of the law | at least 256, reserve left 8.19 |
| fatigue capacity, words | 0.5 | 3.0·10¹¹ (2.0·10⁹–4.5·10¹³), continuation of the law | - |

The instruction capacity is the number of rules at the zero point. The fatigue capacity is the number of the last word of a text of the same length at the zero point.

### The bins after the correction

#### The text length

| Bin | Text, words from | Text, words to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 1 | 20 | 6 | excluded | — |
| 2 | 21 | 40 | 28 | excluded | — |
| 3 | 41 | 80 | 34 | excluded | — |
| 4 | 81 | 160 | 73 | excluded | — |
| 5 | 161 | 320 | 199 | −1.24 ± 1.27 | −1.68 |
| 6 | 321 | 640 | 246 | −2.04 ± 0.78 | −2.09 |
| 7 | 641 | 1,280 | 446 | −2.03 ± 0.89 | −2.50 |
| 8 | 1,281 | 2,560 | 693 | −3.28 ± 0.98 | −2.92 |
| 9 | 2,561 | 5,120 | 1,071 | −3.83 ± 1.02 | −3.33 |
| 10 | 5,121 | 10,240 | 1,406 | −3.74 ± 1.06 | −3.74 |
| 11 | 10,241 | 20,480 | 1,799 | −3.80 ± 1.08 | −4.15 |

#### The share of the answer

| Bin | Share from | Share to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 0 | 0.1 | 5,943 | −0.04 ± 0.02 | −0.02 |
| 2 | 0.1 | 0.2 | 5,903 | −0.01 ± 0.02 | −0.05 |
| 3 | 0.2 | 0.3 | 5,733 | −0.06 ± 0.03 | −0.08 |
| 4 | 0.3 | 0.4 | 5,561 | −0.11 ± 0.04 | −0.11 |
| 5 | 0.4 | 0.5 | 5,424 | −0.16 ± 0.04 | −0.14 |
| 6 | 0.5 | 0.6 | 5,338 | −0.19 ± 0.05 | −0.17 |
| 7 | 0.6 | 0.7 | 5,221 | −0.22 ± 0.05 | −0.21 |
| 8 | 0.7 | 0.8 | 5,258 | −0.21 ± 0.06 | −0.24 |
| 9 | 0.8 | 0.9 | 5,261 | −0.26 ± 0.06 | −0.27 |
| 10 | 0.9 | 1 | 5,350 | −0.31 ± 0.06, reference | −0.30 |

#### The density

| Bin | Density from | Density to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 0.000488 | 0.000977 | 206 | −2.04 ± 0.64 | −1.87 |
| 2 | 0.000977 | 0.00195 | 197 | −1.18 ± 0.55 | −1.48 |
| 3 | 0.00195 | 0.00391 | 363 | −1.21 ± 0.43 | −1.13 |
| 4 | 0.00391 | 0.00781 | 438 | −0.72 ± 0.41 | −0.83 |
| 5 | 0.00781 | 0.0156 | 242 | −0.74 ± 0.47 | −0.50 |
| 6 | 0.0156 | 0.0312 | 341 | −0.29 ± 0.28 | −0.26 |
| 7 | 0.0312 | 0.0625 | 352 | −0.16 ± 0.31 | −0.06 |
| 8 | 0.0625 | 0.125 | 471 | 0.12 ± 0.23 | −0.00 |
| 9 | 0.125 | 0.25 | 862 | −0.21 ± 0.21 | −0.20 |
| 10 | 0.25 | 0.5 | 1,185 | −0.72 ± 0.25, reference | −0.92 |
| 11 | 0.5 | 1 | 1,344 | −2.45 ± 0.34 | −2.44 |

#### The number of rules

| Bin | Rules from | Rules to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 1 | 1 | 905 | 0.08 ± 0.62, reference | 0.00 |
| 2 | 2 | 2 | 787 | −0.73 ± 0.23 | −0.91 |
| 3 | 3 | 4 | 826 | −1.64 ± 0.25 | −1.68 |
| 4 | 5 | 8 | 735 | −2.60 ± 0.29 | −2.57 |
| 5 | 9 | 16 | 639 | −3.51 ± 0.30 | −3.42 |
| 6 | 17 | 32 | 692 | −4.38 ± 0.32 | −4.34 |
| 7 | 33 | 64 | 538 | −5.43 ± 0.30 | −5.21 |
| 8 | 65 | 128 | 575 | −6.21 ± 0.30 | −6.04 |
| 9 | 129 | 256 | 304 | −6.47 ± 0.35 | −6.84 |

![F: V after correction](figures/F/V-after-correction.png)

![F: answer share after correction](figures/F/answer-share-after-correction.png)

![F: P after correction](figures/F/P-after-correction.png)

![F: M after correction](figures/F/M-after-correction.png)
