---
title: "Regression calculator: linear, quadratic, exponential and more"
description: "Fit twelve regression models to data in Riemann (linear, quadratic, exponential, power, sinusoidal, logistic and more), with real examples and how to choose the right one."
---

# Regression

Regression finds the curve of a chosen kind that fits a set of points best. [Statistics](statistics.md) has twelve models. Screenshots on this page use the **Modern Light** finish.

## A line through the data

For two-variable data, set **Type** to a regression model, **XList** to List 1 and **YList** to List 2. Press ++k-exe++ to run it. The example is the arm spans and heights from [Statistics](statistics.md).

<div class="shot-row" markdown>
<figure class="shot" markdown>
![Setup: Do Draw Plot, Type Linear Reg (ax+b), Also fit None, XList List 1, YList List 2, XList 2 None](../assets/shots/stats-setup-reg.webp){ width="720" height="581" loading=lazy }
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

## Read y at any x

On the **Plot** tab, type a number and press ++k-exe++: a dot marks the fitted line at that x, and the bottom line gives y. ++k-left++ ++k-right++, or a tap, pick the data points instead.

If the x is beyond your data, the plot grows to show it. Be careful with such values: nothing in the data says that the pattern goes on.

## Two groups

Seedlings are grown in the light and in the shade, and their heights measured every two days:

| Day (List 1) | 2 | 4 | 6 | 8 | 10 | 12 |
|---|---|---|---|---|---|---|
| Light, cm (List 2) | 1.1 | 2.4 | 3.2 | 4.7 | 5.6 | 7.0 |
| Shade, cm (List 3) | 0.8 | 1.3 | 2.1 | 2.5 | 3.4 | 3.9 |

With **Do** on Draw Plot, set **XList 2** and **YList 2** to the second group. The days are the same for both, so XList 2 is List 1 again; the groups can also have separate x-lists.

<div class="shot-row" markdown>
<figure class="shot" markdown>
![Setup: Do Draw Plot, Type Linear Reg (ax+b), XList List 1, YList List 2, XList 2 List 1, YList 2 List 3](../assets/shots/stats-two-setup.webp){ width="720" height="581" loading=lazy }
<figcaption markdown="span">Two groups of pairs.</figcaption>
</figure>
<figure class="shot" markdown>
![Two scatter plots in one: squares and a red line for the light, circles and a less steep blue line for the shade, with both equations at the top](../assets/shots/stats-two-groups.webp){ width="720" height="581" loading=lazy }
<figcaption markdown="span">Each group has its own fitted line.</figcaption>
</figure>
</div>

The slopes answer the question. In the light the seedlings grow 0.58 cm a day, and in the shade 0.32 cm: a little over half as fast.

<figure class="shot" markdown>
![The point of the second line at x = 9 marked, with dashed lines to both axes](../assets/shots/stats-two-read.webp){ width="720" height="581" loading=lazy }
<figcaption markdown="span">Type 9 <span class="keys"><kbd class="key-k-exe">=</kbd></span>, then <span class="keys"><kbd class="key-k-down">▼</kbd></span> for the second group: the height in the shade on day 9.</figcaption>
</figure>

## Which model?

Think first about what the quantities are, then look at the plot.

| Model | Equation | Typical use |
|---|---|---|
| Linear | y = ax + b, or y = a + bx | a steady rate of change |
| Quadratic | y = ax² + bx + c | a thrown ball, stopping distances, areas |
| Cubic, Quartic | up to x³ or x⁴ | volumes, power from wind; curves that turn more than once |
| Logarithm | y = a + b·ln(x) | growth that slows down but never stops |
| Exponential | y = a·e^(bx), or y = a·b^x | growth or decay by a constant percentage |
| Power | y = a·x^b | laws of scale: areas, orbits, pendulums |
| Med-Med | y = ax + b | a line, when some points are far out |
| Sinusoidal | y = a·sin(bx + c) + d | anything that repeats: tides, seasons, sound |
| Logistic | y = c / (1 + a·e^(−bx)) | growth towards a limit |

