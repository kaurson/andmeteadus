# IDS master outline (exam Tue 15 Dec 2026, 10:00-13:00)

Sources: `notes/NN_*.md` (slide-cited, reviewed against the PDFs). All lectures are rated Must-know overall; L12 is mixed (see below).
Tags: **[M]** Must, **[S]** Should, **[N]** Nice. Block A/B/C = study blocks (see `study_schedule.md`).

## The story in one page
Data science is a pipeline, and the exam follows it.

1. **Understand the project** (L11 CRISP-DM): business goal -> data -> preparation -> modelling -> evaluation -> deployment, cyclic.
2. **Get and store data** (L12): sources, ETL vs wrappers, BI levels, relational DBs; privacy and law apply from the start.
3. **First look at each attribute** (L2): decide the type (nominal/ordinal/interval/ratio), check for dirt, describe the distribution.
4. **Plot it** (L3): a graph = data mapped to position/size/colour via the grammar of graphics.
5. **Look at relations and structure** (L5): Pearson r, clustering (unsupervised), PCA/t-SNE (fewer dimensions).
6. **Predict a label** (L6): classification baseline -> decision tree -> kNN; curse of dimensionality.
7. **Better models and honest validation** (L7): random forest, SVM, over/underfitting, CV and tuning, pipeline, imbalanced data.
8. **Judge and extend models** (L8): confusion-matrix measures, ROC/AUC, then regression (OLS, Lasso/Ridge).
9. **Neural networks and foundation models** (L9): neurons, backprop, LLMs, reuse of models.
10. **Is the result real?** (L10, L11): sample vs population, p-value, permutation test, multiple testing, regression to the mean, causation, bias, p-hacking.

Recurring exam themes: "what would you check/do?", "which method for this task?", "what is wrong with this procedure?", "compute by hand".

## Connections
- L2 types decide L3 plots and L5 plot/relation choice and L5 distances (one-hot, rescale).
- L5 K-means / hierarchical clustering are unsupervised; L6 kNN reuses the same distances.
- L6 trees -> L7 random forest. L6 kNN -> L7 scaling to [0,1].
- L7 overfitting -> L8 Lasso/Ridge, L5 PCA, L9 network overfitting. L7 validation -> mock Q4.
- L7 F-measure/precision/recall -> L8 TPR/FPR/ROC. L8 regression metrics (MSE/MAE) -> mock Q2.
- L8 linear regression = a network with no hidden layer and no activation -> L9 (mock Q7).
- L10 p-value / multiple testing -> L11 p-value, p-hacking, causation.

## Checklist by lecture

### Block A
**L2 Attributes (60 min)** (`02_attributes.md`)
- [ ] [M] Attribute-type test (divide->ratio, subtract->interval, compare->ordinal, else nominal) + operations
- [ ] [M] Storage type != true type (ID number nominal, "58%" numeric); phone/name = nominal
- [ ] [M] First-look checklists: nominal, ordinal, numeric (typos, case, missing markers, empty bars)
- [ ] [M] Quantiles, mode/median/mean/variance/std by hand
- [ ] [M] Histogram types: frequency, relative, density (area = 1)
- [ ] [M] Skewness (mean vs mode), uni/bimodal, normal 68-95-99.7, uniform, power law
- [ ] [S] Discrete vs continuous (course usage)

**L3 Visualization (60 min)** (`03_visualization.md`)
- [ ] [M] Grammar of graphics: layer (data, mapping, geometry, stat, position), scaling, coordinates, facets
- [ ] [M] Primacy: position > size > colour > texture > angle
- [ ] [M] Amounts (bars from 0) vs proportions: pie / stacked / side-by-side trade-offs
- [ ] [M] "Analyse a graph" checklist (axes, variables, geometry, layers, stat, scaling, facets)
- [ ] [M] Storytelling: context, effective visual, declutter, focus, story
- [ ] [S] Colour scales (categorical / ordered / diverging), log-scale axes

**L5 Relations, clustering, dimensionality reduction (150 min)** (`05_relations_clustering_dimred.md`)
- [ ] [M] Pearson r (linear only, not slope), R^2 vs r, Anscombe
- [ ] [M] Plot choice for attribute pairs (cat/cat, num/num, num/cat)
- [ ] [M] Hierarchical clustering by hand (single / complete linkage, dendrogram)
- [ ] [M] K-means by hand (re-check ALL points each round); choosing K (elbow, sqrt(n/2))
- [ ] [M] Distance recipe (one-hot, rescale, try, judge); metric properties
- [ ] [M] PCA properties: orthogonal axes of most variance, does only dimensionality reduction (mock Q1, Q3)
- [ ] [S] Distance formulas, Iris scaling lesson, PCA vs t-SNE
- [ ] [S] Redo HW03 K-means by hand (your notebook answer was wrong)

**L6 Supervised learning (120 min)** (`06_supervised_learning.md`)
- [ ] [M] Terminology: label, features, training/test instance, classification vs regression
- [ ] [M] Majority class classifier (baseline)
- [ ] [M] Decision tree by hand: entropy, Gini, information gain, ID3 steps; lenses numbers
- [ ] [M] Equivalent trees (truth table); which tree to believe
- [ ] [M] kNN steps, distances (Hamming, Euclidean, Manhattan), ties
- [ ] [M] Curse of dimensionality; kNN pros/cons

