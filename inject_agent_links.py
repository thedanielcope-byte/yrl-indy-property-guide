#!/usr/bin/env python3
"""inject_agent_links.py: link the four recruiting pages to each other (Dec 2026 brief S-7).

Recruiting search demand is small ("compare real estate brokerages", "switch real estate
brokerages", "joining a real estate team"), and the four pages that answer it barely link
to each other. This adds:

  - FOR-AGENTS: a small "For agents" block at the end of each page, linking the other three.
  - AGENT-TOP: a link to /services/join-yrl/ near the top of the two posts and in the first
    screen of /services/brokerage-comparison/.

Track B only: these four pages speak to licensed agents. Buyer and seller pages get nothing
from this script (the one site-wide recruiting path is C-7's job).

Marker-wrapped and idempotent: re-running replaces the blocks in place.
Usage: python3 inject_agent_links.py [--dry]
"""
import re, sys

DRY = "--dry" in sys.argv

PAGES = [
    ("/services/join-yrl/", "Join Your Realty Link", "what joining looks like for your business"),
    ("/services/brokerage-comparison/", "How to compare real estate brokerages", "what to weigh before you move your license"),
    ("/blog/why-real-estate-agents-switch-brokerages-indianapolis/", "Why agents switch brokerages in Indianapolis", "the real reasons, and when staying is the better call"),
    ("/blog/why-join-a-real-estate-team-instead-of-going-independent/", "Joining a real estate team vs. going independent", "what a team gives you that going solo doesn't"),
]

TOP = {
    "/blog/why-real-estate-agents-switch-brokerages-indianapolis/":
        ' <p><strong>Thinking about where to hang your license?</strong> See <a href="/services/join-yrl/">what joining Your Realty Link looks like</a>.</p>\n',
    "/blog/why-join-a-real-estate-team-instead-of-going-independent/":
        ' <p><strong>Weighing a team for your business?</strong> See <a href="/services/join-yrl/">what joining Your Realty Link looks like</a>.</p>\n',
    "/services/brokerage-comparison/":
        ' <p class="hero-sub" style="margin-top:-.6rem;"><a href="/services/join-yrl/" style="color:#fff;font-weight:700;text-decoration:underline;">See what joining Your Realty Link looks like &rarr;</a></p>\n',
}


def block(self_url):
    items = "\n".join(f' <li><a href="{u}">{a}</a> &mdash; {d}</li>' for u, a, d in PAGES if u != self_url)
    return ("<!-- FOR-AGENTS -->\n"
            ' <div class="for-agents" style="margin:32px 0 8px;padding:20px 22px;border:1px solid #e2e2e2;border-radius:12px;background:#f7f7f7;">\n'
            ' <h3 style="margin:0 0 10px;">For agents</h3>\n'
            ' <ul style="margin:0;padding-left:18px;line-height:1.9;">\n'
            f"{items}\n </ul>\n </div>\n<!-- /FOR-AGENTS -->\n")


def put(s, marker, content, place):
    """Replace an existing marker block, or insert it with place(s, content)."""
    pat = re.compile(rf"<!-- {marker} -->\n.*?<!-- /{marker} -->\n", re.S)
    if pat.search(s):
        return pat.sub(lambda m: content, s, count=1)
    out = place(s, content)
    assert out != s, f"no anchor for {marker}"
    return out


def before(anchor):
    return lambda s, c: s.replace(anchor, c + anchor, 1) if anchor in s else s


def after_re(rx):
    def f(s, c):
        m = re.search(rx, s, re.S)
        return s[:m.end()] + c + s[m.end():] if m else s
    return f


# Where each page's end block goes, and where its top link goes.
END = {
    "/services/join-yrl/": after_re(r"<!-- INTERNAL LINKS -->.*?</ul>\n"),
    "/services/brokerage-comparison/": after_re(r'<div class="related-links">.*?</ul>\s*</div>\n'),
    "/blog/why-real-estate-agents-switch-brokerages-indianapolis/": before("<!-- AUTHOR BOX -->"),
    "/blog/why-join-a-real-estate-team-instead-of-going-independent/": before("<!-- AUTHOR BOX -->"),
}
START = {
    "/blog/why-real-estate-agents-switch-brokerages-indianapolis/": after_re(r"<!-- INTRO -->\s*<p>.*?</p>\n"),
    "/blog/why-join-a-real-estate-team-instead-of-going-independent/": after_re(r"<!-- INTRO -->\s*<p>.*?</p>\n"),
    "/services/brokerage-comparison/": after_re(r'<section class="page-hero">.*?<p class="hero-sub">.*?</p>\n'),
}

changed = 0
for url, _, _ in PAGES:
    f = url.strip("/") + "/index.html"
    s = open(f, encoding="utf-8").read(); s0 = s
    s = put(s, "FOR-AGENTS", block(url), END[url])
    if url in TOP:
        s = put(s, "AGENT-TOP", f"<!-- AGENT-TOP -->\n{TOP[url]}<!-- /AGENT-TOP -->\n", START[url])
    if s != s0:
        changed += 1
        if not DRY:
            open(f, "w", encoding="utf-8").write(s)
print(f"agent links: {changed} page(s) {'would change' if DRY else 'updated'}")
