---
title: "Inequality solver: quadratic and polynomial inequalities"
description: "Solve polynomial inequalities of degree 2 to 6 with Riemann's Inequalities tool, see the answer as intervals on a number line, and check it on a graph."
---

# Inequalities

Inequalities solves a polynomial inequality such as $x^2 - x - 6 > 0$ or $x^3 - 3x^2 - 6x + 8 \le 0$, of degree 2 to 6, and shows the answer as intervals and on a number line. Open it with ++k-home++ ++k-8++. Screenshots on this page use the **Modern Light** finish.

There are three tabs: **Setup**, **Solution** and **Graph**; switch with ++k-tabl++ ++k-tabr++.

## Choose the degree and the sign

++k-tools++ on the Setup tab first asks for the **degree**, as the form of the polynomial, then for the **relation**: >, ≥, < or ≤ 0.

<div class="shot-row" markdown>
<figure class="shot" markdown>
![The Inequalities menu: ax²+bx+c, ax³+bx²+cx+d, up to ax⁶+…+g](../assets/shots/ineq-degree.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span"><span class="keys"><kbd class="key-k-tools">TOOLS</kbd></span>: the degree.</figcaption>
</figure>
<figure class="shot" markdown>
![The Relation menu for a cubic: > 0, ≥ 0, < 0, ≤ 0](../assets/shots/ineq-relation.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">Then the relation.</figcaption>
</figure>
</div>

Every inequality is written with 0 on the right. To solve $x^2 > 4x - 3$, rearrange it first to $x^2 - 4x + 3 > 0$.

## Type the coefficients

The Setup tab shows the inequality with a box for each coefficient. Type a number into the box at the cursor; ++k-left++ ++k-right++ move between boxes. A minus typed in front of a coefficient replaces the + sign before it, so the inequality reads as it is written.

<div class="shot-row" markdown>
<figure class="shot" markdown>
![Setup: 1x² − 1x − 6 > 0 with the cursor after the first coefficient; hint [◀▶] move [=] solve [TOOLS] type](../assets/shots/ineq-setup.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">The Setup tab.</figcaption>
</figure>
<figure class="shot" markdown>
![Setup: 1x³ − 3x² − 6x + 8 ≤ 0](../assets/shots/ineq-cubic-entry.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">A cubic, typed in.</figcaption>
</figure>
</div>

Press ++k-exe++ to solve. If you are still typing a coefficient, the first ++k-exe++ finishes it and a second ++k-exe++ solves.

## Example: a quadratic

$x^2 - x - 6 > 0$. The answer is two intervals, $x < -2$ or $x > 3$: open circles mark the ends that are not included.

<figure class="shot" markdown>
![Solution of x² − x − 6 > 0: x < −2, 3 < x, shaded on a number line with open circles at −2 and 3](../assets/shots/ineq-quad-solution.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">$x^2-x-6>0$: two intervals.</figcaption>
</figure>

Check by factorising: $(x+2)(x-3) > 0$ when both factors have the same sign.

## Example: a cubic

$(x-1)(x+2)(x-4) \le 0$ expands to $x^3 - 3x^2 - 6x + 8 \le 0$. Choose degree 3 and relation ≤ (++k-tools++ ++k-2++ ++k-4++), type ++k-1++ ++k-right++ ++k-sub++ ++k-3++ ++k-right++ ++k-sub++ ++k-6++ ++k-right++ ++k-8++, and press ++k-exe++ ++k-exe++.

<div class="shot-row" markdown>
<figure class="shot" markdown>
![Solution: x ≤ −2, 1 ≤ x ≤ 4, with filled circles at −2, 1 and 4](../assets/shots/ineq-cubic-solution.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">Filled circles: the ends are included.</figcaption>
</figure>
<figure class="shot" markdown>
![Graph of y = x³ − 3x² − 6x + 8 crossing the x-axis at −2, 1 and 4](../assets/shots/ineq-cubic-graph.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">The Graph tab: the curve is on or below the axis for x ≤ −2 and 1 ≤ x ≤ 4.</figcaption>
</figure>
</div>

The Graph tab draws the polynomial and marks its roots, so you can see why the answer is what it is: ≤ 0 means "on or below the x-axis".

## No solution, or every x

Some inequalities are never true, or always true:

<div class="shot-row" markdown>
<figure class="shot" markdown>
![x² − 4x + 5 ≤ 0: no solution; no real x satisfies it](../assets/shots/ineq-none.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">$x^2-4x+5 = (x-2)^2+1$ is never ≤ 0.</figcaption>
</figure>
<figure class="shot" markdown>
![x² − 4x + 4 ≥ 0: all real x; true for every x](../assets/shots/ineq-all.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">$(x-2)^2 \ge 0$ is true for every x.</figcaption>
</figure>
</div>

## Tips

- For inequalities in two variables (regions of the plane), use the shaded graph types y>, y<, y≥ and y≤ in [Graphs](graphs.md); the worked example [Linear programming](../examples/linear-programming.md) shows how.
- For the equation itself (= 0), use [Equations](equations.md) › Polynomial.
