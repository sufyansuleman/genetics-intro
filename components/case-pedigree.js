// Case pedigree: guided build of Lily's four-generation family tree, six steps. Usage in an OJS cell:
//   import {casePedigree} from "../components/case-pedigree.js"
//   casePedigree()
import { strings } from "./strings.js";
import { pedigreeSvg, wrapSvg } from "./pedigree-draw.js";

const T = strings.casePedigree;
let uid = 0;

// Compact person builder: [id, sex, gen, x, name, parents, partner, flags]
const P = (id, sex, gen, x, name = "", parents = null, partner = null, flags = {}) =>
  ({ id, sex, gen, x, affected: false, name, ...(parents ? { parents } : {}), ...(partner ? { partner } : {}), ...flags });

// x is in slot units (same layout as assets/svg/ch04-case-pedigree.svg). "step" = step that adds the person.
const FAMILY = [
  { ...P("lily", "f", 3, 3, "Lily", ["thomas", "sarah"], null, { affected: true, proband: true }), step: 1 },
  { ...P("thomas", "m", 2, 2, "Thomas", ["peter", "margaret"], "sarah", { consanguineous: true }), step: 2 },
  { ...P("sarah", "f", 2, 3, "Sarah", ["john", "anne"]), step: 2 },
  { ...P("jack", "m", 3, 2, "Jack", ["thomas", "sarah"]), step: 2 },
  { ...P("i1", "m", 0, 2.5, "", null, "i2", { deceased: true }), step: 3 },
  { ...P("i2", "f", 0, 3.5, "", null, null, { deceased: true }), step: 3 },
  { ...P("peter", "m", 1, 2, "Peter", ["i1", "i2"], "margaret"), step: 3 },
  { ...P("margaret", "f", 1, 1, "Margaret"), step: 3 },
  { ...P("john", "m", 1, 4, "John", ["i1", "i2"], "anne"), step: 3 },
  { ...P("anne", "f", 1, 5, "Anne"), step: 3 },
  { ...P("emma", "f", 2, 1, "Emma", ["peter", "margaret"], "paul"), step: 4 },
  { ...P("paul", "m", 2, 0, "Paul|" + T.noteDiabetes), step: 4 },
  { ...P("mark", "m", 2, 4, "Mark", ["john", "anne"], "laura"), step: 4 },
  { ...P("laura", "f", 2, 5, "Laura"), step: 4 },
  { ...P("helen", "f", 2, 6, "Helen", ["john", "anne"], "david"), step: 4 },
  { ...P("david", "m", 2, 7, "David"), step: 4 },
  { ...P("oliver", "m", 3, 0, "Oliver|" + T.noteDiabetes, ["emma", "paul"]), step: 4 },
  { ...P("grace", "f", 3, 1, "Grace", ["emma", "paul"]), step: 4 },
  { ...P("chloe", "f", 3, 4.5, "Chloe", ["mark", "laura"]), step: 4 },
  { ...P("ben", "m", 3, 6.5, "Ben", ["helen", "david"]), step: 4 },
];
const CARRIERS = { thomas: 5, sarah: 5, chloe: 6 };   // id -> step that adds the carrier dot
const TESTED_NOTE = { ben: 6 };                        // id -> step that adds the "tested" note
const LAYOUT = { size: 40, unit: 92, pitch: 128, left: 50, fontSize: 16, names: true, right: 16 };

// Pedigree after `stage` steps are solved (0 = empty). The canvas size is fixed so the drawing does not jump.
export function pedigreeAt(stage) {
  const full = pedigreeSvg(FAMILY, LAYOUT);
  const ids = new Set(FAMILY.filter((p) => p.step <= stage).map((p) => p.id));
  const people = FAMILY.filter((p) => ids.has(p.id)).map(({ step, ...p }) => {
    const q = { ...p, carrier: !!CARRIERS[p.id] && CARRIERS[p.id] <= stage };
    if (TESTED_NOTE[p.id] && TESTED_NOTE[p.id] <= stage) q.name = `${p.name}|${T.noteTested}`;
    if (q.parents && !(ids.has(q.parents[0]) && ids.has(q.parents[1]))) delete q.parents;
    if (q.partner && !ids.has(q.partner)) delete q.partner;
    return q;
  });
  if (!people.length) return { body: "", width: full.width, height: full.height };
  const minX = Math.min(...people.map((p) => p.x));
  const extra = ids.has("chloe") && ids.has("ben") ? [{ a: "chloe", b: "ben", dashed: true, label: T.engaged }] : [];
  const d = pedigreeSvg(people, { ...LAYOUT, left: LAYOUT.left + minX * LAYOUT.unit, extraCouples: extra });
  return { body: d.body, width: full.width, height: full.height };
}

export function pedigreeMarkup(stage) {
  const d = pedigreeAt(stage);
  const desc = stage ? T.steps[stage - 1].alt : T.chartEmpty;
  return wrapSvg(d.body, d.width, d.height, { title: T.chartTitle, desc, maxWidth: Math.round(d.width) });
}

