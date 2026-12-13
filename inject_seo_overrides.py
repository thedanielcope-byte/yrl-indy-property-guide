#!/usr/bin/env python3
"""Search-snippet overrides (title + meta description) for pages that rank on page one
but get few clicks (from Search Console, Nov and Dec 2026). Applied to the finished HTML after the
generators run, so a rebuild can't undo them: title, og:title, twitter:title, description,
og:description, twitter:description. Idempotent. Runs in the GitHub Actions after
inject_gtag.py. Also turns the MIBOR glossary page into the MIBOR listings page (people
search "mibor listings", "mibor property search", "mibor homes for sale"): new H1, a search
box + "Search all MIBOR listings" button under it, a "How to search MIBOR listings" section
and one FAQ carried over from the retired MIBOR blog post (Dec 2026 brief S-3).

Descriptions lead with the answer and only say what the page itself says.
"""
import glob, html, json, re

SUFFIX = " | Your Realty Link"
LIMIT = 60   # longer titles get cut off in Google results
OVERRIDES = {
 "compare/greenwood-vs-franklin-vs-zionsville/": (
  "Greenwood vs Franklin vs Zionsville: Which Town Is Best?",
  "Greenwood for the shortest commute and shopping, Franklin for small-town value from the $200s, Zionsville for a brick-street village from the mid-$400s."),
 "compare/greenwood-vs-franklin/": (
  "Greenwood vs Franklin, Indiana: Which Is Better for You?",
  "Greenwood for a ~15-minute commute and Center Grove schools; Franklin for value from the $200s and a real courthouse-square town. Compared side by side."),
 "compare/carmel-vs-westfield/": (
  "Carmel vs Westfield, Indiana: Which Suburb Is Better?",
  "Carmel for walkability and resale prestige; Westfield for newer homes and more house per dollar. Prices, schools, commute and lifestyle compared."),
 "compare/zionsville-vs-carmel/": (
  "Zionsville vs Carmel, Indiana: Which Suburb Is Better?",
  "Same price tier, different feel: Zionsville is a historic brick-street village of about 30,000; Carmel is a city of about 110,000 with more shopping and homes."),
 "glossary/mibor/": (
  "MIBOR Listings: Search the MIBOR MLS Free",
  "Search every active MIBOR MLS listing in Central Indiana free on our home search, updated daily. Plus what MIBOR is: the Indianapolis-area REALTOR association."),
 "glossary/earnest-money-receipt/": (
  "Earnest Money Receipt: Your Proof of Deposit, Explained",
  "An earnest money receipt is your proof of deposit: the date, amount, how you paid and who holds the money, usually the title company. Why to keep it."),
 "glossary/common-area/": (
  "Common Area Meaning: What Counts as an HOA Common Area",
  "A common area is shared community property owned by HOA members, like pools, sidewalks and clubhouses. What's included and how it works in Central Indiana."),
 "glossary/model-home/": (
  "What Is a Model Home? Meaning and What to Watch For",
  "A model home is a builder's finished, decorated showcase of a floor plan, usually with upgrades beyond the base price. How to tell standard from extra."),
 "glossary/transfer-tax/": (
  "Does Indiana Have a Real Estate Transfer Tax? (No)", None),
 "services/free-home-valuation/": (
  "What's My Home Worth? Free Indianapolis Home Valuation",
  "How much is your house worth? Get a free, local home valuation (CMA) for Indianapolis, Hamilton, Johnson and Hendricks counties from Your Realty Link."),
 "best/small-towns-near-indianapolis/": (
  "10 Small Towns Near Indianapolis, 25 to 35 Minutes Out",
  "Zionsville, Danville, Fortville, Cicero, Lebanon and 5 more small towns near Indianapolis, with typical home prices and drive times to downtown compared."),
 # Nov 19 2026 audit: top-100 pages whose titles ran past ~62 chars only because of the
 # brand suffix. Same wording, suffix dropped (full_title() drops it when too long).
 "blog/indiana-property-tax-deductions-seniors/": (
  "Indiana Property Tax Deductions for Seniors — What to File", None),
 "blog/moving-from-chicago-to-indianapolis/": (
  "Moving from Chicago to Indianapolis: 2026 Guide", None),
 "blog/carpet-cleaning-tips-home-selling-indianapolis/": (
  "Carpet Cleaning Tips to Prep Your Home to Sell", None),
 "compare/carmel-vs-fishers/": (
  "Carmel vs. Fishers, Indiana: Which Suburb Is Better?", None),
 "best/best-indianapolis-suburbs-for-young-professionals/": (
  "Best Indianapolis Suburbs for Young Professionals (2026)", None),
 "best/best-indianapolis-suburbs-for-retirees/": (
  "Best Indianapolis Suburbs for Retirees (2026)", None),
 "compare/whitestown-vs-brownsburg/": (
  "Whitestown vs. Brownsburg, Indiana: Which Suburb Is Better?", None),
 "cities/marion-county/southport-indiana-real-estate/": (
  "Southport, IN Real Estate and Homes for Sale",
  "Southport, IN real estate on Indy's south side: affordable homes, easy I-65 access and Perry Township schools. Search Southport homes or get a valuation."),
 # Dec 7 2026 audit: page-one pages with near-zero CTR, rewritten around the queries each one
 # actually gets in Search Console (Nov 7 - Dec 4). transfer-tax, how-long-to-close and
 # zionsville-vs-carmel were left as they are (answer-first snippets already, rank 1-7).
 "blog/indiana-seller-disclosure-form/": (
  "Indiana Seller's Disclosure Form 46234 (2026), Explained",
  "Get the official Indiana seller's disclosure (State Form 46234), what you must disclose and when, who's exempt, and how it differs from the sales disclosure."),
 "utilities/": (   # N-8 (Dec 2026 brief): the page leads with a lookup table by city
  "Indiana Utility Lookup by City: Electric, Gas, Water",
  "Look up the electric, gas, water, sewer and trash provider for 62 Central Indiana cities in one table, with phone numbers and start-service links."),
 "blog/living-in-indianapolis-pros-and-cons/": (
  "Is Indianapolis a Good Place to Live? Pros and Cons (2026)",
  "Honest pros and cons of living in Indianapolis for 2026: affordable for a metro of 2.2 million, simple taxes, easy commutes, and the real trade-offs."),
 "blog/indiana-homestead-exemption-lower-property-taxes/": (
  "Indiana Homestead Exemption: Who Qualifies + Jan 15 Deadline",
  "Indiana's homestead deduction lowers your home's taxable value and caps the tax at 1% of assessed value. Who qualifies, how to file, and the Jan 15 deadline."),
 "blog/how-to-file-homestead-deduction-indiana-by-county/": (
  "How to File Indiana's Homestead Exemption, County by County",
  "File by January 15: where and how to file Indiana's homestead deduction in Marion, Hamilton, Hendricks, Johnson and 13 more counties, online or on Form 5473."),
 "blog/cost-of-living-in-indianapolis/": (
  "Cost of Living in Indianapolis (2026): Is It Expensive?",
  "Not by big-metro standards: prices run about 4.3% below the U.S. average and housing about 11% below. Rent, home prices, taxes and the salary you need in 2026."),
 "best/most-affordable-indianapolis-suburbs/": (
  "Cheapest Indianapolis Suburbs to Buy a Home (2026)",
  "The 8 most affordable Indianapolis suburbs for 2026, from Beech Grove and Lawrence to Shelbyville and Anderson: homes from the $150s, schools and commutes."),
 "blog/moving-to-indiana-checklist/": (
  "Moving to Indiana Checklist: BMV License, Plates, Homestead",
  "New to Indiana? You have 60 days to get an Indiana driver's license and title your car. What the BMV asks for, plus taxes, voting and the homestead deduction."),
 "glossary/warranty-deed/": (
  "What Is a Warranty Deed in Indiana?",
  "A warranty deed is the seller's legal guarantee that the title is clear, and a promise to defend it. Why it's the standard deed in most Indiana home sales."),
 "glossary/listing-agent/": (
  "Listing Agent: What They Do and How to Find a Home's Agent",
  "A listing agent represents the seller. What they do, how they differ from a buyer's agent, and how to find out who the listing agent is on any home for sale."),
}

