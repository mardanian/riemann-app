---
title: "Example: projectile motion with parametric equations"
description: Worked example on Riemann. Model a ball kicked at 18 m/s at 35° with parametric equations, graph its path, and find the greatest height and the range by tracing.
---

# Projectile motion

*A level mechanics / first-year physics · Graphs (parametric) · Graphite finish*

## Problem

A ball is kicked from the ground at 18 m s⁻¹ at 35° above the horizontal. Ignoring air resistance and taking $g = 9.8$ m s⁻², find the greatest height of the ball and the horizontal distance it travels before it lands.

## Model

With the origin at the kick, after $t$ seconds:

$$x = 18\cos 35^\circ\, t, \qquad y = 18\sin 35^\circ\, t - 4.9t^2$$

## Steps

1. Set the angle unit to degrees with the angle key {{RAD}} (the status line shows **DEG**).
2. Open Graphs ({{HOME}} {{2}}). On the first line press {{TOOLS}} {{3}} to make it **Parametric**: the line splits into xt1 and yt1. Here {{x}} types T.
3. Type xt1: {{18}} {{cos}} {{35}} {{)}} {{x}} {{=}}, and yt1: {{18}} {{sin}} {{35}} {{)}} {{x}} {{−}} {{4.9}} {{x}} {{SQ}} {{=}}.
4. Set the view: {{TOOLS}} {{4}} on the Graph tab, with Xmin −2, Xmax 36, Ymin −1, Ymax 8, Tmin 0 and Tmax 2.2.

@row
@shot ex-proj-functions | Functions tab in parametric mode: xt1 = 18cos(35)T, yt1 = 18sin(35)T − 4.9T² | The parametric equations.
@shot ex-proj-graph | The parabolic path from the origin, rising to about 5.4 and landing at about 31 | The path of the ball.
@endrow

5. **Trace** the path: press {{OK}}. {{LEFT}} {{RIGHT}} move the point along the curve in small steps of T, and the bottom line shows T, x and y.

@video ex-proj-trace | Animation: the trace point moves along the path from T = 0 upwards to the top of the arc as the right arrow is pressed repeatedly | Tracing along the path with {{RIGHT}}.

6. **Greatest height.** The ball is highest when its vertical velocity $18\sin35^\circ - 9.8t$ is zero, at $t = \frac{18\sin35^\circ}{9.8} = 1.0535$ s. While tracing, type {{1.0535}} {{=}} to jump to that time:

@row
@shot ex-proj-trace-prompt | A box titled Trace xt1 T= holding 1.0535 | Typing a value of T while tracing.
@shot ex-proj-max | Trace at T = 1.0535: x = 15.5336, y = 5.4384, at the top of the arc | The top of the path.
@endrow

7. **Range.** The ball lands when $y = 0$ again, at $t = 2 \times 1.0535 = 2.1071$ s. Type {{2.1071}} {{=}}:

@shot ex-proj-range | Trace at T = 2.1071: x = 31.0686, y = −8.72646E−4, where the path meets the x-axis | At T = 2.1071, y is 0 to three decimal places.

## Answer

Greatest height **5.44 m** (after 1.05 s, 15.5 m downfield); range **31.1 m** (after 2.11 s).

## Check

$H = \frac{(u\sin\theta)^2}{2g} = \frac{(18\sin35^\circ)^2}{19.6} = 5.438$ m and $R = \frac{u^2\sin2\theta}{g} = \frac{324\sin70^\circ}{9.8} = 31.07$ m.

The y = −0.00087 at T = 2.1071 is only because T was rounded. Parametric graphs cannot use the Solve menu (it works on y= graphs), so tracing to a calculated time is the way to read values; or graph $y_1 = x\tan35^\circ - \frac{4.9x^2}{(18\cos35^\circ)^2}$ as a y= graph and use Solve › Maximum and Root.
