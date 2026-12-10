---
title: "Example: constructing the incircle of a triangle"
description: "Worked example on Riemann. Construct the angle bisectors of a right-angled triangle in Geometry, find the incentre where they meet, and draw the inscribed circle; check the radius with the formula r = (a + b − c)/2."
---

# The incircle of a triangle

*GCSE and A level geometry · Geometry · Graphite finish*

## Problem

A right-angled triangle has vertices $A(3, 2)$, $B(7, 2)$ and $C(3, 5)$. Construct the circle that touches all three sides (the **incircle**), and find its centre and radius.

## Idea

The centre of the incircle is the same distance from all three sides, so it lies on the bisector of each angle. Two angle bisectors are enough: where they meet is the **incentre**.

## Steps

1. **The triangle.** Open Geometry (++k-home++ ++k-exp++), clear it (++k-tools++ ++k-7++ ++k-1++), choose the Polygon tool (^) with ++k-right++, and tap (3, 2), (7, 2), (3, 5) and A again. The measurement box shows AB = 4, AC = 3 and ∠A = 90°.

<figure class="shot" markdown>
![Triangle ABC with the right angle at A; P = 12; AB = 4, AC = 3, ∠A = 90°](../assets/shots/ex-inc-triangle.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">The triangle: legs 4 and 3, so BC = 5.</figcaption>
</figure>

2. **Bisect angle A.** Choose ++k-tools++ ++k-4++ ++k-5++ (Angle bisector), then tap side AB and side AC.

<div class="shot-row" markdown>
<figure class="shot" markdown>
![The hint Angle bisector: tap a line, then another line](../assets/shots/ex-inc-hint.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">Angle bisector: tap the two sides of the angle.</figcaption>
</figure>
<figure class="shot" markdown>
![The bisector of angle A drawn as a line through A at 45°](../assets/shots/ex-inc-bisector1.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">The bisector of ∠A.</figcaption>
</figure>
</div>

3. **Bisect angle B** the same way: ++k-tools++ ++k-4++ ++k-5++, then tap AB and BC.
4. **The incentre.** Choose ++k-tools++ ++k-4++ ++k-4++ (Intersection point) and tap the two bisectors. The Objects tab gives the point as (4, 3).

<div class="shot-row" markdown>
<figure class="shot" markdown>
![Both angle bisectors drawn, crossing inside the triangle](../assets/shots/ex-inc-bisectors.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">Two bisectors.</figcaption>
</figure>
<figure class="shot" markdown>
![Intersection F made, at the crossing of the bisectors](../assets/shots/ex-inc-centre.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">Their intersection, the incentre (4, 3).</figcaption>
</figure>
</div>

5. **The incircle.** The radius is the distance from the incentre to a side. Choose the Circle tool (O), tap the incentre, then tap AB directly below it, at (4, 2). Then ++k-tools++ ++k-8++ (Fit view) zooms in.

<figure class="shot" markdown>
![The red incircle touching AB, AC and BC, centred at the incentre; r = 1, C = 6.28, A = 3.14](../assets/shots/ex-inc-circle.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">The incircle, radius 1. (The incentre is labelled D here because a helper point of the first bisector is at the same place.)</figcaption>
</figure>

## Answer

The incentre is $(4, 3)$ and the radius is $1$.

## Check

- For a right-angled triangle with legs $a$, $b$ and hypotenuse $c$, $r = \frac{a + b - c}{2} = \frac{3 + 4 - 5}{2} = 1$.
- In general $r = \frac{\text{area}}{s}$ with $s$ the semi-perimeter: $\frac{6}{6} = 1$.
- The centre is 1 unit from AB ($y = 2$) and from AC ($x = 3$), so it is $(3 + 1, 2 + 1) = (4, 3)$.

Drag a vertex with the Move tool (+) and the bisectors and incentre follow. The circle here was drawn through a point we placed on AB, so it only touches the sides for this triangle; for a circle that stays tangent as you drag, first construct the perpendicular from the incentre to AB (++k-tools++ ++k-4++ ++k-2++), mark where it meets AB (++k-tools++ ++k-4++ ++k-4++), and draw the circle through that point.
