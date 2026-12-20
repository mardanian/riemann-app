---
title: "Example: solve simultaneous equations with an inverse matrix"
description: Worked example on Riemann. Write 2x + 3y = 8, 5x − y = 3 as a matrix equation, find the determinant and the inverse matrix, and solve with X = A⁻¹B.
---

# Simultaneous equations with an inverse matrix

*A level Further Maths · Calculator · Ivory finish*

## Problem

Solve the simultaneous equations

$$2x + 3y = 8, \qquad 5x - y = 3$$

by writing them as $A\mathbf x = B$ and using the inverse of $A$.

## Store the matrices

$$A = \begin{pmatrix}2 & 3\\ 5 & -1\end{pmatrix}, \qquad B = \begin{pmatrix}8\\ 3\end{pmatrix}$$

1. Open the Calculator: {{HOME}} {{1}}.
2. Type A: {{TOOLS}} {{4}} {{5}} (a 2×2 matrix), then {{2}} {{RIGHT}} {{3}} {{RIGHT}} {{5}} {{RIGHT}} {{−}} {{1}} {{RIGHT}}.
3. Store it in Mat A: {{SHIFT x}} {{VARIABLE}} {{4}} {{1}} {{=}}.
4. Type B: {{TOOLS}} {{4}} {{3}} (2×1), then {{8}} {{RIGHT}} {{3}} {{RIGHT}}, and store it in Mat B: {{SHIFT x}} {{VARIABLE}} {{4}} {{2}} {{=}}.

## Solve

5. The determinant: {{CATALOG}} {{8}} {{1}} {{VARIABLE}} {{4}} {{1}} {{)}} {{=}}.
6. $\mathbf x = A^{-1}B$: {{VARIABLE}} {{4}} {{1}} {{SHIFT 6}} {{×}} {{VARIABLE}} {{4}} {{2}} {{=}}. ({{SHIFT 6}} is x⁻¹.)

@shot ex2-matrix | Mat A and Mat B stored; Det(Mat A) = −17; Mat A⁻¹ × Mat B = [1; 2] | det A = −17, and the solution x = 1, y = 2.

$$x = 1, \quad y = 2$$

## Why it works

$|A| = 2(-1) - 3(5) = -17 \ne 0$, so $A$ has an inverse:

$$A^{-1} = \frac{1}{-17}\begin{pmatrix}-1 & -3\\ -5 & 2\end{pmatrix}, \qquad A^{-1}B = \frac{1}{-17}\begin{pmatrix}-8 - 9\\ -40 + 6\end{pmatrix} = \begin{pmatrix}1\\ 2\end{pmatrix}$$

If the determinant is 0 the lines are parallel (or the same line) and there is no unique solution, and the inverse does not exist.

## Check

$2(1) + 3(2) = 8$ ✓ and $5(1) - 2 = 3$ ✓. The [Equations](../tools/equations.md) tool solves the same system without matrices.
