# Passport of `gpt-5.4-nano-2026-03-17`

## How this passport was made

| Condition | Value |
|---|---|
| Model | `gpt-5.4-nano-2026-03-17`, provider openai |
| Points purchased | from 2026-11-03 to 2026-12-06 |
| Passport built | 2026-12-06 by IEC 0.2.6 |
| Points | 5,745: 5,633 answered, 112 with a failed call |
| Tokens | 89,343,041 of the prompts, 44,064,395 of the answers |
| Cost | the tariff is not recorded |
| Trials | 77,492,890 of synchronization, 6,416,234 of replacements, 27,779,001 of background |
| Generation | temperature 0, top-p 1, seed 20260907, at most 128,000 tokens of an answer |
| Context window | 272,000 tokens |
| Tokenizer | gpt-5-nano |
| Protocol | 0.2 |
| Vocabulary | `v1_intersection`, sha256:5a91097540bec658… |
| Measurement | `pilot_gpt5_4_nano_v51` |
| License | the passport and the data: CC BY 4.0, except the answers of the model: they may be used for checks and research, not to develop models that compete with OpenAI; the code: MIT |

The method is described in `docs/05-passport-model.md` of the repository.

## The main capacities

The instruction capacity is how many rules the model holds: at this number of rules the quality falls to one half. The fatigue capacity is how many words of the answer it holds: at this word the quality falls to one half.

|  | Instruction capacity, rules | Fatigue capacity, words |
|---|---|---|
| Synchronization: a word stands on its place | not determined | 14,841 ± 1,853 |
| Replacements: a rule word is replaced correctly | 8.1 ± 0.6 | 3,713 ± 925 |
| Background: no false replacements | 2,843 ± 3,122 \* | not determined |

\* The number continues its law beyond the measured loads. An error larger than the number means that the capacity is known only roughly; its 95% interval stands in the section of the quantity.

## The standard stress test

The point of 50%: the task at which the combined error of the last word reaches one half for the median request.

| Quantity | Value |
|---|---|
| Text length, words | 2543 ± 109 |
| Number of rules | 50.9 ± 2.2 |
| Combined error of the last word, % | 50 |
| Combined error over the text for the median request, % | 29.7 ± 0.5 |

The errors at the point and the influence of the loads, by the kinds of errors. The errors of the background stand over the 100 errors; the influence is per 100 errors of the kind at the last word.

|  | Synchronization | Replacements | Background |
|---|---|---|---|
| Share of 100 errors at the point | 12.7 ± 3.7 | 87.3 ± 3.7 | 0.2 ± 0.1 |
| Errors over the text, % | 2.9 ± 0.8 | 27.8 ± 0.8 | 0.2 ± 0.0 |
| Influence of length | 84.1 ± 3.8 | 90.3 ± 7.2 | not defined |
| Influence of density | 20.0 ± 3.9 | −59.7 ± 13.3 | not defined |
| Influence of the number of rules | −4.1 ± 3.7 | 69.5 ± 8.4 | not defined |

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
| Requests | 5,623 |
| Trials | 77,492,890 |
| Failures | 43,303,192 |
| Parameters | 173 |
| Removed bins | V1·S1, V1·S2, V2·S2, V2·S3, V3·S4 |

### The laws of the length grid

**The law of the length slices.** A slanted hyperbola, chosen by the smallest QAIC among 3 forms; $\chi^2 = 73.7$ over 98 cells.

$$\eta_v(\ell) = \mu + \frac{\kappa}{2}\left[(\ell - x_*) + \sqrt{(\ell - x_*)^2 + \omega^2}\,\right]$$

- $\eta_v(\ell)$ — the logit of a success of a word on its place in the slice of a text length;
- $\ell = \log_2 s$ — the binary logarithm of the word number $s$ in the answer;
- $\mu$ — the own level of the slice, the plateau of its curve at $s \to 0$, in the table of the slices.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $\kappa$ | the slope of the falling asymptote | −0.90 ± 0.09 |
| $x_*$ | the abscissa of the corner | 8.33 ± 0.38 |
| $\omega$ | the width of the corner | 0.73 ± 0.66 |

**The law of the plateau.** A line, chosen by the smallest QAIC among 3 forms; $\chi^2 = 9.1$ over 11 slices.

$$\mu(u) = a + b\,u$$

- $\mu(u)$ — the plateau of the length slices;
- $u = \log_2(v/20)$ — the binary logarithm of the text length $v$ counted from 20 words.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $a$ | the value of the law at the zero of the abscissa | 8.62 ± 1.17 |
| $b$ | the slope | −0.77 ± 0.12 |

### The laws of the grid of the number of rules and the density

**The law of the slices of the number of rules.** A binary exponential, chosen by the smallest QAIC among 2 forms; $\chi^2 = 70.3$ over 74 cells.

$$\eta_m(x) = \mu - A\cdot 2^{\gamma x}$$

- $\eta_m(x)$ — the logit of the contribution of the number of rules and the density, relative to the reference cell;
- $x = \log_2(p/2^{-10})$ — the binary logarithm of the density $p = m/D$ counted from $2^{-10}$;
- $\mu$ — the own plateau of the slice of the number of rules, the level at the vanishing density, in the table of the slices.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $A$ | the amplitude of the change | 0.0064 ± 0.01 |
| $\gamma$ | the exponent of the change per unit of the abscissa | 0.92 ± 0.23 |

**The law of the number of rules.** A binary exponential, chosen by the smallest QAIC among 3 forms; $\chi^2 = 0.1$ over 8 slices.

$$M(x) = \mu - A\cdot 2^{\gamma x}$$

- $M(x)$ — the plateau of the slices of the number of rules;
- $x = \log_2 m$ — the binary logarithm of the number of rules $m$.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $\mu$ | the level | 3.67 ± 1.05 |
| $A$ | the amplitude of the change | −0.0047 ± 0.02 |
| $\gamma$ | the exponent of the change per unit of the abscissa | 1.13 ± 0.58 |

### The level

$$\alpha = \delta_{VS} + \delta_M$$

- $\alpha$ — the level of the quantity, the logit at the zero point of the loads;
- $\delta_{VS}$ — the shift of the length grid: the law of the plateaus at the zero of its axis;
- $\delta_M$ — the shift of the grid of the number of rules and the density: the law of the plateaus of the slices at one rule.

| Term | Value ± half-width |
|---|---|
| $\alpha$ | 12.29 ± 1.26 |
| $\delta_{VS}$ | 8.62 ± 1.17 |
| $\delta_M$ | 3.67 ± 1.05 |

### The capacities

| Capacity | q | By the law | By the bins |
|---|---|---|---|
| instruction capacity, rules | 0.5 | none: the law gives no root | at least 256, reserve left 12.21 |
| fatigue capacity, words | 0.5 | 14,841 (13,099–16,815) | - |

The instruction capacity is the number of rules at which the law of the number of rules, the law of the plateaus of the slices of the grid of the number of rules and the density, brings the logit to zero, and next to it the walk along those plateaus; by the law it is none when that law does not fall over its slices within its 95% interval, and more than 10¹² when its root lies past 2⁴⁰ rules. The fatigue capacity is the word at which the full law of the length grid at one rule and the vanishing density reaches zero, on a text of the same length: by the curve of the law, as for $H$.

### The bins after the correction

#### The cells of the length grid

