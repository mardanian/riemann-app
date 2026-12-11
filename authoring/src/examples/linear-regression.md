---
title: "Example: linear regression, correlation and prediction"
description: Worked example on Riemann. Fit a least-squares regression line to revision time and test scores, find the correlation coefficient, and predict a score with the regression coefficients.
---

# Regression and prediction

*A level / first-year university · Statistics and Calculator · Modern Light finish*

## Problem

A teacher records the hours of revision $x$ and the test score $y$ (out of 100) for eight students.

| Hours, $x$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| Score, $y$ | 38 | 45 | 51 | 55 | 62 | 68 | 70 | 79 |

1. Find the equation of the least-squares regression line of $y$ on $x$.
2. Find the product moment correlation coefficient $r$ and comment on it.
3. Estimate the score of a student who revises for 6.5 hours, and comment on the reliability.

## Enter the data

1. Open Statistics: {{HOME}} {{3}}. On the Data tab, type the hours into List 1, pressing {{=}} after each: {{1}} {{=}} {{2}} {{=}} … {{8}} {{=}}.
2. Press {{RIGHT}}, then {{UP}} until you are at the top of List 2, and type the scores the same way.

@shot ex-e-data | Data tab, scrolled down: List 1 holds 3 to 8 and List 2 holds 51, 55, 62, 68, 70, 79 | The lists (the last six rows).

## Parts 1 and 2: the regression line and r

1. Press {{=}} to go to Setup. Set **Do** to Calculate Regression ({{LEFT}} {{RIGHT}} change it).
2. Set **Type** to Linear Reg (ax+b), **XList** List 1, **YList** List 2.
3. Press {{=}}.

@row
@shot ex-e-setup | Setup: Do Calculate Regression, Type Linear Reg (ax+b), XList List 1, YList List 2, Freq 1 | Setup.
@shot ex-e-result | Result: a = 5.595238095, b = 33.32142857, r = 0.9957984709, r² = 0.9916145946, MSe = 1.853174603 | The regression.
@endrow

The regression line is

$$y = 5.60x + 33.3 \quad (3 \text{ s.f.})$$

and $r = 0.996$. This is very strong positive correlation: students who revised for longer tended to score higher, and the points lie very close to a straight line.

To see it, set **Do** to Draw Plot and press {{=}}:

@shot ex-e-plot | Scatter plot of the eight points with the regression line y = 5.595x + 33.32 and r = 0.996 | Draw Plot.

## Part 3: predict

The coefficients are stored, so you can use them without retyping. In the Calculator ({{HOME}} {{1}}):

1. {{CATALOG}}, move down to **Statistics** and press {{OK}}. Move down to **a** (press {{PGDN}} three times, then {{UP}}) and press {{OK}}.
2. Type {{×}} {{6.5}} {{+}}.
3. {{CATALOG}}, **Statistics** again, and choose **b** ({{PGDN}} three times), then {{=}}.

@row
@shot ex-e-catalog | Catalog › Statistics, page 2: σy, sy, Σxy, minX, maxX, Q1, Med, Q3 and a, with a selected | Choosing a from Catalog › Statistics.
@shot ex-e-predict | The calculation a × 6.5 + b = 69.69047619 | The prediction.
@endrow

$$\hat y = 5.595238 \times 6.5 + 33.321429 = 69.69 \approx 70 \text{ marks.}$$

This estimate is reliable: 6.5 hours is **inside** the range of the data (interpolation) and the correlation is very strong. Predicting for, say, 15 hours would be extrapolation and could give a score above 100.

## Check

With $\sum x = 36$, $\sum y = 468$, $\sum x^2 = 204$, $\sum xy = 2341$ and $n = 8$: $S_{xx} = 204 - \frac{36^2}{8} = 42$ and $S_{xy} = 2341 - \frac{36 \times 468}{8} = 235$, so $a = \frac{235}{42} = 5.595\ldots$ and $b = \bar y - a\bar x = 58.5 - 5.595 \times 4.5 = 33.32$. ✓
