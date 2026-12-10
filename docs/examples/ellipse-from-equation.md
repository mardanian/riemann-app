---
title: "Example: an ellipse from its general equation"
description: "Worked example on Riemann. Complete the square to put 4x² + 9y² − 16x + 54y + 61 = 0 in standard form, then draw the ellipse in Conics and read off its centre, foci, eccentricity and intercepts."
---

# An ellipse from its equation

*A level Further Maths / first-year university · Conics · Forest finish*

## Problem

Show that $4x^2 + 9y^2 - 16x + 54y + 61 = 0$ is an ellipse. Find its centre, foci and eccentricity, and where it crosses the y-axis.

## Complete the square

$$4(x^2 - 4x) + 9(y^2 + 6y) + 61 = 0$$
$$4(x-2)^2 - 16 + 9(y+3)^2 - 81 + 61 = 0$$
$$4(x-2)^2 + 9(y+3)^2 = 36$$
$$\frac{(x-2)^2}{9} + \frac{(y+3)^2}{4} = 1$$

This is an ellipse with $h = 2$, $k = -3$, $a = 3$ and $b = 2$. Conics needs it in exactly this standard form.

## Steps

1. Open Conics (++k-home++ ++k-9++) and choose the ellipse form: ++k-tools++ ++k-4++.
2. Set a = ++k-3++, b = ++k-2++, h = ++k-2++ and k = ++k-sub++ ++k-3++, each followed by ++k-exe++.
3. Press ++k-exe++ to draw it.

<div class="shot-row" markdown>
<figure class="shot" markdown>
![Form: Ellipse, (x−h)²/a² + (y−k)²/b² = 1, a 3, b 2, h 2, k −3](../assets/shots/ex-ell-form.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">The standard form.</figcaption>
</figure>
<figure class="shot" markdown>
![The ellipse (x−2)²/9 + (y+3)²/4 = 1, centred below the x-axis and crossing the y-axis](../assets/shots/ex-ell-graph.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">The graph.</figcaption>
</figure>
</div>

4. Press ++k-down++ to step through the features.

<div class="shot-row" markdown>
<figure class="shot" markdown>
![Center (2, −3) marked](../assets/shots/ex-ell-centre.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">The centre.</figcaption>
</figure>
<figure class="shot" markdown>
![Focus (−0.2360679775, −3) (4.236067977, −3)](../assets/shots/ex-ell-focus.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">The foci.</figcaption>
</figure>
</div>

<div class="shot-row" markdown>
<figure class="shot" markdown>
![Eccentricity 0.7453559925](../assets/shots/ex-ell-ecc.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">The eccentricity.</figcaption>
</figure>
<figure class="shot" markdown>
![y-Intercept (0, −4.490711985) (0, −1.509288015)](../assets/shots/ex-ell-yint.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">Where it crosses the y-axis.</figcaption>
</figure>
</div>

## Answer

- Centre $(2, -3)$.
- Foci $(2 \pm \sqrt5, -3)$, that is $(-0.236, -3)$ and $(4.236, -3)$.
- Eccentricity $e = \frac{\sqrt5}{3} = 0.745$.
- It crosses the y-axis at $y = -3 \pm \frac{2\sqrt5}{3}$, that is $y = -4.491$ and $y = -1.509$.

## Check

- $c^2 = a^2 - b^2 = 9 - 4 = 5$, so the foci are $\sqrt5$ either side of the centre along the major (horizontal) axis, and $e = \frac{c}{a} = \frac{\sqrt5}{3}$.
- At $x = 0$: $\frac{4}{9} + \frac{(y+3)^2}{4} = 1$, so $(y+3)^2 = \frac{20}{9}$ and $y = -3 \pm \frac{2\sqrt5}{3}$.
- Put $(0, -1.509)$ back into the original equation: $9(2.2779) + 54(-1.509) + 61 = 20.50 - 81.50 + 61 = 0$ ✓.

The sum of the distances from any point on the ellipse to the two foci is $2a = 6$: an ellipse is the path of a point whose distances to two fixed points add to a constant, which is why planets' orbits, with the Sun at one focus, are ellipses.
