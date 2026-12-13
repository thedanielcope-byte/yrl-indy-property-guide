(function() {
  'use strict';

  // Agent-recruiting pages (Track B): the sticky bar speaks to licensed agents there and the
  // buyer/seller inline CTA is skipped. Keep in step with RECRUIT_PATHS below and in lead-form.js.
  var RECRUIT_PAGE = /^\/(services\/(join-yrl|brokerage-comparison|experienced-agents|part-time-agents|agent-training|commission-structure|referral-program)|blog\/(why-real-estate-agents-switch-brokerages-indianapolis|why-join-a-real-estate-team-instead-of-going-independent|yrl-agent-commission-structure-what-you-need-to-know))\//.test(location.pathname);

  // ═══════════════════════════════════════════════
  // CRISP LIVE CHAT
  // Responses route to csirealtyteam@yourrealtylink.com (set in the Crisp workspace).
  // ═══════════════════════════════════════════════
  // Loaded after the page has painted (4s after load) or on the visitor's first
  // interaction, whichever comes first, so the widget doesn't compete with the
  // hero on mobile (PageSpeed, Nov 2026).
  (function initCrispChat() {
    var started = false;
    var EVENTS = ['pointerdown', 'keydown', 'touchstart', 'scroll'];
    function loadCrisp() {
      if (started) return;
      started = true;
      EVENTS.forEach(function (ev) { window.removeEventListener(ev, loadCrisp, true); });
      if (window.$crisp) return;
      window.$crisp = [];
      window.CRISP_WEBSITE_ID = '3bbec33b-553d-457d-bb53-0cd004a78e3e';
      var s = document.createElement('script');
      s.src = 'https://client.crisp.chat/l.js';
      s.async = 1;
      (document.head || document.getElementsByTagName('head')[0]).appendChild(s);
    }
    EVENTS.forEach(function (ev) { window.addEventListener(ev, loadCrisp, { capture: true, passive: true }); });
    function afterLoad() { setTimeout(loadCrisp, 4000); }
    if (document.readyState === 'complete') afterLoad();
    else window.addEventListener('load', afterLoad);
  })();

  // ═══════════════════════════════════════════════
  // STICKY BOTTOM BAR CTA
  // ═══════════════════════════════════════════════
  function initStickyBar() {
    if (document.querySelector('.sticky-cta-bar')) return;

    var dismissed = sessionStorage.getItem('stickyBarDismissed');
    if (dismissed) return;

    var bar = document.createElement('div');
    bar.className = 'sticky-cta-bar';
    var coffeeHref = document.getElementById('recruit-form') ? '#recruit-form' : '/services/join-yrl/#recruit-form';
    bar.innerHTML =
      '<div class="sticky-cta-inner">' +
        (RECRUIT_PAGE
          ? '<span class="sticky-cta-text">Licensed agent thinking about a move? Talk it through confidentially — <strong>no pressure.</strong></span>'
          : '<span class="sticky-cta-text">Ready to buy or sell in Indianapolis? Talk to a local expert — <strong>no obligation.</strong></span>') +
        '<div class="sticky-cta-actions">' +
          (RECRUIT_PAGE
            ? '<a href="' + coffeeHref + '" class="sticky-btn sticky-btn-primary">Set up a coffee with Janet</a>'
            : '<a href="/schedule/" class="sticky-btn sticky-btn-primary">Schedule a Free Consultation</a>') +
          '<a href="tel:3179977404" class="sticky-btn sticky-btn-phone">📞 317-997-7404</a>' +
        '</div>' +
        '<button class="sticky-cta-close" aria-label="Close">&times;</button>' +
      '</div>';

    document.body.appendChild(bar);

    // Show after 5 seconds of scrolling (user engaged)
    var shown = false;
    function showBar() {
      if (shown) return;
      if (window.scrollY > 400) {
        shown = true;
        bar.classList.add('visible');
        window.removeEventListener('scroll', showBar);
      }
    }
    window.addEventListener('scroll', showBar, { passive: true });

    bar.querySelector('.sticky-cta-close').addEventListener('click', function() {
      bar.classList.remove('visible');
      bar.classList.add('dismissed');
      sessionStorage.setItem('stickyBarDismissed', '1');
    });
  }

  // ═══════════════════════════════════════════════
  // EXIT-INTENT POPUP
  // ═══════════════════════════════════════════════
  function initExitPopup() {
    if (sessionStorage.getItem('exitPopupShown')) return;

    var overlay = document.createElement('div');
    overlay.className = 'exit-popup-overlay';
    overlay.innerHTML =
      '<div class="exit-popup">' +
        '<button class="exit-popup-close" aria-label="Close">&times;</button>' +
        '<div class="exit-popup-content">' +
          '<h2>Wait — Grab a Free Guide Before You Go</h2>' +
          '<p>Download a free checklist and get expert tips for your next move in Indianapolis.</p>' +
          '<div class="exit-popup-cards">' +
            '<a href="/resources/buyer-checklist/" class="exit-card">' +
              '<span class="exit-card-icon">📋</span>' +
              '<span class="exit-card-label">Buying a Home?</span>' +
              '<span class="exit-card-action">Free Buyer Checklist →</span>' +
            '</a>' +
            '<a href="/resources/seller-guide/" class="exit-card">' +
              '<span class="exit-card-icon">📦</span>' +
              '<span class="exit-card-label">Selling a Home?</span>' +
              '<span class="exit-card-action">Free Seller Prep Guide →</span>' +
            '</a>' +
          '</div>' +
          '<div class="exit-popup-alt">' +
            '<a href="/schedule/" class="exit-phone">Or <strong>schedule a free consultation</strong> — no obligation</a>' +
          '</div>' +
        '</div>' +
      '</div>';

    document.body.appendChild(overlay);

    function showPopup() {
      if (sessionStorage.getItem('exitPopupShown')) return;
      overlay.classList.add('visible');
      sessionStorage.setItem('exitPopupShown', '1');
      document.removeEventListener('mouseout', handleMouseOut);
    }

    function closePopup() {
      overlay.classList.remove('visible');
    }

    // Desktop: mouse leaves viewport from top
    function handleMouseOut(e) {
      if (e.clientY <= 0 && e.relatedTarget == null) {
        showPopup();
      }
    }

    // Only attach after user has been on page 15 seconds
    setTimeout(function() {
      document.addEventListener('mouseout', handleMouseOut);
    }, 15000);

    // Mobile: no mouse-out exit-intent, so use a "scroll back up after scrolling
    // down" proxy (a common sign the visitor is heading off the page), plus a
    // timed fallback. Gated to touch devices so it never double-fires on desktop.
    // Both paths go through showPopup(), which keeps the once-per-session guard.
    if (window.matchMedia && window.matchMedia('(hover: none)').matches) {
      var maxScroll = 0, engaged = false, lastY = window.scrollY || 0;
      function onMobileScroll() {
        var y = window.scrollY || document.documentElement.scrollTop || 0;
        if (y > maxScroll) maxScroll = y;
        if (maxScroll > 700) engaged = true;                 // scrolled down = engaged
        if (engaged && y < maxScroll - 150 && (lastY - y) > 8) {  // reversed back up
          window.removeEventListener('scroll', onMobileScroll);
          showPopup();
        }
        lastY = y;
      }
      window.addEventListener('scroll', onMobileScroll, { passive: true });
      // Fallback: after 30s, show it to visitors who engaged but never scrolled back up
      setTimeout(function() {
        if (maxScroll > 300) {
          window.removeEventListener('scroll', onMobileScroll);
          showPopup();
        }
      }, 30000);
    }

    // Close handlers
    overlay.querySelector('.exit-popup-close').addEventListener('click', closePopup);
    overlay.addEventListener('click', function(e) {
      if (e.target === overlay) closePopup();
    });
    document.addEventListener('keydown', function(e) {
      if (e.key === 'Escape') closePopup();
    });
  }

  // ═══════════════════════════════════════════════
  // BLOG POST INLINE CTA UPGRADES
  // ═══════════════════════════════════════════════
  function initBlogInlineCTAs() {
    // Only run on blog post pages
    if (window.location.pathname.indexOf('/blog/') === -1) return;
    if (window.location.pathname === '/blog/' || window.location.pathname === '/blog') return;
    if (RECRUIT_PAGE) return;   // buyer/seller consult CTA doesn't belong on agent-recruiting posts
    // C-4 (Dec 2026): posts now carry one early box and one end CTA in the HTML
    // (inject_page_cta.py), so this third, mid-post CTA is retired on any page that has them.
    if (document.querySelector('.page-cta, .end-cta')) return;

    var h2s = document.querySelectorAll('.service-wrap h2, .post-content h2, article h2');
    if (h2s.length < 4) return;

    // Insert an inline CTA after the 3rd H2's content section
    var targetH2 = h2s[2];
    var nextEl = targetH2.nextElementSibling;
    while (nextEl && nextEl.tagName !== 'H2' && nextEl.tagName !== 'DIV') {
      nextEl = nextEl.nextElementSibling;
    }

    if (!nextEl) return;

    // Don't double-insert
    if (document.querySelector('.blog-inline-cta')) return;

    var isSeller = /sell|valuation|staging|price|expired|fsbo|closing.cost.*seller/i.test(document.title);
    var scheduleUrl = isSeller ? '/schedule/seller-consultation/' : '/schedule/buyer-consultation/';
    var scheduleLabel = isSeller ? 'Free Seller Consultation' : 'Free Buyer Consultation';

    var cta = document.createElement('div');
    cta.className = 'blog-inline-cta';
    cta.innerHTML =
      '<div class="blog-inline-cta-inner">' +
        '<p class="blog-inline-cta-text">💬 <strong>Have questions?</strong> Talk to a local Indianapolis agent — no pressure, no obligation.</p>' +
        '<div class="blog-inline-cta-buttons">' +
          '<a href="' + scheduleUrl + '" class="btn btn-primary">Schedule a ' + scheduleLabel + '</a>' +
          '<a href="tel:3179977404" class="btn btn-outline">Call 317-997-7404</a>' +
        '</div>' +
      '</div>';

    nextEl.parentNode.insertBefore(cta, nextEl);
  }

  // ═══════════════════════════════════════════════
  // INIT
  // ═══════════════════════════════════════════════
  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', function() {
      initStickyBar();
      initExitPopup();
      initBlogInlineCTAs();
    });
  } else {
    initStickyBar();
    initExitPopup();
    initBlogInlineCTAs();
  }
})();

