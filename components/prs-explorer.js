// Polygenic score explorer: a simulated liability-threshold population. 10,000 people, score ~ Normal(0, 1),
// liability = sqrt(0.3) * score + sqrt(0.7) * noise, affected if liability is in the top 10%.
// Usage in an OJS cell:
//   import {prsExplorer} from "../components/prs-explorer.js"
//   prsExplorer()
import { strings } from "./strings.js";

const T = strings.prsExplorer;
let uid = 0;

export const N = 10000, SHARE = 0.3, PREV = 0.1, BINS = 40, LO = -4, HI = 4;
export const CUTS = [1, 5, 10, 20];

// mulberry32, as in drift-sim.js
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

// Box-Muller, one value per call (the second is discarded to keep the stream simple).
function normal(r) {
  const u = 1 - r(), v = r();
  return Math.sqrt(-2 * Math.log(u)) * Math.cos(2 * Math.PI * v);
}

export function simulate(seed = 2025) {
  const r = prng(seed);
  const score = new Float64Array(N), liab = new Float64Array(N);
  for (let i = 0; i < N; i++) {
    score[i] = normal(r);
    liab[i] = Math.sqrt(SHARE) * score[i] + Math.sqrt(1 - SHARE) * normal(r);
  }
  // Exactly the top 10% of liability are affected.
  const byLiab = Array.from({ length: N }, (_, i) => i).sort((a, b) => liab[b] - liab[a]);
  const aff = new Uint8Array(N);
  for (let k = 0; k < N * PREV; k++) aff[byLiab[k]] = 1;
  // rankTop[i] = 0 for the highest score.
  const byScore = Array.from({ length: N }, (_, i) => i).sort((a, b) => score[b] - score[a]);
  const rankTop = new Int32Array(N);
  byScore.forEach((i, k) => { rankTop[i] = k; });
  const bins = Array.from({ length: BINS }, () => ({ n: 0, a: 0 }));
  for (let i = 0; i < N; i++) {
    const b = Math.max(0, Math.min(BINS - 1, Math.floor((score[i] - LO) / (HI - LO) * BINS)));
    bins[b].n++; bins[b].a += aff[i];
  }
  return { score, aff, rankTop, byScore, bins, totalAff: aff.reduce((s, v) => s + v, 0) };
}

// Numbers for a "top k%" group.
export function groupStats(sim, k) {
  const size = Math.round(N * k / 100);
  let a = 0;
  for (let j = 0; j < size; j++) a += sim.aff[sim.byScore[j]];
  return { size, a: Math.round(100 * a / size), b: Math.round(100 * a / sim.totalAff), cutScore: sim.score[sim.byScore[size - 1]] };
}

const fmt = (s, o) => s.replace(/\{(\w+)\}/g, (_, k) => o[k]);
const f1 = (x) => (Math.round(x * 10) / 10).toString();

