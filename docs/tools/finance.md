---
title: "Finance — loans, savings, interest rates, cash flow, depreciation and bonds"
description: "Riemann's Finance tool: compound interest (time value of money) with any one unknown, amortisation schedules, simple interest, APR and effective rates, cost, sell and margin, NPV and IRR from cash flows, depreciation and bond prices, with worked examples."
---

# Finance

Finance solves the money problems met in business studies, economics and accounting, and in real life: loan repayments, savings goals, effective interest rates, investment appraisal, depreciation and bond prices. Open it from page 2 of Home: ++k-home++ ++k-sq++ (badge E). Screenshots on this page use the **Forest** finish.

There are three tabs: **Setup** (the inputs), **Result** and **Schedule**; switch with ++k-tabl++ ++k-tabr++. ++k-tools++ chooses the kind of calculation:

<figure class="shot" markdown>
![The Finance menu: Compound interest (TVM), Simple interest, Amortization, Interest conversion, Cost / Sell / Margin, Cash flow, Depreciation, Bond calculation](../assets/shots/fin-menu.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span"><span class="keys"><kbd class="key-k-tools">TOOLS</kbd></span>.</figcaption>
</figure>

## Entering values

On Setup, select a line with ++k-up++ ++k-down++ and type its value, then ++k-exe++; the next line is then selected. ++k-ok++ on a line opens a small menu: **Edit value** opens a box with the current value selected (type to replace it, or ++k-left++ ++k-right++ to edit it), and **Solve for this** marks the line with **?** as the unknown. Press ++k-exe++ on a line that is not being edited to calculate.

<div class="shot-row" markdown>
<figure class="shot" markdown>
![The Row menu: Edit value, Solve for this](../assets/shots/fin-row.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span"><span class="keys"><kbd class="key-k-ok">OK</kbd></span> on a line.</figcaption>
</figure>
<figure class="shot" markdown>
![A box titled Enter n holding 300, selected](../assets/shots/fin-prompt.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">**Edit value**: the old value is selected.</figcaption>
</figure>
</div>

**Signs.** Money you receive is positive and money you pay out is negative, so a loan's PV (the money you borrow) is positive and its PMT (your repayments) is negative.

## Compound interest (TVM)

The time-value-of-money calculation links seven values; give six and it finds the seventh:

| Value | Meaning |
|---|---|
| n | number of payments |
| I% | annual interest rate, in % |
| PV | present value: the amount now |
| PMT | each payment |
| FV | future value: the amount at the end |
| P/Y | payments per year |
| C/Y | compounding periods per year (below P/Y; scroll down) |

### Example: a mortgage

A first-time buyer borrows £180,000 over 25 years at 4.8% a year, repaid monthly. What is the monthly payment, and how much interest is paid in total?

Set n = 300 (25 × 12), I% = 4.8, PV = 180000, FV = 0, P/Y = C/Y = 12, and mark PMT as the unknown. Press ++k-exe++.

<div class="shot-row" markdown>
<figure class="shot" markdown>
![Setup: Compound interest (loan), n 300, I% 4.8, PV 180000, PMT ?, FV 0, P/Y 12](../assets/shots/fin-loan.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">The loan.</figcaption>
</figure>
<figure class="shot" markdown>
![Result: PMT = −1031.39, Total paid 309417.00, Total interest 129417.00](../assets/shots/fin-loan-result.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">£1031.39 a month.</figcaption>
</figure>
</div>

The total paid is 300 × £1031.39 = £309,417, so the interest is £129,417: more than two-thirds of the amount borrowed.

### The amortisation schedule

The **Schedule** tab (or ++k-tools++ ++k-3++, Amortization) shows each payment split into interest and principal, and the balance left after it:

<figure class="shot" markdown>
![Schedule: payment 1 interest 720.00, principal 311.39, balance 179688.61; payment 2 interest 718.75, principal 312.64; down to payment 7](../assets/shots/fin-schedule.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">In the first month, £720 of the £1031.39 is interest: $180000 \times \frac{0.048}{12} = 720$.</figcaption>
</figure>

Move down the table to see the balance fall; near the end, almost all of each payment is principal.

### Example: a savings goal

A student saves £150 a month in an account paying 3.5% a year (compounded monthly). How many months to reach £5000?

Set I% = 3.5, PV = 0, PMT = −150 (paid in), FV = 5000, and choose **Solve for this** on n. Press ++k-exe++.

<figure class="shot" markdown>
![Setup: n ?, I% 3.5, PV 0, PMT −150, FV 5000, P/Y 12](../assets/shots/fin-savings.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">The savings plan.</figcaption>
</figure>

<figure class="shot" markdown>
![Result: n = 31.85724839, Total paid 4778.59, Total interest 221.41](../assets/shots/fin-savings-result.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">Just under 32 months.</figcaption>
</figure>

So 32 monthly payments are needed (31 are not quite enough). Check: $n = \frac{\ln\left(1 + \frac{5000\times0.035/12}{150}\right)}{\ln\left(1 + 0.035/12\right)} = 31.86$.

## Simple interest

Days, I%, PV and Year days (365 or 360) give the simple interest SI and the final amount. £1000 at 5% for 90 days earns $1000 \times 0.05 \times \frac{90}{365} = £12.33$:

<div class="shot-row" markdown>
<figure class="shot" markdown>
![Simple interest: Days 90, I% 5, PV 1000, Year days 365](../assets/shots/fin-simple.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">Simple interest.</figcaption>
</figure>
<figure class="shot" markdown>
![SI = −12.33, FV = −1012.33](../assets/shots/fin-simple-result.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">The interest and final amount; the minus signs follow the sign convention.</figcaption>
</figure>
</div>

## Interest conversion

Converts a nominal annual rate (APR, compounded n times a year) to the effective annual rate (EFF), or back. A credit card charging 22.9% APR, compounded monthly:

<div class="shot-row" markdown>
<figure class="shot" markdown>
![Interest conversion: Convert APR → EFF, n per year 12, APR % 22.9](../assets/shots/fin-conv.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">APR to EFF.</figcaption>
</figure>
<figure class="shot" markdown>
![EFF = 25.46320785%](../assets/shots/fin-conv-result.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">The effective rate is 25.46%.</figcaption>
</figure>
</div>

$\text{EFF} = \left(1 + \frac{0.229}{12}\right)^{12} - 1 = 25.46\%$. **Convert** on the first line switches the direction.

## Cost, sell and margin

Give two of Cost, Sell and Margin % and mark the third with ?. An item that costs £60 and sells for £100 has a margin of 40% (of the selling price):

<div class="shot-row" markdown>
<figure class="shot" markdown>
![Cost / Sell / Margin: Cost 60, Sell 100, Margin % ?](../assets/shots/fin-csm.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">Cost and selling price.</figcaption>
</figure>
<figure class="shot" markdown>
![Margin = 40%, Cost = 60.00, Sell = 100.00](../assets/shots/fin-csm-result.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">The margin.</figcaption>
</figure>
</div>

## Cash flow: NPV and IRR

Put the cash flows in a list, starting with the initial investment as a negative number, then give the discount rate I% and the list number. A student enterprise invests £5000 and expects returns of £1500, £2000, £2500 and £1000 over four years. Is it worth it at a 6% discount rate?

1. In the [Calculator](calculator.md#lists), store the list: {−5000, 1500, 2000, 2500, 1000} → List 1.
2. In Finance choose ++k-tools++ ++k-6++ (Cash flow), set I% = 6 and Csh = 1, and press ++k-exe++.

<div class="shot-row" markdown>
<figure class="shot" markdown>
![Cash flow: I% 6, Csh (List no.) 1](../assets/shots/fin-cf.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">The inputs.</figcaption>
</figure>
<figure class="shot" markdown>
![NPV = 1086.23, IRR = 15.32213788, PBP = 2.859872, NFV = 1371.34](../assets/shots/fin-cf-result.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">The appraisal.</figcaption>
</figure>
</div>

- **NPV** (net present value) = £1086.23 > 0, so the project beats 6%.
- **IRR** (internal rate of return) = 15.32%: the rate at which the NPV would be 0.
- **PBP** (payback period, discounted) = 2.86 years.
- **NFV** (net future value) = NPV × 1.06⁴ = £1371.34.

## Depreciation

Four methods: **Straight-line (SL)**, **Fixed-percent (FP)**, **Sum-of-the-years'-digits (SYD)** and **Declining-balance (DB)**. Set n (years of useful life), PV (cost), FV (residual value), j (the year to show), Y−1 (months in the first year) and, for FP and DB, I%. Choose the method on the **Type** line.

A laptop bought for £1200 for a business is expected to be worth £200 after 4 years. Straight-line depreciation:

<div class="shot-row" markdown>
<figure class="shot" markdown>
![Depreciation type: Straight-line (SL), Fixed-percent (FP), Sum-of-the-years'-digits (SYD), Declining-balance (DB)](../assets/shots/fin-dep-type.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span"><span class="keys"><kbd class="key-k-ok">OK</kbd></span> on Type.</figcaption>
</figure>
<figure class="shot" markdown>
![Depreciation: Type SL, n 4, PV 1200, FV 200, j 1, Y−1 12](../assets/shots/fin-dep.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">The laptop.</figcaption>
</figure>
</div>

<figure class="shot" markdown>
![Schedule: years 1 to 4, SL 250.00 each year, RDV 750.00, 500.00, 250.00, 0.00](../assets/shots/fin-dep-schedule.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">£250 a year; RDV is the depreciable value still remaining.</figcaption>
</figure>

$\frac{1200 - 200}{4} = £250$ a year, so the book value goes 1200, 950, 700, 450, 200.

## Bonds

Bond calculation finds a bond's price from its yield, or its yield from its price. Set **Interest paid** (annually or semi-annually), **Year days**, the settlement date **d1** and redemption date **d2** (month, day, year), the redemption value **RDV** (per 100), the coupon rate **CPN %**, and either **YLD %** or **PRC**, marking the other with ?.

A bond with a 6% annual coupon is redeemed at 100 in exactly 4 years. What is its price for a 4% yield?

<div class="shot-row" markdown>
<figure class="shot" markdown>
![Bond: d2 1/1/2029, RDV 100, CPN % 6, YLD % 4, PRC ? (d1 is 1/1/2025, interest paid annually)](../assets/shots/fin-bond.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">The bond.</figcaption>
</figure>
<figure class="shot" markdown>
![PRC = −107.26, INT = 0.00, CST = −107.26, PRD = 1461, N = 4](../assets/shots/fin-bond-result.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">The price is 107.26 per 100.</figcaption>
</figure>
</div>

$\text{PRC} = \sum_{k=1}^{4}\frac{6}{1.04^k} + \frac{100}{1.04^4} = 107.26$: above 100, because the coupon is higher than the yield. INT is the accrued interest (none here, as d1 is a coupon date), CST the total cost, PRD the days between the dates and N the number of coupons.
