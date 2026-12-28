#!/usr/bin/env python3
"""C-4 (Dec 2026 brief): one CTA treatment per page type.

Every covered page gets exactly:
  * one EARLY box   <!-- PAGE-CTA --> ... <!-- /PAGE-CTA -->   (under the Quick Answer, or
    before the first section heading when a page has none)
  * one END CTA     <!-- END-CTA -->  ... <!-- /END-CTA -->    (where the page's old closing
    CTA box / form section was)
plus the site-wide sticky bar (site-enhancements.js, unchanged).

Page type -> CTAs (brief table):
  glossary            early "Search homes" -> /search/          end  "Ask an agent a question" form   form_type glossary
  seller post/service early "Get a free home valuation"          end  "Talk to a listing agent" form    form_type seller
  buyer post/service  early "Search homes"                       end  "Talk to a buyer's agent" form    form_type buyer
  relocation          early "Plan your move: get a local agent" form (name, email, moving from, timeframe)
                      end   "Search homes"                                                             form_type relocation
  city / county / community / neighborhood / compare / best
                      early "See homes for sale in {Place}" -> /search/?q=...  end "Talk to an agent who works {Place}" form
                                                                                     form_type city / community
  market updates      early "Get a free home valuation"          end  "Search homes"

The place name always comes from the page's own data (H1, communities.json,
county_towns.json, data/local-post-tags.json), never typed here. /search/?q= is only used
for places the search filter understands (towns in county_towns.json, plus the ZIPs that
inject_city_cta.py used for Broad Ripple, Irvington, Camby and Eagle Creek); other places
link to the plain search and say which town they're in.

What it removes so each page keeps ONE early + ONE end CTA: the old CTA boxes in the main
column (div.cta-block, except the IDX listings slot, which is left alone), the city-page
CITY-CTA bar, the community "Selling a home in X?" info box, the services
"Ready to Take the Next Step?" form section, and the generic sidebar "Get in Touch" form.
Internal links that sat in a removed box (other than search / valuation / contact /
schedule / phone / email) are kept as a "Related:" line in the end CTA, so no crawlable
link is lost. Recruiting pages (C-6), agent pages (C-5), schools, guides and one-off root
pages are not touched.

Idempotent: re-running gives the same file. Run after any generator that rebuilds these
pages (it is in the inject chain of the GitHub Actions), and after inject_city_cta.py,
which it supersedes.
"""
import glob, html, json, os, re, sys
from urllib.parse import quote

ROOT = os.path.dirname(os.path.abspath(__file__))
os.chdir(ROOT)

EARLY = ("<!-- PAGE-CTA -->", "<!-- /PAGE-CTA -->")
ENDM = ("<!-- END-CTA -->", "<!-- /END-CTA -->")
PH = "\x00END-CTA-HERE\x00"

towns = json.load(open("county_towns.json"))
KNOWN = {re.sub(r"[^a-z0-9 ]", " ", t.lower()).strip(): t for lst in towns.values() for t in lst if t.strip()}
ZIPS = {"broad-ripple": "46220", "irvington": "46219", "camby": "46113", "eagle-creek": "46254"}
NO_TOWN = {"geist-reservoir", "geist", "center-grove", "bean-blossom"}   # no single town or ZIP fits
COMMUNITIES = {c["slug"]: c for c in json.load(open("communities.json"))["communities"]}
LOCAL_TAGS = {k: v for k, v in json.load(open("data/local-post-tags.json")).items() if not k.startswith("_")}

RECRUIT_SLUGS = {"join-yrl", "brokerage-comparison", "experienced-agents", "part-time-agents", "agent-training",
                 "commission-structure", "referral-program", "why-real-estate-agents-switch-brokerages-indianapolis",
                 "why-join-a-real-estate-team-instead-of-going-independent",
                 "yrl-agent-commission-structure-what-you-need-to-know"}
