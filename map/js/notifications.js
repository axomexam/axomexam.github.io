/* Header bell for the map page.
   The site renders this bell from js/app.src.js, which the map page does not
   load. Both copies read the same feed (/data/notifications.json) and the same
   read set (axomexam-notif-read), so the badge agrees on either page. Change
   the feed contract in both places. */
(function () {
  "use strict";

  const FEED = "/data/notifications.json";
  const READ_KEY = "axomexam-notif-read";

  const STRINGS = {
    label: { en: "Notifications", as: "জাননী" },
    count: { en: (n) => `${n} new`, as: (n) => `${n} টা নতুন` },
    allRead: { en: "You're all caught up", as: "সকলো পঢ়া হৈছে" },
    markAll: { en: "Mark all read", as: "সকলো পঢ়া বুলি চিহ্নিত কৰক" },
    foot: { en: "Tap a notification to open it", as: "খুলিবলৈ এটা জাননীত টিপক" },
  };

  const lang = () => (document.documentElement.lang === "as" ? "as" : "en");
  const t = (key, arg) => {
    const entry = STRINGS[key];
    if (!entry) return "";
    const value = entry[lang()] || entry.en;
    return typeof value === "function" ? value(arg) : value;
  };

  const escapeHtml = (s) =>
    String(s == null ? "" : s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));

  let items = [];
  let read = null;

  const keyOf = (n) => (n && (n.id || n.href)) || "";

  function readSet() {
    if (read) return read;
    try {
      const raw = JSON.parse(localStorage.getItem(READ_KEY) || "[]");
      read = new Set(Array.isArray(raw) ? raw : []);
    } catch (e) {
      read = new Set();
    }
    return read;
  }

  function saveRead() {
    try {
      localStorage.setItem(READ_KEY, JSON.stringify([...readSet()]));
    } catch (e) {}
  }

  const isRead = (n) => {
    const set = readSet();
    const k = keyOf(n);
    return !!k && (set.has(k) || (!!n.href && set.has(n.href)));
  };

  const unread = () => items.filter((n) => !isRead(n)).length;

  function normalize(raw) {
    if (!raw || !raw.url) return null;
    const title = raw.title && typeof raw.title === "object" ? raw.title : { en: raw.title, as: raw.title };
    const body = raw.body || raw.desc || {};
    const text = (v) => (typeof v === "string" ? v : "");
    return {
      id: raw.id || raw.url,
      href: raw.url,
      title: { en: title.en || title.as || "", as: title.as || title.en || "" },
      desc: {
        en: text(body.en) || (typeof body === "string" ? body : ""),
        as: text(body.as) || text(body.en) || (typeof body === "string" ? body : ""),
      },
    };
  }

  function render() {
    const wrap = document.getElementById("notif-wrap");
    if (!wrap) return;

    const toggle = wrap.querySelector("#notif-toggle");
    toggle.setAttribute("aria-label", t("label"));
    toggle.setAttribute("title", t("label"));

    const count = unread();
    const badge = wrap.querySelector("#notif-badge");
    badge.textContent = String(count);
    badge.hidden = count === 0;

    wrap.querySelector("#notif-count").textContent = count ? t("count", count) : t("allRead");
    wrap.querySelector("#notif-mark-all").hidden = count === 0;
    wrap.querySelector("#notif-head-title").textContent = t("label");
    wrap.querySelector("#notif-foot").textContent = t("foot");

    wrap.querySelector("#notif-list").innerHTML = items
      .map(
        (n, i) => `<a class="notif-item${isRead(n) ? " is-read" : ""}" href="${escapeHtml(n.href)}" data-key="${escapeHtml(keyOf(n))}">
        <span class="notif-num">${i + 1}</span>
        <span class="notif-body"><b>${escapeHtml(n.title[lang()] || n.title.en)}</b><span>${escapeHtml(n.desc[lang()] || n.desc.en)}</span></span>
      </a>`
      )
      .join("");
  }

  function markRead(key) {
    if (!key) return;
    const set = readSet();
    if (set.has(key)) return;
    set.add(key);
    saveRead();
    render();
  }

  function markAll() {
    const set = readSet();
    let changed = false;
    items.forEach((n) => {
      const k = keyOf(n);
      if (k && !isRead(n)) {
        set.add(k);
        changed = true;
      }
    });
    if (changed) {
      saveRead();
      render();
    }
  }

  function mount() {
    const anchor = document.querySelector(".header-center .theme-toggle");
    if (!anchor || document.getElementById("notif-wrap")) return;

    const wrap = document.createElement("div");
    wrap.className = "notif-wrap";
    wrap.id = "notif-wrap";
    wrap.innerHTML = `
      <button class="notif-toggle" id="notif-toggle" type="button" aria-expanded="false" aria-controls="notif-panel" aria-haspopup="true">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M18 8A6 6 0 0 0 6 8c0 7-3 9-3 9h18s-3-2-3-9"/><path d="M13.73 21a2 2 0 0 1-3.46 0"/></svg>
        <span class="notif-badge" id="notif-badge"></span>
      </button>
      <div class="notif-panel" id="notif-panel" hidden>
        <div class="notif-head">
          <b id="notif-head-title"></b>
          <span class="notif-head-right">
            <button class="notif-mark-all" id="notif-mark-all" type="button"></button>
            <span class="notif-count" id="notif-count"></span>
          </span>
        </div>
        <div class="notif-list" id="notif-list"></div>
        <div class="notif-foot" id="notif-foot"></div>
      </div>`;
    anchor.insertAdjacentElement("afterend", wrap);

    const toggle = wrap.querySelector("#notif-toggle");
    const panel = wrap.querySelector("#notif-panel");
    const close = () => {
      panel.hidden = true;
      toggle.setAttribute("aria-expanded", "false");
    };
    const open = () => {
      panel.hidden = false;
      toggle.setAttribute("aria-expanded", "true");
      render();
    };

    toggle.addEventListener("click", (e) => {
      e.stopPropagation();
      if (panel.hidden) open();
      else close();
    });

    wrap.querySelector("#notif-list").addEventListener("click", (e) => {
      const item = e.target.closest(".notif-item");
      if (!item) return;
      markRead(item.dataset.key);
      close();
    });

    wrap.querySelector("#notif-mark-all").addEventListener("click", (e) => {
      e.stopPropagation();
      markAll();
    });

    document.addEventListener("click", (e) => {
      if (!panel.hidden && !wrap.contains(e.target)) close();
    });
    document.addEventListener("keydown", (e) => {
      if (e.key === "Escape" && !panel.hidden) close();
    });
    window.addEventListener("popstate", close);

    render();
  }

  function init() {
    mount();
    if (!document.getElementById("notif-wrap")) return;

    /* Without the feed the panel would be empty, so the bell stays away and
       the header falls back to its pre-bell shape. */
    fetch(FEED, { cache: "no-store" })
      .then((res) => (res.ok ? res.json() : null))
      .then((data) => {
        const list = Array.isArray(data) ? data : (data && data.items) || [];
        items = list.map(normalize).filter(Boolean);
        if (!items.length) {
          const wrap = document.getElementById("notif-wrap");
          if (wrap) wrap.remove();
          return;
        }
        render();
      })
      .catch(() => {
        const wrap = document.getElementById("notif-wrap");
        if (wrap) wrap.remove();
      });
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
  else init();
})();
