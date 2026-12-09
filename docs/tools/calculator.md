---
title: "Calculator — exact fractions, surds and π"
description: "How to use the Riemann Calculator: type fractions, roots and powers in textbook form, switch between exact and decimal answers, store variables, use Ans, integrals, derivatives and the Format menu."
---

# Calculator

The Calculator is where you type sums, from $\frac34+\frac56$ to integrals. Open it with ++k-home++ ++k-1++. Screenshots on this page use the **Graphite** finish (the default).

## Typing a calculation

Type the calculation and press ++k-exe++. The input appears on the left and the answer on the right; earlier lines scroll up.

- **Fractions**: ++k-frac++ makes a fraction. Type the top, press ++k-down++, type the bottom, then ++k-right++ to leave the fraction. If you have already typed a number, ++k-frac++ uses it as the top.
- **Mixed numbers**: ++k-shift+k-frac++.
- **Powers and roots**: ++k-sq++ squares, ++k-pow++ gives a power box, ++k-sqrt++ a square root, ++k-shift+k-sqrt++ an n-th root. Press ++k-right++ to leave the box.
- **Trig**: ++k-sin++ ++k-cos++ ++k-tan++, and ++k-shift+k-sin++ for sin⁻¹ and so on. The angle unit is on the status line; change it with the angle key ++k-angle++.
- **Logs**: ++k-shift+k-sq++ log, ++k-shift+k-exp++ ln, ++k-shift+k-pow++ log to any base; ++k-exp++ is eˣ.
- **π, i and more**: ++k-shift+k-7++ π, ++k-shift+k-9++ i, ++k-shift+k-3++ x!, ++k-shift+k-mul++ nPr, ++k-shift+k-div++ nCr, ++k-shift+k-rp++ |x|.
- **Negative numbers**: ++k-sub++ works as a minus sign at the start of a line; ++k-shift+k-sub++ types the (−) sign.
- **Editing**: move with ++k-left++ ++k-right++, delete with ++k-del++, clear the line with ++k-ac++. ++k-shift+k-del++ (INS): in Math input, the next template you choose (such as a root or a fraction) wraps around the value just before the cursor; in Line input it switches between inserting and overwriting.

## Exact and decimal answers

In Math input (the default) answers stay exact where possible.

