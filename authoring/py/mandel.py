# The Mandelbrot set on the pixel screen (384 x 192)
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
