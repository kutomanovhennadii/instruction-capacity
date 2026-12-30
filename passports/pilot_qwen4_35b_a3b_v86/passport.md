# Passport of `qwen/qwen4-35b-a3b`

## How this passport was made

| Condition | Value |
|---|---|
| Model | `qwen/qwen4-35b-a3b`, provider nvidia |
| Points purchased | from 2026-12-17 to 2026-12-27 |
| Passport built | 2026-12-27 by IEC 0.2.12 |
| Points | 5,164: 5,144 answered, 20 with a failed call |
| Tokens | 123,233,645 of the prompts, 97,784,529 of the answers |
| Cost | the tariff is not recorded |
| Trials | 105,891,420 of synchronization, 3,912,571 of replacements, 37,718,251 of background |
| Generation | temperature 0, top-p 1, seed 20260907, at most 524,288 tokens of an answer |
| Context window | 1,048,576 tokens |
| Tokenizer | lmstudio-community/Qwen4-35B-A3B-MLX-8bit |
| Protocol | 0.2 |
| Vocabulary | `v1_qwen4`, sha256:21a130ccf4452d81… |
| Measurement | `pilot_qwen4_35b_a3b_v86` |
| License | the passport and the data: CC BY 4.0; the code: MIT |

The method is described in `docs/05-passport-model.md` of the repository.

## The main capacities

The instruction capacity is how many rules the model holds: at this number of rules the quality falls to one half. The fatigue capacity is how many words of the answer it holds: at this word the quality falls to one half.

|  | Instruction capacity, rules | Fatigue capacity, words |
|---|---|---|
| Synchronization: a word stands on its place | more than 10¹² | 39,832 ± 3,973 |
| Replacements: a rule word is replaced correctly | 18.3 ± 3.4 | (8.0 ± 10.6)·10⁵ \* |
| Background: no false replacements | (3.3 ± 8.8)·10⁷ \* | (8.4 ± 101.5)·10¹⁷ \* |

\* The number continues its law beyond the measured loads. An error larger than the number means that the capacity is known only roughly; its 95% interval stands in the section of the quantity.

## The standard stress test

The point of 50%: the task at which the combined error of the last word reaches one half for the median request.

| Quantity | Value |
|---|---|
| Text length, words | 8517 ± 640 |
| Number of rules | 170.3 ± 12.8 |
| Combined error of the last word, % | 50 |
| Combined error over the text for the median request, % | 41.6 ± 1.3 |

The errors at the point and the influence of the loads, by the kinds of errors. The errors of the background stand over the 100 errors; the influence is per 100 errors of the kind at the last word.

|  | Synchronization | Replacements | Background |
|---|---|---|---|
| Share of 100 errors at the point | 49.1 ± 7.2 | 50.9 ± 7.2 | 1.2 ± 0.4 |
| Errors over the text, % | 23.5 ± 3.5 | 23.8 ± 2.1 | 0.5 ± 0.1 |
| Influence of length | 77.8 ± 4.3 | 32.5 ± 4.7 | 32.6 ± 6.4 |
| Influence of density | 9.3 ± 5.8 | −5.8 ± 9.0 | 24.1 ± 8.4 |
| Influence of the number of rules | 12.9 ± 5.4 | 73.3 ± 8.4 | 43.3 ± 8.7 |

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
| Requests | 5,129 |
| Trials | 105,891,420 |
| Failures | 64,261,992 |
| Parameters | 190 |
| Removed bins | V1·S1, V1·S2, V3·S1, V3·S2, V3·S3, V15·S1, V15·S2, V15·S3, V15·S4, V15·S5, V15·S6, V15·S7, V15·S8, V15·S9, V15·S10, V15·S11, V15·S12, V15·S13, V15·S14, V15·S15, V15·S16 |

### The laws of the length grid

**The law of the length slices.** A binary exponential, chosen by the smallest QAIC among 3 forms; $\chi^2 = 45.9$ over 113 cells.

$$\eta_v(\ell) = \mu - A\cdot 2^{\gamma \ell}$$

- $\eta_v(\ell)$ — the logit of a success of a word on its place in the slice of a text length;
- $\ell = \log_2 s$ — the binary logarithm of the word number $s$ in the answer;
- $\mu$ — the own level of the slice, the plateau of its curve at $s \to 0$, in the table of the slices.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $A$ | the amplitude of the change | 0.02 ± 0.03 |
| $\gamma$ | the exponent of the change per unit of the abscissa | 0.30 ± 0.18 |

**The law of the plateau.** A slanted hyperbola, chosen by the smallest QAIC among 3 forms; $\chi^2 = 8.2$ over 12 slices.

$$\mu(u) = \mu + \frac{\kappa}{2}\left[(u - x_*) + \sqrt{(u - x_*)^2 + \omega^2}\,\right]$$

- $\mu(u)$ — the plateau of the length slices;
- $u = \log_2(v/20)$ — the binary logarithm of the text length $v$ counted from 20 words.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $\mu$ | the level | 8.90 ± 1.03 |
| $\kappa$ | the slope of the falling asymptote | −1.23 ± 0.08 |
| $x_*$ | the abscissa of the corner | 3.91 ± 0.59 |
| $\omega$ | the width of the corner | 0.0010 ± 0.00 |

On the bound of its range: $\omega$.

### The laws of the grid of the number of rules and the density

**The law of the slices of the number of rules.** A two-asymptote hyperbola with a falling line shared by the slices, chosen by the smallest QAIC among 2 forms; $\chi^2 = 37.4$ over 76 cells.

$$\eta_m(x) = \frac{1}{2}\left[(\kappa\,x + \lambda) + \mu - \sqrt{(\kappa\,x + \lambda - \mu)^2 + \kappa^2\omega^2}\,\right]$$

- $\eta_m(x)$ — the logit of the contribution of the number of rules and the density, relative to the reference cell;
- $x = \log_2(p/2^{-10})$ — the binary logarithm of the density $p = m/D$ counted from $2^{-10}$;
- $\mu$ — the own plateau of the slice of the number of rules, the level at the vanishing density, in the table of the slices.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $\kappa$ | the slope of the falling asymptote | −7.69 ± 15.43 |
| $\lambda$ | the intercept of the falling asymptote at the zero of the abscissa | 75.64 ± 160.88 |
| $\omega$ | the width of the corner | 0.64 ± 0.33 |

**The law of the number of rules.** A line, chosen by the smallest QAIC among 3 forms; $\chi^2 = 0.6$ over 10 slices.

$$M(x) = a + b\,x$$

- $M(x)$ — the plateau of the slices of the number of rules;
- $x = \log_2 m$ — the binary logarithm of the number of rules $m$.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $a$ | the value of the law at the zero of the abscissa | 0.18 ± 0.81 |
| $b$ | the slope | −0.14 ± 0.06 |

### The level

$$\alpha = \delta_{VS} + \delta_M$$

- $\alpha$ — the level of the quantity, the logit at the zero point of the loads;
- $\delta_{VS}$ — the shift of the length grid: the law of the plateaus at the zero of its axis;
- $\delta_M$ — the shift of the grid of the number of rules and the density: the law of the plateaus of the slices at one rule.

| Term | Value ± half-width |
|---|---|
| $\alpha$ | 9.08 ± 0.70 |
| $\delta_{VS}$ | 8.90 ± 1.03 |
| $\delta_M$ | 0.18 ± 0.81 |

### The capacities

| Capacity | q | By the law | By the bins |
|---|---|---|---|
| instruction capacity, rules | 0.5 | more than 10¹² | at least 512, reserve left 7.94 |
| fatigue capacity, words | 0.5 | 39,832 (36,050–44,010) | - |

The instruction capacity is the number of rules at which the law of the number of rules, the law of the plateaus of the slices of the grid of the number of rules and the density, brings the logit to zero, and next to it the walk along those plateaus; by the law it is none when that law does not fall over its slices within its 95% interval, and more than 10¹² when its root lies past 2⁴⁰ rules. The fatigue capacity is the word at which the full law of the length grid at one rule and the vanishing density reaches zero, on a text of the same length: by the curve of the law, as for $H$.

### The bins after the correction

#### The cells of the length grid

