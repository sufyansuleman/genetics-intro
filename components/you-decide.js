// Four ungraded decision scenarios with arguments for and concerns about each choice. Usage in an OJS cell:
//   import {youDecide} from "../components/you-decide.js"
//   youDecide()
import { strings } from "./strings.js";

const T = strings.youDecide;
let uid = 0;

const CSS = `
.yd { font-family: inherit; max-width: 40rem; margin: 1rem 0; }
.yd button { font: inherit; color: #000; cursor: pointer; border: 2px solid #6c757d; border-radius: 4px;
  background: #f1f3f5; min-height: 2.75rem; padding: .4rem .7rem; }
.yd button:focus-visible { outline: 3px solid #0072B2; outline-offset: 2px; }
.yd button:disabled { opacity: .5; cursor: default; }
.yd .yd-nav { display: flex; flex-wrap: wrap; gap: .5rem; align-items: center; margin: 0 0 .75rem; }
.yd .yd-steps { display: flex; flex-wrap: wrap; gap: .4rem; flex: 1 1 auto; }
.yd .yd-step { min-width: 2.75rem; font-weight: 700; }
.yd .yd-step[aria-current="step"] { border-color: #0072B2; background: #e6f1f8; }
.yd .yd-step .yd-mark { font-size: .85rem; font-weight: 400; }
.yd h3 { font-size: 1.15rem; margin: .5rem 0 .25rem; }
.yd .yd-sit { margin: 0 0 .75rem; }
.yd fieldset { border: 1px solid #adb5bd; border-radius: 4px; margin: 0 0 .75rem; padding: .5rem .75rem; min-width: 0; }
.yd legend { font-weight: 600; font-size: 1rem; padding: 0 .25rem; width: auto; float: none; margin: 0; }
.yd .yd-choices { display: flex; flex-direction: column; gap: .5rem; }
.yd .yd-choice { text-align: left; width: 100%; }
.yd .yd-choice[aria-pressed="true"] { border-color: #0072B2; background: #e6f1f8; font-weight: 700; }
.yd .yd-out { margin: 0 0 .75rem; }
.yd .yd-box { margin: .5rem 0; padding: .5rem .7rem; border-left: 4px solid #6c757d; background: #fff; }
.yd .yd-for { border-left-color: #009E73; }
.yd .yd-con { border-left-color: #D55E00; border-left-style: dashed; }
.yd .yd-good { border-left-color: #0072B2; border-left-style: double; border-left-width: 6px; }
.yd .yd-box h4 { margin: 0 0 .25rem; font-size: 1rem; }
.yd .yd-box ul { margin: 0; padding-left: 1.2rem; }
.yd .yd-box p { margin: 0; }
.yd .yd-reflect { border: 2px solid #000; border-radius: 4px; padding: .5rem .75rem; margin: .75rem 0; }
.yd .yd-reflect[hidden], .yd .yd-out[hidden] { display: none; }
.yd .yd-reflect h4 { margin: 0 0 .25rem; font-size: 1rem; }
.yd .yd-live { font-size: .95rem; font-weight: 600; }
.yd .yd-note { font-size: .85rem; }
@media (max-width: 400px) { .yd fieldset { padding: .4rem .5rem; } .yd .yd-nav button { flex: 1 1 auto; } }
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
const letter = (i) => String.fromCharCode(97 + i);

export function youDecide() {
  const id = `yd${++uid}`;
  const n = T.scenarios.length;
  const state = { i: 0, picks: T.scenarios.map(() => -1), seen: new Set([0]) };
  const root = el("div", { class: "yd", role: "group", "aria-label": T.title });

  const prev = el("button", { type: "button", text: T.prev });
  const next = el("button", { type: "button", text: T.next });
  const steps = el("div", { class: "yd-steps", role: "group", "aria-label": T.scenarioLabel });
  const stepBtns = T.scenarios.map((s, k) => {
    const b = el("button", { type: "button", class: "yd-step", "aria-label": fmt(T.stepLabel, { n: k + 1, total: n, title: s.title }) });
    b.addEventListener("click", () => go(k));
    return b;
  });
  steps.append(...stepBtns);
  prev.addEventListener("click", () => go(state.i - 1));
  next.addEventListener("click", () => go(state.i + 1));
  const nav = el("div", { class: "yd-nav" }, prev, steps, next);

  const head = el("h3");
  const sit = el("p", { class: "yd-sit" });
  const fs = el("fieldset");
  const legend = el("legend", { text: T.choiceLegend });
  const choices = el("div", { class: "yd-choices" });
  fs.append(legend, choices);
  const out = el("div", { class: "yd-out", id: `${id}-out` });
  const reflect = el("div", { class: "yd-reflect", hidden: "" },
    el("h4", { text: T.reflectHead }), el("p", { text: `${T.allSeen} ${T.reflect}` }));
  // One persistent live region, updated in place.
  const live = el("p", { class: "yd-live", role: "status", "aria-live": "polite" });
  root.append(el("style", { text: CSS }), el("p", { text: T.intro }), nav, head, sit, fs, out, reflect, live,
    el("p", { class: "yd-note", text: T.note }));

  const box = (cls, title, items, isList) => {
    const b = el("div", { class: `yd-box ${cls}` }, el("h4", { text: title }));
    if (isList) b.append(el("ul", {}, ...items.map((t) => el("li", { text: t }))));
    else b.append(el("p", { text: items }));
    return b;
  };

  function go(k) {
    state.i = Math.max(0, Math.min(n - 1, k));
    state.seen.add(state.i);
    render();
    const s = T.scenarios[state.i];
    live.textContent = fmt(T.liveScenario, { n: state.i + 1, total: n, title: s.title });
  }

  function pick(c) {
    state.picks[state.i] = c;
    render();
    const s = T.scenarios[state.i];
    live.textContent = fmt(T.liveChoice, { n: state.i + 1, title: s.title, c: letter(c), label: s.choices[c].label });
  }

  function render() {
    const s = T.scenarios[state.i];
    const p = state.picks[state.i];
    prev.disabled = state.i === 0;
    next.disabled = state.i === n - 1;
    stepBtns.forEach((b, k) => {
      b.replaceChildren(String(k + 1), ...(state.seen.has(k) ? [el("br"), el("span", { class: "yd-mark", text: T.seen })] : []));
      if (k === state.i) b.setAttribute("aria-current", "step");
      else b.removeAttribute("aria-current");
    });
    head.textContent = `${state.i + 1}. ${s.title}`;
    sit.textContent = s.situation;
    choices.replaceChildren(...s.choices.map((c, k) => {
      const b = el("button", { type: "button", class: "yd-choice", "aria-pressed": String(k === p), "aria-controls": `${id}-out`, text: `${letter(k)}) ${c.label}` });
      b.addEventListener("click", () => pick(k));
      return b;
    }));
    out.hidden = false;
    if (p < 0) out.replaceChildren(el("p", { text: T.pickPrompt }));
    else {
      const c = s.choices[p];
      out.replaceChildren(box("yd-for", T.forHead, c.for, true), box("yd-con", T.concernHead, c.concerns, true),
        ...(s.good ? [box("yd-good", T.goodHead, s.good, false)] : []));
    }
    reflect.hidden = state.seen.size < n;
  }

  render();
  return root;
}
