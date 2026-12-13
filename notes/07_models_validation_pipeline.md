# Lecture 07: Models, validation and the ML pipeline  (source: IDS_lecture_7 parts 2-9, 172 PDF pages = about 125 distinct slides)
**Priority:** Must-know   **Estimated study time:** 150 min

Citation format: (7.P s.N) = lecture 7, part P, slide number printed in the slide footer (PDF page numbers differ because of build-ups).
Parts present: 2 RF, 3 RF on images, 4 state of water, 5 linear classification + SVM, 6 under/overfitting, 7 tuning + CV, 8 pipeline, 9 imbalanced data. There is no part 1 (expected). Lecturer: Meelis Kull.

## One-paragraph summary
This lecture adds three more classifiers (random forest, nearest-center linear classifier, SVM) and then the **methodology** for using any classifier honestly: split off a test set, tune hyperparameters with a validation set or cross-validation, never reuse the test set, report test performance, and use a suitable measure (F-measure, not accuracy) when classes are imbalanced. It fits after decision trees and KNN (earlier ML lecture) and before the final "report your results" step of the data science pipeline.

## Key concepts and definitions
- **Random forest (RF)**: an ensemble (collection) of decision trees; each tree is grown on random subsets of the data and features; the trees' predictions are averaged for the final output. (7.2 s.5)
  - Easily confused with: a single deep tree. RF trains many different trees and combines them.
- **Bootstrapping**: each tree gets a random sample of the data **with replacement**, so some rows repeat and some are left out. (7.2 s.3)
- **Feature sampling**: for a split only a random subset of features is considered. (7.2 s.3)
  - Why: if all trees train on the same data they all look the same; diversity makes averaging useful. (7.2 s.2)
- **Why RF over one tree**: better generalization, higher accuracy, can work with missing values without imputation. (7.2 s.4)
- **Scale matters for distance-based methods (KNN)**: temperature (about 100) and pressure (about 1000) are on different scales, so pressure dominates Euclidean distance. Rescale both to [0,1] before KNN. (7.4 s.19-21)
- **Basic linear classifier (nearest center)**: step 1 find the centre of each class, step 2 predict the class of the nearest centre. Boundary is a straight line. (7.5 s.4-5)
- **Separating line / linearly separable**: a straight line (plane, hyperplane in many dimensions) with each class on one side. Classes are linearly separable if such a line exists. (7.5 s.11, 23)
- **Margin**: distance from the line to the closest instance. (7.5 s.14)
- **SVM objective**: find the separating line with **maximal margin**. Alternative view: centre of the widest strip separating the classes. (7.5 s.15-18)
- **Support vectors**: the instances that stop the strip from being wider; all at the same distance from the line, equal to the margin. (7.5 s.19-20)
- **Soft-margin SVM**: for non-separable classes, allow some points to violate the constraint. Parameter **C**: high C = strict, fewer violations; low C = lenient, more violations. (7.5 s.23)
- **Kernel SVM**: map points non-linearly into a higher-dimensional space where they become linearly separable. (7.5 s.29)
  - Linear kernel: new features = original features. Polynomial kernel: all polynomials of features up to some degree. RBF kernel: infinite-dimensional feature space (not explained), intuition: relates to Euclidean distances to training instances. Kernels can be combined. (7.5 s.30)
  - In practice "SVM" means **kernel soft-margin SVM** (real boundaries are non-linear and data are noisy). (7.5 s.34)
- **Underfitting / overfitting**: too simple model vs. too complex model. Too simple: not a good fit even on training data. Overfit: fits noise. (7.6 s.8-9)
- **Test error vs training error**: test error is almost always higher. Training data contain signal + noise and the model fits both; test data have the same signal but different, unpredictable noise. (7.6 s.10)
- **Fold**: sub-dataset (training fold, test fold). (7.6 s.11)
- **Hyperparameter**: setting of the learning algorithm chosen before training [definition wording outside course material; slide 7.7 s.3 only gives the table]. Table (7.7 s.3):

| Algorithm | Hyperparameters |
|---|---|
| KNN | K (1..100), distance measure |
| Decision tree | metric (gini, information gain), stopping criteria |
| Random forest | as tree + number of trees (prefer more trees if you can afford the computation) |
| SVM | C (1e-5 .. 1e5) and kernel parameters |

