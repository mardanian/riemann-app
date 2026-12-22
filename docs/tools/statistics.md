---
title: "Statistics calculator: standard deviation, regression and tests"
description: "How to enter data in Riemann's Statistics tool, calculate one- and two-variable statistics, fit regressions, draw plots, and run hypothesis tests and confidence intervals."
---

# Statistics

Statistics works with the calculator's lists, List 1 to List 26: the same ones the [Calculator](calculator.md#lists) and the [Spreadsheet](spreadsheet.md) store. Open it with ++k-home++ ++k-3++. It has four tabs: **Data**, **Setup**, **Result** and **Plot**; switch with ++k-tabl++ ++k-tabr++. Screenshots on this page use the **Modern Light** finish.

The example data are the arm spans and heights (in cm) of six students:

| Arm span (List 1) | 152 | 160 | 165 | 171 | 178 | 183 |
|---|---|---|---|---|---|---|
| **Height (List 2)** | 155 | 161 | 167 | 170 | 180 | 182 |

## Enter data

On the **Data** tab, move to a cell and type a number, then press ++k-exe++: the value is stored and the cursor moves down. Use ++k-right++ and ++k-up++ to get to the top of the next list; keep pressing ++k-right++ for List 4 and on. ++k-ok++ edits the selected cell and ++k-del++ deletes it.

