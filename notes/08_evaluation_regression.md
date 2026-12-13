# Lecture 08: Evaluation (TPR/FPR, ROC) and regression  (source: IDS_lecture_8_part_1 ... part_5, 9+58+17+29+30 slides)
**Priority:** Must-know   **Estimated study time:** 90 min

Slide refs: (8.1 s.N) = part 1 slide N, etc. Lecturer: Meelis Kull. Part 4 footer says "Autumn 2022"; content taken as in scope.

## One-paragraph summary
Classifiers that output only a label fix one balance between true and false positives. Scoring classifiers let you pick a **threshold**, and the **ROC curve** shows every TPR/FPR trade-off (8.1, 8.2). The second half moves from classification to **regression** (numeric label, 8.3): simple and multivariate linear regression fitted by least squares (8.4), overfitting when features are many and data few, fixed by **regularisation** (Lasso/Ridge) and tuning lambda by cross-validation, plus non-linear features, assumptions, interpolation vs extrapolation (8.5). Pipeline fit: evaluation step after modelling; links to overfitting/validation lectures.

## Key concepts and definitions
- **Imbalanced task**: few positives, many negatives (web search, disease diagnosis). Costs of FP and FN are often also imbalanced. (8.1 s.2-3)
- **Confusion matrix**: rows = actual, columns = predicted. TP, FN (Type II error), FP (Type I error), TN. Pos = TP+FN, Neg = FP+TN, PPos = TP+FP, PNeg = FN+TN. (8.1 s.4)
- **Accuracy** = (TP+TN)/Total. **Precision** = TP/PPos. **Recall = TPR** = TP/Pos. **FPR** = FP/Neg = FP/(FP+TN). (8.1 s.4-5)
  - Easily confused: precision divides by *predicted* positives, recall/TPR by *actual* positives, FPR by *actual* negatives.
- **Scoring classifier**: outputs a score, higher = more likely positive. Threshold picks the TPR/FPR balance. A label-only classifier cannot change its balance without retraining. (8.1 s.6)
  - KNN: share of positive neighbours. SVM: signed distance to boundary. DT: share of positives in the leaf. RF: share of trees voting positive. (8.2 s.3)
- **ROC (Receiver Operating Characteristic)** curve: TPR (y) vs FPR (x) over all thresholds. Origin: WWII radar analysis. (8.2 s.33, 38)
- **AUC** = area under the ROC curve. **0.5 = random guess, 1 = perfect.** (8.2 s.34-35)
- **Regression**: like classification (training data with known labels, predict for test data) but the label is **numeric**. (8.3 s.4-6)
- **Linear regression model** y = alpha + beta*x + eps. alpha = intercept (bias, mean of y when x=0); beta = slope/coefficient/weight (output change per +1 input); eps = noise/error term/residual, what x cannot predict. y = output/dependent variable/response; x = input/independent variable/feature/explanatory variable. (8.4 s.8-9)
- **Residual** = y_i - yhat_i (actual minus predicted). (8.4 s.12, e.g. -6.01 for one car)
- **OLS** (ordinary least squares): choose the line minimising the sum (equivalently mean) of squared residuals. (8.4 s.16-17)
- **MSE** = (1/N) * sum (y_i - yhat_i)^2. (8.4 s.17)
- **Regularisation**: minimise Error + lambda * Complexity. Higher lambda = simpler model, lower lambda = more accurate on training data. (8.5 s.7)
- **Lasso** complexity ||beta||_1 = sum |beta_i|. Sets many coefficients to exactly 0 = feature selection. **Ridge** complexity ||beta||_2^2 = sum beta_i^2. Keeps all coefficients but shrinks them. (8.5 s.8)
- **Linear model** = linear in the *parameters*, not the features. (8.5 s.20)
- **Interpolation** = predict inside the training-data region. **Extrapolation** = outside it; generally very high errors. (8.5 s.28)

## Methods / algorithms

