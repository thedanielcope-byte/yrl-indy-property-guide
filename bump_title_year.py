#!/usr/bin/env python3
"""New-year title bump (Dec 2026 audit). Run on Jan 1, or let .github/workflows/year-bump.yml do it.

Search titles like "Best Neighborhoods in Cicero, Indiana (2026)" look stale the day the year turns.
This bumps the year only where it's a freshness marker on evergreen, range-based content:

  Tier A, changed automatically:
    - best/neighborhoods-in-*-indiana/ (YEAR in build_neighborhood_roundups.py + the built pages)
    - best/best-indianapolis-suburbs-for-retirees/, best/best-indianapolis-suburbs-for-young-professionals/,
      best/most-affordable-indianapolis-suburbs/ (best-pages.json + the built pages; most-affordable's
      title also lives in inject_seo_overrides.py)
    - the footer copyright line on every page ("© YYYY <a href=...>Your Realty Link</a>"); generators
      copy the footer from index.html, so rebuilt pages pick it up too

  Tier B, listed for a person to fact-check, never changed here: pages whose year sits next to facts
  (prices, tax figures, laws, forms, school data): the pros/cons and moving-from posts, cost of living,
  seller disclosure, house hacking, investing, schools, relocation guide and similar.

  Tier C, never bumped: content about a specific year (market updates, slugs with the year in them).

Only <head> tags (title, og/twitter title, descriptions) change on the built pages, plus the footer.
Idempotent: a second run finds nothing to change.

  python3 bump_title_year.py --check            # dry run: show what would change + the Tier B list
  python3 bump_title_year.py                    # last year -> this year
  python3 bump_title_year.py --from 2026 --to 2027
"""
import argparse, datetime, glob, html, json, re, sys

BEST_SLUGS = ["best-indianapolis-suburbs-for-retirees",
              "best-indianapolis-suburbs-for-young-professionals",
              "most-affordable-indianapolis-suburbs"]
TIER_C = re.compile(r"market-update|down-payment-assistance-programs-in-indiana-\d{4}|"
                    r"first-time-home-buyer-guide-indianapolis-\d{4}|rent-vs-buy-in-indianapolis-\d{4}")
SKIP_DIRS = ("node_modules/", "valuation-tool/", ".git/")

ap = argparse.ArgumentParser()
ap.add_argument("--from", dest="old", type=int)
ap.add_argument("--to", dest="new", type=int)
ap.add_argument("--check", action="store_true", help="dry run")
a = ap.parse_args()
NEW = a.new or datetime.date.today().year
OLD = a.old or NEW - 1
if NEW <= OLD:
    sys.exit(f"--to ({NEW}) must be after --from ({OLD})")
changes = []


def sub_year(text):
    """'(2026)', '2026 Guide', 'in 2026', 'for 2026' -> new year. Only used on title/description text."""
    text = re.sub(rf"\({OLD}\)", f"({NEW})", text)
    text = re.sub(rf"\b(in|for) {OLD}\b", rf"\g<1> {NEW}", text)
    return text


def write(path, old, new, what):
    if old == new:
        return
    changes.append(f"{path}: {what}")
    if not a.check:
        open(path, "w", encoding="utf-8").write(new)


def is_stub(s):
    return 'http-equiv="refresh"' in s[:3000]


# 1. Tier A built pages: head tags only
pages = sorted(glob.glob("best/neighborhoods-in-*-indiana/index.html")) + [f"best/{s}/index.html" for s in BEST_SLUGS]
for p in pages:
    s = open(p, encoding="utf-8").read()
    if is_stub(s):
        continue
    head, rest = s.split("</head>", 1)
    head2 = re.sub(r"<title>.*?</title>", lambda m: sub_year(m.group()), head, flags=re.S)
    head2 = re.sub(r'<meta (?:name|property)="(?:og:|twitter:)?(?:title|description)" content="[^"]*">',
                   lambda m: sub_year(m.group()), head2)
    write(p, s, head2 + "</head>" + rest, "title/description year")

# 2. Tier A sources, so a rebuild keeps the new year
p = "build_neighborhood_roundups.py"
s = open(p, encoding="utf-8").read()
write(p, s, s.replace(f'YEAR = "{OLD}"', f'YEAR = "{NEW}"'), "YEAR constant")

p = "best-pages.json"
s = open(p, encoding="utf-8").read()
new_s = s
for slug in BEST_SLUGS:
    m = re.search(rf'"slug": "{slug}".*?(?=\n \{{\n  "slug"|\n\]\s*$)', new_s, re.S)
    if not m:
        continue
    block = re.sub(r'"(meta_title|og_title|meta_desc|og_desc|twitter_title|twitter_desc)": "([^"]*)"',
                   lambda x: f'"{x.group(1)}": "{sub_year(x.group(2))}"', m.group())
    new_s = new_s[:m.start()] + block + new_s[m.end():]
json.loads(new_s)  # must still parse
write(p, s, new_s, "best page titles/descriptions")

p = "inject_seo_overrides.py"
s = open(p, encoding="utf-8").read()
new_s = s
for slug in BEST_SLUGS:
    m = re.search(rf'"best/{slug}/": \(.*?\),\n(?= "|\}})', new_s, re.S)
    if m:
        new_s = new_s[:m.start()] + sub_year(m.group()) + new_s[m.end():]
write(p, s, new_s, "override titles")

# 3. Footer copyright, every page
foot = re.compile(rf'(©|&copy;) {OLD}( <a href="https://yourrealtylink\.com")')
n = 0
for p in glob.glob("**/*.html", recursive=True):
    if p.startswith(SKIP_DIRS):
        continue
    s = open(p, encoding="utf-8", errors="ignore").read()
    if foot.search(s):
        n += 1
        if not a.check:
            open(p, "w", encoding="utf-8").write(foot.sub(rf"\g<1> {NEW}\g<2>", s))
if n:
    changes.append(f"footer copyright {OLD} -> {NEW} on {n} pages")

# 4. Tier B: titles still carrying the old year, for a person to check
review = []
overrides_src = open("inject_seo_overrides.py", encoding="utf-8").read()
for p in sorted(glob.glob("**/index.html", recursive=True)):
    if p.startswith(SKIP_DIRS) or TIER_C.search(p):
        continue
    s = open(p, encoding="utf-8", errors="ignore").read()
    if is_stub(s):
        continue
    m = re.search(r"<title>(.*?)</title>", s, re.S)
    t = html.unescape(m.group(1)) if m else ""
    if str(OLD) in t and p not in pages:
        path = p[:-len("index.html")]
        where = "  [title lives in inject_seo_overrides.py]" if f'"{path}"' in overrides_src else ""
        review.append(f"  /{path}  {t}{where}")

mode = "would change" if a.check else "changed"
print(f"Year bump {OLD} -> {NEW}: {mode} {len(changes)} item(s)")
for c in changes[:12]:
    print("  " + c)
if len(changes) > 12:
    print(f"  ... and {len(changes) - 12} more")
print(f"\nTier B, fact-check the page before changing its year ({len(review)}):")
print("\n".join(review) or "  none")
