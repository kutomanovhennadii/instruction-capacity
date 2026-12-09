# Passport of `baidu/ernie-5.5-flash-preview:free`

## How this passport was made

| Condition | Value |
|---|---|
| Model | `baidu/ernie-5.5-flash-preview:free`, provider openrouter |
| Points purchased | from 2026-12-01 to 2026-12-07 |
| Passport built | 2026-12-07 by IEC 0.2.6 |
| Points | 4,253: 4,113 answered, 140 with a failed call |
| Tokens | 106,883,471 of the prompts, 96,150,261 of the answers |
| Cost | the tariff is not recorded |
| Trials | 85,723,560 of synchronization, 8,345,568 of replacements, 55,011,896 of background |
| Generation | temperature 0, top-p 1, seed 20260907, at most 921,600 tokens of an answer |
| Context window | 1,024,000 tokens |
| Tokenizer | baidu/ERNIE-5.5-Flash-Preview |
| Protocol | 0.2 |
| Vocabulary | `v1_ernie`, sha256:7ec2556e9b69ea42… |
| Measurement | `pilot_ernie_5_5_flash_preview_v70` |
| License | the passport and the data: CC BY 4.0; the code: MIT |

The method is described in `docs/05-passport-model.md` of the repository.

## The main capacities

The instruction capacity is how many rules the model holds: at this number of rules the quality falls to one half. The fatigue capacity is how many words of the answer it holds: at this word the quality falls to one half.

|  | Instruction capacity, rules | Fatigue capacity, words |
|---|---|---|
| Synchronization: a word stands on its place | 4,292 ± 2,807 \* | 73,247 ± 6,844 |
| Replacements: a rule word is replaced correctly | 37.5 ± 5.6 | (2.2 ± 5.2)·10⁷ \* |
| Background: no false replacements | 384,953 ± 731,396 \* | (3.2 ± 159.7)·10³⁶ \* |

\* The number continues its law beyond the measured loads. An error larger than the number means that the capacity is known only roughly; its 95% interval stands in the section of the quantity.

## The standard stress test

The point of 50%: the task at which the combined error of the last word reaches one half for the median request.

| Quantity | Value |
|---|---|
| Text length, words | 12343 ± 1159 |
| Number of rules | 246.9 ± 23.2 |
| Combined error of the last word, % | 50 |
| Combined error over the text for the median request, % | 35.8 ± 4.4 |

The errors at the point and the influence of the loads, by the kinds of errors. The errors of the background stand over the 100 errors; the influence is per 100 errors of the kind at the last word.

|  | Synchronization | Replacements | Background |
|---|---|---|---|
| Share of 100 errors at the point | 26.2 ± 17.6 | 73.8 ± 17.6 | 2.1 ± 0.7 |
| Errors over the text, % | 2.0 ± 1.4 | 34.5 ± 5.2 | 1.2 ± 0.4 |
| Influence of length | 42.9 ± 2.4 | 42.5 ± 5.3 | 9.9 ± 7.5 |
| Influence of density | 22.4 ± 4.1 | −10.1 ± 9.3 | 53.3 ± 5.1 |
| Influence of the number of rules | 34.7 ± 3.9 | 67.7 ± 9.9 | 36.8 ± 6.7 |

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
| Variance of the request shift, common to all requests | 18.80 ± 3.96 |
| Requests | 4,081 |
| Trials | 85,723,560 |
| Failures | 22,373,650 |
| Parameters | 172 |
| Removed bins | V1·S1, V1·S2, V2·S1, V2·S2, V2·S3, V3·S1, V3·S2, V3·S4, V4·S2, V4·S4 |

### The laws of the length grid

**The law of the length slices.** A two-asymptote hyperbola, chosen by the smallest QAIC among 3 forms; $\chi^2 = 75.0$ over 93 cells.

$$\eta_v(\ell) = \frac{1}{2}\left[(\kappa\,\ell + \lambda) + \mu - \sqrt{(\kappa\,\ell + \lambda - \mu)^2 + \kappa^2\omega^2}\,\right]$$

- $\eta_v(\ell)$ — the logit of a success of a word on its place in the slice of a text length;
- $\ell = \log_2 s$ — the binary logarithm of the word number $s$ in the answer;
- $\mu$ — the own level of the slice, the plateau of its curve at $s \to 0$, in the table of the slices.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $\kappa$ | the slope of the falling asymptote | −7.86 ± 1.47 |
| $\lambda$ | the intercept of the falling asymptote at the zero of the abscissa | 125.94 ± 24.61 |
| $\omega$ | the width of the corner | 2.71 ± 0.36 |

**The law of the plateau.** A slanted hyperbola, chosen by the smallest QAIC among 3 forms; $\chi^2 = 8.0$ over 10 slices.

$$\mu(u) = \mu + \frac{\kappa}{2}\left[(u - x_*) + \sqrt{(u - x_*)^2 + \omega^2}\,\right]$$

- $\mu(u)$ — the plateau of the length slices;
- $u = \log_2(v/20)$ — the binary logarithm of the text length $v$ counted from 20 words.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $\mu$ | the level | 22.22 ± 2.43 |
| $\kappa$ | the slope of the falling asymptote | −97.78 ± 225.38 |
| $x_*$ | the abscissa of the corner | 11.76 ± 0.00 |
| $\omega$ | the width of the corner | 0.25 ± 0.57 |

On the bound of its range: $x_*$.

### The laws of the grid of the number of rules and the density

**The law of the slices of the number of rules.** A two-asymptote hyperbola with a falling line shared by the slices, chosen by the smallest QAIC among 2 forms; $\chi^2 = 61.8$ over 78 cells.

$$\eta_m(x) = \frac{1}{2}\left[(\kappa\,x + \lambda) + \mu - \sqrt{(\kappa\,x + \lambda - \mu)^2 + \kappa^2\omega^2}\,\right]$$

- $\eta_m(x)$ — the logit of the contribution of the number of rules and the density, relative to the reference cell;
- $x = \log_2(p/2^{-10})$ — the binary logarithm of the density $p = m/D$ counted from $2^{-10}$;
- $\mu$ — the own plateau of the slice of the number of rules, the level at the vanishing density, in the table of the slices.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $\kappa$ | the slope of the falling asymptote | −8.58 ± 1.20 |
| $\lambda$ | the intercept of the falling asymptote at the zero of the abscissa | 75.54 ± 12.82 |
| $\omega$ | the width of the corner | 1.47 ± 0.26 |

**The law of the number of rules.** A binary exponential, chosen by the smallest QAIC among 3 forms; $\chi^2 = 1.5$ over 10 slices.

$$M(x) = \mu - A\cdot 2^{\gamma x}$$

- $M(x)$ — the plateau of the slices of the number of rules;
- $x = \log_2 m$ — the binary logarithm of the number of rules $m$.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $\mu$ | the level | 10.39 ± 2.29 |
| $A$ | the amplitude of the change | 1.61 ± 0.91 |
| $\gamma$ | the exponent of the change per unit of the abscissa | 0.36 ± 0.09 |

### The level

$$\alpha = \delta_{VS} + \delta_M$$

- $\alpha$ — the level of the quantity, the logit at the zero point of the loads;
- $\delta_{VS}$ — the shift of the length grid: the law of the plateaus at the zero of its axis;
- $\delta_M$ — the shift of the grid of the number of rules and the density: the law of the plateaus of the slices at one rule.

| Term | Value ± half-width |
|---|---|
| $\alpha$ | 31.00 ± 1.79 |
| $\delta_{VS}$ | 22.22 ± 2.43 |
| $\delta_M$ | 8.78 ± 1.96 |

### The capacities

| Capacity | q | By the law | By the bins |
|---|---|---|---|
| instruction capacity, rules | 0.5 | 4,292 (2,231–8,255), continuation of the law | at least 512, reserve left 18.71 |
| fatigue capacity, words | 0.5 | 73,247 (66,714–80,421) | - |

The instruction capacity is the number of rules at which the law of the number of rules, the law of the plateaus of the slices of the grid of the number of rules and the density, brings the logit to zero, and next to it the walk along those plateaus; by the law it is none when that law does not fall over its slices within its 95% interval, and more than 10¹² when its root lies past 2⁴⁰ rules. The fatigue capacity is the word at which the full law of the length grid at one rule and the vanishing density reaches zero, on a text of the same length: by the curve of the law, as for $H$.

