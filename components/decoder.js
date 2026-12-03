// "Secret message decoder". Usage in an OJS cell:
//   import {decoder} from "../components/decoder.js"
//   decoder()
import { strings } from "./strings.js";
import { CODE, BASES, AMINO_ACIDS } from "./genetic-code.js";

const T = strings.decoder;
let uid = 0;

const DNA = "ATG GGT GAA AAC GAA ACT ATT TGT TCT TAA".split(" ");
const MRNA = DNA.map((c) => c.replace(/T/g, "U"));
const fmt = (s, o) => s.replace(/\{(\w+)\}/g, (_, k) => o[k]);
const spell = (s) => s.split("").join(" ");

// Okabe-Ito: blue #0072B2, vermillion #D55E00, green #009E73.
const CSS = `
.dc { font-family: inherit; max-width: 36rem; margin: 1rem 0; position: relative; }
.dc fieldset { border: 1px solid #adb5bd; border-radius: 4px; margin: 0 0 .75rem; padding: .5rem .75rem; min-width: 0; }
.dc legend { font-weight: 600; font-size: 1rem; padding: 0 .25rem; width: auto; float: none; margin: 0; }
.dc .dc-row { display: flex; flex-wrap: wrap; align-items: center; gap: .5rem; }
.dc button, .dc input[type=text] { min-height: 2.5rem; border: 2px solid #000; border-radius: 4px; font: inherit; }
.dc button { padding: .3rem .8rem; background: #fff; color: #000; font-weight: 700; cursor: pointer; }
.dc button.dc-go { background: #0072B2; color: #fff; }
.dc button[aria-disabled=true] { background: #e9ecef; color: #495057; border-color: #6c757d; cursor: not-allowed; }
.dc input[type=text] { padding: .35rem .6rem; letter-spacing: .12em; text-transform: uppercase; width: 100%; max-width: 22rem; font-family: monospace; }
.dc button:focus-visible, .dc input:focus-visible { outline: 3px solid #0072B2; outline-offset: 2px; }
.dc .dc-codons { font-family: monospace; font-size: 1.15rem; font-weight: 700; letter-spacing: .05em; margin: .25rem 0; word-spacing: .5em; }
.dc .dc-picks button { min-width: 2.5rem; padding: .3rem .4rem; }
.dc .dc-msg { font-size: .95rem; margin: .25rem 0; min-height: 1.4rem; }
.dc .dc-key { font-size: .85rem; margin: .25rem 0; }
.dc ol.dc-out { list-style: none; display: flex; flex-wrap: wrap; gap: .3rem; padding: 0; margin: .25rem 0; }
.dc ol.dc-out li { display: flex; flex-direction: column; align-items: center; min-width: 2.4rem; }
.dc .dc-l { width: 2.4rem; text-align: center; font: 700 1.3rem monospace; border: 2px solid #6c757d; min-height: 2.1rem; }
.dc .dc-l.dc-on { border: 3px solid #009E73; background: #e0f4ee; }
.dc .dc-l.dc-start { border-width: 5px; border-style: double; }
.dc .dc-l.dc-end { border: 3px dashed #D55E00; background: #fbe9dd; font-size: 1rem; }
.dc .dc-tag { font-size: .75rem; font-weight: 700; max-width: 5.5rem; text-align: center; }
.dc table { border-collapse: collapse; font-size: .8rem; width: 100%; table-layout: fixed; margin-top: .5rem; }
.dc caption { caption-side: top; text-align: left; font-size: .85rem; padding-bottom: .25rem; }
.dc th, .dc td { border: 1px solid #6c757d; padding: .15rem .2rem; vertical-align: top; text-align: left; }
.dc th { background: #f1f3f5; text-align: center; }
.dc td div { white-space: nowrap; font-family: monospace; }
.dc .dc-stop { background: repeating-linear-gradient(45deg, #fff, #fff 4px, #dee2e6 4px, #dee2e6 6px); font-weight: 700; }
.dc .dc-start-c { font-weight: 700; outline: 2px solid #000; outline-offset: -1px; }
.dc th.dc-hh { background: #0072B2; color: #fff; }
.dc td.dc-hit { outline: 4px solid #0072B2; outline-offset: -4px; }
.dc [hidden] { display: none !important; }
.dc .dc-sr { position: absolute; left: -9999px; }
@media (max-width: 480px) { .dc table { font-size: .65rem; } .dc th, .dc td { padding: .1rem; } }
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

export function decoder() {
  const id = `dc${++uid}`;
  const state = { step1: false, idx: 0, revealed: [] };
  const root = el("div", { class: "dc", role: "group", "aria-label": T.title });
  root.append(el("style", { text: CSS }), el("p", { text: T.intro }));

  const dnaFs = el("fieldset");
  dnaFs.append(el("legend", { text: T.dnaLegend }), el("p", { class: "dc-codons", "aria-label": fmt(T.dnaLabel, { codons: DNA.map(spell).join(", ") }), text: DNA.join(" ") }));

  const s1 = el("fieldset");
  s1.append(el("legend", { text: T.step1Legend }));
  const input = el("input", { type: "text", maxlength: "40", autocomplete: "off", autocapitalize: "characters", spellcheck: "false", "aria-label": T.mrnaLabel, "aria-describedby": `${id}-h1` });
  const tBtn = el("button", { type: "button", class: "dc-go", text: T.transcribe });
  s1.append(el("p", { id: `${id}-h1`, class: "dc-key", text: T.step1Hint }), el("div", { class: "dc-row" }, input, tBtn));

  const s2 = el("fieldset");
  const cur = el("p", { class: "dc-codons" });
  const pickLegend = el("p", { id: `${id}-pl`, class: "dc-key" });
  const picks = el("div", { class: "dc-row dc-picks", role: "group", "aria-labelledby": `${id}-pl` });
  const pickBtns = {};
  [...Object.keys(AMINO_ACIDS).sort(), "*"].forEach((k) => {
    const label = k === "*" ? T.stopLabel : fmt(T.pickLabel, { one: k, name: AMINO_ACIDS[k][1] });
    const b = el("button", { type: "button", "aria-label": label, text: k === "*" ? T.stopBtn : k });
    b.addEventListener("click", () => { if (b.getAttribute("aria-disabled") !== "true") pick(k); });
    pickBtns[k] = b; picks.append(b);
  });
  const hintBtn = el("button", { type: "button", text: T.hint });
  const revBtn = el("button", { type: "button", text: T.revealAll });
  const resetBtn = el("button", { type: "button", text: T.reset });
  s2.append(el("legend", { text: T.step2Legend }), cur, pickLegend, picks, el("div", { class: "dc-row", style: "margin-top:.5rem" }, hintBtn, revBtn, resetBtn));

  const msg = el("p", { class: "dc-msg" });
  const live = el("p", { class: "dc-sr", role: "status", "aria-live": "polite" });

  const outFs = el("fieldset");
  const out = el("ol", { "aria-label": T.messageLegend, class: "dc-out" });
  outFs.append(el("legend", { text: T.messageLegend }), out);

  const table = el("table");
  table.append(el("caption", { text: T.tableCaption }));
  const hr = el("tr");
  hr.append(el("th", { scope: "col", text: `${T.firstBase} / ${T.secondBase}` }));
  const colHeads = BASES.map((b) => { const th = el("th", { scope: "col", text: b }); hr.append(th); return th; });
  const thead = el("thead", {}, hr);
  const tbody = el("tbody");
  const rowHeads = [], cells = {};
  BASES.forEach((a) => {
    const tr = el("tr");
    const th = el("th", { scope: "row", text: a }); rowHeads.push(th); tr.append(th);
    BASES.forEach((b) => {
      const td = el("td"); cells[a + b] = td;
      BASES.forEach((c) => {
        const cod = a + b + c, info = CODE[cod];
        const stop = info.one === "*", start = cod === "AUG";
        const d = el("div", { "aria-label": fmt(start ? T.tableStart : stop ? T.tableStop : T.tableCell, { codon: spell(cod), name: info.name }) });
        d.textContent = `${cod} ${stop ? "■ " + T.stopTag : info.one + " " + info.three}${start ? " ▶ " + T.startTag : ""}`;
        if (stop) d.className = "dc-stop";
        if (start) d.className = "dc-start-c";
        td.append(d);
      });
      tr.append(td);
    });
    tbody.append(tr);
  });
  table.append(thead, tbody);
  const tkey = el("p", { class: "dc-key", text: T.tableKey });

  root.append(dnaFs, s1, s2, msg, outFs, table, tkey, live);

  function say(text, speak = true) {
    msg.textContent = text;
    if (speak) { live.textContent = ""; setTimeout(() => { live.textContent = text; }, 50); }
  }

  function clearHint() {
    [...rowHeads, ...colHeads].forEach((h) => h.classList.remove("dc-hh"));
    Object.values(cells).forEach((c) => c.classList.remove("dc-hit"));
    rowHeads.forEach((h, i) => { h.textContent = BASES[i]; });
    colHeads.forEach((h, i) => { h.textContent = BASES[i]; });
  }
  function showHint() {
    clearHint();
    const codon = MRNA[state.idx]; if (!codon) return;
    const r = BASES.indexOf(codon[0]), c = BASES.indexOf(codon[1]);
    rowHeads[r].classList.add("dc-hh"); colHeads[c].classList.add("dc-hh");
    rowHeads[r].textContent = `▶ ${codon[0]}`; colHeads[c].textContent = `▼ ${codon[1]}`;
    cells[codon[0] + codon[1]].classList.add("dc-hit");
    say(fmt(T.hintMsg, { b1: codon[0], b2: codon[1], b3: codon[2] }));
  }

  function renderOut() {
    out.replaceChildren();
    const parts = [];
    MRNA.forEach((codon, i) => {
      const li = el("li");
      const shown = i < state.revealed.length;
      const isStop = CODE[codon].one === "*";
      const l = el("span", { class: "dc-l", "aria-hidden": "true" });
      let tag = "", label = T.blank;
      if (shown && isStop) { l.className += " dc-end"; l.textContent = "■"; tag = T.stopSignal; label = T.stopSignal; }
      else if (shown) {
        const one = state.revealed[i];
        l.className += " dc-on" + (i === 0 ? " dc-start" : ""); l.textContent = one;
        label = one; if (i === 0) { tag = T.startSignal; label = `${one}, ${T.startSignal}`; }
      } else l.textContent = "_";
      parts.push(label);
      li.setAttribute("aria-label", label);
      li.append(l);
      if (tag) li.append(el("span", { class: "dc-tag", "aria-hidden": "true", text: tag }));
      out.append(li);
    });
    out.setAttribute("aria-label", fmt(T.messageLabel, { msg: parts.join("; ") }));
  }

  function render() {
    const done = state.revealed.length >= MRNA.length;
    [s2, outFs, table, tkey].forEach((n) => { n.hidden = !state.step1; });
    if (state.step1 && !done) {
      const codon = MRNA[state.idx];
      cur.textContent = fmt(T.currentCodon, { n: state.idx + 1, total: MRNA.length, codon });
      pickLegend.textContent = fmt(T.pickLegend, { codon: spell(codon) });
    } else { cur.textContent = ""; pickLegend.textContent = ""; }
    [hintBtn, revBtn, ...Object.values(pickBtns)].forEach((b) => b.setAttribute("aria-disabled", String(done)));
    renderOut();
  }

  function pick(k) {
    const codon = MRNA[state.idx], want = CODE[codon].one;
    const name = k === "*" ? "stop" : AMINO_ACIDS[k][1];
    if (k === want) {
      state.revealed.push(k); state.idx = state.revealed.length; clearHint(); render();
      say(want === "*" ? `${fmt(T.correctStop, { codon })} ${T.finalMsg}` : fmt(T.correct, { codon, name }));
    } else say(fmt(k === "*" ? T.wrongStop : T.wrong, { codon, name }));
  }
  function unlock() {
    state.step1 = true; render();
    say(fmt(T.step1Ok, { codons: MRNA.join(" ") }));
  }

  input.addEventListener("input", () => {
    const raw = input.value.toUpperCase().replace(/\s+/g, "");
    const clean = raw.replace(/[^ACGU]/g, "");
    input.value = clean;
    const want = MRNA.join("");
    if (clean !== raw) say(T.onlyLetters);
    else if (clean === want) unlock();
    else if (clean.length >= want.length) say(T.step1Bad);
    else say(fmt(T.step1Prog, { n: clean.length, total: want.length }), false);
  });
  tBtn.addEventListener("click", () => { input.value = MRNA.join(""); unlock(); });
  hintBtn.addEventListener("click", () => { if (state.revealed.length < MRNA.length) showHint(); });
  revBtn.addEventListener("click", () => {
    if (state.revealed.length >= MRNA.length) return;
    state.revealed = MRNA.map((c) => CODE[c].one); state.idx = MRNA.length; clearHint(); render();
    say(`${T.revealed} ${T.finalMsg}`);
  });
  resetBtn.addEventListener("click", () => {
    Object.assign(state, { step1: false, idx: 0, revealed: [] });
    input.value = ""; clearHint(); render(); say("", false);
  });

  render();
  return root;
}
