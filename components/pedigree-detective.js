// Pedigree detective: five puzzles, pick the inheritance pattern. Usage in an OJS cell:
//   import {pedigreeDetective} from "../components/pedigree-detective.js"
//   pedigreeDetective()
import { strings } from "./strings.js";
import { pedigreeSvg, wrapSvg } from "./pedigree-draw.js";

const T = strings.pedigreeDetective;
const OPTIONS = ["ar", "ad", "xlr"];
let uid = 0;

// Compact person builder: [id, sex, gen, x, affected, parents, partner, consanguineous]
const P = (id, sex, gen, x, affected = false, parents = null, partner = null, consanguineous = false) =>
  ({ id, sex, gen, x, affected, ...(parents ? { parents } : {}), ...(partner ? { partner } : {}), ...(consanguineous ? { consanguineous } : {}) });

// x is in slot units; gen is 0-based. Puzzle order and answers match strings.pedigreeDetective.puzzles.
export const PUZZLES = [
  { answer: "ar", people: [
    P("a1", "m", 0, 1, false, null, "a2"), P("a2", "f", 0, 2),
    P("b1", "m", 1, 0, false, ["a1", "a2"]), P("b2", "f", 1, 1, true, ["a1", "a2"]),
    P("b3", "f", 1, 2, false, ["a1", "a2"]), P("b4", "m", 1, 3, false, ["a1", "a2"])] },
  { answer: "ad", people: [
    P("a1", "m", 0, 0.5, true, null, "a2"), P("a2", "f", 0, 1.5),
    P("b1", "m", 1, 0, false, ["a1", "a2"]), P("b2", "f", 1, 2, true, ["a1", "a2"], "b3"), P("b3", "m", 1, 3),
    P("c1", "m", 2, 1.5, true, ["b2", "b3"]), P("c2", "f", 2, 2.5, true, ["b2", "b3"]), P("c3", "f", 2, 3.5, false, ["b2", "b3"])] },
  { answer: "xlr", people: [
    P("a1", "m", 0, 0.5, true, null, "a2"), P("a2", "f", 0, 1.5),
    P("b1", "m", 1, 0, false, ["a1", "a2"]), P("b2", "f", 1, 2, false, ["a1", "a2"], "b3"), P("b3", "m", 1, 3),
    P("c1", "m", 2, 0.5, true, ["b2", "b3"]), P("c2", "f", 2, 1.5, false, ["b2", "b3"]), P("c3", "m", 2, 2.5, true, ["b2", "b3"]),
    P("c4", "f", 2, 3.5, false, ["b2", "b3"]), P("c5", "m", 2, 4.5, false, ["b2", "b3"])] },
  { answer: "ad", people: [
    P("a1", "m", 0, 2.5, true, null, "a2"), P("a2", "f", 0, 3.5),
    P("b1", "f", 1, 1, false, null, "b2"), P("b2", "m", 1, 2, true, ["a1", "a2"]), P("b3", "f", 1, 4, false, ["a1", "a2"]),
    P("c1", "m", 2, 0.5, true, ["b1", "b2"]), P("c2", "m", 2, 1.5, true, ["b1", "b2"]), P("c3", "f", 2, 2.5, false, ["b1", "b2"])] },
  { answer: "ar", people: [
    P("a1", "m", 0, 1, false, null, "a2"), P("a2", "f", 0, 2),
    P("b1", "f", 1, 0, false, null, "b2"), P("b2", "m", 1, 1, false, ["a1", "a2"]),
    P("b3", "f", 1, 2, false, ["a1", "a2"], "b4"), P("b4", "m", 1, 3),
    P("c1", "m", 2, 1, false, ["b1", "b2"], "c2", true), P("c2", "f", 2, 2, false, ["b3", "b4"]),
    P("d1", "m", 3, 0.5, true, ["c1", "c2"]), P("d2", "f", 3, 1.5, true, ["c1", "c2"]), P("d3", "m", 3, 2.5, false, ["c1", "c2"])] },
];

