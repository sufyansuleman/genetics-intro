// "How similar are we?" guess-then-reveal widget. Usage in an OJS cell:
//   import {howSimilar} from "components/how-similar.js"
//   howSimilar()
import { strings } from "./strings.js";

const T = strings.howSimilar;
let uid = 0;

// Okabe-Ito: blue #0072B2, vermillion #D55E00, orange #E69F00, black #000.
const CSS = `
.hs { font-family: inherit; max-width: 34rem; margin: 1rem 0; }
.hs fieldset { border: 1px solid #adb5bd; border-radius: 4px; margin: 0 0 .75rem; padding: .5rem .75rem; min-width: 0; }
.hs legend { font-weight: 600; font-size: 1rem; padding: 0 .25rem; width: auto; float: none; margin: 0; }
.hs .hs-row { display: flex; flex-wrap: wrap; align-items: center; gap: .5rem .75rem; }
.hs input[type=range] { flex: 1 1 10rem; min-width: 0; min-height: 2.5rem; accent-color: #0072B2; }
.hs input[type=range]:focus-visible, .hs button:focus-visible { outline: 3px solid #0072B2; outline-offset: 2px; }
.hs output { font-weight: 700; min-width: 4.5rem; }
.hs button { min-height: 2.5rem; padding: .35rem 1rem; border: 2px solid #000; border-radius: 4px;
  background: #0072B2; color: #fff; font-weight: 700; cursor: pointer; }
.hs .hs-choices { display: flex; flex-wrap: wrap; gap: .5rem; }
.hs .hs-choices label { display: inline-flex; align-items: center; gap: .35rem; padding: .35rem .7rem;
  border: 2px solid #6c757d; border-radius: 4px; cursor: pointer; min-height: 2.5rem; }
.hs .hs-choices input { margin: 0; }
.hs .hs-choices label:has(input:checked) { border-color: #0072B2; background: #e6f1f8; color: #000; font-weight: 700; }
.hs .hs-choices label:has(input:focus-visible) { outline: 3px solid #0072B2; outline-offset: 2px; }
.hs svg { display: block; width: 100%; height: auto; }
.hs svg text { fill: currentColor; font-family: inherit; }
.hs .hs-cap { font-size: .9rem; margin: .25rem 0; }
.hs .hs-src { font-size: .85rem; margin: .25rem 0; }
.hs .hs-big { font-size: 1.6rem; font-weight: 700; margin: .25rem 0 0; }
.hs .hs-unit { margin: 0 0 .25rem; }
.hs .hs-key { font-size: .85rem; margin: .25rem 0; display: flex; flex-wrap: wrap; gap: .25rem 1rem; align-items: center; }
.hs .hs-live { font-size: .9rem; }
.hs [hidden] { display: none !important; }
`;

const SVGNS = "http://www.w3.org/2000/svg";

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
  const e = document.createElementNS(SVGNS, tag);
  for (const [k, v] of Object.entries(attrs)) e.setAttribute(k, v);
  if (text !== undefined) e.textContent = text;
  return e;
}

const fmt = (v) => Number(v).toFixed(1);

// Scale: 0-100% mapped onto x = X0..X1 inside a 340 x 150 viewBox.
const X0 = 20, X1 = 320;
const xOf = (pct) => X0 + (pct / 100) * (X1 - X0);

function scaleSvg(guess) {
  const s = sv("svg", { viewBox: "0 0 340 150", role: "img", "aria-label": T.scaleCaption });
  s.append(sv("title", {}, T.scaleCaption));
  s.append(sv("desc", {}, T.scaleDesc.replace("{guess}", fmt(guess))));
  const axisY = 70;
  s.append(sv("line", { x1: X0, x2: X1, y1: axisY, y2: axisY, stroke: "#000", "stroke-width": 2 }));
  [0, 50, 100].forEach((t) => {
    s.append(sv("line", { x1: xOf(t), x2: xOf(t), y1: axisY - 5, y2: axisY + 5, stroke: "#000", "stroke-width": 2 }));
    s.append(sv("text", { x: xOf(t), y: axisY + 20, "text-anchor": t === 0 ? "start" : t === 100 ? "end" : "middle", "font-size": 12 }, `${t}%`));
  });
  // Real range band (hatched look via outline; wide enough to see).
  const bx = xOf(99.6), bw = Math.max(xOf(99.9) - xOf(99.6), 3);
  s.append(sv("rect", { x: bx - 1, y: axisY - 12, width: bw + 2, height: 24, fill: "#D55E00", stroke: "#000", "stroke-width": 1.5 }));
  // Labels with leader lines, stacked to avoid overlap.
  s.append(sv("line", { x1: xOf(99.9), x2: xOf(99.9), y1: axisY + 12, y2: 112, stroke: "#000", "stroke-width": 1 }));
  s.append(sv("text", { x: X1, y: 124, "text-anchor": "end", "font-size": 11 }, T.single));
  s.append(sv("line", { x1: xOf(99.6), x2: xOf(99.6), y1: axisY + 12, y2: 132, stroke: "#000", "stroke-width": 1 }));
  s.append(sv("text", { x: X1, y: 144, "text-anchor": "end", "font-size": 11 }, T.larger));
  // Guess marker: triangle above the axis (shape + label, not color alone).
  const gx = xOf(guess);
  s.append(sv("polygon", { points: `${gx - 7},${axisY - 28} ${gx + 7},${axisY - 28} ${gx},${axisY - 14}`, fill: "#0072B2", stroke: "#000", "stroke-width": 1.5 }));
  const anchor = guess < 15 ? "start" : guess > 85 ? "end" : "middle";
  s.append(sv("text", { x: gx, y: axisY - 34, "text-anchor": anchor, "font-size": 12, "font-weight": 700 }, `${T.guessMarker}: ${fmt(guess)}%`));
  return s;
}