| Cell | Text from | Text to | Word from | Word to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|---|---|
| V1·S1 | 1 | 20 | 1 | 10 | 11 | excluded | — |
| V1·S2 | 1 | 20 | 11 | 20 | 11 | excluded | — |
| V2·S1 | 21 | 40 | 1 | 10 | 33 | −0.14 ± 1.80 | −0.03 |
| V2·S2 | 21 | 40 | 11 | 20 | 33 | −0.39 ± 1.74 | −0.04 |
| V2·S3 | 21 | 40 | 21 | 40 | 33 | 0.31 ± 1.74 | −0.05 |
| V3·S1 | 41 | 80 | 1 | 10 | 77 | excluded | — |
| V3·S2 | 41 | 80 | 11 | 20 | 77 | excluded | — |
| V3·S3 | 41 | 80 | 21 | 40 | 77 | excluded | — |
| V3·S4 | 41 | 80 | 41 | 80 | 77 | 2.48 ± 2.08 | −0.06 |
| V4·S1 | 81 | 160 | 1 | 10 | 136 | −1.08 ± 1.30 | −0.03 |
| V4·S2 | 81 | 160 | 11 | 20 | 136 | −2.27 ± 1.79 | −0.04 |
| V4·S3 | 81 | 160 | 21 | 40 | 136 | −0.37 ± 1.39 | −0.05 |
| V4·S4 | 81 | 160 | 41 | 80 | 136 | 1.58 ± 1.50 | −0.06 |
| V4·S5 | 81 | 160 | 81 | 160 | 136 | 0.78 ± 1.26 | −0.07 |
| V5·S1 | 161 | 320 | 1 | 10 | 175 | −1.22 ± 1.01 | −0.03 |
| V5·S2 | 161 | 320 | 11 | 20 | 175 | −0.46 ± 1.56 | −0.04 |
| V5·S3 | 161 | 320 | 21 | 40 | 175 | 1.34 ± 1.48 | −0.05 |
| V5·S4 | 161 | 320 | 41 | 80 | 175 | −0.26 ± 1.24 | −0.06 |
| V5·S5 | 161 | 320 | 81 | 160 | 175 | 1.05 ± 1.08 | −0.07 |
| V5·S6 | 161 | 320 | 161 | 320 | 175 | 0.84 ± 1.42 | −0.13 |
| V6·S1 | 321 | 640 | 1 | 10 | 230 | −1.46 ± 2.00 | −1.23 |
| V6·S2 | 321 | 640 | 11 | 20 | 230 | −1.10 ± 1.10 | −1.24 |
| V6·S3 | 321 | 640 | 21 | 40 | 230 | 0.27 ± 1.08 | −1.25 |
| V6·S4 | 321 | 640 | 41 | 80 | 230 | 0.20 ± 0.99 | −1.26 |
| V6·S5 | 321 | 640 | 81 | 160 | 230 | 0.90 ± 1.16 | −1.28 |
| V6·S6 | 321 | 640 | 161 | 320 | 230 | 0.71 ± 0.87 | −1.29 |
| V6·S7 | 321 | 640 | 321 | 640 | 230 | −0.05 ± 0.98 | −1.38 |
| V7·S1 | 641 | 1,280 | 1 | 10 | 470 | −1.27 ± 1.14 | −2.39 |
| V7·S2 | 641 | 1,280 | 11 | 20 | 470 | −1.50 ± 1.03 | −2.41 |
| V7·S3 | 641 | 1,280 | 21 | 40 | 470 | −1.12 ± 1.18 | −2.41 |
| V7·S4 | 641 | 1,280 | 41 | 80 | 470 | −0.98 ± 1.28 | −2.42 |
| V7·S5 | 641 | 1,280 | 81 | 160 | 470 | −1.07 ± 1.21 | −2.44 |
| V7·S6 | 641 | 1,280 | 161 | 320 | 470 | −1.13 ± 1.14 | −2.45 |
| V7·S7 | 641 | 1,280 | 321 | 640 | 470 | −1.85 ± 0.84 | −2.47 |
| V7·S8 | 641 | 1,280 | 641 | 1,280 | 470 | −2.70 ± 0.88 | −2.61 |
| V8·S1 | 1,281 | 2,560 | 1 | 10 | 715 | −4.08 ± 0.75 | −3.64 |
| V8·S2 | 1,281 | 2,560 | 11 | 20 | 715 | −4.05 ± 0.76 | −3.65 |
| V8·S3 | 1,281 | 2,560 | 21 | 40 | 715 | −4.07 ± 0.75 | −3.66 |
| V8·S4 | 1,281 | 2,560 | 41 | 80 | 715 | −4.08 ± 0.75 | −3.67 |
| V8·S5 | 1,281 | 2,560 | 81 | 160 | 715 | −4.09 ± 0.75 | −3.68 |
| V8·S6 | 1,281 | 2,560 | 161 | 320 | 715 | −4.11 ± 0.74 | −3.70 |
| V8·S7 | 1,281 | 2,560 | 321 | 640 | 715 | −4.28 ± 0.71 | −3.72 |
| V8·S8 | 1,281 | 2,560 | 641 | 1,280 | 715 | −4.69 ± 0.65 | −3.74 |
| V8·S9 | 1,281 | 2,560 | 1,281 | 2,560 | 715 | −5.06 ± 0.66 | −3.88 |
| V9·S1 | 2,561 | 5,120 | 1 | 10 | 655 | −5.35 ± 0.70 | −4.83 |
| V9·S2 | 2,561 | 5,120 | 11 | 20 | 655 | −5.36 ± 0.70 | −4.84 |
| V9·S3 | 2,561 | 5,120 | 21 | 40 | 655 | −5.36 ± 0.70 | −4.85 |
| V9·S4 | 2,561 | 5,120 | 41 | 80 | 655 | −5.43 ± 0.70 | −4.86 |
| V9·S5 | 2,561 | 5,120 | 81 | 160 | 655 | −5.43 ± 0.70 | −4.87 |
| V9·S6 | 2,561 | 5,120 | 161 | 320 | 655 | −5.47 ± 0.70 | −4.88 |
| V9·S7 | 2,561 | 5,120 | 321 | 640 | 655 | −5.54 ± 0.70 | −4.90 |
| V9·S8 | 2,561 | 5,120 | 641 | 1,280 | 655 | −5.79 ± 0.68 | −4.93 |
| V9·S9 | 2,561 | 5,120 | 1,281 | 2,560 | 655 | −6.03 ± 0.67 | −4.96 |
| V9·S10 | 2,561 | 5,120 | 2,561 | 5,120 | 655 | −6.20 ± 0.68 | −5.14 |
| V10·S1 | 5,121 | 10,240 | 1 | 10 | 707 | −7.48 ± 0.71 | −6.07 |
| V10·S2 | 5,121 | 10,240 | 11 | 20 | 707 | −7.51 ± 0.71 | −6.08 |
| V10·S3 | 5,121 | 10,240 | 21 | 40 | 707 | −7.49 ± 0.71 | −6.09 |
| V10·S4 | 5,121 | 10,240 | 41 | 80 | 707 | −7.52 ± 0.71 | −6.10 |
| V10·S5 | 5,121 | 10,240 | 81 | 160 | 707 | −7.59 ± 0.71 | −6.12 |
| V10·S6 | 5,121 | 10,240 | 161 | 320 | 707 | −7.65 ± 0.71 | −6.13 |
| V10·S7 | 5,121 | 10,240 | 321 | 640 | 707 | −7.66 ± 0.71 | −6.15 |
| V10·S8 | 5,121 | 10,240 | 641 | 1,280 | 707 | −7.71 ± 0.70 | −6.18 |
| V10·S9 | 5,121 | 10,240 | 1,281 | 2,560 | 707 | −7.76 ± 0.70 | −6.21 |
| V10·S10 | 5,121 | 10,240 | 2,561 | 5,120 | 707 | −7.77 ± 0.70 | −6.24 |
| V10·S11 | 5,121 | 10,240 | 5,121 | 10,240 | 707 | −7.87 ± 0.71 | −6.42 |
| V11·S1 | 10,241 | 20,480 | 1 | 10 | 596 | −8.59 ± 0.71 | −7.20 |
| V11·S2 | 10,241 | 20,480 | 11 | 20 | 596 | −8.60 ± 0.71 | −7.21 |
| V11·S3 | 10,241 | 20,480 | 21 | 40 | 596 | −8.60 ± 0.71 | −7.22 |
| V11·S4 | 10,241 | 20,480 | 41 | 80 | 596 | −8.62 ± 0.71 | −7.23 |
| V11·S5 | 10,241 | 20,480 | 81 | 160 | 596 | −8.68 ± 0.71 | −7.24 |
| V11·S6 | 10,241 | 20,480 | 161 | 320 | 596 | −8.71 ± 0.72 | −7.26 |
| V11·S7 | 10,241 | 20,480 | 321 | 640 | 596 | −8.73 ± 0.72 | −7.28 |
| V11·S8 | 10,241 | 20,480 | 641 | 1,280 | 596 | −8.75 ± 0.72 | −7.30 |
| V11·S9 | 10,241 | 20,480 | 1,281 | 2,560 | 596 | −8.75 ± 0.72 | −7.33 |
| V11·S10 | 10,241 | 20,480 | 2,561 | 5,120 | 596 | −8.76 ± 0.72 | −7.37 |
| V11·S11 | 10,241 | 20,480 | 5,121 | 10,240 | 596 | −8.77 ± 0.72 | −7.42 |
| V11·S12 | 10,241 | 20,480 | 10,241 | 20,480 | 596 | −8.93 ± 0.73 | −7.67 |
| V12·S1 | 20,481 | 40,960 | 1 | 10 | 574 | −8.83 ± 0.72 | −8.39 |
| V12·S2 | 20,481 | 40,960 | 11 | 20 | 574 | −8.84 ± 0.72 | −8.40 |
| V12·S3 | 20,481 | 40,960 | 21 | 40 | 574 | −8.83 ± 0.72 | −8.41 |
| V12·S4 | 20,481 | 40,960 | 41 | 80 | 574 | −8.83 ± 0.72 | −8.42 |
| V12·S5 | 20,481 | 40,960 | 81 | 160 | 574 | −8.87 ± 0.72 | −8.43 |
| V12·S6 | 20,481 | 40,960 | 161 | 320 | 574 | −8.89 ± 0.72 | −8.45 |
| V12·S7 | 20,481 | 40,960 | 321 | 640 | 574 | −8.89 ± 0.72 | −8.47 |
| V12·S8 | 20,481 | 40,960 | 641 | 1,280 | 574 | −8.89 ± 0.72 | −8.49 |
| V12·S9 | 20,481 | 40,960 | 1,281 | 2,560 | 574 | −8.89 ± 0.72 | −8.52 |
| V12·S10 | 20,481 | 40,960 | 2,561 | 5,120 | 574 | −8.90 ± 0.72 | −8.56 |
| V12·S11 | 20,481 | 40,960 | 5,121 | 10,240 | 574 | −8.93 ± 0.72 | −8.60 |
| V12·S12 | 20,481 | 40,960 | 10,241 | 20,480 | 574 | −8.95 ± 0.72 | −8.66 |
| V12·S13 | 20,481 | 40,960 | 20,481 | 40,960 | 574 | −9.09 ± 0.74 | −8.96 |
| V13·S1 | 40,961 | 81,920 | 1 | 10 | 468 | −8.91 ± 0.73 | −9.64 |
| V13·S2 | 40,961 | 81,920 | 11 | 20 | 468 | −8.91 ± 0.73 | −9.65 |
| V13·S3 | 40,961 | 81,920 | 21 | 40 | 468 | −8.93 ± 0.73 | −9.65 |
| V13·S4 | 40,961 | 81,920 | 41 | 80 | 468 | −8.97 ± 0.73 | −9.67 |
| V13·S5 | 40,961 | 81,920 | 81 | 160 | 468 | −8.99 ± 0.73 | −9.68 |
| V13·S6 | 40,961 | 81,920 | 161 | 320 | 468 | −9.01 ± 0.73 | −9.69 |
| V13·S7 | 40,961 | 81,920 | 321 | 640 | 468 | −9.01 ± 0.73 | −9.71 |
| V13·S8 | 40,961 | 81,920 | 641 | 1,280 | 468 | −9.01 ± 0.73 | −9.74 |
| V13·S9 | 40,961 | 81,920 | 1,281 | 2,560 | 468 | −9.01 ± 0.73 | −9.77 |
| V13·S10 | 40,961 | 81,920 | 2,561 | 5,120 | 468 | −9.01 ± 0.73 | −9.80 |
| V13·S11 | 40,961 | 81,920 | 5,121 | 10,240 | 468 | −9.01 ± 0.73 | −9.85 |
| V13·S12 | 40,961 | 81,920 | 10,241 | 20,480 | 468 | −9.04 ± 0.73 | −9.91 |
| V13·S13 | 40,961 | 81,920 | 20,481 | 40,960 | 468 | −9.06 ± 0.73 | −9.97 |
| V13·S14 | 40,961 | 81,920 | 40,961 | 81,920 | 468 | −9.12 ± 0.75 | −10.29 |
| V14·S1 | 81,921 | 163,840 | 1 | 10 | 293 | −9.39 ± 0.78 | −10.84 |
| V14·S2 | 81,921 | 163,840 | 11 | 20 | 293 | −9.39 ± 0.78 | −10.85 |
| V14·S3 | 81,921 | 163,840 | 21 | 40 | 293 | −9.39 ± 0.78 | −10.86 |
| V14·S4 | 81,921 | 163,840 | 41 | 80 | 293 | −9.39 ± 0.78 | −10.87 |
| V14·S5 | 81,921 | 163,840 | 81 | 160 | 293 | −9.41 ± 0.78 | −10.88 |
| V14·S6 | 81,921 | 163,840 | 161 | 320 | 293 | −9.42 ± 0.78 | −10.90 |
| V14·S7 | 81,921 | 163,840 | 321 | 640 | 293 | −9.42 ± 0.78 | −10.92 |
| V14·S8 | 81,921 | 163,840 | 641 | 1,280 | 293 | −9.42 ± 0.78 | −10.94 |
| V14·S9 | 81,921 | 163,840 | 1,281 | 2,560 | 293 | −9.42 ± 0.78 | −10.97 |
| V14·S10 | 81,921 | 163,840 | 2,561 | 5,120 | 293 | −9.40 ± 0.78 | −11.01 |
| V14·S11 | 81,921 | 163,840 | 5,121 | 10,240 | 293 | −9.39 ± 0.78 | −11.05 |
| V14·S12 | 81,921 | 163,840 | 10,241 | 20,480 | 293 | −9.39 ± 0.78 | −11.11 |
| V14·S13 | 81,921 | 163,840 | 20,481 | 40,960 | 293 | −9.40 ± 0.78 | −11.18 |
| V14·S14 | 81,921 | 163,840 | 40,961 | 81,920 | 293 | −9.54 ± 0.77 | −11.26 |
| V14·S15 | 81,921 | 163,840 | 81,921 | 163,840 | 293 | −10.33 ± 0.81 | −11.64 |
| V15·S1 | 163,841 | 327,680 | 1 | 10 | 4 | excluded | — |
| V15·S2 | 163,841 | 327,680 | 11 | 20 | 4 | excluded | — |
| V15·S3 | 163,841 | 327,680 | 21 | 40 | 4 | excluded | — |
| V15·S4 | 163,841 | 327,680 | 41 | 80 | 4 | excluded | — |
| V15·S5 | 163,841 | 327,680 | 81 | 160 | 4 | excluded | — |
| V15·S6 | 163,841 | 327,680 | 161 | 320 | 4 | excluded | — |
| V15·S7 | 163,841 | 327,680 | 321 | 640 | 4 | excluded | — |
| V15·S8 | 163,841 | 327,680 | 641 | 1,280 | 4 | excluded | — |
| V15·S9 | 163,841 | 327,680 | 1,281 | 2,560 | 4 | excluded | — |
| V15·S10 | 163,841 | 327,680 | 2,561 | 5,120 | 4 | excluded | — |
| V15·S11 | 163,841 | 327,680 | 5,121 | 10,240 | 4 | excluded | — |
| V15·S12 | 163,841 | 327,680 | 10,241 | 20,480 | 4 | excluded | — |
| V15·S13 | 163,841 | 327,680 | 20,481 | 40,960 | 4 | excluded | — |
| V15·S14 | 163,841 | 327,680 | 40,961 | 81,920 | 4 | excluded | — |
| V15·S15 | 163,841 | 327,680 | 81,921 | 163,840 | 4 | excluded | — |
| V15·S16 | 163,841 | 327,680 | 163,841 | 327,680 | 4 | excluded | — |

