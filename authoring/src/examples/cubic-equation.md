---
title: "Example: solve a cubic equation"
description: Worked example on Riemann. Solve x³ − 6x² + 11x − 6 = 0 with the Equations tool, and check the roots with the factor theorem and the sum and product of roots.
---

# Solve a cubic equation

*A level · Equations · Graphite finish*

## Problem

Solve $x^3 - 6x^2 + 11x - 6 = 0$.

## Solve

1. Open Equations: {{HOME}} {{7}}. Choose **Polynomial** {{2}}, then $ax^3+bx^2+cx+d=0$ {{2}}.
2. Type the coefficients, pressing {{OK}} after each: {{1}} {{OK}} {{−}} {{6}} {{OK}} {{11}} {{OK}} {{−}} {{6}} {{OK}}.
3. Press {{=}}.

@shot ex3-cubic | x³ − 6x² + 11x − 6 = 0: x₁ = 1, x₂ = 2, x₃ = 3 | Three real roots.

$$x = 1, \quad x = 2 \quad\text{or}\quad x = 3$$

## Check

- Factor theorem: $f(1) = 1 - 6 + 11 - 6 = 0$, so $(x - 1)$ is a factor, and $x^3 - 6x^2 + 11x - 6 = (x-1)(x^2 - 5x + 6) = (x-1)(x-2)(x-3)$. ✓
- Sum of the roots $= 1 + 2 + 3 = 6 = -\frac ba$ ✓, and product $= 6 = -\frac da$ ✓.

Equations solves polynomials up to degree 6, and gives complex roots when there are any (see [complex roots](complex-roots.md)). To see the roots as the x-intercepts of $y = x^3 - 6x^2 + 11x - 6$, draw it in [Graphs](../tools/graphs.md) and use Solve › Root.
