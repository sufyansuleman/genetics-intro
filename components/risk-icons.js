// Icon array of natural frequencies for couples' risks. Usage in an OJS cell:
//   import {riskIcons} from "../components/risk-icons.js"
//   riskIcons()
import { strings } from "./strings.js";

const T = strings.riskIcons;
const NS = "http://www.w3.org/2000/svg";
let uid = 0;

const CSS = `
.ri { font-family: inherit; max-width: 36rem; margin: 1rem 0; }
.ri fieldset { border: 1px solid #adb5bd; border-radius: 4px; margin: 0 0 .75rem; padding: .5rem .75rem; min-width: 0; }
.ri legend { font-weight: 600; font-size: 1rem; padding: 0 .25rem; width: auto; float: none; margin: 0; }
.ri .ri-choices { display: flex; flex-wrap: wrap; gap: .5rem; align-items: center; }
.ri .ri-choices label { display: inline-flex; align-items: center; gap: .35rem; padding: .35rem .7rem;
  border: 2px solid #6c757d; border-radius: 4px; cursor: pointer; min-height: 2.5rem; }
.ri .ri-choices input { margin: 0; }
.ri .ri-choices label:has(input:checked) { border-color: #0072B2; background: #e6f1f8; font-weight: 700; }
.ri .ri-choices label:has(input:focus-visible) { outline: 3px solid #0072B2; outline-offset: 2px; }
.ri .ri-range { font-weight: 400; font-size: .85rem; }
.ri svg.ri-grid { width: 100%; max-width: 24rem; height: auto; display: block; }
.ri .ri-key { list-style: none; margin: .5rem 0; padding: 0; font-size: .95rem; }
.ri .ri-key li { display: flex; align-items: center; gap: .5rem; margin: .2rem 0; }
.ri .ri-key svg { width: 1.4rem; height: 1.4rem; flex: none; }
.ri .ri-live { font-size: .95rem; font-weight: 600; }
.ri .ri-note { font-size: .85rem; }
@media (max-width: 400px) { .ri fieldset { padding: .4rem .5rem; } }
`;

function el(tag, attrs = {}, ...kids) {
  const e = document.createElement(tag);
  for (const [k, v] of Object.entries(attrs)) {
    if (k === "class") e.className = v;
    else if (k === "text") e.textContent = v;
    else e.setAttribute(k, v);
  }
  kids.forEach((k) => e.append(k));
  return e;
}

function sv(tag, attrs = {}, text) {
  const e = document.createElementNS(NS, tag);
  for (const [k, v] of Object.entries(attrs)) e.setAttribute(k, v);
  if (text !== undefined) e.textContent = text;
  return e;
}

const fmt = (s, o) => s.replace(/\{(\w+)\}/g, (_, k) => o[k]);
const num = (n) => n.toLocaleString("en-US");

// Fill and outline per kind: shaded = solid vermilion with black outline; extra = striped blue; none = white, gray outline.
function paint(kind, id) {
  if (kind === "base") return { fill: "#D55E00", stroke: "#000", "stroke-width": 1.5 };
  if (kind === "extra") return { fill: `url(#${id}-hatch)`, stroke: "#000", "stroke-width": 1.5 };
  return { fill: "#fff", stroke: "#6c757d", "stroke-width": 1 };
}

function defs(id) {
  const d = sv("defs");
  const p = sv("pattern", { id: `${id}-hatch`, width: 6, height: 6, patternUnits: "userSpaceOnUse", patternTransform: "rotate(45)" });
  p.append(sv("rect", { width: 6, height: 6, fill: "#0072B2" }), sv("line", { x1: 0, y1: 0, x2: 0, y2: 6, stroke: "#fff", "stroke-width": 2.5 }));
  d.append(p);
  return d;
}

