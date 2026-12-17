# Passport of `nvidia/nemotron-3.5-bolt-e4b`

## How this passport was made

| Condition | Value |
|---|---|
| Model | `nvidia/nemotron-3.5-bolt-e4b`, provider nvidia |
| Points purchased | from 2026-12-11 to 2026-12-17 |
| Passport built | 2026-12-17 by IEC 0.2.7 |
| Points | 3,444: 3,444 answered |
| Tokens | 18,876,132 of the prompts, 18,671,121 of the answers |
| Cost | the tariff is not recorded |
| Trials | 16,331,620 of synchronization, 878,052 of replacements, 13,948,524 of background |
| Generation | temperature 0, top-p 1, seed 20260907, at most 32,768 tokens of an answer |
| Context window | 65,536 tokens |
| Tokenizer | nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16 |
| Protocol | 0.2 |
| Vocabulary | `v1_gemma4`, sha256:9366b26b60a07149… |
| Measurement | `pilot_nemotron3_5_bolt_e4b_v82` |
| License | the passport and the data: CC BY 4.0; the code: MIT |

The method is described in `docs/05-passport-model.md` of the repository.

## The main capacities

The instruction capacity is how many rules the model holds: at this number of rules the quality falls to one half. The fatigue capacity is how many words of the answer it holds: at this word the quality falls to one half.

|  | Instruction capacity, rules | Fatigue capacity, words |
|---|---|---|
| Synchronization: a word stands on its place | 204 ± 75 \* | 98,725 ± 48,104 \* |
| Replacements: a rule word is replaced correctly | 63.7 ± 28.7 | 3,166 ± 836 |
| Background: no false replacements | 642 ± 558 \* | not determined |

\* The number continues its law beyond the measured loads.

## The standard stress test

The point of 50%: the task at which the combined error of the last word reaches one half for the median request.

| Quantity | Value |
|---|---|
| Text length, words | 2381 ± 195 |
| Number of rules | 47.6 ± 3.9 |
| Combined error of the last word, % | 50 |
| Combined error over the text for the median request, % | 22.2 ± 1.1 |

The errors at the point and the influence of the loads, by the kinds of errors. The errors of the background stand over the 100 errors; the influence is per 100 errors of the kind at the last word.

|  | Synchronization | Replacements | Background |
|---|---|---|---|
| Share of 100 errors at the point | 88.5 ± 4.1 | 11.5 ± 4.1 | 4.6 ± 2.3 |
| Errors over the text, % | 19.4 ± 1.5 | 4.0 ± 1.3 | 4.8 ± 2.3 |
| Influence of length | 37.8 ± 2.3 | 117.2 ± 9.0 | −4.0 ± 15.1 |
| Influence of density | 2.0 ± 2.0 | −13.2 ± 8.5 | 12.0 ± 8.5 |
| Influence of the number of rules | 60.2 ± 3.0 | −4.1 ± 6.4 | 92.0 ± 19.1 |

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
| Variance of the request shift, common to all requests | 3.41 ± 0.41 |
| Requests | 3,434 |
| Trials | 16,331,620 |
| Failures | 1,502,288 |
| Parameters | 129 |
| Removed bins | V1·S1, V1·S2 |

### The laws of the length grid

**The law of the length slices.** A binary exponential, chosen by the smallest QAIC among 3 forms; $\chi^2 = 49.1$ over 75 cells.

$$\eta_v(\ell) = \mu - A\cdot 2^{\gamma \ell}$$

- $\eta_v(\ell)$ — the logit of a success of a word on its place in the slice of a text length;
- $\ell = \log_2 s$ — the binary logarithm of the word number $s$ in the answer;
- $\mu$ — the own level of the slice, the plateau of its curve at $s \to 0$, in the table of the slices.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $A$ | the amplitude of the change | 0.17 ± 0.08 |
| $\gamma$ | the exponent of the change per unit of the abscissa | 0.44 ± 0.05 |

**The law of the plateau.** A slanted hyperbola, chosen by the smallest QAIC among 3 forms; $\chi^2 = 7.3$ over 10 slices.

$$\mu(u) = \mu + \frac{\kappa}{2}\left[(u - x_*) + \sqrt{(u - x_*)^2 + \omega^2}\,\right]$$

- $\mu(u)$ — the plateau of the length slices;
- $u = \log_2(v/20)$ — the binary logarithm of the text length $v$ counted from 20 words.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $\mu$ | the level | 7.89 ± 1.07 |
| $\kappa$ | the slope of the falling asymptote | 3.03 ± 1.34 |
| $x_*$ | the abscissa of the corner | 8.33 ± 0.35 |
| $\omega$ | the width of the corner | 0.0010 ± 0.00 |

On the bound of its range: $\omega$.

### The laws of the grid of the number of rules and the density

**The law of the slices of the number of rules.** A two-asymptote hyperbola with a falling line shared by the slices, chosen by the smallest QAIC among 2 forms; $\chi^2 = 44.6$ over 54 cells.

$$\eta_m(x) = \frac{1}{2}\left[(\kappa\,x + \lambda) + \mu - \sqrt{(\kappa\,x + \lambda - \mu)^2 + \kappa^2\omega^2}\,\right]$$

- $\eta_m(x)$ — the logit of the contribution of the number of rules and the density, relative to the reference cell;
- $x = \log_2(p/2^{-10})$ — the binary logarithm of the density $p = m/D$ counted from $2^{-10}$;
- $\mu$ — the own plateau of the slice of the number of rules, the level at the vanishing density, in the table of the slices.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $\kappa$ | the slope of the falling asymptote | −2.22 ± 0.24 |
| $\lambda$ | the intercept of the falling asymptote at the zero of the abscissa | 18.97 ± 2.47 |
| $\omega$ | the width of the corner | 0.59 ± 0.31 |

**The law of the number of rules.** A binary exponential, chosen by the smallest QAIC among 3 forms; $\chi^2 = 1.9$ over 7 slices.

$$M(x) = \mu - A\cdot 2^{\gamma x}$$

- $M(x)$ — the plateau of the slices of the number of rules;
- $x = \log_2 m$ — the binary logarithm of the number of rules $m$.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $\mu$ | the level | 10.95 ± 3.19 |
| $A$ | the amplitude of the change | 5.29 ± 2.81 |
| $\gamma$ | the exponent of the change per unit of the abscissa | 0.24 ± 0.09 |

### The level

$$\alpha = \delta_{VS} + \delta_M$$

- $\alpha$ — the level of the quantity, the logit at the zero point of the loads;
- $\delta_{VS}$ — the shift of the length grid: the law of the plateaus at the zero of its axis;
- $\delta_M$ — the shift of the grid of the number of rules and the density: the law of the plateaus of the slices at one rule.

| Term | Value ± half-width |
|---|---|
| $\alpha$ | 13.56 ± 0.53 |
| $\delta_{VS}$ | 7.89 ± 1.07 |
| $\delta_M$ | 5.67 ± 1.10 |

### The capacities

| Capacity | q | By the law | By the bins |
|---|---|---|---|
| instruction capacity, rules | 0.5 | 204 (141–296), continuation of the law | at least 64, reserve left 4.97 |
| fatigue capacity, words | 0.5 | 98,725 (60,647–1.6·10⁵), continuation of the law | - |

The instruction capacity is the number of rules at which the law of the number of rules, the law of the plateaus of the slices of the grid of the number of rules and the density, brings the logit to zero, and next to it the walk along those plateaus; by the law it is none when that law does not fall over its slices within its 95% interval, and more than 10¹² when its root lies past 2⁴⁰ rules. The fatigue capacity is the word at which the full law of the length grid at one rule and the vanishing density reaches zero, on a text of the same length: by the curve of the law, as for $H$.

