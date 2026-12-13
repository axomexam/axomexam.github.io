/* UI strings — English and Assamese. Content strings live in data/features.json */
const I18N = {
  en: {
    "nav.explore": "Explore",
    "nav.facts": "Fact sheet",
    "region.assam": "Assam only",
    "region.ne": "Assam & borders",
    "map.reset": "Reset map",
    "map.fullscreen": "Full screen",
    "map.exitFull": "Exit full screen",
    "map.exitShort": "Exit",
    "search.placeholder": "Search a place, district, river…",
    "search.facts": "Search facts…",
    "list.clear": "Clear",
    "list.empty": "No place matches. Try another spelling or turn on more layers.",
    "map.hint": "Tap a district, state or marker to read its facts",
    "common.close": "Close",
    "common.next": "Next",
    "common.skip": "Skip",
    "common.again": "Play again",
    "detail.exam": "Exam point",
    "detail.locatedIn": "District",
    "detail.division": "Division",
    "detail.zoom": "Zoom here",
    "detail.maps": "Google Maps",
    "detail.alsoKnown": "Also known as",
    "facts.title": "Fact sheet",
    "facts.subtitle": "Every map fact in one place — search, filter and jump straight to the map.",
    "facts.col.name": "Place",
    "facts.col.type": "Type",
    "facts.col.district": "District",
    "facts.col.exam": "Exam point",
    "facts.allTypes": "All types",
    "facts.empty": "No facts match your filters.",
    "facts.count": "{n} facts",
    "toast.lang": "Language: {l}",
    "toast.layerOn": "{l} layer on",
    "toast.layerOff": "{l} layer off",
    "lang.en": "English",
    "lang.as": "Assamese",
  },
  as: {
    "nav.explore": "চাওক",
    "nav.facts": "তথ্য তালিকা",
    "region.assam": "কেৱল অসম",
    "region.ne": "অসম + সীমা",
    "search.placeholder": "ঠাই, জিলা, নদী বিচাৰক…",
    "search.facts": "তথ্য বিচাৰক…",
    "list.clear": "পৰিষ্কাৰ",
    "list.empty": "কোনো ঠাই পোৱা নগ'ল। বানান সলনি কৰক বা অধিক স্তৰ খোলক।",
    "map.hint": "জিলা, ৰাজ্য বা চিহ্নত টিপি তথ্য পঢ়ক",
    "map.reset": "মেপ ৰিছেট",
    "map.fullscreen": "পূৰ্ণ পৰ্দা",
    "map.exitFull": "পূৰ্ণ পৰ্দাৰ পৰা ওলাওক",
    "map.exitShort": "ওলাওক",
    "common.close": "বন্ধ কৰক",
    "common.next": "পৰৱৰ্তী",
    "common.skip": "এৰি দিয়ক",
    "common.again": "পুনৰ খেলক",
    "detail.exam": "পৰীক্ষাৰ বিন্দু",
    "detail.locatedIn": "জিলা",
    "detail.division": "বিভাগ",
    "detail.zoom": "ইয়াত জুম",
    "detail.maps": "গুগল মেপ",
    "detail.alsoKnown": "ইয়াৰ দ্বাৰাও জনাজাত",
    "facts.title": "তথ্য তালিকা",
    "facts.subtitle": "সকলো মানচিত্ৰ তথ্য একে ঠাইত — বিচাৰক, ফিল্টাৰ কৰক আৰু মানচিত্ৰত চাওক।",
    "facts.col.name": "ঠাই",
    "facts.col.type": "প্ৰকাৰ",
    "facts.col.district": "জিলা",
    "facts.col.exam": "পৰীক্ষাৰ বিন্দু",
    "facts.allTypes": "সকলো প্ৰকাৰ",
    "facts.empty": "আপোনাৰ ফিল্টাৰত কোনো তথ্য নাই।",
    "facts.count": "{n} তথ্য",
    "toast.lang": "ভাষা: {l}",
    "toast.layerOn": "{l} স্তৰ খোলা",
    "toast.layerOff": "{l} স্তৰ বন্ধ",
    "lang.en": "ইংৰাজী",
    "lang.as": "অসমীয়া",
  }
};

let LANG = "en";

function uiLang() {
  return LANG === "as" ? "as" : "en";
}

function t(key, vars) {
  let s = (I18N[uiLang()] && I18N[uiLang()][key]) || I18N.en[key] || key;
  if (vars) {
    for (const k in vars) s = s.replace("{" + k + "}", vars[k]);
  }
  return s;
}

/* kept for the nav tabs: one label is enough now that the toggle picks a
   single language */
function tBoth(key) {
  return t(key);
}

function applyStaticI18n(root) {
  (root || document).querySelectorAll("[data-t]").forEach((el) => {
    el.textContent = t(el.dataset.t);
  });
  (root || document).querySelectorAll("[data-t-placeholder]").forEach((el) => {
    el.placeholder = t(el.dataset.tPlaceholder);
  });
}
