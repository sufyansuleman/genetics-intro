// "Edit the gene". Usage in an OJS cell:
//   import {editGene} from "../components/edit-gene.js"
//   editGene()
import { strings } from "./strings.js";
import { CODE } from "./genetic-code.js";

const T = strings.editGene;
let uid = 0;

// Start of human HBB (coding strand): Met-Val-His-Leu-Thr-Pro-Glu-Glu-Lys-Ser-Ala-stop.
// Codon 7 (GAG, Glu) is the sickle position (HGVS numbering counts the start Met as 1).
export const REFERENCE = "ATGGTGCATCTGACTCCTGAGGAGAAGTCTGCCTAA";
const MAX_LEN = 48;
const fmt = (s, o) => s.replace(/\{(\w+)\}/g, (_, k) => o[k]);
const unit = (n) => (n === 1 ? T.aminoAcidOne : T.aminoAcidMany);

// Presets. The frameshift deletes the C of codon 4 (CTG): ATG GTG CAT TGA ... reads Met-Val-His-STOP.
export const PRESETS = [
  { key: "silent", sel: 20, edit: (s) => s.slice(0, 20) + "A" + s.slice(21) },
  { key: "sickle", sel: 19, edit: (s) => s.slice(0, 19) + "T" + s.slice(20) },
  { key: "nonsense", sel: 24, edit: (s) => s.slice(0, 24) + "T" + s.slice(25) },
  { key: "frameshift", sel: 9, edit: (s) => s.slice(0, 9) + s.slice(10) },
  { key: "inframe", sel: 21, edit: (s) => s.slice(0, 21) + s.slice(24) },
];

// Translate a coding DNA string from its first codon (must be ATG) to the first stop.
export function translateSeq(seq) {
  const codons = [];
  for (let p = 0; p < seq.length; p += 3) codons.push(seq.slice(p, p + 3));
  const full = codons.filter((c) => c.length === 3).length;
  const start = codons[0] === "ATG";
  const aa = []; // one entry per full codon: {codon, three, one, stop}
  let stopIndex = -1;
  if (start) {
    for (let i = 0; i < full; i++) {
      const info = CODE[codons[i].replace(/T/g, "U")];
      aa.push({ codon: codons[i], three: info.three, one: info.one, stop: info.one === "*" });
      if (info.one === "*") { stopIndex = i; break; }
    }
  }
  // n = number of amino acids made (stop not counted)
  const n = stopIndex >= 0 ? stopIndex : aa.length;
  return { codons, full, start, aa, stopIndex, n, stopped: stopIndex >= 0 };
}

// Flags for items of b that are not matched in a (equal length: position by position; otherwise LCS).
export function diffMarks(a, b) {
  if (a.length === b.length) return b.map((x, i) => x !== a[i]);
  const n = a.length, m = b.length;
  const d = Array.from({ length: n + 1 }, () => new Array(m + 1).fill(0));
  for (let i = 1; i <= n; i++) for (let j = 1; j <= m; j++)
    d[i][j] = a[i - 1] === b[j - 1] ? d[i - 1][j - 1] + 1 : Math.max(d[i - 1][j], d[i][j - 1]);
  const marks = new Array(m).fill(true);
  let i = n, j = m;
  while (i > 0 && j > 0) {
    if (a[i - 1] === b[j - 1]) { marks[j - 1] = false; i--; j--; }
    else if (d[i - 1][j] >= d[i][j - 1]) i--;
    else j--;
  }
  return marks;
}

// Compare an edited sequence with the reference. Returns {kind, ...details}.
export function analyze(ref, seq) {
  const r = translateSeq(ref), s = translateSeq(seq);
  if (seq === ref) return { kind: "unchanged", n: r.n, ref: r.n };
  if (!s.start) return { kind: "startLost", n: 0, ref: r.n };
  const net = seq.length - ref.length;
  if (net % 3 !== 0) return { kind: "frameshift", n: s.n, ref: r.n, stopped: s.stopped, net };
  if (net === 0) {
    const endR = r.stopped ? r.stopIndex : r.full - 1;
    const endS = s.stopped ? s.stopIndex : s.full - 1;
    const end = Math.min(endR, endS);
    const changed = [];
    for (let i = 0; i <= end; i++) if (r.codons[i] !== s.codons[i]) changed.push(i);
    const effects = changed.map((i) => {
      const a = r.aa[i], b = s.aa[i];
      if (a.one === b.one) return { kind: "silent" };
      if (b.stop) return { kind: "nonsense", n: s.n, ref: r.n };
      if (a.stop) return { kind: "stopLost", n: s.n, ref: r.n };
      return { kind: "missense", from: a.three, to: b.three, pos: i + 1 };
    });
    const real = effects.filter((e) => e.kind !== "silent");
    if (real.length === 0) return { kind: "silent", n: s.n, ref: r.n };
    if (changed.length === 1) return real[0];
    return { kind: "several", n: s.n, ref: r.n };
  }
  const k = Math.abs(net) / 3;
  if (s.n === r.n + net / 3 && s.stopped === r.stopped)
    return { kind: net > 0 ? "inFrameIns" : "inFrameDel", n: k, ref: r.n, len: s.n };
  return { kind: "several", n: s.n, ref: r.n };
}

