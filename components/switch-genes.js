// "Which genes are switched on?" cell-type selector. Usage in an OJS cell:
//   import {switchGenes} from "../components/switch-genes.js"
//   switchGenes()
import { strings } from "./strings.js";

const T = strings.switchGenes;
let uid = 0;

const GENES = ["HBB", "INS", "RHO", "MYH7", "ACTB"];
const ON = { rbc: ["HBB", "ACTB"], beta: ["INS", "ACTB"], rod: ["RHO", "ACTB"], heart: ["MYH7", "ACTB"] };
const fmt = (s, o) => s.replace(/\{(\w+)\}/g, (_, k) => o[k]);

// Okabe-Ito: blue #0072B2.
const CSS = `
.sg { font-family: inherit; max-width: 36rem; margin: 1rem 0; position: relative; }
.sg fieldset { border: 1px solid #adb5bd; border-radius: 4px; margin: 0 0 .75rem; padding: .5rem .75rem; min-width: 0; }
.sg legend { font-weight: 600; font-size: 1rem; padding: 0 .25rem; width: auto; float: none; margin: 0; }
.sg label { display: flex; align-items: center; gap: .5rem; min-height: 2.5rem; padding: .1rem .25rem; cursor: pointer; }
.sg input[type=radio] { width: 1.3rem; height: 1.3rem; accent-color: #0072B2; flex: none; }
.sg input[type=radio]:focus-visible { outline: 3px solid #0072B2; outline-offset: 2px; }
.sg ul { list-style: none; display: flex; flex-wrap: wrap; gap: .5rem; padding: 0; margin: .5rem 0; }
.sg li { flex: 1 1 6rem; min-width: 5.5rem; display: flex; flex-direction: column; align-items: center; padding: .5rem .25rem; border-radius: 6px; text-align: center; }
.sg li.sg-on { background: #0072B2; color: #fff; border: 4px solid #000; font-weight: 700; }
.sg li.sg-off { background: #fff; color: #000; border: 1px solid #495057; }
.sg .sg-sym { font-size: 1.2rem; font-style: italic; }
.sg .sg-st { font-size: .95rem; font-weight: 700; text-transform: uppercase; letter-spacing: .05em; }
.sg .sg-d { font-size: .8rem; }
.sg .sg-note { font-weight: 600; margin: .25rem 0; }
.sg .sg-key { font-size: .85rem; margin: .25rem 0; }
.sg .sg-sr { position: absolute; left: -9999px; }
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

export function switchGenes() {
  const id = `sg${++uid}`;
  const root = el("div", { class: "sg", role: "group", "aria-label": T.title });
  root.append(el("style", { text: CSS }));

  const fs = el("fieldset");
  fs.append(el("legend", { text: T.legend }));
  const radios = Object.keys(T.cells).map((k, i) => {
    const r = el("input", { type: "radio", name: `${id}-cell`, id: `${id}-${k}`, value: k });
    if (i === 0) r.checked = true;
    r.addEventListener("change", () => { if (r.checked) render(k, true); });
    fs.append(el("label", { for: `${id}-${k}` }, r, el("span", { text: T.cells[k] })));
    return r;
  });

  const panel = el("ul", { role: "list" });
  const live = el("p", { class: "sg-sr", role: "status", "aria-live": "polite" });
  root.append(fs, panel, el("p", { class: "sg-note", text: T.note }), el("p", { class: "sg-key", text: T.key }), live);

  function render(cell, announce) {
    const on = ON[cell];
    panel.setAttribute("aria-label", fmt(T.panelLabel, { cell: T.cells[cell] }));
    panel.replaceChildren();
    GENES.forEach((g) => {
      const isOn = on.includes(g);
      const state = isOn ? T.on : T.off;
      const li = el("li", { class: isOn ? "sg-on" : "sg-off", "aria-label": fmt(T.geneState, { gene: g, desc: T.genes[g], state }) });
      const inner = [el("span", { class: "sg-sym", "aria-hidden": "true", text: g }), el("span", { class: "sg-st", "aria-hidden": "true", text: state }), el("span", { class: "sg-d", "aria-hidden": "true", text: T.genes[g] })];
      li.append(...inner);
      panel.append(li);
    });
    if (announce) {
      const msg = fmt(T.announce, { cell: T.cells[cell], genes: on.join(", "), others: GENES.filter((g) => !on.includes(g)).join(", ") });
      live.textContent = "";
      setTimeout(() => { live.textContent = msg; }, 50);
    }
  }
  render("rbc", false);
  return root;
}
