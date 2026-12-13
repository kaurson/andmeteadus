# Lecture 3: Data visualization  (source: IDS_lecture_3_data_visualization.pdf, slides 1-56; lecturer Raivo Kolde)
**Priority:** Must-know   **Estimated study time:** 60 min

## One-paragraph summary
A graph is data mapped onto a 2D plane using graphical attributes (position, size, colour...). The lecture gives (1) the steps to build a graph, (2) the **grammar of graphics** (GG) as a modular way to describe any plot, (3) questions to analyse a given graph with GG, (4) rules for choosing a representation (amounts, proportions), (5) storytelling tips. Pipeline: after the first look at attributes (L2), plots are the main tool to explore, check and communicate data.

## Key concepts and definitions
- **Graph**: data mapped to a 2D plane (s.4; example table Eyecolor/Gender/Count, s.4, 7). Each row/value is turned into shapes (circles, boxes) whose graphical parameters (x,y, radius, colour, transparency, border colour/thickness/type; for boxes also side positions and angle) are set from the data (s.8-9).
- **Graphical attributes / representation tools**: position, shape, size, colour, line width, line type (s.5). Order of **primacy of visual attributes**: position, size, color, texture/linetype, angle (s.11). Position is the most accurately read attribute, so the most important variable should get position [implied by the ordering on s.11; s.11 shows eye-colour counts as position, size, colour].
- **Scaling** is a two-step process (s.12): (1) convert original values to numeric values, (2) map numeric values to graphical parameters (coordinates / colours / shapes).
  - Categorical variable: define **order** and **possible values**. Numeric variable: define **limits** and **transformation** (s.13).
- **Colour scheme** (s.14): use a predefined palette. Categorical: colours with same "character". Ordered variables (categorical and numeric): **gradient** or **diverging gradient**.
- **Statistical transformation** (s.16): histograms, density estimation, boxplots, trend lines.
- **Position adjustment** (s.17): same geometry placed differently, e.g. bars in barplot (side-by-side vs stacked), **jitter** in dots.
- **Faceting / small multiples** (s.18): many patterns in one plot are hard to tell apart; draw the same plot for subsets of the data. `facet_grid` = rows x columns by two variables; `facet_wrap` = panels wrapped (s.31).
- **Grammar of graphics** (s.21-23): invented 1999 by Leland Wilkinson. Parts: **Layer** (Data; Mapping to graphical attributes; Geometric representation; Statistical transformation; Position), **Scaling**, **Coordinates**, **Facets**.
  - Layer = one representation for particular data. Dependencies (s.24): variable type limits possible representations; representation determines statistical transformation; position choices depend on representation. **Layers can be combined.**
  - Scaling is shared across layers (coordinates, colours), so it is a separate step: pick colour scheme and axis extents (s.30).
  - Why popular (s.22, 32): few modular concepts build almost any plot; new plot types by combining modules; faster to try many options. ggplot2 (R) implements it; plotnine ports it to Python.
- **Three kinds of libraries** (s.20): low-level (matplotlib; shapes), "plot menus" (seaborn; ready plot types), grammar-of-graphics (plotnine; modular).
- **Amount** (s.40): variable with (a) non-negative values and (b) interpretable sums. Natural geometry: **area proportional to amount** (area is non-negative; total ink = total amount). Ways to show: barplot (s.41), size of graphical element (s.43).
- **Proportions** (s.45): how a whole is distributed (people by attribute, revenue by segment, grades). Lecture: "no ideal visualization".

| Plot for proportions | Good | Bad |
|---|---|---|
| Pie (s.46) | rough proportion easy | similar-sized groups hard to compare; hard to compare two charts; many groups unreadable |
| Stacked bars (s.47) | rough proportion; better for change over time | many groups unreadable |
| Side-by-side bars (s.48) | compare group sizes exactly | hard to estimate proportion of the whole |
3D pie shown as "Bad example" (s.45).

## Methods / algorithms
None to execute by hand. The "algorithm" is the build procedure, see checklists.

**Steps to build a graph** (s.6-18): 1) select graphical attributes (s.7: which of position, shape, size, colour, line width, line type for each column); 2) map variables to them via scaling (order/levels for categorical, limits/transformation for numeric; colour palette); 3) apply statistical transformation if needed; 4) choose position adjustment; 5) facet if several patterns overlap.

