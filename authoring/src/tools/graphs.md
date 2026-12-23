---
title: "Graphing calculator: plot, trace and solve graphs"
description: How to graph functions in Riemann, then trace, zoom, set the view window, find roots, maxima, minima, intersections and integrals, use the table of values and change parameters with sliders.
---

# Graphs

Graphs draws up to 20 functions: y = f(x), polar r = f(θ), parametric curves, x = f(y) and inequalities. Open it with {{HOME}} {{2}}. It has three tabs, **Functions**, **Graph** and **Table**; switch with {{TABL}} {{TABR}}. Screenshots on this page use the **Ivory** finish.

## Enter functions

On the **Functions** tab, select a line (y1, y2, …) with {{UP}} {{DOWN}} and just start typing; {{x}} types x. Press {{=}} to save the line and move to the next one.

For example: {{x}} {{POW}} {{3}} {{RIGHT}} {{−}} {{3}} {{x}} {{+}} {{1}} {{=}} for $y_1=x^3-3x+1$, then {{x}} {{+}} {{1}} {{=}} for $y_2=x+1$.

@shot graphs-functions | Functions tab: y1 = x³ − 3x + 1 and y2 = x + 1, with empty lines y3 to y8 below | The Functions tab.

- {{OK}} on a line switches the graph on or off (the coloured square is filled when it is on).
- {{LEFT}} or {{RIGHT}} edits the selected line; {{DEL}} clears it; {{AC}} clears all functions (after asking).
- A function that isn't finished, such as x+, is not taken: **Syntax error** appears and the line stays open. {{AC}} closes the message so you can fix it, and {{BACK}} leaves the line as it was.
- {{TOOLS}} on a line chooses its **type**: y=, r= (polar), Parametric, x=, y>, y<, y≥, y≤, plus **Template** (ready-made functions) and **Line style** (normal, thick, dashed, dotted).
- {{CATALOG}} and {{VARIABLE}} work while typing, so you can use any function or stored value.

@shot graphs-type | The Function type menu: y=, r=, Parametric, x=, y>, y<, y≥, y≤, Template, Line style | {{TOOLS}} on a function line.

## Draw the graph

Press {{=}} on the Functions tab (or {{TABR}}) to draw the graphs.

@shot graphs-graph | Graph of y = x³ − 3x + 1 (blue) and y = x + 1 (red) on axes from −4 to 4 | The Graph tab.

On the Graph tab:

- {{UP}} {{DOWN}} {{LEFT}} {{RIGHT}} scroll the view.
- {{+}} zooms in and {{−}} zooms out.
- {{PGDN}} shows the graph full screen; {{PGUP}} or {{BACK}} leaves full screen.
- {{BACK}} returns to the Functions tab.
- You can also drag to pan and pinch to zoom with your fingers. On a computer, the mouse wheel zooms in and out around the pointer.

## Trace

Press {{OK}} on the Graph tab to start tracing. {{LEFT}} {{RIGHT}} move along the curve and the coordinates show at the bottom; {{UP}} {{DOWN}} jump to the next graph. Type a number to jump straight to that x. {{OK}} or {{BACK}} stops tracing.

@row
@shot graphs-trace | Tracing y1: the cursor on the blue curve at x = 0.09869451697, y = 0.7048777937 | Tracing y1.
@shot graphs-trace-other | The trace cursor moved to y2 at the same x: y = 1.098694517 | {{UP}} moves to y2.
@endrow

## The Graph menu

{{TOOLS}} on the Graph tab opens the **Graph** menu:

@shot graphs-menu | The Graph menu: Trace, Solve, Zoom, View Window, Sketch, Colour, Full screen, Modify, Table with Graph, Show V-Win | {{TOOLS}} on the Graph tab (page 1 of 2).

