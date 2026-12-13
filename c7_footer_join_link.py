#!/usr/bin/env python3
"""C-7 (Dec 2026 brief): add "Agents: join Your Realty Link" to the site footer.

Every generator copies the footer from index.html, so after this one-time pass new pages
inherit the link. Exact-string insert inside <footer> only; no reflow. Idempotent.
"""
import glob

OLD = '<li><a href="/agents/">Our Agents</a></li>'
NEW = OLD + '\n <li><a href="/services/join-yrl/">Agents: join Your Realty Link</a></li>'
done = skipped = 0
for p in glob.glob("**/*.html", recursive=True):
    if p.startswith(("scratchpad/", "valuation-tool/", "node_modules/")):
        continue
    s = open(p, encoding="utf-8").read()
    f = s.find('<footer class="site-footer">')
    if f < 0 or 'href="/services/join-yrl/">Agents: join' in s[f:]:
        skipped += 1
        continue
    i = s.find(OLD, f)
    if i < 0:
        skipped += 1
        continue
    s = s[:i] + NEW + s[i + len(OLD):]
    open(p, "w", encoding="utf-8").write(s)
    done += 1
print(f"footer link added: {done}, skipped: {skipped}")
