---
title: "Example: a binomial model for quality control"
description: "Worked example on Riemann. Use the binomial distribution to find the chance that a sampling plan rejects a good batch of components, and how well it detects a worse defect rate."
---

# Binomial quality control

*A level statistics / engineering and business · Distributions · Modern Dark finish*

## Problem

A factory makes electronic components, and normally 4% are defective. Each day an inspector tests a random sample of 50 from the day's production, and stops the line for checks if **5 or more** are defective.

1. If the defect rate is the usual 4%, what is the probability that the line is stopped unnecessarily?
2. If a fault raises the defect rate to 10%, what is the probability that the sample catches it?

## Model

The number of defectives in the sample is $X \sim \text{B}(50, p)$: 50 independent trials, each defective with probability $p$. (Strictly the sample is taken without replacement, but a day's production is large, so the binomial model is a very good approximation.)

## Part 1

1. Open Distributions (++k-home++ ++k-4++). On Setup, choose **Binomial** (++k-tools++ ++k-2++) and, on the Type line, ++k-ok++ ++k-3++ for **Cumulative X≥x**.
2. Set x = ++k-5++, n = ++k-5+k-0++ and p = ++k-0+k-dot+k-0+k-4++, pressing ++k-ok++ after each. Press ++k-exe++.

<div class="shot-row" markdown>
<figure class="shot" markdown>
![Setup: Binomial, Cumulative X≥x, x = 5, n = 50, p = 0.04](../assets/shots/ex-qc-setup.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">$P(X \ge 5)$ for $p = 0.04$.</figcaption>
</figure>
<figure class="shot" markdown>
![P = 0.04897147188, Binomial n = 50, p = 0.04, X ≥ 5](../assets/shots/ex-qc-result.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">The result.</figcaption>
</figure>
</div>

<figure class="shot" markdown>
![The distribution B(50, 0.04): bars for 0 to 8, tallest at 2, with the bars for 5 and above highlighted](../assets/shots/ex-qc-graph.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">The Graph tab: the highlighted bars are the probability of stopping the line.</figcaption>
</figure>

$P(X \ge 5) = 0.0490$: the line is stopped unnecessarily on about 1 day in 20. In hypothesis-testing language, this is the significance level of the test, the probability of a Type I error.

## Part 2

Go back to Setup (++k-tabl++ ++k-tabl++), change p to ++k-0+k-dot+k-1++ and press ++k-exe++.

<div class="shot-row" markdown>
<figure class="shot" markdown>
![P = 0.5688015932, Binomial n = 50, p = 0.1, X ≥ 5](../assets/shots/ex-qc-result10.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">$P(X \ge 5)$ for $p = 0.1$.</figcaption>
</figure>
<figure class="shot" markdown>
![The distribution B(50, 0.1), centred near 5, with the bars from 5 upwards highlighted](../assets/shots/ex-qc-graph10.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">Now most of the distribution is highlighted.</figcaption>
</figure>
</div>

$P(X \ge 5) = 0.569$: a single day's sample catches the fault only 57% of the time. The probability of *missing* it is $1 - 0.569 = 0.431$ (a Type II error).

## Answer

1. 0.0490 (3 s.f.).
2. 0.569 (3 s.f.). The plan rarely raises false alarms but often misses a rise to 10%; a larger sample does better: with n = 100 and stopping at 8 or more, false alarms stay below 5% (0.0475) and the fault is caught 79% of the time (0.794).

## Check

$P(X \ge 5) = 1 - P(X \le 4)$, and $P(X \le 4) = \sum_{k=0}^{4}\binom{50}{k}(0.04)^k(0.96)^{50-k} = 0.9510$, so $P(X\ge5) = 0.0490$. In the Calculator the same is 1 − BinomialCD(4, 50, 0.04).