### The bins after the correction

#### The cells of the length grid

| Cell | Text from | Text to | Word from | Word to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|---|---|
| V1·S1 | 1 | 20 | 1 | 10 | 10 | excluded | — |
| V1·S2 | 1 | 20 | 11 | 20 | 10 | excluded | — |
| V2·S1 | 21 | 40 | 1 | 10 | 22 | excluded | — |
| V2·S2 | 21 | 40 | 11 | 20 | 22 | excluded | — |
| V2·S3 | 21 | 40 | 21 | 40 | 22 | excluded | — |
| V3·S1 | 41 | 80 | 1 | 10 | 39 | excluded | — |
| V3·S2 | 41 | 80 | 11 | 20 | 39 | excluded | — |
| V3·S3 | 41 | 80 | 21 | 40 | 39 | −3.37 ± 3.71 | −1.84 |
| V3·S4 | 41 | 80 | 41 | 80 | 39 | excluded | — |
| V4·S1 | 81 | 160 | 1 | 10 | 138 | −2.40 ± 4.10 | −1.46 |
| V4·S2 | 81 | 160 | 11 | 20 | 138 | excluded | — |
| V4·S3 | 81 | 160 | 21 | 40 | 138 | 7.78 ± 3.91 | −1.86 |
| V4·S4 | 81 | 160 | 41 | 80 | 138 | excluded | — |
| V4·S5 | 81 | 160 | 81 | 160 | 138 | 4.82 ± 4.75 | −2.34 |
| V5·S1 | 161 | 320 | 1 | 10 | 206 | 0.94 ± 2.50 | −1.47 |
| V5·S2 | 161 | 320 | 11 | 20 | 206 | −0.61 ± 2.01 | −1.71 |
| V5·S3 | 161 | 320 | 21 | 40 | 206 | 0.59 ± 2.39 | −1.88 |
| V5·S4 | 161 | 320 | 41 | 80 | 206 | −0.31 ± 2.17 | −2.09 |
| V5·S5 | 161 | 320 | 81 | 160 | 206 | −0.97 ± 1.79 | −2.37 |
| V5·S6 | 161 | 320 | 161 | 320 | 206 | −0.76 ± 1.54 | −2.72 |
| V6·S1 | 321 | 640 | 1 | 10 | 233 | −3.44 ± 2.87 | −1.50 |
| V6·S2 | 321 | 640 | 11 | 20 | 233 | −3.97 ± 2.17 | −1.73 |
| V6·S3 | 321 | 640 | 21 | 40 | 233 | −4.40 ± 2.82 | −1.90 |
| V6·S4 | 321 | 640 | 41 | 80 | 233 | −4.67 ± 1.98 | −2.12 |
| V6·S5 | 321 | 640 | 81 | 160 | 233 | −2.08 ± 1.60 | −2.39 |
| V6·S6 | 321 | 640 | 161 | 320 | 233 | −2.24 ± 1.77 | −2.76 |
| V6·S7 | 321 | 640 | 321 | 640 | 233 | −2.43 ± 1.67 | −3.24 |
| V7·S1 | 641 | 1,280 | 1 | 10 | 296 | −3.43 ± 1.47 | −1.54 |
| V7·S2 | 641 | 1,280 | 11 | 20 | 296 | −2.84 ± 1.89 | −1.77 |
| V7·S3 | 641 | 1,280 | 21 | 40 | 296 | −2.91 ± 1.57 | −1.94 |
| V7·S4 | 641 | 1,280 | 41 | 80 | 296 | −1.60 ± 1.78 | −2.15 |
| V7·S5 | 641 | 1,280 | 81 | 160 | 296 | −2.87 ± 1.47 | −2.43 |
| V7·S6 | 641 | 1,280 | 161 | 320 | 296 | −2.15 ± 1.43 | −2.79 |
| V7·S7 | 641 | 1,280 | 321 | 640 | 296 | −2.71 ± 1.39 | −3.30 |
| V7·S8 | 641 | 1,280 | 641 | 1,280 | 296 | −4.02 ± 1.38 | −3.99 |
| V8·S1 | 1,281 | 2,560 | 1 | 10 | 317 | −4.72 ± 1.58 | −1.59 |
| V8·S2 | 1,281 | 2,560 | 11 | 20 | 317 | −2.61 ± 2.45 | −1.82 |
| V8·S3 | 1,281 | 2,560 | 21 | 40 | 317 | −3.42 ± 2.04 | −1.99 |
| V8·S4 | 1,281 | 2,560 | 41 | 80 | 317 | −3.61 ± 1.57 | −2.20 |
| V8·S5 | 1,281 | 2,560 | 81 | 160 | 317 | −4.00 ± 1.54 | −2.48 |
| V8·S6 | 1,281 | 2,560 | 161 | 320 | 317 | −3.51 ± 1.57 | −2.84 |
| V8·S7 | 1,281 | 2,560 | 321 | 640 | 317 | −3.93 ± 1.44 | −3.34 |
| V8·S8 | 1,281 | 2,560 | 641 | 1,280 | 317 | −5.54 ± 1.36 | −4.06 |
| V8·S9 | 1,281 | 2,560 | 1,281 | 2,560 | 317 | −7.22 ± 1.35 | −5.11 |
| V9·S1 | 2,561 | 5,120 | 1 | 10 | 422 | −2.99 ± 1.88 | −1.66 |
| V9·S2 | 2,561 | 5,120 | 11 | 20 | 422 | −3.15 ± 2.08 | −1.89 |
| V9·S3 | 2,561 | 5,120 | 21 | 40 | 422 | −1.69 ± 1.88 | −2.06 |
| V9·S4 | 2,561 | 5,120 | 41 | 80 | 422 | −2.89 ± 1.66 | −2.28 |
| V9·S5 | 2,561 | 5,120 | 81 | 160 | 422 | −3.06 ± 1.60 | −2.55 |
| V9·S6 | 2,561 | 5,120 | 161 | 320 | 422 | −2.12 ± 1.65 | −2.91 |
| V9·S7 | 2,561 | 5,120 | 321 | 640 | 422 | −2.88 ± 1.47 | −3.41 |
| V9·S8 | 2,561 | 5,120 | 641 | 1,280 | 422 | −4.99 ± 1.43 | −4.13 |
| V9·S9 | 2,561 | 5,120 | 1,281 | 2,560 | 422 | −6.67 ± 1.39 | −5.21 |
| V9·S10 | 2,561 | 5,120 | 2,561 | 5,120 | 422 | −8.96 ± 1.36 | −6.86 |
| V10·S1 | 5,121 | 10,240 | 1 | 10 | 481 | −3.09 ± 3.04 | −1.79 |
| V10·S2 | 5,121 | 10,240 | 11 | 20 | 481 | −2.74 ± 3.04 | −2.02 |
| V10·S3 | 5,121 | 10,240 | 21 | 40 | 481 | −0.71 ± 1.98 | −2.19 |
| V10·S4 | 5,121 | 10,240 | 41 | 80 | 481 | −1.80 ± 2.17 | −2.40 |
| V10·S5 | 5,121 | 10,240 | 81 | 160 | 481 | −2.57 ± 2.56 | −2.67 |
| V10·S6 | 5,121 | 10,240 | 161 | 320 | 481 | −2.99 ± 2.18 | −3.04 |
| V10·S7 | 5,121 | 10,240 | 321 | 640 | 481 | −4.74 ± 2.33 | −3.53 |
| V10·S8 | 5,121 | 10,240 | 641 | 1,280 | 481 | −6.02 ± 1.72 | −4.24 |
| V10·S9 | 5,121 | 10,240 | 1,281 | 2,560 | 481 | −7.27 ± 1.55 | −5.32 |
| V10·S10 | 5,121 | 10,240 | 2,561 | 5,120 | 481 | −9.44 ± 1.44 | −7.02 |
| V10·S11 | 5,121 | 10,240 | 5,121 | 10,240 | 481 | −11.02 ± 1.50 | −9.64 |
| V11·S1 | 10,241 | 20,480 | 1 | 10 | 531 | −2.25 ± 2.58 | −2.05 |
| V11·S2 | 10,241 | 20,480 | 11 | 20 | 531 | −1.77 ± 2.72 | −2.28 |
| V11·S3 | 10,241 | 20,480 | 21 | 40 | 531 | −2.88 ± 2.28 | −2.45 |
| V11·S4 | 10,241 | 20,480 | 41 | 80 | 531 | −1.97 ± 2.60 | −2.66 |
| V11·S5 | 10,241 | 20,480 | 81 | 160 | 531 | −2.41 ± 2.39 | −2.93 |
| V11·S6 | 10,241 | 20,480 | 161 | 320 | 531 | −2.33 ± 2.41 | −3.29 |
| V11·S7 | 10,241 | 20,480 | 321 | 640 | 531 | −3.77 ± 2.33 | −3.78 |
| V11·S8 | 10,241 | 20,480 | 641 | 1,280 | 531 | −4.99 ± 1.76 | −4.48 |
| V11·S9 | 10,241 | 20,480 | 1,281 | 2,560 | 531 | −6.26 ± 1.67 | −5.54 |
| V11·S10 | 10,241 | 20,480 | 2,561 | 5,120 | 531 | −7.76 ± 1.61 | −7.21 |
| V11·S11 | 10,241 | 20,480 | 5,121 | 10,240 | 531 | −10.02 ± 1.47 | −9.90 |
| V11·S12 | 10,241 | 20,480 | 10,241 | 20,480 | 531 | −12.27 ± 1.46 | −13.79 |
| V12·S1 | 20,481 | 40,960 | 1 | 10 | 815 | −3.75 ± 6.91 | −2.78 |
| V12·S2 | 20,481 | 40,960 | 11 | 20 | 815 | 0.41 ± 6.50 | −3.00 |
| V12·S3 | 20,481 | 40,960 | 21 | 40 | 815 | −0.64 ± 6.60 | −3.17 |
| V12·S4 | 20,481 | 40,960 | 41 | 80 | 815 | −1.30 ± 7.03 | −3.37 |
| V12·S5 | 20,481 | 40,960 | 81 | 160 | 815 | −2.83 ± 5.24 | −3.64 |
| V12·S6 | 20,481 | 40,960 | 161 | 320 | 815 | −2.44 ± 5.20 | −3.98 |
| V12·S7 | 20,481 | 40,960 | 321 | 640 | 815 | −2.54 ± 5.11 | −4.46 |
| V12·S8 | 20,481 | 40,960 | 641 | 1,280 | 815 | −4.41 ± 4.26 | −5.14 |
| V12·S9 | 20,481 | 40,960 | 1,281 | 2,560 | 815 | −5.49 ± 3.88 | −6.15 |
| V12·S10 | 20,481 | 40,960 | 2,561 | 5,120 | 815 | −8.55 ± 2.57 | −7.76 |
| V12·S11 | 20,481 | 40,960 | 5,121 | 10,240 | 815 | −9.88 ± 2.19 | −10.32 |
| V12·S12 | 20,481 | 40,960 | 10,241 | 20,480 | 815 | −13.71 ± 1.94 | −14.23 |
| V12·S13 | 20,481 | 40,960 | 20,481 | 40,960 | 815 | −17.82 ± 1.72 | −19.31 |
| V13·S1 | 40,961 | 81,920 | 1 | 10 | 603 | −16.91 ± 2.48 | −12.55 |
| V13·S2 | 40,961 | 81,920 | 11 | 20 | 603 | −15.16 ± 3.94 | −12.74 |
| V13·S3 | 40,961 | 81,920 | 21 | 40 | 603 | −11.53 ± 16.68 | −12.86 |
| V13·S4 | 40,961 | 81,920 | 41 | 80 | 603 | −11.71 ± 17.54 | −13.02 |
| V13·S5 | 40,961 | 81,920 | 81 | 160 | 603 | −15.25 ± 2.79 | −13.22 |
| V13·S6 | 40,961 | 81,920 | 161 | 320 | 603 | −14.15 ± 3.22 | −13.46 |
| V13·S7 | 40,961 | 81,920 | 321 | 640 | 603 | −15.11 ± 3.01 | −13.79 |
| V13·S8 | 40,961 | 81,920 | 641 | 1,280 | 603 | −14.41 ± 2.97 | −14.22 |
| V13·S9 | 40,961 | 81,920 | 1,281 | 2,560 | 603 | −13.87 ± 3.30 | −14.84 |
| V13·S10 | 40,961 | 81,920 | 2,561 | 5,120 | 603 | −13.48 ± 3.26 | −15.75 |
| V13·S11 | 40,961 | 81,920 | 5,121 | 10,240 | 603 | −14.99 ± 2.56 | −17.17 |
| V13·S12 | 40,961 | 81,920 | 10,241 | 20,480 | 603 | −18.35 ± 2.11 | −19.44 |
| V13·S13 | 40,961 | 81,920 | 20,481 | 40,960 | 603 | −22.46 ± 1.70 | −22.98 |
| V13·S14 | 40,961 | 81,920 | 40,961 | 81,920 | 603 | −30.00 ± 1.69 | −32.21 |

