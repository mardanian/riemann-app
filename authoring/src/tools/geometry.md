---
title: "Geometry: constructions, measurements and transformations"
description: Riemann's Geometry tool: draw points, segments, lines, circles and polygons with your finger, construct perpendicular bisectors, angle bisectors, tangents and intersections, measure lengths, angles and areas, transform shapes, drag points and watch the figure follow.
---

# Geometry

Geometry is dynamic geometry on your phone: build a figure from points, lines and circles, construct new objects from old ones, measure them, and drag a point to see what stays true. Open it from page 2 of Home: {{HOME}} {{EXP}} (badge F). Screenshots on this page use the **Modern Light** finish.

There are three tabs: **Canvas** (the drawing), **Objects** (a list of everything, with coordinates) and **Table** (measurements recorded during an animation).

Geometry is the most touch-driven tool: you tap on the canvas to place and choose objects, drag to move points or pan, and pinch to zoom (on a computer, turn the mouse wheel). The calculator keys choose tools and menus.

## The toolbar

Across the top of the canvas is a toolbar of eight tools; {{LEFT}} {{RIGHT}} choose one (or tap it). The hint line under the canvas says what to tap.

| Tool | Glyph | Taps |
|---|---|---|
| Point | . | tap to place a point |
| Segment | / | two points |
| Line | <> | two points |
| Circle | O | the centre, then a point on the circle |
| Polygon | ^ | the vertices, then the first again to close |
| Angle | < | three points (the middle one is the vertex) |
| Measure | m | tap an object to measure it |
| Move | + | drag a point; drag empty space to pan |

Taps near an existing point use that point; elsewhere they make a new one. Tapped points snap to the grid, so a triangle can have exact coordinates; check them on the Objects tab, where {{OK}} on a point lets you type its coordinates. Points are named A, B, C, … as they are made.

{{UP}} {{DOWN}} select objects one at a time, {{DEL}} deletes the selected object (and anything built on it), and {{UNDO}} takes back the last change.

## The TOOLS menu

@row
@shot geo-menu | The Geometry menu, page 1: Measure…, Draw…, Special shape…, Construct…, Transform…, Undo, Clear all, Fit view, Measurement… | {{TOOLS}} (page 1 of 2).
@shot geo-construct | Construct: Perpendicular bisector, Perpendicular line, Midpoint, Intersection point, Angle bisector, Parallel line, Tangent, Attached angle | {{TOOLS}} {{4}}: Construct.
@endrow

| Menu | Items |
|---|---|
| 1 Measure… | Length, Angle, Area, Perimeter, Coordinates of the selected object |
| 2 Draw… | Ray, Vector, Arc, Semicircle, Text |
| 3 Special shape… | Triangle, Isosceles triangle, Right triangle, Rectangle, Square, Regular n-gon (3 to 12 sides), Function f(x) (a graph) |
| 4 Construct… | Perpendicular bisector (of a segment or two points), Perpendicular line, Midpoint, Intersection point, Angle bisector (of two lines), Parallel line, Tangent (from a point on or outside a circle), Attached angle |
| 5 Transform… | Reflection, Translation (vector), Translation (enter), Rotation, Dilation (enlargement by a scale factor), Point reflection |
| 6 Undo, 7 Clear all, 8 Fit view | as named; Fit view zooms to show every point |
| 9 Measurement… | set a measured value, pin it on the canvas, or add it to the table |
| Page 2 | Style… (colour, line style, fill, hide, lock), Animate… and File… (New figure, Open…, Save as…, Delete…) |

@row
@shot geo-draw | Draw: Ray, Vector, Arc, Semicircle, Text | Draw…
@shot geo-special | Special shape: Triangle, Isosceles triangle, Right triangle, Rectangle, Square, Regular n-gon, Function f(x) | Special shape…
@endrow

### What each item asks you to tap

After choosing an item, tap the objects it asks for, in this order; the hint line under the canvas says which comes next. A line can be a segment, ray, line or a side of a polygon.

| Item | Tap | Then |
|---|---|---|
| Ray | the start point, a point on the ray | |
| Vector | the start point, the end point | |
| Arc | the centre, the start point, the end point | the arc runs anticlockwise |
| Semicircle | one end of the diameter, the other end | |
| Text | where the text goes | type the text |
| Triangle | two base points | a third vertex appears; drag it anywhere |
| Isosceles triangle | two base points | the apex stays on the perpendicular bisector of the base |
| Right triangle | the first point, the right-angle corner | |
| Rectangle | one corner, the opposite corner | |
| Square, Regular n-gon | one corner, the next corner | n-gon: type the number of sides (3 to 12) |
| Function f(x) | | type y = f(x): its graph, which you can construct on |
| Perpendicular bisector, Midpoint | a segment, or two points | |
| Perpendicular line, Parallel line | a point, a line | the line through the point |
| Intersection point | a line or circle, another line or circle | every point where they meet |
| Angle bisector | a line, another line | the bisector through their crossing |
| Tangent | a circle, a point on it or outside it | one tangent, or both from an outside point |
| Attached angle | a line, another line | the angle between them, marked and measured |
| Reflection | an object, the mirror line | |
| Translation (vector) | an object, a vector | |
| Translation (enter) | an object | type the x and y shifts |
| Rotation | an object, the centre | type the angle in degrees (anticlockwise) |
| Dilation | an object, the centre | type the scale factor |
| Point reflection | an object, the centre | a half-turn about the centre |

