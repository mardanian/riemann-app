---
title: "Example: right-angled trigonometry (SOH CAH TOA)"
description: "Worked example on Riemann. Find a missing side with sin, a missing angle with tan⁻¹, and the hypotenuse with Pythagoras' theorem, in degrees, with an exact surd answer."
---

# Right-angled trigonometry

*GCSE · Calculator · Ivory finish*

## Problem

1. A ladder 12 m long leans against a wall at 35° to the ground. How high up the wall does it reach?
2. A ramp rises 5 m over a horizontal distance of 8 m. Find the angle of the ramp and its length.

## Degrees first

Check that the status line shows **DEG**. If it shows RAD or GRA, press the angle key ++k-angle++ until it does.

## Part 1: a side

The height is opposite the 35° angle and the ladder is the hypotenuse, so $\sin 35° = \frac{h}{12}$ and $h = 12 \sin 35°$.

1. Open the Calculator: ++k-home++ ++k-1++.
2. Type ++k-1+k-2++ ++k-sin++ ++k-3+k-5++ ++k-rp++ ++k-exe++.

## Part 2: an angle and the hypotenuse

The 5 m rise is opposite the angle and the 8 m run is adjacent, so $\tan\theta = \frac58$:

3. Type ++k-shift+k-tan++ ++k-5++ ++k-div++ ++k-8++ ++k-rp++ ++k-exe++ for $\theta = \tan^{-1}\frac58$.
4. By Pythagoras the length is $\sqrt{5^2 + 8^2}$: type ++k-sqrt++ ++k-5++ ++k-sq++ ++k-add++ ++k-8++ ++k-sq++ ++k-exe++.

<figure class="shot" markdown>
![In degrees: 12 sin(35) = 6.882917236, tan⁻¹(5÷8) = 32.00538321, √(5² + 8²) = √89](../assets/shots/ex-trig.webp){ width="720" height="581" loading=lazy }
<figcaption markdown="span">All three answers.</figcaption>
</figure>

1. The ladder reaches **6.88 m** up the wall.
2. The ramp is at **32.0°** and is $\sqrt{89}$ = **9.43 m** long. Press ++k-sd++ to switch the surd to its decimal.

## Check

$\cos 35° = \frac{\text{adjacent}}{12}$ gives the foot of the ladder 9.83 m from the wall, and $6.88^2 + 9.83^2 = 144 = 12^2$. ✓ For the ramp, $9.43 \sin 32.0° = 5.0$. ✓
