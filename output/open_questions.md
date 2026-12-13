# Open questions for you to review

Collected from the "Open questions" sections of all 10 notes, after the Phase 3 review. Resolved items are not listed. Each item says who can settle it.

## A. Needs your action (your own files or the course)
1. **HW03 task 4b (K-means) in your notebook is wrong.** Correct result: A = {P1, P2}, B = {P3, P4}, C = {P5, P6} (P2 is 1 from A, 1.37 from B). Redo by hand. [L5]
2. **HW05 notebook errors:** recall written as TP/(TP+FP); accuracy as (TN+TN)/...; precision and recall for A and B swapped (correct: A precision 0.68, recall 0.511; B precision 0.53, recall 0.707, so B favours recall, A precision); test-set counts look inconsistent (probably swapped labels). [L7]
3. **HW05 numbering:** the notebook says "2026 lecture number is lecture 06 (Machine Learning II)" while the PDFs are lecture 7. Content matches L7, mapping unconfirmed. [L7]
4. **Mock exam:** you have not answered it, so `weak_spots.md` has no entries yet. Do the 9 questions closed-book and tell me your answers.

## B. Ask the lecturer / check the course page or practice sessions
5. **F-measure, MAE, R^2** are not defined in any lecture part or notebook, but mock Q2 uses F-measure and MAE. Definitions in notes are [outside course material]. [L8]
6. **Neural-network overfitting remedies, ReLU, epochs, regularisation** are absent from the L9 slides but the homework and mock part 2 use them. The video may cover them. [L9]
7. **Which variance formula does the exam expect (n or n-1)?** L2 uses n, L10 uses n-1 for samples. [L2, L10]
8. **Scope/dates:** L8 part 4 footer says "Autumn 2022"; L11 and L12 are 2023 slides. Check the 2026 course page for changes (e.g. GDPR slide is from a blog, not legal text). [L8, L11, L12]
9. **Exam depth:** by-hand k-anonymity computation (L12)? C4.5 details (L6)? PCA coordinate computation (not taught: no centring or normalisation explained) (L5)?

## C. Ambiguities in the slides (the note says what to do)
10. **2.1 s.39 quantiles quiz:** ticked answer "Ordinal" although numeric attributes also have quantiles (s.42). Follow the tick in a quiz, but know quantiles need at least an order. [L2]
11. **2.1 s.10, 12, 14-17 quizzes** (name, phone, salary, date of birth, grade, temperature) show no tick; answers derived from the s.18 table. [L2]
12. **3: s.38-39** (bars vs line) and **s.44** ("weight of a person" as amount) have no stated answer. s.35 "what graphical attribute is used for intelligence?" has no answer either. [L3]
13. **5.2 s.56:** K = sqrt(n/2), n not defined (assumed number of instances). Average linkage and "fuzzy vs non-fuzzy" are named without definitions. 5.1 s.32-33 (CO2 vs noise) has no explanatory text. [L5]
14. **5.3:** PC1 described as "minimising the distance from points to the vector" (equivalent to maximising variance [outside course material]); PCA on Iris run on unscaled data (s.71). [L5]
15. **6.4 s.70-72** "which tree to believe": answer RPHAY is derived from s.72. **6.5** kNN tie result is implementation-dependent. No Euclidean formula on slides. No parent Gini or Gini gain, only average Gini. [L6]
16. **7.3 vs 7.2** feature sampling (per split vs per tree): exam wording "bootstrap sample of rows plus random subset of features chosen for splits". CV quiz option B is arguably also true; follow tick C. Number of CV folds not stated. [L7]
17. **8.5 s.16/23** "Lasso lambda=1" listed twice (second is presumably the CV-tuned value); intercept penalty and ROC ties not stated. [L8]
18. **9.2 s.5-7 and s.20-35, s.46-48** were checked from text only, not images (no contradiction found). 9.3 s.16 shows labelled/unlabelled data but names no setting. [L9]
19. **10.1 s.3:** article's "max error 2.9% at N=973" is below the p = 0.5 worst case 3.14% (matches if p is the party's own share). The 1.96 and the N ~ 38,400 step are [outside course material]. [L10]
20. **11.4 s.6** "statistically significantly" claim unsupported by the table; **11.2 s.7** drug roles swapped in the example. Slide numbers cited are printed numbers (PDF pages differ because of build-ups). [L11]
21. **12:** t-closeness is named, never defined (learn the name only); Tweet JSON slide is deprecated; "wrapper" has only a diagram, no text definition; 12.2 s.4 uses OLTP non-standardly. [L12]
22. **HW digits** use sklearn's 8x8 digits, not the lecture's 28x28 MNIST. [L6]

## D. Not verified by anyone
- HW09 simulation figures (40,000 / 41,000 / 43,000 samples); permutation-test simulated probabilities on slides (not re-simulated).
- 6.4 s.31-32 (H, A, R trees equivalent) and 6.7 s.4 were not rendered.
- 11.1 clicker demo slides s.9-41 not read in detail (not exam-style).