## Example: the circumcircle of a triangle

Construct the circle through the vertices of the triangle A(3, 2), B(11, 2), C(6, 7), and find its centre and radius.

1. **The triangle.** Clear the canvas ({{TOOLS}} {{7}} {{1}}). Choose the Polygon tool (^) and tap at (3, 2), (11, 2) and (6, 7), then tap A again to close it. The Objects tab confirms the coordinates.
2. **Two perpendicular bisectors.** Choose {{TOOLS}} {{4}} {{1}} (Perpendicular bisector) and tap side AB. Do the same for side AC.

@row
@shot geo-bisector-hint | The triangle ABC with the hint Perpendicular bisector: tap a segment, or two points | Perpendicular bisector: tap a side.
@shot geo-bisectors | The triangle with two perpendicular bisectors: the vertical line through D, the midpoint of AB, and a sloping line through F, the midpoint of AC | Both bisectors.
@endrow

3. **Where they meet.** Choose {{TOOLS}} {{4}} {{4}} (Intersection point) and tap the two bisectors. Their intersection, H, is the circumcentre.
4. **The circle.** Choose the Circle tool (O), tap H, then tap A. The circle passes through B and C as well, and the measurement box shows its radius r, circumference C and area A.

@row
@shot geo-intersection | Intersection H made: H is where the two bisectors cross | {{TOOLS}} {{4}} {{4}}: the intersection.
@shot geo-circumcircle | The red circumcircle through A, B and C, centred at H; r = 4.12, C = 25.9, A = 53.4 | The circumcircle.
@endrow

5. **Measure.** Choose the Measure tool (m) and tap H: H = (7, 3).

@row
@shot geo-measure | H = (7, 3) measured | The circumcentre is (7, 3).
@shot geo-objects | Objects tab: A (3, 2), B (11, 2), C (6, 7), D (7, 2), E (7, 10), F (4.5, 4.5), G (9.5, 1.5) | The Objects tab lists every point.
@endrow

**Check.** The perpendicular bisector of AB is $x = 7$. AC has gradient $\frac53$ and midpoint (4.5, 4.5), so its bisector is $y - 4.5 = -\frac35(x - 4.5)$, which gives $y = 3$ at $x = 7$. The radius is $HA = \sqrt{4^2 + 1^2} = \sqrt{17} = 4.12$.

### Drag a vertex

Now choose the Move tool (+) and drag C. Everything built on it follows: the bisectors move, H moves, and the circle still passes through all three vertices. That is the point of dynamic geometry: one drag checks a construction for every triangle, not just one.

@video geo-drag | Animation: with the Move tool, vertex C is dragged left, then right, then back; the perpendicular bisectors, the circumcentre H and the red circle all follow, and the circle always passes through A, B and C | Dragging C: the construction holds for every position.

Try putting C on the circle's diameter: when AB is a diameter, the angle at C is 90° (the angle in a semicircle), which you can confirm with the Angle tool.

## Transformations

{{TOOLS}} {{5}} transforms an object: **Reflection** in a line, **Translation** by a vector you draw or by values you type, **Rotation** about a point by an angle, **Dilation** (an enlargement) from a centre by a scale factor, and **Point reflection** (a half-turn about a point). The image is a new object, linked to the original: drag the original and the image follows.

@shot geo-transform | Transform: Reflection, Translation (vector), Translation (enter), Rotation, Dilation, Point reflection | {{TOOLS}} {{5}}: Transform.

For example, to enlarge a triangle by scale factor 2 from the origin, as in a GCSE transformations question: choose Dilation, tap the triangle, tap the centre point, and type 2 for the scale factor. Measure a side of each triangle to see the lengths double and the areas multiply by 4.

## Measurements

The **measurement box** under the canvas shows facts about what you made or tapped: lengths, angles, perimeter and area of a polygon, or the radius, circumference and area of a circle. {{TOOLS}} {{1}} (Measure…) measures the selected object.

@shot geo-measure-menu | Measure: Length, Angle, Area, Perimeter, Coordinates | {{TOOLS}} {{1}}: Measure.

**Measurement…** ({{TOOLS}} {{9}}) can **set** a value (type a length or coordinate to move the figure exactly), **pin** the measurement on the canvas as a label that updates when you drag, or **add it to the table**.

## Animation

**Animate…** (on page 2 of the menu) moves a point along a line or circle in steps: select the point and the curve, choose **Add animation**, set the number of **Steps** (2 to 100) and **Times** (0 to 20) in **Edit animation…**, and choose **Go (once)** or **Go (repeat)**. {{RIGHT}} steps forward, {{LEFT}} back, and {{DEL}} stops. **Trace** leaves a trail of a chosen point, which draws its locus; measurements added to the table are recorded at each step on the **Table** tab.

## Files

**File…** (page 2) saves the figure under a name (**Save as…**), opens a saved one (**Open…**), starts a **New figure** or deletes saved figures. The current figure is also kept when you leave the tool.