#### The plateaus of the length slices

| Slice | Text, words from | Text, words to | Cells | Level ± half-width | Law | Note |
|---|---|---|---|---|---|---|
| 1 | 41 | 80 | 1 | — | — | not determined: fewer than two cells |
| 2 | 81 | 160 | 3 | 5.15 ± 3.62 | −0.17 |  |
| 3 | 161 | 320 | 6 | 1.69 ± 1.40 | −0.19 |  |
| 4 | 321 | 640 | 7 | −1.07 ± 1.33 | −0.21 |  |
| 5 | 641 | 1,280 | 8 | −0.59 ± 1.17 | −0.25 |  |
| 6 | 1,281 | 2,560 | 9 | −1.90 ± 1.26 | −0.30 |  |
| 7 | 2,561 | 5,120 | 10 | −1.09 ± 1.34 | −0.38 |  |
| 8 | 5,121 | 10,240 | 11 | −1.57 ± 1.80 | −0.51 |  |
| 9 | 10,241 | 20,480 | 12 | −0.73 ± 2.03 | −0.78 |  |
| 10 | 20,481 | 40,960 | 13 | −0.50 ± 4.00 | −1.52 |  |
| 11 | 40,961 | 81,920 | 14 | −12.01 ± 2.90 | −12.01 |  |

#### The cells of the grid of the number of rules and the density

