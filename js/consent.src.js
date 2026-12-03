/* ============================================================
   axomexam — cookie consent banner

   Google Consent Mode v2 defaults are set to "denied" inline in every
   page head (scripts/inject-consent.js), so GA4 and AdSense start in
   cookieless / non-personalised mode. This file renders the banner,
   stores the visitor's choice and flips the consent state.

   Storage (both, so a blocked or cleared localStorage does not re-ask):
     localStorage["axomexam-consent"] = { v: 2, necessary, analytics, ads, ts }
     first-party cookie "axomexam_consent" (same JSON, 180 days)

   The cookie is what site auditors can see without running our JS, and it
   survives the private-mode / "clear site data on close" cases where
   localStorage is wiped but cookies are not. A v1 localStorage record is
   migrated in place.

   The banner offers granular choice — "Essential only", "Accept all" and a
   "Manage preferences" panel with per-purpose switches — because consent
   has to be specific and withdrawable. Accept and reject keep identical
   prominence (EDPB / CNIL).

   Re-open the banner from anywhere with an element carrying
   [data-axo-consent-open] — used by the "Change cookie preferences" button
   on the privacy page. That button opens the preferences panel prefilled
   with the stored choice, so consent can be withdrawn as easily as given.

   If a Google-certified CMP (AdSense → Privacy & messaging) is running and
   reports that GDPR applies to this visitor, that CMP owns consent and this
   banner stays hidden. In that case the same button re-opens the CMP's own
   message (googlefc.showRevocationMessage, or the TCF displayConsentUi
   command), because only the CMP can change the record it holds. Our stored
   choice is not replayed for those visitors. See certifiedCmpOwnsConsent
   below.
   ============================================================ */
