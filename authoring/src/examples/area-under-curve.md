---
title: "Example: area between a curve and the x-axis"
description: Worked example on Riemann. Find the area enclosed by y = 6 + x − x² and the x-axis with a definite integral, using Graphs › Solve › ∫dx and the Calculator's exact integral.
---

# Area under a curve

*A level · Graphs and Calculator · Ivory finish*

## Problem

The curve $y = 6 + x - x^2$ crosses the x-axis at two points.

1. Find where the curve crosses the x-axis.
2. Find the exact area of the region enclosed by the curve and the x-axis.

## Part 1: the roots

1. Open Graphs: {{HOME}} {{2}}. On y1 type {{6}} {{+}} {{x}} {{−}} {{x}} {{SQ}} {{=}}, then {{=}} to draw. (View window: x from −3 to 4, y from −2 to 8.)
2. {{TOOLS}} {{2}} {{1}}: Solve › **Root**. Press {{RIGHT}} for the second root.

@shot ex-c-graph | Graph of y = 6 + x − x², a parabola opening downwards, crossing the x-axis at −2 and 3 | The graph.

@row
@shot ex-c-root1 | Root 1/2: x = −2, y = 0 | First root: x = −2.
@shot ex-c-root2 | Root 2/2: x = 3, y = 0 | Second root: x = 3.
@endrow

## Part 2: the area

The region lies above the x-axis between $x=-2$ and $x=3$, so the area is

$$A = \int_{-2}^{3} \left(6 + x - x^2\right)\,dx .$$

**On the graph:** {{TOOLS}} {{2}} {{6}} (∫dx). Type {{−}} {{2}} {{OK}} for the lower limit and {{3}} {{OK}} for the upper limit. The region is shaded and the value shown.

@shot ex-c-area | The region under the parabola between −2 and 3 shaded, with ∫dx = 20.83333333 (−2 to 3) | Graphs › Solve › ∫dx: 20.83333333.

**Exactly, in the Calculator:** {{HOME}} {{1}}, then {{CATALOG}} {{1}} {{3}} for the ∫ template. Type {{6}} {{+}} {{x}} {{−}} {{x}} {{SQ}}, press {{RIGHT}} and type {{−}} {{2}}, press {{RIGHT}} and type {{3}}, then {{=}}. Press {{SD}} for the exact value.

@row
@shot ex-c-calc | Calculator: the integral from −2 to 3 of 6 + x − x² dx = 20.83333333 | {{=}} gives the decimal…
@shot ex-c-exact | The same integral shown as 125/6 after S⇔D | … and {{SD}} gives $\frac{125}{6}$.
@endrow

## Answer

The curve crosses the x-axis at $x=-2$ and $x=3$, and the area is $\dfrac{125}{6} \approx 20.83$ square units.

## Check

$$\int_{-2}^{3} \left(6 + x - x^2\right)dx = \left[6x + \frac{x^2}{2} - \frac{x^3}{3}\right]_{-2}^{3} = \left(18 + \frac92 - 9\right) - \left(-12 + 2 + \frac83\right) = \frac{27}{2} + \frac{22}{3} = \frac{125}{6}. \checkmark$$

If part of a region is **below** the x-axis, the integral of that part is negative. Find the roots first and integrate each part separately, then add the sizes.
