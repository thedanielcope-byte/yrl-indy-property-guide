#!/usr/bin/env python3
"""C-6 (Dec 2026 brief): the recruiting page and the brokerage comparison page.

/services/join-yrl/ and /services/brokerage-comparison/ get:
  RECRUIT-TABLE  "How Your Realty Link Compares": only facts already printed on the join
                 page (no-fee rows, mentoring, offices, tools). No cap, split or fee numbers.
  RECRUIT-FORM   4-field recruiting form (name, phone, email, current brokerage) with a
                 "Keep this confidential" box ticked by default; button "Set up a coffee with
                 Janet". data-form-type="recruiting"; lead-form.js turns the box into a line in
                 the lead's message and normalises the GA4 interest to join_yrl.
join-yrl only:
  RECRUIT-FAQ    six questions answered from facts on the page, plus RECRUIT-FAQ-LD (FAQPage
                 JSON-LD built from the same strings, so the two always match).
  Quick Answer   40-60 word direct answer; the "Free consultation" fact (a buyer/seller
                 booking link) becomes "Set up a coffee with Janet" -> #recruit-form.
Comparison page: same Quick Answer link swap; the red CTA's first button becomes "Set up a
coffee with Janet".

Idempotent: marker blocks are replaced in place on a re-run; one-time text fixes only apply
when the old text is still there.
"""
import html
import json
import re
import sys

JOIN = "services/join-yrl/index.html"
COMP = "services/brokerage-comparison/index.html"

QA_LEAD = ("Your Realty Link is a MIBOR brokerage in Indianapolis for licensed agents who want to "
           "build their own business. There are no monthly, franchise, transaction or desk fees. "
           "You get 1-on-1 mentoring, a main office on Southport Rd with satellite offices in "
           "Irvington and Shelbyville, and Office 365 and Dotloop. Meet for coffee and see if "
           "it&rsquo;s a fit.")

TABLE = """<!-- RECRUIT-TABLE -->
 <h2 id="how-we-compare">How Your Realty Link Compares</h2>
 <p>What you pay, and what you get, when your license is with Your Realty Link.</p>
 <style>.recruit-table{width:100%;border-collapse:collapse;margin:6px 0 10px;font-size:.95rem}.recruit-table th,.recruit-table td{padding:12px 14px;border-bottom:1px solid #e2e2e2;text-align:left}.recruit-table thead th{background:#1a1a1a;color:#fff;font-weight:700}.recruit-table thead th:last-child{background:#c03926}.recruit-table td:last-child{font-weight:700}.recruit-table tbody tr:nth-child(even) td{background:#f7f7f7}</style>
 <div style="overflow-x:auto;">
 <table class="recruit-table">
 <thead><tr><th scope="col">What to compare</th><th scope="col">Your Realty Link</th></tr></thead>
 <tbody>
 <tr><td>Monthly fee</td><td>None</td></tr>
 <tr><td>Franchise fee</td><td>None</td></tr>
 <tr><td>Transaction fee</td><td>None</td></tr>
 <tr><td>Desk fee</td><td>None</td></tr>
 <tr><td>Mentoring</td><td>1-on-1</td></tr>
 <tr><td>Offices</td><td>Southport Rd (main office), plus Irvington and Shelbyville</td></tr>
 <tr><td>Tools</td><td>Office 365 and Dotloop</td></tr>
 </tbody>
 </table>
 </div>
 <p style="font-size:.92rem;color:#6e6e70;">Want the cap and split details? We share our numbers in a private conversation. <a href="#recruit-form" style="color:#c03926;font-weight:600;">Set up a coffee with Janet &rarr;</a></p>
<!-- /RECRUIT-TABLE -->
"""


def form(source_page):
    return f"""<!-- RECRUIT-FORM -->
<section class="cta-form-section" id="recruit-form">
 <div class="container">
 <h2>Set Up a Coffee With Janet</h2>
 <p>Tell us how to reach you and we&rsquo;ll set up a time to meet with Janet Giles-Schultz, our Principal Broker. Every conversation is confidential.</p>
 <form class="ipg-lead-form" data-form-type="recruiting">
 <input type="hidden" name="source_page" value="{source_page}">
 <input type="hidden" name="interest_type" value="Join Your Realty Link">
 <div class="form-row">
 <div>
 <label for="rf-name">Name *</label>
 <input type="text" id="rf-name" name="name" required autocomplete="name" placeholder="Your name">
 </div>
 <div>
 <label for="rf-phone">Phone *</label>
 <input type="tel" id="rf-phone" name="phone" required autocomplete="tel" placeholder="317-555-1234">
 </div>
 </div>
 <label for="rf-email">Email *</label>
 <input type="email" id="rf-email" name="email" required autocomplete="email" placeholder="you@example.com">
 <label for="rf-company">Current brokerage (optional)</label>
 <input type="text" id="rf-company" name="company" autocomplete="organization" placeholder="Where your license is now">
 <label for="rf-confidential" style="display:flex;align-items:center;gap:10px;margin:4px 0 16px;cursor:pointer;"><input type="checkbox" id="rf-confidential" name="confidential" value="yes" data-note="Keep this confidential" checked style="width:18px;height:18px;margin:0;flex:none;"> Keep this confidential</label>
 <button type="submit">Set up a coffee with Janet &rarr;</button>
 <p class="form-note">Confidential &middot; No pressure &middot; We respond personally</p>
 </form>
 </div>
</section>
<!-- /RECRUIT-FORM -->
"""


