// Monogenic or polygenic: four fictional patient profiles, each with two questions and feedback on every choice.
// Not scored. Usage in an OJS cell:
//   import {monoOrPoly} from "../components/mono-or-poly.js"
//   monoOrPoly()
import { strings } from "./strings.js";

const T = strings.monoOrPoly;
let uid = 0;

const CSS = `
.mp { font-family: inherit; max-width: 42rem; margin: 1rem 0; }
.mp button { font: inherit; color: #000; cursor: pointer; border: 2px solid #6c757d; border-radius: 4px;
  background: #f1f3f5; min-height: 2.75rem; padding: .4rem .7rem; }
.mp button:focus-visible { outline: 3px solid #E69F00; outline-offset: 2px; }
.mp button:disabled { opacity: .5; cursor: default; }
.mp .mp-nav { display: flex; flex-wrap: wrap; gap: .5rem; align-items: center; margin: 0 0 .75rem; }
.mp .mp-steps { display: flex; flex-wrap: wrap; gap: .4rem; flex: 1 1 auto; }
.mp .mp-step { min-width: 2.75rem; font-weight: 700; }
.mp .mp-step[aria-current="step"] { border-color: #0072B2; background: #e6f1f8; box-shadow: inset 0 0 0 2px #0072B2; }
.mp .mp-banner { display: inline-block; font-weight: 700; font-size: .95rem; padding: .15rem .6rem; border-radius: 4px; margin: 0 0 .5rem;
  border: 2px dashed #D55E00; background: #fdf0e8; }
.mp .mp-card { border: 1px solid #adb5bd; border-radius: 4px; padding: .5rem .75rem; margin: 0 0 .75rem; background: #fff; }
.mp .mp-card p { margin: .15rem 0; }
.mp fieldset { border: 1px solid #adb5bd; border-radius: 4px; margin: 0 0 .75rem; padding: .5rem .75rem; min-width: 0; }
.mp legend { font-weight: 600; font-size: 1rem; padding: 0 .25rem; width: auto; float: none; margin: 0; }
.mp .mp-opts { display: flex; flex-wrap: wrap; gap: .5rem; }
.mp .mp-opts.mp-col { flex-direction: column; }
.mp .mp-opt { text-align: left; }
.mp .mp-opt[aria-pressed="true"] { border-color: #0072B2; background: #e6f1f8; font-weight: 700; box-shadow: inset 0 0 0 2px #0072B2; }
.mp .mp-opt[data-ok="1"][aria-pressed="true"] { border-color: #009E73; background: #e8f6f1; box-shadow: inset 0 0 0 2px #009E73; }
.mp .mp-opt[data-ok="0"][aria-pressed="true"] { border-color: #D55E00; border-style: dashed; background: #fdf0e8; box-shadow: inset 0 0 0 2px #D55E00; }
.mp .mp-fb { margin: .5rem 0 0; font-size: .95rem; }
.mp .mp-locked { margin: 0; font-size: .95rem; }
.mp .mp-live { font-size: .95rem; min-height: 4.5em; margin: .5rem 0; padding: .4rem .7rem; border-left: 4px solid #6c757d; }
.mp .mp-live[data-ok="1"] { border-left-color: #009E73; }
.mp .mp-live[data-ok="0"] { border-left-color: #D55E00; border-left-style: dashed; }
.mp .mp-note { font-size: .85rem; }
@media (max-width: 400px) { .mp fieldset { padding: .4rem .5rem; } .mp .mp-nav > button { flex: 1 1 auto; } .mp .mp-opt { width: 100%; } }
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

export function monoOrPoly() {
  const id = `mp${++uid}`;
  const P = T.profiles, n = P.length;
  const state = { i: 0, q1: P.map(() => -1), q2: P.map(() => -1) };
  const root = el("div", { class: "mp", role: "group", "aria-label": T.title });

  const prev = el("button", { type: "button", text: T.prev });
  const next = el("button", { type: "button", text: T.next });
  const steps = el("div", { class: "mp-steps", role: "group", "aria-label": T.casesLabel });
  const stepBtns = P.map((p, k) => {
    const b = el("button", { type: "button", class: "mp-step", text: String(k + 1), "aria-label": fmt(T.caseButton, { n: k + 1, name: p.name }) });
    b.addEventListener("click", () => go(k));
    return b;
  });
  steps.append(...stepBtns);
  prev.addEventListener("click", () => go(state.i - 1));
  next.addEventListener("click", () => go(state.i + 1));
  const nav = el("div", { class: "mp-nav" }, prev, steps, next);

  const banner = el("p", { class: "mp-banner", text: T.banner });
  const card = el("div", { class: "mp-card" });
  const q1Box = el("div", { class: "mp-opts" });
  const q1Set = el("fieldset", {}, el("legend", { text: T.q1 }), q1Box);
  const q2Box = el("div", { class: "mp-opts mp-col" });
  const q2Set = el("fieldset", {}, el("legend", { text: T.q2 }), q2Box);
  // One persistent live region, updated in place.
  const live = el("p", { class: "mp-live", role: "status", "aria-live": "polite" });
  root.append(el("style", { text: CSS }), el("p", { text: T.intro }), nav, banner, card, q1Set, q2Set, live,
    el("p", { class: "mp-note", text: T.note }));

  const setLive = (text, ok = "") => { live.textContent = text; live.dataset.ok = ok; };

  function go(k) {
    state.i = Math.max(0, Math.min(n - 1, k));
    render();
    const p = P[state.i];
    setLive(fmt(T.livePick, { n: state.i + 1, name: p.name }));
  }

  function pickQ1(o) {
    state.q1[state.i] = o;
    render();
    q1Box.children[o].focus();
    const p = P[state.i], opt = T.q1Options[o], ok = opt.id === p.answer;
    const ans = T.q1Options.find((x) => x.id === p.answer).label.toLowerCase();
    setLive(`${ok ? T.right : `${T.notQuite} ${fmt(T.answerIs, { answer: ans })}`} ${p.why} ${T.liveQ2}`, ok ? "1" : "0");
  }

  function pickQ2(s) {
    state.q2[state.i] = s;
    render();
    q2Box.children[s].focus();
    const st = P[state.i].steps[s];
    setLive(`${st.ok ? T.right : T.notQuite} ${st.fb}`, st.ok ? "1" : "0");
  }

  function render() {
    const p = P[state.i], a1 = state.q1[state.i], a2 = state.q2[state.i];
    prev.disabled = state.i === 0;
    next.disabled = state.i === n - 1;
    stepBtns.forEach((b, k) => { if (k === state.i) b.setAttribute("aria-current", "step"); else b.removeAttribute("aria-current"); });
    card.replaceChildren(el("p", { text: fmt(T.caseStep, { n: state.i + 1, total: n, name: p.name, age: p.age }) }), el("p", { text: p.text }));
    q1Box.replaceChildren(...T.q1Options.map((o, k) => {
      const b = el("button", { type: "button", class: "mp-opt", "aria-pressed": String(k === a1), text: o.label });
      if (k === a1) b.dataset.ok = o.id === p.answer ? "1" : "0";
      b.addEventListener("click", () => pickQ1(k));
      return b;
    }));
    if (a1 < 0) {
      q2Box.replaceChildren(el("p", { class: "mp-locked", text: T.q2Locked }));
    } else {
      q2Box.replaceChildren(...p.steps.map((s, k) => {
        const b = el("button", { type: "button", class: "mp-opt", "aria-pressed": String(k === a2), text: s.label });
        if (k === a2) b.dataset.ok = s.ok ? "1" : "0";
        b.addEventListener("click", () => pickQ2(k));
        return b;
      }));
    }
  }

  render();
  setLive(fmt(T.liveStart, { total: n }));
  return root;
}
