// Genetic drift simulator. Usage in an OJS cell:
//   import {driftSim} from "../components/drift-sim.js"
//   driftSim()
import { strings } from "./strings.js";

const T = strings.driftSim;
const SIZES = [10, 50, 500];
const STARTS = [0.1, 0.5, 0.9];
const NS = "http://www.w3.org/2000/svg";
let uid = 0;

export const GENERATIONS = 100;
export const LINES = 5;
// Okabe-Ito colors paired with dash patterns so lines also differ in grayscale.
export const STYLES = [
  { color: "#0072B2", dash: "" },
  { color: "#D55E00", dash: "8 4" },
  { color: "#009E73", dash: "2 3" },
  { color: "#CC79A7", dash: "10 3 2 3" },
  { color: "#000000", dash: "16 5" },
];

// Small seeded PRNG (mulberry32) so a run is reproducible from its seed.
export function prng(seed) {
  let a = seed >>> 0;
  return () => {
    a = (a + 0x6D2B79F5) >>> 0;
    let t = a;
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

// Wright-Fisher: each generation, 2N copies are drawn independently from the previous frequency.
export function simulate(n, start, seed, lines = LINES, gens = GENERATIONS) {
  const rnd = prng(seed);
  const copies = 2 * n;
  const out = [];
  for (let l = 0; l < lines; l++) {
    const f = [start];
    for (let g = 1; g <= gens; g++) {
      const p = f[g - 1];
      if (p === 0 || p === 1) { f.push(p); continue; }
      let k = 0;
      for (let i = 0; i < copies; i++) if (rnd() < p) k++;
      f.push(k / copies);
    }
    out.push(f);
  }
  return out;
}

export function tally(runs) {
  const ends = runs.map((f) => f[f.length - 1]);
  const lost = ends.filter((v) => v === 0).length;
  const fixed = ends.filter((v) => v === 1).length;
  return { lost, fixed, mixed: ends.length - lost - fixed };
}

const CSS = `
.ds { font-family: inherit; max-width: 36rem; margin: 1rem 0; }
.ds fieldset { border: 1px solid #adb5bd; border-radius: 4px; margin: 0 0 .75rem; padding: .5rem .75rem; min-width: 0; }
.ds legend { font-weight: 600; font-size: 1rem; padding: 0 .25rem; width: auto; float: none; margin: 0; }
.ds .ds-choices { display: flex; flex-wrap: wrap; gap: .5rem; align-items: center; }
.ds select { min-height: 2.5rem; padding: .25rem .5rem; font: inherit; border: 2px solid #000; border-radius: 4px; background: #fff; max-width: 100%; }
.ds button { font: inherit; font-weight: 700; min-height: 2.5rem; padding: .35rem 1rem; border: 2px solid #000;
  border-radius: 4px; background: #0072B2; color: #fff; cursor: pointer; margin: .25rem 0 .75rem; }
.ds button:focus-visible, .ds select:focus-visible { outline: 3px solid #E69F00; outline-offset: 2px; }
.ds svg { width: 100%; height: auto; display: block; }
.ds svg text { font-family: inherit; fill: #000; }
.ds .ds-live { font-size: .95rem; font-weight: 600; }
.ds .ds-note { font-size: .85rem; }
@media (max-width: 400px) { .ds fieldset { padding: .4rem .5rem; } }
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

function chart(runs, id) {
  const W = 360, H = 290, L = 46, R = 62, top = 14, base = 234;
  const x = (g) => L + (g / GENERATIONS) * (W - L - R);
  const y = (v) => base - v * (base - top);
  const svg = sv("svg", { viewBox: `0 0 ${W} ${H}`, role: "img", "aria-labelledby": `${id}-t ${id}-d` });
  svg.append(sv("title", { id: `${id}-t` }, T.chartTitle), sv("desc", { id: `${id}-d` }, T.chartDesc));
  [0, 0.5, 1].forEach((v) => {
    svg.append(sv("line", { x1: L, y1: y(v), x2: W - R, y2: y(v), stroke: "#ced4da", "stroke-width": 1 }));
    svg.append(sv("text", { x: L - 6, y: y(v) + 5, "text-anchor": "end", "font-size": 16 }, String(v)));
  });
  svg.append(sv("line", { x1: L, y1: base, x2: W - R, y2: base, stroke: "#000", "stroke-width": 2 }));
  [0, 50, 100].forEach((g) => {
    svg.append(sv("line", { x1: x(g), y1: base, x2: x(g), y2: base + 5, stroke: "#000", "stroke-width": 2 }));
    svg.append(sv("text", { x: x(g), y: base + 24, "text-anchor": "middle", "font-size": 16 }, String(g)));
  });
  runs.forEach((f, i) => {
    const st = STYLES[i % STYLES.length];
    const pts = f.map((v, g) => `${x(g).toFixed(1)},${y(v).toFixed(1)}`).join(" ");
    const a = { points: pts, fill: "none", stroke: st.color, "stroke-width": 2.5, "stroke-linejoin": "round" };
    if (st.dash) a["stroke-dasharray"] = st.dash;
    svg.append(sv("polyline", a));
  });
  // Endpoint labels, nudged apart so they never overlap.
  const labs = runs.map((f, i) => {
    const v = f[f.length - 1];
    return { i, y: y(v), text: `${i + 1} ${v === 0 ? T.lost : v === 1 ? T.fixed : v.toFixed(2)}` };
  }).sort((a, b) => a.y - b.y);
  const gap = 18;
  labs.forEach((l, k) => { if (k && l.y < labs[k - 1].y + gap) l.y = labs[k - 1].y + gap; });
  for (let k = labs.length - 1; k >= 0; k--) {
    const lim = k === labs.length - 1 ? base : labs[k + 1].y - gap;
    if (labs[k].y > lim) labs[k].y = lim;
  }
  labs.forEach((l) => svg.append(sv("text", { x: W - R + 6, y: l.y + 5, "font-size": 16, "font-weight": 700 }, l.text)));
  svg.append(sv("text", { x: (L + W - R) / 2, y: H - 8, "text-anchor": "middle", "font-size": 16 }, T.xAxis));
  svg.append(sv("text", { x: 14, y: (top + base) / 2, "text-anchor": "middle", "font-size": 16, transform: `rotate(-90 14 ${(top + base) / 2})` }, T.yAxis));
  return svg;
}

export function driftSim(opts = {}) {
  const id = `ds${++uid}`;
  const state = { n: opts.size ?? 10, start: opts.start ?? 0.5, seed: opts.seed ?? 7 };
  const root = el("div", { class: "ds", role: "group", "aria-label": T.title });
  root.append(el("style", { text: CSS }));
  root.append(el("p", { text: T.intro }));

  const sizeSel = el("select", { id: `${id}-n` });
  SIZES.forEach((n) => {
    const o = el("option", { value: String(n), text: fmt(T.sizeOption, { n, copies: 2 * n }) });
    if (n === state.n) o.selected = true;
    sizeSel.append(o);
  });
  sizeSel.addEventListener("change", () => { state.n = Number(sizeSel.value); render(); });
  const sizeFs = el("fieldset");
  sizeFs.append(el("legend", { text: T.sizeLegend }),
    el("div", { class: "ds-choices" }, el("label", { for: `${id}-n`, text: T.sizeLabel }), sizeSel));

  const startSel = el("select", { id: `${id}-s` });
  STARTS.forEach((v) => {
    const o = el("option", { value: String(v), text: String(v) });
    if (v === state.start) o.selected = true;
    startSel.append(o);
  });
  startSel.addEventListener("change", () => { state.start = Number(startSel.value); render(); });
  const startFs = el("fieldset");
  startFs.append(el("legend", { text: T.startLegend }),
    el("div", { class: "ds-choices" }, el("label", { for: `${id}-s`, text: T.startLabel }), startSel));

  const again = el("button", { type: "button", text: T.runAgain });
  again.addEventListener("click", () => { state.seed = (state.seed * 1664525 + 1013904223 + Math.floor(Math.random() * 1e9)) >>> 0; render(); });

  const out = el("div");
  // One persistent live region, updated in place, so screen readers announce each change.
  const live = el("p", { class: "ds-live", role: "status", "aria-live": "polite" });
  const chartBox = el("div");
  out.append(chartBox, el("p", { class: "ds-note", text: T.key }), live, el("p", { class: "ds-note", text: T.note }));
  root.append(sizeFs, startFs, again, out);

  function render() {
    const runs = simulate(state.n, state.start, state.seed);
    const t = tally(runs);
    live.textContent = fmt(T.readout, { n: state.n, copies: 2 * state.n, start: state.start, lost: t.lost, fixed: t.fixed, mixed: t.mixed });
    chartBox.replaceChildren(chart(runs, id));
  }

  render();
  return root;
}
