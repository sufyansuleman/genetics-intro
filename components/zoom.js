// "Zoom into you" seven-level slider. Usage in an OJS cell:
//   import {zoom} from "../components/zoom.js"
//   zoom()
import { strings } from "./strings.js";

const T = strings.zoom;
let uid = 0;

// Okabe-Ito: blue #0072B2, vermillion #D55E00, orange #E69F00, green #009E73, sky #56B4E9, purple #CC79A7.
const CSS = `
.zm { font-family: inherit; max-width: 34rem; margin: 1rem 0; }
.zm fieldset { border: 1px solid #adb5bd; border-radius: 4px; margin: 0 0 .75rem; padding: .5rem .75rem; min-width: 0; }
.zm legend { font-weight: 600; font-size: 1rem; padding: 0 .25rem; width: auto; float: none; margin: 0; }
.zm .zm-row { display: flex; flex-wrap: wrap; align-items: center; gap: .5rem .75rem; }
.zm input[type=range] { flex: 1 1 10rem; min-width: 0; min-height: 2.5rem; accent-color: #0072B2; }
.zm input[type=range]:focus-visible, .zm button:focus-visible { outline: 3px solid #0072B2; outline-offset: 2px; }
.zm output { font-weight: 700; }
.zm button { min-height: 2.5rem; padding: .35rem 1rem; border: 2px solid #000; border-radius: 4px;
  background: #0072B2; color: #fff; font-weight: 700; cursor: pointer; }
.zm button[aria-disabled=true] { background: #e9ecef; color: #495057; border-color: #6c757d; cursor: not-allowed; }
.zm svg { display: block; width: 100%; height: auto; border: 1px solid #adb5bd; border-radius: 4px; background: #fff; }
.zm svg text { fill: #000; font-family: inherit; }
.zm .zm-name { font-size: 1.3rem; font-weight: 700; margin: .5rem 0 0; }
.zm .zm-size { margin: 0 0 .25rem; }
.zm .zm-cmp { font-size: .95rem; margin: 0 0 .25rem; }
.zm [hidden] { display: none !important; }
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

const S = 'stroke="#000" stroke-width="2"';

// Simple schematic drawings, viewBox 0 0 200 140. Shape and text carry meaning, not color alone.
function sineStrand(phase, color) {
  let d = "";
  for (let x = 20; x <= 180; x += 4) {
    const y = 70 + 28 * Math.sin((x - 20) / 160 * 4 * Math.PI + phase);
    d += `${d ? "L" : "M"}${x} ${y.toFixed(1)}`;
  }
  return `<path d="${d}" fill="none" stroke="${color}" stroke-width="4"/>`;
}

export const drawings = [
  // 0 Body
  `<circle cx="100" cy="28" r="14" fill="#E69F00" ${S}/>
   <line x1="100" y1="42" x2="100" y2="92" ${S}/>
   <line x1="100" y1="52" x2="68" y2="78" ${S}/><line x1="100" y1="52" x2="132" y2="78" ${S}/>
   <line x1="100" y1="92" x2="76" y2="128" ${S}/><line x1="100" y1="92" x2="124" y2="128" ${S}/>`,
  // 1 Heart
  `<path d="M100 120 C40 80 40 30 78 30 C92 30 100 40 100 48 C100 40 108 30 122 30 C160 30 160 80 100 120 Z" fill="#D55E00" ${S}/>`,
  // 2 Cell (white blood cell: round cell, lobed nucleus)
  `<circle cx="100" cy="70" r="55" fill="#e6f1f8" ${S}/>
   <path d="M70 60 C70 40 95 42 98 56 C108 44 128 52 120 68 C134 76 122 98 104 90 C96 104 70 98 76 80 C64 78 62 66 70 60 Z" fill="#56B4E9" ${S}/>`,
  // 3 Nucleus
  `<circle cx="100" cy="70" r="55" fill="#56B4E9" ${S}/>
   <path d="M62 60 C80 40 90 80 110 60 S140 50 140 70" fill="none" stroke="#000" stroke-width="3"/>
   <path d="M64 88 C84 70 96 108 118 88 S136 84 138 96" fill="none" stroke="#000" stroke-width="3"/>
   <circle cx="118" cy="52" r="8" fill="#0072B2" ${S}/>`,
  // 4 Chromosome (X shape)
  `<path d="M70 14 C90 14 96 40 100 60 C104 40 110 14 130 14 C142 14 142 34 124 62 C116 74 116 66 124 78 C142 106 142 126 130 126 C110 126 104 100 100 80 C96 100 90 126 70 126 C58 126 58 106 76 78 C84 66 84 74 76 62 C58 34 58 14 70 14 Z" fill="#CC79A7" ${S}/>
   <circle cx="100" cy="70" r="6" fill="#fff" ${S}/>`,
  // 5 DNA double helix
  `${sineStrand(0, "#0072B2")}${sineStrand(Math.PI, "#D55E00")}
   ${[20, 60, 100, 140, 180].map((x) => { const y = 28 * Math.sin((x - 20) / 160 * 4 * Math.PI);
     return `<line x1="${x}" y1="${(70 + y).toFixed(1)}" x2="${x}" y2="${(70 - y).toFixed(1)}" stroke="#000" stroke-width="2"/>`; }).join("")}
   <line x1="196" y1="42" x2="196" y2="98" stroke="#000" stroke-width="2"/>
   <line x1="190" y1="42" x2="200" y2="42" stroke="#000" stroke-width="2"/><line x1="190" y1="98" x2="200" y2="98" stroke="#000" stroke-width="2"/>`,
  // 6 Base pairs
  `${[["A", "T", "#0072B2", "#E69F00"], ["G", "C", "#009E73", "#D55E00"], ["T", "A", "#E69F00", "#0072B2"]].map(([l, r, cl, cr], i) => {
    const y = 22 + i * 40;
    return `<rect x="50" y="${y}" width="30" height="24" fill="${cl}" ${S}/><text x="65" y="${y + 18}" font-size="16" font-weight="700" text-anchor="middle" ${cl === "#0072B2" || cl === "#009E73" ? 'style="fill:#fff"' : ""}>${l}</text>
    <line x1="80" y1="${y + 12}" x2="120" y2="${y + 12}" ${S}/>
    <rect x="120" y="${y}" width="30" height="24" fill="${cr}" ${S}/><text x="135" y="${y + 18}" font-size="16" font-weight="700" text-anchor="middle" ${cr === "#0072B2" || cr === "#009E73" ? 'style="fill:#fff"' : ""}>${r}</text>`; }).join("")}
   <line x1="170" y1="34" x2="170" y2="74" stroke="#000" stroke-width="2"/>
   <line x1="164" y1="34" x2="176" y2="34" stroke="#000" stroke-width="2"/><line x1="164" y1="74" x2="176" y2="74" stroke="#000" stroke-width="2"/>`,
];

export function zoom() {
  const id = `zm${++uid}`;
  const N = T.levels.length;
  let idx = 0;
  const root = el("div", { class: "zm", role: "group", "aria-label": T.title });
  root.append(el("style", { text: CSS }));

  const fs = el("fieldset");
  fs.append(el("legend", { text: T.legend }));
  const prev = el("button", { type: "button", text: T.prev, "aria-label": T.prevLabel });
  const next = el("button", { type: "button", text: T.next, "aria-label": T.nextLabel });
  const slider = el("input", { type: "range", id: `${id}-s`, min: 1, max: N, step: 1, value: 1, "aria-label": T.sliderLabel });
  const outp = el("output", { for: `${id}-s` });
  fs.append(el("div", { class: "zm-row" }, prev, slider, next), el("div", { class: "zm-row" }, outp));

  const svg = document.createElementNS(SVGNS, "svg");
  svg.setAttribute("viewBox", "0 0 200 140");
  svg.setAttribute("role", "img");
  const name = el("p", { class: "zm-name" });
  const size = el("p", { class: "zm-size" });
  const cmp = el("p", { class: "zm-cmp" });
  const live = el("p", { class: "zm-live", role: "status", "aria-live": "polite", style: "position:absolute;left:-9999px" });
  root.append(fs, svg, name, size, cmp, live);

  function render() {
    const L = T.levels[idx];
    const pos = T.position.replace("{n}", idx + 1).replace("{total}", N).replace("{name}", L.name);
    svg.innerHTML = `<title>${L.name}</title>${drawings[idx]}`;
    svg.setAttribute("aria-label", T.drawingLabel.replace("{name}", L.name).replace("{alt}", L.alt));
    name.textContent = L.name;
    size.textContent = L.size;
    cmp.textContent = L.comparison;
    outp.textContent = pos;
    slider.value = idx + 1;
    slider.setAttribute("aria-valuetext", pos);
    prev.setAttribute("aria-disabled", String(idx === 0));
    next.setAttribute("aria-disabled", String(idx === N - 1));
    live.textContent = "";
    setTimeout(() => { live.textContent = `${pos}. ${L.size}. ${L.comparison}`; }, 50);
  }
  const go = (i) => { idx = Math.min(N - 1, Math.max(0, i)); render(); };
  slider.addEventListener("input", () => go(Number(slider.value) - 1));
  prev.addEventListener("click", () => go(idx - 1));
  next.addEventListener("click", () => go(idx + 1));
  render();
  return root;
}