SKIP_SERVICES = {"free-home-valuation"}   # it IS the valuation tool
SELLER = re.compile(r"sell|seller|listing|valuation|home-worth|as-is|staging|pricing|fsbo|for-sale-by-owner|expired|probate|inherited|divorce|home-sale|short-sale|estate-sale|relocation-sale|foreclosure|behind-on-payments|net-sheet|downsiz|cash-buyers")
RELOC = re.compile(r"relocat|moving-to|moving-from|move-to-")
BUYER = re.compile(r"buy|first-time|mortgage|loan|down-payment|pre-approval|new-construction|new-home|open-house|homes-for-sale|luxury")
MARKET = re.compile(r"market-update|housing-market|market-forecast|year-in-review")
# Posts/services the path words don't settle. Homeowner topics -> seller (valuation first).
OVERRIDE = {
    "indiana-sales-disclosure-form": "seller",   # N-2: county form, sits beside the seller-disclosure post
    "moving-forward-senior-move-checklist-indianapolis": "seller", "managing-a-senior-move-indianapolis": "seller",
    "home-equity": "seller", "cma-vs-zestimate-indianapolis": "seller",
    "what-hurts-a-home-appraisal-in-indiana": "seller", "uad-3-6-appraisal-changes-indiana": "seller",
    "front-door-color-curb-appeal-indianapolis": "seller", "interior-paint-colors-indianapolis": "seller",
    "patio-furniture-care-curb-appeal-indianapolis": "seller", "white-kitchen-maintenance-indianapolis": "seller",
    "backyard-pools-outdoor-living-indianapolis": "seller", "radiant-heated-floors-worth-it-indianapolis": "seller",
    "family-friendly-home-design-indianapolis": "seller",
    "how-to-appeal-your-property-tax-assessment-in-indiana": "seller", "indiana-property-tax-caps-explained": "seller",
    "indiana-homestead-exemption-lower-property-taxes": "seller", "how-to-file-homestead-deduction-indiana-by-county": "seller",
    "indiana-property-tax-deductions-seniors": "seller", "single-senior-women-real-estate-indianapolis": "seller",
    "cost-of-living-in-indianapolis": "relocation", "what-county-is-it-in-indianapolis-area-towns-by-county": "relocation",
    "relocating-to-indianapolis-virtual-home-tours": "relocation",
}

GENERIC = re.compile(r"^(?:https?://(?:www\.)?yourrealtylink\.com)?(/search/|/property-search|/contact/|/schedule/|"
                     r"/services/free-home-valuation/|/home-value-estimator/|/instant-home-valuation/|/home-valuation|"
                     r"/services/join-yrl/|/agents/$|tel:|mailto:|#)")


def esc(t):
    return html.escape(t, quote=False).replace("'", "&#x27;")


def plain(x):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", x))).strip()


def search_url(q):
    return f"/search/?q={quote(q)}" if q else "/search/"


def town_q(name):
    """The search filter value for a place name, if the filter knows it."""
    return KNOWN.get(re.sub(r"[^a-z0-9 ]", " ", (name or "").lower()).strip())


# ── place data ────────────────────────────────────────────────────────────────
def h1_text(s):
    m = re.search(r"<h1[^>]*>(.*?)</h1>", s, re.S)
    return plain(m.group(1)) if m else ""


def city_place(s, slug):
    raw = h1_text(s)
    m = re.match(r"\s*([A-Z][\w.'’ -]+?)(?:,| Indiana| Indianapolis| Real Estate| Homes)", raw)
    town = m.group(1).strip() if m else slug.replace("-", " ").title()
    q = town_q(town) or (ZIPS.get(slug) if slug not in NO_TOWN else None)
    return {"name": town, "q": q, "in": None}


def neighborhood_place(s, slug):
    raw = h1_text(s)
    name = re.split(r" Indianapolis\b| &| Homes\b| Real Estate\b", raw)[0].strip() or slug.replace("-", " ").title()
    base = re.sub(r"-(indianapolis|indiana)$", "", slug)
    if base in ZIPS:
        return {"name": name, "q": ZIPS[base], "in": None}
    if base in NO_TOWN or not slug.endswith("-indianapolis"):
        return {"name": name, "q": None, "in": None}
    return {"name": name, "q": "Indianapolis", "in": "Indianapolis"}


