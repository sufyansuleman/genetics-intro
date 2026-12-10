# Back matter — outline

Decided 2026-12-09: auto-link filter; full teacher guide; About adds "how facts were checked".

## Glossary
- Single source: `data/glossary.yml`. Each entry: `term`, `slug`, `aliases` (plurals, variants), `def` (1–2 sentences, grade 10), `chapter` (file where it is first defined).
- Definitions reuse the wording the chapter already uses, so the glossary never disagrees with the text.
- Include: technical terms the chapter bolds and defines. Exclude: bolded headings, labels ("Materials:"), sequences (ATTGCA), numbers ("46 chromosomes"), whole sentences.
- `scripts/build-glossary.ts` (pre-render, beside `build-answers.ts`) writes `appendices/glossary.qmd` (A–Z headings, anchor `#gl-<slug>`, "Introduced in: Chapter N" link) and `data/glossary-index.json` (lowercase term/alias → slug).
- `filters/glossary-links.lua`, HTML only: in each chapter, the first bold run whose text matches a term or alias becomes a link to `appendices/glossary.qmd#gl-<slug>`. Later uses are left alone. The glossary page itself and the answers page are skipped. The PDF is unchanged, because the glossary is an appendix there.

## Teacher guide
One section per chapter (0–10, A1, A2):
- Objectives, copied from the chapter's Learning objectives.
- Suggested timing: reading, widget, activity, quiz.
- Activity: materials, safety note, expected result. This includes the A1 repeat counts 21/38/43.
- Three discussion questions. Sensitive chapters (7, 8, 9) get a note on running the discussion respectfully.
- A printable worksheet: 4–6 short questions drawn from that chapter's content, with answer lines. Answers go in the answer key at the end of the guide.

Front of the guide: how to use the book in class, the core vs advanced paths, and a pacing table.

## About
- Author, licences (code MIT, content CC BY 4.0), and the disclaimer from spec §5.
- How facts were checked: every number is sourced in the references and logged with the date it was checked. To report an error, open an issue on the GitHub repository; `repo-actions` already adds this link.
