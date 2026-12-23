---
title: "Scientific calculator with exact fractions, surds and π"
description: "How to use the Riemann Calculator: fractions, surds and π in textbook form, exact and decimal answers, variables, calculus, complex numbers, matrices, vectors, lists, distribution functions, unit conversions, copy and paste and error messages."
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
- **Editing**: move with ++k-left++ ++k-right++, delete with ++k-del++, and clear the line with ++k-ac++. ++k-shift+k-ac++ (CLR ALL) clears the whole screen, the line and the history; ++k-undo++ brings it back. ++k-shift+k-del++ (INS): in Math input, the next template you choose (such as a root or a fraction) wraps around the value just before the cursor; in Line input it switches between inserting and overwriting.

**With a computer keyboard** (a Mac, or a tablet with a keyboard), type functions by name in lower case: `sqrt` turns into √, `pi` into π, and `sin`, `ln`, `abs` and the rest become the function when you type what follows, with or without its bracket. `2e5` is 2×10⁵, `e` is Euler's number, and `/`, `*` and `^` are ÷, × and a power. Capitals are the variables A to Z; so are small letters that make no name. A closing bracket steps out of a power by itself, so sin(x^2) can be typed straight through. ⇧Enter gives the decimal answer and ⇧↑ opens the History. Hold ⇧ while you click a key on the screen for its ++k-shift++ meaning, or Alt (Option on a Mac) for its ++k-alpha++ letter. All the shortcuts are on [Computer keyboard](../getting-started/keyboard.md).

## Exact and decimal answers

In Math input (the default) answers stay exact where possible.