### The bins after the correction

#### The cells of the length grid

| Cell | Text from | Text to | Word from | Word to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|---|---|
| V1·S1 | 1 | 20 | 1 | 10 | 10 | excluded | — |
| V1·S2 | 1 | 20 | 11 | 20 | 10 | excluded | — |
| V2·S1 | 21 | 40 | 1 | 10 | 33 | −2.04 ± 2.48 | −0.33 |
| V2·S2 | 21 | 40 | 11 | 20 | 33 | 1.39 ± 2.50 | −0.56 |
| V2·S3 | 21 | 40 | 21 | 40 | 33 | 1.44 ± 2.02 | −0.75 |
| V3·S1 | 41 | 80 | 1 | 10 | 59 | 0.95 ± 1.50 | −0.33 |
| V3·S2 | 41 | 80 | 11 | 20 | 59 | 0.10 ± 1.34 | −0.56 |
| V3·S3 | 41 | 80 | 21 | 40 | 59 | −0.09 ± 1.76 | −0.75 |
| V3·S4 | 41 | 80 | 41 | 80 | 59 | 1.19 ± 0.92 | −1.01 |
| V4·S1 | 81 | 160 | 1 | 10 | 133 | 1.73 ± 1.45 | −0.33 |
| V4·S2 | 81 | 160 | 11 | 20 | 133 | 0.52 ± 0.87 | −0.56 |
| V4·S3 | 81 | 160 | 21 | 40 | 133 | 0.16 ± 0.77 | −0.75 |
| V4·S4 | 81 | 160 | 41 | 80 | 133 | 0.80 ± 0.77 | −1.01 |
| V4·S5 | 81 | 160 | 81 | 160 | 133 | −1.59 ± 0.80 | −1.35 |
| V5·S1 | 161 | 320 | 1 | 10 | 257 | −0.53 ± 0.78 | −0.33 |
| V5·S2 | 161 | 320 | 11 | 20 | 257 | −0.42 ± 0.56 | −0.56 |
| V5·S3 | 161 | 320 | 21 | 40 | 257 | −1.11 ± 0.59 | −0.75 |
| V5·S4 | 161 | 320 | 41 | 80 | 257 | −1.08 ± 0.54 | −1.01 |
| V5·S5 | 161 | 320 | 81 | 160 | 257 | −1.98 ± 0.59 | −1.36 |
| V5·S6 | 161 | 320 | 161 | 320 | 257 | −1.62 ± 0.50 | −1.82 |
| V6·S1 | 321 | 640 | 1 | 10 | 400 | −0.95 ± 0.59 | −0.33 |
| V6·S2 | 321 | 640 | 11 | 20 | 400 | −1.15 ± 0.48 | −0.56 |
| V6·S3 | 321 | 640 | 21 | 40 | 400 | −1.39 ± 0.44 | −0.75 |
| V6·S4 | 321 | 640 | 41 | 80 | 400 | −1.38 ± 0.42 | −1.01 |
| V6·S5 | 321 | 640 | 81 | 160 | 400 | −2.06 ± 0.41 | −1.36 |
| V6·S6 | 321 | 640 | 161 | 320 | 400 | −2.29 ± 0.40 | −1.84 |
| V6·S7 | 321 | 640 | 321 | 640 | 400 | −3.58 ± 0.40 | −2.46 |
| V7·S1 | 641 | 1,280 | 1 | 10 | 401 | −0.04 ± 0.69 | −0.33 |
| V7·S2 | 641 | 1,280 | 11 | 20 | 401 | −0.51 ± 0.59 | −0.56 |
| V7·S3 | 641 | 1,280 | 21 | 40 | 401 | −0.86 ± 0.67 | −0.75 |
| V7·S4 | 641 | 1,280 | 41 | 80 | 401 | −0.66 ± 0.46 | −1.01 |
| V7·S5 | 641 | 1,280 | 81 | 160 | 401 | −1.26 ± 0.44 | −1.36 |
| V7·S6 | 641 | 1,280 | 161 | 320 | 401 | −1.65 ± 0.44 | −1.84 |
| V7·S7 | 641 | 1,280 | 321 | 640 | 401 | −3.46 ± 0.44 | −2.49 |
| V7·S8 | 641 | 1,280 | 641 | 1,280 | 401 | −4.53 ± 0.43 | −3.32 |
| V8·S1 | 1,281 | 2,560 | 1 | 10 | 452 | −1.42 ± 0.83 | −0.33 |
| V8·S2 | 1,281 | 2,560 | 11 | 20 | 452 | −0.98 ± 0.70 | −0.56 |
| V8·S3 | 1,281 | 2,560 | 21 | 40 | 452 | −1.39 ± 0.59 | −0.75 |
| V8·S4 | 1,281 | 2,560 | 41 | 80 | 452 | −1.51 ± 0.55 | −1.01 |
| V8·S5 | 1,281 | 2,560 | 81 | 160 | 452 | −1.84 ± 0.56 | −1.36 |
| V8·S6 | 1,281 | 2,560 | 161 | 320 | 452 | −1.87 ± 0.55 | −1.84 |
| V8·S7 | 1,281 | 2,560 | 321 | 640 | 452 | −3.20 ± 0.60 | −2.49 |
| V8·S8 | 1,281 | 2,560 | 641 | 1,280 | 452 | −4.97 ± 0.57 | −3.37 |
| V8·S9 | 1,281 | 2,560 | 1,281 | 2,560 | 452 | −5.46 ± 0.51 | −4.48 |
| V9·S1 | 2,561 | 5,120 | 1 | 10 | 630 | −1.17 ± 0.98 | −0.33 |
| V9·S2 | 2,561 | 5,120 | 11 | 20 | 630 | −1.32 ± 0.96 | −0.56 |
| V9·S3 | 2,561 | 5,120 | 21 | 40 | 630 | −2.03 ± 0.65 | −0.75 |
| V9·S4 | 2,561 | 5,120 | 41 | 80 | 630 | −2.33 ± 0.61 | −1.01 |
| V9·S5 | 2,561 | 5,120 | 81 | 160 | 630 | −2.23 ± 0.56 | −1.36 |
| V9·S6 | 2,561 | 5,120 | 161 | 320 | 630 | −2.12 ± 0.57 | −1.84 |
| V9·S7 | 2,561 | 5,120 | 321 | 640 | 630 | −2.40 ± 0.62 | −2.49 |
| V9·S8 | 2,561 | 5,120 | 641 | 1,280 | 630 | −3.75 ± 0.69 | −3.37 |
| V9·S9 | 2,561 | 5,120 | 1,281 | 2,560 | 630 | −4.86 ± 0.54 | −4.55 |
| V9·S10 | 2,561 | 5,120 | 2,561 | 5,120 | 630 | −6.22 ± 0.49 | −6.02 |
| V10·S1 | 5,121 | 10,240 | 1 | 10 | 629 | −0.21 ± 1.37 | 0.99 |
| V10·S2 | 5,121 | 10,240 | 11 | 20 | 629 | 1.99 ± 1.24 | 0.76 |
| V10·S3 | 5,121 | 10,240 | 21 | 40 | 629 | 0.17 ± 1.06 | 0.57 |
| V10·S4 | 5,121 | 10,240 | 41 | 80 | 629 | 0.06 ± 0.94 | 0.31 |
| V10·S5 | 5,121 | 10,240 | 81 | 160 | 629 | −0.05 ± 1.00 | −0.05 |
| V10·S6 | 5,121 | 10,240 | 161 | 320 | 629 | −0.70 ± 0.92 | −0.53 |
| V10·S7 | 5,121 | 10,240 | 321 | 640 | 629 | −1.03 ± 0.95 | −1.17 |
| V10·S8 | 5,121 | 10,240 | 641 | 1,280 | 629 | −1.72 ± 0.84 | −2.05 |
| V10·S9 | 5,121 | 10,240 | 1,281 | 2,560 | 629 | −3.20 ± 0.75 | −3.24 |
| V10·S10 | 5,121 | 10,240 | 2,561 | 5,120 | 629 | −4.73 ± 0.75 | −4.84 |
| V10·S11 | 5,121 | 10,240 | 5,121 | 10,240 | 629 | −6.65 ± 0.53 | −6.45 |
| V11·S1 | 10,241 | 20,480 | 1 | 10 | 440 | 1.37 ± 2.87 | 3.45 |
| V11·S2 | 10,241 | 20,480 | 11 | 20 | 440 | 3.96 ± 1.88 | 3.22 |
| V11·S3 | 10,241 | 20,480 | 21 | 40 | 440 | 3.76 ± 1.63 | 3.03 |
| V11·S4 | 10,241 | 20,480 | 41 | 80 | 440 | 2.49 ± 1.62 | 2.77 |
| V11·S5 | 10,241 | 20,480 | 81 | 160 | 440 | 1.32 ± 1.71 | 2.42 |
| V11·S6 | 10,241 | 20,480 | 161 | 320 | 440 | 1.32 ± 1.66 | 1.94 |
| V11·S7 | 10,241 | 20,480 | 321 | 640 | 440 | 1.54 ± 1.65 | 1.29 |
| V11·S8 | 10,241 | 20,480 | 641 | 1,280 | 440 | 0.68 ± 1.39 | 0.41 |
| V11·S9 | 10,241 | 20,480 | 1,281 | 2,560 | 440 | 0.07 ± 1.29 | −0.77 |
| V11·S10 | 10,241 | 20,480 | 2,561 | 5,120 | 440 | −1.86 ± 1.03 | −2.37 |
| V11·S11 | 10,241 | 20,480 | 5,121 | 10,240 | 440 | −4.25 ± 0.87 | −4.54 |
| V11·S12 | 10,241 | 20,480 | 10,241 | 20,480 | 440 | −7.52 ± 0.55 | −6.33 |

