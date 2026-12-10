---
title: "Example: half-life from experimental data"
description: "Worked example on Riemann. Fit an exponential decay model to count-rate data from a radioactive sample with exponential regression, and find the half-life."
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

1. Open Statistics (++k-home++ ++k-3++). Type the times into List 1 and the count rates into List 2, pressing ++k-exe++ after each number.

<figure class="shot" markdown>
![Data tab: List 1 holds 0, 5, 10, 15, 20, 25, 30 and List 2 holds 812, 528, 341, 222, 152, 95, 66](../assets/shots/ex-hl-data.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">The data.</figcaption>
</figure>

2. Press ++k-tabr++ for Setup. Set **Do** to Calculate Regression and **Type** to Exp Reg (a·e^bx) with ++k-left++ ++k-right++; XList is List 1 and YList is List 2. Press ++k-exe++.

<div class="shot-row" markdown>
<figure class="shot" markdown>
![Setup: Do Calculate Regression, Type Exp Reg (a·e^bx), XList List 1, YList List 2, Freq 1](../assets/shots/ex-hl-setup.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">Setup.</figcaption>
</figure>
<figure class="shot" markdown>
![Result: Exp Reg (a·e^bx), a = 800.488114, b = −0.08405698239, r = −0.9997145013, r² = 0.999429084](../assets/shots/ex-hl-result.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">The fitted model.</figcaption>
</figure>
</div>

3. To see the fit, set **Do** to Draw Plot and press ++k-exe++.

<figure class="shot" markdown>
![The seven points with the red curve y = 800.5·e^(−0.08406x) passing through them](../assets/shots/ex-hl-plot.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">The data and the exponential model.</figcaption>
</figure>

4. Calculate the half-life in the Calculator (++k-home++ ++k-1++): type ++k-sub++ ++k-shift+k-exp++ ++k-2++ ++k-rp++ ++k-div++, then insert **b** from ++k-catalog++ › Statistics (move down to b and press ++k-ok++), and press ++k-exe++.

<figure class="shot" markdown>
![−ln(2) ÷ b = 8.246158271](../assets/shots/ex-hl-calc.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">The half-life in minutes.</figcaption>
</figure>

## Answer

$A = 800e^{-0.0841t}$, so $\lambda = 0.0841$ min⁻¹ and the half-life is **8.2 minutes** (2 s.f.).

## Check

- Reading the table: the count rate falls from 812 to about half (406) between 5 and 10 minutes, and from 528 to about 264 between 10 and 15 minutes, so a half-life a little over 8 minutes is right.
- $r^2 = 0.9994$: the points fit the exponential model very closely. In a real experiment, random decay makes counts scatter more, especially at low count rates.
- By hand, plot $\ln A$ against $t$: the gradient is $\frac{\ln 66 - \ln 812}{30} = -0.0837$, close to $b$.