const CSS = `
.cp { font-family: inherit; max-width: 48rem; margin: 1rem 0; }
.cp p { margin: .25rem 0 .5rem; }
.cp button { font: inherit; font-weight: 700; min-height: 2.75rem; padding: .35rem 1rem; border: 2px solid #000;
  border-radius: 4px; background: #fff; color: #000; cursor: pointer; }
.cp button:disabled { opacity: .45; cursor: default; }
.cp button:focus-visible, .cp .cp-h:focus-visible { outline: 3px solid #E69F00; outline-offset: 2px; }
.cp .cp-nav { display: flex; flex-wrap: wrap; align-items: center; gap: .5rem; margin: .5rem 0; }
.cp .cp-count { font-weight: 700; margin-right: auto; }
.cp .cp-chart { border: 1px solid #adb5bd; border-radius: 4px; padding: .25rem; background: #fff; }
.cp .cp-chart svg { display: block; margin: 0 auto; }
.cp .cp-chart svg text { fill: #000; }
.cp h3 { font-size: 1.1rem; margin: .75rem 0 .25rem; }
.cp .cp-h { outline-offset: 2px; }
.cp fieldset { border: 1px solid #adb5bd; border-radius: 4px; margin: .5rem 0; padding: .5rem .75rem; min-width: 0; }
.cp legend { font-weight: 600; font-size: 1rem; padding: 0 .25rem; width: auto; float: none; margin: 0; }
.cp .cp-opts { display: flex; flex-wrap: wrap; gap: .5rem; }
.cp .cp-opts button[aria-pressed="true"] { border-color: #0072B2; background: #e6f1f8; box-shadow: inset 0 0 0 2px #0072B2; }
.cp .cp-live { font-size: .95rem; min-height: 4.5em; margin: .5rem 0; padding: .4rem .7rem; border-left: 4px solid #6c757d; }
.cp .cp-live[data-ok="1"] { border-left-color: #009E73; }
.cp .cp-live[data-ok="0"] { border-left-color: #D55E00; border-left-style: dashed; }
@media (max-width: 400px) { .cp .cp-opts button { flex: 1 1 100%; } }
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

export function casePedigree() {
  const id = `cp${++uid}`;
  const total = T.steps.length;
  let cur = 0, solved = 0;          // cur: 0-based step shown; solved: steps answered correctly
  const root = el("div", { class: "cp", role: "group", "aria-label": T.title });
  root.append(el("style", { text: CSS }));

  const count = el("span", { class: "cp-count" });
  const restart = el("button", { type: "button", text: T.startOver });
  const next = el("button", { type: "button", text: T.next });
  const chart = el("div", { class: "cp-chart" });
  const heading = el("h3", { class: "cp-h", tabindex: "-1", text: T.historyHeading });
  const history = el("p");
  const opts = el("div", { class: "cp-opts" });
  const legend = el("legend", { id: `${id}-q` });
  const fs = el("fieldset", { "aria-labelledby": `${id}-q` }, legend, opts);
  const done = el("p", { text: T.done, hidden: "" });
  done.style.fontWeight = "700";
  const live = el("p", { class: "cp-live", role: "status", "aria-live": "polite" });
  root.append(el("p", { text: T.intro }), el("div", { class: "cp-nav" }, count, restart, next), chart, heading, history, fs, done, live);

  const stepName = (n) => fmt(T.stepOf, { n, total });
  const setLive = (text, ok = "") => { live.textContent = text; live.dataset.ok = ok; };

  function draw() { chart.innerHTML = pedigreeMarkup(solved); }

  function renderStep() {
    const st = T.steps[cur];
    count.textContent = stepName(cur + 1);
    history.textContent = st.text;
    legend.textContent = st.question;
    opts.replaceChildren();
    st.options.forEach((o, i) => {
      const b = el("button", { type: "button", "aria-pressed": "false", text: o.label });
      b.addEventListener("click", () => choose(i, b));
      opts.append(b);
    });
    next.disabled = true;
    done.hidden = true;
  }

  function choose(i, btn) {
    const st = T.steps[cur], o = st.options[i];
    opts.querySelectorAll("button").forEach((b) => b.setAttribute("aria-pressed", String(b === btn)));
    if (!o.correct) { setLive(`${T.wrong} ${o.feedback} ${T.tryAgain}`, "0"); return; }
    solved = Math.max(solved, cur + 1);
    draw();
    opts.querySelectorAll("button").forEach((b) => { b.disabled = true; });
    const last = cur === total - 1;
    next.disabled = last;
    done.hidden = !last;
    setLive(`${o.feedback} ${T.addedPrefix} ${st.added}.${last ? " " + T.done : ""}`, "1");
  }

  next.addEventListener("click", () => {
    if (cur >= total - 1 || solved <= cur) return;
    cur++;
    renderStep();
    setLive(fmt(T.newStep, { step: stepName(cur + 1) }));
    heading.focus();
  });
  restart.addEventListener("click", () => {
    cur = 0; solved = 0;
    draw(); renderStep();
    setLive(fmt(T.started, { step: stepName(1) }));
    heading.focus();
  });

  draw();
  renderStep();
  setLive(T.chartEmpty);
  return root;
}