| Cell | Rules from | Rules to | Density from | Density to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|---|---|
| M1·P1 | 1 | 1 | 0.000488 | 0.000977 | 55 | −1.90 ± 0.98 | −0.54 |
| M1·P2 | 1 | 1 | 0.000977 | 0.00195 | 77 | −1.78 ± 1.38 | −0.62 |
| M1·P3 | 1 | 1 | 0.00195 | 0.00391 | 25 | −4.09 ± 2.44 | −0.72 |
| M1·P4 | 1 | 1 | 0.00391 | 0.00781 | 44 | −0.53 ± 1.01 | −0.85 |
| M1·P5 | 1 | 1 | 0.00781 | 0.0156 | 78 | 0.49 ± 1.18 | −1.00 |
| M1·P6 | 1 | 1 | 0.0156 | 0.0312 | 58 | 0.07 ± 1.55 | −1.25 |
| M1·P7 | 1 | 1 | 0.0312 | 0.0625 | 38 | −1.25 ± 1.28 | −1.66 |
| M1·P8 | 1 | 1 | 0.0625 | 0.125 | 51 | −6.50 ± 5.54 | −2.42 |
| M1·P9 | 1 | 1 | 0.125 | 0.25 | 55 | −3.01 ± 1.81 | −4.11 |
| M1·P10 | 1 | 1 | 0.25 | 0.5 | 66 | −8.78 ± 1.96, reference | −8.26 |
| M2·P2 | 2 | 2 | 0.000977 | 0.00195 | 48 | −2.20 ± 0.93 | −1.07 |
| M2·P3 | 2 | 2 | 0.00195 | 0.00391 | 57 | −1.63 ± 0.92 | −1.17 |
| M2·P4 | 2 | 2 | 0.00391 | 0.00781 | 44 | −1.96 ± 1.03 | −1.30 |
| M2·P5 | 2 | 2 | 0.00781 | 0.0156 | 47 | −1.65 ± 2.77 | −1.44 |
| M2·P6 | 2 | 2 | 0.0156 | 0.0312 | 41 | −2.15 ± 1.26 | −1.69 |
| M2·P7 | 2 | 2 | 0.0312 | 0.0625 | 38 | −3.82 ± 4.39 | −2.09 |
| M2·P8 | 2 | 2 | 0.0625 | 0.125 | 43 | −1.61 ± 1.49 | −2.82 |
| M2·P9 | 2 | 2 | 0.125 | 0.25 | 63 | −4.00 ± 1.89 | −4.43 |
| M2·P10 | 2 | 2 | 0.25 | 0.5 | 54 | −9.23 ± 1.67 | −8.43 |
| M2·P11 | 2 | 2 | 0.5 | 1 | 71 | −14.70 ± 1.88 | −14.82 |
| M3·P2 | 3 | 4 | 0.000977 | 0.00195 | 76 | −1.72 ± 0.78 | −1.57 |
| M3·P3 | 3 | 4 | 0.00195 | 0.00391 | 55 | −1.03 ± 0.82 | −1.67 |
| M3·P4 | 3 | 4 | 0.00391 | 0.00781 | 38 | −1.80 ± 1.04 | −1.80 |
| M3·P5 | 3 | 4 | 0.00781 | 0.0156 | 43 | 0.21 ± 1.85 | −1.94 |
| M3·P6 | 3 | 4 | 0.0156 | 0.0312 | 37 | −1.07 ± 1.58 | −2.18 |
| M3·P7 | 3 | 4 | 0.0312 | 0.0625 | 34 | −3.53 ± 1.84 | −2.56 |
| M3·P8 | 3 | 4 | 0.0625 | 0.125 | 47 | −2.34 ± 0.88 | −3.26 |
| M3·P9 | 3 | 4 | 0.125 | 0.25 | 45 | −3.11 ± 1.26 | −4.80 |
| M3·P10 | 3 | 4 | 0.25 | 0.5 | 50 | −9.27 ± 1.97 | −8.63 |
| M3·P11 | 3 | 4 | 0.5 | 1 | 51 | −17.38 ± 1.69 | −14.90 |
| M3·P12 | 3 | 4 | 1 | 1 | 119 | −21.74 ± 1.53 | −21.00 |
| M4·P3 | 5 | 8 | 0.00195 | 0.00391 | 50 | −2.80 ± 1.28 | −2.39 |
| M4·P4 | 5 | 8 | 0.00391 | 0.00781 | 39 | −2.29 ± 1.37 | −2.52 |
| M4·P5 | 5 | 8 | 0.00781 | 0.0156 | 24 | −3.16 ± 2.73 | −2.66 |
| M4·P6 | 5 | 8 | 0.0156 | 0.0312 | 33 | −3.14 ± 2.32 | −2.89 |
| M4·P7 | 5 | 8 | 0.0312 | 0.0625 | 45 | −2.13 ± 2.53 | −3.25 |
| M4·P8 | 5 | 8 | 0.0625 | 0.125 | 54 | −8.03 ± 2.69 | −3.92 |
| M4·P9 | 5 | 8 | 0.125 | 0.25 | 48 | −4.60 ± 2.41 | −5.34 |
| M4·P10 | 5 | 8 | 0.25 | 0.5 | 51 | −7.29 ± 1.44 | −8.94 |
| M4·P11 | 5 | 8 | 0.5 | 1 | 102 | −15.03 ± 1.69 | −15.03 |
| M4·P12 | 5 | 8 | 1 | 1 | 69 | −20.79 ± 1.63 | −21.07 |
| M5·P4 | 9 | 16 | 0.00391 | 0.00781 | 31 | −3.94 ± 1.99 | −3.41 |
| M5·P5 | 9 | 16 | 0.00781 | 0.0156 | 34 | −2.85 ± 1.46 | −3.54 |
| M5·P6 | 9 | 16 | 0.0156 | 0.0312 | 31 | −4.65 ± 2.38 | −3.76 |
| M5·P7 | 9 | 16 | 0.0312 | 0.0625 | 26 | −3.74 ± 2.11 | −4.11 |
| M5·P8 | 9 | 16 | 0.0625 | 0.125 | 38 | −5.56 ± 2.26 | −4.72 |
| M5·P9 | 9 | 16 | 0.125 | 0.25 | 86 | −5.76 ± 2.54 | −6.03 |
| M5·P10 | 9 | 16 | 0.25 | 0.5 | 58 | −7.21 ± 1.59 | −9.35 |
| M5·P11 | 9 | 16 | 0.5 | 1 | 62 | −14.95 ± 2.40 | −15.21 |
| M5·P12 | 9 | 16 | 1 | 1 | 54 | −20.27 ± 1.53 | −21.16 |
| M6·P5 | 17 | 32 | 0.00781 | 0.0156 | 30 | −4.36 ± 1.35 | −4.59 |
| M6·P6 | 17 | 32 | 0.0156 | 0.0312 | 26 | −2.62 ± 1.40 | −4.80 |
| M6·P7 | 17 | 32 | 0.0312 | 0.0625 | 46 | −4.75 ± 1.84 | −5.12 |
| M6·P8 | 17 | 32 | 0.0625 | 0.125 | 48 | −4.99 ± 1.72 | −5.69 |
| M6·P9 | 17 | 32 | 0.125 | 0.25 | 52 | −6.95 ± 1.46 | −6.87 |
| M6·P10 | 17 | 32 | 0.25 | 0.5 | 71 | −11.22 ± 1.62 | −9.87 |
| M6·P11 | 17 | 32 | 0.5 | 1 | 85 | −13.94 ± 1.60 | −15.43 |
| M6·P12 | 17 | 32 | 1 | 1 | 97 | −21.26 ± 1.41 | −21.27 |
| M7·P6 | 33 | 64 | 0.0156 | 0.0312 | 38 | −6.67 ± 2.50 | −6.33 |
| M7·P7 | 33 | 64 | 0.0312 | 0.0625 | 25 | −6.42 ± 2.03 | −6.62 |
| M7·P8 | 33 | 64 | 0.0625 | 0.125 | 31 | −8.13 ± 3.23 | −7.13 |
| M7·P9 | 33 | 64 | 0.125 | 0.25 | 47 | −8.95 ± 1.40 | −8.15 |
| M7·P10 | 33 | 64 | 0.25 | 0.5 | 64 | −11.87 ± 1.67 | −10.72 |
| M7·P11 | 33 | 64 | 0.5 | 1 | 168 | −15.59 ± 1.65 | −15.82 |
| M7·P12 | 33 | 64 | 1 | 1 | 64 | −20.68 ± 1.60 | −21.46 |
| M8·P7 | 65 | 128 | 0.0312 | 0.0625 | 31 | −6.07 ± 1.37 | −8.31 |
| M8·P8 | 65 | 128 | 0.0625 | 0.125 | 39 | −8.30 ± 1.49 | −8.75 |
| M8·P9 | 65 | 128 | 0.125 | 0.25 | 25 | −11.68 ± 1.79 | −9.62 |
| M8·P10 | 65 | 128 | 0.25 | 0.5 | 48 | −13.11 ± 1.35 | −11.78 |
| M8·P11 | 65 | 128 | 0.5 | 1 | 66 | −16.64 ± 1.53 | −16.32 |
| M8·P12 | 65 | 128 | 1 | 1 | 67 | −21.14 ± 1.42 | −21.72 |
| M9·P8 | 129 | 256 | 0.0625 | 0.125 | 17 | −10.95 ± 1.74 | −11.16 |
| M9·P9 | 129 | 256 | 0.125 | 0.25 | 24 | −12.54 ± 1.88 | −11.86 |
| M9·P10 | 129 | 256 | 0.25 | 0.5 | 47 | −13.58 ± 1.33 | −13.53 |
| M9·P11 | 129 | 256 | 0.5 | 1 | 113 | −19.18 ± 1.34 | −17.24 |
| M9·P12 | 129 | 256 | 1 | 1 | 50 | −21.41 ± 1.55 | −22.17 |
| M10·P10 | 257 | 512 | 0.25 | 0.5 | 31 | −15.04 ± 1.47 | −15.92 |
| M10·P11 | 257 | 512 | 0.5 | 1 | 46 | −18.98 ± 1.65 | −18.71 |
| M10·P12 | 257 | 512 | 1 | 1 | 34 | −23.63 ± 1.78 | −22.92 |