<figure class="shot" markdown>
![Data tab: List 1 holds 152, 160, 165, 171, 178, 183 and List 2 holds 155, 161, 167, 170, 180, 182](../assets/shots/stats-data.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">The two lists entered.</figcaption>
</figure>

++k-tools++ on the Data tab has **Delete One List**, **Delete All Lists**, **Insert** (adds a 0 at the cursor), **Sort Ascending** and **Sort Descending**. The lists are shared, so deleting or changing one here changes it everywhere; ++k-undo++ brings it back.

## Setup

Press ++k-exe++ on the Data tab to go to **Setup**. Each line has choices: select a line with ++k-up++ ++k-down++ and change it with ++k-left++ ++k-right++. Then press ++k-exe++ (or ++k-ok++ on **[ Execute ]**) to run it.

- **Do**: Calculate Summary Statistics, Calculate Regression, Draw Plot, Hypothesis Test or Confidence Interval.
- **Type**: 1-Variable, or one of the twelve two-variable regression models (two-variable data).
- **Graph**: the plot for one-variable data.
- **List** / **XList**, **YList**: which lists hold the data. ++k-left++ ++k-right++ step through List 1 to 3 and any other list with data in it.
- **Freq**: 1, or a list of frequencies.

## One-variable statistics

Set **Do** to Calculate Summary Statistics, **Type** to 1-Variable and **List** to List 1, then press ++k-exe++.

<div class="shot-row" markdown>
<figure class="shot" markdown>
![Setup: Do Calculate Summary Statistics, Type 1-Variable, Graph Histogram, List List 1, Freq 1](../assets/shots/stats-setup-1var.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">Setup for one variable.</figcaption>
</figure>
<figure class="shot" markdown>
![Result: one-variable statistics of List 1: mean 168.1666667, Σx = 1009, Σx² = 170343, σx = 10.51057668, sx = 11.51375988, n = 6](../assets/shots/stats-1var.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">The result.</figcaption>
</figure>
</div>

Scroll with ++k-down++ for the minimum, quartiles, median, maximum and mode. **Mode** is the most frequent value (several if they tie, *none* if no value repeats) and **Mode freq** is how often it occurs. **σx** is the population standard deviation and **sx** the sample standard deviation.

<figure class="shot" markdown>
![Further results: n = 6, minX = 152, Q1 = 160, Med = 168, Q3 = 178](../assets/shots/stats-1var-more.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">Quartiles and median.</figcaption>
</figure>

## Plots

Set **Do** to Draw Plot and press ++k-exe++. For one variable, choose the **Graph**: Histogram, Box Plot, Modified Box, Broken Line, Pie Chart, Bar Graph, Normal Probability Plot or Normal Density.

<figure class="shot" markdown>
![Box plot of List 1 from 152 to 183, with Q1 = 160, Med = 168, Q3 = 178](../assets/shots/stats-box.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">A box plot of the arm spans.</figcaption>
</figure>

## Regression

For two-variable data, set **Type** to a regression model, **XList** to List 1 and **YList** to List 2. The models are: Linear (ax+b), Linear (a+bx), Quadratic, Cubic, Quartic, Logarithm, Exponential (a·e^bx), Exponential (a·b^x), Power, Med-Med, Sinusoidal and Logistic.

<div class="shot-row" markdown>
<figure class="shot" markdown>
![Setup: Do Draw Plot, Type Linear Reg (ax+b), XList List 1, YList List 2](../assets/shots/stats-setup-reg.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">Setup for a linear regression plot.</figcaption>
</figure>
<figure class="shot" markdown>
![Scatter plot of height against arm span with the line y = 0.908x + 16.48 and r = 0.992](../assets/shots/stats-scatter.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">Draw Plot: the data and the fitted line.</figcaption>
</figure>
</div>

With **Do** set to Calculate Regression, ++k-exe++ shows the coefficients, the correlation coefficient **r**, **r²** and the mean square error **MSe**.

<figure class="shot" markdown>
![Linear Reg (ax+b): a = 0.9079708323, b = 16.47623837, r = 0.9924138015, r² = 0.9848851533, MSe = 2.096555192](../assets/shots/stats-regression.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">Calculate Regression.</figcaption>
</figure>

So height ≈ 0.908 × arm span + 16.5, with a very strong positive correlation (r = 0.992). The coefficients a, b, r and the other results are kept in ++k-catalog++ › Statistics, so you can use them in the Calculator (see [Regression and prediction](../examples/linear-regression.md)). For Med-Med, the line's three summary points are kept there too, as x₁, y₁, x₂, y₂, x₃ and y₃. These results are kept when you close the app.

On the Result tab of a regression, ++k-tools++ saves more of it: **Copy y= to Graphs** puts the fitted equation, with its coefficients, into the first empty y= of [Graphs](graphs.md), and **Residuals to a list** puts each point's y − f(x) into the first empty list.

<figure class="anim" markdown>
<video autoplay loop muted playsinline preload="metadata" width="720" height="474" poster="../../assets/video/stats-regressions-poster.webp" aria-label="Animation: on Setup, the regression Type changes from Linear to Quadratic to Exponential, and each time Draw Plot shows the data with the new fitted curve and its r or r² value"><source src="../assets/video/stats-regressions.mp4" type="video/mp4"></video>
<img class="rm-poster" src="../assets/video/stats-regressions-poster.webp" alt="Animation: on Setup, the regression Type changes from Linear to Quadratic to Exponential, and each time Draw Plot shows the data with the new fitted curve and its r or r² value" width="720" height="474" loading="lazy">
<figcaption markdown="span">Comparing models: change Type, press =, and look at the fit.</figcaption>
</figure>

## Hypothesis tests and confidence intervals

Set **Do** to Hypothesis Test. The **Test** line chooses: 1-Sample Z, 2-Sample Z, 1-Proportion Z, 2-Proportion Z, 1-Sample t, 2-Sample t, Linear Regression t, χ² Goodness-of-Fit, χ² Two-Way, 2-Sample F and ANOVA. The lines below change to match the test: the data source (lists or typed summary values), the alternative hypothesis and the parameters.

**Example:** is the mean height different from 165 cm? Choose 1-Sample t Test, **Data** List, **Alt** μ≠μ0, then select **μ0** and type ++k-1+k-6+k-5++ ++k-ok++. Set **List** to List 2 and press ++k-exe++.

<div class="shot-row" markdown>
<figure class="shot" markdown>
![Setup: Hypothesis Test, 1-Sample t Test, Data List, Alt μ≠μ0, μ0 165, List List 2, Freq 1](../assets/shots/stats-test-setup.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">Setup for a one-sample t test.</figcaption>
</figure>
<figure class="shot" markdown>
![1-Sample t Test result: t = 0.9688758106, p = 0.3771056909, df = 5, mean 169.1666667, sx = 10.5340717, n = 6](../assets/shots/stats-test-result.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">The result.</figcaption>
</figure>
</div>

The p-value is 0.377, far above 0.05, so there is no evidence that the mean height differs from 165 cm.

### Which test, and what to enter

**Data** chooses where the numbers come from: **List** (the data in lists) or **Variable** (summary values you type, such as a mean and a sample size). **Alt** is the alternative hypothesis: ≠ (two-sided), < or >.

| Test | Use it to ask | You enter |
|---|---|---|
| 1-Sample Z | is a mean equal to μ0, when σ is known? | μ0, σ, and a list or x̄ and n |
| 2-Sample Z | are two means equal, when both σ are known? | σ1, σ2, and two lists or x̄1, n1, x̄2, n2 |
| 1-Proportion Z | is a proportion equal to p0? | p0, the count of successes x, and n |
| 2-Proportion Z | are two proportions equal? | x1, n1, x2, n2 |
| 1-Sample t | is a mean equal to μ0 (σ unknown)? | μ0, and a list or x̄, sx and n |
| 2-Sample t | are two means equal (σ unknown)? | two lists or x̄1, sx1, n1, x̄2, sx2, n2; **Pooled** On assumes equal variances |
| Linear Regression t | is the slope of y on x zero (is there a linear relationship)? | XList, YList, Freq |
| χ² Goodness-of-Fit | do counts fit the expected counts? | Observed and Expected lists; df (0 works it out as categories − 1) |
| χ² Two-Way | are two classifications independent? | Observed: a matrix of counts (see [Matrices](calculator.md#matrices-and-vectors)) |
| 2-Sample F | are two variances equal? | two lists or sx1, n1, sx2, n2 |
| ANOVA | do the means of three or more groups differ? | How Many factors (1 or 2), the factor list(s) and the data (Dependnt) list |

Every test gives its statistic (z, t, χ² or F), the p-value and the degrees of freedom where there are any, then the summary values it used. A small p-value (below 0.05, say) is evidence against the null hypothesis.

### More examples

**A poll (1-Proportion Z).** 520 of 1000 people say yes. Is that evidence that the true proportion is not one half, or could it be chance? Choose 1-Proportion Z Test, **Alt** prop≠p0, **p0** 0.5, **x** 520, **n** 1000: z = 1.265, p = 0.206. Not significant: 52% is within the range chance would give.

**Two treatments (2-Proportion Z).** 45 of 100 patients improve on treatment A, 30 of 100 on treatment B. Choose 2-Proportion Z Test with **x1** 45, **n1** 100, **x2** 30, **n2** 100: z = 2.191, p = 0.0285, with p̂ = 0.375 the pooled proportion. Significant at the 5% level.

**Two classes (2-Sample t, from summary values).** Class 1: mean 78, sx 8, 25 students; class 2: mean 72, sx 10, 30 students. Choose 2-Sample t Test, **Data** Variable, **Alt** μ1≠μ2, type the six values and leave **Pooled** Off: t = 2.472, p = 0.0167, df = 52.93 (Welch's test, so df need not be a whole number).

**Is the die fair? (χ² Goodness-of-Fit).** 120 rolls gave 18, 22, 16, 25, 19 and 20 of each face. Put the counts in List 1 and six 20s (the expected counts) in List 2, and choose χ² Goodness-of-Fit Test with **Observed** List 1, **Expected** List 2, **df** 0: χ² = 2.5, p = 0.776, df = 5. No evidence that the die is biased.

**Independence (χ² Two-Way).** In a survey, 20 of 50 men and 30 of 50 women prefer option A. Store the counts as a 2 × 2 matrix, Mat A = [[20, 30], [30, 20]], and choose χ² Two-Way Test with **Observed** Mat A: χ² = 4, p = 0.0455, df = 1. The expected counts (all 25 here) are on the Result tab too.

**Three fertilisers (one-way ANOVA).** Put the fertiliser number of each plot (1, 1, 1, 1, 2, 2, 2, 2, 3, 3, 3, 3) in List 1 and the yields (23, 25, 21, 22, 28, 30, 27, 29, 24, 26, 25, 23) in List 2. Choose ANOVA, **How Many** 1, **Factor A** List 1, **Dependnt** List 2: F = 16.68, p = 0.00094, with 2 and 9 degrees of freedom. The fertilisers differ.

After a test, the **Plot** tab draws the test's distribution (normal for z, t, χ² or F) with the statistic marked and the p-value shaded: both tails for a two-sided test, one tail otherwise.

**ANOVA** is one-way (a factor list and a data list) or two-way (two factor lists). Two-way ANOVA works with any number of values in each combination of levels: when the groups are unequal it uses Type III sums of squares, and when a combination has no values, or none has two, the interaction row is left out.

For χ² tests, ++k-tools++ on the Result tab saves the details: a Goodness-of-Fit test's contributions to the first empty list, and a Two-Way test's expected counts or contributions to the first unused matrix letter.

**Confidence Interval** works the same way, with 1-Sample Z, 2-Sample Z, 1-Proportion Z, 2-Proportion Z, 1-Sample t and 2-Sample t intervals and a C-Level. It takes the same inputs as the matching test, without μ0, p0 or Alt, and gives the **Lower** and **Upper** ends: for the heights in List 2, a 1-Sample t Interval at C-Level 0.95 is 158.1 to 180.2 cm.
