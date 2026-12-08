// Malaria and the sickle cell allele: deterministic one-locus selection. Usage in an OJS cell:
//   import {malariaSim} from "../components/malaria-sim.js"
//   malariaSim()
import { strings } from "./strings.js";

const T = strings.malariaSim;
const NS = "http://www.w3.org/2000/svg";
let uid = 0;

export const GENERATIONS = 100;
export const START_LOW = 0.01;
export const Y_MAX = 0.3;
// Fitness (relative survival to adulthood) is ILLUSTRATIVE, not measured.
// With malaria: AA loses some survival to severe malaria (0.88), AS is protected (1.0), SS has sickle cell disease (0.2).
// Without malaria: AA and AS are equal (1.0); SS still has disease (0.2).
export const FITNESS = {
  present: { AA: 0.88, AS: 1.0, SS: 0.2 },
  absent: { AA: 1.0, AS: 1.0, SS: 0.2 },
};

// Heterozygote advantage balance: q* = s / (s + t), with s = 1 - wAA/wAS and t = 1 - wSS/wAS.
export function balance(w = FITNESS.present) {
  const s = 1 - w.AA / w.AS, t = 1 - w.SS / w.AS;
  return s / (s + t);
}

// One generation of selection with random mating (q = frequency of S).
export function step(q, w) {
  const p = 1 - q;
  const wbar = p * p * w.AA + 2 * p * q * w.AS + q * q * w.SS;
  return (p * q * w.AS + q * q * w.SS) / wbar;
}

export function simulate(malaria, q0 = START_LOW, gens = GENERATIONS) {
  const w = FITNESS[malaria ? "present" : "absent"];
  const f = [q0];
  for (let g = 1; g <= gens; g++) f.push(step(f[g - 1], w));
  return f;
}

const CSS = `
.ms { font-family: inherit; max-width: 36rem; margin: 1rem 0; }
.ms fieldset { border: 1px solid #adb5bd; border-radius: 4px; margin: 0 0 .75rem; padding: .5rem .75rem; min-width: 0; }
.ms legend { font-weight: 600; font-size: 1rem; padding: 0 .25rem; width: auto; float: none; margin: 0; }
.ms .ms-choices { display: flex; flex-wrap: wrap; gap: .5rem; align-items: center; }
.ms .ms-choices label { display: inline-flex; align-items: center; gap: .35rem; padding: .35rem .7rem;
  border: 2px solid #6c757d; border-radius: 4px; cursor: pointer; min-height: 2.5rem; }
.ms .ms-choices input { margin: 0; }
.ms .ms-choices label:has(input:checked) { border-color: #0072B2; background: #e6f1f8; font-weight: 700; }
.ms .ms-choices label:has(input:focus-visible) { outline: 3px solid #0072B2; outline-offset: 2px; }
.ms svg { width: 100%; height: auto; display: block; }
.ms svg text { font-family: inherit; fill: #000; }
.ms .ms-live { font-size: .95rem; font-weight: 600; }
.ms .ms-note { font-size: .85rem; }
@media (max-width: 400px) { .ms fieldset { padding: .4rem .5rem; } }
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

function chart(f, id) {
  const W = 360, H = 270, L = 52, R = 12, top = 16, base = 214;
  const x = (g) => L + (g / GENERATIONS) * (W - L - R);
  const y = (v) => base - (v / Y_MAX) * (base - top);
  const svg = sv("svg", { viewBox: `0 0 ${W} ${H}`, role: "img", "aria-labelledby": `${id}-t ${id}-d` });
  svg.append(sv("title", { id: `${id}-t` }, T.chartTitle), sv("desc", { id: `${id}-d` }, T.chartDesc));
  [0, 0.1, 0.2, 0.3].forEach((v) => {
    svg.append(sv("line", { x1: L, y1: y(v), x2: W - R, y2: y(v), stroke: "#ced4da", "stroke-width": 1 }));
    svg.append(sv("text", { x: L - 6, y: y(v) + 5, "text-anchor": "end", "font-size": 16 }, v.toFixed(1)));
  });
  svg.append(sv("line", { x1: L, y1: base, x2: W - R, y2: base, stroke: "#000", "stroke-width": 2 }));
  [0, 50, 100].forEach((g) => {
    svg.append(sv("line", { x1: x(g), y1: base, x2: x(g), y2: base + 5, stroke: "#000", "stroke-width": 2 }));
    svg.append(sv("text", { x: x(g), y: base + 24, "text-anchor": "middle", "font-size": 16 }, String(g)));
  });
  const b = balance();
  svg.append(sv("line", { x1: L, y1: y(b), x2: W - R, y2: y(b), stroke: "#D55E00", "stroke-width": 3, "stroke-dasharray": "6 4" }));
  svg.append(sv("text", { x: W - R - 4, y: y(b) - 6, "text-anchor": "end", "font-size": 16, "font-weight": 700 }, T.balance));
  const pts = f.map((v, g) => `${x(g).toFixed(1)},${y(v).toFixed(1)}`).join(" ");
  svg.append(sv("polyline", { points: pts, fill: "none", stroke: "#0072B2", "stroke-width": 3, "stroke-linejoin": "round" }));
  svg.append(sv("text", { x: (L + W - R) / 2, y: H - 8, "text-anchor": "middle", "font-size": 16 }, T.xAxis));
  svg.append(sv("text", { x: 14, y: (top + base) / 2, "text-anchor": "middle", "font-size": 16, transform: `rotate(-90 14 ${(top + base) / 2})` }, T.yAxis));
  return svg;
}

export function malariaSim(opts = {}) {
  const id = `ms${++uid}`;
  const state = { malaria: opts.malaria ?? true, atBalance: opts.atBalance ?? false };
  const root = el("div", { class: "ms", role: "group", "aria-label": T.title });
  root.append(el("style", { text: CSS }));
  root.append(el("p", { text: T.intro }));

  function radios(legend, name, items, current, onPick) {
    const fs = el("fieldset");
    fs.append(el("legend", { text: legend }));
    const wrap = el("div", { class: "ms-choices" });
    items.forEach(([v, label]) => {
      const input = el("input", { type: "radio", name: `${id}-${name}`, value: v, id: `${id}-${name}-${v}` });
      if (v === current) input.checked = true;
      input.addEventListener("change", () => { onPick(v); render(); });
      wrap.append(el("label", { for: `${id}-${name}-${v}` }, input, label));
    });
    fs.append(wrap);
    return fs;
  }

  const malFs = radios(T.malariaLegend, "mal", [["present", T.present], ["absent", T.absent]],
    state.malaria ? "present" : "absent", (v) => { state.malaria = v === "present"; });
  const startFs = radios(T.startLegend, "start", [["low", T.startLow], ["balance", T.startBalance]],
    state.atBalance ? "balance" : "low", (v) => { state.atBalance = v === "balance"; });

  const out = el("div");
  // One persistent live region, updated in place, so screen readers announce each change.
  const live = el("p", { class: "ms-live", role: "status", "aria-live": "polite" });
  const chartBox = el("div");
  out.append(chartBox, el("p", { class: "ms-note", text: T.key }), live, el("p", { class: "ms-note", text: T.note }));
  root.append(malFs, startFs, out);

  function render() {
    const f = simulate(state.malaria, state.atBalance ? balance() : START_LOW);
    const q = f[f.length - 1];
    live.textContent = fmt(T.readout, { malaria: state.malaria ? T.present : T.absent, freq: q.toFixed(3),
      carriers: `${(200 * q * (1 - q)).toFixed(1)}%` });
    chartBox.replaceChildren(chart(f, id));
  }

  render();
  return root;
}
