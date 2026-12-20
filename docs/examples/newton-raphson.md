---
title: "Example: Newton–Raphson iteration"
description: "Worked example on Riemann. Find the root of x³ − 2x − 5 = 0 near x = 2 by the Newton–Raphson method, written as a recurrence in the Sequences tool, with every iteration in a table."
---

# Newton–Raphson iteration

*A level / university numerical methods · Sequences · Graphite finish*

## Problem

The equation $x^3 - 2x - 5 = 0$ has a root near $x = 2$. Use the Newton–Raphson method with $x_1 = 2$ to find it to 6 decimal places.

## The iteration

With $f(x) = x^3 - 2x - 5$ and $f'(x) = 3x^2 - 2$,

$$x_{n+1} = x_n - \frac{f(x_n)}{f'(x_n)} = x_n - \frac{x_n^3 - 2x_n - 5}{3x_n^2 - 2}$$

This is a recurrence, so the Sequences tool can run it and show every step.

## Set it up

1. Open Sequences: ++k-home++ ++k-6++.
2. Choose **aₙ₊₁ from aₙ**: ++k-tools++ ++k-2++.
3. Select the formula line with ++k-down++, press ++k-ok++ to edit it and ++k-ac++ to clear it, then type the formula (++k-alpha+k-x++ is aₙ): ++k-alpha+k-x++ ++k-sub++ ++k-frac++ ++k-alpha+k-x++ ++k-pow++ ++k-3++ ++k-right++ ++k-sub++ ++k-2++ ++k-alpha+k-x++ ++k-sub++ ++k-5++ ++k-down++ ++k-3++ ++k-alpha+k-x++ ++k-sq++ ++k-sub++ ++k-2++ ++k-right++ ++k-exe++.
4. ++k-down++ to **a₁** and type ++k-2++ ++k-exe++.

<figure class="shot" markdown>
![Define tab: Type aₙ₊₁ from aₙ, aₙ₊₁ = aₙ − (aₙ³ − 2aₙ − 5)/(3aₙ² − 2), a₁ = 2, n from 1 to 8](../assets/shots/ex3-newton-define.webp){ width="720" height="581" loading=lazy }
<figcaption markdown="span">The recurrence.</figcaption>
</figure>

## Iterate

5. Press ++k-tabr++ for the Table. (++k-tools++ ++k-1++ there switches the Σ column off.)

<figure class="shot" markdown>
![Table: a₁ = 2, a₂ = 2.1, a₃ = 2.094568121, a₄ to a₈ = 2.094551482](../assets/shots/ex3-newton.webp){ width="720" height="581" loading=lazy }
<figcaption markdown="span">The iterations settle after three steps.</figcaption>
</figure>

$$x = 2.094551 \text{ (6 d.p.)}$$

## Check

$x_2 = 2 - \frac{8 - 4 - 5}{12 - 2} = 2 - \frac{-1}{10} = 2.1$, as in the table. ✓ The number of correct digits roughly doubles each step (2.1, then 2.09457, then 2.094551482), the quadratic convergence that makes Newton–Raphson fast. To confirm the root, solve the equation directly in [Equations](../tools/equations.md) (Polynomial, degree 3), or with **SolveN** in the Calculator.

This is the cubic Newton himself used to demonstrate the method.