function person(kind, id, cx, cy) {
  const g = sv("g", { "data-kind": kind, ...paint(kind, id) });
  g.append(sv("circle", { cx, cy: cy + 6, r: 5 }), sv("rect", { x: cx - 7, y: cy + 12, width: 14, height: 13, rx: 5 }));
  return g;
}

function grid(sc, id) {
  const kindOf = (i) => (i < sc.base ? "base" : i < sc.base + sc.extra ? "extra" : "none");
  let svg;
  if (sc.total === 100) {
    svg = sv("svg", { viewBox: "0 0 280 282", class: "ri-grid", role: "img", "aria-labelledby": `${id}-t ${id}-d` });
    svg.append(sv("title", { id: `${id}-t` }, T.title), sv("desc", { id: `${id}-d` }, fmt(T.chartDesc, { total: 100, n: sc.base + sc.extra })), defs(id));
    for (let i = 0; i < 100; i++) svg.append(person(kindOf(i), id, 14 + (i % 10) * 28, 2 + Math.floor(i / 10) * 28));
  } else {
    svg = sv("svg", { viewBox: "0 0 400 250", class: "ri-grid", role: "img", "aria-labelledby": `${id}-t ${id}-d` });
    svg.append(sv("title", { id: `${id}-t` }, T.title), sv("desc", { id: `${id}-d` }, fmt(T.chartDesc, { total: num(sc.total), n: sc.base + sc.extra })), defs(id));
    for (let i = 0; i < sc.total; i++) {
      const kind = kindOf(i);
      svg.append(sv("rect", { x: 1 + (i % 40) * 10, y: 1 + Math.floor(i / 40) * 10, width: 8, height: 8, "data-kind": kind, ...paint(kind, id) }));
    }
  }
  return svg;
}

function swatch(kind, id) {
  const svg = sv("svg", { viewBox: "0 0 20 20", "aria-hidden": "true" });
  svg.append(defs(id), sv("rect", { x: 2, y: 2, width: 16, height: 16, ...paint(kind, id) }));
  return svg;
}

export function riskIcons(opts = {}) {
  const id = `ri${++uid}`;
  const state = { sc: opts.scenario ?? T.scenarios[0].id };
  const root = el("div", { class: "ri", role: "group", "aria-label": T.title });
  root.append(el("style", { text: CSS }), el("p", { text: T.intro }));

  const fs = el("fieldset");
  fs.append(el("legend", { text: T.legend }));
  const wrap = el("div", { class: "ri-choices" });
  T.scenarios.forEach((s) => {
    const input = el("input", { type: "radio", name: `${id}-sc`, value: s.id, id: `${id}-sc-${s.id}` });
    if (s.id === state.sc) input.checked = true;
    input.addEventListener("change", () => { state.sc = s.id; render(); });
    wrap.append(el("label", { for: `${id}-sc-${s.id}` }, input,
      el("span", {}, s.label, document.createElement("br"), el("span", { class: "ri-range", text: s.range }))));
  });
  fs.append(wrap);

  const gridBox = el("div");
  const key = el("ul", { class: "ri-key" });
  // One persistent live region, updated in place.
  const live = el("p", { class: "ri-live", role: "status", "aria-live": "polite" });
  root.append(fs, gridBox, key, live, el("p", { class: "ri-note", text: T.note }));

  function render() {
    const sc = T.scenarios.find((s) => s.id === state.sc);
    const n = sc.base + sc.extra;
    const count = sc.extra
      ? fmt(T.countTwo, { n, total: num(sc.total), a: sc.base, b: sc.extra })
      : fmt(T.countOne, { n, total: num(sc.total) });
    live.textContent = `${sc.sentence} ${count}`;
    gridBox.replaceChildren(grid(sc, id));
    const items = [["base", sc.keyBase]];
    if (sc.extra) items.push(["extra", sc.keyExtra]);
    items.push(["none", T.keyNone]);
    key.replaceChildren(...items.map(([k, t]) => el("li", {}, swatch(k, `${id}-${k}`), t)));
  }

  render();
  return root;
}
