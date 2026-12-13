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

N-3 (Phase 4, Dec 13 2026): RECRUIT-CHECKLIST ("what to compare", questions only) on the switch
post and the comparison page, RECRUIT-TEAM-TABLE on the team post, RECRUIT-FORM as the end CTA
on both posts, question H2s, and Janet (not Daniel) as the recruiting broker in their copy.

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

# ── N-3 (Phase 4): recruiting content refresh ───────────────────────────────
# A shared "what to compare" checklist (questions to ask, no numbers) on the switch post and
# the comparison page; a qualitative team / brokerage / independent table on the team post;
# the coffee form as the end CTA on both posts; body copy that named Daniel as the recruiting
# broker now names Janet; question-style H2s (Rule 10). Quick Answers live in ai-answers.json,
# FAQs in post-faqs.json.
CHECK_ITEMS = [
    ("Fees", "What will I pay every month and on every deal? Ask for every fee in writing: "
             "monthly, desk, technology, transaction, franchise and E&amp;O."),
    ("Cap and split", "How is the split structured? Is there an annual cap, what counts toward it, "
                      "and what do I pay once I reach it?"),
    ("Mentoring", "Who do I call when a deal goes sideways, and does the broker pick up? "
                  "Is there 1-on-1 help, or only group classes?"),
    ("Office access", "Where are the offices, and can I use them to meet clients, make copies "
                      "or drop off files?"),
    ("Tools", "Which tools come with my license there, like transaction management and email, "
              "and which ones do I pay for myself?"),
    ("Culture", "Do the agents help each other or compete? Ask two or three of them privately "
                "what it&rsquo;s like to work there."),
]


def checklist(heading):
    items = "\n".join(f" <li><strong>{k}.</strong> {v}</li>" for k, v in CHECK_ITEMS)
    return f"""<!-- RECRUIT-CHECKLIST -->
{heading}
 <ul class="recruit-checklist">
{items}
 </ul>
<!-- /RECRUIT-CHECKLIST -->
"""


TEAM_TABLE = """<!-- RECRUIT-TEAM-TABLE -->
 <h3 id="team-brokerage-independent">Team, brokerage or independent?</h3>
 <div style="overflow-x:auto;">
 <table class="data-table">
 <thead><tr><th scope="col"></th><th scope="col">Join a team</th><th scope="col">Your own business at a brokerage</th><th scope="col">Go independent</th></tr></thead>
 <tbody>
 <tr><td>Who finds your clients</td><td>The team shares leads, and you prospect too</td><td>You do, with the brokerage&rsquo;s name behind you</td><td>You do, entirely</td></tr>
 <tr><td>Paperwork and admin</td><td>Often shared with the team</td><td>You, with broker help and tools</td><td>You, or someone you pay</td></tr>
 <tr><td>Mentoring</td><td>The team leader and the broker</td><td>Your broker</td><td>Peers you find yourself</td></tr>
 <tr><td>Your share of each commission</td><td>Smallest; the team and the brokerage each take a share</td><td>Larger; set by your split and any cap</td><td>All of it, before your own costs</td></tr>
 <tr><td>Costs you cover</td><td>Usually the fewest</td><td>Your own marketing and dues, plus any brokerage fees</td><td>All of them</td></tr>
 <tr><td>Often a fit for</td><td>Newer agents who want leads and structure</td><td>Agents building their own book with support</td><td>Experienced agents ready to run every part of a business</td></tr>
 </tbody>
 </table>
 </div>
<!-- /RECRUIT-TEAM-TABLE -->
"""

JANET_QUOTE = (' <div class="highlight-box">\n'
               ' <p>"I want to assure you that I am not in competition with my agents. My focus is on building a real '
               'estate family — supporting agents so they can do their best work for clients."</p>\n'
               ' <cite>— Janet Giles-Schultz, Principal Broker, Your Realty Link</cite>\n'
               ' </div>\n')

RELATED_AGENTS = """<div class="sidebar-card-header">Related Reading</div>
 <div class="sidebar-card-body">
 <ul class="contact-list">
 <li><a href="/services/brokerage-comparison/">How to Compare Brokerages</a></li>
 <li><a href="/blog/yrl-agent-commission-structure-what-you-need-to-know/">YRL Agent Commission Structure</a></li>
 <li><a href="/services/agent-training/">Agent Training at Your Realty Link</a></li>
 </ul>"""

SWITCH = "blog/why-real-estate-agents-switch-brokerages-indianapolis/index.html"
TEAM = "blog/why-join-a-real-estate-team-instead-of-going-independent/index.html"
POST_CTA_RE = r' <!-- CTA BLOCK -->\n <div class="cta-block">.*?\n </div>\n </div>\n'


