# Lecture 05: Relations of attributes, clustering, dimensionality reduction  (source: IDS_lecture_5_part_1/2/3, 46 + 90 + 89 slides)
**Priority:** Must-know   **Estimated study time:** 150 min

Slide refs: (5.1 s.N) = part 1 relations, (5.2 s.N) = part 2 clustering, (5.3 s.N) = part 3 dimensionality reduction. Lecturer: Meelis Kull. Homework 3 calls this "Lecture 04" (there is no separate Lecture 4 file).

## One-paragraph summary
After looking at single attributes (L2), we look at **pairs/groups of attributes**: which plot to use, and how strong a (linear) relation is (Pearson r, R2). Then two **unsupervised** tools that work on many attributes at once: **clustering** (group similar instances: hierarchical and K-means; everything depends on the **distance measure**) and **dimensionality reduction** (PCA: new axes along the directions of most variance, used to project data to 2-D and look at it; t-SNE as non-linear alternative).

## Key concepts and definitions
- **Plot choice for 2 attributes** (5.1 s.4-13): categorical x categorical = cross-table / heatmap (can annotate numbers in cells); numeric x numeric = scatter plot; numeric x categorical = box plot / violin plot. To use a box plot for two numerics, **discretise** one (= make it categorical, e.g. bins). (5.1 s.9, 12)
  - Many attributes: **pair plot** (all pairwise plots in a matrix), or **dimensionality reduction** to 2-D then plot with colours/shapes. 3 attributes in one plot (colour = 3rd) gets hard to read. (5.1 s.13-16)
- **Pearson correlation coefficient r** (5.1 s.20): r = sum((xi - x̄)(yi - ȳ)) / ( sqrt(sum (xi - x̄)^2) * sqrt(sum (yi - ȳ)^2) ). Defined for **2 numeric attributes**, quantifies **linear** relationship. Range -1..+1. r=+1 perfectly correlated, r=-1 perfectly anti-correlated, r=0 uncorrelated. (s.21)
  - r reflects **noisiness and direction** of a linear relation, **not its slope**, and not nonlinear aspects (many clearly related shapes have r=0). If variance of Y is zero, r is undefined. (s.24)
  - Easily confused with: **R2**.
- **R2 (coefficient of determination)** (5.1 s.35-36): proportion of variance in the target attribute predictable from the source attribute; how well data follow the regression line. **In simple linear regression R2 = r^2.** Slide: "Not the same as correlation!" (CO2 vs noise: R2 = 0.656.)
- **Relation != Correlation != Causation** (5.1 s.43). Spurious correlations (e.g. Nicolas Cage films vs pool drownings) arise from the **multiple testing problem** (covered in the statistics lecture). (s.44)
- **Clustering** (5.2 s.5-9): given data objects, find a grouping where objects are **similar to objects in the same group** (short distance) and **different from objects in other groups** (long distance). Uses: intuition building, hypothesis generation, summarising/compressing large data. (s.9)
  - Clustering is **very subjective**: animals can be grouped by offspring, lungs, habitat... "Which way is correct? **Depends on the goal**." (s.10-11) Supermarket example: cluster customers by typical baskets to target a discount campaign. (s.12-14)