<div class="shot-row" markdown>
<figure class="shot" markdown>
![Calculator showing 3/4 + 5/6 typed as stacked fractions, with the answer 19/12](../assets/shots/calc-fraction.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span"><span class="keys"><kbd class="key-k-frac">a/b</kbd></span> <span class="keys"><kbd class="key-k-3">3</kbd></span> <span class="keys"><kbd class="key-k-down">▼</kbd></span> <span class="keys"><kbd class="key-k-4">4</kbd></span> <span class="keys"><kbd class="key-k-right">▶</kbd></span> <span class="keys"><kbd class="key-k-add">+</kbd></span> <span class="keys"><kbd class="key-k-frac">a/b</kbd></span> <span class="keys"><kbd class="key-k-5">5</kbd></span> <span class="keys"><kbd class="key-k-down">▼</kbd></span> <span class="keys"><kbd class="key-k-6">6</kbd></span> <span class="keys"><kbd class="key-k-right">▶</kbd></span> <span class="keys"><kbd class="key-k-exe">=</kbd></span></figcaption>
</figure>
<figure class="shot" markdown>
![The same calculation after pressing S⇔D: the answer is now 1.583333333](../assets/shots/calc-fraction-decimal.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">then <span class="keys"><kbd class="key-k-sd">S⇔D</kbd></span></figcaption>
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
<figcaption markdown="span"><span class="keys"><kbd class="key-k-shift">SHIFT</kbd><kbd class="key-k-sd">S⇔D</kbd></span>: the Format menu.</figcaption>
</figure>
<figure class="shot" markdown>
![17/5 shown as the mixed number 3 and 2/5 after Mixed ↔ Improper](../assets/shots/calc-mixed.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">17/5 as a mixed number.</figcaption>
</figure>
</div>

To always get mixed numbers, set Settings › Fraction Result to **ab/c**. To turn off exact surds and π, set **√π Result** to Off.

Long answers are written with a comma every three digits (1234567 × 8 is 9,876,536). Turn this off with Settings › **Digit Grouping**. The commas are for reading only: they are left out when you copy a result or insert it into the line.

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

- **Store** a value: type it, then ++k-shift+k-x++ (→) and a letter with ++k-alpha++, then ++k-exe++. For example ++k-7++ ++k-shift+k-x++ ++k-alpha+k-x++ ++k-exe++ stores 7 in A. On a computer keyboard, type the arrow as `->`: `7->a`.
- **Use** a variable: ++k-alpha++ and its letter, for example ++k-alpha+k-x++ for A. ++k-var++ › Alpha lists them all with their values (— for a letter with nothing in it). A letter you haven't stored anything in is an error ("A has no value"), not 0, so a slip such as typing SIN without its bracket can't quietly give a wrong answer. (In Graphs, a letter has a slider instead, which starts at 0.)
- **Ans** is the last answer: ++k-alpha+k-exe++. If you start a line with an operator such as ++k-mul++ straight after an answer, Ans is put in front for you; once you have cleared the line with ++k-del++, an operator is just itself, so ++k-sub++ 6 ++k-sub++ 8 gives −14.

<figure class="shot" markdown>
![7 stored in A, then A² − 1 = 48, √A = √7 exactly, and √A with ≈ giving 2.645751311](../assets/shots/calc-store.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">Storing 7 in A and using it.</figcaption>
</figure>

The [Data](data.md) tool on page 2 of Home lists every stored variable, list, matrix and function, and lets you edit or delete them.

## Calculus and other functions

++k-catalog++ › **Function Analysis** has the 1st and 2nd derivative, integration (∫), summation (Σ), product (Π), SolveN, Solve, FMin and FMax. They type a template with boxes; move between the boxes with the arrow keys.

<figure class="shot" markdown>
![Catalog › Function Analysis: 1st Derivative, 2nd Derivative, Integration, Summation, Product, Solve Equation, Solve, Minimum, Maximum](../assets/shots/calc-function-analysis.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">CATALOG <span class="keys"><kbd class="key-k-1">1</kbd></span>: Function Analysis.</figcaption>
</figure>

**Example: an integral.** ++k-catalog++ ++k-1++ ++k-3++ gives the ∫ template with the cursor in the integrand. Type ++k-6++ ++k-add++ ++k-x++ ++k-sub++ ++k-x++ ++k-sq++, press ++k-right++ to move to the lower limit and type ++k-sub++ ++k-2++, then ++k-right++ to the upper limit and type ++k-3++. Press ++k-exe++.

<div class="shot-row" markdown>
<figure class="shot" markdown>
![The integral from −2 to 3 of 6 + x − x² dx, with the answer 20.83333333](../assets/shots/calc-integral.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">The integral gives 20.83333333…</figcaption>
</figure>
<figure class="shot" markdown>
![The same integral after S⇔D: 125/6](../assets/shots/calc-integral-exact.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">… and <span class="keys"><kbd class="key-k-sd">S⇔D</kbd></span> shows it as $\frac{125}{6}$.</figcaption>
</figure>
</div>

The same template works for Σ: ++k-catalog++ ++k-1++ ++k-4++, type the term (++k-frac++ ++k-1++ ++k-down++ ++k-x++ ++k-sq++ ++k-right++), then ++k-right++ to the lower limit (++k-1++) and ++k-right++ to the upper limit (++k-2+k-0++). The 1st derivative is ++k-catalog++ ++k-1++ ++k-1++: type the function, then ++k-right++ to the x= box.

<figure class="shot" markdown>
![d/dx of x³ at x = 2 is 12; the sum of 1/x² from x = 1 to 20 is 1.596163244; InvNormCD(0.975) = 1.959963985; NormCD(−1.96, 1.96) = 0.9500042097](../assets/shots/calc-sum-dist.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">A derivative, a sum, and two distribution functions.</figcaption>
</figure>

## The Catalog, category by category

++k-catalog++ has twelve categories. The first nine have number keys; for the rest (and for any item after the ninth in a list) move to it with ++k-down++ and press ++k-ok++.

| Category | What is in it |
|---|---|
| 1 Function Analysis | d/dx, d²/dx², ∫, Σ, Π, SolveN, Solve, FMin, FMax |
| 2 Probability | x!, nPr, nCr, Ran#, RanInt#, RanNorm#, RanBin#, RanList#, RanSamp# |
| 3 Distribution | PD (probability), CD (cumulative) and inverse CD for the normal, Student-t, χ², F, binomial, Poisson, geometric and hypergeometric distributions |
| 4 Numeric Calculation | \|x\|, Int, Intg, Frac, GCD, LCM, x⁻¹, MOD, Rnd, RndFix, Pol, Rec |
| 5 Exponent & Logarithm | √, log, ln, logₐb, e, π |
| 6 Hyperbolic | sinh, cosh, tanh and their inverses |
| 7 Complex Number | i, ∠, Arg, Conjg, ReP, ImP, ▶r∠θ, ▶a+bi |
| 8 Matrix & Vector | Det, Trn, Identity, Fill, Mat→List, Ref, Rref, Augment, DotP, CrossP, Angle, UnitV, Norm, [ and ] |
| 9 List | Dim, Sum, Prod, Mean, Max, Min, Seq, Median, Cuml, Percent, StdDev, Variance, Fill, { and } |
| Statistics | the results of the last Statistics calculation (below) |
| Unit Conversions | units in eleven categories and the ▶ (convert) sign |
| Other | Ans, → (store), ~ (range), ° ′ ″ |

### Probability and numbers

For example, the number of ways to choose 6 numbers from 49 is ++k-4++ ++k-9++ ++k-shift+k-div++ ++k-6++ ++k-exe++ (nCr). GCD and LCM are ++k-catalog++ ++k-4++ ++k-5++ and ++k-catalog++ ++k-4++ ++k-6++; separate the numbers with ++k-comma++. **Pol**(x, y) turns the point (3, 4) into its distance and angle; **Rec**(r, θ) goes the other way.

<figure class="shot" markdown>
![GCD(84,120) = 12, LCM(84,120) = 840, 49C6 = 13983816, Pol(3,4) = {5, 53.13010235}](../assets/shots/calc-numeric.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">GCD, LCM, nCr and Pol, in degrees.</figcaption>
</figure>

The random functions give a new value each time: **Ran#** (++k-shift+k-x10++) a number from 0 to 1, **RanInt#**(1, 6) a dice roll, **RanNorm#**(σ, μ) a normal value, **RanBin#**(n, p) a binomial count, **RanList#**(n) a list of n random numbers and **RanSamp#**(list, n) a sample of n items from a list (add a third argument 1 to sample without replacement). RanInt#, RanNorm# and RanBin# take an optional last argument, a count, to give a whole list: RanInt#(1, 6, 50) rolls fifty dice at once.

### Other functions

- **Inverse hyperbolic functions**: sinh⁻¹, cosh⁻¹ and tanh⁻¹ are in ++k-catalog++ › Hyperbolic, next to sinh, cosh and tanh.
- **Second derivative**: d²/dx² (++k-catalog++ ++k-1++ ++k-2++) works like d/dx: d²/dx²(x³)|x=2 = 12.
- **Int, Intg and Frac**: Int is the integer part (towards zero: Int(−2.5) = −2), Intg the greatest integer ≤ x (Intg(−2.5) = −3), and Frac the fractional part (Frac(−2.5) = −0.5).
- **MOD**(a, b): the remainder of a ÷ b for whole numbers, with the sign of b: MOD(17, 5) = 2 and MOD(−17, 5) = 3.
- **|x|**: the absolute value, also ++k-shift+k-rp++; for a complex number, its modulus.
- **Range (~)**: stores one value in a run of letters. 0→A~F sets A, B, C, D, E and F to 0 in one go (→ is ++k-shift+k-x++; ~ is in ++k-catalog++ › Other).

### Distribution functions

The distribution functions calculate inside any expression. PD is the probability (or density) at x; CD is a cumulative probability; the Inv functions go from a probability back to x. Square brackets mark arguments you can leave out.

| Distribution | PD | CD | Inverse |
|---|---|---|---|
| Normal | NormPD(x[, σ, μ]) | NormCD(lower, upper[, σ, μ]) | InvNormCD([tail,] p[, σ, μ]) |
| Student t | tPD(x, df) | tCD(lower, upper, df) | InvTCD(p, df) |
| χ² | ChiPD(x, df) | ChiCD(lower, upper, df) | InvChiCD(p, df) |
| F | FPD(x, n df, d df) | FCD(lower, upper, n df, d df) | InvFCD(p, n df, d df) |
| Binomial | BinomialPD(x, n, p) | BinomialCD([lower,] upper, n, p) | InvBinomialCD(P, n, p) |
| Poisson | PoissonPD(x, λ) | PoissonCD([lower,] upper, λ) | InvPoissonCD(P, λ) |
| Geometric | GeoPD(x, p) | GeoCD([lower,] upper, p) | InvGeoCD(P, p) |
| Hypergeometric | HypergeoPD(x, n, M, N) | HypergeoCD([lower,] upper, n, M, N) | InvHypergeoCD(P, n, M, N) |

- **Normal**: σ = 1 and μ = 0 if you leave them out. InvNormCD's tail is −1 (left, the default), 0 (central) or 1 (right): InvNormCD(0.975) = 1.959963985, the 95% two-sided critical value.
- **t, χ² and F**: the inverses take the **upper**-tail area. InvTCD(0.025, 9) = 2.262157163 is the 5% two-sided t critical value for 9 degrees of freedom, and InvChiCD(0.05, 2) = 5.991464547.
- **Discrete CDs**: with one bound they give P(X ≤ upper); with two, P(lower ≤ X ≤ upper). BinomialCD(5, 10, 0.5) = 0.623046875, and PoissonCD(2, 3) = 0.4231900811 is P(X ≤ 2) when λ = 3. The discrete inverses give the smallest x with P(X ≤ x) at least P.
- **Geometric**: X is the number of the trial with the first success (1, 2, 3, …): GeoCD(1, 2, 0.8) = 0.96.
- **Hypergeometric**: n items drawn from N, of which M are successes: HypergeoPD(1, 5, 10, 20) = 0.1354489164 is the chance of exactly one success in 5 draws from 20 items, 10 of them successes.

For a probability with a picture and a choice of tails, use the [Distributions](distributions.md) tool.

### Degrees, minutes and seconds, and engineering notation

++k-shift+k-add++ types the ° ′ ″ sign: type the degrees, press it, type the minutes and press it again. A bearing of 047°30′ plus 125°45′ is ++k-4+k-7++ ++k-shift+k-add++ ++k-3+k-0++ ++k-shift+k-add++ ++k-add++ ++k-1+k-2+k-5++ ++k-shift+k-add++ ++k-4+k-5++ ++k-shift+k-add++ ++k-exe++, which gives 173.25; Format › **Sexagesimal** (++k-shift+k-sd++ ++k-3++) shows it as 173°15′0″. Format › **ENG Notation** (++k-shift+k-sd++ ++k-4++) writes a number with a power of ten that is a multiple of 3: a current of 0.00047 A is 470×10⁻⁶ A, that is 470 µA.

<figure class="shot" markdown>
![47°30° + 125°45° shown as 173°15′0″, and 0.00047 in ENG notation as 470×10⁻⁶](../assets/shots/calc-dms-eng.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">Sexagesimal and ENG formats.</figcaption>
</figure>

## Complex numbers

Set **Complex Mode** to **a+bi** or **r∠θ** in Settings, or press ++k-alpha+k-angle++ to cycle Real → a+bi → r∠θ; **ℂ** (and **∠** for r∠θ) lights on the status line. In Real mode, √(−4) is an error ("Not a real number"); in a complex mode it is 2i.

Type i with ++k-shift+k-9++. Every function works with complex numbers, so you can check Euler's identity: ++k-exp++ ++k-shift+k-9++ ++k-shift+k-7++ ++k-right++ ++k-exe++ gives −1, and ln(−1) gives πi.

<figure class="shot" markdown>
![In a+bi mode: e^(iπ) = −1, ln(−1) = πi, √(−4) = 2i, (2 + 3i)(1 − i) = 5 + i](../assets/shots/calc-complex.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">a+bi mode, radians.</figcaption>
</figure>

++k-catalog++ ++k-7++ has **Arg** (the argument, in the current angle unit), **Conjg** (conjugate), **ReP** and **ImP** (real and imaginary parts), and **▶r∠θ** and **▶a+bi** to convert one answer. The modulus is the absolute value, ++k-shift+k-rp++.

For example, an impedance of $Z = 3 + 4i$ ohms has modulus 5 Ω and phase angle 53.13°:

<figure class="shot" markdown>
![ ](../assets/shots/calc-complex-parts.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">3 + 4i| = 5, Arg(3 + 4i) = 53.13010235, Conjg(3 + 4i) = 3 − 4i, 3 + 4i ▶r∠θ = 5∠53.13010235 | Modulus, argument, conjugate and polar form, in degrees.</figcaption>
</figure>

In **r∠θ** mode, answers are shown in polar form, and you type polar numbers with ++k-shift+k-8++ (∠). Multiplying multiplies the moduli and adds the angles; dividing a 230 V supply by $Z = 10 + 20i$ Ω gives the current as a modulus and a phase:

<figure class="shot" markdown>
![In r∠θ mode, degrees: 2∠30 × 3∠45 = 6∠75; 1 + i = √2∠45; 230∠0 ÷ (10 + 20i) = (23√5)/5 ∠ −63.43494882](../assets/shots/calc-complex-polar.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">r∠θ mode keeps the modulus exact where it can: 23√5⁄5 ≈ 10.29 A.</figcaption>
</figure>

## Matrices and vectors

**Type a matrix** with ++k-tools++ ++k-4++ (m×n) and choose a size, from 1×2 up to 6×6. Type each entry and press ++k-right++ to go to the next; ++k-right++ after the last entry leaves the matrix. A 1×n or n×1 size is a vector. You can also type a matrix row by row with ++k-shift+k-4++ and ++k-shift+k-5++, the [ and ] brackets.

<div class="shot-row" markdown>
<figure class="shot" markdown>
![The m×n menu: 1×2, 1×3, 2×1, 3×1, 2×2, 2×3, 3×2, 3×3, 4×4 and 6×6](../assets/shots/calc-mn.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span"><span class="keys"><kbd class="key-k-tools">TOOLS</kbd></span> <span class="keys"><kbd class="key-k-4">4</kbd></span>: choose a size.</figcaption>
</figure>
<figure class="shot" markdown>
![Variable > Matrix: Mat A, Mat B, Mat C and so on, each None](../assets/shots/calc-matrix-var.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span"><span class="keys"><kbd class="key-k-var">VARIABLE</kbd></span> <span class="keys"><kbd class="key-k-4">4</kbd></span>: the matrix memories.</figcaption>
</figure>
</div>

**Store** it in a matrix memory: ++k-shift+k-x++ (→), then ++k-var++ ++k-4++ and a memory such as **Mat A** (++k-1++), then ++k-exe++. Vectors go in **Vct A** to **Vct Z** (++k-var++ ++k-3++). Then use them like numbers: ++k-add++, ++k-sub++, ++k-mul++, a power, and ++k-shift+k-6++ (x⁻¹) for the inverse.

Example: store $A=\begin{pmatrix}2&1&1\\1&3&2\\1&0&0\end{pmatrix}$ in Mat A. **Det**(Mat A) is ++k-catalog++ ++k-8++ ++k-1++ ++k-var++ ++k-4++ ++k-1++ ++k-rp++ ++k-exe++, and Mat A⁻¹ is ++k-var++ ++k-4++ ++k-1++ ++k-shift+k-6++ ++k-exe++.

<figure class="shot" markdown>
![Mat A, then Det(Mat A) = −1 and Mat A⁻¹ = [[0, 0, 1], [−2, 1, 3], [3, −1, −5]]](../assets/shots/calc-matrix.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">The determinant and inverse.</figcaption>
</figure>

To solve the system $2x+y+z=7$, $x+3y+2z=13$, $x=1$, join the right-hand sides onto Mat A with **Augment** and reduce with **Rref**: the last column of the answer is the solution x = 1, y = 2, z = 3. (The [Equations](equations.md) tool does this too.)

<figure class="shot" markdown>
![Rref(Augment(Mat A, [7; 13; 1])) = [[1, 0, 0, 1], [0, 1, 0, 2], [0, 0, 1, 3]]](../assets/shots/calc-rref.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">Rref of the augmented matrix.</figcaption>
</figure>

For vectors, **DotP**, **CrossP**, **Angle** (between two vectors, in the current angle unit), **UnitV** and **Norm** (length) are in ++k-catalog++ ++k-8++. For $\mathbf a = (1, 2, 2)$ and $\mathbf b = (3, 0, 4)$:

<figure class="shot" markdown>
![Vct A = [1 2 2], Vct B = [3 0 4]; DotP = 11, CrossP = [8 2 −6], Angle = 42.83342807](../assets/shots/calc-vectors.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">Dot product, cross product and the angle between two vectors, in degrees.</figcaption>
</figure>

Check: $\mathbf a\cdot\mathbf b = 3 + 0 + 8 = 11$ and $\cos\theta = \frac{11}{3\times5}$, so $\theta = 42.83°$.

**Identity**(n) makes an n×n identity matrix, **Trn** transposes, **Ref** gives a row echelon form, **Fill**(value, Mat A) sets every element of Mat A to the value (Fill(value, n) makes a list of n copies), and **Mat→List**(matrix, column) copies a column into a list. If sizes do not fit (for example adding a 2×2 to a 3×3), you get **Wrong dimensions** or **Sizes don't match**.

## Lists

Type a list in braces: { and } are at the end of ++k-catalog++ ++k-9++. Store it with ++k-shift+k-x++ ++k-var++ ++k-5++ and choose **List 1** to **List 26** (**List Ans** holds the last list answer). Lists in the Calculator are the same lists that [Statistics](statistics.md) uses.

Arithmetic on a list works item by item: List 1 × 2 doubles every item. The functions in ++k-catalog++ ++k-9++ summarise a list: **Dim** (number of items), **Sum**, **Prod**, **Mean**, **Median**, **Max**, **Min**, **StdDev** (sample standard deviation), **Variance**, **Cuml** (running totals) and **Percent** (each item as a percentage of the total). **Seq**(expression, variable, start, end, step) builds a list from a formula.

<div class="shot-row" markdown>
<figure class="shot" markdown>
![{72, 85, 64, 90, 78} → List 1; Mean(List 1) = 77.8; StdDev(List 1) = 10.30533842](../assets/shots/calc-list-stats.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">Five quiz marks: the mean and sample standard deviation.</figcaption>
</figure>
<figure class="shot" markdown>
![Seq(x², x, 1, 10, 1) = {1, 4, 9, …, 100} and Sum(Ans) = 385](../assets/shots/calc-lists.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">Seq builds the first ten square numbers; Sum adds them.</figcaption>
</figure>
</div>

## Statistics results

After a calculation in [Statistics](statistics.md), its results are in ++k-catalog++ › **Statistics** (the tenth category: ++k-down++ to it, then ++k-ok++): x̄, Σx, Σx², σx, sx, n, ȳ, Σy, Σy², σy, sy, Σxy, minX, maxX, Q1, Med, Q3, the regression coefficients a, b, c, d, e, and r and r². Use them in any calculation, for example a z-score $(x - \bar x)/\sigma_x$ or a prediction $a\times 12 + b$ from a regression line.

<figure class="shot" markdown>
![Catalog > Statistics: x̄, Σx, Σx², σx, sx, n, ȳ, Σy, Σy², σy](../assets/shots/calc-statvars.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span"><span class="keys"><kbd class="key-k-catalog">CATALOG</kbd></span> › Statistics.</figcaption>
</figure>

## Unit conversions

++k-catalog++ › **Unit Conversions** (the eleventh category) has units for length, area, volume, time, temperature, velocity, mass, force, pressure, energy and power. Type the number, choose **Units…** and the unit it is in, then choose **Convert To (▶)** from the same menu, then **Units…** and the unit you want, and press ++k-exe++.

<div class="shot-row" markdown>
<figure class="shot" markdown>
![Unit Conversions: Length, Area, Volume, Time, Temperature, Velocity, Mass, Force, Pressure, Energy and more](../assets/shots/calc-units-menu.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">Units…: the categories.</figcaption>
</figure>
<figure class="shot" markdown>
![60[mile/h]▶[m/s] = 26.8224 and 350[°F]▶[°C] = 176.6666667](../assets/shots/calc-units.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">60 mph in m/s, and an oven temperature in °C.</figcaption>
</figure>
</div>

The units in each category:

| Category | Units |
|---|---|
| Length | fm, Å (ångström), μm, mm, cm, m, km, AU (astronomical unit), l.y. (light year), pc (parsec), Mil (thousandth of an inch), in, ft, yd, fath (fathom), rd (rod), mile, n mile (nautical mile) |
| Area | cm², m², ha (hectare), km², in², ft², yd², acre, mile² |
| Volume | cm³, mL, L, m³, in³, ft³, fl oz (UK and US), gal (US and UK), pt (pint), qt (quart), tsp, tbsp, cup |
| Time | ns, μs, ms, s, min, h, day, week, yr (year), s-yr (sidereal year), t-yr (tropical year) |
| Temperature | °C, K, °F, °R (Rankine) |
| Velocity | m/s, km/h, knot, ft/s, mile/h |
| Mass | u (atomic mass unit), mg, g, kg, mton (metric ton), oz, lb, slug, ton (short), ton (long) |
| Force | N, lbf (pound-force), tonf, dyne, kgf (kilogram-force) |
| Pressure | Pa, kPa, mmH₂O, mmHg, atm, inH₂O, inHg, lbf/in² (psi), bar, kgf/cm² |
| Energy | eV, J, cal (thermochemical, 15 °C and IT), kcal (the same three), l-atm (litre-atmosphere), kW·h, ft·lbf, Btu, erg, kgf·m |
| Power | W, cal/s, hp (horsepower), ft·lbf/s, Btu/min |

For example, a tyre at 32 psi is 32[lbf/in²]▶[kPa] = 220.6 kPa (to 4 figures), and 1 kW·h is 3600000 J.

Temperature conversions include the offset (0 °C is 273.15 K), so convert a single temperature, not a difference. Units from different categories cannot be converted: you get **Can't convert**.

## Number bases

Binary, octal and hexadecimal are in their own tool, [Programmer](programmer.md), with logic operations and two's complement.

## Tools menu

++k-tools++ in the Calculator has:

1. **Prime Factorization**: factorises the last answer. For example ++k-3+k-6+k-0++ ++k-exe++ then ++k-tools++ ++k-1++ shows $2^3\times3^2\times5$.
2. **Delete Line**: removes the history line you have selected with ++k-up++.
3. **Delete All**: clears the history.
4. **m×n (matrix/vector)**: types an empty matrix or vector of the size you choose.
5. **Clear variables, memory…**: empties the letters A to Z, Ans, lists, matrices and vectors, after asking. The history and settings stay.
6. **Help: Calculator**: opens this page in the app (++k-shift+k-tools++ does the same).

<figure class="shot" markdown>
![Prime Factorization of 360: 2³ × 3² × 5](../assets/shots/calc-prime.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span"><span class="keys"><kbd class="key-k-tools">TOOLS</kbd></span> <span class="keys"><kbd class="key-k-1">1</kbd></span> after 360.</figcaption>
</figure>

## History, undo and clearing

++k-shift+k-up++ opens the History list; choose an entry to recall its input, insert its result or delete it. ++k-undo++ takes back your last change and ++k-shift+k-undo++ redoes it. ++k-ac++ clears the line you are typing and leaves the history. ++k-shift+k-ac++ (CLR ALL) clears the whole screen, the line and the history, without asking; ++k-undo++ brings them back. Variables and memory stay: to empty those too, choose ++k-tools++ ++k-5++ (Clear variables, memory…), which asks first.

<div class="shot-row" markdown>
<figure class="shot" markdown>
![The History entry menu: Recall input, Insert result, Delete entry, Cancel](../assets/shots/calc-history-entry.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">Choosing a History entry.</figcaption>
</figure>
<figure class="shot" markdown>
![A dialog: Clear variables and memory? OK, Cancel](../assets/shots/calc-clear-all.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span"><span class="keys"><kbd class="key-k-tools">TOOLS</kbd></span> <span class="keys"><kbd class="key-k-5">5</kbd></span>: Clear variables, memory….</figcaption>
</figure>
</div>

## Copy and paste

**An answer or a calculation**: touch and hold it on the screen and choose **Copy answer**, **Copy calculation** or **Copy both**, such as 1/e^56 = 4.780892884E-25. With the keys, press ++k-up++ until it is highlighted, then ++k-shift+k-0++ (copy). ++k-shift+k-0++ on an empty line copies the last answer. On a computer, click it and press Ctrl+C (⌘C on a Mac), or click it with the right button for the menu.

**Paste** with ++k-shift+k-dot++, with Ctrl+V, or by holding the line you are typing. It pastes whatever you copied last, in Riemann or in another app, if it can be read as a calculation.

What you copy fits where you paste it:

| Copied | In the Spreadsheet | In Python | In other apps |
|---|---|---|---|
| 4.780892884×10⁻²⁵ | the number, with all the digits Riemann has | `4.780892884E-25` | 4.780892884E-25 |
| 5√2 | `=5*sqrt(2)`, still exact | `5*sqrt(2)` | 5√2 |
| 1÷e⁵⁶ | `=1/e^56` | `1/e**56` | 1/e^56 |

A list goes down a column of the Spreadsheet, and a matrix into its rows and columns. In Python, `sqrt`, `pi` and `e` need `from math import *` first; angles in degrees are converted, as `sin(radians(30))`. A calculation with letters in it, or with Ans, goes into a cell as text.

**Part of the line you are typing**: ++k-shift+k-0++ starts a selection at the cursor. Move with ++k-left++ ++k-right++ to cover the part you want and press ++k-ok++: choose **Copy** or **Cut**. ++k-ac++ or ++k-back++ cancels the selection.

To reuse a whole earlier calculation, it is quicker to use History › **Recall input**, or ++k-up++ to the line and then ++k-left++ or ++k-right++. Change it if you like and press ++k-exe++: it is added below as a new calculation, and the old one stays as it was. **Ans** in it is the latest answer.

## Error messages

An error opens a box. ++k-ac++ closes it and keeps your line, so you can fix a slip without typing it all again; ++k-left++ and ++k-right++ do the same. To start afresh, press ++k-ac++ a second time to clear the line.

| Message | Usual cause |
|---|---|
| Syntax error | a missing bracket, operator or argument |
| Can't calculate | dividing by zero, ln 0, tan 90°, a sum or integral that does not converge |
| Not a real number | √ or ln of a negative number in Real mode (switch Complex Mode to a+bi) |
| Must be an integer | x!, nCr, GCD and similar with a non-whole number |
| Wrong dimensions / Sizes don't match | matrices, vectors or lists of the wrong sizes for the operation |
| Invalid type | a list where a number is needed, or the reverse |
| Can't convert | a unit conversion between different kinds of unit |
| No data | a statistics result before any data was calculated |
| No solution | SolveN found no root in its range |
| A has no value | a letter used before anything was stored in it (++k-tools++ ++k-5++ empties them all) |
| Too complex | an expression nested too deeply |
