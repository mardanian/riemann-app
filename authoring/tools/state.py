#!/usr/bin/env python3
"""state.py KEY=VALUE ... : set fields in calculator.json (dotted paths, JSON values), push, restart app.
   state.py --restore : push backup-orig. --base FILE to start from another file. --nohist clears history."""
import json, subprocess, sys, os
G = os.path.dirname(os.path.abspath(__file__)) + "/.."
A = G + "/a.sh"
PKG = "com.usafshah.riemann"; F = f"/data/data/{PKG}/files/calculator.json"
def sh(*a): subprocess.run([A, *a], check=True)
args = sys.argv[1:]
src = G + "/backup-orig/calculator.json"
if args and args[0] == "--base": src = args[1]; args = args[2:]
d = json.load(open(src))
if args and args[0] == "--restore": args = []
else:
    for a in args:
        if a == "--nohist": d["history"] = []; continue
        k, v = a.split("=", 1)
        try: v = json.loads(v)
        except Exception: pass
        o = d; ks = k.split(".")
        for p in ks[:-1]: o = o.setdefault(p, {})
        o[ks[-1]] = v
out = G + "/state-push.json"
json.dump(d, open(out, "w"), ensure_ascii=False)
sh("shell", "am", "force-stop", PKG)
sh("push", out, "/data/local/tmp/calc.json")
sh("shell", "su", "0", "cp", "/data/local/tmp/calc.json", F)
sh("shell", "su", "0", "chown", "u0_a220:u0_a220", F)
sh("shell", "su", "0", "chmod", "600", F)
sh("shell", "rm", "/data/local/tmp/calc.json")
sh("shell", "am", "start", "-W", "-n", PKG + "/.MainActivity")
