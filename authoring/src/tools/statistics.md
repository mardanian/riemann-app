---
title: "Statistics calculator: mean, standard deviation and quartiles"
description: How to enter data in Riemann's Statistics tool, use frequency tables, and calculate the mean, standard deviation, quartiles, mode and two-variable statistics, with worked examples.
---

# Statistics

Statistics works with the calculator's lists, List 1 to List 26: the same ones the [Calculator](calculator.md#lists) and the [Spreadsheet](spreadsheet.md) store. Open it with {{HOME}} {{3}}. It has four tabs: **Data**, **Setup**, **Result** and **Plot**; switch with {{TABL}} {{TABR}}. Screenshots on this page use the **Modern Light** finish.

This page covers entering data and summarising it. Three more pages cover the rest:

- [Statistics plots](statistics-plots.md): histograms, box plots, pie charts and five more, and when to use each.
- [Regression](statistics-regression.md): twelve models to fit to data, and how to choose one.
- [Tests and intervals](statistics-tests.md): eleven hypothesis tests and six confidence intervals.

The example data are the arm spans and heights (in cm) of six students:

| Arm span (List 1) | 152 | 160 | 165 | 171 | 178 | 183 |
|---|---|---|---|---|---|---|
| **Height (List 2)** | 155 | 161 | 167 | 170 | 180 | 182 |

## Enter data

On the **Data** tab, move to a cell and type a number, then press {{=}}: the value is stored and the cursor moves down. Use {{RIGHT}} and {{UP}} to get to the top of the next list; keep pressing {{RIGHT}} for List 4 and on. {{OK}} edits the selected cell and {{DEL}} deletes it.

@shot stats-data | Data tab: List 1 holds 152, 160, 165, 171, 178, 183 and List 2 holds 155, 161, 167, 170, 180, 182 | The two lists entered.

{{TOOLS}} on the Data tab has **Delete One List**, **Delete All Lists**, **Insert** (adds a 0 at the cursor) and the choices of a list's heading, below. The lists are shared, so deleting or changing one here changes it everywhere; {{UNDO}} brings it back.

### Name, fill and sort a list

Press {{UP}} from the first row to reach a list's heading, or tap it. Then {{OK}} (or a second tap) shows what you can do with the whole list.

@row
@shot stats-list-head | Data tab with two named lists, Sold and Price; the heading Sold is selected | A heading selected.
@shot stats-list-menu | Menu for List 1: Name, Fill with a Formula, Sort Ascending, Sort Descending, Clear | {{OK}}: its menu.
@endrow

- **Name…** gives the list a name of up to 12 characters. Setup, the results and the plots then show it instead of "List 1", and so do the list menus of the other tools. In a calculation the list is still List 1.
- **Fill with a Formula…** works out every value at once. {{VARIABLE}} › **List** inserts a list.
- **Sort** asks what to do when other lists are equally long: **Keep rows together** moves their values along, so that each pair stays a pair.
- **Clear** empties the list and removes its name.

A shop sold 12, 15, 9, 20 and 14 of five products, at prices of 3.50, 2.80, 5.00, 2.20 and 3.00. For the takings, fill List 3 with List 1 × List 2:

@row
@shot stats-list-formula | A box, Fill List 3 with: List 1×List 2 | The formula for List 3.
@shot stats-list-filled | List 3 holds 42, 42, 45, 44 and 42 | {{=}}: all five at once.
@endrow

Any function works, such as √(List 1) or List 1 − Mean(List 1). The list is filled **once**: if you change List 1 later, List 3 stays as it is until you fill it again. The formula is kept for that, and shows at the bottom when the heading is selected. If you want values that always follow the data, use the [Spreadsheet](spreadsheet.md).

## Setup

Press {{=}} on the Data tab to go to **Setup**. Each line has choices: select a line with {{UP}} {{DOWN}} and change it with {{LEFT}} {{RIGHT}}. Then press {{=}} (or {{OK}} on **[ Execute ]**) to run it.

