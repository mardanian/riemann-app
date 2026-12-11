---
title: "Example: half-life from experimental data"
description: Worked example on Riemann. Fit an exponential decay model to count-rate data from a radioactive sample with exponential regression, and find the half-life.
---

# Half-life from data

*A level chemistry and physics / first-year university · Statistics and Calculator · Forest finish*

## Problem

In a practical, the count rate from a radioactive sample (corrected for background radiation) is measured every 5 minutes.

| Time $t$ (min) | 0 | 5 | 10 | 15 | 20 | 25 | 30 |
|---|---|---|---|---|---|---|---|
| Count rate $A$ (counts per minute) | 812 | 528 | 341 | 222 | 152 | 95 | 66 |

Fit a model $A = A_0e^{-\lambda t}$ and find the half-life of the isotope.

## Why exponential regression

Radioactive decay is exponential, so $\ln A = \ln A_0 - \lambda t$ is a straight line in $t$. Exponential regression finds the best $a$ and $b$ in $A = a e^{bx}$ by fitting that line, so $b = -\lambda$, and the half-life is

$$t_{1/2} = \frac{\ln 2}{\lambda} = -\frac{\ln 2}{b}.$$

## Steps

1. Open Statistics ({{HOME}} {{3}}). Type the times into List 1 and the count rates into List 2, pressing {{=}} after each number.

@shot ex-hl-data | Data tab: List 1 holds 0, 5, 10, 15, 20, 25, 30 and List 2 holds 812, 528, 341, 222, 152, 95, 66 | The data.

2. Press {{TABR}} for Setup. Set **Do** to Calculate Regression and **Type** to Exp Reg (a·e^bx) with {{LEFT}} {{RIGHT}}; XList is List 1 and YList is List 2. Press {{=}}.

@row
@shot ex-hl-setup | Setup: Do Calculate Regression, Type Exp Reg (a·e^bx), XList List 1, YList List 2, Freq 1 | Setup.
@shot ex-hl-result | Result: Exp Reg (a·e^bx), a = 800.488114, b = −0.08405698239, r = −0.9997145013, r² = 0.999429084 | The fitted model.
@endrow

3. To see the fit, set **Do** to Draw Plot and press {{=}}.

@shot ex-hl-plot | The seven points with the red curve y = 800.5·e^(−0.08406x) passing through them | The data and the exponential model.

4. Calculate the half-life in the Calculator ({{HOME}} {{1}}): type {{−}} {{SHIFT EXP}} {{2}} {{)}} {{÷}}, then insert **b** from {{CATALOG}} › Statistics (move down to b and press {{OK}}), and press {{=}}.

@shot ex-hl-calc | −ln(2) ÷ b = 8.246158271 | The half-life in minutes.

## Answer

$A = 800e^{-0.0841t}$, so $\lambda = 0.0841$ min⁻¹ and the half-life is **8.2 minutes** (2 s.f.).

## Check

- Reading the table: the count rate falls from 812 to about half (406) between 5 and 10 minutes, and from 528 to about 264 between 10 and 15 minutes, so a half-life a little over 8 minutes is right.
- $r^2 = 0.9994$: the points fit the exponential model very closely. In a real experiment, random decay makes counts scatter more, especially at low count rates.
- By hand, plot $\ln A$ against $t$: the gradient is $\frac{\ln 66 - \ln 812}{30} = -0.0837$, close to $b$.