- **Validation data**: part of the training data used for tuning and performance evaluation of candidate models. **Test data**: used once ("one shot evaluation of trained model"). (7.7 s.5-16)
- **Cross-validation (CV)**: repeated train/validate splits on the training data, average of validation scores used to pick the best hyperparameters. (7.7 s.18-30)
- **Confusion matrix** (= contingency table): TP, FN (Type II error), FP (Type I error), TN. Pos = TP+FN (actual yes), Neg = FP+TN, PPos = TP+FP (predicted yes), PNeg. (7.9 s.7)
- **Imbalanced data**: one class is rare (e.g. 8% vs 92%). Examples: internet search (few relevant pages), medical diagnosis (few disease cases). (7.9 s.3-6)

## Methods / algorithms (by hand)

### 1. Random forest: training and voting (7.3 s.2-13)
Training (repeat N times): (a) randomly discard some rows, (b) randomly discard some columns, (c) build a decision tree on the remaining data. Keep all N trees.
Prediction for a new instance: run it through every tree, collect predictions, take the average / majority.
- Worked example (slides 7.3 s.9-13): trees give 6, 3, 6, so 2/3 = 66.7% for class 6, predicted label **6**.
- Worked example, quiz: all pixels #213, #214, #216 = 222. Tree 1: #213 > 163, then #216 > 0, so 3. Tree 2: #213 > 163, so 6. Tree 3: #214 <= 253, so 3. Votes 3, 6, 3 gives **3**.
- Two trees disagreeing: prediction is random (tie) (7.4 s.13). Odd number of trees avoids ties [outside course material].
- Visual behaviour on the toy data: 1 tree gives a blocky boundary; more trees (2, 3, 5, 20, 100) give a smoother, more stable boundary. (7.4 s.12-17)
- Strengths: accuracy, generalization, tolerates missing values. Weakness: slides give none (cost: more trees = more computation, 7.7 s.3).

### 2. Decision tree depth on the toy data (7.4 s.5-11)
Depth 1 = one horizontal cut, misclassifies 10 instances [stated 7.4 s.7]. Depth 2, 3, 4, 5 add more axis-parallel cuts and carve out small islands (shown by slides; lecture does not state a verdict here, but it motivates over/underfitting).

### 3. KNN and scaling (7.4 s.18-27)
Steps: (1) rescale features to [0,1]; (2) compute Euclidean distances to all training points; (3) take the K nearest; (4) majority class.
- Slide example (7.4 s.19): query (101.0 C, 1006 hPa). Distance to the (100.6 C, 1008 hPa) gas point = sqrt(0.4^2 + 2^2) = **2.04**; to the (99.5 C, 1006 hPa) liquid point = **1.50**. The liquid point looks closer only because pressure has a large numeric range.
- Rescale to [0,1] formula: (x - min)/(max - min) [outside course material; slide only says "rescale both to the range [0,1]"].
- K=1 unscaled: jagged, noisy boundary. K=1,2,3,5 scaled: increasingly smooth. K=100: predicts all gas (7.4 s.27). Small K is complex (overfits), huge K is too simple (underfits) [derived from plots].

### 4. Linear classifier and SVM (7.5)
- Nearest-centre classifier: centres of both classes, boundary between them. Fast and simple. Its line (7.5 s.5) is not the same as the SVM line (7.5 s.7); that it may fail to separate separable classes is [outside course material].
- SVM by hand, tiny example (own numbers, [illustrative]): 1 feature after rescaling, class A at 0.1 and 0.3, class B at 0.8 and 0.9. A "line" is a threshold t. Margin(t) = min distance from t to the nearest point. t=0.5: min(0.2, 0.3) = 0.2. t=0.55: min(0.25, 0.25) = **0.25**, which is the maximum. Support vectors: 0.3 and 0.8. The best line is in the middle of the widest gap, and only support vectors determine it.
- Dimension view: 2 features, line; 3 features, plane; many features, hyperplane. (7.5 s.22)
- Not linearly separable: use soft margin (C). Non-linear boundary (e.g. real boiling-point curve on ranges 50-150 C, 0-3000 hPa): linear SVM has low accuracy, polynomial kernel degree 2 recovers the curve (7.5 s.24-32).
- Assumptions/limits: the lecture treats SVM as a classifier (see mock Q5 below: SVM classifier is "not appropriate" for predicting a numeric price).

