---
title: "Spreadsheet calculator: formulas, statistics and charts"
description: "How to use Riemann's Spreadsheet: type numbers and formulas with cell references and ranges, fill down, sort, select ranges, calculate statistics and regressions from cells, draw column charts and scatter plots, and send columns to lists."
---

# Spreadsheet

A grid of cells, 26 columns (A–Z) by 999 rows, that hold numbers, text or formulas. Formulas use cell references such as A1 and ranges such as A1:C1, and recalculate when a cell they use changes. Open it with ++k-home++ ++k-5++. Screenshots on this page use the **Graphite** finish.

The Spreadsheet has three tabs: **Sheet** (the grid), **Chart** and **Results** (statistics); switch with ++k-tabl++ ++k-tabr++. The top line shows the selected cell and its contents; the line at the bottom says what the keys do.

## Moving around and typing

Move the cursor with the arrow keys; ++k-pgup++ ++k-pgdn++ move a screenful. ++k-tools++ › **Jump** goes to a cell by name, or to the top or bottom row or the first or last column.

With the calculator keys (CALC), to fill a cell just start typing a number: a box opens for the cell. Press ++k-exe++ to store it; the cursor then moves down to the next cell (Setup can make it move right instead), so a column of numbers is quick to type.

<figure class="shot" markdown>
![Typing 64 into cell A1: a box titled A1 = holds 64; the hint line reads ALPHA letter: A1, SHIFT , : range, S⇔D: $A$1, ALPHA = : Sum(](../assets/shots/sheet-typing.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">Typing into A1.</figcaption>
</figure>

- ++k-ok++ edits the selected cell, keeping what is there.
- ++k-del++ clears the selected cell (or the selected range).
- ++k-undo++ takes back the last change to the sheet.
- ++k-back++ returns to Home; your sheet is kept.

### Formulas

Press ++k-exe++ on an empty cell to start a formula, or type one that contains a cell reference. In the box:

- ++k-alpha++ and a letter, then digits, type a reference: ++k-alpha+k-x++ ++k-1++ is A1, ++k-alpha+k-sqrt++ ++k-1++ is C1 (the blue letters on the keys).
- ++k-shift+k-comma++ types the range colon, as in A1:C1.
- ++k-sd++ makes the reference just before the cursor absolute, and pressing it again cycles through the mixed forms: A1 → $A$1 → A$1 → $A1 → A1. See [Absolute references](#absolute-references).
- ++k-alpha+k-exe++ types **Sum(**.
- Any calculator function works, including the list functions in ++k-catalog++ ++k-9++: a range in a formula acts as a list, so **Mean**(A1:C1), **Max**(A1:A20) and **StdDev**(B1:B30) all work. As in other spreadsheets, **Sum**, **Prod**, **Mean** (also typed AVERAGE or AVG), **Max** and **Min** take any mix of numbers and ranges: =SUM(A1:A3, 10), =AVERAGE(3, 4, 5).
- Random numbers, typed: =RAND() is a decimal from 0 to 1, =RAND(20) a whole number from 1 to 20, and =RAND(10,50) a whole number from 10 to 50 (RANDOM and RANDBETWEEN work too). Each RAND cell has its own value, and they all roll again whenever you change any cell, as in other spreadsheets. =RAND(20) is shown as =RAND(1,20), which means the same.

The Spreadsheet opens with your phone's (or tablet's) own keyboard: type numbers, text labels such as "Test 1", or formulas starting with =, such as =SUM(A1:A3). Drag the sheet with one finger to scroll it; touch and hold a cell, then drag, to select a range. While a range is selected, the row above the keyboard offers **Fill ↓**, **Fill →**, **Statistics** (its menu, for the selected cells), **Chart**, **Copy** and **Clear**; the keyboard's delete key empties the selected cells too; tap a cell to cancel the range. The small square on the corner of the selection is the fill handle: drag it past any edge of the selection and let go to fill the cells you dragged over from the selection's nearest row (or column), with relative references moving and $ parts staying. It works with the calculator keys too. While you type a formula, tap or drag across cells to insert their references instead. The row above the keyboard has ◀ ▶ (to the next cell, or through the text while you edit it), ▲ ▼ (confirm and move), UNDO, OK and CALC. **CALC** puts what you typed in the cell and brings back the calculator keys, for ++k-shift++, the ++k-tools++ menus and the key shortcuts on this page; tap ⌨ at the right of the input line to return to the phone keyboard. Text cells are skipped by ranges.

With a computer keyboard (on a Mac, or a tablet with a keyboard attached), type straight into the selected cell, as in other spreadsheets: what you type replaces the cell, Enter confirms it and moves down, Tab moves right, and the arrow keys confirm and move. While you type a formula, after =, (, a comma or an operator, the arrow keys point at a cell and put its reference in (a dashed outline shows it), and ⇧ with the arrows points at a range: type =SUM( in A7 and press ⇧↑ six times for =SUM(A1:A6. Any other key carries on typing. Enter closes any brackets left open. Enter or F2 on a cell edits what it holds; Esc drops what you typed, or cancels a range; Delete empties the cell or every cell of the range; ⇧ and the arrow keys select a range. With a mouse, drag across cells to select them, or hold ⇧ and click the last one, and drag the fill handle to fill. While a range is selected, the line under the sheet shows its sum, mean and count. **HIDE KEYPAD** above the sheet (or ⌘\\, Ctrl+\\ on other keyboards) hides the keypad and the info display so the sheet takes the whole window; **SHOW KEYPAD** brings them back. The choice is kept for next time. All the shortcuts are on [Computer keyboard](../getting-started/keyboard.md).

### Exact answers

Cells keep exact values, as the [Calculator](calculator.md) does. If you type a fraction, a root or π, the cell and everything worked out from it is shown exactly:

| Type | The cell shows |
|---|---|
| =1/3+1/6 | 1/2 |
| =sqrt(8) | 2√2 |
| =pi*3^2 | 9π |
| =(1+sqrt(5))/2 | (1+√5)/2 |

<figure class="shot tablet" markdown>
![The Spreadsheet in a computer window: cells E1 to E4 hold 1/2, 2√2, (1+√5)/2 and 203/3; the info display shows E4 as a fraction and, beside S⇔D, as 67.66666667](../assets/shots/sheet-exact.webp){ width="1400" height="875" loading=lazy }
<figcaption markdown="span">Exact answers in column E. The info display shows the selected cell's other form.</figcaption>
</figure>

Data stays in decimals: the mean of the marks 64, 71 and 68 is 67.66666667, and anything worked out from a number typed with a decimal point is a decimal. ++k-sd++ (Ctrl+D on a computer keyboard) switches the selected cell, or every selected cell, between the two: that mean becomes 203/3. An exact form too long for a cell stays a decimal.

## Measurements

### Uncertainties

Type a reading with its uncertainty: 15.6±0.2, or 47±5%. On a computer or phone keyboard +- also gives ±; on the calculator keys press ++k-add++ then ++k-sub++. Every formula carries it through: with 15.6±0.2 in A1, =(A1/10)^2 shows 2.43 ± 0.06. To give a formula's result an uncertainty of your own, end it with one: =mean(A1:A5)±0.2.

A calculated uncertainty is shown to one significant figure (two if it starts with a 1), and the value to the same decimal place. The cell keeps all the digits, and on a tablet or computer the info display shows them, with the percentage uncertainty.

There are two ways to combine uncertainties, under ++k-tools++ › Setup › Uncertainties:

| Setting | How it works |
|---|---|
| Add (school) | As in practical exams: + and − add the absolute uncertainties, × and ÷ add the percentage uncertainties, and a power multiplies the percentage by the power. |
| Root of squares | As at university: independent uncertainties add as the root of the sum of their squares. A measurement used twice counts as one measurement, so =A1-A1 is exactly 0. |

Sum, Mean, Min, Max and Median carry uncertainties. Other functions of a whole range, such as StdDev, give none.

### Column headings

Tap a column's letter (or ++k-tools++ › Edit › Column heading…) to say what the column holds:

- **Heading / unit**: as in a results table, such as T / s. T^2 / s^2 becomes T² / s².
- **Uncertainty of each reading**: 0.2 or 5%. It applies to every number typed in the column, unless a cell has its own ±.
- **Formula for the whole column**: such as =(B/10)^2. Each row that has the data is filled in, and new readings are filled as you type them.

<figure class="shot tablet" markdown>
![A pendulum experiment in the Spreadsheet: columns L / m with ± 0.005, 10T / s with ± 0.2 and T² / s² filled by the formula (B/10)²; C4 shows 3.20 ± 0.07](../assets/shots/sheet-lab.webp){ width="1400" height="875" loading=lazy }
<figcaption markdown="span">Lengths of a pendulum, the time for 10 swings, and T² worked out by the column's formula.</figcaption>
</figure>

In a column formula a letter means that column, in the same row. A heading in brackets does too: =([10T]/10)^2. In any cell, =mean([L]) or =mean(A:A) uses the whole column. A cell you type in yourself replaces the formula's value there; clear it to bring the formula back.

### The best-fit line and its gradient

Put the cursor in the column to plot and choose ++k-tools++ › Statistics › Best-fit line ± › Draw. The first column goes along the x-axis; to use other columns, choose x and y in the same menu.

<figure class="shot tablet" markdown>
![A chart of T² / s² against L / m: five points with error bars on a red best-fit line, between two dashed blue lines; below it, gradient = 4.0 ± 0.2 s² m⁻¹](../assets/shots/sheet-fit.webp){ width="1400" height="875" loading=lazy }
<figcaption markdown="span">T² against L for the pendulum: the best line in red, the steepest and shallowest dashed.</figcaption>
</figure>

The chart shows each point with its error bars, the best-fit line, and the steepest and shallowest lines that still pass through every error bar. Half the difference between those two gradients is the uncertainty. ++k-tabr++ opens Results: the gradient and intercept with their uncertainties and units, r², and how far each point lies from the line (the residuals).

If no straight line passes through every error bar, or the data has no uncertainties, the ± comes from the scatter of the points, and Results says so. With Setup › Uncertainties at Root of squares, the line is a weighted least-squares fit, and Results adds χ². The chart and Results follow the cells as you change them.

### Example: g from a pendulum

For a pendulum of length L, T² = 4π²L/g, so a graph of T² against L is a straight line with gradient 4π²/g.

1. Type the lengths in A and the time for 10 swings in B.
2. Give A the heading L / m with uncertainty 0.005, and B the heading 10T / s with uncertainty 0.2.
3. Give C the heading T^2 / s^2 and the formula =(B/10)^2.
4. With the cursor in C, draw the best-fit line: the gradient is 4.0 ± 0.2 s² m⁻¹.
5. In D1, type =4*pi^2/gradient. It shows 9.8 ± 0.5, in m s⁻²: the accepted 9.81 is well inside.

*gradient* and *intercept* work in any formula, and carry their uncertainties. ++k-tools++ › Statistics › Best-fit line ± can also put them in the selected cell.

### Show the working

++k-tools++ › Working writes out how a number was found, line by line, as you would on paper. Use it on:

- a cell with a formula: the formula, the same with the numbers put in, the answer, then each rule its uncertainty follows;
- a selected range: its mean and standard deviation;
- a result: the best-fit line, 1-Variable and 2-Variable statistics, and the regressions that come down to a straight line (linear, logarithmic, exponential and power).

<figure class="shot tablet" markdown>
![Working for cell C4: C4 = (B4÷10)² = (17.9÷10)² = 3.2041; B4 = 17.9 ± 0.2 (1.12%); power 2 doubles the percentage to 2.23%; 2.23% × 3.2041 = 0.0716; C4 = 3.20 ± 0.07](../assets/shots/sheet-working.webp){ width="1400" height="875" loading=lazy }
<figcaption markdown="span">The working of one cell in the T² column.</figcaption>
</figure>

Here T² is (17.9 ÷ 10)² = 3.2041. The reading is known to 1.12%, squaring doubles that to 2.23%, and 2.23% of 3.2041 is 0.07, so T² = 3.20 ± 0.07 s².

≈ marks a rounded figure; the app itself works with all the digits. ++k-up++ ++k-down++ scroll, and ++k-back++ closes the working. With Setup › Uncertainties at Root of squares, it shows the effect of each measurement and the root of the sum of their squares instead.

### Your data in Graphs and Python

++k-tools++ › Statistics › Plot in Graphs draws the two columns in [Graphs](graphs.md#your-data-on-the-graph), where you can compare them with any function: a half-life example is worked there.

A Python program can read and write the cells: see [Python](python.md#the-spreadsheet).

## Example: a grade book

Six students sat three tests (marks out of 100). Find each student's mean mark, then the class average and spread.

| Student | Test 1 | Test 2 | Test 3 |
|---|---|---|---|
| 1 | 64 | 71 | 68 |
| 2 | 82 | 77 | 85 |
| 3 | 55 | 62 | 58 |
| 4 | 90 | 88 | 93 |
| 5 | 73 | 69 | 75 |
| 6 | 47 | 58 | 61 |

1. Clear the sheet: ++k-tools++ ++k-1++ ++k-9++ (Edit › Clear all), then ++k-1++ to confirm.
2. In A1, type the Test 1 column: ++k-6+k-4++ ++k-exe++ ++k-8+k-2++ ++k-exe++ ++k-5+k-5++ ++k-exe++ ++k-9+k-0++ ++k-exe++ ++k-7+k-3++ ++k-exe++ ++k-4+k-7++ ++k-exe++. Go back up to row 1 and ++k-right++ to B1, and type Test 2 the same way, then Test 3 in column C.
3. In D1, type the formula for the first student's mean: ++k-exe++ ++k-catalog++ ++k-9++ ++k-4++ ++k-alpha+k-x++ ++k-1++ ++k-shift+k-comma++ ++k-alpha+k-sqrt++ ++k-1++ ++k-rp++ ++k-exe++. D1 shows 67.666…

<figure class="shot" markdown>
![Cell D1 being given the formula =Mean(A1:C1); columns A, B and C hold the six students' marks](../assets/shots/sheet-formula.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">The formula =Mean(A1:C1) in D1.</figcaption>
</figure>

4. **Fill down**: with the cursor on D1, press ++k-shift+k-0++ to start a range, ++k-down++ five times to reach D6, then ++k-tools++ ++k-1++ ++k-1++ (Edit › Fill down). The formula is copied down, and its references move with it: D6 holds =Mean(A6:C6).

<figure class="anim" markdown>
<video autoplay loop muted playsinline preload="metadata" width="720" height="474" poster="../../assets/video/sheet-fill-poster.webp" aria-label="Animation: SHIFT 0 starts a range at D1, the down arrow extends it to D6, TOOLS opens the menu, Edit and Fill down copy the formula so D1 to D6 show each student's mean"><source src="../assets/video/sheet-fill.mp4" type="video/mp4"></video>
<img class="rm-poster" src="../assets/video/sheet-fill-poster.webp" alt="Animation: SHIFT 0 starts a range at D1, the down arrow extends it to D6, TOOLS opens the menu, Edit and Fill down copy the formula so D1 to D6 show each student's mean" width="720" height="474" loading="lazy">
<figcaption markdown="span">Selecting D1:D6 and filling the formula down.</figcaption>
</figure>

<div class="shot-row" markdown>
<figure class="shot" markdown>
![D1:D6 selected: the range is shaded and the top line shows D1:D6; the hint reads Range: ◀▶▲▼ extend, BACK cancel, TOOLS](../assets/shots/sheet-select.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">A range from D1 to D6.</figcaption>
</figure>
<figure class="shot" markdown>
![Column D now holds the means 67.666…, 81.333…, 58.333…, 90.333…, 72.333…, 55.333…; D6 shows =Mean(A6:C6)](../assets/shots/sheet-filled.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">After Fill down.</figcaption>
</figure>

### Absolute references

A reference such as A1 is *relative*: when a formula is filled or copied, it moves with it. Put $ in front of the column letter, the row number or both to keep that part fixed: $D$1 always means D1, $A1 keeps column A but lets the row move, and A$1 keeps row 1. While typing a formula, ++k-sd++ cycles the reference before the cursor through A1, $A$1, A$1 and $A1.

For example, with a rate in D1, type =A1×$D$1 into B1 and fill it down to B6: each row multiplies its own A cell by the same D1 (B6 holds =A6×$D$1). Inserting or deleting rows and columns still moves an absolute reference with the cell it points to.
</div>

5. **Statistics**: with D1:D6 still selected (select it again if not), choose ++k-tools++ ++k-6++ ++k-1++ (Statistics › 1-Variable). The Results tab shows the mean of the six means, x̄ = 70.89, with σx = 12.24 and sx = 13.41; scroll with ++k-down++ for the median and quartiles.

<div class="shot-row" markdown>
<figure class="shot" markdown>
![The Statistics menu: 1-Variable, 2-Variable, Regression, Histogram (1-Var), Scatter plot (2-Var), Data ranges, Column chart](../assets/shots/sheet-stats-menu.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span"><span class="keys"><kbd class="key-k-tools">TOOLS</kbd></span> <span class="keys"><kbd class="key-k-6">6</kbd></span>: Statistics.</figcaption>
</figure>
<figure class="shot" markdown>
![Results: x̄ = 70.88888889, Σx = 425.3333333, Σx² = 31050.66667, σx = 12.24240757, sx = 13.41088557, n = 6, minX = 55.33333333](../assets/shots/sheet-1var.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">1-Variable statistics of D1:D6.</figcaption>
</figure>
</div>

6. **Chart**: select D1:D6 again and choose ++k-tools++ ++k-6++ ++k-7++ (Column chart). The Chart tab shows one bar per student. ++k-left++ ++k-right++ change the column charted; ++k-exe++ goes back to the sheet.

<figure class="shot" markdown>
![Column chart of column D: six bars, the tallest for student 4 at about 90 and the shortest for student 6 at about 55](../assets/shots/sheet-column-chart.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">The students' means as a column chart.</figcaption>
</figure>

The answers check by hand: student 1's mean is $\frac{64+71+68}{3}=\frac{203}{3}=67.67$, and the class mean is $\frac{425.33}{6}=70.89$.

## Statistics and regression from cells

++k-tools++ ++k-6++ (**Statistics**) works on the selected range:

| Choice | Uses |
|---|---|
| 1-Variable | one column of data; a second selected column is used as frequencies |
| 2-Variable | two columns, x then y (a third column is frequencies) |
| Regression | the same two columns, with any of the regression models of [Statistics](statistics.md) |
| Histogram (1-Var) | one column |
| Scatter plot (2-Var) | two columns |
| Column chart | one column |
| Best-fit line ± | two columns, with error bars ([above](#the-best-fit-line-and-its-gradient)) |
| Plot in Graphs | two columns, drawn in [Graphs](graphs.md#your-data-on-the-graph) |

If nothing is selected, the cells in **Data ranges** are used. ++k-tools++ ++k-6++ ++k-6++ lists **X cells**, **Y cells** and **Frequency**; choose one and a box opens with the current range selected. Type the new range, such as ++k-alpha+k-x++ ++k-1++ ++k-shift+k-comma++ ++k-alpha+k-x++ ++k-6++ for A1:A6, and press ++k-exe++. A Frequency of 1 means every value counts once.

<div class="shot-row" markdown>
<figure class="shot" markdown>
![Data ranges: X cells A1:A7, Y cells B1:B7, Frequency 1](../assets/shots/sheet-ranges.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span"><span class="keys"><kbd class="key-k-tools">TOOLS</kbd></span> <span class="keys"><kbd class="key-k-6">6</kbd></span> <span class="keys"><kbd class="key-k-6">6</kbd></span>: Data ranges.</figcaption>
</figure>
<figure class="shot" markdown>
![A box titled X cells (A1:A7) holding A1:A7, selected](../assets/shots/sheet-ranges-prompt.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">Editing X cells.</figcaption>
</figure>
</div>

**Example.** Is a good Test 1 mark a sign of a good Test 2 mark? Select A1:B6 (++k-shift+k-0++ on A1, ++k-right++, then ++k-down++ five times) and choose ++k-tools++ ++k-6++ ++k-3++ ++k-1++ (Regression › Linear Reg ax+b):

<div class="shot-row" markdown>
<figure class="shot" markdown>
![Linear Reg (ax+b): y = 0.6307x + 27.63, a = 0.6306882287, b = 27.63118967, r = 0.9558332404, r² = 0.9136171835, MSe = 12.5003134](../assets/shots/sheet-reg.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">The regression line of Test 2 on Test 1.</figcaption>
</figure>
<figure class="shot" markdown>
![Scatter plot of Test 2 against Test 1 with the red regression line](../assets/shots/sheet-reg-plot.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span"><span class="keys"><kbd class="key-k-tabl">|◀</kbd></span>: the scatter plot with the line.</figcaption>
</figure>
</div>

The correlation is strong ($r = 0.956$); the line predicts a Test 2 mark of $0.6307\times 70+27.63 \approx 72$ for a student who scored 70 in Test 1.

## The TOOLS menu

<figure class="shot" markdown>
![The Spreadsheet menu: Edit, Select, Insert / Delete, Jump, Sequence, Statistics, Store / Recall, Recalculate, Setup, File (SHEET1)](../assets/shots/sheet-menu.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span"><span class="keys"><kbd class="key-k-tools">TOOLS</kbd></span> on the Sheet tab.</figcaption>
</figure>

| Menu | Items |
|---|---|
| 1 Edit | Fill down, Fill right, Copy, Cut, Paste, Sort ascending, Sort descending, Clear, Clear all, Column heading |
| 2 Select | Range (the same as ++k-shift+k-0++), Column, Row, All, Cancel selection |
| 3 Insert / Delete | Insert row, Insert column, Delete row, Delete column (references in formulas move to follow) |
| 4 Jump | Go to cell, Move to the Top Row, Bottom Row, First Column, Last Column |
| 5 Sequence | fill cells from a formula: Expression, Variable, Start, End, Increment, 1st Cell, then Execute |
| 6 Statistics | above |
| 7 Store / Recall | Store to List, Matrix or Vector; Recall List, Matrix or Vector into the sheet |
| 8 Recalculate | recalculate every formula now |
| 9 Setup | Auto Recalculation (On/Off), Cursor Moves (Down/Right), Uncertainties (Add/Root of squares) |
| 0 File | New, Open, Save as, Delete, Import CSV, Export CSV ([below](#files-and-csv)) |
| Working | how the selected cell, range or result is worked out ([above](#show-the-working)) |

**Copy and paste**: select a cell or range, choose Edit › Copy (or Cut), move to where it should go and press ++k-ok++ to paste. Formulas are pasted with their references moved, as with Fill. With a computer keyboard, Ctrl+C (or ⌘C) copies, Ctrl+X cuts and Ctrl+V pastes. A single copied cell fills the whole selection. Cells can also be copied to and from other programs, such as Excel or Google Sheets: they get the values, not the formulas.

**Sort** sorts the numbers in the selected column (or the cursor's column).

**Sequence** fills cells from a formula in one variable, from Start to End in steps of Increment, starting at the 1st Cell (the cursor's cell unless you change it). Choose an item with its number: a box opens with the current value selected, so typing replaces it. **Execute** fills the cells, down a column (or along a row if Cursor Moves is Right).

For example, to list the first ten square numbers in column F: put the cursor on F1, choose ++k-tools++ ++k-5++, then ++k-1++ (Expression) and type ++k-x++ ++k-sq++ ++k-exe++; Variable X, Start 1, End 10 and Increment 1 are already set. Choose ++k-7++ (Execute).

<div class="shot-row" markdown>
<figure class="shot" markdown>
![The Expression box over the sheet, holding x+1, selected](../assets/shots/sheet-seq-prompt.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span"><span class="keys"><kbd class="key-k-tools">TOOLS</kbd></span> <span class="keys"><kbd class="key-k-5">5</kbd></span> <span class="keys"><kbd class="key-k-1">1</kbd></span>: the old expression is selected.</figcaption>
</figure>
<figure class="shot" markdown>
![Sequence: Expression x^2, Variable X, Start 1, End 10, Increment 1, 1st Cell F1, Execute](../assets/shots/sheet-seq-menu.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">Ready to fill F1 to F10.</figcaption>
</figure>
</div>

<figure class="shot" markdown>
![Column F holds 1, 4, 9, 16, 25, 36 in rows 1 to 6 (and continues to 100 in row 10)](../assets/shots/sheet-seq-done.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">After Execute.</figcaption>
</figure>

<div class="shot-row" markdown>
<figure class="shot" markdown>
![The Edit menu: Fill down, Fill right, Copy, Cut, Paste, Sort ascending, Sort descending, Clear, Clear all](../assets/shots/sheet-edit-menu.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">Edit.</figcaption>
</figure>
<figure class="shot" markdown>
![Setup: Auto Recalculation On, Cursor Moves Down](../assets/shots/sheet-setup.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">Setup.</figcaption>
</figure>
</div>

### Lists, matrices and vectors

**Store to List** copies the selected column into a list (it asks for the list number, 1 to 26), ready for the [Statistics](statistics.md) tool or the list functions of the [Calculator](calculator.md#lists). **Store to Matrix** and **Store to Vector** do the same for a block of cells. **Recall** copies a list, matrix or vector into the sheet, starting at the cursor (a list goes down a column, or along a row if Cursor Moves is Right). For example, select D1:D6 and choose ++k-tools++ ++k-7++ ++k-1++, then ++k-3++ ++k-exe++: the six means are now List 3 (check in [Data](data.md)).

<figure class="shot" markdown>
![The Store / Recall menu: Store to List, Store to Matrix, Store to Vector, Recall List, Recall Matrix, Recall Vector](../assets/shots/sheet-store.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span"><span class="keys"><kbd class="key-k-tools">TOOLS</kbd></span> <span class="keys"><kbd class="key-k-7">7</kbd></span>: Store / Recall.</figcaption>
</figure>

### Files and CSV

You can keep several sheets. The open sheet's name is on the **File** item (++k-tools++ ++k-0++); the first is SHEET1.

- **New** puts the open sheet away and starts a blank one (SHEET2, SHEET3, …).
- **Open** lists your other sheets; choosing one puts the open sheet away and opens it.
- **Save as** gives the open sheet a new name: up to 12 letters and digits (type letters with ++k-alpha++).
- **Delete** lists the other sheets; the one you choose is deleted.

Sheets are kept with the rest of the app's data; nothing needs saving by hand.

**Import CSV** opens your phone's file picker. The file you choose becomes a new sheet named after it, and the open sheet is kept. Numbers become numbers, fields starting with `=` become formulas, and anything else becomes a label. Commas or semicolons both work as separators.

**Export CSV** saves the open sheet as a `.csv` file wherever you choose (Downloads, Drive, …), ready for Excel, Google Sheets or another app. Formulas are written as their values.

Riemann never sees your other files: the phone's picker shows them, and only the file you choose is read or written. No storage permission is needed.

<figure class="shot" markdown>
![The File menu: New, Open, Save as, Delete, Import CSV, Export CSV; the title reads File: SHEET1](../assets/shots/sheet-file.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span"><span class="keys"><kbd class="key-k-tools">TOOLS</kbd></span> <span class="keys"><kbd class="key-k-0">0</kbd></span>: File.</figcaption>
</figure>

## Tips

- If a formula shows **ERROR**, a cell it uses is empty or holds text, or the formula divides by zero; ++k-ok++ on the cell shows the formula to fix.
- Turn **Auto Recalculation** off in Setup for very large sheets, and use **Recalculate** when you want new values.
- A cell shows a shortened value (67.666…); the top line shows what is in the selected cell (a formula's text). For the full value, use the Results tab or store the column to a list.