| Cell | Text from | Text to | Word from | Word to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|---|---|
| V1·S1 | 1 | 20 | 1 | 10 | 10 | excluded | — |
| V1·S2 | 1 | 20 | 11 | 20 | 10 | excluded | — |
| V2·S1 | 21 | 40 | 1 | 10 | 33 | −3.21 ± 1.61 | −0.78 |
| V2·S2 | 21 | 40 | 11 | 20 | 33 | excluded | — |
| V2·S3 | 21 | 40 | 21 | 40 | 33 | excluded | — |
| V3·S1 | 41 | 80 | 1 | 10 | 147 | −3.15 ± 0.93 | −1.51 |
| V3·S2 | 41 | 80 | 11 | 20 | 147 | 0.29 ± 1.91 | −1.52 |
| V3·S3 | 41 | 80 | 21 | 40 | 147 | −1.14 ± 1.69 | −1.53 |
| V3·S4 | 41 | 80 | 41 | 80 | 147 | excluded | — |
| V4·S1 | 81 | 160 | 1 | 10 | 234 | −1.68 ± 1.19 | −2.19 |
| V4·S2 | 81 | 160 | 11 | 20 | 234 | −0.45 ± 1.96 | −2.20 |
| V4·S3 | 81 | 160 | 21 | 40 | 234 | 0.29 ± 1.95 | −2.21 |
| V4·S4 | 81 | 160 | 41 | 80 | 234 | 0.94 ± 1.96 | −2.22 |
| V4·S5 | 81 | 160 | 81 | 160 | 234 | −0.21 ± 0.98 | −2.31 |
| V5·S1 | 161 | 320 | 1 | 10 | 302 | −4.32 ± 1.04 | −2.94 |
| V5·S2 | 161 | 320 | 11 | 20 | 302 | −1.80 ± 1.58 | −2.95 |
| V5·S3 | 161 | 320 | 21 | 40 | 302 | −1.42 ± 1.03 | −2.96 |
| V5·S4 | 161 | 320 | 41 | 80 | 302 | −1.73 ± 1.66 | −2.97 |
| V5·S5 | 161 | 320 | 81 | 160 | 302 | −4.27 ± 1.89 | −3.00 |
| V5·S6 | 161 | 320 | 161 | 320 | 302 | −2.98 ± 0.89 | −3.17 |
| V6·S1 | 321 | 640 | 1 | 10 | 481 | −5.49 ± 0.91 | −3.66 |
| V6·S2 | 321 | 640 | 11 | 20 | 481 | −4.58 ± 0.91 | −3.67 |
| V6·S3 | 321 | 640 | 21 | 40 | 481 | −4.05 ± 0.88 | −3.68 |
| V6·S4 | 321 | 640 | 41 | 80 | 481 | −3.76 ± 1.01 | −3.69 |
| V6·S5 | 321 | 640 | 81 | 160 | 481 | −3.80 ± 1.08 | −3.72 |
| V6·S6 | 321 | 640 | 161 | 320 | 481 | −4.14 ± 0.90 | −3.83 |
| V6·S7 | 321 | 640 | 321 | 640 | 481 | −5.85 ± 0.80 | −4.35 |
| V7·S1 | 641 | 1,280 | 1 | 10 | 463 | −5.43 ± 1.00 | −4.40 |
| V7·S2 | 641 | 1,280 | 11 | 20 | 463 | −3.52 ± 1.14 | −4.41 |
| V7·S3 | 641 | 1,280 | 21 | 40 | 463 | −5.28 ± 0.85 | −4.42 |
| V7·S4 | 641 | 1,280 | 41 | 80 | 463 | −5.00 ± 0.95 | −4.43 |
| V7·S5 | 641 | 1,280 | 81 | 160 | 463 | −5.32 ± 0.86 | −4.46 |
| V7·S6 | 641 | 1,280 | 161 | 320 | 463 | −5.45 ± 0.84 | −4.57 |
| V7·S7 | 641 | 1,280 | 321 | 640 | 463 | −5.87 ± 1.30 | −5.04 |
| V7·S8 | 641 | 1,280 | 641 | 1,280 | 463 | −6.61 ± 1.13 | −5.89 |
| V8·S1 | 1,281 | 2,560 | 1 | 10 | 530 | −6.12 ± 1.21 | −5.18 |
| V8·S2 | 1,281 | 2,560 | 11 | 20 | 530 | −6.24 ± 1.24 | −5.19 |
| V8·S3 | 1,281 | 2,560 | 21 | 40 | 530 | −5.59 ± 1.23 | −5.20 |
| V8·S4 | 1,281 | 2,560 | 41 | 80 | 530 | −5.70 ± 1.20 | −5.21 |
| V8·S5 | 1,281 | 2,560 | 81 | 160 | 530 | −5.80 ± 1.20 | −5.24 |
| V8·S6 | 1,281 | 2,560 | 161 | 320 | 530 | −6.02 ± 1.20 | −5.35 |
| V8·S7 | 1,281 | 2,560 | 321 | 640 | 530 | −6.15 ± 1.20 | −5.82 |
| V8·S8 | 1,281 | 2,560 | 641 | 1,280 | 530 | −7.16 ± 1.18 | −6.63 |
| V8·S9 | 1,281 | 2,560 | 1,281 | 2,560 | 530 | −8.24 ± 1.18 | −7.55 |
| V9·S1 | 2,561 | 5,120 | 1 | 10 | 690 | −7.07 ± 1.29 | −5.96 |
| V9·S2 | 2,561 | 5,120 | 11 | 20 | 690 | −6.63 ± 1.32 | −5.97 |
| V9·S3 | 2,561 | 5,120 | 21 | 40 | 690 | −6.16 ± 1.39 | −5.97 |
| V9·S4 | 2,561 | 5,120 | 41 | 80 | 690 | −6.07 ± 1.26 | −5.99 |
| V9·S5 | 2,561 | 5,120 | 81 | 160 | 690 | −6.07 ± 1.25 | −6.02 |
| V9·S6 | 2,561 | 5,120 | 161 | 320 | 690 | −6.23 ± 1.28 | −6.12 |
| V9·S7 | 2,561 | 5,120 | 321 | 640 | 690 | −6.63 ± 1.27 | −6.60 |
| V9·S8 | 2,561 | 5,120 | 641 | 1,280 | 690 | −7.13 ± 1.26 | −7.41 |
| V9·S9 | 2,561 | 5,120 | 1,281 | 2,560 | 690 | −7.84 ± 1.23 | −8.28 |
| V9·S10 | 2,561 | 5,120 | 2,561 | 5,120 | 690 | −9.06 ± 1.24 | −9.22 |
| V10·S1 | 5,121 | 10,240 | 1 | 10 | 855 | −7.30 ± 1.34 | −6.72 |
| V10·S2 | 5,121 | 10,240 | 11 | 20 | 855 | −6.54 ± 1.39 | −6.73 |
| V10·S3 | 5,121 | 10,240 | 21 | 40 | 855 | −6.73 ± 1.32 | −6.74 |
| V10·S4 | 5,121 | 10,240 | 41 | 80 | 855 | −6.19 ± 1.38 | −6.75 |
| V10·S5 | 5,121 | 10,240 | 81 | 160 | 855 | −6.36 ± 1.32 | −6.78 |
| V10·S6 | 5,121 | 10,240 | 161 | 320 | 855 | −6.94 ± 1.33 | −6.89 |
| V10·S7 | 5,121 | 10,240 | 321 | 640 | 855 | −7.68 ± 1.35 | −7.36 |
| V10·S8 | 5,121 | 10,240 | 641 | 1,280 | 855 | −8.28 ± 1.30 | −8.17 |
| V10·S9 | 5,121 | 10,240 | 1,281 | 2,560 | 855 | −8.85 ± 1.26 | −9.04 |
| V10·S10 | 5,121 | 10,240 | 2,561 | 5,120 | 855 | −9.63 ± 1.24 | −9.93 |
| V10·S11 | 5,121 | 10,240 | 5,121 | 10,240 | 855 | −10.07 ± 1.24 | −10.89 |
| V11·S1 | 10,241 | 20,480 | 1 | 10 | 756 | −7.92 ± 1.37 | −7.45 |
| V11·S2 | 10,241 | 20,480 | 11 | 20 | 756 | −7.46 ± 1.43 | −7.46 |
| V11·S3 | 10,241 | 20,480 | 21 | 40 | 756 | −6.16 ± 1.39 | −7.47 |
| V11·S4 | 10,241 | 20,480 | 41 | 80 | 756 | −6.33 ± 1.33 | −7.48 |
| V11·S5 | 10,241 | 20,480 | 81 | 160 | 756 | −6.85 ± 1.31 | −7.51 |
| V11·S6 | 10,241 | 20,480 | 161 | 320 | 756 | −7.67 ± 1.30 | −7.62 |
| V11·S7 | 10,241 | 20,480 | 321 | 640 | 756 | −8.28 ± 1.30 | −8.09 |
| V11·S8 | 10,241 | 20,480 | 641 | 1,280 | 756 | −9.05 ± 1.29 | −8.90 |
| V11·S9 | 10,241 | 20,480 | 1,281 | 2,560 | 756 | −9.64 ± 1.27 | −9.77 |
| V11·S10 | 10,241 | 20,480 | 2,561 | 5,120 | 756 | −10.55 ± 1.27 | −10.66 |
| V11·S11 | 10,241 | 20,480 | 5,121 | 10,240 | 756 | −11.13 ± 1.26 | −11.55 |
| V11·S12 | 10,241 | 20,480 | 10,241 | 20,480 | 756 | −11.43 ± 1.27 | −12.53 |
| V12·S1 | 20,481 | 40,960 | 1 | 10 | 713 | −8.48 ± 1.37 | −8.17 |
| V12·S2 | 20,481 | 40,960 | 11 | 20 | 713 | −7.95 ± 1.46 | −8.18 |
| V12·S3 | 20,481 | 40,960 | 21 | 40 | 713 | −7.52 ± 1.50 | −8.19 |
| V12·S4 | 20,481 | 40,960 | 41 | 80 | 713 | −7.61 ± 1.45 | −8.20 |
| V12·S5 | 20,481 | 40,960 | 81 | 160 | 713 | −7.65 ± 1.43 | −8.23 |
| V12·S6 | 20,481 | 40,960 | 161 | 320 | 713 | −8.05 ± 1.37 | −8.34 |
| V12·S7 | 20,481 | 40,960 | 321 | 640 | 713 | −8.65 ± 1.34 | −8.81 |
| V12·S8 | 20,481 | 40,960 | 641 | 1,280 | 713 | −9.33 ± 1.32 | −9.62 |
| V12·S9 | 20,481 | 40,960 | 1,281 | 2,560 | 713 | −9.99 ± 1.30 | −10.49 |
| V12·S10 | 20,481 | 40,960 | 2,561 | 5,120 | 713 | −11.13 ± 1.28 | −11.38 |
| V12·S11 | 20,481 | 40,960 | 5,121 | 10,240 | 713 | −12.19 ± 1.27 | −12.27 |
| V12·S12 | 20,481 | 40,960 | 10,241 | 20,480 | 713 | −12.71 ± 1.28 | −13.17 |
| V12·S13 | 20,481 | 40,960 | 20,481 | 40,960 | 713 | −13.28 ± 1.28 | −14.16 |
| V13·S1 | 40,961 | 81,920 | 1 | 10 | 419 | −8.93 ± 1.40 | −8.92 |
| V13·S2 | 40,961 | 81,920 | 11 | 20 | 419 | −8.82 ± 1.45 | −8.93 |
| V13·S3 | 40,961 | 81,920 | 21 | 40 | 419 | −8.65 ± 1.48 | −8.94 |
| V13·S4 | 40,961 | 81,920 | 41 | 80 | 419 | −8.63 ± 1.48 | −8.95 |
| V13·S5 | 40,961 | 81,920 | 81 | 160 | 419 | −8.78 ± 1.45 | −8.98 |
| V13·S6 | 40,961 | 81,920 | 161 | 320 | 419 | −8.93 ± 1.46 | −9.09 |
| V13·S7 | 40,961 | 81,920 | 321 | 640 | 419 | −9.27 ± 1.42 | −9.56 |
| V13·S8 | 40,961 | 81,920 | 641 | 1,280 | 419 | −9.77 ± 1.37 | −10.37 |
| V13·S9 | 40,961 | 81,920 | 1,281 | 2,560 | 419 | −10.45 ± 1.33 | −11.24 |
| V13·S10 | 40,961 | 81,920 | 2,561 | 5,120 | 419 | −11.61 ± 1.32 | −12.13 |
| V13·S11 | 40,961 | 81,920 | 5,121 | 10,240 | 419 | −13.07 ± 1.32 | −13.02 |
| V13·S12 | 40,961 | 81,920 | 10,241 | 20,480 | 419 | −14.52 ± 1.35 | −13.92 |
| V13·S13 | 40,961 | 81,920 | 20,481 | 40,960 | 419 | −15.30 ± 1.38 | −14.82 |
| V13·S14 | 40,961 | 81,920 | 40,961 | 81,920 | 419 | −16.67 ± 1.59 | −15.83 |

