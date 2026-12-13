# Selling a house as-is in Indiana (rebuilt Dec 7 2026 from the Aug 2026 blog-posts-glossary.py post,
# same URL so it keeps its ranking history).
# Why: GSC 90 days to Dec 4 2026, this URL had 481 impressions / 1 click at ~12. Top queries are
# commercial: "sell my house as is indiana" (115 impr, pos 13.7), "sell house as is southern indiana"
# (78, 9.6), "selling a house as is in indiana" (22, 18.5). The results above it are national iBuyers
# and listing services; this version adds the as-is listing vs cash offer comparison, lender property
# standards, and Indiana's wholesaler disclosure law, which they don't cover.
# Sources and verification notes (checked Dec 7 2026):
# - Disclosure: IC 32-21-5-1 (1-4 units, nine exemptions), -10 (before an offer is accepted); same
#   reading as fresh_posts/indiana-seller-disclosure-form.py (FindLaw, current as of Jan 1 2026).
# - Wholesalers: IC 32-21-16.5 (HEA 1068-2024), read on FindLaw (current as of Jan 1 2026):
#   sec 1 applies to agreements entered into or renewed after June 30, 2024; sec 3 defines
#   "unlicensed real estate solicitor" (no IC 25-34.1-3 license; excludes home builders, 501(c)(3)s,
#   government, and a person who offers to buy with the intent to take title, record the deed and
#   use the home as a residence or investment); sec 4 required wording "This solicitation is not
#   from a licensed real estate professional." plus legal names of the solicitor and the expected
#   purchaser, legible / audible; sec 5 must say before a written agreement whether that info
#   changed; sec 6 homeowner may nullify within two days by written rescission if the disclosure
#   doesn't meet sec 4, no liability, and a violation is a deceptive act enforceable by the AG
#   under IC 24-5-0.5-11.
# - Lender standards: HUD Handbook 4000.1 (FHA property must be safe, sound and secure; appraisal
#   includes a condition check); HUD 203(k) page (Limited 203(k) up to $75,000 of repairs, Standard
#   203(k) for major rehab, home at least a year old). Fannie Mae HomeStyle named, not linked (site
#   blocks automated checks). VA/conventional stated generally ("can also call for repairs").
# - Close times are described in words (Dec 13 2026, brief N-1: no unsourced day counts) and link
#   /blog/how-long-does-it-take-to-close-on-a-house-in-indiana/.
# - Investor pricing is described in words (the old "about 70% of ARV" rule of thumb was removed Dec 13
#   2026 per brief N-1). No net-proceeds numbers are invented.
# - Service area: the south-central counties named all have county pages on the site.
# General information, not legal advice.
FL = "https://codes.findlaw.com/in/title-32-property/in-code-sect-"

