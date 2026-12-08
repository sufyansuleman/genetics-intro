// Mock carrier-test report with sections that open to a plain-language explanation. Usage in an OJS cell:
//   import {readReport} from "../components/read-report.js"
//   readReport()
import { strings } from "./strings.js";

const T = strings.readReport;
let uid = 0;

const CSS = `
.rr { font-family: inherit; max-width: 40rem; margin: 1rem 0; }
.rr .rr-sheet { position: relative; container-type: inline-size; overflow: hidden; background: #fff;
  border: 2px solid #000; border-radius: 4px; padding: .75rem; }
.rr .rr-banner { margin: 0 0 .25rem; font-weight: 800; letter-spacing: .04em; color: #7a2e00; }
.rr .rr-lab, .rr .rr-pt { margin: 0; font-size: .95rem; }
.rr .rr-rt { margin: .25rem 0; font-size: 1.15rem; font-weight: 700; }
.rr .rr-sec { margin: .6rem 0 0; }
.rr .rr-btn { display: block; width: 100%; text-align: left; font: inherit; color: #000; background: #f1f3f5;
  border: 2px solid #6c757d; border-radius: 4px; padding: .5rem .7rem .5rem 2rem; min-height: 2.75rem;
  cursor: pointer; position: relative; }
.rr .rr-btn::before { content: "+"; position: absolute; left: .7rem; top: .5rem; font-weight: 800; }
.rr .rr-btn[aria-expanded="true"] { border-color: #0072B2; background: #e6f1f8; }
.rr .rr-btn[aria-expanded="true"]::before { content: "\\2212"; }
.rr .rr-btn:focus-visible { outline: 3px solid #0072B2; outline-offset: 2px; }
.rr .rr-lbl { display: block; font-size: .85rem; font-weight: 700; text-transform: uppercase; letter-spacing: .03em; }
.rr .rr-line { display: block; font-weight: 600; overflow-wrap: anywhere; }
.rr .rr-exp { margin: .25rem 0 0; padding: .5rem .7rem; border-left: 4px solid #0072B2; background: #fff; }
.rr .rr-exp[hidden] { display: none; }
.rr .rr-wm { position: absolute; inset: 0; display: flex; flex-direction: column; justify-content: space-around;
  align-items: center; pointer-events: none; user-select: none; -webkit-user-select: none; z-index: 2; }
.rr .rr-wm span { display: block; white-space: nowrap; font-weight: 800; font-size: 5.6cqw; line-height: 1;
  color: rgba(213, 94, 0, .3); transform: rotate(-25deg); }
.rr .rr-wm span::before { content: attr(data-t); }
.rr .rr-live { font-size: .95rem; font-weight: 600; }
.rr .rr-note { font-size: .85rem; }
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

// Gene symbols are italic: wrap "HBB" in <i>.
function rich(s) {
  const f = document.createDocumentFragment();
  s.split(/(HBB)/).forEach((part) => f.append(part === "HBB" ? el("i", { text: part }) : part));
  return f;
}

const fmt = (s, o) => s.replace(/\{(\w+)\}/g, (_, k) => o[k]);

export function readReport() {
  const id = `rr${++uid}`;
  const root = el("div", { class: "rr", role: "group", "aria-label": T.title });
  root.append(el("style", { text: CSS }), el("p", { text: T.intro }));

  const sheet = el("div", { class: "rr-sheet" });
  const wm = el("div", { class: "rr-wm", "aria-hidden": "true" });
  for (let i = 0; i < 3; i++) wm.append(el("span", { "data-t": T.watermark }));

  sheet.append(el("p", { class: "rr-banner", text: T.banner }), el("p", { class: "rr-lab", text: T.lab }),
    el("p", { class: "rr-rt", text: T.reportTitle }), el("p", { class: "rr-pt", text: T.patient }));

  // One persistent live region, updated in place.
  const live = el("p", { class: "rr-live", role: "status", "aria-live": "polite", text: T.ready });

  T.sections.forEach((s, i) => {
    const pid = `${id}-p-${s.id}`;
    const btn = el("button", { type: "button", class: "rr-btn", "aria-expanded": "false", "aria-controls": pid },
      el("span", { class: "rr-lbl", text: `${String.fromCharCode(97 + i)}. ${s.label}` }),
      (() => { const l = el("span", { class: "rr-line" }); l.append(rich(s.line)); return l; })());
    const panel = el("div", { class: "rr-exp", id: pid, hidden: "" });
    panel.append(rich(s.explain));
    btn.addEventListener("click", () => {
      const open = btn.getAttribute("aria-expanded") !== "true";
      btn.setAttribute("aria-expanded", String(open));
      panel.hidden = !open;
      live.textContent = fmt(open ? T.opened : T.closed, { label: s.label });
    });
    sheet.append(el("div", { class: "rr-sec" }, btn, panel));
  });

  sheet.append(wm);
  root.append(sheet, live, el("p", { class: "rr-note", text: T.note }));
  return root;
}
