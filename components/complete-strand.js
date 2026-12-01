// "Complete the strand" base-pairing practice. Usage in an OJS cell:
//   import {completeStrand} from "../components/complete-strand.js"
//   completeStrand()
import { strings } from "./strings.js";

const T = strings.completeStrand;
let uid = 0;

const PAIR = { A: "T", T: "A", G: "C", C: "G" };
const PRESETS = ["ATGCCGTA", "TTAGCCGA", "GCGCATAT", "CATGGTACCA"];

// Okabe-Ito: blue #0072B2, vermillion #D55E00, green #009E73.
const CSS = `
.cs { font-family: inherit; max-width: 34rem; margin: 1rem 0; }
.cs fieldset { border: 1px solid #adb5bd; border-radius: 4px; margin: 0 0 .75rem; padding: .5rem .75rem; min-width: 0; }
.cs legend { font-weight: 600; font-size: 1rem; padding: 0 .25rem; width: auto; float: none; margin: 0; }
.cs .cs-row { display: flex; flex-wrap: wrap; align-items: center; gap: .5rem; }
.cs button, .cs input[type=text] { min-height: 2.5rem; border: 2px solid #000; border-radius: 4px; font: inherit; }
.cs button { padding: .35rem .9rem; background: #fff; color: #000; font-weight: 700; cursor: pointer; }
.cs button[aria-pressed=true] { background: #e6f1f8; border-color: #0072B2; box-shadow: inset 0 -4px 0 #0072B2; }
.cs button.cs-go { background: #0072B2; color: #fff; }
.cs input[type=text] { padding: .35rem .6rem; letter-spacing: .15em; text-transform: uppercase; width: 100%; max-width: 16rem; }
.cs button:focus-visible, .cs input:focus-visible { outline: 3px solid #0072B2; outline-offset: 2px; }
.cs ol { list-style: none; display: flex; flex-wrap: wrap; gap: .25rem; padding: 0; margin: .5rem 0; }
.cs li { display: flex; flex-direction: column; align-items: center; width: 2.4rem; font-family: monospace; font-size: 1.2rem; }
.cs .cs-t { border: 2px solid #000; background: #f1f3f5; width: 100%; text-align: center; font-weight: 700; }
.cs .cs-bond { height: 1.1rem; line-height: 1.1rem; font-size: .9rem; }
.cs .cs-l { border: 2px solid #6c757d; width: 100%; text-align: center; font-weight: 700; min-height: 1.8rem; }
.cs .cs-ok .cs-l { border: 3px solid #009E73; background: #e0f4ee; }
.cs .cs-bad .cs-l { border: 3px dashed #D55E00; background: #fbe9dd; }
.cs .cs-m { font-size: 1rem; font-weight: 700; }
.cs .cs-msg { font-size: .95rem; margin: .25rem 0; }
.cs .cs-key { font-size: .85rem; margin: .25rem 0; }
.cs [hidden] { display: none !important; }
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

export function completeStrand() {
  const id = `cs${++uid}`;
  const state = { tpl: PRESETS[0], typed: "", shown: false, warn: false };
  const root = el("div", { class: "cs", role: "group", "aria-label": T.title });
  root.append(el("style", { text: CSS }));

  const pre = el("fieldset");
  pre.append(el("legend", { text: T.presetLegend }));
  const presetRow = el("div", { class: "cs-row" });
  const presetBtns = PRESETS.map((s) => {
    const b = el("button", { type: "button", text: s, "aria-pressed": "false", "aria-label": T.presetLabel.replace("{seq}", s.split("").join(" ")) });
    b.addEventListener("click", () => { state.tpl = s; state.typed = ""; state.shown = false; state.warn = false; input.value = ""; input.maxLength = s.length; render(true); });
    presetRow.append(b);
    return b;
  });
  pre.append(presetRow);

  const inp = el("fieldset");
  inp.append(el("legend", { text: T.inputLegend }));
  const input = el("input", { type: "text", id: `${id}-i`, maxlength: state.tpl.length, autocomplete: "off", autocapitalize: "characters", spellcheck: "false", "aria-label": T.inputLabel, "aria-describedby": `${id}-h` });
  const show = el("button", { type: "button", class: "cs-go", text: T.showAnswer });
  inp.append(el("p", { id: `${id}-h`, class: "cs-key", text: T.hint }), el("div", { class: "cs-row" }, input, show));

  const grid = el("ol", { "aria-label": T.gridLabel });
  const msg = el("p", { class: "cs-msg" });
  const live = el("p", { role: "status", "aria-live": "polite", style: "position:absolute;left:-9999px" });
  const key = el("p", { class: "cs-key", text: T.key });
  root.append(pre, inp, grid, msg, key, live);

  input.addEventListener("input", () => {
    const raw = input.value.toUpperCase();
    const clean = raw.replace(/[^ATGC]/g, "");
    state.warn = clean !== raw;
    state.typed = clean.slice(0, state.tpl.length);
    state.shown = false;
    input.value = state.typed;
    render(false);
  });
  show.addEventListener("click", () => { state.shown = true; state.typed = state.tpl.split("").map((c) => PAIR[c]).join(""); input.value = state.typed; render(true); });

  function render(announce) {
    const tpl = state.tpl, typed = state.typed;
    presetBtns.forEach((b, i) => b.setAttribute("aria-pressed", String(PRESETS[i] === tpl)));
    grid.replaceChildren();
    let ok = 0, bad = 0;
    [...tpl].forEach((c, i) => {
      const want = PAIR[c], got = typed[i];
      const li = el("li");
      const t = el("span", { class: "cs-t", text: c });
      const bond = el("span", { class: "cs-bond", "aria-hidden": "true", text: "|" });
      const l = el("span", { class: "cs-l", text: got || " " });
      const m = el("span", { class: "cs-m", "aria-hidden": "true", text: " " });
      let label = T.cellEmpty.replace("{n}", i + 1).replace("{t}", c);
      if (got) {
        if (got === want) {
          ok++; li.className = "cs-ok"; m.textContent = "✓";
          bond.textContent = (c === "A" || c === "T") ? "=" : "≡";
          label = T.cellOk.replace("{n}", i + 1).replace("{t}", c).replace("{g}", got);
        } else {
          bad++; li.className = "cs-bad"; m.textContent = "✗";
          label = T.cellBad.replace("{n}", i + 1).replace("{t}", c).replace("{g}", got).replace("{rule}", T.rule);
        }
      }
      const wrap = el("span", { role: "img", "aria-label": label, style: "display:flex;flex-direction:column;align-items:center;width:100%" });
      wrap.append(t, bond, l, m);
      li.append(wrap);
      grid.append(li);
    });
    let text;
    if (state.shown) text = T.shown;
    else if (!typed.length) text = state.warn ? T.onlyLetters : "";
    else if (bad) text = `${T.errors.replace("{n}", bad)} ${T.rule}`;
    else if (ok === tpl.length) text = T.done;
    else text = T.sofar.replace("{ok}", ok).replace("{total}", tpl.length);
    if (state.warn && typed.length) text += ` ${T.onlyLetters}`;
    msg.textContent = text;
    if (announce || bad || ok === tpl.length) {
      live.textContent = "";
      setTimeout(() => { live.textContent = announce && !text ? T.newStrand.replace("{seq}", [...tpl].join(" ")) : text; }, 50);
    }
  }
  render(false);
  return root;
}
