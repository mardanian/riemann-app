# Newton-Raphson: square roots
a = float(input("Square root of? "))
x = a
for i in range(1, 7):
    x = x - (x * x - a) / (2 * x)
    print(i, x)
print("check:", x * x)