#### The plateaus of the length slices

| Slice | Text, words from | Text, words to | Cells | Level ± half-width | Law | Note |
|---|---|---|---|---|---|---|
| 1 | 21 | 40 | 3 | 0.87 ± 1.34 | 0.00 |  |
| 2 | 41 | 80 | 4 | 1.38 ± 0.79 | 0.00 |  |
| 3 | 81 | 160 | 5 | 1.01 ± 0.60 | 0.00 |  |
| 4 | 161 | 320 | 6 | −0.14 ± 0.43 | 0.00 |  |
| 5 | 321 | 640 | 7 | −0.65 ± 0.28 | 0.00 |  |
| 6 | 641 | 1,280 | 8 | −0.20 ± 0.32 | 0.00 |  |
| 7 | 1,281 | 2,560 | 9 | −0.71 ± 0.39 | 0.00 |  |
| 8 | 2,561 | 5,120 | 10 | −0.57 ± 0.48 | 0.00 |  |
| 9 | 5,121 | 10,240 | 11 | 1.35 ± 0.69 | 1.35 |  |
| 10 | 10,241 | 20,480 | 12 | 3.85 ± 1.09 | 3.85 |  |

#### The cells of the grid of the number of rules and the density

| Cell | Rules from | Rules to | Density from | Density to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|---|---|
| M1·P1 | 1 | 1 | 0.000488 | 0.000977 | 223 | −2.31 ± 0.54 | −0.03 |
| M1·P2 | 1 | 1 | 0.000977 | 0.00195 | 44 | 0.50 ± 1.30 | −0.03 |
| M1·P3 | 1 | 1 | 0.00195 | 0.00391 | 36 | 0.95 ± 0.82 | −0.04 |
| M1·P4 | 1 | 1 | 0.00391 | 0.00781 | 41 | 1.18 ± 0.93 | −0.05 |
| M1·P5 | 1 | 1 | 0.00781 | 0.0156 | 32 | 1.44 ± 0.47 | −0.07 |
| M1·P6 | 1 | 1 | 0.0156 | 0.0312 | 47 | 0.48 ± 0.69 | −0.11 |
| M1·P7 | 1 | 1 | 0.0312 | 0.0625 | 35 | −0.01 ± 0.53 | −0.24 |
| M1·P8 | 1 | 1 | 0.0625 | 0.125 | 28 | −1.37 ± 0.93 | −1.08 |
| M1·P9 | 1 | 1 | 0.125 | 0.25 | 29 | −3.75 ± 1.90 | −3.07 |
| M1·P10 | 1 | 1 | 0.25 | 0.5 | 50 | −5.67 ± 1.10, reference | −4.94 |
| M2·P2 | 2 | 2 | 0.000977 | 0.00195 | 40 | −2.48 ± 0.89 | −0.98 |
| M2·P3 | 2 | 2 | 0.00195 | 0.00391 | 41 | −2.31 ± 0.76 | −0.99 |
| M2·P4 | 2 | 2 | 0.00391 | 0.00781 | 41 | −1.15 ± 0.56 | −1.00 |
| M2·P5 | 2 | 2 | 0.00781 | 0.0156 | 50 | −0.41 ± 0.50 | −1.02 |
| M2·P6 | 2 | 2 | 0.0156 | 0.0312 | 48 | −0.44 ± 0.41 | −1.04 |
| M2·P7 | 2 | 2 | 0.0312 | 0.0625 | 79 | −0.52 ± 0.57 | −1.11 |
| M2·P8 | 2 | 2 | 0.0625 | 0.125 | 41 | −1.90 ± 0.68 | −1.49 |
| M2·P9 | 2 | 2 | 0.125 | 0.25 | 33 | −2.52 ± 0.60 | −3.13 |
| M2·P10 | 2 | 2 | 0.25 | 0.5 | 45 | −4.86 ± 1.38 | −4.96 |
| M2·P11 | 2 | 2 | 0.5 | 1 | 69 | −6.57 ± 0.71 | −7.11 |
| M3·P2 | 3 | 4 | 0.000977 | 0.00195 | 67 | −4.17 ± 0.78 | −1.87 |
| M3·P3 | 3 | 4 | 0.00195 | 0.00391 | 65 | −2.49 ± 0.67 | −1.87 |
| M3·P4 | 3 | 4 | 0.00391 | 0.00781 | 27 | −2.07 ± 0.61 | −1.88 |
| M3·P5 | 3 | 4 | 0.00781 | 0.0156 | 70 | −1.91 ± 0.61 | −1.89 |
| M3·P6 | 3 | 4 | 0.0156 | 0.0312 | 92 | −1.67 ± 0.46 | −1.92 |
| M3·P7 | 3 | 4 | 0.0312 | 0.0625 | 74 | −2.10 ± 0.54 | −1.96 |
| M3·P8 | 3 | 4 | 0.0625 | 0.125 | 120 | −2.34 ± 0.50 | −2.13 |
| M3·P9 | 3 | 4 | 0.125 | 0.25 | 95 | −3.39 ± 0.61 | −3.24 |
| M3·P10 | 3 | 4 | 0.25 | 0.5 | 59 | −4.35 ± 0.73 | −4.99 |
| M3·P11 | 3 | 4 | 0.5 | 1 | 42 | −7.51 ± 0.78 | −7.12 |
| M3·P12 | 3 | 4 | 1 | 1 | 85 | −8.30 ± 0.77 | −8.97 |
| M4·P4 | 5 | 8 | 0.00391 | 0.00781 | 38 | −3.23 ± 0.81 | −3.02 |
| M4·P5 | 5 | 8 | 0.00781 | 0.0156 | 46 | −3.18 ± 0.50 | −3.03 |
| M4·P6 | 5 | 8 | 0.0156 | 0.0312 | 95 | −3.13 ± 0.53 | −3.04 |
| M4·P7 | 5 | 8 | 0.0312 | 0.0625 | 132 | −3.14 ± 0.51 | −3.07 |
| M4·P8 | 5 | 8 | 0.0625 | 0.125 | 67 | −3.29 ± 0.59 | −3.15 |
| M4·P9 | 5 | 8 | 0.125 | 0.25 | 118 | −3.78 ± 0.59 | −3.61 |
| M4·P10 | 5 | 8 | 0.25 | 0.5 | 124 | −5.97 ± 0.71 | −5.06 |
| M4·P11 | 5 | 8 | 0.5 | 1 | 63 | −7.28 ± 0.79 | −7.14 |
| M4·P12 | 5 | 8 | 1 | 1 | 96 | −8.32 ± 0.72 | −8.98 |
| M5·P6 | 9 | 16 | 0.0156 | 0.0312 | 32 | −3.93 ± 0.43 | −4.54 |
| M5·P7 | 9 | 16 | 0.0312 | 0.0625 | 21 | −4.53 ± 0.40 | −4.55 |
| M5·P8 | 9 | 16 | 0.0625 | 0.125 | 43 | −4.56 ± 0.49 | −4.59 |
| M5·P9 | 9 | 16 | 0.125 | 0.25 | 77 | −4.28 ± 0.56 | −4.72 |
| M5·P10 | 9 | 16 | 0.25 | 0.5 | 66 | −5.19 ± 0.53 | −5.35 |
| M5·P11 | 9 | 16 | 0.5 | 1 | 56 | −7.04 ± 0.87 | −7.20 |
| M5·P12 | 9 | 16 | 1 | 1 | 108 | −9.23 ± 0.58 | −9.01 |
| M6·P8 | 17 | 32 | 0.0625 | 0.125 | 11 | −5.64 ± 0.53 | −6.22 |
| M6·P9 | 17 | 32 | 0.125 | 0.25 | 37 | −6.06 ± 0.57 | −6.27 |
| M6·P10 | 17 | 32 | 0.25 | 0.5 | 48 | −6.34 ± 0.62 | −6.42 |
| M6·P11 | 17 | 32 | 0.5 | 1 | 47 | −7.33 ± 0.62 | −7.38 |
| M6·P12 | 17 | 32 | 1 | 1 | 136 | −9.87 ± 0.56 | −9.06 |
| M7·P10 | 33 | 64 | 0.25 | 0.5 | 5 | −8.57 ± 0.93 | −8.44 |
| M7·P11 | 33 | 64 | 0.5 | 1 | 46 | −8.80 ± 0.56 | −8.59 |
| M7·P12 | 33 | 64 | 1 | 1 | 84 | −9.73 ± 0.56 | −9.33 |

