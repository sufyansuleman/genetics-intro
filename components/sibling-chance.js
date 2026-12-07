// "The healthy sibling's chances" step-through. Usage in an OJS cell:
//   import {siblingChance} from "../components/sibling-chance.js"
//   siblingChance()
import { strings } from "./strings.js";

const T = strings.siblingChance;
const GENES = ["BB", "Bb", "Bb", "bb"];   // Punnett order: row 1 (B), row 2 (b)
const TOTAL = 3;

const CSS = `
.sc { font-family: inherit; max-width: 34rem; margin: 1rem 0; }
.sc .sc-btns { display: flex; flex-wrap: wrap; align-items: center; gap: .5rem; margin: .25rem 0 .5rem; }
.sc button { font: inherit; font-weight: 700; min-height: 2.5rem; padding: .35rem 1rem; border: 2px solid #000;
  border-radius: 4px; background: #0072B2; color: #fff; cursor: pointer; }
.sc button.sc-back { background: #fff; color: #000; }
.sc button:disabled { opacity: .45; cursor: default; }
.sc button:focus-visible { outline: 3px solid #E69F00; outline-offset: 2px; }
.sc .sc-step { font-size: .9rem; font-weight: 600; margin-left: auto; }
.sc table { border-collapse: separate; border-spacing: 4px; width: 100%; table-layout: fixed; margin: .5rem 0; }
.sc caption { caption-side: top; text-align: left; font-size: .9rem; padding-bottom: .25rem; color: inherit; }
.sc th { font-weight: 700; text-align: center; padding: .25rem; }
.sc td { text-align: center; padding: .5rem .2rem; border: 2px solid #000; border-radius: 3px; background: #fff; color: #000; }
.sc td .sc-g { display: block; font-weight: 700; font-size: 1.25rem; }
.sc td .sc-t { display: inline-block; font-size: .8rem; background: #fff; color: #000; padding: 0 .3rem; border-radius: 2px; margin-top: .15rem; }
.sc td.sc-out { background: #e3e3e3; color: #555; border-style: dashed; }
.sc td.sc-out .sc-g { text-decoration: line-through; text-decoration-thickness: 3px; }
.sc td.sc-hi { background: #cfe3f1; border-color: #0072B2; border-width: 4px; padding: calc(.5rem - 2px) calc(.2rem - 2px); }
.sc .sc-live { font-size: .95rem; font-weight: 600; min-height: 3.2em; }
.sc .sc-answer { font-size: 1.1rem; font-weight: 700; color: #004a73; margin: .25rem 0; }
@media (max-width: 400px) { .sc td .sc-g { font-size: 1.1rem; } }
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

export function siblingChance() {
  let step = 1;
  const root = el("div", { class: "sc", role: "group", "aria-label": T.title });
  root.append(el("style", { text: CSS }));

  const back = el("button", { type: "button", class: "sc-back", text: T.back });
  const next = el("button", { type: "button", text: T.next });
  const stepLabel = el("span", { class: "sc-step" });
  const out = el("div");
  const answer = el("p", { class: "sc-answer" });
  const live = el("p", { class: "sc-live", role: "status", "aria-live": "polite" });
  root.append(el("div", { class: "sc-btns" }, back, next, stepLabel), out, answer, live);

  back.addEventListener("click", () => { if (step > 1) { step--; render(); } });
  next.addEventListener("click", () => { if (step < TOTAL) { step++; render(); } });

  function render() {
    const table = el("table");
    table.append(el("caption", { text: T.gridCaption }));
    const head = el("tr", {}, el("td", { "aria-hidden": "true", style: "border:0;background:none" }));
    ["B", "b"].forEach((a) => head.append(el("th", { scope: "col", text: a, "aria-label": `${T.parentTop}: ${a}` })));
    table.append(head);
    let idx = 0;
    ["B", "b"].forEach((a) => {
      const tr = el("tr", {}, el("th", { scope: "row", text: a, "aria-label": `${T.parentSide}: ${a}` }));
      for (let c = 0; c < 2; c++) {
        const g = GENES[idx++];
        let cls = "", tag = "";
        if (g === "bb") {
          if (step >= 2) { cls = "sc-out"; tag = T.tagRuledOut; } else tag = T.tagAffected;
        } else if (step === 3) {
          if (g === "Bb") { cls = "sc-hi"; tag = T.tagCarrier; } else tag = T.tagNotCarrier;
        }
        const td = el("td", { class: cls }, el("span", { class: "sc-g", text: g }));
        if (tag) td.append(el("span", { class: "sc-t", text: tag }));
        tr.append(td);
      }
      table.append(tr);
    });
    out.replaceChildren(table);
    stepLabel.textContent = T.stepOf.replace("{n}", step).replace("{total}", TOTAL);
    back.disabled = step === 1;
    next.disabled = step === TOTAL;
    answer.textContent = step === TOTAL ? T.answer : "";
    live.textContent = T.steps[step - 1];
  }

  render();
  return root;
}
