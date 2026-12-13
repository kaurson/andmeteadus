# Lecture 02: Attributes: first look and distributions  (source: IDS_lecture_2_part_1 (48 slides), part_2 (50 slides); lecturer Meelis Kull)
**Priority:** Must-know   **Estimated study time:** 60 min

Slide refs: (2.1 s.N) = part 1 "First look at an attribute", (2.2 s.N) = part 2 "Distribution of attributes".

## One-paragraph summary
First step of the pipeline: understand what the data looks like **before** any modelling. Data objects (rows) are described by attributes (columns). You (1) decide each attribute's **type**, (2) take a **first look** at each attribute alone (counts, histogram, summary statistics, sanity checks), (3) describe its **distribution** (histogram type, centre, spread, shape, standard families). Types and shape decide which plots and statistics are legitimate. Leads into visualisation (L3), relations of attributes (L5) and data cleaning (HW02).

## Key concepts and definitions
- **Data object** = entity (customer, patient); also: sample, example, instance, data point, tuple. **Attribute** = data field describing a characteristic of an object; also: property, feature. Databases: rows = objects, columns = attributes. (2.1 s.3-4, 7)
- Data types: tabular; spatial/temporal (maps, images, audio, video, time series, sequences); graphs/networks. (2.1 s.5)
- **Attribute types** (2.1 s.8, 18):

| Class | Type | Operations | Examples (Tan et al., s.18) |
|---|---|---|---|
| Categorical (qualitative) | Nominal | =, ≠ | zip codes, ID numbers, eye colour, gender |
| | Ordinal | + <, > | grades, street numbers, hardness of minerals |
| Numeric (quantitative) | Interval | + +, − | calendar dates, temperature in Celsius/Fahrenheit |
| | Ratio | + ×, / | temperature in Kelvin, monetary quantities, counts, age, mass, length, electrical current |

  - Interval: differences meaningful (a unit of measurement exists). Ratio: differences **and** ratios meaningful. (s.18) "No true zero" is not on the slides [outside course material]: use it only as a memory aid.
  - s.18 also lists statistics per type: nominal: mode, entropy, chi-square test; ordinal: median, percentiles, rank correlation; interval: mean, standard deviation, Pearson correlation; ratio: geometric/harmonic mean, percent variation. Supports the quiz answers on quantiles and mean.
- **Discrete** (course usage): categorical **or** integer numeric. **Continuous**: real numeric. Note: in maths "discrete" = any countable set. (2.1 s.42)
- **Quantiles**: quartiles split sorted data into 4 equal parts (Q1 = 25th percentile, median = 50th = Q2, Q3 = 75th); deciles into 10; percentiles into 100. Quantile at 0.25 = Q1; 4th decile = quantile at 0.4. (2.1 s.37)
- **Mode** = most frequent value (discrete) / highest density (continuous). **Median** = middle value (average of the two middle ones if n even). **Mean** = arithmetic average (discrete) / expected value (continuous), the centre of mass. (2.2 s.30-31)
- **Variance** = average squared deviation from the mean. **Standard deviation** = sqrt(variance), the quadratic average deviation. (2.2 s.35)
- **Frequency histogram**: bar height = count. **Relative frequency histogram**: proportion (0..1) or %, heights sum to 1; reads as probability distribution of a randomly chosen item. **Density histogram** (binned continuous data): y-axis chosen so **areas** of bars sum to 1; probability = area of bar; invariant to bin size. (2.2 s.10-27)
- **Probability density function (pdf)**: area under curve = 1; area between a and b = P(a < X < b). (2.2 s.28)
- Histogram kind by data: discrete data (nominal, ordinal, numeric with few values) -> one bar per value; continuous data (many distinct values) -> need **bins**. (2.2 s.9, 20)
- **Symmetric**: mirror image around a vertical axis. **Left- (negatively) skewed**: non-symmetric, mean **below** mode. **Right- (positively) skewed**: mean **above** mode. Used only for unimodal distributions. (2.2 s.38)
- **Unimodal / bimodal / multimodal**: 1 / 2 / several modes. Precisely: bimodal = pdf has two local maxima; multimodal = pdf has 2 or more. (2.2 s.37)
- **Heavy-tailed**: very high/low values more likely than under normal; tails not exponentially bounded. (2.2 s.45)
- **Uniform**: all options (discrete) or all values in [a,b] (continuous) equally probable; pdf constant on [a,b], 0 elsewhere (slides give no value; 1/(b-a) follows because area = 1 [derived]). (2.2 s.41-42)
- **Normal N(mean, variance)**: bell shape; mean = central tendency, std = dispersion. 68% within 1 sd, 95% within 2 sd, 99.7% within 3 sd. Common because the sum of many i.i.d. variables is approx. normal. **Standard normal** = N(0,1). (2.2 s.43-44)
- **Power law**: probability of a value M times bigger is K times smaller (M, K constants). Tall head + long tail; typical "80% of sales from 20% of items". Heavy-tailed. (2.2 s.46)
  - Easily confused with: normal (symmetric, light tails) vs power law (very skewed, heavy tail).