| Item | What it does |
|---|---|
| Trace | the same as {{OK}} |
| Solve | roots, maximum, minimum, intersection, y-intercept, ∫dx, x-Cal, y-Cal (below) |
| Zoom | In, Out, Auto, Standard, Trigonometric, Initial, Square, Box, Integer, Previous; Round and Factor on page 2 |
| View Window | set Xmin, Xmax, Xscale, Ymin, Ymax, Yscale, Tmin, Tmax |
| Sketch | draw a tangent, normal, inverse, point, line, circle, vertical or horizontal line on the graph |
| Colour | change a graph's colour |
| Full screen | hide the tabs |
| Modify | change the letters in your functions with the arrow keys (below) |
| Table with Graph | show the table under the graph; while you trace, it moves to the row nearest the cursor |
| Show V-Win | show the window settings |
| Derivative | show dy/dx while tracing, and a y′ column beside each y in the table (page 2 of the menu) |
| Spreadsheet data | draw two columns of the Spreadsheet as points (below; page 2) |

### Zoom and View Window

{{TOOLS}} {{3}} opens **Zoom**. **Auto** fits the y-range to your graphs; **Standard** is −10 to 10; **Trigonometric** suits sin and cos in the current angle unit; **Square** makes circles look round; **Box** zooms to a box you mark with the cursor; **Previous** goes back. On page 2, **Round** makes each step of the cursor a round number (such as 0.05), so tracing lands on values like x = 0.25, and **Factor** sets how much **In** and **Out** zoom, separately for x and y (2 at first).

@shot graphs-zoom | The Zoom menu: In, Out, Auto, Standard, Trigonometric, Initial, Square, Box, Integer, Previous | {{TOOLS}} {{3}}: Zoom.

{{TOOLS}} {{4}} opens **View Window**. Choose a value with its number key: a box opens with the current value selected. Type the new value to replace it and press {{OK}}; the next value is then selected. To edit the old value instead, press {{LEFT}} or {{RIGHT}} first; {{DEL}} clears it. {{AC}} clears the box, and a second {{AC}} (or {{BACK}}) closes it without a change.

@row
@shot graphs-window | View Window: Xmin, Xmax, Xscale, Ymin, Ymax, Yscale, Tmin, Tmax with their values | View Window.
@shot graphs-window-prompt | Editing Xmin: the box shows the old value, selected | The old value is selected: typing replaces it.
@endrow

## Solve: roots, turning points, intersections and areas

{{TOOLS}} {{2}} opens **Solve**:

@shot graphs-solve-menu | The Solve menu: Root, Maximum, Minimum, Intersection, y-Intercept, ∫dx, x-Cal, y-Cal | {{TOOLS}} {{2}}: Solve.

When more than one graph is on, Riemann asks you to **choose a graph**: {{LEFT}} {{RIGHT}} (or {{UP}} {{DOWN}}) pick one, {{OK}} confirms. All the answers in the current view are then marked; {{LEFT}} {{RIGHT}} step through them, and the counter (for example **Root 1/3**) shows how many there are.

@row
@shot graphs-choose | Root: choose a graph, then OK | Choose a graph.
@shot graphs-root | The three roots of y1 are marked; the first is x = −1.879385242, y = 0 (Root 1/3) | {{TOOLS}} {{2}} {{1}}: the roots of y1.
@endrow

@row
@shot graphs-maximum | Maximum of y1: x = −1, y = 3 | {{TOOLS}} {{2}} {{2}}: Maximum (−1, 3).
@shot graphs-intersection | Intersections of y1 and y2 marked; the first is x = −2, y = −1 (Intersection 1/3) | {{TOOLS}} {{2}} {{4}}: Intersection. With two graphs on, there is no need to choose.
@endrow

**∫dx** finds the area under a graph between two limits. After choosing the graph, move the cursor to the lower limit and press {{OK}}, then the upper limit and {{OK}}. Or type the limits: start typing a number and a box opens.

@row
@shot graphs-integral-lower | ∫dx: the cursor on y1 with the prompt ∫ lower limit, OK or type | Set the lower limit (here typed as 0).
@shot graphs-integral | The area under y1 from 0 to 1 is shaded; the result is ∫dx = −0.25 (0 to 1) | The result: $\int_0^1 (x^3-3x+1)\,dx=-0.25$.
@endrow

