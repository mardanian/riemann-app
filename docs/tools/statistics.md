---
title: "Statistics calculator: mean, standard deviation and quartiles"
description: "How to enter data in Riemann's Statistics tool, use frequency tables, and calculate the mean, standard deviation, quartiles, mode and two-variable statistics, with worked examples."
---

# Statistics

Statistics works with the calculator's lists, List 1 to List 26: the same ones the [Calculator](calculator.md#lists) and the [Spreadsheet](spreadsheet.md) store. Open it with ++k-home++ ++k-3++. It has four tabs: **Data**, **Setup**, **Result** and **Plot**; switch with ++k-tabl++ ++k-tabr++. Screenshots on this page use the **Modern Light** finish.

This page covers entering data and summarising it. Three more pages cover the rest:

- [Statistics plots](statistics-plots.md): histograms, box plots, pie charts and five more, and when to use each.
- [Regression](statistics-regression.md): twelve models to fit to data, and how to choose one.
- [Tests and intervals](statistics-tests.md): eleven hypothesis tests and six confidence intervals.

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

++k-tools++ on the Data tab has **Delete One List**, **Delete All Lists**, **Insert** (adds a 0 at the cursor) and the choices of a list's heading, below. The lists are shared, so deleting or changing one here changes it everywhere; ++k-undo++ brings it back.

### Name, fill and sort a list

Press ++k-up++ from the first row to reach a list's heading, or tap it. Then ++k-ok++ (or a second tap) shows what you can do with the whole list.

<div class="shot-row" markdown>
<figure class="shot" markdown>
![Data tab with two named lists, Sold and Price; the heading Sold is selected](../assets/shots/stats-list-head.webp){ width="720" height="581" loading=lazy }
<figcaption markdown="span">A heading selected.</figcaption>
</figure>
<figure class="shot" markdown>
![Menu for List 1: Name, Fill with a Formula, Sort Ascending, Sort Descending, Clear](../assets/shots/stats-list-menu.webp){ width="720" height="581" loading=lazy }
<figcaption markdown="span"><span class="keys"><kbd class="key-k-ok">OK</kbd></span>: its menu.</figcaption>
</figure>
</div>

- **Name…** gives the list a name of up to 12 characters. Setup, the results and the plots then show it instead of "List 1", and so do the list menus of the other tools. In a calculation the list is still List 1.
- **Fill with a Formula…** works out every value at once. ++k-var++ › **List** inserts a list.
- **Sort** asks what to do when other lists are equally long: **Keep rows together** moves their values along, so that each pair stays a pair.
- **Clear** empties the list and removes its name.

A shop sold 12, 15, 9, 20 and 14 of five products, at prices of 3.50, 2.80, 5.00, 2.20 and 3.00. For the takings, fill List 3 with List 1 × List 2:

<div class="shot-row" markdown>
<figure class="shot" markdown>
![A box, Fill List 3 with: List 1×List 2](../assets/shots/stats-list-formula.webp){ width="720" height="581" loading=lazy }
<figcaption markdown="span">The formula for List 3.</figcaption>
</figure>
<figure class="shot" markdown>
![List 3 holds 42, 42, 45, 44 and 42](../assets/shots/stats-list-filled.webp){ width="720" height="581" loading=lazy }
<figcaption markdown="span"><span class="keys"><kbd class="key-k-exe">=</kbd></span>: all five at once.</figcaption>
</figure>
</div>

Any function works, such as √(List 1) or List 1 − Mean(List 1). The list is filled **once**: if you change List 1 later, List 3 stays as it is until you fill it again. The formula is kept for that, and shows at the bottom when the heading is selected. If you want values that always follow the data, use the [Spreadsheet](spreadsheet.md).

## Setup

Press ++k-exe++ on the Data tab to go to **Setup**. Each line has choices: select a line with ++k-up++ ++k-down++ and change it with ++k-left++ ++k-right++. Then press ++k-exe++ (or ++k-ok++ on **[ Execute ]**) to run it.

