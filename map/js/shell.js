/* ============================================================
   Axom Map — the axomexam.in header and footer
   ------------------------------------------------------------
   The map page is a static page, but /js/app.js is a single-page router: on a
   route it does not know it renders its 404 page into #app and rewrites
   <title>, the meta description and the canonical link. /map/ is such a route,
   so that bundle is not loaded here — it would wipe the map and the SEO tags.
   The four things this page needs from it live below: the theme toggle, the
   mobile menu, the header search and the WhatsApp button.
   ============================================================ */
"use strict";

(() => {
  const $ = (sel, root) => (root || document).querySelector(sel);
  const $$ = (sel, root) => Array.from((root || document).querySelectorAll(sel));
  const THEME_KEY = "axomexam-theme";

  /* ----------------------------------------------------------- theme --- */
  function paintTheme(dark) {
    const root = document.documentElement;
    if (dark) root.setAttribute("data-theme", "dark");
    else root.removeAttribute("data-theme");
    $$(".theme-toggle").forEach((b) =>
      b.setAttribute("aria-pressed", dark ? "true" : "false")
    );
    const meta = $('meta[name="theme-color"]');
    if (meta) meta.setAttribute("content", dark ? "#0b1120" : "#4f46e5");
  }

  function initTheme() {
    let dark = false;
    try {
      dark = localStorage.getItem(THEME_KEY) === "dark";
    } catch {}
    paintTheme(dark);
    $$(".theme-toggle").forEach((btn) => {
      btn.addEventListener("click", () => {
        const next = !document.documentElement.hasAttribute("data-theme");
        paintTheme(next);
        try {
          localStorage.setItem(THEME_KEY, next ? "dark" : "light");
        } catch {}
      });
    });
  }

  /* ----------------------------------------------------- mobile menu --- */
  function initMenu() {
    const menu = $("#mobile-menu");
    const backdrop = $("#mobile-backdrop");
    const burger = $("#hamburger");
    if (!menu || !burger) return;

    let timer = 0;
    let isOpen = false;
    const setOpen = (open) => {
      isOpen = open;
      clearTimeout(timer);
      burger.setAttribute("aria-expanded", open ? "true" : "false");
      burger.classList.toggle("open", open);
      if (open) {
        menu.hidden = false;
        if (backdrop) backdrop.hidden = false;
        // force a reflow between "hidden off" and ".open" so the slide-in
        // transition still runs (rAF is throttled in background tabs)
        void menu.offsetWidth;
        menu.classList.add("open");
        if (backdrop) backdrop.classList.add("open");
      } else {
        menu.classList.remove("open");
        if (backdrop) backdrop.classList.remove("open");
        timer = setTimeout(() => {
          menu.hidden = true;
          if (backdrop) backdrop.hidden = true;
        }, 300);
      }
    };

    burger.addEventListener("click", () => setOpen(!isOpen));
    const close = $("#mobile-close");
    if (close) close.addEventListener("click", () => setOpen(false));
    if (backdrop) backdrop.addEventListener("click", () => setOpen(false));
    document.addEventListener("keydown", (e) => {
      if (e.key === "Escape" && isOpen) setOpen(false);
    });

    const tabMenu = $("#tab-menu");
    if (tabMenu) tabMenu.addEventListener("click", () => setOpen(true));

    $$("[data-toggle]", menu).forEach((btn) => {
      btn.addEventListener("click", (e) => {
        e.preventDefault();
        const sub = document.getElementById("msub-" + btn.dataset.target);
        if (!sub) return;
        sub.classList.toggle("open");
        btn.classList.toggle("open");
      });
    });
  }

  /* --------------------------------------------------- header search --- */
  /* The site's search box searches topics and questions. This page has no
     topic corpus, but it does have a place search, so the header box hands the
     words to it instead of showing a dropdown that can never have results. */
  function initHeaderSearch() {
    const input = $("#master-search");
    const target = $("#searchInput");
    if (!input || !target) return;
    const run = () => {
      const q = input.value.trim();
      if (!q) return;
      input.value = "";
      target.value = q;
      target.dispatchEvent(new Event("input", { bubbles: true }));
      target.focus({ preventScroll: true });
      const card = $(".axm-card");
      if (card) card.scrollIntoView({ behavior: "smooth", block: "start" });
    };
    input.addEventListener("keydown", (e) => {
      if (e.key === "Enter") {
        e.preventDefault();
        run();
      }
    });
    const form = input.closest("form");
    if (form) form.addEventListener("submit", (e) => {
      e.preventDefault();
      run();
    });
  }

  /* -------------------------------------------------------- whatsapp --- */
  const WA_TEXT = {
    en: {
      chat: "Chat with us",
      hint: "Chat with us on WhatsApp",
      prefill: "Hello axomexam! I have a question about the study material.",
    },
    as: {
      chat: "আমাৰ সৈতে কথা পাতক",
      hint: "WhatsAppত আমাৰ সৈতে কথা পাতক",
      prefill: "নমস্কাৰ axomexam! মোৰ অধ্যয়ন সামগ্ৰীৰ বিষয়ে এটা প্ৰশ্ন আছে।",
    },
  };
  const WA_ICON =
    '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 00-3.48-8.413z"/></svg>';

  function initWhatsApp() {
    const cfg = (typeof CONFIG !== "undefined" && CONFIG.WHATSAPP) || {};
    const phone = String(cfg.PHONE || "").replace(/\D/g, "");
    if (!phone || $("#wa-chat")) return;
    const text = WA_TEXT[document.documentElement.lang === "as" ? "as" : "en"];
    const link = document.createElement("a");
    link.id = "wa-chat";
    link.className = "wa-chat";
    link.href = "https://wa.me/" + phone + "?text=" + encodeURIComponent(text.prefill);
    link.target = "_blank";
    link.rel = "noopener noreferrer";
    link.setAttribute("aria-label", text.hint);
    link.innerHTML =
      `<span class="wa-chat-ico" aria-hidden="true">${WA_ICON}</span>` +
      `<span class="wa-chat-text">${text.chat}</span>`;
    document.body.appendChild(link);

    // same behaviour as the rest of the site: it slides in with the footer
    const footer = $("footer.site-footer") || $("footer");
    if (!footer || !("IntersectionObserver" in window)) {
      link.classList.add("is-visible");
      return;
    }
    new IntersectionObserver(
      (entries) => {
        entries.forEach((e) => link.classList.toggle("is-visible", e.isIntersecting));
      },
      { rootMargin: "0px 0px -40px 0px" }
    ).observe(footer);
  }

  function init() {
    initTheme();
    initMenu();
    initHeaderSearch();
    initWhatsApp();
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();