### 1. Confusion-matrix measures by hand (8.1 s.4-5)
Example from slide: TP=10, FN=10, FP=30, TN=50 (Pos=20, Neg=80, PPos=40, Total=100).
- Accuracy = 60/100 = 0.60. Precision = 10/40 = 0.25. Recall = TPR = 10/20 = 0.50. FPR = 30/80 = 0.375 (slide shows 0.37).
- Accuracy looks fine (0.60) while precision is poor: typical of imbalanced data.
- F-measure is **not defined in the lecture slides**. [outside course material] F1 = 2PR/(P+R) = 2*0.25*0.5/0.75 = 0.33; it combines precision and recall for classification.

### 2. ROC curve, method A: threshold sweep (8.2 s.7-33)
Steps: (1) sort instances by score descending; (2) for each threshold t, predict positive if score >= t; (3) compute TPR = TP/P, FPR = FP/N; (4) plot points, join them.
Example: labels (1,0,1,0,1), scores (0.6,0.2,0.7,0.5,0.4) -> sorted: scores (0.7,0.6,0.5,0.4,0.2), labels (1,1,0,1,0). P=3, N=2.

| threshold | TPR | FPR |
|---|---|---|
| >=0.7 | 1/3 | 0 |
| >=0.6 | 2/3 | 0 |
| >=0.5 | 2/3 | 1/2 (0.5 is a negative: false positive) |
| >=0.4 | 3/3 | 1/2 |
| >=0.2 | 3/3 | 2/2 |

AUC = 0.83 (8.2 s.33 shows 0.83). Check: area = 1/2 * 2/3 + 1/2 * 1 = 1/3 + 1/2 = 5/6.