#### The plateaus of the length slices

| Slice | Text, words from | Text, words to | Cells | Level ± half-width | Law | Note |
|---|---|---|---|---|---|---|
| 1 | 21 | 40 | 3 | −0.04 ± 0.72 | −0.00 |  |
| 2 | 41 | 80 | 1 | — | — | not determined: fewer than two cells |
| 3 | 81 | 160 | 5 | −0.08 ± 0.64 | −0.00 |  |
| 4 | 161 | 320 | 6 | 0.19 ± 0.69 | −0.00 |  |
| 5 | 321 | 640 | 7 | 0.16 ± 0.71 | −1.22 |  |
| 6 | 641 | 1,280 | 8 | −1.49 ± 0.96 | −2.38 |  |
| 7 | 1,281 | 2,560 | 9 | −4.24 ± 0.72 | −3.63 |  |
| 8 | 2,561 | 5,120 | 10 | −5.52 ± 0.68 | −4.82 |  |
| 9 | 5,121 | 10,240 | 11 | −7.53 ± 0.69 | −6.06 |  |
| 10 | 10,241 | 20,480 | 12 | −8.59 ± 0.70 | −7.19 |  |
| 11 | 20,481 | 40,960 | 13 | −8.76 ± 0.71 | −8.38 |  |
| 12 | 40,961 | 81,920 | 14 | −8.84 ± 0.72 | −9.63 |  |
| 13 | 81,921 | 163,840 | 15 | −9.29 ± 0.76 | −10.83 |  |

#### The cells of the grid of the number of rules and the density