The integral is signed: area below the x-axis counts as negative. **x-Cal** finds x for a y you type, and **y-Cal** finds y for an x you type.

## Table of values

{{TABR}} to the **Table** tab shows x and each graph's values. Move with the arrow keys; the selected value shows in full at the bottom.

@shot graphs-table | Table of x from −2 to 1 with columns y1 and y2; y1(−2) = −1 is shown at the bottom | The Table tab.

{{TOOLS}} on the Table tab sets **Start**, **End** and **Step**, takes the x values from a list instead of a range, draws the table's points on the graph (**Graph points**: off, points or joined), and stores the table to a list. Start, End and Step open with the old value selected, as in View Window.

@shot graphs-table-menu | The Table menu: Start −2, End 2, Step 0.5, x values Range, Graph points Off, Store to List | {{TOOLS}} on the Table tab.

## Parameters: sliders and Modify

Use letters in a function, like $y_1=Ax^2+B$ (type {{ALPHA x}} for A and {{ALPHA FRAC}} for B). Riemann adds a **slider** for each letter under the function. Select a slider with {{DOWN}} and press {{LEFT}} {{RIGHT}} to change the value; the graph follows.

@shot graphs-sliders | Functions tab: y1 = Ax² + B with sliders A = 0.5 and B = −1, each from −5 to 5 | Sliders appear for each letter.

On the Graph tab, **Modify** ({{TOOLS}} {{8}}) does the same while you watch the graph: {{UP}} {{DOWN}} choose the letter, {{LEFT}} {{RIGHT}} step it, and typing a number sets it exactly (after a small one, such as 0.025, the arrow keys take smaller steps). {{OK}} copies the graph, with the letters' current values written in, to the next empty line: keep a fit you like and carry on changing the letters.

@video graphs-modify | Animation: Modify on the graph of y = Ax² + B. Stepping B moves the parabola up and down; stepping A makes it narrower or wider | Modify: stepping B moves the curve up and down, stepping A changes its width.

## Your data on the graph

Two columns of the [Spreadsheet](spreadsheet.md) can be drawn as points, with their error bars, under your functions. In the Spreadsheet, put the cursor in the y column and choose {{TOOLS}} › Statistics › Plot in Graphs. Or, on the Graph tab, choose {{TOOLS}} › Spreadsheet data › Show; the same menu chooses the x and y columns, and **Zoom to the points** fits the window to them. When you change the cells, the graph has the new values the next time you open it.

Now type any function and compare it with the data. With letters in it, **Modify** fits it by hand.

### Example: a half-life

The count rate of a source, measured every 10 s, is 400, 310, 240, 190, 145, 115. Radioactive decay follows $N=Ae^{-Bt}$, with half-life $\ln 2/B$.

1. In the Spreadsheet, type the times 0 to 50 in A and the count rates in B. With the cursor in B, choose {{TOOLS}} › Statistics › Plot in Graphs.
2. On the Functions tab, enter $y_1=Ae^{-Bx}$.
3. On the Graph tab, choose {{TOOLS}} › Modify. Set A to 400, the first reading, then press {{DOWN}} and try values of B: type 0.02, then adjust it with {{RIGHT}}. At about 0.025 the curve passes through the points.
4. The half-life is ln 2 ÷ 0.025 = 27.7 s. Check it on the graph: the count rate falls from 400 to 200 in about 28 s.

@tablet graphs-halflife | The six count rates as points falling from 400 to 115 over 50 s, with the curve y1 = Ae^(−Bx) through them; A = 400 and B = 0.025 at the bottom | A decay curve fitted by hand with Modify.

## Tips

- If a graph is not drawn, check that its square is filled (on) and that it is inside the view window; try Zoom › Auto.
- Polar and parametric graphs use the T range (Tmin, Tmax) in View Window.
- The angle unit matters: trig graphs in degrees need a much wider x-range. Use Zoom › Trigonometric.

See the worked examples [Quadratic and turning point](../examples/quadratic-turning-point.md), [Where two curves meet](../examples/intersection-of-curves.md) and [Area under a curve](../examples/area-under-curve.md).
