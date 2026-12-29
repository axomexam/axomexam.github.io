/* ============================================================
   Axom Space Map — the 3D solar-system view
   ------------------------------------------------------------
   No library: a small perspective camera on a 2D canvas. World units are
   the drawing units in data.js, the camera orbits the Sun on a sphere, and
   every frame sorts the bodies by depth so a planet in front covers the one
   behind it. Wheel, pinch, the + / - buttons and the zoom slider all move
   the same `dist` value, so they stay in step.
   ============================================================ */
"use strict";

(() => {
  const $ = (sel, root) => (root || document).querySelector(sel);
  const $$ = (sel, root) => Array.from((root || document).querySelectorAll(sel));
  const LANG = document.documentElement.lang === "as" ? "as" : "en";
  const TAU = Math.PI * 2;
  const clamp = (v, lo, hi) => Math.min(hi, Math.max(lo, v));
  const lerp = (a, b, t) => a + (b - a) * t;
  const dot = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2];
  const cross = (a, b) => [
    a[1] * b[2] - a[2] * b[1],
    a[2] * b[0] - a[0] * b[2],
    a[0] * b[1] - a[1] * b[0]
  ];
  const norm = (a) => {
    const l = Math.hypot(a[0], a[1], a[2]) || 1;
    return [a[0] / l, a[1] / l, a[2] / l];
  };

  const DATA = window.SPACE || { bodies: [] };
  const bodies = DATA.bodies.slice();
  const byId = (id) => bodies.find((b) => b.id === id);

  /* ------------------------------------------------------------ camera --- */
  const cam = {
    az: 0.72,
    el: 0.62,
    dist: 124,
    azT: 0.72,
    elT: 0.62,
    distT: 124,
    target: [0, 0, 0],
    targetT: [0, 0, 0],
    focal: 700,
    cx: 0,
    cy: 0,
    eye: [0, 0, 0],
    right: [1, 0, 0],
    up: [0, 1, 0],
    fwd: [0, 0, -1]
  };

  const view = {
    simDays: 0,
    speed: 1,
    playing: true,
    labels: true,
    orbits: true,
    focus: "sun",
    selected: "sun"
  };

  let canvas, ctx, stage, w = 0, h = 0, dpr = 1;
  let drag = null;
  const pointers = new Map();
  let pinchStart = 0;
  const hits = [];

  /* --------------------------------------------------------- positions --- */
  const PHASE = {};
  bodies.forEach((b, i) => {
    PHASE[b.id] = 0.35 + i * 0.92;
  });

  function posOf(body, t) {
    if (body.kind === "star") return [0, 0, 0];
    if (body.kind === "moon") {
      const e = byId("earth");
      const ep = e ? posOf(e, t) : [0, 0, 0];
      const a = (t / body.periodDays) * TAU + PHASE[body.id];
      const r = body.orbitR;
      return [ep[0] + Math.cos(a) * r, Math.sin(a) * r * 0.28, ep[2] + Math.sin(a) * r];
    }
    const a = (t / body.periodDays) * TAU + PHASE[body.id];
    return [Math.cos(a) * body.orbitR, 0, Math.sin(a) * body.orbitR];
  }

  /* ------------------------------------------------------------ stars --- */
  function mulberry(seed) {
    return () => {
      seed |= 0;
      seed = (seed + 0x6d2b79f5) | 0;
      let t = Math.imul(seed ^ (seed >>> 15), 1 | seed);
      t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
      return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
    };
  }

  const rnd = mulberry(2412);
  const stars = Array.from({ length: 780 }, () => {
    const u = rnd() * 2 - 1;
    const th = rnd() * TAU;
    const s = Math.sqrt(1 - u * u);
    return {
      p: [Math.cos(th) * s * 520, u * 520, Math.sin(th) * s * 520],
      m: 0.5 + rnd() * 1.1,
      a: 0.35 + rnd() * 0.6
    };
  });

  const belt = Array.from({ length: 620 }, () => ({
    r: 16.6 + rnd() * 2.4,
    a: rnd() * TAU,
    y: (rnd() - 0.5) * 0.9,
    m: 0.7 + rnd() * 1.5
  }));

  /* ----------------------------------------------------------- layout --- */
  function resize() {
    const rect = stage.getBoundingClientRect();
    w = Math.max(320, rect.width);
    h = Math.max(320, rect.height);
    dpr = Math.min(window.devicePixelRatio || 1, 2);
    canvas.width = Math.round(w * dpr);
    canvas.height = Math.round(h * dpr);
    canvas.style.width = w + "px";
    canvas.style.height = h + "px";
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    centre();
    cam.focal = h * 1.02;
  }

  /* The detail panel floats over the stage; on a wide screen keep the Sun in
     the middle of the free area, on a narrow one lift it above the sheet. */
  function centre() {
    const panel = $("#ssPanel");
    const pw = panel ? panel.offsetWidth : 0;
    const ph = panel ? panel.offsetHeight : 0;
    if (window.innerWidth > 760) {
      cam.cx = 12 + (w - pw - 24) / 2;
      cam.cy = h / 2;
    } else {
      cam.cx = w / 2;
      cam.cy = Math.max(h * 0.3, (h - ph - 10) / 2);
    }
  }

  function aim() {
    cam.el = clamp(cam.el, -1.45, 1.45);
    const ce = Math.cos(cam.el);
    cam.eye = [
      cam.target[0] + cam.dist * ce * Math.sin(cam.az),
      cam.target[1] + cam.dist * Math.sin(cam.el),
      cam.target[2] + cam.dist * ce * Math.cos(cam.az)
    ];
    cam.fwd = norm([
      cam.target[0] - cam.eye[0],
      cam.target[1] - cam.eye[1],
      cam.target[2] - cam.eye[2]
    ]);
    cam.right = norm(cross(cam.fwd, [0, 1, 0]));
    cam.up = cross(cam.right, cam.fwd);
  }

  function project(p) {
    const v = [p[0] - cam.eye[0], p[1] - cam.eye[1], p[2] - cam.eye[2]];
    const z = dot(v, cam.fwd);
    if (z < 0.06) return null;
    const s = cam.focal / z;
    return {
      x: cam.cx + dot(v, cam.right) * s,
      y: cam.cy - dot(v, cam.up) * s,
      z,
      s
    };
  }

  /* ------------------------------------------------------------ paint --- */
  function sphere(x, y, r, c1, c2, lightX, lightY, alpha) {
    if (r < 0.6) return;
    const g = ctx.createRadialGradient(
      x - lightX * r * 0.42,
      y - lightY * r * 0.42,
      r * 0.05,
      x,
      y,
      r * 1.06
    );
    g.addColorStop(0, c1);
    g.addColorStop(0.52, c1);
    g.addColorStop(0.86, c2);
    g.addColorStop(1, "rgba(3,6,20,0)");
    ctx.globalAlpha = alpha == null ? 1 : alpha;
    ctx.fillStyle = g;
    ctx.beginPath();
    ctx.arc(x, y, r, 0, TAU);
    ctx.fill();
    ctx.globalAlpha = 1;
  }

  function drawStars() {
    ctx.fillStyle = "#dbe7ff";
    for (let i = 0; i < stars.length; i++) {
      const st = stars[i];
      const p = project(st.p);
      if (!p || p.x < -20 || p.x > w + 20 || p.y < -20 || p.y > h + 20) continue;
      ctx.globalAlpha = st.a;
      ctx.fillRect(p.x, p.y, st.m, st.m);
    }
    ctx.globalAlpha = 1;
  }

  function drawBelt() {
    const spin = view.simDays * 0.00032;
    ctx.fillStyle = "#9aa6c4";
    for (let i = 0; i < belt.length; i++) {
      const a = belt[i].a + spin;
      const p = project([Math.cos(a) * belt[i].r, belt[i].y, Math.sin(a) * belt[i].r]);
      if (!p) continue;
      ctx.globalAlpha = 0.34;
      ctx.fillRect(p.x, p.y, belt[i].m, belt[i].m);
    }
    ctx.globalAlpha = 1;
  }

  /* ------------------------------------------------------------- rings --
     A ring is a solid disc, not a painted ellipse: every band is a ribbon of
     quads in the planet's equatorial plane, lifted by a small thickness so the
     rim shows when the ring is seen edge-on. Each quad is tested against the
     planet's shadow (the cylinder the planet casts away from the Sun) and the
     shadowed part is filled dark, which is the giveaway that a ring is real. */
  const RING_SEG = 96;

  function ringPoint(pos, tilt, ang, rad, dy) {
    const st = Math.sin(tilt), ct = Math.cos(tilt);
    const lz = Math.sin(ang) * rad;
    return project([pos[0] + Math.cos(ang) * rad, pos[1] + lz * st + dy, pos[2] + lz * ct]);
  }

  function ringQuad(path, q) {
    path.moveTo(q[0].x, q[0].y);
    path.lineTo(q[1].x, q[1].y);
    path.lineTo(q[2].x, q[2].y);
    path.lineTo(q[3].x, q[3].y);
    path.closePath();
  }

  function drawRing(body, pos, centreZ, phase) {
    const ring = body.ring;
    const tilt = ring.tilt || 0;
    const thick = (ring.thickness || 0.012) * body.radius;
    const light = norm([-pos[0], -pos[1], -pos[2]]);
    const st = Math.sin(tilt), ct = Math.cos(tilt);
    const lambert = Math.abs(-light[1] * ct + light[2] * st);
    const bright = 0.78 + 0.22 * lambert;

    for (let b = 0; b < ring.bands.length; b++) {
      const band = ring.bands[b];
      const r0 = band[0] * body.radius;
      const r1 = band[1] * body.radius;
      const colour = band[3] || ring.color;
      const lit = new Path2D();
      const core = new Path2D();
      const fringe = new Path2D();
      const rim = new Path2D();

      for (let i = 0; i < RING_SEG; i++) {
        const a0 = (i / RING_SEG) * TAU;
        const a1 = ((i + 1) / RING_SEG) * TAU;
        const top = [
          ringPoint(pos, tilt, a0, r0, thick / 2),
          ringPoint(pos, tilt, a1, r0, thick / 2),
          ringPoint(pos, tilt, a1, r1, thick / 2),
          ringPoint(pos, tilt, a0, r1, thick / 2)
        ];
        if (top.indexOf(null) !== -1) continue;
        // project() returns the distance from the eye, so smaller is nearer
        const depth = (top[0].z + top[1].z + top[2].z + top[3].z) / 4;
        const near = depth < centreZ;
        if (near !== (phase === "near")) continue;
        ringQuad(lit, top);

        // the planet's shadow: behind the planet, near the Sun-planet axis,
        // with a soft edge so the ring never looks sliced
        const am = (a0 + a1) / 2, rm = (r0 + r1) / 2;
        const rx = Math.cos(am) * rm;
        const ry = Math.sin(am) * rm * st;
        const rz = Math.sin(am) * rm * ct;
        const along = rx * light[0] + ry * light[1] + rz * light[2];
        if (along < 0) {
          const ox = rx - along * light[0];
          const oy = ry - along * light[1];
          const oz = rz - along * light[2];
          const t = Math.hypot(ox, oy, oz) / body.radius;
          if (t < 0.86) ringQuad(core, top);
          else if (t < 1.14) ringQuad(fringe, top);
        }

        if (near) {
          const bot0 = ringPoint(pos, tilt, a0, r1, -thick / 2);
          const bot1 = ringPoint(pos, tilt, a1, r1, -thick / 2);
          if (bot0 && bot1) ringQuad(rim, [top[3], top[2], bot1, bot0]);
        }
      }

      ctx.fillStyle = colour;
      ctx.globalAlpha = band[2] * bright;
      ctx.fill(lit);
      if (phase === "near") {
        ctx.globalAlpha = band[2] * bright * 0.22;
        ctx.fill(rim);
      }
      // the planet's shadow: one clean dark arc, plus a soft outer fringe.
      // Faint dust rings skip it, otherwise the shadow reads as a smudge.
      if (band[2] >= 0.3) {
        ctx.fillStyle = "#1c1c26";
        ctx.globalAlpha = 0.5 + 0.35 * band[2];
        ctx.fill(core);
        ctx.globalAlpha = 0.24 + 0.2 * band[2];
        ctx.fill(fringe);
      }
    }
    ctx.globalAlpha = 1;
  }

  /* ------------------------------------------------------------ labels -- */
  function roundRect(x, y, ww, hh, r) {
    ctx.beginPath();
    ctx.moveTo(x + r, y);
    ctx.lineTo(x + ww - r, y);
    ctx.quadraticCurveTo(x + ww, y, x + ww, y + r);
    ctx.lineTo(x + ww, y + hh - r);
    ctx.quadraticCurveTo(x + ww, y + hh, x + ww - r, y + hh);
    ctx.lineTo(x + r, y + hh);
    ctx.quadraticCurveTo(x, y + hh, x, y + hh - r);
    ctx.lineTo(x, y + r);
    ctx.quadraticCurveTo(x, y, x + r, y);
    ctx.closePath();
  }

  function label(text, x, y, active) {
    const size = active ? 12 : 11;
    ctx.font = "600 " + size + 'px "Assamese", system-ui, -apple-system, "Segoe UI", Roboto, sans-serif';
    ctx.textAlign = "center";
    ctx.textBaseline = "middle";
    const wid = ctx.measureText(text).width + 12;
    const hgt = size + 9;
    ctx.fillStyle = active ? "rgba(56,189,248,.92)" : "rgba(9,14,30,.7)";
    roundRect(x - wid / 2, y - hgt / 2, wid, hgt, hgt / 2);
    ctx.fill();
    ctx.fillStyle = active ? "#04203a" : "#dbe7ff";
    ctx.fillText(text, x, y + 0.5);
  }

  function drawOrbits() {
    for (let i = 0; i < bodies.length; i++) {
      const b = bodies[i];
      if (b.kind !== "planet" || !b.orbitR) continue;
      const on = b.id === view.selected;
      let open = false;
      ctx.beginPath();
      for (let k = 0; k <= 84; k++) {
        const a = (k / 84) * TAU;
        const p = project([Math.cos(a) * b.orbitR, 0, Math.sin(a) * b.orbitR]);
        if (!p) { open = false; continue; }
        if (!open) { ctx.moveTo(p.x, p.y); open = true; }
        else ctx.lineTo(p.x, p.y);
      }
      ctx.strokeStyle = on ? "rgba(56,189,248,.6)" : "rgba(122,150,210,.17)";
      ctx.lineWidth = on ? 1.5 : 1;
      ctx.stroke();
    }
  }

  /* ------------------------------------------------------------- panel -- */
  const ROW_LABEL = {
    en: {
      type: "Type",
      distance: "Distance from the Sun",
      diameter: "Diameter",
      year: "One revolution",
      day: "One rotation",
      moons: "Moons",
      temp: "Temperature"
    },
    as: {
      type: "প্ৰকাৰ",
      distance: "সূৰ্য্যৰ পৰা দূৰত্ব",
      diameter: "ব্যাস",
      year: "এটা পৰিভ্ৰমণ",
      day: "এটা ঘূৰ্ণন",
      moons: "উপগ্ৰহ",
      temp: "উষ্ণতা"
    }
  };
  const EXAM_LABEL = { en: "Exam point", as: "পৰীক্ষাৰ টিপছ" };
  const ROWS = ["type", "distance", "diameter", "year", "day", "moons", "temp"];

  function renderPanel(id) {
    const box = $("#ssPanel");
    const b = byId(id) || byId("sun");
    if (!box || !b) return;
    const f = b.facts[LANG];
    box.innerHTML =
      '<div class="ss-panel-head"><span class="ss-dot" style="--c:' + b.color + '"></span>' +
      "<div><h2>" + b.name[LANG] + "</h2><p>" + b.tag[LANG] + "</p></div></div>" +
      '<table class="ss-panel-facts"><tbody>' +
      ROWS.map(function (k) {
        return "<tr><th>" + ROW_LABEL[LANG][k] + "</th><td>" + f[k] + "</td></tr>";
      }).join("") +
      "</tbody></table>" +
      '<p class="ss-exam"><b>' + EXAM_LABEL[LANG] + "</b>" + b.examPoint[LANG] + "</p>";
  }

  function renderChips() {
    const box = $("#ssChips");
    if (!box) return;
    box.innerHTML = bodies
      .map(function (b) {
        return (
          '<button type="button" class="ss-chip" data-id="' + b.id + '">' +
          '<span class="ss-dot xs" style="--c:' + b.color + '"></span>' + b.name[LANG] + "</button>"
        );
      })
      .join("");
    $$(".ss-chip", box).forEach(function (btn) {
      btn.addEventListener("click", function () {
        focusOn(btn.dataset.id);
      });
    });
  }

  function renderTable() {
    $$("#ssFactsBody tr").forEach(function (tr) {
      tr.addEventListener("click", function () {
        focusOn(tr.dataset.id);
        const app = $("#ssApp");
        if (app) app.scrollIntoView({ behavior: "smooth", block: "start" });
      });
    });
  }

  /* -------------------------------------------------------------- zoom -- */
  function zoomMin() {
    return 5.5;
  }
  function zoomMax() {
    return 230;
  }

  function setDist(d) {
    cam.distT = clamp(d, zoomMin(), zoomMax());
    syncZoomUi();
  }

  function syncZoomUi() {
    const slider = $("#ssZoom");
    if (!slider) return;
    // do not fight the thumb the user is holding
    if (slider === document.activeElement || slider.matches(":active")) return;
    const lo = Math.log(zoomMin());
    const hi = Math.log(zoomMax());
    const pct = 1 - (Math.log(cam.distT) - lo) / (hi - lo);
    slider.value = String(Math.round(clamp(pct, 0, 1) * 100));
  }

  function extentOf(b) {
    if (!b.ring) return b.radius;
    const bands = b.ring.bands;
    return bands[bands.length - 1][1] * b.radius;
  }

  function focusOn(id) {
    const b = byId(id);
    if (!b) return;
    view.focus = id;
    view.selected = id;
    const sel = $("#ssFocus");
    if (sel) sel.value = id;
    setDist(extentOf(b) * 5 + 2.5);
    renderPanel(id);
  }

  /* ----------------------------------------------------------- drawing -- */
  let last = 0;

  function frame(now) {
    const dt = last ? Math.min(0.06, (now - last) / 1000) : 0;
    last = now;
    if (view.playing) view.simDays += dt * 36.525 * view.speed;

    cam.az = lerp(cam.az, cam.azT, 0.16);
    cam.el = lerp(cam.el, cam.elT, 0.16);
    cam.dist = lerp(cam.dist, cam.distT, 0.18);
    for (let i = 0; i < 3; i++) cam.target[i] = lerp(cam.target[i], cam.targetT[i], 0.12);

    const focused = byId(view.focus);
    if (focused && focused.kind !== "star") {
      const fp = posOf(focused, view.simDays);
      cam.targetT = [fp[0], fp[1], fp[2]];
    } else {
      cam.targetT = [0, 0, 0];
    }

    aim();
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    ctx.clearRect(0, 0, w, h);

    const sky = ctx.createRadialGradient(cam.cx, cam.cy, 0, cam.cx, cam.cy, Math.max(w, h) * 0.85);
    sky.addColorStop(0, "#0a1226");
    sky.addColorStop(1, "#04060f");
    ctx.fillStyle = sky;
    ctx.fillRect(0, 0, w, h);

    drawStars();
    drawBelt();
    if (view.orbits) drawOrbits();

    const sunPx = project([0, 0, 0]);
    const list = bodies
      .map(function (b) {
        return { b: b, pos: posOf(b, view.simDays) };
      })
      .map(function (o) {
        return { b: o.b, pos: o.pos, p: project(o.pos) };
      })
      .filter(function (o) {
        return o.p;
      })
      .sort(function (a, b) {
        return b.p.z - a.p.z;
      });

    hits.length = 0;

    for (let i = 0; i < list.length; i++) {
      const o = list[i];
      const b = o.b;
      const p = o.p;
      const r = Math.max(2.2, b.radius * p.s);

      if (b.kind === "star") {
        sphere(p.x, p.y, r * 2.1, "#ffd98a", "#f59e0b", 0, 0, 0.28);
        sphere(p.x, p.y, r, "#fff3c4", "#f59e0b", 0, 0, 1);
        sphere(p.x, p.y, r * 0.72, "#fffbe8", "#fbbf24", 0, 0, 0.9);
      } else {
        let lx = 0, ly = 0;
        if (sunPx) {
          const dx = sunPx.x - p.x, dy = sunPx.y - p.y;
          const l = Math.hypot(dx, dy) || 1;
          lx = dx / l;
          ly = dy / l;
        }
        if (b.ring) drawRing(b, o.pos, p.z, "far");
        sphere(p.x, p.y, r, b.color, b.color2, lx, ly, 1);
        if (b.ring) drawRing(b, o.pos, p.z, "near");
      }

      if (b.id === view.selected) {
        ctx.strokeStyle = "rgba(56,189,248,.9)";
        ctx.lineWidth = 1.6;
        ctx.beginPath();
        ctx.arc(p.x, p.y, r + 6, 0, TAU);
        ctx.stroke();
      }

      const name = b.name[LANG];
      const active = b.id === view.selected;
      if (view.labels && b.kind === "star") label(name, p.x, p.y + r + 18, active);
      else if (view.labels && b.kind === "moon" && p.s > 70) label(name, p.x, p.y - r - 13, active);
      else if (view.labels && r > 1.6) label(name, p.x, p.y - r - 14, active);

      hits.push({ id: b.id, x: p.x, y: p.y, r: Math.max(r, 10) });
    }

    requestAnimationFrame(frame);
  }

  function pickAt(x, y) {
    let best = null;
    let bestD = 34;
    for (let i = 0; i < hits.length; i++) {
      const d = Math.hypot(hits[i].x - x, hits[i].y - y) - hits[i].r;
      if (d < bestD) {
        bestD = d;
        best = hits[i].id;
      }
    }
    return best;
  }

  /* -------------------------------------------------------- interaction -- */
  function pinchDist() {
    const pts = Array.from(pointers.values());
    return Math.hypot(pts[0].x - pts[1].x, pts[0].y - pts[1].y) || 1;
  }

  function bindCanvas() {
    let moved = 0;

    canvas.addEventListener("pointerdown", function (e) {
      if (canvas.setPointerCapture) canvas.setPointerCapture(e.pointerId);
      pointers.set(e.pointerId, { x: e.clientX, y: e.clientY });
      moved = 0;
      if (pointers.size === 1) {
        drag = { x: e.clientX, y: e.clientY, az: cam.azT, el: cam.elT };
      } else if (pointers.size === 2) {
        drag = null;
        pinchStart = pinchDist();
      }
    });

    canvas.addEventListener("pointermove", function (e) {
      if (!pointers.has(e.pointerId)) return;
      pointers.set(e.pointerId, { x: e.clientX, y: e.clientY });
      if (pointers.size === 2) {
        const d = pinchDist();
        if (pinchStart) setDist(cam.distT * (pinchStart / d));
        pinchStart = d;
        return;
      }
      if (!drag) return;
      const dx = e.clientX - drag.x;
      const dy = e.clientY - drag.y;
      moved = Math.max(moved, Math.hypot(dx, dy));
      cam.azT = drag.az - dx * 0.008;
      cam.elT = clamp(drag.el + dy * 0.006, -1.45, 1.45);
    });

    function release(e) {
      pointers.delete(e.pointerId);
      if (pointers.size < 2) pinchStart = 0;
      if (pointers.size === 0) drag = null;
    }
    canvas.addEventListener("pointerup", release);
    canvas.addEventListener("pointercancel", release);

    canvas.addEventListener("click", function (e) {
      if (moved > 8) return;
      const rect = canvas.getBoundingClientRect();
      const id = pickAt(e.clientX - rect.left, e.clientY - rect.top);
      if (id) focusOn(id);
    });

    canvas.addEventListener(
      "wheel",
      function (e) {
        e.preventDefault();
        setDist(cam.distT * (e.deltaY > 0 ? 1.12 : 0.89));
      },
      { passive: false }
    );

    canvas.addEventListener("keydown", function (e) {
      if (e.key === "ArrowLeft") cam.azT -= 0.12;
      else if (e.key === "ArrowRight") cam.azT += 0.12;
      else if (e.key === "ArrowUp") cam.elT = clamp(cam.elT + 0.08, -1.45, 1.45);
      else if (e.key === "ArrowDown") cam.elT = clamp(cam.elT - 0.08, -1.45, 1.45);
      else if (e.key === "+" || e.key === "=") setDist(cam.distT * 0.85);
      else if (e.key === "-") setDist(cam.distT * 1.18);
      else return;
      e.preventDefault();
    });
  }

  function bindControls() {
    const zin = $("#ssZoomIn"), zout = $("#ssZoomOut");
    if (zin) zin.addEventListener("click", function () { setDist(cam.distT * 0.72); });
    if (zout) zout.addEventListener("click", function () { setDist(cam.distT * 1.38); });

    const slider = $("#ssZoom");
    if (slider) {
      slider.addEventListener("input", function () {
        const lo = Math.log(zoomMin());
        const hi = Math.log(zoomMax());
        const pct = Number(slider.value) / 100;
        cam.distT = clamp(Math.exp(lo + (1 - pct) * (hi - lo)), zoomMin(), zoomMax());
      });
    }

    const reset = $("#ssReset");
    if (reset) {
      reset.addEventListener("click", function () {
        view.focus = "sun";
        view.selected = "sun";
        cam.targetT = [0, 0, 0];
        cam.azT = 0.72;
        cam.elT = 0.62;
        setDist(124);
        const sel = $("#ssFocus");
        if (sel) sel.value = "sun";
        renderPanel("sun");
      });
    }

    const play = $("#ssPlay");
    if (play) {
      play.addEventListener("click", function () {
        view.playing = !view.playing;
        play.setAttribute("aria-pressed", view.playing ? "true" : "false");
        play.classList.toggle("is-on", view.playing);
        const icon = $("#ssPlayIcon");
        if (icon) icon.textContent = view.playing ? "\u275A\u275A" : "\u25B6";
      });
    }

    const speed = $("#ssSpeed");
    const speedOut = $("#ssSpeedVal");
    if (speed) {
      speed.addEventListener("input", function () {
        view.speed = Number(speed.value);
        if (speedOut) speedOut.textContent = view.speed + "\u00D7";
      });
    }

    const labels = $("#ssLabels");
    if (labels) labels.addEventListener("change", function () { view.labels = labels.checked; });
    const orbits = $("#ssOrbits");
    if (orbits) orbits.addEventListener("change", function () { view.orbits = orbits.checked; });

    const jump = $("#ssFocus");
    if (jump) {
      jump.innerHTML = bodies
        .map(function (b) {
          return '<option value="' + b.id + '">' + b.name[LANG] + "</option>";
        })
        .join("");
      jump.value = "sun";
      jump.addEventListener("change", function () { focusOn(jump.value); });
    }

    syncZoomUi();
  }

  /* -------------------------------------------------------- full screen -- */
  const FS_CLASS = "is-fullscreen";

  function fsTarget() {
    return $("#ssApp");
  }

  function isFs() {
    const el = fsTarget();
    return document.fullscreenElement === el || (el && el.classList.contains(FS_CLASS));
  }

  function syncFsButton() {
    const btn = $("#ssFs");
    if (!btn) return;
    const on = isFs();
    btn.setAttribute("aria-pressed", on ? "true" : "false");
    btn.classList.toggle("is-on", on);
    const text = LANG === "as" ? (on ? "পূৰ্ণ পৰ্দাৰ পৰা ওলাওক" : "পূৰ্ণ পৰ্দা") : on ? "Exit full screen" : "Full screen";
    btn.setAttribute("aria-label", text);
    btn.setAttribute("title", text);
  }

  function fallbackFs(on) {
    const el = fsTarget();
    if (!el) return;
    el.classList.toggle(FS_CLASS, on);
    document.body.classList.toggle("ss-fs-locked", on);
    syncFsButton();
    resize();
  }

  function enterFs() {
    const el = fsTarget();
    if (!el) return;
    if (el.requestFullscreen) el.requestFullscreen().catch(function () { fallbackFs(true); });
    else if (el.webkitRequestFullscreen) el.webkitRequestFullscreen();
    else fallbackFs(true);
  }

  function exitFs() {
    if (document.fullscreenElement && document.exitFullscreen) {
      document.exitFullscreen().catch(function () { fallbackFs(false); });
    } else if (document.webkitFullscreenElement && document.webkitExitFullscreen) {
      document.webkitExitFullscreen();
    } else {
      fallbackFs(false);
    }
  }

  function bindFullscreen() {
    const btn = $("#ssFs");
    if (btn) btn.addEventListener("click", function () { if (isFs()) exitFs(); else enterFs(); });

    function done() {
      const el = fsTarget();
      if (el && document.fullscreenElement !== el) el.classList.remove(FS_CLASS);
      if (!document.fullscreenElement) document.body.classList.remove("ss-fs-locked");
      syncFsButton();
      resize();
    }
    document.addEventListener("fullscreenchange", done);
    document.addEventListener("webkitfullscreenchange", done);

    document.addEventListener("keydown", function (e) {
      if (e.key !== "Escape" || !isFs()) return;
      if (document.fullscreenElement) exitFs();
      else fallbackFs(false);
    });

    syncFsButton();
  }

  /* -------------------------------------------------------------- boot -- */
  function init() {
    canvas = $("#ssCanvas");
    stage = $("#ssStage");
    if (!canvas || !stage) return;
    ctx = canvas.getContext("2d");
    resize();
    if ("ResizeObserver" in window) new ResizeObserver(resize).observe(stage);
    else window.addEventListener("resize", resize);

    bindCanvas();
    bindControls();
    renderPanel("sun");
    renderTable();
    renderChips();
    bindFullscreen();

    // /solar-system/#saturn opens straight on that body
    const deep = (location.hash || "").replace("#", "");
    if (deep && byId(deep)) focusOn(deep);

    const reduced = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    if (reduced) {
      view.playing = false;
      const play = $("#ssPlay");
      if (play) {
        play.classList.remove("is-on");
        play.setAttribute("aria-pressed", "false");
        const icon = $("#ssPlayIcon");
        if (icon) icon.textContent = "▶";
      }
    }

    last = performance.now();
    requestAnimationFrame(frame);
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
  else init();
})();
