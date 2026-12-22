---
title: "Example: a titration with its uncertainty"
description: "Worked example on Riemann. Work out titres, the mean of the concordant ones and an unknown concentration in the Spreadsheet, with the percentage uncertainty shown step by step."
---

# A titration

*A level chemistry · Spreadsheet · Graphite finish*

## Problem

25.00 ± 0.06 cm³ of sodium hydroxide solution is titrated with 0.1000 ± 0.0002 mol dm⁻³ hydrochloric acid. Each burette reading is good to ± 0.05 cm³.

| | Rough | 1 | 2 | 3 |
|---|---|---|---|---|
| Start (cm³) | 0.00 | 0.10 | 0.20 | 0.15 |
| End (cm³) | 24.10 | 23.75 | 23.80 | 23.80 |

Find the concentration of the sodium hydroxide, with its uncertainty.

## Method

NaOH + HCl → NaCl + H₂O, so the moles of acid and alkali are equal: $c_1V_1 = c_2V_2$, with 1 for the acid and 2 for the alkali. So

$$c_2 = \frac{c_1V_1}{V_2}$$

The rough titre is left out of the mean. The other three are within 0.10 cm³ of each other, so they are concordant.

## Steps

1. Open the Spreadsheet (++k-home++ ++k-5++). Type the start readings in column A and the end readings in column B.
2. Tap the letter A: heading start / cm^3, uncertainty 0.05. The same for B: end / cm^3 and 0.05.
3. Give C the heading titre / cm^3 and the formula =B-A. Each titre is ± 0.10, because it takes two readings.
4. Type these in column E, with names beside them in D if you like:

| Cell | Type | Shows |
|---|---|---|
| E1 | =mean(C2:C4) | 23.63 ± 0.10 |
| E2 | 0.1000+-0.0002 | 0.1000 ± 0.0002 |
| E3 | 25.00+-0.06 | 25.00 ± 0.06 |
| E4 | =E2*E1/E3 | 0.0945 ± 0.0008 |

<figure class="shot tablet" markdown>
![The titration sheet: start, end and titre columns with their uncertainties; E1 to E4 hold the mean titre 23.63 ± 0.10, 0.1000 ± 0.0002, 25.00 ± 0.06 and the answer 0.0945 ± 0.0008](../assets/shots/ex-titration.webp){ width="1400" height="875" loading=lazy }
<figcaption markdown="span">The titres, and the concentration in E4.</figcaption>
</figure>

5. With the cursor on E4, choose ++k-tools++ › Working.

<figure class="shot tablet" markdown>
![Working for E4: 0.1 × 23.6333 ÷ 25 ≈ 0.0945333; percentage uncertainties 0.2%, 0.423% and 0.24% add to 0.863%, which is 0.000816; E4 = 0.0945 ± 0.0008](../assets/shots/ex-titration-working.webp){ width="1400" height="875" loading=lazy }
<figcaption markdown="span">The percentage uncertainties, added step by step.</figcaption>
</figure>

## Answer

The sodium hydroxide is **0.0945 ± 0.0008 mol dm⁻³**.

## Check

- By hand, $\frac{0.1000 \times 23.63}{25.00} = 0.0945$.
- The titre gives about half of the total uncertainty (0.42% of 0.86%). A larger titre would do most to improve the result: the ± 0.10 cm³ stays the same, so its percentage falls.