#### The plateaus of the slices of the number of rules

| Slice | Rules from | Rules to | Cells | Level ± half-width | Law | Note |
|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 9 | −0.16 ± 0.40 | 0.00 |  |
| 2 | 2 | 2 | 10 | −0.86 ± 0.46 | −0.46 |  |
| 3 | 3 | 4 | 11 | −0.41 ± 0.47 | −0.97 |  |
| 4 | 5 | 8 | 10 | −1.87 ± 0.74 | −1.70 |  |
| 5 | 9 | 16 | 9 | −2.42 ± 0.90 | −2.60 |  |
| 6 | 17 | 32 | 8 | −3.03 ± 0.82 | −3.67 |  |
| 7 | 33 | 64 | 7 | −5.85 ± 1.32 | −5.25 |  |
| 8 | 65 | 128 | 6 | −6.96 ± 1.09 | −7.01 |  |
| 9 | 129 | 256 | 5 | −10.09 ± 1.37 | −9.58 |  |
| 10 | 257 | 512 | 3 | −12.29 ± 1.72 | −12.73 |  |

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
| Variance of the request shift, common to all requests | 8.80 ± 1.21 |
| Requests | 4,103 |
| Trials | 8,345,568 |
| Failures | 1,450,597 |
| Parameters | 128 |
| Removed bins | V1·S1, V1·S2, V2·S1, V2·S3, V3·S1 |

### The laws

**The law of the length slices.** A two-asymptote hyperbola, chosen by the smallest QAIC among 3 forms; $\chi^2 = 57.1$ over 98 cells.

$$\eta_v(\ell) = \frac{1}{2}\left[(\kappa\,\ell + \lambda) + \mu - \sqrt{(\kappa\,\ell + \lambda - \mu)^2 + \kappa^2\omega^2}\,\right]$$

- $\eta_v(\ell)$ — the logit of a success of a rule word on its place in the slice of a text length;
- $\ell = \log_2 s$ — the binary logarithm of the word number $s$ in the answer;
- $\mu$ — the own level of the slice, the plateau of its curve at $s \to 0$, in the table of the slices.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $\kappa$ | the slope of the falling asymptote | −0.61 ± 0.21 |
| $\lambda$ | the intercept of the falling asymptote at the zero of the abscissa | 17.60 ± 3.34 |
| $\omega$ | the width of the corner | 1.91 ± 0.63 |

**The law of the levels of the slices.** A line, chosen by the smallest QAIC among 3 forms; $\chi^2 = 5.6$ over 11 slices.

$$\mu(u) = a + b\,u$$

- $\mu(u)$ — the level of the slices;
- $u = \log_2(v/20)$ — the binary logarithm of the text length $v$ counted from 20 words.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $a$ | the value of the law at the zero of the abscissa | 13.39 ± 1.20 |
| $b$ | the slope | −0.38 ± 0.10 |

**The law of the density.** A two-slope hyperbola, chosen by the smallest QAIC among 4 forms; $\chi^2 = 3.1$ over 10 bins.

$$P(x) = \mu + \beta\,(x - x_*) + \frac{\kappa}{2}\left[(x - x_*) + \sqrt{(x - x_*)^2 + \omega^2}\,\right]$$

- $P(x)$ — the contribution of the density to the logit of a success;
- $x = \log_2(p/2^{-10})$ — the binary logarithm of the density $p = m/D$ counted from $2^{-10}$.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $\mu$ | the level at the crossing of the asymptotes | 0.91 ± 1.55 |
| $\kappa$ | the change of the slope at the corner | −1.16 ± 1.10 |
| $x_*$ | the abscissa of the corner | 8.06 ± 1.47 |
| $\omega$ | the width of the corner | 0.79 ± 3.59 |
| $\beta$ | the slope of the left asymptote | 0.25 ± 0.21 |

**The law of the number of rules.** A line, chosen by the smallest QAIC among 3 forms; $\chi^2 = 10.9$ over 9 bins.

$$M(x) = a + b\,x$$

- $M(x)$ — the contribution of the number of rules to the logit of a success;
- $x = \log_2 m$ — the binary logarithm of the number of rules $m$.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $a$ | the value of the law at the zero of the abscissa | −2.75 ± 1.04 |
| $b$ | the slope | −0.77 ± 0.07 |

**The law of the rule number.** A slanted hyperbola, chosen by the smallest QAIC among 3 forms; $\chi^2 = 7.7$ over 9 bins.

$$R(x) = \mu + \frac{\kappa}{2}\left[(x - x_*) + \sqrt{(x - x_*)^2 + \omega^2}\,\right]$$

- $R(x)$ — the contribution of the rule number to the logit of a success;
- $x = \log_2 r$ — the binary logarithm of the number $r$ of the rule in the list.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $\mu$ | the level | 1.19 ± 0.35 |
| $\kappa$ | the slope of the falling asymptote | −0.33 ± 0.04 |
| $x_*$ | the abscissa of the corner | 3.77 ± 0.37 |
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
| $\alpha$ | 10.66 ± 1.23 |
| $\mu_0$ | 13.39 ± 1.20 |
| $\mu_P$ | −1.16 ± 0.85 |
| $\lambda_M$ | −2.75 ± 1.04 |
| $\lambda_R$ | 1.19 ± 0.35 |

### The capacities

| Capacity | q | By the law | By the bins |
|---|---|---|---|
| instruction capacity, rules | 0.5 | 37.5 (32.4–43.5) | 35.9 |
| fatigue capacity, words | 0.5 | 2.2·10⁷ (2.0·10⁶–2.4·10⁸), continuation of the law | - |

The instruction capacity is the number of rules at which the price of the list of rules, the number of rules and the rule numbers together, spends the level. The fatigue capacity is the word at which the full law of the length grid spends it, on a text of the same length.

### The bins after the correction

#### The cells of the length grid

