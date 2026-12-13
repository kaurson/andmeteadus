Which of the following tasks can be performed directly using principal component analysis (PCA), without combining it with other methods?

Frequent pattern mining

Answer 1 Question 1
Choose...
Classification

Answer 2 Question 1
Choose...
Dimensionality reduction

Answer 3 Question 1
Choose...
Regression

Answer 4 Question 1
Choose...
Feedback
Your answer is incorrect.

The correct answer is:
Frequent pattern mining → No,

Classification → No,

Dimensionality reduction → Yes,

Regression → No

Question 2
Not answered
Marked out of 0.50
Flag question
Question text
Suppose you have trained a model that can predict any student’s exam score based on homework scores. After the exam, you want to evaluate the quality of predictions. Which measures can be used to evaluate how far the predicted scores are from the actual scores?

F-measure

Answer 1 Question 2
Choose...
MSE (mean squared error)

Answer 2 Question 2
Choose...
MAE (mean absolute error)

Answer 3 Question 2
Choose...
Accuracy

Answer 4 Question 2
Choose...
Recall

Answer 5 Question 2
Choose...
Feedback
Your answer is incorrect.

The correct answer is:
F-measure → not suitable for this purpose,

MSE (mean squared error) → yes, this measure can be used,

MAE (mean absolute error) → yes, this measure can be used,

Accuracy → not suitable for this purpose,

Recall → not suitable for this purpose

Question 3
Not answered
Marked out of 0.50
Flag question
Question text
Your task is to train a linear regression model on a dataset that contains 2000 numeric features. You have found that using all of these features results in substantial overfitting. Can the following approaches help reduce overfitting?

K-means

Answer 1 Question 3
Choose...
Increasing the polynomial degree of the regression model

Answer 2 Question 3
Choose...
Principal component analysis

Answer 3 Question 3
Choose...
Ridge regression

Answer 4 Question 3
Choose...
Feedback
Your answer is incorrect.

The correct answer is:
K-means → No, this does not help reduce overfitting as described,

Increasing the polynomial degree of the regression model → No, this does not help reduce overfitting as described,

Principal component analysis → Yes, helps by reducing the number of features,

Ridge regression → Yes, helps by regularization

Question 4
Not answered
Marked out of 0.50
Flag question
Question text
Several random forest classifiers are trained on a training set. Grid search is used to select the hyperparameter combination that achieves the highest accuracy on the validation set. The validation accuracy is then reported as an estimate of the selected model's accuracy. What effect would you generally expect this procedure to have on the reported accuracy estimate?

Question 4Answer

This procedure tends to underestimate the accuracy on unseen data


This procedure tends to produce a more reliable estimate of accuracy on unseen data, because grid search is used to select appropriate parameters


This procedure tends to overestimate the accuracy on unseen data

Feedback
Your answer is incorrect.

Using the same data (validation set) for model selection and performance evaluation can lead to overly optimistic results. Hyperparameter tuning helps to identify a well-performing model, but evaluation still needs to be done on an independent test set to estimate performance on unseen data.

The correct answer is:
This procedure tends to overestimate the accuracy on unseen data

Question 5
Not answered
Marked out of 0.50
Flag question
Question text
You have a dataset containing descriptive features and sale prices of land properties in different regions of the world. Your task is to predict the numerical sale price of a new property based on its features. Which of the following methods could be used for this task?

Lasso regression

Answer 1 Question 5
Choose...
Support Vector Machine classifier with a radial basis function (RBF) kernel

Answer 2 Question 5
Choose...
Density-based spatial clustering

Answer 3 Question 5
Choose...
K-means

Answer 4 Question 5
Choose...
Ridge regression

Answer 5 Question 5
Choose...
Feedback
Your answer is incorrect.

The correct answer is:
Lasso regression → Yes, could be used,

Support Vector Machine classifier with a radial basis function (RBF) kernel → Not appropriate for this task,

Density-based spatial clustering → Not appropriate for this task,

K-means → Not appropriate for this task,

Ridge regression → Yes, could be used

Question 6
Not answered
Marked out of 0.50
Flag question
Question text
Imagine you take a random sample of N voters. You repeat this 100 times and, each time, estimate the population vote shares of four political parties. A sample is considered successful if all four estimated vote shares differ from their true population values by at most 0.5 percentage points (pp). Which of the following statements means that the observed success rate across the 100 samples is at least 95%?

Question 6Answer

Each party’s maximum error across all estimates is 0.5 pp or higher


All four parties are within 0.5 pp in the same 95 or more samples


All four parties are within 0.5 pp in at least 95 samples, but not necessarily the same samples


Each party’s mean absolute error is at most 0.5 pp

Feedback
Your answer is incorrect.

The correct answer is: All four parties are within 0.5 pp in the same 95 or more samples
Question 7
Not answered
Marked out of 0.50
Flag question
Question text
A neural network is built from layers of neurons, where each neuron computes a weighted sum of its inputs plus a bias. Suppose no activation function is applied anywhere in the network. Which of the following statements is true?

Question 7Answer

The network cannot represent nonlinear relationships regardless of how many hidden layers it contains


The network training loss will not improve as backpropagation cannot update weights and biases correctly 


The network cannot be used for classification because activation functions produce class predictions


The network will distribute weights and biases equally across neurons assuming the model is trained for sufficient amount of epochs.

Feedback
Your answer is incorrect.

The correct answer is: The network cannot represent nonlinear relationships regardless of how many hidden layers it contains
Question 8
Not answered
Marked out of 0.50
Flag question
Question text
Which of the following statements are true?

P-value indicates the size of the observed effect.

Answer 1 Question 8
Choose...
P-value is the probability that the observed effects were produced by random chance alone.

Answer 2 Question 8
Choose...
P-value is the probability that the null hypothesis is true.

Answer 3 Question 8
Choose...
Feedback
Your answer is incorrect.
The correct answer is:
P-value indicates the size of the observed effect. → False,

P-value is the probability that the observed effects were produced by random chance alone. → False,

P-value is the probability that the null hypothesis is true. → False