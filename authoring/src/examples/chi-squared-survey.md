---
title: "Example: a χ² test of association on survey data"
description: Worked example on Riemann. Test whether preferred study place is associated with year group, using a χ² two-way test on a contingency table stored as a matrix.
---

# χ² test on survey data

*A level statistics / social science research methods · Calculator and Statistics · Modern Light finish*

## Problem

A students' union surveys 180 students about where they prefer to study.

| | Library | Home | Café |
|---|---|---|---|
| First year | 28 | 45 | 17 |
| Second year | 48 | 27 | 15 |

Test at the 5% level whether preferred study place is associated with year group.

## Hypotheses

- $H_0$: study place and year group are independent.
- $H_1$: they are associated.

## Steps

1. **Store the table as a matrix.** In the Calculator ({{HOME}} {{1}}), choose {{TOOLS}} {{4}} {{6}} (a 2×3 matrix), type the six counts row by row, pressing {{RIGHT}} after each, then store it in Mat A: {{SHIFT x}} {{VARIABLE}} {{4}} {{1}} {{=}}.

@shot ex-chi-matrix | The 2×3 matrix [[28, 45, 17], [48, 27, 15]] stored in Mat A | The observed counts in Mat A.

2. **Set up the test.** In Statistics ({{HOME}} {{3}}), go to Setup ({{TABR}}). Set **Do** to Hypothesis Test and **Test** to χ² Two-Way Test with {{LEFT}} {{RIGHT}}; **Observed** is Mat A.

@shot ex-chi-setup | Setup: Do Hypothesis Test, Test χ² Two-Way Test, Observed Mat A, [Execute] | The test.

3. Press {{=}}. The Result shows the test statistic, the p-value, the degrees of freedom and, further down, the expected counts.

@row
@shot ex-chi-result | χ² Two-Way Test: χ² = 9.888157895, p = 7.12547458E−3, df = 2, E11 = 38, E12 = 36, E13 = 16 | The result.
@shot ex-chi-expected | Scrolled down: df = 2, E11 = 38, E12 = 36, E13 = 16, E21 = 38, E22 = 36, E23 = 16 | The expected counts.
@endrow

## Answer

$\chi^2 = 9.89$ with 2 degrees of freedom, and $p = 0.0071 < 0.05$, so reject $H_0$. There is evidence at the 5% level of an association between year group and preferred study place: first-years chose home more often than expected (45 against 36) and second-years the library (48 against 38).

## Check

- **Expected counts**: $E_{ij} = \frac{\text{row total}\times\text{column total}}{\text{grand total}}$. Both rows total 90 and the columns 76, 72 and 32, so $E_{11} = \frac{90\times76}{180} = 38$. All expected counts are at least 5, so the test is valid.
- **Degrees of freedom**: $(2-1)(3-1) = 2$.
- **Critical value**: the 5% critical value of $\chi^2_2$ is 5.991 (InvChiCD(0.05, 2) in the Calculator: the χ² inverse takes the upper-tail area); 9.89 > 5.991.
- **By hand**: $\sum\frac{(O-E)^2}{E} = \frac{100}{38}+\frac{81}{36}+\frac{1}{16}+\frac{100}{38}+\frac{81}{36}+\frac{1}{16} = 9.888$.

This is an observational survey: an association is not evidence that being a second-year *causes* a preference for the library.