| Cell | Text from | Text to | Word from | Word to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|---|---|
| V1·S1 | 1 | 20 | 1 | 10 | 10 | excluded | — |
| V1·S2 | 1 | 20 | 11 | 20 | 10 | excluded | — |
| V2·S1 | 21 | 40 | 1 | 10 | 17 | excluded | — |
| V2·S2 | 21 | 40 | 11 | 20 | 22 | −1.77 ± 2.87 | −0.52 |
| V2·S3 | 21 | 40 | 21 | 40 | 22 | excluded | — |
| V3·S1 | 41 | 80 | 1 | 10 | 37 | excluded | — |
| V3·S2 | 41 | 80 | 11 | 20 | 36 | 1.19 ± 3.24 | 1.23 |
| V3·S3 | 41 | 80 | 21 | 40 | 39 | 0.77 ± 3.24 | 0.86 |
| V3·S4 | 41 | 80 | 41 | 80 | 39 | 0.72 ± 3.24 | 0.41 |
| V4·S1 | 81 | 160 | 1 | 10 | 125 | −2.20 ± 1.26 | −0.60 |
| V4·S2 | 81 | 160 | 11 | 20 | 132 | −0.40 ± 1.27 | −0.64 |
| V4·S3 | 81 | 160 | 21 | 40 | 135 | −0.42 ± 1.22 | −0.68 |
| V4·S4 | 81 | 160 | 41 | 80 | 138 | −0.01 ± 1.16 | −0.75 |
| V4·S5 | 81 | 160 | 81 | 160 | 138 | −0.19 ± 1.36 | −0.87 |
| V5·S1 | 161 | 320 | 1 | 10 | 178 | −2.69 ± 0.84 | −1.76 |
| V5·S2 | 161 | 320 | 11 | 20 | 189 | −1.90 ± 1.10 | −1.78 |
| V5·S3 | 161 | 320 | 21 | 40 | 196 | −1.39 ± 0.99 | −1.80 |
| V5·S4 | 161 | 320 | 41 | 80 | 202 | −1.63 ± 0.92 | −1.82 |
| V5·S5 | 161 | 320 | 81 | 160 | 205 | −1.67 ± 0.90 | −1.86 |
| V5·S6 | 161 | 320 | 161 | 320 | 206 | −1.52 ± 0.87 | −1.93 |
| V6·S1 | 321 | 640 | 1 | 10 | 198 | −3.37 ± 0.86 | −1.59 |
| V6·S2 | 321 | 640 | 11 | 20 | 197 | −0.83 ± 0.96 | −1.61 |
| V6·S3 | 321 | 640 | 21 | 40 | 222 | −1.11 ± 0.85 | −1.63 |
| V6·S4 | 321 | 640 | 41 | 80 | 222 | −1.32 ± 0.91 | −1.66 |
| V6·S5 | 321 | 640 | 81 | 160 | 225 | −1.56 ± 0.85 | −1.71 |
| V6·S6 | 321 | 640 | 161 | 320 | 232 | −1.83 ± 0.80 | −1.79 |
| V6·S7 | 321 | 640 | 321 | 640 | 233 | −1.77 ± 0.80 | −1.94 |
| V7·S1 | 641 | 1,280 | 1 | 10 | 231 | −3.99 ± 0.93 | −2.82 |
| V7·S2 | 641 | 1,280 | 11 | 20 | 224 | −2.51 ± 0.95 | −2.83 |
| V7·S3 | 641 | 1,280 | 21 | 40 | 246 | −2.62 ± 0.95 | −2.84 |
| V7·S4 | 641 | 1,280 | 41 | 80 | 276 | −2.41 ± 0.93 | −2.85 |
| V7·S5 | 641 | 1,280 | 81 | 160 | 289 | −2.70 ± 0.91 | −2.87 |
| V7·S6 | 641 | 1,280 | 161 | 320 | 293 | −2.84 ± 0.90 | −2.90 |
| V7·S7 | 641 | 1,280 | 321 | 640 | 296 | −2.94 ± 0.90 | −2.95 |
| V7·S8 | 641 | 1,280 | 641 | 1,280 | 296 | −3.05 ± 0.90 | −3.02 |
| V8·S1 | 1,281 | 2,560 | 1 | 10 | 240 | −3.98 ± 0.87 | −3.08 |
| V8·S2 | 1,281 | 2,560 | 11 | 20 | 239 | −2.83 ± 0.89 | −3.09 |
| V8·S3 | 1,281 | 2,560 | 21 | 40 | 259 | −2.72 ± 0.89 | −3.10 |
| V8·S4 | 1,281 | 2,560 | 41 | 80 | 284 | −2.77 ± 0.88 | −3.11 |
| V8·S5 | 1,281 | 2,560 | 81 | 160 | 293 | −2.94 ± 0.88 | −3.13 |
| V8·S6 | 1,281 | 2,560 | 161 | 320 | 310 | −3.11 ± 0.87 | −3.15 |
| V8·S7 | 1,281 | 2,560 | 321 | 640 | 310 | −3.26 ± 0.86 | −3.19 |
| V8·S8 | 1,281 | 2,560 | 641 | 1,280 | 317 | −3.40 ± 0.86 | −3.25 |
| V8·S9 | 1,281 | 2,560 | 1,281 | 2,560 | 314 | −3.46 ± 0.86 | −3.35 |
| V9·S1 | 2,561 | 5,120 | 1 | 10 | 276 | −4.23 ± 0.92 | −3.24 |
| V9·S2 | 2,561 | 5,120 | 11 | 20 | 283 | −3.18 ± 0.96 | −3.25 |
| V9·S3 | 2,561 | 5,120 | 21 | 40 | 316 | −2.94 ± 0.94 | −3.26 |
| V9·S4 | 2,561 | 5,120 | 41 | 80 | 331 | −2.85 ± 0.93 | −3.27 |
| V9·S5 | 2,561 | 5,120 | 81 | 160 | 367 | −2.82 ± 0.92 | −3.29 |
| V9·S6 | 2,561 | 5,120 | 161 | 320 | 386 | −3.02 ± 0.92 | −3.31 |
| V9·S7 | 2,561 | 5,120 | 321 | 640 | 408 | −3.34 ± 0.91 | −3.34 |
| V9·S8 | 2,561 | 5,120 | 641 | 1,280 | 416 | −3.52 ± 0.91 | −3.39 |
| V9·S9 | 2,561 | 5,120 | 1,281 | 2,560 | 416 | −3.74 ± 0.91 | −3.48 |
| V9·S10 | 2,561 | 5,120 | 2,561 | 5,120 | 408 | −4.00 ± 0.92 | −3.66 |
| V10·S1 | 5,121 | 10,240 | 1 | 10 | 274 | −4.01 ± 0.99 | −2.87 |
| V10·S2 | 5,121 | 10,240 | 11 | 20 | 265 | −2.69 ± 1.05 | −2.88 |
| V10·S3 | 5,121 | 10,240 | 21 | 40 | 314 | −2.50 ± 1.04 | −2.89 |
| V10·S4 | 5,121 | 10,240 | 41 | 80 | 345 | −2.38 ± 1.08 | −2.90 |
| V10·S5 | 5,121 | 10,240 | 81 | 160 | 367 | −2.49 ± 1.04 | −2.92 |
| V10·S6 | 5,121 | 10,240 | 161 | 320 | 409 | −2.76 ± 1.03 | −2.95 |
| V10·S7 | 5,121 | 10,240 | 321 | 640 | 432 | −2.96 ± 1.01 | −2.99 |
| V10·S8 | 5,121 | 10,240 | 641 | 1,280 | 454 | −3.18 ± 0.98 | −3.07 |
| V10·S9 | 5,121 | 10,240 | 1,281 | 2,560 | 460 | −3.48 ± 0.98 | −3.21 |
| V10·S10 | 5,121 | 10,240 | 2,561 | 5,120 | 458 | −3.79 ± 0.96 | −3.47 |
| V10·S11 | 5,121 | 10,240 | 5,121 | 10,240 | 444 | −3.89 ± 0.97 | −3.88 |
| V11·S1 | 10,241 | 20,480 | 1 | 10 | 284 | −4.53 ± 0.97 | −3.54 |
| V11·S2 | 10,241 | 20,480 | 11 | 20 | 311 | −3.34 ± 1.01 | −3.55 |
| V11·S3 | 10,241 | 20,480 | 21 | 40 | 351 | −3.05 ± 1.02 | −3.56 |
| V11·S4 | 10,241 | 20,480 | 41 | 80 | 409 | −3.13 ± 1.00 | −3.57 |
| V11·S5 | 10,241 | 20,480 | 81 | 160 | 431 | −3.13 ± 1.00 | −3.58 |
| V11·S6 | 10,241 | 20,480 | 161 | 320 | 458 | −3.42 ± 0.98 | −3.60 |
| V11·S7 | 10,241 | 20,480 | 321 | 640 | 478 | −3.63 ± 0.97 | −3.63 |
| V11·S8 | 10,241 | 20,480 | 641 | 1,280 | 506 | −3.89 ± 0.97 | −3.67 |
| V11·S9 | 10,241 | 20,480 | 1,281 | 2,560 | 507 | −4.02 ± 0.96 | −3.74 |
| V11·S10 | 10,241 | 20,480 | 2,561 | 5,120 | 509 | −4.13 ± 0.96 | −3.86 |
| V11·S11 | 10,241 | 20,480 | 5,121 | 10,240 | 491 | −4.26 ± 0.96 | −4.11 |
| V11·S12 | 10,241 | 20,480 | 10,241 | 20,480 | 481 | −4.38 ± 0.96 | −4.49 |
| V12·S1 | 20,481 | 40,960 | 1 | 10 | 392 | −4.73 ± 0.98 | −3.67 |
| V12·S2 | 20,481 | 40,960 | 11 | 20 | 406 | −3.61 ± 1.03 | −3.68 |
| V12·S3 | 20,481 | 40,960 | 21 | 40 | 459 | −3.26 ± 1.00 | −3.68 |
| V12·S4 | 20,481 | 40,960 | 41 | 80 | 534 | −3.16 ± 1.00 | −3.69 |
| V12·S5 | 20,481 | 40,960 | 81 | 160 | 600 | −3.26 ± 0.99 | −3.71 |
| V12·S6 | 20,481 | 40,960 | 161 | 320 | 639 | −3.59 ± 0.98 | −3.72 |
| V12·S7 | 20,481 | 40,960 | 321 | 640 | 720 | −3.82 ± 0.97 | −3.75 |
| V12·S8 | 20,481 | 40,960 | 641 | 1,280 | 747 | −3.94 ± 0.97 | −3.78 |
| V12·S9 | 20,481 | 40,960 | 1,281 | 2,560 | 780 | −4.04 ± 0.96 | −3.84 |
| V12·S10 | 20,481 | 40,960 | 2,561 | 5,120 | 799 | −4.14 ± 0.96 | −3.96 |
| V12·S11 | 20,481 | 40,960 | 5,121 | 10,240 | 796 | −4.22 ± 0.96 | −4.18 |
| V12·S12 | 20,481 | 40,960 | 10,241 | 20,480 | 784 | −4.34 ± 0.95 | −4.54 |
| V12·S13 | 20,481 | 40,960 | 20,481 | 40,960 | 722 | −4.83 ± 0.98 | −4.99 |
| V13·S1 | 40,961 | 81,920 | 1 | 10 | 218 | −6.23 ± 1.19 | −5.04 |
| V13·S2 | 40,961 | 81,920 | 11 | 20 | 244 | −4.71 ± 1.19 | −5.05 |
| V13·S3 | 40,961 | 81,920 | 21 | 40 | 316 | −4.86 ± 1.17 | −5.05 |
| V13·S4 | 40,961 | 81,920 | 41 | 80 | 365 | −4.70 ± 1.14 | −5.06 |
| V13·S5 | 40,961 | 81,920 | 81 | 160 | 419 | −4.77 ± 1.16 | −5.06 |
| V13·S6 | 40,961 | 81,920 | 161 | 320 | 464 | −4.86 ± 1.13 | −5.07 |
| V13·S7 | 40,961 | 81,920 | 321 | 640 | 520 | −4.89 ± 1.11 | −5.08 |
| V13·S8 | 40,961 | 81,920 | 641 | 1,280 | 540 | −5.07 ± 1.10 | −5.10 |
| V13·S9 | 40,961 | 81,920 | 1,281 | 2,560 | 573 | −5.20 ± 1.10 | −5.12 |
| V13·S10 | 40,961 | 81,920 | 2,561 | 5,120 | 597 | −5.30 ± 1.09 | −5.15 |
| V13·S11 | 40,961 | 81,920 | 5,121 | 10,240 | 597 | −5.38 ± 1.09 | −5.20 |
| V13·S12 | 40,961 | 81,920 | 10,241 | 20,480 | 598 | −5.46 ± 1.09 | −5.30 |
| V13·S13 | 40,961 | 81,920 | 20,481 | 40,960 | 583 | −5.58 ± 1.06 | −5.48 |
| V13·S14 | 40,961 | 81,920 | 40,961 | 81,920 | 435 | −5.28 ± 1.17 | −5.68 |