MIBOR_H1 = "MIBOR Listings and What MIBOR Is"
MIBOR_POST = "/blog/mibor-listings-how-to-search-central-indiana-homes/"   # retired Dec 2026, stub -> here

# Under the H1: the line, a search box (same behavior as the home hero: /search/?q=...) and the
# primary button. form.hero-search-bar + links to /search/ are tracked as search_click by
# site-enhancements.js. Styles are inline so style.css (and every page's ?v=) stays untouched.
MIBOR_SEARCH = """<!-- MIBOR-SEARCH -->
 <p class="hero-sub">Search every active MIBOR MLS listing in Central Indiana, updated daily.</p>
 <form class="hero-search-bar mibor-search" role="search" onsubmit="event.preventDefault(); var q=this.querySelector('input').value.trim(); window.location.href='/search/'+(q?'?q='+encodeURIComponent(q):'');">
 <input type="text" placeholder="Address, city, ZIP or MLS #" aria-label="Search MIBOR listings by address, city, ZIP code or MLS number" autocomplete="off">
 <button type="submit">Search</button>
 </form>
 <p class="mibor-search-cta"><a href="/search/" class="btn btn-primary">Search all MIBOR listings &rarr;</a></p>
 <style>
 .mibor-search{display:flex;width:100%;max-width:560px;margin:0 0 14px;background:#fff;border-radius:12px;overflow:hidden;box-shadow:0 12px 30px rgba(0,0,0,.2)}
 .mibor-search:focus-within{outline:3px solid rgba(255,255,255,.6);outline-offset:2px}
 .mibor-search input{flex:1;min-width:0;border:none;outline:none;padding:15px 18px;font-size:1rem;font-family:inherit;color:#1a1a1a;background:transparent}
 .mibor-search button{border:none;background:var(--red);color:#fff;font-weight:700;font-size:1rem;font-family:inherit;padding:0 22px;cursor:pointer}
 .mibor-search button:hover{background:var(--red-dark)}
 .mibor-search-cta{margin:0 0 1.25rem}
 </style>
<!-- /MIBOR-SEARCH -->"""

