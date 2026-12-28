#!/usr/bin/env python3
"""Put hand-written content on the kept community pages (Dec 2026 onward).

One data file per page, community_pages/<slug>.py, defining PAGE = dict(...). Every fact in it
must come from a source we opened (HOA, town, builder, county or school site, or our own closed
sales). This is NOT a page generator: it only rewrites pages that already exist, and it never
fills a gap with stock wording. If there is nothing real to say, archive the page instead
(archived-paths.json).

  python3 build_community_pages.py               apply every file
  python3 build_community_pages.py SLUG ...      apply only these
  python3 build_community_pages.py --check [..]  validate only, write nothing

Fields: title (<=60), desc (<=160), h1_em, hero_sub, badges[], intro (html), sections[(h2, html)],
glance[(label, value html)], faqs[(q, a)], sources[(label, url or None)], updated.
Optional: crumb (short name). Lead form, listing links, sibling block and nav are left alone.
Re-runnable. Afterwards: refresh_sitemap_lastmod.py, check_site_links.py, archived_pages.py --check.
"""
import glob, html, importlib.util, json, os, re, sys

REQ = ["title", "desc", "name", "h1_em", "hero_sub", "badges", "intro", "sections", "glance", "faqs", "sources", "updated"]
# Fair Housing + filler: describe the property, never who should live there.
BANNED = [r"family[- ]friendly", r"\bfamil(y|ies) (subdivision|neighborhood|community|home)", r"perfect for famil", r"\bsafe\b", r"\bcrime\b",
          r"sought[- ]after", r"\bnestled\b", r"\bboasts?\b", r"hidden gem", r"\bvibrant\b", r"dream home", r"proven marketing",
          r"good schools?", r"great schools?", r"top[- ]rated", r"highly rated", r"costs? you nothing", r"\bfree buyer", r"\bempty[- ]nest", r"young professional",
          r"\bchurch", r"exclusive community", r"walking distance"]


def load(slug):
    spec = importlib.util.spec_from_file_location("p", f"community_pages/{slug}.py")
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m.PAGE


def text(h):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", h))).strip()


def validate(slug, p):
    e = [f"missing {k}" for k in REQ if not p.get(k)]
    if e: return e
    if len(p["title"]) > 60: e.append(f"title {len(p['title'])}")
    if not 110 <= len(p["desc"]) <= 160: e.append(f"desc {len(p['desc'])}")
    if len(p["sections"]) < 2: e.append("needs 2+ sections")
    if len(p["faqs"]) < 2: e.append("needs 2+ faqs")
    if not [u for _, u in p["sources"] if u]: e.append("needs a linked source")
    alltext = " ".join([p["title"], p["desc"], p["hero_sub"], p["intro"]] + p["badges"] + [a + " " + b for a, b in p["sections"] + p["glance"] + p["faqs"]])
    for b in BANNED:
        m = re.search(b, text(alltext), re.I)
        if m: e.append(f"banned: {m.group(0)}")
    if text(alltext).count("\u2014"): e.append(f"{text(alltext).count(chr(0x2014))} em dashes")
    for u in re.findall(r'href="(/[^"#?]*)', alltext) + [u for _, u in p.get("more", [])]:
        if not os.path.exists("." + u + ("index.html" if u.endswith("/") else "")): e.append(f"dead link {u}")
    if not os.path.exists(f"communities/{slug}/index.html"): e.append("no such page")
    for tag in ("p", "ul", "li", "a", "strong"):
        if len(re.findall(rf"<{tag}[ >]", alltext)) != alltext.count(f"</{tag}>"): e.append(f"unbalanced <{tag}>")
    return e


def one(pattern, repl, s, what, flags=re.S):
    s, n = re.subn(pattern, lambda m: repl(m) if callable(repl) else repl, s, count=1, flags=flags)
    if n != 1: raise SystemExit(f"  could not find: {what}")
    return s


