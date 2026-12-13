# Lecture 10 cheat-sheet candidates

1. **[Must]** P-value = P(T >= t_obs | null true). NOT P(null true), NOT P(due to chance alone), NOT effect size. Significant if p < alpha (0.05). (10.4 s.15; 10.2 s.40)
2. **[Must]** Test recipe: alternative = claim, null = opposite; test statistic T; null distribution of T; p = tail >= observed; p<alpha -> reject null. (10.2 s.39-40)
3. **[Must]** Permutation test: shuffle so null holds, keep rest unchanged, recompute T many times, p = share of shuffles with T >= observed. (10.2 s.42, 46)
4. **[Must]** Bar error: count scale sd = sqrt(M); relative scale sd ~ sqrt(p/N), precise sqrt(p(1-p)/N). Bar 100 -> sd 10. (10.3 s.17, 23)
5. **[Must]** Error ~ 1/sqrt(N): 4x sample = half the error. +/-0.5 pp at 95% needs N ~ 40 000 (worst case 38 400 = 0.25*(1.96/0.005)^2 [outside course material]). (HW9)
6. **[Must]** Bonferroni: p_corrected = p * (number of tests); 100 true nulls at alpha 0.05 -> ~5 false positives. (10.4 s.4, 11)
7. **[Must]** Sample variance divides by n-1 (population variance by N). Unbiased = right on average. (10.4 s.2-3) L2 slide divides by n (no n-1 mentioned): use /n for whole population, /(n-1) for a sample estimate.
8. **[Must]** Mock Q6: "all four within 0.5 pp" is one joint event per sample; 95% success = same 95+ samples all four inside.
9. **[Should]** Cards example: 10R+10B, draw 10, T=8: P(T>=8)=0.011 sim, exact hypergeom 0.0115 = (45*45+10*10+1)/184756.
10. **[Should]** Poll max error N=1000: 1.96*sqrt(0.25/1000)=3.1 pp; 3 pp "changes" are within noise. (10.1 s.2) [derived]
11. **[Should]** Whiskers: quartiles (50%), mean+/-1 sd (68% if normal), CI alpha 0.05 (95%). Always state meaning. (10.3 s.21)
12. **[Should]** Use a known statistical test if one exists, else design a resampling test. (10.2 s.49)
13. **[Should]** HW9 shortcut: error_i ~ Normal(0, sqrt(p_i(1-p_i)/N)), errors assumed independent.
14. **[Nice]** Significance is not effect size; "significantly" = test done and p<alpha. (10.4 s.12; 10.2 s.41)
15. **[Nice]** Frequentist: no probabilities on hypotheses; Bayesian: prior -> posterior. (10.4 s.16)
