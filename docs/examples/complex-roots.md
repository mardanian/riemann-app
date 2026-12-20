---
title: "Example: a quadratic with complex roots"
description: "Worked example on Riemann. Solve x² + 2x + 5 = 0, whose discriminant is negative, and get the complex roots −1 ± 2i with the Equations tool."
---

# A quadratic with complex roots

*A level Further Maths · Equations · Forest finish*

## Problem

Solve $x^2 + 2x + 5 = 0$.

## Solve

1. Open Equations: ++k-home++ ++k-7++. Choose **Polynomial** ++k-2++, then $ax^2+bx+c=0$ ++k-1++.
2. Type the coefficients, pressing ++k-ok++ after each: ++k-1++ ++k-ok++ ++k-2++ ++k-ok++ ++k-5++ ++k-ok++.
3. Press ++k-exe++.

<div class="shot-row" markdown>
<figure class="shot" markdown>
![The equation 1x² + 2x + 5 = 0 in the coefficient boxes](../assets/shots/ex2-complex-setup.webp){ width="720" height="443" loading=lazy }
<figcaption markdown="span">The coefficients.</figcaption>
</figure>
<figure class="shot" markdown>
![x² + 2x + 5 = 0: Δ = −16, x₁ = −1 + 2i, x₂ = −1 − 2i; 2 complex roots](../assets/shots/ex2-complex.webp){ width="720" height="581" loading=lazy }
<figcaption markdown="span">Two complex roots.</figcaption>
</figure>
</div>

$$x = -1 + 2i \quad\text{or}\quad x = -1 - 2i$$

Equations gives complex roots whatever the Complex Mode setting.

## Check

$\Delta = b^2 - 4ac = 4 - 20 = -16 < 0$, so there are no real roots, and

$$x = \frac{-2 \pm \sqrt{-16}}{2} = \frac{-2 \pm 4i}{2} = -1 \pm 2i$$

The roots are a conjugate pair, as they must be for a quadratic with real coefficients: their sum is $-2 = -\frac ba$ and their product is $(-1)^2 + 2^2 = 5 = \frac ca$. ✓ Completing the square, $(x + 1)^2 + 4 = 0$, says the same.
