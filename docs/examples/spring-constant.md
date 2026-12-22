---
title: "Example: the spring constant from a graph"
description: "Worked example on Riemann. Find a spring's constant k and its uncertainty from extension readings, with error bars, a best-fit line and the steepest and shallowest gradients."
---

# The spring constant

*GCSE / A level physics · Spreadsheet · Graphite finish*

## Problem

A spring hangs beside a ruler. Weights are added one newton at a time, and the position of the bottom of the spring is read to ± 0.1 cm.

| Force F (N) | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| Reading (cm) | 12.0 | 16.1 | 19.9 | 24.0 | 28.1 | 31.9 |

Find the spring constant k with its uncertainty, and the energy stored in the spring at 5 N.

## Method

Hooke's law is $F = ke$, so $e = \frac{1}{k}F$: a graph of extension against force is a straight line with gradient $\frac{1}{k}$. The force is what was chosen, so it goes along the x-axis.

## Steps

1. Open the Spreadsheet (++k-home++ ++k-5++). Type the forces in column A and the readings in column B.
2. Tap the letter A and give the column the heading F / N. Give B the heading reading / cm and the uncertainty 0.1.
3. Give C the heading e / m and the formula =(B-\$B\$1)/100. Each extension is the reading less the first one, in metres. \$B\$1 always means the first reading.

<figure class="shot tablet" markdown>
![The spring readings: F / N from 0 to 5, reading / cm ± 0.1 from 12.0 to 31.9, and e / m from 0.000 ± 0.002 to 0.199 ± 0.002](../assets/shots/ex-spring-data.webp){ width="1400" height="875" loading=lazy }
<figcaption markdown="span">The extensions, worked out by the column's formula.</figcaption>
</figure>

Each extension is one reading minus another, so its uncertainty is 0.1 + 0.1 = 0.2 cm, or 0.002 m.

4. With the cursor in C, choose ++k-tools++ › Statistics › Best-fit line ± › Draw.

<figure class="shot tablet" markdown>
![Extension against force: six points with error bars, close to a red line through the origin, with the steepest and shallowest lines dashed; gradient = 0.0399 ± 0.0006 m N⁻¹](../assets/shots/ex-spring-fit.webp){ width="1400" height="875" loading=lazy }
<figcaption markdown="span">The gradient is 0.0399 ± 0.0006 m N⁻¹.</figcaption>
</figure>

5. Press ++k-exe++ to go back to the sheet. In D1 type =1/gradient, and in D2 the energy ½Fe at 5 N: =A6*C6/2.

<figure class="shot tablet" markdown>
![D1 holds 1 ÷ gradient = 25.1 ± 0.4 and D2 holds 0.497 ± 0.005](../assets/shots/ex-spring-k.webp){ width="1400" height="875" loading=lazy }
<figcaption markdown="span">k in D1 and the energy in D2.</figcaption>
</figure>

## Answer

$k = 25.1 \pm 0.4$ N m⁻¹, and the energy stored at 5 N is $0.497 \pm 0.005$ J.

## Check

- From the last reading alone, $k = \frac{5}{0.199} = 25.1$ N m⁻¹.
- The line passes through the origin within its uncertainty, as Hooke's law says it should.
- $1 \div$ gradient keeps the percentage uncertainty: 0.0006 is about 1.6% of 0.0399, and 1.6% of 25.1 is 0.4. With the cursor on D1, ++k-tools++ › Working shows these steps.