### 5. Train / validation / test and tuning (7.7)
Wrong way (7.7 s.4): try many hyperparameter combinations, pick the one with lowest **test** error, report that test error. Too optimistic, because the test set was used for tuning (e.g. "SVM poly degree 4, C=42, test error 3%").
Right way (7.7 s.5):
1. Split training data into training + validation (e.g. 80+20).
2. Train a model for many hyperparameter combinations.
3. Pick the combination with lowest error on validation data.
4. Find the test error of that best combination.
5. Report the best combination with its test error.
Picture: whole data 100% = Training 60% (fit initial model) + Validation 20% (parameter tuning and performance evaluation) + Testing 20% (one-shot evaluation of trained model). (7.7 s.6-16)

### 6. Cross-validation (7.7 s.18-30) (steps with the slide's numbers)
1. Hold out Test 20%; the other 80% is the training data. (Test is not touched.)
2. Split the training data into 4 equal folds (20% each).
3. For each fold: train on the other 3 folds (60% of all data), validate on this fold. Slide scores: 0.75, 0.85, 0.91, 0.68.
4. Average the validation scores. Slide says MEAN = 0.75 (confirmed from the image; arithmetic gives 0.7975, so a slide typo; see Open questions).
5. Repeat for each hyperparameter setting. Choose the best based on this estimate, then apply it to the test set. (7.7 s.30)
Number of folds in general: not stated beyond this 4-fold example.

### 7. Evaluation measures (7.9 s.7-12), formulas and worked example
| Measure | Formula | Slide example (TP=10, FN=10, FP=30, TN=50) |
|---|---|---|
| Accuracy | (TP+TN)/Total | 60/100 = 0.60 |
| Precision | TP/PPos = TP/(TP+FP) | 10/40 = 0.25 |
| Recall | TP/Pos = TP/(TP+FN) | 10/20 = 0.50 |
| F-measure | 2 / (1/Precision + 1/Recall) (harmonic mean) | 2/(4+2) = 0.33... see Open questions |
Note: the slide prints F = 2/(1/0.25 + 1/0.50) = **0.40** (7.9 s.12), but 1/0.25 + 1/0.50 = 6 and 2/6 = 0.333. Flagged in Open questions.
- Majority-class classifier on 8%/92% data: accuracy 92%, but F-measure = 0 (TP = 0). For imbalanced data, maximizing F-measure is typically better than maximizing accuracy. (7.9 s.5, 12)

### 8. Handling imbalanced data (7.9 s.13-25)
| Technique | What | Drawback (as on slides) |
|---|---|---|
| Undersampling | remove many instances of the dominant class to roughly balance (8/92 becomes 40/60) | we lose a lot of data |
| Oversampling | make multiple copies of smaller class instances (slide prints 8/92 becomes 23/73; the two numbers sum to 96, a slide typo) | does not always help |
| Augmentation | make new, slightly different instances (images: shifting, rotation, noise) | not so easy for other data domains |
| Adequate performance estimate | e.g. F-measure instead of accuracy | |

## Decision rules and checklists
- **ML pipeline order (7.8 s.1-13)**: Raw data, Preprocessing, Feature extraction, Split into train and test (test set goes into the "safe", not touched), Choose a model, Find best parameters using CV, Train the model on the whole training set, Evaluate final model on the test set, Report your results.
- Slide 7.8 s.13 marks a "Problem": going back from the test result to "Choose a model". [Interpretation, label only says "Problem"]: if you change the model after seeing test results, the test set is no longer independent, so the reported performance is optimistic.
- Reporting rule: always report accuracy on the **test set**, never on training data. (7.6 s.11)
- Typical train/test splits: 50/50, 67/33, 80/20, others depending on data. (7.6 s.11)
- Error-vs-complexity plot (7.6 s.12): training error falls steadily; test error falls, reaches a minimum ("just right"), then rises (overfitting). Left of the minimum = underfitting.
- Overfitting check: test error much worse than training error. Right complexity: simpler models have higher train and test error; more complex models raise test error (training error may still fall). (7.6 s.13)
- If you see a class ratio like 8/92: do not trust accuracy; compute the confusion matrix, precision, recall, F-measure; consider under/oversampling or augmentation.
- If classes are not linearly separable or the boundary is curved: use soft margin and/or a kernel (polynomial, RBF), not a plain linear one.
- If features have different ranges and you use distance (KNN, RBF intuition): rescale first. [RBF part is derived from the slide intuition "relates to Euclidean distances"]
- Which tuned numbers? Hyperparameters (table above). Tune them on validation data / CV, never on test data.

