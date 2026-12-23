---
title: "Graphing calculator: plot, trace and solve graphs"
description: "How to graph functions in Riemann, then trace, zoom, set the view window, find roots, maxima, minima, intersections and integrals, use the table of values and change parameters with sliders."
---

# Graphs

Graphs draws up to 20 functions: y = f(x), polar r = f(θ), parametric curves, x = f(y) and inequalities. Open it with ++k-home++ ++k-2++. It has three tabs, **Functions**, **Graph** and **Table**; switch with ++k-tabl++ ++k-tabr++. Screenshots on this page use the **Ivory** finish.

## Enter functions

On the **Functions** tab, select a line (y1, y2, …) with ++k-up++ ++k-down++ and just start typing; ++k-x++ types x. Press ++k-exe++ to save the line and move to the next one.

For example: ++k-x++ ++k-pow++ ++k-3++ ++k-right++ ++k-sub++ ++k-3++ ++k-x++ ++k-add++ ++k-1++ ++k-exe++ for $y_1=x^3-3x+1$, then ++k-x++ ++k-add++ ++k-1++ ++k-exe++ for $y_2=x+1$.

<figure class="shot" markdown>
![Functions tab: y1 = x³ − 3x + 1 and y2 = x + 1, with empty lines y3 to y8 below](../assets/shots/graphs-functions.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">The Functions tab.</figcaption>
</figure>

- ++k-ok++ on a line switches the graph on or off (the coloured square is filled when it is on).
- ++k-left++ or ++k-right++ edits the selected line; ++k-del++ clears it; ++k-ac++ clears all functions (after asking).
- A function that isn't finished, such as x+, is not taken: **Syntax error** appears and the line stays open. ++k-ac++ closes the message so you can fix it, and ++k-back++ leaves the line as it was.
- ++k-tools++ on a line chooses its **type**: y=, r= (polar), Parametric, x=, y>, y<, y≥, y≤, plus **Template** (ready-made functions) and **Line style** (normal, thick, dashed, dotted).
- ++k-catalog++ and ++k-var++ work while typing, so you can use any function or stored value.

<figure class="shot" markdown>
![The Function type menu: y=, r=, Parametric, x=, y>, y<, y≥, y≤, Template, Line style](../assets/shots/graphs-type.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span"><span class="keys"><kbd class="key-k-tools">TOOLS</kbd></span> on a function line.</figcaption>
</figure>

## Draw the graph

Press ++k-exe++ on the Functions tab (or ++k-tabr++) to draw the graphs.

<figure class="shot" markdown>
![Graph of y = x³ − 3x + 1 (blue) and y = x + 1 (red) on axes from −4 to 4](../assets/shots/graphs-graph.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">The Graph tab.</figcaption>
</figure>

On the Graph tab:

- ++k-up++ ++k-down++ ++k-left++ ++k-right++ scroll the view.
- ++k-add++ zooms in and ++k-sub++ zooms out.
- ++k-pgdn++ shows the graph full screen; ++k-pgup++ or ++k-back++ leaves full screen.
- ++k-back++ returns to the Functions tab.
- You can also drag to pan and pinch to zoom with your fingers. On a computer, the mouse wheel zooms in and out around the pointer.

## Trace

Press ++k-ok++ on the Graph tab to start tracing. ++k-left++ ++k-right++ move along the curve and the coordinates show at the bottom; ++k-up++ ++k-down++ jump to the next graph. Type a number to jump straight to that x. ++k-ok++ or ++k-back++ stops tracing.

<div class="shot-row" markdown>
<figure class="shot" markdown>
![Tracing y1: the cursor on the blue curve at x = 0.09869451697, y = 0.7048777937](../assets/shots/graphs-trace.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">Tracing y1.</figcaption>
</figure>
<figure class="shot" markdown>
![The trace cursor moved to y2 at the same x: y = 1.098694517](../assets/shots/graphs-trace-other.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span"><span class="keys"><kbd class="key-k-up">▲</kbd></span> moves to y2.</figcaption>
</figure>
</div>

## The Graph menu

++k-tools++ on the Graph tab opens the **Graph** menu:

<figure class="shot" markdown>
![The Graph menu: Trace, Solve, Zoom, View Window, Sketch, Colour, Full screen, Modify, Table with Graph, Show V-Win](../assets/shots/graphs-menu.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span"><span class="keys"><kbd class="key-k-tools">TOOLS</kbd></span> on the Graph tab (page 1 of 2).</figcaption>
</figure>

| Item | What it does |
|---|---|
| Trace | the same as ++k-ok++ |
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

++k-tools++ ++k-3++ opens **Zoom**. **Auto** fits the y-range to your graphs; **Standard** is −10 to 10; **Trigonometric** suits sin and cos in the current angle unit; **Square** makes circles look round; **Box** zooms to a box you mark with the cursor; **Previous** goes back. On page 2, **Round** makes each step of the cursor a round number (such as 0.05), so tracing lands on values like x = 0.25, and **Factor** sets how much **In** and **Out** zoom, separately for x and y (2 at first).

<figure class="shot" markdown>
![The Zoom menu: In, Out, Auto, Standard, Trigonometric, Initial, Square, Box, Integer, Previous](../assets/shots/graphs-zoom.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span"><span class="keys"><kbd class="key-k-tools">TOOLS</kbd></span> <span class="keys"><kbd class="key-k-3">3</kbd></span>: Zoom.</figcaption>
</figure>

++k-tools++ ++k-4++ opens **View Window**. Choose a value with its number key: a box opens with the current value selected. Type the new value to replace it and press ++k-ok++; the next value is then selected. To edit the old value instead, press ++k-left++ or ++k-right++ first; ++k-del++ clears it. ++k-ac++ clears the box, and a second ++k-ac++ (or ++k-back++) closes it without a change.

<div class="shot-row" markdown>
<figure class="shot" markdown>
![View Window: Xmin, Xmax, Xscale, Ymin, Ymax, Yscale, Tmin, Tmax with their values](../assets/shots/graphs-window.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">View Window.</figcaption>
</figure>
<figure class="shot" markdown>
![Editing Xmin: the box shows the old value, selected](../assets/shots/graphs-window-prompt.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">The old value is selected: typing replaces it.</figcaption>
</figure>
</div>

## Solve: roots, turning points, intersections and areas

++k-tools++ ++k-2++ opens **Solve**:

<figure class="shot" markdown>
![The Solve menu: Root, Maximum, Minimum, Intersection, y-Intercept, ∫dx, x-Cal, y-Cal](../assets/shots/graphs-solve-menu.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span"><span class="keys"><kbd class="key-k-tools">TOOLS</kbd></span> <span class="keys"><kbd class="key-k-2">2</kbd></span>: Solve.</figcaption>
</figure>

When more than one graph is on, Riemann asks you to **choose a graph**: ++k-left++ ++k-right++ (or ++k-up++ ++k-down++) pick one, ++k-ok++ confirms. All the answers in the current view are then marked; ++k-left++ ++k-right++ step through them, and the counter (for example **Root 1/3**) shows how many there are.

<div class="shot-row" markdown>
<figure class="shot" markdown>
![Root: choose a graph, then OK](../assets/shots/graphs-choose.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">Choose a graph.</figcaption>
</figure>
<figure class="shot" markdown>
![The three roots of y1 are marked; the first is x = −1.879385242, y = 0 (Root 1/3)](../assets/shots/graphs-root.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span"><span class="keys"><kbd class="key-k-tools">TOOLS</kbd></span> <span class="keys"><kbd class="key-k-2">2</kbd></span> <span class="keys"><kbd class="key-k-1">1</kbd></span>: the roots of y1.</figcaption>
</figure>
</div>

<div class="shot-row" markdown>
<figure class="shot" markdown>
![Maximum of y1: x = −1, y = 3](../assets/shots/graphs-maximum.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span"><span class="keys"><kbd class="key-k-tools">TOOLS</kbd></span> <span class="keys"><kbd class="key-k-2">2</kbd></span> <span class="keys"><kbd class="key-k-2">2</kbd></span>: Maximum (−1, 3).</figcaption>
</figure>
<figure class="shot" markdown>
![Intersections of y1 and y2 marked; the first is x = −2, y = −1 (Intersection 1/3)](../assets/shots/graphs-intersection.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span"><span class="keys"><kbd class="key-k-tools">TOOLS</kbd></span> <span class="keys"><kbd class="key-k-2">2</kbd></span> <span class="keys"><kbd class="key-k-4">4</kbd></span>: Intersection. With two graphs on, there is no need to choose.</figcaption>
</figure>
</div>

**∫dx** finds the area under a graph between two limits. After choosing the graph, move the cursor to the lower limit and press ++k-ok++, then the upper limit and ++k-ok++. Or type the limits: start typing a number and a box opens.

<div class="shot-row" markdown>
<figure class="shot" markdown>
![∫dx: the cursor on y1 with the prompt ∫ lower limit, OK or type](../assets/shots/graphs-integral-lower.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">Set the lower limit (here typed as 0).</figcaption>
</figure>
<figure class="shot" markdown>
![The area under y1 from 0 to 1 is shaded; the result is ∫dx = −0.25 (0 to 1)](../assets/shots/graphs-integral.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">The result: $\int_0^1 (x^3-3x+1)\,dx=-0.25$.</figcaption>
</figure>
</div>

The integral is signed: area below the x-axis counts as negative. **x-Cal** finds x for a y you type, and **y-Cal** finds y for an x you type.

## Table of values

++k-tabr++ to the **Table** tab shows x and each graph's values. Move with the arrow keys; the selected value shows in full at the bottom.

<figure class="shot" markdown>
![Table of x from −2 to 1 with columns y1 and y2; y1(−2) = −1 is shown at the bottom](../assets/shots/graphs-table.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">The Table tab.</figcaption>
</figure>

++k-tools++ on the Table tab sets **Start**, **End** and **Step**, takes the x values from a list instead of a range, draws the table's points on the graph (**Graph points**: off, points or joined), and stores the table to a list. Start, End and Step open with the old value selected, as in View Window.

<figure class="shot" markdown>
![The Table menu: Start −2, End 2, Step 0.5, x values Range, Graph points Off, Store to List](../assets/shots/graphs-table-menu.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span"><span class="keys"><kbd class="key-k-tools">TOOLS</kbd></span> on the Table tab.</figcaption>
</figure>

## Parameters: sliders and Modify

Use letters in a function, like $y_1=Ax^2+B$ (type ++k-alpha+k-x++ for A and ++k-alpha+k-frac++ for B). Riemann adds a **slider** for each letter under the function. Select a slider with ++k-down++ and press ++k-left++ ++k-right++ to change the value; the graph follows.

<figure class="shot" markdown>
![Functions tab: y1 = Ax² + B with sliders A = 0.5 and B = −1, each from −5 to 5](../assets/shots/graphs-sliders.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">Sliders appear for each letter.</figcaption>
</figure>

On the Graph tab, **Modify** (++k-tools++ ++k-8++) does the same while you watch the graph: ++k-up++ ++k-down++ choose the letter, ++k-left++ ++k-right++ step it, and typing a number sets it exactly (after a small one, such as 0.025, the arrow keys take smaller steps). ++k-ok++ copies the graph, with the letters' current values written in, to the next empty line: keep a fit you like and carry on changing the letters.

<figure class="anim" markdown>
<video autoplay loop muted playsinline preload="metadata" width="720" height="474" poster="../../assets/video/graphs-modify-poster.webp" aria-label="Animation: Modify on the graph of y = Ax² + B. Stepping B moves the parabola up and down; stepping A makes it narrower or wider"><source src="../assets/video/graphs-modify.mp4" type="video/mp4"></video>
<img class="rm-poster" src="../assets/video/graphs-modify-poster.webp" alt="Animation: Modify on the graph of y = Ax² + B. Stepping B moves the parabola up and down; stepping A makes it narrower or wider" width="720" height="474" loading="lazy">
<figcaption markdown="span">Modify: stepping B moves the curve up and down, stepping A changes its width.</figcaption>
</figure>

## Your data on the graph

Two columns of the [Spreadsheet](spreadsheet.md) can be drawn as points, with their error bars, under your functions. In the Spreadsheet, put the cursor in the y column and choose ++k-tools++ › Statistics › Plot in Graphs. Or, on the Graph tab, choose ++k-tools++ › Spreadsheet data › Show; the same menu chooses the x and y columns, and **Zoom to the points** fits the window to them. When you change the cells, the graph has the new values the next time you open it.

Now type any function and compare it with the data. With letters in it, **Modify** fits it by hand.

### Example: a half-life

The count rate of a source, measured every 10 s, is 400, 310, 240, 190, 145, 115. Radioactive decay follows $N=Ae^{-Bt}$, with half-life $\ln 2/B$.

1. In the Spreadsheet, type the times 0 to 50 in A and the count rates in B. With the cursor in B, choose ++k-tools++ › Statistics › Plot in Graphs.
2. On the Functions tab, enter $y_1=Ae^{-Bx}$.
3. On the Graph tab, choose ++k-tools++ › Modify. Set A to 400, the first reading, then press ++k-down++ and try values of B: type 0.02, then adjust it with ++k-right++. At about 0.025 the curve passes through the points.
4. The half-life is ln 2 ÷ 0.025 = 27.7 s. Check it on the graph: the count rate falls from 400 to 200 in about 28 s.

<figure class="shot tablet" markdown>
![The six count rates as points falling from 400 to 115 over 50 s, with the curve y1 = Ae^(−Bx) through them; A = 400 and B = 0.025 at the bottom](../assets/shots/graphs-halflife.webp){ width="1400" height="875" loading=lazy }
<figcaption markdown="span">A decay curve fitted by hand with Modify.</figcaption>
</figure>

## Tips

- If a graph is not drawn, check that its square is filled (on) and that it is inside the view window; try Zoom › Auto.
- Polar and parametric graphs use the T range (Tmin, Tmax) in View Window.
- The angle unit matters: trig graphs in degrees need a much wider x-range. Use Zoom › Trigonometric.

See the worked examples [Quadratic and turning point](../examples/quadratic-turning-point.md), [Where two curves meet](../examples/intersection-of-curves.md) and [Area under a curve](../examples/area-under-curve.md).