- **Fuzzy vs non-fuzzy**: fuzzy = each object belongs to each cluster with some weight (can be zero); non-fuzzy = each object in exactly one cluster. (5.2 s.19)
- **Partitional vs hierarchical**: partitional finds a **fixed number** of clusters; hierarchical creates a **series of clusterings contained in each other**. (5.2 s.20)
- **Dendrogram** (5.2 s.22-23): tree depicting hierarchical clustering. Each subtree = a cluster; **height of branching = distance** between joined clusters.
- **Linkage** (distance between clusters) (5.2 s.34): **single (MIN)** = smallest pairwise distance between the clusters; **complete (MAX)** = largest pairwise distance; **average** (weighted / unweighted variants, others exist).
- **Distance measure as metric** (5.2 s.64): d(x,y) >= 0 (positivity); d(x,y)=0 iff x=y (positive definiteness); d(x,y)=d(y,x) (symmetry); d(x,z) <= d(x,y)+d(y,z) (triangle inequality). Dropping triangle inequality = semi-metric.
- **Well-known distances** (5.2 s.67): vectors: **Euclidean** (sqrt of sum of squared differences), **Manhattan** (sum of absolute differences), **correlation distance** = 1 - r(x,y) (r = Pearson). Sequences: **Hamming** (count of differing positions; ACCTTG vs TACCTG: d=3) and **Levenshtein** (edit distance: insertions/deletions/substitutions; same pair: d=2).
- **Normalized compression distance** (5.2 s.68-69), for complex objects (images, video): NCD(x,y) = (Z(xy) - min{Z(x),Z(y)}) / max{Z(x),Z(y)}; Z(.) = compressed file size (x, y individually; xy = both in one file). "Can **sometimes** work."
- **PCA / principal components (PCs)** (5.3 s.29-47): new axes made from the directions along which the data is most spread. **PC1 = direction of the most variation**, PC2 = direction of less variation, **PCs are always orthogonal**; **as many PCs as original dimensions**; **each new PC explains less variance** than the previous. Often projecting onto the first two PCs is enough to see important patterns. (s.43-47)
  - Dropping the dimension with little variation "does not lose too much information". (s.32-33)
  - **Score** of an instance on a PC = sum over features of (feature value x PC coordinate). (s.60-64)
  - PC1 is chosen by **minimising the distance from points to the vector**; PC2 chosen the same way but must be orthogonal to PC1. (s.54-57)
- **t-SNE** (5.3 s.86-87): **non-linear** dimensionality reduction; uses conditional probabilities to represent similarity between points.
  - PCA: fast on big data; transformed features can be traced back; usually not so good at figuring out hidden structure. t-SNE: captures structure of multi-dimensional data better; **O(N^2) = very slow**; meaning of features is lost. PCA is **linear** so cannot capture complex relationships between features. (s.83, 87)

## Methods / algorithms

### 1. Pearson r and R2 by hand (Must)
Steps: (1) compute means; (2) deviations dx, dy; (3) sum of products dx*dy; (4) divide by sqrt(sum dx^2)*sqrt(sum dy^2).
Tiny example (my numbers): x=(1,2,3), y=(1,3,2). x̄=2, ȳ=2. dx=(-1,0,1), dy=(-1,1,0). sum dx*dy = 1+0+0 = 1. sum dx^2 = 2, sum dy^2 = 2. r = 1/(sqrt2*sqrt2) = **0.5**; simple-regression R2 = 0.25.
Assumes numeric data; detects only linear relation; sensitive to what the plot shows (always look at the scatter plot: Anscombe).

### 2. Agglomerative hierarchical clustering (Must; homework 3.3 by hand)
Purpose: nested clusters + dendrogram. Input: distance between instances + linkage. Output: dendrogram; cut to get K clusters ("after 10 steps we have 4 clusters left", 5.2 s.31; 14 objects [derived: 10 merges + 4 clusters left]).
Steps: (1) every object is its own cluster; (2) **join the two closest clusters** (closeness by the chosen linkage); (3) record merge + distance; (4) repeat until one cluster remains. (5.2 s.24-33)
Worked example (HW3 toy data P1(0,1) P2(1,1) P3(4,0) P4(2,3) P5(0,5) P6(1,6), Euclidean):
| Step | Single linkage (merge, distance) | Complete linkage (merge, distance) |
|---|---|---|
| 1 | P1+P2, 1 | P1+P2, 1 |
| 2 | P5+P6, sqrt2 | P5+P6, sqrt2 |
| 3 | {P1,P2}+P4, sqrt5 (= d(P2,P4)) | {P1,P2}+P4, sqrt8 (= d(P1,P4)) |
| 4 | {P1,P2,P4}+{P5,P6}, sqrt8 (= d(P4,P5)) | {P1,P2,P4}+P3, sqrt17 (= d(P1,P3)) |
| 5 | +P3, sqrt10 (= d(P2,P3)) | {P1..P4}+{P5,P6}, sqrt45 (= d(P3,P6)) |
Difference: single linkage has subcluster {P1,P2,P4,P5,P6} (not in complete); complete has {P1,P2,P3,P4} (not in single). Single = joins by the nearest pair (can chain); complete = by the farthest pair. [The "chaining/compact clusters" remark is general knowledge, [outside course material]]. Ties: choose randomly. Weakness: need a distance measure that fits the goal; K chosen by cutting the tree.

