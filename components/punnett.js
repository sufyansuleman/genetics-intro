// Punnett square builder. Usage in an OJS cell:
//   import {punnett} from "../components/punnett.js"
//   punnett()
import { strings } from "./strings.js";

const T = strings.punnett;
const GENOTYPES = ["AA", "Aa", "aa"];
let uid = 0;

const CSS = `
.pn { font-family: inherit; max-width: 34rem; margin: 1rem 0; }
.pn fieldset { border: 1px solid #adb5bd; border-radius: 4px; margin: 0 0 .75rem; padding: .5rem .75rem; }
.pn legend { font-weight: 600; font-size: 1rem; padding: 0 .25rem; width: auto; float: none; margin: 0; }
.pn .pn-choices { display: flex; flex-wrap: wrap; gap: .5rem; }
.pn .pn-choices label { display: inline-flex; align-items: center; gap: .35rem; padding: .35rem .7rem;
  border: 2px solid #6c757d; border-radius: 4px; cursor: pointer; min-height: 2.5rem; }
.pn .pn-choices input { margin: 0; }
.pn .pn-choices label:has(input:checked) { border-color: #0072B2; background: #e6f1f8; font-weight: 700; }
.pn .pn-choices label:has(input:focus-visible) { outline: 3px solid #0072B2; outline-offset: 2px; }
.pn table { border-collapse: separate; border-spacing: 4px; width: 100%; table-layout: fixed; margin: .5rem 0; }
.pn caption { caption-side: top; text-align: left; font-size: .9rem; padding-bottom: .25rem; color: inherit; }
.pn th { font-weight: 700; text-align: center; padding: .25rem; }
.pn td { text-align: center; padding: .4rem .2rem; border: 2px solid #000; border-radius: 3px; }
.pn td .pn-g { display: block; font-weight: 700; font-size: 1.15rem; }
.pn td .pn-p { display: inline-block; font-size: .75rem; background: #fff; color: #000; padding: 0 .3rem; border-radius: 2px; margin-top: .15rem; }
.pn td.pn-dom { background: #cfe3f1; color: #000; }
.pn td.pn-rec { background: repeating-linear-gradient(45deg, #f4d3bd, #f4d3bd 6px, #fff 6px, #fff 10px); color: #000; }
.pn dl { margin: .5rem 0; display: grid; grid-template-columns: max-content 1fr; gap: .15rem .75rem; }
.pn dt { font-weight: 600; } .pn dd { margin: 0; }
.pn .pn-key { font-size: .85rem; margin: .25rem 0; }
.pn .pn-sw { display: inline-block; width: 1.1em; height: 1.1em; border: 2px solid #000; vertical-align: -.2em; margin-right: .25em; }
.pn .pn-sw.pn-dom { background: #cfe3f1; }
.pn .pn-sw.pn-rec { background: repeating-linear-gradient(45deg, #f4d3bd, #f4d3bd 3px, #fff 3px, #fff 5px); }
.pn .pn-live { font-size: .9rem; }
@media (max-width: 400px) { .pn td .pn-g { font-size: 1rem; } .pn fieldset { padding: .4rem .5rem; } }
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

const alleles = (g) => g.split("");
const sortGeno = (g) => (g === "aA" ? "Aa" : g);
const isRecessive = (g) => g === "aa";

function ratioText(counts, order, label) {
  return order.filter((k) => counts[k]).map((k) => `${counts[k]} ${label(k)}`).join(" : ");
}

export function punnett(opts = {}) {
  const id = `pn${++uid}`;
  const state = { p1: opts.p1 ?? "Aa", p2: opts.p2 ?? "Aa" };
  const root = el("div", { class: "pn", role: "group", "aria-label": T.title });
  root.append(el("style", { text: CSS }));

  function chooser(key, who) {
    const fs = el("fieldset");
    fs.append(el("legend", { text: who }));
    const wrap = el("div", { class: "pn-choices" });
    GENOTYPES.forEach((g) => {
      const input = el("input", { type: "radio", name: `${id}-${key}`, value: g, id: `${id}-${key}-${g}` });
      if (state[key] === g) input.checked = true;
      input.addEventListener("change", () => { state[key] = g; render(); });
      wrap.append(el("label", { for: `${id}-${key}-${g}` }, input, T.genotypes[g]));
    });
    fs.append(wrap);
    return fs;
  }

  const out = el("div");
  root.append(chooser("p1", T.parent1), chooser("p2", T.parent2), out);

  function render() {
    const g1 = alleles(state.p1), g2 = alleles(state.p2);
    const cells = [];
    const geno = {}, pheno = { dom: 0, rec: 0 };
    for (const a of g1) for (const b of g2) {
      const g = sortGeno(a + b);
      cells.push(g);
      geno[g] = (geno[g] || 0) + 1;
      pheno[isRecessive(g) ? "rec" : "dom"]++;
    }

    const table = el("table");
    table.append(el("caption", { text: T.gridCaption }));
    const head = el("tr", {}, el("td", { "aria-hidden": "true", style: "border:0;background:none" }));
    g2.forEach((a) => head.append(el("th", { scope: "col", text: a, "aria-label": `${T.parent2}, ${T.gametes}: ${a}` })));
    table.append(head);
    let idx = 0;
    g1.forEach((a) => {
      const tr = el("tr", {}, el("th", { scope: "row", text: a, "aria-label": `${T.parent1}, ${T.gametes}: ${a}` }));
      g2.forEach(() => {
        const g = cells[idx++];
        const rec = isRecessive(g);
        tr.append(el("td", { class: rec ? "pn-rec" : "pn-dom" },
          el("span", { class: "pn-g", text: g }),
          el("span", { class: "pn-p", text: rec ? T.recessiveShort : T.dominantShort })));
      });
      table.append(tr);
    });

    const gRatio = ratioText(geno, ["AA", "Aa", "aa"], (k) => k);
    const pRatio = ratioText(pheno, ["dom", "rec"], (k) => (k === "dom" ? T.dominantShort : T.recessiveShort).toLowerCase());
    const pct = (pheno.rec / 4) * 100;

    const dl = el("dl", {},
      el("dt", { text: T.genotypeRatio }), el("dd", { text: gRatio }),
      el("dt", { text: T.phenotypeRatio }), el("dd", { text: pRatio }));
    const key = el("p", { class: "pn-key" },
      el("span", { class: "pn-sw pn-dom" }), `${T.dominantPhenotype}   `,
      el("span", { class: "pn-sw pn-rec" }), T.recessivePhenotype);
    const live = el("p", { class: "pn-live", role: "status", "aria-live": "polite" },
      T.describe.replace("{p1}", state.p1).replace("{p2}", state.p2).replace("{cells}", cells.join(", ")) + " " +
      T.chance.replace("{pct}", pct));
    out.replaceChildren(table, dl, key, el("p", { class: "pn-key", text: T.alleleNote }), live);
  }

  render();
  return root;
}