def community_place(slug):
    c = COMMUNITIES.get(slug)
    if not c:
        return None
    city = c.get("mail_city") or c.get("city") or ""   # MLS listings use the mailing city
    q = town_q(city)
    return {"name": c["name"], "q": q, "in": q and city, "mail": bool(c.get("mail_city"))}


CITY_PAGES = {}   # "/cities/x/y/" -> place, filled before blog posts use it


# ── classification ────────────────────────────────────────────────────────────
def classify(path, s):
    """-> (kind, ctx) or None to skip. kind: glossary seller buyer relocation market place."""
    parts = path.split("/")
    sec = parts[0]
    if sec == "glossary" and len(parts) == 3:
        return "glossary", {"term": plain((re.search(r"<h1[^>]*>.*?<em>(.*?)</em>", s, re.S) or re.search(r"<h1[^>]*>(.*?)</h1>", s, re.S)).group(1))}
    if sec == "cities" and len(parts) == 4:
        slug = re.sub(r"-(indiana|indianapolis)-real-estate$", "", parts[2])
        return "place", {"places": [city_place(s, slug)], "form": "city"}
    if sec == "counties" and len(parts) == 3:
        name = parts[1].replace("-county-indiana-real-estate", "").replace("-", " ").title() + " County"
        return "place", {"places": [{"name": name, "q": None, "in": None}], "form": "city"}
    if sec == "communities" and len(parts) == 3:
        p = community_place(parts[1])
        return ("place", {"places": [p], "form": "community"}) if p else None
    if sec == "neighborhoods" and len(parts) == 3:
        return "place", {"places": [neighborhood_place(s, parts[1])], "form": "community"}
    if sec == "compare" and len(parts) == 3:
        title = h1_text(s).split(":")[0]
        names = [n.strip() for n in re.split(r"\s+vs\.?\s+", title) if n.strip()]
        places = [{"name": n, "q": town_q(n), "in": None} for n in names]
        return "place", {"places": places, "form": "city"}
    if sec == "best" and len(parts) == 3:
        m = re.match(r"neighborhoods-in-(.+)-indiana$", parts[1])
        if m:
            slug = m.group(1)
            name = town_q(slug.replace("-", " ")) or slug.replace("-", " ").title()
            if slug == "geist":
                name = "Geist"
            return "place", {"places": [{"name": name, "q": town_q(name), "in": None}], "form": "city"}
        return "place", {"places": [], "form": "city"}   # roundups: no single place
    if path == "senior-living/index.html":   # N-5: senior seller/buyer landing; valuation first
        return "seller", {"senior": True}
    if sec in ("blog", "services") and len(parts) == 3:
        slug = parts[1]
        if slug in RECRUIT_SLUGS or (sec == "services" and slug in SKIP_SERVICES):
            return None
        if MARKET.search(slug):
            return "market", {}
        if slug in OVERRIDE:
            return OVERRIDE[slug], {}
        if SELLER.search(slug):
            return "seller", {}
        if RELOC.search(slug):
            return "relocation", {}
        if sec == "blog":   # town guides: the one city page the post is tagged to
            tagged = [p for p in LOCAL_TAGS.get(slug, []) if p.startswith("/cities/")]
            if len(tagged) == 1 and tagged[0] in CITY_PAGES:
                return "place", {"places": [CITY_PAGES[tagged[0]]], "form": "city"}
        return "buyer", {}   # buyer paths, investing, neighbourhood/lifestyle guides
    return None


# ── markup ────────────────────────────────────────────────────────────────────
def hidden(path, interest):
    src = path.rsplit("/index.html", 1)[0]
    return (f' <input type="hidden" name="source_page" value="{esc(src)}">\n'
            f' <input type="hidden" name="interest_type" value="{esc(interest)}">\n')