# Unique material from the retired post, before "Why It Matters to You".
MIBOR_HOWTO = """<!-- MIBOR-HOWTO -->
 <h2 id="how-to-search">How to Search MIBOR Listings</h2>
 <p>Our <a href="/search/">MIBOR listing search</a> covers active listings in the MIBOR Broker Listing Cooperative&reg; (BLC&reg;), the MLS MIBOR runs for Central Indiana, in a map or list view. Use the search box at the top of this page, or go straight to results with a link like <a href="/search/?q=Greenwood">yourrealtylink.com/search/?q=Greenwood</a>. The search understands:</p>
 <ul>
 <li><strong>An address.</strong> A house number and street name are enough. You can skip the direction (N, S, E, W) and the street type (Rd, Ave, Dr).</li>
 <li><strong>A city or town</strong>, such as <a href="/search/?q=Fishers">Fishers</a> or <a href="/search/?q=Beech%20Grove">Beech Grove</a>.</li>
 <li><strong>A ZIP code</strong>, such as <a href="/search/?q=46227">46227</a> on the south side.</li>
 <li><strong>An MLS number.</strong> Type the eight-digit listing number, with or without &ldquo;MLS #,&rdquo; to jump straight to that home.</li>
 </ul>
 <p>You can combine them, such as a street name plus a city or ZIP. From the results you can narrow by price, bedrooms, bathrooms and property type. A free account on the search page lets you save homes and get email alerts for new listings, or our team can set up a search for you and send new matches.</p>
 <h3>Why you can&rsquo;t log into the MLS yourself</h3>
 <p>The BLC is a members-only system: MLS policy limits access to the people its rules authorize, generally brokers and the licensees who work for them. The public sees the same listings through <strong>IDX</strong> (Internet Data Exchange), the MLS policy that lets brokerages show each other&rsquo;s listings on their websites. IDX displays must refresh at least every 12 hours and name the listing brokerage, and a seller can choose to keep a listing off the internet. Our home search is an IDX feed of BLC listings, powered by Displet.</p>
 <h3>MIBOR&rsquo;s own public search</h3>
 <p>MIBOR&rsquo;s website also links to a free listing search at property.mibor.com. For open houses, our <a href="/services/open-houses/">open houses page</a> links to an upcoming open-house view of MIBOR&rsquo;s search. The listings come from the same BLC data either way; on a brokerage site, an agent can confirm a home&rsquo;s status in the MLS and book the showing.</p>
 <p style="font-size:.85rem;color:var(--gray);">Sources: <a href="https://www.nar.realtor/about-nar/policies/internet-data-exchange-idx" target="_blank" rel="noopener">NAR, Internet Data Exchange (IDX) policy</a> &middot; <a href="https://www.mibor.com/buyers-sellers/" target="_blank" rel="noopener">MIBOR, Buyers &amp; Sellers</a> &middot; <a href="https://www.mibor.com/join-mibor/broker-listings-cooperative/" target="_blank" rel="noopener">MIBOR, Broker Listing Cooperative&reg;</a></p>
<!-- /MIBOR-HOWTO -->
"""

