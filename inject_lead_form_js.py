"""Make sure every page with a lead form also loads the script that sends it.

Lead forms (<form class="ipg-lead-form">) only work with /assets/js/lead-form.js: it
posts the lead to the CRM, runs Turnstile and fires generate_lead. Without it the browser
falls back to a plain GET, so no lead is saved and the visitor's name, phone and email land
in the page URL (and in GA4's page_location). Found Dec 11 2026 on 292 pages: the glossary,
schools, compare, best and build_city.py templates carry the form but not the script.

Adds <script src="/assets/js/lead-form.js?v=<md5[:8]>" defer></script> right before the
site-enhancements.js tag on any page that has a lead form and lacks it. Valuation-only forms
(ipg-valuation-form) are skipped: valuation-form.js handles those. Idempotent; safe to run
after any generator (it is in the inject chain right after inject_gtag.py).

Usage: python3 inject_lead_form_js.py [--dry]
"""
import hashlib, os, re, sys

ROOT = os.path.dirname(os.path.abspath(__file__))
DRY = "--dry" in sys.argv
SKIP_DIRS = {".git", "node_modules", ".github"}

with open(os.path.join(ROOT, "assets/js/lead-form.js"), "rb") as fh:
    VER = hashlib.md5(fh.read()).hexdigest()[:8]
TAG = f'<script src="/assets/js/lead-form.js?v={VER}" defer></script>\n'
FORM_RE = re.compile(r'<form\b[^>]*\bclass="([^"]*)"')
SE_RE = re.compile(r'<script\b[^>]*src="/assets/js/site-enhancements\.js[^"]*"[^>]*>')


def needs_script(s):
    for m in FORM_RE.finditer(s):
        cls = m.group(1).split()
        if "ipg-lead-form" in cls and "ipg-valuation-form" not in cls:
            return True
    return False


changed, no_anchor = [], []
for dirpath, dirnames, filenames in os.walk(ROOT):
    dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
    for fn in filenames:
        if not fn.endswith(".html"):
            continue
        p = os.path.join(dirpath, fn)
        s = open(p, encoding="utf-8").read()
        if "/assets/js/lead-form.js" in s or not needs_script(s):
            continue
        m = SE_RE.search(s)
        if m:
            s = s[:m.start()] + TAG + s[m.start():]
        elif "</body>" in s:
            s = s.replace("</body>", TAG + "</body>", 1)
        else:
            no_anchor.append(os.path.relpath(p, ROOT))
            continue
        changed.append(os.path.relpath(p, ROOT))
        if not DRY:
            open(p, "w", encoding="utf-8").write(s)

print(f"{'would add' if DRY else 'added'} lead-form.js to {len(changed)} page(s)")
for c in changed[:10]:
    print("  ", c)
if len(changed) > 10:
    print(f"   … and {len(changed) - 10} more")
if no_anchor:
    print("no </body> or site-enhancements tag (skipped):", no_anchor)