def post_common(t, slug):
    t = put(t, "<!-- RECRUIT-FORM -->", "<!-- /RECRUIT-FORM -->", form(f"blog/{slug}"), replace_re=POST_CTA_RE)
    t = t.replace('<a href="/services/join-yrl/#recruit-form" class="btn btn-primary btn-sm btn-full">Set up a coffee with Janet</a>',
                  '<a href="#recruit-form" class="btn btn-primary btn-sm btn-full">Set up a coffee with Janet</a>')
    t = re.sub(r'Updated [A-Z][a-z]+ 2026</p>', 'Updated December 2026</p>', t, count=1)
    t = re.sub(r'("dateModified": ")[0-9-]+(")', r'\g<1>2026-12-13\g<2>', t, count=1)
    return t


# Why agents switch brokerages
t = open(SWITCH, encoding="utf-8").read()
for old, new in [
    ('<h2 id="real-reasons">The Real Reasons Agents Switch</h2>', '<h2 id="real-reasons">Why Do Real Estate Agents Switch Brokerages?</h2>'),
    ('<h2 id="false-reasons">Reasons That Sound Good but Often Don\'t Hold Up</h2>', '<h2 id="false-reasons">Which Reasons to Switch Don\'t Hold Up?</h2>'),
    ('<h2 id="what-to-evaluate">What to Actually Evaluate Before You Move</h2>', '<h2 id="what-to-evaluate">What Should You Compare Before You Switch?</h2>'),
    ('<h2 id="when-to-stay">When Switching Isn\'t the Answer</h2>', '<h2 id="when-to-stay">When Is Switching Not the Answer?</h2>'),
    ('<h2 id="yrl-approach">What Your Realty Link Offers Agents</h2>', '<h2 id="yrl-approach">What Does Your Realty Link Offer Agents?</h2>'),
    ('<p>You work directly with Real Estate Broker <strong>Daniel Cope</strong> — not layers of management.',
     '<p>You work directly with Principal Broker <strong>Janet Giles-Schultz</strong>, not layers of management.'),
    ('There are no surprise fees.', 'There are no monthly, franchise, transaction or desk fees.'),
]:
    t = once(t, old, new)
# The evaluate section: the checklist replaces the five bold paragraphs, and the quote with a
# made-up dollar figure gives way to Janet's own words from the join page.
m = re.search(r'( <p>The agents who make confident, good moves tend to evaluate the same handful of things — carefully\.</p>\n)'
              r'.*?</div>\n', t, re.S)
if m and "<!-- RECRUIT-CHECKLIST -->" not in t:
    t = (t[:m.start()] + ' <p>The agents who make confident, good moves ask the same handful of questions, and get the '
         'answers in writing. Then they run the numbers against their last twelve months of business.</p>\n'
         + checklist(' <h3 id="compare-checklist">What to compare before you switch</h3>')
         + ' <p>Ask about the move itself too: what happens to your active listings and pending deals, and whether your '
         'current agreement has any non-compete or non-solicitation terms.</p>\n\n' + JANET_QUOTE + t[m.end():])
else:
    t = put(t, "<!-- RECRUIT-CHECKLIST -->", "<!-- /RECRUIT-CHECKLIST -->",
            checklist(' <h3 id="compare-checklist">What to compare before you switch</h3>'))
t = re.sub(r'<div class="sidebar-card-header">Related Reading</div>\n <div class="sidebar-card-body">\n <ul class="contact-list">.*?</ul>',
           lambda m_: RELATED_AGENTS.replace('/blog/yrl-agent-commission-structure-what-you-need-to-know/">YRL Agent Commission Structure',
                                              '/blog/why-join-a-real-estate-team-instead-of-going-independent/">Join a Team or Go Independent?'),
           t, count=1, flags=re.S)
t = post_common(t, "why-real-estate-agents-switch-brokerages-indianapolis")
open(SWITCH, "w", encoding="utf-8").write(t)

