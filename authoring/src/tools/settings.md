---
title: Settings — angle, display, input and finish
description: Every Riemann setting explained with an example: angle unit, complex mode, Norm, Fix and Sci display, Math or Line input, fraction results, √π results, the ×10ⁿ and S⇔D keys, finishes, display style and digit grouping.
---

# Settings

Open Settings with {{SHIFT HOME}}, or from page 2 of Home: {{HOME}} {{cos}} (badge I). Choose a setting with its number key (the 10th row is 0), or select it and press {{OK}}; then choose an option the same way. The current option has a filled dot. {{BACK}} closes a list. Settings apply to every tool and are kept when you close the app. Screenshots on this page use the **Modern Light** finish.

@shot settings-1 | Settings: 1 Angle Radian, 2 Complex Mode Real, 3 Display Norm1, 4 Input/Output Math, 5 Fraction Result d/c, 6 √π Result On, 7 ×10ⁿ Key ×10□, 8 S⇔D Key Toggle, 9 Finish Modern Light | Settings, page 1. About Riemann is on page 2.

## 1 Angle

**Degree**, **Radian** or **Gradian** (400 gradians in a full turn). The angle key {{RAD}} cycles the same three settings without opening Settings, and the status line shows **DEG**, **RAD** or **GRA**.

Use degrees for triangles, bearings and most GCSE work, and radians for calculus: $\frac{d}{dx}\sin x=\cos x$ is only true in radians. A quick test of the mode: sin 30 is 0.5 in degrees but −0.9880316241 in radians.

## 2 Complex Mode