## Pitfalls and traps
- Tuning on the test set, then reporting that same test error: optimistic (7.7 s.4). Also for validation: the validation score of the winning combination is optimistic as an estimate of unseen-data performance [mock exam Q4].
- High accuracy on imbalanced data (92% by always predicting the majority).
- Confusing precision (denominator = predicted positives) with recall (denominator = actual positives).
- Believing a complicated model with perfect training fit is best (7.6 s.2-8).
- Forgetting scale in KNN (7.4 s.20).
- Thinking SVM margin is computed to all points: it is the **closest** instance; only support vectors matter.
- Oversampling by pure copies "does not always help" (7.9 s.20).
- Type I error = FP, Type II error = FN (7.9 s.7).
- Easily confused: CV aim. Slide answer is "optimising hyperparameters" (7.7 s.32), not "learning better models".

## Quiz slides with answers
1. **RF vote** (7.3 s.14-15). Q: "What would random forest predict if pixels #213, #214, #216 all have value 222?" A. 3  B. 6  C. Randomly 3 or 6  D. Not enough info  E. Not sure. **Answer A (3)** [stated on slide 15, green tick]. Reason: trees vote 3, 6, 3 (see algorithm 1).
2. **Depth-1 tree errors** (7.4 s.6-7). Q: "How many instances does decision tree with depth 1 classify incorrectly?" Options A 0, B 2, C 8, D 10, E about half, F almost all, G not sure. **Answer D (10)** [stated on slide 7, green tick; tick confirmed from the image]. The plot shows the single cut at about 99.85 C with roughly 10 points on the wrong side (a few red points just below, a few blue just above); exact count not re-counted, trust the slide.
3. **Aim of CV** (7.7 s.31-32). Options A learning better models, B evaluating the models, C optimising hyperparameters of learning algorithms, D not sure. **Answer C** [stated on slide 32, green tick]. Note: CV also gives a performance estimate; the lecturer's intended answer is C (see Open questions).
4. **[mock exam] Q4** (exam_part1.md). Grid search over RF hyperparameters picks the highest **validation** accuracy; that validation accuracy is reported. Effect? **Overestimates** accuracy on unseen data [stated in mock feedback]. Reason: the same validation data were used for model selection and evaluation, so the winner is partly the luckiest one; evaluate on an independent test set. Matches 7.7 s.4-5 (the same mistake with a test set) and the pipeline 7.8.
5. **[mock exam] Q3** (partly L7). 2000 numeric features, linear regression overfits. Can these help? Increasing polynomial degree: **No** (more complexity = more overfitting, 7.6 s.9, 13) [derived from L7, stated in mock feedback]. Ridge regression: Yes (regularization) and PCA: Yes (fewer features) [stated in mock feedback]; ridge/PCA are not in L7 slides [outside L7]. K-means: No.
6. **[mock exam] Q5** (partly L7). Predict numerical land sale price. RBF-kernel SVM **classifier** is "Not appropriate" [stated in mock feedback]; lecture 7 presents SVM only as a classifier.

