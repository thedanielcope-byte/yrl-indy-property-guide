#!/usr/bin/env python3
"""Search-snippet overrides (title + meta description) for pages that rank on page one
but get few clicks (from Search Console, Nov and Dec 2026). Applied to the finished HTML after the
generators run, so a rebuild can't undo them: title, og:title, twitter:title, description,
og:description, twitter:description. Idempotent. Runs in the GitHub Actions after
inject_gtag.py. Also adds a "Search MIBOR listings" call to action on the MIBOR glossary
page (people search "mibor", "mibor listings", "mibor property search").

Descriptions lead with the answer and only say what the page itself says.
"""
import glob, html, re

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
 "utilities/": (
  "Central Indiana Utility Lookup: Who Serves Your Town",
  "Who supplies electric, gas, water, sewer, trash and internet in each Central Indiana town: AES Indiana, Duke, CenterPoint, Citizens and more, with setup links."),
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

MIBOR_CTA = ('<!-- MIBOR-CTA -->\n <div class="info-box"><strong>Search MIBOR listings:</strong> browse every active MIBOR MLS listing '
             'in Indianapolis and Central Indiana, updated daily, on our <a href="/search/">home search</a>.</div>\n<!-- /MIBOR-CTA -->\n')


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
        s = re.sub(r"<!-- MIBOR-CTA -->.*?<!-- /MIBOR-CTA -->\n", "", s, flags=re.S)
        m = re.search(r"<!-- QA-END -->\n", s) or re.search(r'<div class="quick-answer">.*?</dl>\s*</div>\n?', s, re.S)
        if m:
            s = s[:m.end()] + MIBOR_CTA + s[m.end():]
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
