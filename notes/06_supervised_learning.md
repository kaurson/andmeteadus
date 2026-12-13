# Lecture 06: Supervised learning (lenses example, terminology, majority class, decision trees, kNN, digits, curse of dimensionality)
(source: IDS_lecture_6 parts 1-7; 6.1 = part 1 etc., slides cited as "6.part s.N"; lecturer: Meelis Kull)
**Priority:** Must-know   **Estimated study time:** 120 min

## One-paragraph summary
First lecture on machine learning. Task: predict a **label** for a new instance from past instances where the label is known. Three predictors are built up from simplest to richer: **majority class classifier** (ignores features), **decision tree** (ID3, split on the feature with the highest information gain), and **K nearest neighbours** (find similar training instances). Last parts: kNN on image data (MNIST) and why high dimension hurts distance-based methods (**curse of dimensionality**). Pipeline position: after exploring/visualising data (L2-5), now we predict; later lectures (L7) add random forests, over/underfitting, cross-validation and evaluation.

## Key concepts and definitions
- **Label**: the attribute we want to predict (6.2 s.3). Column L ("Can use contact lenses") in the example.
  - **Categorical label** -> values are **classes**, predicting it = **classification**. **Numeric label** -> predicting it = **regression** (6.2 s.3).
- **Features**: attributes that are not labels and can be used for predicting; can be categorical or numeric (6.2 s.4).
- **Training instance**: row where the label value is known (6.2 s.5). **Training data** = all training instances (6.2 s.7).
- **Test instance**: row where the label is not known and we want to predict it (6.2 s.6). **Test data** = all test instances (6.2 s.8).
  - Easily confused with: a row with "???" label is *useless as training data* (no information about the optician's decision) (6.1 s.20).
- **Predictive model** = function: input = vector of feature values, output = value of the label (6.3 s.11).
- **Constant predictive model**: always outputs the same label; the majority class classifier is one (6.3 s.11).
- **Pure node**: all training instances in the node have the same class (6.4 s.39). Notation (N0,N1) = number of training instances with L=0 and L=1 (6.4 s.40).
- **Decision stump** = decision tree with 1 decision node (6.4 s.16).
- **Decision tree**: internal nodes test a feature, branches = feature values, leaves = predicted label (6.4 s.21).
- **Equivalent trees**: give the same prediction for every combination of feature values (6.4 s.27).
- **Neighbours** (kNN): the K training instances nearest to the test instance (6.5 s.8).
- **Hamming distance**: number of features with a different value between two instances (6.5 s.8).
- **Euclidean distance**: also named as a choice (6.5 s.8). **Manhattan** distance (sum of absolute differences, "city block") is used in the homework; digits slide uses the pixel-wise sum |Ai-Bi| (6.6 s.13).
- **Curse of dimensionality**: in high dimension, almost all data lie "in the corners" of the unit hypercube, and pairwise distances are very peaked (almost all close to the average) (6.7 s.3).
- Lenses dataset coding used in later slides: P=presbyopic, Y=young, H=hypermetrope (1) vs myope (0), A=astigmatic, R=reduced tear rate (1), L=can use lenses (6.1 s.4-10, 28). Slides 6.1 s.4 show 24 rows (all feature combinations): 12 labelled, 12 with label ???. Later parts (6.2-6.5) use the 12 labelled rows as training data and one unlabelled row, (P,Y,H,A,R)=(0,1,1,1,0), as test instance. Coding verified: the recomputed (N0,N1) counts for all five splits match the slides (6.4 s.75).
  - Course dataset is **categorical features, binary label**.

## Methods / algorithms

### 1. Majority class classifier (6.3)
- **Purpose**: baseline; predicts the more frequent class in training data, ignores features (6.3 s.10).
- **Steps**: (1) count labels in training data; (2) predict the class with the highest count for every test instance.
- **Worked example** (lenses): L=0: 8, L=1: 4 -> predict **L=0** for any instance (6.3 s.5-9).
- Weakness: same answer for everyone; no use of features. Strength: trivial reference to beat.

### 2. Decision stump / fixed feature order (6.4 s.6-16, 19-21)
- Take only the training rows that share the test instance's value of the feature(s), predict their majority class.
- **Worked example** (stump on R): R=0 -> (L=0,L=1) = (3,4) -> predict L=1; R=1 -> (5,0) -> predict L=0 (6.4 s.9, 12-16).
- Using A and R together gives 4 leaves (A,R combinations): A=0,R=0 -> L=1; the other three -> L=0 (6.4 s.19-21).
- **Problem with using all features as full lookup**: a test combination may have **no training instance with the same feature values**, so the majority is undefined (6.4 s.37).

### 3. Decision tree learning with fixed feature order (6.4 s.39-57)
Steps (order P,Y,H,A,R):
1. Start with root node (8,4) (8 with L=0, 4 with L=1).
2. Split by next feature in order. If a child is **pure**, stop and make it a leaf (P=1 -> (2,0) -> L=0).
3. Recurse on impure children with the next feature.
4. **If a split would give an empty branch (no training data), undo it** (6.4 s.51).
5. Leaf prediction = majority class of the node. Predict by following feature values down.
- Test instance P=0,Y=1,H=1,A=1,R=0: tree PYHAR predicts **L=1** (6.4 s.57).
- **Different order R,P,H,A,Y -> different tree, different prediction (L=0)** for the same instance (6.4 s.64).
- Test instance 2 (P=0,Y=0,H=0,A=1,R=1): PYHAR says L=1 from **1** training instance; RPHAY says L=0 from **5** instances (6.4 s.68). Slide 72 gives the lecturer's reasoning: pure nodes covered by more instances predict better; smaller trees are usually better; stop splitting small nodes (<10 or <20) even if not pure.

### 4. Choosing the order: purity measures and ID3 (6.4 s.73-86)
Good order = reach purity sooner = smaller tree. Choose the feature that increases purity the most.
- p = N1/(N0+N1).
- **Gini** = 2p(1-p) (6.4 s.77). **Average Gini after split** = (Size_left*Gini_left + Size_right*Gini_right)/(Size_left+Size_right) (6.4 s.80). Lower is better.
- **Entropy** E = -p log2 p - (1-p) log2(1-p) (6.4 s.81). **Information gain IG** = entropy before split minus the average (size-weighted) entropy after (6.4 s.83, 87).
- **ID3 (Iterative Dichotomizer 3)** (6.4 s.86): 1. start with a single node; 2. find the feature with the largest information gain; 3. split the node by it; 4. repeat recursively on subnodes.

**Worked example, root split of lenses data (8,4)** (slide numbers in 6.4 s.79-84):
- Root: p = 4/12 = 0.33; E(8,4) = -0.33 log2 0.33 - 0.67 log2 0.67 = **0.918** [computed by me from the slide formula; slide shows only child values].
- Split R: children R=0 (3,4), R=1 (5,0).
  - (3,4): p=4/7=0.57; E = 0.99; Gini = 2*0.57*0.43 = 0.49. (5,0): E=0, Gini=0.
  - Average entropy after = (7*0.99 + 5*0)/12 = 0.575. **IG = 0.918 - 0.575 = 0.34** (slide: IG=0.34).
  - AvgGini = (7*0.49 + 5*0)/12 = **0.29**.
- All five splits (slides 80, 84):

| Split | children (N0,N1) | AvgGini | IG |
|---|---|---|---|
| P | (6,4) (2,0) | 0.40 | 0.11 |
| Y | (6,2) (2,2) | 0.42 | 0.04 |
| H | (3,3) (5,1) | 0.39 | 0.09 |
| A | (4,3) (4,1) | 0.42 | 0.04 |
| **R** | (3,4) (5,0) | **0.29** | **0.34** |
- **Best split = R** (highest IG / lowest AvgGini) (6.4 s.84). Both criteria agree here.
- Tip for hand calculation: entropy table values to remember: E(1/2)=1.00, E(0 or 1)=0; E(p) is high near 0.5.

**Extensions** (6.4 s.87-89):
- **Non-binary categorical feature** with k values: split into k subtrees, compute entropy in each, IG = entropy before minus average entropy after. Slide example X: (5,2), (1,4), (3,0).
- **Multi-class label**: E = -sum_i p_i log2 p_i over the k classes, node counts (N1,...,Nk). Slide example: (5,1,0) and (0,3,6).
- **C4.5**: extends ID3 with continuous attributes (tries all thresholds, e.g. age<18), missing values, **pruning** (cancel a subtree's splits and keep it as one leaf). "We will not cover C4.5 in detail" -> Nice-to-know. C5.0 = commercial version.
- Strengths/weaknesses (what the slides say): small pure well-covered nodes predict better; small trees better. Overly detailed trees rely on few instances (6.4 s.68-72).

### 5. K nearest neighbours (6.5, 6.6)
- **Purpose**: classify a test instance by similarity to training instances. Needs a **distance measure** (6.5 s.8).
- **Steps** (6.5 s.8): 1. Find the K training instances nearest to the test instance (neighbours). 2. Predict the class with the highest frequency among the K neighbours.
- **1-NN**: find the most similar training instance, predict its label (6.5 s.4-6).
- **Worked example (lenses, Hamming distance)** test instance (P,Y,H,A,R)=(0,1,1,1,0):
  - Distances to the 12 training rows [computed by me from the slide table, 6.5 s.3]: row (0,1,1,0,0) L=1 -> **1**; row (0,0,1,1,0) L=0 -> **1**; (0,1,0,0,0),(0,1,0,1,1),(0,1,1,0,1),(0,0,0,1,0),(0,0,1,1,1),(1,0,1,1,0) -> 2; others 3-4.
  - **Tie at distance 1**: slide 6 shows the L=0 row as the nearest; slide 7 points out the other (L=1) is at the same distance, so "result could also be L=1 (depends on the implementation which is chosen, e.g. the first one in the table)" (6.5 s.6-7). Tie-breaking is implementation-dependent.
- **Worked example (homework, Euclidean, 2D)**: cat points (1,7),(3,9),(2,4),(3,3),(1,8); dog points (4,1),(9,3),(5,6),(6,4),(6,2),(9,9); test (5.25,6.25). Nearest: (5,6) dog 0.35; (6,4) dog 2.37; (3,9) cat 3.55; (2,4),(3,3) cat 3.95; (1,7) cat 4.32; (6,2) dog 4.32.
  - 1-NN = dog; 7-NN = 4 cat vs 3 dog = **cat**; 11-NN (all points) = 6 dog vs 5 cat = **dog**. (HW04 task 1b, matches the student's solution.)
- **K choice for binary classification**: prefer **odd K** to avoid ties (HW04 1c; the lecture slides do not state this: [outside course material] beyond the homework). Multi-class ties can still occur.
- **Digits (MNIST)** (6.6): 28x28 px = **784 features** (pixel values), 10000 images, label = digit. Distance: pixel-wise sum of |Ai-Bi|; example: A vs B = 36456, A vs C = 24026, so A is closer to C (6.6 s.13-15). For each test image: compute distance to all training images, find the closest, report its label (6.6 s.18-25).
- **Advantages**: very easy to implement; good for low-dimensional problems. **Disadvantages**: very slow in classification time; suffers from curse of dimensionality (6.6 s.26).
- Note: kNN has no real "training"; all work happens when classifying (slow classification follows from "distance to all training examples"). The "no training" phrasing is mine [outside course material]; slide only says slow classification.

## Decision rules and checklists
- **Which rows help prediction?** Only rows with a known label (training instances). A row with "???" label does not (6.1 s.20-22).
- **Predicting by hand with majority/lookup**: restrict to training rows that match the test instance on the chosen feature(s), count labels, take majority; if no such row exists, the lookup fails (6.4 s.37).
- **Picking the next split** (ID3): compute (N0,N1) of both children; compute entropy (or Gini) of each; weight by size; compare with parent; choose largest IG (smallest AvgGini).
- **Stopping**: node pure -> leaf. Never keep an empty branch (6.4 s.51). Consider stopping early at small node size (<10-20) (6.4 s.72).
- **Which of two predictions to trust**: look at how many training instances support it and how pure the node is (6.4 s.68-72).
- **Is a model good?** Compare against the majority class classifier [outside course material: as baseline]. Homework: compare models on the same test instances and use share correct (accuracy-like idea) when test sets differ in size (HW04 task 4).
- **kNN checklist**: choose distance measure; choose K; for categorical features Hamming, for numeric Euclidean/Manhattan; expect trouble if many dimensions (6.7).

## Pitfalls and traps
- Different feature order -> different tree and possibly different prediction (6.4 s.64).
- Deep, pure leaves can rest on **1 training instance** -> unreliable (6.4 s.68).
- Equal-distance neighbours: tie, result depends on implementation (6.5 s.7).
- Trees can look different but be **equivalent** (6.4 s.22-27, 31-32): compare their truth tables, not their shapes.
- "Pure" means one class only, not "small".
- Even with the curse of dimensionality, kNN "with standard distance measures" can exceed 95% accuracy (slide does not name the dataset; it follows the MNIST example) ; but on image classification generally kNN is typically not very good (6.7 s.4).
- Different distance measure (Euclidean vs Manhattan) can change the prediction (HW04 1f: 5-NN differs; digits: 6 of the test images differ for K=3).
- Decision-tree settings (HW04 task 3): `random_state` only breaks ties between equally good splits; criterion = Gini vs entropy decides how splits are scored; minimum leaf size stops tiny leaves (idea, ignore syntax).
- K = number of training points means everyone votes: gives the majority class of the whole training set (HW04 1b, 11-NN = majority class).

## Quiz slides with answers
1. **6.1 s.17: Which of the past cases cannot help us predict CanUseLenses for (Presbyopic=No, Young=Yes, Hypermetrope, Astigmatic=Yes, Normal)?** A: row with label No (Presbyopic=Yes ...); B: another labelled row; C: row with label ??? ; D: don't know. **Answer C.** The row with unknown label carries no information about the optician's decision. [stated on 6.1 s.20]
2. **6.3 s.6: What would you predict (majority class classifier, distribution L=0: 8, L=1: 4)?** A. L=0 B. L=1 C. L=42 D. don't know. **Answer A (L=0).** Majority class. [stated on 6.3 s.8: slide shows "Majority L=0"]
3. **6.4 s.5: What would you predict (only feature R, test instance R=0)?** Training rows with R=0 have 3 x L=0 and 4 x L=1. **Answer B (L=1)** (majority among rows with the same R value). [stated on 6.4 s.9]
4. **6.4 s.25: Which decision trees are equivalent?** Tree 1: A=1 -> 0; A=0 -> R=0:1, R=1:1. Tree 2: A=0 -> (1,1); A=1 -> R=0:0, R=1:1. Tree 3: R=1 -> 1; R=0 -> A=0:1, A=1:0. Truth table (A,R): Tree 1 = 1,1,0,0; Tree 2 = 1,1,0,1; Tree 3 = 1,1,0,1. **Answer D (Trees 2 and 3).** [stated on 6.4 s.26-27]
5. **6.4 s.69/71: Which tree would you believe?** (PYHAR: "ok because the only person with ... but normal tear rate had L=1" vs RPHAY: "no, because all 5 people with reduced tear rate got No".) **RPHAY (B)** is better supported: more training instances in a pure node (rule on 6.4 s.72). [derived; slide 72 states the general principle, not the quiz answer]

## Likely exam questions (with model answers)
1. **Define label, feature, training instance, test instance. Classification vs regression?**
   Label = attribute we want to predict; features = other attributes usable for prediction; training instance = row with known label; test instance = row with unknown label that we want to predict. If the label is categorical, predicting it is classification (values are classes); if numeric, regression.
2. **What does the majority class classifier predict for a dataset with 8 x L=0 and 4 x L=1? Why is it called a constant model?**
   L=0 for every instance. It ignores feature values, so its output does not depend on the input (constant function).
3. **By hand: compute the information gain of a split of (8,4) into (3,4) and (5,0).**
   E(8,4) = -(1/3)log2(1/3) - (2/3)log2(2/3) = 0.918. E(3,4) = 0.985 (p=4/7), E(5,0) = 0. Average after = (7*0.985 + 5*0)/12 = 0.575. IG = 0.918 - 0.575 = **0.34**.
4. **Describe ID3.** Start with one node; choose the feature with the largest information gain; split the node by it; repeat recursively on subnodes. A node that is pure becomes a leaf; leaf predicts the majority class. For a categorical feature with k values, split into k branches.
5. **Which of 5 candidate splits is best?** (e.g. with the table of 6.4 s.84). Compute average entropy/Gini of children weighted by size; choose the split with highest IG (lowest AvgGini). Here R (IG 0.34).
6. **Are these two trees equivalent?** Write the truth table of both over all feature combinations; if the predictions agree for every combination, they are equivalent (as Tree 2 and Tree 3 in 6.4 s.27).
7. **A tree predicts L=1 from one training instance and another tree predicts L=0 from five. Which do you trust and why?** The one based on more instances in a pure node: more coverage -> usually better predictions. Smaller trees have higher coverage; stop splitting small nodes (<10-20 instances) even if not pure.
8. **Explain kNN and do it by hand.** Choose a distance (Hamming for categorical, Euclidean/Manhattan for numeric). Compute distance from the test instance to all training instances, take the K smallest, predict the most frequent class among them. Example: test (5.25,6.25): 7-NN = 4 cats + 3 dogs -> cat. Tie-handling depends on implementation.
9. **Why prefer odd K in binary classification? What if K = number of training points?** Odd K cannot split votes evenly, so no tie. With K = n all instances vote -> the majority class of all training data.
10. **What is the curse of dimensionality and how does it affect kNN?** In high dimensions almost all data lie in the corners of the hypercube and the distances between random points are almost all close to the average, so "nearest" is not very different from "far"; neighbours are less informative. Therefore kNN is typically not very good on image data (though >95% accuracy is possible on MNIST), and it is also slow at classification time.
11. **MNIST: how is an image represented?** 28x28 pixels = 784 numeric features (pixel values), label = digit; the distance can be the sum over pixels of |Ai-Bi|.
12. **Does the order of features change a fixed-order decision tree?** Yes: another order gives a different tree and may give a different prediction for the same test instance (6.4 s.64).

## Explainer videos [outside course material]
- **Big picture (training vs testing data)**: [A Gentle Introduction to Machine Learning](https://www.youtube.com/watch?v=Gv9_4yMHFhI) (StatQuest).
- **Decision trees and Gini** (start here): [Decision and Classification Trees, Clearly Explained](https://www.youtube.com/watch?v=_L39rN6gz7Y) (StatQuest). StatQuest writes Gini impurity as 1 - p^2 - (1-p)^2; for two classes that equals the course's 2p(1-p) (6.4 s.77).
- **Entropy (used for information gain / ID3)**: [Entropy (for data science) Clearly Explained](https://www.youtube.com/watch?v=YtebGVx-Fxw) (StatQuest).
- **k nearest neighbours**: [K-nearest neighbors, Clearly Explained](https://www.youtube.com/watch?v=HVXime0nQeI) (StatQuest).
- **Curse of dimensionality**: [Curse of Dimensionality - EXPLAINED!](https://www.youtube.com/watch?v=L9eNxU-9jBQ) (CodeEmporium). Shows the same effect as slide 6.7 s.3: pairwise distances become almost equal in high dimension.

## Links to other lectures
- Builds on L2/L5 attribute types (categorical vs numeric decides classification vs regression; features can be either).
- Distances here connect to **L5 clustering** (distance measures) [outside course material for exact link; check L5 notes].
- Leads to L7: random forest (many trees), overfitting/underfitting (small leaves, K), hyperparameter tuning (K, min leaf size), cross-validation; L8: regression, ROC/TP-FP trade-off; accuracy and train/test split used in HW04.
- L10 "sample vs population": the training data is a sample; predictions generalise to unseen instances.

## Open questions
- 6.4 s.70-71 ("Which tree would you believe now?"): the slides give no explicit answer; my answer (RPHAY) is derived from slide 72.
- 6.5 s.8: slide lists Hamming and Euclidean as "for example"; no formula for Euclidean distance on slides (standard: sqrt of sum of squared differences [outside course material]). Manhattan appears only in the homework and as the pixel-wise sum |Ai-Bi| in 6.6 s.13.
- 6.4 s.80 average Gini lists 0.39 for H and 0.40 for P; Gini for the parent node (8,4) is not shown on the slides, so Gini "gain" is not defined in the course; only AvgGini is compared.
- 6.4 s.89: C4.5 slides mention missing values and pruning without details; exam depth unclear (assumed Nice).
- Part 6 slide 26 states kNN is "very slow in classification time"; the slides do not explain why [reason given here is mine].
- 6.1: the 0/1 coding (H=1 hypermetrope, R=1 reduced) is not stated on slides, but RESOLVED: row-by-row matching of 6.1 s.4 with the 0/1 table (6.1 s.28) and the split counts (6.4 s.75) confirm it.
- No mock-exam question on this lecture found in mock_exam/*.md (searched for tree/kNN/majority/entropy/Gini/curse).
- 6.4 s.31-32: trees with all combinations (H,A,R) shown are equivalent; I did not reproduce them; check images if an exam might ask to draw them.