## Methods / algorithms
No algorithm to execute in this lecture; the by-hand skills are below.

**Attribute-type test (Must-know)** (2.1 s.9): take two arbitrary values. Can you meaningfully divide one by the other? -> **ratio**. Else subtract? -> **interval**. Else compare (before/after, bigger)? -> **ordinal**. Else **nominal**.

**By-hand statistics** on 1,2,2,2,3,3,4,7 (2.2 s.31, 35):
1. Mode: 2 (three times).
2. Median: sorted, n=8, middle values 2 and 3 -> 2.5.
3. Mean: 24/8 = 3.0.
4. Variance: squared deviations 4,1,1,1,0,0,1,16 = 24; 24/8 = 3.0 (divides by n, as on the slide). Std = sqrt(3.0) = 1.732.
5. Mean > median > mode here -> right-skewed.

## Decision rules and checklists
**Which statistics / plots are allowed?**
| Type | Allowed first-look tools |
|---|---|
| Nominal | print values, counts, histogram (any bar order), mode |
| Ordinal | + histogram **in the value order**, min, max, median, quantiles |
| Numeric | + mean, discrete vs continuous check, histogram with bins |
Quiz-backed: quantiles need an order (ordinal and numeric); mean needs numeric (2.1 s.39, 46).

**First look at a nominal attribute** (2.1 s.22-29), in order:
1. Print all values (or first 10/100/1000).
2. Count occurrences per value (textual histogram).
3. Visual histogram (magnitudes easier to see).
4. Mode (needed if the histogram is too big).
5. Optional: how many values occur only once / at least 10 times.
6. Sanity checks: typos ("Thusday"); case ("A" vs "a"); missing markers ("N/A", "none", "-", ""; if several, is meaning different?); values not following the pattern (Estonian ID with >11 digits); possible values absent from data -> show **empty bars**.

**Ordinal adds** (2.1 s.33-40): keep order in histograms; min, max, median, quantiles; is the order in the documentation (metadata)? Empty bars must sit at the right place in the order.

**Numeric adds** (2.1 s.42-45):
1. Really numeric? (only 0.0/1.0 -> maybe nominal.)
2. Discrete (integers) or continuous? Integers 0..100 -> can look like ordinal first.
3. Quantiles, mean, histogram with default binning.
4. Value occurring suspiciously often: may denote **missingness** (e.g. 0 -> treat as N/A) or an **extremal/capped value**.
5. Rounding: if all values have 2 decimals and one has more, maybe a typing error.

**Which histogram?**
| Goal / data | Use |
|---|---|
| actual counts | frequency histogram |
| proportions, "% that are Private" | relative frequency histogram (heights sum to 1) |
| continuous data, compare different bin sizes | density histogram (areas sum to 1) |
| continuous data | bins are mandatory; unbinned count plot is uninformative |
| ordinal/numeric-as-discrete | sort bars by value, not by frequency (2.2 s.12-14) |

## Pitfalls and traps
- **Storage type is not true type**: Estonian personal ID = categorical (nominal), not numeric; string "58%" = numeric. (2.1 s.19)
- Names and phone numbers are technically orderable (alphabetical/numeric) but **treat as nominal**: ordering is not sensible/useful. (2.1 s.11, 13)
- Attribute with only 0.0/1.0 -> perhaps nominal is more appropriate (s.42 says "perhaps").
- Frequency histogram of age ordered by frequency is meaningless; sort by value, and thin out x-labels. (2.2 s.12-15)
- Frequency histograms make proportions hard to read; use relative frequency (2.2 s.17).
- Density histogram: read probability from **area**, not bar height (height can exceed 1 with narrow bins) [derived from s.24-26].
- Skew: the **tail** direction names the skew; right-skewed = long right tail, mean above mode (2.2 s.38).
- Mean vs median under skew/outliers: mean is pulled toward the tail [derived]. HW01 abalone: one `Rings` value of 1500 is an obvious outlier/error; homework hint says to disregard it (HW01 task 3i).
- Homework 02 (adult.csv) exposed first-look issues: "privat" vs "Private", several spellings of United-States, "?" as missing marker, leading spaces, age stored as text, a text value "Very good" in a 0-15 score, negative age. Education should be an **ordered** categorical (HW02 task 3a).