FAQ = [
    ("Does Your Realty Link charge monthly fees?",
     "No. Your Realty Link charges no monthly fees, and no franchise, transaction or desk fees "
     "either, so your costs stay low from day one. You pay a portion of your commission to the "
     "brokerage until you reach the annual cap. After that you pay nothing to the brokerage until "
     "the new year starts. We share the cap itself in a private conversation."),
    ("Are there desk or transaction fees?",
     "No. There are no desk fees and no transaction fees at Your Realty Link, and no monthly or "
     "franchise fees. You can still use the main office on Southport Rd and the satellite offices "
     "in Irvington and Shelbyville to drop off files, make copies, meet clients or hold a quick "
     "meeting."),
    ("What support do new agents get?",
     "You get 1-on-1 mentoring and direct access to 52+ years of real estate expertise whenever "
     "you need it. Your broker answers the phone when you're in the middle of a deal and need "
     "help. You also get Office 365 and Dotloop, so you can run your business from the office, "
     "from home or from anywhere with wifi."),
    ("Can I work from home?",
     "Yes. Agents get Office 365 and Dotloop access, so you can run your business from home or "
     "anywhere with wifi. Most agents work remotely and come into the office only when they need "
     "to meet someone, use the facilities or drop off a file."),
    ("Where are the offices?",
     "The main office is at 2302 E Southport Rd, Indianapolis, IN 46227, across from Long's "
     "Bakery. Your Realty Link also has satellite offices in Irvington and Shelbyville for "
     "dropping off files, making copies and holding quick meetings, so there is usually an "
     "office close to where you work."),
    ("How do I talk to Janet confidentially?",
     "Email Janet Giles-Schultz, our Principal Broker, at janet@yourrealtylink.com, call "
     "317-997-7404, or fill in the form on this page with “Keep this confidential” "
     "ticked. Every conversation is private and there's no pressure. One sit-down and one cup "
     "of coffee is enough to see if Your Realty Link is the right fit for your business."),
]


def faq_block():
    items = "\n".join(
        f""" <details class="faq-item">
 <summary>{html.escape(q, quote=False)}</summary>
 <div class="faq-answer">
 <p>{html.escape(a, quote=False)}</p>
 </div>
 </details>""" for q, a in FAQ)
    return f"""<!-- RECRUIT-FAQ -->
 <section class="faq-section">
 <h2>Questions Agents Ask About Joining</h2>
{items}
 </section>
<!-- /RECRUIT-FAQ -->
"""


