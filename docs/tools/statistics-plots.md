---
title: "Histogram, box plot and pie chart maker"
description: "How to draw histograms, box plots with outliers, pie charts, bar graphs, broken lines and normal probability plots in Riemann, and when to use each one."
---

# Statistics plots

[Statistics](statistics.md) draws eight plots of one list of data, compares up to three lists, and draws scatter plots with a fitted curve. You can read values off every plot. Screenshots on this page use the **Modern Light** finish.

## Draw a plot

1. Enter the data on the **Data** tab and press ++k-exe++ for **Setup**.
2. Set **Do** to Draw Plot and **Type** to 1-Variable.
3. Choose the **Graph** with ++k-left++ ++k-right++, and the **List**. If the data are a frequency table, set **Freq** to the list of frequencies.
4. Press ++k-exe++.

<figure class="shot" markdown>
![Setup: Do Draw Plot, Type 1-Variable, Graph Histogram, List List 1, Compare with None, Classes Auto, Freq 1](../assets/shots/stats-plot-setup.webp){ width="720" height="484" loading=lazy }
<figcaption markdown="span">Setup for a histogram.</figcaption>
</figure>

## Which plot?

| You want to see | Graph |
|---|---|
| the shape of measured data | Histogram, Broken Line |
| the median and spread at a glance | Box Plot |
| the same, with unusual values marked | Modified Box |
| how often each separate value occurs | Bar Graph |
| shares of a whole | Pie Chart |
| whether the data could be normal | Normal Probability Plot |
| the normal curve with the data's mean and spread | Normal Density |
| how two quantities are related | a scatter plot: see [Regression](statistics-regression.md) |

## Histogram and broken line

The journey times to school of 20 students, in minutes:

5, 8, 10, 12, 12, 14, 15, 15, 15, 18, 20, 20, 22, 25, 25, 28, 30, 35, 40, 65

