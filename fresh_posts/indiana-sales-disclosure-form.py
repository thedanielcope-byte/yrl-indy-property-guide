# Indiana Sales Disclosure Form (State Form 46021) guide. Dec 13 2026, brief N-2 (Phase 4).
# Why: "indiana sales disclosure form 2026" 14 impr @6.3, "...instructions" 12 @8.8, "indiana sales
# disclosure form" 11 @16.8 (28d to Dec 5 2026) all landed on the seller's-disclosure post, and
# /glossary/sales-disclosure-form/ had 145 impr @17.0 with 0 clicks. This post takes the county-form
# queries so the seller's-disclosure post can stay about the seller's property disclosure.
# Sources (checked Dec 13 2026; every factual sentence traces to one of these, all State of Indiana):
# - DLGF Sales Disclosure Form page: lists "46021 ... Sales Disclosure Form", the instructions, 55632
#   (Part 1(A)), 57017/57018 addenda; "Please contact your county assessor for submission instructions."
# - DLGF instructions PDF (marked "Revised July 20, 2021"): Part 1 sections A-G transaction, H preparer,
#   I seller, J buyer; Part 2 assessor verifies items 1-14 and stamps; Part 3 auditor collects the fee;
#   one transferor and one transferee signing is sufficient; section J "Deduction application" ("The SDF
#   may be used to apply for the Homestead Deduction (IC 6-1.1-12-37)"), last 5 digits of SSN (and
#   spouse's), primary-residence box; notify the auditor within 60 days of losing eligibility or owe
#   back taxes plus a 10% civil penalty; "A transfer of property for no consideration or rerecording a
#   prior transaction to correct an error is NOT considered a conveyance"; omitting/falsifying is a
#   Level 5 felony. NOTE: the PDF still says the fee is $10.00 (out of date, see the memo).
# - Indiana Code 2026 (iga.in.gov), IC 6-1.1-5.5: -3(b) all parties complete and sign before filing the
#   conveyance with the auditor, submit to the assessor first, assessors/auditors may not refuse an
#   electronic SDF; -4(a) $20 fee to the county auditor, -4(b) no fee for transfers to a charity and
#   compulsory transfers (foreclosure, divorce, court order, condemnation, probate) and partitions;
#   -5(a) DLGF prescribes the form; -6 auditor won't accept / recorder won't record without it;
#   -9 signed under penalties of perjury; -10 Level 5 felony; -12 penalty for an incomplete or
#   inaccurate form not corrected within 30 days of notice: greater of $100 or 0.025% of the price.
#   IC 6-1.1-12-44: January 15 timing for an SDF used as a deduction application.
# - DLGF memo May 26 2021: "Beginning July 1, 2021, the SDF filing fee will be increased from $10 to $20".
# - DLGF 2025 presentation (Sales Disclosure Form overview): data collected "to assist with the study
#   of fair market value and the true tax value of properties in Indiana"; addenda 57017/57018 are
#   "exclusively available for use by local assessing officials".
# - The form PDF itself (forms.in.gov id=16790, fetched Dec 13 2026 with a browser user agent):
#   "State Form 46021 (R14 / 1-23)", "Prescribed by Department of Local Government Finance", "PART 1 -
#   To be completed by BUYER/GRANTEE and SELLER/GRANTOR", Section J "DEDUCTION APPLICATION" lists the
#   homestead deduction and asks for the last five digits of the SSN (claimant and spouse).
# NOT STATED: who pays the fee (not in the statute). No county-specific steps are stated.
# General information, not legal or tax advice.
IC = "https://iga.in.gov/laws/2026/ic/titles/6"

