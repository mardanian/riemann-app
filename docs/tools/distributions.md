---
title: "Normal, binomial and Poisson distribution calculator"
description: "How to find probabilities with Riemann's Distributions tool: normal, binomial, Poisson, geometric, hypergeometric, Student t, chi-squared and F, with cumulative and inverse calculations and a graph."
---

# Distributions

Distributions calculates probabilities for eight distributions and draws them. Open it with ++k-home++ ++k-4++. It has three tabs: **Setup**, **Result** and **Graph**. Screenshots on this page use the **Modern Dark** finish.

## Choose the distribution and the calculation

On **Setup**, the first line is the **Distribution** and the second the **Type** of calculation. Select a line and press ++k-ok++ to choose from a list (or press ++k-tools++ to choose the distribution from anywhere on Setup).

<div class="shot-row" markdown>
<figure class="shot" markdown>
![The Distribution list: Normal, Binomial, Poisson, Geometric, Hypergeometric, Student t, Chi-squared, F](../assets/shots/dist-menu.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">Distribution.</figcaption>
</figure>
<figure class="shot" markdown>
![The Calculation list: Probability P(X=x), Cumulative X≤x, Cumulative X≥x, Cumulative a≤X≤b, Inverse P(X≤x)=p, Inverse P(X≥x)=p](../assets/shots/dist-type-menu.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">Type of calculation (for a discrete distribution).</figcaption>
</figure>
</div>

| Distribution | Parameters |
|---|---|
| Normal | μ, σ |
| Binomial | n, p |
| Poisson | λ |
| Geometric | p |
| Hypergeometric | N (population), M (successes in it), n (sample size) |
| Student t, Chi-squared | ν (degrees of freedom) |
| F | n, d (degrees of freedom) |

The calculations are: the probability (or density) at x, the cumulative probabilities $P(X\le x)$, $P(X\ge x)$ and $P(a\le X\le b)$, and the inverses: the x with $P(X\le x)=p$ or $P(X\ge x)=p$. For the normal and t distributions there is also an inverse for a central probability.

## Enter the values

Select a value line and type the number; press ++k-ok++ to confirm, and the next line is selected. Press ++k-exe++ to calculate.

**Example:** a quiz has 20 multiple-choice questions and a student guesses each with a 0.3 chance of being right. What is the probability of 4 or fewer correct? Choose **Binomial**, Type **Cumulative X≤x**, then x = ++k-4++, n = ++k-2+k-0++, p = ++k-0+k-dot+k-3++.

<div class="shot-row" markdown>
<figure class="shot" markdown>
![Setup: Binomial, Cumulative X≤x, x = 4, n = 20, p = 0.3](../assets/shots/dist-binomial-setup.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">Setup.</figcaption>
</figure>
<figure class="shot" markdown>
![Result: P = 0.2375077789 for Binomial n = 20, p = 0.3, X ≤ 4](../assets/shots/dist-binomial-result.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span"><span class="keys"><kbd class="key-k-exe">=</kbd></span>: the result.</figcaption>
</figure>
</div>

$P(X\le4)=0.2375$ to 4 significant figures.

### A whole list of values

To work out many values at once, put them in a list with [Statistics](statistics.md#enter-data). Then select the **x** line on Setup and press ++k-right++ until it shows the list. (Type a number to go back to a single value.)

**Example:** IQ scores are scaled to a normal distribution with μ = 100 and σ = 15. What share of people score below 85, 100, 112, 120 and 131?

<div class="shot-row" markdown>
<figure class="shot" markdown>
![Setup: Normal, Cumulative X≤x, x is the list IQ, μ = 100, σ = 15](../assets/shots/dist-list-setup.webp){ width="720" height="581" loading=lazy }
<figcaption markdown="span">x is a list, here with the name IQ.</figcaption>
</figure>
<figure class="shot" markdown>
![A table with a row for each score: z −1, 0, 0.8, 1.333, 2.067 and P(X≤x) 0.1587, 0.5, 0.7881, 0.9088, 0.9806](../assets/shots/dist-list-result.webp){ width="720" height="581" loading=lazy }
<figcaption markdown="span">A row for each value.</figcaption>
</figure>
</div>

++k-tools++ saves a column to the first empty list. The graph shows the row you selected. A list works for every distribution, with the types that ask for x.

## The graph

++k-tabr++ to the **Graph** tab draws the distribution with the probability shaded (bars for a discrete distribution, a curve for a continuous one).

<figure class="shot" markdown>
![Bar chart of the binomial distribution n = 20, p = 0.3, with bars 0 to 4 highlighted and P = 0.2375077789](../assets/shots/dist-binomial-graph.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">The Graph tab.</figcaption>
</figure>

<figure class="anim" markdown>
<video autoplay loop muted playsinline preload="metadata" width="720" height="474" poster="../../assets/video/dist-binomial-shape-poster.webp" aria-label="Animation: changing p from 0.3 to 0.5 and then 0.8 on Setup, calculating, and the binomial bar chart shifting to the right each time"><source src="../assets/video/dist-binomial-shape.mp4" type="video/mp4"></video>
<img class="rm-poster" src="../assets/video/dist-binomial-shape-poster.webp" alt="Animation: changing p from 0.3 to 0.5 and then 0.8 on Setup, calculating, and the binomial bar chart shifting to the right each time" width="720" height="474" loading="lazy">
<figcaption markdown="span">Changing a parameter and redrawing: the binomial distribution for p = 0.5 and p = 0.8.</figcaption>
</figure>

## Change P to work backwards

On the **Result** tab, press ++k-ok++ (or start typing) to enter a new probability. Riemann then works backwards and finds x. For a discrete distribution it gives the smallest x whose cumulative probability reaches the value.

<div class="shot-row" markdown>
<figure class="shot" markdown>
![Result tab with a box: New P(X≤x): finds x](../assets/shots/dist-change-p.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span"><span class="keys"><kbd class="key-k-ok">OK</kbd></span> on the Result: type a new P.</figcaption>
</figure>
<figure class="shot" markdown>
![P = 0.9520381027 with X ≤ 9 for Binomial n = 20, p = 0.3](../assets/shots/dist-inverse-result.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">With P = 0.9: x = 9, since $P(X\le9)=0.952$.</figcaption>
</figure>
</div>

Press ++k-exe++ on the Result to go back to Setup.

## Which distribution?

| Question | Distribution |
|---|---|
| a measurement that varies around an average | Normal |
| how many successes in n independent tries? | Binomial |
| how many events in a fixed time or area, at a steady average rate? | Poisson |
| how many tries until the first success? | Geometric |
| how many successes in a sample taken *without* putting items back? | Hypergeometric |
| critical values and p-values for tests | Student t, Chi-squared, F |

### Normal: the middle 95%

Light bulbs last 1200 hours on average, with standard deviation 80. Between which times do the middle 95% fail? Choose **Normal**, Type **Inverse P(a≤X≤b)=p**, p = ++k-0+k-dot+k-9+k-5++, μ = ++k-1+k-2+k-0+k-0++, σ = ++k-8+k-0++.

<div class="shot-row" markdown>
<figure class="shot" markdown>
![Setup: Normal, Inverse P(a≤X≤b)=p, p = 0.95, μ = 1200, σ = 80](../assets/shots/dist-normal-central-setup.webp){ width="720" height="443" loading=lazy }
<figcaption markdown="span">Setup.</figcaption>
</figure>
<figure class="shot" markdown>
![Normal curve with the middle 95% shaded between 1043.202881 and 1356.797119](../assets/shots/dist-normal-central-graph.webp){ width="720" height="581" loading=lazy }
<figcaption markdown="span">From 1043 to 1357 hours.</figcaption>
</figure>
</div>

**z-scores.** For the normal distribution, the Result tab also shows **z**, the number of standard deviations from the mean: $z=\frac{x-\mu}{\sigma}$. It is the number to look up in a printed table, and it lets you compare results on different scales. An IQ of 131 is $\frac{131-100}{15}=2.07$ standard deviations above the mean:

<figure class="shot" markdown>
![Result: P = 0.9806172129, Normal μ = 100, σ = 15, X ≤ 131, z = 2.066666667](../assets/shots/dist-z.webp){ width="720" height="581" loading=lazy }
<figcaption markdown="span">P and z.</figcaption>
</figure>

More normal examples, step by step: [Normal distribution](../examples/normal-distribution.md).

### Poisson: a busy hour

A help desk gets 4 calls an hour on average. How likely are 7 or more in one hour? Choose **Poisson**, Type **Cumulative X≥x**, x = ++k-7++, λ = ++k-4++.

<div class="shot-row" markdown>
<figure class="shot" markdown>
![Setup: Poisson, Cumulative X≥x, x = 7, λ = 4](../assets/shots/dist-poisson-setup.webp){ width="720" height="443" loading=lazy }
<figcaption markdown="span">Setup.</figcaption>
</figure>
<figure class="shot" markdown>
![Poisson distribution with λ = 4, the bars from 7 up highlighted; P = 0.1106739784](../assets/shots/dist-poisson-graph.webp){ width="720" height="581" loading=lazy }
<figcaption markdown="span">About 1 hour in 9.</figcaption>
</figure>
</div>

For two hours, use λ = 8. See also [The Poisson distribution](../examples/poisson-distribution.md).

### Geometric: waiting for a six

What is the chance of a six within the first 4 rolls of a die? Choose **Geometric**, Type **Cumulative X≤x**, x = ++k-4++, p = 1/6. x counts the rolls, including the successful one.

<figure class="shot" markdown>
![Geometric distribution with p = 1/6, bars 1 to 4 highlighted; P = 0.5177469136](../assets/shots/dist-geometric-graph.webp){ width="720" height="581" loading=lazy }
<figcaption markdown="span">Just over a half.</figcaption>
</figure>

Check: $1 - \left(\frac56\right)^4 = 0.5177$. ✓ The first roll is always the most likely one, though the average wait is 6 rolls.

### Hypergeometric: a hand of cards

You are dealt 5 cards from 52. What is the chance of at least 2 hearts? Choose **Hypergeometric**, Type **Cumulative X≥x**, x = ++k-2++, N = ++k-5+k-2++ (cards), M = ++k-1+k-3++ (hearts), n = ++k-5++ (dealt).

<div class="shot-row" markdown>
<figure class="shot" markdown>
![Setup: Hypergeometric, Cumulative X≥x, x = 2, N = 52, M = 13, n = 5](../assets/shots/dist-hyper-setup.webp){ width="720" height="443" loading=lazy }
<figcaption markdown="span">Setup.</figcaption>
</figure>
<figure class="shot" markdown>
![Hypergeometric distribution, bars from 2 up highlighted; P = 0.3670468187](../assets/shots/dist-hyper-graph.webp){ width="720" height="581" loading=lazy }
<figcaption markdown="span">P = 0.367.</figcaption>
</figure>
</div>

The cards are not put back, so each one changes the chances for the next. That is why this is not binomial.

### Student t, chi-squared and F: critical values

These replace the tables at the back of a statistics book.

- **t**, for a 95% confidence interval with 10 values (ν = 9): Inverse P(a≤X≤b)=p with p = ++k-0+k-dot+k-9+k-5++ gives ±2.262.
- **χ²**, the 5% critical value for ν = 5 is 11.07: Cumulative X≥x with x = ++k-1+k-1+k-dot+k-0+k-7++ gives P = 0.0500.
- **F**, the 5% critical value for n = 2, d = 9: Inverse P(X≥x)=p with p = ++k-0+k-dot+k-0+k-5++ gives 4.256.

<div class="shot-row" markdown>
<figure class="shot" markdown>
![Student t with 9 degrees of freedom, the middle 95% shaded between −2.262157163 and 2.262157163](../assets/shots/dist-t-graph.webp){ width="720" height="581" loading=lazy }
<figcaption markdown="span">t, ν = 9: ±2.262.</figcaption>
</figure>
<figure class="shot" markdown>
![Chi-squared with 5 degrees of freedom, shaded beyond 11.07; P = 0.05000961862](../assets/shots/dist-chi-graph.webp){ width="720" height="581" loading=lazy }
<figcaption markdown="span">χ², ν = 5: 5% is beyond 11.07.</figcaption>
</figure>
</div>

To run a whole test on data, use [Tests and intervals](statistics-tests.md): it gives the p-value directly.

## Distribution functions in the Calculator

The same functions are in ++k-catalog++ › Distribution for use in calculations: NormPD, NormCD, InvNormCD, tPD, tCD, InvTCD, ChiPD, ChiCD, InvChiCD, FPD, FCD, InvFCD, BinomialPD, BinomialCD, InvBinomialCD, PoissonPD, PoissonCD, InvPoissonCD, GeoPD, GeoCD, InvGeoCD, HypergeoPD, HypergeoCD and InvHypergeoCD.

## Worked examples

- [Normal distribution](../examples/normal-distribution.md)
- [The Poisson distribution](../examples/poisson-distribution.md)
- [Binomial quality control](../examples/binomial-quality-control.md)