#### The plateaus of the slices of the number of rules

| Slice | Rules from | Rules to | Cells | Level ± half-width | Law | Note |
|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 9 | 0.34 ± 0.15 | 0.00 |  |
| 2 | 2 | 2 | 10 | −1.09 ± 0.26 | −0.95 |  |
| 3 | 3 | 4 | 11 | −2.26 ± 0.30 | −1.84 |  |
| 4 | 5 | 8 | 9 | −3.14 ± 0.36 | −2.98 |  |
| 5 | 9 | 16 | 7 | −4.21 ± 0.37 | −4.48 |  |
| 6 | 17 | 32 | 5 | −5.83 ± 0.49 | −6.14 |  |
| 7 | 33 | 64 | 3 | −8.59 ± 0.61 | −8.32 |  |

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
| Variance of the request shift, mean over the requests | 5.46 ± 0.87 |
| Requests | 3,429 |
| Trials | 878,052 |
| Failures | 63,428 |
| Parameters | 96 |
| Removed bins | V1·S1, V1·S2, V2·S2, V2·S3 |

### The variance of the request shift

The variance of the shift depends on the load:

$$\ln\sigma_j = z_j\cdot\gamma$$

- $\sigma_j$ — the standard deviation of the shift of the request $j$;
- $z_j$ — the row of the groups of the load of the request: its text length, density and number of rules;
- $\gamma$ — the parameters of the groups.

It has 24 parameters more than one variance, and $2\,\Delta\ln L$ = 348.6. The variance of the table above is the mean over the requests. A group is taken with the other two axes averaged over the requests.

| Axis | Group | From | To | Share of the requests | $\sigma^2$ |
|---|---|---|---|---|---|
| text length, words | 1 | 21 | 160 | 0.06 | 7.35 ± 2.76 |
| text length, words | 2 | 161 | 320 | 0.07 | 6.15 ± 1.88 |
| text length, words | 3 | 321 | 640 | 0.12 | 3.10 ± 0.84 |
| text length, words | 4 | 641 | 1,280 | 0.12 | 2.37 ± 0.75 |
| text length, words | 5 | 1,281 | 2,560 | 0.13 | 2.66 ± 0.77 |
| text length, words | 6 | 2,561 | 5,120 | 0.18 | 2.55 ± 0.56 |
| text length, words | 7 | 5,121 | 10,240 | 0.18 | 2.42 ± 0.58 |
| text length, words | 8 | 10,241 | 20,480 | 0.13 | 2.41 ± 0.69 |
| density | 1 | 0.000488 | 0.000977 | 0.07 | 8.28 ± 4.96 |
| density | 2 | 0.000977 | 0.00195 | 0.04 | 8.06 ± 4.69 |
| density | 3 | 0.00195 | 0.00391 | 0.04 | 6.07 ± 2.48 |
| density | 4 | 0.00391 | 0.00781 | 0.04 | 4.93 ± 2.10 |
| density | 5 | 0.00781 | 0.0156 | 0.06 | 5.08 ± 2.37 |
| density | 6 | 0.0156 | 0.0312 | 0.09 | 4.00 ± 1.19 |
| density | 7 | 0.0312 | 0.0625 | 0.10 | 3.43 ± 0.96 |
| density | 8 | 0.0625 | 0.125 | 0.09 | 4.34 ± 1.04 |
| density | 9 | 0.125 | 0.25 | 0.11 | 3.91 ± 0.84 |
| density | 10 | 0.25 | 0.5 | 0.11 | 2.67 ± 0.62 |
| density | 11 | 0.5 | 1 | 0.09 | 2.13 ± 0.63 |
| density | 12 | 1 | 1 | 0.15 | 0.47 ± 0.20 |
| number of rules | 1 | 1 | 1 | 0.16 | 6.76 ± 2.15 |
| number of rules | 2 | 2 | 2 | 0.14 | 3.69 ± 0.84 |
| number of rules | 3 | 3 | 4 | 0.23 | 2.68 ± 0.57 |
| number of rules | 4 | 5 | 8 | 0.23 | 1.27 ± 0.24 |
| number of rules | 5 | 9 | 16 | 0.12 | 2.74 ± 0.76 |
| number of rules | 6 | 17 | 32 | 0.08 | 4.45 ± 1.34 |
| number of rules | 7 | 33 | 64 | 0.04 | 4.10 ± 1.76 |

The approximations through the groups, by the residuals in $\ln\sigma^2$, serve the eye.