# Join a team vs going independent
t = open(TEAM, encoding="utf-8").read()
for old, new in [
    (" This isn't a sales pitch — it's an honest conversation about what <strong>joining a real estate team in Indianapolis</strong> actually looks like versus what going independent really means in practice. I've been on both sides of this equation, and I'll tell you what I've learned.</p>",
     " This isn't a sales pitch. It's an honest look at what <strong>joining a real estate team in Indianapolis</strong> actually looks like, and what going independent really means in practice.</p>"),
    ("The industry's high first-year dropout rate isn't random — it's largely a function of agents trying to do everything alone without the infrastructure to sustain it.",
     "That's a big part of why the first couple of years are so hard for agents who try to do everything alone."),
    ('<h2 id="reality-solo">The Reality of Going Solo in Real Estate</h2>', '<h2 id="reality-solo">What Is It Really Like to Go Solo in Real Estate?</h2>'),
    ('<h2 id="what-team-provides">What a Team Provides That You Can\'t Get Alone</h2>', '<h2 id="what-team-provides">What Does a Team Give You That You Can\'t Get Alone?</h2>'),
    ('<h2 id="commission-split">The Commission Split Question — What Actually Matters</h2>', '<h2 id="commission-split">How Should You Think About the Commission Split?</h2>'),
    ('<h2 id="yrl-model">Your Realty Link\'s Team Model Explained</h2>', '<h2 id="yrl-model">How Does Your Realty Link Work for Agents?</h2>'),
    ('<h2 id="who-thrives">Who Thrives at Your Realty Link</h2>', '<h2 id="who-thrives">Who Does Well at Your Realty Link?</h2>'),
    ('<h2 id="how-to-join">How to Join Your Realty Link</h2>', '<h2 id="how-to-join">How Do You Join Your Realty Link?</h2>'),
    ('<p>Our agents have access to professional marketing tools and listing resources, transaction support, and the experience of a broker who has worked through every kind of real estate situation the Indianapolis market produces. We serve buyers and sellers across Central Indiana — from Hamilton County in the north to Johnson County in the south, and across Marion, Hendricks, Hancock, and surrounding counties.</p>',
     '<p>There are no monthly, franchise, transaction or desk fees. You get 1-on-1 mentoring, Office 365 and Dotloop so you can work from anywhere, and offices to use: the main office on Southport Rd plus satellite offices in Irvington and Shelbyville. Our agents work across Central Indiana, from Hamilton County in the north to Johnson County in the south, and across Marion, Hendricks, Hancock and the surrounding counties.</p>'),
    ("rather than grinding through the statistics that wash most new agents out in the first two years.",
     "rather than grinding through the first two years alone."),
    ("Daniel Cope has those conversations personally, which means you're talking to the actual decision-maker and the person you'd be working with every day.",
     "Janet Giles-Schultz, our Principal Broker, has those conversations personally, so you're talking to the person who makes the decision."),
    ("If you're a licensed Indianan agent considering your next move,", "If you're a licensed Indiana agent considering your next move,"),
    ("<p>If you're a licensed Indiana agent considering your next move, visit <a href=\"/about/\">our About page</a> to learn more about Your Realty Link, or reach out directly to start a conversation.",
     "<p>If you're a licensed Indiana agent considering your next move, visit <a href=\"/about/\">our About page</a> to learn more about Your Realty Link, or use the form below to set up a coffee with Janet."),
]:
    t = once(t, old, new)
t = re.sub(r' <div class="highlight-box">\n <p>"I built Your Realty Link around a simple idea:.*?</div>\n', lambda m_: JANET_QUOTE, t, count=1, flags=re.S)
t = put(t, "<!-- RECRUIT-TEAM-TABLE -->", "<!-- /RECRUIT-TEAM-TABLE -->", TEAM_TABLE, anchor=" <!-- SECTION 3 -->")
t = re.sub(r'<div class="sidebar-card-header">Related Posts</div>\n <div class="sidebar-card-body">\n <ul class="contact-list">.*?</ul>',
           lambda m_: RELATED_AGENTS, t, count=1, flags=re.S)
t = post_common(t, "why-join-a-real-estate-team-instead-of-going-independent")
open(TEAM, "w", encoding="utf-8").write(t)

# Comparison page: the H2 the brief asks for, with the same checklist. It replaces the old
# "What Agents Should Actually Evaluate" paragraph (which used made-up 90%/80% splits).
c = open(COMP, encoding="utf-8").read()
CMP_HEAD = (' <h2 id="how-to-compare">How to Compare Real Estate Brokerages in Indianapolis</h2>\n'
            ' <p>Most comparisons start and end with the commission split, and that&rsquo;s a mistake. The split matters, '
            'but what you take home depends on every fee, the support you get when a deal gets hard, and whether you '
            'like working there. Ask every brokerage you&rsquo;re considering the same questions, get the answers in '
            'writing, and run them against your last twelve months of business.</p>')
m = re.search(r' <h2>What Agents Should Actually Evaluate</h2>\n <p>.*?</p>\n', c, re.S)
if m:
    c = c[:m.start()] + checklist(CMP_HEAD) + c[m.end():]
else:
    c = put(c, "<!-- RECRUIT-CHECKLIST -->", "<!-- /RECRUIT-CHECKLIST -->", checklist(CMP_HEAD))
c = once(c, "<p>Your Realty Link offers splits that let agents keep more of what they earn — without hidden caps, graduated tiers, or fine print that takes back what the headline number promised.</p>",
         "<p>Competitive splits and a cap, explained in your first conversation, so you know exactly what you keep before you move.</p>")
c = once(c, "<p>No desk fees. No technology fees. No franchise royalties. No monthly charges that drain your income whether you close deals or not. We make money when you make money.</p>",
         "<p>No monthly fees, no franchise fees, no transaction fees and no desk fees, so nothing drains your income in a slow month.</p>")
c = once(c, "<p>every active listing, technology tools, and marketing resources that help you serve your clients professionally without paying out of pocket for basic infrastructure.</p>",
         "<p>MIBOR MLS access plus Office 365 and Dotloop, so you can serve clients from the office, from home or from anywhere with wifi.</p>")
open(COMP, "w", encoding="utf-8").write(c)

words = len(re.sub(r"&[a-z]+;", "'", QA_LEAD).split())
print(f"recruiting blocks injected (join-yrl, brokerage-comparison, 3 recruiting posts; N-3 refresh); quick answer {words} words")
