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
