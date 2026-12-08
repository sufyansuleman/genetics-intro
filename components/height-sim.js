// "Build a height" simulator. Usage in an OJS cell:
//   import {heightSim} from "../components/height-sim.js"
//   heightSim()
import { strings } from "./strings.js";

const T = strings.heightSim;
const GENES = [1, 2, 5, 10, 50, 100];
const ENVS = ["poor", "average", "good"];
const NS = "http://www.w3.org/2000/svg";
let uid = 0;

export const PEOPLE = 1000;
export const MEAN_CM = 170;
// Scaling: each gene has 2 allele copies; each copy is "tall" (+1 unit) with p = 0.5.
// For n genes the score has variance 2n * 0.25 = n/2, so SD = sqrt(n/2) units.
// Each unit is worth EFFECT / sqrt(n) cm, so the genetic SD is EFFECT / sqrt(2) = about 6 cm
// whatever n is: only the smoothness of the curve changes, not its width.
export const EFFECT = 8.5;
// Environment shifts are illustrative, not data. Poor also adds extra random spread (SD 3 cm).
export const ENV = { poor: { shift: -6, sd: 3 }, average: { shift: 0, sd: 0 }, good: { shift: 4, sd: 0 } };
export const X_MIN = 140, X_MAX = 200, BIN = 2;

// Small seeded PRNG (mulberry32) so a sample is reproducible from its seed.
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

const PERSONAL_SD = 1.5;

export function simulate(nGenes, env, seed, people = PEOPLE) {
  const rnd = prng(seed);
  const e = EFFECT / Math.sqrt(nGenes);
  const { shift, sd: envSd } = ENV[env];
  // Every person also gets a small, non-genetic personal difference (SD PERSONAL_SD cm).
  // Besides being realistic, it stops discrete genetic steps from aliasing against the 2 cm bins.
  const sd = Math.sqrt(envSd * envSd + PERSONAL_SD * PERSONAL_SD);
  const out = [];
  for (let i = 0; i < people; i++) {
    let score = 0;
    for (let k = 0; k < 2 * nGenes; k++) if (rnd() < 0.5) score++;
    let h = MEAN_CM + e * (score - nGenes) + shift;
    if (sd) h += sd * Math.sqrt(-2 * Math.log(1 - rnd())) * Math.cos(2 * Math.PI * rnd());
    out.push(h);
  }
  return out;
}

export function histogram(heights) {
  const nb = (X_MAX - X_MIN) / BIN;
  const bins = new Array(nb).fill(0);
  heights.forEach((h) => {
    const i = Math.min(nb - 1, Math.max(0, Math.floor((h - X_MIN) / BIN)));
    bins[i]++;
  });
  return bins;
}

