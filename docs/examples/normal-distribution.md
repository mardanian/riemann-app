---
title: "Example: normal distribution probabilities and inverse"
description: "Worked example on Riemann. Bag masses are normally distributed with mean 502 g and standard deviation 3.5 g; find probabilities and the mass exceeded by 5% of bags with the Distributions tool."
---

# Normal distribution

*A level / first-year university · Distributions · Forest finish*

## Problem

A machine fills bags of rice. The mass $X$ grams of a bag is modelled as $X \sim N(502, 3.5^2)$.

1. Find $P(X < 498)$.
2. Find the probability that a bag has a mass between 498 g and 506 g.
3. 5% of bags are heavier than $m$ grams. Find $m$.

## Part 1

1. Open Distributions: ++k-home++ ++k-4++. Select **Distribution**, press ++k-ok++ and choose **Normal** ++k-1++.
2. Select **Type**, press ++k-ok++ and choose **Cumulative X≤x** ++k-2++.
3. Press ++k-down++ to the x line, then enter x = ++k-4+k-9+k-8++ ++k-ok++, μ = ++k-5+k-0+k-2++ ++k-ok++, σ = ++k-3+k-dot+k-5++ ++k-ok++. Each ++k-ok++ moves to the next line.
4. Press ++k-exe++. ++k-tabr++ shows the graph.

<figure class="shot" markdown>
![Setup: Normal, Cumulative X≤x, x = 498, μ = 502, σ = 3.5](../assets/shots/ex-f-setup.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">Setup for P(X ≤ 498).</figcaption>
</figure>

<div class="shot-row" markdown>
<figure class="shot" markdown>
![Result: P = 0.1265489545 for Normal μ = 502, σ = 3.5, X ≤ 498](../assets/shots/ex-f-p1.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">$P(X\le498)$.</figcaption>
</figure>
<figure class="shot" markdown>
![Normal curve with the area to the left of 498 shaded](../assets/shots/ex-f-p1-graph.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">The shaded area.</figcaption>
</figure>
</div>

$P(X < 498) = 0.1265$ (4 s.f.). For a continuous distribution, $P(X<498) = P(X\le498)$.

## Part 2

1. Press ++k-exe++ to go back to Setup. Select **Type**, press ++k-ok++ and choose **Cumulative a≤X≤b** ++k-4++.
2. Press ++k-down++ to the a line and enter a = ++k-4+k-9+k-8++ ++k-ok++ and b = ++k-5+k-0+k-6++ ++k-ok++ (μ and σ are kept).
3. Press ++k-exe++, then ++k-tabr++ for the graph.

<figure class="shot" markdown>
![Setup: Normal, Cumulative a≤X≤b, a = 498, b = 506, μ = 502, σ = 3.5](../assets/shots/ex-f-setup2.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">Setup for P(498 ≤ X ≤ 506).</figcaption>
</figure>

<div class="shot-row" markdown>
<figure class="shot" markdown>
![Result: P = 0.7469020911 for 498 ≤ X ≤ 506](../assets/shots/ex-f-p2.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">$P(498\le X\le506)$.</figcaption>
</figure>
<figure class="shot" markdown>
![Normal curve with the area between 498 and 506 shaded](../assets/shots/ex-f-p2-graph.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">The shaded area.</figcaption>
</figure>
</div>

$P(498 < X < 506) = 0.7469$ (4 s.f.).

## Part 3: the inverse

We need $m$ with $P(X > m) = 0.05$.

1. Back on Setup, select **Type**, press ++k-ok++ and choose **Inverse P(X≥x)=p** ++k-6++.
2. Press ++k-down++ to the p line, enter p = ++k-0+k-dot+k-0+k-5++ ++k-ok++, then press ++k-exe++, and ++k-tabr++ for the graph.

<figure class="shot" markdown>
![Setup: Normal, Inverse P(X≥x)=p, p, μ = 502, σ = 3.5](../assets/shots/ex-f-setup3.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">Choose the inverse calculation, then set p.</figcaption>
</figure>

<figure class="anim" markdown>
<video autoplay loop muted playsinline preload="metadata" width="720" height="474" poster="../../assets/video/ex-f-inverse-poster.webp" aria-label="Animation: typing p = 0.05, pressing = to get x = 507.7569877, then the graph with the upper 5% tail shaded beyond a red line at 507.76"><source src="../assets/video/ex-f-inverse.mp4" type="video/mp4"></video>
<img class="rm-poster" src="../assets/video/ex-f-inverse-poster.webp" alt="Animation: typing p = 0.05, pressing = to get x = 507.7569877, then the graph with the upper 5% tail shaded beyond a red line at 507.76" width="720" height="474" loading="lazy">
<figcaption markdown="span">Typing p = 0.05 and calculating.</figcaption>
</figure>

<div class="shot-row" markdown>
<figure class="shot" markdown>
![Result: x = 507.7569877 for P(X ≥ x) = 0.05](../assets/shots/ex-f-inv.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">$m = 507.76$</figcaption>
</figure>
<figure class="shot" markdown>
![Normal curve with the upper tail beyond 507.76 shaded and marked with a red line](../assets/shots/ex-f-inv-graph.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">The upper 5% tail.</figcaption>
</figure>
</div>

$m = 507.8$ g (4 s.f.).

## Check

Standardising, $z = \frac{498 - 502}{3.5} = -1.143$ and $\Phi(-1.143) = 0.1265$. ✓ For part 2 the interval is symmetric about the mean, so the probability is $1 - 2 \times 0.1265 = 0.7469$. ✓ For part 3, $m = 502 + 1.6449 \times 3.5 = 507.76$, using $z = 1.6449$ for the upper 5%. ✓
