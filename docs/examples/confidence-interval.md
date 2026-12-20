---
title: "Example: a confidence interval for a mean"
description: "Worked example on Riemann. Find a 95% confidence interval for a mean from a sample of 25 with mean 52.3 and standard deviation 6.1, using a 1-sample t interval in the Statistics tool."
---

# A confidence interval for a mean

*A level / university · Statistics · Modern Dark finish*

## Problem

A sample of 25 students had a mean reaction time of 52.3 ms, with sample standard deviation 6.1 ms. Find a 95% confidence interval for the mean reaction time of all students.

## Which interval?

The population standard deviation is unknown (we only have the sample's, $s_x$), so use a **t interval** with $n - 1 = 24$ degrees of freedom.

## Calculate

1. Open Statistics: ++k-home++ ++k-3++, and go to **Setup** with ++k-tabr++.
2. Set the lines with ++k-up++ ++k-down++ to select and ++k-left++ ++k-right++ to change:
   - **Do**: Confidence Interval
   - **Interval**: 1-Sample t Interval
   - **Data**: Variable (we have summary values, not a list)
3. Then type each value and press ++k-ok++, moving down with ++k-down++: **C-Level** ++k-0++ ++k-dot++ ++k-9+k-5++, **x̄** ++k-5+k-2++ ++k-dot++ ++k-3++, **sx** ++k-6++ ++k-dot++ ++k-1++, **n** ++k-2+k-5++.
4. Press ++k-exe++.

<figure class="shot" markdown>
![1-Sample t Interval: Lower = 49.78204375, Upper = 54.81795625, df = 24, x̄ = 52.3, sx = 6.1, n = 25](../assets/shots/ex2-ci.webp){ width="720" height="443" loading=lazy }
<figcaption markdown="span">The interval.</figcaption>
</figure>

The 95% confidence interval is **(49.8, 54.8) ms**.

## Check

$$\bar x \pm t_{24}\frac{s_x}{\sqrt n} = 52.3 \pm 2.0639 \times \frac{6.1}{\sqrt{25}} = 52.3 \pm 2.518$$

which is $(49.78, 54.82)$ ✓. The critical value is InvTCD(0.025, 24) = 2.0639 in the Calculator.

A 95% interval means that intervals made this way capture the true mean in 95% of samples. With the data in a list instead, set **Data** to List and choose the list.