const CSS = `
.hs { font-family: inherit; max-width: 36rem; margin: 1rem 0; }
.hs fieldset { border: 1px solid #adb5bd; border-radius: 4px; margin: 0 0 .75rem; padding: .5rem .75rem; min-width: 0; }
.hs legend { font-weight: 600; font-size: 1rem; padding: 0 .25rem; width: auto; float: none; margin: 0; }
.hs .hs-choices { display: flex; flex-wrap: wrap; gap: .5rem; align-items: center; }
.hs .hs-choices label { display: inline-flex; align-items: center; gap: .35rem; padding: .35rem .7rem;
  border: 2px solid #6c757d; border-radius: 4px; cursor: pointer; min-height: 2.5rem; }
.hs .hs-choices input { margin: 0; }
.hs .hs-choices label:has(input:checked) { border-color: #0072B2; background: #e6f1f8; font-weight: 700; }
.hs .hs-choices label:has(input:focus-visible) { outline: 3px solid #0072B2; outline-offset: 2px; }
.hs select { min-height: 2.5rem; padding: .25rem .5rem; font: inherit; border: 2px solid #000; border-radius: 4px; background: #fff; }
.hs button { font: inherit; font-weight: 700; min-height: 2.5rem; padding: .35rem 1rem; border: 2px solid #000;
  border-radius: 4px; background: #0072B2; color: #fff; cursor: pointer; margin: .25rem 0 .75rem; }
.hs button:focus-visible, .hs select:focus-visible { outline: 3px solid #E69F00; outline-offset: 2px; }
.hs svg { width: 100%; height: auto; display: block; }
.hs svg text { font-family: inherit; fill: #000; }
.hs .hs-live { font-size: .95rem; font-weight: 600; }
.hs .hs-note { font-size: .85rem; }
@media (max-width: 400px) { .hs fieldset { padding: .4rem .5rem; } }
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

function chart(bins, mean, id) {
  const W = 360, H = 270, L = 48, R = 12, top = 16, base = 214;
  const max = Math.max(1, ...bins);
  const ymax = Math.ceil((max * 1.08) / 50) * 50 || 50;
  const x = (v) => L + ((v - X_MIN) / (X_MAX - X_MIN)) * (W - L - R);
  const y = (v) => base - (v / ymax) * (base - top);
  const svg = sv("svg", { viewBox: `0 0 ${W} ${H}`, role: "img", "aria-labelledby": `${id}-t ${id}-d` });
  svg.append(sv("title", { id: `${id}-t` }, T.chartTitle), sv("desc", { id: `${id}-d` }, T.chartDesc));
  for (let v = 0; v <= ymax; v += ymax / 2) {
    svg.append(sv("line", { x1: L, y1: y(v), x2: W - R, y2: y(v), stroke: "#ced4da", "stroke-width": 1 }));
    svg.append(sv("text", { x: L - 6, y: y(v) + 5, "text-anchor": "end", "font-size": 16 }, String(v)));
  }
  bins.forEach((c, i) => {
    if (!c) return;
    const x0 = x(X_MIN + i * BIN), x1 = x(X_MIN + (i + 1) * BIN);
    svg.append(sv("rect", { x: x0, y: y(c), width: Math.max(1, x1 - x0 - 0.5), height: base - y(c), fill: "#0072B2", stroke: "#000", "stroke-width": 1 }));
  });
  svg.append(sv("line", { x1: L, y1: base, x2: W - R, y2: base, stroke: "#000", "stroke-width": 2 }));
  [140, 160, 180, 200].forEach((v) => {
    svg.append(sv("line", { x1: x(v), y1: base, x2: x(v), y2: base + 5, stroke: "#000", "stroke-width": 2 }));
    svg.append(sv("text", { x: x(v), y: base + 24, "text-anchor": "middle", "font-size": 16 }, String(v)));
  });
  svg.append(sv("line", { x1: x(mean), y1: top, x2: x(mean), y2: base, stroke: "#D55E00", "stroke-width": 3, "stroke-dasharray": "6 4" }));
  svg.append(sv("text", { x: (L + W - R) / 2, y: H - 8, "text-anchor": "middle", "font-size": 16 }, T.xAxis));
  svg.append(sv("text", { x: 14, y: (top + base) / 2, "text-anchor": "middle", "font-size": 16, transform: `rotate(-90 14 ${(top + base) / 2})` }, T.yAxis));
  return svg;
}

export function heightSim(opts = {}) {
  const id = `hs${++uid}`;
  const state = { n: opts.genes ?? 10, env: opts.env ?? "average", seed: opts.seed ?? 2026 };
  const root = el("div", { class: "hs", role: "group", "aria-label": T.title });
  root.append(el("style", { text: CSS }));
  root.append(el("p", { text: T.intro }));

  const select = el("select", { id: `${id}-genes` });
  GENES.forEach((g) => {
    const o = el("option", { value: String(g), text: String(g) });
    if (g === state.n) o.selected = true;
    select.append(o);
  });
  select.addEventListener("change", () => { state.n = Number(select.value); render(); });
  const genesFs = el("fieldset");
  genesFs.append(el("legend", { text: T.genesLegend }),
    el("div", { class: "hs-choices" }, el("label", { for: `${id}-genes`, text: T.genesLabel }), select));

  const envFs = el("fieldset");
  envFs.append(el("legend", { text: T.envLegend }));
  const envWrap = el("div", { class: "hs-choices" });
  ENVS.forEach((v) => {
    const input = el("input", { type: "radio", name: `${id}-env`, value: v, id: `${id}-env-${v}` });
    if (state.env === v) input.checked = true;
    input.addEventListener("change", () => { state.env = v; render(); });
    envWrap.append(el("label", { for: `${id}-env-${v}` }, input, T.env[v]));
  });
  envFs.append(envWrap);

  const again = el("button", { type: "button", text: T.newSample });
  again.addEventListener("click", () => { state.seed = (state.seed * 1664525 + 1013904223 + Math.floor(Math.random() * 1e9)) >>> 0; render(); });

  const out = el("div");
  // One persistent live region, updated in place, so screen readers announce each change.
  const live = el("p", { class: "hs-live", role: "status", "aria-live": "polite" });
  const chartBox = el("div");
  out.append(chartBox, el("p", { class: "hs-note", text: T.key }), live, el("p", { class: "hs-note", text: T.note }));
  root.append(genesFs, envFs, again, out);

  function render() {
    const hs = simulate(state.n, state.env, state.seed);
    const mean = hs.reduce((a, b) => a + b, 0) / hs.length;
    live.textContent = fmt(T.readout, { n: state.n, genes: state.n === 1 ? T.geneOne : T.geneMany, env: T.env[state.env].toLowerCase(),
        people: hs.length.toLocaleString("en-US"), mean: mean.toFixed(1), min: Math.min(...hs).toFixed(1), max: Math.max(...hs).toFixed(1) });
    chartBox.replaceChildren(chart(histogram(hs), mean, id));
  }

  render();
  return root;
}