#### The plateaus of the length slices

| Slice | Text, words from | Text, words to | Cells | Level ± half-width | Law | Note |
|---|---|---|---|---|---|---|
| 1 | 21 | 40 | 1 | — | — | not determined: fewer than two cells |
| 2 | 41 | 80 | 3 | −1.88 ± 0.76 | −1.49 |  |
| 3 | 81 | 160 | 5 | −0.37 ± 0.68 | −2.19 |  |
| 4 | 161 | 320 | 6 | −2.73 ± 0.68 | −2.94 |  |
| 5 | 321 | 640 | 7 | −4.52 ± 0.69 | −3.66 |  |
| 6 | 641 | 1,280 | 8 | −5.09 ± 0.79 | −4.39 |  |
| 7 | 1,281 | 2,560 | 9 | −5.80 ± 1.10 | −5.17 |  |
| 8 | 2,561 | 5,120 | 10 | −6.06 ± 1.19 | −5.95 |  |
| 9 | 5,121 | 10,240 | 11 | −6.57 ± 1.23 | −6.71 |  |
| 10 | 10,241 | 20,480 | 12 | −7.11 ± 1.25 | −7.44 |  |
| 11 | 20,481 | 40,960 | 13 | −7.81 ± 1.30 | −8.17 |  |
| 12 | 40,961 | 81,920 | 14 | −8.80 ± 1.34 | −8.92 |  |

#### The cells of the grid of the number of rules and the density

| Cell | Rules from | Rules to | Density from | Density to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|---|---|
| M1·P1 | 1 | 1 | 0.000488 | 0.000977 | 86 | −0.10 ± 0.64 | −0.00 |
| M1·P2 | 1 | 1 | 0.000977 | 0.00195 | 271 | −0.22 ± 0.62 | −0.01 |
| M1·P3 | 1 | 1 | 0.00195 | 0.00391 | 68 | −0.34 ± 0.59 | −0.02 |
| M1·P4 | 1 | 1 | 0.00391 | 0.00781 | 192 | 1.00 ± 0.58 | −0.03 |
| M1·P5 | 1 | 1 | 0.00781 | 0.0156 | 32 | −0.13 ± 1.79 | −0.05 |
| M1·P6 | 1 | 1 | 0.0156 | 0.0312 | 24 | 8.34 ± 0.74 | −0.09 |
| M1·P7 | 1 | 1 | 0.0312 | 0.0625 | 42 | 7.56 ± 1.80 | −0.18 |
| M1·P8 | 1 | 1 | 0.0625 | 0.125 | 38 | 1.80 ± 2.11 | −0.34 |
| M1·P9 | 1 | 1 | 0.125 | 0.25 | 21 | −2.11 ± 1.92 | −0.70 |
| M1·P10 | 1 | 1 | 0.25 | 0.5 | 66 | −3.67 ± 1.05, reference | −1.27 |
| M2·P2 | 2 | 2 | 0.000977 | 0.00195 | 41 | 0.80 ± 0.61 | −0.00 |
| M2·P3 | 2 | 2 | 0.00195 | 0.00391 | 37 | −0.97 ± 0.95 | −0.01 |
| M2·P4 | 2 | 2 | 0.00391 | 0.00781 | 55 | −0.13 ± 0.70 | −0.02 |
| M2·P5 | 2 | 2 | 0.00781 | 0.0156 | 55 | 0.08 ± 1.07 | −0.05 |
| M2·P6 | 2 | 2 | 0.0156 | 0.0312 | 71 | 0.85 ± 0.63 | −0.09 |
| M2·P7 | 2 | 2 | 0.0312 | 0.0625 | 72 | 3.74 ± 2.08 | −0.17 |
| M2·P8 | 2 | 2 | 0.0625 | 0.125 | 50 | 1.39 ± 2.22 | −0.33 |
| M2·P9 | 2 | 2 | 0.125 | 0.25 | 65 | −0.67 ± 1.53 | −0.70 |
| M2·P10 | 2 | 2 | 0.25 | 0.5 | 75 | −2.02 ± 0.92 | −1.27 |
| M2·P11 | 2 | 2 | 0.5 | 1 | 90 | −5.43 ± 1.53 | −2.54 |
| M3·P2 | 3 | 4 | 0.000977 | 0.00195 | 35 | 0.08 ± 0.92 | 0.01 |
| M3·P3 | 3 | 4 | 0.00195 | 0.00391 | 30 | 0.16 ± 0.75 | 0.00 |
| M3·P4 | 3 | 4 | 0.00391 | 0.00781 | 30 | −0.48 ± 0.89 | −0.01 |
| M3·P5 | 3 | 4 | 0.00781 | 0.0156 | 38 | −0.22 ± 1.35 | −0.04 |
| M3·P6 | 3 | 4 | 0.0156 | 0.0312 | 50 | 0.42 ± 1.20 | −0.07 |
| M3·P7 | 3 | 4 | 0.0312 | 0.0625 | 64 | 0.90 ± 1.21 | −0.16 |
| M3·P8 | 3 | 4 | 0.0625 | 0.125 | 70 | −0.93 ± 1.13 | −0.32 |
| M3·P9 | 3 | 4 | 0.125 | 0.25 | 93 | −0.25 ± 0.96 | −0.69 |
| M3·P10 | 3 | 4 | 0.25 | 0.5 | 72 | −1.93 ± 1.05 | −1.26 |
| M3·P11 | 3 | 4 | 0.5 | 1 | 43 | −3.24 ± 1.66 | −2.53 |
| M3·P12 | 3 | 4 | 1 | 1 | 70 | −4.20 ± 1.06 | −3.61 |
| M4·P3 | 5 | 8 | 0.00195 | 0.00391 | 67 | 0.13 ± 0.53 | 0.02 |
| M4·P4 | 5 | 8 | 0.00391 | 0.00781 | 89 | −0.61 ± 0.50 | 0.01 |
| M4·P5 | 5 | 8 | 0.00781 | 0.0156 | 32 | 0.03 ± 0.74 | −0.01 |
| M4·P6 | 5 | 8 | 0.0156 | 0.0312 | 45 | −0.88 ± 0.77 | −0.05 |
| M4·P7 | 5 | 8 | 0.0312 | 0.0625 | 57 | 1.47 ± 1.03 | −0.14 |
| M4·P8 | 5 | 8 | 0.0625 | 0.125 | 79 | −0.88 ± 0.83 | −0.30 |
| M4·P9 | 5 | 8 | 0.125 | 0.25 | 137 | −0.06 ± 0.65 | −0.66 |
| M4·P10 | 5 | 8 | 0.25 | 0.5 | 88 | −1.27 ± 0.89 | −1.24 |
| M4·P11 | 5 | 8 | 0.5 | 1 | 61 | −2.93 ± 1.23 | −2.51 |
| M4·P12 | 5 | 8 | 1 | 1 | 121 | −3.78 ± 0.76 | −3.59 |
| M5·P4 | 9 | 16 | 0.00391 | 0.00781 | 21 | 0.19 ± 0.87 | 0.06 |
| M5·P5 | 9 | 16 | 0.00781 | 0.0156 | 55 | −0.45 ± 0.67 | 0.04 |
| M5·P6 | 9 | 16 | 0.0156 | 0.0312 | 26 | 0.19 ± 1.67 | −0.00 |
| M5·P7 | 9 | 16 | 0.0312 | 0.0625 | 21 | −0.50 ± 1.49 | −0.09 |
| M5·P8 | 9 | 16 | 0.0625 | 0.125 | 58 | −0.43 ± 0.90 | −0.25 |
| M5·P9 | 9 | 16 | 0.125 | 0.25 | 90 | −0.53 ± 0.60 | −0.61 |
| M5·P10 | 9 | 16 | 0.25 | 0.5 | 97 | −0.13 ± 0.96 | −1.19 |
| M5·P11 | 9 | 16 | 0.5 | 1 | 148 | −2.27 ± 0.61 | −2.46 |
| M5·P12 | 9 | 16 | 1 | 1 | 77 | −3.55 ± 0.75 | −3.54 |
| M6·P5 | 17 | 32 | 0.00781 | 0.0156 | 114 | −0.06 ± 0.52 | 0.14 |
| M6·P6 | 17 | 32 | 0.0156 | 0.0312 | 21 | −0.13 ± 1.03 | 0.10 |
| M6·P7 | 17 | 32 | 0.0312 | 0.0625 | 31 | −0.93 ± 0.86 | 0.01 |
| M6·P8 | 17 | 32 | 0.0625 | 0.125 | 56 | 0.16 ± 0.92 | −0.15 |
| M6·P9 | 17 | 32 | 0.125 | 0.25 | 101 | −0.06 ± 0.75 | −0.51 |
| M6·P10 | 17 | 32 | 0.25 | 0.5 | 101 | −1.27 ± 0.78 | −1.08 |
| M6·P11 | 17 | 32 | 0.5 | 1 | 141 | −2.58 ± 0.48 | −2.36 |
| M6·P12 | 17 | 32 | 1 | 1 | 141 | −3.15 ± 0.63 | −3.44 |
| M7·P6 | 33 | 64 | 0.0156 | 0.0312 | 19 | 0.53 ± 1.26 | 0.33 |
| M7·P7 | 33 | 64 | 0.0312 | 0.0625 | 21 | −0.13 ± 1.06 | 0.24 |
| M7·P8 | 33 | 64 | 0.0625 | 0.125 | 37 | −0.75 ± 0.84 | 0.08 |
| M7·P9 | 33 | 64 | 0.125 | 0.25 | 47 | −0.66 ± 1.09 | −0.28 |
| M7·P10 | 33 | 64 | 0.25 | 0.5 | 100 | −0.64 ± 0.85 | −0.85 |
| M7·P11 | 33 | 64 | 0.5 | 1 | 143 | −0.87 ± 0.62 | −2.13 |
| M7·P12 | 33 | 64 | 1 | 1 | 87 | −3.22 ± 0.68 | −3.21 |
| M8·P7 | 65 | 128 | 0.0312 | 0.0625 | 98 | −0.06 ± 1.22 | 0.68 |
| M8·P8 | 65 | 128 | 0.0625 | 0.125 | 68 | −0.30 ± 0.89 | 0.53 |
| M8·P9 | 65 | 128 | 0.125 | 0.25 | 50 | 0.24 ± 0.67 | 0.16 |
| M8·P10 | 65 | 128 | 0.25 | 0.5 | 63 | −0.52 ± 0.85 | −0.41 |
| M8·P11 | 65 | 128 | 0.5 | 1 | 150 | −0.15 ± 0.97 | −1.69 |
| M8·P12 | 65 | 128 | 1 | 1 | 129 | −2.59 ± 0.61 | −2.77 |
| M9·P9 | 129 | 256 | 0.125 | 0.25 | 87 | 0.40 ± 0.52 | 1.26 |
| M9·P10 | 129 | 256 | 0.25 | 0.5 | 59 | 0.08 ± 0.75 | 0.69 |
| M9·P11 | 129 | 256 | 0.5 | 1 | 173 | 0.01 ± 0.63 | −0.59 |
| M9·P12 | 129 | 256 | 1 | 1 | 181 | −0.81 ± 0.83 | −1.67 |

