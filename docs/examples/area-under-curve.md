---
title: "Example: area between a curve and the x-axis"
description: "Worked example on Riemann. Find the area enclosed by y = 6 + x − x² and the x-axis with a definite integral, using Graphs › Solve › ∫dx and the Calculator's exact integral."
---

# Area under a curve

*A level · Graphs and Calculator · Ivory finish*

## Problem

The curve $y = 6 + x - x^2$ crosses the x-axis at two points.

1. Find where the curve crosses the x-axis.
2. Find the exact area of the region enclosed by the curve and the x-axis.

## Part 1: the roots

1. Open Graphs: ++k-home++ ++k-2++. On y1 type ++k-6++ ++k-add++ ++k-x++ ++k-sub++ ++k-x++ ++k-sq++ ++k-exe++, then ++k-exe++ to draw. (View window: x from −3 to 4, y from −2 to 8.)
2. ++k-tools++ ++k-2++ ++k-1++: Solve › **Root**. Press ++k-right++ for the second root.

<figure class="shot" markdown>
![Graph of y = 6 + x − x², a parabola opening downwards, crossing the x-axis at −2 and 3](../assets/shots/ex-c-graph.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">The graph.</figcaption>
</figure>

<div class="shot-row" markdown>
<figure class="shot" markdown>
![Root 1/2: x = −2, y = 0](../assets/shots/ex-c-root1.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">First root: x = −2.</figcaption>
</figure>
<figure class="shot" markdown>
![Root 2/2: x = 3, y = 0](../assets/shots/ex-c-root2.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">Second root: x = 3.</figcaption>
</figure>
</div>

## Part 2: the area

The region lies above the x-axis between $x=-2$ and $x=3$, so the area is

$$A = \int_{-2}^{3} \left(6 + x - x^2\right)\,dx .$$

**On the graph:** ++k-tools++ ++k-2++ ++k-6++ (∫dx). Type ++k-sub++ ++k-2++ ++k-ok++ for the lower limit and ++k-3++ ++k-ok++ for the upper limit. The region is shaded and the value shown.

<figure class="shot" markdown>
![The region under the parabola between −2 and 3 shaded, with ∫dx = 20.83333333 (−2 to 3)](../assets/shots/ex-c-area.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">Graphs › Solve › ∫dx: 20.83333333.</figcaption>
</figure>

**Exactly, in the Calculator:** ++k-home++ ++k-1++, then ++k-catalog++ ++k-1++ ++k-3++ for the ∫ template. Type ++k-6++ ++k-add++ ++k-x++ ++k-sub++ ++k-x++ ++k-sq++, press ++k-right++ and type ++k-sub++ ++k-2++, press ++k-right++ and type ++k-3++, then ++k-exe++. Press ++k-sd++ for the exact value.

<div class="shot-row" markdown>
<figure class="shot" markdown>
![Calculator: the integral from −2 to 3 of 6 + x − x² dx = 20.83333333](../assets/shots/ex-c-calc.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span"><span class="keys"><kbd class="key-k-exe">=</kbd></span> gives the decimal…</figcaption>
</figure>
<figure class="shot" markdown>
![The same integral shown as 125/6 after S⇔D](../assets/shots/ex-c-exact.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">… and <span class="keys"><kbd class="key-k-sd">S⇔D</kbd></span> gives $\frac{125}{6}$.</figcaption>
</figure>
</div>

## Answer

The curve crosses the x-axis at $x=-2$ and $x=3$, and the area is $\dfrac{125}{6} \approx 20.83$ square units.

## Check

$$\int_{-2}^{3} \left(6 + x - x^2\right)dx = \left[6x + \frac{x^2}{2} - \frac{x^3}{3}\right]_{-2}^{3} = \left(18 + \frac92 - 9\right) - \left(-12 + 2 + \frac83\right) = \frac{27}{2} + \frac{22}{3} = \frac{125}{6}. \checkmark$$

If part of a region is **below** the x-axis, the integral of that part is negative. Find the roots first and integrate each part separately, then add the sizes.