<div class="shot-row" markdown>
<figure class="shot" markdown>
![Calculator showing 3/4 + 5/6 typed as stacked fractions, with the answer 19/12](../assets/shots/calc-fraction.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">++k-frac++ ++k-3++ ++k-down++ ++k-4++ ++k-right++ ++k-add++ ++k-frac++ ++k-5++ ++k-down++ ++k-6++ ++k-right++ ++k-exe++</figcaption>
</figure>
<figure class="shot" markdown>
![The same calculation after pressing S⇔D: the answer is now 1.583333333](../assets/shots/calc-fraction-decimal.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">then ++k-sd++</figcaption>
</figure>
</div>

++k-sd++ switches the last answer between exact and decimal. ++k-shift+k-exe++ (≈) calculates straight to a decimal.

<figure class="anim" markdown>
<video autoplay loop muted playsinline preload="metadata" width="720" height="474" poster="../../assets/video/calc-sd-poster.webp" aria-label="Animation: typing 3/4 + 5/6, pressing = to get 19/12, then S⇔D switches it to 1.583333333 and back; then the square root of 50 gives 5√2, and S⇔D shows 7.071067812"><source src="../assets/video/calc-sd.mp4" type="video/mp4"></video>
<img class="rm-poster" src="../assets/video/calc-sd-poster.webp" alt="Animation: typing 3/4 + 5/6, pressing = to get 19/12, then S⇔D switches it to 1.583333333 and back; then the square root of 50 gives 5√2, and S⇔D shows 7.071067812" width="720" height="474" loading="lazy">
<figcaption markdown="span">S⇔D switches between exact and decimal answers.</figcaption>
</figure>

Surds and π stay exact too: $\sqrt{50}$ gives $5\sqrt2$ and $2\sin^{-1}(1)$ gives $\pi$ (in radians).

<figure class="shot" markdown>
![Calculator history: 3/4 + 5/6 = 19/12, root 50 = 5 root 2, and 2 sin⁻¹(1) = π](../assets/shots/calc-exact.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">Fractions, surds and π.</figcaption>
</figure>

### The Format menu

++k-shift+k-sd++ (convert) opens **Format**: Standard ↔ Decimal, Mixed ↔ Improper, Sexagesimal (degrees, minutes, seconds), ENG Notation and Reverse ENG Notation. It changes how the last answer is shown.

<div class="shot-row" markdown>
<figure class="shot" markdown>
![The Format menu: Standard ↔ Decimal, Mixed ↔ Improper, Sexagesimal, ENG Notation, Reverse ENG Notation](../assets/shots/calc-format-menu.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">++k-shift+k-sd++: the Format menu.</figcaption>
</figure>
<figure class="shot" markdown>
![17/5 shown as the mixed number 3 and 2/5 after Mixed ↔ Improper](../assets/shots/calc-mixed.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">17/5 as a mixed number.</figcaption>
</figure>
</div>

To always get mixed numbers, set Settings › Fraction Result to **ab/c**. To turn off exact surds and π, set **√π Result** to Off.

## Line input

In Settings › Input/Output › **Line**, everything is typed on one line. ++k-frac++ types the ⌟ sign, so $\frac34$ is `3⌟4`. Fraction answers are shown with ⌟, and roots and π give decimals.

<div class="shot-row" markdown>
<figure class="shot" markdown>
![The Input/Output menu: Math (textbook) and Line](../assets/shots/calc-input-menu.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">Settings › Input/Output.</figcaption>
</figure>
<figure class="shot" markdown>
![Line input: 3⌟4+5⌟6 gives 19⌟12, and √(50) gives 7.071067812](../assets/shots/calc-line-mode.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">Line input.</figcaption>
</figure>
</div>

## Variables and Ans

- **Store** a value: type it, then ++k-shift+k-x++ (→) and a letter with ++k-alpha++, then ++k-exe++. For example ++k-7++ ++k-shift+k-x++ ++k-alpha+k-x++ ++k-exe++ stores 7 in A.
- **Use** a variable: ++k-alpha++ and its letter, for example ++k-alpha+k-x++ for A. ++k-var++ › Alpha lists them all with their values.
- **Ans** is the last answer: ++k-alpha+k-exe++. If you start a line with an operator such as ++k-mul++, Ans is put in front for you.

<figure class="shot" markdown>
![7 stored in A, then A² − 1 = 48, √A = √7 exactly, and √A with ≈ giving 2.645751311](../assets/shots/calc-store.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">Storing 7 in A and using it.</figcaption>
</figure>

The [Data](../tools/index.md) tool on page 2 of Home lists every stored variable, list, matrix and function, and lets you edit or delete them.

## Calculus and other functions

++k-catalog++ › **Function Analysis** has the 1st and 2nd derivative, integration (∫), summation (Σ), product (Π), SolveN, Solve, FMin and FMax. They type a template with boxes; move between the boxes with the arrow keys.

<figure class="shot" markdown>
![Catalog › Function Analysis: 1st Derivative, 2nd Derivative, Integration, Summation, Product, Solve Equation, Solve, Minimum, Maximum](../assets/shots/calc-function-analysis.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">CATALOG ++k-1++: Function Analysis.</figcaption>
</figure>

**Example: an integral.** ++k-catalog++ ++k-1++ ++k-3++ gives the ∫ template with the cursor in the integrand. Type ++k-6++ ++k-add++ ++k-x++ ++k-sub++ ++k-x++ ++k-sq++, press ++k-right++ to move to the lower limit and type ++k-sub++ ++k-2++, then ++k-right++ to the upper limit and type ++k-3++. Press ++k-exe++.

<div class="shot-row" markdown>
<figure class="shot" markdown>
![The integral from −2 to 3 of 6 + x − x² dx, with the answer 20.83333333](../assets/shots/calc-integral.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">The integral gives 20.83333333…</figcaption>
</figure>
<figure class="shot" markdown>
![The same integral after S⇔D: 125/6](../assets/shots/calc-integral-exact.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">… and ++k-sd++ shows it as $\frac{125}{6}$.</figcaption>
</figure>
</div>

Other catalog categories cover probability (factorial, nPr, nCr, random numbers), distribution functions (NormCD, InvNormCD, BinomialCD and more), numeric functions (Int, Frac, GCD, LCM, MOD, Rnd, Pol, Rec), hyperbolic functions, complex numbers, matrices and vectors, lists, statistics results and unit conversions.

## Tools menu

++k-tools++ in the Calculator has:

1. **Prime Factorization**: factorises the last answer. For example ++k-3+k-6+k-0++ ++k-exe++ then ++k-tools++ ++k-1++ shows $2^3\times3^2\times5$.
2. **Delete Line**: removes the history line you have selected with ++k-up++.
3. **Delete All**: clears the history.
4. **m×n (matrix/vector)**: types an empty matrix or vector of the size you choose.

<figure class="shot" markdown>
![Prime Factorization of 360: 2³ × 3² × 5](../assets/shots/calc-prime.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">++k-tools++ ++k-1++ after 360.</figcaption>
</figure>

## History, undo and clearing

++k-shift+k-up++ opens the History list; choose an entry to recall its input, insert its result or delete it. ++k-undo++ takes back your last change and ++k-shift+k-undo++ redoes it. ++k-ac++ clears only the line you are typing; ++k-shift+k-ac++ (CLR ALL) clears the history, or everything.

<div class="shot-row" markdown>
<figure class="shot" markdown>
![The History entry menu: Recall input, Insert result, Delete entry, Cancel](../assets/shots/calc-history-entry.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">Choosing a History entry.</figcaption>
</figure>
<figure class="shot" markdown>
![The CLR ALL dialog: Clear what? History, Everything, Cancel](../assets/shots/calc-clear-all.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">++k-shift+k-ac++: CLR ALL.</figcaption>
</figure>
</div>
