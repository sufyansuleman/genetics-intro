// "Make 100 babies" simulator. Usage in an OJS cell:
//   import {babySim} from "../components/baby-sim.js"
//   babySim()
import { strings } from "./strings.js";

const T = strings.babySim;
const GENOTYPES = ["AA", "Aa", "aa"];
const COUNTS = [10, 100, 1000];
const NS = "http://www.w3.org/2000/svg";
let uid = 0;

const CSS = `
.bs { font-family: inherit; max-width: 34rem; margin: 1rem 0; }
.bs fieldset { border: 1px solid #adb5bd; border-radius: 4px; margin: 0 0 .75rem; padding: .5rem .75rem; }
.bs legend { font-weight: 600; font-size: 1rem; padding: 0 .25rem; width: auto; float: none; margin: 0; }
.bs .bs-choices { display: flex; flex-wrap: wrap; gap: .5rem; }
.bs .bs-choices label { display: inline-flex; align-items: center; gap: .35rem; padding: .35rem .7rem;
  border: 2px solid #6c757d; border-radius: 4px; cursor: pointer; min-height: 2.5rem; }
.bs .bs-choices input { margin: 0; }
.bs .bs-choices label:has(input:checked) { border-color: #0072B2; background: #e6f1f8; font-weight: 700; }
.bs .bs-choices label:has(input:focus-visible) { outline: 3px solid #0072B2; outline-offset: 2px; }
.bs .bs-btns { display: flex; flex-wrap: wrap; gap: .5rem; margin: .25rem 0 .75rem; }
.bs button { font: inherit; font-weight: 700; min-height: 2.5rem; padding: .35rem 1rem; border: 2px solid #000;
  border-radius: 4px; background: #0072B2; color: #fff; cursor: pointer; }
.bs button.bs-again { background: #fff; color: #000; }
.bs button:focus-visible { outline: 3px solid #E69F00; outline-offset: 2px; }
.bs svg { width: 100%; height: auto; display: block; }
.bs svg text { font-family: inherit; fill: #000; }
.bs .bs-key { font-size: .85rem; margin: .25rem 0; }
.bs .bs-sw { display: inline-block; width: 1.1em; height: 1.1em; vertical-align: -.2em; margin-right: .25em; box-sizing: border-box; }
.bs .bs-sw.bs-obs { background: #0072B2; border: 2px solid #000; }
.bs .bs-sw.bs-exp { background: #fff; border: 2px dashed #000; }
.bs h3 { font-size: 1rem; margin: .75rem 0 .25rem; }
.bs .bs-live { font-size: .95rem; font-weight: 600; }
.bs .bs-note { font-size: .85rem; }
@media (max-width: 400px) { .bs fieldset { padding: .4rem .5rem; } }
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

const fmt = (x) => (Number.isInteger(x) ? String(x) : x.toFixed(1));
const sortGeno = (g) => (g === "aA" ? "Aa" : g);

// Expected counts from the parents' allele frequencies.
function expectedCounts(p1, p2, n) {
  const f = (g) => g.split("").filter((c) => c === "A").length / 2;
  const a1 = f(p1), a2 = f(p2);
  return {
    AA: n * a1 * a2,
    Aa: n * (a1 * (1 - a2) + (1 - a1) * a2),
    aa: n * (1 - a1) * (1 - a2),
  };
}

function simulate(p1, p2, n) {
  const counts = { AA: 0, Aa: 0, aa: 0 };
  for (let i = 0; i < n; i++) {
    const a = p1[Math.random() < 0.5 ? 0 : 1];
    const b = p2[Math.random() < 0.5 ? 0 : 1];
    counts[sortGeno(a + b)]++;
  }
  return counts;
}

function chart(obs, exp, n) {
  const W = 360, H = 260, L = 16, R = 16, top = 34, base = 200;
  const max = Math.max(1, ...GENOTYPES.map((g) => Math.max(obs[g], exp[g])));
  const y = (v) => base - (v / (max * 1.1)) * (base - top);
  const svg = sv("svg", { viewBox: `0 0 ${W} ${H}`, role: "img", "aria-labelledby": "bs-t bs-d" });
  svg.append(sv("title", { id: "bs-t" }, T.chartTitle), sv("desc", { id: "bs-d" }, T.chartDesc));
  const slot = (W - L - R) / 3;
  GENOTYPES.forEach((g, i) => {
    const cx = L + slot * i + slot / 2;
    const bw = 64;
    const x = cx - bw / 2;
    svg.append(sv("rect", { x, y: y(obs[g]), width: bw, height: base - y(obs[g]), fill: "#0072B2", stroke: "#000", "stroke-width": 2 }));
    svg.append(sv("rect", { x: x - 6, y: y(exp[g]), width: bw + 12, height: base - y(exp[g]), fill: "none", stroke: "#000", "stroke-width": 2, "stroke-dasharray": "6 4" }));
    const dy = y(exp[g]);
    svg.append(sv("path", { d: `M${cx} ${dy - 7} L${cx + 7} ${dy} L${cx} ${dy + 7} L${cx - 7} ${dy} Z`, fill: "#E69F00", stroke: "#000", "stroke-width": 2 }));
    svg.append(sv("text", { x: cx, y: base + 22, "text-anchor": "middle", "font-size": 18, "font-weight": 700 }, g));
    svg.append(sv("text", { x: cx, y: base + 42, "text-anchor": "middle", "font-size": 16 }, `${obs[g]} / ${fmt(exp[g])}`));
  });
  svg.append(sv("line", { x1: L, y1: base, x2: W - R, y2: base, stroke: "#000", "stroke-width": 2 }));
  svg.append(sv("text", { x: L, y: 20, "font-size": 16 }, `n = ${n}`));
  return svg;
}

export function babySim(opts = {}) {
  const id = `bs${++uid}`;
  const state = { p1: opts.p1 ?? "Aa", p2: opts.p2 ?? "Aa", n: opts.n ?? 100, result: null };
  const root = el("div", { class: "bs", role: "group", "aria-label": T.title });
  root.append(el("style", { text: CSS }));

  function chooser(key, legend, values, label) {
    const fs = el("fieldset");
    fs.append(el("legend", { text: legend }));
    const wrap = el("div", { class: "bs-choices" });
    values.forEach((v) => {
      const input = el("input", { type: "radio", name: `${id}-${key}`, value: v, id: `${id}-${key}-${v}` });
      if (state[key] === v) input.checked = true;
      input.addEventListener("change", () => { state[key] = v; state.result = null; render(); });
      wrap.append(el("label", { for: `${id}-${key}-${v}` }, input, label(v)));
    });
    fs.append(wrap);
    return fs;
  }

  const make = el("button", { type: "button", text: T.make });
  const again = el("button", { type: "button", class: "bs-again", text: T.again });
  const run = () => { state.result = simulate(state.p1, state.p2, state.n); render(); };
  make.addEventListener("click", run);
  again.addEventListener("click", run);

  const out = el("div");
  root.append(
    chooser("p1", T.parent1, GENOTYPES, (g) => T.genotypes[g]),
    chooser("p2", T.parent2, GENOTYPES, (g) => T.genotypes[g]),
    chooser("n", T.count, COUNTS, (n) => T.counts[n]),
    el("div", { class: "bs-btns" }, make, again),
    out);

  function render() {
    again.disabled = !state.result;
    const live = el("p", { class: "bs-live", role: "status", "aria-live": "polite" });
    if (!state.result) {
      live.textContent = `${T.describe.replace("{p1}", state.p1).replace("{p2}", state.p2)} ${T.empty}`;
      out.replaceChildren(live);
      return;
    }
    const obs = state.result, n = state.n;
    const exp = expectedCounts(state.p1, state.p2, n);
    const domO = obs.AA + obs.Aa, recO = obs.aa;
    const domE = exp.AA + exp.Aa, recE = exp.aa;
    const key = el("p", { class: "bs-key" },
      el("span", { class: "bs-sw bs-obs" }), `${T.observed}   `,
      el("span", { class: "bs-sw bs-exp" }), T.expected);
    const pheno = el("p", {},
      T.phenotypeLine.replace("{dom}", domO).replace("{rec}", recO)
        .replace("{edom}", fmt(domE)).replace("{erec}", fmt(recE)));
    live.textContent = T.summary.replace("{n}", n)
      .replace("{aa1}", obs.AA).replace("{aa2}", obs.Aa).replace("{aa3}", obs.aa)
      .replace("{e1}", fmt(exp.AA)).replace("{e2}", fmt(exp.Aa)).replace("{e3}", fmt(exp.aa));
    out.replaceChildren(chart(obs, exp, n), key, el("h3", { text: T.phenotypeTitle }), pheno, live,
      el("p", { class: "bs-note", text: T.note }));
  }

  render();
  return root;
}
