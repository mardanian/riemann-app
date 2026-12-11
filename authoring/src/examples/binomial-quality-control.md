---
title: "Example: a binomial model for quality control"
description: Worked example on Riemann. Use the binomial distribution to find the chance that a sampling plan rejects a good batch of components, and how well it detects a worse defect rate.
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

1. Open Distributions ({{HOME}} {{4}}). On Setup, choose **Binomial** ({{TOOLS}} {{2}}) and, on the Type line, {{OK}} {{3}} for **Cumulative X≥x**.
2. Set x = {{5}}, n = {{50}} and p = {{0.04}}, pressing {{OK}} after each. Press {{=}}.

@row
@shot ex-qc-setup | Setup: Binomial, Cumulative X≥x, x = 5, n = 50, p = 0.04 | $P(X \ge 5)$ for $p = 0.04$.
@shot ex-qc-result | P = 0.04897147188, Binomial n = 50, p = 0.04, X ≥ 5 | The result.
@endrow

@shot ex-qc-graph | The distribution B(50, 0.04): bars for 0 to 8, tallest at 2, with the bars for 5 and above highlighted | The Graph tab: the highlighted bars are the probability of stopping the line.

$P(X \ge 5) = 0.0490$: the line is stopped unnecessarily on about 1 day in 20. In hypothesis-testing language, this is the significance level of the test, the probability of a Type I error.

## Part 2

Go back to Setup ({{TABL}} {{TABL}}), change p to {{0.1}} and press {{=}}.

@row
@shot ex-qc-result10 | P = 0.5688015932, Binomial n = 50, p = 0.1, X ≥ 5 | $P(X \ge 5)$ for $p = 0.1$.
@shot ex-qc-graph10 | The distribution B(50, 0.1), centred near 5, with the bars from 5 upwards highlighted | Now most of the distribution is highlighted.
@endrow

$P(X \ge 5) = 0.569$: a single day's sample catches the fault only 57% of the time. The probability of *missing* it is $1 - 0.569 = 0.431$ (a Type II error).

## Answer

1. 0.0490 (3 s.f.).
2. 0.569 (3 s.f.). The plan rarely raises false alarms but often misses a rise to 10%; a larger sample does better: with n = 100 and stopping at 8 or more, false alarms stay below 5% (0.0475) and the fault is caught 79% of the time (0.794).

## Check

$P(X \ge 5) = 1 - P(X \le 4)$, and $P(X \le 4) = \sum_{k=0}^{4}\binom{50}{k}(0.04)^k(0.96)^{50-k} = 0.9510$, so $P(X\ge5) = 0.0490$. In the Calculator the same is 1 − BinomialCD(4, 50, 0.04).