### Block B
**L7 Models, validation, pipeline (150 min)** (`07_models_validation_pipeline.md`)
- [ ] [M] Random forest: bootstrap + random features, voting
- [ ] [M] SVM: margin, support vectors, soft margin C, kernels
- [ ] [M] Overfitting vs underfitting; train error falls, test error U-shaped
- [ ] [M] Correct tuning recipe; why best validation score is optimistic (mock Q4)
- [ ] [M] K-fold CV steps; hyperparameter table
- [ ] [M] ML pipeline order; test set locked
- [ ] [M] Imbalanced data: accuracy vs F-measure; under/oversampling, augmentation
- [ ] [S] kNN scaling, split sizes, nearest-centre classifier

**L8 Evaluation and regression (90 min)** (`08_evaluation_regression.md`)
- [ ] [M] TP/FP/TN/FN measures; denominators of precision, TPR, FPR
- [ ] [M] ROC by hand (threshold sweep or grid walk), AUC meaning
- [ ] [M] Simple OLS by hand; MSE/MAE (mock Q2); which measure for which target
- [ ] [M] Overfitting in regression; Lasso (zeros) vs Ridge (shrinks) (mock Q3, Q5)
- [ ] [M] "Linear" = linear in parameters; polynomial degree raises complexity
- [ ] [S] Assumptions, extrapolation, categorical features, threshold choice

**L9 Deep learning and foundation models (120 min)** (`09_deep_learning_foundation_models.md`)
- [ ] [M] Neuron = activation(sum w x + b); no activation = linear (mock Q7)
- [ ] [M] Parameter counting (4-5-1 = 31; 20 weights input->hidden) (mock part 2)
- [ ] [M] Forward pass, gradient descent / SGD, backprop idea
- [ ] [M] Output layer setups (linear+MSE, softmax+cross-entropy)
- [ ] [M] Overfitting diagnosis (train ~100%, test low)
- [ ] [M] Ways to get a model: train, reuse, fine-tune, prompt; LLM training stages
- [ ] [S] ML landscape, trade-offs, LLMs in data science

### Block C
**L10 Sample and population (70 min)** (`10_sample_population.md`)
- [ ] [M] P-value definition and what it is NOT; test recipe; permutation test
- [ ] [M] Bar error sqrt(M), sqrt(p(1-p)/N); error ~ 1/sqrt(N)
- [ ] [M] Bonferroni; sample variance n-1 vs n
- [ ] [M] Joint success event across samples (mock Q6)
- [ ] [S] Cards example (hypergeometric 0.0115), poll error, whiskers

**L11 CRISP-DM and statistical pitfalls (60 min)** (`11_crispdm_statistical_pitfalls.md`)
- [ ] [M] CRISP-DM six phases (subtasks [S])
- [ ] [M] P-value vs effect size; p = 0.14 does not mean no effect; "which drug is better?"
- [ ] [M] Regression to the mean; causation checklist; Simpson's paradox
- [ ] [M] Selection bias; p-hacking; [S] publication bias, headline check

**L12 Data sources, privacy, ethics (60 min)** (`12_data_sources_privacy_ethics.md`; mixed priority)
- [ ] [M] k-anonymity / l-diversity by hand; differential privacy idea; re-identification
- [ ] [M] GDPR rights (8), OECD principles (8)
- [ ] [M] Wrappers vs warehouse, ETL
- [ ] [S] BI levels, architecture levels, discrimination and feedback loops, footprint vs shadow
- [ ] [N] SQL/DDL/DML, web APIs, file formats

## Terminology decisions (lecturer's own terms)
- **Variance:** L2 divides by n (whole data). L10 divides by N for a population and n-1 for a sample estimate. In an exam: state which and why. Course never says which the exam expects.
- **Label** (L6) = the attribute to predict; L5/L8 also say "target". Same thing.
- **K in K-means** = number of clusters (L5 quiz says "classes"; follow the slide in a quiz). **K in kNN** = number of neighbours. Do not mix.
- **Recall = TPR**; precision uses predicted positives, TPR actual positives, FPR actual negatives. FP = Type I, FN = Type II.
- **Validation vs test set:** tune on validation or CV; test set used once at the end (L7).
- **Discrete** (L2) = categorical or integer numeric; **continuous** = real numeric.
- **OLTP:** L12 s.4 labels "basic querying and reporting" as OLTP; elsewhere it means the usual source-system type. Use the s.4 label for BI-level questions.

## Facts the slides get wrong (do not memorise the slide value)
- Anscombe table (5.1 s.28): mean x = 11, variance x = 10 is a typo. Learn y mean 7.50, y var 3.75, r = 0.816, line y = 3.00 + 0.500x.
- CV mean (7.7 s.30): printed 0.75, true 0.7975. F-measure (7.9 s.12): printed 0.40, true 0.333. Oversampling shares (7.9): 23% / 73% sum to 96%.
- Berkeley (11.4 s.6): "statistically significantly different" is not supported by the table.
- Drug C/D (11.2 s.7): explanation example swaps the roles of C and D.

## Gaps (not defined in any lecture; marked [outside course material] in notes)
- F-measure, MAE and R^2 definitions (L8 / mock Q2); neural-network overfitting remedies, ReLU, epochs (L9 / mock part 2); 1/(b-a) uniform pdf is derived; the 1.96 factor in sample-size calculations.
