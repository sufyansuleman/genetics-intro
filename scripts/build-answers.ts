// Pre-render script (runs under Quarto's bundled Deno).
// Scans chapter .qmd files for .quiz, .exercise and .practice-case blocks and writes
// appendices/answers.qmd, grouped by chapter. Warns about faulty exercise blocks.
// Idempotent: the file is rewritten only when the content changes.

const dirs = ["chapters", "advanced"];
// Chapter 0 lives in chapters/00-introduction.qmd and sorts first.
// Short labels for the appendix.
const strings = { practiceCase: "Case", question: "Question", correct: "Answer" };
// Exercise id prefixes, in the order they appear in the appendix.
const kinds = [["cq", "Concept"], ["pr", "Problem"], ["di", "Data"]] as const;

type Opt = { correct: boolean; text: string; fb: string };
type Quiz = { id: string; opts: Opt[] };

function label(id: string): string {
  const m = id.match(/^q(a?)(\d+)-(\d+)$/);
  return m ? `${m[1].toUpperCase()}${m[2]}.${m[3]}` : id;
}

function caseLabel(id: string): string {
  const m = id.match(/^pc(a?)(\d+)-(\d+)$/);
  return m ? `${m[1].toUpperCase()}${m[2]}.${m[3]}` : "";
}

