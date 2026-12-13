# Lecture 09 cheat-sheet candidates

1. **[Must] Neuron**: output = activation( sum w_i x_i + b ). Network = layers input -> hidden -> output; no activation = linear model, however deep.
2. **[Must] Parameter count** per layer: n_in x n_out weights + n_out biases. Shop 4-5-1: 20+5+5+1 = 31. 3-4-2-1: 16+10+3 = 29.
3. **[Must] Forward pass by hand**: s = sum w a_prev + b; a = sigma(s); sigma(s) = 1/(1+e^-s); sigma(0)=0.5, sigma(1)=0.73, sigma(-0.5)=0.38, sigma(3.5)=0.97. Output linear: y_hat = sum w a + b. MSE = (y_hat - y)^2.
4. **[Must] GD / SGD**: w <- w - eta * grad. SGD: shuffle, update after each instance. Too high eta = overshoot. Negative gradient -> weight goes up.
5. **[Must] Back-prop**: forward pass -> backward pass (chain rule, from output to input, store intermediates) -> weight update. d sigma = a(1-a); d(y_hat-y)^2 = 2(y_hat-y).
6. **[Must] Output setup**: regression = linear output + MSE. K classes = softmax + one-hot + categorical cross-entropy. softmax_j = e^z_j / sum e^z_k; CE = -sum y_j log p_j.
7. **[Must] Overfitting diagnosis**: train ~100%, test much lower -> overfit. Fixes [outside course material, general ML]: smaller network, fewer epochs, more data, regularisation.
8. **[Must] Ways to get a model**: train new / reuse representations (model fixed, predictor on embeddings) / fine-tune (update some or all parameters) / prompt (parameters fixed).
9. **[Must] LLM training**: pretraining (self-supervised next-token) -> SFT (prompt-response pairs, supervised) -> RL (rewards; RLHF human, RLVR automatic checks). LLM outputs a probability distribution over next token; high probability != correct.
10. **[Should] Definitions**: foundation model (pretrained on broad data, reusable); OOD (too different from training distribution, performance may drop); token, prompt, context, inference.
11. **[Should] ML tasks**: supervised (classification/regression), unsupervised (clustering), active (buy labels), reinforcement (rewards), online (sequential), one-shot, zero-shot (class description only).
12. **[Should] Objectives and trade-offs**: slow train/fast test = trees, random forests; fast train/slow test = K-NN; parallel = random forest, not SVM; large scale = GPUs.
13. **[Should] Approaches**: rule-based, similarity-based, kernel, neural, probabilistic (naive Bayes, Gaussian processes, Bayesian networks, CRFs).
14. **[Should] LLM use in data science**: evaluate on own data, compare with simple baseline for quality and cost, check extracted data.
15. **[Nice] Deep = at least 2 hidden layers; NN cannot extrapolate beyond the training range; hidden layers = automatically constructed features.**
