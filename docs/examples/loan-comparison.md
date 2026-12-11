---
title: "Example: comparing two loans"
description: "Worked example on Riemann. Compare a 3-year and a 5-year car loan with the Finance tool's compound interest calculation: monthly repayments, total cost and the amortisation schedule."
---

# Comparing two loans

*Business studies, economics, personal finance · Finance · Ivory finish*

## Problem

A graduate needs £9000 for a car. The dealer offers two loans, both repaid monthly:

- **A**: 3 years at 7.9% a year;
- **B**: 5 years at 8.9% a year.

For each, find the monthly repayment and the total interest paid. Which is cheaper overall, and which is easier to afford each month?

## Steps

1. Open Finance (++k-home++ ++k-sq++) and choose ++k-tools++ ++k-1++ (Compound interest).
2. For loan A, set n = 36, I% = 7.9, PV = 9000, FV = 0 and P/Y = C/Y = 12. Mark PMT as the unknown (++k-ok++ on PMT, then **Solve for this**) and press ++k-exe++.

<div class="shot-row" markdown>
<figure class="shot" markdown>
![Setup: n 36, I% 7.9, PV 9000, PMT ?, FV 0, P/Y 12](../assets/shots/ex-loan-a.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">Loan A.</figcaption>
</figure>
<figure class="shot" markdown>
![PMT = −281.61, Total paid 10137.96, Total interest 1137.96](../assets/shots/ex-loan-a-result.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">£281.61 a month.</figcaption>
</figure>
</div>

3. For loan B, change n to 60 and I% to 8.9, and press ++k-exe++ again.

<div class="shot-row" markdown>
<figure class="shot" markdown>
![Setup: n 60, I% 8.9, PV 9000, PMT ?, FV 0, P/Y 12](../assets/shots/ex-loan-b.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">Loan B.</figcaption>
</figure>
<figure class="shot" markdown>
![PMT = −186.39, Total paid 11183.40, Total interest 2183.40](../assets/shots/ex-loan-b-result.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">£186.39 a month.</figcaption>
</figure>
</div>

4. The Schedule tab shows where each payment goes. In the first month of loan B, £66.75 is interest and only £119.64 pays off the loan:

<figure class="shot" markdown>
![Schedule for loan B: payment 1 interest 66.75, principal 119.64, balance 8880.36; payments 2 to 7 follow](../assets/shots/ex-loan-b-schedule.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">Loan B's first payments.</figcaption>
</figure>

## Answer

| | Monthly payment | Total paid | Total interest |
|---|---|---|---|
| A (3 years, 7.9%) | £281.61 | £10,137.96 | £1,137.96 |
| B (5 years, 8.9%) | £186.39 | £11,183.40 | £2,183.40 |

Loan A costs **£1045.44 less** in total, but loan B's payments are **£95.22 a month lower**. A longer loan is easier each month and dearer overall, here almost twice the interest, partly because of the higher rate and partly because the money is borrowed for longer.

## Check

The repayment formula is $\text{PMT} = \frac{Pr}{1-(1+r)^{-n}}$ with $r$ the monthly rate. For loan A, $r = \frac{0.079}{12}$ and $n = 36$: $\frac{9000 \times 0.0065833}{1 - 1.0065833^{-36}} = 281.61$. The first month's interest on loan B is $9000\times\frac{0.089}{12} = 66.75$.