POST = dict(
 slug="indiana-sales-disclosure-form",
 title="Indiana Sales Disclosure Form (State Form 46021), Explained",
 headline="Indiana Sales Disclosure Form (State Form 46021), Explained",
 crumb="Indiana Sales Disclosure Form",
 h1_html="Indiana Sales Disclosure Form: <em>What It Is and Who Files It</em>",
 desc=("Indiana's Sales Disclosure Form (State Form 46021): who fills it out, when it's filed, the $20 fee, "
       "and how buyers use it for the homestead deduction."),
 date="2026-12-13", month="December 2026",
 category="Selling a Home", eyebrow="BUYING &amp; SELLING",
 focus="indiana sales disclosure form",
 hero_sub="The county form that reports your sale, not the seller&rsquo;s disclosure about the house. Here&rsquo;s who signs it, when it&rsquo;s filed, what it costs and where to get the official copy.",
 badges=["Indiana Law", "State Form 46021", "Buyers and Sellers"],
 read_min=7,
 card_title="Indiana Sales Disclosure Form",
 card_sub="State Form 46021: who files it, the fee and the homestead section.",
 qa_heading="The Sales Disclosure Form at a Glance",
 qa_lead=("<strong>What is the Indiana Sales Disclosure Form?</strong> It&rsquo;s State Form 46021, the state form that "
          "reports a property sale to the county. The buyer and seller both complete and sign it, and it goes to the "
          "county assessor and then the county auditor before the deed is filed. The official form and instructions "
          "come from the Indiana DLGF."),
 qa_facts=[
  ("Form", "State Form 46021 (R14 / 1-23), prescribed by the DLGF"),
  ("Who signs", "The buyer and the seller (IC 6-1.1-5.5-3)"),
  ("Filed", "With the county assessor, then the auditor, before the deed"),
  ("Fee", "$20 for most sales (IC 6-1.1-5.5-4)"),
  ("Homestead", "Buyers can apply for the homestead deduction on it"),
 ],
 toc=[("what-it-is", "What It Is"), ("not-the-same", "Not the Seller&rsquo;s Disclosure"),
      ("who-fills-it-out", "Who Fills It Out"), ("when-where", "When and Where It&rsquo;s Filed"),
      ("fee", "The Filing Fee"), ("get-the-form", "Where to Get the Form"),
      ("homestead", "The Homestead Deduction"), ("exempt", "Transfers That Don&rsquo;t Need One"),
      ("mistakes", "If It&rsquo;s Wrong or Missing"), ("how-we-help", "How We Help")],
 body=f"""
 <p>Buy or sell a home in Indiana and you&rsquo;ll see two forms with &ldquo;disclosure&rdquo; in the name. They do different jobs. The seller&rsquo;s disclosure tells the buyer about the home&rsquo;s condition. The <strong>Sales Disclosure Form</strong> tells the county about the sale. Here&rsquo;s what the sales disclosure form is, who fills it out, when it&rsquo;s filed, what it costs, and how buyers use it to apply for the homestead deduction.</p>
 <p><em>This is general information from the State of Indiana&rsquo;s own sources, not legal or tax advice.</em> Statute references are to the 2026 Indiana Code.</p>

 <h2 id="what-it-is">What Is the Indiana Sales Disclosure Form?</h2>
 <p>The Sales Disclosure Form is <strong>State Form 46021</strong>; the current edition is marked R14 / 1-23. The Indiana Department of Local Government Finance (DLGF) prescribes it (IC 6-1.1-5.5-5), and the parties to a sale of real property complete and sign it before the deed is filed with the county (IC 6-1.1-5.5-3). It reports the details of the transaction, including the price, to the county. According to the DLGF, the sales data is collected to help study the fair market value and true tax value of property in Indiana, the values your <a href="/glossary/assessed-value/">assessed value</a> is built on.</p>

 <h2 id="not-the-same">Is It the Same as the Seller&rsquo;s Disclosure?</h2>
 <p>No. They&rsquo;re different forms with similar names.</p>
 <div style="overflow-x:auto;">
 <table class="data-table">
 <thead><tr><th scope="col"></th><th scope="col">Seller&rsquo;s disclosure</th><th scope="col">Sales Disclosure Form</th></tr></thead>
 <tbody>
 <tr><td>State form</td><td>State Form 46234</td><td>State Form 46021</td></tr>
 <tr><td>What it covers</td><td>The home&rsquo;s known condition</td><td>The sale and its terms</td></tr>
 <tr><td>Who fills it out</td><td>The seller</td><td>The buyer and the seller</td></tr>
 <tr><td>Who gets it</td><td>The buyer</td><td>The county assessor and auditor</td></tr>
 <tr><td>When</td><td>Before the seller accepts an offer</td><td>Before the deed is filed</td></tr>
 </tbody>
 </table>
 </div>
 <p>Our guide to the <a href="/blog/indiana-seller-disclosure-form/">Indiana seller&rsquo;s disclosure form</a> covers the condition report, who&rsquo;s exempt and how to fill it out.</p>

 <h2 id="who-fills-it-out">Who Fills Out the Sales Disclosure Form?</h2>
 <p>Both sides. Indiana law says all the parties to the conveyance must complete and sign a sales disclosure form (IC 6-1.1-5.5-3). The DLGF instructions split the form into three parts:</p>
 <ul>
 <li><strong>Part 1</strong> is for the buyer and seller: the transaction details, the person who prepared the form, the seller&rsquo;s information and the buyer&rsquo;s information.</li>
 <li><strong>Part 2</strong> is for the county assessor, who verifies the form and stamps it.</li>
 <li><strong>Part 3</strong> is for the county auditor, who collects the filing fee.</li>
 </ul>
 <p>When there are more than two parties, the instructions say it&rsquo;s enough for one seller and one buyer to sign. You sign under penalties of perjury (IC 6-1.1-5.5-9), so read it before you sign, even when someone else prepared it.</p>

 <h2 id="when-where">When and Where Is It Filed?</h2>
 <p>Before the deed. The parties complete and sign the form before the deed is filed with the county auditor, and they submit it to the <strong>county assessor</strong> first, then to the <strong>county auditor</strong> (IC 6-1.1-5.5-3). Without it, the auditor won&rsquo;t accept the deed and the recorder won&rsquo;t record it (IC 6-1.1-5.5-6).</p>
 <p>Each county handles submission its own way, and the DLGF tells filers to contact their county assessor for submission instructions. Counties can&rsquo;t turn a form away just because it&rsquo;s electronic (IC 6-1.1-5.5-3). If a title company is closing your sale, ask whether they&rsquo;ll submit it for you.</p>

 <h2 id="fee">Is There a Filing Fee?</h2>
 <p>Yes, for most sales. Under IC 6-1.1-5.5-4, a person filing a sales disclosure form pays a <strong>$20 fee</strong> to the county auditor. The DLGF&rsquo;s 2021 memo confirmed the fee went from $10 to $20 beginning July 1, 2021. The DLGF instructions PDF (revised July 2021) still shows the old $10, so go by the statute.</p>
 <p>The law doesn&rsquo;t charge the fee for some transfers, including transfers to a charity and compulsory transfers such as foreclosures, divorces, court orders, condemnations and probate (IC 6-1.1-5.5-4). Check your closing statement to see which side is paying it.</p>

 <h2 id="get-the-form">Where Do You Get the Form?</h2>
 <p>From the state. Use the official copy rather than one saved from an old closing:</p>
 <ul>
 <li><a href="https://forms.in.gov/Download.aspx?id=16790" target="_blank" rel="noopener">Sales Disclosure Form, State Form 46021</a> (State of Indiana forms catalog)</li>
 <li><a href="https://www.in.gov/dlgf/files/Sales-Disclosure-Form-Instructions.pdf" target="_blank" rel="noopener">Sales Disclosure Form instructions</a> (DLGF)</li>
 <li><a href="https://www.in.gov/dlgf/assessments/sales-disclosure-form-information/" target="_blank" rel="noopener">DLGF sales disclosure page</a>, with the related forms</li>
 </ul>
 <p>The DLGF page also lists State Form 55632 (Sales Disclosure Part 1(A)), which the instructions say is used to add contiguous parcels, and two addenda (State Forms 57017 and 57018) that the DLGF says are only for local assessing officials. Buyers and sellers don&rsquo;t fill those out.</p>

 <h2 id="homestead">Can You Apply for the Homestead Deduction on It?</h2>
 <p>Yes, if you&rsquo;re the buyer and the home will be your primary residence. The DLGF instructions say the sales disclosure form may be used to apply for the homestead deduction (IC 6-1.1-12-37), in the deduction application part of the buyer&rsquo;s section. You give the last five digits of your Social Security number (and your spouse&rsquo;s, if you&rsquo;re married) and mark whether the home will be your primary residence. Timing matters: IC 6-1.1-12-44 ties a deduction applied for on this form to a January 15 deadline in the year the taxes are first due.</p>
 <p>If the home later stops qualifying, for example because it&rsquo;s no longer your primary residence, the instructions say to tell the county auditor within 60 days, or you may owe the back taxes plus a 10% civil penalty. Our guides to the <a href="/blog/indiana-homestead-exemption-lower-property-taxes/">Indiana homestead deduction</a> and to <a href="/blog/how-to-file-homestead-deduction-indiana-by-county/">filing it in each county</a> cover how to check that it was applied.</p>

 <h2 id="exempt">Does Every Transfer Need One?</h2>
 <p>No. The DLGF instructions say a transfer for no consideration, or re-recording a deed to correct an error, isn&rsquo;t considered a conveyance for this purpose, and the instructions list other documents, such as mortgages, that don&rsquo;t need one. If you&rsquo;re not sure about your transfer, ask your county assessor or a real estate attorney.</p>

 <h2 id="mistakes">What Happens If It&rsquo;s Wrong or Missing?</h2>
 <ul>
 <li><strong>Missing:</strong> the auditor won&rsquo;t accept the deed for filing and the recorder won&rsquo;t record it (IC 6-1.1-5.5-6).</li>
 <li><strong>Incomplete or inaccurate:</strong> if it isn&rsquo;t corrected within 30 days of written notice, the penalty is the greater of $100 or 0.025% of the sale price (IC 6-1.1-5.5-12).</li>
 <li><strong>False on purpose:</strong> knowingly leaving out or falsifying required information is a Level 5 felony (IC 6-1.1-5.5-10).</li>
 </ul>

 <h2 id="how-we-help">How Your Realty Link Helps at Closing</h2>
 <p>Our agents walk buyers and sellers through the paperwork at the closing table, this form included, and work with your title company so nothing holds up the deed. If you&rsquo;re buying a home you&rsquo;ll live in, we&rsquo;ll point you to the homestead section before you sign. Selling? Our <a href="/services/closing-costs-sellers/">seller closing costs</a> page shows what else comes out of your proceeds, and buyers can see theirs on our <a href="/services/closing-costs-buyers/">buyer closing costs</a> page.</p>
""",
 faqs=[
  ("What is the Indiana Sales Disclosure Form?",
   "It's State Form 46021, a state form that reports the sale of real property to the county. The Indiana Department of Local Government Finance prescribes it, the buyer and seller complete and sign it, and it's submitted to the county assessor and then the county auditor before the deed is filed. The official form and instructions are on the DLGF website."),
  ("Is the sales disclosure form the same as the seller's disclosure?",
   "No. The seller's disclosure (State Form 46234) is the seller's report to the buyer about the home's known condition, given before an offer is accepted. The Sales Disclosure Form (State Form 46021) reports the sale itself to the county, is completed by both buyer and seller, and is filed before the deed. Most home sales involve both forms."),
  ("Who fills out the Indiana sales disclosure form?",
   "Both sides. Indiana law requires all the parties to the sale to complete and sign it (IC 6-1.1-5.5-3). The buyer and seller fill in Part 1, the county assessor verifies and stamps Part 2, and the county auditor completes Part 3 and collects the fee. When there are more than two parties, one seller and one buyer signing is enough."),
  ("How much is the sales disclosure fee in Indiana?",
   "It's $20 for most sales. IC 6-1.1-5.5-4 sets a $20 fee paid to the county auditor, and a 2021 DLGF memo confirmed the increase from $10 starting July 1, 2021. Some transfers don't pay it, including transfers to a charity and compulsory transfers like foreclosures. The DLGF's instructions PDF still shows $10, so go by the statute."),
  ("Can I apply for the homestead deduction on the sales disclosure form?",
   "Yes, if you're buying the home as your primary residence. The DLGF instructions say the form may be used to apply for the homestead deduction, in the deduction section of the buyer's part. You give the last five digits of your Social Security number, and your spouse's if you're married, and mark whether the home will be your primary residence."),
  ("Where do I get the Indiana sales disclosure form?",
   "From the State of Indiana. The Department of Local Government Finance's sales disclosure page links the current State Form 46021, its instructions and the related forms. Use the official copy rather than one saved from an old closing, and contact your county assessor to find out how your county wants it submitted."),
 ],
 sources=[
  ("Indiana DLGF, Sales Disclosure Form information", "https://www.in.gov/dlgf/assessments/sales-disclosure-form-information/"),
  ("DLGF, Sales Disclosure Form instructions", "https://www.in.gov/dlgf/files/Sales-Disclosure-Form-Instructions.pdf"),
  ("State Form 46021", "https://forms.in.gov/Download.aspx?id=16790"),
  ("Indiana Code 2026, Title 6 (IC 6-1.1-5.5 and 6-1.1-12-44)", IC),
  ("DLGF memo on the 2021 fee change", "https://www.in.gov/dlgf/files/memos/210526-Bennett-Memo-Legislative-Changes-Regarding-the-Sales-Disclosure-Form.pdf"),
  ("DLGF Sales Disclosure Form overview (2025)", "https://www.in.gov/dlgf/files/2025-presentations/250820-Crisler-Marusaraz-Presentation-Sales-Disclosure-Form-Overview.pdf"),
 ],
 related=[
  ("/blog/indiana-seller-disclosure-form/", "Indiana Seller's Disclosure Form, Explained"),
  ("/blog/indiana-homestead-exemption-lower-property-taxes/", "The Indiana Homestead Deduction"),
  ("/blog/how-to-file-homestead-deduction-indiana-by-county/", "Filing the Homestead Deduction by County"),
 ],
 cta=("Questions About Your Closing Paperwork?",
      "Our agents walk you through every form at closing, from the purchase agreement to the sales disclosure.",
      [("/schedule/", "Book a Call With Our Team", "btn-white"),
       ("/services/free-home-valuation/", "Get a Free Home Valuation", "btn-outline")]),
 resources=[
  ("/glossary/sales-disclosure-form/", "Sales Disclosure Form (glossary)"),
  ("/services/closing-costs-sellers/", "Closing Costs for Sellers"),
  ("/services/closing-costs-buyers/", "Closing Costs for Buyers"),
  ("/blog/how-long-does-it-take-to-close-on-a-house-in-indiana/", "How Long It Takes to Close in Indiana"),
 ],
 about={"@type": "State", "name": "Indiana"},
)