## Decision rules and checklists
- **Analyse a graph with GG** (s.34-36): What is on the axes? How many variables, mapped to which graphical attributes? Which geometry? How many layers? Which statistical transform? Special scaling (why)? Facets: used usefully?
- **Is it an amount?** (s.40) non-negative AND sums meaningful -> bars / areas, **y-axis must start at 0** (s.42: truncated axis exaggerates differences). If not an amount (e.g. temperature) a line is acceptable [derived from s.38-39; reasoning that 0 is arbitrary for temperature is outside course material].
- **Choosing a visual** (s.52): data types narrow the choices; best visual depends on goals and context; goal = understood **quickly and unambiguously**.
- **Storytelling** (s.50-55): Understand context (audience, their background, knowledge gap you fill, benefit they hope for, call-to-action); Choose effective visual; **Eliminate clutter** (s.53: remove extra gridlines, legend -> direct labels); **Focus attention** (s.54: grey out the rest, highlight what matters); **Tell a story** (wider context, how knowledge helps listener, tie to call-to-action).

## Pitfalls and traps
- Pie charts for similar-sized slices, many groups, or comparing two pies; 3D pie.
- Bar chart with y-axis not starting at 0 (s.42).
- Overplotting of discrete-valued dots: use jitter (s.17, 26).
- Too many patterns in one plot: facet.
- Average salary / height are not "amounts" in the sums sense (see quiz s.44).
- Colour: categorical palette for ordered data or vice versa [derived from s.14].

