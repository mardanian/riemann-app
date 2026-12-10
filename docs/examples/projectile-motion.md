---
title: "Example: projectile motion with parametric equations"
description: "Worked example on Riemann. Model a ball kicked at 18 m/s at 35° with parametric equations, graph its path, and find the greatest height and the range by tracing."
---

# Projectile motion

*A level mechanics / first-year physics · Graphs (parametric) · Graphite finish*

## Problem

A ball is kicked from the ground at 18 m s⁻¹ at 35° above the horizontal. Ignoring air resistance and taking $g = 9.8$ m s⁻², find the greatest height of the ball and the horizontal distance it travels before it lands.

## Model

With the origin at the kick, after $t$ seconds:

$$x = 18\cos 35^\circ\, t, \qquad y = 18\sin 35^\circ\, t - 4.9t^2$$

## Steps

1. Set the angle unit to degrees with the angle key ++k-angle++ (the status line shows **DEG**).
2. Open Graphs (++k-home++ ++k-2++). On the first line press ++k-tools++ ++k-3++ to make it **Parametric**: the line splits into xt1 and yt1. Here ++k-x++ types T.
3. Type xt1: ++k-1+k-8++ ++k-cos++ ++k-3+k-5++ ++k-rp++ ++k-x++ ++k-exe++, and yt1: ++k-1+k-8++ ++k-sin++ ++k-3+k-5++ ++k-rp++ ++k-x++ ++k-sub++ ++k-4+k-dot+k-9++ ++k-x++ ++k-sq++ ++k-exe++.
4. Set the view: ++k-tools++ ++k-4++ on the Graph tab, with Xmin −2, Xmax 36, Ymin −1, Ymax 8, Tmin 0 and Tmax 2.2.

<div class="shot-row" markdown>
<figure class="shot" markdown>
![Functions tab in parametric mode: xt1 = 18cos(35)T, yt1 = 18sin(35)T − 4.9T²](../assets/shots/ex-proj-functions.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">The parametric equations.</figcaption>
</figure>
<figure class="shot" markdown>
![The parabolic path from the origin, rising to about 5.4 and landing at about 31](../assets/shots/ex-proj-graph.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">The path of the ball.</figcaption>
</figure>
</div>

5. **Trace** the path: press ++k-ok++. ++k-left++ ++k-right++ move the point along the curve in small steps of T, and the bottom line shows T, x and y.

<figure class="anim" markdown>
<video autoplay loop muted playsinline preload="metadata" width="720" height="474" poster="../../assets/video/ex-proj-trace-poster.webp" aria-label="Animation: the trace point moves along the path from T = 0 upwards to the top of the arc as the right arrow is pressed repeatedly"><source src="../assets/video/ex-proj-trace.mp4" type="video/mp4"></video>
<img class="rm-poster" src="../assets/video/ex-proj-trace-poster.webp" alt="Animation: the trace point moves along the path from T = 0 upwards to the top of the arc as the right arrow is pressed repeatedly" width="720" height="474" loading="lazy">
<figcaption markdown="span">Tracing along the path with <span class="keys"><kbd class="key-k-right">▶</kbd></span>.</figcaption>
</figure>

6. **Greatest height.** The ball is highest when its vertical velocity $18\sin35^\circ - 9.8t$ is zero, at $t = \frac{18\sin35^\circ}{9.8} = 1.0535$ s. While tracing, type ++k-1+k-dot+k-0+k-5+k-3+k-5++ ++k-exe++ to jump to that time:

<div class="shot-row" markdown>
<figure class="shot" markdown>
![A box titled Trace xt1 T= holding 1.0535](../assets/shots/ex-proj-trace-prompt.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">Typing a value of T while tracing.</figcaption>
</figure>
<figure class="shot" markdown>
![Trace at T = 1.0535: x = 15.5336, y = 5.4384, at the top of the arc](../assets/shots/ex-proj-max.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">The top of the path.</figcaption>
</figure>
</div>

7. **Range.** The ball lands when $y = 0$ again, at $t = 2 \times 1.0535 = 2.1071$ s. Type ++k-2+k-dot+k-1+k-0+k-7+k-1++ ++k-exe++:

<figure class="shot" markdown>
![Trace at T = 2.1071: x = 31.0686, y = −8.72646E−4, where the path meets the x-axis](../assets/shots/ex-proj-range.webp){ width="720" height="473" loading=lazy }
<figcaption markdown="span">At T = 2.1071, y is 0 to three decimal places.</figcaption>
</figure>

## Answer

Greatest height **5.44 m** (after 1.05 s, 15.5 m downfield); range **31.1 m** (after 2.11 s).

## Check

$H = \frac{(u\sin\theta)^2}{2g} = \frac{(18\sin35^\circ)^2}{19.6} = 5.438$ m and $R = \frac{u^2\sin2\theta}{g} = \frac{324\sin70^\circ}{9.8} = 31.07$ m.

The y = −0.00087 at T = 2.1071 is only because T was rounded. Parametric graphs cannot use the Solve menu (it works on y= graphs), so tracing to a calculated time is the way to read values; or graph $y_1 = x\tan35^\circ - \frac{4.9x^2}{(18\cos35^\circ)^2}$ as a y= graph and use Solve › Maximum and Root.
