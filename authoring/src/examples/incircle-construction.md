---
title: "Example: constructing the incircle of a triangle"
description: Worked example on Riemann. Construct the angle bisectors of a right-angled triangle in Geometry, find the incentre where they meet, and draw the inscribed circle; check the radius with the formula r = (a + b − c)/2.
---

# The incircle of a triangle

*GCSE and A level geometry · Geometry · Graphite finish*

## Problem

A right-angled triangle has vertices $A(3, 2)$, $B(7, 2)$ and $C(3, 5)$. Construct the circle that touches all three sides (the **incircle**), and find its centre and radius.

## Idea

The centre of the incircle is the same distance from all three sides, so it lies on the bisector of each angle. Two angle bisectors are enough: where they meet is the **incentre**.

## Steps

1. **The triangle.** Open Geometry ({{HOME}} {{EXP}}), clear it ({{TOOLS}} {{7}} {{1}}), choose the Polygon tool (^) with {{RIGHT}}, and tap (3, 2), (7, 2), (3, 5) and A again. The measurement box shows AB = 4, AC = 3 and ∠A = 90°.

@shot ex-inc-triangle | Triangle ABC with the right angle at A; P = 12; AB = 4, AC = 3, ∠A = 90° | The triangle: legs 4 and 3, so BC = 5.

2. **Bisect angle A.** Choose {{TOOLS}} {{4}} {{5}} (Angle bisector), then tap side AB and side AC.

@row
@shot ex-inc-hint | The hint Angle bisector: tap a line, then another line | Angle bisector: tap the two sides of the angle.
@shot ex-inc-bisector1 | The bisector of angle A drawn as a line through A at 45° | The bisector of ∠A.
@endrow

3. **Bisect angle B** the same way: {{TOOLS}} {{4}} {{5}}, then tap AB and BC.
4. **The incentre.** Choose {{TOOLS}} {{4}} {{4}} (Intersection point) and tap the two bisectors. The Objects tab gives the point as (4, 3).

@row
@shot ex-inc-bisectors | Both angle bisectors drawn, crossing inside the triangle | Two bisectors.
@shot ex-inc-centre | Intersection F made, at the crossing of the bisectors | Their intersection, the incentre (4, 3).
@endrow

5. **The incircle.** The radius is the distance from the incentre to a side. Choose the Circle tool (O), tap the incentre, then tap AB directly below it, at (4, 2). Then {{TOOLS}} {{8}} (Fit view) zooms in.

@shot ex-inc-circle | The red incircle touching AB, AC and BC, centred at the incentre; r = 1, C = 6.28, A = 3.14 | The incircle, radius 1. (The incentre is labelled D here because a helper point of the first bisector is at the same place.)

## Answer

The incentre is $(4, 3)$ and the radius is $1$.

## Check

- For a right-angled triangle with legs $a$, $b$ and hypotenuse $c$, $r = \frac{a + b - c}{2} = \frac{3 + 4 - 5}{2} = 1$.
- In general $r = \frac{\text{area}}{s}$ with $s$ the semi-perimeter: $\frac{6}{6} = 1$.
- The centre is 1 unit from AB ($y = 2$) and from AC ($x = 3$), so it is $(3 + 1, 2 + 1) = (4, 3)$.

Drag a vertex with the Move tool (+) and the bisectors and incentre follow. The circle here was drawn through a point we placed on AB, so it only touches the sides for this triangle; for a circle that stays tangent as you drag, first construct the perpendicular from the incentre to AB ({{TOOLS}} {{4}} {{2}}), mark where it meets AB ({{TOOLS}} {{4}} {{4}}), and draw the circle through that point.