#### The plateaus of the slices of the number of rules

| Slice | Rules from | Rules to | Cells | Level ± half-width | Law | Note |
|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 9 | 1.86 ± 0.44 | 0.00 |  |
| 2 | 2 | 2 | 10 | 0.13 ± 0.28 | 0.01 |  |
| 3 | 3 | 4 | 11 | −0.08 ± 0.27 | 0.02 |  |
| 4 | 5 | 8 | 10 | −0.00 ± 0.26 | 0.04 |  |
| 5 | 9 | 16 | 9 | 0.15 ± 0.35 | 0.09 |  |
| 6 | 17 | 32 | 8 | 0.10 ± 0.35 | 0.19 |  |
| 7 | 33 | 64 | 7 | 0.44 ± 0.45 | 0.42 |  |
| 8 | 65 | 128 | 6 | 0.89 ± 0.50 | 0.86 |  |
| 9 | 129 | 256 | 4 | 1.95 ± 0.51 | 1.96 |  |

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
| Variance of the request shift, mean over the requests | 3.27 ± 0.37 |
| Requests | 5,617 |
| Trials | 6,416,234 |
| Failures | 4,450,100 |
| Parameters | 129 |
| Removed bins | V1·S1, V1·S2 |

### The variance of the request shift

The variance of the shift depends on the load:

$$\ln\sigma_j = z_j\cdot\gamma$$

- $\sigma_j$ — the standard deviation of the shift of the request $j$;
- $z_j$ — the row of the groups of the load of the request: its text length, density and number of rules;
- $\gamma$ — the parameters of the groups.

It has 28 parameters more than one variance, and $2\,\Delta\ln L$ = 681.7. The variance of the table above is the mean over the requests. A group is taken with the other two axes averaged over the requests.

| Axis | Group | From | To | Share of the requests | $\sigma^2$ |
|---|---|---|---|---|---|
| text length, words | 1 | 21 | 160 | 0.07 | 3.24 ± 1.19 |
| text length, words | 2 | 161 | 320 | 0.05 | 1.82 ± 0.61 |
| text length, words | 3 | 321 | 640 | 0.09 | 1.86 ± 0.40 |
| text length, words | 4 | 641 | 1,280 | 0.08 | 1.86 ± 0.42 |
| text length, words | 5 | 1,281 | 2,560 | 0.09 | 1.84 ± 0.39 |
| text length, words | 6 | 2,561 | 5,120 | 0.12 | 2.21 ± 0.38 |
| text length, words | 7 | 5,121 | 10,240 | 0.15 | 2.20 ± 0.47 |
| text length, words | 8 | 10,241 | 20,480 | 0.13 | 2.44 ± 0.53 |
| text length, words | 9 | 20,481 | 40,960 | 0.13 | 3.43 ± 0.92 |
| text length, words | 10 | 40,961 | 81,920 | 0.07 | 2.76 ± 0.77 |
| density | 1 | 0.000488 | 0.000977 | 0.01 | 0.80 ± 0.45 |
| density | 2 | 0.000977 | 0.00195 | 0.06 | 0.71 ± 0.35 |
| density | 3 | 0.00195 | 0.00391 | 0.04 | 0.71 ± 0.30 |
| density | 4 | 0.00391 | 0.00781 | 0.07 | 1.00 ± 0.29 |
| density | 5 | 0.00781 | 0.0156 | 0.06 | 1.33 ± 0.42 |
| density | 6 | 0.0156 | 0.0312 | 0.05 | 2.25 ± 0.70 |
| density | 7 | 0.0312 | 0.0625 | 0.07 | 2.11 ± 0.53 |
| density | 8 | 0.0625 | 0.125 | 0.08 | 2.31 ± 0.61 |
| density | 9 | 0.125 | 0.25 | 0.12 | 2.11 ± 0.47 |
| density | 10 | 0.25 | 0.5 | 0.13 | 2.82 ± 0.55 |
| density | 11 | 0.5 | 1 | 0.17 | 4.43 ± 0.78 |
| density | 12 | 1 | 1 | 0.14 | 5.22 ± 0.94 |
| number of rules | 1 | 1 | 1 | 0.15 | 7.34 ± 2.14 |
| number of rules | 2 | 2 | 2 | 0.11 | 4.73 ± 0.88 |
| number of rules | 3 | 3 | 4 | 0.11 | 4.02 ± 0.90 |
| number of rules | 4 | 5 | 8 | 0.14 | 3.44 ± 0.69 |
| number of rules | 5 | 9 | 16 | 0.11 | 2.26 ± 0.49 |
| number of rules | 6 | 17 | 32 | 0.13 | 1.84 ± 0.39 |
| number of rules | 7 | 33 | 64 | 0.08 | 0.73 ± 0.19 |
| number of rules | 8 | 65 | 128 | 0.10 | 0.67 ± 0.17 |
| number of rules | 9 | 129 | 256 | 0.09 | 0.71 ± 0.17 |

