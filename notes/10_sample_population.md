# Lecture 10: Sample and population, hypothesis tests  (source: IDS_lecture_10 parts 1-4, 9+56+26+18 slides)
**Priority:** Must-know   **Estimated study time:** 70 min

## One-paragraph summary
A dataset is usually a **sample**; we want claims about the **population** (all times, all subjects). A sample statistic only approximates the population value, with a random error. The lecture gives (1) how big that error is (histogram bars, error bars, poll "maximal error"), and (2) how to test a claim with a **permutation test** (red/black cards) and the vocabulary of testing (null, p-value, alpha, multiple testing). Builds on histograms (L2) and distributions; feeds into any "is this effect real?" reasoning. Homework 9 = same ideas by simulation.

## Key concepts and definitions
- **Sample to population**: specific claim about our dataset vs general claim/hypothesis about the population. (10.1 s.4-8)
  - Examples: adult.csv median salary of PhDs -> all of USA (s.4); height-weight correlation 0.86 in dataset -> >0.8 for all people (s.5); September Mondays in cafeteria -> all weeks (s.6).
  - Gaps: sample does not cover all times / all subjects; also "discovered" bugs vs "introduced" bugs (10.1 s.7-8).
- **Sample histogram vs population histogram differ**: two dice sum, N=100 sample had mode 6, population mode 7. (10.3 s.2-3)
- **Bar height varies across samples** ~ normal-looking; this variation is the error to expect. (10.3 s.13-15)
- **Statistical hypothesis**: cannot be *proven*; we only get evidence that it is likely/unlikely. (10.2 s.10)
- **Alternative hypothesis**: what we want to claim ("more red than black"). **Null hypothesis**: the contradictory one ("equal numbers"). (10.2 s.39)
- **Test statistic**: value calculated from the sample; higher (or lower) supports our claim (number of red cards T). (10.2 s.39)
- **Null distribution**: distribution of the **test statistic** under the null hypothesis. (10.2 s.40, quiz s.53)
- **P-value**: probability, in the null distribution, of a test statistic equal or more extreme than observed. Cards: P(T>=8 | #Reds=#Blacks)=0.011. (10.2 s.40; 10.4 s.15)
- **Significance level alpha**: threshold, usually 0.05; reject null if p < alpha. "Significantly" in literature means a test gave p < alpha. (10.2 s.40-41)
- **Estimator / unbiased estimator**: calculation on the sample approximating a population property; unbiased = correct in expectation over many samples. Sample mean estimates population mean; sample histogram bar is unbiased for the population bar. (10.4 s.2)
- **Multiple testing problem**: 100 true-null tests give ~5 with p<0.05 by chance. Fix: lower threshold or multiple testing correction. (10.4 s.4)
- **Effect size**: how strongly the null is violated (how many more reds). Significance is only *whether*. This lecture covers significance, not effect size. (10.4 s.12)
- **Resampling tests**: generate synthetic data under the null; permutation (randomization) test is the special case that mixes up (shuffles) the data. (10.2 s.42)
- Frequentist vs Bayesian: hypothesis testing is frequentist, no probabilities attached to hypotheses; Bayesian updates prior to posterior. Rest not covered. (10.4 s.15-16)
  - Easily confused: p-value vs "probability null is true".

## Methods / algorithms

### A. Error of a sample histogram bar (10.3 s.17)
- **Count scale**: bar height M -> std dev estimate **sqrt(M)**.
- **Relative-frequency scale** (sample size N, bar p): std dev about **sqrt(p/N)**; more precise **sqrt(p(1-p)/N)**.
- Basis: variance of bar ~ its mean (s.16).
- Worked (lecture data, dice sum 9): p=4/36=0.1111, N=100. Count mean 11.1, sqrt = 3.33. Simulated std 3.27 (rel. 0.0327). Precise: sqrt(0.1111*0.8889/100)=0.0314. [derived check]
- Quiz-style: bar count 100 -> std error about 10 (s.23).
- Use: draw error bars on histogram; state in text what whiskers mean (s.21).
- Whiskers options: quartiles = 50% within; mean +/- 1 sd = 68% if normal; confidence interval at alpha=0.05 = 95% within. (s.21)

### B. Sample size vs precision (poll "maximal error")
- Error shrinks like 1/sqrt(N): **4x the sample for half the error**. [derived from sqrt(p(1-p)/N)]
- HW9 Task 2 formula: error of party i ~ Normal(0, sigma_i), sigma_i = sqrt(p_i(1-p_i)/N). Draw errors directly instead of simulating votes (much faster; assumes four errors independent). (HW09)
- Hand example, +/-0.5 pp at 95% [derived, uses 1.96 = 95% normal quantile, [outside course material]]: worst case p=0.5, need 1.96*sqrt(0.25/N) <= 0.005 -> N = 0.25*(1.96/0.005)^2 ~ 38 400. HW simulation: ~40 000 needed for all four parties at once (41 000 for 10/20/30/40%, 40 000 for 25% each; Task 2 gave 43 000 / 42 000, noisy).
- Poll check [derived]: N=1000, p=0.5: 1.96*sqrt(0.25/1000)=0.031 = the article's "max error 3.10%" (10.1 s.2). So "maximal error" = 95% half-width at p=0.5.
- Consequence: Party X "5% to 3%" with N=1000 and error ~3.1% max: changes of 2-3 pp are within noise. (s.2, 10.3 s.24-25 "you have all tools to investigate")

### C. Permutation test (red/black cards) (10.2 s.12-36, 49)
Purpose: test alternative "more red than black" without special maths.
1. Pick test statistic T (reds in sample). Observed T=8 (of 10 cards drawn).
2. Design a null experiment: 10 red + 10 black cards, shuffle, draw 10; hypothesis false, data similar, same T computable. (s.13-14)
3. Repeat many times (take 10+10, shuffle, compute T). Histogram of T = null distribution.
4. p = fraction of runs with T >= observed. P(T=8)=0.0105, P(9)=0.0005, P(10)=0.00002, so p=P(T>=8)=0.0110.
5. p<0.05 -> reject null; report "significantly more red than black (permutation test, p=0.011)". (s.36, 41)
- Key design skill: mix up data so null holds, keep everything else unchanged. (s.42)
- Strength: simple, nearly any hypothesis. Weakness: many computations; theory exists to shortcut. (s.43)

### D. Hypergeometric test (same example, exact) (10.2 s.46-49)
- Null distribution of T is hypergeometric: draw 10 from 20 cards (10 red).
- By hand [derived]: P(T=k)=C(10,k)C(10,10-k)/C(20,10). C(20,10)=184 756. P(8)=45*45/184756=0.01096 (slide: 0.0109604). P(9)=10*10/184756=0.000541 (slide 0.00054). P(10)=1/184756. Exact p=0.0115 (slide 0.01150707) vs simulated 0.0110.
- Rule: **if you know an appropriate statistical method, use it; if not, design a resampling test.** (s.49)

### E. Bonferroni correction (10.4 s.11)
Multiply every p-value by number of tests. 100 tests, lowest p's 0.002, 0.005, 0.007, 0.013, 0.023 -> 0.2, 0.5, 0.7, 1.3, 2.3 (cap at 1 [outside course material]); none <0.05, accept all nulls.

### F. Variance estimators (10.4 s.3)
Population variance: divide by N (around mu). Sample variance: divide by **n-1** around sample mean, because dividing by n under-estimates on average (biased). SD = square root.
- Reconcile with L2: L2 (2.2 s.35, per notes/02) gives variance = average squared deviation, divide by n, no mention of n-1. Here (10.4 s.3) both are given: /N for a whole population (or when mu is known), /(n-1) when estimating from a sample. Use /n only if the task says the data are the whole population or says "variance as on the L2 slide"; if the task says sample/estimate, use /(n-1). The slides do not say which the exam expects.
- Tiny example [derived]: x = 2, 4, 6: mean 4, squared devs 4+0+4=8; sample var = 8/2 = 4 (naive 8/3=2.67).

## Decision rules and checklists
- Claim about a dataset only? State it as specific. Claim beyond it? Say what population and what is missing (time, subjects, measured vs real quantity).
- Writing a test: (1) alternative = what you want to claim, (2) null = opposite, (3) test statistic, (4) null distribution (shuffle/simulate or known formula), (5) p-value, (6) compare to alpha.
- p < alpha -> significant, reject null. p >= alpha -> not enough evidence (not proof of null).
- Many tests -> adjust (Bonferroni: multiply p by number of tests).
- Plot with error bars -> always say what whiskers are.
- Need smaller sampling error -> bigger N; error ~ 1/sqrt(N).

## Pitfalls and traps
- **p-value is NOT** P(null true) and NOT P(effect due to chance alone). It is P(statistic at least this extreme | null true). In cards: P(T>=8 | equal) vs P(#Reds>#Blacks | T=8). (10.4 s.14-15)
- Significant does not mean large (effect size is separate). (10.4 s.12)
- Cannot "prove" the hypothesis. (10.2 s.10)
- Sample histogram mode may differ from population mode (7 vs 6). (10.3 s.3)
- Scale mix-up: counts sqrt(M) vs relative sqrt(p/N); pp vs proportion (0.5 pp = 0.005). (HW09)
- Mock Q6 trap: "all four within 0.5 pp" is judged per sample, not per party.
- Sample variance divides by n-1, not n.
- Multiple testing: 1 "significant" result among many tests is expected by chance. xkcd jelly beans (10.4 s.5-10, image-only, viewed): 20 colours tested, each p>0.05 except green (p<0.05); headline "Green jelly beans linked to acne! 95% confidence, only 5% chance of coincidence".
- Slide 10.2 s.36 says "very unlikely (about 1.1%) that we get so many red cards by random chance". This is shorthand for P(T>=8 | null); do not write it as P(null true) or P(chance alone), see 10.4 s.15.

## Quiz slides with answers
1. "A sample histogram bar with frequency count 100 has standard error of about..." A 100, B 10, C 1. **B (10)**, sqrt(100). [stated on slide 23, 10.3]
2. ""There are more red cards than black cards" is a: A alternative, B null, C not sure". **A**, it is the claim we want. [stated on slide 51, 10.2]
3. "Null distribution is a distribution of ... under the null hypothesis": A population, B the null, C the test statistic, D sample size. **C**. [stated on slide 53, 10.2]
4. "A statistical test shows significance, if ...": A P<alpha, B P=alpha, C P>alpha. **A**. [stated on slide 55, 10.2]
5. "P-value ...": A probability null is true, B probability effects produced by chance alone, C size of effect, D none. **D**, explained s.15 (conditional on null; not effect size). [stated on slide 14, 10.4]
6. [mock exam] Q6: 100 samples of N voters, success = all four estimates within 0.5 pp of truth. Which statement means success rate >= 95%? Correct: **"All four parties are within 0.5 pp in the same 95 or more samples"** (given as correct answer in the mock feedback). Why: success is defined per sample as a joint event, so 95 successes means 95 samples where all four are inside. "At least 95 samples each, not necessarily same" allows fewer than 95 joint successes (e.g. 4 parties each failing in different samples -> joint success could be as low as 80). Max-error >= 0.5 and mean absolute error options do not describe the joint within-tolerance count. [mock exam]

## Likely exam questions
1. **Define p-value; what does it NOT mean?** Model: P-value is the probability, assuming the null hypothesis is true, of getting a test statistic at least as extreme as observed. It is not the probability the null is true, nor the probability the effect is due to chance alone, nor the effect size.
2. **Distinguish null and alternative hypothesis, with an example.** Alternative = what we want to claim (more red than black cards); null = contradictory (equal numbers). We compute the null distribution of the test statistic and see how unusual our observed value is.
3. **Describe a permutation test for "group A has higher mean than group B".** [derived by analogy to cards] Statistic = mean(A)-mean(B). Null: labels irrelevant. Shuffle labels many times, recompute statistic -> null distribution. p = share of shuffles with statistic >= observed. If p<0.05 reject null, say "significant (permutation test, p=...)". (Cf. HW9 Task 3, 4.)
4. **Cards: observed 8 red among 10 drawn; null 10 red + 10 black. Compute p.** p=P(T>=8)=P(8)+P(9)+P(10) = (45*45 + 10*10 + 1)/184756 = 2126/184756 = 0.0115 < 0.05, reject null, significantly more red. (Slide simulation: 0.0110.)
5. **A sample histogram bar has count 400. Give the standard deviation estimate and its relative size.** sqrt(400)=20 in counts, i.e. 5% of the bar. If N=1000 (p=0.4): sqrt(0.4/1000)=0.02 (precise sqrt(0.4*0.6/1000)=0.0155).
6. **Poll: N=1000, party at 14% was 11% earlier, max error 3.1%. Is the rise real?** Error up to 3.1 pp per measurement, so a 3 pp change is about the size of the noise; cannot conclude support really rose. (Slide only states the numbers and "investigate the errors yourself"; this reasoning is [derived].)
7. **How does error change if sample size grows 4x?** Std dev ~ sqrt(p(1-p)/N): halves.
8. **You test 100 independent hypotheses, all nulls true, alpha=0.05. What to expect? Remedy?** About 5 false positives. Use lower threshold / Bonferroni: multiply p-values by 100. Example: p=0.002 -> 0.2, not significant.
9. **Why divide by n-1 in sample variance?** Dividing by n is biased and under-estimates population variance on average; n-1 gives an unbiased estimator.
10. **Significant result: does it mean the effect is large?** No. Significance is whether the null is violated; effect size is how strongly. Must report both.

## Explainer videos [outside course material]
- **Sample vs population, estimators**: [Population and Estimated Parameters, Clearly Explained](https://www.youtube.com/watch?v=vikkiwjQqfU) (StatQuest).
- **How precise is a sample estimate (error of a bar)**: [The standard error, Clearly Explained](https://www.youtube.com/watch?v=XNgt7F6FqDU) (StatQuest). The course's sqrt(p(1-p)/N) is the standard error of a proportion.
- **Null hypothesis**: [Hypothesis Testing and The Null Hypothesis](https://www.youtube.com/watch?v=0oc49DyA3hU) (StatQuest).
- **P-values** (start here): [p-values: What they are and how to interpret them](https://www.youtube.com/watch?v=vemZtEM63GY) and [How to calculate p-values](https://www.youtube.com/watch?v=JQc3yx0-Q9E) (StatQuest).
- **Permutation test** (start here): [What is Permutation Testing?](https://www.youtube.com/watch?v=aaEmMiFbgdM) (Rosie's STEM). Same logic as the red/black cards: shuffle to simulate the null, then count how often the shuffled statistic is at least as extreme. By-hand alternative: [An Introduction to the Permutation Test](https://www.youtube.com/watch?v=GmvpsJHGCxQ) (Lloyd Rieber).
- **Multiple testing and Bonferroni**: [The Bonferroni Correction - Clearly Explained](https://www.youtube.com/watch?v=HLzS5wPqWR0) (Steven Bradburn). Optional extra on a less strict correction: [False Discovery Rates, FDR](https://www.youtube.com/watch?v=K8LQSvtjcEo) (StatQuest).

## Links to other lectures
- Builds on L2 histograms/quantiles and distribution ideas; sample vs population reappears in model evaluation (train/test error estimated on a sample) [link inferred, not in these slides].
- Leads to: any "is this difference/correlation real?" question; HW9 Tasks 3-4 (permutation tests on 100x100 correlations: max-statistic threshold handles multiple testing [derived]).

## Open questions
- 10.1 s.3: article says max statistical error 2.9% with N=973; the p=0.5 formula gives 3.14% (rechecked: 1.96*sqrt(0.25/973)=0.0314). It matches if p is the party's own share (29.8%: 1.96*sqrt(0.298*0.702/973)=0.0287 ~ 2.9%). Since 3.14% > 2.9%, the article's "maximal" is not a true worst case. Slides do not say how the media error is computed; my reconciliation is [derived]. Slide 10.1 s.2 (3.10% at N=1000) does match p=0.5.
- Lecture does not state the 1.96 / 95% normal quantile or an explicit sample-size formula; the "N ~ 38 400" step is [outside course material] combined with the s.17 formula.
- Card slides (viewed, resolved): 20 face-down cards (s.3); top 10 turned over = 8 red, 2 black (s.4, T=8). Null experiment: 10 black + 10 red (s.16), shuffle all 20 (s.17-18), count reds among the first 10 positions = T (s.19-21: T=5; then T=7, T=4). Quiz answers on s.51/53/55 (10.2), s.23 (10.3), s.14 (10.4) are shown as green ticks on the slides, so all [stated].
- Slide 10.2 s.31-34 simulated P(T=9)=0.0005 vs hypergeometric 0.00054; simulation noise, not a contradiction.
- Lecture 10 appears titled "Computational statistics" in HW; the source PDFs are labelled "Sample and population" etc. (no content issue).