// 40 x 25 = 1,000 cells; differing cells at fixed, spread-out positions.
const COLS = 40, ROWS = 25;
const DIFF_POS = [412, 87, 733, 905]; // first one is used for "1 in 1,000"

function gridSvg(n) {
  const cell = 8.5;
  const s = sv("svg", { viewBox: `0 0 ${COLS * cell} ${ROWS * cell}`, role: "img", "aria-label": T.gridDesc.replace("{n}", n) });
  s.append(sv("title", {}, T.gridDesc.replace("{n}", n)));
  const diff = new Set(DIFF_POS.slice(0, n));
  for (let i = 0; i < COLS * ROWS; i++) {
    const cx = (i % COLS) * cell + cell / 2, cy = Math.floor(i / COLS) * cell + cell / 2;
    if (diff.has(i)) {
      s.append(sv("rect", { x: cx - 4, y: cy - 4, width: 8, height: 8, fill: "#D55E00", stroke: "#000", "stroke-width": 1.2 }));
    } else {
      s.append(sv("circle", { cx, cy, r: 1.4, fill: "#6c757d" }));
    }
  }
  return s;
}

export function howSimilar() {
  const id = `hs${++uid}`;
  const state = { guess: 50, which: "single" };
  const root = el("div", { class: "hs", role: "group", "aria-label": T.title });
  root.append(el("style", { text: CSS }));

  // Step 1
  const fs = el("fieldset");
  fs.append(el("legend", { text: T.question }));
  const slider = el("input", { type: "range", id: `${id}-s`, min: 0, max: 100, step: 0.1, value: 50, "aria-label": T.sliderLabel });
  const outp = el("output", { for: `${id}-s`, text: `${fmt(50)}%` });
  const btn = el("button", { type: "button", text: T.reveal });
  fs.append(el("div", { class: "hs-row" }, slider, outp, btn));
  slider.addEventListener("input", () => {
    state.guess = Number(slider.value);
    outp.textContent = `${fmt(state.guess)}%`;
    slider.setAttribute("aria-valuetext", `${fmt(state.guess)} percent`);
  });
  slider.setAttribute("aria-valuetext", "50.0 percent");

  const live = el("p", { class: "hs-live", role: "status", "aria-live": "polite" });
  const step2 = el("div", { hidden: "" });
  const step3 = el("div", { hidden: "" });
  root.append(fs, live, step2, step3);

  // Step 3 skeleton is built once; only the figure changes.
  const calcHead = el("h3", { text: T.calcTitle, style: "font-size:1.1rem;margin:.75rem 0 .25rem" });
  const tg = el("fieldset");
  tg.append(el("legend", { text: T.toggleLegend }));
  const choices = el("div", { class: "hs-choices" });
  [["single", T.optSingle], ["larger", T.optLarger]].forEach(([v, label]) => {
    const input = el("input", { type: "radio", name: `${id}-w`, value: v, id: `${id}-w-${v}` });
    if (v === state.which) input.checked = true;
    input.addEventListener("change", () => { state.which = v; renderCalc(); });
    choices.append(el("label", { for: `${id}-w-${v}` }, input, label));
  });
  tg.append(choices);
  const calcOut = el("div");
  step3.append(calcHead, tg, calcOut);

  function renderCalc() {
    const single = state.which === "single";
    const n = single ? 1 : 4;
    const key = el("p", { class: "hs-key" });
    const sw1 = sv("svg", { width: 14, height: 14, viewBox: "0 0 14 14", "aria-hidden": "true" });
    sw1.append(sv("rect", { x: 2, y: 2, width: 10, height: 10, fill: "#D55E00", stroke: "#000", "stroke-width": 1.5 }));
    const sw2 = sv("svg", { width: 14, height: 14, viewBox: "0 0 14 14", "aria-hidden": "true" });
    sw2.append(sv("circle", { cx: 7, cy: 7, r: 2, fill: "#6c757d" }));
    key.append(el("span", {}, sw1, ` ${T.gridKeyDiff}`), el("span", {}, sw2, ` ${T.gridKeySame}`));
    calcOut.replaceChildren(
      el("p", { class: "hs-big", text: single ? T.bigNumSingle : T.bigNumLarger }),
      el("p", { class: "hs-unit", text: T.bigNumUnit }),
      el("p", { text: single ? T.calcSingle : T.calcLarger }),
      el("p", { class: "hs-cap", text: single ? T.perThousandSingle : T.perThousandLarger }),
      gridSvg(n),
      key,
      el("p", { class: "hs-cap", text: T.gridCaption }),
      el("p", { text: T.takeaway }));
  }

  btn.addEventListener("click", () => {
    const g = state.guess;
    const verdict = (g < 99.6 ? T.below : g > 99.9 ? T.above : T.within).replace("{guess}", fmt(g));
    step2.replaceChildren(
      el("p", { class: "hs-cap", text: T.guessValue.replace("{guess}", fmt(g)) }),
      scaleSvg(g),
      el("p", { class: "hs-cap", text: verdict }),
      el("p", { class: "hs-src", text: T.source }));
    step2.hidden = false;
    step3.hidden = false;
    renderCalc();
    live.textContent = "";
    // Set after a tick so repeated reveals are announced again.
    setTimeout(() => { live.textContent = T.revealed.replace("{verdict}", verdict); }, 50);
  });

  return root;
}