## Quiz slides with answers
| Slide | Question | Options | Answer | Reasoning | Tag |
|---|---|---|---|---|---|
| 2.1 s.10 | Type of **name of a person**? | Nom/Ord/Int/Ratio | Nominal | s.11: not divisible/subtractable; ordinal by alphabet possible but "my name is bigger than yours" is not sensible | [stated on slide 11] |
| 2.1 s.12 | Type of **phone number**? | same | Nominal | s.13: could be ordered numerically but nobody sorts phone numbers | [stated on slide 13] |
| 2.1 s.14 | Type of **salary**? | same | Ratio | Can divide (twice as much); s.18 lists monetary quantities under ratio | [derived; consistent with s.18 table] |
| 2.1 s.15 | Type of **date of birth**? | same | Interval | Differences meaningful (age gap), ratios not (no true zero); s.18 lists calendar dates as interval | [derived; consistent with s.18 table] |
| 2.1 s.16 | Type of **final grade (A-F)**? | same | Ordinal | s.18 lists grades under ordinal; cannot say distance A-B equals B-C | [derived; consistent with s.18 table] |
| 2.1 s.17 | Type of **temperature**? | same | Interval (Celsius/Fahrenheit); ratio only in Kelvin | s.18 table (temperature in Celsius or Fahrenheit = interval; Kelvin = ratio) | [derived; consistent with s.18 table] |
| 2.1 s.38 | 3rd quartile is between ... | deciles 1/2 ... 8/9 | **7th and 8th decile (G)** | Q3 = 75th percentile = 7.5 deciles | [stated on slide 38] |
| 2.1 s.39 | Quantiles can be calculated for ... | Nominal / Ordinal / Both / Neither / Not sure | **Ordinal (B)** | Needs an order; nominal has none | [stated on slide 39] |
| 2.1 s.46 | The mean can be calculated for ... | Nominal / Ordinal / Numeric / All / None / Not sure | **Numeric (C)** | Needs +, / | [stated on slide 46] |
| 2.2 s.32-34 | Bar chart counts: 0 x3, 1 x1, 2 x1, 3 x1. Mode / median / mean? | 0, 0.5, 1, 1.5, none | Mode **0 (A)**; median **0.5 (B)**; mean **1 (C)** | Data 0,0,0,1,2,3: median = (0+1)/2; mean = 6/6 | [stated on slides 32-34] |
| 2.2 s.47 | Describe plot with two equal humps | A-J shape list | **Bimodal symmetric (E)** | two mirrored peaks | [stated on slide 47] |
| 2.2 s.48 | Describe curve with long left tail, mode right of median right of mean | | **Unimodal left-skewed (D)** | mean < median < mode | [stated on slide 48] |
| 2.2 s.49 | Histogram with two peaks of different height | | **Bimodal asymmetric (F)** | two modes, not mirror images | [stated on slide 49] |

No mock-exam question touches this unit (mock_exam/exam_part1.md, exam_part2.md searched for attribute/histogram/median/skew/variance/distribution terms; no matches).

## Likely exam questions (6-10)
1. **Define the four attribute types and the test to tell them apart.**
   *Model answer:* Nominal: only =, ≠ (names, ID). Ordinal: also <, > (grades). Interval: also +, − (Celsius, dates). Ratio: also ×, / (mass, counts, Kelvin). Test: take two values; can I meaningfully divide? ratio. Subtract? interval. Compare? ordinal. Otherwise nominal.
2. **Classify and justify: phone number; Estonian personal ID; "58%" stored as string; salary; date of birth; temperature in Celsius.**
   *Model answer:* Phone number: nominal (can be sorted, but not sensibly). Personal ID: nominal, stored as number but categorical. "58%": numeric (ratio). Salary: ratio. Date of birth: interval. Celsius: interval (no true zero; 20 °C is not "twice" 10 °C).
3. **A column contains only 0.0 and 1.0 and is stored as float. What do you do?**
   *Model answer:* Question whether it is really numeric (s.42: "perhaps nominal is more appropriate"); likely a yes/no flag, so nominal, so use counts and a bar histogram instead of mean/quantiles.
4. **You get a new nominal attribute. What do you check?**
   *Model answer:* Print values; count per value; visual histogram; mode; typos; case differences; missing-value markers and whether they differ in meaning; values breaking the pattern; possible values absent from the data (draw empty bars).
5. **Compute mode, median, mean, variance, std for 2, 3, 3, 4, 8.**
   *Model answer:* Mode 3. Median 3 (middle of sorted 5 values). Mean 20/5 = 4. Squared deviations 4,1,1,0,16 = 22; variance 22/5 = 4.4; std = sqrt(4.4) = 2.1. Mean > median -> right-skewed.
