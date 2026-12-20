---
title: "Example: sums of arithmetic and geometric series"
description: "Worked example on Riemann. Sum an arithmetic series, a geometric series and a convergent geometric series with the Σ template, and check each with its formula."
---

# Arithmetic and geometric series

*A level · Calculator · Graphite finish*

## Problem

1. Find the sum of the first 20 terms of the arithmetic series $3 + 7 + 11 + \dots$
2. Find the sum of the first 10 terms of the geometric series $5 + 10 + 20 + \dots$
3. Find the sum to infinity of $24 + 12 + 6 + \dots$

## The Σ template

++k-catalog++ ++k-1++ ++k-4++ gives $\sum$. Type the general term in x, then ++k-right++ to the lower limit and ++k-right++ to the upper limit, and press ++k-exe++.

1. Open the Calculator: ++k-home++ ++k-1++.
2. Arithmetic, $u_x = 3 + 4(x - 1)$: ++k-catalog++ ++k-1++ ++k-4++ ++k-3++ ++k-add++ ++k-4++ ++k-lp++ ++k-x++ ++k-sub++ ++k-1++ ++k-rp++ ++k-right++ ++k-1++ ++k-right++ ++k-2+k-0++ ++k-exe++.
3. Geometric, $u_x = 5 \times 2^{x-1}$: ++k-catalog++ ++k-1++ ++k-4++ ++k-5++ ++k-mul++ ++k-2++ ++k-pow++ ++k-x++ ++k-sub++ ++k-1++ ++k-right++ ++k-right++ ++k-1++ ++k-right++ ++k-1+k-0++ ++k-exe++. (The first ++k-right++ leaves the power.)
4. The infinite series cannot be summed for ever, but its partial sums settle down: sum 50 terms of $24 \times 0.5^{x-1}$, ++k-catalog++ ++k-1++ ++k-4++ ++k-2+k-4++ ++k-mul++ ++k-0++ ++k-dot++ ++k-5++ ++k-pow++ ++k-x++ ++k-sub++ ++k-1++ ++k-right++ ++k-right++ ++k-1++ ++k-right++ ++k-5+k-0++ ++k-exe++.

<figure class="shot" markdown>
![Σ(3+4(x−1)) from 1 to 20 = 820; Σ(5×2^(x−1)) from 1 to 10 = 5,115; Σ(24×0.5^(x−1)) from 1 to 50 = 48](../assets/shots/ex2-series.webp){ width="720" height="581" loading=lazy }
<figcaption markdown="span">The three sums.</figcaption>
</figure>

1. $S_{20} = 820$
2. $S_{10} = 5115$
3. The sum to infinity is 48

## Check with the formulas

- Arithmetic, $a = 3$, $d = 4$: $S_n = \frac n2\big(2a + (n-1)d\big) = 10\,(6 + 76) = 820$ ✓
- Geometric, $a = 5$, $r = 2$: $S_n = \frac{a(r^n - 1)}{r - 1} = 5(1024 - 1) = 5115$ ✓
- Infinite, $a = 24$, $r = \frac12$: the sum to infinity is $\frac{a}{1 - r} = \frac{24}{0.5} = 48$ ✓. The 50-term sum differs from 48 by $48 \times 0.5^{50}$, far too little to show.

For a table of the terms and running totals, or a recurrence such as $u_{n+1} = 2u_n + 1$, use [Sequences](../tools/sequences.md).