- **Do**: Calculate Summary Statistics, Calculate Regression, Draw Plot, Hypothesis Test or Confidence Interval.
- **Type**: 1-Variable, or one of the twelve two-variable regression models (two-variable data). Draw Plot also has [x-y Line](statistics-plots.md#x-y-line-changes-over-time).
- **Graph**: the plot for one-variable data.
- **List** / **XList**, **YList**: which lists hold the data. {{LEFT}} {{RIGHT}} step through List 1 to 3 and any other list with data in it.
- **Compare with**, **and**: up to two more lists, for [results side by side](#compare-the-results-of-several-lists) or in the [same plot](statistics-plots.md#compare-lists).
- **Also fit**, **and**: for Draw Plot, up to two more models [through the same points](statistics-regression.md#several-models-in-one-plot).
- **XList 2**, **YList 2**: for Draw Plot, a [second group of pairs](statistics-regression.md#two-groups).
- **Classes**: for a histogram or broken line, automatic, or [your own](statistics-plots.md#choose-the-classes), also of [different widths](statistics-plots.md#classes-of-different-widths).
- **Quartiles**: for summary statistics and box plots, [how Q1 and Q3 are found](#quartiles-that-match-your-textbook).
- **Freq**: 1, or a list of frequencies.

## One-variable statistics

Set **Do** to Calculate Summary Statistics, **Type** to 1-Variable and **List** to List 1, then press {{=}}.

@row
@shot stats-setup-1var | Setup: Do Calculate Summary Statistics, Type 1-Variable, Graph Histogram, List List 1, Compare with None, Quartiles Median left out, Freq 1 | Setup for one variable.
@shot stats-1var | Result: one-variable statistics of List 1: mean 168.1666667, Σx = 1009, Σx² = 170343, σx = 10.51057668, sx = 11.51375988, n = 6 | The result.
@endrow

Scroll with {{DOWN}} for the minimum, quartiles, median, maximum and mode. **Mode** is the most frequent value (several if they tie, *none* if no value repeats) and **Mode freq** is how often it occurs. 

@shot stats-1var-more | Further results: n = 6, minX = 152, Q1 = 160, Med = 168, Q3 = 178 | Quartiles and median.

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

There is no single rule for quartiles, so your book, a spreadsheet and a calculator can give slightly different answers, all of them correct. On **Setup**, select **Quartiles** and press {{OK}}: the menu shows Q1 and Q3 of your own data by each method. Choose the one that agrees with an answer in your book.

@row
@shot stats-quartiles-menu | Menu: Median left out 13 and 26.5, Median in both halves 13 and 26.5, Position (n+1)/4 12.5 and 27.25, Position n/4 rounded up 13 and 26.5, As in Excel 13.5 and 25.75 | Five methods, for the 20 journey times in [Statistics plots](statistics-plots.md).
@shot stats-quartiles-result | Result: minX = 5, Q1 = 13.5, Med = 19, Q3 = 25.75, maxX = 65, Quartiles: As in Excel | The result names the method, unless it is the usual one.
@endrow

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

@row
@shot stats-pets-data | Data tab: List 1 holds 0, 1, 2, 3, 4 and List 2 holds 9, 12, 6, 2, 1 | The values and their frequencies.
@shot stats-pets-setup | Setup: Do Calculate Summary Statistics, Type 1-Variable, List List 1, Compare with None, Freq List 2 | **Freq** is List 2.
@endrow

@row
@shot stats-pets-result | Result: mean 1.133333333, Σx = 34, Σx² = 70, σx = 1.024152766, sx = 1.04166092, n = 30, minX = 0, Q1 = 0, Med = 1 | The mean is 1.13 pets.
@shot stats-pets-more | Scrolled down: Q1 = 0, Med = 1, Q3 = 2, maxX = 4, Mode = 1, Mode freq = 12 | {{DOWN}}: the quartiles and the mode.
@endrow

Check that **n** is 30, the number of households, and not 5: if it is 5, **Freq** is still 1. The mode is 1 pet, from 12 households.

For grouped data (0–5, 5–10, 10–20, …), type the class edges instead: see [Grouped data](statistics-plots.md#classes-of-different-widths).

### z-scores

A value's **z-score** is how many standard deviations it lies above (+) or below (−) the mean: $z = \frac{x-\bar{x}}{\sigma}$. On the Result tab, {{TOOLS}} › **z-scores to a list** works it out for every value and stores it in the first empty list. It uses σx, the population standard deviation.

### Compare the results of several lists

Three classes took the same test, eight students in each:

| | |
|---|---|
| Class A (List 1) | 52, 61, 67, 70, 74, 78, 85, 91 |
| Class B (List 2) | 48, 55, 58, 66, 71, 73, 76, 80 |
| Class C (List 3) | 60, 64, 69, 72, 75, 77, 83, 94 |

Set **Compare with** to List 2. A line **and** appears for the third list.

@row
@shot stats-side-setup | Setup: Do Calculate Summary Statistics, Type 1-Variable, List Class A, Compare with Class B, and Class C | Three lists, here with names.
@shot stats-side-result | A table with a column for each class: means 72.25, 65.875 and 74.25; standard deviations σx 11.83, 10.48 and 10.10; medians 72, 68.5 and 73.5 | One table, to 6 significant digits.
@endrow

Class C has the highest mean and the smallest spread. To see the difference, [plot them together](statistics-plots.md#compare-lists).

## Two-variable statistics

With **Do** on Calculate Summary Statistics and **Type** on any regression model, {{=}} gives the statistics of both lists: the means x̄ and ȳ, the sums, including **Σxy**, and the standard deviations. For the arm spans and heights:

@shot stats-2var | Two-variable (List 1, List 2): x̄ = 168.1666667, ȳ = 169.1666667, Σx = 1009, Σy = 1015, Σx² = 170343, Σy² = 172259, Σxy = 171291, σx = 10.51057668, σy = 9.616247825 | Statistics of the six pairs. {{DOWN}} scrolls to the rest.

These are the sums that exam formulas ask for. For example, the covariance is $\frac{\sum xy}{n} - \bar{x}\,\bar{y} = \frac{171291}{6} - 168.17 \times 169.17 = 100.3$.

## Use the results elsewhere

After a calculation, every result is in {{CATALOG}} › **Statistics**, ready to use in the [Calculator](calculator.md#statistics-results). The lists are there too, under {{VARIABLE}} › **List**.

## Worked examples

- [Mean and standard deviation](../examples/standard-deviation.md)
- [Regression and prediction](../examples/linear-regression.md)
- [A confidence interval for a mean](../examples/confidence-interval.md)
- [χ² test on survey data](../examples/chi-squared-survey.md)