6. **Difference between frequency, relative frequency and density histograms; when use each?**
   *Model answer:* Frequency: counts. Relative frequency: proportions, bar heights sum to 1, readable as probability of a random item (discrete or binned). Density: continuous data, bar **areas** sum to 1, independent of bin width, probability = area. Use density to compare histograms with different bin sizes.
7. **Mean is above the median and mode. What is the shape and what does it mean?**
   *Model answer:* Right- (positively) skewed unimodal: long right tail pulls the mean up. Opposite (mean below mode) = left-skewed.
8. **Name three standard distributions and a use of each.**
   *Model answer:* Uniform (all values in [a,b] equally likely, pdf 1/(b-a)); normal N(mean, variance) (bell curve, 68/95/99.7% within 1/2/3 sd, arises as sum of many i.i.d. variables); power law (heavy tail, e.g. 80% of sales from 20% of items). Naming them communicates a distribution without plotting it.
9. **A histogram has two peaks of unequal height. Describe it.**
   *Model answer:* Bimodal asymmetric: two local maxima of the density, not mirror images. Suggests maybe two sub-populations (e.g. HW02 salaries: one group around 10-50k, one around 50-80k) [interpretation partly derived from HW].
10. **A numeric column has value 0 appearing very often. What might it mean?**
   *Model answer:* 0 may be a missing-value code (treat as N/A) or a capped extremal value. Check documentation, then handle before computing statistics.

## Explainer videos [outside course material]
- **Attribute types** (start here): [Nominal, Ordinal, Interval & Ratio Data](https://www.youtube.com/watch?v=5Yh-9xdJzAs) (Grad Coach); shorter alternative with a yes/no question flow: [Statistics - Levels of measurement](https://www.youtube.com/watch?v=ax2s_AEMu7o) (MySecretMathTutor).
  - Videos decide interval vs ratio by "is there a true zero?". The course test is "can you meaningfully divide?" (2.1 s.18). Same answer, use the course wording on the exam.
- **Quantiles / quartiles**: [Quantiles and Percentiles, Clearly Explained](https://www.youtube.com/watch?v=IFKQLDmRK0Y) (StatQuest).
- **Mean, median, mode**: [Measures of Central Tendency](https://www.youtube.com/watch?v=kn83BA7cRNM) (Crash Course Statistics #3).
- **Variance and standard deviation**: [Calculating the Mean, Variance and Standard Deviation](https://www.youtube.com/watch?v=SzZ6GpcfoQY) (StatQuest). It also explains dividing by n-1, which links to the variance estimators in Lecture 10.
- **Histograms**: [Histograms, Clearly Explained](https://www.youtube.com/watch?v=qBigTkBLU6g) (StatQuest).
- **Distribution shapes** (skew, modality, tails): [The Shape of Data: Distributions](https://www.youtube.com/watch?v=bPFNxD3Yg6U) (Crash Course Statistics #7).
- **Normal distribution**: [The Normal Distribution, Clearly Explained](https://www.youtube.com/watch?v=rzFX5NWojp0) (StatQuest).

## Links to other lectures
- Builds on: nothing (course start). Lecture 1 (intro) is not in this unit.
- Leads to: L3 data visualisation (choosing plots by attribute type), L5 relations between attributes, HW02 data cleaning, L6 supervised learning (attribute types decide features), L10 sample vs population histograms (histograms as estimates of distribution).
- Mean/variance/normal reappear in regression (L8) [outside course material: mean squared error is an average squared deviation].

## Open questions
- 2.1 s.39: quantiles quiz has no option "Ordinal and numeric"; checked answer is "Ordinal attributes (B)". Numeric attributes also have quantiles (s.36, 42 "calculate quantiles as for ordinal"); the options are ambiguous. Treat as: quantiles need at least an order.
- 2.1 s.10, 12, 14-17 quiz slides show no tick; s.11 and s.13 explain name and phone number. s.14-17 slides only repeat the operations table with +,−,/,> circled. Answers for salary, date of birth, grade, temperature are derived from the s.18 table. The lecturer may treat salary or temperature differently (s.18 lists Celsius/Fahrenheit as interval, Kelvin as ratio).
- Variance on s.35 divides by n (population variance); the lecture does not mention the n-1 sample version. Which one the exam expects is unknown.
- Slide 2.1 s.30-31 (pandas categorical dtype) and s.43 (describe output) are library-specific; only the idea is used here.
- 2.2 s.46 power law definition is loosely stated ("M times bigger value is K times smaller probability"); no formula given.
- HW02 may partly belong to Lecture 3; only cleaning/first-look aspects used here.