// SVG content (no outer <svg>) for a W x H chart. Colors: Okabe-Ito sky blue and vermillion; the affected part
// is also striped, so the two read differently in grayscale.
export function chartMarkup(sim, k, { uid: u = "x", person = null, W = 400, H = 380 } = {}) {
  const gs = groupStats(sim, k);
  const L = 52, R = W - 8, T0 = 30, B = 250;
  const ph = B - T0, pw = R - L, bw = pw / BINS;
  const ymax = Math.ceil(Math.max(...sim.bins.map((b) => b.n)) / 200) * 200;
  const X = (s) => L + (s - LO) / (HI - LO) * pw;
  const Y = (c) => B - c / ymax * ph;
  const p = [];
  p.push(`<defs><pattern id="${u}-hatch" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="6" height="6" fill="#D55E00"/><rect width="2.5" height="6" fill="#fff"/></pattern></defs>`);
  p.push(`<rect id="background" width="${W}" height="${H}" fill="#fff"/>`);
  const xc = X(gs.cutScore) - bw / 2;
  p.push(`<g id="high-score-region"><rect x="${f1(xc)}" y="${T0}" width="${f1(R - xc)}" height="${ph}" fill="#F0E442" fill-opacity="0.45"/>` +
    `<line x1="${f1(xc)}" y1="${T0 - 4}" x2="${f1(xc)}" y2="${B}" stroke="#000" stroke-width="2" stroke-dasharray="6 3"/>` +
    `<text x="${R}" y="${T0 - 8}" font-size="16" font-weight="700" text-anchor="end">${T.highLabel} (${k}%)</text></g>`);
  let bars = "";
  sim.bins.forEach((b, i) => {
    const x = f1(L + i * bw + 0.5), w = f1(bw - 1);
    const yu = Y(b.n - b.a), ya = Y(b.n);
    if (b.n - b.a > 0) bars += `<rect x="${x}" y="${f1(yu)}" width="${w}" height="${f1(B - yu)}" fill="#56B4E9"/>`;
    if (b.a > 0) bars += `<rect x="${x}" y="${f1(ya)}" width="${w}" height="${f1(yu - ya)}" fill="url(#${u}-hatch)"/>`;
  });
  p.push(`<g id="histogram">${bars}</g>`);
  let ax = `<line x1="${L}" y1="${B}" x2="${R}" y2="${B}" stroke="#000" stroke-width="2"/><line x1="${L}" y1="${T0}" x2="${L}" y2="${B}" stroke="#000" stroke-width="2"/>`;
  for (let s = -3; s <= 3; s++) ax += `<line x1="${f1(X(s))}" y1="${B}" x2="${f1(X(s))}" y2="${B + 5}" stroke="#000" stroke-width="2"/><text x="${f1(X(s))}" y="${B + 24}" font-size="16" text-anchor="middle">${s}</text>`;
  for (let c = 0; c <= ymax; c += 200) ax += `<line x1="${L - 5}" y1="${f1(Y(c))}" x2="${L}" y2="${f1(Y(c))}" stroke="#000" stroke-width="2"/><text x="${L - 8}" y="${f1(Y(c) + 5)}" font-size="16" text-anchor="end">${c}</text>`;
  ax += `<text x="${f1((L + R) / 2)}" y="${B + 50}" font-size="16" text-anchor="middle">${T.xAxis}</text>`;
  ax += `<text transform="translate(14 ${f1((T0 + B) / 2)}) rotate(-90)" font-size="16" text-anchor="middle">${T.yAxis}</text>`;
  p.push(`<g id="axes">${ax}</g>`);
  if (person != null) {
    const x = X(Math.max(LO, Math.min(HI, sim.score[person])));
    const anchor = x > W * 0.6 ? "end" : "start", dx = anchor === "end" ? -8 : 8;
    p.push(`<g id="random-person"><line x1="${f1(x)}" y1="${T0 + 14}" x2="${f1(x)}" y2="${B}" stroke="#000" stroke-width="3"/>` +
      `<path d="M${f1(x - 7)} ${T0 + 2} L${f1(x + 7)} ${T0 + 2} L${f1(x)} ${T0 + 16} Z" fill="#000"/>` +
      `<text x="${f1(x + dx)}" y="${T0 + 50}" font-size="16" font-weight="700" text-anchor="${anchor}" stroke="#fff" stroke-width="4" paint-order="stroke">${T.personLabel}</text></g>`);
  }
  p.push(`<g id="legend"><rect x="${L}" y="${B + 66}" width="18" height="18" fill="#56B4E9"/><text x="${L + 26}" y="${B + 81}" font-size="16">${T.legendNo}</text>` +
    `<rect x="${L}" y="${B + 92}" width="18" height="18" fill="url(#${u}-hatch)"/><text x="${L + 26}" y="${B + 107}" font-size="16">${T.legendYes}</text></g>`);
  return { markup: p.join(""), gs };
}

