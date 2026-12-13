# Lecture 02 cheat sheet candidates

1. **[Must] Attribute-type test (2.1 s.9)**: two values; divide -> ratio; subtract -> interval; compare -> ordinal; else nominal. Ops: nominal =,≠; ordinal +<,>; interval +,−; ratio +×,/.
2. **[Must] Type examples**: name, phone, personal ID = nominal; grade A-F = ordinal; date, Celsius = interval; Kelvin, salary, age, counts = ratio. Storage type ≠ true type ("58%" string = numeric).
3. **[Must] Which stats**: nominal: counts, mode. Ordinal: + min, max, median, quantiles. Numeric: + mean. 0/1-only numeric -> maybe nominal.
4. **[Must] Nominal first look**: print, count per value, histogram, mode; check typos, case, missing markers (N/A, -, ""), pattern breaks, absent values (empty bars).
5. **[Should] Numeric first look**: really numeric? discrete/continuous? quantiles, mean, histogram; frequent value (0) = missing/capped?; rounding anomalies.
6. **[Must] Quantiles**: quartiles 4 parts (Q1=25th pct, median=50th, Q3=75th); deciles 10; Q3 = between 7th and 8th decile; 4th decile = quantile 0.4.
7. **[Must] Mean/median/mode by hand**: median of even n = average of the two middle values. Example 1,2,2,2,3,3,4,7: mode 2, median 2.5, mean 3.
8. **[Must] Variance / std**: var = (1/n) Σ(x − mean)²; std = sqrt(var). Example above: 24/8 = 3, std 1.73 (lecture divides by n).
9. **[Must] Histograms**: frequency = counts; relative = proportions, heights sum to 1; density = AREAS sum to 1, bin-size invariant, P = area. Continuous data needs bins.
10. **[Must] Skewness**: right-skewed: mean > mode (tail right); left-skewed: mean < mode; symmetric: mirror. Bimodal = two local maxima of pdf.
11. **[Must] Normal N(mean, var)**: 68% / 95% / 99.7% within 1 / 2 / 3 sd. Standard normal N(0,1). Sum of many i.i.d. -> approx. normal.
12. **[Should] Uniform [a,b]**: pdf = 1/(b−a) inside, 0 outside.
13. **[Should] Power law**: P(M× bigger value) is K× smaller; tall head + long tail; 80/20; heavy-tailed (tails not exponentially bounded).
14. **[Nice] Synonyms**: object = sample = instance = tuple = data point; attribute = feature = property. Discrete (course) = categorical or integer numeric.