def faq_ld():
    data = {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q,
                            "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}
    return ("<!-- RECRUIT-FAQ-LD -->\n<script type=\"application/ld+json\">\n"
            + json.dumps(data, ensure_ascii=False, indent=1) + "\n</script>\n<!-- /RECRUIT-FAQ-LD -->\n")


def put(s, start, end, block, anchor=None, before=True, replace_re=None):
    """Replace an existing marker block, else swap out replace_re, else insert at anchor."""
    if start in s:
        return re.sub(re.escape(start) + r".*?" + re.escape(end) + r"\n", lambda m: block, s, count=1, flags=re.S)
    if replace_re:
        new, n = re.subn(replace_re, lambda m: block, s, count=1, flags=re.S)
        if n:
            return new
    if anchor is None or s.count(anchor) != 1:
        sys.exit(f"anchor for {start} not found exactly once: {anchor!r}")
    i = s.index(anchor)
    return s[:i] + block + s[i:] if before else s[:i + len(anchor)] + block + s[i + len(anchor):]


def once(s, old, new):
    return s.replace(old, new, 1) if old in s else s


QA_FACT_OLD = '<div><dt>Free consultation</dt><dd><a href="/schedule/">Book a free consultation &rarr;</a></dd></div>'
QA_FACT_NEW = '<div><dt>Meet Janet</dt><dd><a href="#recruit-form">Set up a coffee with Janet &rarr;</a></dd></div>'
FORM_RE = r'<section class="cta-form-section">.*?</section>\n?'

# ── /services/join-yrl/ ──────────────────────────────────────────────────────
s = open(JOIN, encoding="utf-8").read()
s = re.sub(r'(<!-- QA-START -->.*?<p class="qa-lead">).*?(</p>)', lambda m: m.group(1) + QA_LEAD + m.group(2), s, count=1, flags=re.S)
s = once(s, QA_FACT_OLD, QA_FACT_NEW)
s = put(s, "<!-- RECRUIT-TABLE -->", "<!-- /RECRUIT-TABLE -->", TABLE,
        replace_re=r' <!-- COMPARE TABLE -->\n.*?</table>\n')
s = put(s, "<!-- RECRUIT-FAQ -->", "<!-- /RECRUIT-FAQ -->", faq_block(), anchor=" <!-- MAIN CTA -->")
s = put(s, "<!-- RECRUIT-FORM -->", "<!-- /RECRUIT-FORM -->", form("services/join-yrl"), replace_re=FORM_RE)
s = put(s, "<!-- RECRUIT-FAQ-LD -->", "<!-- /RECRUIT-FAQ-LD -->", faq_ld(), anchor="</head>")
# One-time fixes from the Aug 2026 "team voice" sweep, which turned Janet's own quote box and
# two sentences about the broker into "Our team" / "our team".
s = once(s, ' <h3>Our team</h3>\n <div class="title">Real Estate Broker — Your Realty Link</div>',
         ' <h3>Janet Giles-Schultz</h3>\n <div class="title">Principal Broker — Your Realty Link</div>')
s = once(s, "our team wants to hear from you.", "Janet wants to hear from you.")
s = once(s, "<p>our team answers the phone.", "<p>Your broker answers the phone.")
s = once(s, '<li><a href="/agents/">Meet Our Agents — Our team &amp; the YRL Team</a></li>',
         '<li><a href="/agents/">Meet Our Agents — the Your Realty Link Team</a></li>')
s = once(s, '<li><a href="/agents/">Meet Our Agents — Our team & the YRL Team</a></li>',
         '<li><a href="/agents/">Meet Our Agents — the Your Realty Link Team</a></li>')
s = once(s, ' <li><a href="/services/join-yrl/" target="_blank" rel="noopener">Join Us Page at yourrealtylink.com</a></li>\n', '')
open(JOIN, "w", encoding="utf-8").write(s)

# ── /services/brokerage-comparison/ ──────────────────────────────────────────
c = open(COMP, encoding="utf-8").read()
c = once(c, QA_FACT_OLD, QA_FACT_NEW)
c = put(c, "<!-- RECRUIT-TABLE -->", "<!-- /RECRUIT-TABLE -->", TABLE,
        anchor=" <h2>What Joining Your Realty Link Looks Like</h2>")
c = put(c, "<!-- RECRUIT-FORM -->", "<!-- /RECRUIT-FORM -->", form("services/brokerage-comparison"), replace_re=FORM_RE)
c = once(c, ' <a href="tel:3179977404" class="btn btn-white">Call 317-997-7404</a>\n <a href="/services/join-yrl/" class="btn btn-outline-white">Learn More About Joining YRL</a>',
         ' <a href="#recruit-form" class="btn btn-white">Set up a coffee with Janet &rarr;</a>\n <a href="tel:3179977404" class="btn btn-outline-white">Call 317-997-7404</a>')
open(COMP, "w", encoding="utf-8").write(c)

# ── The three recruiting posts: CTAs point at the coffee form (Track B, Janet) ──
# Body copy that still presents Daniel as the recruiting broker is left for N-3 (Phase 4).
POSTS = ["blog/why-real-estate-agents-switch-brokerages-indianapolis/index.html",
         "blog/why-join-a-real-estate-team-instead-of-going-independent/index.html",
         "blog/yrl-agent-commission-structure-what-you-need-to-know/index.html"]
SIDEBAR_NEW = """<div class="sidebar-card-header">Talk to Janet</div>
 <div class="sidebar-card-body">
 <p>Considering a move? Have a confidential conversation with Janet Giles-Schultz, our Principal Broker.</p>
 <ul class="contact-list">
 <li><span class="icon">📞</span> <a href="tel:3179977404">317-997-7404</a></li>
 <li><span class="icon">✉️</span> <a href="mailto:janet@yourrealtylink.com">janet@yourrealtylink.com</a></li>
 </ul>
 <a href="/services/join-yrl/#recruit-form" class="btn btn-primary btn-sm btn-full">Set up a coffee with Janet</a>
 </div>"""
END_CTA_NEW = """ <p>Have a confidential conversation with Janet Giles-Schultz, our Principal Broker. No pressure, just an honest look at whether Your Realty Link fits your business.</p>
 <div class="btn-group">
 <a href="/services/join-yrl/#recruit-form" class="btn btn-white">Set up a coffee with Janet &rarr;</a>
 <a href="tel:3179977404" class="btn btn-outline">📞 Call 317-997-7404</a>
 </div>"""
for p in POSTS:
    t = open(p, encoding="utf-8").read()
    t = re.sub(r'<div class="sidebar-card-header">Talk to Daniel</div>\n <div class="sidebar-card-body">\n.*?\n </div>',
               lambda m: SIDEBAR_NEW, t, count=1, flags=re.S)
    t = re.sub(r'(<div class="cta-block">\n <h3>[^<]*</h3>\n) <p>[^<]*Daniel[^<]*</p>\n <div class="btn-group">\n.*?\n </div>',
               lambda m: m.group(1) + END_CTA_NEW, t, count=1, flags=re.S)
    open(p, "w", encoding="utf-8").write(t)

words = len(re.sub(r"&[a-z]+;", "'", QA_LEAD).split())
print(f"recruiting blocks injected (join-yrl, brokerage-comparison, 3 recruiting posts); quick answer {words} words")
