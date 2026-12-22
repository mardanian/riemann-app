---
title: "3D graphing calculator: surfaces, planes and lines"
description: "Draw up to four surfaces z = f(x, y) in Riemann's 3D Graphs, rotate and zoom them, trace values, draw cross sections, and use templates for spheres, planes, lines, cylinders and cones, including the line where two planes meet."
---

# 3D Graphs

3D Graphs draws up to four surfaces $z = f(x, y)$ as wireframes that you can turn and zoom, plus spheres, planes, lines, cylinders and cones from templates. Open it with ++k-home++ ++k-x++ (badge A). Screenshots on this page use the **Forest** finish.

There are two tabs, **Functions** and **Graph**; switch with ++k-tabl++ ++k-tabr++, or press ++k-exe++ on Functions to draw.

## Enter a surface

Select a line z1 to z4 with ++k-up++ ++k-down++ and start typing. ++k-x++ types x and ++k-alpha+k-sub++ types y (the blue Y on the minus key). Press ++k-exe++ to store it. ++k-left++ ++k-right++ on a line switch that surface off or on.

For the saddle $z = x^2 - y^2$: ++k-x++ ++k-sq++ ++k-sub++ ++k-alpha+k-sub++ ++k-sq++ ++k-exe++.

<div class="shot-row" markdown>
<figure class="shot" markdown>
![Typing z1 = x² − Y² in the input box](../assets/shots/g3d-typing.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">Typing the saddle; <span class="keys"><kbd class="key-k-alpha">ALPHA</kbd><kbd class="key-k-sub">−</kbd></span> is y.</figcaption>
</figure>
<figure class="shot" markdown>
![Functions tab: z1 = x² − y², z2 to z4 empty](../assets/shots/g3d-functions.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">The Functions tab.</figcaption>
</figure>
</div>

Press ++k-exe++ to draw it:

<figure class="shot" markdown>
![The saddle surface z = x² − y² drawn as a blue wireframe with x, y and z axes](../assets/shots/g3d-saddle.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">$z = x^2 - y^2$: a saddle, a minimum along x and a maximum along y.</figcaption>
</figure>

## Turn and zoom

- ++k-left++ ++k-right++ ++k-up++ ++k-down++ turn the graph by 15° at a time; or drag with a finger.
- ++k-add++ zooms in and ++k-sub++ zooms out; or pinch, or turn the mouse wheel.
- ++k-tools++ › **Reset view** goes back to the starting view.

<figure class="anim" markdown>
<video autoplay loop muted playsinline preload="metadata" width="720" height="474" poster="../../assets/video/g3d-rotate-poster.webp" aria-label="Animation: the saddle surface turning on the screen as the arrow keys rotate it, first around the vertical axis, then tilting, then around again"><source src="../assets/video/g3d-rotate.mp4" type="video/mp4"></video>
<img class="rm-poster" src="../assets/video/g3d-rotate-poster.webp" alt="Animation: the saddle surface turning on the screen as the arrow keys rotate it, first around the vertical axis, then tilting, then around again" width="720" height="474" loading="lazy">
<figcaption markdown="span">The arrow keys turn the view 15° at a time.</figcaption>
</figure>

## The TOOLS menu

<figure class="shot" markdown>
![The 3D Graphs menu: Range…, Reset view, Grid density…, Template…, Cross section…, Intersection, Trace, View settings…](../assets/shots/g3d-menu.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span"><span class="keys"><kbd class="key-k-tools">TOOLS</kbd></span>.</figcaption>
</figure>

| Item | What it does |
|---|---|
| Range… | the x and y ranges drawn (z is scaled to fit); each box opens with the current value selected |
| Reset view | the starting angle and zoom |
| Grid density… | 12, 18, 24, 36 or 48 lines across each surface (48 to start with) |
| Template… | a ready-made surface on the selected line (below) |
| Cross section… | cut the graph with a plane x, y or z = constant (below) |
| Intersection | where two lines or planes meet (below) |
| Trace | move a point over a surface and read x, y, z |
| View settings… | 3D Axes, Box and 3D Label on or off |

<div class="shot-row" markdown>
<figure class="shot" markdown>
![Grid density: 12, 18, 24, 36 and 48 (current) lines](../assets/shots/g3d-grid.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">Grid density.</figcaption>
</figure>
<figure class="shot" markdown>
![View settings: 3D Axes On, Box Off, 3D Label On](../assets/shots/g3d-view.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">View settings.</figcaption>
</figure>
</div>

### Trace

**Trace** puts a point on the surface: ++k-left++ ++k-right++ move it in x, ++k-up++ ++k-down++ in y, and the bottom line shows x, y and z. ++k-back++ stops tracing.

<figure class="shot" markdown>
![Tracing the saddle: x = 0.6666666667, y = 0, z = 0.4444444444](../assets/shots/g3d-trace.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">Trace: at $x=\frac23$, $y=0$, $z=\frac49$.</figcaption>
</figure>

### Cross sections and level curves

**Cross section…** › **Cross Z** cuts the surface with a horizontal plane and draws the cut in purple; ++k-up++ ++k-down++ move the plane. **Cross X** and **Cross Y** cut with vertical planes, **Position…** types the value, and **Off** removes it.

<div class="shot-row" markdown>
<figure class="shot" markdown>
![Cross z = 0 on the saddle: two purple lines crossing at the origin](../assets/shots/g3d-cross0.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">z = 0: the lines $y = \pm x$.</figcaption>
</figure>
<figure class="shot" markdown>
![Cross z = 2.7: two purple curves on either side](../assets/shots/g3d-cross27.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">z = 2.7: a hyperbola $x^2 - y^2 = 2.7$.</figcaption>
</figure>
</div>

Each cut $x^2 - y^2 = c$ is a level curve of the function: a pair of lines at $c = 0$ and hyperbolas otherwise, which is why the origin is a saddle point and not a maximum or minimum.

## Templates

**Template…** puts a ready-made object on the selected line and asks for its numbers one by one:

<figure class="shot" markdown>
![Template menu: Sphere (centre, radius), Plane aX+bY+cZ+d=0, Plane (point, normal), Line (point, direction), Line through 2 points, Cylinder, Cone](../assets/shots/g3d-template.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span"><span class="keys"><kbd class="key-k-tools">TOOLS</kbd></span> › Template.</figcaption>
</figure>

| Template | It asks for |
|---|---|
| Sphere | the centre (x, y, z) and the radius |
| Plane aX+bY+cZ+d=0 | a, b, c and d |
| Plane (point, normal) | a point on the plane, then the normal vector (a, b, c) |
| Line (point, direction) | a point on the line, then its direction (a, b, c) |
| Line through 2 points | the two points P1 and P2 |
| Cylinder | the axis direction (1 for x, 2 for y, 3 for z), a point on the axis, the radius, and where it runs from and to along the axis |
| Cone | the axis direction (1, 2 or 3), the apex, the radius of the base and the height |

### Example: where two planes meet

Find the line of intersection of the planes $x + y + z = 6$ and $2x - y + z = 3$.

1. On z2, choose ++k-tools++ ++k-4++ ++k-2++ (Plane aX+bY+cZ+d=0) and type a, b, c and d, each followed by ++k-exe++: ++k-1++, ++k-1++, ++k-1++, ++k-sub++ ++k-6++.
2. On z3, the same with ++k-2++, ++k-sub++ ++k-1++, ++k-1++, ++k-sub++ ++k-3++.
3. Switch z1 off with ++k-left++, press ++k-exe++, then ++k-tools++ ++k-6++ (Intersection).

<div class="shot-row" markdown>
<figure class="shot" markdown>
![A box titled a for the plane's first coefficient](../assets/shots/g3d-plane-prompt.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">Each number has its own box.</figcaption>
</figure>
<figure class="shot" markdown>
![Functions: z1 off, Plane x+y+z−6=0, Plane 2x−y+z−3=0](../assets/shots/g3d-planes.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">The two planes.</figcaption>
</figure>
</div>

<figure class="shot" markdown>
![The two planes, red and green, with their line of intersection in purple; the bottom line reads 2&3: (1.714285714, 2.357142857, 1.928571429) + t(2, 1, −3)](../assets/shots/g3d-intersection.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">The line of intersection, as a point and a direction.</figcaption>
</figure>

The direction is the cross product of the normals, $(1,1,1)\times(2,-1,1) = (2, 1, -3)$, and the point $(\frac{12}{7}, \frac{33}{14}, \frac{27}{14})$ lies on both planes. Your textbook may give a different point, such as (3, 3, 0): any point on the line is correct.

Intersection works for two planes, two lines, or a line and a plane. Parallel objects give **NOT FOUND**, and identical ones **COINCIDENT**. The result stays on screen until you change the objects or leave the graph.
