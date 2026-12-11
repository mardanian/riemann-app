#!/usr/bin/env python3
import os, shutil, subprocess
from PIL import Image
G = os.path.dirname(os.path.abspath(__file__)) + "/.."
S = G + "/shots/"; OUT = os.path.join(G, "..", "docs/assets/shots/")
V = os.path.join(G, "..", "docs/assets/video/")
IMG = os.path.join(G, "..", "docs/assets/img/")
os.makedirs(OUT, exist_ok=True); os.makedirs(V, exist_ok=True); os.makedirs(IMG, exist_ok=True)
DISP = (0, 130, 1080, 840)
M = {
 # getting started (Forest)
 "gs-phone": ("GS_homefull", (0, 110, 1080, 2340), 480),
 "gs-keyboard": ("GS_homefull", (0, 851, 1080, 2340), 720),
 "gs-home2": ("GS_home2", DISP, 720), "gs-history": ("GS_hist", DISP, 720),
 "gs-tools": ("GS_tools", DISP, 720), "gs-catalog": ("GS_cat", DISP, 720),
 "gs-variable": ("GS_var", DISP, 720), "gs-settings": ("GS_set", DISP, 720),
 "gs-finish": ("GS_finish", DISP, 720), "gs-shift": ("GS_shift", (0, 130, 1080, 290), 720),
 # calculator (Graphite)
 "calc-fraction": ("C_frac", DISP, 720), "calc-fraction-decimal": ("C_fracd", DISP, 720),
 "calc-exact": ("C_exact", DISP, 720), "calc-function-analysis": ("C_fa", DISP, 720),
 "calc-integral": ("C_i2", DISP, 720), "calc-integral-exact": ("C_i3", DISP, 720),
 "calc-history-entry": ("C_hist2", DISP, 720), "calc-line-mode": ("C_line", DISP, 720),
 "calc-input-menu": ("C_io", DISP, 720), "calc-clear-all": ("C_clr", DISP, 720),
 "calc-prime": ("C_pf", DISP, 720), "calc-store": ("C_store", DISP, 720),
 "calc-settings-2": ("C_set3", DISP, 720), "calc-format-menu": ("C_fmt", DISP, 720), "calc-mixed": ("C_mixed", DISP, 720),
 # graphs (Ivory)
 "graphs-functions": ("G_funcs", DISP, 720), "graphs-graph": ("G_graph", DISP, 720),
 "graphs-trace": ("G_trace1", DISP, 720), "graphs-trace-other": ("G_trace2", DISP, 720),
 "graphs-menu": ("G_menu", DISP, 720), "graphs-solve-menu": ("G_solve", DISP, 720),
 "graphs-choose": ("G_root", DISP, 720), "graphs-root": ("G_root3", DISP, 720),
 "graphs-maximum": ("G_max", DISP, 720), "graphs-intersection": ("G_int0", DISP, 720),
 "graphs-integral-lower": ("G_igr1", DISP, 720), "graphs-integral": ("G_igr4", DISP, 720),
 "graphs-table": ("G_table", DISP, 720), "graphs-table-menu": ("G_tablemenu", DISP, 720),
 "graphs-type": ("G_type", DISP, 720), "graphs-sliders": ("G_sl0", DISP, 720),
 "graphs-modify": ("G_mod1", DISP, 720), "graphs-zoom": ("g4", DISP, 720),
 "graphs-window": ("g6", DISP, 720), "graphs-window-prompt": ("g7", DISP, 720),
 # statistics (Modern Light)
 "stats-data": ("S_data", DISP, 720), "stats-setup-1var": ("S_set1v", DISP, 720),
 "stats-1var": ("S_res1", DISP, 720), "stats-1var-more": ("S_res1b", DISP, 720),
 "stats-box": ("S_box", DISP, 720), "stats-setup-reg": ("S_set3", DISP, 720),
 "stats-scatter": ("S_scatter", DISP, 720), "stats-regression": ("S_reg", DISP, 720),
 "stats-test-setup": ("S_t3", DISP, 720), "stats-test-mu0": ("S_t2", DISP, 720),
 "stats-test-result": ("S_t4", DISP, 720),
 # distributions (Modern Dark)
 "dist-setup": ("D0", DISP, 720), "dist-menu": ("D1", DISP, 720), "dist-type-menu": ("D3", DISP, 720),
 "dist-binomial-setup": ("D_bset", DISP, 720), "dist-binomial-result": ("D_bres", DISP, 720),
 "dist-binomial-graph": ("D_bgr", DISP, 720), "dist-change-p": ("D_inv0", DISP, 720),
 "dist-inverse-result": ("D_inv1", DISP, 720),
 # equations (Forest)
 "eq-modes": ("Q0", DISP, 720), "eq-unknowns": ("Q2", DISP, 720), "eq-sim-entry": ("Q5", DISP, 720),
 "eq-sim-result": ("Q6", DISP, 720), "eq-degree": ("Q7", DISP, 720), "eq-poly-entry": ("Q9", DISP, 720),
 "eq-poly-result": ("Q10", DISP, 720), "eq-solver": ("Q12", DISP, 720), "eq-solver-typing": ("Q13", DISP, 720),
 "eq-solve-for": ("Q14", DISP, 720), "eq-solver-values": ("Q17", DISP, 720), "eq-solver-result": ("Q18", DISP, 720),
 # examples
 "ex-a-entry": ("A_2", DISP, 720), "ex-a-roots": ("A_3", DISP, 720), "ex-a-graph": ("A_4", DISP, 720), "ex-a-min": ("A_5", DISP, 720),
 "ex-b-functions": ("B_1", DISP, 720), "ex-b-graph": ("B_2", DISP, 720), "ex-b-int1": ("B_3", DISP, 720), "ex-b-int2": ("B_4", DISP, 720),
 "ex-c-graph": ("I_1", DISP, 720), "ex-c-root1": ("I_2", DISP, 720), "ex-c-root2": ("I_3", DISP, 720), "ex-c-area": ("I_4", DISP, 720),
 "ex-c-calc": ("I_5", DISP, 720), "ex-c-exact": ("I_6", DISP, 720),
 "ex-d-entry": ("M_1", DISP, 720), "ex-d-result": ("M_2", DISP, 720),
 "ex-e-data": ("R_1", DISP, 720), "ex-e-setup": ("R_3", DISP, 720), "ex-e-result": ("R_4", DISP, 720),
 "ex-e-plot": ("R_15", DISP, 720), "ex-e-catalog": ("R_10", DISP, 720), "ex-e-predict": ("R_12", (0, 622, 1080, 840), 720),
 "ex-f-setup": ("N_1", DISP, 720), "ex-f-p1": ("N_2", DISP, 720), "ex-f-p1-graph": ("N_3", DISP, 720),
 "ex-f-setup2": ("N_9", DISP, 720), "ex-f-p2": ("N_10", DISP, 720), "ex-f-p2-graph": ("N_11", DISP, 720),
 "ex-f-setup3": ("N_14", DISP, 720), "ex-f-inv": ("N_15", DISP, 720), "ex-f-inv-graph": ("N_16", DISP, 720),
}
for f in ["Forest", "Graphite", "Ivory", "ModernLight", "ModernDark", "lcd"]:
    M["finish-" + f.lower()] = ("F_" + f, (0, 110, 1080, 2340), 300)
