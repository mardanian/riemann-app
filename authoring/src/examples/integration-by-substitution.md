---
title: "Example: integration by substitution, checked numerically"
description: Worked example on Riemann. Evaluate the definite integral of 2x(x² + 1)³ from 0 to 1 by the substitution u = x² + 1, and check the answer with the ∫ template.
---

# Integration by substitution

*A level · Calculator · Forest finish*

## Problem

Use the substitution $u = x^2 + 1$ to find

$$\int_0^1 2x\,(x^2 + 1)^3\,dx$$

## By substitution

With $u = x^2 + 1$, $\frac{du}{dx} = 2x$, so $2x\,dx = du$. The limits change too: $x = 0$ gives $u = 1$ and $x = 1$ gives $u = 2$.

$$\int_0^1 2x\,(x^2+1)^3\,dx = \int_1^2 u^3\,du = \left[\frac{u^4}{4}\right]_1^2 = \frac{16 - 1}{4} = \frac{15}{4}$$

## Check on the calculator

1. Open the Calculator: {{HOME}} {{1}}.
2. {{CATALOG}} {{1}} {{3}} gives the ∫ template. Type the integrand {{2}} {{x}} {{(}} {{x}} {{SQ}} {{+}} {{1}} {{)}} {{POW}} {{3}} {{RIGHT}}, then {{RIGHT}} to the lower limit {{0}}, {{RIGHT}} to the upper limit {{1}}, and {{=}}.
3. The worked answer: {{FRAC}} {{2}} {{POW}} {{4}} {{RIGHT}} {{−}} {{1}} {{DOWN}} {{4}} {{RIGHT}} {{=}}.

@shot ex3-integral | ∫ from 0 to 1 of 2x(x²+1)³ dx = 3.75, and (2⁴ − 1)/4 = 15/4 | The integral agrees with the substitution.

$$\int_0^1 2x\,(x^2 + 1)^3\,dx = \frac{15}{4} = 3.75 \quad ✓$$

The calculator integrates numerically, so it gives 3.75 rather than $\frac{15}{4}$; it is a check on the algebra, not a replacement for it. Forgetting to change the limits is the usual slip: $\left[\frac{u^4}{4}\right]_0^1$ would give $\frac14$, which the check catches at once.