(function () {
  "use strict";

  if (window.AXOConsent) return;

  var KEY = "axomexam-consent";
  var COOKIE = "axomexam_consent";
  var VERSION = 2;
  var COOKIE_MAX_AGE = 15552000; /* 180 days */
  var STYLE_ID = "axo-consent-style";
  var BANNER_ID = "axo-consent";

  var STRINGS = {
    en: {
      title: "We use cookies",
      text:
        "Analytics cookies help us see which pages are useful, and advertising cookies keep axomexam free. You can accept both, or continue with essential cookies only.",
      accept: "Accept all",
      reject: "Essential only",
      manage: "Manage preferences",
      policy: "Privacy policy",
      prefsTitle: "Cookie preferences",
      prefsText:
        "Choose which cookies we may use. Strictly necessary cookies are always on because the site cannot work without them.",
      necessary: "Strictly necessary",
      necessaryNote: "Required for the site to work. These cannot be switched off.",
      alwaysOn: "Always on",
      analytics: "Analytics",
      analyticsNote: "Helps us see which pages are useful. Set by Google Analytics.",
      ads: "Advertising",
      adsNote: "Keeps axomexam free. Set by Google AdSense, including personalised ads.",
      save: "Save choices",
      back: "Back"
    },
    as: {
      title: "আমি কুকি ব্যৱহাৰ কৰোঁ",
      text:
        "কোন পৃষ্ঠা উপযোগী সেইটো জানিবলৈ বিশ্লেষণ কুকি আৰু axomexam বিনামূলীয়া ৰাখিবলৈ বিজ্ঞাপন কুকি ব্যৱহাৰ হয়। আপুনি দুয়োটাই স্বীকাৰ কৰিব পাৰে, বা কেৱল প্ৰয়োজনীয় কুকিৰ সৈতে আগবাঢ়িব পাৰে।",
      accept: "সকলো স্বীকাৰ কৰক",
      reject: "কেৱল প্ৰয়োজনীয়",
      manage: "পছন্দসমূহ পৰিচালনা কৰক",
      policy: "গোপনীয়তা নীতি",
      prefsTitle: "কুকি পছন্দসমূহ",
      prefsText:
        "আমি কোন কুকি ব্যৱহাৰ কৰিব পাৰোঁ তাক বাছনি কৰক। কেৱল প্ৰয়োজনীয় কুকি সদায় সক্ৰিয় থাকে, কাৰণ সেইবোৰ অবিহনে ছাইট নচলে।",
      necessary: "কেৱল প্ৰয়োজনীয়",
      necessaryNote: "ছাইট চলিবলৈ প্ৰয়োজন। এইবোৰ বন্ধ কৰিব নোৱাৰি।",
      alwaysOn: "সদায় সক্ৰিয়",
      analytics: "বিশ্লেষণ",
      analyticsNote: "কোন পৃষ্ঠা উপযোগী সেইটো জানিবলৈ সহায় কৰে। Google Analytics ৰ দ্বাৰা।",
      ads: "বিজ্ঞাপন",
      adsNote: "axomexam বিনামূলীয়া ৰাখে। Google AdSense ৰ দ্বাৰা, ব্যক্তিগতকৃত বিজ্ঞাপনকে ধৰি।",
      save: "পছন্দ সংৰক্ষণ কৰক",
      back: "উভতি যাওক"
    }
  };

  var CSS = [
    "#axo-consent{position:fixed;left:12px;right:12px;bottom:calc(12px + env(safe-area-inset-bottom,0px));",
    "z-index:950;display:flex;justify-content:center;pointer-events:none}",
    "#axo-consent:focus{outline:none}",
    "#axo-consent .axo-consent-card{pointer-events:auto;width:100%;max-width:760px;box-sizing:border-box;",
    "padding:16px 18px;border:1px solid var(--border,#e2e8f0);border-radius:16px;",
    "background:var(--card-bg,#fff);color:var(--ink,#0f172a);",
    "box-shadow:0 24px 55px -18px rgba(15,23,42,.38),0 4px 14px -6px rgba(15,23,42,.18);",
    "display:flex;flex-wrap: wrap; gap:12px 18px;align-items:center;",
    "font-family:var(--font-en,inherit);font-size:.86rem;line-height:1.5}",
    "#axo-consent .axo-consent-body{flex:1 1 320px;min-width:0}",
    "#axo-consent .axo-consent-title{display:block;font-weight:800;font-size:.95rem;margin:0 0 3px}",
    "#axo-consent .axo-consent-text{display:block;color:var(--ink-soft,#475569)}",
    "#axo-consent .axo-consent-policy{color:var(--primary,#4f46e5);font-weight:700;text-decoration:underline;",
    "text-decoration-thickness:1px;text-underline-offset:2px}",
    "#axo-consent .axo-consent-links{display:flex;flex-wrap:wrap;gap:2px 14px;align-items:center;margin-top:4px}",
    "#axo-consent .axo-consent-link{background:none;border:0;padding:0;margin:0;font:inherit;font-size:.8rem;",
    "font-weight:700;color:var(--primary,#4f46e5);text-decoration:underline;text-underline-offset:2px;",
    "cursor:pointer;min-height:32px}",
    "#axo-consent .axo-consent-link:hover,#axo-consent .axo-consent-link:focus-visible{text-decoration-thickness:2px}",
    "#axo-consent .axo-consent-actions{display:flex;gap:8px;flex-shrink:0;flex-wrap:wrap}",
    /* Refusing has to look exactly as attractive as accepting: the EDPB and
       the CNIL treat a highlighted "Accept" next to a plain "Reject" as
       invalid consent. Both buttons share one rule, and refuse comes first. */
    "#axo-consent .axo-consent-btn{font:inherit;font-weight:700;padding:10px 18px;border-radius:999px;",
    "border:1.5px solid var(--primary,#4f46e5);background:var(--bg,#fff);color:var(--primary,#4f46e5);",
    "cursor:pointer;transition:background .15s,border-color .15s,color .15s;min-height:44px}",
    "#axo-consent .axo-consent-btn:hover,#axo-consent .axo-consent-btn:focus-visible{",
    "background:var(--primary,#4f46e5);border-color:var(--primary,#4f46e5);color:#fff}",
    "#axo-consent .axo-consent-btn:focus-visible{outline:2px solid var(--primary,#4f46e5);outline-offset:2px}",
    "#axo-consent .axo-consent-btn--ghost{border-color:transparent;background:transparent;color:var(--ink-soft,#475569)}",
    "#axo-consent .axo-consent-btn--ghost:hover,#axo-consent .axo-consent-btn--ghost:focus-visible{",
    "background:var(--border,#e2e8f0);border-color:var(--border,#e2e8f0);color:var(--ink,#0f172a)}",
    "#axo-consent .axo-consent-prefs{display:flex;flex-direction:column;margin:8px 0 2px;width:100%}",
    "#axo-consent .axo-consent-pref{display:flex;gap:14px;align-items:flex-start;padding:10px 0;",
    "border-top:1px solid var(--border,#e2e8f0)}",
    "#axo-consent .axo-consent-pref:first-child{border-top:0}",
    "#axo-consent .axo-consent-pref-text{flex:1 1 auto;min-width:0}",
    "#axo-consent .axo-consent-pref-name{display:block;font-weight:700}",
    "#axo-consent .axo-consent-pref-note{display:block;color:var(--ink-soft,#475569);font-size:.78rem;line-height:1.45}",
    "#axo-consent .axo-consent-badge{font-size:.72rem;font-weight:800;color:var(--ink-soft,#475569);",
    "white-space:nowrap;padding:4px 9px;border:1px solid var(--border,#e2e8f0);border-radius:999px;flex:0 0 auto}",
    "#axo-consent .axo-consent-switch{width:22px;height:22px;margin:2px 0 0;flex:0 0 auto;",
    "accent-color:var(--primary,#4f46e5);cursor:pointer}",
    "#axo-consent .axo-consent-card--prefs .axo-consent-body{flex-basis:100%}",
    "#axo-consent .axo-consent-card--prefs .axo-consent-actions{width:100%;justify-content:flex-end}",
    "body[data-lang=as] #axo-consent .axo-consent-card{font-family:var(--font-as,'Noto Sans Bengali',sans-serif)}",
    "@media (max-width:560px){#axo-consent{left:8px;right:8px;bottom:calc(8px + env(safe-area-inset-bottom,0px))}",
    "#axo-consent .axo-consent-card{padding:14px;gap:10px;font-size:.83rem}",
    "#axo-consent .axo-consent-actions{width:100%}",
    "#axo-consent .axo-consent-btn{flex:1 1 0;padding:11px 12px;font-size:.84rem}}",
    "@media (prefers-reduced-motion:reduce){#axo-consent .axo-consent-btn{transition:none}}"
  ].join("");

  var currentView = "main";

  function lang() {
    var tag = (document.documentElement.getAttribute("lang") || "en").toLowerCase();
    return tag.indexOf("as") === 0 ? "as" : "en";
  }

  function strings() {
    return STRINGS[lang()] || STRINGS.en;
  }

  function readLS() {
    try {
      var raw = localStorage.getItem(KEY);
      if (!raw) return null;
      var stored = JSON.parse(raw);
      return stored && typeof stored.v === "number" ? stored : null;
    } catch (e) {
      return null;
    }
  }

  function readCookie() {
    try {
      var name = COOKIE + "=";
      var parts = document.cookie ? document.cookie.split("; ") : [];
      for (var i = 0; i < parts.length; i++) {
        if (parts[i].indexOf(name) === 0) {
          return JSON.parse(decodeURIComponent(parts[i].slice(name.length)));
        }
      }
    } catch (e) {
      /* malformed or blocked cookie: treat as no record */
    }
    return null;
  }

  function writeCookie(record) {
    try {
      var value = encodeURIComponent(JSON.stringify(record));
      var secure = location.protocol === "https:" ? "; Secure" : "";
      document.cookie =
        COOKIE + "=" + value + "; Max-Age=" + COOKIE_MAX_AGE +
        "; Path=/; SameSite=Lax" + secure;
    } catch (e) {
      /* Cookies blocked: the localStorage copy still carries the choice. */
    }
  }

  function clearStored() {
    try {
      localStorage.removeItem(KEY);
    } catch (e) {
      /* nothing to clear */
    }
    try {
      var secure = location.protocol === "https:" ? "; Secure" : "";
      document.cookie = COOKIE + "=; Max-Age=0; Path=/; SameSite=Lax" + secure;
    } catch (e) {
      /* nothing to clear */
    }
  }

  function read() {
    var stored = readLS();
    if (!stored) {
      stored = readCookie();
      if (stored && stored.v === VERSION) {
        try {
          localStorage.setItem(KEY, JSON.stringify(stored));
        } catch (e) {
          /* localStorage blocked: the cookie copy still answers */
        }
      }
    }
    if (!stored) return null;
    /* v1 records predate the "necessary" flag and the cookie copy. */
    if (stored.v === 1) {
      stored = {
        v: VERSION,
        necessary: true,
        analytics: !!stored.analytics,
        ads: !!stored.ads,
        ts: stored.ts || new Date().toISOString()
      };
      write(stored);
      return stored;
    }
    if (stored.v !== VERSION) return null;
    return stored;
  }

  function write(choice) {
    var record = {
      v: VERSION,
      necessary: true,
      analytics: !!choice.analytics,
      ads: !!choice.ads,
      ts: new Date().toISOString()
    };
    try {
      localStorage.setItem(KEY, JSON.stringify(record));
    } catch (e) {
      /* Private mode or a full quota: the cookie copy below still applies. */
    }
    writeCookie(record);
    return record;
  }

  function applyConsent(choice) {
    var ads = choice.ads ? "granted" : "denied";
    var analytics = choice.analytics ? "granted" : "denied";
    var payload = {
      ad_storage: ads,
      ad_user_data: ads,
      ad_personalization: ads,
      analytics_storage: analytics
    };
    if (typeof window.gtag === "function") {
      try {
        window.gtag("consent", "update", payload);
        return;
      } catch (e) {
        /* fall through to the raw dataLayer push */
      }
    }
    try {
      window.dataLayer = window.dataLayer || [];
      window.dataLayer.push(["consent", "update", payload]);
    } catch (e) {
      /* no dataLayer: nothing to update */
    }
  }

  function ensureStyle() {
    if (document.getElementById(STYLE_ID)) return;
    var style = document.createElement("style");
    style.id = STYLE_ID;
    style.textContent = CSS;
    document.head.appendChild(style);
  }

  function remove() {
    var banner = document.getElementById(BANNER_ID);
    if (banner && banner.parentNode) banner.parentNode.removeChild(banner);
    document.removeEventListener("keydown", onKeydown);
  }

  /* Escape closes the preferences panel, never the banner itself: a
     dismissal that records no choice would only ask the visitor again on
     the next page. */
  function onKeydown(event) {
    if (event.key !== "Escape" || currentView !== "prefs") return;
    var banner = document.getElementById(BANNER_ID);
    if (banner) {
      render(banner, "main");
      banner.focus({ preventScroll: true });
    }
  }

  function decide(choice) {
    chosenNow = true;
    var record = write(choice);
    applyConsent(record);
    remove();
    try {
      window.dispatchEvent(new CustomEvent("axo:consent", { detail: record }));
    } catch (e) {
      /* old browser: the consent update already happened */
    }
  }

  function el(tag, className, text) {
    var node = document.createElement(tag);
    if (className) node.className = className;
    if (text != null) node.textContent = text;
    return node;
  }

  function prefRow(name, note, field, checked) {
    var row = el("div", "axo-consent-pref");
    var body = el("div", "axo-consent-pref-text");
    body.appendChild(el("span", "axo-consent-pref-name", name));
    body.appendChild(el("span", "axo-consent-pref-note", note));
    var input = document.createElement("input");
    input.type = "checkbox";
    input.className = "axo-consent-switch";
    input.name = field;
    input.checked = !!checked;
    input.setAttribute("aria-label", name);
    row.appendChild(body);
    row.appendChild(input);
    return row;
  }

  function render(banner, view) {
    currentView = view;
    var copy = strings();
    var isAs = lang() === "as";
    var card = banner.querySelector(".axo-consent-card");
    if (!card) {
      card = el("div", "axo-consent-card");
      banner.appendChild(card);
    }
    card.className = "axo-consent-card" + (view === "prefs" ? " axo-consent-card--prefs" : "");
    while (card.firstChild) card.removeChild(card.firstChild);

    var body = el("div", "axo-consent-body");
    var title = el("h2", "axo-consent-title", view === "prefs" ? copy.prefsTitle : copy.title);
    title.id = "axo-consent-title";
    body.appendChild(title);

    var text = el("span", "axo-consent-text", (view === "prefs" ? copy.prefsText : copy.text) + " ");
    text.id = "axo-consent-text";
    body.appendChild(text);

    if (view === "prefs") {
      var stored = read();
      var prefs = el("div", "axo-consent-prefs");

      var necessary = el("div", "axo-consent-pref");
      var necessaryBody = el("div", "axo-consent-pref-text");
      necessaryBody.appendChild(el("span", "axo-consent-pref-name", copy.necessary));
      necessaryBody.appendChild(el("span", "axo-consent-pref-note", copy.necessaryNote));
      necessary.appendChild(necessaryBody);
      necessary.appendChild(el("span", "axo-consent-badge", copy.alwaysOn));
      prefs.appendChild(necessary);

      prefs.appendChild(prefRow(copy.analytics, copy.analyticsNote, "analytics", stored && stored.analytics));
      prefs.appendChild(prefRow(copy.ads, copy.adsNote, "ads", stored && stored.ads));
      body.appendChild(prefs);
    } else {
      var policy = el("a", "axo-consent-policy", copy.policy);
      policy.href = isAs ? "/as/privacy/" : "/privacy/";
      text.appendChild(policy);
      var links = el("span", "axo-consent-links");
      var manage = el("button", "axo-consent-link", copy.manage);
      manage.type = "button";
      manage.setAttribute("data-consent-choice", "manage");
      manage.addEventListener("click", function () {
        render(banner, "prefs");
        banner.focus({ preventScroll: true });
      });
      links.appendChild(manage);
      body.appendChild(links);
    }

    var actions = el("div", "axo-consent-actions");
    if (view === "prefs") {
      var back = el("button", "axo-consent-btn axo-consent-btn--ghost", copy.back);
      back.type = "button";
      back.addEventListener("click", function () {
        render(banner, "main");
        banner.focus({ preventScroll: true });
      });
      var save = el("button", "axo-consent-btn", copy.save);
      save.type = "button";
      save.setAttribute("data-consent-choice", "save");
      save.addEventListener("click", function () {
        var analytics = banner.querySelector('input[name="analytics"]');
        var ads = banner.querySelector('input[name="ads"]');
        decide({ analytics: !!(analytics && analytics.checked), ads: !!(ads && ads.checked) });
      });
      actions.appendChild(back);
      actions.appendChild(save);
    } else {
      var rejectBtn = el("button", "axo-consent-btn", copy.reject);
      rejectBtn.type = "button";
      rejectBtn.setAttribute("data-consent-choice", "essential");
      rejectBtn.addEventListener("click", function () {
        decide({ analytics: false, ads: false });
      });
      var acceptBtn = el("button", "axo-consent-btn", copy.accept);
      acceptBtn.type = "button";
      acceptBtn.setAttribute("data-consent-choice", "all");
      acceptBtn.addEventListener("click", function () {
        decide({ analytics: true, ads: true });
      });
      actions.appendChild(rejectBtn);
      actions.appendChild(acceptBtn);
    }

    card.appendChild(body);
    card.appendChild(actions);
  }

  function build(showPrefs) {
    ensureStyle();
    if (!document.body) {
      document.addEventListener("DOMContentLoaded", function () {
        build(showPrefs);
      }, { once: true });
      return;
    }
    var banner = document.getElementById(BANNER_ID);
    if (!banner) {
      banner = el("div", "cookie-consent cookie-consent-banner");
      banner.id = BANNER_ID;
      banner.setAttribute("role", "dialog");
      banner.setAttribute("aria-modal", "false");
      banner.setAttribute("aria-labelledby", "axo-consent-title");
      banner.setAttribute("aria-describedby", "axo-consent-text");
      banner.setAttribute("data-cookie-consent", "banner");
      banner.tabIndex = -1;
    }
    render(banner, showPrefs ? "prefs" : "main");
    if (!banner.parentNode) document.body.appendChild(banner);
    document.addEventListener("keydown", onKeydown);
    banner.focus({ preventScroll: true });
  }

  /* Re-open the consent message of the CMP that owns the record. Google's
     Funding Choices ("Privacy & messaging") exposes it as
     googlefc.showRevocationMessage; any TCF v2.2 CMP has to answer
     displayConsentUi. Returns false when neither can show anything, so the
     caller can fall back to our own banner. */
  function openCmpSettings() {
    try {
      if (window.googlefc) {
        if (typeof window.googlefc.showRevocationMessage === "function") {
          window.googlefc.showRevocationMessage();
          return true;
        }
        /* The CMP is still starting up and has not published the method yet:
           the queue runs it as soon as consent data is ready. */
        window.googlefc.callbackQueue = window.googlefc.callbackQueue || [];
        window.googlefc.callbackQueue.push({
          CONSENT_DATA_READY: function () {
            if (typeof window.googlefc.showRevocationMessage === "function") {
              window.googlefc.showRevocationMessage();
            }
          }
        });
        return true;
      }
    } catch (e) {
      /* fall through to the TCF command */
    }
    try {
      if (typeof window.__tcfapi === "function") {
        var asked = false;
        window.__tcfapi("displayConsentUi", 2, function (result) {
          if (!asked && !(result && result.success)) build(true);
          asked = true;
        }, [1, 2, 3, 4]);
        return true;
      }
    } catch (e) {
      /* no CMP answered */
    }
    return false;
  }

  function open(showPrefs) {
    var banner = document.getElementById(BANNER_ID);
    if (banner) {
      if (showPrefs) {
        render(banner, "prefs");
        banner.focus({ preventScroll: true });
      }
      return;
    }
    if (!document.body) {
      document.addEventListener("DOMContentLoaded", function () {
        open(showPrefs);
      }, { once: true });
      return;
    }
    /* When the CMP owns consent our banner cannot withdraw anything: only
       the CMP's own message can change the record it holds. Send the click
       there, and fall back to our banner only if no CMP answers. */
    if (cmpOwns && openCmpSettings()) return;
    build(!!showPrefs);
  }

  function onDocumentClick(event) {
    var node = event.target;
    while (node && node !== document) {
      if (node.getAttribute && node.getAttribute("data-axo-consent-open") !== null) {
        event.preventDefault();
        open(true);
        return;
      }
      node = node.parentNode;
    }
  }

  /* ---- certified CMP handoff ------------------------------------------
     Google only serves personalised ads to EEA/UK/CH visitors through a
     Google-certified CMP. Once one is configured (AdSense → Privacy &
     messaging) it owns consent for those visitors, so this banner has to
     stay out of the way or the visitor gets two dialogs that disagree.
     Everywhere else — India included, where the DPDP Act applies — this
     banner remains the only prompt, so the handoff only fires when the CMP
     itself reports gdprApplies === true. */
  var CMP_WAIT_EEA = 2000;
  var CMP_WAIT_OTHER = 600;
  var CMP_POLL = 200;
  /* A slow EEA connection can deliver the CMP well after first paint. The
     banner has to keep watching long enough to stand down, or the visitor
     ends up with two consent dialogs that disagree. */
  var LATE_CMP_WINDOW = 15000;

  /* Set once a certified CMP has told us it owns consent for this visitor.
     From then on our banner never appears and our stored record is ignored,
     because only the CMP can change what it has recorded. */
  var cmpOwns = false;

  /* True once the visitor answered our banner in this page load. The late-CMP
     watchdog stops on it, so a choice made a second ago is never overridden. */
  var chosenNow = false;

  function looksEuropean() {
    try {
      var tz = Intl.DateTimeFormat().resolvedOptions().timeZone || "";
      return /^(Europe\/|Atlantic\/(Canary|Madeira|Reykjavik|Faroe)|Asia\/(Nicosia|Famagusta)|America\/(Godthab|Nuuk|Thule))/.test(tz);
    } catch (e) {
      return false;
    }
  }

  function cmpPresent() {
    return typeof window.__tcfapi === "function" || typeof window.__gpp === "function" || !!window.googlefc;
  }

  function askCmp(cb) {
    var settled = false;
    function finish(applies) {
      if (settled) return;
      settled = true;
      cb(applies === true);
    }
    /* A CMP that never answers must not swallow the prompt. The first
       __tcfapi is a queueing stub, so the real answer can arrive well after
       the script itself: give it room before giving up. */
    var guard = setTimeout(function () {
      finish(false);
    }, 2500);
    try {
      if (typeof window.__tcfapi === "function") {
        window.__tcfapi("getTCData", 2, function (data) {
          clearTimeout(guard);
          finish(!!(data && data.gdprApplies === true));
        });
        return;
      }
      if (window.googlefc && typeof window.googlefc.getConsentData === "function") {
        clearTimeout(guard);
        finish(!!(window.googlefc.getConsentData() || {}).gdprApplies);
        return;
      }
    } catch (e) {
      /* fall through */
    }
    clearTimeout(guard);
    finish(false);
  }

  function certifiedCmpOwnsConsent(cb) {
    var limit = looksEuropean() ? CMP_WAIT_EEA : CMP_WAIT_OTHER;
    var waited = 0;
    (function poll() {
      if (cmpPresent()) {
        askCmp(cb);
        return;
      }
      if (waited >= limit) {
        cb(false);
        return;
      }
      waited += CMP_POLL;
      setTimeout(poll, CMP_POLL);
    })();
  }

  /* The CMP script is async, so in a GDPR region it can show up after first
     paint — sometimes long after. Keep watching and stand down as soon as it
     turns out to own consent. This runs even for visitors with a stored
     record, because that record must not outrank a CMP that arrives late. */
  function watchForLateCmp() {
    var waited = 0;
    var timer = setInterval(function () {
      if (chosenNow) {
        clearInterval(timer);
        return;
      }
      if (cmpPresent()) {
        clearInterval(timer);
        askCmp(function (owned) {
          if (!owned) return;
          cmpOwns = true;
          remove();
        });
        return;
      }
      waited += 500;
      if (waited >= LATE_CMP_WINDOW) clearInterval(timer);
    }, 500);
  }

  window.AXOConsent = {
    open: open,
    get: read,
    hasDecision: function () {
      return !!read();
    },
    set: function (choice) {
      applyConsent(write(choice));
    },
    reset: function () {
      clearStored();
      open(true);
    }
  };

  function boot() {
    /* Delegated so the privacy page's button keeps working even though the
       SPA re-renders that content after DOMContentLoaded. */
    document.addEventListener("click", onDocumentClick, false);

    var stored = read();
    var replayed = false;
    /* Replay straight away only when nothing can contest the choice: no CMP
       in the page and no sign of a European timezone. Otherwise wait for the
       verdict below, so an EEA visitor carrying an old record does not get
       "granted" signals pushed past a CMP that never saw a choice. */
    if (stored && !looksEuropean() && !cmpPresent()) {
      applyConsent(stored);
      replayed = true;
    }

    certifiedCmpOwnsConsent(function (owned) {
      cmpOwns = owned;
      /* Google's CMP speaks for this visitor. Our record only covers
         visitors the CMP does not target, and replaying it here would push
         "granted" signals past a CMP that never recorded a choice. */
      if (owned) return;
      if (stored) {
        if (!replayed) applyConsent(stored);
      } else {
        open(false);
      }
      watchForLateCmp();
    });
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", boot, { once: true });
  } else {
    boot();
  }
})();
