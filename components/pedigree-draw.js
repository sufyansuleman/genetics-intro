// Shared pedigree drawing helper (NSGC conventions). Pure functions that return SVG markup
// strings, so it works in the browser widgets and in Node scripts that make the static figures.
//   square = male, circle = female; black fill = affected; left half black = carrier (recessive);
//   vertical line = has a dominant variant, no symptoms;
//   slash = deceased; double line = partners who are blood relatives.
// Names: "|" marks a line break. People: { id, sex: "m"|"f", gen (0-based), x (slot units), affected, carrier, noSymptoms, deceased,
//           parents: [id, id], partner: id, consanguineous, name, proband }

export const INK = "#000";
export const ROMAN = ["I", "II", "III", "IV", "V", "VI"];

const n = (v) => Math.round(v * 10) / 10;

export function symbolSvg({ x, y, sex, affected = false, carrier = false, noSymptoms = false, deceased = false, size = 36 }) {
  const r = size / 2;
  const fill = affected ? INK : "#fff";
  let s = sex === "m"
    ? `<rect x="${n(x - r)}" y="${n(y - r)}" width="${size}" height="${size}" fill="${fill}" stroke="${INK}" stroke-width="2"/>`
    : `<circle cx="${n(x)}" cy="${n(y)}" r="${r}" fill="${fill}" stroke="${INK}" stroke-width="2"/>`;
  if (carrier && !affected) {
    s += sex === "m"
      ? `<rect x="${n(x - r)}" y="${n(y - r)}" width="${n(r)}" height="${size}" fill="${INK}"/>`
      : `<path d="M${n(x)},${n(y - r)} A${r},${r} 0 0 0 ${n(x)},${n(y + r)} Z" fill="${INK}"/>`;
  }
  if (noSymptoms && !affected) s += lineSvg(x, y - r, x, y + r);
  if (deceased) {
    s += `<line x1="${n(x - r - 5)}" y1="${n(y + r + 5)}" x2="${n(x + r + 5)}" y2="${n(y - r - 5)}" stroke="${INK}" stroke-width="2"/>`;
  }
  return s;
}

export function lineSvg(x1, y1, x2, y2, extra = "") {
  return `<line x1="${n(x1)}" y1="${n(y1)}" x2="${n(x2)}" y2="${n(y2)}" stroke="${INK}" stroke-width="2"${extra ? " " + extra : ""}/>`;
}

// Proband arrow: tip touches the lower-left of the symbol, letter P at the tail.
export function probandSvg({ x, y, sex, size = 36, fontSize = 16 }) {
  const r = size / 2;
  const d = (sex === "m" ? r : r * 0.72) + 3;
  const tx = x - d, ty = y + d;            // tip
  const ax = tx - 24, ay = ty + 24;        // tail
  const head = `${n(tx)},${n(ty)} ${n(tx - 11)},${n(ty + 3)} ${n(tx - 3)},${n(ty + 11)}`;
  return lineSvg(ax, ay, tx - 3, ty + 3) +
    `<polygon points="${head}" fill="${INK}"/>` +
    `<text x="${n(ax - 6)}" y="${n(ay + 12)}" font-size="${fontSize}" font-weight="700" text-anchor="middle">P</text>`;
}

export function wrapSvg(body, w, h, { title = "", desc = "", defs = "", maxWidth = "" } = {}) {
  const style = maxWidth ? ` style="max-width:${maxWidth}px;width:100%;height:auto"` : "";
  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${n(w)} ${n(h)}" width="${n(w)}" height="${n(h)}"${style} role="img" aria-labelledby="t d" font-family="Helvetica, Arial, sans-serif">` +
    `<title id="t">${title}</title><desc id="d">${desc}</desc>${defs}${body}</svg>`;
}