total = 0
for name, (src, box, w) in M.items():
    im = Image.open(S + src + ".png").convert("RGB").crop(box)
    im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    p = OUT + name + ".webp"; im.save(p, "WEBP", quality=80, method=6); total += os.path.getsize(p)
print(len(M), "shots", total // 1024, "KB")
# store screenshots and brand
SF = os.path.expanduser("~/code/graphcalc/design/store/final/")
for f in sorted(os.listdir(SF)):
    if f[:2].isdigit():
        im = Image.open(SF + f).convert("RGB"); im = im.resize((540, 960), Image.LANCZOS)
        im.save(IMG + "store-" + f[3:-4] + ".webp", "WEBP", quality=82, method=6)
shutil.copy(SF + "feature-graphic.png", IMG + "og-feature-graphic.png")
ic = Image.open(SF + "icon-512.png").convert("RGBA")
for s in (192, 128, 48, 32):
    ic.resize((s, s), Image.LANCZOS).save(IMG + f"icon-{s}.png", optimize=True)
ic.resize((180, 180), Image.LANCZOS).convert("RGB").save(IMG + "apple-touch-icon.png", optimize=True)
# videos + posters
A = G + "/anim/"
VID = {"GS_nav": "gs-nav", "GS_menu": "gs-menu", "C_sd": "calc-sd", "G_modify": "graphs-modify", "S_regs": "stats-regressions",
       "D_shape": "dist-binomial-shape", "Q_poly": "eq-polynomial", "B_int": "ex-b-intersection", "N_inv": "ex-f-inverse"}
for a, n in VID.items():
    out = V + n
    shutil.copy(A + a + ".mp4", out + ".mp4")
    subprocess.run(["env", "-u", "LD_LIBRARY_PATH", "ffmpeg", "-y", "-loglevel", "error", "-sseof", "-0.2", "-i", A + a + ".mp4",
                    "-frames:v", "1", "-vf", "scale=720:-2", A + a + "-poster.png"], check=True)
    Image.open(A + a + "-poster.png").convert("RGB").save(out + "-poster.webp", "WEBP", quality=80, method=6)
print("done")
