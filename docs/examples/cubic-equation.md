---
title: "Example: solve a cubic equation"
description: "Worked example on Riemann. Solve x³ − 6x² + 11x − 6 = 0 with the Equations tool, and check the roots with the factor theorem and the sum and product of roots."
---

# Solve a cubic equation

*A level · Equations · Graphite finish*

## Problem

Solve $x^3 - 6x^2 + 11x - 6 = 0$.

## Solve

1. Open Equations: ++k-home++ ++k-7++. Choose **Polynomial** ++k-2++, then $ax^3+bx^2+cx+d=0$ ++k-2++.
2. Type the coefficients, pressing ++k-ok++ after each: ++k-1++ ++k-ok++ ++k-sub++ ++k-6++ ++k-ok++ ++k-1+k-1++ ++k-ok++ ++k-sub++ ++k-6++ ++k-ok++.
3. Press ++k-exe++.

<figure class="shot" markdown>
![x³ − 6x² + 11x − 6 = 0: x₁ = 1, x₂ = 2, x₃ = 3](../assets/shots/ex3-cubic.webp){ width="720" height="443" loading=lazy }
<figcaption markdown="span">Three real roots.</figcaption>
</figure>

$$x = 1, \quad x = 2 \quad\text{or}\quad x = 3$$

## Check

- Factor theorem: $f(1) = 1 - 6 + 11 - 6 = 0$, so $(x - 1)$ is a factor, and $x^3 - 6x^2 + 11x - 6 = (x-1)(x^2 - 5x + 6) = (x-1)(x-2)(x-3)$. ✓
- Sum of the roots $= 1 + 2 + 3 = 6 = -\frac ba$ ✓, and product $= 6 = -\frac da$ ✓.

Equations solves polynomials up to degree 6, and gives complex roots when there are any (see [complex roots](complex-roots.md)). To see the roots as the x-intercepts of $y = x^3 - 6x^2 + 11x - 6$, draw it in [Graphs](../tools/graphs.md) and use Solve › Root.