def apply(slug, p):
    path = f"communities/{slug}/index.html"
    s = open(path, encoding="utf-8").read()
    a = lambda t: html.escape(html.unescape(t), quote=True)
    # head
    s = one(r"<title>.*?</title>", f"<title>{html.escape(html.unescape(p['title']), quote=False)}</title>", s, "title")
    for attr, key in (('name="description"', "desc"), ('property="og:title"', "title"), ('property="og:description"', "desc"),
                      ('name="twitter:title"', "title"), ('name="twitter:description"', "desc")):
        s = one(rf'<meta {re.escape(attr)} content="[^"]*">', f'<meta {attr} content="{a(p[key])}">', s, attr)
    # FAQPage in the graph: rebuild from the visible FAQs, real characters only
    m = re.search(r'<script type="application/ld\+json">(.*?)</script>', s, re.S)
    g = json.loads(m.group(1))
    for n in g["@graph"]:
        if p.get("area_served") and "areaServed" in n: n["areaServed"] = p["area_served"]
        if n.get("@type") == "FAQPage":
            n["mainEntity"] = [{"@type": "Question", "name": text(q), "acceptedAnswer": {"@type": "Answer", "text": text(x)}} for q, x in p["faqs"]]
    ld = '{ "@context": "https://schema.org", "@graph": [\n ' + ",\n ".join(json.dumps(n, ensure_ascii=False) for n in g["@graph"]) + "\n ] }"
    s = s[:m.start(1)] + "\n " + ld + "\n " + s[m.end(1):]
    # hero
    s = one(r"<h1>.*?</h1>", f"<h1>{p['name']} <em>{p['h1_em']}</em></h1>", s, "h1")
    s = one(r'<p class="hero-sub">.*?</p>', f'<p class="hero-sub">{p["hero_sub"]}</p>', s, "hero-sub")
    s = one(r'(<div class="hero-badges">\n).*?(\n </div>)', lambda m: m.group(1) + " " + " ".join(f'<span class="hero-badge">{b}</span>' for b in p["badges"]) + m.group(2), s, "badges")
    s = one(r'<p class="hero-reviewed">.*?</p>', f'<p class="hero-reviewed">Written by the Your Realty Link team &middot; MIBOR members &middot; Updated {p["updated"]}</p>', s, "reviewed")
    # body: intro, then the existing PAGE-CTA block, then our sections up to the lead form
    cta = re.search(r"<!-- PAGE-CTA -->.*?<!-- /PAGE-CTA -->", s, re.S).group(0)
    secs = "\n\n".join(f" <h2>{h}</h2>\n {b.strip()}" for h, b in p["sections"])
    src = " &middot; ".join(f'<a href="{a(u)}" target="_blank" rel="noopener">{l}</a>' if u else l for l, u in p["sources"])
    body = (f'<main class="content-main">\n\n<!-- COMMUNITY-BODY -->\n {p["intro"].strip()}\n\n\n{cta}\n{secs}\n\n'
            f' <p style="font-size:.85rem;color:var(--mid)"><strong>Sources:</strong> {src}. Checked {p["updated"]}. Fees, rules and school boundaries change, so confirm them for the exact address before you buy.</p>\n'
            f'<!-- /COMMUNITY-BODY -->\n\n<!-- END-CTA -->')
    s = one(r'<main class="content-main">.*?<!-- END-CTA -->', body, s, "main body")
    faq = "\n".join(f'<details class="faq-item">\n<summary>{q}</summary>\n<div class="faq-answer"><p>{x}</p></div>\n</details>' for q, x in p["faqs"])
    s = one(r'<section class="faq-section">.*?</section>', f'<section class="faq-section">\n <h2>{p["name"]} FAQs</h2>\n{faq}\n </section>', s, "faq")
    gl = "\n".join(f'<li><span class="ci-k">{k}</span><span class="ci-v">{v}</span></li>' for k, v in p["glance"])
    s = one(r'(<ul class="ci-list">\n).*?(\n</ul>)', lambda m: m.group(1) + gl + m.group(2), s, "glance")
    if p.get("more"):   # city + county links under "Explore More", when the page's own were for the wrong place
        li = "\n".join(f' <li><a href="{u}">{l}</a></li>' for l, u in p["more"])
        s = one(r'(<h3>Explore More Central Indiana Real Estate</h3>\n <ul>\n)(?: <li><a href="/(?:cities|counties)/[^\n]*\n)+', lambda m: m.group(1) + li + "\n", s, "explore links")
    old = open(path, encoding="utf-8").read()
    if s != old: open(path, "w", encoding="utf-8").write(s)
    return s != old


if __name__ == "__main__":
    args = [x for x in sys.argv[1:] if not x.startswith("--")]
    slugs = args or sorted(os.path.basename(f)[:-3] for f in glob.glob("community_pages/*.py"))
    pages = {x: load(x) for x in slugs}
    bad = {x: v for x, v in ((x, validate(x, p)) for x, p in pages.items()) if v}
    for x, v in bad.items(): print("X", x, v)
    if bad: sys.exit(1)
    if "--check" in sys.argv: print(len(slugs), "ok"); sys.exit()
    print("updated", sum(apply(x, p) for x, p in pages.items()), "of", len(slugs))
