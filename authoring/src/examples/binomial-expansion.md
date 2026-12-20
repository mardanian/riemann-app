---
title: "Example: a coefficient in a binomial expansion"
description: Worked example on Riemann. Find the coefficient of x³ in the expansion of (2 + 3x)⁵ with nCr, and check it against the full expansion.
---

# A coefficient in a binomial expansion

*A level · Calculator · Ivory finish*

## Problem

Find the coefficient of $x^3$ in the expansion of $(2 + 3x)^5$.

## The term

The general term of $(a + b)^n$ is $\binom{n}{r}a^{n-r}b^r$. Here $a = 2$, $b = 3x$, $n = 5$, and $x^3$ needs $r = 3$:

$$\binom53\,2^2\,(3x)^3 = \binom53 \times 2^2 \times 3^3\,x^3$$

## Calculate

1. Open the Calculator: {{HOME}} {{1}}.
2. Type {{5}} {{SHIFT ÷}} {{3}} {{×}} {{2}} {{SQ}} {{×}} {{3}} {{POW}} {{3}} {{RIGHT}} {{=}}. ({{SHIFT ÷}} is nCr, written 5C3.)

@shot ex3-binomial | 5C3 × 2² × 3³ = 1,080 | The coefficient.

The coefficient of $x^3$ is **1080**.

## Check

$\binom53 = 10$, $2^2 = 4$ and $3^3 = 27$, and $10 \times 4 \times 27 = 1080$. ✓ The whole expansion is

$$(2+3x)^5 = 32 + 240x + 720x^2 + 1080x^3 + 810x^4 + 243x^5$$

and the coefficients add up to $(2 + 3)^5 = 3125$, the value at $x = 1$. ✓ A common slip is to cube the 3 but forget it is $3x$, or to use $2^3$ instead of $2^{5-3}$.
