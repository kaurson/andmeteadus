# Lecture 09: Deep learning, ML landscape, foundation models  (source: IDS_lecture_9 parts 1-5; 9.1 s.1-42, 9.2 s.1-51, 9.3 s.1-24, 9.4 s.1-25, 9.5 s.1-17)
**Priority:** Must-know   **Estimated study time:** 120 min

Lecturer: Meelis Kull. Citation style: (9.2 s.12) = part 2, slide 12. Slides come from: part 1 neural networks and depth, part 2 training (gradient descent, back-propagation, softmax), part 3 ML landscape, part 4 LLMs, part 5 reuse of models.

## One-paragraph summary
Linear regression is a fixed formula with few parameters. A **neural network** is a composition of simple non-linear units with very many parameters, and **deep learning** is learning such networks with several hidden layers. Parameters are found numerically with **(stochastic) gradient descent**, with gradients computed by **back-propagation**. Part 3 places this in the ML landscape (objectives, tasks, approaches). Parts 4-5 cover **LLMs** and **foundation models**, and how to reuse them in data science (embeddings, fine-tuning, prompting). It sits at the end of the pipeline: models (earlier lectures) -> a flexible model family -> reuse of pretrained models.

## Key concepts and definitions
- **Neuron (unit)**: many inputs, one output. Output = **non-linear activation function applied to a linear combination of inputs** (weighted sum + bias). (9.1 s.18)
  - Easily confused with: the linear part alone (weighted sum + bias) is NOT the whole neuron.
- **Feed-forward neural network**: neurons wired into a graph with **no directed cycles**. (9.1 s.18)
- **MLP (multi-layer perceptron)**: synonym for feed-forward NN (per the Deep Learning book). Layers: **input** (feature values), **hidden** (internal constructed features), **output** (model output). (9.1 s.29)
- **Deep learning**: learning of NNs with **several hidden layers**. "Deep" = at least 2 hidden layers; usually 2-10, sometimes 100+. Hidden layers = automatically constructed features. (9.1 s.32)
  - Deep learning ~ artificial neural networks; shallow nets are sometimes still called deep learning, "not well justified". (9.1 s.9)
- **Why non-linearity**: a linear function of linear functions is still linear, so non-linearity (e.g. logistic function sigma(x) = 1/(1+e^-x)) is included. (9.1 s.14)
- **Compositional model**: reality is compositional (dog = head, tail, legs...), so models are built by composition of simple functions. (9.1 s.13-14)
- **Parameters** w1..wm: weights and biases; m is very large. Learning = find w so the output is as precise as possible. (9.1 s.10, 9.2 s.3)
- **Loss function** l(y_hat, y), e.g. squared error (y_hat - y)^2; minimise average loss over training data (MSE). (9.2 s.9)
- **Learning rate (eta)**: step size, eta > 0. (9.2 s.14)
- **Representation learning / end-to-end**: rule-based (fixed rules) -> classic ML (hand-designed features) -> representation learning (automated feature extraction) -> **deep learning** (low-level -> high-level features, end-to-end). (9.1 s.38-41)
- **Softmax**: generalises logistic function to K classes: sigma(z)_j = e^(z_j) / sum_k e^(z_k). Outputs in (0,1) (probabilities). (9.2 s.48)
- **One-hot vector**: true label encoded as binary indicator y_j per class. (9.2 s.47, 49)
- **Cross-entropy**: 2 classes CE = -y log p - (1-y) log(1-p); K classes CE = -sum_j y_j log p_j. (9.2 s.49)
- **Foundation model**: large NN pretrained on broad data at scale, reusable across many tasks. LLMs are one example; also VLMs (vision-language), speech, video. **Tokens** = small units of data (text pieces, image patches). (9.4 s.23)
- **LLM**: NN that generates text after training on huge text corpora; typically transformer; typically trained to **predict the next token**. Inputs numeric token IDs mapped to learned embedding vectors; output = probability distribution over next token. (9.4 s.3-4)
- **Token / prompt / context / inference**: token = short text segment (word, part of word, punctuation); prompt = input specifying the task; context = tokens available for next prediction incl. generated so far; inference = using the trained network for predictions. (9.4 s.16)
- **OOD (out-of-distribution) data**: data too different from the training distribution, so performance may decrease. (9.5 s.3)
- **Embedding** = feature vector produced by a pretrained model. (9.5 s.9)

## Methods / algorithms