#### The levels of the length slices

| Slice | Text, words from | Text, words to | Cells | Level ± half-width | Law | Note |
|---|---|---|---|---|---|---|
| 1 | 21 | 40 | 1 | — | — | not determined: fewer than two cells |
| 2 | 41 | 80 | 3 | 1.78 ± 6.41 | −0.74 |  |
| 3 | 81 | 160 | 5 | −0.50 ± 1.80 | −1.11 |  |
| 4 | 161 | 320 | 6 | −1.69 ± 1.40 | −1.46 |  |
| 5 | 321 | 640 | 7 | −1.52 ± 1.20 | −1.83 |  |
| 6 | 641 | 1,280 | 8 | −2.76 ± 1.30 | −2.21 |  |
| 7 | 1,281 | 2,560 | 9 | −3.02 ± 1.05 | −2.59 |  |
| 8 | 2,561 | 5,120 | 10 | −3.19 ± 1.06 | −2.97 |  |
| 9 | 5,121 | 10,240 | 11 | −2.81 ± 1.18 | −3.35 |  |
| 10 | 10,241 | 20,480 | 12 | −3.49 ± 1.14 | −3.73 |  |
| 11 | 20,481 | 40,960 | 13 | −3.62 ± 1.07 | −4.09 |  |
| 12 | 40,961 | 81,920 | 14 | −5.00 ± 1.19 | −4.40 |  |

#### The density

| Bin | Density from | Density to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 0.000488 | 0.000977 | 55 | 3.84 ± 2.72, outside the law | −0.15 |
| 2 | 0.000977 | 0.00195 | 201 | 0.63 ± 0.74 | 0.11 |
| 3 | 0.00195 | 0.00391 | 187 | 0.26 ± 0.58 | 0.38 |
| 4 | 0.00391 | 0.00781 | 196 | 0.39 ± 0.63 | 0.63 |
| 5 | 0.00781 | 0.0156 | 256 | 0.95 ± 0.73 | 0.84 |
| 6 | 0.0156 | 0.0312 | 264 | 0.94 ± 0.80 | 1.08 |
| 7 | 0.0312 | 0.0625 | 283 | 1.47 ± 0.86 | 1.29 |
| 8 | 0.0625 | 0.125 | 368 | 1.48 ± 0.88 | 1.51 |
| 9 | 0.125 | 0.25 | 445 | 1.65 ± 0.79 | 1.67 |
| 10 | 0.25 | 0.5 | 540 | 1.16 ± 0.85, reference | 1.53 |
| 11 | 0.5 | 1 | 764 | 0.88 ± 0.87 | 0.88 |
| 12 | 1 | 1 | 554 | 0.22 ± 0.84 | 0.22 |

#### The number of rules

| Bin | Rules from | Rules to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 1 | 1 | 547 | 2.75 ± 1.04, reference | 0.00 |
| 2 | 2 | 2 | 506 | 0.67 ± 0.44 | −0.77 |
| 3 | 3 | 4 | 595 | −1.37 ± 0.47 | −1.49 |
| 4 | 5 | 8 | 515 | −2.11 ± 0.46 | −2.24 |
| 5 | 9 | 16 | 420 | −3.57 ± 0.46 | −2.94 |
| 6 | 17 | 32 | 455 | −4.92 ± 0.47 | −3.71 |
| 7 | 33 | 64 | 437 | −5.38 ± 0.49 | −4.46 |
| 8 | 65 | 128 | 276 | −5.69 ± 0.51 | −5.22 |
| 9 | 129 | 256 | 251 | −5.60 ± 0.55 | −5.98 |
| 10 | 257 | 512 | 111 | −5.32 ± 0.60 | −6.70 |

#### The rule number

| Bin | Rule number from | Rule number to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 1 | 1 | 4,101 | −1.19 ± 0.35, reference | 0.00 |
| 2 | 2 | 2 | 3,557 | −0.44 ± 0.38 | −0.00 |
| 3 | 3 | 4 | 3,052 | 0.17 ± 0.30 | −0.00 |
| 4 | 5 | 8 | 2,460 | 0.06 ± 0.13 | −0.00 |
| 5 | 9 | 16 | 1,948 | 0.05 ± 0.11 | −0.00 |
| 6 | 17 | 32 | 1,529 | −0.06 ± 0.12 | −0.26 |
| 7 | 33 | 64 | 1,075 | −0.65 ± 0.12 | −0.58 |
| 8 | 65 | 128 | 638 | −1.14 ± 0.13 | −0.91 |
| 9 | 129 | 256 | 362 | −1.32 ± 0.14 | −1.23 |
| 10 | 257 | 512 | 111 | −1.33 ± 0.17 | −1.55 |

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
| Method | GLMM with homogeneous random-intercept variance: one variance of the shift for all requests |
| Variance of the request shift, common to all requests | 6.38 ± 0.73 |
| Requests | 3,502 |
| Trials | 55,011,896 |
| Failures | 144,575 |
| Parameters | 38 |
| Removed bins | text length 1, text length 2, text length 3 |

### The laws

The laws run through the bins without the poorly determined ones; a bin weighs $1/(\sigma_i^2 + \tau^2)$, its own variance and the scatter of the bins around the law, and the errors are carried by the full covariance of the bins.

**The law of the length.** A line, chosen by the smallest QAIC among 3 forms; $\chi^2 = 8.8$ over 10 bins.

$$V(u) = a + b\,u$$

- $V(u)$ — the contribution of the text length to the logit of no misfire;
- $u = \log_2(v/20)$ — the binary logarithm of the text length $v$ counted from 20 words.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $a$ | the value of the law at the zero of the abscissa | 11.37 ± 0.98 |
| $b$ | the slope | −0.12 ± 0.08 |