## Quiz slides with answers
**s.38 "Which graph is better?" (ice creams: line vs bars, y-axis not from 0 on line).** Answer: bars. Ice creams sold is an amount; bars with axis from 0 show it honestly. [derived; links to s.40-42]
**s.39 same for "Temperature in June".** Answer: line (bars from 0 are not meaningful: temperature is not an amount, 0 is arbitrary and sums mean nothing [reasoning outside course material]). [derived]. Slide gives no answer; see Open questions.
**s.44 Which can be considered amounts?** Options: number of cars sold; height of person; weight of a person; average salary; profit of a company; total weight of grain transported.
- Yes: number of cars sold, total weight of grain transported (non-negative, sums meaningful). [derived]
- No: average salary (sum meaningless), profit (can be negative), height of person (sum meaningless). [derived]
- Weight of a person: borderline (non-negative; sum = total weight of a group). [derived, unclear]
**s.10 Gapminder bubble chart: "What graphical parameter corresponds to which variable?"** (re-read at high resolution; chart legend/axes) x position = income (GDP per capita), y position = health (life expectancy), size = population, colour = region. 4 variables, 3 attribute types (position x2, size, colour). [derived from chart labels]. s.43 reuses the chart as the example of "size of graphical element" for amounts (population).
**s.15 "What is the output of the scaling function for x-axis? Is it linear?"** Output: numeric x-coordinate (position) for each income value. Not linear: x ticks are $1000, $2000, $4000, $8000, $16000, ... $128000, equally spaced, i.e. each doubling is the same distance = **log scale** (transformation step of numeric scaling, s.13). [derived from tick labels]
**s.34-36 analysis questions** (all [derived]; slides give no answers):
- s.34 warming stripes: only x axis labelled (years 1850-2000, no y axis); geometry = vertical stripes/bars; the value (temperature, not named on slide) is mapped to **colour** with a blue-to-red diverging gradient.
- s.35 dog breeds: axes = popularity (y) and "our data score" (x); other variables (intelligence, size, breed group...) are mapped to silhouette attributes: intelligence = dog silhouette shape/pose (legend dumb/clever), size = silhouette size, colour = category. Many variables in one plot, so not a simple scatter.
- s.36 IMDB: variables = number of votes (x, log scale: ticks 10^1, 10^2, ...), average rating (y), year (facets, 1906-2005). 2 layers: points (scatter) + orange trend line (statistical transform, a fitted line). Log x because votes span orders of magnitude [outside course material]. Facets by year = small multiples: show whether the votes-rating relation changes over time (useful, but panels are tiny).
**[mock exam]** No mock-exam question on visualization found in mock_exam/*.md.

## Likely exam questions
1. **What is the grammar of graphics and why use it?** Model: A systematic description of plots by independent modules: layers (data, mapping, geometry, statistical transformation, position), scaling, coordinates, facets (s.23). It lets us build new plot types by combining modules and try many options fast (s.32).
2. **Name the parts of a layer.** Data; mapping to graphical attributes; geometric representation; statistical transformation; position adjustment (s.23).
3. **Boxplot of fuel efficiency by gearbox: describe the layer.** Mapping gearbox->x, efficiency->y; geometry boxplot; statistical transformation: median, IQR, outliers; position: none (s.27).
4. **Difference between a boxplot layer and a violin layer?** Same mapping; boxplot computes median/IQR/outliers, violin uses continuous density estimation (s.27-28). They can be layered together (s.29).
5. **Which plot for proportions, and what are the drawbacks?** Pie: rough proportion, but poor for similar slices/many groups. Stacked bars: rough proportion + time changes, poor for many groups. Side-by-side: exact comparison of sizes, poor for share of whole (s.46-48). No ideal option (s.45).
6. **Is "average salary" an amount? Should its bar chart start at 0?** No: sums not interpretable (s.40). (The y-axis rule applies to amounts: bars encode value by area/length so must start at 0, s.42.) [derived]
7. **Why must the y-axis start at 0 in a bar chart?** Bar length/area represents the amount; truncating makes small differences look huge (s.42).
8. **What does scaling do? Give an example for categorical and numeric variables.** Two steps: values -> numbers -> graphical parameters (s.12). Categorical: set order and levels; numeric: set limits and transformation (s.13).
9. **Which colour scheme for (a) region, (b) temperature deviation from average?** (a) categorical palette, colours of same character; (b) diverging gradient (ordered, with a meaningful midpoint) (s.14) [midpoint reasoning outside course material].
10. **You have a scatter with several groups overlapping. What do you do?** Facet (small multiples) so each subset has its own panel (s.18); use jitter for overlapping discrete dots (s.17). Homework: a heatmap shows 3 variables (occupation x education, colour = mean salary) in one graph (HW02 task 3b, concept).
11. **Storytelling checklist?** Context (audience, background, gap, benefit, call-to-action), effective visual, eliminate clutter, focus attention, tell a story (s.50-55).

## Explainer videos [outside course material]
- **Storytelling, clutter, focus attention** (start here): [Storytelling with Data](https://www.youtube.com/watch?v=8EMW7io4rSI) (Cole Nussbaumer Knaflic, Talks at Google). Closest match to slides 50-55.
- **Grammar of graphics (data, mapping, geometry, layers)**: [Intro to Data Visualization with R & ggplot2](https://www.youtube.com/watch?v=ZPw0dmGuyyE) (Google Data Analytics). Ignore the R syntax; watch for how data is mapped to aesthetics and geoms. Longer alternative: [Introduction to ggplot2](https://www.youtube.com/watch?v=jiuDr4aYgkY) (NHS Open Analytics).
- **Choosing chart types (bars, pie charts, amounts)**: [Charts Are Like Pasta - Data Visualization Part 1](https://www.youtube.com/watch?v=hEWY6kkBdpo) (Crash Course Statistics #5).
- **Box plots and outliers**: [Plots, Outliers, and Justin Timberlake - Data Visualization Part 2](https://www.youtube.com/watch?v=HMkllhBI91Y) (Crash Course Statistics #6).
- **Inspiration (animated, many variables at once)**: [The best stats you've ever seen](https://www.youtube.com/watch?v=hVimVzgtD6w) (Hans Rosling, TED). Good example for "how many variables are mapped to which graphical attributes?".

## Links to other lectures
- Builds on L2 (attribute types decide the representation: categorical vs ordered vs numeric; histograms/bar charts as first-look tools).
- HW02 task 1b/3 (histogram, relative-frequency bars, density, heatmap of mean salary by occupation x education) apply these ideas; tasks 1a, 1c, 2 are L2 (types, missing, cleaning).
- Later: model-result plots and communication of results.

## Open questions
- s.38-39: slides show two graphs each (line vs bars), no stated answer; my answers (bars for ice creams, line for temperature) are inferred from s.40-42.
- s.44: answer for "weight of a person" is ambiguous; no answer on slide.
- Resolved from high-res re-render: Gapminder (s.10/15/43) and IMDB (s.36) details are now in the quiz section above.
- s.3 shows example plots (scatterplot, heatmap, boxplot, pie chart; Wilke 2019); s.10 is the Gapminder question slide, not unfinished. No content lost.