The approximations through the groups, by the residuals in $\ln\sigma^2$, serve the eye.

| Axis | Approximation | Parameters | $\chi^2$ |
|---|---|---|---|
| text length, words | $a + b\,\log_2 v$ | $a$ = 1.24, $b$ = 0.08 | 19.3 over 10 groups |
| density | $a + b\,\log_2 p$ | $a$ = 3.73, $b$ = 0.31 | 45.9 over 12 groups |
| number of rules | $c + \frac{A}{1 + m/m_0}$ | $c$ = 0.46, $A$ = 6.92, $m_0$ = 4.47 | 15.8 over 9 groups |

### The laws

**The law of the length slices.** A slanted hyperbola, chosen by the smallest QAIC among 3 forms; $\chi^2 = 91.2$ over 102 cells.

$$\eta_v(\ell) = \mu + \frac{\kappa}{2}\left[(\ell - x_*) + \sqrt{(\ell - x_*)^2 + \omega^2}\,\right]$$

- $\eta_v(\ell)$ — the logit of a success of a rule word on its place in the slice of a text length;
- $\ell = \log_2 s$ — the binary logarithm of the word number $s$ in the answer;
- $\mu$ — the own level of the slice, the plateau of its curve at $s \to 0$, in the table of the slices.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $\kappa$ | the slope of the falling asymptote | −1.20 ± 0.12 |
| $x_*$ | the abscissa of the corner | 9.65 ± 0.38 |
| $\omega$ | the width of the corner | 2.63 ± 0.27 |

**The law of the levels of the slices.** A line, chosen by the smallest QAIC among 3 forms; $\chi^2 = 14.2$ over 12 slices.

$$\mu(u) = a + b\,u$$

- $\mu(u)$ — the level of the slices;
- $u = \log_2(v/20)$ — the binary logarithm of the text length $v$ counted from 20 words.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $a$ | the value of the law at the zero of the abscissa | 9.12 ± 0.53 |
| $b$ | the slope | −0.37 ± 0.06 |

**The law of the density.** A slanted hyperbola, chosen by the smallest QAIC among 4 forms; $\chi^2 = 7.2$ over 11 bins.

$$P(x) = \mu + \frac{\kappa}{2}\left[(x - x_*) + \sqrt{(x - x_*)^2 + \omega^2}\,\right]$$

- $P(x)$ — the contribution of the density to the logit of a success;
- $x = \log_2(p/2^{-10})$ — the binary logarithm of the density $p = m/D$ counted from $2^{-10}$.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $\mu$ | the level | −2.93 ± 0.49 |
| $\kappa$ | the slope of the falling asymptote | 0.80 ± 0.12 |
| $x_*$ | the abscissa of the corner | 4.74 ± 0.60 |
| $\omega$ | the width of the corner | 2.07 ± 1.46 |

**The law of the number of rules.** A binary exponential, chosen by the smallest QAIC among 3 forms; $\chi^2 = 3.6$ over 8 bins.

$$M(x) = \mu - A\cdot 2^{\gamma x}$$

- $M(x)$ — the contribution of the number of rules to the logit of a success;
- $x = \log_2 m$ — the binary logarithm of the number of rules $m$.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $\mu$ | the level | 2.47 ± 1.72 |
| $A$ | the amplitude of the change | 2.45 ± 1.53 |
| $\gamma$ | the exponent of the change per unit of the abscissa | 0.19 ± 0.07 |

**The law of the rule number.** A line, chosen by the smallest QAIC among 3 forms; $\chi^2 = 5.2$ over 8 bins.

$$R(x) = a + b\,x$$

- $R(x)$ — the contribution of the rule number to the logit of a success;
- $x = \log_2 r$ — the binary logarithm of the number $r$ of the rule in the list.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $a$ | the value of the law at the zero of the abscissa | −0.04 ± 0.16 |
| $b$ | the slope | −0.35 ± 0.02 |

### The level

$$\alpha = \mu_0 + \mu_P + \lambda_M + \lambda_R$$

- $\alpha$ — the level of the quantity, the logit at the zero point of the loads;
- $\mu_0$ — the law of the levels of the slices at 20 words;
- $\mu_P$ — the law of the density at $p = 2^{-10}$;
- $\lambda_M$ — the law of the number of rules at one rule;
- $\lambda_R$ — the law of the rule number at the first rule of the list.

| Term | Value ± half-width |
|---|---|
| $\alpha$ | 6.17 ± 0.70 |
| $\mu_0$ | 9.12 ± 0.53 |
| $\mu_P$ | −2.93 ± 0.49 |
| $\lambda_M$ | 0.02 ± 0.35 |
| $\lambda_R$ | −0.04 ± 0.16 |

### The capacities

| Capacity | q | By the law | By the bins |
|---|---|---|---|
| instruction capacity, rules | 0.5 | 8.1 (7.5–8.8) | 8.1 |
| fatigue capacity, words | 0.5 | 3,713 (2,895–4,764) | - |

The instruction capacity is the number of rules at which the price of the list of rules, the number of rules and the rule numbers together, spends the level. The fatigue capacity is the word at which the full law of the length grid spends it, on a text of the same length.

### The bins after the correction

#### The cells of the length grid