**Real**, **a+bi** or **r∠θ**. In Real mode, √(−4) and ln(−1) give "Not a real number"; in a+bi they give 2i and πi, and in r∠θ answers are written as a modulus and an angle (2∠90 and π∠90 in degrees). {{ALPHA RAD}} cycles the three modes. See [Complex numbers](calculator.md#complex-numbers).

## 3 Display

How decimal answers are written:

| Option | What it does | Example |
|---|---|---|
| Norm1 | up to 10 digits; numbers smaller than 0.01 in scientific form | 1 ÷ 200 ≈ 5×10⁻³ |
| Norm2 | up to 10 digits; scientific form only below 10⁻⁹ | 1 ÷ 200 ≈ 0.005 |
| Fix 0–9 | a fixed number of decimal places | Fix 2: money |
| Sci 1–10 | scientific form with a fixed number of significant figures | Sci 3: physics answers to 3 s.f. |

Choosing **Fix** or **Sci** opens a second list for the number of places or figures. **FIX** or **SCI** shows on the status line. {{SHIFT RAD}} (FMT) cycles Norm1, Norm2, Fix and Sci.

Fix never shows an answer as zero when it is not: one too small for the places chosen is written as in Norm1, so in Fix 1, 1 ÷ 1000 is 1×10⁻³ and not 0.0. Answers of 10¹⁰ or more are written as in Norm1 too.

@row
@shot settings-display | The Display list: Norm1 (selected), Norm2, Fix, Sci | Display.
@shot settings-fix | Fix: decimal places, Fix0 to Fix8 on the first page | Display › Fix.
@endrow

@row
@shot settings-ex-fix | FIX2 on the status line: 1000 × 1.035⁵ = 1187.69 | Fix 2: £1000 saved for 5 years at 3.5% a year.
@shot settings-ex-sci | SCI3 on the status line: 6.022×10²³ ÷ 4 = 1.51×10²³ | Sci 3: a quarter of a mole of particles.
@endrow

@row
@shot settings-ex-norm1 | Norm1: 1 ÷ 200 ≈ 5×10⁻³ | Norm1.
@shot settings-ex-norm2 | Norm2: 1 ÷ 200 ≈ 0.005 | Norm2.
@endrow

Fix and Sci change only how answers are shown, not the values stored: the full value is still used in the next calculation. To round the stored value as well, use **RndFix** or **Rnd** from {{CATALOG}} {{4}}.

## 4 Input/Output

**Math (textbook)** shows fractions, roots and powers as they are written on paper, and gives exact answers. **Line** types everything on one line (**LINE** shows on the status line), and gives decimals except for fractions. See [Line input](calculator.md#line-input).

## 5 Fraction Result

**d/c** gives improper fractions such as $\frac{31}{12}$; **ab/c** gives mixed numbers such as $2\frac{7}{12}$. Either way, Format › Mixed ↔ Improper ({{SHIFT SD}} {{2}}) switches a single answer.

## 6 √π Result

**On** (the default) keeps surds and multiples of π exact: $\pi\times3^2$ is $9\pi$ and $\sqrt{50}$ is $5\sqrt2$. **Off** gives decimals for them (28.27433388 and 7.071067812) while fractions stay as fractions. This setting toggles directly when you choose it.

@row
@shot settings-ex-mixed | Fraction Result ab/c: 7/3 + 1/4 = 2 7/12 | Fraction Result ab/c.
@shot settings-ex-nopi | √π Result Off: π × 3² = 28.27433388 and √50 = 7.071067812 | √π Result Off.
@endrow

## 7 ×10ⁿ Key

What {{×10}} types, for numbers like Avogadro's constant $6.022\times10^{23}$:

- **×10^□ (power)**: the same as typing × 1 0 and a power box.
- **×10 (function)**: a ×10 sign; type the exponent after it.
- **×10□ (with box)** (the default): ×10 with a box for the exponent; press {{RIGHT}} to leave the box.

All three give the same answer; choose the one that matches how you like to read your input.

## 8 S⇔D Key

**Toggle (≈ decimal)** (the default): {{SD}} switches the last answer between exact and decimal, and {{SHIFT SD}} opens the Format menu. **Format menu**: the other way round, {{SD}} opens the Format menu and {{SHIFT SD}} toggles.

@row
@shot settings-sci-key | The ×10ⁿ Key list: ×10^□ (power), ×10 (function), ×10□ (with box), selected | ×10ⁿ Key.
@shot settings-sd-key | The S⇔D Key list: Toggle (≈ decimal), selected, and Format menu | S⇔D Key.
@endrow

## 9 Finish and Display Style

**Finish** is the colour theme of the whole app: **Forest**, **Graphite** (the default), **Ivory**, **Modern Light** or **Modern Dark**. On Forest, Graphite and Ivory, page 2 of Settings also has **Display Style**: **Sharp** (smooth text) or **Classic LCD** (a pixel font). The Modern finishes are always sharp. See [Finishes and display style](../getting-started/index.md#finishes-and-display-style) for pictures of each.

## 10 Digit Grouping

**On (1,234)** (the default) writes the whole-number part of answers with a comma every three digits: 1234567 × 8 is 9,876,536 and −12345 is −12,345. **Off** writes 9876536 and −12345. This setting toggles directly when you choose it. It is item 0, the last on page 1 of Settings, below Finish: press {{0}}.

Grouping applies to answers only. Numbers you type are never grouped, the decimal digits are left alone (1,234,567.891), and hexadecimal, binary and other Programmer results, scientific form and ENG notation are not grouped. When you insert a result into the line with History › **Insert result**, or copy it, the commas are left out, because the comma key separates arguments in input. In a list, the group commas look like the list's own, so {1,234, 5} is the list 1234 and 5; switch grouping off if that is confusing.

## Start With

What Riemann shows when it starts:

- **Where I left off** (the default): the tool you were using. If you were on Home, or in Settings or Help, it starts at Home.
- **Home**: always the Home screen.
- **A tool**: always that one, such as Spreadsheet or Calculator.

Home is one press away from any tool: {{HOME}}. On Linux, a start option opens a tool just that once, whatever the setting: `--tool=spreadsheet` (see [Computer keyboard](../getting-started/keyboard.md#starting-with-a-tool)).

## About Riemann

Page 2 of Settings ({{UP}} from Angle goes straight there) has **Help**, which opens this guide in the app, and **About Riemann**: the version number, a feedback address, **Licences** for the open-source parts of the app, and a **Help** button. Tap **‹ BACK** to return.

## Resetting

There is no single "reset settings" item: change each one back. The defaults are Radian, Real, Norm1, Math, d/c, √π On, ×10□, Toggle, Graphite (Sharp) and Digit Grouping On. To clear stored values rather than settings, use {{TOOLS}} {{5}} (Clear variables, memory…) in the Calculator, or the [Data](data.md) tool.