| Cell | Rules from | Rules to | Density from | Density to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|---|---|
| M1·P1 | 1 | 1 | 0.000488 | 0.000977 | 111 | 0.31 ± 0.43 | −0.07 |
| M1·P2 | 1 | 1 | 0.000977 | 0.00195 | 67 | 0.26 ± 0.63 | −0.08 |
| M1·P3 | 1 | 1 | 0.00195 | 0.00391 | 50 | −0.05 ± 0.69 | −0.09 |
| M1·P4 | 1 | 1 | 0.00391 | 0.00781 | 84 | −0.36 ± 0.95 | −0.10 |
| M1·P5 | 1 | 1 | 0.00781 | 0.0156 | 170 | 0.32 ± 0.64 | −0.12 |
| M1·P6 | 1 | 1 | 0.0156 | 0.0312 | 90 | −0.26 ± 0.81 | −0.14 |
| M1·P7 | 1 | 1 | 0.0312 | 0.0625 | 60 | −0.04 ± 1.37 | −0.17 |
| M1·P8 | 1 | 1 | 0.0625 | 0.125 | 66 | 0.40 ± 0.97 | −0.21 |
| M1·P9 | 1 | 1 | 0.125 | 0.25 | 61 | −0.44 ± 0.83 | −0.29 |
| M1·P10 | 1 | 1 | 0.25 | 0.5 | 60 | −0.18 ± 0.81, reference | −0.45 |
| M2·P2 | 2 | 2 | 0.000977 | 0.00195 | 58 | −0.89 ± 0.59 | −0.22 |
| M2·P3 | 2 | 2 | 0.00195 | 0.00391 | 74 | −0.56 ± 1.12 | −0.23 |
| M2·P4 | 2 | 2 | 0.00391 | 0.00781 | 57 | 0.02 ± 0.85 | −0.24 |
| M2·P5 | 2 | 2 | 0.00781 | 0.0156 | 50 | −0.32 ± 0.65 | −0.26 |
| M2·P6 | 2 | 2 | 0.0156 | 0.0312 | 148 | 0.07 ± 0.42 | −0.28 |
| M2·P7 | 2 | 2 | 0.0312 | 0.0625 | 72 | −0.13 ± 0.64 | −0.31 |
| M2·P8 | 2 | 2 | 0.0625 | 0.125 | 71 | −0.38 ± 0.85 | −0.35 |
| M2·P9 | 2 | 2 | 0.125 | 0.25 | 57 | −0.86 ± 1.10 | −0.43 |
| M2·P10 | 2 | 2 | 0.25 | 0.5 | 85 | −1.61 ± 0.91 | −0.59 |
| M2·P11 | 2 | 2 | 0.5 | 1 | 249 | −0.46 ± 0.66 | −1.19 |
| M3·P2 | 3 | 4 | 0.000977 | 0.00195 | 38 | −0.04 ± 0.79 | −0.34 |
| M3·P3 | 3 | 4 | 0.00195 | 0.00391 | 48 | −0.57 ± 0.70 | −0.34 |
| M3·P4 | 3 | 4 | 0.00391 | 0.00781 | 119 | 0.88 ± 0.96 | −0.36 |
| M3·P5 | 3 | 4 | 0.00781 | 0.0156 | 92 | −0.78 ± 0.58 | −0.37 |
| M3·P6 | 3 | 4 | 0.0156 | 0.0312 | 69 | −0.23 ± 1.04 | −0.39 |
| M3·P7 | 3 | 4 | 0.0312 | 0.0625 | 51 | −0.96 ± 1.31 | −0.42 |
| M3·P8 | 3 | 4 | 0.0625 | 0.125 | 41 | −0.93 ± 1.51 | −0.47 |
| M3·P9 | 3 | 4 | 0.125 | 0.25 | 68 | −0.84 ± 1.11 | −0.54 |
| M3·P10 | 3 | 4 | 0.25 | 0.5 | 82 | −0.64 ± 0.81 | −0.70 |
| M3·P11 | 3 | 4 | 0.5 | 1 | 107 | −1.40 ± 0.51 | −1.29 |
| M3·P12 | 3 | 4 | 1 | 1 | 127 | −3.77 ± 0.61 | −3.34 |
| M4·P3 | 5 | 8 | 0.00195 | 0.00391 | 48 | −0.75 ± 0.76 | −0.48 |
| M4·P4 | 5 | 8 | 0.00391 | 0.00781 | 30 | −0.85 ± 1.46 | −0.49 |
| M4·P5 | 5 | 8 | 0.00781 | 0.0156 | 54 | −1.08 ± 1.13 | −0.51 |
| M4·P6 | 5 | 8 | 0.0156 | 0.0312 | 41 | −0.85 ± 1.44 | −0.53 |
| M4·P7 | 5 | 8 | 0.0312 | 0.0625 | 57 | −1.17 ± 1.09 | −0.56 |
| M4·P8 | 5 | 8 | 0.0625 | 0.125 | 36 | −0.27 ± 1.21 | −0.60 |
| M4·P9 | 5 | 8 | 0.125 | 0.25 | 45 | −0.27 ± 1.12 | −0.68 |
| M4·P10 | 5 | 8 | 0.25 | 0.5 | 55 | −0.87 ± 1.04 | −0.83 |
| M4·P11 | 5 | 8 | 0.5 | 1 | 53 | −0.45 ± 1.16 | −1.41 |
| M4·P12 | 5 | 8 | 1 | 1 | 72 | −3.35 ± 0.56 | −3.39 |
| M5·P4 | 9 | 16 | 0.00391 | 0.00781 | 34 | −0.82 ± 1.10 | −0.64 |
| M5·P5 | 9 | 16 | 0.00781 | 0.0156 | 33 | −0.96 ± 0.95 | −0.65 |
| M5·P6 | 9 | 16 | 0.0156 | 0.0312 | 50 | −0.13 ± 0.88 | −0.67 |
| M5·P7 | 9 | 16 | 0.0312 | 0.0625 | 59 | −0.66 ± 1.22 | −0.70 |
| M5·P8 | 9 | 16 | 0.0625 | 0.125 | 33 | −0.77 ± 1.07 | −0.74 |
| M5·P9 | 9 | 16 | 0.125 | 0.25 | 30 | −1.33 ± 1.23 | −0.82 |
| M5·P10 | 9 | 16 | 0.25 | 0.5 | 51 | −1.58 ± 0.93 | −0.97 |
| M5·P11 | 9 | 16 | 0.5 | 1 | 74 | −1.76 ± 1.01 | −1.53 |
| M5·P12 | 9 | 16 | 1 | 1 | 62 | −3.74 ± 0.78 | −3.45 |
| M6·P5 | 17 | 32 | 0.00781 | 0.0156 | 48 | −0.71 ± 0.74 | −0.77 |
| M6·P6 | 17 | 32 | 0.0156 | 0.0312 | 44 | −0.56 ± 0.76 | −0.79 |
| M6·P7 | 17 | 32 | 0.0312 | 0.0625 | 77 | −1.03 ± 0.64 | −0.82 |
| M6·P8 | 17 | 32 | 0.0625 | 0.125 | 82 | −0.77 ± 0.60 | −0.86 |
| M6·P9 | 17 | 32 | 0.125 | 0.25 | 66 | −0.93 ± 0.86 | −0.94 |
| M6·P10 | 17 | 32 | 0.25 | 0.5 | 41 | −0.93 ± 1.20 | −1.09 |
| M6·P11 | 17 | 32 | 0.5 | 1 | 91 | −2.07 ± 0.70 | −1.63 |
| M6·P12 | 17 | 32 | 1 | 1 | 61 | −3.67 ± 0.74 | −3.50 |
| M7·P6 | 33 | 64 | 0.0156 | 0.0312 | 9 | 0.05 ± 1.49 | −0.93 |
| M7·P7 | 33 | 64 | 0.0312 | 0.0625 | 27 | 0.11 ± 1.06 | −0.96 |
| M7·P8 | 33 | 64 | 0.0625 | 0.125 | 63 | −0.91 ± 0.65 | −1.00 |
| M7·P9 | 33 | 64 | 0.125 | 0.25 | 99 | −0.80 ± 0.55 | −1.08 |
| M7·P10 | 33 | 64 | 0.25 | 0.5 | 97 | −1.48 ± 0.67 | −1.22 |
| M7·P11 | 33 | 64 | 0.5 | 1 | 112 | −2.02 ± 0.73 | −1.75 |
| M7·P12 | 33 | 64 | 1 | 1 | 73 | −3.49 ± 0.93 | −3.56 |
| M8·P8 | 65 | 128 | 0.0625 | 0.125 | 15 | −2.23 ± 1.58 | −1.13 |
| M8·P9 | 65 | 128 | 0.125 | 0.25 | 30 | −0.33 ± 0.95 | −1.21 |
| M8·P10 | 65 | 128 | 0.25 | 0.5 | 42 | −1.47 ± 1.00 | −1.35 |
| M8·P11 | 65 | 128 | 0.5 | 1 | 103 | −2.25 ± 0.59 | −1.87 |
| M8·P12 | 65 | 128 | 1 | 1 | 78 | −3.29 ± 0.83 | −3.62 |
| M9·P9 | 129 | 256 | 0.125 | 0.25 | 28 | −2.25 ± 0.93 | −1.34 |
| M9·P10 | 129 | 256 | 0.25 | 0.5 | 42 | −1.69 ± 0.90 | −1.48 |
| M9·P11 | 129 | 256 | 0.5 | 1 | 103 | −1.61 ± 0.60 | −1.99 |
| M9·P12 | 129 | 256 | 1 | 1 | 54 | −3.15 ± 0.83 | −3.69 |
| M10·P10 | 257 | 512 | 0.25 | 0.5 | 41 | −1.58 ± 0.94 | −1.61 |
| M10·P11 | 257 | 512 | 0.5 | 1 | 78 | −1.86 ± 0.73 | −2.10 |
| M10·P12 | 257 | 512 | 1 | 1 | 41 | −3.79 ± 0.69 | −3.74 |

#### The plateaus of the slices of the number of rules

| Slice | Rules from | Rules to | Cells | Level ± half-width | Law | Note |
|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 9 | 0.18 ± 0.22 | 0.00 |  |
| 2 | 2 | 2 | 10 | −0.20 ± 0.24 | −0.14 |  |
| 3 | 3 | 4 | 11 | −0.30 ± 0.27 | −0.25 |  |
| 4 | 5 | 8 | 10 | −0.45 ± 0.36 | −0.39 |  |
| 5 | 9 | 16 | 9 | −0.71 ± 0.40 | −0.53 |  |
| 6 | 17 | 32 | 8 | −0.69 ± 0.34 | −0.65 |  |
| 7 | 33 | 64 | 7 | −0.60 ± 0.39 | −0.79 |  |
| 8 | 65 | 128 | 5 | −0.96 ± 0.59 | −0.93 |  |
| 9 | 129 | 256 | 4 | −1.14 ± 0.62 | −1.06 |  |
| 10 | 257 | 512 | 3 | −1.07 ± 0.73 | −1.19 |  |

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
| Variance of the request shift, mean over the requests | 7.59 ± 1.81 |
| Requests | 3,737 |
| Trials | 3,912,571 |
| Failures | 328,713 |
| Parameters | 140 |
| Removed bins | V1·S1, V1·S2, V2·S2, V3·S2, V14·S1, V14·S3, V14·S4, V14·S6 |

### The variance of the request shift

The variance of the shift depends on the load:

$$\ln\sigma_j = z_j\cdot\gamma$$

- $\sigma_j$ — the standard deviation of the shift of the request $j$;
- $z_j$ — the row of the groups of the load of the request: its text length, density and number of rules;
- $\gamma$ — the parameters of the groups.

It has 29 parameters more than one variance, and $2\,\Delta\ln L$ = 695.2. The variance of the table above is the mean over the requests. A group is taken with the other two axes averaged over the requests.

