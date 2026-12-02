/* ============================================================
   axomexam — push.js

   Browser (Web Push) notifications, opt-in only.

   Nothing here asks for permission on page load, and nothing opens on its
   own. The single entry point is the "Turn on notifications" button inside
   the header bell panel (painted by js/app.src.js, which calls PUSH.enable()
   on a real tap). A permission box requested without a gesture is ignored by
   most browsers, so the bell is the only route in.

   Where the subscription lives
     Firestore collection push_subs, one document per browser, id =
     sha256(endpoint). Fields: endpoint, p256dh, auth, lang, tz, ua,
     created. The public may only create and delete; reading needs a
     service account, which only tools/send-push.js uses. That keeps
     endpoints (enough to deliver a push) out of other visitors' reach.
     Unsubscribing deletes the document, so turning the row off and on
     again works without any update permission.

   Delivery
     .github/workflows/push-notify.yml runs tools/send-push.js, which
     reads data/notifications.json and pushes the chosen item to every
     stored subscription. So the bell list and the phone notification
     always carry the same text.

   Language
     The subscription records the visitor's interface language, so a
     bilingual item is delivered in the language that visitor reads.
   ============================================================ */
(function () {
  "use strict";

  const LS_LANG = "axomexam-ui-lang";

  let busy = false;
  let subscribed = false;
  let statePromise = null;

  function lang() {
    try {
      return localStorage.getItem(LS_LANG) === "as" ? "as" : "en";
    } catch (e) {
      return "en";
    }
  }

  function cfg() {
    return window.AXOMEXAM_PUSH_CONFIG || null;
  }

  /* The project id and API key live in push-config.js so this works on the
     few pages that never load js/firebase-config.js. */
  function firebase() {
    const c = cfg();
    if (!c || !c.projectId || !c.apiKey) return null;
    return { projectId: c.projectId, apiKey: c.apiKey };
  }

  function supported() {
    return (
      "serviceWorker" in navigator &&
      "PushManager" in window &&
      "Notification" in window &&
      !!cfg() &&
      !!cfg().vapidPublicKey &&
      !!firebase()
    );
  }

  /* iOS delivers Web Push only to a site added to the Home Screen, and a
     normal Safari tab reports no PushManager at all. The header bell shows
     the install steps instead, through PUSH.needsInstall. */
  function isIosNeedingInstall() {
    const ua = navigator.userAgent || "";
    const iOS = /iPad|iPhone|iPod/.test(ua) || (ua.includes("Macintosh") && "ontouchend" in document);
    if (!iOS) return false;
    const standalone =
      window.navigator.standalone === true ||
      (window.matchMedia && window.matchMedia("(display-mode: standalone)").matches);
    return !standalone;
  }

  function base64ToUint8(base64) {
    const pad = "=".repeat((4 - (base64.length % 4)) % 4);
    const raw = atob((base64 + pad).replace(/-/g, "+").replace(/_/g, "/"));
    const out = new Uint8Array(raw.length);
    for (let i = 0; i < raw.length; i++) out[i] = raw.charCodeAt(i);
    return out;
  }

  async function sha256Hex(text) {
    const buf = await window.crypto.subtle.digest("SHA-256", new TextEncoder().encode(text));
    return Array.from(new Uint8Array(buf))
      .map((b) => b.toString(16).padStart(2, "0"))
      .join("");
  }

  function collectionUrl() {
    const c = firebase();
    return (
      "https://firestore.googleapis.com/v1/projects/" + c.projectId +
      "/databases/(default)/documents/" + encodeURIComponent(cfg().collection)
    );
  }

  function docUrl(id) {
    return collectionUrl() + "/" + encodeURIComponent(id) + "?key=" +
      encodeURIComponent(firebase().apiKey);
  }

  function json(sub) {
    return sub.toJSON ? sub.toJSON() : sub;
  }

  async function saveSubscription(sub) {
    const data = json(sub);
    const id = await sha256Hex(data.endpoint);

    const body = {
      fields: {
        endpoint: { stringValue: data.endpoint },
        p256dh: { stringValue: (data.keys && data.keys.p256dh) || "" },
        auth: { stringValue: (data.keys && data.keys.auth) || "" },
        lang: { stringValue: lang() },
        tz: { stringValue: Intl.DateTimeFormat().resolvedOptions().timeZone || "" },
        ua: { stringValue: (navigator.userAgent || "").slice(0, 180) },
        created: { integerValue: String(Date.now()) },
      },
    };

    const create = () =>
      fetch(
        collectionUrl() + "?documentId=" + encodeURIComponent(id) +
          "&key=" + encodeURIComponent(firebase().apiKey),
        {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify(body),
        }
      );

    let res = await create();

    /* A 409 means a row for this browser already exists — left over from a
       previous opt-in. The public cannot update, so replace it. */
    if (res.status === 409) {
      await fetch(docUrl(id), { method: "DELETE" }).catch(() => {});
      res = await create();
    }

    return res.ok || res.status === 409;
  }

  async function registration() {
    return navigator.serviceWorker.ready;
  }

  async function currentSubscription() {
    try {
      const reg = await registration();
      return await reg.pushManager.getSubscription();
    } catch (e) {
      return null;
    }
  }

  async function enable() {
    if (busy) return false;
    busy = true;

    try {
      const permission = await Notification.requestPermission();
      if (permission !== "granted") {
        subscribed = false;
        return false;
      }
      const reg = await registration();
      let sub = await reg.pushManager.getSubscription();
      if (!sub) {
        sub = await reg.pushManager.subscribe({
          userVisibleOnly: true,
          applicationServerKey: base64ToUint8(cfg().vapidPublicKey),
        });
      }
      subscribed = await saveSubscription(sub);
    } catch (e) {
      subscribed = false;
    } finally {
      busy = false;
      /* The bell panel repaints from this so it never keeps showing
         "Turn on notifications" after the visitor allowed them. */
      window.dispatchEvent(new CustomEvent("axo:push-state"));
    }
    return subscribed;
  }

  function refreshState() {
    if (statePromise) return statePromise;
    statePromise = currentSubscription()
      .then(function (sub) {
        subscribed = !!sub && Notification.permission === "granted";
      })
      .catch(function () {})
      .then(function () {
        statePromise = null;
      });
    return statePromise;
  }

  window.PUSH = {
    supported: supported,
    /* Exposed so the header bell can show install steps to an iPhone visitor
       instead of a button that Apple would never answer. */
    needsInstall: isIosNeedingInstall,
    /* The bell's "Turn on notifications" button calls this on a real tap. */
    enable: enable,
    state: function () {
      if (!supported()) return "unsupported";
      if (subscribed) return "subscribed";
      if (Notification.permission === "denied") return "denied";
      return "default";
    },
  };

  function boot() {
    refreshState();

    /* app.js paints the bell before this file runs, so it needs a nudge to
       repaint the iPhone install steps now that PUSH.needsInstall exists. */
    window.dispatchEvent(new CustomEvent("axo:push-ready"));
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", boot);
  } else {
    boot();
  }
})();