def field(fid, name, label, kind="text", required=False, placeholder="", note=None):
    req = " required" if required else ""
    star = " *" if required else ""
    dn = f' data-note="{esc(note)}"' if note else ""
    ac = {"name": ' autocomplete="name"', "email": ' autocomplete="email"', "phone": ' autocomplete="tel"'}.get(name, "")
    if kind == "textarea":
        return (f' <label for="{fid}">{label}{star}</label>\n'
                f' <textarea id="{fid}" name="{name}"{req}{dn} placeholder="{placeholder}"></textarea>\n')
    return (f' <label for="{fid}">{label}{star}</label>\n'
            f' <input type="{kind}" id="{fid}" name="{name}"{req}{dn}{ac} placeholder="{placeholder}">\n')


def contact_rows(px):
    return (' <div class="form-row">\n <div>\n' + field(f"{px}-name", "name", "Name", required=True, placeholder="Your name")
            + ' </div>\n <div>\n' + field(f"{px}-email", "email", "Email", "email", True, "you@example.com")
            + ' </div>\n </div>\n')


def place_names(places):
    names = [p["name"] for p in places]
    if not names:
        return ""
    return names[0] if len(names) == 1 else ", ".join(names[:-1]) + " and " + names[-1]


def early_box(kind, ctx, path):
    if kind in ("seller", "market"):
        lead = ("<strong>What&rsquo;s your home worth in this market?</strong> Get a free valuation based on recent sales near you."
                if kind == "market" else
                "<strong>Thinking about selling the family home?</strong> See what it could sell for in today&rsquo;s market."
                if ctx.get("senior") else
                "<strong>Thinking about selling?</strong> See what your home could sell for in today&rsquo;s market.")
        return (f'{EARLY[0]}\n<div class="page-cta">\n <p class="page-cta-text">{lead}</p>\n'
                f' <div class="page-cta-actions"><a class="btn btn-primary" href="/services/free-home-valuation/">Get a free home valuation &rarr;</a></div>\n'
                f'</div>\n{EARLY[1]}\n')
    if kind in ("glossary", "buyer"):
        return (f'{EARLY[0]}\n<div class="page-cta">\n <p class="page-cta-text"><strong>Ready to look at homes?</strong> '
                f'Search active MLS listings across Central Indiana.</p>\n'
                f' <div class="page-cta-actions"><a class="btn btn-primary" href="/search/">Search homes &rarr;</a></div>\n'
                f'</div>\n{EARLY[1]}\n')
    if kind == "relocation":
        px = "rc"
        return (f'{EARLY[0]}\n<div class="page-cta page-cta--form">\n'
                f' <p class="page-cta-text"><strong>Plan your move: get a local agent</strong> '
                f'Tell us where you&rsquo;re coming from and when, and a Your Realty Link agent will help you plan it.</p>\n'
                f' <form class="ipg-lead-form" data-form-type="relocation">\n' + hidden(path, "Relocation")
                + contact_rows(px)
                + ' <div class="form-row">\n <div>\n'
                + field(f"{px}-from", "moving_from", "Moving from", placeholder="City, state", note="Moving from")
                + ' </div>\n <div>\n'
                + f' <label for="{px}-when">Timeframe</label>\n'
                f' <select id="{px}-when" name="timeframe" data-note="Timeframe">\n'
                '  <option value="">Choose one</option>\n  <option>In the next 3 months</option>\n'
                '  <option>3 to 6 months</option>\n  <option>6 to 12 months</option>\n  <option>Just researching</option>\n'
                ' </select>\n </div>\n </div>\n'
                ' <button type="submit">Get a local agent &rarr;</button>\n'
                ' <p class="form-note">No spam &middot; No obligation &middot; We respond personally</p>\n'
                f' </form>\n</div>\n{EARLY[1]}\n')
    # place
    places = ctx["places"]
    if not places:
        return (f'{EARLY[0]}\n<div class="page-cta">\n <p class="page-cta-text"><strong>Ready to look at homes?</strong> '
                f'Search active MLS listings across Central Indiana.</p>\n'
                f' <div class="page-cta-actions"><a class="btn btn-primary" href="/search/">Search homes &rarr;</a></div>\n'
                f'</div>\n{EARLY[1]}\n')
    btns = []
    for p in places:
        n = esc(p["name"])
        if p["q"] and p["in"]:      # place sits inside a searchable town
            btns.append(f'<a class="btn btn-primary" href="{search_url(p["q"])}">See homes for sale in {esc(p["in"])} &rarr;</a>')
        elif p["q"]:
            btns.append(f'<a class="btn btn-primary" href="{search_url(p["q"])}">See homes for sale in {n} &rarr;</a>')
        else:
            btns.append(f'<a class="btn btn-primary" href="/search/">Search homes &rarr;</a>')
    btns = list(dict.fromkeys(btns))
    one = places[0]
    if len(places) > 1:
        text = f"<strong>Weighing {esc(place_names(places))}?</strong> Browse active MLS listings in each."
    elif one["q"] and one["in"] and one.get("mail"):   # the mailing city is not the town it sits in
        text = (f"<strong>Shopping in {esc(one['name'])}?</strong> Listings here usually show "
                f"{esc(one['in'])} as the city, so start there.")
    elif one["q"] and one["in"]:
        text = (f"<strong>Shopping in {esc(one['name'])}?</strong> Browse active MLS listings in {esc(one['in'])}, "
                f"where {esc(one['name'])} is.")
    elif one["q"]:
        text = f"<strong>Shopping in {esc(one['name'])}?</strong> Browse active MLS listings there."
    else:
        text = (f"<strong>Shopping in {esc(one['name'])}?</strong> Search active MLS listings and narrow it down "
                f"by town or ZIP.")
    alt = ('<a class="page-cta-alt" href="/services/free-home-valuation/">Selling? See what your home is worth</a>')
    return (f'{EARLY[0]}\n<div class="page-cta">\n <p class="page-cta-text">{text}</p>\n'
            f' <div class="page-cta-actions">{"".join(btns)}{alt}</div>\n</div>\n{EARLY[1]}\n')


