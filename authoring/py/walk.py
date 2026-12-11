# A random walk: 200 steps of +1 or -1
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