### 3. K-means (Must; homework 3.4b by hand)
Purpose: partitional, non-fuzzy clustering into **K** clusters. Steps (5.2 s.42-52):
1. Choose K. 2. Initialise K cluster centres randomly within the data. 3. **Assign each instance to nearest centre.** 4. **New centres = centroids (means) of the clusters.** 5. Repeat 3/4 until convergence (no change in cluster contents).
Worked example (HW3 toy data, K=3, init A=P1(0,1), B=P2(1,1), C=P5(0,5)):
- Assign: P3(4,0): dist to B = sqrt10 < to A sqrt17 -> B. P4(2,3): B sqrt5 < A sqrt8 -> B. P6 -> C. So A={P1}, B={P2,P3,P4}, C={P5,P6}.
- New centres: B = ((1+4+2)/3,(1+0+3)/3) = (7/3, 4/3); C = (1/2, 11/2); A=(0,1).
- Re-assign: **P2(1,1): to A = 1, to B = sqrt(16/9+1/9)=1.37 -> P2 moves to A.** (the homework notebook answer keeps P2 in B; recomputed and confirmed wrong, see Open questions). A={P1,P2} centre (1/2,1); B={P3,P4} centre (3, 3/2); C unchanged. Next re-assign: no change (P4: to B 1.80 < to A 2.5) -> converged.
Weaknesses: result depends on random initial centres (different starts can give different clusters; HW: with the Smiley data you may or may not isolate one eye depending on K and start); K must be chosen; distance-measure/scaling dependent.
- **Choosing K** (5.2 s.56-57): rule of thumb **K = sqrt(n/2)** (n = number of instances; slide shows the formula only); **elbow method**: increase K until it stops helping to describe the data better (slide plot: WSS = within sum of squares on y-axis vs K; look for the bend, the "elbow point").
  - Example: n=50 -> K = sqrt(25) = 5.

### 4. Choosing / building a distance measure (Must; recipe from 5.2 s.65-66)
1. Decide which features go into the distance. 2. Make all numeric (**one-hot encode** categorical into several binary features). 3. **Rescale** so that a difference of size 1 means roughly the same in each feature. 4. Try well-known measures; see which result makes more sense. "This is just one possible recipe." Hand example: P2(1,1), P4(2,3): Euclidean = sqrt(1+4)=2.24; Manhattan = 1+2 = 3.
Rescaling options shown (5.2 s.83-86): **standardise** (mean 0, std 1) or **divide by max** (max = 1).
NCD hand example (my numbers): Z(x)=100, Z(y)=120, Z(xy)=130 -> (130-100)/120 = 0.25 (small = similar).

### 5. PCA: what to do by hand (Should; the course shows no eigen-calculation)
- Having PC coordinates (weights) per feature, **score = sum feature value x coordinate**. Slide example: A=(24, 29, ..., 11), PC1 coords (2, 4, ..., -5) -> PC1 score = 24*2+29*4+...+11*(-5) = 11; PC2 coords (3, 12, ..., 0) -> score 21. So A plots at (11, 21) in the PC1-PC2 plane. (5.3 s.62-64)
- My 2-feature example: A=(24,29), PC1 coords (0.6, 0.8) -> score = 14.4+23.2 = 37.6. [illustrative numbers, not from slides]
- Pipeline: original table (instances x N features) -> table of PC scores (instances x N PCs) -> keep first 2 -> scatter plot; instances with similar high-dimensional values should land close, classes can separate. (5.3 s.58-67)
- Never shown on the slides: how PC coordinates are computed (eigenvectors of covariance matrix) [outside course material].