ESTIMATOR_SLOT = ("<!-- CLOSING-COST-ESTIMATOR: slot for a closing-cost estimator CTA (brief C-4). "
                  "Not built yet: it is separate work. -->\n")


def end_cta(kind, ctx, path, more):
    more_html = ""
    if more:
        more_html = (' <p class="end-cta-more">Related: '
                     + " &middot; ".join(f'<a href="{h}">{t}</a>' for h, t in more) + '</p>\n')
    if kind in ("relocation", "market"):
        lead = ("<strong>Ready to see what&rsquo;s for sale?</strong> Browse active MLS listings across Central Indiana."
                if kind == "relocation" else
                "<strong>Shopping, too?</strong> Browse active MLS listings across Central Indiana.")
        return (f'<div class="end-cta end-cta--link">\n <p class="page-cta-text">{lead}</p>\n'
                f' <div class="page-cta-actions"><a class="btn btn-primary" href="/search/">Search homes &rarr;</a></div>\n'
                + more_html + '</div>\n')
    px = "ec"
    if kind == "glossary":
        term = ctx.get("term") or "this term"
        return ('<section class="end-cta" id="ask-an-agent">\n <h2>Ask an agent a question</h2>\n'
                f' <p>Have a question about {esc(term)}, or about your own situation? Send it over and a '
                'Your Realty Link agent will get back to you.</p>\n'
                ' <form class="ipg-lead-form" data-form-type="glossary">\n'
                + hidden(path, f"Glossary question: {term}") + contact_rows(px)
                + field(f"{px}-msg", "message", "Your question", "textarea", True, "What would you like to know?")
                + ' <button type="submit">Send my question &rarr;</button>\n'
                ' <p class="form-note">No spam &middot; No obligation &middot; We respond personally</p>\n'
                ' </form>\n' + more_html + '</section>\n')
    tags = ""
    if kind == "seller" and ctx.get("senior"):   # keeps the senior page's own lead tags
        h2, form_type, interest = "Talk to a senior specialist", "seller", "Senior Living"
        intro = ("Selling the family home, buying your next one, or both? Tell us a little about your plans and "
                 "Janet or Elizabeth will reach out personally, no pressure.")
        msg_label, msg_ph, btn = ("How can we help?", "Downsizing, a 55+ community, selling the family home, timing",
                                  "Talk to a senior specialist")
        tags = ' <input type="hidden" name="tags" value="senior,downsizing">\n'
    elif kind == "seller":
        h2, form_type, interest = "Talk to a listing agent", "seller", "Sell a Home"
        intro = ("Tell us about your home and your timing. A Your Realty Link listing agent will follow up "
                 "with next steps, no pressure.")
        msg_label, msg_ph, btn = "Anything we should know?", "Address, timing, questions", "Talk to a listing agent"
    elif kind == "buyer":
        h2, form_type, interest = "Talk to a buyer&rsquo;s agent", "buyer", "Buy a Home"
        intro = ("Tell us what you&rsquo;re looking for (area, budget, timing) and a Your Realty Link buyer&rsquo;s "
                 "agent will follow up.")
        msg_label, msg_ph, btn = "What are you looking for?", "Area, budget, timing", "Talk to a buyer&rsquo;s agent"
    else:   # place
        places = ctx["places"]
        names = place_names(places)
        form_type = ctx["form"]
        if names:
            h2 = f"Talk to an agent who works {esc(names)}"
            intro = (f"Buying or selling in {esc(names)}? Tell us what you have in mind and a Your Realty Link agent "
                     "who knows the area will get back to you.")
            interest = f"Real Estate in {names}"
            if form_type == "community" and "communities/" in path:   # don't claim an agent already works every single subdivision
                h2 = f"Questions about {esc(names)}?"
                intro = ("Tell us what you have in mind, buying or selling, and a Your Realty Link agent will get back "
                         "to you with straight answers.")
        else:
            h2 = "Talk to a local agent"
            intro = ("Tell us where you&rsquo;re looking and what you have in mind, and a Your Realty Link agent who "
                     "knows the area will get back to you.")
            interest = "Real Estate"
        msg_label, msg_ph, btn = "What do you have in mind?", "Buying, selling, timing, questions", "Talk to a local agent"
    slot = ESTIMATOR_SLOT if kind in ("seller", "buyer") else ""
    return (f'<section class="end-cta" id="talk-to-an-agent">\n <h2>{h2}</h2>\n <p>{intro}</p>\n' + slot
            + f' <form class="ipg-lead-form" data-form-type="{form_type}">\n' + hidden(path, interest) + tags + contact_rows(px)
            + field(f"{px}-phone", "phone", "Phone (optional)", "tel", False, "317-555-1234")
            + field(f"{px}-msg", "message", msg_label, "textarea", False, msg_ph)
            + f' <button type="submit">{btn} &rarr;</button>\n'
            ' <p class="form-note">No spam &middot; No obligation &middot; We respond personally</p>\n'
            ' </form>\n' + more_html + '</section>\n')


