---
title: "Equation solver: simultaneous, quadratic, cubic and any equation"
description: How to solve simultaneous linear equations with up to four unknowns, polynomial equations up to degree 6, and any equation for any variable with Riemann's Equations tool.
---

# Equations

Equations solves three kinds of problem. Open it with {{HOME}} {{7}}: a menu asks which kind (you can open it again any time with {{TOOLS}}). It has two tabs, **Setup** and **Result**. Screenshots on this page use the **Forest** finish.

@shot eq-modes | The Equations menu: Simultaneous, Polynomial, Solver | Choose the kind of equation.

## Simultaneous equations

Choose **Simultaneous**, then the number of unknowns (2, 3 or 4). Setup shows a table: one row per equation, one column per unknown (x, y, z, t) and a last column for the right-hand side.

Type each number and press {{OK}}: the cursor moves to the next cell, row by row. Use {{−}} for negative numbers. Press {{=}} to solve.

**Example:** solve $3x+2y=16$ and $x-y=2$.

@row
@shot eq-sim-entry | Setup for two unknowns: row 1 is 3, 2, 16 and row 2 is 1, −1, 2 | Enter the coefficients: {{3}} {{OK}} {{2}} {{OK}} {{16}} {{OK}} {{1}} {{OK}} {{−}} {{1}} {{OK}} {{2}} {{OK}}
@shot eq-sim-result | Result: x = 4, y = 2 | {{=}}: x = 4, y = 2.
@endrow

If the equations have no solution or infinitely many, Riemann says so. {{SD}} on a selected answer switches between fraction and decimal form. Press {{=}} on the Result to go back and change the numbers.

## Polynomial equations

Choose **Polynomial**, then the degree, from $ax^2+bx+c=0$ up to degree 6. Setup shows the equation with a box for each coefficient; type a number and press {{OK}} to move to the next box ({{LEFT}} {{RIGHT}} also move, {{DEL}} clears). Press {{=}} to solve.

**Example:** solve $x^3-2x^2-5x+6=0$.

@row
@shot eq-degree | The Polynomial menu: degrees 2 to 6 | Choose the degree.
@shot eq-poly-entry | The equation 1x³ − 2x² − 5x + 6 = 0 entered | {{1}} {{OK}} {{−}} {{2}} {{OK}} {{−}} {{5}} {{OK}} {{6}} {{OK}}
@endrow

@shot eq-poly-result | Result: x³ − 2x² − 5x + 6 = 0 with x₁ = −2, x₂ = 1, x₃ = 3 and the note 3 real roots | {{=}}: the three roots.

Complex roots are shown in a+bi form. For a quadratic, the result also shows the discriminant Δ. Select a root with {{UP}} {{DOWN}}; {{SD}} changes the form shown at the bottom, for example $-\frac43$ instead of −1.333333333:

@video eq-polynomial | Animation: entering 3, −2, −8 for a quadratic and pressing = to get Δ = 100, x₁ = −1.333333333 and x₂ = 2; S⇔D shows x₁ as −4/3 on the bottom line, and ▼ moves to x₂ | Solving $3x^2-2x-8=0$: $x=-\frac43$ or $x=2$.

## Solver

**Solver** solves any equation for any one of its letters, numerically. Type the equation on the **Eq** line using letters ({{ALPHA}} + key) and the equals sign {{SHIFT (}}. Press {{OK}} and choose the letter to solve for, then give the other letters their values. **Lower** and **Upper** limit the search; a starting guess goes in the unknown's own line. Press {{=}} to solve.

**Example:** a cylinder has volume $V=\pi r^2h$. If $V=500$ and $h=10$, find $r$. Using R for r and H for h, type {{ALPHA 2}} {{SHIFT (}} {{SHIFT 7}} {{ALPHA 6}} {{SQ}} {{ALPHA sin}} (V = πR²H) on the Eq line and press {{OK}}.

@row
@shot eq-solver-typing | Typing the equation V = πR²H into the Equation box | Type the equation.
@shot eq-solve-for | The Solve for menu: V, R, H | Choose R.
@endrow

@row
@shot eq-solver-values | Solver setup: V = 500, R = 1 (the guess), H = 10, Lower = 0, Upper = 9E99 | Values: V = 500, H = 10, guess R = 1, Lower = 0.
@shot eq-solver-result | Result: R = 3.989422804, with Lft = 500 and Rgt = 500 | {{=}}: R = 3.989422804.
@endrow

**Lft** and **Rgt** are the two sides of the equation at the answer; when they are equal, the answer is exact to the displayed digits. Setting Lower to 0 keeps the solver to positive radii. If the solver stops before it has converged it offers **[ continue ]**.

{{TOOLS}} on the Solver has **Recall** (use a function from Graphs as the equation) and **Equation type** (back to the menu).

See the worked examples [Quadratic and turning point](../examples/quadratic-turning-point.md) and [Three simultaneous equations](../examples/simultaneous-equations.md).
