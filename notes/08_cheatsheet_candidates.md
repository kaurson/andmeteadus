# Lecture 08 cheat-sheet candidates

1. **[Must] Confusion measures.** Accuracy=(TP+TN)/Total; Precision=TP/PPos; Recall=TPR=TP/Pos; FPR=FP/Neg. Denominators: precision = predicted pos, TPR = actual pos, FPR = actual neg. FP = Type I, FN = Type II. (8.1 s.4-5)
2. **[Must] ROC by threshold sweep.** Sort by score desc; threshold t: predict pos if score >= t; TPR=TP/P, FPR=FP/N; plot (FPR,TPR). (8.2)
3. **[Must] ROC by grid walk.** Labels sorted by score desc: 1 = up 1/P, 0 = right 1/N. AUC = area under curve. Example (1,1,0,1,0): AUC = 5/6 = 0.83.
4. **[Must] AUC reading.** 0.5 = random; 1 = perfect. Scores: KNN = share pos neighbours; SVM = signed distance; DT = share pos in leaf; RF = share trees voting pos.
5. **[Should] Threshold choice.** FN costly -> lower threshold (high TPR, high FPR); FP costly -> raise. Label-only classifier has fixed trade-off.
6. **[Must] Simple OLS.** beta = sum(x-xbar)(y-ybar) / sum(x-xbar)^2; alpha = ybar - beta*xbar; residual = y - yhat; MSE = (1/N) sum (y-yhat)^2.
7. **[Must] Model terms.** y = alpha + beta*x + eps: alpha intercept (y at x=0), beta slope (change per +1 x), eps noise/residual.
8. **[Must] Which measure for what.** Numeric target: MSE/MAE. Class target: accuracy, precision, recall, F-measure, ROC/AUC.
9. **[Must] Overfitting signature.** Train MSE tiny, test MSE huge (0.44 vs 338: 11 params, 16 instances). Constant model baseline 36.6/34.6; simple linear 9.5/12.2.
10. **[Must] Regularisation.** Minimise Error + lambda*Complexity; higher lambda = simpler. Lasso: sum|beta| -> exact zeros, feature selection. Ridge: sum beta^2 -> shrinks all, keeps all. Tune lambda by cross-validation. Results: Lasso(1) 6.75/7.49; Ridge(12.6) 8.54/6.51 (train/test MSE).
11. **[Must] Linear = linear in parameters.** x^2, sqrt x, log x allowed as features; b^2 not. Higher polynomial degree raises complexity (overfits), does not fix it.
12. **[Should] Linear regression assumptions.** Linear relation; y normal at each x; no heteroscedasticity; independent normal errors; no multicollinearity. Often violated, still competitive.
13. **[Should] Interpolation vs extrapolation.** Inside vs outside training region; extrapolation usually very high error.
14. **[Should] Categorical features.** Make 0/1 indicator per level (gradeIsA...); ANOVA is the dedicated method.
15. **[Nice] Example numbers.** mpg = 38.8649 - 5.3792*wt (wt=4.5 -> 14.66). Slide confusion example TP10 FN10 FP30 TN50: acc .60, prec .25, recall .50, FPR .375.
