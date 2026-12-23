---
title: "Settings — angle, display, input and finish"
description: "Every Riemann setting explained with an example: angle unit, complex mode, Norm, Fix and Sci display, Math or Line input, fraction results, √π results, the ×10ⁿ and S⇔D keys, finishes, display style and digit grouping."
---

# Settings

Open Settings with ++k-shift+k-home++, or from page 2 of Home: ++k-home++ ++k-cos++ (badge I). Choose a setting with its number key (the 10th row is 0), or select it and press ++k-ok++; then choose an option the same way. The current option has a filled dot. ++k-back++ closes a list. Settings apply to every tool and are kept when you close the app. Screenshots on this page use the **Modern Light** finish.

<figure class="shot" markdown>
![Settings: 1 Angle Radian, 2 Complex Mode Real, 3 Display Norm1, 4 Input/Output Math, 5 Fraction Result d/c, 6 √π Result On, 7 ×10ⁿ Key ×10□, 8 S⇔D Key Toggle, 9 Finish Modern Light](../assets/shots/settings-1.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">Settings, page 1. About Riemann is on page 2.</figcaption>
</figure>

## 1 Angle

**Degree**, **Radian** or **Gradian** (400 gradians in a full turn). The angle key ++k-angle++ cycles the same three settings without opening Settings, and the status line shows **DEG**, **RAD** or **GRA**.

Use degrees for triangles, bearings and most GCSE work, and radians for calculus: $\frac{d}{dx}\sin x=\cos x$ is only true in radians. A quick test of the mode: sin 30 is 0.5 in degrees but −0.9880316241 in radians.

## 2 Complex Mode

**Real**, **a+bi** or **r∠θ**. In Real mode, √(−4) and ln(−1) give "Not a real number"; in a+bi they give 2i and πi, and in r∠θ answers are written as a modulus and an angle (2∠90 and π∠90 in degrees). ++k-alpha+k-angle++ cycles the three modes. See [Complex numbers](calculator.md#complex-numbers).

## 3 Display

How decimal answers are written:

| Option | What it does | Example |
|---|---|---|
| Norm1 | up to 10 digits; numbers smaller than 0.01 in scientific form | 1 ÷ 200 ≈ 5×10⁻³ |
| Norm2 | up to 10 digits; scientific form only below 10⁻⁹ | 1 ÷ 200 ≈ 0.005 |
| Fix 0–9 | a fixed number of decimal places | Fix 2: money |
| Sci 1–10 | scientific form with a fixed number of significant figures | Sci 3: physics answers to 3 s.f. |

Choosing **Fix** or **Sci** opens a second list for the number of places or figures. **FIX** or **SCI** shows on the status line. ++k-shift+k-angle++ (FMT) cycles Norm1, Norm2, Fix and Sci.

Fix never shows an answer as zero when it is not: one too small for the places chosen is written as in Norm1, so in Fix 1, 1 ÷ 1000 is 1×10⁻³ and not 0.0. Answers of 10¹⁰ or more are written as in Norm1 too.

<div class="shot-row" markdown>
<figure class="shot" markdown>
![The Display list: Norm1 (selected), Norm2, Fix, Sci](../assets/shots/settings-display.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">Display.</figcaption>
</figure>
<figure class="shot" markdown>
![Fix: decimal places, Fix0 to Fix8 on the first page](../assets/shots/settings-fix.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">Display › Fix.</figcaption>
</figure>
</div>

<div class="shot-row" markdown>
<figure class="shot" markdown>
![FIX2 on the status line: 1000 × 1.035⁵ = 1187.69](../assets/shots/settings-ex-fix.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">Fix 2: £1000 saved for 5 years at 3.5% a year.</figcaption>
</figure>
<figure class="shot" markdown>
![SCI3 on the status line: 6.022×10²³ ÷ 4 = 1.51×10²³](../assets/shots/settings-ex-sci.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">Sci 3: a quarter of a mole of particles.</figcaption>
</figure>
</div>

<div class="shot-row" markdown>
<figure class="shot" markdown>
![Norm1: 1 ÷ 200 ≈ 5×10⁻³](../assets/shots/settings-ex-norm1.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">Norm1.</figcaption>
</figure>
<figure class="shot" markdown>
![Norm2: 1 ÷ 200 ≈ 0.005](../assets/shots/settings-ex-norm2.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">Norm2.</figcaption>
</figure>
</div>

Fix and Sci change only how answers are shown, not the values stored: the full value is still used in the next calculation. To round the stored value as well, use **RndFix** or **Rnd** from ++k-catalog++ ++k-4++.

## 4 Input/Output

**Math (textbook)** shows fractions, roots and powers as they are written on paper, and gives exact answers. **Line** types everything on one line (**LINE** shows on the status line), and gives decimals except for fractions. See [Line input](calculator.md#line-input).

## 5 Fraction Result

**d/c** gives improper fractions such as $\frac{31}{12}$; **ab/c** gives mixed numbers such as $2\frac{7}{12}$. Either way, Format › Mixed ↔ Improper (++k-shift+k-sd++ ++k-2++) switches a single answer.

## 6 √π Result

**On** (the default) keeps surds and multiples of π exact: $\pi\times3^2$ is $9\pi$ and $\sqrt{50}$ is $5\sqrt2$. **Off** gives decimals for them (28.27433388 and 7.071067812) while fractions stay as fractions. This setting toggles directly when you choose it.

<div class="shot-row" markdown>
<figure class="shot" markdown>
![Fraction Result ab/c: 7/3 + 1/4 = 2 7/12](../assets/shots/settings-ex-mixed.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">Fraction Result ab/c.</figcaption>
</figure>
<figure class="shot" markdown>
![√π Result Off: π × 3² = 28.27433388 and √50 = 7.071067812](../assets/shots/settings-ex-nopi.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">√π Result Off.</figcaption>
</figure>
</div>

## 7 ×10ⁿ Key

What ++k-x10++ types, for numbers like Avogadro's constant $6.022\times10^{23}$:

- **×10^□ (power)**: the same as typing × 1 0 and a power box.
- **×10 (function)**: a ×10 sign; type the exponent after it.
- **×10□ (with box)** (the default): ×10 with a box for the exponent; press ++k-right++ to leave the box.

All three give the same answer; choose the one that matches how you like to read your input.

## 8 S⇔D Key

**Toggle (≈ decimal)** (the default): ++k-sd++ switches the last answer between exact and decimal, and ++k-shift+k-sd++ opens the Format menu. **Format menu**: the other way round, ++k-sd++ opens the Format menu and ++k-shift+k-sd++ toggles.

<div class="shot-row" markdown>
<figure class="shot" markdown>
![The ×10ⁿ Key list: ×10^□ (power), ×10 (function), ×10□ (with box), selected](../assets/shots/settings-sci-key.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">×10ⁿ Key.</figcaption>
</figure>
<figure class="shot" markdown>
![The S⇔D Key list: Toggle (≈ decimal), selected, and Format menu](../assets/shots/settings-sd-key.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">S⇔D Key.</figcaption>
</figure>
</div>

## 9 Finish and Display Style

**Finish** is the colour theme of the whole app: **Forest**, **Graphite** (the default), **Ivory**, **Modern Light** or **Modern Dark**. On Forest, Graphite and Ivory, page 2 of Settings also has **Display Style**: **Sharp** (smooth text) or **Classic LCD** (a pixel font). The Modern finishes are always sharp. See [Finishes and display style](../getting-started/index.md#finishes-and-display-style) for pictures of each.

## 10 Digit Grouping

**On (1,234)** (the default) writes the whole-number part of answers with a comma every three digits: 1234567 × 8 is 9,876,536 and −12345 is −12,345. **Off** writes 9876536 and −12345. This setting toggles directly when you choose it. It is item 0, the last on page 1 of Settings, below Finish: press ++k-0++.

Grouping applies to answers only. Numbers you type are never grouped, the decimal digits are left alone (1,234,567.891), and hexadecimal, binary and other Programmer results, scientific form and ENG notation are not grouped. When you insert a result into the line with History › **Insert result**, or copy it, the commas are left out, because the comma key separates arguments in input. In a list, the group commas look like the list's own, so {1,234, 5} is the list 1234 and 5; switch grouping off if that is confusing.

## Start With

What Riemann shows when it starts:

- **Where I left off** (the default): the tool you were using. If you were on Home, or in Settings or Help, it starts at Home.
- **Home**: always the Home screen.
- **A tool**: always that one, such as Spreadsheet or Calculator.

Home is one press away from any tool: ++k-home++. On Linux, a start option opens a tool just that once, whatever the setting: `--tool=spreadsheet` (see [Computer keyboard](../getting-started/keyboard.md#starting-with-a-tool)).

## About Riemann

Page 2 of Settings (++k-up++ from Angle goes straight there) has **Help**, which opens this guide in the app, and **About Riemann**: the version number, a feedback address, **Licences** for the open-source parts of the app, and a **Help** button. Tap **‹ BACK** to return.

## Resetting

There is no single "reset settings" item: change each one back. The defaults are Radian, Real, Norm1, Math, d/c, √π On, ×10□, Toggle, Graphite (Sharp) and Digit Grouping On. To clear stored values rather than settings, use ++k-tools++ ++k-5++ (Clear variables, memory…) in the Calculator, or the [Data](data.md) tool.