## Likely exam questions (with model answers)
1. **Define random forest and the two sources of randomness.** An RF is an ensemble of decision trees. Each tree is trained on a bootstrap sample (random rows with replacement) and considers only a random subset of features when splitting. Predictions of all trees are averaged (majority vote) to give the output. Randomness makes trees different; averaging generalizes better than one tree.
2. **By hand: 3 trees predict 6, 3, 6 for an image. What does the forest predict and with what share?** Class 6, because 2 of 3 trees (66.7%) say 6.
3. **Distinguish training error and test error; how do you recognise overfitting?** Training error is measured on data used to fit; test error on unseen data. Test error is almost always higher because the model fits signal and noise on training data, but test noise is different. Overfitting: test error much worse than training error; with growing complexity test error rises while training error may keep falling.
4. **Explain the mistake in: "I tried 50 hyperparameter settings, picked the lowest test error (3%) and report 97% accuracy."** The test set was used for tuning, so 3% is optimistic. Correct: split the training data into training + validation (or use CV), pick hyperparameters on validation, then evaluate the single best model once on the untouched test set.
5. **By hand: 4-fold CV scores 0.75, 0.85, 0.91, 0.68. What is the CV estimate and what do you do with it?** Mean = (0.75+0.85+0.91+0.68)/4 = 0.7975 (about 0.80). The slide writes 0.75 (see Open questions). Compare means across hyperparameter settings, choose the best, train on all training data, apply once to the test set.
6. **What is the aim of cross-validation?** Optimising (choosing) hyperparameters of learning algorithms by getting a validation estimate that uses all training data, each fold validating once; it is not for tuning on the test set.
7. **Confusion matrix TP=10, FN=10, FP=30, TN=50: compute accuracy, precision, recall, F-measure.** Accuracy 60/100 = 0.60; precision 10/40 = 0.25; recall 10/20 = 0.50; F = harmonic mean = 2/(4+2) = 0.33 (slide prints 0.40, see Open questions).
8. **Why is accuracy bad for imbalanced data? What would you do?** Majority-class classifier gets 92% on 8/92 data but finds no positives (F-measure 0). Use F-measure (or precision/recall) for evaluation; rebalance training data with undersampling (lose data), oversampling (copies, may not help) or augmentation (new, slightly changed instances, e.g. shifting, rotating, noise images).
9. **What is an SVM? What are support vectors, margin and C?** SVM finds the separating hyperplane with the maximal margin (distance to the closest instance). Support vectors are the instances at exactly margin distance that fix the line. For non-separable data soft-margin SVM allows violations; high C = strict, low C = lenient.
10. **A class boundary is a circle. Which of: decision tree, random forest, linear SVM, polynomial (degree 2) SVM, RBF SVM can learn it?** Linear SVM cannot (a line cannot make a circle); polynomial degree 2 and RBF kernel can (map into higher dimension where separable); trees and forests approximate with axis-parallel boxes (HW: the answer given recognised RBF and degree-2 poly). More training points help.
11. **Why must you rescale before KNN?** Distances are dominated by the feature with the larger numeric range. In the toy data pressure (990-1030) dominates temperature (99-101), so a liquid point with pressure close to the query looks nearer (1.50) than a gas point (2.04). Rescale both to [0,1].
12. **Draw/describe the ML pipeline and where the test set is used.** Raw data, preprocessing, feature extraction, split train/test (test set locked away), choose model, find parameters with CV on training set, train on whole training set, evaluate once on the test set, report.

