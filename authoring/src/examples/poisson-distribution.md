---
title: "Example: the Poisson distribution"
description: Worked example on Riemann. Calls arrive at a help desk at 2.5 a minute on average; find the probability of 4 or more calls in a minute with the Poisson distribution.
---

# The Poisson distribution

*A level / university · Distributions · Modern Light finish*

## Problem

A help desk receives on average 2.5 calls a minute, at random. Find the probability that it receives **4 or more** calls in a given minute.

## Model

The number of calls in a minute, $X$, follows a Poisson distribution with $\lambda = 2.5$. We want $P(X \ge 4)$.

## Calculate

1. Open Distributions: {{HOME}} {{4}}.
2. Choose the distribution: {{TOOLS}} {{3}} (Poisson).
3. Select **Type** with {{DOWN}}, press {{OK}} and choose **Cumulative X≥x** ({{3}}).
4. {{DOWN}} to **x** and type {{4}} {{OK}}; then **λ**: {{2}} {{.}} {{5}} {{OK}}.
5. Press {{=}}.

@row
@shot ex2-poisson-setup | Setup: Distribution Poisson, Type Cumulative X≥x, x = 4, λ = 2.5 | Setup.
@shot ex2-poisson | P = 0.2424238669 for Poisson λ = 2.5, X ≥ 4 | The result.
@endrow

$$P(X \ge 4) = 0.2424 \text{ (4 d.p.)}$$

## Check

$P(X \ge 4) = 1 - P(X \le 3)$, and

$$P(X \le 3) = e^{-2.5}\left(1 + 2.5 + \frac{2.5^2}{2} + \frac{2.5^3}{6}\right) = 0.0821 \times 9.229 = 0.7576$$

so $P(X \ge 4) = 0.2424$ ✓. In the Calculator, 1 − PoissonCD(3, 2.5) gives the same (see [distribution functions](../tools/calculator.md#distribution-functions)).

A Poisson model fits because the calls are independent, arrive one at a time, and at a constant average rate. The Graph tab ({{TABR}} from the result) draws the distribution with $X \ge 4$ shaded.