## Decision rules and checklists
- **Which plot for a pair of attributes?** cat+cat -> cross-table/heatmap; num+num -> scatter; num+cat -> box/violin (or discretise the numeric one). Many attributes -> pair plot or reduce to 2-D.
- **Is a relation there?** Look at the plot first; r only measures linear. r=0 does not mean independent. Report a correlation -> ask "causal? or spurious/multiple testing?".
- **Clustering: what is the goal?** The "correct" grouping depends on the goal; the **distance measure encodes the goal** (colour vs car type, 5.2 s.62-63). Wrong distance -> clusters that **do not correspond to similar items according to domain knowledge** (quiz, s.71).
- **Before K-means / hierarchical on numeric data:** are features on comparable scales? If not rescale (Iris: s.81).
- **Hierarchical vs K-means:** need nested structure / dendrogram / no K upfront -> hierarchical; fixed K, large data -> K-means (the "large data" remark is [outside course material]).
- **Dimensionality reduction for visualisation:** project to first 2 PCs, colour by known class if available (5.3 s.67). Decide if scaling is needed: PCA on Iris was applied on unscaled data, "could also be applied after normalization" (s.71).
- **Which PC plots to look at?** PC1 vs PC2 shows most structure (more spread); later PCs (PC3 vs PC4) show little (s.70, 73).

## Pitfalls and traps
- r is **not** the slope; same r for very different slopes. r near 0 with a clear curved/ring pattern. Anscombe's quartet: four very different datasets with **equal means, variances, correlation (0.816) and regression line** (5.1 s.25-29): always plot.
- r vs R2: R2 = r^2 only in simple linear regression (one predictor).
- Correlation != causation; spurious correlations from testing many pairs.
- Clustering looks "objective" but is subjective; unsuitable distance gives meaningless clusters.
- K-means "K" = number of **clusters** (the quiz calls them "classes"), **not** number of attributes or instances.
- K-means depends on random start; rescaling changes the result. Iris with K=3 (5.2 s.77, 84, 88): raw data 16 instances not in "their" species cluster (14+2); after **standardising** it got *worse* (14+11 = 25); after **dividing by max** much better (2+4 = 6). So "standard" rescaling is not automatically best.
- Cluster labels (0,1,2 / letters) are only identifiers, not the real class labels (HW 3.5a).
- Hierarchical: after merging, distance to a cluster must be defined (linkage); single vs complete give different trees.
- PCA: coordinates of a PC vector = feature weights; there are as many PCs as features, each explaining less variance; PCs orthogonal. PCA is linear and ignores class labels (HW: overlapping digits 5/8 on PC1-PC2 is expected because PCA does not use labels).
- t-SNE: loses the meaning of features; slow, O(N^2).

## Quiz slides with answers
1. **Anscombe's quartet (4 scatter plots): the correlations are A. all equal / B. all different / C. some equal, some different.** Answer **A, all equal (0.816)**. [stated on 5.1 s.27; s.28 table]
2. **In K-means clustering, K is the number of ... A. Attributes B. Instances C. Classes D. Not sure.** Answer **C** (K = number of clusters; the slide says "classes"). [stated on 5.2 s.54]
3. **What can go wrong when using an unsuitable distance measure? A. Clustering does not work B. produces wrong clusters C. clusters do not correspond to similar items according to domain knowledge D. does not produce any clusters E. Not sure.** Answer **C**: clustering still outputs clusters, but they are not meaningful for the domain. [stated on 5.2 s.71]
4. **How many numerical attributes are there in the Iris data? A.1 B.2 C.3 D.4 E.5 F.6 G.9 H. Not sure** Answer **D, 4** (sepal length/width, petal length/width; species "target" is categorical). [stated on 5.2 s.79]
5. **PCA on the Iris data: which plot is PC1 vs PC2 and which PC3 vs PC4? A. PC1 vs PC2 is on the left; B. on the right.** Answer **B**: PC1 vs PC2 is the more spread plot where species separate (red setosa clearly apart); PC3 vs PC4 is a shapeless cloud, as later PCs explain less variance. [stated on 5.3 s.70]
6. **[mock exam] Q1: Which tasks can be performed directly with PCA, without combining with other methods? Frequent pattern mining / Classification / Dimensionality reduction / Regression.** Answer: **only dimensionality reduction = Yes**; others No. Reason: PCA only produces new, fewer coordinates; no class prediction, no numeric prediction, no itemset mining. [stated in mock exam feedback]
7. **[mock exam] Q3: 2000 numeric features, linear regression overfits. Can these reduce overfitting? K-means / increasing polynomial degree / PCA / ridge.** Answer: K-means **No**; polynomial degree **No** (more flexible = more overfitting); **PCA Yes** (fewer features); ridge **Yes** (regularisation). [stated in mock exam feedback; the PCA-for-overfitting link is not on the L5 slides]

