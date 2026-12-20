---
title: "Conics calculator: parabolas, circles, ellipses and hyperbolas"
description: "Draw parabolas, circles, ellipses and hyperbolas in Riemann's Conics tool and read off their focus, directrix, vertex, centre, radius, asymptotes, eccentricity and intercepts."
---

# Conics

Conics draws a conic section from its standard equation and finds its features: foci, directrix, vertices, centre, radius, asymptotes, eccentricity, axis of symmetry, latus rectum and intercepts. Open it with ++k-home++ ++k-9++. Screenshots on this page use the **Modern Dark** finish.

There are two tabs, **Form** and **Graph**; switch with ++k-tabl++ ++k-tabr++, or press ++k-exe++ on Form to draw the graph.

## Choose a form

++k-tools++ on the Form tab chooses the equation:

<figure class="shot" markdown>
![The Type menu: 1 y = ax² + bx + c, 2 x = ay² + by + c, 3 (x−h)² + (y−k)² = r², 4 (x−h)²/a² + (y−k)²/b² = 1, 5 (x−h)²/a² − (y−k)²/b² = 1, 6 (y−k)²/a² − (x−h)²/b² = 1](../assets/shots/conic-type.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span"><span class="keys"><kbd class="key-k-tools">TOOLS</kbd></span> on the Form tab.</figcaption>
</figure>

| Form | Curve |
|---|---|
| 1, 2 | parabola opening up/down, or left/right |
| 3 | circle, centre (h, k), radius r |
| 4 | ellipse, centre (h, k), semi-axes a (across) and b (up) |
| 5, 6 | hyperbola opening left/right, or up/down |

Then set the numbers: select a letter with ++k-up++ ++k-down++, type its value and press ++k-exe++. An equation such as $4x^2 + 9y^2 = 36$ must first be divided into standard form: $\frac{x^2}{9}+\frac{y^2}{4}=1$, so a = 3 and b = 2.

## Graph Solve

On the Graph tab, ++k-up++ and ++k-down++ step through the features this kind of conic has. The current one is written at the bottom of the screen and marked on the graph: points as small squares, lines (directrix, axis, asymptotes) drawn across it.

### Example: an elliptical orbit

A comet's orbit is modelled as $\frac{x^2}{25}+\frac{y^2}{16}=1$ (units: astronomical units), with the Sun at a focus. Find the foci, the eccentricity, and the comet's closest and furthest distances from the Sun.

Choose form 4, set a = ++k-5++ ++k-exe++ and b = ++k-4++ ++k-exe++ (h = k = 0), and press ++k-exe++ to draw it. Press ++k-down++ to step through the features:

<div class="shot-row" markdown>
<figure class="shot" markdown>
![Form tab: Ellipse, (x−h)²/a² + (y−k)²/b² = 1, a = 5, b = 4, h = 0, k = 0](../assets/shots/conic-form.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">The ellipse's numbers.</figcaption>
</figure>
<figure class="shot" markdown>
![The ellipse x²/25 + y²/16 = 1 with the foci marked: Focus (−3, 0) (3, 0)](../assets/shots/conic-ellipse-focus.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">Focus.</figcaption>
</figure>
</div>

<div class="shot-row" markdown>
<figure class="shot" markdown>
![Vertex (−5, 0) (5, 0) marked on the ellipse](../assets/shots/conic-ellipse-vertex.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">Vertex.</figcaption>
</figure>
<figure class="shot" markdown>
![Eccentricity 0.6](../assets/shots/conic-ellipse-ecc.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">Eccentricity.</figcaption>
</figure>
</div>

The foci are at (±3, 0) because $c^2 = a^2 - b^2 = 25 - 16 = 9$, and the eccentricity is $e = c/a = 0.6$. With the Sun at (3, 0), the closest point is the vertex (5, 0), 2 AU away, and the furthest is (−5, 0), 8 AU away.

### Example: a satellite dish

A dish is 1.6 m across and 0.2 m deep. Where should the receiver go? Model the cross-section as $y = ax^2$ through (0.8, 0.2): $a = 0.2 / 0.8^2 = 0.3125$. Choose form 1 and set a = 0.3125, b = 0, c = 0.

<div class="shot-row" markdown>
<figure class="shot" markdown>
![The parabola y = 0.3125x² with its focus marked: Focus (0, 0.8)](../assets/shots/conic-dish-focus.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">Focus (0, 0.8).</figcaption>
</figure>
<figure class="shot" markdown>
![The directrix y = −0.8 drawn in red below the parabola](../assets/shots/conic-dish-directrix.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">Directrix y = −0.8.</figcaption>
</figure>
</div>

The receiver goes at the focus, 0.8 m above the centre of the dish: $\frac{1}{4a} = \frac{1}{1.25} = 0.8$.

### Example: a hyperbola's asymptotes

For $\frac{x^2}{9}-\frac{y^2}{4}=1$ (form 5, a = 3, b = 2):

<div class="shot-row" markdown>
<figure class="shot" markdown>
![The hyperbola with its two asymptotes in red: y = 0.6666666667x, y = −0.6666666667x](../assets/shots/conic-hyp-asym.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">Asymptotes $y = \pm\frac23x$.</figcaption>
</figure>
<figure class="shot" markdown>
![Focus (−3.605551275, 0) (3.605551275, 0)](../assets/shots/conic-hyp-focus.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">Foci at $(\pm\sqrt{13}, 0)$.</figcaption>
</figure>
</div>

Here $c^2 = a^2 + b^2 = 13$, and the eccentricity is $\frac{\sqrt{13}}{3} = 1.201850425$, more than 1 as for every hyperbola.

## Modify

++k-tools++ on the Graph tab has **Solve…** (the same features as a menu), **Type…** and **Modify**. Modify changes the numbers while you watch: ++k-up++ ++k-down++ choose a letter, ++k-left++ ++k-right++ step it by 0.5, and typing a number sets it exactly. ++k-back++ leaves Modify.

<figure class="anim" markdown>
<video autoplay loop muted playsinline preload="metadata" width="720" height="474" poster="../../assets/video/conic-modify-poster.webp" aria-label="Animation: Modify on the ellipse x²/25 + y²/b² = 1. Stepping b down from 3.5 to 1 squashes the ellipse flat, then stepping back up to 4 makes it rounder again"><source src="../assets/video/conic-modify.mp4" type="video/mp4"></video>
<img class="rm-poster" src="../assets/video/conic-modify-poster.webp" alt="Animation: Modify on the ellipse x²/25 + y²/b² = 1. Stepping b down from 3.5 to 1 squashes the ellipse flat, then stepping back up to 4 makes it rounder again" width="720" height="474" loading="lazy">
<figcaption markdown="span">Modify: as b shrinks, the ellipse gets flatter and its eccentricity grows towards 1.</figcaption>
</figure>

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