### A. Counting parameters of a fully connected network (by hand)
[Derived from slide structure 9.2 s.19, 9.1 s.16, and mock exam; the lecture does not state a formula.]
- Layer with n_in inputs and n_out neurons: **weights = n_in x n_out, biases = n_out**.
- Total = sum over layers.
- Example 1, shop network 4-5-1 (mock part 2): hidden weights 4x5 = 20; hidden biases 5; output weights 5x1 = 5; output bias 1. Total 20+5+5+1 = **31** parameters.
- Example 2, lecture parabola net 1-2-2-1 (9.2 s.19): weights 1x2 + 2x2 + 2x1 = 8, biases 2+2+1 = 5, total **13** = w1..w13. ✔ matches slide.
- Example 3, slide 9.1 s.16 net 2-2-3-1: (2x2+2) + (2x3+3) + (3x1+1) = 6+9+4 = **19** = w1..w19. ✔

### B. Forward pass by hand (9.2 s.38-42, parabola example)
Net 1-2-2-1, sigmoid hidden, linear output. s = weighted sum + bias, a = sigma(s). Weights: w1=3, w2=2, w3=3, w4=-2, w5=-3, w6=2, w7=1, w8=2, w9=-2, w10=0, w11=3, w12=-1, w13=0. Instance x=0.5, y=0.25.
1. s1 = 3(0.5)+2 = 3.5, a1 = sigma(3.5) = 0.97.
2. s2 = 3(0.5)-2 = -0.5, a2 = 0.38.
3. s3 = -3(0.97)+2(0.38)+1 = -1.16 (slide), a3 = 0.24. s4 = 2(0.97)-2(0.38)+0 = 1.19 (slide), a4 = 0.77.
4. y_hat = 3(0.24) - 1(0.77) + 0 = **-0.05**; MSE = (-0.05-0.25)^2 = **0.09**.
(Slide values verified from the slide image (9.2 s.39-40) and by exact recomputation: a1=0.9707, a2=0.3775, s3=-1.157, s4=1.186, a3=0.239, a4=0.766, y_hat=-0.0484 -> -0.05, MSE=0.089 -> 0.09. Recomputing by hand from the ROUNDED a's (0.97, 0.38) gives s3=-1.15, s4=1.18: just rounding. [derived])

### C. Gradient descent / SGD / back-propagation (9.2 s.13-16, 37-45)
- **GD**: initialise w (e.g. randomly); repeat until convergence: w <- w - eta * grad L(w). General approach to minimisation where gradients can be calculated. (9.2 s.14)
- **SGD**: loss is a sum over instances L(w) = sum L_i(w). Randomly shuffle indices; for each i: w <- w - eta * grad L_i(w). (9.2 s.15)
- Why not solve grad = 0 analytically? Too hard for deep networks, so solve numerically. (9.2 s.8)
- **Back-propagation** = computing grad L_i efficiently using the chain rule and **storing intermediate results** (shared sub-expressions). Also called automatic differentiation in reverse accumulation mode. Goes from output layer back: gradient wrt output layer, then last hidden layer, then the one before, etc. (9.2 s.16, 36-37)
- Three phases: **forward pass** (get y_hat), **backward pass** (gradient), **weight update** (gradient x learning rate, subtracted from old weights). (9.2 s.38)
- Derivative of logistic: d sigma/ds = sigma(1 - sigma), i.e. a(1-a). Squared error: d(y_hat-y)^2/d y_hat = 2(y_hat - y). (9.2 s.28-35)
- **Backward-pass values on slide** (9.2 s.41, checked by recomputation): dMSE/dy_hat = 2(y_hat-y) = -0.60; dMSE/ds3 = -0.33, ds4 = 0.11, ds1 = 0.03, ds2 = -0.20; dMSE/dw1 = 0.02, dw5 = -0.32, dw13 = -0.60 (dw5 = dMSE/ds3 x a1, dw1 = dMSE/ds1 x x).
- **Weight-update example** (eta = 1, 9.2 s.42-43; all 13 new weights shown on s.43, e.g. w2=1.97, w11=3.14, w12=-0.54): w13 = 0 - 1(-0.60) = 0.60; w5 = -3 - (-0.32) = -2.68; w1 = 3 - 0.02 = 2.98. Rule: new = old - eta x gradient. Negative gradient -> weight increases.
- **Too high learning rate**: slide 44 shows the new model over-compensates for the error, now worse in the opposite direction. After the update the model is better in [-0.5, +1] and worse in [-1, -0.5] (9.2 s.45): one instance update helps some regions, hurts others.
- Strengths: general, works for any differentiable model. Weaknesses: iterative, needs a good learning rate, only approximate minimum. [Local minima issue: outside course material.]

### D. Classification with NN (9.2 s.47-49)
Output layer softmax (K outputs = probabilities), true labels one-hot, loss = categorical cross-entropy. Regression: linear output neuron + squared error (parabola example).

### E. Parabola example: capacity and extrapolation (9.2 s.18-23)
Small NN (13 parameters) fitted on 1000 points x in [-1,+1], y = x^2. Exact fit impossible, approximate possible. **Outside [-1,+1] the model cannot extrapolate**; to predict in a wider range, extend the training data. Link to OOD (9.5 s.3).

## Decision rules and checklists
- **Why add hidden layers/non-linear activation?** Without non-linear activation the whole network is one linear function, no matter how many layers (9.1 s.14, mock Q7).
- **Which output layer?** Regression -> linear output + squared error. Classification (K classes) -> softmax + cross-entropy + one-hot labels. (9.2 s.24, 47)
- **Model behaves badly during training (jumps over, gets worse)?** Learning rate too high (9.2 s.44).
- **Predicting outside the training range?** NN cannot extrapolate; need training data from that range (9.2 s.23).
- **Four ways to get a model for a task** (9.5 s.5): (1) train a new model; (2) reuse learned representations: pretrained model fixed, train a predictor on embeddings; (3) fine-tune: update some or all pretrained parameters on task data; (4) prompt a foundation model. Choose by task data available, similar-domain pretrained model, cost.
- **Using an LLM for data science** (9.5 s.15-16): evaluate on our task and data; **compare quality and cost with a simple baseline**; check extracted data and conclusions.
- **Which model property matters?** Pick the objective: accuracy, time-/memory-/data-efficiency, imbalance-/noise-tolerance, interpretability, fairness, generality, incrementality, calibratedness (9.3 s.4-5).

## ML landscape (part 3)
- **Goal**: find a predictive model that fits the data; define fitness (evaluation measure) and how to search (optimisation method). Gradient descent underlies many learning algorithms. (9.3 s.3)
- **Objectives** (9.3 s.4-5): Accuracy, Time-efficiency, Memory-efficiency, Data-efficiency, Imbalance-tolerance, Noise-tolerance, Interpretability, Fairness, Generality, Incrementality, Calibratedness (not over-/under-confident).
- **Trade-offs** (9.3 s.6): slow train/fast test = decision trees, random forests; fast train/slow test = K-NN. Parallelizable = random forest trees; not = SVMs. Small-scale on CPUs, large-scale usually on GPUs.
- **Tasks** (9.3 s.17-21):

| Task | Definition |
|---|---|
| Supervised | features + one label. Classification (categorical label), regression (numeric label) |
| Unsupervised | no labels or hidden label. Clustering (hidden categorical label), other methods for hidden structure |
| Active learning | must buy labels for training instances from limited budget |
| Reinforcement learning | action variable instead of label; rewards/punishments feedback |
| Online learning | data arrives sequentially; model learned incrementally |
| One-shot | learn to classify from one (or few) instance(s) |
| Zero-shot | no training instances; a description of the class instead |
| Time-series prediction | forecasting the future |
| Recommend | learn from preferences of the same and similar people |
| Learning to learn / lifelong | learner improves with experience |

- **Approaches** (9.3 s.23): rule-based (incl. decision trees); similarity-based (K-NN); kernel methods (SVM); neural networks (incl. deep); probabilistic modelling (naive Bayes, Gaussian processes, Bayesian networks, CRFs).
- Training/test data picture: training data has labels known, test data labels must be predicted (9.3 s.8-16). Slide 16 adds labelled vs unlabelled training data (unlabelled labels N/A); the slide gives no name for this setting.

## LLMs and foundation models (parts 4-5)
- **Generation loop** (9.4 s.5-10): text -> token IDs -> network -> probability distribution over next token -> pick a token -> append to context -> repeat. Slide 11-14 example: after "There are" the next-token probabilities were ' ' 0.73, ' ten' 0.27 etc.
- **High token probability != correctness**: the prompt contains 9 commas ("How many commas: ,,,,,,,,,?", slide text), but the LLM answers "10" (s.8-9: "There are 10 commas in your message.") with probability 0.9924 for token '10' ('11' 0.0052, '12' 0.0019, '9' 0.0005) (9.4 s.15). Slide 14 for comparison: after "There are" ' ' 0.7298, ' ten' 0.2685.
- **Training sequence (simplified)** (9.4 s.18-21): **Pretraining** (self-supervised on huge text corpora; targets come from the data, input = text so far, target = next token) -> **Supervised fine-tuning (SFT)** (prompts paired with desired responses; supervised, model parameters updated) -> **Reinforcement learning (RL)** (prompts + rewards for generated responses). RLHF = human preferences score responses; RLVR = automatic checks give rewards (math answers, code tests).
- **AI system** = foundation model + course materials + search tools + application logic + chat interface (9.4 s.24). FM is a starting point: reuse pretraining, reduce task-specific data and training.
- **Reuse** (9.5 s.3): a trained model can be reused on new data; generalisation depends on training and nature of new data. Broad training data supports wider reuse. Reuse may need adaptation or retraining.
- **Reusing representations vs fine-tuning** (9.5 s.7, 9-10):

| | Reusing representations | Fine-tuning |
|---|---|---|
| Pretrained model | kept **fixed** | parameters **updated** (some or all) |
| What is trained | predictor (classifier) on embeddings; separate model or new "head" | continued training on smaller task-specific dataset |

- **Prompting** (9.5 s.12-13): task given through the input; **model parameters stay fixed**. With examples in the prompt: examples are part of the input, parameters still fixed. (Slide does not name it few-shot; "few-shot" is [outside course material].)
- **LLM as data tool** (9.5 s.15-16): prompt for predictions, embeddings as features, fine-tune; support data preparation, code writing, exploring results; extract structured data from text (e.g. aspect + sentiment), then count/plot/use as features, and **check extracted data and conclusions**.

## Pitfalls and traps
- A linear-only network (no activation) = one linear model, however deep. (mock Q7)
- **Biases are parameters too**: forgetting them gives 20 instead of 31 total. But if the question says "do not count biases", count only weights (mock part 2 Q2).
- A neuron has TWO steps (weighted sum + bias, then non-linear activation). Mock part 2 Q3 asks for both.
- Training accuracy ~100% but test much lower = overfitting; reporting training accuracy is misleading (mock part 2 Q4).
- One SGD step on one instance can improve some regions and worsen others (9.2 s.45).
- Prompting does not change model parameters; fine-tuning does.
- LLM output probability is not a measure of truth.
- NN cannot extrapolate outside the training range (9.2 s.23).

## Quiz slides with answers
No multiple-choice quiz slides found in the five lecture PDFs. Relevant quiz-style items are in the mock exam:

**[mock exam] Part 1 Q7.** NN with no activation functions anywhere. Options: (a) cannot represent nonlinear relationships regardless of number of hidden layers; (b) training loss will not improve as backprop cannot update weights; (c) cannot be used for classification because activation functions produce class predictions; (d) weights distributed equally across neurons after enough epochs. **Correct: (a)** [stated in mock feedback]. Reason: composition of linear functions is linear (9.1 s.14). (b) wrong: gradients still exist, linear model still trains. (c) wrong: linear scores can still classify via a threshold. (d) nonsense.

**[mock exam] Part 1 Q3.** 2000 numeric features, linear regression overfits. Which reduce overfitting? K-means: No. Higher polynomial degree: No (more complexity). PCA: Yes (fewer features). Ridge: Yes (regularisation). [stated in mock feedback] (Topics from other lectures; lecture 9 link: overfitting is the general problem, NN also can overfit.)

**[mock exam] Part 1 Q1.** PCA directly: dimensionality reduction = Yes; frequent pattern mining, classification, regression = No. [stated in mock feedback] (ML landscape: PCA is unsupervised; see 9.3 s.17 "other methods to learn hidden structure". [derived link])

**[mock exam] Part 2, full model answers** (shop: 4 inputs, 1 hidden layer of 5, 1 output, biases everywhere):
1. *One row = one customer (visits last month, average spend, days since last visit, email opened 0/1). The network predicts the probability/score that this customer will buy again next month.*
2. *Each of the 5 hidden neurons is connected to each of the 4 inputs: 4 x 5 = **20 weights** (biases not counted).* (Extra: with biases the total is 20+5+5+1 = 31.)
3. *(a) The neuron computes a weighted sum of its 4 inputs plus a bias: s = w1x1 + w2x2 + w3x3 + w4x4 + b. (b) It then applies a nonlinear activation function, a = f(s), and passes a to the output neuron. (b) is important because it makes the model non-linear and lets hidden layers build useful new features. Without it, every neuron is linear, and a linear function of linear functions is linear, so the whole network would be equivalent to a single linear model (like linear/logistic regression-style scoring) and could not represent nonlinear relationships, however many neurons or layers.* (9.1 s.14, 18)
4. *Almost 100% training accuracy but much lower test accuracy suggests **overfitting**: the network memorised the training customers and does not generalise. One change: reduce model size (fewer hidden neurons), or stop training earlier (fewer epochs), or collect more training customers, or use regularisation.* [Lecture 9 slides do not discuss NN overfitting remedies: smaller network, early stopping and regularisation are [outside course material]/general ML; more data and ridge-style regularisation link to earlier lectures (mock Q3). The diagnosis (overfitting: train >> test) is course content.]

## Homework 8 (concept level)
- **Task 1 TensorFlow Playground, spiral**: solve with fewest neurons/layers; solved when test loss < 0.05. Student's finding: one hidden layer of 8 neurons not enough; 3 hidden layers x 8 worked; switching activation tanh -> ReLU helped (test loss 0.017). Concepts: depth lets later layers combine and bend earlier cuts; hidden layers construct features, so extra input features (x1^2, sin x1) not needed; orange/blue = negative/positive (weights, neuron outputs). [ReLU is not mentioned in the lecture slides; outside course material.]
- **Task 2 Domingos paper**: messages: generalisation is what counts; data alone is not enough; feature engineering is key; simplicity does not imply accuracy. Reflection: deep nets learn features themselves (links 9.1 s.38-41).
- **Task 3 Kaggle**: different learning algorithms; submit class probabilities because the metric is AUC; do not tune against the public leaderboard (public/private split). AUC covered in HW 6.

## Likely exam questions (with model answers)
1. **Definition: what is a neuron in a feed-forward NN?** *A unit with many inputs and one output. It computes a linear combination (weighted sum plus bias) of its inputs and applies a non-linear activation function, e.g. logistic sigma(x) = 1/(1+e^-x).*
2. **Why do networks need non-linear activation functions?** *A linear function of linear functions is linear. Without activations, any number of layers collapses into one linear model and cannot represent nonlinear relationships. Non-linearity lets hidden layers construct useful features.*
3. **Calculate: count the parameters of a network with 3 inputs, hidden layers of 4 and 2 neurons, 1 output neuron (with biases).** *Layer 1: 3x4 + 4 = 16. Layer 2: 4x2 + 2 = 10. Output: 2x1 + 1 = 3. Total 29.*
4. **Calculate: one neuron has weights w1 = 2, w2 = -1, bias b = 0.5, logistic activation, inputs x1 = 1, x2 = 3. Output?** *s = 2(1) - 1(3) + 0.5 = -0.5; a = 1/(1+e^0.5) = 1/(1+1.65) = 0.38.* [invented numbers, derived; same value as a2 on slide 9.2 s.40.]
5. **By-hand SGD update: w = 3, gradient dL/dw = 0.02, eta = 1. New w? What if eta were 0.1?** *w <- w - eta x grad = 3 - 0.02 = 2.98. With eta 0.1: 3 - 0.002 = 2.998. Too high eta over-compensates (9.2 s.44).*
6. **Distinguish gradient descent and stochastic gradient descent.** *GD updates w using the gradient of the total loss L(w). SGD shuffles instances and updates after each instance using the gradient of that instance's loss L_i(w). Both: w <- w - eta grad.*
7. **What is back-propagation and what are its three phases?** *An efficient way to compute the gradient of the loss wrt all weights by the chain rule, reusing stored intermediate results, starting from the output layer and going back. Phases: forward pass (compute y_hat), backward pass (gradient), weight update (subtract eta x gradient).*
8. **How do you set up a NN for 3-class classification?** *3 output neurons with softmax (probabilities sum to 1), true labels one-hot encoded, minimise categorical cross-entropy.*
9. **Interpret: a loss plot/fit jumped to the opposite side after one update. Cause?** *Learning rate too high: the update over-compensated (9.2 s.44). Lower the learning rate.*
10. **Distinguish: reusing representations, fine-tuning, prompting.** *Reusing representations: pretrained model fixed, train a predictor on its embeddings. Fine-tuning: continue training, updating some or all pretrained parameters on task data. Prompting: task and examples go in the input, parameters stay fixed.*
11. **Describe how an LLM is trained and how it generates text.** *Pretraining: self-supervised next-token prediction on huge corpora (targets come from the data). SFT: supervised training on prompt-response pairs. RL: rewards for generated responses (RLHF human preferences, RLVR automatic checks). Generation: given context tokens the network outputs a probability distribution over the next token; one token is sampled/chosen, appended, repeated.*
12. **Classify: which learning task?** (a) cluster customers without labels: unsupervised/clustering; (b) predict house price: supervised regression; (c) a robot learning from rewards: reinforcement learning; (d) classify with a class description but no examples: zero-shot; (e) must pay for labels with a budget: active learning.
13. **What would you do before using an LLM for sentiment extraction in a data science project?** *Evaluate on our own task and data, compare quality and cost with a simple baseline, and check extracted data and conclusions (9.5 s.15-16).*
14. **What is OOD data and why does it matter?** *Data too different from the training distribution (e.g. drawings of fruits when trained on photos, 9.5 s.4); performance may decrease, so reuse may need adaptation or retraining.*

## Explainer videos [outside course material]
- **Neurons, layers, weights and biases** (start here): [But what is a neural network?](https://www.youtube.com/watch?v=aircAruvnKk) (3Blue1Brown). Includes counting weights and biases, which helps with method A (parameter counting). Lighter alternative: [The Essential Main Ideas of Neural Networks](https://www.youtube.com/watch?v=CqOfi41LfDw) (StatQuest).
- **Gradient descent**: [Gradient Descent, Step-by-Step](https://www.youtube.com/watch?v=sDv4f4s2SB8) (StatQuest) for the by-hand version with learning rate; [Gradient descent, how neural networks learn](https://www.youtube.com/watch?v=IHZwWFHWa-w) (3Blue1Brown) for the network view.
- **Back-propagation**: [Backpropagation Main Ideas](https://www.youtube.com/watch?v=IN2XmBhILt4) (StatQuest) or [Backpropagation, intuitively](https://www.youtube.com/watch?v=Ilg3gGewQ5U) (3Blue1Brown).
- **Softmax**: [Neural Networks Part 5: ArgMax and SoftMax](https://www.youtube.com/watch?v=KpKog-L9veg) (StatQuest).
- **Cross-entropy**: [Neural Networks Part 6: Cross Entropy](https://www.youtube.com/watch?v=6ArSys5qHAU) (StatQuest).
- **LLMs, next-token prediction** (start here): [Large Language Models explained briefly](https://www.youtube.com/watch?v=LPZh9BOjkQs) (3Blue1Brown). Deeper: [Transformers, the tech behind LLMs](https://www.youtube.com/watch?v=wjZofJX0v4M) (3Blue1Brown); token embeddings are covered there.
- **Foundation models**: [What are Generative AI models?](https://www.youtube.com/watch?v=hfIUstzHs9A) (IBM Technology). Despite the title, it explains foundation models: pretrained once on broad data, then adapted to many tasks.

## Links to other lectures
- Builds on: linear regression, MSE, logistic function (logistic regression), classification vs regression, evaluation (AUC in HW6, overfitting/validation in mock Q3-Q4).
- Leads to: end of course; foundation models in practice (9.5).
- Contrast with PCA/dimensionality reduction (mock Q1): hidden layers are learned non-linear features; PCA linear, unsupervised.

## Open questions
1. RESOLVED: the prompt text on 9.4 s.4-15 has 9 commas; the model says "10" (wrong), so "9 commas, predicted 10" is consistent. No contradiction.
2. The lecture slides do not give a formula for counting NN parameters; the 4x5 = 20 style counting is derived and confirmed by the mock exam and slide diagrams.
3. The lecture does not discuss overfitting remedies specifically for neural networks (nor ReLU, epochs, regularisation in slides; the homework mentions epochs/activation/regularisation, and the video says part 2 covers learning rate, activation function and epoch). Check the Panopto video or practice session. Weighted answers for mock part 2 Q4 therefore use general ML ideas.
4. RESOLVED: slide 9.2 s.40-42 numbers viewed as images and recomputed exactly; all correct (s3=-1.157, s4=1.186).
5. Slides 9.2 s.5-7 ("From earlier lectures": closed-form MSE minimisation) and s.27-35 (derivative derivation) were read from text only, not images.
6. History slides 9.1 s.19-28 (McCulloch & Pitts 1943, Rosenblatt 1957 perceptron, Minsky & Papert 1969) read as text; later items not captured. Treated as Nice-to-know.
