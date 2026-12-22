---
title: "Example: find the mean and standard deviation"
description: "Worked example on Riemann. Find the mean, the population and sample standard deviation, the quartiles and the median of a data set with the Statistics tool, and see which standard deviation to use."
---

# Mean and standard deviation

*GCSE / A level · Statistics · Modern Light finish*

## Problem

Eight students recorded how many hours they slept the night before an exam:

$$4,\ 8,\ 6,\ 5,\ 3,\ 7,\ 9,\ 5$$

Find the mean, the median and the standard deviation.

## Enter the data

1. Open Statistics: ++k-home++ ++k-3++.
2. Clear any old data: ++k-tools++ ++k-2++ (Delete All Lists), then ++k-1++ to confirm.
3. Type each value into List 1 and press ++k-exe++ after it: ++k-4++ ++k-exe++ ++k-8++ ++k-exe++ ++k-6++ ++k-exe++ ++k-5++ ++k-exe++ ++k-3++ ++k-exe++ ++k-7++ ++k-exe++ ++k-9++ ++k-exe++ ++k-5++ ++k-exe++.

<figure class="shot" markdown>
![Data tab: List 1 holds 4, 8, 6, 5, 3, 7, 9, 5](../assets/shots/ex-sd-data.webp){ width="720" height="581" loading=lazy }
<figcaption markdown="span">The data in List 1.</figcaption>
</figure>

## Calculate

1. Press ++k-tabr++ to go to **Setup**. **Do** is Calculate Summary Statistics.
2. Select **Type** with ++k-down++ and set it to **1-Variable** with ++k-left++ ++k-right++. **List** is List 1 and **Freq** is 1.
3. Press ++k-exe++.

<figure class="shot" markdown>
![One-variable (List 1): x̄ = 5.875, Σx = 47, Σx² = 305, σx = 1.899835519, sx = 2.031009601, n = 8, minX = 3, Q1 = 4.5, Med = 5.5](../assets/shots/ex-sd-result.webp){ width="720" height="484" loading=lazy }
<figcaption markdown="span">The Result tab. <span class="keys"><kbd class="key-k-down">▼</kbd></span> scrolls to Q3, maxX and the mode.</figcaption>
</figure>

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
