#!/usr/bin/env python3
"""Check every internal link, image, video and anchor in ~/code/riemann-app/site."""
import os, re, sys
G = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
from html.parser import HTMLParser
from urllib.parse import urljoin, urlparse, unquote
SITE = os.path.join(G, "..", "site"); BASE = "/"
class P(HTMLParser):
    def __init__(s): super().__init__(); s.links = []; s.ids = set(); s.imgs = []
    def handle_starttag(s, t, a):
        a = dict(a)
        if "id" in a: s.ids.add(a["id"])
        if t == "a" and "name" in a: s.ids.add(a["name"])
        for k in ("href", "src", "poster"):
            if k in a and a[k] and not (t == "link" and a.get("rel") in ("preconnect",)):
                s.links.append((t, k, a[k]))
        if t == "img": s.imgs.append(a)
pages = {}
for root, _, files in os.walk(SITE):
    for f in files:
        if f.endswith(".html"):
            p = os.path.join(root, f); rel = os.path.relpath(p, SITE)
            url = BASE + (rel[:-10] if rel.endswith("index.html") else rel)
            parser = P(); parser.feed(open(p, encoding="utf-8").read()); pages[url] = parser
def target(url):
    path = unquote(urlparse(url).path)
    if not path.startswith(BASE): return None
    fs = os.path.join(SITE, path[len(BASE):])
    if path.endswith("/"): fs = os.path.join(fs, "index.html")
    return fs
errors = 0; checked = 0; external = set()
for url, p in pages.items():
    if url.endswith("404.html"): continue
    for t, k, v in p.links:
        if v.startswith(("mailto:", "data:", "javascript:")): continue
        u = urlparse(v)
        if u.scheme in ("http", "https"):
            if not v.startswith("https://mardanian.github.io/riemann-app/"): external.add(v); continue
            v = v.replace("https://mardanian.github.io", "")
        full = urljoin(url, v); checked += 1
        fs = target(full)
        if fs is None or not os.path.exists(fs):
            print(f"BROKEN {url}: <{t} {k}={v!r}> -> {full}"); errors += 1; continue
        frag = urlparse(full).fragment
        if frag and fs.endswith(".html"):
            tp = pages.get(urlparse(full).path)
            if tp is not None and frag not in tp.ids:
                print(f"BAD ANCHOR {url}: {v}"); errors += 1
    for a in p.imgs:
        if not a.get("alt"): print(f"NO ALT {url}: {a.get('src')}"); errors += 1
print(f"{len(pages)} pages, {checked} internal links checked, {errors} problems")
print("external:", sorted(external))
sys.exit(1 if errors else 0)