**r** (from −1 to 1) says how close the points are to the fitted line and in which direction it slopes. **r²** is the share of the variation in y that the model explains, from 0 to 1. **MSe** is the mean square error: smaller is better, but compare it only between fits to the same data. Logarithm, Exponential and Power are fitted as straight lines after taking logarithms, so for Exponential and Power r, r² and MSe describe ln y, not y.

<figure class="anim" markdown>
<video autoplay loop muted playsinline preload="metadata" width="720" height="474" poster="../../assets/video/stats-regressions-poster.webp" aria-label="Animation: on Setup, the regression Type changes from Linear to Quadratic to Exponential, and each time Draw Plot shows the data with the new fitted curve and its r or r² value"><source src="../assets/video/stats-regressions.mp4" type="video/mp4"></video>
<img class="rm-poster" src="../assets/video/stats-regressions-poster.webp" alt="Animation: on Setup, the regression Type changes from Linear to Quadratic to Exponential, and each time Draw Plot shows the data with the new fitted curve and its r or r² value" width="720" height="474" loading="lazy">
<figcaption markdown="span">Comparing models: change Type, press =, and look at the fit.</figcaption>
</figure>

### Several models in one plot

To see which model follows the points better, draw them together. With **Do** on Draw Plot, set **Also fit** to a second model. A line **and** appears for a third. (With a second group of pairs, each group has one curve.)

<div class="shot-row" markdown>
<figure class="shot" markdown>
![Setup: Do Draw Plot, Type Linear Reg (ax+b), Also fit Quadratic Reg, and None, XList List 1, YList List 2](../assets/shots/stats-fits-setup.webp){ width="720" height="581" loading=lazy }
<figcaption markdown="span">Two models for the same points.</figcaption>
</figure>
<figure class="shot" markdown>
![Eight points with a straight line and a parabola; the parabola passes through all of them. R²: 0.941, 0.9996](../assets/shots/stats-fits-plot.webp){ width="720" height="581" loading=lazy }
<figcaption markdown="span">The curve fits; the line does not.</figcaption>
</figure>
</div>

The bottom line gives **R²** for each model, in the order they are listed. Here it is measured on y itself for every model, so the values can be compared; for Exponential and Power it can therefore differ from r² on the Result tab, which describes ln y. ++k-up++ ++k-down++ move from a point to each curve at the same x.

