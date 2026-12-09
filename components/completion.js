// Completion card: type a name, print a personal record. Nothing is stored or sent. Usage in an OJS cell:
//   import {completion} from "../components/completion.js"
//   completion()
import { strings } from "./strings.js";

const T = strings.completion;
let uid = 0;

const CSS = `
.cm { font-family: inherit; max-width: 40rem; margin: 1rem 0; }
.cm label { display: block; font-weight: 600; margin: 0 0 .25rem; }
.cm input[type="text"] { font: inherit; color: #000; width: 100%; max-width: 24rem; min-height: 2.75rem; padding: .35rem .6rem;
  border: 2px solid #000; border-radius: 4px; background: #fff; box-sizing: border-box; }
.cm input:focus-visible, .cm button:focus-visible { outline: 3px solid #E69F00; outline-offset: 2px; }
.cm .cm-privacy { font-size: .9rem; margin: .4rem 0 .75rem; }
.cm button { font: inherit; font-weight: 700; min-height: 2.75rem; padding: .35rem 1rem; border: 2px solid #000;
  border-radius: 4px; background: #fff; color: #000; cursor: pointer; }
.cm .cm-live { font-size: .95rem; min-height: 1.5em; margin: .5rem 0; }
.cm .cm-card { border: 4px double #000; border-radius: 6px; padding: 2rem 1.25rem; margin: 1rem auto; text-align: center;
  background: #fff; color: #000; box-sizing: border-box; }
.cm .cm-card p { margin: .5rem 0; }
.cm .cm-name { font-size: 2.2rem; font-weight: 700; line-height: 1.2; overflow-wrap: anywhere; border-bottom: 2px solid #000;
  padding-bottom: .4rem; margin: .75rem auto !important; max-width: 28rem; box-sizing: border-box; }
.cm .cm-name.cm-empty { color: #595959; font-weight: 400; }
.cm .cm-course { font-size: 1.4rem; font-weight: 700; }
.cm .cm-note { font-size: .9rem; margin-top: 1.25rem; }
@media print {
  #quarto-sidebar, #quarto-header, .navbar, #quarto-margin-sidebar, #TOC, #quarto-sidebar-toc-left, .sidebar, .nav-footer, footer, .footer,
  .page-navigation, .quarto-title-block, #title-block-header, header, .cm-screen { display: none !important; }
  body * { visibility: hidden; }
  .cm-card, .cm-card * { visibility: visible; }
  .cm-card { position: absolute; left: 0; right: 0; top: 2cm; width: auto; margin: 0 auto; max-width: 17cm; border-width: 4px; }
  html, body { background: #fff; margin: 0; }
  .cm-name.cm-empty { color: #000; }
}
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

export function completion() {
  const id = `cm${++uid}`;
  const root = el("div", { class: "cm" });
  root.append(el("style", { text: CSS }));

  const input = el("input", { type: "text", id: `${id}-name`, autocomplete: "name", "aria-describedby": `${id}-priv` });
  const privacy = el("p", { class: "cm-privacy", id: `${id}-priv`, text: T.privacy });
  const printBtn = el("button", { type: "button", text: T.print });
  const live = el("p", { class: "cm-live", role: "status", "aria-live": "polite" });
  const name = el("p", { class: "cm-name cm-empty", text: T.placeholderName });
  const date = new Date().toLocaleDateString(undefined, { year: "numeric", month: "long", day: "numeric" });
  const card = el("div", { class: "cm-card", role: "group", "aria-label": T.cardLabel },
    name,
    el("p", { text: T.has }),
    el("p", { class: "cm-course", text: strings.courseName }),
    el("p", { text: date }),
    el("p", { class: "cm-note", text: T.note }));

  root.append(
    el("div", { class: "cm-screen" }, el("label", { for: `${id}-name`, text: T.nameLabel }), input, privacy, printBtn, live),
    card);

  let timer;
  input.addEventListener("input", () => {
    const v = input.value.trim();
    name.textContent = v || T.placeholderName;
    name.classList.toggle("cm-empty", !v);
    clearTimeout(timer);
    timer = setTimeout(() => { live.textContent = v ? T.nameAdded : ""; }, 600);
  });
  printBtn.addEventListener("click", () => window.print());
  return root;
}
