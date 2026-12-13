/* ═══════════════════════════════════════════════════════════
   Your Realty Link — Lead Capture Forms
   Posts to the Nomad Systems CRM capture-lead endpoint (Supabase)

   Bot/spam guard, layered:
   1. Cloudflare Turnstile — a verified human-proof token sent with the lead; the
      server rejects any YRL lead without a valid token. This is the real defense.
   2. Honeypot + interaction trap (below) — cheap client-side backstop.
   Dropped/failed submissions show the normal success UI so bots don't retry.
   ═══════════════════════════════════════════════════════════ */

(function () {
  var WEBHOOK_URL = 'https://wdvolamasztetwpitbwg.supabase.co/functions/v1/capture-lead';
  var TS_SITEKEY = '0x4AAAAAAFBn_J2vobl7Yrk7';
  var HP_NAME = 'contact_time_pref';
  var MIN_MS = 1500;

  // ── Campaign attribution ──────────────────────────────────────────────
  // Off-site campaigns (YouTube descriptions, GBP posts, press) tag their links
  // with ?utm_source=…&utm_medium=…&utm_campaign=…  We stash that on first hit so
  // it survives navigation, then send it as the lead's `source` instead of the
  // generic 'yourrealtylink.com'. Only fields the capture-lead endpoint already
  // accepts are used (source / tags) — no new field names.
  var ATTR_KEY = 'yrl_attr';

  (function captureAttribution() {
    try {
      var q = window.location.search;
      if (q.indexOf('utm_source=') === -1) return;
      var p = new URLSearchParams(q);
      var src = (p.get('utm_source') || '').trim();
      if (!src) return;
      sessionStorage.setItem(ATTR_KEY, JSON.stringify({
        source: src.slice(0, 40),
        campaign: (p.get('utm_campaign') || '').trim().slice(0, 60)
      }));
    } catch (e) {}
  })();

  function getAttribution() {
    try {
      var raw = sessionStorage.getItem(ATTR_KEY);
      return raw ? JSON.parse(raw) : null;
    } catch (e) { return null; }
  }

  // ── Lead type: form_type + lead_track (Dec 2026) ─────────────────────────
  // form_type: a template may set data-form-type="…" on the <form>; otherwise it is worked
  // out from the page path and the form's interest_type, so every existing form is covered.
  // lead_track: 'recruiting' for licensed-agent (join / switch brokerage) enquiries, else
  // 'buyer_seller'. Both go to GA4 with generate_lead and to the CRM as tags (capture-lead
  // stores tags but ignores unknown fields; none of these tags is 'valuation-lead', which
  // starts the YRL valuation follow-up). Keep RECRUIT_PATHS in step with site-enhancements.js.
  var RECRUIT_PATHS = /^\/(services\/(join-yrl|brokerage-comparison|experienced-agents|part-time-agents|agent-training|commission-structure|referral-program)|blog\/(why-real-estate-agents-switch-brokerages-indianapolis|why-join-a-real-estate-team-instead-of-going-independent|yrl-agent-commission-structure-what-you-need-to-know))\//;
  var RECRUIT_INTEREST = /^(join(\b|_)|agent recruiting|agent training|commission structure|referral program)/i;
  var FORM_TYPES = /^(contact|valuation|seller|buyer|relocation|glossary|agent_profile|recruiting|community|city|other)$/;
  var SELLER_PATH = /sell|seller|listing|valuation|home-worth|as-is|staging|pricing|fsbo|for-sale-by-owner|expired|probate|inherited|divorce|home-sale|short-sale|estate-sale|relocation-sale|foreclosure|behind-on-payments|net-sheet|downsiz|cash-buyers/;
  var RELOC_PATH = /relocat|moving-to|moving-from|move-to-|moving-forward/;
  var BUYER_PATH = /buy|first-time|mortgage|loan|down-payment|pre-approval|new-construction|new-home|open-house|homes-for-sale|luxury/;

  function isRecruiting(interest) {
    return RECRUIT_PATHS.test(location.pathname) || RECRUIT_INTEREST.test(interest || '');
  }
  function formTypeOf(form, interest) {
    var t = (form.getAttribute('data-form-type') || '').trim().toLowerCase();
    if (FORM_TYPES.test(t)) return t;
    var p = location.pathname;
    if (RECRUIT_PATHS.test(p)) return 'recruiting';
    if (form.classList.contains('agent-work-form') || /^\/agents\/[^/]+\//.test(p)) return 'agent_profile';
    if (p === '/contact/') return 'contact';   // a "Join YRL" pick here is lead_track=recruiting
    if (RECRUIT_INTEREST.test(interest || '')) return 'recruiting';
    if (/^\/glossary\//.test(p)) return 'glossary';
    if (/^\/(communities|neighborhoods)\//.test(p)) return 'community';
    if (/^\/(cities|counties|compare|best)\//.test(p)) return 'city';
    if (/valuation|home-worth|home-value/.test(p)) return 'valuation';
    if (SELLER_PATH.test(p)) return 'seller';
    if (/^\/schools\//.test(p)) return 'buyer';   // district pages: buyers choosing a school area
    if (RELOC_PATH.test(p)) return 'relocation';
    if (BUYER_PATH.test(p)) return 'buyer';
    if (/^sell/i.test(interest || '') || interest === 'Seller') return 'seller';
    return 'other';
  }

  // ── Load the Turnstile API (once) + render a widget in each lead form ──
  // Requested when a visitor starts on a lead form, or 2.5s after the page loads,
  // whichever comes first, so it doesn't compete with the first paint on mobile.
  // The submit handler waits for it (see tsStillLoading) so no lead goes out early.
  var tsRequestedAt = 0;
  function loadTurnstile() {
    if (tsRequestedAt) return;
    tsRequestedAt = Date.now();
    if (!window.turnstile && !document.getElementById('cf-ts-api')) {
      var s = document.createElement('script');
      s.id = 'cf-ts-api';
      s.src = 'https://challenges.cloudflare.com/turnstile/v0/api.js?render=explicit';
      s.async = true; s.defer = true;
      (document.head || document.documentElement).appendChild(s);
    }
    // Turnstile loads async: render as soon as it's ready.
    var tsPoll = setInterval(function () {
      if (window.turnstile) { clearInterval(tsPoll); renderAllWidgets(); }
    }, 250);
    setTimeout(function () { clearInterval(tsPoll); }, 30000);
  }
  function tsStillLoading() {
    return !window.turnstile && tsRequestedAt && Date.now() - tsRequestedAt < 10000;
  }
  function onFormTouch(e) {
    if (e.target && e.target.closest && e.target.closest('form.ipg-lead-form')) loadTurnstile();
  }
  document.addEventListener('focusin', onFormTouch, true);
  document.addEventListener('pointerdown', onFormTouch, true);
  (function () {
    function afterLoad() {
      setTimeout(function () { if (document.querySelector('form.ipg-lead-form')) loadTurnstile(); }, 2500);
    }
    if (document.readyState === 'complete') afterLoad();
    else window.addEventListener('load', afterLoad);
  })();

  function renderWidget(form) {
    if (form.__tsId != null || !window.turnstile) return;
    var holder = document.createElement('div');
    holder.className = 'cf-turnstile-holder';
    holder.style.margin = '12px 0';
    var btn = form.querySelector('button[type="submit"]');
    if (btn) form.insertBefore(holder, btn); else form.appendChild(holder);
    try {
      form.__tsId = window.turnstile.render(holder, { sitekey: TS_SITEKEY, action: 'lead' });
    } catch (e) { /* leave __tsId unset; guarded below */ }
  }
  function renderAllWidgets() {
    if (!window.turnstile) return;
    var forms = document.querySelectorAll('form.ipg-lead-form');
    for (var i = 0; i < forms.length; i++) renderWidget(forms[i]);
  }

  function successHTML() {
    return '<div class="form-success">' +
      '<span class="form-success-icon">✓</span>' +
      '<strong>Thank you!</strong>' +
      '<p>We\'ll be in touch shortly. If you need immediate help, call <a href="tel:3179977404">317-997-7404</a>.</p>' +
      '</div>';
  }

  function armForm(form) {
    if (form.__armed) return;
    form.__armed = true;
    form.__loadedAt = Date.now();
    form.__interacted = false;
    var hp = document.createElement('input');
    hp.type = 'text'; hp.name = HP_NAME; hp.tabIndex = -1;
    hp.setAttribute('autocomplete', 'off'); hp.setAttribute('aria-hidden', 'true');
    hp.style.cssText = 'position:absolute!important;left:-9999px!important;top:auto;width:1px;height:1px;overflow:hidden;opacity:0;';
    form.appendChild(hp);
    form.addEventListener('focusin', function () { form.__interacted = true; }, true);
    form.addEventListener('input', function () { form.__interacted = true; }, true);
    renderWidget(form);
  }
  function armAll() {
    var forms = document.querySelectorAll('form.ipg-lead-form');
    for (var i = 0; i < forms.length; i++) armForm(forms[i]);
  }
  if (document.readyState !== 'loading') armAll();
  else document.addEventListener('DOMContentLoaded', armAll);

  document.addEventListener('submit', function (e) {
    var form = e.target;
    if (!form.classList.contains('ipg-lead-form')) return;
    e.preventDefault();
    armForm(form);

    var btn = form.querySelector('button[type="submit"]');
    var originalText = btn ? btn.textContent : '';

    // Client-side backstop: honeypot + interaction trap.
    var hpEl = form.querySelector('[name="' + HP_NAME + '"]');
    if ((hpEl && hpEl.value.trim() !== '') ||
        (form.__loadedAt && Date.now() - form.__loadedAt < MIN_MS) ||
        !form.__interacted) {
      form.innerHTML = successHTML();
      return;
    }

    // Turnstile not loaded yet (requested on first focus): start it if needed and ask them
    // to press Send again in a moment, rather than sending a tokenless lead.
    if (!tsRequestedAt) loadTurnstile();
    if (tsStillLoading()) {
      var wMsg = form.querySelector('.form-error');
      if (!wMsg) { wMsg = document.createElement('p'); wMsg.className = 'form-error'; form.appendChild(wMsg); }
      wMsg.textContent = 'One moment, the verification box is still loading. Press Send again in a few seconds.';
      return;
    }

    // Turnstile: if the widget rendered but the visitor hasn't ticked it yet, ask them to,
    // instead of sending a tokenless submission the server would treat as unverified.
    var token = (window.turnstile && form.__tsId != null) ? window.turnstile.getResponse(form.__tsId) : '';
    if (window.turnstile && form.__tsId != null && !token) {
      var tsMsg = form.querySelector('.form-error');
      if (!tsMsg) { tsMsg = document.createElement('p'); tsMsg.className = 'form-error'; form.appendChild(tsMsg); }
      tsMsg.textContent = 'Please tick \u201cVerify you are human\u201d above, then press Send.';
      return;
    }

    if (btn) { btn.disabled = true; btn.textContent = 'Sending…'; }

    var data = {};
    var notes = [];
    var inputs = form.querySelectorAll('input, select, textarea');
    for (var i = 0; i < inputs.length; i++) {
      var el = inputs[i];
      if (!el.name || el.name === HP_NAME) continue;
      if (el.type === 'checkbox') {
        // A tick box only counts when ticked. With data-note it becomes a line in the
        // lead's message (capture-lead keeps message, not custom fields).
        data[el.name] = el.checked ? (el.value || 'yes') : '';
        if (el.getAttribute('data-note')) notes.push(el.getAttribute('data-note') + ': ' + (el.checked ? 'Yes' : 'No'));
        continue;
      }
      data[el.name] = el.value;
      // Other fields with data-note (e.g. "Moving from", "Timeframe") also ride along in the
      // message, since capture-lead keeps only its fixed fields.
      if (el.getAttribute('data-note') && el.value.trim()) notes.push(el.getAttribute('data-note') + ': ' + el.value.trim());
    }
    if (data.company) notes.unshift('Current brokerage: ' + data.company);
    if (notes.length) data.message = (data.message ? data.message + '\n' : '') + notes.join('\n');
    // Turnstile token (verified server-side).
    data['cf-turnstile-response'] = token || '';
    data.source_url = window.location.href;
    data.submitted_at = new Date().toISOString();
    data.business = 'yrl';
    var attr = getAttribution();
    data.source = data.source || (attr && attr.source) || 'yourrealtylink.com';
    data.tags = data.tags || 'real-estate-lead';
    if (attr && attr.campaign) data.tags += ',utm:' + attr.campaign;
    var formType = formTypeOf(form, data.interest_type);
    var leadTrack = (formType === 'recruiting' || isRecruiting(data.interest_type)) ? 'recruiting' : 'buyer_seller';
    var interest = leadTrack === 'recruiting' ? 'join_yrl' : (data.interest_type || '');
    data.form_type = formType;
    data.lead_track = leadTrack;
    data.tags += ',form-' + formType + (leadTrack === 'recruiting' ? ',recruiting' : '');

    fetch(WEBHOOK_URL, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(data)
    })
      .then(function (res) {
        if (!res.ok) throw new Error(res.status);
        if (window.gtag) gtag('event', 'generate_lead', { form_type: formType, lead_track: leadTrack, interest: interest, page_path: location.pathname });
        form.innerHTML = successHTML();
      })
      .catch(function () {
        if (btn) { btn.disabled = false; btn.textContent = originalText; }
        if (window.turnstile && form.__tsId != null) { try { window.turnstile.reset(form.__tsId); } catch (e) {} }
        var err = form.querySelector('.form-error');
        if (!err) {
          err = document.createElement('p');
          err.className = 'form-error';
          form.appendChild(err);
        }
        err.textContent =
          'Something went wrong. Please call us at 317-997-7404 or email indy@yourrealtylink.com.';
      });
  });
})();