A more complicated model always fits at least as well as a simpler one of the same kind (a cubic contains every quadratic). Choose it only if R² is clearly better: see [below](#a-perfect-fit-can-be-a-bad-model).

## Examples

Each example has x in List 1 and y in List 2.

### Quadratic: stopping distances

| Speed (mph) | 20 | 30 | 40 | 50 | 60 | 70 |
|---|---|---|---|---|---|---|
| **Distance (m)** | 12 | 23 | 36 | 53 | 73 | 96 |

<div class="shot-row" markdown>
<figure class="shot" markdown>
![Quadratic Reg: a = 0.01571428571, b = 0.2628571429, c = 0.6, r² = 0.9999544209](../assets/shots/stats-reg-quad.webp){ width="720" height="484" loading=lazy }
<figcaption markdown="span">y = 0.0157x² + 0.263x + 0.6</figcaption>
</figure>
<figure class="shot" markdown>
![The six points and the parabola through them](../assets/shots/stats-reg-quad-plot.webp){ width="720" height="581" loading=lazy }
<figcaption markdown="span">The curve gets steeper.</figcaption>
</figure>
</div>

The term in x is the thinking distance, which grows in step with speed; the term in x² is the braking distance. Doubling your speed much more than doubles the distance.

### Cubic: power from the wind

| Wind speed (m/s) | 4 | 6 | 8 | 10 | 12 |
|---|---|---|---|---|---|
| **Power (kW)** | 66 | 230 | 540 | 1060 | 1810 |

<div class="shot-row" markdown>
<figure class="shot" markdown>
![Cubic Reg: a = 0.875, b = 3.678571429, c = −22.85714286, d = 43.2, r² = 0.999986183](../assets/shots/stats-reg-cubic.webp){ width="720" height="484" loading=lazy }
<figcaption markdown="span">The cubic's four coefficients.</figcaption>
</figure>
<figure class="shot" markdown>
![The five points and the cubic curve rising steeply](../assets/shots/stats-reg-cubic-plot.webp){ width="720" height="581" loading=lazy }
<figcaption markdown="span">Power against wind speed.</figcaption>
</figure>
</div>

Physics says that the power in wind goes with the cube of its speed, so a cubic is a natural choice.

### Logarithm: growth that slows down

A plant's height at intervals after planting:

| Weeks | 1 | 2 | 3 | 5 | 8 | 12 |
|---|---|---|---|---|---|---|
| **Height (cm)** | 12 | 19 | 23.5 | 28 | 33 | 37 |

<div class="shot-row" markdown>
<figure class="shot" markdown>
![Logarithm Reg: a = 12.09604603, b = 10.03367856, r = 0.9997411368](../assets/shots/stats-reg-log.webp){ width="720" height="484" loading=lazy }
<figcaption markdown="span">y = 12.1 + 10.0 ln(x)</figcaption>
</figure>
<figure class="shot" markdown>
![The six points and a curve that rises quickly and then flattens](../assets/shots/stats-reg-log-plot.webp){ width="720" height="581" loading=lazy }
<figcaption markdown="span">Fast at first, then slower.</figcaption>
</figure>
</div>

Each doubling of the time adds the same amount: 10.03 × ln 2 ≈ 7 cm.

### Exponential: bacteria

| Hours | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|---|
| **Bacteria** | 120 | 180 | 265 | 400 | 610 | 900 | 1350 |

<div class="shot-row" markdown>
<figure class="shot" markdown>
![Exponential Reg a·b^x: a = 119.6171666, b = 1.497895388, r² = 0.9999147131](../assets/shots/stats-reg-expb.webp){ width="720" height="484" loading=lazy }
<figcaption markdown="span">y = 119.6 × 1.498^x</figcaption>
</figure>
<figure class="shot" markdown>
![The seven points and an exponential curve](../assets/shots/stats-reg-expb-plot.webp){ width="720" height="581" loading=lazy }
<figcaption markdown="span">Growth by a constant percentage.</figcaption>
</figure>
</div>

With the form a·b^x you can read the growth directly: b = 1.498 means almost 50% more every hour. The form a·e^(bx) is the same curve, written with a growth constant; see [Half-life from data](../examples/half-life.md).

### Power: the planets

The distance of six planets from the Sun (in astronomical units) and the length of their years:

| Planet | Mercury | Venus | Earth | Mars | Jupiter | Saturn |
|---|---|---|---|---|---|---|
| **Distance** | 0.387 | 0.723 | 1 | 1.524 | 5.203 | 9.537 |
| **Year** | 0.241 | 0.615 | 1 | 1.881 | 11.86 | 29.46 |

<div class="shot-row" markdown>
<figure class="shot" markdown>
![Power Reg: a = 1.000279601, b = 1.499713433, r = 0.9999999676](../assets/shots/stats-reg-power.webp){ width="720" height="484" loading=lazy }
<figcaption markdown="span">y = x^1.5, to three figures.</figcaption>
</figure>
<figure class="shot" markdown>
![The six planets on the curve y = x^1.5](../assets/shots/stats-reg-power-plot.webp){ width="720" height="581" loading=lazy }
<figcaption markdown="span">Every planet is on the curve.</figcaption>
</figure>
</div>

So year = distance^1.5, or year² = distance³: you have found Kepler's third law.

### Sinusoidal: the length of the day

Hours of daylight in the middle of each month, at a place in northern Europe:

| Month | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **Hours** | 8.2 | 9.9 | 11.9 | 13.9 | 15.7 | 16.6 | 16.1 | 14.6 | 12.6 | 10.6 | 8.8 | 7.9 |

<div class="shot-row" markdown>
<figure class="shot" markdown>
![Sinusoidal Reg: a = 4.31293762, b = 0.514157155, c = −1.607061247, d = 12.15437331](../assets/shots/stats-reg-sin.webp){ width="720" height="484" loading=lazy }
<figcaption markdown="span">The four constants.</figcaption>
</figure>
<figure class="shot" markdown>
![The twelve points on a sine curve with its peak near month 6](../assets/shots/stats-reg-sin-plot.webp){ width="720" height="581" loading=lazy }
<figcaption markdown="span">A year of daylight.</figcaption>
</figure>
</div>

d is the average, 12.2 hours, and a is how far it swings either way, 4.3 hours. The period is $\frac{2\pi}{b} = 12.2$ months, close to the 12 it has to be. b and c are in radians.

### Logistic: a rumour

The number of people in a school who have heard a rumour:

| Day | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|---|
| **People** | 5 | 14 | 38 | 96 | 202 | 330 | 424 | 469 | 488 |

<div class="shot-row" markdown>
<figure class="shot" markdown>
![Logistic Reg: a = 99.94501032, b = 1.055821521, c = 498.4011212, MSe = 0.1371514582](../assets/shots/stats-reg-logistic.webp){ width="720" height="484" loading=lazy }
<figcaption markdown="span">c is the limit.</figcaption>
</figure>
<figure class="shot" markdown>
![The nine points on an S-shaped curve that levels off near 500](../assets/shots/stats-reg-logistic-plot.webp){ width="720" height="581" loading=lazy }
<figcaption markdown="span">Slow, fast, slow again.</figcaption>
</figure>
</div>

It looks exponential at first, but it has to stop: c = 498 is about the number of people in the school.

### Med-Med: when one point is far out

| x | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|
| **y** | 2.1 | 3.9 | 6.2 | 7.8 | 10.1 | 12.2 | 13.8 | 16.1 | 30 |

<div class="shot-row" markdown>
<figure class="shot" markdown>
![Linear regression y = 2.797x − 2.628: the line is pulled up by the last point and misses the others](../assets/shots/stats-reg-medmed-lin-plot.webp){ width="720" height="581" loading=lazy }
<figcaption markdown="span">Linear: pulled off course by one point.</figcaption>
</figure>
<figure class="shot" markdown>
![Med-Med line y = 2.033x − 0.1333 passing through the first eight points](../assets/shots/stats-reg-medmed-plot.webp){ width="720" height="581" loading=lazy }
<figcaption markdown="span">Med-Med: follows the other eight.</figcaption>
</figure>
</div>

Linear regression gives a far-out point a lot of influence. Med-Med splits the points into three groups and uses the median of each, so one bad reading hardly matters.

## A perfect fit can be a bad model

Five points and a Quartic, which has five coefficients:

<div class="shot-row" markdown>
<figure class="shot" markdown>
![Quartic Reg: a = −2.416666667, b = 28.66666667, c = −117.5833333, d = 197.3333333, e = −54, r² = 1, MSe = undefined](../assets/shots/stats-reg-quartic.webp){ width="720" height="484" loading=lazy }
<figcaption markdown="span">r² = 1.</figcaption>
</figure>
<figure class="shot" markdown>
![A curve that passes through all five points but swings up and then plunges after the last one](../assets/shots/stats-reg-quartic-plot.webp){ width="720" height="581" loading=lazy }
<figcaption markdown="span">Through every point, and useless beyond them.</figcaption>
</figure>
</div>

r² = 1 only says that the curve goes through every point, which a Quartic can always do with five. **MSe** is *undefined* because no points are left over to measure the error with. Prefer the simplest model that fits well and makes sense, and be careful with predictions outside the range of the data.

## Use the equation

On the Result tab of a regression, ++k-tools++ saves more of it: **Copy y= to Graphs** puts the fitted equation, with its coefficients, into the first empty y= of [Graphs](graphs.md), and **Residuals to a list** puts each point's y − f(x) into the first empty list.

<figure class="shot" markdown>
![Save results menu: Copy y= to Graphs, Residuals to a list, Help](../assets/shots/stats-reg-menu.webp){ width="720" height="484" loading=lazy }
<figcaption markdown="span"><span class="keys"><kbd class="key-k-tools">TOOLS</kbd></span> on the Result tab.</figcaption>
</figure>

**Plot the residuals** against x to check a model: a good one leaves them scattered around 0 with no pattern. If they form a curve, try another model.

## Worked examples

- [Regression and prediction](../examples/linear-regression.md): a line, r, and predicting from it.
- [Half-life from data](../examples/half-life.md): exponential decay.
- [The spring constant](../examples/spring-constant.md): a physics experiment.

To test whether a slope could be chance, use the [Linear Regression t test](statistics-tests.md#a-slope-linear-regression-t).
