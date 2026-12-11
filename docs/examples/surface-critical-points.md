---
title: "Example: critical points of a function of two variables"
description: "Worked example on Riemann. Find and classify the critical points of f(x, y) = x³ − 3x + y² with partial derivatives, then see the minimum and the saddle point on a 3D graph with trace and level curves."
---

# Critical points of a surface

*First-year university multivariable calculus · 3D Graphs · Ivory finish*

## Problem

Find the critical points of $f(x, y) = x^3 - 3x + y^2$ and classify each one as a local maximum, local minimum or saddle point. Check the answer on a 3D graph.

## By hand

The partial derivatives are

$$f_x = 3x^2 - 3, \qquad f_y = 2y.$$

Both are zero when $x = \pm1$ and $y = 0$, so the critical points are $(1, 0)$ and $(-1, 0)$. The second derivatives are $f_{xx} = 6x$, $f_{yy} = 2$ and $f_{xy} = 0$, so

$$D = f_{xx}f_{yy} - f_{xy}^2 = 12x.$$

- At $(1, 0)$: $D = 12 > 0$ and $f_{xx} = 6 > 0$, so a **local minimum**, with $f = -2$.
- At $(-1, 0)$: $D = -12 < 0$, so a **saddle point**, with $f = 2$.

## On Riemann

1. Open 3D Graphs (++k-home++ ++k-x++) and type z1: ++k-x++ ++k-pow++ ++k-3++ ++k-right++ ++k-sub++ ++k-3++ ++k-x++ ++k-add++ ++k-alpha+k-sub++ ++k-sq++ ++k-exe++ (++k-alpha+k-sub++ is y).
2. Set the ranges with ++k-tools++ ++k-1++ (Range…): x from −2.25 to 2.25 and y from −2 to 2, each followed by ++k-exe++. With this x range the trace moves in steps of exactly 0.25. Press ++k-exe++ to draw.

<div class="shot-row" markdown>
<figure class="shot" markdown>
![Functions tab: z1 = x³ − 3x + y²](../assets/shots/ex-3d-functions.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">The function.</figcaption>
</figure>
<figure class="shot" markdown>
![The surface: a valley on the right and a ridge-like fold on the left, with axes x, y and z](../assets/shots/ex-3d-surface.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">The surface $z = x^3 - 3x + y^2$.</figcaption>
</figure>
</div>

3. **Trace** (++k-tools++ ++k-7++) starts at the origin. Press ++k-right++ four times to reach $x = 1$, then ++k-left++ eight times to reach $x = -1$.

<div class="shot-row" markdown>
<figure class="shot" markdown>
![Trace at x = 1, y = 0, z = −2, at the bottom of the valley](../assets/shots/ex-3d-min.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">$(1, 0, -2)$: the bottom of the valley.</figcaption>
</figure>
<figure class="shot" markdown>
![Trace at x = −1, y = 0, z = 2, on the fold](../assets/shots/ex-3d-saddle.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">$(-1, 0, 2)$: the saddle.</figcaption>
</figure>
</div>

4. **Level curves.** Choose ++k-tools++ ++k-5++ ++k-3++ (Cross Z), then ++k-tools++ ++k-5++ ++k-4++ (Position…) and type ++k-2++ ++k-exe++: the cut at the saddle's height crosses itself at the saddle point. Then try ++k-sub++ ++k-1+k-dot+k-5++: just above the minimum, the cut is a small closed loop around it.

<div class="shot-row" markdown>
<figure class="shot" markdown>
![Cross section z = 2 in purple: a curve that crosses itself](../assets/shots/ex-3d-cross-saddle.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">z = 2: the level curve crosses itself at the saddle.</figcaption>
</figure>
<figure class="shot" markdown>
![Cross section z = −1.5 in purple: a small loop around the valley floor, and a separate curve on the far left](../assets/shots/ex-3d-cross-min.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">z = −1.5: a small loop around the minimum.</figcaption>
</figure>
</div>

## Answer

$(1, 0)$ is a local minimum with $f(1, 0) = -2$; $(-1, 0)$ is a saddle point with $f(-1, 0) = 2$.

## Check

- $f(1, 0) = 1 - 3 + 0 = -2$ and $f(-1, 0) = -1 + 3 + 0 = 2$, matching the trace.
- Near a minimum, level curves are small closed loops; at a saddle, the level curve through it crosses itself. That is exactly what the cross sections show.
- The minimum is only local: along $y = 0$, $f = x^3 - 3x$ goes below −2 when $x < -2$, which you can see in the far-left curve at z = −1.5.