| Cell | Text from | Text to | Word from | Word to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|---|---|
| V1·S1 | 1 | 20 | 1 | 10 | 10 | excluded | — |
| V1·S2 | 1 | 20 | 11 | 20 | 10 | excluded | — |
| V2·S1 | 21 | 40 | 1 | 10 | 28 | 0.51 ± 2.97 | 1.51 |
| V2·S2 | 21 | 40 | 11 | 20 | 33 | 1.61 ± 2.95 | 1.43 |
| V2·S3 | 21 | 40 | 21 | 40 | 33 | 2.18 ± 2.95 | 1.37 |
| V3·S1 | 41 | 80 | 1 | 10 | 144 | 0.66 ± 1.11 | 0.42 |
| V3·S2 | 41 | 80 | 11 | 20 | 143 | 0.23 ± 0.93 | 0.34 |
| V3·S3 | 41 | 80 | 21 | 40 | 147 | 0.09 ± 0.92 | 0.28 |
| V3·S4 | 41 | 80 | 41 | 80 | 147 | 0.31 ± 0.91 | 0.19 |
| V4·S1 | 81 | 160 | 1 | 10 | 222 | −0.49 ± 0.79 | −0.55 |
| V4·S2 | 81 | 160 | 11 | 20 | 225 | −0.34 ± 0.78 | −0.63 |
| V4·S3 | 81 | 160 | 21 | 40 | 229 | −0.51 ± 0.74 | −0.69 |
| V4·S4 | 81 | 160 | 41 | 80 | 234 | −1.03 ± 0.68 | −0.78 |
| V4·S5 | 81 | 160 | 81 | 160 | 234 | −1.11 ± 0.69 | −0.90 |
| V5·S1 | 161 | 320 | 1 | 10 | 261 | −2.00 ± 0.56 | −1.59 |
| V5·S2 | 161 | 320 | 11 | 20 | 279 | −1.72 ± 0.58 | −1.66 |
| V5·S3 | 161 | 320 | 21 | 40 | 291 | −1.69 ± 0.55 | −1.72 |
| V5·S4 | 161 | 320 | 41 | 80 | 298 | −1.68 ± 0.53 | −1.81 |
| V5·S5 | 161 | 320 | 81 | 160 | 301 | −1.86 ± 0.53 | −1.95 |
| V5·S6 | 161 | 320 | 161 | 320 | 302 | −1.97 ± 0.53 | −2.14 |
| V6·S1 | 321 | 640 | 1 | 10 | 417 | −2.73 ± 0.52 | −2.44 |
| V6·S2 | 321 | 640 | 11 | 20 | 417 | −2.86 ± 0.52 | −2.51 |
| V6·S3 | 321 | 640 | 21 | 40 | 457 | −2.63 ± 0.51 | −2.58 |
| V6·S4 | 321 | 640 | 41 | 80 | 472 | −2.56 ± 0.50 | −2.67 |
| V6·S5 | 321 | 640 | 81 | 160 | 473 | −2.70 ± 0.49 | −2.80 |
| V6·S6 | 321 | 640 | 161 | 320 | 478 | −2.87 ± 0.49 | −3.01 |
| V6·S7 | 321 | 640 | 321 | 640 | 479 | −3.05 ± 0.49 | −3.30 |
| V7·S1 | 641 | 1,280 | 1 | 10 | 357 | −3.26 ± 0.52 | −2.95 |
| V7·S2 | 641 | 1,280 | 11 | 20 | 352 | −3.24 ± 0.52 | −3.02 |
| V7·S3 | 641 | 1,280 | 21 | 40 | 398 | −3.12 ± 0.50 | −3.09 |
| V7·S4 | 641 | 1,280 | 41 | 80 | 423 | −3.15 ± 0.50 | −3.18 |
| V7·S5 | 641 | 1,280 | 81 | 160 | 438 | −3.23 ± 0.49 | −3.31 |
| V7·S6 | 641 | 1,280 | 161 | 320 | 455 | −3.51 ± 0.49 | −3.52 |
| V7·S7 | 641 | 1,280 | 321 | 640 | 459 | −3.76 ± 0.49 | −3.86 |
| V7·S8 | 641 | 1,280 | 641 | 1,280 | 455 | −4.06 ± 0.49 | −4.34 |
| V8·S1 | 1,281 | 2,560 | 1 | 10 | 366 | −3.42 ± 0.53 | −2.99 |
| V8·S2 | 1,281 | 2,560 | 11 | 20 | 380 | −3.21 ± 0.52 | −3.06 |
| V8·S3 | 1,281 | 2,560 | 21 | 40 | 407 | −3.24 ± 0.51 | −3.12 |
| V8·S4 | 1,281 | 2,560 | 41 | 80 | 451 | −3.19 ± 0.51 | −3.21 |
| V8·S5 | 1,281 | 2,560 | 81 | 160 | 476 | −3.36 ± 0.50 | −3.35 |
| V8·S6 | 1,281 | 2,560 | 161 | 320 | 499 | −3.63 ± 0.50 | −3.56 |
| V8·S7 | 1,281 | 2,560 | 321 | 640 | 513 | −3.93 ± 0.49 | −3.90 |
| V8·S8 | 1,281 | 2,560 | 641 | 1,280 | 517 | −4.24 ± 0.49 | −4.44 |
| V8·S9 | 1,281 | 2,560 | 1,281 | 2,560 | 509 | −4.59 ± 0.49 | −5.11 |
| V9·S1 | 2,561 | 5,120 | 1 | 10 | 386 | −3.50 ± 0.55 | −3.34 |
| V9·S2 | 2,561 | 5,120 | 11 | 20 | 390 | −3.48 ± 0.54 | −3.41 |
| V9·S3 | 2,561 | 5,120 | 21 | 40 | 460 | −3.61 ± 0.53 | −3.47 |
| V9·S4 | 2,561 | 5,120 | 41 | 80 | 491 | −3.62 ± 0.53 | −3.56 |
| V9·S5 | 2,561 | 5,120 | 81 | 160 | 551 | −3.75 ± 0.52 | −3.70 |
| V9·S6 | 2,561 | 5,120 | 161 | 320 | 576 | −4.02 ± 0.52 | −3.91 |
| V9·S7 | 2,561 | 5,120 | 321 | 640 | 613 | −4.37 ± 0.51 | −4.25 |
| V9·S8 | 2,561 | 5,120 | 641 | 1,280 | 645 | −4.72 ± 0.51 | −4.79 |
| V9·S9 | 2,561 | 5,120 | 1,281 | 2,560 | 661 | −5.21 ± 0.50 | −5.54 |
| V9·S10 | 2,561 | 5,120 | 2,561 | 5,120 | 647 | −6.10 ± 0.52 | −6.37 |
| V10·S1 | 5,121 | 10,240 | 1 | 10 | 515 | −3.91 ± 0.58 | −3.57 |
| V10·S2 | 5,121 | 10,240 | 11 | 20 | 475 | −3.68 ± 0.59 | −3.65 |
| V10·S3 | 5,121 | 10,240 | 21 | 40 | 580 | −3.69 ± 0.56 | −3.71 |
| V10·S4 | 5,121 | 10,240 | 41 | 80 | 638 | −3.79 ± 0.54 | −3.80 |
| V10·S5 | 5,121 | 10,240 | 81 | 160 | 679 | −4.05 ± 0.53 | −3.93 |
| V10·S6 | 5,121 | 10,240 | 161 | 320 | 731 | −4.43 ± 0.52 | −4.15 |
| V10·S7 | 5,121 | 10,240 | 321 | 640 | 746 | −4.77 ± 0.51 | −4.49 |
| V10·S8 | 5,121 | 10,240 | 641 | 1,280 | 777 | −5.13 ± 0.51 | −5.02 |
| V10·S9 | 5,121 | 10,240 | 1,281 | 2,560 | 783 | −5.54 ± 0.51 | −5.78 |
| V10·S10 | 5,121 | 10,240 | 2,561 | 5,120 | 765 | −6.21 ± 0.51 | −6.69 |
| V10·S11 | 5,121 | 10,240 | 5,121 | 10,240 | 706 | −7.31 ± 0.52 | −7.64 |
| V11·S1 | 10,241 | 20,480 | 1 | 10 | 367 | −3.92 ± 0.56 | −3.64 |
| V11·S2 | 10,241 | 20,480 | 11 | 20 | 366 | −3.71 ± 0.55 | −3.72 |
| V11·S3 | 10,241 | 20,480 | 21 | 40 | 445 | −3.68 ± 0.54 | −3.78 |
| V11·S4 | 10,241 | 20,480 | 41 | 80 | 528 | −3.85 ± 0.52 | −3.87 |
| V11·S5 | 10,241 | 20,480 | 81 | 160 | 598 | −4.07 ± 0.52 | −4.01 |
| V11·S6 | 10,241 | 20,480 | 161 | 320 | 637 | −4.37 ± 0.51 | −4.22 |
| V11·S7 | 10,241 | 20,480 | 321 | 640 | 653 | −4.88 ± 0.51 | −4.56 |
| V11·S8 | 10,241 | 20,480 | 641 | 1,280 | 680 | −5.32 ± 0.51 | −5.10 |
| V11·S9 | 10,241 | 20,480 | 1,281 | 2,560 | 676 | −5.74 ± 0.51 | −5.85 |
| V11·S10 | 10,241 | 20,480 | 2,561 | 5,120 | 646 | −6.53 ± 0.52 | −6.76 |
| V11·S11 | 10,241 | 20,480 | 5,121 | 10,240 | 581 | −7.56 ± 0.54 | −7.80 |
| V11·S12 | 10,241 | 20,480 | 10,241 | 20,480 | 528 | −8.47 ± 0.54 | −8.81 |
| V12·S1 | 20,481 | 40,960 | 1 | 10 | 257 | −3.84 ± 0.59 | −3.96 |
| V12·S2 | 20,481 | 40,960 | 11 | 20 | 253 | −3.65 ± 0.57 | −4.04 |
| V12·S3 | 20,481 | 40,960 | 21 | 40 | 317 | −3.68 ± 0.56 | −4.10 |
| V12·S4 | 20,481 | 40,960 | 41 | 80 | 401 | −3.92 ± 0.55 | −4.19 |
| V12·S5 | 20,481 | 40,960 | 81 | 160 | 441 | −4.11 ± 0.54 | −4.32 |
| V12·S6 | 20,481 | 40,960 | 161 | 320 | 518 | −4.53 ± 0.54 | −4.53 |
| V12·S7 | 20,481 | 40,960 | 321 | 640 | 587 | −5.19 ± 0.53 | −4.87 |
| V12·S8 | 20,481 | 40,960 | 641 | 1,280 | 629 | −5.91 ± 0.53 | −5.41 |
| V12·S9 | 20,481 | 40,960 | 1,281 | 2,560 | 642 | −6.61 ± 0.53 | −6.17 |
| V12·S10 | 20,481 | 40,960 | 2,561 | 5,120 | 590 | −7.38 ± 0.53 | −7.08 |
| V12·S11 | 20,481 | 40,960 | 5,121 | 10,240 | 446 | −8.15 ± 0.55 | −8.09 |
| V12·S12 | 20,481 | 40,960 | 10,241 | 20,480 | 326 | −9.07 ± 0.58 | −9.21 |
| V12·S13 | 20,481 | 40,960 | 20,481 | 40,960 | 284 | −9.92 ± 0.65 | −10.20 |
| V13·S1 | 40,961 | 81,920 | 1 | 10 | 108 | −3.93 ± 0.67 | −4.20 |
| V13·S2 | 40,961 | 81,920 | 11 | 20 | 111 | −3.75 ± 0.66 | −4.28 |
| V13·S3 | 40,961 | 81,920 | 21 | 40 | 127 | −3.61 ± 0.65 | −4.34 |
| V13·S4 | 40,961 | 81,920 | 41 | 80 | 165 | −3.77 ± 0.62 | −4.43 |
| V13·S5 | 40,961 | 81,920 | 81 | 160 | 195 | −3.92 ± 0.59 | −4.56 |
| V13·S6 | 40,961 | 81,920 | 161 | 320 | 231 | −4.48 ± 0.59 | −4.78 |
| V13·S7 | 40,961 | 81,920 | 321 | 640 | 254 | −5.20 ± 0.57 | −5.12 |
| V13·S8 | 40,961 | 81,920 | 641 | 1,280 | 307 | −6.02 ± 0.57 | −5.65 |
| V13·S9 | 40,961 | 81,920 | 1,281 | 2,560 | 319 | −6.96 ± 0.57 | −6.41 |
| V13·S10 | 40,961 | 81,920 | 2,561 | 5,120 | 324 | −7.88 ± 0.59 | −7.30 |
| V13·S11 | 40,961 | 81,920 | 5,121 | 10,240 | 218 | −8.76 ± 0.63 | −8.32 |
| V13·S12 | 40,961 | 81,920 | 10,241 | 20,480 | 75 | −9.53 ± 0.84 | −9.42 |
| V13·S13 | 40,961 | 81,920 | 20,481 | 40,960 | 32 | −12.56 ± 1.10 | −10.56 |
| V13·S14 | 40,961 | 81,920 | 40,961 | 81,920 | 24 | −12.01 ± 1.74 | −11.26 |

