---
title: "Example: linear programming with shaded inequalities"
description: "Worked example on Riemann. Draw the feasible region of a linear programming problem with the y≤ graph types, find the vertex where two constraints meet, and use an objective line to find the maximum profit."
---

# Linear programming

*A level Decision Maths / business and economics · Graphs · Forest finish*

## Problem

A student society makes two kinds of fundraising pack. A **standard** pack takes 1 hour of assembly and 3 metres of ribbon; a **deluxe** pack takes 2 hours of assembly and 1 metre of ribbon. There are 16 hours of assembly time and 18 metres of ribbon. Standard packs make £3 profit and deluxe packs £4. How many of each should they make to maximise profit?

## Formulate

Let $x$ be the number of standard packs and $y$ the number of deluxe packs.

- Maximise $P = 3x + 4y$
- subject to $x + 2y \le 16$ (assembly), $3x + y \le 18$ (ribbon), $x \ge 0$, $y \ge 0$.

For graphing, write each constraint as $y \le \ldots$: $y \le \frac{16 - x}{2}$ and $y \le 18 - 3x$.

## Steps

1. Open Graphs (++k-home++ ++k-2++). Set the View Window (++k-tools++ ++k-4++ on the Graph tab) to x from −1 to 10 and y from −1 to 10.
2. On y1, choose the type **y≤** with ++k-tools++ ++k-8++, and type ++k-lp++ ++k-1+k-6++ ++k-sub++ ++k-x++ ++k-rp++ ++k-div++ ++k-2++ ++k-exe++.
3. On y2, again ++k-tools++ ++k-8++, and type ++k-1+k-8++ ++k-sub++ ++k-3++ ++k-x++ ++k-exe++.
4. On y3, choose **y=** (++k-tools++ ++k-1++) for an **objective line** $3x + 4y = 36$, that is ++k-lp++ ++k-3+k-6++ ++k-sub++ ++k-3++ ++k-x++ ++k-rp++ ++k-div++ ++k-4++ ++k-exe++. (Why 36? See step 6.)

<figure class="shot" markdown>
![Functions: y1 ≤ (16 − x) ÷ 2, y2 ≤ 18 − 3x, y3 = (36 − 3x) ÷ 4](../assets/shots/ex-lp-functions.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">The two constraints and an objective line.</figcaption>
</figure>

5. Press ++k-exe++ to draw. Each inequality shades the region below its line; the **feasible region** is the part of the first quadrant shaded by both.

<figure class="shot" markdown>
![The blue line y = (16 − x)/2 and the red line y = 18 − 3x, each with dotted shading below, crossing at (4, 6); the green objective line passes through the same point](../assets/shots/ex-lp-graph.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">The feasible region is the doubly shaded area in the first quadrant, a quadrilateral with corners (0, 0), (6, 0), (4, 6) and (0, 8).</figcaption>
</figure>

6. **The vertex.** Choose ++k-tools++ ++k-2++ ++k-4++ (Solve › Intersection), choose y1 and then y2 with ++k-ok++:

<figure class="shot" markdown>
![Intersection x = 4, y = 6 marked where the boundary lines cross](../assets/shots/ex-lp-vertex.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">The constraints meet at (4, 6).</figcaption>
</figure>

## Answer

The maximum of a linear objective is at a vertex of the feasible region. Evaluate $P$ at each:

| Vertex | $P = 3x + 4y$ |
|---|---|
| (0, 0) | 0 |
| (6, 0) | 18 |
| (4, 6) | **36** |
| (0, 8) | 32 |

Make **4 standard and 6 deluxe packs** for a profit of **£36**. The green objective line $3x + 4y = 36$ touches the feasible region only at (4, 6): any line of greater profit misses the region altogether.

## Check

- At (4, 6): assembly $4 + 12 = 16$ hours and ribbon $12 + 6 = 18$ m, so both resources are used exactly.
- The objective line has gradient $-\frac34$, between the gradients of the constraints ($-\frac12$ and $-3$), which is why the optimum is at their intersection.
