#!/usr/bin/env python3
"""S-8 hygiene crawl of the built site (local files only).
Usage: python3 check_site_links.py . [--json out.json]   (brief S-8; run before a release)
Reports: broken internal links, links to redirect stubs / Cloudflare-redirected paths,
http:// and www. internal links, sitemap problems, indexable pages missing from the sitemap."""
import os, re, sys, json, csv, html
from urllib.parse import urlsplit, unquote

ROOT = os.path.abspath(sys.argv[1])
SKIP_DIRS = {".git", "node_modules", ".github", "valuation-tool"}
HOSTS = {"yourrealtylink.com", "www.yourrealtylink.com"}

pages = {}
for dp, dn, fn in os.walk(ROOT):
    dn[:] = [d for d in dn if d not in SKIP_DIRS and not d.startswith(".")]
    for f in fn:
        if f.endswith(".html"):
            full = os.path.join(dp, f)
            rel = os.path.relpath(full, ROOT)
            pages[rel] = open(full, encoding="utf-8", errors="replace").read()

def url_for(rel):
    if rel == "index.html":
        return "/"
    if rel.endswith("/index.html"):
        return "/" + rel[:-len("index.html")]
    return "/" + rel

stub, noindex, canon_other = set(), set(), {}
for rel, s in pages.items():
    u = url_for(rel)
    head = s[: s.find("</head>")] if "</head>" in s else s[:5000]
    if re.search(r'http-equiv="refresh"', head, re.I):
        stub.add(u)
    if re.search(r'<meta name="robots" content="[^"]*noindex', head, re.I):
        noindex.add(u)

# Cloudflare bulk redirects (source paths that 301 at the edge)
cf = set()
cfp = os.path.join(ROOT, "cloudflare-redirects.csv")
if os.path.exists(cfp):
    for row in csv.reader(open(cfp, encoding="utf-8")):
        if row and "yourrealtylink.com" in row[0]:
            p = urlsplit(row[0] if row[0].startswith("http") else "https://" + row[0]).path or "/"
            cf.add(p if p.endswith("/") or "." in p.rsplit("/", 1)[-1] else p + "/")

def resolve(path):
    """-> (kind, normalized url) kind: ok | stub | cf | broken | asset"""
    p = unquote(path)
    if not p.startswith("/"):
        return None
    fs = os.path.join(ROOT, p.lstrip("/"))
    last = p.rsplit("/", 1)[-1]
    if "." in last:   # a file
        return ("ok" if os.path.isfile(fs) else ("cf" if p in cf else "broken")), p
    if not p.endswith("/"):
        p2 = p + "/"
    else:
        p2 = p
    if os.path.isfile(os.path.join(ROOT, p2.lstrip("/"), "index.html")):
        if p2 in stub:
            return "stub", p2
        return "ok", p2
    if p2 in cf:
        return "cf", p2
    return "broken", p2

HREF = re.compile(r'<a\s[^>]*?href="([^"]*)"', re.I | re.S)
res = {"broken": {}, "stub": {}, "cf": {}, "http": {}, "www": {}}
for rel, s in pages.items():
    src = url_for(rel)
    if src in stub:
        continue   # stubs themselves are fine to point at their target
    body = re.sub(r"<script\b.*?</script>", "", s, flags=re.S | re.I)   # JS templates aren't links
    for m in HREF.finditer(body):
        h = html.unescape(m.group(1).strip())
        if not h or h.startswith(("#", "mailto:", "tel:", "javascript:", "sms:", "data:")):
            continue
        sp = urlsplit(h)
        if sp.scheme in ("http", "https") or h.startswith("//"):
            host = (sp.netloc or "").lower()
            if host not in HOSTS:
                continue
            if sp.scheme == "http":
                res["http"].setdefault(h, set()).add(src)
            if host.startswith("www."):
                res["www"].setdefault(h, set()).add(src)
            path = sp.path or "/"
        elif sp.scheme:
            continue
        else:
            if h.startswith("/"):
                path = sp.path
            else:   # relative link
                base = src if src.endswith("/") else src.rsplit("/", 1)[0] + "/"
                path = os.path.normpath(base + sp.path) + ("/" if sp.path.endswith("/") else "")
            if not path:
                continue
        r = resolve(path)
        if not r:
            continue
        kind, norm = r
        if kind in ("broken", "stub", "cf"):
            res[kind].setdefault(norm, set()).add(src)

# sitemap
sm = open(os.path.join(ROOT, "sitemap.xml"), encoding="utf-8").read()
locs = re.findall(r"<loc>([^<]+)</loc>", sm)
sm_paths = [urlsplit(l).path or "/" for l in locs]
sm_bad = []
for l, p in zip(locs, sm_paths):
    if not l.startswith("https://yourrealtylink.com/"):
        sm_bad.append((l, "host"))
    k = resolve(p)
    if not k or k[0] != "ok":
        sm_bad.append((l, k[0] if k else "?"))
    elif k[1] in noindex:
        sm_bad.append((l, "noindex"))
sm_set = set(sm_paths)
missing = sorted(u for rel, u in ((r, url_for(r)) for r in pages)
                 if rel.endswith("index.html") and u not in stub and u not in noindex and u not in sm_set
                 and not u.startswith(("/agents/_", "/404")))
dupes = len(sm_paths) - len(sm_set)

print(f"pages scanned: {len(pages)} | stubs: {len(stub)} | noindex: {len(noindex)} | cloudflare redirects: {len(cf)}")
for k in ("broken", "stub", "cf", "http", "www"):
    n = sum(len(v) for v in res[k].values())
    print(f"\n== {k}: {len(res[k])} targets, {n} linking pages")
    for t, srcs in sorted(res[k].items(), key=lambda x: -len(x[1]))[:40]:
        ss = sorted(srcs)
        print(f"  {t}  <- {len(ss)}: {', '.join(ss[:4])}{' …' if len(ss) > 4 else ''}")
print(f"\n== sitemap: {len(locs)} <loc> entries, {dupes} duplicates, {len(sm_bad)} bad")
for l, why in sm_bad[:40]:
    print("  ", why, l)
print(f"\n== indexable pages not in sitemap: {len(missing)}")
for u in missing[:60]:
    print("  ", u)
if "--json" in sys.argv:
    out = sys.argv[sys.argv.index("--json") + 1]
    json.dump({k: {t: sorted(v) for t, v in res[k].items()} for k in res} | {"sitemap_bad": sm_bad, "missing": missing},
              open(out, "w"), indent=1)
