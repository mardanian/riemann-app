---
title: "Riemann sum calculator: left, right, midpoint and trapezium sums"
description: "Worked example on Riemann. Approximate the area under y = x² from 0 to 2 with left, right and midpoint Riemann sums and the trapezium rule, using the Σ template, and watch them approach the exact integral 8/3."
---

# Riemann sums

*A level / university calculus · Calculator · Forest finish*

## Problem

Approximate $\displaystyle\int_0^2 x^2\,dx$ with 4 strips of equal width using

1. a left Riemann sum, 2. a right Riemann sum, 3. a midpoint sum, 4. the trapezium rule,

then see how the sums improve with 100 strips.

## Set up

With $n$ strips on $[a, b]$, each has width $h = \frac{b-a}{n}$ and the $k$-th strip starts at $x_k = a + kh$. The sums are

$$L = h\sum_{k=0}^{n-1} f(x_k), \qquad R = h\sum_{k=1}^{n} f(x_k), \qquad M = h\sum_{k=0}^{n-1} f\!\left(x_k + \tfrac h2\right)$$

Here $a = 0$, $b = 2$, $n = 4$, so $h = 0.5$ and $x_k = 0.5k$.

## Four strips

The Σ template is ++k-catalog++ ++k-1++ ++k-4++: type the term, ++k-right++ to the lower limit, ++k-right++ to the upper limit. Riemann's Σ uses x as its counter, so x plays the part of k.

1. Open the Calculator: ++k-home++ ++k-1++.
2. Left sum: ++k-0++ ++k-dot++ ++k-5++ ++k-mul++ ++k-catalog++ ++k-1++ ++k-4++ ++k-lp++ ++k-0++ ++k-dot++ ++k-5++ ++k-x++ ++k-rp++ ++k-sq++ ++k-right++ ++k-0++ ++k-right++ ++k-3++ ++k-exe++.
3. Right sum: the same with limits 1 and 4.
4. Midpoint sum: the same as the left sum with the term $(0.5x + 0.25)^2$.

<figure class="shot" markdown>
![0.5 × Σ from x = 0 to 3 of (0.5x)² = 7/4; from 1 to 4 = 15/4; 0.5 × Σ from 0 to 3 of (0.5x + 0.25)² = 21/8](../assets/shots/ex4-riemann-4.webp){ width="720" height="581" loading=lazy }
<figcaption markdown="span">Left, right and midpoint sums with 4 strips.</figcaption>
</figure>

| Method | 4 strips |
|---|---|
| Left | $\frac74 = 1.75$ |
| Right | $\frac{15}4 = 3.75$ |
| Midpoint | $\frac{21}8 = 2.625$ |
| Trapezium, $\frac{L + R}2$ | $\frac{11}4 = 2.75$ |

$x^2$ is increasing on $[0, 2]$, so the left sum is too small and the right sum too big. The midpoint sum is closest.

## A hundred strips, and the exact area

With $n = 100$, $h = 0.02$:

5. Left: ++k-0++ ++k-dot++ ++k-0+k-2++ ++k-mul++ ++k-catalog++ ++k-1++ ++k-4++ ++k-lp++ ++k-0++ ++k-dot++ ++k-0+k-2++ ++k-x++ ++k-rp++ ++k-sq++ ++k-right++ ++k-0++ ++k-right++ ++k-9+k-9++ ++k-exe++.
6. Midpoint: the same with the term $(0.02x + 0.01)^2$.
7. The exact integral: ++k-catalog++ ++k-1++ ++k-3++ ++k-x++ ++k-sq++ ++k-right++ ++k-0++ ++k-right++ ++k-2++ ++k-exe++.

<figure class="shot" markdown>
![With 100 strips: left sum 2.6268, midpoint sum 2.6666; ∫ from 0 to 2 of x² dx = 2.666666667](../assets/shots/ex4-riemann-100.webp){ width="720" height="581" loading=lazy }
<figcaption markdown="span">The sums close in on 8/3.</figcaption>
</figure>

$$\int_0^2 x^2\,dx = \left[\frac{x^3}{3}\right]_0^2 = \frac83 = 2.6667$$

The left sum's error is $2.6667 - 2.6268 = 0.0399$, and the midpoint's only $0.0000667$. Halving the width roughly halves the left sum's error, but quarters the midpoint's.

## Check

By hand with 4 strips: $L = 0.5(0 + 0.25 + 1 + 2.25) = 1.75$ ✓ and $R = 0.5(0.25 + 1 + 2.25 + 4) = 3.75$ ✓.

To see the area under a curve on a graph, use Graphs › Solve › ∫dx (see [area under a curve](area-under-curve.md)). For a sum with a table of every term, use [Sequences](../tools/sequences.md).