const CSS = `
.pd { font-family: inherit; max-width: 34rem; margin: 1rem 0; }
.pd .pd-nav { display: flex; flex-wrap: wrap; align-items: center; gap: .5rem; margin: .25rem 0 .5rem; }
.pd button { font: inherit; font-weight: 700; min-height: 2.5rem; padding: .35rem 1rem; border: 2px solid #000;
  border-radius: 4px; background: #fff; color: #000; cursor: pointer; }
.pd button:disabled { opacity: .45; cursor: default; }
.pd button:focus-visible { outline: 3px solid #E69F00; outline-offset: 2px; }
.pd .pd-count { font-size: .9rem; font-weight: 600; margin-left: auto; }
.pd .pd-chart { border: 1px solid #adb5bd; border-radius: 4px; padding: .25rem; background: #fff; }
.pd .pd-chart svg { display: block; margin: 0 auto; }
.pd .pd-chart svg text { fill: #000; }
.pd .pd-key { font-size: .85rem; margin: .25rem 0; }
.pd .pd-prompt { font-weight: 600; margin: .5rem 0 .25rem; }
.pd .pd-opts { display: flex; flex-wrap: wrap; gap: .5rem; }
.pd .pd-opts button[aria-pressed="true"] { border-color: #0072B2; background: #e6f1f8; box-shadow: inset 0 0 0 2px #0072B2; }
.pd .pd-live { font-size: .95rem; min-height: 4.5em; margin: .5rem 0; }
.pd .pd-live strong { font-weight: 700; }
@media (max-width: 400px) { .pd .pd-opts button { flex: 1 1 100%; } }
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

export function pedigreeDetective() {
  const id = `pd${++uid}`;
  let cur = 0;
  const picked = PUZZLES.map(() => null);
  const root = el("div", { class: "pd", role: "group", "aria-label": T.title });
  root.append(el("style", { text: CSS }));

  const prev = el("button", { type: "button", text: T.previous });
  const next = el("button", { type: "button", text: T.next });
  const count = el("span", { class: "pd-count" });
  const chart = el("div", { class: "pd-chart" });
  const opts = el("div", { class: "pd-opts", role: "group", "aria-labelledby": `${id}-q` });
  const live = el("p", { class: "pd-live", role: "status", "aria-live": "polite" });
  root.append(
    el("div", { class: "pd-nav" }, prev, next, count), chart,
    el("p", { class: "pd-key", text: T.key }),
    el("p", { class: "pd-prompt", id: `${id}-q`, text: T.prompt }), opts, live);

  OPTIONS.forEach((k) => {
    const b = el("button", { type: "button", "aria-pressed": "false", "data-k": k, text: T.options[k] });
    b.addEventListener("click", () => { picked[cur] = k; render(); });
    opts.append(b);
  });
  prev.addEventListener("click", () => { if (cur > 0) { cur--; render(); } });
  next.addEventListener("click", () => { if (cur < PUZZLES.length - 1) { cur++; render(); } });

  function render() {
    const pz = PUZZLES[cur], txt = T.puzzles[cur];
    const d = pedigreeSvg(pz.people, { size: 32, unit: 60, left: 36, fontSize: 16, pitch: 84 });
    chart.innerHTML = wrapSvg(d.body, d.width, d.height, { title: `${T.title}, ${T.puzzleOf.replace("{n}", cur + 1).replace("{total}", PUZZLES.length)}`, desc: txt.alt, maxWidth: Math.round(d.width * 1.2) });
    count.textContent = T.puzzleOf.replace("{n}", cur + 1).replace("{total}", PUZZLES.length);
    prev.disabled = cur === 0;
    next.disabled = cur === PUZZLES.length - 1;
    opts.querySelectorAll("button").forEach((b) => b.setAttribute("aria-pressed", String(picked[cur] === b.dataset.k)));
    const k = picked[cur];
    live.replaceChildren();
    if (k) {
      const ok = k === pz.answer;
      live.append(el("strong", { text: `${T.options[k]}: ` }), (ok ? "" : T.incorrect + " ") + txt.feedback[k]);
    } else live.textContent = T.choose;
  }

  render();
  return root;
}
