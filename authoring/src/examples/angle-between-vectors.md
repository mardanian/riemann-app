---
title: "Example: the angle between two vectors"
description: Worked example on Riemann. Find the scalar (dot) product of two 3D vectors and the angle between them with DotP and Angle, and check with a·b = |a||b|cos θ.
---

# The angle between two vectors

*A level / university · Calculator · Modern Light finish*

## Problem

Find the scalar product of $\mathbf a = 3\mathbf i - \mathbf j + 2\mathbf k$ and $\mathbf b = \mathbf i + 4\mathbf j - 2\mathbf k$, and the angle between them.

Set the angle unit to degrees: the status line must show **DEG** (press {{RAD}} until it does).

## Store the vectors

1. Open the Calculator: {{HOME}} {{1}}.
2. Type **a** as a 1×3 vector: {{TOOLS}} {{4}} {{2}}, then {{3}} {{RIGHT}} {{−}} {{1}} {{RIGHT}} {{2}} {{RIGHT}}. Store it in Vct A: {{SHIFT x}} {{VARIABLE}} {{3}} {{1}} {{=}}.
3. The same for **b**: {{TOOLS}} {{4}} {{2}} {{1}} {{RIGHT}} {{4}} {{RIGHT}} {{−}} {{2}} {{RIGHT}}, and {{SHIFT x}} {{VARIABLE}} {{3}} {{2}} {{=}}.

## Calculate

4. The scalar product: {{CATALOG}} {{8}} {{9}} (DotP), then {{VARIABLE}} {{3}} {{1}} {{,}} {{VARIABLE}} {{3}} {{2}} {{)}} {{=}}.
5. The angle: {{CATALOG}} {{8}}, move down to **Angle** and press {{OK}}, then {{VARIABLE}} {{3}} {{1}} {{,}} {{VARIABLE}} {{3}} {{2}} {{)}} {{=}}.

@shot ex3-vectors | Vct A = [3 −1 2], Vct B = [1 4 −2]; DotP(Vct A, Vct B) = −5; Angle(Vct A, Vct B) = 106.9541247 in degrees | The scalar product and the angle.

$$\mathbf a\cdot\mathbf b = -5, \qquad \theta = 107.0°$$

The scalar product is negative, so the angle is obtuse.

## Check

$|\mathbf a| = \sqrt{9 + 1 + 4} = \sqrt{14}$ and $|\mathbf b| = \sqrt{1 + 16 + 4} = \sqrt{21}$, so

$$\cos\theta = \frac{\mathbf a\cdot\mathbf b}{|\mathbf a||\mathbf b|} = \frac{-5}{\sqrt{294}} = -0.2916, \qquad \theta = 106.95° \quad ✓$$

**Norm** (in the same menu) gives a vector's length, and **CrossP** the vector product, for a normal to a plane.