| Axis | Approximation | Parameters | $\chi^2$ |
|---|---|---|---|
| text length, words | $a + b\,\log_2 v$ | $a$ = 7.30, $b$ = −0.38 | 22.3 over 8 groups |
| density | $a + b\,\log_2 p$ | $a$ = 0.93, $b$ = −0.77 | 34.4 over 12 groups |
| number of rules | $c + \frac{A}{m}$ | $c$ = 2.03, $A$ = 2.74 | 85.7 over 7 groups |

### The laws

**The law of the length slices.** A two-asymptote hyperbola, chosen by the smallest QAIC among 3 forms; $\chi^2 = 38.0$ over 72 cells.

$$\eta_v(\ell) = \frac{1}{2}\left[(\kappa\,\ell + \lambda) + \mu - \sqrt{(\kappa\,\ell + \lambda - \mu)^2 + \kappa^2\omega^2}\,\right]$$

- $\eta_v(\ell)$ — the logit of a success of a rule word on its place in the slice of a text length;
- $\ell = \log_2 s$ — the binary logarithm of the word number $s$ in the answer;
- $\mu$ — the own level of the slice, the plateau of its curve at $s \to 0$, in the table of the slices.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $\kappa$ | the slope of the falling asymptote | −1.36 ± 0.11 |
| $\lambda$ | the intercept of the falling asymptote at the zero of the abscissa | 20.40 ± 1.48 |
| $\omega$ | the width of the corner | 1.60 ± 0.43 |

**The law of the levels of the slices.** A line, chosen by the smallest QAIC among 3 forms; $\chi^2 = 3.7$ over 9 slices.

$$\mu(u) = a + b\,u$$

- $\mu(u)$ — the level of the slices;
- $u = \log_2(v/20)$ — the binary logarithm of the text length $v$ counted from 20 words.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $a$ | the value of the law at the zero of the abscissa | 15.78 ± 1.22 |
| $b$ | the slope | −1.07 ± 0.14 |

**The law of the density.** A two-slope hyperbola, chosen by the smallest QAIC among 4 forms; $\chi^2 = 1.3$ over 11 bins.

$$P(x) = \mu + \beta\,(x - x_*) + \frac{\kappa}{2}\left[(x - x_*) + \sqrt{(x - x_*)^2 + \omega^2}\,\right]$$

- $P(x)$ — the contribution of the density to the logit of a success;
- $x = \log_2(p/2^{-10})$ — the binary logarithm of the density $p = m/D$ counted from $2^{-10}$.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $\mu$ | the level at the crossing of the asymptotes | 7.00 ± 5.64 |
| $\kappa$ | the change of the slope at the corner | −6.03 ± 3.93 |
| $x_*$ | the abscissa of the corner | 8.78 ± 1.69 |
| $\omega$ | the width of the corner | 2.63 ± 1.29 |
| $\beta$ | the slope of the left asymptote | 0.96 ± 0.33 |

**The law of the number of rules.** A line, chosen by the smallest QAIC among 3 forms; $\chi^2 = 5.6$ over 6 bins.

$$M(x) = a + b\,x$$

- $M(x)$ — the contribution of the number of rules to the logit of a success;
- $x = \log_2 m$ — the binary logarithm of the number of rules $m$.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $a$ | the value of the law at the zero of the abscissa | −1.66 ± 0.66 |
| $b$ | the slope | 0.10 ± 0.11 |

**The law of the rule number.** A slanted hyperbola, chosen by the smallest QAIC among 3 forms; $\chi^2 = 1.6$ over 6 bins.

$$R(x) = \mu + \frac{\kappa}{2}\left[(x - x_*) + \sqrt{(x - x_*)^2 + \omega^2}\,\right]$$

- $R(x)$ — the contribution of the rule number to the logit of a success;
- $x = \log_2 r$ — the binary logarithm of the number $r$ of the rule in the list.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $\mu$ | the level | 0.04 ± 0.19 |
| $\kappa$ | the slope of the falling asymptote | −0.11 ± 0.12 |
| $x_*$ | the abscissa of the corner | 3.08 ± 1.81 |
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
| $\alpha$ | 11.52 ± 1.21 |
| $\mu_0$ | 15.78 ± 1.22 |
| $\mu_P$ | −2.64 ± 0.57 |
| $\lambda_M$ | −1.66 ± 0.66 |
| $\lambda_R$ | 0.04 ± 0.19 |

### The capacities

| Capacity | q | By the law | By the bins |
|---|---|---|---|
| instruction capacity, rules | 0.5 | 63.7 (40.6–100) | at least 64, reserve left 0.57 |
| fatigue capacity, words | 0.5 | 3,166 (2,431–4,123) | - |

The instruction capacity is the number of rules at which the price of the list of rules, the number of rules and the rule numbers together, spends the level. The fatigue capacity is the word at which the full law of the length grid spends it, on a text of the same length.

### The bins after the correction

#### The cells of the length grid