- **Do**: Calculate Summary Statistics, Calculate Regression, Draw Plot, Hypothesis Test or Confidence Interval.
- **Type**: 1-Variable, or one of the twelve two-variable regression models (two-variable data). Draw Plot also has [x-y Line](statistics-plots.md#x-y-line-changes-over-time).
- **Graph**: the plot for one-variable data.
- **List** / **XList**, **YList**: which lists hold the data. ++k-left++ ++k-right++ step through List 1 to 3 and any other list with data in it.
- **Compare with**, **and**: up to two more lists, for [results side by side](#compare-the-results-of-several-lists) or in the [same plot](statistics-plots.md#compare-lists).
- **Also fit**, **and**: for Draw Plot, up to two more models [through the same points](statistics-regression.md#several-models-in-one-plot).
- **XList 2**, **YList 2**: for Draw Plot, a [second group of pairs](statistics-regression.md#two-groups).
- **Classes**: for a histogram or broken line, automatic, or [your own](statistics-plots.md#choose-the-classes), also of [different widths](statistics-plots.md#classes-of-different-widths).
- **Quartiles**: for summary statistics and box plots, [how Q1 and Q3 are found](#quartiles-that-match-your-textbook).
- **Freq**: 1, or a list of frequencies.

## One-variable statistics

Set **Do** to Calculate Summary Statistics, **Type** to 1-Variable and **List** to List 1, then press ++k-exe++.

<div class="shot-row" markdown>
<figure class="shot" markdown>
![Setup: Do Calculate Summary Statistics, Type 1-Variable, Graph Histogram, List List 1, Compare with None, Quartiles Median left out, Freq 1](../assets/shots/stats-setup-1var.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">Setup for one variable.</figcaption>
</figure>
<figure class="shot" markdown>
![Result: one-variable statistics of List 1: mean 168.1666667, Σx = 1009, Σx² = 170343, σx = 10.51057668, sx = 11.51375988, n = 6](../assets/shots/stats-1var.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">The result.</figcaption>
</figure>
</div>

Scroll with ++k-down++ for the minimum, quartiles, median, maximum and mode. **Mode** is the most frequent value (several if they tie, *none* if no value repeats) and **Mode freq** is how often it occurs. 

<figure class="shot" markdown>
![Further results: n = 6, minX = 152, Q1 = 160, Med = 168, Q3 = 178](../assets/shots/stats-1var-more.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">Quartiles and median.</figcaption>
</figure>

| Result | Meaning |
|---|---|
| x̄ | the mean |
| Σx, Σx² | the sum of the values, and of their squares |
| σx | the population standard deviation: use it when the data are everyone you are asking about |
| sx | the sample standard deviation: use it when the data are a sample from something larger |
| n | how many values |
| minX, Q1, Med, Q3, maxX | the five-number summary: smallest, lower quartile, median, upper quartile, largest |
| Mode, Mode freq | the most frequent value, and how often it occurs |

### Quartiles that match your textbook

There is no single rule for quartiles, so your book, a spreadsheet and a calculator can give slightly different answers, all of them correct. On **Setup**, select **Quartiles** and press ++k-ok++: the menu shows Q1 and Q3 of your own data by each method. Choose the one that agrees with an answer in your book.

<div class="shot-row" markdown>
<figure class="shot" markdown>
![Menu: Median left out 13 and 26.5, Median in both halves 13 and 26.5, Position (n+1)/4 12.5 and 27.25, Position n/4 rounded up 13 and 26.5, As in Excel 13.5 and 25.75](../assets/shots/stats-quartiles-menu.webp){ width="720" height="581" loading=lazy }
<figcaption markdown="span">Five methods, for the 20 journey times in [Statistics plots](statistics-plots.md).</figcaption>
</figure>
<figure class="shot" markdown>
![Result: minX = 5, Q1 = 13.5, Med = 19, Q3 = 25.75, maxX = 65, Quartiles: As in Excel](../assets/shots/stats-quartiles-result.webp){ width="720" height="581" loading=lazy }
<figcaption markdown="span">The result names the method, unless it is the usual one.</figcaption>
</figure>
</div>

| Method | Q1 is |
|---|---|
| **Median left out** (the usual one) | the median of the lower half; with an odd number of values, the middle one is in neither half |
| **Median in both halves** | the same, but the middle one is in both halves |
| **Position (n+1)/4** | the value at that position in order; between two values, in proportion |
| **Position n/4, rounded up** | the value at that position, rounded up; if n/4 is whole, halfway to the next value |
| **As in Excel** | the value at position 1 + (n − 1)/4, in proportion, like Excel's QUARTILE and QUARTILE.INC |

Q3 is found in the same way from the other end. If two methods agree, either is right for these data; try another exercise to tell them apart. Your choice is kept, and box plots and the [Spreadsheet](spreadsheet.md)'s statistics use it too.

### Example: a frequency table

Thirty households were asked how many pets they have:

| Pets (List 1) | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| **Households (List 2)** | 9 | 12 | 6 | 2 | 1 |

There is no need to type thirty numbers. Put the values in List 1 and the frequencies in List 2, and set **Freq** to List 2.

<div class="shot-row" markdown>
<figure class="shot" markdown>
![Data tab: List 1 holds 0, 1, 2, 3, 4 and List 2 holds 9, 12, 6, 2, 1](../assets/shots/stats-pets-data.webp){ width="720" height="484" loading=lazy }
<figcaption markdown="span">The values and their frequencies.</figcaption>
</figure>
<figure class="shot" markdown>
![Setup: Do Calculate Summary Statistics, Type 1-Variable, List List 1, Compare with None, Freq List 2](../assets/shots/stats-pets-setup.webp){ width="720" height="484" loading=lazy }
<figcaption markdown="span">**Freq** is List 2.</figcaption>
</figure>
</div>

<div class="shot-row" markdown>
<figure class="shot" markdown>
![Result: mean 1.133333333, Σx = 34, Σx² = 70, σx = 1.024152766, sx = 1.04166092, n = 30, minX = 0, Q1 = 0, Med = 1](../assets/shots/stats-pets-result.webp){ width="720" height="484" loading=lazy }
<figcaption markdown="span">The mean is 1.13 pets.</figcaption>
</figure>
<figure class="shot" markdown>
![Scrolled down: Q1 = 0, Med = 1, Q3 = 2, maxX = 4, Mode = 1, Mode freq = 12](../assets/shots/stats-pets-more.webp){ width="720" height="484" loading=lazy }
<figcaption markdown="span"><span class="keys"><kbd class="key-k-down">▼</kbd></span>: the quartiles and the mode.</figcaption>
</figure>
</div>

Check that **n** is 30, the number of households, and not 5: if it is 5, **Freq** is still 1. The mode is 1 pet, from 12 households.

For grouped data (0–5, 5–10, 10–20, …), type the class edges instead: see [Grouped data](statistics-plots.md#classes-of-different-widths).

### z-scores

A value's **z-score** is how many standard deviations it lies above (+) or below (−) the mean: $z = \frac{x-\bar{x}}{\sigma}$. On the Result tab, ++k-tools++ › **z-scores to a list** works it out for every value and stores it in the first empty list. It uses σx, the population standard deviation.

### Compare the results of several lists

Three classes took the same test, eight students in each:

| | |
|---|---|
| Class A (List 1) | 52, 61, 67, 70, 74, 78, 85, 91 |
| Class B (List 2) | 48, 55, 58, 66, 71, 73, 76, 80 |
| Class C (List 3) | 60, 64, 69, 72, 75, 77, 83, 94 |

Set **Compare with** to List 2. A line **and** appears for the third list.

<div class="shot-row" markdown>
<figure class="shot" markdown>
![Setup: Do Calculate Summary Statistics, Type 1-Variable, List Class A, Compare with Class B, and Class C](../assets/shots/stats-side-setup.webp){ width="720" height="581" loading=lazy }
<figcaption markdown="span">Three lists, here with names.</figcaption>
</figure>
<figure class="shot" markdown>
![A table with a column for each class: means 72.25, 65.875 and 74.25; standard deviations σx 11.83, 10.48 and 10.10; medians 72, 68.5 and 73.5](../assets/shots/stats-side-result.webp){ width="720" height="581" loading=lazy }
<figcaption markdown="span">One table, to 6 significant digits.</figcaption>
</figure>
</div>

Class C has the highest mean and the smallest spread. To see the difference, [plot them together](statistics-plots.md#compare-lists).

## Two-variable statistics

With **Do** on Calculate Summary Statistics and **Type** on any regression model, ++k-exe++ gives the statistics of both lists: the means x̄ and ȳ, the sums, including **Σxy**, and the standard deviations. For the arm spans and heights:

<figure class="shot" markdown>
![Two-variable (List 1, List 2): x̄ = 168.1666667, ȳ = 169.1666667, Σx = 1009, Σy = 1015, Σx² = 170343, Σy² = 172259, Σxy = 171291, σx = 10.51057668, σy = 9.616247825](../assets/shots/stats-2var.webp){ width="720" height="484" loading=lazy }
<figcaption markdown="span">Statistics of the six pairs. <span class="keys"><kbd class="key-k-down">▼</kbd></span> scrolls to the rest.</figcaption>
</figure>

These are the sums that exam formulas ask for. For example, the covariance is $\frac{\sum xy}{n} - \bar{x}\,\bar{y} = \frac{171291}{6} - 168.17 \times 169.17 = 100.3$.

## Use the results elsewhere

After a calculation, every result is in ++k-catalog++ › **Statistics**, ready to use in the [Calculator](calculator.md#statistics-results). The lists are there too, under ++k-var++ › **List**.

## Worked examples

- [Mean and standard deviation](../examples/standard-deviation.md)
- [Regression and prediction](../examples/linear-regression.md)
- [A confidence interval for a mean](../examples/confidence-interval.md)
- [χ² test on survey data](../examples/chi-squared-survey.md)
