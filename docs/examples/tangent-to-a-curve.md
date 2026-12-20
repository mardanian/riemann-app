---
title: "Example: the gradient of a curve and its tangent"
description: "Worked example on Riemann. Find the gradient of y = x³ − 2x² + 1 at x = 2 with d/dx, find the equation of the tangent there, and check it on a graph."
---

# The tangent to a curve

*A level · Calculator and Graphs · Modern Dark finish*

## Problem

The curve $C$ has equation $y = x^3 - 2x^2 + 1$. Find the equation of the tangent to $C$ at the point where $x = 2$.

## The gradient and the point

1. Open the Calculator: ++k-home++ ++k-1++.
2. ++k-catalog++ ++k-1++ ++k-1++ gives the d/dx template. Type the function ++k-x++ ++k-pow++ ++k-3++ ++k-right++ ++k-sub++ ++k-2++ ++k-x++ ++k-sq++ ++k-add++ ++k-1++, then ++k-right++ to the x= box, ++k-2++, and ++k-exe++.
3. The y-coordinate: ++k-2++ ++k-pow++ ++k-3++ ++k-right++ ++k-sub++ ++k-2++ ++k-mul++ ++k-2++ ++k-sq++ ++k-add++ ++k-1++ ++k-exe++.

<figure class="shot" markdown>
![d/dx(x³ − 2x² + 1) at x = 2 is 4, and 2³ − 2×2² + 1 = 1](../assets/shots/ex-tangent.webp){ width="720" height="581" loading=lazy }
<figcaption markdown="span">The gradient is 4 and the point is (2, 1).</figcaption>
</figure>

## The tangent

A line through $(2, 1)$ with gradient 4: $y - 1 = 4(x - 2)$, so

$$y = 4x - 7$$

## Check on a graph

Open Graphs (++k-home++ ++k-2++), type ++k-x++ ++k-pow++ ++k-3++ ++k-right++ ++k-sub++ ++k-2++ ++k-x++ ++k-sq++ ++k-add++ ++k-1++ ++k-exe++ on y1 and ++k-4++ ++k-x++ ++k-sub++ ++k-7++ ++k-exe++ on y2, and press ++k-tabr++. The line touches the curve at (2, 1). Graphs can also draw the tangent at any point for you: **Sketch › Tangent** on the Graph tab.

<figure class="shot" markdown>
![The cubic y = x³ − 2x² + 1 in blue and the line y = 4x − 7 in red, touching at (2, 1)](../assets/shots/ex-tangent-graph.webp){ width="720" height="581" loading=lazy }
<figcaption markdown="span">The tangent at x = 2.</figcaption>
</figure>

By hand: $\frac{dy}{dx} = 3x^2 - 4x$, which is $3(4) - 4(2) = 4$ at $x = 2$. ✓
