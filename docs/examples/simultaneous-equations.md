---
title: "Example: three simultaneous equations"
description: "Worked example on Riemann. Find the quadratic through three points by solving three simultaneous linear equations with Equations › Simultaneous."
---

# Three simultaneous equations

*A level / first-year university · Equations · Graphite finish*

## Problem

A quadratic curve $y = ax^2 + bx + c$ passes through the points $(1, 4)$, $(2, 3)$ and $(-1, 12)$. Find $a$, $b$ and $c$.

## Set up the equations

Substitute each point into $y = ax^2 + bx + c$:

$$\begin{aligned} a + b + c &= 4 \\ 4a + 2b + c &= 3 \\ a - b + c &= 12 \end{aligned}$$

## Steps

1. Open Equations: ++k-home++ ++k-7++. Choose **Simultaneous** ++k-1++, then **3 unknowns** ++k-2++.
2. Riemann names the unknowns x, y and z: here they stand for a, b and c. Type the table row by row, pressing ++k-ok++ after each number:
    - row 1: ++k-1++ ++k-ok++ ++k-1++ ++k-ok++ ++k-1++ ++k-ok++ ++k-4++ ++k-ok++
    - row 2: ++k-4++ ++k-ok++ ++k-2++ ++k-ok++ ++k-1++ ++k-ok++ ++k-3++ ++k-ok++
    - row 3: ++k-1++ ++k-ok++ ++k-sub++ ++k-1++ ++k-ok++ ++k-1++ ++k-ok++ ++k-1+k-2++ ++k-ok++
3. Press ++k-exe++.

<div class="shot-row" markdown>
<figure class="shot" markdown>
![The coefficient table: 1, 1, 1, 4; 4, 2, 1, 3; 1, −1, 1, 12](../assets/shots/ex-d-entry.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">The three equations.</figcaption>
</figure>
<figure class="shot" markdown>
![Result: x = 1, y = −4, z = 7](../assets/shots/ex-d-result.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">The solution.</figcaption>
</figure>
</div>

## Answer

$a = 1$, $b = -4$, $c = 7$, so the curve is $y = x^2 - 4x + 7$.

## Check

- $(1, 4)$: $1 - 4 + 7 = 4$ ✓
- $(2, 3)$: $4 - 8 + 7 = 3$ ✓
- $(-1, 12)$: $1 + 4 + 7 = 12$ ✓

By hand: subtracting the third equation from the first gives $2b = -8$, so $b = -4$; then the first two give $3a + b = -1$, so $a = 1$, and $c = 4 - a - b = 7$.

You can draw $y = x^2-4x+7$ in [Graphs](../tools/graphs.md) and use **y-Cal** to confirm the three points.
