---
title: "Example: solve an exponential equation with logarithms"
description: "Worked example on Riemann. Solve 3^x = 20 with a logarithm to base 3, with the change of base rule, and check the answer."
---

# Exponential equations and logarithms

*GCSE / A level · Calculator · Graphite finish*

## Problem

Solve $3^x = 20$, giving $x$ to 3 significant figures.

## Solve

Taking logs to base 3: $x = \log_3 20$.

1. Open the Calculator: ++k-home++ ++k-1++.
2. ++k-shift+k-pow++ gives $\log_a b$: type the base ++k-3++, ++k-right++, then ++k-2+k-0++ and ++k-exe++.
3. The same by the change of base rule, $\log_3 20 = \frac{\log 20}{\log 3}$: ++k-shift+k-sq++ ++k-2+k-0++ ++k-rp++ ++k-div++ ++k-shift+k-sq++ ++k-3++ ++k-rp++ ++k-exe++. (++k-shift+k-sq++ is log, to base 10; ln, ++k-shift+k-exp++, works just as well.)
4. Check: ++k-3++ ++k-pow++ ++k-alpha+k-exe++ ++k-exe++ raises 3 to the last answer (++k-alpha+k-exe++ is Ans).

<figure class="shot" markdown>
![log₃(20) = 2.726833028, log(20)÷log(3) = 2.726833028, and 3^Ans = 20](../assets/shots/ex-logs.webp){ width="720" height="581" loading=lazy }
<figcaption markdown="span">Both methods agree, and 3 to that power is 20.</figcaption>
</figure>

$$x = 2.73 \text{ (3 s.f.)}$$

## Check

$3^2 = 9$ and $3^3 = 27$, so $x$ is between 2 and 3, and nearer 3 since 20 is nearer 27. ✓ For an equation such as $3^{2x} - 4 \cdot 3^x + 3 = 0$, substitute $u = 3^x$ and solve the quadratic with [Equations](../tools/equations.md).