/* GA4 contact-intent events: phone taps, email clicks, clicks through to booking
   (/schedule/ or cal.com), plus search_click for searches sent to /search/ (search-box
   submits and "Search homes" links). Each carries lead_track: 'recruiting' on the
   agent-recruiting pages, else 'buyer_seller'. Keep RECRUIT_PATHS in step with lead-form.js
   and RECRUIT_PAGE at the top of this file. */
(function () {
  var RECRUIT_PATHS = /^\/(services\/(join-yrl|brokerage-comparison|experienced-agents|part-time-agents|agent-training|commission-structure|referral-program)|blog\/(why-real-estate-agents-switch-brokerages-indianapolis|why-join-a-real-estate-team-instead-of-going-independent|yrl-agent-commission-structure-what-you-need-to-know))\//;
  var track = RECRUIT_PATHS.test(location.pathname) ? 'recruiting' : 'buyer_seller';
  document.addEventListener('click', function (e) {
    var a = e.target && e.target.closest ? e.target.closest('a[href]') : null;
    if (!a || !window.gtag) return;
    var h = a.getAttribute('href') || '';
    var p = { link_url: h, page_path: location.pathname, lead_track: track };
    if (/^tel:/i.test(h)) gtag('event', 'phone_click', p);
    else if (/^mailto:/i.test(h)) gtag('event', 'email_click', p);
    else if (/(^|\/)schedule\/?(\?|#|$)|cal\.com\//i.test(h)) gtag('event', 'booking_click', p);
    else if (/^(https:\/\/yourrealtylink\.com)?\/search\/?(\?|#|$)/i.test(h) && location.pathname !== '/search/')
      gtag('event', 'search_click', { link_url: h, search_location: location.pathname, lead_track: track });
  }, true);
  // Search boxes (home hero, header, MIBOR page) navigate to /search/?q=… from their own
  // submit handler; this capture listener runs first, so the event goes out before the page changes.
  document.addEventListener('submit', function (e) {
    var f = e.target;
    if (!f || !window.gtag || !f.matches || !f.matches('form[role="search"], form.hero-search-bar')) return;
    gtag('event', 'search_click', { search_location: location.pathname, lead_track: track, transport_type: 'beacon' });
  }, true);
})();

/* Safety net for lead forms. A page with <form class="ipg-lead-form"> needs lead-form.js:
   without it the browser does a plain GET, so no lead is saved and the visitor's contact details
   end up in the URL. inject_lead_form_js.py adds the script to pages (in the inject chain); this
   loads it if a page still slipped through, and holds any submit until it has loaded. Dec 11 2026. */
(function () {
  if (document.querySelector('script[src*="/assets/js/lead-form.js"]')) return;
  var forms = document.querySelectorAll('form.ipg-lead-form');
  for (var i = 0; i < forms.length; i++) {
    if (forms[i].classList.contains('ipg-valuation-form')) continue;
    document.addEventListener('submit', function (e) {
      if (e.target.classList && e.target.classList.contains('ipg-lead-form')) e.preventDefault();
    }, true);
    var s = document.createElement('script');
    s.src = '/assets/js/lead-form.js'; s.defer = true;
    document.body.appendChild(s);
    return;
  }
})();

/* Christmas logo: a Santa hat on the "Y" and holly by the "L", Dec 1-31 in the visitor's
   own time zone. Turns itself off on Jan 1; nothing to remove. Edit the dates or the two
   SVGs here. Absolutely positioned, so no layout shift. Dec 7 2026. */
(function () {
  var d = new Date();
  if (d.getMonth() !== 11) return;
  var st = document.createElement('style');
  st.textContent = '.site-logo.yrl-xmas{position:relative}' +
    '.site-logo.yrl-xmas::before,.site-logo.yrl-xmas::after{content:"";position:absolute;pointer-events:none;background:no-repeat center/contain}.site-logo.yrl-xmas::before{width:22px;height:19px;left:9px;top:-15px;transform:rotate(-14deg);background-image:url("data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 64 56%22%3E%3Cpath d=%22M9 42C11 24 23 9 40 7c9-1 16 4 19 12 1 3 0 6-2 8-2-5-6-8-11-7-5 2-6 9-3 15l3 7z%22 fill=%22%23d23a2a%22/%3E%3Cpath d=%22M40 7c9-1 16 4 19 12 1 3 0 6-2 8-2-5-6-8-11-7-5 2-6 9-3 15l3 7h-7c-4-9-5-20 1-35z%22 fill=%22%23a82a1e%22 opacity=%22.55%22/%3E%3Crect x=%224%22 y=%2238%22 width=%2250%22 height=%2213%22 rx=%226.5%22 fill=%22%23fff%22 stroke=%22%23d9d9d9%22 stroke-width=%221.5%22/%3E%3Ccircle cx=%2257%22 cy=%2227%22 r=%226.5%22 fill=%22%23fff%22 stroke=%22%23d9d9d9%22 stroke-width=%221.5%22/%3E%3C/svg%3E")}.site-logo.yrl-xmas::after{width:20px;height:13px;left:68px;top:-3px;transform:rotate(8deg);background-image:url("data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 48 32%22%3E%3Cpath d=%22M23 17c-3-6-9-9-16-8 1 2 0 4-2 5 2 1 2 3 0 5 2 1 3 3 2 5 7 1 13-1 16-7z%22 fill=%22%232e7d32%22/%3E%3Cpath d=%22M23 17c-5-1-10-3-15-5%22 stroke=%22%231b5e20%22 stroke-width=%221.2%22 fill=%22none%22/%3E%3Cpath d=%22M25 17c3-6 9-9 16-8-1 2 0 4 2 5-2 1-2 3 0 5-2 1-3 3-2 5-7 1-13-1-16-7z%22 fill=%22%23388e3c%22/%3E%3Cpath d=%22M25 17c5-1 10-3 15-5%22 stroke=%22%231b5e20%22 stroke-width=%221.2%22 fill=%22none%22/%3E%3Ccircle cx=%2221.5%22 cy=%2214.5%22 r=%224%22 fill=%22%23c62828%22/%3E%3Ccircle cx=%2227%22 cy=%2213.5%22 r=%224%22 fill=%22%23d32f2f%22/%3E%3Ccircle cx=%2224.5%22 cy=%2219%22 r=%224%22 fill=%22%23b71c1c%22/%3E%3Ccircle cx=%2220.3%22 cy=%2213.2%22 r=%221.1%22 fill=%22%23fff%22 opacity=%22.7%22/%3E%3Ccircle cx=%2225.8%22 cy=%2212.2%22 r=%221.1%22 fill=%22%23fff%22 opacity=%22.7%22/%3E%3Ccircle cx=%2223.3%22 cy=%2217.7%22 r=%221.1%22 fill=%22%23fff%22 opacity=%22.7%22/%3E%3C/svg%3E")}';
  document.head.appendChild(st);
  var logos = document.querySelectorAll('.site-logo');
  for (var i = 0; i < logos.length; i++) logos[i].classList.add('yrl-xmas');
})();
