# Lecture 11: CRISP-DM and statistical pitfalls  (source: IDS2023_lecture_11_part_1..6, 64+16+4+14+8+5 slides)
**Priority:** Must-know   **Estimated study time:** 60 min
(Slide refs: "11.2 s.7" = part 2, slide 7. Slides are the 2023 versions.)

## One-paragraph summary
End of the course pipeline: how a data science project is organised (CRISP-DM, demo with clicker poll data) and how to avoid wrong conclusions from results: p-value vs effect size, regression to the mean, correlation vs causation (confounding, Simpson's paradox), bias in data, p-hacking. Mostly "what would you conclude / what is wrong here?" reasoning, no calculations.

## Key concepts and definitions
- **CRISP-DM** = CRoss-Industrial Standard Process for Data Mining. Published 1999; leading methodology in industry polls of 2002, 2004, 2007 and 2014; IBM later made ASUM-DM (2015). (11.1 s.46-47)
  - Useful even when goals are vague ("here is data, make money"). (11.1 s.49)
- **Six phases** (11.1 s.46, 43, 50-56): see table below. Diagram s.50: arrows both ways between Business and Data understanding and between Data preparation and Modeling; Evaluation leads back to Business understanding or on to Deployment; the whole thing is a cycle around the data.
- **P-value**: how unlikely the data is, if we assume the **null hypothesis**. (11.2 s.8) Drug example: assuming no shortening, results are that unlikely. (11.2 s.4)
- **Effect size**: how large the effect is (e.g. by how many % it shortens). (11.2 s.8)
  - **Both are needed to decide**: pick the largest effect size among those with a statistically significant effect. (11.2 s.8)
  - Easily confused: small p-value does NOT mean large effect.
- **Regression to the mean**: if a random variable is very low at one time, on average it will be higher next time (and vice versa). (11.3 s.3)
  - Examples: die roll 1-3 then next roll better on average; children of very tall parents shorter than them; well-performing cadet performs worse next time regardless of feedback. (11.3 s.3)
- **Correlation does not imply causation.** (11.4 s.10)
- **Confounding factor**: a third factor (e.g. stone size) that affects both the treatment choice and the outcome. (11.4 s.8)
- **Simpson's paradox**: a correlation, effect or trend present in multiple datasets can reverse when datasets are combined. (11.4 s.9)
- **Selection bias**: sample not representative; some data points more likely to be included than others. (11.5 s.2)
- **Publication bias** (term not used on slide, content is: "more of the results of experiments that show statistical significance are published"). (11.5 s.5)
- **P-hacking (data dredging)**: using improper methods to manipulate data selection and/or analysis to get statistical significance. (11.6 s.2)
- **Longitudinal vs cross-sectional study**: slides say longitudinal preferred because memory is unreliable. (11.5 s.3)

## Methods / algorithms
No algorithm to execute by hand. The procedure to know is CRISP-DM:

| Phase | Subtasks (11.1 s.51-56) | Clicker mini-project example |
|---|---|---|
| Business understanding | understand what to accomplish; assess situation (factors that could influence outcome); translate business goal into data mining objective; project plan | list of goals (problems in understanding? less-answered questions? who stopped/started late? technical problems?) |
| Data understanding | collect initial data; describe; explore; **verify data quality** | extracted files, studied contents, found formatting problems, a useless column |
| Data preparation | select; clean; construct new; integrate; format | chose 2 files, removed Q4 (poll closed too early), renumbered, built answer matrix |
| Modelling | select modelling techniques; generate test design; build models; assess models | simple counting, no formal modelling |
| Evaluation | evaluate results; review process; determine next steps | conclusions, identified hard/confusing questions |
| Deployment | plan deployment; plan monitoring and maintenance; final report; final project review | plan to improve lecture material, future use of clickers |

- Limits: CRISP-DM fits when goal/task is clearly specified and analysis is the core. Open-ended projects ("data mining = know what and where to mine"; data science also includes **prospecting**, searching for deposits). Paper "CRISP-DM Twenty Years Later" (Martinez-Plumed et al. 2019) adds data management and open-ended exploration activities. (11.1 s.58-63)
  - Slides 59-63 (diagram "Data Science Trajectories", viewed): the six CRISP-DM phases sit in the centre ("Start of CRISP-DM activities" points at Business understanding, s.61). Around a core of **data management** activities (Data acquisition, Data simulation, Data architecting, Data release; s.62). Outside are **open-ended exploration** activities: Goal, Data source, Product, Data value, Result and Narrative exploration (s.63). s.60 shows one example trajectory: Goal exploration -> Data value exploration -> Data preparation -> Modelling -> Product exploration -> exit. Lesson: a project need not follow the CRISP-DM cycle; it can start from exploration and jump between activities. The slides give no further explanation; only the diagram titles are on the slides.

## Decision rules and checklists
- **Comparing two things (drugs)**: need effect size AND significance of the *difference*. Ask: how big is the effect? Is it significant? Is the difference between the two effects itself tested? (11.2 s.4, 7, 8, 11)
- **p > 0.05 (e.g. 0.14)**: cannot conclude "no effect"; maybe not enough data to reject null. (11.2 s.15)
- **Claiming a method A2 faster than A1**: needs a separate statistical test; showing both beat A is not enough. (11.2 s.12)
- **Before believing a correlation**: many tests? (chance); confounder? (hidden group structure); reverse direction?; was it an experiment? Best way to study causality: experiment where you manipulate the presumed cause (e.g. drug studies). (11.4 s.13)
- **Data from a new source, first look (demo)**: where did file come from, field meanings, ID formats, locale issues (100,00% read as two columns), empty columns, duplicated/failed attempts, missing-answer markers ("-"). (11.1 s.12-24)
- **Reading a published result**: effect size small? confidence interval? authors' caveats? other justification besides p-value? (11.5 s.6-8)

## Pitfalls and traps
- Smaller p-value is NOT larger effect (Drug A 100 people 50% vs Drug B 10000 people 10%). (11.2 s.4)
- Larger effect is NOT necessarily significant (50% on 10 people, p = 0.1). (11.2 s.7)
- Two significant effects (50% vs 45%) may not differ significantly; a replication could give 46% and 47%. (11.2 s.11)
- Non-significant != no effect. (11.2 s.15)
- "Statistics provide probabilistic confirmation but do not prove"; so also look at other justifications in a paper, not only the p-value. (11.5 s.5)
- Regression to the mean mistaken for effect of feedback: instructors think criticism works and praise hurts; it is just regression to the mean. (11.3 s.2-3)
- Spurious correlation: swimming-pool drownings vs Nicolas Cage films; with enough time series, some correlate by chance (multiple testing). (11.4 s.2-3)
- Aggregated vs split data: Berkeley 1973 admissions (overall: 8442 men applicants 44% admitted, 4321 women 35% (checked on image); per-department table for 6 majors: women admitted at higher rate in A, B, D, F (e.g. A 82% vs 62%), men higher in C, E (37% vs 34%, 28% vs 24%); women applied more to the more competitive majors (low admission rates, e.g. C, E, F). Slide says "Gender discrimination!?"). (11.4 s.5-6) Kidney stones (1986): B 83% (289/350) beats A 78% (273/350) overall, but A beats B in both small (93% vs 87%) and large stones (73% vs 69%); doctors gave A to large (harder) stones. (11.4 s.7-8)
- Reverse causation: lice and health: healthy people have more lice; lice leave sick (high temperature) people, not lice causing health. (11.4 s.11)
- Common cause: CO2 and obesity both increased since 1950s; likely confounders like technological advancement. (11.4 s.12)
- Selection bias examples: online survey reaches quick email responders; experiment fails more for some data points; voluntary respondents; School A better math average because weaker students not allowed to take the exam. (11.5 s.2, 4)
- Recall bias: breast cancer patients report high-fat diet more, likely selective memory. (11.5 s.3)
- 20 groups studying a non-existent effect: on average one gets p < 0.05 and publishes. (11.5 s.5)
- Media headline "going to university increases brain tumour risk": study of 4M Swedes, risk +19% (95% CI 7-33%), but correlation only, confounders (alcohol) not studied, educated men seek care more, absolute risk 1/600 vs 1/500. (11.5 s.6-8) Lesson: significance is not importance.
- P-hacking forms: discarding "inappropriate" points; many tests without hiding/multiple-testing correction; stopping when significance reached. (11.6 s.2) Demo: "When I'm Sixty-Four" listeners "younger by 1.5 years" (p < 0.05, n = 20), done deliberately by adding questions and students one by one. (11.6 s.3-4)

## Quiz slides with answers
1. **Drugs A, B both significant; p = 0.0001 vs 0.000001. Which shortens more?** A: A, B: B, C: not enough data, D: don't know. **C** [stated on slide 11.2 s.4]. p-value is not effect size.
2. **Drug C shortens 10%, drug D 50% on average. Which more?** **C** [stated on 11.2 s.7]. Significance unknown; "which drug shortens more" is a general question, not about the tests done; the 50% effect might be from 10 people with p = 0.1. (Slide s.7 example has the roles swapped: C = 50% on 10 people, D = 10% on 10000; slide inconsistency, idea unchanged.)
3. **Drug E 50% (p = 0.00001), drug F 45% (p = 0.0001). Which more?** **C** [stated on 11.2 s.11]. Difference 50 vs 45 not tested for significance.
4. **Drug G, p = 0.14. Can we conclude G does not shorten recovery time?** A Yes, B No, C Don't know. **B (No)** [stated on 11.2 s.15]. Maybe an effect exists but not enough data to reject null.
5. Not a quiz (checked on image): 11.2 s.12 (explanatory) says if both A1 and A2 must be shown effective, give effect size and p-value for each; to show A2 faster than A1, a separate statistical test is needed. [stated on slide 12]
6. [mock exam] **Q8, which statements are true?** (a) p-value indicates the size of the observed effect; (b) p-value is the probability that the observed effects were produced by random chance alone; (c) p-value is the probability that the null hypothesis is true. **All three false.** (a) that is effect size (11.2 s.8). (b),(c) p-value is the probability (how unlikely) of data *given* the null hypothesis, not of the hypothesis or of "chance alone" (11.2 s.8). [stated in mock-exam feedback; consistent with 11.2 s.8]

## Likely exam questions
1. **Name the phases of CRISP-DM and what happens in each.** Model: Business understanding (goals, assess situation, translate to data mining objective, plan); Data understanding (collect, describe, explore, verify quality); Data preparation (select, clean, construct, integrate, format); Modelling (choose technique, test design, build, assess); Evaluation (evaluate results, review process, next steps); Deployment (plan deployment, monitoring and maintenance, final report, review). It is iterative, with back-and-forth.
2. **Drug X reduces recovery by 40% (p = 0.001), drug Y by 20% (p = 0.00001). Which is better?** Model: Cannot say. p-value tells how unlikely the data is under no effect, not how large the effect is. Y's effect is more certain, X's is larger in the tests; we need to test whether the difference 40% vs 20% is significant, and consider sample sizes.
3. **A test gives p = 0.2. Does the drug not work?** Model: No. We only failed to reject the null; the effect may exist but data was too little. 
4. **What does a p-value mean?** Model: assuming the null hypothesis, how unlikely data at least this extreme is. It is not the effect size, not the probability that the null is true, not the probability of "random chance alone". (Exact wording "at least as extreme" is [outside course material]; slide says "how unlikely is the data".)
5. **Flight instructors see praise is followed by worse and criticism by better flights. Conclusion?** Model: this is regression to the mean: extreme performance (very good/bad) is on average followed by closer-to-average performance regardless of feedback, so no evidence criticism works.
6. **Treatment B has 83% success, A 78%, but A better in both stone-size groups. Explain.** Model: Simpson's paradox. Stone size is a confounding factor: doctors gave A to large stones (harder) and B to small ones (easier), so pooled B looks better. Compare within groups.
7. **Ice cream sales correlate with drownings. What can you say?** Model [outside course material example, course logic]: correlation does not imply causation; likely common cause (hot weather), could be chance; to show causation run an experiment manipulating the presumed cause.
8. **Study shows people with feature X have more of disease Y (p<0.05). What do you check?** Model: confounders, reverse causation, multiple testing/p-hacking, selection bias, effect size and absolute risk, whether published only because significant.
9. **What is p-hacking? Give three forms.** Model: using improper methods to get significance. Discard inconvenient data, run many tests without hiding it/correction, stop collecting data when significance is reached.
10. **School A has better math average than School B; are students stronger?** Model: not necessarily; selection bias, e.g. weaker students not allowed to take exam at A.

## Explainer videos [outside course material]
- **CRISP-DM six phases**: [CRISP-Data Mining: The six Essential Steps](https://www.youtube.com/watch?v=zoymfOhPaSA) (Charles Ed).
- **Regression to the mean** (start here): [Regression Toward the Mean](https://www.youtube.com/watch?v=d_n6kiLZH4Q) (One Minute Economics, about 2 min). Longer, with the Kahneman pilot-training story: [The Regression to the Mean](https://www.youtube.com/watch?v=qz-P0QPBMvQ) (Soft Skills English). Also: [How We're Fooled By Statistics](https://www.youtube.com/watch?v=1tSqSMOyNFE) (Veritasium).
- **Confounding factors**: [Confounding Variables Explained](https://www.youtube.com/watch?v=Vj18Moo85YA) (Mirko von Hein); [Correlation Doesn't Equal Causation](https://www.youtube.com/watch?v=GtV-VYdNt_g) (Crash Course Statistics #8).
- **Simpson's paradox** (start here): [Simpson's Paradox](https://www.youtube.com/watch?v=ebEkn-BiW5k) (minutephysics). Same idea as the kidney-stone example on slide 11.4: the trend reverses when groups are combined.
- **Selection bias, sampling**: [Sampling Methods and Bias with Surveys](https://www.youtube.com/watch?v=Rf-fIpB4D50) (Crash Course Statistics #10).
- **P-hacking**: [p-hacking: What it is and how to avoid it](https://www.youtube.com/watch?v=HDCOUXE3HMM) (StatQuest); [P-Hacking](https://www.youtube.com/watch?v=Gx0fAjNHb1M) (Crash Course Statistics #30).
- **Publication bias, p-value vs effect size**: [Is Most Published Research Wrong?](https://www.youtube.com/watch?v=42QuXLucH3Q) (Veritasium).

## Links to other lectures
- Hypothesis testing, confidence intervals, and train/test evaluation (earlier lectures): Evaluation phase and p-values build on them. [link to other lecture notes not verified by me]
- Data exploration lectures (attribute checking, missing-value markers): reused in Data understanding.
- Multiple testing relates to Nicolas Cage spurious correlation and to p-hacking.

## Open questions
- Slides are 2023 versions; 2026 course may differ in emphasis (e.g. whether CRISP-DM slides still contain the clicker demo). Not verified.
- 11.1 s.59-63: resolved, diagrams viewed and summarised above.
- 11.2 s.12: resolved, plain explanation slide, no quiz (checked on image).
- Slide numbering: PDF page counts are larger than printed slide numbers (build-ups). I cite printed numbers.
- Slide 11.4 s.5: resolved, image confirms men 44% (8442), women 35% (4321).
- Slide 11.4 s.6 says the 6 majors are those where admission differed "statistically significantly"; the table does not support that for e.g. D (33% vs 35%). Slide wording looks imprecise; do not rely on it.
- Part 1 slide 7-8 are demo poll slides ("Is it a good idea to use clickers?"), not exam-style quiz.
- Slides do not define "null hypothesis" or "multiple testing correction" beyond what is cited.
