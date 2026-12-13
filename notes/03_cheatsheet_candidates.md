# Lecture 3 cheat-sheet candidates

1. **(Must)** GG parts: Layer = Data + Mapping + Geometry + Stat transform + Position; then Scaling, Coordinates, Facets. Layers can be combined (s.23-24).
2. **(Must)** Scaling = values -> numbers -> graphical parameters. Categorical: order + levels. Numeric: limits + transformation (s.12-13).
3. **(Must)** Primacy of visual attributes: position > size > color > texture/linetype > angle (s.11).
4. **(Must)** Layer dependencies: variable type limits geometry; geometry fixes stat transform; position depends on geometry (s.24).
5. **(Must)** Stat transforms: histogram, density, boxplot (median, IQR, outliers), trend line; violin = continuous density (s.16, 27-28).
6. **(Must)** Amount = non-negative + sums interpretable -> area-proportional geometry (bars); bar y-axis from 0 (s.40-42).
7. **(Should)** Amount quiz: yes = cars sold, grain total weight; no = average salary, profit (negative), height [derived].
8. **(Must)** Proportions (no ideal plot): pie = rough share, bad for similar/many; stacked = share + time, bad many groups; side-by-side = exact sizes, bad for share of whole (s.46-48).
9. **(Must)** Analyse a graph: axes? variables->attributes? geometry? layers? stat? scaling? facets? (s.34-36).
10. **(Should)** Colour: categorical = same-character palette; ordered = gradient; diverging gradient for ordered with midpoint (s.14).
11. **(Should)** Position adjustments: stacked/side-by-side bars, jitter; Facets: many patterns -> small multiples (s.17-18).
12. **(Must)** Storytelling: context (audience, background, gap, benefit, call-to-action) / effective visual / declutter / focus / story (s.50-55).
13. **(Nice)** Libraries: low-level (matplotlib), plot menus (seaborn), GG (plotnine); GG invented by Wilkinson 1999 (s.20-21).
