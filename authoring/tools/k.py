#!/usr/bin/env python3
"""Drive the Riemann emulator: k.py TOKEN... ; tokens are key names, 'shot:NAME', 'sleep:S', 'tap:X,Y'."""
import subprocess, sys, time, os
ADB = ["adb", "-e"]
S = 1080/390; TOP = 851
D = os.path.dirname(os.path.abspath(__file__)) + "/../shots/"
os.makedirs(D, exist_ok=True)
def c(x, y, w, h): return (x + w/2, y + h/2)
K = {}
sideL = [14, 68.5]; sideR = [275, 329.5]; sideY = [43.5, 94.5]
for name, (xs, i, j) in {"ANGLE": (sideL,0,0), "HOME": (sideL,1,0), "UNDO": (sideL,0,1), "BACK": (sideL,1,1),
        "TABL": (sideR,0,0), "TABR": (sideR,1,0), "PGUP": (sideR,0,1), "PGDN": (sideR,1,1)}.items():
    K[name] = c(xs[i], sideY[j], 46.5, 36)
K.update({"UP": (195, 86-49), "DOWN": (195, 86+49), "LEFT": (195-49, 86), "RIGHT": (195+49, 86), "OK": (195, 86)})
fnW = (390 - 28 - 60) / 6
fn = [["SHIFT","ALPHA","VAR","CATALOG","TOOLS","SD"],
      ["x","FRAC","SQRT","POW","SQ","EXP"],
      [",","sin","cos","tan","(",")"]]
for r, row in enumerate(fn):
    for i, n in enumerate(row):
        K[n] = c(14 + i*(fnW+12), [173.5,218.5,263.5][r], fnW, 30)
num = [["7","8","9","DEL","AC"],["4","5","6","*","/"],["1","2","3","+","-"],["0",".","EXP10","=",None]]
for r, row in enumerate(num):
    for i, n in enumerate(row):
        if n: K[n] = c([14,88,162,236,310][i], [308.5,366.875,425.25,483.625][r], 140 if n=="=" else 66, 43.375)
for a, b in {"×": "*", "÷": "/", "−": "-", "VARIABLE": "VAR", "×10": "EXP10", "RAD": "ANGLE"}.items(): K[a] = K[b]
def adb(*a, out=None):
    return subprocess.run(ADB + list(a), check=True, stdout=out)
def tap(x, y): adb("shell", "input", "tap", str(int(x)), str(int(y)))
def press(n):
    x, y = K[n]; tap(x*S, TOP + y*S)
def shot(name):
    with open(D + name + ".png", "wb") as f: adb("exec-out", "screencap", "-p", out=f)
for t in sys.argv[1:]:
    if t.startswith("shot:"): time.sleep(0.6); shot(t[5:]); continue
    if t.startswith("sleep:"): time.sleep(float(t[6:])); continue
    if t.startswith("swipe:"):
        a = t[6:].split(","); adb("shell", "input", "swipe", *a); time.sleep(0.3); continue
    if t.startswith("tap:"): x, y = t[4:].split(","); tap(float(x), float(y)); time.sleep(0.25); continue
    if t.startswith("type:"):
        for ch in t[5:]: press(ch); time.sleep(0.12)
        continue
    m = t.split("*")
    n = int(m[1]) if len(m) > 1 and m[1].isdigit() and t not in K else 1
    key = m[0] if n > 1 or t not in K else t
    for _ in range(n): press(key); time.sleep(0.18)
    time.sleep(0.15)
