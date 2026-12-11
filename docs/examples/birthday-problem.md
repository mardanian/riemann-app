---
title: "Example: the birthday problem in Python"
description: "Worked example on Riemann. Simulate the birthday problem with a short Python program, compare the simulation with the exact probability, and see how the probability grows with group size."
---

# The birthday problem in Python

*A level statistics / first-year computing and probability · Python · Modern Dark finish*

## Problem

In a class of 23 students, what is the probability that at least two share a birthday? Estimate it by simulation, then find it exactly. (Ignore 29 February and assume all 365 days are equally likely.)

## The exact answer

It is easier to find the probability that all 23 birthdays are **different**: the second student must avoid 1 day, the third 2 days, and so on, so

$$P(\text{no match}) = \frac{365}{365}\times\frac{364}{365}\times\cdots\times\frac{343}{365} = \prod_{k=0}^{22}\frac{365-k}{365},$$

and $P(\text{match}) = 1 - P(\text{no match})$.

## The program

Open Python (++k-home++ ++k-frac++), make a new file on the Files tab (**[New]**, name it `birthday.py`), and type:

```python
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
```

`shared(n)` gives n random birthdays and checks for a repeat: a set keeps only distinct values, so it is shorter than the list exactly when two birthdays match.

<figure class="shot" markdown>
![The editor showing birthday.py from line 8: n = 23, trials = 2000, the simulation and the exact product loop](../assets/shots/ex-bday-editor.webp){ width="720" height="783" loading=lazy }
<figcaption markdown="span">The program in the editor (Modern Dark colours).</figcaption>
</figure>

## Run it

Tap **[Run]**. The shell shows:

<figure class="shot" markdown>
![Shell: === RUN birthday.py ===, simulated: 0.5215, exact: 0.5072972343239857, then 10 people: 0.1169, 30 people: 0.7063, 40 people: 0.8912, 50 people: 0.9704, 60 people: 0.9941](../assets/shots/ex-bday-shell.webp){ width="720" height="380" loading=lazy }
<figcaption markdown="span">One run. The simulated value changes each time; the exact values do not.</figcaption>
</figure>

## Answer

The probability is **0.507**: slightly better than even, in a group of only 23. The simulation (0.5215 in this run) agrees to within its random error.

## Check

- The standard error of a proportion from 2000 trials is about $\sqrt{0.5\times0.5/2000} = 0.011$, so a simulated value between about 0.485 and 0.530 is what to expect. Run it a few times.
- The answer is surprising because there are $\binom{23}{2} = 253$ pairs of students, and each pair has a $\frac{1}{365}$ chance of matching.
- A quick approximation: $P(\text{no match}) \approx e^{-253/365} = 0.500$.

## Try next

- Change `trials` to 20000 to see the simulation settle (it takes a few seconds).
- Find the smallest class for which a match is more likely than not, with a `while` loop.
