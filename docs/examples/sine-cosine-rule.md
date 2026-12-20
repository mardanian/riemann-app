---
title: "Example: the cosine rule and the sine rule"
description: "Worked example on Riemann. Find a missing side of a triangle with the cosine rule, and a missing angle with the sine rule, in degrees."
---

# The cosine rule and the sine rule

*GCSE / A level · Calculator · Forest finish*

## Problem

1. In triangle ABC, $a = 7$ cm, $b = 9$ cm and the angle $C = 40°$. Find the side $c$.
2. In triangle PQR, $p = 8$ cm, $q = 6$ cm and the angle $P = 50°$. Find the angle $Q$.

Set the angle unit to degrees first: the status line must show **DEG** (press ++k-angle++ until it does).

## Part 1: the cosine rule

Two sides and the angle between them: use $c^2 = a^2 + b^2 - 2ab\cos C$.

1. Open the Calculator: ++k-home++ ++k-1++.
2. Type ++k-sqrt++ ++k-7++ ++k-sq++ ++k-add++ ++k-9++ ++k-sq++ ++k-sub++ ++k-2++ ++k-mul++ ++k-7++ ++k-mul++ ++k-9++ ++k-cos++ ++k-4+k-0++ ++k-rp++ ++k-exe++.

## Part 2: the sine rule

A side and its opposite angle are known, with another side: use $\frac{\sin Q}{q} = \frac{\sin P}{p}$, so $\sin Q = \frac{6 \sin 50°}{8}$.

3. Type ++k-shift+k-sin++ ++k-6++ ++k-sin++ ++k-5+k-0++ ++k-rp++ ++k-div++ ++k-8++ ++k-rp++ ++k-exe++.

<figure class="shot" markdown>
![In degrees: √(7² + 9² − 2×7×9 cos 40) = 5.786052209 and sin⁻¹(6 sin(50)÷8) = 35.06695772](../assets/shots/ex-rules.webp){ width="720" height="581" loading=lazy }
<figcaption markdown="span">Both answers.</figcaption>
</figure>

1. $c$ = **5.79 cm**.
2. $Q$ = **35.1°**.

## The ambiguous case

$\sin Q = 0.5745$ also has the solution $180° - 35.1° = 144.9°$. Here that is impossible, since $144.9° + 50° > 180°$, so $Q = 35.1°$ is the only answer. When the angle you are given is opposite the *shorter* side, check both.

## Check

With $c = 5.786$, the sine rule gives $\sin A = \frac{7 \sin 40°}{5.786} = 0.7777$, so $A = 51.0°$ and $B = 180° - 40° - 51.0° = 89.0°$; then $\frac{9}{\sin 89.0°} = 9.00$ and $\frac{5.786}{\sin 40°} = 9.00$. ✓
