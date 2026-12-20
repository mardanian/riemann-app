#!/usr/bin/env python3
"""Expand the shorthand in scratch src/*.md into ~/code/riemann-app/docs/*.md."""
import os, re, sys
from PIL import Image
G = os.path.dirname(os.path.abspath(__file__)) + "/.."
SRC = G + "/src/"; DOCS = os.environ.get("DOCS", os.path.join(G, "..", "docs/"))
KEYS = {"SHIFT": "shift", "ALPHA": "alpha", "RAD": "angle", "HOME": "home", "UNDO": "undo", "BACK": "back",
        "OK": "ok", "UP": "up", "DOWN": "down", "LEFT": "left", "RIGHT": "right", "TABL": "tabl", "TABR": "tabr",
        "PGUP": "pgup", "PGDN": "pgdn", "VARIABLE": "var", "CATALOG": "catalog", "TOOLS": "tools", "SD": "sd",
        "x": "x", "FRAC": "frac", "SQRT": "sqrt", "POW": "pow", "SQ": "sq", "EXP": "exp", ",": "comma",
        "sin": "sin", "cos": "cos", "tan": "tan", "(": "lp", ")": "rp", "DEL": "del", "AC": "ac", "×": "mul",
        "÷": "div", "+": "add", "−": "sub", "-": "sub", ".": "dot", "×10": "x10", "=": "exe"}
def keys(m):
    out = []
    for t in m.group(1).split():
        if t in KEYS: out.append("k-" + KEYS[t])
        elif t.isdigit(): out += ["k-" + c for c in t]
        elif re.fullmatch(r"[\d.]+", t): out += ["k-dot" if c == "." else "k-" + c for c in t]
        else: sys.exit(f"unknown key {t!r}")
    return "++" + "+".join(out) + "++"
import html as _html
_TOML = open(os.path.join(G, "..", "zensical.toml")).read()
LABELS = dict(re.findall(r'(?m)^(k-[\w]+) = "(.*)"$', _TOML))
def cap_keys(cap):
    """Key chips inside figcaptions as raw HTML, so they never depend on inline parsing there."""
    def one(m):
        ks = m.group(1).split("+")
        return '<span class="keys">' + "".join(f'<kbd class="key-{k}">{_html.escape(LABELS[k])}</kbd>' for k in ks) + "</span>"
    return re.sub(r"\+\+((?:k-[\w]+)(?:\+k-[\w]+)*)\+\+", one, cap)
def dims(path):
    with Image.open(path) as im: return im.size
def page(rel):
    src = open(SRC + rel).read()
    depth_md = rel.count("/")                      # for markdown links (relative to the .md file)
    depth_out = depth_md + (0 if rel.endswith("index.md") else 1)  # for raw HTML (relative to the output page)
    md_up = "../" * depth_md; html_up = "../" * depth_out
    src = re.sub(r"\{\{(.+?)\}\}", keys, src)
    import json
    def fm(m):
        v = m.group(2).strip()
        if v.startswith('"') and v.endswith('"'): v = json.loads(v)
        return m.group(1) + json.dumps(v, ensure_ascii=False)
    src = re.sub(r"(?m)^(title: |description: )(.*)$", fm, src)
    out = []
    for line in src.split("\n"):
        m = re.match(r"@(shot|phone|tablet)\s+(\S+)\s*\|\s*([^|]+?)\s*(?:\|\s*(.+))?$", line)
        v = re.match(r"@video\s+(\S+)\s*\|\s*([^|]+?)\s*(?:\|\s*(.+))?$", line)
        if m:
            kind, name, alt, cap = m.groups()
            w, h = dims(DOCS + f"assets/shots/{name}.webp")
            cls = {"shot": "shot", "phone": "shot phone", "tablet": "shot tablet"}[kind]
            out.append(f'<figure class="{cls}" markdown>\n![{alt}]({md_up}assets/shots/{name}.webp){{ width="{w}" height="{h}" loading=lazy }}')
            if cap: out.append(f'<figcaption markdown="span">{cap_keys(cap)}</figcaption>')
            out.append("</figure>")
        elif v:
            name, alt, cap = v.groups()
            w, h = dims(DOCS + f"assets/video/{name}-poster.webp")
            b = f"{html_up}assets/video/{name}"   # attributes Zensical leaves alone (poster)
            m_ = f"{md_up}assets/video/{name}"    # src attributes, which Zensical resolves like markdown links
            out.append(f'<figure class="anim" markdown>\n<video autoplay loop muted playsinline preload="metadata" width="{w}" height="{h}" poster="{b}-poster.webp" aria-label="{alt}">'
                       f'<source src="{m_}.mp4" type="video/mp4"></video>\n<img class="rm-poster" src="{m_}-poster.webp" alt="{alt}" width="{w}" height="{h}" loading="lazy">')
            if cap: out.append(f'<figcaption markdown="span">{cap_keys(cap)}</figcaption>')
            out.append("</figure>")
        elif line.strip() == "@row": out.append('<div class="shot-row" markdown>')
        elif line.strip() == "@endrow": out.append("</div>")
        else: out.append(line)
    os.makedirs(os.path.dirname(DOCS + rel), exist_ok=True)
    open(DOCS + rel, "w").write("\n".join(out))
for root, _, files in os.walk(SRC):
    for f in files:
        if f.endswith(".md"): page(os.path.relpath(os.path.join(root, f), SRC))
print("ok")
