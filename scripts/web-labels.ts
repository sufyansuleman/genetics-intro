// Post-render script (runs under Quarto's bundled Deno). Web pages only.
// Figure and table numbers follow the chapter numbers of the book: 0.1, 4.2, A1.3.
// Quarto itself counts the Introduction as unnumbered and A1 and A2 as chapters 11 and 12.
// A period and not a colon stands after the number in a caption, as in the PDF.
// Running it twice changes nothing.

const out = (Deno.env.get("QUARTO_PROJECT_OUTPUT_DIR") ?? "_book").replaceAll("\\", "/");
const gap = "(?:&nbsp;|\\u00a0| )(?:<span>)?";
const advanced = new RegExp(`((?:Figure|Table)${gap})1([12])(?=\\.\\d)`, "g");
const caption = new RegExp(`((?:Figure|Table)${gap}A?\\d[\\d.]*):(?=\\s)`, "g");
const plain = new RegExp(`((?:Figure|Table)${gap})(\\d+)(?![\\d.]*\\d)`, "g");
const linkToIntro = /<a [^>]*00-introduction\.html#(?:fig|tbl)-[^>]*>.*?<\/a>/gs;

function fix(text: string, isIntro: boolean): string {
  text = text.replace(caption, "$1.").replace(advanced, "$1A$2");
  return isIntro ? text.replace(plain, (_, a, n) => `${a}0.${n}`) : text.replace(linkToIntro, (a) => a.replace(plain, (_, a, n) => `${a}0.${n}`));
}

for (const dir of ["", "/front", "/chapters", "/advanced", "/appendices"]) {
  let files: Deno.DirEntry[] = [];
  try { files = [...Deno.readDirSync(out + dir)]; } catch (_) { continue; }
  for (const f of files) {
    if (!f.name.endsWith(".html")) continue;
    const path = `${out}${dir}/${f.name}`;
    const old = Deno.readTextFileSync(path);
    const now = fix(old, f.name === "00-introduction.html");
    if (now !== old) Deno.writeTextFileSync(path, now);
  }
}

// The search index holds the same numbers.
try {
  const path = `${out}/search.json`;
  const entries = JSON.parse(Deno.readTextFileSync(path));
  for (const e of entries) {
    if (typeof e.text === "string") e.text = fix(e.text, String(e.href).includes("00-introduction.html"));
  }
  Deno.writeTextFileSync(path, JSON.stringify(entries, null, 2));
} catch (_) { /* no website in this render */ }
