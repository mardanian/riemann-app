---
title: "3D graphing calculator: surfaces, planes and lines"
description: Draw up to four surfaces z = f(x, y) in Riemann's 3D Graphs, rotate and zoom them, trace values, draw cross sections, and use templates for spheres, planes, lines, cylinders and cones, including the line where two planes meet.
---

# 3D Graphs

3D Graphs draws up to four surfaces $z = f(x, y)$ as wireframes that you can turn and zoom, plus spheres, planes, lines, cylinders and cones from templates. Open it with {{HOME}} {{x}} (badge A). Screenshots on this page use the **Forest** finish.

There are two tabs, **Functions** and **Graph**; switch with {{TABL}} {{TABR}}, or press {{=}} on Functions to draw.

## Enter a surface

Select a line z1 to z4 with {{UP}} {{DOWN}} and start typing. {{x}} types x and {{ALPHA −}} types y (the blue Y on the minus key). Press {{=}} to store it. {{LEFT}} {{RIGHT}} on a line switch that surface off or on.

For the saddle $z = x^2 - y^2$: {{x}} {{SQ}} {{−}} {{ALPHA −}} {{SQ}} {{=}}.

@row
@shot g3d-typing | Typing z1 = x² − Y² in the input box | Typing the saddle; {{ALPHA −}} is y.
@shot g3d-functions | Functions tab: z1 = x² − y², z2 to z4 empty | The Functions tab.
@endrow

Press {{=}} to draw it:

@shot g3d-saddle | The saddle surface z = x² − y² drawn as a blue wireframe with x, y and z axes | $z = x^2 - y^2$: a saddle, a minimum along x and a maximum along y.

## Turn and zoom

- {{LEFT}} {{RIGHT}} {{UP}} {{DOWN}} turn the graph by 15° at a time; or drag with a finger.
- {{+}} zooms in and {{−}} zooms out; or pinch, or turn the mouse wheel.
- {{TOOLS}} › **Reset view** goes back to the starting view.

@video g3d-rotate | Animation: the saddle surface turning on the screen as the arrow keys rotate it, first around the vertical axis, then tilting, then around again | The arrow keys turn the view 15° at a time.

## The TOOLS menu

@shot g3d-menu | The 3D Graphs menu: Range…, Reset view, Grid density…, Template…, Cross section…, Intersection, Trace, View settings… | {{TOOLS}}.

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

@row
@shot g3d-grid | Grid density: 12, 18, 24, 36 and 48 (current) lines | Grid density.
@shot g3d-view | View settings: 3D Axes On, Box Off, 3D Label On | View settings.
@endrow

### Trace

**Trace** puts a point on the surface: {{LEFT}} {{RIGHT}} move it in x, {{UP}} {{DOWN}} in y, and the bottom line shows x, y and z. {{BACK}} stops tracing.

@shot g3d-trace | Tracing the saddle: x = 0.6666666667, y = 0, z = 0.4444444444 | Trace: at $x=\frac23$, $y=0$, $z=\frac49$.

### Cross sections and level curves

**Cross section…** › **Cross Z** cuts the surface with a horizontal plane and draws the cut in purple; {{UP}} {{DOWN}} move the plane. **Cross X** and **Cross Y** cut with vertical planes, **Position…** types the value, and **Off** removes it.

@row
@shot g3d-cross0 | Cross z = 0 on the saddle: two purple lines crossing at the origin | z = 0: the lines $y = \pm x$.
@shot g3d-cross27 | Cross z = 2.7: two purple curves on either side | z = 2.7: a hyperbola $x^2 - y^2 = 2.7$.
@endrow

Each cut $x^2 - y^2 = c$ is a level curve of the function: a pair of lines at $c = 0$ and hyperbolas otherwise, which is why the origin is a saddle point and not a maximum or minimum.

## Templates

**Template…** puts a ready-made object on the selected line and asks for its numbers one by one:

@shot g3d-template | Template menu: Sphere (centre, radius), Plane aX+bY+cZ+d=0, Plane (point, normal), Line (point, direction), Line through 2 points, Cylinder, Cone | {{TOOLS}} › Template.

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

1. On z2, choose {{TOOLS}} {{4}} {{2}} (Plane aX+bY+cZ+d=0) and type a, b, c and d, each followed by {{=}}: {{1}}, {{1}}, {{1}}, {{−}} {{6}}.
2. On z3, the same with {{2}}, {{−}} {{1}}, {{1}}, {{−}} {{3}}.
3. Switch z1 off with {{LEFT}}, press {{=}}, then {{TOOLS}} {{6}} (Intersection).

@row
@shot g3d-plane-prompt | A box titled a for the plane's first coefficient | Each number has its own box.
@shot g3d-planes | Functions: z1 off, Plane x+y+z−6=0, Plane 2x−y+z−3=0 | The two planes.
@endrow

@shot g3d-intersection | The two planes, red and green, with their line of intersection in purple; the bottom line reads 2&3: (1.714285714, 2.357142857, 1.928571429) + t(2, 1, −3) | The line of intersection, as a point and a direction.

The direction is the cross product of the normals, $(1,1,1)\times(2,-1,1) = (2, 1, -3)$, and the point $(\frac{12}{7}, \frac{33}{14}, \frac{27}{14})$ lies on both planes. Your textbook may give a different point, such as (3, 3, 0): any point on the line is correct.

Intersection works for two planes, two lines, or a line and a plane. Parallel objects give **NOT FOUND**, and identical ones **COINCIDENT**. The result stays on screen until you change the objects or leave the graph.