POST = dict(
 slug="selling-a-house-as-is-in-indiana",
 title="Sell My House As-Is in Indiana: Listing vs. Cash Offer",
 headline="Selling a House As-Is in Indiana: Listing vs. Cash Offer",
 crumb="Selling a House As-Is in Indiana",
 h1_html="Selling a House As-Is in Indiana: <em>List It or Take a Cash Offer?</em>",
 desc=("Selling a house as-is in Indiana: what you still have to disclose, an as-is listing vs. a cash "
       "offer, and Indiana's 2024 law on \"we buy houses\" wholesalers."),
 date="2026-08-03", modified="2026-12-13", month="December 2026",
 category="Selling a Home", eyebrow="SELLING A HOME",
 focus="sell my house as is indiana",
 hero_sub="What as-is really means under Indiana law, how an as-is MLS listing compares with a cash offer, and how to spot a &ldquo;we buy houses&rdquo; offer that isn&rsquo;t what it looks like.",
 badges=["Selling a Home", "Indiana Law", "Cash vs. Listing"],
 read_min=10,
 card_title="Selling a House As-Is in Indiana",
 card_sub="List it or take a cash offer, and what you still have to disclose.",
 qa_heading="Selling As-Is in Indiana at a Glance",
 qa_lead=("<strong>Can you sell a house as-is in Indiana?</strong> Yes. You can list it as-is on the MLS or take a cash offer "
          "from an investor. Either way, you still owe the buyer Indiana&rsquo;s seller&rsquo;s disclosure. The trade-off is "
          "speed versus price: a cash sale is faster and simpler, while a listing brings more buyers and usually a better price."),
 qa_facts=[
  ("As-is means", "No repairs or repair credits from the seller"),
  ("Disclosure", "Still required for most 1&ndash;4 unit homes (IC 32-21-5)"),
  ("Inspections", "Buyers can still inspect; the contract decides if they can walk away"),
  ("Cash sale", "Often closes in a couple of weeks; offers are priced to leave room for repairs and profit"),
  ("Wholesalers", "Unlicensed &ldquo;we buy houses&rdquo; solicitors must say so in writing and name the real buyer (IC 32-21-16.5)"),
 ],
 toc=[("what-as-is-means", "What As-Is Means in Indiana"), ("disclosure", "You Still Have to Disclose"),
      ("two-ways", "Two Ways to Sell As-Is"), ("which-nets-more", "Which One Nets More?"),
      ("lenders", "Why Condition Matters to a Buyer&rsquo;s Lender"), ("wholesalers", "&ldquo;We Buy Houses&rdquo; Offers and Indiana Law"),
      ("pricing", "Pricing an As-Is Home"), ("how-we-help", "How We Handle an As-Is Sale")],
 body=f"""
 <p>Maybe you inherited a house you can&rsquo;t take care of from out of state. Maybe you&rsquo;re a landlord who&rsquo;s done, or the home needs a roof, a furnace and a kitchen you don&rsquo;t have the money or the energy for. Selling <a href="/glossary/as-is-sale/">as-is</a> is a normal, legitimate way to sell a house in Indiana, and you have more options than the &ldquo;we buy houses&rdquo; signs suggest. Here&rsquo;s what as-is means under Indiana law, how listing as-is compares with taking a cash offer, and how to come out ahead either way.</p>
 <p><em>This is general information, not legal advice; talk to a real estate attorney about your situation.</em> Statute references are to the 2026 Indiana Code.</p>

 <h2 id="what-as-is-means">What As-Is Means in Indiana</h2>
 <p>Selling as-is is a promise about repairs: you won&rsquo;t fix anything, and you won&rsquo;t give credits for things the buyer finds. The buyer agrees to take the home in its current condition, and the price reflects that.</p>
 <p>What as-is doesn&rsquo;t do is switch off the rest of a normal sale. Two things still apply however loudly the listing says as-is:</p>
 <ul>
 <li><strong>Your duty to disclose what you know.</strong> Indiana&rsquo;s seller&rsquo;s disclosure law has no as-is exemption (more below).</li>
 <li><strong>The buyer&rsquo;s right to inspect.</strong> Buyers can still hire a <a href="/glossary/home-inspection/">home inspector</a>. Whether they can walk away or renegotiate afterward depends on how the purchase agreement is written, usually through an <a href="/glossary/inspection-contingency/">inspection contingency</a>. As-is just tells them up front that you won&rsquo;t be fixing what they find.</li>
 </ul>
 <p>As-is also isn&rsquo;t an admission that something&rsquo;s wrong. Plenty of solid, livable homes in Central Indiana sell as-is because the owner doesn&rsquo;t want to manage repairs, especially in an estate or a move that has to happen on a deadline.</p>

 <h2 id="disclosure">You Still Have to Disclose</h2>
 <p>Indiana&rsquo;s disclosure law, <strong>IC 32-21-5</strong>, covers the sale of most homes with one to four units. You complete the Seller&rsquo;s Residential Real Estate Sales Disclosure (State Form 46234) and give it to the buyer <strong>before you accept an offer</strong> (IC 32-21-5-10), reporting the known condition of the roof, foundation, systems, water and sewer and more. &ldquo;As-is&rdquo; isn&rsquo;t one of the law&rsquo;s nine exemptions (IC 32-21-5-1). Those cover things like court-ordered transfers, a fiduciary administering an estate or trust, a lender selling after foreclosure, transfers between co-owners or to a spouse or direct-line relative, and a builder&rsquo;s first sale of a never-occupied home.</p>
 <p>So if the basement takes on water every spring, you disclose it, even in an as-is sale. That protects you too: a buyer who signed off on a documented problem has a much harder time coming back after closing. For homes built before 1978, the federal <a href="/glossary/lead-based-paint-disclosure/">lead-based paint disclosure</a> applies as well. Our guide to the <a href="/blog/indiana-seller-disclosure-form/">Indiana seller&rsquo;s disclosure form</a> covers the exemptions, the deadlines and how to fill it out. Selling an inherited home? Whether the fiduciary exemption applies can depend on whether you sell as the estate&rsquo;s personal representative or as the new owner, so confirm with your attorney.</p>

 <h2 id="two-ways">Two Ways to Sell a House As-Is</h2>
 <h3>1. List it as-is on the MLS</h3>
 <p>Listing the home as-is on the MIBOR MLS puts it in front of every kind of buyer at once: owner-occupants who don&rsquo;t mind updating, investors and flippers, landlords, and buyers using renovation loans. When those buyers compete, the price goes up. You pay a listing commission that&rsquo;s agreed up front in your listing agreement, you&rsquo;ll have showings, and if the buyer is financing, their lender&rsquo;s appraisal comes into play. A financed purchase usually takes several weeks to close; our guide to <a href="/blog/how-long-does-it-take-to-close-on-a-house-in-indiana/">how long closing takes in Indiana</a> walks through each step.</p>
 <h3>2. Sell directly to a cash buyer</h3>
 <p>A direct sale to an investor, usually through a <a href="/glossary/cash-offer/">cash offer</a>, trades price for speed and simplicity: no showings, no listing commission, and often a close in a couple of weeks once the title work is done. Many cash buyers shorten or skip the inspection period. The trade-off is the number. Investors work backward from what the house will be worth after it&rsquo;s fixed up, its <a href="/glossary/after-repair-value/">after-repair value</a>, minus repairs, holding and resale costs and their profit. That&rsquo;s a fair business model for them, but it usually leaves you well below what the house could bring on the open market.</p>
 <h3>List as-is vs. cash offer</h3>
 <div style="overflow-x:auto;">
 <table class="data-table">
 <thead><tr><th scope="col"></th><th scope="col">List as-is on the MLS</th><th scope="col">Take a cash offer</th></tr></thead>
 <tbody>
 <tr><td>Who handles repairs</td><td>Nobody before closing; the buyer takes on the work</td><td>Nobody before closing; the investor takes on the work</td></tr>
 <tr><td>Who buys</td><td>Owner-occupants, investors, landlords and renovation-loan buyers, all competing</td><td>One investor or company</td></tr>
 <tr><td>Typical steps</td><td>Price from as-is sales, list, showings, offers, buyer&rsquo;s inspection and appraisal, closing</td><td>Walkthrough, written offer, title work, closing</td></tr>
 <tr><td>Price</td><td>Set by competition among all buyers</td><td>Set to leave the investor room for repairs, costs and profit</td></tr>
 <tr><td>Timeline</td><td>Usually several weeks with a financed buyer; faster with a cash buyer</td><td>Often a couple of weeks once title work is done</td></tr>
 <tr><td>Showings</td><td>Yes</td><td>Usually one walkthrough</td></tr>
 <tr><td>Disclosure</td><td>Required unless an exemption applies</td><td>Required unless an exemption applies</td></tr>
 <tr><td>Commission and fees</td><td>Listing commission agreed up front, plus normal <a href="/services/closing-costs-sellers/">seller closing costs</a></td><td>Usually no listing commission; normal seller closing costs still apply</td></tr>
 <tr><td>Deal risk</td><td>The buyer&rsquo;s financing and appraisal can fall through</td><td>No loan, but ask for proof of funds</td></tr>
 </tbody>
 </table>
 </div>

 <h2 id="which-nets-more">Which One Nets More?</h2>
 <p>The right comparison is what you walk away with, not the offer price. Get an as-is value from a <a href="/glossary/comparative-market-analysis/">comparative market analysis</a> based on homes in similar condition, get a cash buyer&rsquo;s number, and run both through a <a href="/services/seller-net-sheet/">seller net sheet</a> with commission, closing costs, and the taxes, insurance and utilities you&rsquo;ll keep paying while the house is on the market.</p>
 <p><strong>A cash sale often makes sense when:</strong></p>
 <ul>
 <li>The home has structural, roof or system problems serious enough that most lenders won&rsquo;t finance it</li>
 <li>You need to close in weeks, not months</li>
 <li>The house is vacant and costing you money every month, or has tenants who make showings hard</li>
 <li>You or the heirs live out of state and can&rsquo;t manage showings and a longer closing</li>
 </ul>
 <p><strong>Listing as-is usually nets more when:</strong></p>
 <ul>
 <li>The home is livable and can pass a lender&rsquo;s appraisal, even if it&rsquo;s dated</li>
 <li>It&rsquo;s in a neighborhood where owner-occupants actively compete for homes</li>
 <li>You can give the sale a few weeks</li>
 </ul>
 <p>You don&rsquo;t always have to pick one. We can list the home on the MLS and bring in offers from <a href="/services/cash-buyers/">cash buyers</a> we work with at the same time, so the investors compete with everyone else instead of naming their own price. If speed is the whole point, our <a href="/services/sell-fast/">sell-fast</a> page explains what a quick listing timeline looks like.</p>

 <h2 id="lenders">Why Condition Matters to a Buyer&rsquo;s Lender</h2>
 <p>Condition decides more than price. It decides which buyers can buy at all. FHA loans require the home to be safe, sound and secure, and the FHA appraisal includes a check of the property&rsquo;s condition (HUD Handbook 4000.1). When the appraiser calls for repairs, they generally have to be handled before the loan can close. VA loans have their own minimum property requirements, and conventional appraisals can also call for repairs when a problem affects safety or soundness. A failing roof, a major foundation issue or a system that doesn&rsquo;t work can take a big share of financed buyers off the table.</p>
 <p>Those homes still sell, to cash buyers and to buyers using renovation loans. HUD&rsquo;s 203(k) program lets a buyer roll repair costs into an FHA mortgage: up to $75,000 of repairs under the Limited 203(k), or a larger rehab under the Standard 203(k), for homes at least a year old. Fannie Mae&rsquo;s HomeStyle Renovation loan is the conventional version. Sometimes one modest repair a lender would require anyway is worth doing because it opens the home to financed buyers. Ask us before you spend money; we&rsquo;ll tell you honestly whether it pays. Our post on <a href="/blog/what-hurts-a-home-appraisal-in-indiana/">what hurts a home appraisal in Indiana</a> covers the condition issues appraisers flag.</p>

 <h2 id="wholesalers">&ldquo;We Buy Houses&rdquo; Offers and Indiana&rsquo;s Wholesaler Law</h2>
 <p>If you own a house that looks tired, the postcards, texts and calls come fast. Some come from investors who&rsquo;ll buy the home with their own money and close. Others come from <strong>wholesalers</strong>, who put your house under contract and then sell that contract to another investor for a fee, sometimes without ever intending to buy it themselves.</p>
 <p>Indiana regulates that solicitation. Under <strong>IC 32-21-16.5</strong>, for agreements made after June 30, 2024, an <em>unlicensed real estate solicitor</em> has to include this disclosure in every solicitation to buy or sell a single-family home: &ldquo;This solicitation is not from a licensed real estate professional.&rdquo; The disclosure must be legible and in plain sight (or clearly spoken, on a call) and must give the solicitor&rsquo;s legal name and the legal name of the person expected to buy the home, if that&rsquo;s someone else (IC 32-21-16.5-4). Before you sign, they have to tell you whether any of that has changed (IC 32-21-16.5-5).</p>
 <p>If the disclosure didn&rsquo;t meet those requirements, you can cancel the agreement <strong>within two days</strong> by delivering a written rescission, with no liability, and a violation is a deceptive act the Indiana Attorney General can enforce (IC 32-21-16.5-6). The law doesn&rsquo;t cover licensed agents, home builders, nonprofits, government agencies, or buyers who plan to take title and keep the home as a residence or investment (IC 32-21-16.5-3).</p>
 <p>Before you sign with any cash buyer, ask:</p>
 <ul>
 <li>Who is actually buying the house, and will they take title in their own name?</li>
 <li>Can they show proof of funds?</li>
 <li>How much <a href="/glossary/earnest-money/">earnest money</a> will they put down, and who holds it? (In Indiana it&rsquo;s usually the title company.)</li>
 <li>How long is the inspection period, and can they cancel or lower the price after it?</li>
 <li>Does the contract let them assign it to someone else?</li>
 <li>Which title company will handle the closing?</li>
 </ul>

 <h2 id="pricing">Pricing an As-Is Home Realistically</h2>
 <p>Price is how you attract the right buyer. An as-is home generally won&rsquo;t sell for the same figure as a comparable updated home, because buyers price in the work. Online estimates can&rsquo;t see the original kitchen or the roof that needs replacing, so set the price from recent sales of homes in similar condition. Our post on <a href="/blog/what-is-my-home-worth-in-indianapolis/">what your home is worth in Indianapolis</a> explains why a real analysis beats an automated guess.</p>
 <p>Overpricing is the classic as-is mistake: the home sits, buyers assume something&rsquo;s wrong, and the final number ends up lower than a realistic start would have brought. If you want to know what a buyer&rsquo;s inspector will find before you set the price, a pre-listing inspection can help. Just remember that anything it turns up becomes something you know, and have to disclose.</p>

 <h2 id="how-we-help">How Your Realty Link Handles an As-Is Sale</h2>
 <p>Principal Broker Janet Giles-Schultz and our team of MIBOR agents help Central Indiana sellers with as-is sales, including <a href="/services/inherited-property/">inherited homes</a>, <a href="/services/estate-sales/">estate sales</a>, <a href="/services/vacant-home-sale/">vacant houses</a> and <a href="/services/sell-rental-property/">worn-out rentals</a>. Here&rsquo;s how it works:</p>
 <ol>
 <li><strong>Walkthrough and as-is value.</strong> We look at the home, in person or by video if you&rsquo;re out of state, and pull sales of homes in similar condition.</li>
 <li><strong>Both paths, side by side.</strong> We estimate what you&rsquo;d net listing it as-is and what cash buyers are likely to pay, so you choose with real numbers.</li>
 <li><strong>The disclosure.</strong> You complete the form; we explain each question and what has to be attached.</li>
 <li><strong>Honest marketing.</strong> We describe the condition plainly on the MIBOR MLS, which keeps the buyers who make offers from being surprised by the inspection.</li>
 <li><strong>Negotiation through closing.</strong> We compare offers on terms, not just price, and keep the title company and the buyer moving to the closing table.</li>
 </ol>
 <p>We work Indianapolis and the surrounding counties, and south through <a href="/counties/johnson-county-indiana-real-estate/">Johnson</a>, <a href="/counties/shelby-county-indiana-real-estate/">Shelby</a>, <a href="/counties/bartholomew-county-indiana-real-estate/">Bartholomew</a>, <a href="/counties/brown-county-indiana-real-estate/">Brown</a>, <a href="/counties/decatur-county-indiana-real-estate/">Decatur</a>, <a href="/counties/jackson-county-indiana-real-estate/">Jackson</a> and <a href="/counties/jennings-county-indiana-real-estate/">Jennings</a> counties. Moving away before the house sells? Our guide to <a href="/blog/selling-a-house-when-moving-out-of-state-indianapolis/">selling a house when you&rsquo;re moving out of state</a> covers selling from a distance.</p>
""",
 faqs=[
  ("Can I sell my house as-is in Indiana?",
   "Yes. Selling as-is means you won't make repairs or give repair credits, and the buyer accepts the home in its current condition. You can list the home as-is on the MLS or sell it directly to a cash buyer. Either way, Indiana's seller's disclosure still applies unless your sale fits one of the exemptions in IC 32-21-5-1."),
  ("Do I still need a seller's disclosure if I sell as-is?",
   "Yes. Selling as-is is not one of the exemptions in Indiana's disclosure law. For most homes with one to four units, you complete the Seller's Residential Real Estate Sales Disclosure (State Form 46234) and give it to the buyer before you accept an offer, reporting the problems you actually know about."),
  ("Is a cash offer better than listing?",
   "Not always. A cash offer is faster and simpler, with no showings and usually no listing commission, but it's priced to leave the investor room for repairs and profit. Listing as-is lets owner-occupants, investors and renovation-loan buyers compete, which usually brings a higher price. Compare what you'd net from each before you decide."),
  ("Does selling as-is mean I can't negotiate repairs?",
   "No. As-is tells buyers up front that you won't make repairs, but the sale is still a negotiation. A buyer can still inspect and, if the purchase agreement allows, ask for a lower price, a credit or a repair, or walk away. You can say yes, counter or say no, and the price and closing date stay negotiable too."),
  ("How fast can I sell a house as-is for cash in Indiana?",
   "A cash sale can often close in a couple of weeks once the title company finishes its title work. A sale to a buyer with a mortgage usually takes several weeks, because the lender needs an appraisal and underwriting before closing. Either way, the clock starts when you accept an offer, so pricing the home right matters."),
  ("What is Indiana's law on \"we buy houses\" wholesalers?",
   "Under IC 32-21-16.5, for agreements made after June 30, 2024, an unlicensed real estate solicitor must state \"This solicitation is not from a licensed real estate professional\" and give their legal name and the expected buyer's. If the disclosure falls short, the homeowner can cancel within two days by written rescission, and the Indiana Attorney General can enforce a violation as a deceptive act."),
 ],
 sources=[
  ("IC 32-21-5-1, disclosure law and exemptions", FL + "32-21-5-1.html"),
  ("IC 32-21-5-10, delivery before an offer is accepted", FL + "32-21-5-10.html"),
  ("IC 32-21-16.5-3, unlicensed real estate solicitor", FL + "32-21-16-5-3.html"),
  ("IC 32-21-16.5-4, required disclosure", FL + "32-21-16-5-4.html"),
  ("IC 32-21-16.5-6, right to cancel and enforcement", FL + "32-21-16-5-6.html"),
  ("State of Indiana forms catalog, State Form 46234", "https://forms.in.gov/Download.aspx?id=16805"),
  ("HUD Handbook 4000.1 overview", "https://www.hud.gov/sites/dfiles/SFH/documents/Handbook-4000-1-Overview.pdf"),
  ("HUD 203(k) rehabilitation mortgage insurance", "https://www.hud.gov/program_offices/housing/sfh/203k/203k--df"),
  ("EPA, lead-based paint real estate disclosure", "https://www.epa.gov/lead/real-estate-disclosure"),
  ("How long it takes to close in Indiana", "/blog/how-long-does-it-take-to-close-on-a-house-in-indiana/"),
 ],
 related=[
  ("/blog/indiana-seller-disclosure-form/", "Indiana Seller's Disclosure Form, Explained"),
  ("/blog/probate-and-estate-home-sales-in-indianapolis/", "Probate and Estate Home Sales in Indianapolis"),
  ("/blog/what-hurts-a-home-appraisal-in-indiana/", "What Hurts a Home Appraisal in Indiana"),
 ],
 cta=("Thinking About Selling As-Is?",
      "We&rsquo;ll show you what the house is worth as-is, what cash buyers are likely to offer, and what you&rsquo;d net either way, so you can decide with real numbers.",
      [("/services/free-home-valuation/", "Get Your As-Is Value →", "btn-white"),
       ("/schedule/", "Book a Call With Our Team", "btn-outline")]),
 resources=[
  ("/services/cash-buyers/", "Cash Home Buyers in Indianapolis"),
  ("/services/sell-fast/", "Sell My House Fast"),
  ("/services/seller-net-sheet/", "Seller Net Sheet"),
  ("/services/inherited-property/", "Selling an Inherited Home"),
 ],
 link_from=[
  ("services/cash-buyers/index.html",
   'Weighing a cash offer against listing? Our guide to <a href="/blog/selling-a-house-as-is-in-indiana/">selling a house as-is in Indiana</a> compares the two side by side and covers Indiana&rsquo;s disclosure rules for &ldquo;we buy houses&rdquo; wholesalers.'),
  ("services/sell-fast/index.html",
   'Need to sell without making repairs? Read our guide to <a href="/blog/selling-a-house-as-is-in-indiana/">selling a house as-is in Indiana</a>: what you still have to disclose and how an as-is listing compares with a cash offer.'),
  ("services/vacant-home-sale/index.html",
   'Not planning to fix it up first? Our guide to <a href="/blog/selling-a-house-as-is-in-indiana/">selling a house as-is in Indiana</a> explains your options, from an as-is MLS listing to a direct cash sale.'),
 ],
 about={"@type": "State", "name": "Indiana"},
)
