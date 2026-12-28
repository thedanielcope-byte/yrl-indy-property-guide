#!/usr/bin/env python3
"""Inject a 'Communities & Subdivisions in <City>' section into each city page
that has named communities in communities.json. Idempotent (marker-wrapped),
HTML-only, links each community's detail page. Same pattern as inject_events.py."""
import os, re, html, json, glob
from archived_pages import is_archived

ROOT = os.path.dirname(os.path.abspath(__file__))
DATA = json.load(open(os.path.join(ROOT, "communities.json"), encoding="utf-8"))
BEGIN, END = "<!-- CITY-COMMUNITIES -->", "<!-- /CITY-COMMUNITIES -->"

def esc(s): return html.escape(str(s or ""), quote=False)
def disp(c): return c.get("short_name") or c["name"]

CITY_DIRS = sorted(glob.glob(os.path.join(ROOT, "cities", "*", "*") + os.sep))
def city_dir(city):
    kebab = city.strip().lower().replace(" ", "-").replace(".", "").replace("'", "").replace("’", "")
    for d in CITY_DIRS:
        if os.path.basename(d.rstrip(os.sep)).startswith(kebab + "-"):
            return d.rstrip(os.sep)
    return None

by_city = {}
for c in DATA["communities"]:       # archived pages aren't linked; a town with none left keeps only its roundup line
    by_city.setdefault(c["city"], [])
    if not is_archived("/communities/%s/" % c["slug"]):
        by_city[c["city"]].append(c)
        for t in c.get("also_in", []):       # listed for sale under another town's name
            by_city.setdefault(t, []).append(c)

def roundup_line(city):
    """Link the /best/ neighborhoods roundup (build_neighborhood_roundups.py) when it exists."""
    k = re.sub(r"[^a-z0-9]+", "-", city.lower().replace("'", "").replace("’", "")).strip("-")
    if not os.path.isfile(os.path.join(ROOT, "best", f"neighborhoods-in-{k}-indiana", "index.html")):
        return ""
    return (' <p>Not sure where to start? Our guide to the <a href="/best/neighborhoods-in-%s-indiana/">best neighborhoods in %s</a> '
            'groups them by type, with typical prices and schools.</p>' % (k, esc(city)))

def section(city, comms):
    if not comms and not roundup_line(city):
        return ""                      # nothing to link: drop the section
    cards = "\n".join(
      '  <a href="/communities/%s/" class="city-card">%s <span class="arrow">&rsaquo;</span></a>'
      % (c["slug"], esc(disp(c))) for c in sorted(comms, key=lambda x: disp(x)))
    return "\n".join(x for x in [
      BEGIN,
      ' <hr class="divider">',
      ' <h2 id="communities">Communities &amp; Subdivisions in %s</h2>' % esc(city),
      (' <p>%s we cover in more depth in %s:</p>' % ("Neighborhoods" if len(comms) > 1 else "A neighborhood", esc(city))) if comms else "",
      ' <div class="city-grid">' if comms else "",
      cards,
      ' </div>' if comms else "",
      roundup_line(city),
      ' <p>Browse all of our <a href="/communities/">Central Indiana community guides</a>.</p>',
      END,
    ] if x) + "\n\n "

def inject(pathdir, sec):
    f = os.path.join(pathdir, "index.html")
    s = open(f, encoding="utf-8").read()
    pat = re.escape(BEGIN) + r".*?" + re.escape(END) + r"\s*"
    if re.search(pat, s, re.DOTALL):          # refresh in place (or drop it when sec is empty)
        open(f, "w", encoding="utf-8").write(re.sub(pat, lambda m: sec, s, count=1, flags=re.DOTALL))
        return True
    if not sec:
        return True
    m = re.search(r'<hr class="divider">\s*<h3>\s*Explore', s)
    if m:
        pos = m.start()
    else:
        m2 = re.search(r'<div class="info-box"', s)
        pos = m2.start() if m2 else s.find("</main>")
    if pos < 0:
        return False
    open(f, "w", encoding="utf-8").write(s[:pos] + sec + s[pos:])
    return True

done, warn = 0, []
for city, comms in by_city.items():
    d = city_dir(city)
    if not d:
        warn.append("no city page for " + city); continue
    if inject(d, section(city, comms)):
        done += 1
    else:
        warn.append("no anchor in " + city)

print("injected communities section into %d city pages" % done)
for w in warn: print("  WARN " + w)
