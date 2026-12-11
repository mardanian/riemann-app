# The birthday problem: simulation and exact answer
import random

def shared(n):
    days = [random.randint(1, 365) for i in range(n)]
    return len(set(days)) < n

n = 23
trials = 2000
hits = sum(1 for t in range(trials) if shared(n))
print("simulated:", hits / trials)

p_none = 1
for k in range(n):
    p_none *= (365 - k) / 365
print("exact:    ", 1 - p_none)

for m in (10, 30, 40, 50, 60):
    q = 1
    for k in range(m):
        q *= (365 - k) / 365
    print(m, "people:", round(1 - q, 4))
