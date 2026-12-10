// Variant detective: five cases, five pieces of evidence each, then pick one of five classification tiers.
// Not scored. The case text lives in strings.js (strings.variantDetective.cases); data/variant-cases.json holds
// the same cases as the data source. Usage in an OJS cell:
//   import {variantDetective} from "../components/variant-detective.js"
//   variantDetective()
import { strings } from "./strings.js";

const T = strings.variantDetective;
let uid = 0;

const CSS = `
.vd { font-family: inherit; max-width: 42rem; margin: 1rem 0; }
.vd button { font: inherit; color: #000; cursor: pointer; border: 2px solid #6c757d; border-radius: 4px;
  background: #f1f3f5; min-height: 2.75rem; padding: .4rem .7rem; }
.vd button:focus-visible { outline: 3px solid #E69F00; outline-offset: 2px; }
.vd button:disabled { opacity: .5; cursor: default; }
.vd details { margin: 0 0 .75rem; }
.vd summary { cursor: pointer; font-weight: 600; min-height: 2.75rem; display: flex; align-items: center; }
.vd summary:focus-visible { outline: 3px solid #E69F00; outline-offset: 2px; }
.vd details ul { margin: 0; padding-left: 1.2rem; }
.vd .vd-nav { display: flex; flex-wrap: wrap; gap: .5rem; align-items: center; margin: 0 0 .75rem; }
.vd .vd-steps { display: flex; flex-wrap: wrap; gap: .4rem; flex: 1 1 auto; }
.vd .vd-step { min-width: 2.75rem; font-weight: 700; }
.vd .vd-step[aria-current="step"] { border-color: #0072B2; background: #e6f1f8; box-shadow: inset 0 0 0 2px #0072B2; }
.vd .vd-banner { display: inline-block; font-weight: 700; font-size: .95rem; padding: .15rem .6rem; border-radius: 4px; margin: 0 0 .5rem; }
.vd .vd-banner[data-real="1"] { border: 2px solid #009E73; background: #e8f6f1; }
.vd .vd-banner[data-real="0"] { border: 2px dashed #D55E00; background: #fdf0e8; }
.vd .vd-card { border: 1px solid #adb5bd; border-radius: 4px; padding: .5rem .75rem; margin: 0 0 .75rem; background: #fff; }
.vd .vd-card p { margin: .15rem 0; }
.vd code { font-size: .95em; overflow-wrap: anywhere; }
.vd fieldset { border: 1px solid #adb5bd; border-radius: 4px; margin: 0 0 .75rem; padding: .5rem .75rem; min-width: 0; }
.vd legend { font-weight: 600; font-size: 1rem; padding: 0 .25rem; width: auto; float: none; margin: 0; }
.vd .vd-ev { display: flex; flex-direction: column; gap: .5rem; }
.vd .vd-chip { border: 2px solid #6c757d; border-radius: 4px; background: #fff; }
.vd .vd-chip[data-open="1"] { border-color: #0072B2; }
.vd .vd-chip button { width: 100%; text-align: left; border: 0; border-radius: 2px; background: transparent; font-weight: 700;
  display: flex; justify-content: space-between; gap: .5rem; }
.vd .vd-chip .vd-body { margin: 0; padding: 0 .7rem .5rem; }
.vd .vd-chip .vd-body[hidden] { display: none; }
.vd .vd-tiers { display: flex; flex-direction: column; gap: .5rem; }
.vd .vd-tier { text-align: left; width: 100%; }
.vd .vd-tier[aria-pressed="true"] { border-color: #0072B2; background: #e6f1f8; font-weight: 700; box-shadow: inset 0 0 0 2px #0072B2; }
.vd .vd-live { font-size: .95rem; min-height: 4.5em; margin: .5rem 0; padding: .4rem .7rem; border-left: 4px solid #6c757d; }
.vd .vd-live[data-ok="1"] { border-left-color: #009E73; }
.vd .vd-live[data-ok="0"] { border-left-color: #D55E00; border-left-style: dashed; }
.vd .vd-note { font-size: .85rem; }
@media (max-width: 400px) { .vd fieldset { padding: .4rem .5rem; } .vd .vd-nav > button { flex: 1 1 auto; } }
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
const tierLabel = (tid) => T.tiers.find((t) => t.id === tid).label;

export function variantDetective() {
  const id = `vd${++uid}`;
  const cases = T.cases;
  const n = cases.length, nev = T.evidenceLabels.length;
  const state = { i: 0, open: cases.map(() => new Set()), pick: cases.map(() => -1) };
  const root = el("div", { class: "vd", role: "group", "aria-label": T.title });

  const prev = el("button", { type: "button", text: T.prev });
  const next = el("button", { type: "button", text: T.next });
  const steps = el("div", { class: "vd-steps", role: "group", "aria-label": T.casesLabel });
  const stepBtns = cases.map((c, k) => {
    const b = el("button", { type: "button", class: "vd-step", text: String(k + 1), "aria-label": fmt(T.caseButton, { n: k + 1, name: c.name }) });
    b.addEventListener("click", () => go(k));
    return b;
  });
  steps.append(...stepBtns);
  prev.addEventListener("click", () => go(state.i - 1));
  next.addEventListener("click", () => go(state.i + 1));
  const nav = el("div", { class: "vd-nav" }, prev, steps, next);

  const defs = el("details", {}, el("summary", { text: T.tiersSummary }), el("ul", {}, ...T.tierDefs.map((t) => el("li", { text: t }))));
  const banner = el("p", { class: "vd-banner" });
  const card = el("div", { class: "vd-card" });
  const evBox = el("div", { class: "vd-ev" });
  const evSet = el("fieldset", {}, el("legend", { text: T.evidenceLegend }), evBox);
  const tierBox = el("div", { class: "vd-tiers" });
  const tierSet = el("fieldset", {}, el("legend", { text: T.tierLegend }), tierBox);
  // One persistent live region, updated in place.
  const live = el("p", { class: "vd-live", role: "status", "aria-live": "polite" });
  root.append(el("style", { text: CSS }), el("p", { text: T.intro }), defs, nav, banner, card, evSet, tierSet, live,
    el("p", { class: "vd-note", text: T.note }));

  const setLive = (text, ok = "") => { live.textContent = text; live.dataset.ok = ok; };
  const seenText = () => fmt(T.seen, { k: state.open[state.i].size, total: nev });

  function go(k) {
    state.i = Math.max(0, Math.min(n - 1, k));
    render();
    const c = cases[state.i];
    setLive(fmt(T.liveCase, { n: state.i + 1, total: n, name: c.name, banner: c.real ? T.realBanner : T.fictionBanner }) + " " + seenText());
  }

  function toggle(e, btn) {
    const open = state.open[state.i];
    const was = open.has(e);
    if (was) open.delete(e); else open.add(e);
    render();
    const label = T.evidenceLabels[e];
    setLive(was ? fmt(T.liveHide, { label }) : fmt(T.liveShow, { label, text: cases[state.i].evidence[e] }));
    evBox.children[e].querySelector("button").focus();
  }

  function pick(t, btn) {
    state.pick[state.i] = t;
    render();
    tierBox.children[t].focus();
    const c = cases[state.i], tid = T.tiers[t].id, label = T.tiers[t].label;
    if (tid === c.answer) {
      const carried = c.carried.length ? `${T.carriedPrefix} ${c.carried.map((e) => T.evidenceLabels[e]).join(", ")}.` : T.noneCarried;
      setLive(`${fmt(T.correct, { tier: label })} ${carried} ${T.whyPrefix} ${c.key}`, "1");
    } else {
      setLive(fmt(T.wrong, { tier: label, seen: seenText() }), "0");
    }
  }

  function render() {
    const c = cases[state.i], open = state.open[state.i];
    prev.disabled = state.i === 0;
    next.disabled = state.i === n - 1;
    stepBtns.forEach((b, k) => { if (k === state.i) b.setAttribute("aria-current", "step"); else b.removeAttribute("aria-current"); });
    banner.textContent = c.real ? T.realBanner : T.fictionBanner;
    banner.dataset.real = c.real ? "1" : "0";
    const gene = el("i", { text: c.gene });
    card.replaceChildren(
      el("p", { text: `${fmt(T.caseStep, { n: state.i + 1, total: n, name: c.name })}` }),
      el("p", {}, `${T.geneLabel}: `, gene),
      el("p", {}, `${T.variantLabel}: `, c.variant.includes(".") && c.real ? el("code", { text: c.variant }) : c.variant),
      el("p", { text: `${T.personLabel}: ${c.name} (${c.detail})` }));
    evBox.replaceChildren(...T.evidenceLabels.map((label, e) => {
      const isOpen = open.has(e);
      const b = el("button", { type: "button", "aria-expanded": String(isOpen), "aria-controls": `${id}-e${e}` },
        el("span", { text: label }), el("span", { text: isOpen ? T.hide : T.show }));
      b.addEventListener("click", () => toggle(e, b));
      const body = el("p", { class: "vd-body", id: `${id}-e${e}`, text: c.evidence[e] });
      if (!isOpen) body.hidden = true;
      return el("div", { class: "vd-chip", "data-open": isOpen ? "1" : "0" }, b, body);
    }));
    const p = state.pick[state.i];
    tierBox.replaceChildren(...T.tiers.map((t, k) => {
      const b = el("button", { type: "button", class: "vd-tier", "aria-pressed": String(k === p), text: t.label });
      b.addEventListener("click", () => pick(k, b));
      return b;
    }));
  }

  render();
  setLive(`${T.pickPrompt} ${seenText()}`);
  return root;
}