**The law of the share of the answer.** An exponential, chosen by the smallest QAIC among 2 forms; $\chi^2 = 5.6$ over 9 bins.

$$Q(q) = c + A\,e^{-q/\tau}$$

- $Q(q)$ — the contribution of the share of the answer to the logit of no misfire;
- $q = s/v$ — the share of the answer already written.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $c$ | the level far from the zero of the abscissa | 0.0078 ± 0.17 |
| $A$ | the change from the zero of the abscissa | −0.18 ± 0.18 |
| $\tau$ | the length of the decay | 0.15 ± 0.44 |

A fall of −0.18 over the whole answer.

**The law of the density.** A binary exponential, chosen by the smallest QAIC among 4 forms; $\chi^2 = 10.8$ over 10 bins.

$$P(x) = \mu - A\cdot 2^{\gamma x}$$

- $P(x)$ — the contribution of the density to the logit of no misfire;
- $x = \log_2(p/2^{-10})$ — the binary logarithm of the density $p = m/D$ counted from $2^{-10}$, and $p$ the density itself.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $\mu$ | the level | 5.85 ± 2.45 |
| $A$ | the amplitude of the change | 1.80 ± 1.91 |
| $\gamma$ | the exponent of the change per unit of the abscissa | 0.21 ± 0.12 |

**The law of the number of rules.** A slanted hyperbola, chosen by the smallest QAIC among 3 forms; $\chi^2 = 4.6$ over 9 bins.

$$M(x) = \mu + \frac{\kappa}{2}\left[(x - x_*) + \sqrt{(x - x_*)^2 + \omega^2}\,\right]$$

- $M(x)$ — the contribution of the number of rules to the logit of no misfire;
- $x = \log_2 m$ — the binary logarithm of the number of rules $m$.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $\mu$ | the level | −1.37 ± 0.65 |
| $\kappa$ | the slope of the falling asymptote | −0.98 ± 0.21 |
| $x_*$ | the abscissa of the corner | 4.42 ± 0.65 |
| $\omega$ | the width of the corner | 0.73 ± 1.53 |

### The level

$$\alpha_F = V(20) + Q(0) + \delta_P + M(1)$$

- $\alpha_F$ — the level of the quantity, the logit at the zero point of the loads;
- $V(20)$ — the law of the length at 20 words;
- $Q(0)$ — the law of the share of the answer at its start;
- $\delta_P$ — the maximum of the law of the density;
- $M(1)$ — the law of the number of rules at one rule.

| Term | Value ± half-width |
|---|---|
| $\alpha_F$ | 13.86 ± 1.07 |
| $V(20)$ | 11.37 ± 0.98 |
| $Q(0)$ | −0.17 ± 0.21 |
| $\delta_P$ | 4.06 ± 0.72 |
| $M(1)$ | −1.40 ± 0.60 |

The maximum of the law of the density stands at the density 0.0010. The edge of the measured area: 512 rules and 81,920 words.

### The capacities

| Capacity | q | By the law | By the bins |
|---|---|---|---|
| instruction capacity, rules | 0.5 | 3.8·10⁵ (57,579–2.6·10⁶), continuation of the law | at least 512, reserve left 9.87 |
| fatigue capacity, words | 0.5 | 3.2·10³⁶ (4.3·10¹⁴–2.4·10⁵⁸), continuation of the law | - |

The instruction capacity is the number of rules at the zero point. The fatigue capacity is the number of the last word of a text of the same length at the zero point.

### The bins after the correction

#### The text length

| Bin | Text, words from | Text, words to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 1 | 20 | 6 | excluded | — |
| 2 | 21 | 40 | 15 | excluded | — |
| 3 | 41 | 80 | 29 | excluded | — |
| 4 | 81 | 160 | 73 | −1.37 ± 1.14 | −0.36 |
| 5 | 161 | 320 | 130 | −0.07 ± 1.27 | −0.47 |
| 6 | 321 | 640 | 163 | 0.37 ± 1.00 | −0.59 |
| 7 | 641 | 1,280 | 220 | −0.66 ± 0.75 | −0.71 |
| 8 | 1,281 | 2,560 | 238 | −0.72 ± 0.74 | −0.83 |
| 9 | 2,561 | 5,120 | 343 | −1.10 ± 0.76 | −0.95 |
| 10 | 5,121 | 10,240 | 433 | −1.37 ± 0.85 | −1.07 |
| 11 | 10,241 | 20,480 | 491 | −0.98 ± 0.89 | −1.19 |
| 12 | 20,481 | 40,960 | 811 | −1.20 ± 0.90 | −1.30 |
| 13 | 40,961 | 81,920 | 600 | −1.49 ± 0.96 | −1.41 |

#### The share of the answer

| Bin | Share from | Share to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 0 | 0.1 | 3,523 | 0.06 ± 0.13 | 0.05 |
| 2 | 0.1 | 0.2 | 3,517 | 0.11 ± 0.14 | 0.11 |
| 3 | 0.2 | 0.3 | 3,481 | 0.10 ± 0.16 | 0.14 |
| 4 | 0.3 | 0.4 | 3,461 | 0.14 ± 0.20 | 0.16 |
| 5 | 0.4 | 0.5 | 3,414 | 0.17 ± 0.17 | 0.17 |
| 6 | 0.5 | 0.6 | 3,321 | 0.18 ± 0.17 | 0.17 |
| 7 | 0.6 | 0.7 | 3,053 | 0.18 ± 0.17 | 0.17 |
| 8 | 0.7 | 0.8 | 2,941 | 0.19 ± 0.18 | 0.17 |
| 9 | 0.8 | 0.9 | 2,860 | 0.13 ± 0.16 | 0.17 |
| 10 | 0.9 | 1 | 2,872 | 0.17 ± 0.21, reference | 0.18 |

#### The density

| Bin | Density from | Density to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 0.000488 | 0.000977 | 54 | −0.68 ± 1.00 | 0.18 |
| 2 | 0.000977 | 0.00195 | 198 | −0.78 ± 0.96 | −0.09 |
| 3 | 0.00195 | 0.00391 | 186 | 0.20 ± 0.51 | −0.41 |
| 4 | 0.00391 | 0.00781 | 196 | −1.05 ± 0.59 | −0.77 |
| 5 | 0.00781 | 0.0156 | 256 | −0.36 ± 0.71 | −1.13 |
| 6 | 0.0156 | 0.0312 | 264 | −1.66 ± 0.72 | −1.58 |
| 7 | 0.0312 | 0.0625 | 283 | −2.14 ± 0.66 | −2.08 |
| 8 | 0.0625 | 0.125 | 367 | −2.78 ± 0.72 | −2.69 |
| 9 | 0.125 | 0.25 | 445 | −3.63 ± 0.73 | −3.37 |
| 10 | 0.25 | 0.5 | 539 | −4.06 ± 0.72, reference | −4.22 |
| 11 | 0.5 | 1 | 764 | −4.94 ± 0.69 | −5.09 |

#### The number of rules

| Bin | Rules from | Rules to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 1 | 1 | 542 | 1.40 ± 0.60, reference | 0.00 |
| 2 | 2 | 2 | 506 | 0.03 ± 0.36 | −0.01 |
| 3 | 3 | 4 | 476 | −0.16 ± 0.38 | −0.02 |
| 4 | 5 | 8 | 444 | 0.06 ± 0.39 | −0.05 |
| 5 | 9 | 16 | 366 | −0.19 ± 0.51 | −0.14 |
| 6 | 17 | 32 | 358 | −0.50 ± 0.60 | −0.53 |
| 7 | 33 | 64 | 373 | −1.53 ± 0.46 | −1.42 |
| 8 | 65 | 128 | 209 | −2.05 ± 0.42 | −2.24 |
| 9 | 129 | 256 | 201 | −3.32 ± 0.42 | −3.21 |
| 10 | 257 | 512 | 77 | −3.99 ± 0.54 | −4.14 |

![F: V after correction](figures/F/V-after-correction.png)

![F: answer share after correction](figures/F/answer-share-after-correction.png)

![F: P after correction](figures/F/P-after-correction.png)

![F: M after correction](figures/F/M-after-correction.png)