| Cell | Text from | Text to | Word from | Word to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|---|---|
| V1·S1 | 1 | 20 | 1 | 10 | 10 | excluded | — |
| V1·S2 | 1 | 20 | 11 | 20 | 10 | excluded | — |
| V2·S1 | 21 | 40 | 1 | 10 | 28 | −5.00 ± 1.91 | −1.45 |
| V2·S2 | 21 | 40 | 11 | 20 | 33 | excluded | — |
| V2·S3 | 21 | 40 | 21 | 40 | 33 | excluded | — |
| V3·S1 | 41 | 80 | 1 | 10 | 55 | −3.37 ± 1.91 | −2.86 |
| V3·S2 | 41 | 80 | 11 | 20 | 57 | −3.34 ± 1.89 | −3.10 |
| V3·S3 | 41 | 80 | 21 | 40 | 59 | −2.65 ± 2.06 | −3.45 |
| V3·S4 | 41 | 80 | 41 | 80 | 59 | −3.95 ± 1.11 | −4.15 |
| V4·S1 | 81 | 160 | 1 | 10 | 125 | −3.58 ± 2.02 | −3.27 |
| V4·S2 | 81 | 160 | 11 | 20 | 123 | −2.08 ± 1.97 | −3.46 |
| V4·S3 | 81 | 160 | 21 | 40 | 128 | −4.32 ± 0.93 | −3.74 |
| V4·S4 | 81 | 160 | 41 | 80 | 132 | −4.05 ± 1.06 | −4.32 |
| V4·S5 | 81 | 160 | 81 | 160 | 133 | −4.91 ± 0.93 | −5.21 |
| V5·S1 | 161 | 320 | 1 | 10 | 237 | −3.50 ± 1.70 | −3.95 |
| V5·S2 | 161 | 320 | 11 | 20 | 240 | −3.88 ± 1.42 | −4.09 |
| V5·S3 | 161 | 320 | 21 | 40 | 245 | −4.14 ± 1.02 | −4.27 |
| V5·S4 | 161 | 320 | 41 | 80 | 254 | −5.11 ± 0.91 | −4.66 |
| V5·S5 | 161 | 320 | 81 | 160 | 257 | −5.51 ± 0.90 | −5.44 |
| V5·S6 | 161 | 320 | 161 | 320 | 257 | −5.91 ± 0.89 | −6.46 |
| V6·S1 | 321 | 640 | 1 | 10 | 355 | −5.70 ± 0.96 | −5.38 |
| V6·S2 | 321 | 640 | 11 | 20 | 355 | −5.71 ± 1.00 | −5.46 |
| V6·S3 | 321 | 640 | 21 | 40 | 382 | −5.16 ± 0.98 | −5.55 |
| V6·S4 | 321 | 640 | 41 | 80 | 389 | −5.32 ± 0.96 | −5.72 |
| V6·S5 | 321 | 640 | 81 | 160 | 395 | −6.21 ± 0.89 | −6.09 |
| V6·S6 | 321 | 640 | 161 | 320 | 400 | −6.89 ± 0.88 | −6.83 |
| V6·S7 | 321 | 640 | 321 | 640 | 399 | −7.98 ± 0.89 | −7.78 |
| V7·S1 | 641 | 1,280 | 1 | 10 | 320 | −5.95 ± 1.13 | −5.99 |
| V7·S2 | 641 | 1,280 | 11 | 20 | 321 | −6.93 ± 1.19 | −6.06 |
| V7·S3 | 641 | 1,280 | 21 | 40 | 356 | −5.97 ± 1.14 | −6.13 |
| V7·S4 | 641 | 1,280 | 41 | 80 | 377 | −5.78 ± 1.06 | −6.25 |
| V7·S5 | 641 | 1,280 | 81 | 160 | 390 | −6.39 ± 0.97 | −6.51 |
| V7·S6 | 641 | 1,280 | 161 | 320 | 393 | −7.03 ± 0.94 | −7.07 |
| V7·S7 | 641 | 1,280 | 321 | 640 | 395 | −8.43 ± 0.94 | −7.99 |
| V7·S8 | 641 | 1,280 | 641 | 1,280 | 385 | −9.29 ± 0.96 | −9.09 |
| V8·S1 | 1,281 | 2,560 | 1 | 10 | 249 | −8.36 ± 1.22 | −7.34 |
| V8·S2 | 1,281 | 2,560 | 11 | 20 | 243 | −6.54 ± 1.49 | −7.39 |
| V8·S3 | 1,281 | 2,560 | 21 | 40 | 304 | −7.30 ± 1.50 | −7.43 |
| V8·S4 | 1,281 | 2,560 | 41 | 80 | 360 | −6.91 ± 1.27 | −7.50 |
| V8·S5 | 1,281 | 2,560 | 81 | 160 | 382 | −7.54 ± 1.14 | −7.62 |
| V8·S6 | 1,281 | 2,560 | 161 | 320 | 420 | −7.62 ± 1.11 | −7.88 |
| V8·S7 | 1,281 | 2,560 | 321 | 640 | 434 | −8.76 ± 1.07 | −8.42 |
| V8·S8 | 1,281 | 2,560 | 641 | 1,280 | 442 | −9.74 ± 1.06 | −9.36 |
| V8·S9 | 1,281 | 2,560 | 1,281 | 2,560 | 447 | −10.31 ± 1.06 | −10.44 |
| V9·S1 | 2,561 | 5,120 | 1 | 10 | 281 | −9.21 ± 1.33 | −8.79 |
| V9·S2 | 2,561 | 5,120 | 11 | 20 | 276 | −8.46 ± 1.79 | −8.83 |
| V9·S3 | 2,561 | 5,120 | 21 | 40 | 346 | −8.60 ± 1.45 | −8.85 |
| V9·S4 | 2,561 | 5,120 | 41 | 80 | 432 | −8.89 ± 1.24 | −8.90 |
| V9·S5 | 2,561 | 5,120 | 81 | 160 | 497 | −8.95 ± 1.19 | −8.96 |
| V9·S6 | 2,561 | 5,120 | 161 | 320 | 543 | −8.95 ± 1.18 | −9.08 |
| V9·S7 | 2,561 | 5,120 | 321 | 640 | 574 | −9.47 ± 1.15 | −9.32 |
| V9·S8 | 2,561 | 5,120 | 641 | 1,280 | 605 | −9.95 ± 1.13 | −9.84 |
| V9·S9 | 2,561 | 5,120 | 1,281 | 2,560 | 620 | −10.56 ± 1.12 | −10.75 |
| V9·S10 | 2,561 | 5,120 | 2,561 | 5,120 | 616 | −11.39 ± 1.12 | −11.73 |
| V10·S1 | 5,121 | 10,240 | 1 | 10 | 178 | −10.15 ± 1.41 | −9.07 |
| V10·S2 | 5,121 | 10,240 | 11 | 20 | 179 | −9.05 ± 1.70 | −9.10 |
| V10·S3 | 5,121 | 10,240 | 21 | 40 | 225 | −9.16 ± 1.68 | −9.13 |
| V10·S4 | 5,121 | 10,240 | 41 | 80 | 273 | −8.42 ± 1.55 | −9.16 |
| V10·S5 | 5,121 | 10,240 | 81 | 160 | 316 | −9.20 ± 1.35 | −9.22 |
| V10·S6 | 5,121 | 10,240 | 161 | 320 | 360 | −9.31 ± 1.29 | −9.33 |
| V10·S7 | 5,121 | 10,240 | 321 | 640 | 410 | −9.54 ± 1.21 | −9.53 |
| V10·S8 | 5,121 | 10,240 | 641 | 1,280 | 455 | −9.75 ± 1.19 | −9.98 |
| V10·S9 | 5,121 | 10,240 | 1,281 | 2,560 | 521 | −10.55 ± 1.18 | −10.81 |
| V10·S10 | 5,121 | 10,240 | 2,561 | 5,120 | 593 | −11.74 ± 1.14 | −11.93 |
| V10·S11 | 5,121 | 10,240 | 5,121 | 10,240 | 596 | −12.82 ± 1.12 | −13.01 |
| V11·S1 | 10,241 | 20,480 | 1 | 10 | 82 | −8.34 ± 2.88 | −10.02 |
| V11·S2 | 10,241 | 20,480 | 11 | 20 | 94 | −8.70 ± 4.22 | −10.05 |
| V11·S3 | 10,241 | 20,480 | 21 | 40 | 136 | −9.89 ± 1.89 | −10.07 |
| V11·S4 | 10,241 | 20,480 | 41 | 80 | 195 | −10.01 ± 2.27 | −10.09 |
| V11·S5 | 10,241 | 20,480 | 81 | 160 | 255 | −9.99 ± 1.68 | −10.14 |
| V11·S6 | 10,241 | 20,480 | 161 | 320 | 302 | −10.02 ± 1.50 | −10.21 |
| V11·S7 | 10,241 | 20,480 | 321 | 640 | 335 | −10.46 ± 1.35 | −10.33 |
| V11·S8 | 10,241 | 20,480 | 641 | 1,280 | 395 | −10.86 ± 1.28 | −10.58 |
| V11·S9 | 10,241 | 20,480 | 1,281 | 2,560 | 409 | −11.34 ± 1.22 | −11.15 |
| V11·S10 | 10,241 | 20,480 | 2,561 | 5,120 | 425 | −12.15 ± 1.18 | −12.09 |
| V11·S11 | 10,241 | 20,480 | 5,121 | 10,240 | 423 | −13.40 ± 1.14 | −13.26 |
| V11·S12 | 10,241 | 20,480 | 10,241 | 20,480 | 374 | −14.56 ± 1.15 | −14.30 |

#### The levels of the length slices

| Slice | Text, words from | Text, words to | Cells | Level ± half-width | Law | Note |
|---|---|---|---|---|---|---|
| 1 | 21 | 40 | 1 | — | — | not determined: fewer than two cells |
| 2 | 41 | 80 | 4 | −2.59 ± 1.66 | −2.12 |  |
| 3 | 81 | 160 | 5 | −3.03 ± 1.25 | −3.05 |  |
| 4 | 161 | 320 | 6 | −3.74 ± 1.07 | −4.09 |  |
| 5 | 321 | 640 | 7 | −5.21 ± 0.86 | −5.13 |  |
| 6 | 641 | 1,280 | 8 | −5.84 ± 0.90 | −6.17 |  |
| 7 | 1,281 | 2,560 | 9 | −7.21 ± 0.89 | −7.19 |  |
| 8 | 2,561 | 5,120 | 10 | −8.68 ± 0.77 | −8.13 |  |
| 9 | 5,121 | 10,240 | 11 | −8.96 ± 0.84 | −9.18 |  |
| 10 | 10,241 | 20,480 | 12 | −9.92 ± 1.04 | −10.14 |  |

