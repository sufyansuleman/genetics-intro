// Frequency and effect map: place seven variants on a chart of how common (x) against how big the effect (y).
// Select a variant, then select a region. Not scored. Usage in an OJS cell:
//   import {freqEffectMap} from "../components/freq-effect-map.js"
//   freqEffectMap()
import { strings } from "./strings.js";

const T = strings.freqEffectMap;
let uid = 0;

const CSS = `
.fm { font-family: inherit; max-width: 44rem; margin: 1rem 0; }
.fm button { font: inherit; color: #000; cursor: pointer; border: 2px solid #6c757d; border-radius: 4px; background: #f1f3f5;
  min-height: 2.75rem; padding: .4rem .7rem; }
.fm button:focus-visible { outline: 3px solid #E69F00; outline-offset: 2px; }
.fm fieldset { border: 1px solid #adb5bd; border-radius: 4px; margin: 0 0 .75rem; padding: .5rem .75rem; min-width: 0; }
.fm legend { font-weight: 600; font-size: 1rem; padding: 0 .25rem; width: auto; float: none; margin: 0; }
.fm .fm-items { display: flex; flex-wrap: wrap; gap: .5rem; }
.fm .fm-item { text-align: left; display: flex; flex-direction: column; align-items: flex-start; }
.fm .fm-item small { font-size: .8rem; }
.fm .fm-item[aria-pressed="true"] { border-color: #0072B2; background: #e6f1f8; font-weight: 700; box-shadow: inset 0 0 0 2px #0072B2; }
.fm .fm-chart { display: grid; grid-template-columns: 1.6rem repeat(3, minmax(0, 1fr)); grid-template-rows: repeat(3, auto) auto;
  gap: .35rem; margin: 0 0 .75rem; }
.fm .fm-y { writing-mode: vertical-rl; transform: rotate(180deg); text-align: center; font-weight: 600; font-size: .85rem; }
.fm .fm-x { font-weight: 600; font-size: .85rem; text-align: center; align-self: start; }
.fm .fm-region { display: flex; flex-direction: column; align-items: stretch; justify-content: flex-start; text-align: left;
  min-height: 7.5rem; padding: .4rem; font-size: .85rem; background: #fff; }
.fm .fm-region b { display: block; margin: 0 0 .3rem; }
.fm .fm-region[data-r="rareLarge"] { background: #fdf0e8; }
.fm .fm-region[data-r="low"] { background: #fff8e1; }
.fm .fm-region[data-r="commonSmall"] { background: #e6f1f8; }
.fm .fm-region[data-r="commonLarge"] { background: #e8f6f1; }
.fm .fm-chips { display: flex; flex-direction: column; gap: .25rem; }
.fm .fm-chip { display: block; font-size: .8rem; font-weight: 600; background: #fff; border: 2px solid #000; border-radius: 4px; padding: .1rem .35rem; }
.fm .fm-chip[data-ok="0"] { border-style: dashed; }
.fm .fm-empty { border: 2px dashed #6c757d; border-radius: 4px; padding: .4rem; font-size: .8rem; background: repeating-linear-gradient(135deg, #fff 0 6px, #f1f3f5 6px 12px); }
.fm .fm-sr { position: absolute; width: 1px; height: 1px; overflow: hidden; clip: rect(0 0 0 0); white-space: nowrap; }
.fm .fm-live { font-size: .95rem; min-height: 4.5em; margin: .5rem 0; padding: .4rem .7rem; border-left: 4px solid #6c757d; }
.fm .fm-live[data-ok="1"] { border-left-color: #009E73; }
.fm .fm-live[data-ok="0"] { border-left-color: #D55E00; border-left-style: dashed; }
.fm .fm-note, .fm .fm-key { font-size: .85rem; }
@media (max-width: 400px) { .fm .fm-region { padding: .25rem; font-size: .75rem; } .fm .fm-chip { font-size: .72rem; } }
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
const regionLabel = (rid) => T.regions.find((r) => r.id === rid).label;

// Name as text nodes with the gene symbol in italics.
function nameNodes(item) {
  if (!item.italic) return [document.createTextNode(item.name)];
  const k = item.name.indexOf(item.italic);
  return [document.createTextNode(item.name.slice(0, k)), el("i", { text: item.italic }),
    document.createTextNode(item.name.slice(k + item.italic.length))];
}

export function freqEffectMap() {
  const id = `fm${++uid}`;
  const state = { sel: null, placed: {} };
  const root = el("div", { class: "fm", role: "group", "aria-label": T.title });

  const itemBtns = T.items.map((it) => {
    const b = el("button", { type: "button", class: "fm-item", "aria-pressed": "false" });
    b.addEventListener("click", () => selectItem(it.id));
    return b;
  });
  const itemSet = el("fieldset", {}, el("legend", { text: T.itemsLegend }), el("div", { class: "fm-items" }, ...itemBtns));

  const chipBoxes = {}, regionBtns = {};
  const cell = (rid, row, col) => {
    const box = el("span", { class: "fm-chips" });
    chipBoxes[rid] = box;
    const b = el("button", { type: "button", class: "fm-region", "data-r": rid }, el("b", { text: regionLabel(rid) }), box);
    b.style.gridRow = String(row); b.style.gridColumn = String(col);
    b.addEventListener("click", () => place(rid));
    regionBtns[rid] = b;
    return b;
  };
  const yl = (row, text) => { const d = el("div", { class: "fm-y", text }); d.style.gridRow = String(row); d.style.gridColumn = "1"; return d; };
  const xl = (col, text, align) => { const d = el("div", { class: "fm-x", text }); d.style.gridRow = "4"; d.style.gridColumn = String(col); if (align) d.style.textAlign = align; return d; };
  const empty = el("div", { class: "fm-empty", text: T.emptyNote });
  empty.style.gridRow = "3"; empty.style.gridColumn = "2";
  const chart = el("div", { class: "fm-chart" },
    yl(1, T.yHigh), yl(2, T.yAxis), yl(3, T.yLow),
    cell("rareLarge", 1, 2), cell("commonLarge", 1, 4), cell("low", 2, 3), cell("commonSmall", 3, 4), empty,
    xl(2, T.xLow, "left"), xl(3, T.xAxis), xl(4, T.xHigh, "right"));
  const chartSet = el("fieldset", {}, el("legend", { text: T.chartLegend }), chart);

  const reset = el("button", { type: "button", text: T.reset });
  // One persistent live region, updated in place.
  const live = el("p", { class: "fm-live", role: "status", "aria-live": "polite" });
  root.append(el("style", { text: CSS }), el("p", { text: T.intro }), itemSet, chartSet, live,
    el("p", {}, reset), el("p", { class: "fm-key", text: T.key }), el("p", { class: "fm-note", text: T.note }));

  const isOk = (it) => it.ok.includes(state.placed[it.id]);
  const correctCount = () => T.items.filter((it) => state.placed[it.id] && isOk(it)).length;
  const setLive = (text, ok = "") => { live.textContent = text; live.dataset.ok = ok; };

  function render() {
    T.items.forEach((it, k) => {
      const b = itemBtns[k], r = state.placed[it.id];
      b.setAttribute("aria-pressed", String(state.sel === it.id));
      const status = r ? fmt(isOk(it) ? T.statusPlaced : T.statusWrong, { region: regionLabel(r) }) : T.statusNone;
      b.replaceChildren(el("span", {}, ...nameNodes(it)), el("small", { text: status }));
    });
    for (const r of T.regions) {
      const chips = T.items.filter((it) => state.placed[it.id] === r.id).map((it) => {
        const ok = isOk(it);
        return el("span", { class: "fm-chip", "data-ok": ok ? "1" : "0" },
          el("span", { "aria-hidden": "true", text: ok ? "✓ " : "✗ " }), ...nameNodes(it),
          el("span", { class: "fm-sr", text: ` (${ok ? T.markOk : T.markWrong})` }));
      });
      chipBoxes[r.id].replaceChildren(...chips);
    }
  }

  function selectItem(iid) {
    state.sel = state.sel === iid ? null : iid;
    render();
    const it = T.items.find((x) => x.id === iid);
    setLive(state.sel ? fmt(T.selected, { item: it.name }) : T.selectPrompt);
  }

  function place(rid) {
    if (!state.sel) { setLive(T.needItem); return; }
    const it = T.items.find((x) => x.id === state.sel);
    state.placed[it.id] = rid;
    state.sel = null;
    render();
    const ok = isOk(it), n = T.items.length, k = correctCount();
    const msg = fmt(ok ? T.correct : T.wrong, { item: it.name, region: regionLabel(rid), text: ok ? it.right : it.wrong });
    setLive(`${msg} ${k === n ? fmt(T.allDone, { n }) : fmt(T.progress, { k, n })}`, ok ? "1" : "0");
  }

  reset.addEventListener("click", () => { state.sel = null; state.placed = {}; render(); setLive(T.liveReset); });

  render();
  setLive(T.selectPrompt);
  return root;
}
