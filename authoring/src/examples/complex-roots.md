---
title: "Example: a quadratic with complex roots"
description: Worked example on Riemann. Solve x² + 2x + 5 = 0, whose discriminant is negative, and get the complex roots −1 ± 2i with the Equations tool.
---

# A quadratic with complex roots

*A level Further Maths · Equations · Forest finish*

## Problem

Solve $x^2 + 2x + 5 = 0$.

## Solve

1. Open Equations: {{HOME}} {{7}}. Choose **Polynomial** {{2}}, then $ax^2+bx+c=0$ {{1}}.
2. Type the coefficients, pressing {{OK}} after each: {{1}} {{OK}} {{2}} {{OK}} {{5}} {{OK}}.
3. Press {{=}}.

@row
@shot ex2-complex-setup | The equation 1x² + 2x + 5 = 0 in the coefficient boxes | The coefficients.
@shot ex2-complex | x² + 2x + 5 = 0: Δ = −16, x₁ = −1 + 2i, x₂ = −1 − 2i; 2 complex roots | Two complex roots.
@endrow

$$x = -1 + 2i \quad\text{or}\quad x = -1 - 2i$$

Equations gives complex roots whatever the Complex Mode setting.

## Check

$\Delta = b^2 - 4ac = 4 - 20 = -16 < 0$, so there are no real roots, and

$$x = \frac{-2 \pm \sqrt{-16}}{2} = \frac{-2 \pm 4i}{2} = -1 \pm 2i$$

The roots are a conjugate pair, as they must be for a quadratic with real coefficients: their sum is $-2 = -\frac ba$ and their product is $(-1)^2 + 2^2 = 5 = \frac ca$. ✓ Completing the square, $(x + 1)^2 + 4 = 0$, says the same.
