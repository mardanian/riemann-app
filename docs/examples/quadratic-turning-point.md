---
title: "Example: solve a quadratic and find its turning point"
description: "Worked example on Riemann. Solve 2x² − 5x − 3 = 0 with the Equations tool, then find the turning point of y = 2x² − 5x − 3 with Graphs › Solve › Minimum."
---

# Quadratic and turning point

*GCSE / A level · Equations and Graphs · Forest finish*

## Problem

The curve $C$ has equation $y = 2x^2 - 5x - 3$.

1. Solve $2x^2 - 5x - 3 = 0$.
2. Find the coordinates of the turning point of $C$, and say whether it is a maximum or a minimum.

## Part 1: solve the equation

1. Open Equations: ++k-home++ ++k-7++. Choose **Polynomial** ++k-2++, then $ax^2+bx+c=0$ ++k-1++.
2. Type the coefficients, pressing ++k-ok++ after each: ++k-2++ ++k-ok++ ++k-sub++ ++k-5++ ++k-ok++ ++k-sub++ ++k-3++ ++k-ok++.
3. Press ++k-exe++.

<div class="shot-row" markdown>
<figure class="shot" markdown>
![The equation 2x² − 5x − 3 = 0 typed into the coefficient boxes](../assets/shots/ex-a-entry.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">Coefficients entered.</figcaption>
</figure>
<figure class="shot" markdown>
![Result: Δ = 49, x₁ = −0.5, x₂ = 3, with x₁ = −1/2 shown as a fraction at the bottom](../assets/shots/ex-a-roots.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">The roots: −½ and 3.</figcaption>
</figure>
</div>

$$x = -\tfrac12 \quad\text{or}\quad x = 3$$

The discriminant is $\Delta = (-5)^2 - 4(2)(-3) = 49$, a perfect square, which is why the roots are rational: $2x^2-5x-3 = (2x+1)(x-3)$.

## Part 2: the turning point

1. Open Graphs: ++k-home++ ++k-2++. On y1 type ++k-2++ ++k-x++ ++k-sq++ ++k-sub++ ++k-5++ ++k-x++ ++k-sub++ ++k-3++ ++k-exe++.
2. Press ++k-exe++ again to draw it. (Here the view window is x from −3 to 5 and y from −8 to 6; set it with ++k-tools++ ++k-4++, or use ++k-tools++ ++k-3++ Zoom › Auto.)
3. ++k-tools++ ++k-2++ ++k-3++: Solve › **Minimum**.

<div class="shot-row" markdown>
<figure class="shot" markdown>
![Graph of y = 2x² − 5x − 3, a parabola crossing the x-axis at −0.5 and 3](../assets/shots/ex-a-graph.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">The graph.</figcaption>
</figure>
<figure class="shot" markdown>
![Minimum marked at x = 1.25, y = −6.125](../assets/shots/ex-a-min.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">Solve › Minimum: (1.25, −6.125).</figcaption>
</figure>
</div>

The turning point is $\left(\tfrac54, -\tfrac{49}{8}\right) = (1.25, -6.125)$. The coefficient of $x^2$ is positive, so the parabola opens upwards and this is a **minimum**.

## Check

Completing the square: $2x^2 - 5x - 3 = 2\left(x - \tfrac54\right)^2 - \tfrac{49}{8}$, so the vertex is $\left(\tfrac54, -\tfrac{49}8\right)$. The turning point is halfway between the roots: $\tfrac12\left(-\tfrac12 + 3\right) = \tfrac54$. ✓