#### The density

| Bin | Density from | Density to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 0.000488 | 0.000977 | 223 | −0.64 ± 0.82 | −0.36 |
| 2 | 0.000977 | 0.00195 | 151 | 0.56 ± 0.60 | 0.39 |
| 3 | 0.00195 | 0.00391 | 142 | 1.12 ± 0.53 | 1.21 |
| 4 | 0.00391 | 0.00781 | 147 | 2.09 ± 0.50 | 2.00 |
| 5 | 0.00781 | 0.0156 | 198 | 2.70 ± 0.54 | 2.69 |
| 6 | 0.0156 | 0.0312 | 314 | 3.16 ± 0.56 | 3.24 |
| 7 | 0.0312 | 0.0625 | 341 | 3.67 ± 0.55 | 3.64 |
| 8 | 0.0625 | 0.125 | 310 | 3.81 ± 0.56 | 3.82 |
| 9 | 0.125 | 0.25 | 389 | 3.54 ± 0.51 | 3.53 |
| 10 | 0.25 | 0.5 | 397 | 2.64 ± 0.57, reference | 2.66 |
| 11 | 0.5 | 1 | 323 | 0.77 ± 0.71 | 0.78 |
| 12 | 1 | 1 | 509 | −1.59 ± 0.76 | −1.60 |

#### The number of rules

| Bin | Rules from | Rules to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 1 | 1 | 565 | 1.66 ± 0.66, reference | 0.00 |
| 2 | 2 | 2 | 487 | 0.62 ± 0.20 | 0.10 |
| 3 | 3 | 4 | 796 | 0.01 ± 0.25 | 0.18 |
| 4 | 5 | 8 | 779 | −0.20 ± 0.33 | 0.27 |
| 5 | 9 | 16 | 403 | 0.28 ± 0.47 | 0.36 |
| 6 | 17 | 32 | 279 | 0.61 ± 0.57 | 0.45 |
| 7 | 33 | 64 | 135 | 0.74 ± 0.61 | 0.54 |

#### The rule number

| Bin | Rule number from | Rule number to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 1 | 1 | 3,443 | −0.04 ± 0.19, reference | 0.00 |
| 2 | 2 | 2 | 2,879 | −0.02 ± 0.17 | −0.00 |
| 3 | 3 | 4 | 2,392 | −0.04 ± 0.11 | −0.00 |
| 4 | 5 | 8 | 1,596 | 0.04 ± 0.08 | −0.00 |
| 5 | 9 | 16 | 817 | −0.03 ± 0.18 | −0.06 |
| 6 | 17 | 32 | 414 | −0.19 ± 0.16 | −0.16 |
| 7 | 33 | 64 | 135 | −0.21 ± 0.25 | −0.27 |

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
| Variance of the request shift, mean over the requests | 5.37 ± 1.66 |
| Requests | 2,881 |
| Trials | 13,948,524 |
| Failures | 70,362 |
| Parameters | 33 |
| Removed bins | text length 1, text length 2, text length 3 |

### The variance of the request shift

The variance of the shift depends on the load:

$$\ln\sigma_j = z_j\cdot\gamma$$

- $\sigma_j$ — the standard deviation of the shift of the request $j$;
- $z_j$ — the row of the groups of the load of the request: its text length, density and number of rules;
- $\gamma$ — the parameters of the groups.

It has 22 parameters more than one variance, and $2\,\Delta\ln L$ = 361.5. The variance of the table above is the mean over the requests. A group is taken with the other two axes averaged over the requests.

| Axis | Group | From | To | Share of the requests | $\sigma^2$ |
|---|---|---|---|---|---|
| text length, words | 1 | 81 | 320 | 0.07 | 6.18 ± 4.39 |
| text length, words | 2 | 321 | 640 | 0.08 | 2.79 ± 1.22 |
| text length, words | 3 | 641 | 1,280 | 0.10 | 3.37 ± 1.06 |
| text length, words | 4 | 1,281 | 2,560 | 0.16 | 2.27 ± 0.50 |
| text length, words | 5 | 2,561 | 5,120 | 0.22 | 2.34 ± 0.44 |
| text length, words | 6 | 5,121 | 10,240 | 0.22 | 2.84 ± 0.58 |
| text length, words | 7 | 10,241 | 20,480 | 0.15 | 3.33 ± 0.85 |
| density | 1 | 0.000488 | 0.000977 | 0.08 | 1.73 ± 0.64 |
| density | 2 | 0.000977 | 0.00195 | 0.05 | 1.66 ± 0.65 |
| density | 3 | 0.00195 | 0.00391 | 0.05 | 0.74 ± 0.30 |
| density | 4 | 0.00391 | 0.00781 | 0.05 | 0.87 ± 0.29 |
| density | 5 | 0.00781 | 0.0156 | 0.07 | 1.53 ± 0.49 |
| density | 6 | 0.0156 | 0.0312 | 0.11 | 2.21 ± 0.63 |
| density | 7 | 0.0312 | 0.0625 | 0.12 | 3.19 ± 0.86 |
| density | 8 | 0.0625 | 0.125 | 0.11 | 3.39 ± 1.10 |
| density | 9 | 0.125 | 0.25 | 0.13 | 5.81 ± 1.35 |
| density | 10 | 0.25 | 0.5 | 0.13 | 5.22 ± 1.33 |
| density | 11 | 0.5 | 1 | 0.10 | 5.65 ± 2.39 |
| number of rules | 1 | 1 | 1 | 0.19 | 6.77 ± 1.74 |
| number of rules | 2 | 2 | 2 | 0.16 | 4.48 ± 0.93 |
| number of rules | 3 | 3 | 4 | 0.24 | 3.76 ± 0.70 |
| number of rules | 4 | 5 | 8 | 0.24 | 1.87 ± 0.33 |
| number of rules | 5 | 9 | 16 | 0.10 | 1.32 ± 0.35 |
| number of rules | 6 | 17 | 32 | 0.05 | 0.61 ± 0.36 |
| number of rules | 7 | 33 | 64 | 0.02 | 0.33 ± 0.34 |

The approximations through the groups, by the residuals in $\ln\sigma^2$, serve the eye.

| Axis | Approximation | Parameters | $\chi^2$ |
|---|---|---|---|
| text length, words | $c + \frac{A}{v}$ | $c$ = 2.56, $A$ = 372.24 | 11.4 over 7 groups |
| density | $a + b\,\log_2 p$ | $a$ = 4.71, $b$ = 0.35 | 80.3 over 11 groups |
| number of rules | $c + \frac{A}{1 + m/m_0}$ | $c$ = 0.0058, $A$ = 11.07, $m_0$ = 1.52 | 3.9 over 7 groups |

### The laws

The laws run through the bins without the poorly determined ones; a bin weighs $1/(\sigma_i^2 + \tau^2)$, its own variance and the scatter of the bins around the law, and the errors are carried by the full covariance of the bins.

**The law of the length.** A line, chosen by the smallest QAIC among 3 forms; $\chi^2 = 9.0$ over 8 bins.

$$V(u) = a + b\,u$$

