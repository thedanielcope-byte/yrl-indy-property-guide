# Indiana seller's disclosure form explainer (Nov 2026).
# Statute text: Indiana Code 32-21-5 (sections 1, 4, 7, 8.5, 9, 10, 11, 12, 13) and 32-21-6 (3, 5, 6),
# read via FindLaw ("current as of January 1, 2026"), cross-checked with the 2016 official text and
# the instructions printed on State Form 46234 (R8 / 7-25). Form update: Indiana Real Estate
# Dec 2026: forms.in.gov now serves R10 (9-26) at Download.aspx?id=16805.
# Commission LSA Document #25-627 (R9 / 2-26, final rule adopted 03-11-2026; effective date not
# stated, so the post only says "adopted in March 2026"). Lead paint: EPA real estate disclosure
# page (Section 1018 of Title X). Meth list: Indiana State Police clan lab address page. Sales
# Disclosure Form: IC 6-1.1-5.5 (DLGF memo, May 2021), IC 6-1.1-12-44 (SDF as a homestead
# deduction application), Hancock County assessor page. No airport distance stated (set by the
# commission; not verified). General information, not legal advice.
FL = "https://codes.findlaw.com/in/title-32-property/in-code-sect-"

POST = dict(
 slug="indiana-seller-disclosure-form",
 title="Indiana Seller's Disclosure Form, Explained (2026)",
 headline="Indiana Seller's Disclosure Form: What Sellers Have to Disclose",
 crumb="Indiana Seller's Disclosure Form",
 h1_html="Indiana Seller&rsquo;s Disclosure Form: <em>What You Have to Disclose</em>",
 desc=("What Indiana sellers must disclose on the seller's disclosure form, when it's due, who's exempt, "
       "and why it isn't the same as the county sales disclosure form."),
 date="2026-11-03", month="November 2026",
 category="Selling a Home", eyebrow="SELLING A HOME",
 focus="indiana seller disclosure form",
 hero_sub="Who has to fill out Indiana&rsquo;s Seller&rsquo;s Residential Real Estate Sales Disclosure, what it covers, when the buyer has to get it, and what you don&rsquo;t have to disclose, straight from the Indiana Code.",
 badges=["Selling a Home", "Indiana Law", "Updated 2026"],
 read_min=8,
 card_title="Indiana Seller's Disclosure Form",
 card_sub="What you have to disclose, when it's due, and who's exempt.",
 qa_heading="Indiana Seller&rsquo;s Disclosure at a Glance",
 qa_lead=("<strong>Do you have to fill out a seller&rsquo;s disclosure in Indiana?</strong> Yes, if you&rsquo;re selling a home with "
          "one to four units, unless the sale fits one of nine exemptions in IC 32-21-5-1. You complete and sign the Seller&rsquo;s "
          "Residential Real Estate Sales Disclosure (State Form 46234) and give it to the buyer <em>before</em> you accept an offer, "
          "reporting what you actually know about the home&rsquo;s condition. Selling as-is doesn&rsquo;t change that."),
 qa_facts=[
  ("Applies to", "Homes with 1&ndash;4 units (IC 32-21-5-1)"),
  ("The form", 'State Form 46234, free from the state: <a href="https://forms.in.gov/Download.aspx?id=16805" target="_blank" rel="noopener">download the current edition</a> (R10, 9-26)'),
  ("When it&rsquo;s due", "Before an offer is accepted (IC 32-21-5-10)"),
  ("Standard", "The seller&rsquo;s actual knowledge; not a warranty"),
  ("Late defect disclosure", "Buyer can cancel within 2 business days (IC 32-21-5-13)"),
  ("Not the same as", "The county Sales Disclosure Form, State Form 46021"),
 ],
 toc=[("who-needs", "Who Has to Complete It"), ("whats-on-it", "What the Form Asks"),
      ("timing", "When It&rsquo;s Due, and If Something Changes"), ("not-required", "What You Don&rsquo;t Have to Disclose"),
      ("other-disclosures", "Lead Paint and HOAs"), ("sdf", "Not the Same as the Sales Disclosure Form"),
      ("tips", "Tips for Filling It Out"), ("our-take", "Our Take")],
 body=f"""
 <p>If you&rsquo;re selling a house in Indiana, one of the first documents your listing broker will hand you is the Seller&rsquo;s Residential Real Estate Sales Disclosure: four pages of checkboxes covering everything from the furnace to the foundation. Here&rsquo;s how it works under Indiana law, what you do and don&rsquo;t have to disclose, and how to fill it out without creating problems for yourself later.</p>
 <p><em>This is general information, not legal advice; talk to a real estate attorney about your situation.</em> Statute references are to the 2026 Indiana Code.</p>

 <h2 id="who-needs">Who Has to Complete It (and Who&rsquo;s Exempt)</h2>
 <p>Indiana&rsquo;s disclosure law, <strong>IC 32-21-5</strong>, applies to the sale, exchange, installment contract or lease-with-option-to-buy of residential real estate with <strong>no more than four dwelling units</strong> (IC 32-21-5-1). That covers most single-family homes, condos, duplexes and fourplexes. The law does not apply to these transfers (IC 32-21-5-1(b)):</p>
 <ul>
 <li>Court-ordered transfers, including estate administration, foreclosure sales, bankruptcy trustee sales, eminent domain, specific performance, divorce decrees and property settlement agreements</li>
 <li>Sales by a lender that took the home at a foreclosure sale or through a deed in lieu of foreclosure</li>
 <li>Transfers by a fiduciary administering a decedent&rsquo;s estate, guardianship, conservatorship or trust</li>
 <li>Transfers from one co-owner solely to another co-owner</li>
 <li>Transfers solely to a spouse or a direct-line relative, such as a parent, child or grandchild, of at least one seller</li>
 <li>Transfers because the owner didn&rsquo;t pay federal, state or local taxes</li>
 <li>Transfers to or from a government entity</li>
 <li>The first sale of a home that has never been lived in, which generally covers a builder&rsquo;s sale of a brand-new home</li>
 <li>Transfers to a living trust</li>
 </ul>
 <p>Notice what isn&rsquo;t on that list: <strong>&ldquo;as-is.&rdquo;</strong> Selling <a href="/glossary/as-is-sale/">as-is</a> means you won&rsquo;t make repairs; it doesn&rsquo;t excuse you from disclosing what you know. Our guide to <a href="/blog/selling-a-house-as-is-in-indiana/">selling a house as-is in Indiana</a> covers the rest. If you&rsquo;re selling an inherited home, whether the fiduciary exemption applies can depend on whether you&rsquo;re selling as the estate&rsquo;s personal representative or as the new owner, so confirm with your attorney (our <a href="/services/estate-sales/">estate sales</a> page explains the process).</p>

 <h2 id="whats-on-it">What the Form Asks</h2>
 <p>The Indiana Real Estate Commission writes the form, but the statute sets the minimum (IC 32-21-5-7). Sellers have to disclose the <strong>known condition</strong> of:</p>
 <ul>
 <li>The foundation, mechanical systems, roof and structure</li>
 <li>The water and sewer systems, and any additions that may require improvements to the sewage disposal system</li>
 <li>Known contamination from manufacturing a controlled substance that hasn&rsquo;t been certified as decontaminated, and known meth manufacturing or meth-waste dumping in a home on the property</li>
 </ul>
 <p>The form also asks whether an airport is within a distance the commission sets, whether the property is near a military installation, whether it&rsquo;s inside a FEMA-mapped flood plain (if you personally know it is), whether it&rsquo;s in a locally designated historic district, and whether there&rsquo;s a conservation easement. It opens with condition checklists for appliances, the electrical system and water and sewer, with room to explain any problem you mark.</p>
 <p>The form uses Indiana&rsquo;s legal definition of a <strong>defect</strong>: a condition that would significantly hurt the property&rsquo;s value, significantly impair the health or safety of future occupants, or significantly shorten the home&rsquo;s expected life if it isn&rsquo;t repaired, removed or replaced (IC 32-21-5-4). It&rsquo;s State Form 46234, and the Indiana Real Estate Commission adopted an updated edition (R9) in March 2026, and the state&rsquo;s forms site now carries a newer R10 edition dated 9-26. Use the version your broker provides, or <a href="https://forms.in.gov/Download.aspx?id=16805" target="_blank" rel="noopener">download the current form from the State of Indiana</a>, rather than an old copy from a previous sale.</p>
 <p>Two things the form is <strong>not</strong>: it isn&rsquo;t a warranty, and it isn&rsquo;t a substitute for the buyer&rsquo;s own inspection (IC 32-21-5-9). The answers are the owner&rsquo;s representations, not the agent&rsquo;s (IC 32-21-5-7). More in our <a href="/glossary/sellers-disclosure/">seller&rsquo;s disclosure</a> glossary entry.</p>

 <h2 id="timing">When It&rsquo;s Due, and What Happens If Something Changes</h2>
 <p>You have to complete, sign and give the form to a prospective buyer <strong>before you accept their offer</strong> (IC 32-21-5-10(a)). Until both you and the buyer have signed it, an accepted offer isn&rsquo;t enforceable against the buyer (IC 32-21-5-10(c)). That&rsquo;s why it pays to have the signed form ready as soon as you list.</p>
 <p>If a buyer receives the form, or an amended form, <strong>after</strong> their offer is accepted and it discloses a defect, the buyer can cancel within <strong>two business days</strong> by delivering a written rescission to you or your agent, and gets their deposits back (IC 32-21-5-13). Another reason to get it right up front.</p>
 <p>Things can change between listing and closing. You don&rsquo;t violate the law because something changed after you delivered the form, but <strong>at or before closing</strong> you must either disclose any material change in the home&rsquo;s physical condition or certify that its condition is substantially the same as when you provided the form (IC 32-21-5-12(a)). The form&rsquo;s own instructions tell sellers to notify buyers in writing right away if they learn something that changes an answer. And if you genuinely don&rsquo;t know an answer, the law lets you say so, or give a clearly labeled, reasonable approximation based on what you actually know, as long as it isn&rsquo;t used to get around the disclosure rules (IC 32-21-5-12(b)).</p>
 <p>After closing, a missing form doesn&rsquo;t by itself undo the sale (IC 32-21-5-10(c)), but that&rsquo;s no strategy. Indiana protects sellers from errors that weren&rsquo;t within their actual knowledge, or that came from a public agency or a licensed professional&rsquo;s report they reasonably believed, as long as they weren&rsquo;t negligent in getting and passing on that information (IC 32-21-5-11). Leaving off a problem you know about isn&rsquo;t covered by that protection, and an undisclosed defect found during the buyer&rsquo;s <a href="/blog/contingencies-in-an-indiana-purchase-agreement/">inspection contingency</a> is a common way deals fall apart.</p>

 <h2 id="not-required">What You Don&rsquo;t Have to Disclose</h2>
 <p>Indiana has a separate law for <strong>&ldquo;psychologically affected&rdquo; property</strong> (IC 32-21-6). It covers a home where someone died, or that was the site of a felony, criminal organization (gang) activity, a firearm discharge involving an on-duty police officer, or illegal drug manufacturing or distribution (IC 32-21-6-3). Sellers and agents don&rsquo;t have to disclose those facts and aren&rsquo;t liable for declining to discuss them (IC 32-21-6-5 and -6), but they <strong>can&rsquo;t intentionally misrepresent</strong> them if a buyer asks directly (IC 32-21-6-6). That rule is about stigma, not physical condition: the disclosure form still asks about known meth-lab contamination that hasn&rsquo;t been certified as cleaned up, and the Indiana State Police keeps a public list of former lab addresses until about 90 days after a cleanup certificate is approved.</p>

 <h2 id="other-disclosures">Other Disclosures to Know: Lead Paint and HOAs</h2>
 <h3>Lead-based paint (homes built before 1978)</h3>
 <p>Federal law adds a second disclosure for most homes built before 1978. Before the buyer signs a contract, you must disclose any known lead-based paint or lead hazards, hand over any records or reports you have, give the buyer the EPA pamphlet <em>Protect Your Family From Lead in Your Home</em>, and include a Lead Warning Statement with the contract. Buyers get a 10-day window to test for lead, which the parties can lengthen or shorten in writing and the buyer can waive, and sellers must keep signed copies for three years (EPA, Section 1018 of Title X). See our <a href="/glossary/lead-based-paint-disclosure/">lead-based paint disclosure</a> explainer.</p>
 <h3>Homeowners associations</h3>
 <p>If the home is in an HOA, Indiana requires you to give the buyer, no later than 10 days before closing, notice that the property is in an HOA community, a copy of the recorded governing documents, a statement of whether there are assessments and how much, and the name and address of a board member, HOA agent or management contact (IC 32-21-5-8.5). An HOA can charge no more than $250 for a statement of unpaid assessments. More in our guide to <a href="/blog/buying-a-home-with-an-hoa-central-indiana/">buying a home with an HOA</a>.</p>

 <h2 id="sdf">Not the Same as the Indiana Sales Disclosure Form</h2>
 <p>Search for &ldquo;Indiana sales disclosure form&rdquo; and you&rsquo;ll often land on a different document. The <strong>Sales Disclosure Form (State Form 46021)</strong> is a separate filing under IC 6-1.1-5.5. It reports the sale price and terms to the county so the assessor has real sales data for property values, and it&rsquo;s filed with the county when the deed is recorded. It says nothing about condition, and the title company usually prepares it at closing. Buyers can also use it to apply for the homestead deduction if it&rsquo;s filed by January 15 of the year the taxes are first due (IC 6-1.1-12-44); our <a href="/blog/indiana-homestead-exemption-lower-property-taxes/">homestead guide</a> explains. Our <a href="/blog/indiana-sales-disclosure-form/">full guide to the Indiana Sales Disclosure Form</a> covers who signs it, the filing fee and the homestead section, and our <a href="/glossary/sales-disclosure-form/">glossary entry</a> has the short version.</p>

 <h2 id="tips">Tips for Filling It Out</h2>
 <ul>
 <li><strong>Do it yourself, and take your time.</strong> The form&rsquo;s instructions say to complete it yourself, answer every question truthfully, report all known conditions however you learned about them, and attach signed, dated pages if you need more room. Your agent can explain a question but shouldn&rsquo;t answer it for you.</li>
 <li><strong>Use &ldquo;unknown&rdquo; honestly.</strong> If you truly don&rsquo;t know, mark unknown. Don&rsquo;t use it to sidestep something you do know.</li>
 <li><strong>Document past repairs.</strong> If a problem was fixed, say so and attach the invoice or warranty. A documented basement repair reads very differently from a water stain a buyer&rsquo;s inspector finds on their own.</li>
 <li><strong>Consider a pre-listing inspection.</strong> It shows you what a buyer&rsquo;s inspector will likely find while you still have time to fix it or price around it. Our preferred inspector, <a href="/blog/housemaster-heartland-home-inspector-indianapolis/">HouseMaster Serving Heartland</a>, does pre-listing inspections, and our <a href="/services/pre-listing-prep/">pre-listing prep</a> page covers the rest. Keep in mind that anything an inspection turns up becomes something you know.</li>
 </ul>

 <h2 id="our-take">Our Take</h2>
 <p>The seller&rsquo;s disclosure protects you as much as the buyer: a complete, honest form sets expectations early and leaves less room for disputes after closing. When in doubt, disclose and explain. Our team can walk you through the form as part of our <a href="/services/home-selling-process/">home selling process</a>, and a real estate attorney can answer legal questions about your situation. Thinking about listing? <a href="/services/free-home-valuation/">Get a free home valuation</a> or <a href="/schedule/">book a call with our team</a>.</p>
""",
 faqs=[
  ("Is a seller's disclosure required in Indiana?",
   "Yes, for most sales of homes with one to four units (IC 32-21-5-1). Exemptions include court-ordered transfers, transfers by a fiduciary administering an estate or trust, sales by a lender after foreclosure, transfers between co-owners or to a spouse or direct-line relative, transfers to a living trust, and the first sale of a home that has never been lived in."),
  ("Can I sell my house as-is in Indiana without a disclosure?",
   "Generally, no. Selling as-is is not one of the exemptions in IC 32-21-5-1, so you still have to complete the Seller's Residential Real Estate Sales Disclosure and give it to the buyer before accepting an offer, unless your sale fits one of the listed exemptions. As-is only means you won't make repairs."),
  ("When does an Indiana seller have to give the buyer the disclosure form?",
   "Before accepting the buyer's offer (IC 32-21-5-10). If the buyer receives the form or an amended form after the offer is accepted and it discloses a defect, the buyer can cancel within two business days by delivering a written rescission and is entitled to the return of any deposits (IC 32-21-5-13)."),
  ("What happens if a seller leaves something off the disclosure?",
   "Indiana only protects sellers from errors that were not within their actual knowledge, or that came from a public agency or licensed professional they reasonably relied on, as long as they were not negligent in passing it along (IC 32-21-5-11). A seller who knowingly leaves out a defect doesn't get that protection and may face claims from the buyer. Talk to a real estate attorney about a specific situation."),
  ("Do I have to disclose a death in the house in Indiana?",
   "No. Under IC 32-21-6, a home where someone died, or that was the site of a felony or certain other events, is psychologically affected property, and sellers and agents are not required to disclose it. They may not intentionally misrepresent those facts if a buyer asks directly (IC 32-21-6-6)."),
  ("Is the seller's disclosure the same as the Indiana sales disclosure form?",
   "No. The seller's disclosure (State Form 46234) reports the home's known condition to the buyer. The Sales Disclosure Form (State Form 46021) is filed with the county under IC 6-1.1-5.5 to report the sale price for property assessments, is usually prepared by the title company at closing, and can double as the buyer's homestead deduction application."),
 ],
 sources=[
  ("Indiana General Assembly, Indiana Code (official)", "https://iga.in.gov/"),
  ("IC 32-21-5-1, applicability and exemptions", FL + "32-21-5-1.html"),
  ("IC 32-21-5-7, form contents", FL + "32-21-5-7.html"),
  ("IC 32-21-5-8.5, HOA disclosures", FL + "32-21-5-8-5.html"),
  ("IC 32-21-5-10, delivery before an offer is accepted", FL + "32-21-5-10.html"),
  ("IC 32-21-5-11, seller liability", FL + "32-21-5-11.html"),
  ("IC 32-21-5-12, changes before closing", FL + "32-21-5-12.html"),
  ("IC 32-21-5-13, buyer's right to cancel", FL + "32-21-5-13.html"),
  ("IC 32-21-6-3 and 32-21-6-6, psychologically affected property", FL + "32-21-6-6.html"),
  ("State of Indiana forms catalog, State Form 46234 (R10, 9-26)", "https://forms.in.gov/Download.aspx?id=16805"),
  ("Indiana Real Estate Commission, LSA Document #25-627 (State Form 46234, R9)", "https://www.in.gov/pla/rulesingov/lsa-document-25-627/"),
  ("EPA, lead-based paint real estate disclosure", "https://www.epa.gov/lead/real-estate-disclosure"),
  ("Indiana State Police, clandestine lab addresses", "https://www.in.gov/meth/clan-lab-addresses/"),
  ("Indiana DLGF memo on the Sales Disclosure Form (May 2021)", "https://www.in.gov/dlgf/files/memos/210526-Bennett-Memo-Legislative-Changes-Regarding-the-Sales-Disclosure-Form.pdf"),
  ("IC 6-1.1-12-44, sales disclosure form as a deduction application", "https://codes.findlaw.com/in/title-6-taxation/in-code-sect-6-1-1-12-44.html"),
  ("Hancock County, Sales Disclosure (State Form 46021)", "https://hancockin.gov/170/Sales-Disclosure"),
 ],
 related=[
  ("/blog/selling-a-house-as-is-in-indiana/", "Selling a House As-Is in Indiana"),
  ("/blog/contingencies-in-an-indiana-purchase-agreement/", "Contingencies in an Indiana Purchase Agreement"),
  ("/blog/closing-costs-in-indiana-what-sellers-need-to-know/", "Closing Costs in Indiana for Sellers"),
 ],
 cta=("Getting Ready to Sell?",
      "We&rsquo;ll walk you through the disclosure form, price your home for today&rsquo;s market, and help you get ahead of anything a buyer&rsquo;s inspector might find.",
      [("/services/free-home-valuation/", "Get a Free Home Valuation →", "btn-white"),
       ("/schedule/", "Book a Call With Our Team", "btn-outline")]),
 resources=[
  ("/services/home-selling-process/", "The Home Selling Process"),
  ("/services/pre-listing-prep/", "Pre-Listing Prep"),
  ("/glossary/sellers-disclosure/", "Seller's Disclosure (Glossary)"),
  ("/blog/probate-and-estate-home-sales-in-indianapolis/", "Probate and Estate Home Sales"),
 ],
 link_from=[
  ("blog/selling-a-house-as-is-in-indiana/index.html",
   'Wondering exactly what you still have to disclose? Our guide to the <a href="/blog/indiana-seller-disclosure-form/">Indiana seller&rsquo;s disclosure form</a> walks through who&rsquo;s exempt, what the form covers and when the buyer has to get it.'),
  ("services/pre-listing-prep/index.html",
   'Before you list, read our guide to the <a href="/blog/indiana-seller-disclosure-form/">Indiana seller&rsquo;s disclosure form</a>: what you have to disclose, when it&rsquo;s due and how to fill it out.'),
  ("blog/first-time-home-seller-tips-indianapolis/index.html",
   'Selling for the first time? Our explainer on the <a href="/blog/indiana-seller-disclosure-form/">Indiana seller&rsquo;s disclosure form</a> covers what you have to disclose and when.'),
 ],
 about={"@type": "State", "name": "Indiana"},
)