const CSS = `
.pe { font-family: inherit; max-width: 42rem; margin: 1rem 0; }
.pe button { font: inherit; font-weight: 700; color: #000; cursor: pointer; border: 2px solid #000; border-radius: 4px;
  background: #fff; min-height: 2.75rem; padding: .35rem 1rem; }
.pe button:focus-visible { outline: 3px solid #E69F00; outline-offset: 2px; }
.pe .pe-banner { display: inline-block; font-weight: 700; font-size: .95rem; padding: .15rem .6rem; border-radius: 4px; margin: 0 0 .5rem;
  border: 2px dashed #D55E00; background: #fdf0e8; }
.pe fieldset { border: 1px solid #adb5bd; border-radius: 4px; margin: 0 0 .75rem; padding: .5rem .75rem; min-width: 0; }
.pe legend { font-weight: 600; font-size: 1rem; padding: 0 .25rem; width: auto; float: none; margin: 0; }
.pe .pe-cuts { display: flex; flex-wrap: wrap; gap: .5rem; }
.pe .pe-cuts button[aria-pressed="true"] { border-color: #0072B2; background: #e6f1f8; box-shadow: inset 0 0 0 2px #0072B2; }
.pe .pe-chart { border: 1px solid #adb5bd; border-radius: 4px; padding: .25rem; background: #fff; }
.pe .pe-chart svg { display: block; margin: 0 auto; width: 100%; height: auto; max-width: 440px; }
.pe .pe-read { margin: .5rem 0; }
.pe .pe-read p { margin: .25rem 0; font-weight: 600; }
.pe .pe-live { font-size: .95rem; min-height: 4.5em; margin: .5rem 0; padding: .4rem .7rem; border-left: 4px solid #0072B2; }
.pe .pe-note, .pe .pe-pop { font-size: .9rem; }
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

export function prsExplorer(opts = {}) {
  const id = `pe${++uid}`;
  const sim = simulate(opts.seed ?? 2025);
  const state = { k: opts.cut ?? 5, person: null };
  const root = el("div", { class: "pe", role: "group", "aria-label": T.title });

  const cutBtns = CUTS.map((k) => {
    const b = el("button", { type: "button", text: fmt(T.cutButton, { k }), "aria-label": fmt(T.cutLabel, { k }) });
    b.addEventListener("click", () => { state.k = k; render(); setLive(liveCut()); });
    return b;
  });
  const cutSet = el("fieldset", {}, el("legend", { text: T.cutLegend }), el("div", { class: "pe-cuts" }, ...cutBtns));
  const pick = el("button", { type: "button", text: T.pick });
  const chart = el("div", { class: "pe-chart" });
  const readA = el("p"), readB = el("p");
  // One persistent live region, updated in place.
  const live = el("p", { class: "pe-live", role: "status", "aria-live": "polite" });
  root.append(el("style", { text: CSS }), el("p", { class: "pe-banner", text: T.banner }), el("p", { text: T.intro }),
    el("p", { class: "pe-pop", text: fmt(T.popSummary, { n: N.toLocaleString("en-US"), c: sim.totalAff.toLocaleString("en-US"), p: Math.round(100 * sim.totalAff / N) }) }),
    cutSet, chart, el("div", { class: "pe-read" }, readA, readB), el("p", {}, pick), live, el("p", { class: "pe-note", text: T.note }));

  const setLive = (text) => { live.textContent = text; };
  const liveCut = () => { const g = groupStats(sim, state.k); return fmt(T.liveCut, { k: state.k, a: g.a, b: g.b }); };

  function render() {
    const { markup, gs } = chartMarkup(sim, state.k, { uid: id, person: state.person });
    const desc = fmt(T.chartDesc, { k: state.k, a: gs.a, b: gs.b });
    chart.innerHTML = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 380" role="img" aria-labelledby="${id}-t ${id}-d" font-family="inherit">` +
      `<title id="${id}-t">${T.chartTitle}</title><desc id="${id}-d">${desc}</desc>${markup}</svg>`;
    cutBtns.forEach((b, i) => b.setAttribute("aria-pressed", String(CUTS[i] === state.k)));
    readA.textContent = fmt(T.readoutA, { k: state.k, a: gs.a });
    readB.textContent = fmt(T.readoutB, { k: state.k, b: gs.b });
  }

  pick.addEventListener("click", () => {
    state.person = Math.floor(Math.random() * N);
    render();
    const i = state.person;
    const below = Math.floor(100 * (N - 1 - sim.rankTop[i]) / N);
    const inHigh = sim.rankTop[i] < Math.round(N * state.k / 100);
    setLive(fmt(T.livePerson, { p: below, dev: sim.aff[i] ? T.devYes : T.devNo, high: fmt(inHigh ? T.inHigh : T.outHigh, { k: state.k }) }));
  });

  render();
  setLive(liveCut());
  return root;
}
