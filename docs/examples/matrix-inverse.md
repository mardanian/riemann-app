---
title: "Example: solve simultaneous equations with an inverse matrix"
description: "Worked example on Riemann. Write 2x + 3y = 8, 5x − y = 3 as a matrix equation, find the determinant and the inverse matrix, and solve with X = A⁻¹B."
---

# Simultaneous equations with an inverse matrix

*A level Further Maths · Calculator · Ivory finish*

## Problem

Solve the simultaneous equations

$$2x + 3y = 8, \qquad 5x - y = 3$$

by writing them as $A\mathbf x = B$ and using the inverse of $A$.

## Store the matrices

$$A = \begin{pmatrix}2 & 3\\ 5 & -1\end{pmatrix}, \qquad B = \begin{pmatrix}8\\ 3\end{pmatrix}$$

1. Open the Calculator: ++k-home++ ++k-1++.
2. Type A: ++k-tools++ ++k-4++ ++k-5++ (a 2×2 matrix), then ++k-2++ ++k-right++ ++k-3++ ++k-right++ ++k-5++ ++k-right++ ++k-sub++ ++k-1++ ++k-right++.
3. Store it in Mat A: ++k-shift+k-x++ ++k-var++ ++k-4++ ++k-1++ ++k-exe++.
4. Type B: ++k-tools++ ++k-4++ ++k-3++ (2×1), then ++k-8++ ++k-right++ ++k-3++ ++k-right++, and store it in Mat B: ++k-shift+k-x++ ++k-var++ ++k-4++ ++k-2++ ++k-exe++.

## Solve

5. The determinant: ++k-catalog++ ++k-8++ ++k-1++ ++k-var++ ++k-4++ ++k-1++ ++k-rp++ ++k-exe++.
6. $\mathbf x = A^{-1}B$: ++k-var++ ++k-4++ ++k-1++ ++k-shift+k-6++ ++k-mul++ ++k-var++ ++k-4++ ++k-2++ ++k-exe++. (++k-shift+k-6++ is x⁻¹.)

<figure class="shot" markdown>
![Mat A and Mat B stored; Det(Mat A) = −17; Mat A⁻¹ × Mat B = [1; 2]](../assets/shots/ex2-matrix.webp){ width="720" height="581" loading=lazy }
<figcaption markdown="span">det A = −17, and the solution x = 1, y = 2.</figcaption>
</figure>

$$x = 1, \quad y = 2$$

## Why it works

$|A| = 2(-1) - 3(5) = -17 \ne 0$, so $A$ has an inverse:

$$A^{-1} = \frac{1}{-17}\begin{pmatrix}-1 & -3\\ -5 & 2\end{pmatrix}, \qquad A^{-1}B = \frac{1}{-17}\begin{pmatrix}-8 - 9\\ -40 + 6\end{pmatrix} = \begin{pmatrix}1\\ 2\end{pmatrix}$$

If the determinant is 0 the lines are parallel (or the same line) and there is no unique solution, and the inverse does not exist.

## Check

$2(1) + 3(2) = 8$ ✓ and $5(1) - 2 = 3$ ✓. The [Equations](../tools/equations.md) tool solves the same system without matrices.
