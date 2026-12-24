// Penetrance simulator: one fixed family, one dominant variant, a slider for penetrance. Usage in an OJS cell:
//   import {penetranceSim} from "../components/penetrance-sim.js"
//   penetranceSim()
import { strings } from "./strings.js";
import { pedigreeSvg, wrapSvg } from "./pedigree-draw.js";

const T = strings.penetranceSim;
let uid = 0;

// Compact person builder: [id, sex, gen, x, parents, partner, carrier]. x is in slot units.
const P = (id, sex, gen, x, parents = null, partner = null, carrier = false) =>
  ({ id, sex, gen, x, affected: false, carrier, ...(parents ? { parents } : {}), ...(partner ? { partner } : {}) });

// 13 people, 3 generations. The variant runs from the founder (I-1) to 7 carriers in all.
export const FAMILY = [
  P("i1", "m", 0, 2.5, null, "i2", true),
  P("i2", "f", 0, 3.5),
  P("ii5", "m", 1, 0),
  P("ii1", "f", 1, 1, ["i1", "i2"], "ii5", true),
  P("ii4", "f", 1, 2, ["i1", "i2"], null, true),
  P("ii2", "m", 1, 3, ["i1", "i2"]),
  P("ii3", "m", 1, 4, ["i1", "i2"], "ii6", true),
  P("ii6", "f", 1, 5),
  P("iii1", "m", 2, -0.5, ["ii1", "ii5"], null, true),
  P("iii2", "f", 2, 0.5, ["ii1", "ii5"]),
  P("iii3", "f", 2, 1.5, ["ii1", "ii5"], null, true),
  P("iii4", "m", 2, 4, ["ii3", "ii6"], null, true),
  P("iii5", "f", 2, 5, ["ii3", "ii6"]),
];
export const CARRIER_IDS = FAMILY.filter((p) => p.carrier).map((p) => p.id);
const LAYOUT = { size: 34, unit: 62, pitch: 96, left: 44, fontSize: 16, right: 16 };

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

// One uniform draw per carrier, fixed by the seed; a carrier is affected when its draw is below the penetrance.
// Moving the slider therefore keeps the same family and only changes the threshold.
export function draws(seed) {
  const r = prng(seed);
  return CARRIER_IDS.map(() => r());
}

export function affectedCount(u, pct) {
  return u.filter((v) => v < pct / 100).length;
}

export function familyMarkup(u, pct) {
  const aff = new Set(CARRIER_IDS.filter((id, k) => u[k] < pct / 100));
  // Dominant variant: no half fill. A vertical line marks a person with the variant but no symptoms.
  const people = FAMILY.map((p) => ({ ...p, carrier: false, noSymptoms: p.carrier, affected: aff.has(p.id) }));
  const d = pedigreeSvg(people, LAYOUT);
  const a = aff.size;
  const desc = T.chartDesc.replace("{carriers}", String(a));
  return { svg: wrapSvg(d.body, d.width, d.height, { title: T.chartTitle, desc, maxWidth: Math.round(d.width) }), a, n: CARRIER_IDS.length, body: d.body, width: d.width, height: d.height };
}

const CSS = `
.ps { font-family: inherit; max-width: 40rem; margin: 1rem 0; }
.ps p { margin: .25rem 0 .5rem; }
.ps button { font: inherit; font-weight: 700; min-height: 2.75rem; padding: .35rem 1rem; border: 2px solid #000;
  border-radius: 4px; background: #fff; color: #000; cursor: pointer; }
.ps button:focus-visible, .ps input[type="range"]:focus-visible { outline: 3px solid #E69F00; outline-offset: 2px; }
.ps .ps-ctl { display: flex; flex-wrap: wrap; align-items: center; gap: .5rem 1rem; margin: .5rem 0; }
.ps .ps-slider { display: flex; flex-wrap: wrap; align-items: center; gap: .25rem .75rem; flex: 1 1 14rem; }
.ps label { font-weight: 600; }
.ps input[type="range"] { flex: 1 1 10rem; min-width: 8rem; min-height: 2.75rem; accent-color: #0072B2; }
.ps .ps-val { font-weight: 700; min-width: 3.5em; }
.ps .ps-chart { border: 1px solid #adb5bd; border-radius: 4px; padding: .25rem; background: #fff; }
.ps .ps-chart svg { display: block; margin: 0 auto; }
.ps .ps-chart svg text { fill: #000; }
.ps .ps-live { font-weight: 600; font-size: .95rem; margin: .5rem 0; padding: .4rem .7rem; border-left: 4px solid #0072B2; }
.ps .ps-key, .ps .ps-note { font-size: .9rem; }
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

const fmt = (s, o) => s.replace(/\{(\w+)\}/g, (_, k) => o[k]);

export function penetranceSim(opts = {}) {
  const id = `ps${++uid}`;
  const state = { pct: opts.penetrance ?? 50, seed: opts.seed ?? 12 };
  const root = el("div", { class: "ps", role: "group", "aria-label": T.title });

  const slider = el("input", { type: "range", id: `${id}-s`, min: "10", max: "100", step: "10", value: String(state.pct) });
  const val = el("span", { class: "ps-val" });
  const again = el("button", { type: "button", text: T.newFamily });
  const ctl = el("div", { class: "ps-ctl" },
    el("div", { class: "ps-slider" }, el("label", { for: `${id}-s`, text: T.sliderLabel }), slider, val), again);
  const chart = el("div", { class: "ps-chart" });
  // One persistent live region, updated in place.
  const live = el("p", { class: "ps-live", role: "status", "aria-live": "polite" });
  root.append(el("style", { text: CSS }), el("p", { text: T.intro }), ctl, chart, live,
    el("p", { class: "ps-key", text: T.key }), el("p", { class: "ps-note", text: T.note }));

  let u = draws(state.seed);

  function render(msg) {
    const f = familyMarkup(u, state.pct);
    chart.innerHTML = f.svg;
    const text = fmt(T.sliderValue, { p: state.pct });
    val.textContent = text;
    slider.setAttribute("aria-valuetext", text);
    live.textContent = fmt(msg, { p: state.pct, a: f.a, n: f.n });
  }

  slider.addEventListener("input", () => { state.pct = Number(slider.value); render(T.live); });
  again.addEventListener("click", () => {
    state.seed = (state.seed * 1664525 + 1013904223 + Math.floor(Math.random() * 1e9)) >>> 0;
    u = draws(state.seed);
    render(T.liveNew);
  });

  render(T.live);
  return root;
}