# ── HTML surgery ──────────────────────────────────────────────────────────────
def balanced_end(s, start, tag="div"):
    """Index just past the </tag> closing the element that opens at s[start]."""
    depth, i = 0, start
    pat = re.compile(rf"<{tag}\b|</{tag}>")
    for m in pat.finditer(s, start):
        depth += 1 if m.group(0) != f"</{tag}>" else -1
        if depth == 0:
            e = m.end()
            if s[e:e + 1] == "\n":
                e += 1
            return e
    raise ValueError("unbalanced " + tag)


def line_start(s, i):
    j = s.rfind("\n", 0, i) + 1
    return j if s[j:i].strip() == "" else i


def collect_links(block, self_path, more):
    for m in re.finditer(r'<a\s[^>]*href="([^"]+)"[^>]*>(.*?)</a>', block, re.S):
        h = m.group(1)
        if GENERIC.match(h) or h.rstrip("/") == "/" + self_path.rsplit("/index.html", 1)[0]:
            continue
        h = re.sub(r"^https?://(www\.)?yourrealtylink\.com", "", h)
        t = re.sub(r"\s*(→|&rarr;|›|&rsaquo;)\s*$", "", plain(m.group(2))).strip()
        if t and all(h != x for x, _ in more):
            more.append((h, esc(t)))


