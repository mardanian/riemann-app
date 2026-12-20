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

## Distribution functions in the Calculator

The same functions are in ++k-catalog++ › Distribution for use in calculations: NormPD, NormCD, InvNormCD, tPD, tCD, InvTCD, ChiPD, ChiCD, InvChiCD, FPD, FCD, InvFCD, BinomialPD, BinomialCD, InvBinomialCD, PoissonPD, PoissonCD, InvPoissonCD, GeoPD, GeoCD, InvGeoCD, HypergeoPD, HypergeoCD and InvHypergeoCD.

See the worked example [Normal distribution](../examples/normal-distribution.md).
