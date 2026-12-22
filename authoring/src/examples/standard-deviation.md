---
title: "Example: find the mean and standard deviation"
description: Worked example on Riemann. Find the mean, the population and sample standard deviation, the quartiles and the median of a data set with the Statistics tool, and see which standard deviation to use.
---

# Mean and standard deviation

*GCSE / A level · Statistics · Modern Light finish*

## Problem

Eight students recorded how many hours they slept the night before an exam:

$$4,\ 8,\ 6,\ 5,\ 3,\ 7,\ 9,\ 5$$

Find the mean, the median and the standard deviation.

## Enter the data

1. Open Statistics: {{HOME}} {{3}}.
2. Clear any old data: {{TOOLS}} {{2}} (Delete All Lists), then {{1}} to confirm.
3. Type each value into List 1 and press {{=}} after it: {{4}} {{=}} {{8}} {{=}} {{6}} {{=}} {{5}} {{=}} {{3}} {{=}} {{7}} {{=}} {{9}} {{=}} {{5}} {{=}}.

@shot ex-sd-data | Data tab: List 1 holds 4, 8, 6, 5, 3, 7, 9, 5 | The data in List 1.

## Calculate

1. Press {{TABR}} to go to **Setup**. **Do** is Calculate Summary Statistics.
2. Select **Type** with {{DOWN}} and set it to **1-Variable** with {{LEFT}} {{RIGHT}}. **List** is List 1 and **Freq** is 1.
3. Press {{=}}.

@shot ex-sd-result | One-variable (List 1): x̄ = 5.875, Σx = 47, Σx² = 305, σx = 1.899835519, sx = 2.031009601, n = 8, minX = 3, Q1 = 4.5, Med = 5.5 | The Result tab. {{DOWN}} scrolls to Q3, maxX and the mode.

- Mean: $\bar x = 5.875$ hours.
- Median: 5.5 hours.
- Standard deviation: **σx = 1.90** treating the eight students as the whole population, or **sx = 2.03** as a sample.

## Which standard deviation?

σx divides by $n$ and describes these eight values only. sx divides by $n - 1$ and estimates the standard deviation of a larger population the eight were sampled from, such as every student taking the exam. GCSE questions usually want σx; A level and university statistics (and confidence intervals and tests) use sx.

## Check

$\bar x = \frac{47}{8} = 5.875$, and with $\Sigma x^2 = 305$:

$$\sigma_x = \sqrt{\frac{\Sigma x^2}{n} - \bar x^2} = \sqrt{\frac{305}{8} - 5.875^2} = \sqrt{3.609375} = 1.8998 \quad ✓$$

$$s_x = \sigma_x\sqrt{\frac{n}{n-1}} = 1.8998 \times \sqrt{\tfrac87} = 2.0310 \quad ✓$$

In order the data are 3, 4, 5, 5, 6, 7, 8, 9, so the median is the mean of the 4th and 5th values: $\frac{5 + 6}{2} = 5.5$. ✓