MIBOR_FAQ_Q = "Can I search the MIBOR MLS myself?"
MIBOR_FAQ_A = ("Not directly. Access to the MLS is limited to users its rules authorize, generally brokers and the "
               "licensees who work for them. You can see the same listings through IDX searches on brokerage websites, "
               "like our home search, or through MIBOR's own free public search at property.mibor.com.")


def mibor_page(s):
    """Idempotent: marker blocks are replaced in place; the H1, FAQ and link clean-up check first."""
    s = re.sub(r"<!-- MIBOR-CTA -->.*?<!-- /MIBOR-CTA -->\n", "", s, flags=re.S)   # superseded by the hero search
    hero = re.search(r'<section class="page-hero">.*?</section>', s, re.S)
    h = hero.group(0)
    h = re.sub(r"<h1>.*?</h1>", f"<h1>{MIBOR_H1}</h1>", h, count=1, flags=re.S)
    if "<!-- MIBOR-SEARCH -->" in h:
        h = re.sub(r"<!-- MIBOR-SEARCH -->.*?<!-- /MIBOR-SEARCH -->", lambda m: MIBOR_SEARCH, h, count=1, flags=re.S)
    else:
        h = re.sub(r'<p class="hero-sub">.*?</p>', lambda m: MIBOR_SEARCH, h, count=1, flags=re.S)
    s = s[:hero.start()] + h + s[hero.end():]
    if "<!-- MIBOR-HOWTO -->" in s:
        s = re.sub(r"<!-- MIBOR-HOWTO -->.*?<!-- /MIBOR-HOWTO -->\n", lambda m: MIBOR_HOWTO, s, count=1, flags=re.S)
    else:
        s = s.replace(" <h2>Why It Matters to You</h2>", MIBOR_HOWTO + " <h2>Why It Matters to You</h2>", 1)
    # the retired post's "link_from" note
    s = re.sub(r'\s*<p><strong>Want to search MIBOR listings yourself\?</strong>.*?</p>\n', "\n", s, count=1, flags=re.S)
    if MIBOR_FAQ_Q not in s:
        item = (f'  <details class="faq-item">\n <summary>{html.escape(MIBOR_FAQ_Q, quote=False)}</summary>\n'
                f' <div class="faq-answer">\n <p>{html.escape(MIBOR_FAQ_A, quote=False)}</p>\n </div>\n </details>\n\n')
        s = s.replace("<h2>Frequently Asked Questions — MIBOR</h2>\n\n", "<h2>Frequently Asked Questions — MIBOR</h2>\n\n" + item, 1)
        q = ('{ "@type": "Question", "name": ' + json.dumps(MIBOR_FAQ_Q, ensure_ascii=False)
             + ', "acceptedAnswer": { "@type": "Answer", "text": ' + json.dumps(MIBOR_FAQ_A, ensure_ascii=False) + ' } },\n')
        s = s.replace('{ "@type": "FAQPage", "mainEntity": [\n', '{ "@type": "FAQPage", "mainEntity": [\n' + q, 1)
    assert MIBOR_POST not in s
    return s