- $V(u)$ — the contribution of the text length to the logit of no misfire;
- $u = \log_2(v/20)$ — the binary logarithm of the text length $v$ counted from 20 words.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $a$ | the value of the law at the zero of the abscissa | 9.38 ± 0.93 |
| $b$ | the slope | −0.0072 ± 0.12 |

**The law of the share of the answer.** A line, chosen by the smallest QAIC among 2 forms; $\chi^2 = 3.5$ over 9 bins.

$$Q(q) = a + b\,q$$

- $Q(q)$ — the contribution of the share of the answer to the logit of no misfire;
- $q = s/v$ — the share of the answer already written.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $a$ | the value of the law at the zero of the abscissa | −0.29 ± 0.10 |
| $b$ | the slope | 0.28 ± 0.12 |

A fall of −0.28 over the whole answer.

**The law of the density.** A logarithm plus a line, chosen by the smallest QAIC among 4 forms; $\chi^2 = 6.1$ over 10 bins.

$$P(x) = a + b\,x + c\,p$$

- $P(x)$ — the contribution of the density to the logit of no misfire;
- $x = \log_2(p/2^{-10})$ — the binary logarithm of the density $p = m/D$ counted from $2^{-10}$, and $p$ the density itself.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $a$ | the value of the law at the zero of the abscissa | −1.86 ± 0.52 |
| $b$ | the coefficient of the logarithm of the load | 0.38 ± 0.07 |
| $c$ | the coefficient of the load | −3.87 ± 1.69 |

**The law of the number of rules.** A line, chosen by the smallest QAIC among 3 forms; $\chi^2 = 3.0$ over 6 bins.

$$M(x) = a + b\,x$$

- $M(x)$ — the contribution of the number of rules to the logit of no misfire;
- $x = \log_2 m$ — the binary logarithm of the number of rules $m$.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $a$ | the value of the law at the zero of the abscissa | −0.43 ± 0.45 |
| $b$ | the slope | −0.96 ± 0.16 |

### The level

$$\alpha_F = V(20) + Q(0) + \delta_P + M(1)$$

- $\alpha_F$ — the level of the quantity, the logit at the zero point of the loads;
- $V(20)$ — the law of the length at 20 words;
- $Q(0)$ — the law of the share of the answer at its start;
- $\delta_P$ — the maximum of the law of the density;
- $M(1)$ — the law of the number of rules at one rule.

| Term | Value ± half-width |
|---|---|
| $\alpha_F$ | 8.97 ± 1.08 |
| $V(20)$ | 9.38 ± 0.93 |
| $Q(0)$ | −0.29 ± 0.10 |
| $\delta_P$ | 0.30 ± 0.40 |
| $M(1)$ | −0.43 ± 0.45 |

The maximum of the law of the density stands at the density 0.1407. The edge of the measured area: 64 rules and 20,480 words.

### The capacities

| Capacity | q | By the law | By the bins |
|---|---|---|---|
| instruction capacity, rules | 0.5 | 642 (269–1,530), continuation of the law | at least 64, reserve left 3.74 |
| fatigue capacity, words | 0.5 | none: the law gives no root | - |

The instruction capacity is the number of rules at the zero point. The fatigue capacity is the number of the last word of a text of the same length at the zero point.

### The bins after the correction

#### The text length

| Bin | Text, words from | Text, words to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 1 | 20 | 7 | excluded | — |
| 2 | 21 | 40 | 16 | excluded | — |
| 3 | 41 | 80 | 31 | excluded | — |
| 4 | 81 | 160 | 65 | 2.01 ± 2.53 | −0.02 |
| 5 | 161 | 320 | 128 | 1.58 ± 1.16 | −0.03 |
| 6 | 321 | 640 | 238 | −0.08 ± 0.66 | −0.04 |
| 7 | 641 | 1,280 | 299 | −0.05 ± 0.76 | −0.04 |
| 8 | 1,281 | 2,560 | 452 | −0.36 ± 0.96 | −0.05 |
| 9 | 2,561 | 5,120 | 630 | −0.08 ± 0.99 | −0.06 |
| 10 | 5,121 | 10,240 | 629 | −0.03 ± 1.04 | −0.06 |
| 11 | 10,241 | 20,480 | 440 | 0.08 ± 1.06 | −0.07 |

#### The share of the answer

| Bin | Share from | Share to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 0 | 0.1 | 2,921 | −0.00 ± 0.06 | 0.01 |
| 2 | 0.1 | 0.2 | 2,918 | 0.03 ± 0.05 | 0.04 |
| 3 | 0.2 | 0.3 | 2,906 | 0.07 ± 0.04 | 0.07 |
| 4 | 0.3 | 0.4 | 2,885 | 0.10 ± 0.05 | 0.10 |
| 5 | 0.4 | 0.5 | 2,862 | 0.16 ± 0.06 | 0.13 |
| 6 | 0.5 | 0.6 | 2,845 | 0.13 ± 0.08 | 0.15 |
| 7 | 0.6 | 0.7 | 2,840 | 0.18 ± 0.10 | 0.18 |
| 8 | 0.7 | 0.8 | 2,822 | 0.19 ± 0.10 | 0.21 |
| 9 | 0.8 | 0.9 | 2,774 | 0.25 ± 0.11 | 0.24 |
| 10 | 0.9 | 1 | 2,744 | 0.29 ± 0.10, reference | 0.27 |

#### The density

| Bin | Density from | Density to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 0.000488 | 0.000977 | 223 | −2.09 ± 0.60 | −2.36 |
| 2 | 0.000977 | 0.00195 | 151 | −1.88 ± 0.50 | −2.03 |
| 3 | 0.00195 | 0.00391 | 142 | −1.88 ± 0.36 | −1.65 |
| 4 | 0.00391 | 0.00781 | 147 | −1.55 ± 0.28 | −1.27 |
| 5 | 0.00781 | 0.0156 | 198 | −0.69 ± 0.31 | −0.92 |
| 6 | 0.0156 | 0.0312 | 314 | −0.55 ± 0.27 | −0.60 |
| 7 | 0.0312 | 0.0625 | 341 | −0.18 ± 0.33 | −0.31 |
| 8 | 0.0625 | 0.125 | 310 | −0.22 ± 0.28 | −0.08 |
| 9 | 0.125 | 0.25 | 389 | 0.08 ± 0.28 | −0.00 |
| 10 | 0.25 | 0.5 | 397 | −0.30 ± 0.40, reference | −0.16 |
| 11 | 0.5 | 1 | 323 | −0.81 ± 0.61 | −0.78 |

#### The number of rules

| Bin | Rules from | Rules to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 1 | 1 | 565 | 0.43 ± 0.45, reference | 0.00 |
| 2 | 2 | 2 | 487 | −0.62 ± 0.29 | −0.96 |
| 3 | 3 | 4 | 711 | −1.81 ± 0.34 | −1.73 |
| 4 | 5 | 8 | 683 | −3.03 ± 0.34 | −2.57 |
| 5 | 9 | 16 | 295 | −3.48 ± 0.57 | −3.52 |
| 6 | 17 | 32 | 143 | −4.23 ± 0.80 | −4.36 |
| 7 | 33 | 64 | 51 | −5.23 ± 1.02 | −5.41 |

![F: V after correction](figures/F/V-after-correction.png)

![F: answer share after correction](figures/F/answer-share-after-correction.png)

![F: P after correction](figures/F/P-after-correction.png)

![F: M after correction](figures/F/M-after-correction.png)

![F: spread V](figures/F/spread-V.png)

![F: spread P](figures/F/spread-P.png)

![F: spread M](figures/F/spread-M.png)
