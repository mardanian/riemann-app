---
title: "Hypothesis test and confidence interval calculator"
description: "How to run z, t, chi-squared, F and ANOVA tests and find confidence intervals in Riemann, with an example of each and how to read the p-value."
---

# Tests and confidence intervals

[Statistics](statistics.md) has eleven hypothesis tests and six confidence intervals. This page has an example of every one. Screenshots use the **Modern Light** finish.

## Run a test

A test asks whether data could plausibly have come about by chance if some claim, the **null hypothesis**, were true. The answer is the **p-value**: the probability of a result at least as extreme as yours if it is. A small p-value (below 0.05, say) is evidence against the null hypothesis. A large one does not prove it.

On **Setup**, set **Do** to Hypothesis Test and choose the **Test**. The lines below it change to match.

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

## Which test, and what to enter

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

You decide on **Alt** before you look at the data. ≠ asks about a difference either way; use < or > only if a difference the other way would not matter.

## Means

### One mean, σ known: 1-Sample Z

A machine fills 1000 g bags with a known standard deviation of 5 g. Ten bags weigh 1002, 998, 1005, 996, 1001, 994, 999, 1003, 992 and 997 g. Is it filling too little?

<div class="shot-row" markdown>
<figure class="shot" markdown>
![Setup: 1-Sample Z Test, Data List, Alt μ<μ0, μ0 1000, σ 5, List List 1, Freq 1](../assets/shots/stats-test-z1-setup.webp){ width="720" height="484" loading=lazy }
<figcaption markdown="span">**Alt** is μ<μ0: too little.</figcaption>
</figure>
<figure class="shot" markdown>
![z = −0.8221921916, p = 0.205483761, mean 998.7, n = 10](../assets/shots/stats-test-z1.webp){ width="720" height="484" loading=lazy }
<figcaption markdown="span">The result.</figcaption>
</figure>
</div>

The mean is 998.7 g, but p = 0.205: ten bags from a machine that is set correctly would often average this little. There is no reason to stop it.

### Two means, both σ known: 2-Sample Z

Two production lines have long records with σ = 4 and σ = 5. A sample of 40 from line 1 has mean 52.1, and 50 from line 2 have mean 49.8. Choose **Data** Variable and type the values.

<figure class="shot" markdown>
![2-Sample Z Test: z = 2.424412873, p = 0.01533316211, means 52.1 and 49.8, n1 = 40, n2 = 50](../assets/shots/stats-test-z2.webp){ width="720" height="484" loading=lazy }
<figcaption markdown="span">p = 0.015: the lines differ.</figcaption>
</figure>

### Before and after: a paired t test

Eight people's resting pulse, before and after a month of training:

| Before (List 1) | 72 | 65 | 80 | 68 | 75 | 71 | 77 | 69 |
|---|---|---|---|---|---|---|---|---|
| **After (List 2)** | 68 | 63 | 75 | 69 | 72 | 65 | 77 | 65 |

