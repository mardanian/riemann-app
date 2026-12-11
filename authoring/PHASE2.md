# Riemann user guide — Phase 2 feature list

Every feature of the app, per tool, with a suggested student/academic example for the guide. Sources: `core/src/tools/*.rs`, `core/src/menus.rs` (Catalog, Settings, Tools, Format), `core/src/keys.rs`, `core/src/graph_screen.rs`, `core/src/calc*.rs`, `app/lib/python/*`, read 2026-12-09. **[P1]** = already covered in Phase 1 (check depth); everything else is new. Verify every example on the emulator and in Python before publishing; do not copy textbook questions.

Conventions for Phase 2 pages: one finish per page (rotate: Forest, Graphite, Ivory, Modern Light, Modern Dark), Sharp display, display-only crops (0,130)-(1080,840) at 720 px WebP, one short MP4 animation per page where a multi-step interaction benefits.

---

## Keyboard and system (Getting started) [P1 mostly]

| Feature | Suggested example |
|---|---|
| Angle key: DEG/RAD/GRA; SHIFT = FMT (Norm1/Norm2/Fix/Sci); ALPHA = complex mode [P1] | sin 30 in DEG vs RAD; show Fix 3 for money-style answers |
| UNDO / REDO (50 steps per screen) [P1] | Undo an accidental AC on a long expression |
| HISTORY list (recall input, insert result, delete) [P1] | Re-use a previous answer in a compound-interest chain |
| CLR ALL: History / Everything [P1] | Start a fresh revision session |
| A-LOCK (SHIFT ALPHA) | Typing a variable name in Python/Spreadsheet prompts |
| copy / paste (SHIFT 0 / SHIFT .), clip menu (Copy, Cut) | Copy a long result into another line |
| INS (SHIFT DEL): wrap the next template around the previous value (Math) / overwrite (Line) | Put √ around an expression already typed |
| Page up/down in long lists; hold-to-repeat arrows and DEL | Scroll a 50-row stats list |
| Home badges 1–9, A–I; Data and Settings tiles [P1] | — |
| In-app Help (Settings › About Riemann › Help) and Licences | — |

## Settings [P1 table; Phase 2: one example each]

| Setting | Example |
|---|---|
| Angle (Degree/Radian/Gradian) | Triangle problem in degrees; calculus in radians |
| Complex Mode (Real / a+bi / r∠θ) | √(−4) gives an error in Real, 2i in a+bi; AC circuit impedance in r∠θ |
| Display: Norm1, Norm2, Fix 0–9, Sci 1–10 | Physics answer to 3 s.f. with Sci 3; currency with Fix 2 |
| Input/Output: Math / Line | Same calculation in both |
| Fraction Result d/c vs ab/c | Recipe scaling with mixed numbers |
| √π Result On/Off | Area of a circle r = 3 as 9π vs 28.27… |
| ×10ⁿ Key (power / function / box) | Avogadro's number 6.022×10²³ |
| S⇔D Key: Toggle / Format menu | — |
| Finish (5) and Display Style (Sharp / Classic LCD) [P1] | — |

## Calculator [P1 core]

Phase 2 additions:

| Feature | Example |
|---|---|
| Format menu: Standard↔Decimal, Mixed↔Improper, Sexagesimal, ENG, Reverse ENG [P1 partly] | 3.7525° → 3°45′9″ (navigation); 0.000047 A in ENG = 47×10⁻⁶ (47 µA) |
| °′″ entry (SHIFT +) | Bearing calculation 047°30′ + 125°45′ |
| Complex numbers: i, ∠, Arg, Conjg, ReP, ImP, ▶r∠θ, ▶a+bi | Impedance Z = 3 + 4i: |Z| = 5, arg = 53.13° |
| Vectors and matrices: m×n templates (TOOLS 4), [ ] brackets, Det, Trn, Identity, Fill, Mat→List, Ref, Rref, Augment, DotP, CrossP, Angle, UnitV, Norm; Mat A–Z / Vct A–Z via VARIABLE | Inverse of a 3×3 matrix and Det; angle between vectors (1,2,2) and (3,0,4); Rref of an augmented system |
| Lists: { }, Dim, Sum, Prod, Mean, Max, Min, Seq, Median, Cuml, Percent, StdDev, Variance, Fill; List 1–26 and List Ans | Mean and SD of quiz marks typed as a list; Seq(n², n, 1, 10, 1) |
| Function Analysis: d/dx, d²/dx², ∫ [P1], Σ, Π, SolveN, Solve, FMin, FMax | Gradient of x³ at x = 2; Σ_{k=1}^{20} 1/k²; FMax of a profit function |
| Probability: x!, nPr, nCr, Ran#, RanInt#, RanNorm#, RanBin#, RanList#, RanSamp# | Lottery odds with nCr; simulate 10 dice with RanInt# |
| Distribution functions (24, CATALOG › Distribution) | NormCD(…) inside a longer expression; InvNormCD for a 95% critical value |
| Numeric: Abs, Int, Intg, Frac, GCD, LCM, x⁻¹, MOD, Rnd, RndFix, Pol, Rec | GCD/LCM of 84 and 120; Pol(3,4) = (5, 53.13°) |
| Exponent & log: logₐb, ln, log, e, π | Half-life: solve with log base 2 |
| Hyperbolic: sinh…tanh⁻¹ | Catenary y = a cosh(x/a) |
| Statistics variables in CATALOG (x̄, Σx, σx, sx, n, ȳ, Σy, Σxy, minX, maxX, Q1, Med, Q3, a–e, r, r²) [P1 used a, b] | z-score using x̄ and σx |
| Unit Conversions (Units… categories, ▶ convert) | 60 mph to m/s; 350 °F to °C |
| Other: Ans, → store, ~ range, ° ′ ″ | — |
| Variables A–Z, r, θ; store with → [P1] | — |
| Prime Factorization, Delete Line, Delete All [P1] | — |
| Error messages: Syntax error, Can't calculate, Too complex, Not a real number, Wrong dimensions, Can't convert, Sizes don't match | Troubleshooting section |

## Graphs [P1 core]

| Feature | Example |
|---|---|
| Function types: y=, r= (polar), Parametric (x(t), y(t)), x=, y>, y<, y≥, y≤ | Polar rose r = 3 sin 2θ; projectile x = 20t cos 30°, y = 20t sin 30° − 4.9t²; shade y ≥ x² − 4 |
| Templates (TOOLS › Template) | Pick a template for a sinusoid and fit it to tide data |
| Line style (Normal, Thick, Dashed, Dotted), Colour (6) | Distinguish f and f′ |
| Zoom: In, Out, Auto, Standard, Trigonometric, Initial, Square, Box, Integer, Previous [P1 listed] | Square zoom for a circle x² + y² = 9 (two halves) |
| View Window incl. Tmin/Tmax [P1] | Parametric range 0 ≤ t ≤ 2π |
| Trace, jump to typed x, ▲▼ between graphs, Derivative readout (menu page 2) [P1 partly] | Read gradient of sin x at x = π/3 |
| Solve: y-Intercept, x-Cal, y-Cal (Root/Max/Min/Intersection/∫dx in P1) | x-Cal: when does a cooling curve reach 40 °C? |
| Sketch: Tangent, Normal, Inverse, Plot point, Line, Circle, Vertical, Horizontal, Clear sketch | Tangent to y = x² at x = 1 and its equation |
| Table: Start/End/Step, x values from a list, Graph points (points/joined), Store to List, Table with Graph [P1 partly] | Table of a sequence-like function stored to List 1 for Statistics |
| Sliders / Modify [P1] | Family of lines y = mx + c |
| Full screen, Show V-Win, pan/pinch gestures | — |
| Store x / Store y to a variable (Graph menu) | Store an intersection's x in A and reuse in the Calculator |

## Statistics [P1 core]

| Feature | Example |
|---|---|
| Data tab TOOLS: Delete One List, Delete All Lists, Insert, Sort Ascending/Descending | Sort reaction times |
| Freq list | Grouped data: shoe sizes with frequencies |
| Graphs: Histogram, Box, Modified Box (outliers), Broken Line, Pie, Bar, Normal Probability Plot, Normal Density | Modified box plot showing an outlier; normal probability plot to check normality |
| All 12 regressions: Linear ax+b, a+bx, Quadratic, Cubic, Quartic, Logarithm, Exp a·e^bx, Exp a·b^x, Power, Med-Med, Sinusoidal, Logistic | Exponential bacterial growth; logistic population; sinusoidal daylight hours |
| Tests: 1-/2-Sample Z, 1-/2-Proportion Z, 1-/2-Sample t (pooled option), Linear Regression t, χ² GOF, χ² Two-Way (matrix), 2-Sample F, ANOVA (one- and two-way) | χ² GOF for a die rolled 120 times; two-way χ² for a survey table; ANOVA for three fertiliser groups |
| Data source List vs Variable (summary statistics typed in) | Z test from x̄, σ, n given in a question |
| Confidence intervals (6 kinds) with C-Level | 95% t interval for mean height |