def main_bounds(s):
    starts = [i for i in (s.find("<!-- QA-START -->"), s.find('<main'), s.find('<article class="blog-body'),
                          s.find('<div class="service-wrap')) if i >= 0]
    a = min(starts) if starts else s.find("</header>")
    ends = [i for i in (s.find('<aside class="content-sidebar', a), s.find('<aside class="blog-sidebar', a),
                        s.find('<aside class="comm-info', a), s.find("<footer", a)) if i >= 0]
    return a, min(ends)


def transform(path, s, kind, ctx):
    more = []
    # 1. pull out what an earlier run put in (keeping its Related links)
    m = re.search(re.escape(ENDM[0]) + r"(.*?)" + re.escape(ENDM[1]) + r"\n?", s, re.S)
    if m:
        mo = re.search(r'class="end-cta-more">(.*?)</p>', m.group(1), re.S)
        if mo:
            more.extend(re.findall(r'<a href="([^"]+)">(.*?)</a>', mo.group(1)))
        s = s[:m.start()] + PH + s[m.end():]
    s = re.sub(re.escape(EARLY[0]) + r".*?" + re.escape(EARLY[1]) + r"\n?", "", s, flags=re.S)
    s = re.sub(r"<!-- CITY-CTA -->.*?<!-- /CITY-CTA -->\n?", "", s, flags=re.S)
    removed_at = []
    # 2. services: the closing form section is the end slot
    i = s.find('<section class="cta-form-section')
    if i >= 0:
        e = balanced_end(s, i, "section")
        collect_links(s[i:e], path, more)
        a = line_start(s, i)
        s = s[:a] + ("" if PH in s else PH) + s[e:]
    # 3. CTA boxes in the main column (not the IDX listings slot)
    while True:
        a, b = main_bounds(s)
        mm = None
        for m in re.finditer(r'<div class="(cta-block[^"]*)"', s[a:b]):
            if "idx-listings" not in m.group(1):
                mm = m
                break
        if not mm:
            break
        i = a + mm.start()
        e = balanced_end(s, i, "div")
        collect_links(s[i:e], path, more)
        ls = line_start(s, i)
        # drop a "<!--CTA-->" comment line right above it
        prev = s.rfind("\n", 0, max(ls - 1, 0)) + 1
        if s[prev:ls].strip() in ("<!--CTA-->", "<!-- CTA -->"):
            ls = prev
        s = s[:ls] + "\x01" + s[e:]
        removed_at.append(ls)
    # community "Selling a home in X?" info box
    for m in list(re.finditer(r'<div class="info-box">\s*<strong>Selling a home in.*?</div>\n?', s, re.S))[::-1]:
        if "free-home-valuation" in m.group(0):
            s = s[:line_start(s, m.start())] + s[m.end():]
    # 4. generic sidebar form card
    for m in list(re.finditer(r'<div class="sidebar-card">\s*<div class="sidebar-card-header">Get in Touch</div>', s))[::-1]:
        e = balanced_end(s, m.start(), "div")
        if "ipg-lead-form" in s[m.start():e]:
            s = s[:line_start(s, m.start())] + s[e:]
    # 4b. blog sidebar contact card: team voice (it named Daniel on posts that aren't his)
    s = s.replace('<div class="sidebar-card-header">Talk to Daniel</div>', '<div class="sidebar-card-header">Talk to Our Team</div>')
    s = s.replace("Daniel can help &mdash; no pressure.", "Our team can help &mdash; no pressure.")
    s = s.replace("Talk to Daniel — no pressure, just honest answers.", "Talk to our team — no pressure, just honest answers.")
    s = s.replace("Reach Daniel directly — no scripts, no pressure.", "Reach our team directly — no scripts, no pressure.")
    # 5. where the end CTA goes
    if PH not in s:
        if "\x01" in s:
            k = s.rfind("\x01")
            s = s[:k] + PH + s[k + 1:]
        else:
            a, b = main_bounds(s)
            j = -1
            for pat in ("<!--FAQ-->", "<!-- FAQ -->", '<section class="faq-section', "<!--MORE-ARTICLES-->"):
                j = s.find(pat, a, b)
                if j >= 0:
                    break
            if j < 0:
                j = s.rfind("</main>", a, b + 8)
            if j < 0:
                return None, "no end anchor"
            j = line_start(s, j)
            s = s[:j] + PH + s[j:]
    s = s.replace("\x01", "")
    body = end_cta(kind, ctx, path, more)
    if path.startswith(("services/", "senior-living/")):   # end slot sits outside the content container
        body = f'<div class="container" style="max-width:860px;">\n{body}</div>\n'
    s = s.replace(PH, f"{ENDM[0]}\n{body}{ENDM[1]}\n")
    # 6. early box: under the Quick Answer, else before the first section heading
    box = early_box(kind, ctx, path)
    m = re.search(r"<!-- QA-END -->\n", s)
    if m and m.start() < s.find(ENDM[0]):
        s = s[:m.end()] + box + s[m.end():]
    else:
        a, b = main_bounds(s)
        h = s.find("<h2", a, b)
        if h < 0 or h > s.find(ENDM[0]):
            h = s.find(ENDM[0])
        h = line_start(s, h)
        s = s[:h] + box + s[h:]
    return s, None


