/* ============================================================
   axomexam — cookie consent banner

   Google Consent Mode v2 defaults are set to "denied" inline in every
   page head (scripts/inject-consent.js), so GA4 and AdSense start in
   cookieless / non-personalised mode. This file renders the banner,
   stores the visitor's choice and flips the consent state.

   Storage: localStorage["axomexam-consent"]
            = { v: 1, analytics: bool, ads: bool, ts: ISO string }

   Re-open the banner from anywhere with an element carrying
   [data-axo-consent-open] — used by the "Cookie settings" button on
   the privacy page, so consent can be withdrawn as easily as given.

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
  var VERSION = 1;
  var STYLE_ID = "axo-consent-style";
  var BANNER_ID = "axo-consent";

  var STRINGS = {
    en: {
      title: "We use cookies",
      text:
        "Analytics cookies help us see which pages are useful, and advertising cookies keep axomexam free. You can accept both, or continue with essential cookies only.",
      accept: "Accept all",
      reject: "Essential only",
      policy: "Privacy policy"
    },
    as: {
      title: "আমি কুকি ব্যৱহাৰ কৰোঁ",
      text:
        "কোন পৃষ্ঠা উপযোগী সেইটো জানিবলৈ বিশ্লেষণ কুকি আৰু axomexam বিনামূলীয়া ৰাখিবলৈ বিজ্ঞাপন কুকি ব্যৱহাৰ হয়। আপুনি দুয়োটাই স্বীকাৰ কৰিব পাৰে, বা কেৱল প্ৰয়োজনীয় কুকিৰ সৈতে আগবাঢ়িব পাৰে।",
      accept: "সকলো স্বীকাৰ কৰক",
      reject: "কেৱল প্ৰয়োজনীয়",
      policy: "গোপনীয়তা নীতি"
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
    "#axo-consent .axo-consent-title{display:block;font-weight:800;font-size:.95rem;margin-bottom:3px}",
    "#axo-consent .axo-consent-text{display:block;color:var(--ink-soft,#475569)}",
    "#axo-consent .axo-consent-policy{color:var(--primary,#4f46e5);font-weight:700;text-decoration:underline;",
    "text-decoration-thickness:1px;text-underline-offset:2px}",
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
    "body[data-lang=as] #axo-consent .axo-consent-card{font-family:var(--font-as,'Noto Sans Bengali',sans-serif)}",
    "@media (max-width:560px){#axo-consent{left:8px;right:8px;bottom:calc(8px + env(safe-area-inset-bottom,0px))}",
    "#axo-consent .axo-consent-card{padding:14px;gap:10px;font-size:.83rem}",
    "#axo-consent .axo-consent-actions{width:100%}",
    "#axo-consent .axo-consent-btn{flex:1 1 0;padding:11px 12px;font-size:.84rem}}",
    "@media (prefers-reduced-motion:reduce){#axo-consent .axo-consent-btn{transition:none}}"
  ].join("");

  function lang() {
    var tag = (document.documentElement.getAttribute("lang") || "en").toLowerCase();
    return tag.indexOf("as") === 0 ? "as" : "en";
  }

  function strings() {
    return STRINGS[lang()] || STRINGS.en;
  }

  function read() {
    try {
      var raw = localStorage.getItem(KEY);
      if (!raw) return null;
      var stored = JSON.parse(raw);
      if (!stored || stored.v !== VERSION) return null;
      return stored;
    } catch (e) {
      return null;
    }
  }

  function write(choice) {
    var record = {
      v: VERSION,
      analytics: !!choice.analytics,
      ads: !!choice.ads,
      ts: new Date().toISOString()
    };
    try {
      localStorage.setItem(KEY, JSON.stringify(record));
    } catch (e) {
      /* Private mode or a full quota: the banner still applies the choice
         for this page view, it just cannot be remembered. */
    }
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

  function onKeydown(event) {
    if (event.key === "Escape") remove();
  }

  function decide(choice) {
    chosenNow = true;
    applyConsent(write(choice));
    remove();
  }

  function build() {
    ensureStyle();
    var copy = strings();
    var isAs = lang() === "as";

    var banner = document.createElement("div");
    banner.id = BANNER_ID;
    banner.setAttribute("role", "region");
    banner.setAttribute("aria-label", copy.title);
    /* Focus the region itself, not a button: screen readers announce the
       choice without a stray Enter press accepting cookies by accident. */
    banner.tabIndex = -1;

    var card = document.createElement("div");
    card.className = "axo-consent-card";

    var body = document.createElement("div");
    body.className = "axo-consent-body";

    var title = document.createElement("strong");
    title.className = "axo-consent-title";
    title.textContent = copy.title;

    var text = document.createElement("span");
    text.className = "axo-consent-text";
    text.textContent = copy.text + " ";

    var policy = document.createElement("a");
    policy.className = "axo-consent-policy";
    policy.href = isAs ? "/as/privacy/" : "/privacy/";
    policy.textContent = copy.policy;

    text.appendChild(policy);
    body.appendChild(title);
    body.appendChild(text);

    var actions = document.createElement("div");
    actions.className = "axo-consent-actions";

    var rejectBtn = document.createElement("button");
    rejectBtn.type = "button";
    rejectBtn.className = "axo-consent-btn";
    rejectBtn.setAttribute("data-consent-choice", "essential");
    rejectBtn.textContent = copy.reject;
    rejectBtn.addEventListener("click", function () {
      decide({ analytics: false, ads: false });
    });

    var acceptBtn = document.createElement("button");
    acceptBtn.type = "button";
    acceptBtn.className = "axo-consent-btn";
    acceptBtn.setAttribute("data-consent-choice", "all");
    acceptBtn.textContent = copy.accept;
    acceptBtn.addEventListener("click", function () {
      decide({ analytics: true, ads: true });
    });

    actions.appendChild(rejectBtn);
    actions.appendChild(acceptBtn);
    card.appendChild(body);
    card.appendChild(actions);
    banner.appendChild(card);

    document.body.appendChild(banner);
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
          if (!asked && !(result && result.success)) build();
          asked = true;
        }, [1, 2, 3, 4]);
        return true;
      }
    } catch (e) {
      /* no CMP answered */
    }
    return false;
  }

  function open() {
    if (document.getElementById(BANNER_ID)) return;
    if (!document.body) {
      document.addEventListener("DOMContentLoaded", open, { once: true });
      return;
    }
    /* When the CMP owns consent our banner cannot withdraw anything: only
       the CMP's own message can change the record it holds. Send the click
       there, and fall back to our banner only if no CMP answers. */
    if (cmpOwns && openCmpSettings()) return;
    build();
  }

  function onDocumentClick(event) {
    var node = event.target;
    while (node && node !== document) {
      if (node.getAttribute && node.getAttribute("data-axo-consent-open") !== null) {
        event.preventDefault();
        open();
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
    set: function (choice) {
      applyConsent(write(choice));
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
        open();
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
