---
title: "Conics calculator: parabolas, circles, ellipses and hyperbolas"
description: Draw parabolas, circles, ellipses and hyperbolas in Riemann's Conics tool and read off their focus, directrix, vertex, centre, radius, asymptotes, eccentricity and intercepts.
---

# Conics

Conics draws a conic section from its standard equation and finds its features: foci, directrix, vertices, centre, radius, asymptotes, eccentricity, axis of symmetry, latus rectum and intercepts. Open it with {{HOME}} {{9}}. Screenshots on this page use the **Modern Dark** finish.

There are two tabs, **Form** and **Graph**; switch with {{TABL}} {{TABR}}, or press {{=}} on Form to draw the graph.

## Choose a form

{{TOOLS}} on the Form tab chooses the equation:

@shot conic-type | The Type menu: 1 y = ax² + bx + c, 2 x = ay² + by + c, 3 (x−h)² + (y−k)² = r², 4 (x−h)²/a² + (y−k)²/b² = 1, 5 (x−h)²/a² − (y−k)²/b² = 1, 6 (y−k)²/a² − (x−h)²/b² = 1 | {{TOOLS}} on the Form tab.

| Form | Curve |
|---|---|
| 1, 2 | parabola opening up/down, or left/right |
| 3 | circle, centre (h, k), radius r |
| 4 | ellipse, centre (h, k), semi-axes a (across) and b (up) |
| 5, 6 | hyperbola opening left/right, or up/down |

Then set the numbers: select a letter with {{UP}} {{DOWN}}, type its value and press {{=}}. An equation such as $4x^2 + 9y^2 = 36$ must first be divided into standard form: $\frac{x^2}{9}+\frac{y^2}{4}=1$, so a = 3 and b = 2.

## Graph Solve

On the Graph tab, {{UP}} and {{DOWN}} step through the features this kind of conic has. The current one is written at the bottom of the screen and marked on the graph: points as small squares, lines (directrix, axis, asymptotes) drawn across it.

### Example: an elliptical orbit

A comet's orbit is modelled as $\frac{x^2}{25}+\frac{y^2}{16}=1$ (units: astronomical units), with the Sun at a focus. Find the foci, the eccentricity, and the comet's closest and furthest distances from the Sun.

Choose form 4, set a = {{5}} {{=}} and b = {{4}} {{=}} (h = k = 0), and press {{=}} to draw it. Press {{DOWN}} to step through the features:

@row
@shot conic-form | Form tab: Ellipse, (x−h)²/a² + (y−k)²/b² = 1, a = 5, b = 4, h = 0, k = 0 | The ellipse's numbers.
@shot conic-ellipse-focus | The ellipse x²/25 + y²/16 = 1 with the foci marked: Focus (−3, 0) (3, 0) | Focus.
@endrow

@row
@shot conic-ellipse-vertex | Vertex (−5, 0) (5, 0) marked on the ellipse | Vertex.
@shot conic-ellipse-ecc | Eccentricity 0.6 | Eccentricity.
@endrow

The foci are at (±3, 0) because $c^2 = a^2 - b^2 = 25 - 16 = 9$, and the eccentricity is $e = c/a = 0.6$. With the Sun at (3, 0), the closest point is the vertex (5, 0), 2 AU away, and the furthest is (−5, 0), 8 AU away.

### Example: a satellite dish

A dish is 1.6 m across and 0.2 m deep. Where should the receiver go? Model the cross-section as $y = ax^2$ through (0.8, 0.2): $a = 0.2 / 0.8^2 = 0.3125$. Choose form 1 and set a = 0.3125, b = 0, c = 0.

@row
@shot conic-dish-focus | The parabola y = 0.3125x² with its focus marked: Focus (0, 0.8) | Focus (0, 0.8).
@shot conic-dish-directrix | The directrix y = −0.8 drawn in red below the parabola | Directrix y = −0.8.
@endrow

The receiver goes at the focus, 0.8 m above the centre of the dish: $\frac{1}{4a} = \frac{1}{1.25} = 0.8$.

### Example: a hyperbola's asymptotes

For $\frac{x^2}{9}-\frac{y^2}{4}=1$ (form 5, a = 3, b = 2):

@row
@shot conic-hyp-asym | The hyperbola with its two asymptotes in red: y = 0.6666666667x, y = −0.6666666667x | Asymptotes $y = \pm\frac23x$.
@shot conic-hyp-focus | Focus (−3.605551275, 0) (3.605551275, 0) | Foci at $(\pm\sqrt{13}, 0)$.
@endrow

Here $c^2 = a^2 + b^2 = 13$, and the eccentricity is $\frac{\sqrt{13}}{3} = 1.201850425$, more than 1 as for every hyperbola.

## Modify

{{TOOLS}} on the Graph tab has **Solve…** (the same features as a menu), **Type…** and **Modify**. Modify changes the numbers while you watch: {{UP}} {{DOWN}} choose a letter, {{LEFT}} {{RIGHT}} step it by 0.5, and typing a number sets it exactly. {{BACK}} leaves Modify.

@video conic-modify | Animation: Modify on the ellipse x²/25 + y²/b² = 1. Stepping b down from 3.5 to 1 squashes the ellipse flat, then stepping back up to 4 makes it rounder again | Modify: as b shrinks, the ellipse gets flatter and its eccentricity grows towards 1.

The view rescales to fit the curve after each step, so watch the numbers on the axes.

## What each form can find

| Feature | Parabola | Circle | Ellipse | Hyperbola |
|---|---|---|---|---|
| Focus, Vertex | yes | | yes | yes |
| Directrix, Axis of Symmetry, Latus Rectum | yes | | | |
| Center | | yes | yes | yes |
| Radius | | yes | | |
| Asymptotes | | | | yes |
| Eccentricity | yes | | yes | yes |
| x- and y-Intercept | yes | yes | yes | yes |

An intercept that does not exist is shown as "none".