def attr(s):
    return html.escape(s, quote=False).replace('"', "&quot;")


def full_title(t):
    return t + SUFFIX if len(t + SUFFIX) <= LIMIT else t


n = 0
for path, (title, desc) in OVERRIDES.items():
    f = path + "index.html"
    s = open(f, encoding="utf-8").read(); s0 = s
    T = attr(full_title(title))
    s = re.sub(r"<title>.*?</title>", f"<title>{T}</title>", s, count=1, flags=re.S)
    s = re.sub(r'(<meta property="og:title" content=")[^"]*', lambda m: m.group(1) + T, s, count=1)
    s = re.sub(r'(<meta name="twitter:title" content=")[^"]*', lambda m: m.group(1) + T, s, count=1)
    if desc:
        assert len(desc) <= 160, (path, len(desc))
        D = attr(desc)
        for pat in (r'(<meta name="description" content=")[^"]*', r'(<meta property="og:description" content=")[^"]*',
                    r'(<meta name="twitter:description" content=")[^"]*'):
            s = re.sub(pat, lambda m: m.group(1) + D, s, count=1)
    if path == "glossary/mibor/":
        s = mibor_page(s)
    if s != s0:
        open(f, "w", encoding="utf-8").write(s); n += 1
print("snippet overrides applied to", n, "pages")

# Dec 2026 audit: 300+ titles (mostly community, compare, city and school pages) ran past 60
# characters only because of the brand suffix. Drop the suffix site-wide wherever the full
# title is over LIMIT, so a generator rebuild can't bring the long versions back. agents/ is
# left to agent-pages.py; redirect stubs are skipped.
m = 0
for f in sorted(glob.glob("**/index.html", recursive=True)):
    if f.startswith(("agents/", "node_modules/", "valuation-tool/")):
        continue
    s = open(f, encoding="utf-8").read(); s0 = s
    if 'http-equiv="refresh"' in s[:4000]:
        continue
    mt = re.search(r"<title>(.*?)</title>", s, re.S)
    if not mt or not mt.group(1).strip().endswith(SUFFIX) or len(html.unescape(mt.group(1).strip())) <= LIMIT:
        continue
    short = mt.group(1).strip()[:-len(SUFFIX)]
    s = s[:mt.start()] + f"<title>{short}</title>" + s[mt.end():]
    for pat in (r'(<meta property="og:title" content=")([^"]*)', r'(<meta name="twitter:title" content=")([^"]*)'):
        s = re.sub(pat, lambda g: g.group(1) + (g.group(2)[:-len(SUFFIX)] if g.group(2).endswith(SUFFIX) else g.group(2)), s, count=1)
    if s != s0:
        open(f, "w", encoding="utf-8").write(s); m += 1
print("brand suffix dropped from", m, "long titles")