def pages():
    out = []
    for p in sorted(glob.glob("**/index.html", recursive=True)):
        if p.startswith(("node_modules", "valuation-tool", "agents/")):
            continue
        out.append(p)
    return out


def main():
    dry = "--dry" in sys.argv
    only = [a for a in sys.argv[1:] if not a.startswith("--")]
    # city pages first: blog posts tagged to one city borrow its place data
    for p in glob.glob("cities/*/*/index.html"):
        s = open(p, encoding="utf-8").read()
        slug = re.sub(r"-(indiana|indianapolis)-real-estate$", "", p.split("/")[2])
        CITY_PAGES["/" + p.rsplit("index.html", 1)[0]] = city_place(s, slug)
    changed, kinds, problems = 0, {}, []
    for p in pages():
        if only and not any(o in p for o in only):
            continue
        s0 = open(p, encoding="utf-8").read()
        if 'http-equiv="refresh"' in s0 or re.search(r'<meta name="robots" content="noindex', s0):
            continue
        c = classify(p, s0)
        if not c:
            continue
        kind, ctx = c
        if p == "glossary/mibor/index.html":
            kind = "glossary-mibor"
        try:
            if kind == "glossary-mibor":   # S-3 search box is its early CTA; only the end form changes
                s, err = transform(p, s0, "glossary", ctx)
                if s:
                    s = re.sub(re.escape(EARLY[0]) + r".*?" + re.escape(EARLY[1]) + r"\n?", "", s, flags=re.S)
            else:
                s, err = transform(p, s0, kind, ctx)
        except ValueError as e:
            s, err = None, str(e)
        if err:
            problems.append((p, err))
            continue
        kinds[kind] = kinds.get(kind, 0) + 1
        if s != s0:
            changed += 1
            if not dry:
                open(p, "w", encoding="utf-8").write(s)
    print(f"page CTAs: {changed} pages {'would change' if dry else 'updated'}; by type: {kinds}")
    for p, e in problems:
        print("  skipped", p, "-", e)


if __name__ == "__main__":
    main()
