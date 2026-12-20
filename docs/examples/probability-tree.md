---
title: "Example: a probability tree and conditional probability"
description: "Worked example on Riemann. Use a tree diagram to find the probability of being late, and then the conditional probability that it rained given that you were late (Bayes' theorem), with exact fractions."
---

# A probability tree and conditional probability

*GCSE / A level · Calculator · Modern Dark finish*

## Problem

The probability that it rains on a given day is 0.3. If it rains, the probability that Sam is late for school is 0.6; if it does not rain, it is 0.2.

1. Find the probability that Sam is late.
2. Given that Sam is late, find the probability that it rained.

## The tree

- Rain (0.3), then late (0.6): $0.3 \times 0.6 = 0.18$
- Rain (0.3), then on time (0.4): $0.12$
- No rain (0.7), then late (0.2): $0.7 \times 0.2 = 0.14$
- No rain (0.7), then on time (0.8): $0.56$

## Part 1: P(late)

Add the branches that end in "late":

1. Open the Calculator: ++k-home++ ++k-1++.
2. Type ++k-0++ ++k-dot++ ++k-3++ ++k-mul++ ++k-0++ ++k-dot++ ++k-6++ ++k-add++ ++k-0++ ++k-dot++ ++k-7++ ++k-mul++ ++k-0++ ++k-dot++ ++k-2++ ++k-exe++.

## Part 2: P(rain | late)

$$P(\text{rain} | \text{late}) = \frac{P(\text{rain and late})}{P(\text{late})}$$

3. Type ++k-frac++ ++k-0++ ++k-dot++ ++k-3++ ++k-mul++ ++k-0++ ++k-dot++ ++k-6++ ++k-down++ ++k-alpha+k-exe++ ++k-right++ ++k-exe++. (++k-alpha+k-exe++ is Ans, the 0.32 just found.)

<figure class="shot" markdown>
![0.3×0.6 + 0.7×0.2 = 8/25, and (0.3×0.6)/Ans = 9/16](../assets/shots/ex3-tree.webp){ width="720" height="581" loading=lazy }
<figcaption markdown="span">Both answers, as exact fractions.</figcaption>
</figure>

1. $P(\text{late}) = \frac{8}{25} = 0.32$
2. $P(\text{rain} | \text{late}) = \frac{9}{16} = 0.5625$

Press ++k-sd++ to switch a fraction to its decimal.

## Check

$0.18 + 0.12 + 0.14 + 0.56 = 1$, so the tree is complete. ✓ $\frac{0.18}{0.32} = 0.5625$. ✓ Knowing Sam was late raises the probability of rain from 0.3 to 0.5625: this reversal of the condition is Bayes' theorem.