| Axis | Group | From | To | Share of the requests | $\sigma^2$ |
|---|---|---|---|---|---|
| text length, words | 1 | 21 | 160 | 0.07 | 4.84 ± 2.89 |
| text length, words | 2 | 161 | 320 | 0.05 | 1.52 ± 0.76 |
| text length, words | 3 | 321 | 640 | 0.06 | 1.81 ± 0.87 |
| text length, words | 4 | 641 | 1,280 | 0.13 | 3.84 ± 1.48 |
| text length, words | 5 | 1,281 | 2,560 | 0.19 | 4.30 ± 1.58 |
| text length, words | 6 | 2,561 | 5,120 | 0.16 | 4.31 ± 1.74 |
| text length, words | 7 | 5,121 | 10,240 | 0.13 | 4.90 ± 2.10 |
| text length, words | 8 | 10,241 | 20,480 | 0.07 | 8.27 ± 5.06 |
| text length, words | 9 | 20,481 | 40,960 | 0.07 | 4.95 ± 2.93 |
| text length, words | 10 | 40,961 | 81,920 | 0.06 | 9.91 ± 7.30 |
| text length, words | 11 | 81,921 | 163,840 | 0.03 | 3.24 ± 2.45 |
| density | 1 | 0.000488 | 0.00195 | 0.05 | 24.32 ± 16.52 |
| density | 2 | 0.00195 | 0.00391 | 0.04 | 10.87 ± 6.28 |
| density | 3 | 0.00391 | 0.00781 | 0.07 | 4.90 ± 3.40 |
| density | 4 | 0.00781 | 0.0156 | 0.09 | 2.50 ± 1.57 |
| density | 5 | 0.0156 | 0.0312 | 0.08 | 2.34 ± 1.61 |
| density | 6 | 0.0312 | 0.0625 | 0.07 | 2.89 ± 1.93 |
| density | 7 | 0.0625 | 0.125 | 0.07 | 3.28 ± 1.62 |
| density | 8 | 0.125 | 0.25 | 0.08 | 3.15 ± 2.02 |
| density | 9 | 0.25 | 0.5 | 0.11 | 4.45 ± 2.18 |
| density | 10 | 0.5 | 1 | 0.21 | 4.81 ± 1.53 |
| density | 11 | 1 | 1 | 0.14 | 4.65 ± 1.43 |
| number of rules | 1 | 1 | 1 | 0.17 | 3.62 ± 1.93 |
| number of rules | 2 | 2 | 2 | 0.18 | 13.59 ± 6.46 |
| number of rules | 3 | 3 | 4 | 0.18 | 9.74 ± 3.81 |
| number of rules | 4 | 5 | 8 | 0.10 | 7.81 ± 2.32 |
| number of rules | 5 | 9 | 16 | 0.08 | 3.84 ± 1.13 |
| number of rules | 6 | 17 | 32 | 0.08 | 2.05 ± 0.67 |
| number of rules | 7 | 33 | 64 | 0.08 | 1.28 ± 0.89 |
| number of rules | 8 | 65 | 128 | 0.06 | 1.24 ± 1.36 |
| number of rules | 9 | 129 | 256 | 0.04 | 0.37 ± 0.39 |
| number of rules | 10 | 257 | 512 | 0.03 | 0.88 ± 1.11 |

The approximations through the groups, by the residuals in $\ln\sigma^2$, serve the eye.

| Axis | Approximation | Parameters | $\chi^2$ |
|---|---|---|---|
| text length, words | $a + b\,\log_2 v$ | $a$ = −0.30, $b$ = 0.38 | 25.6 over 11 groups |
| density | $a + b\,\log_2 p$ | $a$ = 4.01, $b$ = −0.22 | 39.2 over 11 groups |
| number of rules | $c + \frac{A}{1 + m/m_0}$ | $c$ = 0.22, $A$ = 11.66, $m_0$ = 6.62 | 26.7 over 10 groups |

### The laws

**The law of the length slices.** A two-asymptote hyperbola, chosen by the smallest QAIC among 3 forms; $\chi^2 = 92.1$ over 111 cells.

$$\eta_v(\ell) = \frac{1}{2}\left[(\kappa\,\ell + \lambda) + \mu - \sqrt{(\kappa\,\ell + \lambda - \mu)^2 + \kappa^2\omega^2}\,\right]$$

- $\eta_v(\ell)$ — the logit of a success of a rule word on its place in the slice of a text length;
- $\ell = \log_2 s$ — the binary logarithm of the word number $s$ in the answer;
- $\mu$ — the own level of the slice, the plateau of its curve at $s \to 0$, in the table of the slices.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $\kappa$ | the slope of the falling asymptote | −0.48 ± 0.07 |
| $\lambda$ | the intercept of the falling asymptote at the zero of the abscissa | 14.64 ± 1.11 |
| $\omega$ | the width of the corner | 1.36 ± 1.10 |

**The law of the levels of the slices.** A binary exponential, chosen by the smallest QAIC among 3 forms; $\chi^2 = 10.4$ over 13 slices.

$$\mu(u) = \mu - A\cdot 2^{\gamma u}$$

- $\mu(u)$ — the level of the slices;
- $u = \log_2(v/20)$ — the binary logarithm of the text length $v$ counted from 20 words.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $\mu$ | the level | 11.40 ± 0.82 |
| $A$ | the amplitude of the change | 0.01 ± 0.05 |
| $\gamma$ | the exponent of the change per unit of the abscissa | 0.62 ± 0.40 |

**The law of the density.** A two-slope hyperbola, chosen by the smallest QAIC among 4 forms; $\chi^2 = 5.5$ over 10 bins.

$$P(x) = \mu + \beta\,(x - x_*) + \frac{\kappa}{2}\left[(x - x_*) + \sqrt{(x - x_*)^2 + \omega^2}\,\right]$$

- $P(x)$ — the contribution of the density to the logit of a success;
- $x = \log_2(p/2^{-10})$ — the binary logarithm of the density $p = m/D$ counted from $2^{-10}$.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $\mu$ | the level at the crossing of the asymptotes | 9.73 ± 9.37 |
| $\kappa$ | the change of the slope at the corner | −3.51 ± 0.85 |
| $x_*$ | the abscissa of the corner | 0.00 ± 0.00 |
| $\omega$ | the width of the corner | 5.99 ± 5.08 |
| $\beta$ | the slope of the left asymptote | 2.76 ± 0.82 |

On the bound of its range: $x_*$.

**The law of the number of rules.** A line, chosen by the smallest QAIC among 3 forms; $\chi^2 = 11.3$ over 9 bins.

$$M(x) = a + b\,x$$

- $M(x)$ — the contribution of the number of rules to the logit of a success;
- $x = \log_2 m$ — the binary logarithm of the number of rules $m$.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $a$ | the value of the law at the zero of the abscissa | 0.71 ± 2.16 |
| $b$ | the slope | −0.71 ± 0.08 |

**The law of the rule number.** A slanted hyperbola, chosen by the smallest QAIC among 3 forms; $\chi^2 = 11.3$ over 9 bins.

$$R(x) = \mu + \frac{\kappa}{2}\left[(x - x_*) + \sqrt{(x - x_*)^2 + \omega^2}\,\right]$$

- $R(x)$ — the contribution of the rule number to the logit of a success;
- $x = \log_2 r$ — the binary logarithm of the number $r$ of the rule in the list.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $\mu$ | the level | −1.20 ± 2.00 |
| $\kappa$ | the slope of the falling asymptote | −0.44 ± 0.03 |
| $x_*$ | the abscissa of the corner | 2.23 ± 0.51 |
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
| $\alpha$ | 10.11 ± 1.02 |
| $\mu_0$ | 11.38 ± 0.79 |
| $\mu_P$ | −0.79 ± 0.78 |
| $\lambda_M$ | 0.71 ± 2.16 |
| $\lambda_R$ | −1.20 ± 2.00 |

### The capacities

| Capacity | q | By the law | By the bins |
|---|---|---|---|
| instruction capacity, rules | 0.5 | 18.3 (15.2–22.0) | 18.1 |
| fatigue capacity, words | 0.5 | 8.0·10⁵ (2.1·10⁵–3.0·10⁶), continuation of the law | - |

The instruction capacity is the number of rules at which the price of the list of rules, the number of rules and the rule numbers together, spends the level. The fatigue capacity is the word at which the full law of the length grid spends it, on a text of the same length.

### The bins after the correction

#### The cells of the length grid

