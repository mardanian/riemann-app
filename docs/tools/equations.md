---
title: "Equations — simultaneous, polynomial and solver"
description: "How to solve simultaneous linear equations with up to four unknowns, polynomial equations up to degree 6, and any equation for any variable with Riemann's Equations tool."
---

# Equations

Equations solves three kinds of problem. Open it with ++k-home++ ++k-7++: a menu asks which kind (you can open it again any time with ++k-tools++). It has two tabs, **Setup** and **Result**. Screenshots on this page use the **Forest** finish.

<figure class="shot" markdown>
![The Equations menu: Simultaneous, Polynomial, Solver](../assets/shots/eq-modes.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">Choose the kind of equation.</figcaption>
</figure>

## Simultaneous equations

Choose **Simultaneous**, then the number of unknowns (2, 3 or 4). Setup shows a table: one row per equation, one column per unknown (x, y, z, t) and a last column for the right-hand side.

Type each number and press ++k-ok++: the cursor moves to the next cell, row by row. Use ++k-sub++ for negative numbers. Press ++k-exe++ to solve.

**Example:** solve $3x+2y=16$ and $x-y=2$.

<div class="shot-row" markdown>
<figure class="shot" markdown>
![Setup for two unknowns: row 1 is 3, 2, 16 and row 2 is 1, −1, 2](../assets/shots/eq-sim-entry.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">Enter the coefficients: <span class="keys"><kbd class="key-k-3">3</kbd></span> <span class="keys"><kbd class="key-k-ok">OK</kbd></span> <span class="keys"><kbd class="key-k-2">2</kbd></span> <span class="keys"><kbd class="key-k-ok">OK</kbd></span> <span class="keys"><kbd class="key-k-1">1</kbd><kbd class="key-k-6">6</kbd></span> <span class="keys"><kbd class="key-k-ok">OK</kbd></span> <span class="keys"><kbd class="key-k-1">1</kbd></span> <span class="keys"><kbd class="key-k-ok">OK</kbd></span> <span class="keys"><kbd class="key-k-sub">−</kbd></span> <span class="keys"><kbd class="key-k-1">1</kbd></span> <span class="keys"><kbd class="key-k-ok">OK</kbd></span> <span class="keys"><kbd class="key-k-2">2</kbd></span> <span class="keys"><kbd class="key-k-ok">OK</kbd></span></figcaption>
</figure>
<figure class="shot" markdown>
![Result: x = 4, y = 2](../assets/shots/eq-sim-result.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span"><span class="keys"><kbd class="key-k-exe">=</kbd></span>: x = 4, y = 2.</figcaption>
</figure>
</div>

If the equations have no solution or infinitely many, Riemann says so. ++k-sd++ on a selected answer switches between fraction and decimal form. Press ++k-exe++ on the Result to go back and change the numbers.

## Polynomial equations

Choose **Polynomial**, then the degree, from $ax^2+bx+c=0$ up to degree 6. Setup shows the equation with a box for each coefficient; type a number and press ++k-ok++ to move to the next box (++k-left++ ++k-right++ also move, ++k-del++ clears). Press ++k-exe++ to solve.

**Example:** solve $x^3-2x^2-5x+6=0$.

<div class="shot-row" markdown>
<figure class="shot" markdown>
![The Polynomial menu: degrees 2 to 6](../assets/shots/eq-degree.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">Choose the degree.</figcaption>
</figure>
<figure class="shot" markdown>
![The equation 1x³ − 2x² − 5x + 6 = 0 entered](../assets/shots/eq-poly-entry.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span"><span class="keys"><kbd class="key-k-1">1</kbd></span> <span class="keys"><kbd class="key-k-ok">OK</kbd></span> <span class="keys"><kbd class="key-k-sub">−</kbd></span> <span class="keys"><kbd class="key-k-2">2</kbd></span> <span class="keys"><kbd class="key-k-ok">OK</kbd></span> <span class="keys"><kbd class="key-k-sub">−</kbd></span> <span class="keys"><kbd class="key-k-5">5</kbd></span> <span class="keys"><kbd class="key-k-ok">OK</kbd></span> <span class="keys"><kbd class="key-k-6">6</kbd></span> <span class="keys"><kbd class="key-k-ok">OK</kbd></span></figcaption>
</figure>
</div>

<figure class="shot" markdown>
![Result: x³ − 2x² − 5x + 6 = 0 with x₁ = −2, x₂ = 1, x₃ = 3 and the note 3 real roots](../assets/shots/eq-poly-result.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span"><span class="keys"><kbd class="key-k-exe">=</kbd></span>: the three roots.</figcaption>
</figure>

Complex roots are shown in a+bi form. For a quadratic, the result also shows the discriminant Δ. Select a root with ++k-up++ ++k-down++; ++k-sd++ changes the form shown at the bottom, for example $-\frac43$ instead of −1.333333333:

<figure class="anim" markdown>
<video autoplay loop muted playsinline preload="metadata" width="720" height="474" poster="../../assets/video/eq-polynomial-poster.webp" aria-label="Animation: choosing a quadratic, entering 3, −2, −8, pressing = to get Δ = 100, x₁ = −1.333333333 and x₂ = 2, then S⇔D switching the bottom line between −4/3 and −1.333333333"><source src="../assets/video/eq-polynomial.mp4" type="video/mp4"></video>
<img class="rm-poster" src="../assets/video/eq-polynomial-poster.webp" alt="Animation: choosing a quadratic, entering 3, −2, −8, pressing = to get Δ = 100, x₁ = −1.333333333 and x₂ = 2, then S⇔D switching the bottom line between −4/3 and −1.333333333" width="720" height="474" loading="lazy">
<figcaption markdown="span">Solving $3x^2-2x-8=0$: $x=-\frac43$ or $x=2$.</figcaption>
</figure>

## Solver

**Solver** solves any equation for any one of its letters, numerically. Type the equation on the **Eq** line using letters (++k-alpha++ + key) and the equals sign ++k-shift+k-lp++. Press ++k-ok++ and choose the letter to solve for, then give the other letters their values. **Lower** and **Upper** limit the search; a starting guess goes in the unknown's own line. Press ++k-exe++ to solve.

**Example:** a cylinder has volume $V=\pi r^2h$. If $V=500$ and $h=10$, find $r$. Using R for r and H for h, type ++k-alpha+k-2++ ++k-shift+k-lp++ ++k-shift+k-7++ ++k-alpha+k-6++ ++k-sq++ ++k-alpha+k-sin++ (V = πR²H) on the Eq line and press ++k-ok++.

<div class="shot-row" markdown>
<figure class="shot" markdown>
![Typing the equation V = πR²H into the Equation box](../assets/shots/eq-solver-typing.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">Type the equation.</figcaption>
</figure>
<figure class="shot" markdown>
![The Solve for menu: V, R, H](../assets/shots/eq-solve-for.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">Choose R.</figcaption>
</figure>
</div>

<div class="shot-row" markdown>
<figure class="shot" markdown>
![Solver setup: V = 500, R = 1 (the guess), H = 10, Lower = 0, Upper = 9E99](../assets/shots/eq-solver-values.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">Values: V = 500, H = 10, guess R = 1, Lower = 0.</figcaption>
</figure>
<figure class="shot" markdown>
![Result: R = 3.989422804, with Lft = 500 and Rgt = 500](../assets/shots/eq-solver-result.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span"><span class="keys"><kbd class="key-k-exe">=</kbd></span>: R = 3.989422804.</figcaption>
</figure>
</div>

**Lft** and **Rgt** are the two sides of the equation at the answer; when they are equal, the answer is exact to the displayed digits. Setting Lower to 0 keeps the solver to positive radii. If the solver stops before it has converged it offers **[ continue ]**.

++k-tools++ on the Solver has **Recall** (use a function from Graphs as the equation) and **Equation type** (back to the menu).

See the worked examples [Quadratic and turning point](../examples/quadratic-turning-point.md) and [Three simultaneous equations](../examples/simultaneous-equations.md).
