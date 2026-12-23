---
title: "Python on your phone: write, run and plot programs offline"
description: "Riemann's Python tool: an editor with syntax colouring, a shell, files, input(), turtle graphics, matplotlib.pyplot-style plots and pixel drawing with lcdplot, with example programs for Newton–Raphson, a Monte Carlo estimate of π, a random walk, a Koch snowflake and the Mandelbrot set."
---

# Python

Riemann includes a Python programming environment based on [MicroPython](https://micropython.org/), a compact implementation of the Python 3 language. Write a program in the editor, run it, see its output in the shell, and draw with turtle graphics, plots or single pixels. Open it with ++k-home++ ++k-frac++ (badge B). Screenshots on this page use the **Graphite** finish.

Python is the one tool that uses your phone's own keyboard instead of the calculator keys. Above it is a bar of symbols that are slow to reach on a phone keyboard: **HOME** (back to the Home screen), **HELP** (this page, in the app), `:` `(` `)` `[` `]` `=` `"` `#`, undo and redo (in the editor), a tab key (→|) for indentation, and ▲ ▼ to move between lines.

There are four tabs along the bottom of the display, **Editor**, **Shell**, **Files** and **Graph**: tap one to switch.

## The editor

The editor shows the open file with line numbers and syntax colouring: keywords, strings, numbers and comments each have their own colour. Type with the phone keyboard. Pressing Enter keeps the indentation of the line above, and adds four spaces after a line that ends in `:`; Backspace takes four away again. On a tablet it is the tablet's own keyboard too, with the row of symbols above it, and with the tablet on its side the code gets smaller while the keyboard is up so more of it stays in view. With a computer keyboard (on a Mac, or a tablet with a keyboard attached), type into the editor directly. Tab indents (every selected line, if there is a selection) and ⇧Tab takes the indent back; F5 runs the file; Ctrl+C stops a running program. Ctrl+Tab goes to the next tool and Ctrl+⇧Tab to the one before. All the shortcuts are on [Computer keyboard](../getting-started/keyboard.md).

<figure class="shot" markdown>
![The editor with montecarlo.py: lines 8 to 23 of a program using random.random, an if/else inside a for loop, print and plt.scatter; the file name at the bottom left and [Run] at the bottom right](../assets/shots/py-editor.webp){ width="720" height="783" loading=lazy }
<figcaption markdown="span">The editor. Tap **[Run]** to run the file.</figcaption>
</figure>

Tap **[Run]** to save and run the program. Output goes to the Shell tab; if the program draws anything, the Graph tab opens when it finishes. Files are saved as you type.

## Example: a Monte Carlo estimate of π

Throw random points at the unit square; the fraction that land inside the quarter circle $x^2+y^2\le1$ is about $\frac{\pi}{4}$.

```python
# Estimate pi by throwing random points at a square
import random
import matplotlib.pyplot as plt

n = 2000
inside = 0
xi, yi, xo, yo = [], [], [], []
for i in range(n):
    x = random.random()
    y = random.random()
    if x * x + y * y <= 1:
        inside += 1
        xi.append(x); yi.append(y)
    else:
        xo.append(x); yo.append(y)

print("points inside:", inside, "of", n)
print("pi is about", 4 * inside / n)
plt.scatter(xi, yi, color="red")
plt.scatter(xo, yo, color="blue")
plt.axis([0, 1, 0, 1])
plt.show()
```

<figure class="shot" markdown>
![Scatter plot: red crosses inside the quarter circle, blue crosses in the top right corner outside it](../assets/shots/py-mc-graph.webp){ width="720" height="373" loading=lazy }
<figcaption markdown="span">The Graph tab after the run. The drawing area is twice as wide as it is tall, so the quarter circle looks stretched.</figcaption>
</figure>

**[Back]** under the graph returns to the shell, which shows the printed output:

<figure class="shot" markdown>
![Shell: === RUN montecarlo.py ===, points inside: 1580 of 2000, pi is about 3.16](../assets/shots/py-mc-shell.webp){ width="720" height="340" loading=lazy }
<figcaption markdown="span">One run's estimate. Your numbers will differ: the points are random.</figcaption>
</figure>

With 2000 points the estimate is usually within about 0.07 of π (its standard error is $4\sqrt{p(1-p)/n} \approx 0.037$ with $p = \frac{\pi}{4}$). Try n = 20000 to see it settle down.

## The shell

The Shell tab runs single lines of Python, like a scratch pad: type after `>>>` and press Enter, and the value of an expression is printed. Variables and functions from the last program are still there, so you can inspect them after a run. `_` is the last value. ▲ ▼ on the symbol bar step through the lines you typed before. **[Clear]** empties the shell.

Type `clear` to empty the Shell; variables stay. Python opens on the tab you left, with a line you had not finished still there.

<figure class="shot" markdown>
![Shell: after the Monte Carlo run: [n*n for n in range(1, 11)] gives the first ten squares, sum(_) gives 385, math.factorial(20) gives 2432902008176640000, and 1/0 gives a red Traceback ending ZeroDivisionError: divide by zero](../assets/shots/py-shell.webp){ width="720" height="783" loading=lazy }
<figcaption markdown="span">Lines typed in the shell. Whole numbers can be as large as you like.</figcaption>
</figure>

Errors are shown in red with a traceback: the file, the line number and the kind of error.

## input()

A program that calls `input()` waits for you: the status line shows **Waiting for input**, and what you type in the shell, ended with Enter, is returned to the program.

```python
# Newton-Raphson: square roots
a = float(input("Square root of? "))
x = a
for i in range(1, 7):
    x = x - (x * x - a) / (2 * x)
    print(i, x)
print("check:", x * x)
```

<div class="shot-row" markdown>
<figure class="shot" markdown>
![Shell: === RUN newton.py ===, Square root of? with the cursor waiting](../assets/shots/py-input.webp){ width="720" height="783" loading=lazy }
<figcaption markdown="span">The program waits at input().</figcaption>
</figure>
<figure class="shot" markdown>
![After typing 2: the iterates 1.5, 1.4166666666666667, 1.4142156862745099, 1.4142135623746899, 1.4142135623730951, 1.414213562373095, and check: 1.9999999999999996](../assets/shots/py-newton.webp){ width="720" height="783" loading=lazy }
<figcaption markdown="span">Newton–Raphson converging to √2.</figcaption>
</figure>
</div>

The number of correct digits roughly doubles at each step, as expected for Newton–Raphson. The check is not exactly 2 because computers store decimals in binary, to about 16 significant figures.

## Files

The Files tab lists your programs with their lengths. Tap a file to select it and tap it again to open it in the editor. **[New]** makes a new file, **[Rename]** renames the selected one and **[Delete]** deletes it (after asking). Names are letters, digits and `_`, ending in `.py`. A program can `import` another of your files by name, so you can keep useful functions in one file.

**[More…]** moves programs in and out of the app through your phone's file picker. **Import .py file** reads a `.py` file you choose (from Downloads, Drive, …) into a new file and opens it; its name is kept, with any characters other than letters, digits and `_` changed to `_`. **Export** saves the selected file wherever you choose, to keep, share or run on a computer. Only the file you choose is read or written, and no storage permission is needed.

Riemann comes with example programs to run and change: **fourier.py** (a square wave from its Fourier series), **taylor.py** (Taylor polynomials of sin x), **euler_rk4.py** (Euler's method against Runge–Kutta), **projectile.py** (with and without air resistance), **binomial.py** (the normal approximation to the binomial), **sir.py** (the SIR epidemic model), **logistic.py** (period doubling in the logistic map), **lorenz.py** (the Lorenz attractor) and **mandelbrot.py**, along with the small circle_area.py, primes.py and dice.py.

<figure class="shot" markdown>
![Files: circle_area.py, primes.py, dice.py, fourier.py, taylor.py, euler_rk4.py, projectile.py, binomial.py, sir.py, logistic.py, lorenz.py, mandelbrot.py, each with its number of lines; [New] [Rename] [Delete] and [More…] at the bottom](../assets/shots/py-files.webp){ width="360" height="776" loading=lazy }
<figcaption markdown="span">The Files tab.</figcaption>
</figure>

## Drawing

Three modules draw on the Graph tab. Each program starts with a clean drawing.

### Plots: matplotlib.pyplot

`import matplotlib.pyplot as plt` gives a subset of the familiar plotting functions: `plot(x, y)`, `scatter(x, y)`, `bar(x, heights)`, `hist(data)`, `arrow(x, y, dx, dy)`, `text(x, y, "label")`, `axis([xmin, xmax, ymin, ymax])` (or `axis("off")`), `grid(True)` and `show()`. Colours can be given as `color="red"` or as a format letter such as `"b"`, `"r"`, `"g"`, `"k"`.

| Function | What it draws |
|---|---|
| `plot([x,] y[, fmt])` | a line through the points; with only `y`, x is 0, 1, 2, …; two numbers instead of lists plot one point |
| `scatter(x, y)` | the points, unjoined |
| `bar(x, heights[, width])` | a bar at each x (width 0.8 unless given) |
| `hist(data[, bins])` | a histogram: `bins` is a number of equal bins (10 unless given) or a list of bin edges |
| `arrow(x, y, dx, dy)` | an arrow from (x, y) by (dx, dy); `head_width=` and `head_length=` size the head |
| `text(x, y, s)` | text at (x, y) |
| `axis([xmin, xmax, ymin, ymax])` | the window; `axis("off")` hides the axes, `axis("auto")` fits the data again |
| `grid(True)` | grid lines (`grid()` alone switches them on and off) |
| `show()` | shows the plot (the end of the program does the same) |

Colours: `color=` (or `c=`) takes `"blue"`, `"red"`, `"green"`, `"magenta"`, `"black"`, `"cyan"`, `"yellow"` or `"white"`, or their first letters (`"k"` for black); a format string such as `"ro"` or `"b-"` works too. Without a colour, each new series takes the next colour in turn.

A random walk of 200 steps of ±1:

```python
import random
import matplotlib.pyplot as plt

pos = 0
xs, ys = [0], [0]
for step in range(1, 201):
    pos += random.choice([-1, 1])
    xs.append(step)
    ys.append(pos)
print("final position:", pos)
print("furthest from 0:", max(abs(p) for p in ys))
plt.plot(xs, ys, "b")
plt.grid(True)
plt.text(5, max(ys), "random walk")
plt.show()
```

<div class="shot-row" markdown>
<figure class="shot" markdown>
![A blue random-walk line from 0 to 200 steps, wandering up and down, with grid lines](../assets/shots/py-walk.webp){ width="720" height="373" loading=lazy }
<figcaption markdown="span">One random walk.</figcaption>
</figure>
<figure class="shot" markdown>
![Shell: final position: -6, furthest from 0: 14](../assets/shots/py-walk-shell.webp){ width="720" height="340" loading=lazy }
<figcaption markdown="span">Its printed summary.</figcaption>
</figure>
</div>

For a walk of n steps, the final position has mean 0 and standard deviation $\sqrt{n}$, about 14 for 200 steps: run it several times and compare.

### Turtle graphics

`import turtle` gives turtle graphics: `forward`, `backward`, `left`, `right`, `goto`, `penup`, `pendown`, `pencolor`, `pensize`, `circle`, `dot`, `write`, `setheading`, `home`, `position`, `heading`, `hideturtle` and more. The turtle starts at (0, 0) in the middle of the screen, facing right; the screen runs from about −192 to 192 across and −96 to 96 up.

A Koch snowflake, drawn by a recursive function:

```python
import turtle

def koch(length, depth):
    if depth == 0:
        turtle.forward(length)
    else:
        for angle in (60, -120, 60, 0):
            koch(length / 3, depth - 1)
            turtle.left(angle)

turtle.speed(0)
turtle.penup()
turtle.goto(-75, 43)
turtle.pendown()
for side in range(3):
    koch(150, 3)
    turtle.right(120)
turtle.hideturtle()
```

<figure class="anim" markdown>
<video autoplay loop muted playsinline preload="metadata" width="720" height="874" poster="../../assets/video/py-run-poster.webp" aria-label="Animation: on the Files tab koch.py is tapped twice to open it in the editor, [Run] is tapped, the Graph tab shows the Koch snowflake, and [Back] returns to the shell"><source src="../assets/video/py-run.mp4" type="video/mp4"></video>
<img class="rm-poster" src="../assets/video/py-run-poster.webp" alt="Animation: on the Files tab koch.py is tapped twice to open it in the editor, [Run] is tapped, the Graph tab shows the Koch snowflake, and [Back] returns to the shell" width="720" height="874" loading="lazy">
<figcaption markdown="span">Open a file, run it, see the drawing, and go back to the shell.</figcaption>
</figure>

<figure class="shot" markdown>
![A Koch snowflake of depth 3 drawn in black](../assets/shots/py-koch.webp){ width="720" height="373" loading=lazy }
<figcaption markdown="span">The Koch snowflake. Each level multiplies the perimeter by $\frac43$.</figcaption>
</figure>


All the turtle functions (the short names are aliases):

| Function | What it does |
|---|---|
| `forward(d)` `fd` · `backward(d)` `back` `bk` | move d units, drawing if the pen is down |
| `left(a)` `lt` · `right(a)` `rt` | turn a degrees |
| `goto(x, y)` `setpos` `setposition` · `setx(x)` · `sety(y)` | move to a point |
| `setheading(a)` `seth` · `home()` | face a direction (0 is right, 90 up); back to (0, 0) facing right |
| `penup()` `pu` `up` · `pendown()` `pd` `down` · `isdown()` | lift or lower the pen |
| `pencolor(c)` `color` · `pensize(w)` `width` | colour (a name such as "red", or (r, g, b) with each from 0 to 1) and line width (up to 5); with no argument they return the current value |
| `circle(r[, extent])` | a circle of radius r, or an arc of `extent` degrees, turning left |
| `dot([size][, colour])` · `write(text)` | a filled dot; text at the turtle |
| `position()` `pos` · `xcor()` · `ycor()` · `heading()` | where the turtle is and which way it faces |
| `distance(x, y)` · `towards(x, y)` | the distance to a point, and the heading that faces it |
| `hideturtle()` `ht` · `showturtle()` `st` · `isvisible()` | hide or show the turtle |
| `clear()` · `reset()` | clear the drawing; `reset` also sends the turtle home |
| `done()` `mainloop()` | show the drawing now (the end of the program does the same) |
| `speed(n)` · `shape(name)` | accepted so programs written for desktop Python run; drawing is always instant |

### Pixels: lcdplot

`from lcdplot import *` draws single pixels on a 384 × 192 screen, with (0, 0) at the top left: `set_pixel(x, y, color)`, `get_pixel(x, y)`, `draw_string(x, y, "text", color, size)` (size `"small"`, `"medium"` or `"large"`), `clear_screen()` and `show_screen()`. Colours are (red, green, blue) tuples from 0 to 255.

The Mandelbrot set, using Python's complex numbers:

```python
from lcdplot import *

clear_screen()
for px in range(0, 384, 2):
    for py in range(0, 192, 2):
        c = complex(-2.2 + px * 3.0 / 384, -0.75 + py * 1.5 / 192)
        z = 0
        n = 0
        while abs(z) <= 2 and n < 30:
            z = z * z + c
            n += 1
        if n == 30:
            set_pixel(px, py, (0, 0, 0))
            set_pixel(px + 1, py, (0, 0, 0))
            set_pixel(px, py + 1, (0, 0, 0))
            set_pixel(px + 1, py + 1, (0, 0, 0))
        elif n > 4:
            set_pixel(px, py, (40, 90, 200))
draw_string(4, 4, "Mandelbrot", (200, 0, 0), "small")
show_screen()
```

<figure class="shot" markdown>
![The Mandelbrot set in black on the pixel screen, with a blue halo of points that escape slowly, and the label Mandelbrot in red](../assets/shots/py-mandel.webp){ width="720" height="373" loading=lazy }
<figcaption markdown="span">The Mandelbrot set: the points c for which $z \mapsto z^2 + c$ stays bounded.</figcaption>
</figure>

## The Spreadsheet

`import sheet` lets a program use the cells of the open [Spreadsheet](spreadsheet.md).

| Call | What it does |
|---|---|
| `sheet.read("B2")` | the cell's number or text; `None` if it is empty |
| `sheet.read("B2:B6")` | a list; for several rows and columns, a list of rows |
| `sheet.read("B")` | the whole column, down to its last value; a heading works too: `sheet.read("T")` |
| `sheet.write("B2", 9.81)` | puts a number, text, or a formula such as `"=A1*2"` in the cell; `None` empties it |
| `sheet.write("C1", [1, 2, 3])` | fills downwards from C1; a list of lists fills rows |
| `sheet.write("C", [1, 2, 3])` | replaces the whole column |
| `sheet.uncertainty("B")` | the ± of each value, 0 where there is none |

Formulas are worked out as the program goes, so it can write a value and read the result. The Spreadsheet itself changes when the program ends, and one ++k-undo++ there takes it all back. A cell with an error, such as a division by zero, raises a `ValueError` when it is read.

### Example: a cooling cup of tea

Newton's law of cooling for tea at 85 °C in a room at 20 °C, one row for each minute:

```python
import sheet
from math import exp

t = list(range(11))
T = [20 + 65 * exp(-0.08 * x) for x in t]
sheet.write("A", t)
sheet.write("B", T)
print("After 10 minutes:", round(T[10], 1))
```

It prints 49.2. The table is now in columns A and B of the Spreadsheet, ready for a chart or for [Graphs](graphs.md#your-data-on-the-graph). The program replaces what was in those two columns; to keep it, start a new sheet first (++k-tools++ › File › New).

## Stopping a program

While a program runs, the status line says **Running…** and **[Stop]** appears. Tap **[Stop]** to interrupt it: the program gets a `KeyboardInterrupt`, and the traceback shows the line it was on. A program that catches the interrupt (a bare `except:` does) is ended half a second later. If you go to Home or another tool while a program runs, Riemann asks first: **Keep running** stays, **Stop and leave** ends the program and goes. A program that runs for more than five minutes without waiting for input is stopped for you.

<div class="shot-row" markdown>
<figure class="shot" markdown>
![The shell with === RUN forever.py === and, at the bottom, [Stop] Running…](../assets/shots/py-running.webp){ width="360" height="657" loading=lazy }
<figcaption markdown="span">A program that never ends: tap [Stop].</figcaption>
</figure>
<figure class="shot" markdown>
![Traceback (most recent call last): File "forever.py", line 4, in module; KeyboardInterrupt](../assets/shots/py-stopped.webp){ width="720" height="340" loading=lazy }
<figcaption markdown="span">After [Stop].</figcaption>
</figure>
</div>

## What is included

The interpreter supports the core Python 3 language: whole numbers of any size, floats, complex numbers, strings and f-strings, lists, tuples, dictionaries and sets, `if`/`while`/`for`, functions (with default and keyword arguments, `*args`, `lambda` and closures), classes and exceptions. The modules `math`, `cmath`, `random`, `collections`, `turtle`, `matplotlib.pyplot`, `lcdplot` and `sheet` are built in.

It is not a full desktop Python: there is no `open()` (programs cannot read or write files), no network, and only the modules above. Some details of error messages and of the standard library differ from desktop Python, as they do in any MicroPython.

<small>Python is a trademark of the Python Software Foundation. MicroPython is copyright Damien P. George and contributors and is used under the MIT licence; see Settings › About Riemann › Licences.</small>