| Cell | Text from | Text to | Word from | Word to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|---|---|
| V1·S1 | 1 | 20 | 1 | 10 | 11 | excluded | — |
| V1·S2 | 1 | 20 | 11 | 20 | 11 | excluded | — |
| V2·S1 | 21 | 40 | 1 | 10 | 28 | −0.04 ± 3.89 | −0.54 |
| V2·S2 | 21 | 40 | 11 | 20 | 33 | excluded | — |
| V2·S3 | 21 | 40 | 21 | 40 | 33 | −1.15 ± 4.12 | −0.58 |
| V3·S1 | 41 | 80 | 1 | 10 | 73 | −1.38 ± 1.53 | −0.53 |
| V3·S2 | 41 | 80 | 11 | 20 | 75 | excluded | — |
| V3·S3 | 41 | 80 | 21 | 40 | 75 | 0.01 ± 1.48 | −0.56 |
| V3·S4 | 41 | 80 | 41 | 80 | 77 | −0.14 ± 1.95 | −0.59 |
| V4·S1 | 81 | 160 | 1 | 10 | 124 | −0.24 ± 1.16 | −0.37 |
| V4·S2 | 81 | 160 | 11 | 20 | 126 | −0.84 ± 1.08 | −0.39 |
| V4·S3 | 81 | 160 | 21 | 40 | 131 | −0.27 ± 0.82 | −0.41 |
| V4·S4 | 81 | 160 | 41 | 80 | 136 | −0.68 ± 0.82 | −0.45 |
| V4·S5 | 81 | 160 | 81 | 160 | 136 | −0.02 ± 0.92 | −0.54 |
| V5·S1 | 161 | 320 | 1 | 10 | 148 | −0.88 ± 1.07 | −0.64 |
| V5·S2 | 161 | 320 | 11 | 20 | 156 | −0.33 ± 0.95 | −0.65 |
| V5·S3 | 161 | 320 | 21 | 40 | 165 | 0.39 ± 0.70 | −0.67 |
| V5·S4 | 161 | 320 | 41 | 80 | 171 | −0.88 ± 0.54 | −0.69 |
| V5·S5 | 161 | 320 | 81 | 160 | 172 | −1.16 ± 0.51 | −0.75 |
| V5·S6 | 161 | 320 | 161 | 320 | 175 | −1.17 ± 0.52 | −0.89 |
| V6·S1 | 321 | 640 | 1 | 10 | 195 | −0.17 ± 1.07 | −0.40 |
| V6·S2 | 321 | 640 | 11 | 20 | 193 | 1.04 ± 0.82 | −0.42 |
| V6·S3 | 321 | 640 | 21 | 40 | 217 | 0.04 ± 0.62 | −0.44 |
| V6·S4 | 321 | 640 | 41 | 80 | 219 | −0.83 ± 0.54 | −0.48 |
| V6·S5 | 321 | 640 | 81 | 160 | 227 | −1.11 ± 0.49 | −0.57 |
| V6·S6 | 321 | 640 | 161 | 320 | 227 | −1.36 ± 0.49 | −0.79 |
| V6·S7 | 321 | 640 | 321 | 640 | 230 | −1.64 ± 0.49 | −1.14 |
| V7·S1 | 641 | 1,280 | 1 | 10 | 342 | 0.16 ± 0.62 | 0.37 |
| V7·S2 | 641 | 1,280 | 11 | 20 | 333 | 0.98 ± 0.64 | 0.32 |
| V7·S3 | 641 | 1,280 | 21 | 40 | 364 | 0.16 ± 0.60 | 0.26 |
| V7·S4 | 641 | 1,280 | 41 | 80 | 410 | −0.26 ± 0.58 | 0.10 |
| V7·S5 | 641 | 1,280 | 81 | 160 | 427 | −0.41 ± 0.54 | −0.23 |
| V7·S6 | 641 | 1,280 | 161 | 320 | 453 | −0.75 ± 0.52 | −0.64 |
| V7·S7 | 641 | 1,280 | 321 | 640 | 466 | −1.15 ± 0.52 | −1.09 |
| V7·S8 | 641 | 1,280 | 641 | 1,280 | 468 | −1.81 ± 0.55 | −1.52 |
| V8·S1 | 1,281 | 2,560 | 1 | 10 | 353 | −0.51 ± 0.71 | 0.23 |
| V8·S2 | 1,281 | 2,560 | 11 | 20 | 376 | 0.57 ± 0.63 | 0.19 |
| V8·S3 | 1,281 | 2,560 | 21 | 40 | 407 | 0.46 ± 0.60 | 0.14 |
| V8·S4 | 1,281 | 2,560 | 41 | 80 | 495 | −0.08 ± 0.56 | 0.02 |
| V8·S5 | 1,281 | 2,560 | 81 | 160 | 537 | −0.29 ± 0.55 | −0.26 |
| V8·S6 | 1,281 | 2,560 | 161 | 320 | 611 | −0.59 ± 0.53 | −0.65 |
| V8·S7 | 1,281 | 2,560 | 321 | 640 | 666 | −1.05 ± 0.53 | −1.09 |
| V8·S8 | 1,281 | 2,560 | 641 | 1,280 | 685 | −1.61 ± 0.52 | −1.55 |
| V8·S9 | 1,281 | 2,560 | 1,281 | 2,560 | 686 | −2.32 ± 0.54 | −2.00 |
| V9·S1 | 2,561 | 5,120 | 1 | 10 | 409 | −0.62 ± 0.69 | −0.22 |
| V9·S2 | 2,561 | 5,120 | 11 | 20 | 419 | −0.11 ± 0.74 | −0.25 |
| V9·S3 | 2,561 | 5,120 | 21 | 40 | 456 | −0.08 ± 0.68 | −0.27 |
| V9·S4 | 2,561 | 5,120 | 41 | 80 | 481 | −0.36 ± 0.65 | −0.32 |
| V9·S5 | 2,561 | 5,120 | 81 | 160 | 507 | −0.50 ± 0.62 | −0.45 |
| V9·S6 | 2,561 | 5,120 | 161 | 320 | 533 | −0.47 ± 0.57 | −0.73 |
| V9·S7 | 2,561 | 5,120 | 321 | 640 | 552 | −0.83 ± 0.56 | −1.13 |
| V9·S8 | 2,561 | 5,120 | 641 | 1,280 | 561 | −1.42 ± 0.53 | −1.57 |
| V9·S9 | 2,561 | 5,120 | 1,281 | 2,560 | 556 | −2.04 ± 0.53 | −2.03 |
| V9·S10 | 2,561 | 5,120 | 2,561 | 5,120 | 554 | −2.36 ± 0.54 | −2.47 |
| V10·S1 | 5,121 | 10,240 | 1 | 10 | 309 | −1.10 ± 0.79 | −0.54 |
| V10·S2 | 5,121 | 10,240 | 11 | 20 | 299 | −0.40 ± 0.90 | −0.55 |
| V10·S3 | 5,121 | 10,240 | 21 | 40 | 330 | −0.33 ± 0.77 | −0.57 |
| V10·S4 | 5,121 | 10,240 | 41 | 80 | 352 | −0.64 ± 0.72 | −0.60 |
| V10·S5 | 5,121 | 10,240 | 81 | 160 | 368 | −0.59 ± 0.71 | −0.67 |
| V10·S6 | 5,121 | 10,240 | 161 | 320 | 393 | −0.72 ± 0.65 | −0.85 |
| V10·S7 | 5,121 | 10,240 | 321 | 640 | 403 | −1.08 ± 0.60 | −1.17 |
| V10·S8 | 5,121 | 10,240 | 641 | 1,280 | 430 | −1.52 ± 0.57 | −1.59 |
| V10·S9 | 5,121 | 10,240 | 1,281 | 2,560 | 442 | −1.98 ± 0.57 | −2.05 |
| V10·S10 | 5,121 | 10,240 | 2,561 | 5,120 | 452 | −2.36 ± 0.57 | −2.51 |
| V10·S11 | 5,121 | 10,240 | 5,121 | 10,240 | 444 | −2.75 ± 0.56 | −2.96 |
| V11·S1 | 10,241 | 20,480 | 1 | 10 | 118 | −2.49 ± 1.19 | −0.92 |
| V11·S2 | 10,241 | 20,480 | 11 | 20 | 115 | −1.49 ± 1.46 | −0.94 |
| V11·S3 | 10,241 | 20,480 | 21 | 40 | 132 | −0.46 ± 1.33 | −0.95 |
| V11·S4 | 10,241 | 20,480 | 41 | 80 | 159 | −0.80 ± 1.34 | −0.97 |
| V11·S5 | 10,241 | 20,480 | 81 | 160 | 188 | −0.63 ± 1.09 | −1.00 |
| V11·S6 | 10,241 | 20,480 | 161 | 320 | 197 | −0.40 ± 1.38 | −1.08 |
| V11·S7 | 10,241 | 20,480 | 321 | 640 | 210 | −0.57 ± 1.10 | −1.29 |
| V11·S8 | 10,241 | 20,480 | 641 | 1,280 | 233 | −1.32 ± 0.83 | −1.64 |
| V11·S9 | 10,241 | 20,480 | 1,281 | 2,560 | 240 | −1.73 ± 0.79 | −2.07 |
| V11·S10 | 10,241 | 20,480 | 2,561 | 5,120 | 248 | −2.12 ± 0.78 | −2.52 |
| V11·S11 | 10,241 | 20,480 | 5,121 | 10,240 | 251 | −2.94 ± 0.66 | −2.99 |
| V11·S12 | 10,241 | 20,480 | 10,241 | 20,480 | 249 | −3.38 ± 0.64 | −3.41 |
| V12·S1 | 20,481 | 40,960 | 1 | 10 | 98 | −2.57 ± 1.29 | −1.99 |
| V12·S2 | 20,481 | 40,960 | 11 | 20 | 96 | −2.34 ± 1.28 | −1.99 |
| V12·S3 | 20,481 | 40,960 | 21 | 40 | 111 | −2.22 ± 1.24 | −2.00 |
| V12·S4 | 20,481 | 40,960 | 41 | 80 | 141 | −2.00 ± 1.27 | −2.01 |
| V12·S5 | 20,481 | 40,960 | 81 | 160 | 166 | −2.03 ± 1.35 | −2.02 |
| V12·S6 | 20,481 | 40,960 | 161 | 320 | 180 | −1.70 ± 1.39 | −2.03 |
| V12·S7 | 20,481 | 40,960 | 321 | 640 | 198 | −1.85 ± 1.34 | −2.06 |
| V12·S8 | 20,481 | 40,960 | 641 | 1,280 | 215 | −1.93 ± 1.26 | −2.13 |
| V12·S9 | 20,481 | 40,960 | 1,281 | 2,560 | 224 | −1.93 ± 1.16 | −2.30 |
| V12·S10 | 20,481 | 40,960 | 2,561 | 5,120 | 236 | −2.23 ± 1.06 | −2.62 |
| V12·S11 | 20,481 | 40,960 | 5,121 | 10,240 | 234 | −2.77 ± 0.83 | −3.04 |
| V12·S12 | 20,481 | 40,960 | 10,241 | 20,480 | 236 | −3.22 ± 0.71 | −3.49 |
| V12·S13 | 20,481 | 40,960 | 20,481 | 40,960 | 234 | −3.36 ± 0.68 | −3.92 |
| V13·S1 | 40,961 | 81,920 | 1 | 10 | 63 | −4.56 ± 1.58 | −2.82 |
| V13·S2 | 40,961 | 81,920 | 11 | 20 | 58 | −3.28 ± 2.13 | −2.83 |
| V13·S3 | 40,961 | 81,920 | 21 | 40 | 76 | −2.65 ± 1.76 | −2.83 |
| V13·S4 | 40,961 | 81,920 | 41 | 80 | 102 | −3.32 ± 1.48 | −2.83 |
| V13·S5 | 40,961 | 81,920 | 81 | 160 | 135 | −2.98 ± 1.72 | −2.84 |
| V13·S6 | 40,961 | 81,920 | 161 | 320 | 151 | −2.86 ± 2.03 | −2.85 |
| V13·S7 | 40,961 | 81,920 | 321 | 640 | 167 | −1.30 ± 2.88 | −2.86 |
| V13·S8 | 40,961 | 81,920 | 641 | 1,280 | 183 | −0.58 ± 2.87 | −2.88 |
| V13·S9 | 40,961 | 81,920 | 1,281 | 2,560 | 194 | −2.39 ± 0.94 | −2.91 |
| V13·S10 | 40,961 | 81,920 | 2,561 | 5,120 | 191 | −2.86 ± 0.85 | −3.00 |
| V13·S11 | 40,961 | 81,920 | 5,121 | 10,240 | 197 | −3.38 ± 0.83 | −3.21 |
| V13·S12 | 40,961 | 81,920 | 10,241 | 20,480 | 202 | −3.83 ± 0.81 | −3.56 |
| V13·S13 | 40,961 | 81,920 | 20,481 | 40,960 | 200 | −4.13 ± 0.81 | −3.99 |
| V13·S14 | 40,961 | 81,920 | 40,961 | 81,920 | 200 | −4.72 ± 0.86 | −4.42 |
| V14·S1 | 81,921 | 163,840 | 1 | 10 | 20 | excluded | — |
| V14·S2 | 81,921 | 163,840 | 11 | 20 | 20 | −4.82 ± 2.36 | −2.75 |
| V14·S3 | 81,921 | 163,840 | 21 | 40 | 35 | excluded | — |
| V14·S4 | 81,921 | 163,840 | 41 | 80 | 42 | excluded | — |
| V14·S5 | 81,921 | 163,840 | 81 | 160 | 57 | −4.00 ± 2.17 | −2.76 |
| V14·S6 | 81,921 | 163,840 | 161 | 320 | 73 | excluded | — |
| V14·S7 | 81,921 | 163,840 | 321 | 640 | 88 | −1.87 ± 1.97 | −2.78 |
| V14·S8 | 81,921 | 163,840 | 641 | 1,280 | 85 | −2.19 ± 1.15 | −2.80 |
| V14·S9 | 81,921 | 163,840 | 1,281 | 2,560 | 100 | −2.73 ± 0.96 | −2.85 |
| V14·S10 | 81,921 | 163,840 | 2,561 | 5,120 | 98 | −2.75 ± 0.82 | −2.94 |
| V14·S11 | 81,921 | 163,840 | 5,121 | 10,240 | 104 | −3.48 ± 0.77 | −3.18 |
| V14·S12 | 81,921 | 163,840 | 10,241 | 20,480 | 106 | −3.92 ± 0.77 | −3.55 |
| V14·S13 | 81,921 | 163,840 | 20,481 | 40,960 | 103 | −4.20 ± 0.75 | −3.99 |
| V14·S14 | 81,921 | 163,840 | 40,961 | 81,920 | 106 | −4.68 ± 0.75 | −4.44 |
| V14·S15 | 81,921 | 163,840 | 81,921 | 163,840 | 96 | −5.23 ± 0.89 | −4.87 |