#### The levels of the length slices

| Slice | Text, words from | Text, words to | Cells | Level ± half-width | Law | Note |
|---|---|---|---|---|---|---|
| 1 | 21 | 40 | 3 | 1.78 ± 3.13 | −0.37 |  |
| 2 | 41 | 80 | 4 | 0.69 ± 1.16 | −0.72 |  |
| 3 | 81 | 160 | 5 | −0.28 ± 0.98 | −1.04 |  |
| 4 | 161 | 320 | 6 | −1.32 ± 0.51 | −1.39 |  |
| 5 | 321 | 640 | 7 | −2.17 ± 0.38 | −1.74 |  |
| 6 | 641 | 1,280 | 8 | −2.68 ± 0.37 | −2.11 |  |
| 7 | 1,281 | 2,560 | 9 | −2.72 ± 0.37 | −2.48 |  |
| 8 | 2,561 | 5,120 | 10 | −3.07 ± 0.38 | −2.86 |  |
| 9 | 5,121 | 10,240 | 11 | −3.30 ± 0.39 | −3.22 |  |
| 10 | 10,241 | 20,480 | 12 | −3.38 ± 0.38 | −3.56 |  |
| 11 | 20,481 | 40,960 | 13 | −3.69 ± 0.40 | −3.92 |  |
| 12 | 40,961 | 81,920 | 14 | −3.93 ± 0.42 | −4.23 |  |

#### The density

| Bin | Density from | Density to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 0.000488 | 0.000977 | 84 | 0.57 ± 0.55 | 0.16 |
| 2 | 0.000977 | 0.00195 | 346 | 0.25 ± 0.34 | 0.20 |
| 3 | 0.00195 | 0.00391 | 202 | 0.10 ± 0.39 | 0.24 |
| 4 | 0.00391 | 0.00781 | 387 | 0.22 ± 0.46 | 0.33 |
| 5 | 0.00781 | 0.0156 | 326 | 0.52 ± 0.52 | 0.45 |
| 6 | 0.0156 | 0.0312 | 255 | 0.72 ± 0.58 | 0.68 |
| 7 | 0.0312 | 0.0625 | 406 | 1.10 ± 0.51 | 1.09 |
| 8 | 0.0625 | 0.125 | 456 | 1.68 ± 0.47 | 1.73 |
| 9 | 0.125 | 0.25 | 691 | 2.53 ± 0.45 | 2.47 |
| 10 | 0.25 | 0.5 | 719 | 2.93 ± 0.49, reference | 3.22 |
| 11 | 0.5 | 1 | 949 | 3.84 ± 0.50 | 4.00 |
| 12 | 1 | 1 | 806 | 4.51 ± 0.52 | 4.37 |

#### The number of rules

| Bin | Rules from | Rules to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 1 | 1 | 837 | −0.02 ± 0.35, reference | 0.00 |
| 2 | 2 | 2 | 611 | −0.39 ± 0.17 | −0.34 |
| 3 | 3 | 4 | 595 | −0.73 ± 0.22 | −0.69 |
| 4 | 5 | 8 | 775 | −0.99 ± 0.25 | −1.11 |
| 5 | 9 | 16 | 593 | −1.57 ± 0.30 | −1.59 |
| 6 | 17 | 32 | 706 | −2.17 ± 0.34 | −2.11 |
| 7 | 33 | 64 | 454 | −2.76 ± 0.34 | −2.73 |
| 8 | 65 | 128 | 558 | −3.37 ± 0.34 | −3.41 |
| 9 | 129 | 256 | 498 | −4.31 ± 0.33 | −4.29 |

#### The rule number

| Bin | Rule number from | Rule number to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 1 | 1 | 5,559 | 0.04 ± 0.16, reference | 0.00 |
| 2 | 2 | 2 | 4,727 | −0.29 ± 0.09 | −0.35 |
| 3 | 3 | 4 | 4,139 | −0.58 ± 0.09 | −0.62 |
| 4 | 5 | 8 | 3,564 | −0.91 ± 0.10 | −0.93 |
| 5 | 9 | 16 | 2,804 | −1.31 ± 0.09 | −1.26 |
| 6 | 17 | 32 | 2,210 | −1.67 ± 0.12 | −1.60 |
| 7 | 33 | 64 | 1,507 | −2.02 ± 0.12 | −1.94 |
| 8 | 65 | 128 | 1,053 | −2.24 ± 0.13 | −2.28 |
| 9 | 129 | 256 | 498 | −2.55 ± 0.14 | −2.62 |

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
| Variance of the request shift, mean over the requests | 3.24 ± 0.64 |
| Requests | 4,787 |
| Trials | 27,779,001 |
| Failures | 23,012 |
| Parameters | 38 |
| Removed bins | text length 1, text length 2 |

### The variance of the request shift

The variance of the shift depends on the load:

$$\ln\sigma_j = z_j\cdot\gamma$$

- $\sigma_j$ — the standard deviation of the shift of the request $j$;
- $z_j$ — the row of the groups of the load of the request: its text length, density and number of rules;
- $\gamma$ — the parameters of the groups.

It has 26 parameters more than one variance, and $2\,\Delta\ln L$ = 554.9. The variance of the table above is the mean over the requests. A group is taken with the other two axes averaged over the requests.

| Axis | Group | From | To | Share of the requests | $\sigma^2$ |
|---|---|---|---|---|---|
| text length, words | 1 | 41 | 320 | 0.10 | 1.93 ± 1.27 |
| text length, words | 2 | 321 | 640 | 0.08 | 1.51 ± 0.59 |
| text length, words | 3 | 641 | 1,280 | 0.08 | 2.27 ± 0.69 |
| text length, words | 4 | 1,281 | 2,560 | 0.09 | 2.42 ± 0.63 |
| text length, words | 5 | 2,561 | 5,120 | 0.13 | 1.83 ± 0.42 |
| text length, words | 6 | 5,121 | 10,240 | 0.16 | 2.28 ± 0.46 |
| text length, words | 7 | 10,241 | 20,480 | 0.14 | 2.15 ± 0.53 |
| text length, words | 8 | 20,481 | 40,960 | 0.14 | 2.72 ± 0.69 |
| text length, words | 9 | 40,961 | 81,920 | 0.08 | 2.92 ± 0.86 |
| density | 1 | 0.000488 | 0.000977 | 0.02 | 0.49 ± 0.36 |
| density | 2 | 0.000977 | 0.00195 | 0.07 | 0.42 ± 0.19 |
| density | 3 | 0.00195 | 0.00391 | 0.04 | 0.51 ± 0.23 |
| density | 4 | 0.00391 | 0.00781 | 0.08 | 0.79 ± 0.27 |
| density | 5 | 0.00781 | 0.0156 | 0.07 | 0.72 ± 0.25 |
| density | 6 | 0.0156 | 0.0312 | 0.05 | 1.01 ± 0.36 |
| density | 7 | 0.0312 | 0.0625 | 0.08 | 1.35 ± 0.45 |
| density | 8 | 0.0625 | 0.125 | 0.10 | 1.58 ± 0.50 |
| density | 9 | 0.125 | 0.25 | 0.14 | 2.70 ± 0.67 |
| density | 10 | 0.25 | 0.5 | 0.15 | 5.18 ± 1.13 |
| density | 11 | 0.5 | 1 | 0.19 | 12.02 ± 3.18 |
| number of rules | 1 | 1 | 1 | 0.17 | 4.29 ± 1.52 |
| number of rules | 2 | 2 | 2 | 0.13 | 3.27 ± 1.04 |
| number of rules | 3 | 3 | 4 | 0.11 | 3.92 ± 1.10 |
| number of rules | 4 | 5 | 8 | 0.14 | 2.14 ± 0.57 |
| number of rules | 5 | 9 | 16 | 0.11 | 2.47 ± 0.68 |
| number of rules | 6 | 17 | 32 | 0.12 | 1.66 ± 0.39 |
| number of rules | 7 | 33 | 64 | 0.08 | 1.21 ± 0.36 |
| number of rules | 8 | 65 | 128 | 0.09 | 0.87 ± 0.27 |
| number of rules | 9 | 129 | 256 | 0.06 | 0.72 ± 0.21 |

The approximations through the groups, by the residuals in $\ln\sigma^2$, serve the eye.