export function pedigreeSvg(people, o = {}) {
  const size = o.size ?? 36, unit = o.unit ?? 70, names = !!o.names, fs = o.fontSize ?? 16;
  const pitch = o.pitch ?? (names ? 110 : 88);
  const left = o.left ?? 44, top = o.top ?? size / 2 + 10;
  const minX = Math.min(...people.map((p) => p.x)), maxX = Math.max(...people.map((p) => p.x));
  const maxLines = Math.max(1, ...people.map((p) => (p.name ? p.name.split("|").length : 1)));
  const maxG = Math.max(...people.map((p) => p.gen));
  const X = (x) => left + size / 2 + 10 + (x - minX) * unit;
  const Y = (g) => top + g * pitch;
  const byId = Object.fromEntries(people.map((p) => [p.id, p]));
  const r = size / 2;

  // Couples: declared partners, partners implied by shared children, and extras (e.g. engaged).
  const couples = new Map();
  const key = (a, b) => [a, b].sort().join("|");
  const addCouple = (a, b, extra = {}) => {
    const k = key(a, b);
    couples.set(k, { ...(couples.get(k) || {}), a, b, ...extra });
  };
  people.forEach((p) => { if (p.partner) addCouple(p.id, p.partner, p.consanguineous ? { double: true } : {}); });
  people.forEach((p) => { if (p.parents) addCouple(p.parents[0], p.parents[1]); });
  (o.extraCouples || []).forEach((c) => addCouple(c.a, c.b, c));

  const info = { size, X, Y, pos: {}, couples: {} };
  people.forEach((p) => { info.pos[p.id] = { x: X(p.x), y: Y(p.gen) }; });

  let coupleSvg = "", sibSvg = "", labelSvg = "";
  for (const [k, c] of couples) {
    const A = byId[c.a], B = byId[c.b];
    const [L, R] = A.x <= B.x ? [A, B] : [B, A];
    const y = Y(L.gen), x1 = X(L.x) + r, x2 = X(R.x) - r, mx = (X(L.x) + X(R.x)) / 2;
    const dash = c.dashed ? `stroke-dasharray="6 4"` : "";
    if (c.double) coupleSvg += lineSvg(x1, y - 3, x2, y - 3) + lineSvg(x1, y + 3, x2, y + 3);
    else coupleSvg += lineSvg(x1, y, x2, y, dash);
    if (c.label) labelSvg += `<text x="${n(mx)}" y="${n(y - (c.double ? 11 : 8))}" font-size="${fs}" text-anchor="middle" font-style="italic">${c.label}</text>`;
    const kids = people.filter((p) => p.parents && key(p.parents[0], p.parents[1]) === k);
    const barY = Y(L.gen + 1) - r - 16;
    info.couples[k] = { mx, y, barY, kids: kids.map((p) => p.id), a: c.a, b: c.b };
    if (!kids.length) continue;
    const xs = kids.map((p) => X(p.x));
    sibSvg += lineSvg(mx, y, mx, barY);
    const lo = Math.min(mx, ...xs), hi = Math.max(mx, ...xs);
    if (hi > lo) sibSvg += lineSvg(lo, barY, hi, barY);
    kids.forEach((p) => { sibSvg += lineSvg(X(p.x), barY, X(p.x), Y(p.gen) - r); });
  }

  let symSvg = "", nameSvg = "";
  people.forEach((p) => {
    const x = X(p.x), y = Y(p.gen);
    symSvg += `<g id="${p.id}">` + symbolSvg({ x, y, sex: p.sex, affected: p.affected, carrier: p.carrier, noSymptoms: p.noSymptoms, deceased: p.deceased, size });
    if (p.proband) symSvg += probandSvg({ x, y, sex: p.sex, size, fontSize: fs });
    symSvg += `</g>`;
    if (names && p.name) {   // "|" in a name starts a new line
      const lines = p.name.split("|");
      nameSvg += `<text x="${n(x)}" y="${n(y + r + fs + 3)}" font-size="${fs}" text-anchor="middle">` +
        lines.map((t, i) => `<tspan x="${n(x)}" dy="${i ? fs + 2 : 0}">${t}</tspan>`).join("") + `</text>`;
    }
  });

  let numSvg = "";
  for (let g = 0; g <= maxG; g++) numSvg += `<text x="8" y="${n(Y(g) + 7)}" font-size="${fs + 4}" font-weight="700">${ROMAN[g]}</text>`;

  const width = X(maxX) + r + (o.right ?? 24);
  const height = Y(maxG) + r + (names ? 22 + (fs + 2) * maxLines : 18) + (o.bottom ?? 0);
  const under = o.underlay ? o.underlay(info) : "";
  const body = under +
    `<g id="numerals" fill="${INK}">${numSvg}</g>` +
    `<g id="partner-lines" fill="none">${coupleSvg}</g>` +
    `<g id="sibship-lines" fill="none">${sibSvg}</g>` +
    `<g id="symbols">${symSvg}</g>` +
    `<g id="names" fill="${INK}">${nameSvg}${labelSvg}</g>`;
  return { body, width, height, info };
}