#### The levels of the length slices

| Slice | Text, words from | Text, words to | Cells | Level ± half-width | Law | Note |
|---|---|---|---|---|---|---|
| 1 | 21 | 40 | 2 | −0.50 ± 3.75 | −0.01 |  |
| 2 | 41 | 80 | 3 | −0.49 ± 1.75 | −0.02 |  |
| 3 | 81 | 160 | 5 | −0.32 ± 1.21 | −0.04 |  |
| 4 | 161 | 320 | 6 | −0.60 ± 0.77 | −0.06 |  |
| 5 | 321 | 640 | 7 | −0.36 ± 0.77 | −0.11 |  |
| 6 | 641 | 1,280 | 8 | 0.43 ± 0.83 | −0.16 |  |
| 7 | 1,281 | 2,560 | 9 | 0.28 ± 0.74 | −0.26 |  |
| 8 | 2,561 | 5,120 | 10 | −0.18 ± 0.82 | −0.39 |  |
| 9 | 5,121 | 10,240 | 11 | −0.50 ± 0.82 | −0.61 |  |
| 10 | 10,241 | 20,480 | 12 | −0.89 ± 1.14 | −0.90 |  |
| 11 | 20,481 | 40,960 | 13 | −1.96 ± 1.13 | −1.40 |  |
| 12 | 40,961 | 81,920 | 14 | −2.80 ± 0.95 | −2.24 |  |
| 13 | 81,921 | 163,840 | 11 | −2.72 ± 1.10 | −3.28 |  |

#### The density

| Bin | Density from | Density to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 0.000488 | 0.000977 | 89 | −0.87 ± 0.47 | −0.74 |
| 2 | 0.000977 | 0.00195 | 103 | 2.39 ± 3.14, outside the law | 0.33 |
| 3 | 0.00195 | 0.00391 | 132 | 1.95 ± 1.14 | 1.12 |
| 4 | 0.00391 | 0.00781 | 253 | 1.52 ± 0.98 | 1.63 |
| 5 | 0.00781 | 0.0156 | 320 | 1.46 ± 0.84 | 1.83 |
| 6 | 0.0156 | 0.0312 | 284 | 1.89 ± 0.80 | 1.88 |
| 7 | 0.0312 | 0.0625 | 262 | 1.76 ± 0.84 | 1.76 |
| 8 | 0.0625 | 0.125 | 248 | 1.79 ± 0.83 | 1.57 |
| 9 | 0.125 | 0.25 | 307 | 1.22 ± 0.79 | 1.26 |
| 10 | 0.25 | 0.5 | 423 | 0.79 ± 0.78, reference | 0.90 |
| 11 | 0.5 | 1 | 792 | 0.29 ± 0.80 | 0.40 |
| 12 | 1 | 1 | 537 | 0.17 ± 0.83 | 0.06 |

#### The number of rules

| Bin | Rules from | Rules to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 1 | 1 | 652 | −0.71 ± 2.16, reference | 0.00 |
| 2 | 2 | 2 | 672 | 0.58 ± 0.56 | −0.71 |
| 3 | 3 | 4 | 680 | −1.13 ± 0.49 | −1.35 |
| 4 | 5 | 8 | 373 | −1.87 ± 0.56 | −2.01 |
| 5 | 9 | 16 | 307 | −3.38 ± 0.53 | −2.76 |
| 6 | 17 | 32 | 307 | −4.33 ± 0.51 | −3.42 |
| 7 | 33 | 64 | 287 | −5.05 ± 0.52 | −4.13 |
| 8 | 65 | 128 | 208 | −5.26 ± 0.55 | −4.76 |
| 9 | 129 | 256 | 143 | −5.03 ± 0.55 | −5.47 |
| 10 | 257 | 512 | 121 | −4.84 ± 0.63 | −6.06 |

#### The rule number

| Bin | Rule number from | Rule number to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 1 | 1 | 3,708 | 1.20 ± 2.00, reference | 0.00 |
| 2 | 2 | 2 | 3,056 | −0.65 ± 0.43 | −0.00 |
| 3 | 3 | 4 | 2,395 | 0.15 ± 0.10 | −0.00 |
| 4 | 5 | 8 | 1,725 | −0.29 ± 0.26 | −0.19 |
| 5 | 9 | 16 | 1,354 | −0.46 ± 0.23 | −0.60 |
| 6 | 17 | 32 | 1,061 | −1.02 ± 0.24 | −1.02 |
| 7 | 33 | 64 | 756 | −1.48 ± 0.24 | −1.45 |
| 8 | 65 | 128 | 471 | −1.89 ± 0.24 | −1.87 |
| 9 | 129 | 256 | 264 | −2.27 ± 0.24 | −2.30 |
| 10 | 257 | 512 | 121 | −2.69 ± 0.24 | −2.69 |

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
| Variance of the request shift, mean over the requests | 6.83 ± 1.50 |
| Requests | 3,188 |
| Trials | 37,718,251 |
| Failures | 40,883 |
| Parameters | 40 |
| Removed bins | text length 1, text length 2 |

### The variance of the request shift

The variance of the shift depends on the load:

$$\ln\sigma_j = z_j\cdot\gamma$$

- $\sigma_j$ — the standard deviation of the shift of the request $j$;
- $z_j$ — the row of the groups of the load of the request: its text length, density and number of rules;
- $\gamma$ — the parameters of the groups.

It has 25 parameters more than one variance, and $2\,\Delta\ln L$ = 332.4. The variance of the table above is the mean over the requests. A group is taken with the other two axes averaged over the requests.

| Axis | Group | From | To | Share of the requests | $\sigma^2$ |
|---|---|---|---|---|---|
| text length, words | 1 | 41 | 1,280 | 0.25 | 7.87 ± 3.00 |
| text length, words | 2 | 1,281 | 2,560 | 0.17 | 4.11 ± 1.35 |
| text length, words | 3 | 2,561 | 5,120 | 0.16 | 3.63 ± 1.06 |
| text length, words | 4 | 5,121 | 10,240 | 0.15 | 5.33 ± 1.49 |
| text length, words | 5 | 10,241 | 20,480 | 0.09 | 5.00 ± 1.80 |
| text length, words | 6 | 20,481 | 40,960 | 0.08 | 4.01 ± 1.26 |
| text length, words | 7 | 40,961 | 81,920 | 0.07 | 4.56 ± 1.67 |
| text length, words | 8 | 81,921 | 163,840 | 0.04 | 8.33 ± 4.88 |
| density | 1 | 0.000488 | 0.00195 | 0.06 | 6.00 ± 4.13 |
| density | 2 | 0.00195 | 0.00391 | 0.04 | 8.63 ± 4.72 |
| density | 3 | 0.00391 | 0.00781 | 0.08 | 7.30 ± 4.27 |
| density | 4 | 0.00781 | 0.0156 | 0.10 | 6.67 ± 2.84 |
| density | 5 | 0.0156 | 0.0312 | 0.09 | 4.36 ± 1.61 |
| density | 6 | 0.0312 | 0.0625 | 0.08 | 4.85 ± 1.93 |
| density | 7 | 0.0625 | 0.125 | 0.08 | 4.35 ± 1.53 |
| density | 8 | 0.125 | 0.25 | 0.10 | 2.93 ± 1.14 |
| density | 9 | 0.25 | 0.5 | 0.13 | 3.82 ± 1.39 |
| density | 10 | 0.5 | 1 | 0.24 | 6.13 ± 1.90 |
| number of rules | 1 | 1 | 1 | 0.20 | 9.24 ± 4.39 |
| number of rules | 2 | 2 | 2 | 0.21 | 9.04 ± 3.19 |
| number of rules | 3 | 3 | 4 | 0.17 | 7.39 ± 2.35 |
| number of rules | 4 | 5 | 8 | 0.09 | 5.88 ± 2.00 |
| number of rules | 5 | 9 | 16 | 0.08 | 3.54 ± 1.41 |
| number of rules | 6 | 17 | 32 | 0.08 | 2.74 ± 1.03 |
| number of rules | 7 | 33 | 64 | 0.07 | 2.07 ± 0.81 |
| number of rules | 8 | 65 | 128 | 0.04 | 1.38 ± 0.64 |
| number of rules | 9 | 129 | 256 | 0.03 | 0.70 ± 0.49 |
| number of rules | 10 | 257 | 512 | 0.03 | 0.76 ± 0.44 |