## Explainer videos [outside course material]
- **Bootstrapping (sampling with replacement)**: [Bootstrapping Main Ideas](https://www.youtube.com/watch?v=Xz0x-8-cgaQ) (StatQuest).
- **Random forest** (start here): [Random Forests Part 1 - Building, Using and Evaluating](https://www.youtube.com/watch?v=J4Wdy0Wc_xQ) (StatQuest).
- **SVM, margin, support vectors, soft margin** (start here): [Support Vector Machines Part 1: Main Ideas](https://www.youtube.com/watch?v=efR1C6CvhmE) (StatQuest).
- **Kernel trick (higher-dimensional mapping)**: [Support Vector Machines Part 2: The Polynomial Kernel](https://www.youtube.com/watch?v=Toet3EiSFcM) (StatQuest). Optional; the course only needs the idea (7.5 s.29).
- **Underfitting / overfitting**: [Machine Learning Fundamentals: Bias and Variance](https://www.youtube.com/watch?v=EuBBz3bI-aA) (StatQuest).
- **Cross-validation**: [Machine Learning Fundamentals: Cross Validation](https://www.youtube.com/watch?v=fSytzGwwBVw) (StatQuest).
- **Confusion matrix**: [Machine Learning Fundamentals: The Confusion Matrix](https://www.youtube.com/watch?v=Kdsp6soqA7o) (StatQuest).
- **Precision, recall, F1**: [Model Evaluation Metrics Explained](https://www.youtube.com/watch?v=pj2acjpCaUQ) (Naive Statistician). Has a worked numeric example (spam filter) you can redo by hand.
- **Imbalanced data**: [Imbalanced Data Explained](https://www.youtube.com/watch?v=0rjHbIX391A) (Visually Simple). Covers over/undersampling, SMOTE, class weights and "only resample the training data". It goes beyond the course (focal loss etc.); stop after the resampling part.

## Links to other lectures
- Builds on: decision trees and KNN (earlier ML lecture), attribute scaling/types (L2), evaluation basics.
- Leads to: later models with regularization (ridge) and PCA appear in the mock exam but are not covered in L7 slides.
- HW05 (Machine Learning II) Task 1 = confusion matrix measures (7.9), Task 2 = RF on imbalanced data + undersampling (7.2, 7.9), Task 3 = compare tree, RF, linear/poly/RBF SVM on circle data (7.2, 7.5). Concept-level takeaways above.

## Open questions
1. **CV mean (7.7 s.29-30):** slide states MEAN(0.75, 0.85, 0.91, 0.68) = 0.75, but the arithmetic mean is 0.7975. Confirmed from the slide image (blue box, 7.7 s.30). Slide error; 0.7975 is used in answers.
2. **F-measure example (7.9 s.12):** slide prints 0.40 for precision 0.25 and recall 0.50. Harmonic mean = 2/(1/0.25+1/0.50) = 0.333. Confirmed from the slide image: 0.40 is printed, and the formula shown is the harmonic mean, so 0.333 is correct; slide typo. In the exam write the formula and 0.33.
3. **Part 2 vs part 3 on feature sampling:** part 2 says features are sampled "for each decision/split", part 3 shows "randomly discard some rows and columns" once per tree (7.3 s.4-5). Course text is ambiguous (simplified in part 3); in exam answers say "random subset of rows (bootstrap) and random subset of features" and mention features are chosen for splits.
4. **Quiz CV aim (7.7 s.32):** the ticked answer is C; option B "evaluating the models" is also arguably true. Follow the lecturer's tick (C confirmed from the image: only C is ticked).
5. **Slide 7.4 s.7 count of 10 errors** tick on D confirmed from the image; plot roughly consistent with about 10 misclassified points, not exactly counted. Treat as stated.
6. **Slide 7.8 s.13 "Problem" arrow** has no explanatory text. Image confirms: a dotted arrow labelled "Problem" goes from "Evaluate final model on the test set" back up to "Choose a model". My interpretation is marked above.
7. **Slide 7.7 s.5 vs s.6-16**: step 4 says "test error of the best combination" while the figure shows a separate 60/20/20 split; consistent if the test set is carved off first. Number of CV folds in general is not stated.
8. **HW05 mapping to L7 is a guess:** the notebook says "The 2026 lecture number is lecture 06" ("Machine Learning II"), while these PDFs are named lecture 7. Content matches well, but unconfirmed.
9. **HW05 solution cells contain apparent errors** (it is the student's file): the recall formula is written as TP/(TP+FP) and the accuracy formula as (TN+TN)/...; with the given tables (A: TP=68, FN=65, FP=32, TN=35; B: TP=53, FN=22, FP=47, TN=78) precision and recall values are swapped (correct: A precision 0.68, recall 0.511; B precision 0.53, recall 0.707) and the conclusion "A favours recall" should be "B favours recall, A favours precision". Also the test set counts in cell 39 (test 1: 237 negative/125 positive, test 2: 13 negative/125 positive) look inconsistent with the answer text (13 positives in test 1; 125/125 in test 2); probably swapped labels. Not corrected in the file.
10. **Ridge regression and PCA** (mock Q3) are not in L7; check which lecture covers them.