The two lists belong together, person by person, so test the **differences**. The [Calculator](calculator.md#lists) uses the same lists: work out List 1 − List 2 and store it in List 3. Then run a 1-Sample t test on List 3 with **μ0** 0 and **Alt** μ>μ0.

<div class="shot-row" markdown>
<figure class="shot" markdown>
![Calculator: List 1 − List 2 → List 3 gives {4, 2, 5, −1, 3, 6, 0, 4}](../assets/shots/stats-paired-calc.webp){ width="720" height="443" loading=lazy }
<figcaption markdown="span">The differences, in one line.</figcaption>
</figure>
<figure class="shot" markdown>
![1-Sample t Test: t = 3.365138782, p = 0.005999870952, df = 7, mean 2.875, sx = 2.416461403, n = 8](../assets/shots/stats-test-paired.webp){ width="720" height="484" loading=lazy }
<figcaption markdown="span">p = 0.006: the pulse went down.</figcaption>
</figure>
</div>

A 2-Sample t test would be wrong here: it would treat them as sixteen different people.

### Two separate groups: 2-Sample t

Class 1 has mean 78, sx 8 and 25 students; class 2 has mean 72, sx 10 and 30 students. Choose **Data** Variable, **Alt** μ1≠μ2, type the six values and leave **Pooled** Off.

<div class="shot-row" markdown>
<figure class="shot" markdown>
![2-Sample t Test: t = 2.471557664, p = 0.01670406121, df = 52.92735697](../assets/shots/stats-test-t2.webp){ width="720" height="484" loading=lazy }
<figcaption markdown="span">p = 0.017: a real difference.</figcaption>
</figure>
<figure class="shot" markdown>
![The t distribution with both tails beyond ±2.47 shaded](../assets/shots/stats-test-t2-plot.webp){ width="720" height="581" loading=lazy }
<figcaption markdown="span">The **Plot** tab shades the p-value.</figcaption>
</figure>
</div>

With **Pooled** Off this is Welch's test, so df need not be a whole number. Leave it Off unless you have a reason to assume equal variances.

## Proportions

### One proportion

520 of 1000 people say yes in a poll. Is that evidence that the true proportion is not one half? **Alt** prop≠p0, **p0** 0.5, **x** 520, **n** 1000.

<figure class="shot" markdown>
![1-Proportion Z Test: z = 1.264911064, p = 0.2059032107, p̂ = 0.52, n = 1000](../assets/shots/stats-test-p1.webp){ width="720" height="484" loading=lazy }
<figcaption markdown="span">p = 0.206: it could be chance.</figcaption>
</figure>

### Two proportions

45 of 100 patients improve on treatment A, and 30 of 100 on treatment B: **x1** 45, **n1** 100, **x2** 30, **n2** 100.

<figure class="shot" markdown>
![2-Proportion Z Test: z = 2.19089023, p = 0.02845973692, p̂1 = 0.45, p̂2 = 0.3, p̂ = 0.375](../assets/shots/stats-test-p2.webp){ width="720" height="484" loading=lazy }
<figcaption markdown="span">p = 0.028: significant at the 5% level.</figcaption>
</figure>

**p̂** is the proportion for both groups together.

## A slope: Linear Regression t

Is the relationship between arm span and height real, or could six people line up like this by chance? Choose Linear Regression t with **XList** List 1 and **YList** List 2.

<figure class="shot" markdown>
![Linear Regression t Test: t = 16.14436314, p = 8.610731818E−5, df = 4, a = 16.47623837, b = 0.9079708323, r = 0.9924138015](../assets/shots/stats-test-linreg.webp){ width="720" height="484" loading=lazy }
<figcaption markdown="span">p = 0.00009.</figcaption>
</figure>

Such a small p-value leaves no doubt that the slope is not 0. In this test the line is y = a + bx, so **b** is the slope.

## Counts: χ² tests

### Is the die fair? Goodness-of-Fit

120 rolls gave 18, 22, 16, 25, 19 and 20 of each face. Put the counts in List 1 and the expected counts, six 20s, in List 2. Leave **df** at 0, which works it out as 6 − 1.

<div class="shot-row" markdown>
<figure class="shot" markdown>
![χ² Goodness-of-Fit: χ² = 2.5, p = 0.7764950711, df = 5, contributions 0.2, 0.2, 0.8, 1.25, 0.05, 0](../assets/shots/stats-test-gof.webp){ width="720" height="484" loading=lazy }
<figcaption markdown="span">p = 0.776: no sign of a loaded die.</figcaption>
</figure>
<figure class="shot" markdown>
![The χ² distribution with 5 degrees of freedom, shaded to the right of 2.5](../assets/shots/stats-test-gof-plot.webp){ width="720" height="581" loading=lazy }
<figcaption markdown="span">The shaded area is p.</figcaption>
</figure>
</div>

**CNTRB1** to **CNTRB6** show how much each face adds to χ²: the fours (25 rolls) add the most. ++k-tools++ › **Contributions to a list** saves them to the first empty list.

To roll your own data, use [Probability](probability.md).

### Are two things related? Two-Way

In a survey, 20 of 50 men and 30 of 50 women prefer option A. Store the counts as a 2 × 2 matrix, Mat A = [[20, 30], [30, 20]], and choose χ² Two-Way with **Observed** Mat A: χ² = 4, p = 0.0455, df = 1. The expected counts (all 25 here) are on the Result tab, and ++k-tools++ saves them or the contributions to the first unused matrix letter. The [survey example](../examples/chi-squared-survey.md) goes through one step by step.

## Spread: 2-Sample F

Two machines cut 10 cm rods. Both have the right average, but is one more consistent?

| Machine 1 | 10.2 | 9.8 | 10.1 | 10.4 | 9.7 | 10.0 | 10.3 | 9.9 |
|---|---|---|---|---|---|---|---|---|
| **Machine 2** | 10.6 | 9.3 | 10.9 | 9.5 | 10.2 | 8.9 | 11.1 | 9.6 |

<figure class="shot" markdown>
![2-Sample F Test: F = 0.09274082252, p = 0.005595613037, sx1 = 0.2449489743, sx2 = 0.8043409014](../assets/shots/stats-test-f.webp){ width="720" height="484" loading=lazy }
<figcaption markdown="span">p = 0.0056: machine 1 is more consistent.</figcaption>
</figure>

## Three groups or more: ANOVA

### One factor

Which of three fertilisers gives the best yield? Put the fertiliser number of each plot (1, 1, 1, 1, 2, 2, 2, 2, 3, 3, 3, 3) in List 1 and the yields (23, 25, 21, 22, 28, 30, 27, 29, 24, 26, 25, 23) in List 2. Choose ANOVA, **How Many** 1, **Factor A** List 1, **Dependnt** List 2.

<figure class="shot" markdown>
![ANOVA: A df = 2, ss = 69.5, ms = 34.75, F = 16.68, P = 0.0009392679664; error df = 9, ss = 18.75, ms = 2.083333333](../assets/shots/stats-test-anova1.webp){ width="720" height="484" loading=lazy }
<figcaption markdown="span">P = 0.0009: the fertilisers differ.</figcaption>
</figure>

Use this rather than several t tests: each extra test is another chance of a false alarm. ANOVA says that at least one mean differs, not which one; look at the means (22.75, 28.5 and 24.5) for that.

### Two factors

Now two fertilisers (List 1) with little or plenty of water (List 2), three plots of each:

| | Little water (1) | Plenty (2) |
|---|---|---|
| **Fertiliser 1** | 14, 16, 15 | 18, 20, 19 |
| **Fertiliser 2** | 17, 15, 16 | 27, 25, 26 |

Each yield goes in List 3, with its fertiliser in List 1 and its water in List 2.

<div class="shot-row" markdown>
<figure class="shot" markdown>
![Setup: ANOVA, How Many 2 (Two-Way), Factor A List 1, Factor B List 2, Dependnt List 3](../assets/shots/stats-test-anova2-setup.webp){ width="720" height="484" loading=lazy }
<figcaption markdown="span">Two factor lists and the data.</figcaption>
</figure>
<figure class="shot" markdown>
![ANOVA: A df = 1, ss = 48, F = 48, P = 0.0001210402056; B df = 1, ss = 147, F = 147](../assets/shots/stats-test-anova2.webp){ width="720" height="484" loading=lazy }
<figcaption markdown="span"><span class="keys"><kbd class="key-k-down">▼</kbd></span> scrolls to AB and the error.</figcaption>
</figure>
</div>

Both matter. So does the interaction **AB** (F = 27, P = 0.0008): fertiliser 2 is hardly better when dry, but far better with plenty of water.

Two-way ANOVA works with any number of values in each combination. When the groups are unequal it uses Type III sums of squares. When a combination has no values, or none has two, the interaction is left out.

## Confidence intervals

A test asks about one value. A **confidence interval** gives the range of values that fit the data. Set **Do** to Confidence Interval; you enter the same things as for the matching test, without μ0, p0 or Alt, and a **C-Level** such as 0.95.

<div class="shot-row" markdown>
<figure class="shot" markdown>
![Setup: Confidence Interval, 1-Sample t Interval, Data List, C-Level 0.95, List List 2, Freq 1](../assets/shots/stats-int-t1-setup.webp){ width="720" height="443" loading=lazy }
<figcaption markdown="span">An interval for the mean height.</figcaption>
</figure>
<figure class="shot" markdown>
![1-Sample t Interval: Lower = 158.1118364, Upper = 180.2214969, df = 5, mean 169.1666667, n = 6](../assets/shots/stats-int-t1.webp){ width="720" height="443" loading=lazy }
<figcaption markdown="span">From 158.1 to 180.2 cm.</figcaption>
</figure>
</div>

Only six people, so the interval is wide. The other five, at 95% and with the data of the tests above:

| Interval | Example | Lower | Upper |
|---|---|---|---|
| 1-Sample Z | the mean mass of a bag | 995.6 | 1001.8 |
| 2-Sample Z | the difference between the lines | 0.44 | 4.16 |
| 2-Sample t | the difference between the classes | 1.13 | 10.87 |
| 1-Proportion Z | the share who say yes | 0.489 | 0.551 |
| 2-Proportion Z | the difference between the treatments | 0.017 | 0.283 |

<div class="shot-row" markdown>
<figure class="shot" markdown>
![1-Proportion Z Interval: Lower = 0.4890350501, Upper = 0.5509649499, p̂ = 0.52, n = 1000](../assets/shots/stats-int-p1.webp){ width="720" height="443" loading=lazy }
<figcaption markdown="span">The poll: 49% to 55%.</figcaption>
</figure>
<figure class="shot" markdown>
![2-Sample t Interval: Lower = 1.130657181, Upper = 10.86934282, df = 52.92735697](../assets/shots/stats-int-t2.webp){ width="720" height="443" loading=lazy }
<figcaption markdown="span">The classes: 1.1 to 10.9 marks.</figcaption>
</figure>
</div>

The intervals agree with the tests. The poll's contains 0.5, so one half is possible; the classes' does not contain 0, so there is a difference. The interval also says how big it could be, which a p-value does not. With 1000 people the poll is still uncertain by 3 percentage points: that is its **margin of error**.

See also [A confidence interval for a mean](../examples/confidence-interval.md), step by step.