Other prompts on slides (no options): "Are the 3 clusters corresponding to the 3 species?" (5.2 s.76: crosstab shows mostly yes), "Are the 4 features in comparable scales?" (s.81, answer: no, hence rescaling), "Guess the correlation" game (5.1 s.30-31).

## Likely exam questions
1. **Define Pearson r; what does it measure and not measure?** *Model answer:* r is the covariance-like sum of (xi-x̄)(yi-ȳ) divided by the product of the root sums of squared deviations, between -1 and +1. It measures the strength and direction of a **linear** relationship between two numeric attributes. It does not give the slope, and r=0 does not imply no relation (nonlinear patterns can have r=0).
2. **Difference between r and R2?** *Model:* r = correlation of two attributes (sign and strength of linear association). R2 = proportion of variance of the target predictable from the source attribute by the regression line; in simple linear regression R2 = r^2. E.g. r=0.5 -> R2=0.25.
3. **Anscombe's quartet: what do the four datasets have in common and what is the lesson?** *Model:* Same mean, variance, correlation (0.816) and regression line, but very different scatter plots (curve, outlier, vertical line). Lesson: summary statistics are not enough; always visualise.
4. **Two attributes: which plot for (a) two categorical, (b) two numeric, (c) numeric + categorical?** *Model:* (a) cross-table/heatmap, (b) scatter plot, (c) box or violin plot per category (or discretise the numeric attribute).
5. **Hand calculation: do single- and complete-linkage hierarchical clustering on points P1(0,1) P2(1,1) P3(4,0) P4(2,3) P5(0,5) P6(1,6).** *Model:* see the table above; list each merge with the distance. Single: P1+P2 (1), P5+P6 (sqrt2), +P4 (sqrt5), +{P5,P6} (sqrt8), +P3 (sqrt10). Complete: 1, sqrt2, P4 at sqrt8, P3 at sqrt17, final join sqrt45.
6. **Run K-means with K=3 on the same data starting from P1, P2, P5; report centres and members per step.** *Model:* step 1: A={P1}, B={P2,P3,P4} centre (7/3,4/3), C={P5,P6} centre (1/2,11/2). Step 2: P2 is closer to A (1 vs 1.37) so A={P1,P2} centre (1/2,1), B={P3,P4} centre (3,3/2). Step 3: no change -> converged.
7. **K-means algorithm in words; how to choose K; what are its weaknesses?** *Model:* choose K, init centres randomly in data, assign each point to nearest centre, move each centre to its cluster mean, repeat until clusters stop changing. K: rule of thumb sqrt(n/2) or elbow method (increase K until it no longer helps). Weaknesses: depends on random initialisation, K unknown, depends on distance/scaling.
8. **You cluster customers/cars with a distance measure and the result looks meaningless. What would you do/check?** *Model:* Clusters depend on the distance measure, which must reflect the goal. Check: which features are included, one-hot encode categoricals, rescale features to comparable scales (standardise or divide by max), try other well-known measures (Euclidean, Manhattan, correlation distance) and compare against domain knowledge.
9. **What is PCA and what are principal components? Properties?** *Model:* PCA makes new axes (PCs) from the directions of most spread of the data. PC1 = most variance, PC2 next, all orthogonal; as many PCs as original features; each explains less variance than the previous. Used to project data into the first 2 PCs for visualisation/dimensionality reduction; score = sum of feature value x PC coordinate.
10. **PCA vs t-SNE?** *Model:* PCA linear, fast on big data, features traceable; but weaker at hidden structure. t-SNE non-linear, uses conditional probabilities for similarity, shows structure better, but O(N^2) slow and feature meaning is lost.
11. **[mock exam style] Which tasks can PCA do directly? Can PCA reduce overfitting with 2000 features?** *Model:* Directly only dimensionality reduction. It can help against overfitting by reducing the number of features; K-means and higher polynomial degree do not; ridge does via regularisation.
12. **Compute the score of an instance on PC1.** *Model:* multiply each feature value by the PC1 coordinate of that feature and sum, e.g. (24,29) with PC1 (0.6,0.8): 14.4+23.2 = 37.6.