// Okabe-Ito: blue #0072B2, orange #E69F00, vermillion #D55E00.
const CSS = `
.eg { font-family: inherit; max-width: 40rem; margin: 1rem 0; position: relative; }
.eg fieldset { border: 1px solid #adb5bd; border-radius: 4px; margin: 0 0 .75rem; padding: .5rem .75rem; min-width: 0; }
.eg legend { font-weight: 600; font-size: 1rem; padding: 0 .25rem; width: auto; float: none; margin: 0; }
.eg .eg-row { display: flex; flex-wrap: wrap; align-items: center; gap: .5rem; margin: .25rem 0; }
.eg button, .eg select { min-height: 2.5rem; border: 2px solid #000; border-radius: 4px; font: inherit; }
.eg button.eg-ctl { padding: .3rem .8rem; background: #fff; color: #000; font-weight: 700; cursor: pointer; }
.eg button.eg-ctl[aria-disabled=true] { background: #e9ecef; color: #495057; border-color: #6c757d; cursor: not-allowed; }
.eg select { padding: .25rem .4rem; background: #fff; }
.eg button:focus-visible, .eg select:focus-visible { outline: 3px solid #0072B2; outline-offset: 2px; }
.eg .eg-note { font-size: .85rem; margin: .25rem 0; }
.eg ol.eg-seq { list-style: none; display: flex; flex-wrap: wrap; gap: .5rem .4rem; padding: 0; margin: .25rem 0; }
.eg ol.eg-seq li { display: flex; flex-direction: column; align-items: center; margin: 0; padding: 0; }
.eg .eg-num { font-size: .75rem; color: #343a40; }
.eg .eg-box { display: flex; border: 2px solid #000; border-radius: 3px; background: #f1f3f5; }
.eg .eg-l { width: 1.75rem; min-width: 1.75rem; height: 2.5rem; padding: 0; border: 0; border-radius: 0; background: transparent;
  font: 700 1.2rem monospace; color: #000; cursor: pointer; }
.eg .eg-l + .eg-l { border-left: 1px solid #adb5bd; }
.eg .eg-l.eg-sel { box-shadow: inset 0 0 0 3px #0072B2; background: #e6f1f8; }
.eg .eg-l.eg-chg { background: #E69F00; outline: 2px solid #000; outline-offset: -2px; }
.eg .eg-l.eg-chg.eg-sel { box-shadow: inset 0 0 0 4px #0072B2; }
.eg .eg-l:focus-visible { outline: 3px solid #000; outline-offset: -3px; }
.eg .eg-aa { margin-top: .2rem; width: 100%; box-sizing: border-box; min-height: 2.6rem; text-align: center; border: 2px solid #009E73;
  background: #e0f4ee; border-radius: 3px; padding: .1rem .15rem; font-weight: 700; font-size: .95rem; line-height: 1.15; }
.eg .eg-aa small { display: block; font-size: .75rem; font-weight: 400; }
.eg .eg-aa.eg-chg { background: #E69F00; border: 2px solid #000; }
.eg .eg-aa.eg-stop { background: #fbe9dd; border: 3px solid #D55E00; }
.eg li.eg-after .eg-box { border-style: dashed; border-color: #6c757d; opacity: .55; }
.eg li.eg-after .eg-aa { border: 2px dashed #6c757d; background: #fff; color: #495057; opacity: .55; font-weight: 400; }
.eg .eg-chain { font-weight: 600; margin: .25rem 0 .5rem; overflow-wrap: anywhere; }
.eg .eg-result { border-left: 6px solid #0072B2; padding: .25rem .75rem; margin: .5rem 0; background: #f8f9fa; }
.eg .eg-label { font-weight: 700; font-size: 1.05rem; margin: 0; }
.eg .eg-narr { font-size: .85rem; margin: 0 0 .25rem; color: #343a40; }
.eg .eg-expl { margin: .25rem 0; }
@media (max-width: 400px) { .eg fieldset { padding: .4rem .5rem; } }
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

export function editGene() {
  const id = `eg${++uid}`;
  const state = { seq: REFERENCE, sel: 0, narr: "", insertBase: "A" };
  const root = el("div", { class: "eg", role: "group", "aria-label": T.title });
  root.append(el("style", { text: CSS }));
  root.append(el("p", { text: T.intro }));

  const seqFs = el("fieldset");
  seqFs.append(el("legend", { text: T.sequenceLabel }));
  const seqList = el("ol", { class: "eg-seq", "aria-label": T.sequenceLabel });
  const chain = el("p", { class: "eg-chain" });
  seqFs.append(seqList, el("p", { class: "eg-note", id: `${id}-help`, text: T.help }),
    el("p", { class: "eg-note", text: T.key }));

  const select = el("select", { id: `${id}-ins`, "aria-label": T.insertLetter });
  ["A", "C", "G", "T"].forEach((b) => select.append(el("option", { value: b, text: b })));
  select.addEventListener("change", () => { state.insertBase = select.value; });
  const insBtn = el("button", { type: "button", class: "eg-ctl", text: T.insertBtn });
  const delBtn = el("button", { type: "button", class: "eg-ctl", text: T.deleteBtn });
  const resetBtn = el("button", { type: "button", class: "eg-ctl", text: T.resetBtn });
  const edit = el("div", { class: "eg-row" },
    el("label", { for: `${id}-ins`, text: T.insertLetter }), select, insBtn, delBtn, resetBtn);

  const presetFs = el("fieldset");
  presetFs.append(el("legend", { text: T.presetsLegend }));
  const presetRow = el("div", { class: "eg-row" });
  PRESETS.forEach((p) => {
    const b = el("button", { type: "button", class: "eg-ctl", text: T.presets[p.key] });
    b.addEventListener("click", () => {
      state.seq = p.edit(REFERENCE);
      state.sel = p.sel;
      state.narr = fmt(T.narration.preset, { name: T.presets[p.key] });
      render(false);
    });
    presetRow.append(b);
  });
  presetFs.append(presetRow);

  const result = el("div", { class: "eg-result", role: "status", "aria-live": "polite" });
  root.append(presetFs, seqFs, edit, chain, result);

  const clamp = () => { state.sel = Math.max(0, Math.min(state.sel, state.seq.length - 1)); };

  function substitute(base) {
    const pos = state.sel + 1, from = state.seq[state.sel];
    if (from === base) { state.narr = fmt(T.narration.same, { pos, to: base }); render(true); return; }
    state.seq = state.seq.slice(0, state.sel) + base + state.seq.slice(state.sel + 1);
    state.narr = fmt(T.narration.subst, { pos, from, to: base });
    render(true);
  }
  function insertAfter(focus) {
    if (state.seq.length >= MAX_LEN) { state.narr = T.narration.cannotInsert; render(focus); return; }
    const base = state.insertBase;
    state.seq = state.seq.slice(0, state.sel + 1) + base + state.seq.slice(state.sel + 1);
    state.narr = fmt(T.narration.insert, { base, pos: state.sel + 1 });
    state.sel += 1;
    render(focus);
  }
  function deleteSel(focus) {
    if (state.seq.length <= 3) { state.narr = T.narration.cannotDelete; render(focus); return; }
    const base = state.seq[state.sel];
    state.seq = state.seq.slice(0, state.sel) + state.seq.slice(state.sel + 1);
    state.narr = fmt(T.narration.delete, { base, pos: state.sel + 1 });
    clamp();
    render(focus);
  }
  insBtn.addEventListener("click", () => insertAfter(false));
  delBtn.addEventListener("click", () => deleteSel(false));
  resetBtn.addEventListener("click", () => {
    state.seq = REFERENCE; state.sel = 0; state.narr = T.narration.reset; render(false);
  });

  function onKey(e) {
    const k = e.key;
    if (e.ctrlKey || e.metaKey || e.altKey) return;
    if (k === "ArrowRight") { state.sel = Math.min(state.sel + 1, state.seq.length - 1); }
    else if (k === "ArrowLeft") { state.sel = Math.max(state.sel - 1, 0); }
    else if (k === "Home") { state.sel = 0; }
    else if (k === "End") { state.sel = state.seq.length - 1; }
    else if (/^[acgtACGT]$/.test(k)) { e.preventDefault(); substitute(k.toUpperCase()); return; }
    else if (k === "Delete" || k === "Backspace") { e.preventDefault(); deleteSel(true); return; }
    else if (k === "Insert") { e.preventDefault(); insertAfter(true); return; }
    else return;
    e.preventDefault();
    state.narr = "";
    render(true);
  }

  function render(focusLetter) {
    clamp();
    const ref = translateSeq(REFERENCE), s = translateSeq(state.seq);
    const letterMarks = diffMarks(REFERENCE.split(""), state.seq.split(""));
    const refKeys = ref.aa.map((a) => a.one);
    const aaMarks = diffMarks(refKeys, s.aa.map((a) => a.one));
    const info = analyze(REFERENCE, state.seq);

    seqList.replaceChildren();
    let focusBtn = null;
    s.codons.forEach((cod, ci) => {
      const afterStop = !s.start || (s.stopped && ci > s.stopIndex);
      const li = el("li", { class: afterStop || cod.length < 3 ? "eg-after" : "" });
      li.append(el("span", { class: "eg-num", "aria-hidden": "true", text: String(ci + 1) }));
      const box = el("div", { class: "eg-box", role: "group", "aria-label": fmt(T.codonLabel, { n: ci + 1 }) });
      cod.split("").forEach((ch, k) => {
        const idx = ci * 3 + k;
        const changed = letterMarks[idx];
        const label = fmt(T.letterLabel, { pos: idx + 1, base: ch, codon: ci + 1 }) + (changed ? `, ${T.letterChanged}` : "");
        const b = el("button", {
          type: "button", class: `eg-l${idx === state.sel ? " eg-sel" : ""}${changed ? " eg-chg" : ""}`,
          "aria-label": label, "aria-describedby": `${id}-help`, tabindex: idx === state.sel ? "0" : "-1", text: ch,
        });
        b.addEventListener("click", () => { state.sel = idx; state.narr = ""; render(true); });
        b.addEventListener("keydown", onKey);
        if (idx === state.sel) focusBtn = b;
        box.append(b);
      });
      li.append(box);
      const a = s.aa[ci];
      let aaEl;
      if (cod.length < 3) {
        aaEl = el("div", { class: "eg-aa", "aria-label": fmt(T.aaIncomplete, { n: `${ci * 3 + 1}–${ci * 3 + cod.length}` }), text: T.none });
      } else if (!a) {
        aaEl = el("div", { class: "eg-aa", "aria-label": fmt(T.aaAfter, { n: ci + 1 }), text: T.none });
      } else if (a.stop) {
        aaEl = el("div", { class: "eg-aa eg-stop", "aria-label": fmt(T.aaStop, { n: ci + 1 }), text: T.stop });
      } else {
        aaEl = el("div", { class: `eg-aa${aaMarks[ci] ? " eg-chg" : ""}`, "aria-label": fmt(T.aaLabel, { n: ci + 1, name: `${CODE[a.codon.replace(/T/g, "U")].name}${aaMarks[ci] ? `, ${T.letterChanged}` : ""}` }) },
          document.createTextNode(a.three), el("small", { text: a.one }));
      }
      li.append(aaEl);
      seqList.append(li);
    });

    chain.textContent = `${T.proteinLabel}: ${s.aa.filter((a) => !a.stop).map((a) => a.three).join("–") || T.chainNone}${s.stopped ? `–${T.stop}` : ""}`;

    const explain = fmt(T.explain[info.kind === "frameshift" ? (info.stopped ? "frameshiftStop" : "frameshiftNoStop") : info.kind], {
      n: info.n, ref: info.ref, from: info.from, to: info.to, pos: info.pos, unit: unit(info.n),
    });
    const sig = `${state.narr}|${info.kind}|${explain}`;
    if (sig !== state.sig) {  // only touch the live region when its text changes
      state.sig = sig;
      result.replaceChildren(
        ...(state.narr ? [el("p", { class: "eg-narr", text: state.narr })] : []),
        el("p", { class: "eg-label", text: T.labels[info.kind] }),
        el("p", { class: "eg-expl", text: explain }));
    }
    delBtn.setAttribute("aria-disabled", String(state.seq.length <= 3));
    insBtn.setAttribute("aria-disabled", String(state.seq.length >= MAX_LEN));
    if (focusLetter && focusBtn) focusBtn.focus();
  }

  render(false);
  return root;
}
