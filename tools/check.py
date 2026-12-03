"""Site checks: links, JSON-LD, H1, titles/descriptions, images, hreflang, word counts, banned words."""
import glob, html, json, os, re, sys
import xml.etree.ElementTree as ET
from urllib.parse import urlparse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
files = sorted(f for f in glob.glob("**/*.html", recursive=True) if not f.replace(chr(92), "/").startswith(("tools", ".github", "go/")))
problems = []
def bad(*a): problems.append(" ".join(str(x) for x in a))

def path_of(f):
    f = f.replace("\\", "/")
    return "/" + (f[:-10] if f.endswith("index.html") else f)

def resolve(base, href):
    if href.startswith(("http", "mailto:", "#", "data:")): return None
    href = href.split("#")[0].split("?")[0]
    if not href: return None
    if not href.startswith("/"):
        href = os.path.normpath(os.path.join(os.path.dirname(base), href)).replace("\\", "/")
        href = "/" + href.lstrip("./")
    p = href.lstrip("/")
    for c in (p, p + "index.html", p.rstrip("/") + "/index.html"):
        if c and os.path.isfile(c): return None
    return href

hreflangs = {}
for f in files:
    s = open(f, encoding="utf-8").read()
    head, _, body = s.partition("</head>")
    vis = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"<script.*?</script>", " ", body, flags=re.S))))
    vis = re.sub(r"\s+([.,;:!?])", lambda m: m.group(1), vis)
    main = re.search(r"<main.*?</main>", body, re.S)
    mw = len(re.sub(r"<[^>]+>", " ", re.sub(r"<script.*?</script>", " ", main.group(0), flags=re.S)).split()) if main else 0
    if f != "404.html" and len(re.findall(r"<h1[ >]", body)) != 1: bad("H1 count", f, len(re.findall(r"<h1[ >]", body)))
    t = html.unescape(re.search(r"<title>(.*?)</title>", head).group(1))
    d = html.unescape(re.search(r'name="description" content="(.*?)"', head).group(1))
    if f != "404.html" and not (120 <= len(d) <= 155): bad("desc length", f, len(d))
    if f != "index.html" and f != "404.html" and len(t) > 60: bad("title length", f, len(t))
    if 'name="twitter:card"' not in head: bad("no twitter:card", f)
    for b in re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, re.S):
        try: o = json.loads(b)
        except Exception as e: bad("JSON-LD", f, e); continue
        if o.get("@type") == "FAQPage":
            for q in o["mainEntity"]:
                nm = lambda x: re.sub(r"\s+", " ", re.sub(r"\s+([.,;:!?])", lambda m: m.group(1), x))
                if nm(q["name"]) not in vis or nm(q["acceptedAnswer"]["text"]) not in vis: bad("FAQ mismatch", f, q["name"])
        if o.get("@type") == "Article" and o["headline"] not in vis: bad("Article headline", f)
    for attr, href in re.findall(r'(href|src|srcset|poster|data-src)="([^"]+)"', s):
        if attr == "href" and href.startswith("https://getunclipped.app"): href = urlparse(href).path or "/"
        r = resolve(f, href)
        if r: bad("broken", f, attr, href)
    for img in re.findall(r"<img [^>]*>", s):
        if "width=" not in img or "height=" not in img: bad("img size", f)
        if "loading=" not in img: bad("img loading", f)
    if re.search(r"</picture>", s) is None and "<img" in s: bad("img without picture", f)
    for m in re.finditer(r"<img ", s):
        if s.rfind("<picture>", 0, m.start()) < s.rfind("</picture>", 0, m.start()): bad("img outside picture", f)
    low = vis.lower()
    for w in ("nobody", "no one", "click here", "personne n"): 
        if w in low: bad("banned word", f, w)
    hl = dict(re.findall(r'<link rel="alternate" hreflang="([^"]+)" href="([^"]+)"', head))
    if hl: hreflangs[path_of(f)] = hl
    words = len(vis.split())
    print(f"{f:48} main={mw:5} words={words:5} title={len(t):3} desc={len(d):3}")

for page, hl in hreflangs.items():
    for lg, url in hl.items():
        other = urlparse(url).path
        if other != page and hreflangs.get(other, {}).get(lg) != url: bad("hreflang not reciprocal", page, lg)
        if other != page and not any(urlparse(u).path == page for u in hreflangs.get(other, {}).values()): bad("hreflang back-link", page, other)

ET.parse("sitemap.xml")
locs = re.findall(r"<loc>(.*?)</loc>", open("sitemap.xml").read())
for u in locs:
    if resolve("index.html", urlparse(u).path): bad("sitemap URL missing", u)
print(len(locs), "sitemap URLs")
print("\n".join(problems) or "NO PROBLEMS")
