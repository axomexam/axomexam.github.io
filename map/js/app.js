/* ============================================================
   Axom Map — main application
   ============================================================ */
"use strict";

const App = (() => {
  const REGION_LAYERS = {
    assam: ["district", "river", "park", "sanctuary", "heritage", "city", "hill", "bridge", "geo"],
    ne: ["district", "river", "ne_state", "neighbour", "borderpoint"],
  };
  const DEFAULT_LAYERS = {
    assam: ["district", "river"],
    ne: ["district", "river"],
  };
  // smallest polygon, in screen pixels, that still earns a name tag
  const LABEL_MIN_AREA = 320;
  const BOUNDS = {
    assam: [[24.0, 89.4], [28.2, 96.2]],
    ne: [[22.2, 87.8], [29.1, 97.4]],
  };
  const ALIAS = { karimganj: "sribhumi", marigaon: "morigaon" };

  let pendingFit = false;
  let lastFit = null;

  const state = {
    lang: document.documentElement.getAttribute("lang") === "as" ? "as" : "en",
    view: "explore",
    region: "ne",
    layers: new Set(DEFAULT_LAYERS.ne),
    search: "",
    selected: null,
  };

  const store = {
    data: null,
    geo: {},
    districtRings: [],
    districtLabels: [],
    riverLabels: [],
    layerById: {},
    featureById: {},
    layerGroups: {},
    markerIndex: {},
    geoIndex: {},
    map: null,
    labelsGroup: null,
    targetLayer: null,
  };

  /* ---------------------------------------------------------- helpers --- */
  const $ = (sel, root) => (root || document).querySelector(sel);
  const $$ = (sel, root) => Array.from((root || document).querySelectorAll(sel));

  function esc(s) {
    return String(s == null ? "" : s).replace(/[&<>"']/g, (c) => ({
      "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;",
    }[c]));
  }

  function norm(s) {
    return String(s || "").toLowerCase().replace(/\s+district$/, "").replace(/\s+/g, " ").trim();
  }

  function nameHtml(f, tag) {
    const en = esc(f.name.en), as = esc(f.name.as);
    if (state.lang === "as") return `<span lang="as">${as}</span>`;
    if (state.lang === "en") return en;
    return `${en}<span class="as" lang="as">${as}</span>`;
  }

  function nameText(f) {
    if (state.lang === "as") return f.name.as;
    return f.name.en;
  }

  function subHtml(f) {
    const en = esc(f.sub.en), as = esc(f.sub.as);
    if (state.lang === "as") return `<span lang="as">${as}</span>`;
    if (state.lang === "en") return en;
    return `${en} · <span class="as" lang="as">${as}</span>`;
  }

  function factHtml(fact) {
    if (state.lang === "as") return `<div class="fact"><div><p class="as" lang="as">${esc(fact.as)}</p></div></div>`;
    if (state.lang === "en") return `<div class="fact"><div><p>${esc(fact.en)}</p></div></div>`;
    return `<div class="fact"><div><p>${esc(fact.en)}</p><p class="as" lang="as">${esc(fact.as)}</p></div></div>`;
  }

  function layerName(layer) {
    return state.lang === "as" ? layer.as : layer.en;
  }

  function toast(msg) {
    const el = $("#toast");
    el.textContent = msg;
    el.classList.add("show");
    clearTimeout(toast._t);
    toast._t = setTimeout(() => el.classList.remove("show"), 2200);
  }

  function fmtCoords(lat, lng) {
    return `${Math.abs(lat).toFixed(2)}°${lat >= 0 ? "N" : "S"}, ${Math.abs(lng).toFixed(2)}°${lng >= 0 ? "E" : "W"}`;
  }

  function haversine(a, b) {
    const R = 6371;
    const dLat = (b.lat - a.lat) * Math.PI / 180;
    const dLng = (b.lng - a.lng) * Math.PI / 180;
    const la1 = a.lat * Math.PI / 180, la2 = b.lat * Math.PI / 180;
    const h = Math.sin(dLat / 2) ** 2 + Math.cos(la1) * Math.cos(la2) * Math.sin(dLng / 2) ** 2;
    return 2 * R * Math.asin(Math.sqrt(h));
  }

  /* ------------------------------------------------------ point in poly --- */
  function pointInRing(x, y, ring) {
    let inside = false;
    for (let i = 0, j = ring.length - 1; i < ring.length; j = i++) {
      const xi = ring[i][0], yi = ring[i][1];
      const xj = ring[j][0], yj = ring[j][1];
      if ((yi > y) !== (yj > y) && x < ((xj - xi) * (y - yi)) / (yj - yi) + xi) inside = !inside;
    }
    return inside;
  }

  function pointInPoly(x, y, poly) {
    if (!pointInRing(x, y, poly[0])) return false;
    for (let i = 1; i < poly.length; i++) if (pointInRing(x, y, poly[i])) return false;
    return true;
  }

  function districtFor(f) {
    const k = state.lang === "as" ? "as" : "en";
    if (f.layer === "district") return f.name[k];
    if (f.layer === "ne_state" || f.layer === "neighbour") return null;
    if (!store.districtRings.length) return null;
    for (const d of store.districtRings) {
      for (const poly of d.polys) {
        if (pointInPoly(f.lng, f.lat, poly)) {
          const feat = featureForDistrict(d.name);
          return feat ? feat.name[k] : d.name;
        }
      }
    }
    return null;
  }

  /* ------------------------------------------------------------ load --- */
  const BASE = document.documentElement.getAttribute("data-base") || "";

  async function getJSON(url) {
    const res = await fetch(BASE + url, { cache: "no-cache" });
    if (!res.ok) throw new Error(`${url}: ${res.status}`);
    return res.json();
  }

  async function loadAll() {
    const [features, districts, rivers, parks] = await Promise.all([
      getJSON("data/features.json"),
      getJSON("data/assam-districts.geojson"),
      getJSON("data/assam-rivers.geojson"),
      getJSON("data/assam-parks.geojson"),
    ]);
    store.data = features;
    store.geo = { districts, rivers, parks, neStates: null, neighbours: null };
    features.layers.forEach((l) => (store.layerById[l.id] = l));
    features.features.forEach((f) => (store.featureById[f.id] = f));
    store.districtRings = districts.features.map((ft) => {
      const g = ft.geometry;
      const polys = g.type === "Polygon" ? [g.coordinates] : g.coordinates;
      return { name: ft.properties.name, polys };
    });
  }

  /* ------------------------------------------------------------- map --- */
  const GLYPH = {
    district: '<path d="M3 3h8v8H3zM13 3h8v8h-8zM3 13h8v8H3zM13 13h8v8h-8z"/>',
    river: '<path d="M2 13c2.2 0 2.2-2 4.4-2s2.2 2 4.4 2 2.2-2 4.4-2 2.2 2 4.4 2v3.4c-2.2 0-2.2 2-4.4 2s-2.2-2-4.4-2-2.2 2-4.4 2-2.2-2-4.4-2z"/>',
    park: '<path d="M12 2 6.5 11H10v3H7l3.2 4h1.3v4h1.5v-4h1.2L18 14h-3v-3h3.4z"/>',
    sanctuary: '<path d="M12 13.2c2.9 0 5.8 2.3 5.8 4.7 0 1.9-1.4 2.9-2.9 2.9-1 0-1.9-.5-2.9-.5s-1.9.5-2.9.5c-1.5 0-2.9-1-2.9-2.9 0-2.4 2.9-4.7 5.8-4.7z"/><circle cx="6.2" cy="9" r="1.9"/><circle cx="10" cy="6.2" r="1.9"/><circle cx="14" cy="6.2" r="1.9"/><circle cx="17.8" cy="9" r="1.9"/>',
    heritage: '<path d="M12 2 4 8.2h16zM6.4 9.4h11.2v2.2H6.4zM7.4 12.4h2v8.4h-2zM11 12.4h2v8.4h-2zM14.6 12.4h2v8.4h-2zM5 21h14v1.4H5z"/>',
    city: '<path d="M5 3h9v18H5zM15 9h4v12h-4z"/><path d="M7.2 6h1.6v1.6H7.2zM10.2 6h1.6v1.6h-1.6zM7.2 9.4h1.6V11H7.2zM10.2 9.4h1.6V11h-1.6zM7.2 12.8h1.6v1.6H7.2zM10.2 12.8h1.6v1.6h-1.6z" fill="rgba(0,0,0,.25)"/>',
    hill: '<path d="M2 20 9 7l4.2 7.4L15.4 11 22 20z"/>',
    bridge: '<path d="M2 17.4h20V19H2zM4 17.4v-4a8 8 0 0 1 16 0v4h-2.2v-4a5.8 5.8 0 0 0-11.6 0v4z"/>',
    geo: '<path d="M6 2.6h12l-3.2 5.2L18 13H6z"/><path d="M4.6 2h2v20h-2z"/>',
    ne_state: '<path d="m12 2 2.9 6.2 6.6.8-4.9 4.6 1.3 6.6L12 17l-5.9 3.2 1.3-6.6L2.5 9l6.6-.8z"/>',
    borderpoint: '<path d="M5 2h2v20H5zM8 3h11l-2.6 4.4L19 12H8z"/>',
    neighbour: '<circle cx="12" cy="12" r="8.4" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M3.6 12h16.8M12 3.6c2.6 2.3 4 5.2 4 8.4s-1.4 6.1-4 8.4c-2.6-2.3-4-5.2-4-8.4s1.4-6.1 4-8.4z" fill="none" stroke="currentColor" stroke-width="1.5"/>',
  };

  function pinHtml(f) {
    const layer = store.layerById[f.layer];
    return `<div class="mk" style="--c:${layer.color}"><svg viewBox="0 0 24 24">${GLYPH[f.layer] || GLYPH.district}</svg></div>`;
  }

  function initMap() {
    const map = L.map("map", {
      zoomControl: false,
      minZoom: 5,
      maxZoom: 13,
      maxBounds: [[21.4, 87.2], [29.6, 98.0]],
      // 0.9 made the edge feel like a wall: the drag stops dead and snaps back
      maxBoundsViscosity: 0.55,
      zoomSnap: 0.25,
      // half-level steps on the buttons, and a slower wheel, so a zoom in does
      // not jump past the label you were reading
      zoomDelta: 0.5,
      // Leaflet animates zooms up to 4 levels by default; the district view
      // jumps further than that, so raise the threshold
      zoomAnimationThreshold: 6,
      wheelPxPerZoomLevel: 90,
      wheelDebounceTime: 50,
      inertiaDeceleration: 2800,
      attributionControl: true,
    });
    L.control.zoom({ position: "bottomright" }).addTo(map);

    map.createPane("paneRegions");
    map.getPane("paneRegions").style.zIndex = 320;
    map.createPane("paneParks");
    map.getPane("paneParks").style.zIndex = 350;
    map.createPane("paneRivers");
    map.getPane("paneRivers").style.zIndex = 360;
    map.createPane("paneDistricts");
    map.getPane("paneDistricts").style.zIndex = 340;

    store.map = map;
    store.labelsGroup = L.layerGroup().addTo(map);
    store.targetLayer = L.layerGroup().addTo(map);

    map.attributionControl.setPrefix("");
    map.attributionControl.addAttribution(
      'Boundaries: <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> &middot; ' +
      '<a href="https://www.naturalearthdata.com/">Natural Earth</a>',
    );
    fitRegion(false);
    map.on("zoomend resize", updateLabelVisibility);
    map.on("moveend", () => {
      updateLabelVisibility();
      if (!pendingFit) return;
      pendingFit = false;
      const c = map.getCenter();
      lastFit = { lat: c.lat, lng: c.lng, zoom: map.getZoom() };
    });
  }

  /* Fitting the whole state — or the whole North-East — leaves the labels tiny.
     Wide screens get half a level closer, and so does a phone showing the
     North-East, where the full view would be unreadable. */
  function defaultZoomOffset() {
    const width = store.map.getSize().x;
    if (width >= 1000) return 0.5;
    if (width < 700 && state.region === "ne") return 0.5;
    return 0;
  }

  function fitRegion(animate) {
    pendingFit = true;
    const map = store.map;
    const bounds = L.latLngBounds(BOUNDS[state.region]);
    const extra = defaultZoomOffset();
    if (!extra) {
      map.fitBounds(bounds, { padding: [20, 20], animate: !!animate, duration: animate ? 0.6 : 0 });
      return;
    }
    const zoom = map.getBoundsZoom(bounds, false, [20, 20]) + extra;
    if (animate) map.flyTo(bounds.getCenter(), zoom, { duration: 0.6 });
    else map.setView(bounds.getCenter(), zoom, { animate: false });
  }

  function settleMap() {
    if (!store.map) return;
    const c = store.map.getCenter();
    const untouched = !state.selected && lastFit &&
      Math.abs(store.map.getZoom() - lastFit.zoom) < 0.01 &&
      Math.abs(c.lat - lastFit.lat) < 1e-4 &&
      Math.abs(c.lng - lastFit.lng) < 1e-4;
    store.map.invalidateSize();
    if (untouched) fitRegion(false);
    updateLabelVisibility();
  }

  /* ---------------------------------------------------------- layers --- */
  function buildLayerGroups() {
    const map = store.map;

    for (const id of REGION_LAYERS.assam.concat(REGION_LAYERS.ne)) {
      const group = L.layerGroup();
      store.layerGroups[id] = group;
    }

    /* districts */
    const districtGroup = store.layerGroups.district;
    const dLayer = L.geoJSON(store.geo.districts, {
      pane: "paneDistricts",
      style: () => ({
        color: "#c07a3c",
        weight: 0.9,
        opacity: 0.75,
        fillColor: "#f7d9a4",
        fillOpacity: 0.55,
      }),
      onEachFeature: (ft, layer) => {
        const feat = featureForDistrict(ft.properties.name);
        const label = feat ? nameText(feat) : ft.properties.name;
        layer.bindTooltip(label, { sticky: true, className: "district-label", direction: "top" });
        const nameTag = L.marker(layer.getBounds().getCenter(), {
          icon: L.divIcon({ className: "dmap-name-wrap", html: `<span class="dmap-name">${esc(label)}</span>`, iconSize: [0, 0] }),
          interactive: false,
          keyboard: false,
        });
        districtGroup.addLayer(nameTag);
        store.districtLabels.push({
          marker: nameTag, bounds: layer.getBounds(), text: label, district: ft.properties.name,
        });
        layer.on("mouseover", () => layer.setStyle({ fillOpacity: 0.75, weight: 1.7 }));
        layer.on("mouseout", () => layer.setStyle({ fillOpacity: 0.55, weight: 0.9 }));
        if (feat) {
          layer.on("click", () => select(feat.id));
          store.geoIndex["d:" + norm(ft.properties.name)] = layer;
        }
      },
    });
    districtGroup.addLayer(dLayer);

    /* parks */
    const parkGroup = store.layerGroups.park;
    const pLayer = L.geoJSON(store.geo.parks, {
      pane: "paneParks",
      style: () => ({
        color: "#15803d",
        weight: 1.2,
        opacity: 0.8,
        fillColor: "#22c55e",
        fillOpacity: 0.2,
      }),
      filter: (ft) => !!featureForOsm("park", ft.properties.name),
      onEachFeature: (ft, layer) => {
        const feat = featureForOsm("park", ft.properties.name);
        if (!feat) return;
        layer.bindTooltip(nameText(feat), { sticky: true, className: "district-label", direction: "top" });
        layer.on("mouseover", () => layer.setStyle({ fillOpacity: 0.32 }));
        layer.on("mouseout", () => layer.setStyle({ fillOpacity: 0.2 }));
        layer.on("click", () => select(feat.id));
        store.geoIndex["p:" + norm(ft.properties.name)] = layer;
      },
    });
    parkGroup.addLayer(pLayer);

    /* sanctuaries with polygons */
    const sLayer = L.geoJSON(store.geo.parks, {
      pane: "paneParks",
      filter: (ft) => !!featureForOsm("sanctuary", ft.properties.name),
      style: () => ({
        color: "#4d7c0f", weight: 1.1, opacity: 0.75,
        fillColor: "#84cc16", fillOpacity: 0.16,
      }),
      onEachFeature: (ft, layer) => {
        const feat = featureForOsm("sanctuary", ft.properties.name);
        if (!feat) return;
        layer.bindTooltip(nameText(feat), { sticky: true, className: "district-label", direction: "top" });
        layer.on("mouseover", () => layer.setStyle({ fillOpacity: 0.3 }));
        layer.on("mouseout", () => layer.setStyle({ fillOpacity: 0.16 }));
        layer.on("click", () => select(feat.id));
      },
    });
    store.layerGroups.sanctuary.addLayer(sLayer);

    /* rivers */
    const riverGroup = store.layerGroups.river;
    const rLayer = L.geoJSON(store.geo.rivers, {
      pane: "paneRivers",
      filter: (ft) => !!featureForOsm("river", ft.properties.name),
      style: (ft) => ({
        color: ft.properties.approx ? "#0ea5e9" : "#0284c7",
        weight: /Brahmaputra|Barak/.test(ft.properties.name) ? 3.4 : 2,
        opacity: ft.properties.approx ? 0.55 : 0.85,
        dashArray: ft.properties.approx ? "5 5" : null,
      }),
      onEachFeature: (ft, layer) => {
        const feat = featureForOsm("river", ft.properties.name);
        if (!feat) return;
        layer.bindTooltip(nameText(feat), {
          permanent: true, direction: "center", className: "river-label", opacity: 0.95,
        });
        store.riverLabels.push({ layer, text: nameText(feat) });
        layer.on("mouseover", () => layer.setStyle({ weight: 4 }));
        layer.on("mouseout", () => layer.setStyle({ weight: /Brahmaputra|Barak/.test(ft.properties.name) ? 3.4 : 2 }));
        layer.on("click", () => select(feat.id));
        store.geoIndex["r:" + norm(ft.properties.name)] = layer;
      },
    });
    riverGroup.addLayer(rLayer);

    buildNeLayers();
    buildAssamBase();

    /* markers — districts and rivers skip them: their names sit on the shape
       itself and the shape is tappable */
    for (const f of store.data.features) {
      if (f.layer === "district" || f.layer === "river") continue;
      const layer = store.layerById[f.layer];
      if (!layer) continue;
      const marker = L.marker([f.lat, f.lng], {
        icon: L.divIcon({
          className: "",
          html: pinHtml(f),
          iconSize: [27, 27],
          iconAnchor: [13, 26],
        }),
        title: f.name.en,
        keyboard: true,
        riseOnHover: true,
      });
      marker.bindTooltip(nameText(f), { direction: "top", offset: [0, -22], className: "district-label" });
      marker.on("click", () => select(f.id));
      marker.on("mouseover", () => marker.setTooltipContent(nameText(f)));
      store.markerIndex[f.id] = marker;
      if (!store.layerGroups[f.layer]._cluster) {
        store.layerGroups[f.layer]._cluster = L.markerClusterGroup({
          maxClusterRadius: 44,
          showCoverageOnHover: false,
          spiderfyDistanceMultiplier: 1.4,
          iconCreateFunction: (c) => {
            const n = c.getChildCount();
            const size = n > 20 ? 44 : n > 8 ? 38 : 32;
            return L.divIcon({
              html: `<div class="cluster-ico" style="width:${size}px;height:${size}px">${n}</div>`,
              className: "",
              iconSize: [size, size],
            });
          },
        });
        store.layerGroups[f.layer].addLayer(store.layerGroups[f.layer]._cluster);
      }
      store.layerGroups[f.layer]._cluster.addLayer(marker);
    }
  }

  function featureForDistrict(osmName) {
    const key = norm(ALIAS[norm(osmName)] || osmName);
    return store.data.features.find(
      (f) => f.layer === "district" && norm(f.name.en) === key
    ) || null;
  }

  function normOsm(s) {
    return norm(s).replace(/\s+(river|nadi|gang)$/, "");
  }

  /* map labels come from OSM names ("Kopili River") or plain feature names
     ("Mizoram"), so match on either */
  function featureForLabel(name) {
    const n = normOsm(name);
    return store.data.features.find((f) => (f.osm && normOsm(f.osm) === n) || norm(f.name.en) === norm(name));
  }

  function featureForOsm(layer, osmName) {
    const n = normOsm(osmName);
    return store.data.features.find(
      (f) => f.layer === layer && f.osm && normOsm(f.osm) === n
    ) || store.data.features.find(
      (f) => f.layer === layer && f.osm && (n.startsWith(normOsm(f.osm)) || normOsm(f.osm).startsWith(n))
    ) || null;
  }

  let nePromise = null;
  let neBuilt = false;

  function featureByName(layer, name) {
    const n = norm(name);
    return store.data.features.find(
      (f) => f.layer === layer && (norm(f.name.en) === n || norm(f.name.en).startsWith(n))
    );
  }

  function polyStyle(fill, line, dash) {
    return () => ({
      color: line, weight: 1.2, opacity: 0.6, dashArray: dash || null,
      fillColor: fill, fillOpacity: 0.05,
    });
  }

  function hoverablePoly(layer, fillOpacity) {
    const weight = layer.options.weight || 1;
    layer.on("mouseover", () => layer.setStyle({ fillOpacity: Math.min(fillOpacity + 0.1, 1), weight: weight + 0.7 }));
    layer.on("mouseout", () => layer.setStyle({ fillOpacity, weight }));
  }

  function hoverable(layer) {
    layer.on("mouseover", () => layer.setStyle({ fillOpacity: 0.15, weight: 1.8 }));
    layer.on("mouseout", () => layer.setStyle({ fillOpacity: 0.05, weight: 1.2 }));
  }

  /* Assam's land shape with its district lines: shown only when the districts
     layer is off, so switching every layer off still leaves a readable map
     instead of a hole between the neighbouring states */
  function buildAssamBase() {
    if (store.assamBase || !store.geo.districts) return;
    store.assamBase = L.geoJSON(store.geo.districts, {
      pane: "paneRegions",
      style: { color: "#d8c7a1", weight: 1, opacity: 0.9, fillColor: "#f0e6cd", fillOpacity: 0.95 },
      onEachFeature: (ft, layer) => {
        const feat = featureForDistrict(ft.properties.name);
        if (!feat) return;
        layer.on("click", () => select(feat.id));
        layer.on("mouseover", () => layer.setStyle({ fillOpacity: 1, weight: 1.6 }));
        layer.on("mouseout", () => layer.setStyle({ fillOpacity: 0.95, weight: 1 }));
      },
    });
  }

  function buildNeLayers() {
    if (neBuilt || !store.geo.neStates) return;
    neBuilt = true;

    const sisterFill = 0.7;
    const countryFill = 0.62;

    /* muted outline of the whole region: always on, so switching the detail
       layers off never leaves Assam floating on empty paper */
    L.geoJSON(store.geo.neStates, {
      pane: "paneRegions",
      interactive: false,
      style: (ft) => (ft.properties.role === "sister"
        ? { color: "#b5c0b0", weight: 0.9, opacity: 0.7, fillColor: "#e7ebdf", fillOpacity: 0.55 }
        : { color: "#c4b9a1", weight: 1, opacity: 0.6, dashArray: "4 3", fillColor: "#efeade", fillOpacity: 0.45 }),
    }).addTo(store.map);
    L.geoJSON(store.geo.neighbours, {
      pane: "paneRegions",
      interactive: false,
      style: { color: "#c4b9a1", weight: 1.1, opacity: 0.6, dashArray: "6 4", fillColor: "#f3ede1", fillOpacity: 0.45 },
    }).addTo(store.map);

    /* sister states: pale sage land under the district lines */
    const states = L.geoJSON(store.geo.neStates, {
      pane: "paneRegions",
      filter: (ft) => ft.properties.role === "sister" && ft.properties.name !== "Assam",
      style: {
        color: "#8ea78c", weight: 1, opacity: 0.9,
        fillColor: "#dfe7d8", fillOpacity: sisterFill,
      },
      onEachFeature: (ft, layer) => {
        const feat = featureByName("ne_state", ft.properties.name);
        layer.bindTooltip(feat ? nameText(feat) : ft.properties.name, {
          permanent: true, direction: "center", className: "ne-label",
        });
        hoverablePoly(layer, sisterFill);
        layer.on("click", () => { if (feat) select(feat.id); });
      },
    });
    store.layerGroups.ne_state.addLayer(states);

    const corridor = L.geoJSON(store.geo.neStates, {
      pane: "paneRegions",
      filter: (ft) => ft.properties.role === "corridor",
      style: {
        color: "#9a9385", weight: 1, opacity: 0.9, dashArray: "4 3",
        fillColor: "#e9e6dd", fillOpacity: 0.65,
      },
      onEachFeature: (ft, layer) => {
        layer.bindTooltip(`${ft.properties.name} · Siliguri corridor`, {
          sticky: true, className: "district-label", direction: "top",
        });
      },
    });
    store.layerGroups.ne_state.addLayer(corridor);

    /* countries: paper land, dashed brown international boundary */
    const countries = L.geoJSON(store.geo.neighbours, {
      pane: "paneRegions",
      style: {
        color: "#9b8464", weight: 1.3, opacity: 0.95, dashArray: "7 5",
        fillColor: "#f2ebdd", fillOpacity: countryFill,
      },
      onEachFeature: (ft, layer) => {
        const feat = featureByName("neighbour", ft.properties.name);
        layer.bindTooltip(feat ? nameText(feat) : ft.properties.name, {
          permanent: true, direction: "center", className: "ne-label ne-label-country",
        });
        hoverablePoly(layer, countryFill);
        layer.on("click", () => { if (feat) select(feat.id); });
      },
    });
    store.layerGroups.neighbour.addLayer(countries);

    const assamLabel = L.marker([26.32, 92.85], {
      icon: L.divIcon({
        className: "",
        html: '<div class="ne-label ne-label-assam">Assam · অসম</div>',
        iconSize: [0, 0],
      }),
      interactive: false,
      keyboard: false,
    });
    store.layerGroups.ne_state.addLayer(assamLabel);
  }

  function ensureNe() {
    if (store.geo.neStates && store.geo.neighbours) return Promise.resolve();
    if (nePromise) return nePromise;
    nePromise = Promise.all([
      getJSON("data/ne-states.geojson"),
      getJSON("data/neighbours.geojson"),
    ])
      .then(([states, countries]) => {
        store.geo.neStates = states;
        store.geo.neighbours = countries;
        buildNeLayers();
        renderLayerGroups();
      })
      .catch((err) => {
        console.error("[AxomMap]", err);
        toast("Could not load the North-East boundary data");
      });
    return nePromise;
  }

  function activeLayers() {
    return REGION_LAYERS[state.region].filter((id) => state.layers.has(id));
  }

  function renderLayerGroups() {
    const map = store.map;
    const active = new Set(activeLayers());
    if (store.assamBase) {
      const wantBase = !active.has("district");
      if (wantBase && !map.hasLayer(store.assamBase)) map.addLayer(store.assamBase);
      if (!wantBase && map.hasLayer(store.assamBase)) map.removeLayer(store.assamBase);
    }
    for (const id in store.layerGroups) {
      const group = store.layerGroups[id];
      if (active.has(id)) {
        if (!map.hasLayer(group)) map.addLayer(group);
      } else if (map.hasLayer(group)) {
        map.removeLayer(group);
      }
    }
  }

  function updateLabelVisibility() {
    const map = store.map;
    const size = map.getSize();
    const base = map.getContainer().getBoundingClientRect();
    const placed = [];

    // pins and clusters sit above the labels, so they claim their space first
    map.getContainer().querySelectorAll(".leaflet-marker-icon").forEach((el) => {
      const r = el.getBoundingClientRect();
      placed.push({ x1: r.left - base.left, x2: r.right - base.left, y1: r.top - base.top, y2: r.bottom - base.top });
    });

    const fits = (r, pad) => !placed.some((p) => (
      r.x1 < p.x2 + pad && r.x2 > p.x1 - pad && r.y1 < p.y2 + pad && r.y2 > p.y1 - pad
    ));

    const items = [];
    for (const item of store.districtLabels) {
      const tag = item.marker.getElement();
      const span = tag && tag.firstChild;
      if (!span) continue;
      const nw = map.latLngToContainerPoint(item.bounds.getNorthWest());
      const se = map.latLngToContainerPoint(item.bounds.getSouthEast());
      items.push({
        span,
        text: item.text,
        box: { x1: Math.min(nw.x, se.x), x2: Math.max(nw.x, se.x), y1: Math.min(nw.y, se.y), y2: Math.max(nw.y, se.y) },
        center: map.latLngToContainerPoint(item.bounds.getCenter()),
        area: Math.abs((se.x - nw.x) * (se.y - nw.y)),
      });
    }
    items.sort((a, b) => b.area - a.area);

    for (const it of items) {
      const fs = parseFloat(getComputedStyle(it.span).fontSize) || 10;
      const w = it.text.length * fs * 0.6 + 10;
      const h = fs * 1.5 + 2;
      const inside = it.center.x >= it.box.x1 - 8 && it.center.x <= it.box.x2 + 8 &&
        it.center.y >= it.box.y1 - 8 && it.center.y <= it.box.y2 + 8;
      let spot = null;
      for (const [dx, dy] of [[0, 0], [0, -h], [0, h], [-w / 2, 0], [w / 2, 0],
        [-w / 2, -h], [w / 2, -h], [-w / 2, h], [w / 2, h]]) {
        const rect = {
          x1: it.center.x + dx - w / 2, x2: it.center.x + dx + w / 2,
          y1: it.center.y + dy - h / 2, y2: it.center.y + dy + h / 2,
        };
        const inside2 = rect.x1 > 2 && rect.x2 < size.x - 2 && rect.y1 > 2 && rect.y2 < size.y - 2;
        if (inside2 && fits(rect, 4)) { spot = { rect, dx, dy }; break; }
      }
      const show = !!spot && inside && it.area >= LABEL_MIN_AREA;
      it.span.style.display = show ? "" : "none";
      if (show) {
        it.span.style.transform = `translate(calc(-50% + ${spot.dx}px), calc(-50% + ${spot.dy}px))`;
        placed.push(spot.rect);
      }
    }

    for (const item of store.riverLabels) {
      const tip = item.layer.getTooltip();
      const el = tip && tip.getElement();
      if (!el) continue;
      const c = map.latLngToContainerPoint(item.layer.getBounds().getCenter());
      const fs = parseFloat(getComputedStyle(el).fontSize) || 10;
      const w = item.text.length * fs * 0.6 + 16;
      const h = fs * 1.5 + 6;
      let spot = null;
      for (const [dx, dy] of [[0, 0], [0, -h], [0, h]]) {
        const rect = { x1: c.x + dx - w / 2, x2: c.x + dx + w / 2, y1: c.y + dy - h / 2, y2: c.y + dy + h / 2 };
        const inside2 = rect.x1 > 2 && rect.x2 < size.x - 2 && rect.y1 > 2 && rect.y2 < size.y - 2;
        if (inside2 && fits(rect, 4)) { spot = rect; break; }
      }
      el.style.display = spot ? "" : "none";
      if (spot) placed.push(spot);
    }
  }

  /* ------------------------------------------------------------ list --- */
  function matches(f, q) {
    if (!q) return true;
    const layer = store.layerById[f.layer];
    const hay = [
      f.name.en, f.name.as, f.sub.en, f.sub.as,
      layer.en, layer.as, ...(f.tags || []),
    ].join(" ").toLowerCase();
    return q.split(/\s+/).every((word) => hay.includes(word));
  }

  function visibleFeatures() {
    const q = state.search.trim().toLowerCase();
    const layers = new Set(activeLayers());
    return store.data.features.filter(
      (f) => layers.has(f.layer) && matches(f, q)
    );
  }

  function renderList() {
    const box = $("#searchResults");
    if (!box) return;
    const q = (state.search || "").trim();
    if (!q) {
      box.hidden = true;
      box.innerHTML = "";
      return;
    }
    box.innerHTML = visibleFeatures().slice(0, 8).map((f) => {
      const layer = store.layerById[f.layer];
      return `<button class="card${state.selected === f.id ? " is-active" : ""}" data-id="${f.id}" role="listitem" style="--c:${layer.color}">
        <div class="row"><span class="swatch"></span><span class="nm">${nameHtml(f)}</span>
        <span class="tag">${esc(state.lang === "as" ? layer.unit_as : layer.unit_en)}</span></div>
        <div class="sb">${subHtml(f)}</div>
      </button>`;
    }).join("") || `<p class="facts-empty">${t("list.empty")}</p>`;
    box.hidden = false;
  }

  function closeSearchResults() {
    state.search = "";
    $("#searchInput").value = "";
    renderList();
  }

  function renderLayerChips() {
    const wrap = $("#layerToggles");
    const ids = REGION_LAYERS[state.region];
    const counts = {};
    store.data.features.forEach((f) => (counts[f.layer] = (counts[f.layer] || 0) + 1));
    wrap.innerHTML = ids.map((id) => {
      const l = store.layerById[id];
      const on = state.layers.has(id);
      return `<button class="chip" data-layer="${id}" aria-pressed="${on}" style="--c:${l.color}">
        <span class="cb" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="m5 12.5 4.5 4.5L19 7.5" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg></span>
        <span class="lbl">${esc(state.lang === "as" ? l.as : l.en)}</span>
        <span class="n">${counts[id] || 0}</span>
      </button>`;
    }).join("");
  }

  function renderLegend() {
    const ids = activeLayers();
    $("#legend").hidden = ids.length === 0;
    $("#legend").innerHTML = ids.map((id) => {
      const l = store.layerById[id];
      return `<span><i style="background:${l.color}"></i>${esc(state.lang === "as" ? l.as : l.en)}</span>`;
    }).join("");
  }

  /* ---------------------------------------------------------- detail --- */
  function select(id, opts) {
    const f = store.featureById[id];
    if (!f) return;
    const wantRegion = f.layer === "ne_state" || f.layer === "neighbour" ? "ne" : "assam";
    if (wantRegion !== state.region) setRegion(wantRegion);
    state.selected = id;
    renderDetail(f);
    closeSearchResults();
    const detail = $("#detail");
    detail.hidden = false;
    requestAnimationFrame(() => detail.classList.add("is-open"));
    if (!opts || opts.fly !== false) {
      store.map.flyTo([f.lat, f.lng], Math.max(store.map.getZoom(), 9), { duration: 0.6 });
    }
    syncUrl();
  }

  function hideDetail() {
    state.selected = null;
    const detail = $("#detail");
    detail.classList.remove("is-open");
    setTimeout(() => { if (!state.selected) detail.hidden = true; }, 300);
    renderList();
  }

  function closeDetail() {
    state.selected = null;
    const detail = $("#detail");
    detail.classList.remove("is-open");
    setTimeout(() => { if (!state.selected) detail.hidden = true; }, 300);
    syncUrl();
    renderList();
  }

  function renderDetail(f) {
    const layer = store.layerById[f.layer];
    const dist = districtFor(f);
    const div = (f.tags || []).find((x) => ["lower", "north", "upper", "central", "barak"].includes(x));
    const divName = div ? {
      lower: ["Lower Assam", "নামনি অসম"],
      north: ["North Assam", "উত্তৰ অসম"],
      upper: ["Upper Assam", "ওপৰ অসম"],
      central: ["Central Assam", "মধ্য অসম"],
      barak: ["Barak Valley", "বৰাক উপত্যকা"],
    }[div] : null;

    const meta = [];
    if (dist && f.layer !== "district") meta.push(`<span>${t("detail.locatedIn")}: <b>${esc(dist)}</b></span>`);
    if (divName) meta.push(`<span>${t("detail.division")}: <b>${state.lang === "as" ? divName[1] : divName[0]}</b></span>`);
    meta.push(`<span>${fmtCoords(f.lat, f.lng)}</span>`);

    const html = `
      <div class="d-hero" style="--c:${layer.color}">
        <span class="d-badge" style="--c:${layer.color}">${esc(state.lang === "as" ? layer.unit_as : layer.unit_en)}</span>
        <h2 class="d-name">${nameHtml(f)}</h2>
        <p class="d-sub">${subHtml(f)}</p>
      </div>
      <div class="d-facts">${f.facts.map(factHtml).join("")}</div>
      ${f.exam ? `<div class="exam">
        <div class="lbl"><svg viewBox="0 0 24 24"><path d="m12 2 2.9 6.2 6.6.8-4.9 4.6 1.3 6.6L12 17l-5.9 3.2 1.3-6.6L2.5 9l6.6-.8z" fill="currentColor"/></svg>${t("detail.exam")}</div>
        ${state.lang === "as" ? `<p class="as" lang="as">${esc(f.exam.as)}</p>` : state.lang === "en" ? `<p>${esc(f.exam.en)}</p>` : `<p>${esc(f.exam.en)}</p><p class="as" lang="as">${esc(f.exam.as)}</p>`}
      </div>` : ""}
      <div class="d-meta">${meta.join("")}</div>
      <div class="d-actions">
        <button class="btn" id="zoomThis">${t("detail.zoom")}</button>
        <a class="btn ghost" target="_blank" rel="noopener"
           href="https://www.google.com/maps/search/?api=1&query=${f.lat},${f.lng}">${t("detail.maps")}</a>
      </div>`;

    $("#detailBody").innerHTML = html;
    $("#zoomThis").addEventListener("click", () => store.map.flyTo([f.lat, f.lng], 11, { duration: 0.6 }));
  }

  /* ----------------------------------------------------------- region --- */
  function setRegion(region) {
    if (state.region === region) return;
    state.region = region;
    state.layers = new Set(DEFAULT_LAYERS[region]);
    state.search = "";
    $("#searchInput").value = "";
    renderLayerChips();
    renderLayerGroups();
    renderList();
    renderFacts();
    renderLegend();
    $$(".region-switch button").forEach((b) => b.classList.toggle("is-active", b.dataset.region === region));
    fitRegion(true);
    closeDetail();
    if (region === "ne") ensureNe();
  }

  /* ------------------------------------------------------------- view --- */
  function setView(view, opts) {
    state.view = view;
    const target = view === "facts" ? "#factsView" : "#axm";
    const el = $(target);
    if (el && !(opts && opts.silent)) el.scrollIntoView({ behavior: "smooth", block: "start" });
    if (view === "facts") renderFacts();
    syncUrl();
  }

  /* Only a selected place and the facts table are worth a hash. The plain map
     is the page itself, so it keeps the clean /map/ URL that gets shared. */
  function syncUrl() {
    const url = state.view === "facts" ? "#facts"
      : state.selected ? "#/place/" + state.selected
      : location.pathname + location.search;
    history.replaceState(null, "", url);
  }

  /* ------------------------------------------------------------ facts --- */
  function renderFacts() {
    const sel = $("#factsLayer");
    if (!sel.options.length) {
      sel.innerHTML = `<option value="">${t("facts.allTypes")}</option>` +
        store.data.layers.map((l) => `<option value="${l.id}">${esc(state.lang === "as" ? l.as : l.en)}</option>`).join("");
    }
    const q = $("#factsSearch").value.trim().toLowerCase();
    const layerFilter = sel.value;
    const layerRank = (f) => store.data.layers.findIndex((l) => l.id === f.layer);
    const rows = store.data.features.filter((f) => {
      if (layerFilter && f.layer !== layerFilter) return false;
      if (!q) return true;
      return [f.name.en, f.name.as, f.sub.en, f.sub.as, f.exam ? f.exam.en : "", f.exam ? f.exam.as : ""]
        .join(" ").toLowerCase().includes(q);
    }).sort((x, y) => layerRank(x) - layerRank(y) || x.name.en.localeCompare(y.name.en));
    const body = $("#factsBody");
    const cols = $$("#factsView thead th").map((th) => th.textContent.trim());
    body.innerHTML = rows.map((f) => {
      const l = store.layerById[f.layer];
      const d = districtFor(f);
      return `<tr data-id="${f.id}">
        <td class="nm">${nameHtml(f)}</td>
        <td class="type"><span class="pill" style="--c:${l.color}">${esc(state.lang === "as" ? l.unit_as : l.unit_en)}</span></td>
        <td data-label="${esc(cols[2] || "")}">${esc(d || "—")}</td>
        <td class="exam-cell" data-label="${esc(cols[3] || "")}">${f.exam ? esc(state.lang === "as" ? f.exam.as : f.exam.en) : ""}</td>
      </tr>`;
    }).join("") || `<tr><td colspan="4" class="facts-empty">${t("facts.empty")}</td></tr>`;
  }

  /* ---------------------------------------------------------- language --- */
  function setLang(lang) {
    lang = lang === "as" ? "as" : "en";
    state.lang = lang;
    localStorage.setItem("axom.lang", lang);
    $$(".lang-switch .lang-opt").forEach((b) => {
      const on = b.dataset.lang === lang;
      b.classList.toggle("is-active", on);
      b.setAttribute("aria-pressed", on ? "true" : "false");
    });
    document.documentElement.lang = lang;
    LANG = lang;
    applyStaticI18n();
    syncFullScreen(isFullScreen());
    renderLayerChips();
    renderList();
    renderLegend();
    if (state.selected) renderDetail(store.featureById[state.selected]);
    if (state.view === "facts") {
      $("#factsLayer").options.length = 0;
      renderFacts();
    }
    // refresh marker tooltips
    for (const id in store.markerIndex) {
      const f = store.featureById[id];
      store.markerIndex[id].setTooltipContent(nameText(f));
    }
    // refresh district name tags
    for (const item of store.districtLabels) {
      const feat = featureForDistrict(item.district);
      const tag = item.marker.getElement();
      const span = tag && tag.firstChild;
      if (!feat || !span) continue;
      item.text = nameText(feat);
      span.textContent = item.text;
    }
    updateLabelVisibility();

    // refresh geo tooltips
    store.map.eachLayer((l) => {
      if (l.feature && l.getTooltip && l.getTooltip()) {
        const props = l.feature.properties || {};
        const osmName = props.name || props.state;
        if (!osmName) return;
        const feat = featureForLabel(osmName);
        if (feat) l.setTooltipContent(nameText(feat));
      }
    });
  }

  /* ------------------------------------------------------------ events --- */
  function bindEvents() {
    $$(".lang-switch .lang-opt").forEach((b) => b.addEventListener("click", () => setLang(b.dataset.lang)));
    $$(".region-switch button").forEach((b) => b.addEventListener("click", () => setRegion(b.dataset.region)));

    $("#layerToggles").addEventListener("click", (e) => {
      const btn = e.target.closest(".chip");
      if (!btn) return;
      const id = btn.dataset.layer;
      if (state.layers.has(id)) {
        state.layers.delete(id);
        if (state.selected && store.featureById[state.selected].layer === id) closeDetail();
      } else {
        state.layers.add(id);
      }
      renderLayerChips();
      renderLayerGroups();
      renderList();
      renderLegend();
    });

    let searchTimer;
    $("#searchInput").addEventListener("input", (e) => {
      clearTimeout(searchTimer);
      searchTimer = setTimeout(() => {
        state.search = e.target.value;
        renderList();
      }, 120);
    });

    $("#searchResults").addEventListener("click", (e) => {
      const card = e.target.closest(".card");
      if (card) select(card.dataset.id);
    });

    document.addEventListener("click", (e) => {
      if (!e.target.closest(".axm-search")) closeSearchResults();
    });

    $("#detailClose").addEventListener("click", closeDetail);
    // the toolbar wraps differently per width and font load, which changes the
    // map height after Leaflet has measured it; while the view is still at the
    // overview zoom, refit so the region stays centred
    let resizeTimer;
    const relayout = () => {
      clearTimeout(resizeTimer);
      resizeTimer = setTimeout(settleMap, 120);
    };
    window.addEventListener("resize", relayout);
    if (window.ResizeObserver) new ResizeObserver(relayout).observe($("#map"));

    const resetView = () => fitRegion(true);
    $("#resetView").addEventListener("click", resetView);
    $("#resetMap").addEventListener("click", resetView);

    $("#factsSearch").addEventListener("input", renderFacts);
    $("#factsLayer").addEventListener("change", renderFacts);
    $("#factsBody").addEventListener("click", (e) => {
      const tr = e.target.closest("tr[data-id]");
      if (!tr) return;
      const f = store.featureById[tr.dataset.id];
      if (f && !REGION_LAYERS[state.region].includes(f.layer)) {
        setRegion(f.layer === "ne_state" || f.layer === "neighbour" ? "ne" : "assam");
        if (!state.layers.has(f.layer)) {
          state.layers.add(f.layer);
          renderLayerChips();
          renderLayerGroups();
        }
      }
      setView("explore");
      setTimeout(() => select(tr.dataset.id), 60);
    });

    $("#fsToggle").addEventListener("click", () => (isFullScreen() ? exitFullScreen() : enterFullScreen()));
    document.addEventListener("fullscreenchange", () => {
      if (!document.fullscreenElement) {
        $("#mapCard").classList.remove("is-faux-fs");
        document.body.classList.remove("axm-fs-lock");
      }
      syncFullScreen(isFullScreen());
    });

    document.addEventListener("keydown", (e) => {
      if (e.key === "/" && document.activeElement.tagName !== "INPUT" && document.activeElement.tagName !== "SELECT") {
        e.preventDefault();
        $("#searchInput").focus();
      }
      if (e.key === "Escape") {
        if (isFullScreen()) exitFullScreen();
        else if (!$("#searchResults").hidden) closeSearchResults();
        else if (!$("#detail").hidden) closeDetail();
      }
    });

    window.addEventListener("hashchange", route);
  }

  /* ------------------------------------------------------- full screen --- */
  /* The whole card goes full screen, not just the canvas: the region switch,
     the search box and the layer chips have to stay reachable. iPhone Safari
     has no Element.requestFullscreen, so the same layout also runs as a fixed
     overlay (.is-faux-fs) — the only difference the user sees is the browser
     chrome staying put. Landscape is requested where the API allows it. */
  function isFullScreen() {
    const el = $("#mapCard");
    return document.fullscreenElement === el || el.classList.contains("is-faux-fs");
  }

  function syncFullScreen(on) {
    const el = $("#mapCard");
    const btn = $("#fsToggle");
    el.classList.toggle("is-full", on);
    btn.setAttribute("aria-pressed", on ? "true" : "false");
    const label = on ? t("map.exitFull") : t("map.fullscreen");
    btn.setAttribute("aria-label", label);
    btn.title = label;
    $("#fsLabel").textContent = t("map.exitFull");
    $("#fsLabelShort").textContent = t("map.exitShort");
    /* the canvas is resized after the class lands, so settle twice: once on
       the next frame and once after the layout has actually settled */
    requestAnimationFrame(() => {
      if (!store.map) return;
      store.map.invalidateSize();
      if (on) fitRegion(false);
    });
    setTimeout(settleMap, 260);
  }

  async function enterFullScreen() {
    const el = $("#mapCard");
    let native = false;
    if (el.requestFullscreen) {
      try {
        await el.requestFullscreen({ navigationUI: "hide" });
        native = true;
      } catch (err) {
        native = false;
      }
    }
    if (!native) {
      el.classList.add("is-faux-fs");
      document.body.classList.add("axm-fs-lock");
    }
    syncFullScreen(true);
    if (screen.orientation && screen.orientation.lock) {
      try {
        await screen.orientation.lock("landscape");
      } catch (err) {
        /* needs native full screen and a phone; the map is still usable */
      }
    }
  }

  async function exitFullScreen() {
    const el = $("#mapCard");
    if (document.fullscreenElement) {
      try {
        await document.exitFullscreen();
      } catch (err) {
        /* already out */
      }
    }
    el.classList.remove("is-faux-fs");
    document.body.classList.remove("axm-fs-lock");
    syncFullScreen(false);
    if (screen.orientation && screen.orientation.unlock) {
      try {
        screen.orientation.unlock();
      } catch (err) {
        /* ignore */
      }
    }
  }

  function route() {
    const h = location.hash;
    if (h.startsWith("#/place/")) {
      const id = h.slice(8);
      if (store.featureById[id]) {
        setView("explore");
        select(id, { fly: true });
      }
    } else if (h === "#facts" || h === "#/facts") {
      setView("facts");
    }
  }

  /* -------------------------------------------------------------- init --- */
  async function init() {
    try {
      await loadAll();
    } catch (err) {
      console.error(err);
      document.body.insertAdjacentHTML("afterbegin",
        `<div style="position:fixed;inset:0;display:grid;place-items:center;background:#f8f4ea;z-index:9999;padding:30px;text-align:center">
          <div><h2 style="font-family:Georgia,serif">Could not load map data</h2>
          <p style="color:#555;margin-top:8px">${esc(err.message)}<br>Serve the folder over HTTP (e.g. <code>python3 -m http.server</code>).</p></div>
        </div>`);
      return;
    }

    const initialHash = location.hash;
    LANG = state.lang;
    initMap();
    buildLayerGroups();
    if (state.region === "ne") await ensureNe();
    renderLayerChips();
    renderLayerGroups();
    renderList();
    renderFacts();
    renderLegend();
    bindEvents();
    setLang(state.lang);

    /* The page shares the site header, whose height changes with the nav rows
       and the viewport. The facts overlay starts below it, so track it. */
    const siteHeader = document.querySelector(".site-header");
    if (siteHeader) {
      const syncHeader = () => document.documentElement.style.setProperty("--site-header-h", siteHeader.offsetHeight + "px");
      syncHeader();
      new ResizeObserver(syncHeader).observe(siteHeader);
    }

    if (initialHash && initialHash !== "#/") {
      history.replaceState(null, "", initialHash);
      route();
    } else {
      setView("explore", { silent: true });
    }

    // Leaflet measures the map box before the toolbar wraps and the Assamese
    // font loads, so settle again once the layout is final
    requestAnimationFrame(settleMap);
    setTimeout(settleMap, 350);
    window.addEventListener("load", settleMap);
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(settleMap);

  }

  return {
    init,
    state,
    store,
    t,
    esc,
    nameHtml,
    nameText,
    select,
    setView,
    setLang,
    setRegion,
    toast,
    haversine,
    districtFor,
    visibleFeatures,
    closeDetail,
    hideDetail,
  };
})();

document.addEventListener("DOMContentLoaded", () => App.init());

window.App = App;