A **Histogram** groups them into classes of equal width, which Riemann chooses unless you [set them](#choose-the-classes). A value on a boundary counts in the class above it, so 20 is in 20–30. A **Broken Line** joins the middles of the tops of the same classes.

<div class="shot-row" markdown>
<figure class="shot" markdown>
![Histogram with classes of width 10 from 0 to 70: 2, 8, 6, 2, 1, 0 and 1 values](../assets/shots/stats-plot-histogram.webp){ width="720" height="581" loading=lazy }
<figcaption markdown="span">Histogram: 8 students take from 10 to 20 minutes.</figcaption>
</figure>
<figure class="shot" markdown>
![Broken line through the class midpoints 5, 15, 25, 35, 45, 55, 65 at heights 2, 8, 6, 2, 1, 0, 1](../assets/shots/stats-plot-broken.webp){ width="720" height="581" loading=lazy }
<figcaption markdown="span">Broken line for the same data.</figcaption>
</figure>
</div>

The data are **skewed to the right**: most journeys are short, with a long tail of longer ones. That pulls the mean (21.7) above the median (19).

### Choose the classes

An exercise often says which classes to use, such as 5–20, 20–35, 35–50 and so on. On **Setup**, change **Classes** to Set with ++k-right++. **Start** and **Width** appear with the automatic values: select each, type your own and press ++k-exe++.

<div class="shot-row" markdown>
<figure class="shot" markdown>
![Setup: Classes Set, Start 5, Width 15; the bottom line says from 5, width 15: 5 classes](../assets/shots/stats-classes-setup.webp){ width="720" height="581" loading=lazy }
<figcaption markdown="span">Classes of 15 from 5.</figcaption>
</figure>
<figure class="shot" markdown>
![Histogram with edges at 5, 20, 35, 50, 65 and 80; the bar from 20 to 35 is picked and holds 7 values](../assets/shots/stats-classes-plot.webp){ width="720" height="581" loading=lazy }
<figcaption markdown="span"><span class="keys"><kbd class="key-k-left">◀</kbd></span> <span class="keys"><kbd class="key-k-right">▶</kbd></span> read the bars.</figcaption>
</figure>
</div>

Values below **Start** are not in the histogram, and the bottom line says how many there are.

How much does the shape depend on the classes? On the **Plot** tab, ++k-add++ makes them narrower and ++k-sub++ wider:

<figure class="shot" markdown>
![The same data in classes of width 5: a more ragged shape with gaps](../assets/shots/stats-classes-narrow.webp){ width="720" height="581" loading=lazy }
<figcaption markdown="span">Width 5: more detail, but also more chance bumps.</figcaption>
</figure>

All classes have the same width. For classes of different widths, where the height of a bar is the frequency density, work out the densities and draw them by hand or with [Python](python.md).

## Box plot and outliers

A **Box Plot** shows the five-number summary: the box goes from Q1 to Q3 with a line at the median, and the whiskers reach the smallest and largest values. A **Modified Box** marks **outliers** separately: values more than 1.5 × (Q3 − Q1) outside the box.

<div class="shot-row" markdown>
<figure class="shot" markdown>
![Box plot with whiskers at 5 and 65 and the box from 13 to 26.5, median 19](../assets/shots/stats-plot-box.webp){ width="720" height="581" loading=lazy }
<figcaption markdown="span">Box Plot: the whisker runs to 65.</figcaption>
</figure>
<figure class="shot" markdown>
![Modified box plot: whiskers at 5 and 40, the box from 13 to 26.5, median 19, and a separate point at 65](../assets/shots/stats-plot-modbox.webp){ width="720" height="581" loading=lazy }
<figcaption markdown="span">Modified Box: 65 is an outlier.</figcaption>
</figure>
</div>

Here Q3 − Q1 = 13.5, so the limit is 26.5 + 1.5 × 13.5 = 46.75. The 65-minute journey is beyond it. An outlier is not a mistake by itself: check the value, and then decide.

## Bar graph and pie chart

Use these for a small number of separate values, such as the pets of 30 households (List 1: 0, 1, 2, 3, 4; **Freq** List 2: 9, 12, 6, 2, 1).

<div class="shot-row" markdown>
<figure class="shot" markdown>
![Bar graph: 0 has 9, 1 has 12, 2 has 6, 3 has 2, 4 has 1](../assets/shots/stats-plot-bar.webp){ width="720" height="581" loading=lazy }
<figcaption markdown="span">Bar Graph: a bar for each value.</figcaption>
</figure>
<figure class="shot" markdown>
![Pie chart: 0 is 30%, 1 is 40%, 2 is 20%, 3 is 6.7%, 4 is 3.3%](../assets/shots/stats-plot-pie.webp){ width="720" height="581" loading=lazy }
<figcaption markdown="span">Pie Chart: each value and its share.</figcaption>
</figure>
</div>

A bar graph makes it easier to compare values; a pie chart is better for shares of the whole. For bar charts with names, such as colours or countries, use the [Spreadsheet](spreadsheet.md).

## Compare lists

How long do three makes of battery last? Twelve of each were tested, and the hours noted:

| | |
|---|---|
| Make A (List 1) | 21, 23, 24, 24, 25, 26, 26, 27, 28, 29, 30, 32 |
| Make B (List 2) | 15, 18, 22, 25, 28, 30, 33, 35, 37, 40, 42, 46 |
| Make C (List 3) | 17, 18, 18, 19, 20, 20, 21, 21, 22, 23, 24, 36 |

On **Setup**, set **Compare with** to List 2. A line **and** appears for a third list.

<div class="shot-row" markdown>
<figure class="shot" markdown>
![Setup: Do Draw Plot, Type 1-Variable, Graph Modified Box, List List 1, Compare with List 2, and List 3, Freq 1](../assets/shots/stats-compare-setup.webp){ width="720" height="581" loading=lazy }
<figcaption markdown="span">Three lists in one plot.</figcaption>
</figure>
<figure class="shot" markdown>
![Three box plots, one above the other on one scale: List 1 is narrow around 26, List 2 is wide around 31.5, List 3 is narrow around 20.5 with an outlier at 36](../assets/shots/stats-compare-box.webp){ width="720" height="581" loading=lazy }
<figcaption markdown="span">The bottom line gives the three medians.</figcaption>
</figure>
</div>

Make B has the highest median, but it is also the least predictable: some last 15 hours, some 46. Make A is the safer choice if you must know that a battery will last 20 hours. One battery of make C lasted unusually long.

Histograms are drawn one above the other too, with the same classes and the same scale, so the bars can be compared directly:

<figure class="shot" markdown>
![Three histograms, one above the other, with the same classes: List 2 is spread over all of them, Lists 1 and 3 are concentrated in a few](../assets/shots/stats-compare-hist.webp){ width="720" height="581" loading=lazy }
<figcaption markdown="span">The same data as histograms.</figcaption>
</figure>

**Broken Line** and **Normal Density** draw the lists in one plot, each in its own colour. The other graphs show one list. **Freq** applies to every list in the plot.

## Read values off a plot

| Key | What it does |
|---|---|
| ++k-left++ ++k-right++ | the next value: a bar, a point, a sector, or the parts of a box plot |
| ++k-up++ ++k-down++ | the same place in another list |
| a number, then ++k-exe++ | on **Normal Density** and scatter plots: the height of the curve at that x |

You can also tap a bar or point. Tap it again to clear the reading.

<div class="shot-row" markdown>
<figure class="shot" markdown>
![The median of List 2 marked with a dot and a dashed line to the axis: List 2, Med = 31.5](../assets/shots/stats-trace-box.webp){ width="720" height="581" loading=lazy }
<figcaption markdown="span">The median of make B.</figcaption>
</figure>
<figure class="shot" markdown>
![A bar of List 3 highlighted, with its class and count on the bottom line](../assets/shots/stats-trace-hist.webp){ width="720" height="581" loading=lazy }
<figcaption markdown="span">One bar of make C, with its class and count.</figcaption>
</figure>
</div>

For y at any x on a fitted line, see [Regression](statistics-regression.md#read-y-at-any-x).

## Is it normal?

Many tests assume that the data come from a normal distribution. A **Normal Probability Plot** is a quick check: if the points lie close to the straight line, a normal distribution is reasonable. If they bend away from it, it is not.

The masses of 15 eggs, in grams: 52, 55, 56, 58, 58, 59, 60, 60, 61, 62, 63, 63, 65, 66, 70.

<div class="shot-row" markdown>
<figure class="shot" markdown>
![Normal probability plot of the egg masses: the points lie close to the line](../assets/shots/stats-plot-npp.webp){ width="720" height="581" loading=lazy }
<figcaption markdown="span">Egg masses: close to the line.</figcaption>
</figure>
<figure class="shot" markdown>
![Normal probability plot of the journey times: the points curve away from the line at both ends](../assets/shots/stats-plot-npp-skew.webp){ width="720" height="581" loading=lazy }
<figcaption markdown="span">Journey times: a clear curve, so not normal.</figcaption>
</figure>
</div>

**Normal Density** draws the normal curve with the mean and standard deviation (σx) of the data:

<figure class="shot" markdown>
![Normal curve centred on 60.53 with standard deviation 4.425](../assets/shots/stats-plot-density.webp){ width="720" height="581" loading=lazy }
<figcaption markdown="span">The normal model for the egg masses: N(60.53, 4.425).</figcaption>
</figure>

To find probabilities from this model, such as an egg over 65 g, put the two numbers into [Distributions](distributions.md).
