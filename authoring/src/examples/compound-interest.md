---
title: "Example: compound interest and doubling time"
description: Worked example on Riemann. Find the value of £5000 after 10 years at 3.5% a year compounded monthly, and how long it takes to double, using the compound interest formula and logarithms.
---

# Compound interest

*GCSE / A level · Calculator · Graphite finish*

## Problem

£5000 is invested at 3.5% a year, compounded monthly.

1. How much is it worth after 10 years?
2. How long does it take to double?

## Part 1: the value after 10 years

Monthly compounding adds $\frac{3.5\%}{12}$ each month, for $12 \times 10 = 120$ months:

$$A = 5000\left(1 + \frac{0.035}{12}\right)^{120}$$

1. Open the Calculator: {{HOME}} {{1}}.
2. Type {{5000}} {{×}} {{(}} {{1}} {{+}} {{FRAC}} {{0}} {{.}} {{035}} {{DOWN}} {{12}} {{RIGHT}} {{)}} {{POW}} {{120}} {{=}}.

## Part 2: the doubling time

Solve $\left(1 + \frac{0.035}{12}\right)^{m} = 2$ for the number of months $m$ by taking logs: $m = \dfrac{\ln 2}{\ln\left(1 + \frac{0.035}{12}\right)}$. In years, divide by 12 as well:

3. Type {{SHIFT EXP}} {{2}} {{)}} {{÷}} {{(}} {{12}} {{SHIFT EXP}} {{1}} {{+}} {{FRAC}} {{0}} {{.}} {{035}} {{DOWN}} {{12}} {{RIGHT}} {{)}} {{)}} {{=}}. ({{SHIFT EXP}} is ln.)

@shot ex-ci | 5000×(1+0.035/12)^120 = 7,091.724111 and ln(2)÷(12 ln(1+0.035/12)) = 19.83307227 | Both answers.

1. After 10 years the investment is worth **£7091.72**.
2. It doubles after **19.8 years**, that is in the 238th month.

## Check

The rule of 72 estimates the doubling time as $\frac{72}{3.5} \approx 20.6$ years, close to 19.8. For a mortgage or a regular saving, where payments are made as well, use the [Finance](../tools/finance.md) tool's compound interest mode.
