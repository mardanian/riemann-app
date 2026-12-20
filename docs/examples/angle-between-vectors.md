---
title: "Example: the angle between two vectors"
description: "Worked example on Riemann. Find the scalar (dot) product of two 3D vectors and the angle between them with DotP and Angle, and check with a·b = |a||b|cos θ."
---

# The angle between two vectors

*A level / university · Calculator · Modern Light finish*

## Problem

Find the scalar product of $\mathbf a = 3\mathbf i - \mathbf j + 2\mathbf k$ and $\mathbf b = \mathbf i + 4\mathbf j - 2\mathbf k$, and the angle between them.

Set the angle unit to degrees: the status line must show **DEG** (press ++k-angle++ until it does).

## Store the vectors

1. Open the Calculator: ++k-home++ ++k-1++.
2. Type **a** as a 1×3 vector: ++k-tools++ ++k-4++ ++k-2++, then ++k-3++ ++k-right++ ++k-sub++ ++k-1++ ++k-right++ ++k-2++ ++k-right++. Store it in Vct A: ++k-shift+k-x++ ++k-var++ ++k-3++ ++k-1++ ++k-exe++.
3. The same for **b**: ++k-tools++ ++k-4++ ++k-2++ ++k-1++ ++k-right++ ++k-4++ ++k-right++ ++k-sub++ ++k-2++ ++k-right++, and ++k-shift+k-x++ ++k-var++ ++k-3++ ++k-2++ ++k-exe++.

## Calculate

4. The scalar product: ++k-catalog++ ++k-8++ ++k-9++ (DotP), then ++k-var++ ++k-3++ ++k-1++ ++k-comma++ ++k-var++ ++k-3++ ++k-2++ ++k-rp++ ++k-exe++.
5. The angle: ++k-catalog++ ++k-8++, move down to **Angle** and press ++k-ok++, then ++k-var++ ++k-3++ ++k-1++ ++k-comma++ ++k-var++ ++k-3++ ++k-2++ ++k-rp++ ++k-exe++.

<figure class="shot" markdown>
![Vct A = [3 −1 2], Vct B = [1 4 −2]; DotP(Vct A, Vct B) = −5; Angle(Vct A, Vct B) = 106.9541247 in degrees](../assets/shots/ex3-vectors.webp){ width="720" height="581" loading=lazy }
<figcaption markdown="span">The scalar product and the angle.</figcaption>
</figure>

$$\mathbf a\cdot\mathbf b = -5, \qquad \theta = 107.0°$$

The scalar product is negative, so the angle is obtuse.

## Check

$|\mathbf a| = \sqrt{9 + 1 + 4} = \sqrt{14}$ and $|\mathbf b| = \sqrt{1 + 16 + 4} = \sqrt{21}$, so

$$\cos\theta = \frac{\mathbf a\cdot\mathbf b}{|\mathbf a||\mathbf b|} = \frac{-5}{\sqrt{294}} = -0.2916, \qquad \theta = 106.95° \quad ✓$$

**Norm** (in the same menu) gives a vector's length, and **CrossP** the vector product, for a normal to a plane.