### 3. ROC curve, method B: walk on a grid (8.2 s.40-58)
Draw unit square with (#positives) marks on y and (#negatives) marks on x. Go through the **sorted-by-score true labels** one by one: **1 = go up one step, 0 = go right one step.** Labels (1,1,0,1,0): up, up, right, up, right. Same curve, same AUC = 0.83. Ties in scores are not discussed [see Open questions].

### 4. Simple linear regression by least squares (8.4 s.16-19)
Formulas (8.4 s.18): **beta = sum (x_i - xbar)(y_i - ybar) / sum (x_i - xbar)^2**, **alpha = ybar - beta*xbar**. (Come from setting dMSE/dalpha = dMSE/dbeta = 0.)
Tiny example (made up for practice): points (1,2),(2,3),(3,5). xbar=2, ybar=10/3. Numerator = (-1)(-4/3)+0+(1)(5/3)=3; denominator=1+0+1=2; beta=1.5; alpha=10/3-3=1/3. Predictions 1.83, 3.33, 4.83; residuals +0.17, -0.33, +0.17 (sum 0); MSE = (0.028+0.111+0.028)/3 = 0.056.
Lecture example: mpg = 38.8649 - 5.3792*wt. For wt=4.5 -> 38.8649 - 24.206 = 14.66 mpg. Each +1000 lbs lowers predicted mpg by 5.38. Intercept 38.86 (wt=0 is outside data, not meaningful).
Assumptions/weakness: see checklist below. Minimises squared residuals, so sensitive to large errors [outside course material].

### 5. Multivariate linear regression (8.4 s.22-25)
y = beta_0 + beta_1 x_1 + ... + beta_k x_k (linear combination of features, x a k-dimensional vector). MSE = (1/N)(y - yhat)^T(y - yhat); solved by derivative = 0 using matrices; matrix inverse is costly so **iterative methods (gradient descent)** are used in practice. No by-hand solving expected (matrix algebra only shown on slides).

### 6. Regularised regression (8.5 s.7-16)
Minimise MSE + lambda * (sum |beta_i|) (Lasso) or MSE + lambda * (sum beta_i^2) (Ridge).
By hand: for beta = (3, -2, 0): L1 = 3+2+0 = 5; squared L2 = 9+4+0 = 13. With lambda = 0.1 the penalty added to the training MSE is 0.5 (Lasso) or 1.3 (Ridge). The intercept is not mentioned in the penalty on the slides.
Choose lambda by cross-validation (8.5 s.13).

## Decision rules and checklists
- **Is the target numeric?** -> regression; MSE/MAE-type error measures. Is it a class? -> classification; accuracy/precision/recall/ROC.
- **Which error measure?** Predicted number vs actual number -> MSE (or RMSE/MAE). F-measure, accuracy, recall are classification measures. [mock exam Q2]
- **FP vs FN cost** differs -> do not just maximise accuracy; move the threshold along ROC. HW cost scenarios: cost = FP + 3*FN pushes the threshold low (high TPR, high FPR); cost = 3*FP + FN pushes it high (low TPR, low FPR). (HW06 T1.j)
- **Reading ROC:** curve near diagonal = random (AUC 0.5); bulging to top-left = good; AUC 1 = perfect. Top-right corner = predict everything positive (TPR=FPR=1); bottom-left = predict everything negative.
- **Many features, few training instances (e.g. 11 parameters, 16 instances)?** Expect overfitting: train MSE tiny, test MSE huge. Use regularisation. (8.4 s.26-28)
- **Want feature selection?** Lasso. **Keep all features but shrink?** Ridge.
- **Choosing lambda:** cross-validation, not training error.
- **Linear regression works well if** (8.5 s.26): linear relationship x-y; y normally distributed at each x; no heteroscedasticity (variance not systematically changing); independent, normal errors; no multicollinearity (features not correlated). In practice often violated, yet linear methods are still very competitive (8.5 s.27).
- **Categorical feature in regression:** turn into binary 0/1 indicator features (gradeIsA ... gradeIsF), then ordinary regression. ANOVA is the dedicated method. (8.5 s.25)
- **Non-linear curve needed?** Add transformed features x' = phi(x) (x^2, sqrt, log...); the model stays linear in parameters. (8.5 s.20-21)

## Pitfalls and traps
- A model can have a low training error and a terrible test error: multivariate fit train MSE 0.44 but test MSE 338. Always judge on test data. (8.4 s.26)
- Constant model (predict mean, mpg=20.737) is the baseline: train 36.6 / test 34.6.
- y = b0 + b1*x1 + b2^2*x2 is **not** linear model (parameter squared); y = b0 + b1*x1^2 + b2*x1 + b3*x2 **is**. (8.5 s.20)
- Higher polynomial degree = more complex model: increases overfitting (quadratic in wt: train 6.13, test 13.63 vs linear 9.53 / 12.18). (8.5 s.22-24)
- Higher lambda = simpler model; lambda too high underfits [implied: constant-like model, outside course material].
- Recall = TPR, but precision is not TPR. FPR is not 1 - precision.
- Lasso zeros ("." in output) mean the feature is excluded. Ridge never shows exact zeros in the examples. (8.5 s.10-12)
- Extrapolation (e.g. wt=4.5 when data mostly below) is risky. (8.3 s.15-16, 8.5 s.28)
- Slides 8.2 s.7 style trap: threshold ">= 0.7" includes 0.7. A tied or equal score counts as positive.
- Homework note: the default RF cutoff 0.5 was *not* best on test data; cutoff tuned on validation (0.54) gave slightly lower test accuracy (HW06 T1.l, student result 0.7025 vs 0.695). Tuned thresholds can overfit validation data.

## Quiz slides with answers
1. **Opossum/ondatra** (8.1 s.7-8). Positive class = opossum; network says "opossum" but it is an ondatra. Options A true positive, B true negative, C false positive, D false negative, E none, F not sure. **Answer: C, false positive** [stated on slide 8, tick]. Predicted positive, actually negative.
2. **TPR at threshold >= 0.7** (8.2 s.17-18). Labels (1,1,0,1,0), scores (0.7,0.6,0.5,0.4,0.2). Options 0, 1/5, 1/4, 1/3, 4/5, 1, 4/3. **Answer: 1/3** [stated on slide 21]. One of 3 positives found.
3. **FPR at threshold >= 0.7** (8.2 s.19-20). Options 0, 1/5, 1/4, 1/3, 1/2, 4/5, 1. **Answer: 0** [stated on slide 21: FPR = 0/(0+2)].
4. **Which line would you use for prediction?** (8.4 s.14). Three lines A (green, steepest), B (red), C (blue, lowest intercept ~36) through mpg vs wt points. No answer on slide. Slide 15 "We want to minimize residuals!" gives the criterion. **Answer: B (red)** [derived: B (red) is visually the same line as the fitted line on 8.4 s.12 (intercept 38.86, slope -5.38): starts ~40 at wt=0, ends ~8.5 at wt=5.5. A is steeper (starts ~43), C is flatter (starts ~36). Re-checked at higher resolution].
5. **[mock exam] Q2**: Predict students' exam score; which measures evaluate distance between predicted and actual scores? **MSE yes, MAE yes; F-measure, accuracy, recall no.** Reason: target is numeric; the latter are classification measures computed from TP/FP/TN/FN. (MAE not on slides, [outside course material]; MSE: 8.4 s.17.)
6. **[mock exam] Q3**: Linear regression with 2000 features, substantial overfitting. K-means: No. Increase polynomial degree: No (adds complexity). PCA: Yes (fewer features; PCA is from another lecture). **Ridge regression: Yes** (regularisation, 8.5 s.7-8, 16).
7. **[mock exam] Q5**: Predict numeric sale price of property. **Lasso: yes. Ridge: yes.** SVM classifier (RBF): no (classifier, discrete labels). DBSCAN-style density clustering: no. K-means: no (clustering, no label prediction).

## Likely exam questions
1. **Define TPR and FPR and say how they differ from precision.**
   Model answer: TPR (= recall) = TP/Pos, the share of actual positives found. FPR = FP/Neg, the share of actual negatives wrongly flagged. Precision = TP/PPos, the share of predicted positives that are correct. TPR and FPR use actual-class totals as denominators, precision uses predicted positives.
2. **Confusion matrix TP=10, FN=10, FP=30, TN=50. Compute accuracy, precision, recall, FPR.**
   Model answer: Total 100. Accuracy = (10+50)/100 = 0.60. Precision = 10/(10+30) = 0.25. Recall = 10/20 = 0.50. FPR = 30/80 = 0.375.
3. **Labels (0,1,1,0,1), scores (0.2,0.9,0.6,0.5,0.3). Draw the ROC and find AUC.**
   Model answer: Sort by score: 0.9(1), 0.6(1), 0.5(0), 0.3(1), 0.2(0) -> labels 1,1,0,1,0, P=3, N=2. Walk: up, up, right, up, right. Points (0,0),(0,1/3),(0,2/3),(1/2,2/3),(1/2,1),(1,1). AUC = 2/3*1/2 + 1*1/2 = 5/6 = 0.83.
4. **What does AUC = 0.5 mean? AUC = 1?**
   Model answer: 0.5 = random guessing (diagonal). 1 = perfect classification (all positives scored above all negatives).
5. **Why use scores and a threshold rather than a hard-label classifier? When would you move the threshold?**
   Model answer: A hard-label classifier has one fixed TPR/FPR balance that cannot change without relearning. A score lets us choose the threshold to trade TPR against FPR. If FNs are costlier (disease screening) lower the threshold; if FPs are costlier raise it.
6. **A car dataset: fitted line mpg = 38.86 - 5.38 wt. Interpret the coefficients and predict for wt=3.**
   Model answer: Slope -5.38: each extra 1000 lbs lowers predicted mpg by 5.38. Intercept 38.86 = predicted mpg at wt=0 (outside the data, not physically meaningful). wt=3: 38.86 - 16.14 = 22.72 mpg (within data range = interpolation).
7. **Compute the least-squares line for (1,2),(2,3),(3,5).**
   Model answer: xbar=2, ybar=10/3. beta = [(-1)(-4/3)+0+(1)(5/3)]/[1+0+1] = 3/2 = 1.5. alpha = 10/3 - 1.5*2 = 1/3. Line y = 1/3 + 1.5x.
8. **Multivariate model: train MSE 0.44, test MSE 338. Diagnose and fix.**
   Model answer: Severe overfitting: 11 parameters learned from 16 instances; OLS fits the noise and does not notice. Fix with regularisation (Lasso/Ridge, lambda chosen by cross-validation), fewer features, or more data. Lasso lambda=1 gave test MSE 7.49, Ridge lambda=12.6 gave 6.51 (8.5 s.16); Ridge lambda=1 only 11.25, so lambda must be tuned.
9. **Lasso vs Ridge?**
   Model answer: Both minimise Error + lambda*Complexity. Lasso penalty sum|beta| drives many coefficients to exactly 0 (feature selection). Ridge penalty sum beta^2 shrinks all coefficients but keeps them non-zero. Higher lambda = simpler model; choose lambda by cross-validation.
10. **Is y = b0 + b1*x1^3 + b2*sqrt(x2) a linear model? And y = b0 + b1*x1 + b2^2*x2?**
   Model answer: First yes: linear in the parameters, features may be transformed (x' = phi(x)). Second no: b2 appears squared. Note that adding polynomial terms raises complexity and risk of overfitting.
11. **Which measure evaluates a numeric price prediction: F-measure, MAE, MSE, recall?** MSE and MAE; the other two are for classifiers. [mock exam Q2]
12. **Why is extrapolation dangerous?** All training data lie on one side of the test point, so errors are generally very high; interpolation is safer (8.5 s.28).

## Explainer videos [outside course material]
- **TPR / FPR (sensitivity, specificity)**: [Sensitivity and Specificity](https://www.youtube.com/watch?v=vP06aMoz4v8) (StatQuest). Sensitivity = TPR; specificity = 1 - FPR.
- **ROC curve and AUC** (start here): [ROC and AUC, Clearly Explained](https://www.youtube.com/watch?v=4jRBRDbJemM) (StatQuest). Builds the curve by sweeping the threshold, like method A (8.2 s.7-33).
- **Simple linear regression / least squares** (start here): [Linear Regression, Clearly Explained](https://www.youtube.com/watch?v=7ArmBVF2dCs) (StatQuest).
- **Multivariate linear regression**: [Multiple Regression, Clearly Explained](https://www.youtube.com/watch?v=zITIFTsivN8) (StatQuest).
- **Regularised regression**: [Ridge (L2) Regression](https://www.youtube.com/watch?v=Q81RR3yKn30) and [Lasso (L1) Regression](https://www.youtube.com/watch?v=NGf0voTMlcs) (StatQuest).

## Links to other lectures
- Builds on: classification and model evaluation (confusion matrix, training/test split, overfitting, cross-validation), KNN/SVM/DT/RF scores from earlier ML lectures.
- Leads to: overfitting/regularisation theme (also PCA as feature reduction in mock exam Q3), model selection and cross-validation of hyperparameters.
- HW06: Task 1 ROC and cost-based thresholds, Task 2 MSE/RMSE of candidate lines (RMSE has the same units as the target), Task 3 Lasso/Ridge with tuned alpha (sklearn's alpha is the lecture's lambda [outside course material]).

## Open questions
- 8.4 s.14 quiz (A/B/C line choice): no answer on slides; B re-derived at higher resolution (matches the OLS line of s.12). Resolved as far as slides allow.
- F-measure, MAE, R^2 are **not defined** in any of the five lecture parts (text searched; also not in HW06 notebook text). Mock exam Q2 mentions F-measure/MAE, so keep the [outside course material] definitions. Check practice material. RMSE appears only in HW06 (sqrt of MSE).
- The PDF contains no formula for ROC ties (equal scores) or threshold selection; HW uses the unique score values as thresholds.
- 8.5 s.16/23 table lists "Lasso lambda=1" twice (rows: 6.745/7.494 and 6.7455/7.492). Slide 13 says first try lambda=1, then tune lambda by CV, so the second row is presumably the CV-tuned lambda (rounds to 1; slide typo or near-1 value). Ridge lambda=1 gives test MSE 11.25 (worse); CV Ridge lambda=12.6 gives 6.51. Exact CV-tuned Lasso lambda not stated.
- Whether the intercept is penalised is not stated on slides.
- 8.4 s.19-21: rechecked visually; s.20 is the 50% training-data table plus the multivariate teaser (coefficients on s.25: -127.773 + 10.298 cyl ... - 6.138 carb; s.20 shows rounded 6.13), s.21 is only an agenda slide. The 16 instances / 10 features / 11 parameters statement is on 8.4 s.28.
- Part 4 footer "Autumn 2022"; part 5 mentions Panopto videos in HW; confirm scope against the 2026 course page.