## Explainer videos [outside course material]
- **Pearson correlation r**: [Pearson's Correlation, Clearly Explained](https://www.youtube.com/watch?v=xZ_z8KWkhXE) (StatQuest).
- **R2**: [R-squared, Clearly Explained](https://www.youtube.com/watch?v=2AQKmw14mHM) (StatQuest).
- **Correlation vs causation, spurious correlations**: [Correlation Doesn't Equal Causation](https://www.youtube.com/watch?v=GtV-VYdNt_g) (Crash Course Statistics #8). Uses the same Nicolas Cage drownings example as slide 5.1 s.44.
- **Hierarchical clustering and dendrograms** (start here): [Hierarchical Clustering](https://www.youtube.com/watch?v=7xHsRkOdVwo) (StatQuest).
- **K-means and the elbow plot** (start here): [K-means clustering](https://www.youtube.com/watch?v=4b5d3muPQmA) (StatQuest).
- **Distance measures (Euclidean, Manhattan, Hamming)**: [Distance Metrics in Machine Learning](https://www.youtube.com/watch?v=QjcSLm_2bMw) (Statistics and Risk Modeling). Skip the Python part.
- **Levenshtein (edit) distance**: [Edit Distance Between 2 Strings](https://www.youtube.com/watch?v=MiqoA-yF-0M) (Back To Back SWE). Goes into the dynamic-programming algorithm, which the course does not require; the first few minutes are enough.
- **PCA**: [Principal Component Analysis (PCA), Step-by-Step](https://www.youtube.com/watch?v=FgakZw6K1QQ) (StatQuest). The course shows no eigen/SVD calculation, so focus on the ideas: PC1 = most variation, PCs orthogonal, variance explained per PC.
- **t-SNE**: [t-SNE, Clearly Explained](https://www.youtube.com/watch?v=NEaUSP4YerM) (StatQuest).

## Links to other lectures
- Builds on: L2 attribute types (numeric vs categorical decide plot/distance; one-hot encoding), L3 visualisation (box, scatter, histogram), rescaling/standardising.
- Leads to: statistics lecture (multiple testing, spurious correlations; statistical tests of relations), regression/classification and overfitting (R2, PCA/ridge in mock exam Q3), evaluation. Clustering and PCA are unsupervised (no target) in contrast with supervised methods.

## Open questions
- **HW3 task 4b solution is wrong (re-verified)**: in the notebook's second assignment P2 stays in B, but P2 is closer to A (distance 1 vs 1.37 to B at (7/3,4/3)). My recomputation gives final A={P1,P2}, B={P3,P4}, C={P5,P6}. Recomputed twice: P2 to A = 1, to B = sqrt(17/9) = 1.37; P4 stays in B (1.70 vs 2.83); P3 stays in B. Hierarchical single/complete results in the notebook are correct (re-verified).
- 5.1 s.28 (Anscombe table) states mean of x = 11 and variance of x = 10; the plots show x from 4 to 14 and the standard Anscombe values are mean 9, variance 11 [outside course material]. Slide typo confirmed on the rendered image (the slide really says "11 exact" and "10 exact"); do not memorise those two numbers. The y values (mean 7.50, var 3.75), r = 0.816 and line y = 3.00 + 0.500x are the ones to know.
- 5.3 s.54: PC1 is described as "minimising the distance from points to the vector". Standard textbooks phrase this as maximising variance (equivalent) [outside course material]; use the course wording.
- 5.3 s.60-64: score example does not mention centring (subtracting means) or normalising PC vectors; not explained how PC coordinates are computed. Not examinable from slides, as far as visible.
- 5.2 s.57 (resolved): elbow plot has y-axis WSS (within sum of squares), x-axis K (no. of clusters, 1-8); curve drops steeply then flattens, "elbow point" marked at K about 3-4. Slide definition: "increase K until it does not help to describe data better".
- 5.2 s.56: rule of thumb K = sqrt(n/2) (re-checked on image: formula only, "slide adopted from Dmytro Fishman"); n is not defined on the slide (I assume number of instances).
- 5.1 s.32-33 (CO2 vs noise, "changed the scale of noise") has no explanatory text; I assume the point is that axis scaling changes how the plot looks but not r. Unverified.
- Quiz option "C. Classes" for K in K-means: slide marks it correct, though "clusters" would be the usual word. Followed the slide.
- Slide 5.2 has no explicit definition of average linkage beyond name (weighted/unweighted).
