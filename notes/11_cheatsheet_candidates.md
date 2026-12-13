# Lecture 11 cheat sheet candidates

1. **CRISP-DM phases (Must)**: Business und. -> Data und. -> Data prep -> Modelling -> Evaluation -> Deployment; cyclic, back-and-forth. (11.1 s.46)
2. **Subtasks per phase (Should)**: BU: goals, assess situation, DM objective, plan. DU: collect, describe, explore, verify quality. DP: select, clean, construct, integrate, format. M: technique, test design, build, assess. E: evaluate results, review process, next steps. D: deploy plan, monitoring/maintenance, final report, review.
3. **P-value (Must)**: how unlikely data is assuming null hypothesis. NOT effect size, NOT P(null true), NOT P(chance alone).
4. **P-value vs effect size (Must)**: need both. Pick largest effect size among significant ones. Differences between two effects need their own test.
5. **p large (Must)**: p = 0.14 does not mean "no effect"; maybe too little data.
6. **Which drug is better? (Must)**: answer "not enough data" unless effect sizes AND significance of the difference are given.
7. **Regression to the mean (Must)**: extreme value now -> on average less extreme next time, independent of feedback (praise/criticism trap).
8. **Causation checklist (Must)**: chance (multiple testing), confounder, reverse causation, then only experiments (manipulate cause) show causality.
9. **Simpson's paradox (Must)**: trend in subgroups reverses in pooled data; cause: confounder with unequal group sizes (stone size: A 93/73 vs B 87/69, pooled A 78 vs B 83; Berkeley departments).
10. **Selection bias (Must)**: some data points more likely included (hard to collect / voluntary / excluded weak students). Plus recall bias -> prefer longitudinal studies.
11. **Publication bias (Should)**: significant results published more; 1 in 20 false-effect studies gets p<0.05.
12. **P-hacking (Must)**: discard data, hidden many tests without correction, stop when significant.
13. **Media headline check (Should)**: correlation only? confounders? absolute risk (1/600 vs 1/500) and CI (+19%, 7-33%).
14. **Open-ended projects (Nice)**: CRISP-DM assumes clear goal; data science also includes prospecting.
