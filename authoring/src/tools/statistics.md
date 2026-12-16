---
title: Statistics — summary statistics, regression and tests
description: How to enter data in Riemann's Statistics tool, calculate one- and two-variable statistics, fit regressions, draw plots, and run hypothesis tests and confidence intervals.
---

# Statistics

Statistics works with up to three lists of data. Open it with {{HOME}} {{3}}. It has four tabs: **Data**, **Setup**, **Result** and **Plot**; switch with {{TABL}} {{TABR}}. Screenshots on this page use the **Modern Light** finish.

The example data are the arm spans and heights (in cm) of six students:

| Arm span (List 1) | 152 | 160 | 165 | 171 | 178 | 183 |
|---|---|---|---|---|---|---|
| **Height (List 2)** | 155 | 161 | 167 | 170 | 180 | 182 |

## Enter data

On the **Data** tab, move to a cell and type a number, then press {{=}}: the value is stored and the cursor moves down. Use {{RIGHT}} and {{UP}} to get to the top of the next list. {{OK}} edits the selected cell and {{DEL}} deletes it.

@shot stats-data | Data tab: List 1 holds 152, 160, 165, 171, 178, 183 and List 2 holds 155, 161, 167, 170, 180, 182 | The two lists entered.

{{TOOLS}} on the Data tab has **Delete One List**, **Delete All Lists**, **Insert** (adds a 0 at the cursor), **Sort Ascending** and **Sort Descending**.

## Setup

Press {{=}} on the Data tab to go to **Setup**. Each line has choices: select a line with {{UP}} {{DOWN}} and change it with {{LEFT}} {{RIGHT}}. Then press {{=}} (or {{OK}} on **[ Execute ]**) to run it.

- **Do**: Calculate Summary Statistics, Calculate Regression, Draw Plot, Hypothesis Test or Confidence Interval.
- **Type**: 1-Variable, or one of the twelve two-variable regression models (two-variable data).
- **Graph**: the plot for one-variable data.
- **List** / **XList**, **YList**: which lists hold the data.
- **Freq**: 1, or a list of frequencies.

## One-variable statistics

Set **Do** to Calculate Summary Statistics, **Type** to 1-Variable and **List** to List 1, then press {{=}}.

@row
@shot stats-setup-1var | Setup: Do Calculate Summary Statistics, Type 1-Variable, Graph Histogram, List List 1, Freq 1 | Setup for one variable.
@shot stats-1var | Result: one-variable statistics of List 1: mean 168.1666667, Σx = 1009, Σx² = 170343, σx = 10.51057668, sx = 11.51375988, n = 6 | The result.
@endrow

Scroll with {{DOWN}} for the minimum, quartiles, median and maximum. **σx** is the population standard deviation and **sx** the sample standard deviation.

@shot stats-1var-more | Further results: n = 6, minX = 152, Q1 = 160, Med = 168, Q3 = 178 | Quartiles and median.

## Plots

Set **Do** to Draw Plot and press {{=}}. For one variable, choose the **Graph**: Histogram, Box Plot, Modified Box, Broken Line, Pie Chart, Bar Graph, Normal Probability Plot or Normal Density.

@shot stats-box | Box plot of List 1 from 152 to 183, with Q1 = 160, Med = 168, Q3 = 178 | A box plot of the arm spans.

## Regression

For two-variable data, set **Type** to a regression model, **XList** to List 1 and **YList** to List 2. The models are: Linear (ax+b), Linear (a+bx), Quadratic, Cubic, Quartic, Logarithm, Exponential (a·e^bx), Exponential (a·b^x), Power, Med-Med, Sinusoidal and Logistic.

@row
@shot stats-setup-reg | Setup: Do Draw Plot, Type Linear Reg (ax+b), XList List 1, YList List 2 | Setup for a linear regression plot.
@shot stats-scatter | Scatter plot of height against arm span with the line y = 0.908x + 16.48 and r = 0.992 | Draw Plot: the data and the fitted line.
@endrow

With **Do** set to Calculate Regression, {{=}} shows the coefficients, the correlation coefficient **r**, **r²** and the mean square error **MSe**.

@shot stats-regression | Linear Reg (ax+b): a = 0.9079708323, b = 16.47623837, r = 0.9924138015, r² = 0.9848851533, MSe = 2.096555192 | Calculate Regression.

So height ≈ 0.908 × arm span + 16.5, with a very strong positive correlation (r = 0.992). The coefficients a, b, r and the other results are kept in {{CATALOG}} › Statistics, so you can use them in the Calculator (see [Regression and prediction](../examples/linear-regression.md)). For Med-Med, the line's three summary points are kept there too, as x₁, y₁, x₂, y₂, x₃ and y₃. These results are kept when you close the app.

On the Result tab of a regression, {{TOOLS}} saves more of it: **Copy y= to Graphs** puts the fitted equation, with its coefficients, into the first empty y= of [Graphs](graphs.md), and **Residuals to a list** puts each point's y − f(x) into the first empty list.

@video stats-regressions | Animation: on Setup, the regression Type changes from Linear to Quadratic to Exponential, and each time Draw Plot shows the data with the new fitted curve and its r or r² value | Comparing models: change Type, press =, and look at the fit.

## Hypothesis tests and confidence intervals

Set **Do** to Hypothesis Test. The **Test** line chooses: 1-Sample Z, 2-Sample Z, 1-Proportion Z, 2-Proportion Z, 1-Sample t, 2-Sample t, Linear Regression t, χ² Goodness-of-Fit, χ² Two-Way, 2-Sample F and ANOVA. The lines below change to match the test: the data source (lists or typed summary values), the alternative hypothesis and the parameters.

**Example:** is the mean height different from 165 cm? Choose 1-Sample t Test, **Data** List, **Alt** μ≠μ0, then select **μ0** and type {{165}} {{OK}}. Set **List** to List 2 and press {{=}}.

@row
@shot stats-test-setup | Setup: Hypothesis Test, 1-Sample t Test, Data List, Alt μ≠μ0, μ0 165, List List 2, Freq 1 | Setup for a one-sample t test.
@shot stats-test-result | 1-Sample t Test result: t = 0.9688758106, p = 0.3771056909, df = 5, mean 169.1666667, sx = 10.5340717, n = 6 | The result.
@endrow

The p-value is 0.377, far above 0.05, so there is no evidence that the mean height differs from 165 cm.

After a test, the **Plot** tab draws the test's distribution (normal for z, t, χ² or F) with the statistic marked and the p-value shaded: both tails for a two-sided test, one tail otherwise.

**ANOVA** is one-way (a factor list and a data list) or two-way (two factor lists). Two-way ANOVA works with any number of values in each combination of levels: when the groups are unequal it uses Type III sums of squares, and when a combination has no values, or none has two, the interaction row is left out.

For χ² tests, {{TOOLS}} on the Result tab saves the details: a Goodness-of-Fit test's contributions to the first empty list, and a Two-Way test's expected counts or contributions to the first unused matrix letter.

**Confidence Interval** works the same way, with 1-Sample Z, 2-Sample Z, 1-Proportion Z, 2-Proportion Z, 1-Sample t and 2-Sample t intervals and a C-Level.