| Axis | Approximation | Parameters | $\chi^2$ |
|---|---|---|---|
| text length, words | $c + \frac{A}{v}$ | $c$ = 2.25, $A$ = 6.9·10⁻¹⁸ | 13.1 over 9 groups |
| density | $a + b\,\log_2 p$ | $a$ = 3.81, $b$ = 0.34 | 165.5 over 11 groups |
| number of rules | $c + \frac{A}{1 + m/m_0}$ | $c$ = 0.53, $A$ = 3.66, $m_0$ = 10.74 | 7.0 over 9 groups |

### The laws

The laws run through the bins without the poorly determined ones; a bin weighs $1/(\sigma_i^2 + \tau^2)$, its own variance and the scatter of the bins around the law, and the errors are carried by the full covariance of the bins.

**The law of the length.** A line, chosen by the smallest QAIC among 3 forms; $\chi^2 = 12.4$ over 10 bins.

$$V(u) = a + b\,u$$

- $V(u)$ — the contribution of the text length to the logit of no misfire;
- $u = \log_2(v/20)$ — the binary logarithm of the text length $v$ counted from 20 words.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $a$ | the value of the law at the zero of the abscissa | 7.29 ± 0.63 |
| $b$ | the slope | 0.40 ± 0.06 |

**The law of the share of the answer.** An exponential, chosen by the smallest QAIC among 2 forms; $\chi^2 = 5.9$ over 9 bins.

$$Q(q) = c + A\,e^{-q/\tau}$$

- $Q(q)$ — the contribution of the share of the answer to the logit of no misfire;
- $q = s/v$ — the share of the answer already written.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $c$ | the level far from the zero of the abscissa | −0.07 ± 0.11 |
| $A$ | the change from the zero of the abscissa | −2.13 ± 0.17 |
| $\tau$ | the length of the decay | 0.22 ± 0.04 |

A fall of −2.10 over the whole answer.

**The law of the density.** A logarithm plus a line, chosen by the smallest QAIC among 4 forms; $\chi^2 = 5.9$ over 9 bins.

$$P(x) = a + b\,x + c\,p$$

- $P(x)$ — the contribution of the density to the logit of no misfire;
- $x = \log_2(p/2^{-10})$ — the binary logarithm of the density $p = m/D$ counted from $2^{-10}$, and $p$ the density itself.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $a$ | the value of the law at the zero of the abscissa | −2.47 ± 0.39 |
| $b$ | the coefficient of the logarithm of the load | 0.47 ± 0.06 |
| $c$ | the coefficient of the load | −4.38 ± 0.89 |

**The law of the number of rules.** A line, chosen by the smallest QAIC among 3 forms; $\chi^2 = 6.6$ over 8 bins.

$$M(x) = a + b\,x$$

- $M(x)$ — the contribution of the number of rules to the logit of no misfire;
- $x = \log_2 m$ — the binary logarithm of the number of rules $m$.

| Parameter | Meaning | Value ± half-width |
|---|---|---|
| $a$ | the value of the law at the zero of the abscissa | −0.0082 ± 0.36 |
| $b$ | the slope | −0.47 ± 0.05 |

### The level

$$\alpha_F = V(20) + Q(0) + \delta_P + M(1)$$

- $\alpha_F$ — the level of the quantity, the logit at the zero point of the loads;
- $V(20)$ — the law of the length at 20 words;
- $Q(0)$ — the law of the share of the answer at its start;
- $\delta_P$ — the maximum of the law of the density;
- $M(1)$ — the law of the number of rules at one rule.

| Term | Value ± half-width |
|---|---|
| $\alpha_F$ | 5.40 ± 0.54 |
| $V(20)$ | 7.29 ± 0.63 |
| $Q(0)$ | −2.20 ± 0.19 |
| $\delta_P$ | 0.31 ± 0.24 |
| $M(1)$ | −0.01 ± 0.36 |

The maximum of the law of the density stands at the density 0.1557. The edge of the measured area: 256 rules and 81,920 words.

### The capacities

| Capacity | q | By the law | By the bins |
|---|---|---|---|
| instruction capacity, rules | 0.5 | 2,843 (948–8,526), continuation of the law | at least 256, reserve left 2.10 |
| fatigue capacity, words | 0.5 | none: the law gives no root | - |

The instruction capacity is the number of rules at the zero point. The fatigue capacity is the number of the last word of a text of the same length at the zero point.

### The bins after the correction

#### The text length

| Bin | Text, words from | Text, words to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 1 | 20 | 6 | excluded | — |
| 2 | 21 | 40 | 26 | excluded | — |
| 3 | 41 | 80 | 115 | 3.42 ± 3.20 | 0.79 |
| 4 | 81 | 160 | 155 | 6.28 ± 1.72, outside the law | 1.17 |
| 5 | 161 | 320 | 186 | 2.50 ± 0.88 | 1.57 |
| 6 | 321 | 640 | 361 | 1.50 ± 0.47 | 1.95 |
| 7 | 641 | 1,280 | 374 | 2.00 ± 0.50 | 2.33 |
| 8 | 1,281 | 2,560 | 443 | 2.73 ± 0.55 | 2.74 |
| 9 | 2,561 | 5,120 | 625 | 3.23 ± 0.58 | 3.15 |
| 10 | 5,121 | 10,240 | 767 | 3.65 ± 0.60 | 3.55 |
| 11 | 10,241 | 20,480 | 693 | 4.25 ± 0.61 | 3.93 |
| 12 | 20,481 | 40,960 | 664 | 4.47 ± 0.63 | 4.28 |
| 13 | 40,961 | 81,920 | 404 | 4.19 ± 0.68 | 4.65 |

#### The share of the answer

| Bin | Share from | Share to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 0 | 0.1 | 4,777 | 0.37 ± 0.08 | 0.43 |
| 2 | 0.1 | 0.2 | 4,323 | 1.16 ± 0.13 | 1.05 |
| 3 | 0.2 | 0.3 | 3,994 | 1.43 ± 0.16 | 1.44 |
| 4 | 0.3 | 0.4 | 3,853 | 1.68 ± 0.17 | 1.69 |
| 5 | 0.4 | 0.5 | 3,772 | 1.77 ± 0.18 | 1.85 |
| 6 | 0.5 | 0.6 | 3,707 | 1.91 ± 0.19 | 1.95 |
| 7 | 0.6 | 0.7 | 3,665 | 1.96 ± 0.18 | 2.02 |
| 8 | 0.7 | 0.8 | 3,657 | 2.15 ± 0.16 | 2.06 |
| 9 | 0.8 | 0.9 | 3,635 | 2.13 ± 0.19 | 2.08 |
| 10 | 0.9 | 1 | 3,601 | 2.20 ± 0.19, reference | 2.10 |

#### The density

| Bin | Density from | Density to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 0.000488 | 0.000977 | 86 | −2.25 ± 0.59, outside the law | −3.04 |
| 2 | 0.000977 | 0.00195 | 347 | −2.46 ± 0.37 | −2.52 |
| 3 | 0.00195 | 0.00391 | 202 | −2.02 ± 0.34 | −2.14 |
| 4 | 0.00391 | 0.00781 | 387 | −1.73 ± 0.31 | −1.65 |
| 5 | 0.00781 | 0.0156 | 326 | −1.41 ± 0.24 | −1.26 |
| 6 | 0.0156 | 0.0312 | 256 | −0.92 ± 0.27 | −0.85 |
| 7 | 0.0312 | 0.0625 | 406 | −0.35 ± 0.21 | −0.47 |
| 8 | 0.0625 | 0.125 | 456 | −0.01 ± 0.16 | −0.13 |
| 9 | 0.125 | 0.25 | 691 | −0.09 ± 0.15 | −0.00 |
| 10 | 0.25 | 0.5 | 719 | −0.31 ± 0.24, reference | −0.22 |
| 11 | 0.5 | 1 | 943 | −0.88 ± 0.30 | −0.90 |

#### The number of rules

| Bin | Rules from | Rules to | Requests | Value ± half-width | Law |
|---|---|---|---|---|---|
| 1 | 1 | 1 | 840 | 0.01 ± 0.36, reference | 0.00 |
| 2 | 2 | 2 | 611 | −0.42 ± 0.18 | −0.47 |
| 3 | 3 | 4 | 525 | −0.77 ± 0.20 | −0.88 |
| 4 | 5 | 8 | 655 | −1.42 ± 0.21 | −1.32 |
| 5 | 9 | 16 | 516 | −1.73 ± 0.27 | −1.77 |
| 6 | 17 | 32 | 565 | −2.25 ± 0.29 | −2.22 |
| 7 | 33 | 64 | 367 | −2.80 ± 0.36 | −2.67 |
| 8 | 65 | 128 | 429 | −3.30 ± 0.36 | −3.10 |
| 9 | 129 | 256 | 311 | −3.22 ± 0.41 | −3.56 |

![F: V after correction](figures/F/V-after-correction.png)

![F: answer share after correction](figures/F/answer-share-after-correction.png)

![F: P after correction](figures/F/P-after-correction.png)

![F: M after correction](figures/F/M-after-correction.png)

![F: spread V](figures/F/spread-V.png)

![F: spread P](figures/F/spread-P.png)

![F: spread M](figures/F/spread-M.png)
