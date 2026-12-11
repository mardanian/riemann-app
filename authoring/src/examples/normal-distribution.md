---
title: "Example: normal distribution probabilities and inverse"
description: Worked example on Riemann. Bag masses are normally distributed with mean 502 g and standard deviation 3.5 g; find probabilities and the mass exceeded by 5% of bags with the Distributions tool.
---

# Normal distribution

*A level / first-year university · Distributions · Forest finish*

## Problem

A machine fills bags of rice. The mass $X$ grams of a bag is modelled as $X \sim N(502, 3.5^2)$.

1. Find $P(X < 498)$.
2. Find the probability that a bag has a mass between 498 g and 506 g.
3. 5% of bags are heavier than $m$ grams. Find $m$.

## Part 1

1. Open Distributions: {{HOME}} {{4}}. Select **Distribution**, press {{OK}} and choose **Normal** {{1}}.
2. Select **Type**, press {{OK}} and choose **Cumulative X≤x** {{2}}.
3. Press {{DOWN}} to the x line, then enter x = {{498}} {{OK}}, μ = {{502}} {{OK}}, σ = {{3.5}} {{OK}}. Each {{OK}} moves to the next line.
4. Press {{=}}. {{TABR}} shows the graph.

@shot ex-f-setup | Setup: Normal, Cumulative X≤x, x = 498, μ = 502, σ = 3.5 | Setup for P(X ≤ 498).

@row
@shot ex-f-p1 | Result: P = 0.1265489545 for Normal μ = 502, σ = 3.5, X ≤ 498 | $P(X\le498)$.
@shot ex-f-p1-graph | Normal curve with the area to the left of 498 shaded | The shaded area.
@endrow

$P(X < 498) = 0.1265$ (4 s.f.). For a continuous distribution, $P(X<498) = P(X\le498)$.

## Part 2

1. Press {{=}} to go back to Setup. Select **Type**, press {{OK}} and choose **Cumulative a≤X≤b** {{4}}.
2. Press {{DOWN}} to the a line and enter a = {{498}} {{OK}} and b = {{506}} {{OK}} (μ and σ are kept).
3. Press {{=}}, then {{TABR}} for the graph.

@shot ex-f-setup2 | Setup: Normal, Cumulative a≤X≤b, a = 498, b = 506, μ = 502, σ = 3.5 | Setup for P(498 ≤ X ≤ 506).

@row
@shot ex-f-p2 | Result: P = 0.7469020911 for 498 ≤ X ≤ 506 | $P(498\le X\le506)$.
@shot ex-f-p2-graph | Normal curve with the area between 498 and 506 shaded | The shaded area.
@endrow

$P(498 < X < 506) = 0.7469$ (4 s.f.).

## Part 3: the inverse

We need $m$ with $P(X > m) = 0.05$.

1. Back on Setup, select **Type**, press {{OK}} and choose **Inverse P(X≥x)=p** {{6}}.
2. Press {{DOWN}} to the p line, enter p = {{0.05}} {{OK}}, then press {{=}}, and {{TABR}} for the graph.

@shot ex-f-setup3 | Setup: Normal, Inverse P(X≥x)=p, p, μ = 502, σ = 3.5 | Choose the inverse calculation, then set p.

@video ex-f-inverse | Animation: typing p = 0.05, pressing = to get x = 507.7569877, then the graph with the upper 5% tail shaded beyond a red line at 507.76 | Typing p = 0.05 and calculating.

@row
@shot ex-f-inv | Result: x = 507.7569877 for P(X ≥ x) = 0.05 | $m = 507.76$
@shot ex-f-inv-graph | Normal curve with the upper tail beyond 507.76 shaded and marked with a red line | The upper 5% tail.
@endrow

$m = 507.8$ g (4 s.f.).

## Check

Standardising, $z = \frac{498 - 502}{3.5} = -1.143$ and $\Phi(-1.143) = 0.1265$. ✓ For part 2 the interval is symmetric about the mean, so the probability is $1 - 2 \times 0.1265 = 0.7469$. ✓ For part 3, $m = 502 + 1.6449 \times 3.5 = 507.76$, using $z = 1.6449$ for the upper 5%. ✓