function parseQuizzes(src: string): Quiz[] {
  const lines = src.split(/\r?\n/);
  const out: Quiz[] = [];
  for (let i = 0; i < lines.length; i++) {
    const m = lines[i].match(/^:::+\s*\{[^}]*\.quiz[^}]*#([\w-]+)[^}]*\}\s*$/) ||
      lines[i].match(/^:::+\s*\{[^}]*#([\w-]+)[^}]*\.quiz[^}]*\}\s*$/);
    if (!m) continue;
    const quiz: Quiz = { id: m[1], opts: [] };
    for (i++; i < lines.length && !/^:::+\s*$/.test(lines[i]); i++) {
      const o = lines[i].match(/^\s*[-*]\s+\[( |x|X)\]\s+(.*)$/);
      if (o) {
        quiz.opts.push({ correct: o[1] !== " ", text: o[2].trim(), fb: "" });
      } else {
        const f = lines[i].match(/^\s+:\s+(.*)$/);
        if (f && quiz.opts.length) quiz.opts[quiz.opts.length - 1].fb = f[1].trim();
      }
    }
    out.push(quiz);
  }
  return out;
}

type Block = { open: string; head: string; answer: string };

// Finds the divs with class `cls` and returns the first question line and the .answer text.
// Divs and code blocks nested in the answer are kept as they are.
function parseBlocks(src: string, cls: string): Block[] {
  const lines = src.split(/\r?\n/);
  const opener = new RegExp(`^:::+\\s*\\{[^}]*\\.${cls}(?![\\w-])[^}]*\\}\\s*$`);
  const out: Block[] = [];
  let outer = "";  // open code fence outside the blocks
  const fence = (l: string, f: string) => {
    const m = l.match(/^\s*(`{3,}|~{3,})(.*)$/);
    if (!m) return f;
    if (!f) return m[1];
    return m[1].startsWith(f) && !m[2].trim() ? "" : f;
  };
  for (let i = 0; i < lines.length; i++) {
    const was = outer;
    outer = fence(lines[i], outer);
    if (was || outer || !opener.test(lines[i])) continue;
    const open = lines[i];
    let depth = 1, head = "", ansDepth = 0, code = "";
    const ans: string[] = [];
    for (i++; i < lines.length; i++) {
      const l = lines[i];
      const inCode = code;
      code = fence(l, code);
      if (!inCode && !code) {
        if (/^\s*:::+\s*$/.test(l)) {
          depth--;
          if (depth === 0) break;
          if (ansDepth && depth < ansDepth) { ansDepth = 0; continue; }
        } else if (/^\s*:::+\s*\S/.test(l)) {
          depth++;
          if (!ansDepth && /^\s*:::+\s*(answer\b|\{[^}]*\.answer\b[^}]*\})/.test(l)) { ansDepth = depth; continue; }
        }
      }
      if (ansDepth) ans.push(l);
      else if (!head && l.trim()) head = l.trim();
    }
    out.push({ open, head, answer: ans.join("\n").replace(/^(\s*\n)+/, "").trimEnd() });
  }
  return out;
}

// In print, keeps a label on the same page as the text that follows it. The block also
// stops the paragraph indent. Not sticky when nothing follows, so short answers do not chain up.
function block(text: string, sticky = true): string {
  return "```{=typst}\n#block(width: 100%, above: 1em" + (sticky ? ", sticky: true" : "") + ")[\n```\n\n" +
    text + "\n\n```{=typst}\n]\n```\n";
}

// Expected number part of the ids in a file: 08-x.qmd is "8", a1-x.qmd is "a1".
function chapterKey(file: string): string {
  const m = file.match(/\/(a?)(\d+)-[^/]*$/);
  return m ? m[1] + Number(m[2]) : "";
}

function chapterTitle(src: string, file: string): string {
  const m = src.match(/^#\s+(.+?)\s*(\{.*\})?$/m);
  return m ? m[1] : file;
}

const parts: string[] = [];
const seen = new Set<string>();
const seenExercises = new Set<string>();
for (const d of dirs) {
  let files: string[] = [];
  try {
    files = [...Deno.readDirSync(d)].filter((e) => e.isFile && e.name.endsWith(".qmd"))
      .map((e) => `${d}/${e.name}`).sort();
  } catch (_) { continue; }
  for (const f of files) {
    const src = Deno.readTextFileSync(f);
    const chapter: string[] = [];

    for (const q of parseQuizzes(src)) {
      if (seen.has(q.id)) console.warn(`build-answers: duplicate quiz id ${q.id} in ${f}`);
      seen.add(q.id);
      const letters = q.opts.map((o, i) => ({ ...o, l: String.fromCharCode(65 + i) }));
      const right = letters.filter((o) => o.correct).map((o) => o.l).join(", ");
      chapter.push(block(`**${strings.question} ${label(q.id)}.** ${strings.correct} ${right}.`));
      for (const o of letters) {
        const stop = /[.?!]["'”’)*_]*$/.test(o.text) ? "" : ".";
        chapter.push(`- ${o.l}. ${o.text}${o.fb ? stop + " " + o.fb : ""}`);
      }
      chapter.push("");
    }

    const exercises: { kind: string; n: number; md: string }[] = [];
    for (const b of parseBlocks(src, "exercise")) {
      const id = b.open.match(/#([\w-]+)/)?.[1] ?? "";
      const m = id.match(/^(cq|pr|di)(a?)(\d+)-(\d+)$/);
      if (!m) {
        console.warn(`build-answers: WARNING unknown exercise id "${id}" in ${f} (use cq, pr or di, e.g. pr4-2)`);
      } else if (m[2] + Number(m[3]) !== chapterKey(f)) {
        console.warn(`build-answers: WARNING exercise ${id} does not match the chapter number of ${f}`);
      }
      if (id && seenExercises.has(id)) console.warn(`build-answers: WARNING duplicate exercise id ${id} in ${f}`);
      seenExercises.add(id);
      if (!b.answer) {
        console.warn(`build-answers: WARNING exercise ${id} in ${f} has no answer`);
        continue;
      }
      const kind = kinds.find((k) => k[0] === m?.[1]);
      const title = b.open.match(/\btitle="([^"]*)"/)?.[1];
      const name = (kind ? `**${kind[1]} ${m![2].toUpperCase()}${m![3]}.${m![4]}.**` : `**${id}.**`) +
        (title ? ` (${title})` : "");
      // A plain first paragraph runs on after the label. Lists, tables and the like start below it.
      const runIn = /^\p{L}/u.test(b.answer) && !/^[A-Za-z]{1,3}[.)]\s/.test(b.answer) &&
        !/^.*\n\s*:\s/.test(b.answer);
      const [first, ...rest] = b.answer.split(/\n[ \t]*\n/);
      exercises.push({
        kind: m?.[1] ?? "zz",
        n: m ? Number(m[4]) : 0,
        md: runIn ? block(`${name} ${first}`, rest.length > 0) + "\n" + rest.join("\n\n") + "\n"
          : block(name) + "\n" + b.answer + "\n",
      });
    }
    const order = (k: string) => { const i = kinds.findIndex((x) => x[0] === k); return i < 0 ? kinds.length : i; };
    exercises.sort((a, b) => order(a.kind) - order(b.kind) || a.n - b.n);
    chapter.push(...exercises.map((e) => e.md));

    parseBlocks(src, "practice-case").forEach((c, i) => {
      if (!c.answer) return;
      const id = c.open.match(/#([\w-]+)/)?.[1] ?? "";
      const h = c.head.length > 70 ? c.head.slice(0, 67).replace(/\s+\S*$/, "") + "..." : c.head;
      chapter.push(block(`**${strings.practiceCase} ${caseLabel(id) || i + 1}** (${h})`), c.answer + "\n");
    });

    if (chapter.length) parts.push(`## ${chapterTitle(src, f)} {.unnumbered}\n`, ...chapter);
  }
}

const body = parts.length ? parts.join("\n") : "No questions yet.\n";
const content = `# Answers {.unnumbered}

<!-- GENERATED by scripts/build-answers.ts on every render. Do not edit by hand. -->

::: {.content-visible when-format="html:js"}
In the online version, each quiz question gives instant feedback on every option, so no answer key is needed here.
:::

::: {.content-visible unless-format="html:js"}
${body}
:::
`;

const target = "appendices/answers.qmd";
let old = "";
try { old = Deno.readTextFileSync(target); } catch (_) { /* first run */ }
if (old !== content) Deno.writeTextFileSync(target, content);