The approximations through the groups, by the residuals in $\ln\sigma^2$, serve the eye.

| Axis | Approximation | Parameters | $\chi^2$ |
|---|---|---|---|
| text length, words | $c + \frac{A}{v}$ | $c$ = 4.40, $A$ = 1306.24 | 11.3 over 8 groups |
| density | $a + b\,\log_2 p$ | $a$ = 4.11, $b$ = −0.20 | 16.6 over 10 groups |
| number of rules | $c + \frac{A}{1 + m/m_0}$ | $c$ = 0.55, $A$ = 10.08, $m_0$ = 7.51 | 2.0 over 10 groups |

### The laws

The laws run through the bins without the poorly determined ones; a bin weighs $1/(\sigma_i^2 + \tau^2)$, its own variance and the scatter of the bins around the law, and the errors are carried by the full covariance of the bins.

**The law of the length.** A line, chosen by the smallest QAIC among 3 forms; $\chi^2 = 10.4$ over 12 bins.

$$V(u) = a + b\,u$$

- $V(u)$ — the contribution of the text length to the logit of no misfire;
- $u = \log_2(v/20)$ — the binary logarithm of the text length $v$ counted from 20 words.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $a$ | the value of the law at the zero of the abscissa | 13.46 ± 1.37 |
| $b$ | the slope | −0.26 ± 0.10 |

**The law of the share of the answer.** A line, chosen by the smallest QAIC among 2 forms; $\chi^2 = 2.2$ over 9 bins.

$$Q(q) = a + b\,q$$

- $Q(q)$ — the contribution of the share of the answer to the logit of no misfire;
- $q = s/v$ — the share of the answer already written.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $a$ | the value of the law at the zero of the abscissa | 1.07 ± 0.49 |
| $b$ | the slope | −1.19 ± 0.54 |

A fall of 1.19 over the whole answer.

**The law of the density.** A binary exponential, chosen by the smallest QAIC among 4 forms; $\chi^2 = 7.8$ over 10 bins.

$$P(x) = \mu - A\cdot 2^{\gamma x}$$

- $P(x)$ — the contribution of the density to the logit of no misfire;
- $x = \log_2(p/2^{-10})$ — the binary logarithm of the density $p = m/D$ counted from $2^{-10}$, and $p$ the density itself.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $\mu$ | the level | 2.09 ± 1.92 |
| $A$ | the amplitude of the change | 0.24 ± 0.79 |
| $\gamma$ | the exponent of the change per unit of the abscissa | 0.39 ± 0.42 |

**The law of the number of rules.** A line, chosen by the smallest QAIC among 3 forms; $\chi^2 = 7.7$ over 9 bins.

$$M(x) = a + b\,x$$

- $M(x)$ — the contribution of the number of rules to the logit of no misfire;
- $x = \log_2 m$ — the binary logarithm of the number of rules $m$.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $a$ | the value of the law at the zero of the abscissa | −1.09 ± 1.04 |
| $b$ | the slope | −0.61 ± 0.07 |

### The level

$$\alpha_F = V(20) + Q(0) + \delta_P + M(1)$$

- $\alpha_F$ — the level of the quantity, the logit at the zero point of the loads;
- $V(20)$ — the law of the length at 20 words;
- $Q(0)$ — the law of the share of the answer at its start;
- $\delta_P$ — the maximum of the law of the density;
- $M(1)$ — the law of the number of rules at one rule.

| Term | Value ± half-width |
|---|---|
| $\alpha_F$ | 15.29 ± 1.68 |
| $V(20)$ | 13.46 ± 1.37 |
| $Q(0)$ | 1.07 ± 0.49 |
| $\delta_P$ | 1.85 ± 1.17 |
| $M(1)$ | −1.09 ± 1.04 |

The maximum of the law of the density stands at the density 0.0010. The edge of the measured area: 512 rules and 163,840 words.

### The capacities

| Capacity | q | By the law | By the bins |
|---|---|---|---|
| instruction capacity, rules | 0.5 | 3.3·10⁷ (2.3·10⁶–4.7·10⁸), continuation of the law | at least 512, reserve left 10.33 |
| fatigue capacity, words | 0.5 | 8.4·10¹⁷ (4.6·10¹²–1.5·10²³), continuation of the law | - |

The instruction capacity is the number of rules at the zero point. The fatigue capacity is the number of the last word of a text of the same length at the zero point.

### The bins after the correction

#### The text length

| Bin | Text, words from | Text, words to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 1 | 20 | 8 | excluded | — |
| 2 | 21 | 40 | 17 | excluded | — |
| 3 | 41 | 80 | 56 | −1.36 ± 2.17 | −0.51 |
| 4 | 81 | 160 | 82 | −1.26 ± 1.63 | −0.76 |
| 5 | 161 | 320 | 124 | 0.40 ± 1.52 | −1.01 |
| 6 | 321 | 640 | 172 | −0.26 ± 1.02 | −1.26 |
| 7 | 641 | 1,280 | 356 | −1.40 ± 0.76 | −1.51 |
| 8 | 1,281 | 2,560 | 548 | −1.86 ± 0.84 | −1.76 |
| 9 | 2,561 | 5,120 | 520 | −2.19 ± 0.89 | −2.01 |
| 10 | 5,121 | 10,240 | 473 | −2.28 ± 0.94 | −2.27 |
| 11 | 10,241 | 20,480 | 277 | −2.28 ± 1.04 | −2.50 |
| 12 | 20,481 | 40,960 | 251 | −2.90 ± 1.12 | −2.74 |
| 13 | 40,961 | 81,920 | 214 | −3.00 ± 1.21 | −3.00 |
| 14 | 81,921 | 163,840 | 115 | −2.86 ± 1.49 | −3.25 |

#### The share of the answer

| Bin | Share from | Share to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 0 | 0.1 | 3,183 | −0.16 ± 0.16 | −0.06 |
| 2 | 0.1 | 0.2 | 3,088 | −0.23 ± 0.13 | −0.18 |
| 3 | 0.2 | 0.3 | 3,084 | −0.29 ± 0.16 | −0.30 |
| 4 | 0.3 | 0.4 | 3,070 | −0.41 ± 0.19 | −0.42 |
| 5 | 0.4 | 0.5 | 3,067 | −0.54 ± 0.21 | −0.54 |
| 6 | 0.5 | 0.6 | 3,060 | −0.73 ± 0.35 | −0.66 |
| 7 | 0.6 | 0.7 | 3,043 | −0.78 ± 0.39 | −0.77 |
| 8 | 0.7 | 0.8 | 3,036 | −0.88 ± 0.42 | −0.89 |
| 9 | 0.8 | 0.9 | 3,037 | −1.04 ± 0.54 | −1.01 |
| 10 | 0.9 | 1 | 3,048 | −1.07 ± 0.49, reference | −1.13 |

#### The density

| Bin | Density from | Density to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 0.000488 | 0.000977 | 89 | 0.39 ± 1.64 | 0.04 |
| 2 | 0.000977 | 0.00195 | 105 | −0.15 ± 1.15 | −0.02 |
| 3 | 0.00195 | 0.00391 | 132 | −0.46 ± 0.85 | −0.10 |
| 4 | 0.00391 | 0.00781 | 255 | 0.20 ± 1.12 | −0.22 |
| 5 | 0.00781 | 0.0156 | 320 | −0.55 ± 1.07 | −0.35 |
| 6 | 0.0156 | 0.0312 | 284 | −0.81 ± 1.01 | −0.53 |
| 7 | 0.0312 | 0.0625 | 262 | 0.20 ± 1.14 | −0.78 |
| 8 | 0.0625 | 0.125 | 249 | −1.47 ± 1.13 | −1.04 |
| 9 | 0.125 | 0.25 | 307 | −1.54 ± 1.18 | −1.44 |
| 10 | 0.25 | 0.5 | 423 | −1.85 ± 1.17, reference | −1.93 |
| 11 | 0.5 | 1 | 787 | −2.53 ± 1.19 | −2.57 |

#### The number of rules

| Bin | Rules from | Rules to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 1 | 1 | 653 | 1.09 ± 1.04, reference | 0.00 |
| 2 | 2 | 2 | 674 | 0.00 ± 0.56 | −0.61 |
| 3 | 3 | 4 | 554 | −0.82 ± 0.47 | −1.10 |
| 4 | 5 | 8 | 302 | −1.78 ± 0.54 | −1.71 |
| 5 | 9 | 16 | 248 | −2.70 ± 0.54 | −2.39 |
| 6 | 17 | 32 | 247 | −3.08 ± 0.46 | −2.90 |
| 7 | 33 | 64 | 216 | −3.64 ± 0.47 | −3.47 |
| 8 | 65 | 128 | 137 | −4.05 ± 0.56 | −4.07 |
| 9 | 129 | 256 | 90 | −4.62 ± 0.56 | −4.64 |
| 10 | 257 | 512 | 92 | −4.95 ± 0.62 | −5.14 |

![F: V after correction](figures/F/V-after-correction.png)

![F: answer share after correction](figures/F/answer-share-after-correction.png)

![F: P after correction](figures/F/P-after-correction.png)

![F: M after correction](figures/F/M-after-correction.png)

![F: spread V](figures/F/spread-V.png)

![F: spread P](figures/F/spread-P.png)

![F: spread M](figures/F/spread-M.png)
