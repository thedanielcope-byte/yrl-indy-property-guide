#!/usr/bin/env python3
"""Pages taken offline in the Dec 28 2026 cleanup (templated community, school and per-city guide pages).

archived-paths.json is the single list. It is read by:
  - cloudflare/archive-410/  the Worker that answers 410 Gone for everything under these paths
  - the generators (build_communities, build_schools, build_neighborhood_roundups, build_areas,
    build_fresh_posts, inject_city_communities, inject_city_schools, inject_community_siblings, ...)
  - this script, which takes links to these pages out of every live page

The pages themselves are kept on the branch archive/location-pages-2026-12 and the tag
pre-cleanup-2026-12-28. To bring one back: restore its folder from there, delete its line from
archived-paths.json, redeploy the Worker, and give it real local content first.

    python3 archived_pages.py           # remove links to archived pages (idempotent)
    python3 archived_pages.py --check   # report only; exit 1 if any are left
"""
import glob, json, os, re, sys

ROOT = os.path.dirname(os.path.abspath(__file__))
PATHS = frozenset(json.load(open(os.path.join(ROOT, "archived-paths.json"), encoding="utf-8")))
SITE = "https://yourrealtylink.com"

def is_archived(url):
    """True for any URL at or under an archived path, with or without the domain."""
    p = re.sub(r"[?#].*$", "", url.replace(SITE, "", 1)).strip("/").split("/")
    return len(p) > 1 and "/%s/%s/" % (p[0], p[1]) in PATHS

SCRIPT = re.compile(r"(?s)(<script\b.*?</script>)")
LINK = re.compile(r'<a\b[^>]*?\bhref="([^"]+)"[^>]*>((?:(?!</a>).)*)</a>', re.S)
CARD = re.compile(r'[ \t]*<a\b[^>]*?\bhref="([^"]+)"[^>]*class="city-card"[^>]*>(?:(?!</a>).)*</a>[ \t]*\n?', re.S)
MORE = re.compile(r'[ \t]*<p>\s*<a\b[^>]*?\bhref="([^"]+)"[^>]*>(?:(?!</a>).)*(?:&rarr;|→)\s*</a>\s*</p>[ \t]*\n?', re.S)
LISTITEM = re.compile(r'(\{\s*"@type":\s*"ListItem",\s*"position":\s*\d+,\s*"name":\s*"(?:[^"\\]|\\.)*"),\s*"url":\s*"([^"]+)"(\s*\})')

def clean_html(t):
    """Cards and 'See X homes' lines to archived pages go; inline links become plain text;
    archived URLs come out of ItemList schema (the names stay)."""
    drop = lambda m: "" if is_archived(m.group(1)) else m.group(0)
    unwrap = lambda m: m.group(2) if is_archived(m.group(1)) else m.group(0)
    out = []
    for part in SCRIPT.split(t):
        if part.startswith("<script"):
            out.append(LISTITEM.sub(lambda m: m.group(1) + m.group(3) if is_archived(m.group(2)) else m.group(0), part))
        else:
            out.append(LINK.sub(unwrap, MORE.sub(drop, CARD.sub(drop, part))))
    return "".join(out)

def main():
    check, touched, left = "--check" in sys.argv, 0, []
    for f in glob.glob(os.path.join(ROOT, "**", "*.html"), recursive=True):
        t = open(f, encoding="utf-8").read()
        new = clean_html(t)
        if new != t:
            touched += 1
            if check: left.append(os.path.relpath(f, ROOT))
            else: open(f, "w", encoding="utf-8").write(new)
    back = [p for p in PATHS if os.path.exists(os.path.join(ROOT, p.strip("/")))]
    print("%s %d pages; archived folders present on disk: %d" % ("still linking:" if check else "cleaned", touched, len(back)))
    for x in left[:20] + sorted(back)[:20]: print("  ", x)
    if check and (left or back): sys.exit(1)

if __name__ == "__main__":
    main()