## Distributions [P1 core]

| Feature | Example |
|---|---|
| Poisson | Calls per hour λ = 4: P(X = 6), P(X ≤ 2) |
| Geometric | First six on the 4th roll |
| Hypergeometric | Drawing 5 cards, number of hearts |
| Student t, χ², F (density, cumulative, inverse) | Critical t for 95%, 9 df; χ² critical value; F critical value for an F test |
| Inverse central (normal and t only) | Middle 90% of heights |
| Probability (density) P(X = x) | Binomial P(X = 7) |
| Result: OK change P / change x [P1] | — |

## Equations [P1 core]

| Feature | Example |
|---|---|
| 4 unknowns | Balancing a chemical equation via linear system; mesh currents |
| No solution / infinitely many | Parallel planes |
| Polynomial degree 4–6, complex roots | x⁴ − 1 = 0 (two complex roots) |
| Solver: Recall from Graphs, [ continue ] for slow convergence, Lower/Upper bounds | Break-even: Recall a profit function from y1 |

## Spreadsheet (stub written)

| Feature | Example |
|---|---|
| Cells: numbers, text, formulas (=), references A1, ranges A1:A3, Sum( via ALPHA S⇔D | Weekly budget with a running total |
| Phone keyboard entry (⌨), tap/drag to insert references; row of ◀▶▲▼, UNDO, OK, CALC | — |
| Edit, Copy, Cut, Paste; Fill down/right; Sequence fill (expression, variable, start/end/increment, first cell) | Fill A1:A20 with n and B with 2ⁿ |
| Insert/Delete row/column; Sort ascending/descending; Clear all | — |
| Auto Recalculation on/off; Recalculate | — |
| Go to cell; jump top/bottom/first/last column; cursor moves down/right | — |
| Statistics from ranges (1-var, 2-var, regression; frequency cells) | Regression of temperature vs ice-cream sales typed in the sheet |
| Chart tab: column chart, scatter plot, histogram | — |
| Store to List/Matrix/Vector; Recall List/Matrix/Vector | Send a column to List 1 for Statistics tests |

## Sequences (stub written)

| Feature | Example |
|---|---|
| General aₙ = f(n) | aₙ = 3n − 1 (arithmetic), sum of first 20 terms |
| Two-term aₙ₊₁ = f(n, aₙ) with first term | Loan balance aₙ₊₁ = 1.01aₙ − 200 |
| Three-term aₙ₊₂ from aₙ, aₙ₊₁ | Fibonacci; ratio → golden ratio |
| Up to three linked sequences (aₙ, bₙ, cₙ) | Predator–prey (discrete) model |
| Table with Σ columns; sequences on/off | — |
| Graph: terms vs n, sums vs n, web (cobweb) graph step by step | Cobweb for xₙ₊₁ = cos xₙ converging to 0.739; logistic map showing a 2-cycle |

## Inequalities (stub written)

| Feature | Example |
|---|---|
| Degree 2–6, relations >, <, ≥, ≤ | x² − x − 6 > 0 → x < −2 or x > 3; cubic (x−1)(x+2)(x−4) ≤ 0 |
| Solution on a number line; Graph with roots | — |

## Conics (stub written)

| Feature | Example |
|---|---|
| Forms: parabola y=, x=; circle; ellipse; hyperbola (x), (y) | Satellite dish parabola; ellipse orbit |
| Solve: focus, directrix, vertex, axis of symmetry, latus rectum, centre, radius, asymptotes, eccentricity, x- and y-intercepts | Focus of y = 0.25x²; asymptotes of x²/9 − y²/4 = 1 |
| Modify coefficients with step | Eccentricity changes |

## 3D Graphs (stub written)

| Feature | Example |
|---|---|
| Up to 4 surfaces z = f(x, y), on/off | Saddle z = x² − y²; paraboloid |
| Templates: sphere (centre, radius), plane aX+bY+cZ+d=0, plane (point, normal), line (point, direction), line through 2 points, cylinder, cone | Line of intersection of two planes (university linear algebra) |
| Intersection (two lines/planes; COINCIDENT / NOT FOUND) | Do two skew lines meet? |
| Cross sections X/Y/Z with ▲▼ move | Level curves of z = x² + y² |
| Trace; Range; Grid density; View: axes, labels, box, reset; rotate (drag / arrows 15°), zoom (pinch / + −) | — |

## Python (stub written)

| Feature | Example |
|---|---|
| Editor (syntax colouring, phone keyboard), Run | Newton–Raphson for √2 |
| Shell (>>> single lines, history) | Quick list comprehension |
| Files: new, open, rename, delete (.py names) | — |
| Graph tab: turtle | Draw a Koch snowflake |
| matplotlib.pyplot subset: plot, scatter, bar, hist, arrow, axis, grid, text, title, show | Plot a Fourier series partial sum (there is a fourier.py sample) |
| lcdplot pixel drawing: set_pixel, get_pixel, draw_string, show_screen, clear_screen | Mandelbrot set on the pixel screen |
| Errors and stopping a long run | Infinite loop recovery |

Wording: "Python" descriptive only; credit MicroPython; trademark line on the page.

## Programmer (stub written)

| Feature | Example |
|---|---|
| Dec/Hex/Oct/Bin shown together; base selection; number prefixes | Convert an IPv4 octet 192 to binary; colour #FF8800 to decimal |
| Bits (word size), Neg (two's complement), Not | −5 in 8-bit two's complement |
| Logic: and, or, xor, xnor | Subnet mask with and; parity with xor |

## Probability (stub written)

| Feature | Example |
|---|---|
| Objects: coin, die, spinner (sectors), card draw with/without replacement, random numbers in a range | Experimental vs theoretical P(sum of two dice = 7) |
| Number of objects, trials (one at a time or all), counts, last outcome | 1000 coin tosses: law of large numbers |
| Biased objects (weights 0–999) | Loaded die and a χ² test in Statistics |
| Results graph vs expected; maximum scale; animation; random seed; reset | — |

## Finance (stub written)

| Feature | Example |
|---|---|
| Simple interest (Days, I%, PV, year days 360/365) | £1000 at 5% for 90 days |
| Compound interest TVM: n, I%, PV, PMT, FV, P/Y, C/Y; solve for any | Mortgage £200,000 over 25 years at 4.5%: monthly payment; savings goal |
| Amortisation schedule (interest, principal, balance, totals) | Interest paid in year 1 of a car loan |
| Cash flow: NPV, IRR, PBP, NFV from a list | Compare two student-project investments |
| Interest conversion APR ↔ EFF | Credit-card APR 22.9% compounded monthly → EFF |
| Cost / Sell / Margin | Shop markup |
| Depreciation: SL, FP, SYD, DB | Laptop depreciation for accounts coursework |
| Bonds: price and yield, annual/semi-annual coupons, dates | Price of a 4-year 6% coupon bond at 4% yield |

## Geometry (stub written)

| Feature | Example |
|---|---|
| Draw: point, segment, line, ray, vector, circle, arc, semicircle, polygon, text, function f(x); special shapes (triangle, isosceles, right triangle, rectangle, square, regular n-gon 3–12) | Construct an equilateral triangle |
| Construct: midpoint, intersection, perpendicular bisector, perpendicular, parallel, angle bisector, tangent, attached angle | Circumcentre of a triangle; angle in a semicircle is 90° |
| Transform: reflection, translation (values or vector), rotation, dilation (scale factor), point reflection | GCSE transformations: enlargement scale factor 2 about a point |
| Measure: coordinates, length, angle, area, perimeter; pin on canvas; add to table | Circle theorem: inscribed angle measured while a point moves |
| Animate: point along an object, steps, times, traces, table | Locus of a point; trace a cycloid-like path |
| Move, delete, style, colour, undo, fit view, clear all; File: open, save as | — |

## Reference (stub written)

| Feature | Example |
|---|---|
| Elements grid; facts (atomic number, mass, period, group, category); insert mass into Calculator (Ans) | Molar mass of H₂SO₄ using inserted masses |
| Constants list (CODATA) to Ans | Photon energy E = hc/λ for 500 nm |

## Data (not yet a page)

| Feature | Example |
|---|---|
| Tabs: Variables (A–Z, r, θ, Ans; edit), Lists, Matrices (Mat, Vct), Functions (y1–y20); delete one / delete all in tab | Tidy up before a new topic |

Suggest adding a short Data page in Phase 2 (it is the 17th Home tile).
