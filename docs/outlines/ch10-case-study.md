# Ch 10 outline — Integrative case study

Status: **approved 2026-12-09** (A: guided build; B: separate end pages; C: case format + role-play; D: clinic letter). ~50 min. Model: clinical-case format (spec §3.3), not the standard chapter template.
Label at top (spec): *"This is a hypothetical case constructed for teaching. Any resemblance to real persons is coincidental."*
Adaptation: the spec planned to introduce the family only here, but the family has been the case thread since Ch 3. Ch 10 therefore *brings the whole family together* as one clinic case; the reader already knows the people, so the work is synthesis.
Consistency: every fact checked against `docs/case-bible.md` (genotypes, ages, Ch 8 results: Chloe carrier, Ben negative; Peter −13910T; Jack blue eyes; Lily `HBB c.118C>T p.(Gln40Ter)` homozygous).
Tone: clinical, neutral, respectful; no stigma toward cousin marriage, disability or any community.

## Introduction (≤60 words)
"You now have every tool you need. Apply them to one family." One paragraph: how to use the chapter (work each step, hints optional, links back).

## Learning objectives (Decision C)
1. Draw and read a four-generation pedigree, including a consanguineous loop.
2. Apply inheritance rules and conditional probability to real family questions.
3. Explain traits in the family using single-gene, polygenic and population ideas.
4. Communicate risks and options clearly and neutrally, as a genetic counselor would.

## 1. Presentation
Lily, 8 months, brought to her doctor: pale, tired, feeding poorly and not growing as expected. Why symptoms appear in the first months (fetal hemoglobin falls; link Ch 2). TODO(verify) typical age of presentation of TDT.

## 2. Family history (interactive pedigree, Decision A)
Narrative family history read out by the counselor, step by step; the learner builds the pedigree. Includes: first-cousin parents; Jack (6); grandparents Peter (drinks milk easily) and Margaret (blue eyes); Emma & Paul's children Oliver (tall) and Grace (short) with average-height parents; **Paul's side: early diabetes in Paul and his mother, and Oliver recently found to have raised blood sugar** (left unexplained; A2 teaser); Chloe and Ben engaged.
Widget: `components/case-pedigree.js` reusing `pedigree-draw.js`. Fallback: complete pedigree SVG (reuse/extend `ch04-case-pedigree.svg` with diabetes marks and Ch 8 test results).

## 3. Investigations
Blood count: low hemoglobin, small pale red cells. Hemoglobin analysis: no adult hemoglobin (HbA), mostly fetal hemoglobin. DNA test: *HBB* `c.118C>T p.(Gln40Ter)` on both copies (homozygous). Parents' carrier tests: both heterozygous. Short table. TODO(verify) lab findings in β⁰/β⁰ TDT (Kattamis 2022 or Taher 2018).

## 4. Guided questions (7 steps; each: question → optional hint → answer reveal → "Revisit Chapter N" link)
1. **Inheritance (Ch 3).** Lily's genotype and her parents'; chance for each future pregnancy (1/4).
2. **Conditional risk (Ch 4).** Jack is unaffected: chance he is a carrier (2/3). Why not 1/2?
3. **The variant (Ch 5).** What does `c.118C>T p.(Gln40Ter)` mean; why no β-globin is made.
4. **Family traits (Ch 6).** Jack's blue eyes from brown-eyed parents; Oliver and Grace differ in height (many genes + environment; heritability is not destiny).
5. **Populations (Ch 7).** Why β-thalassemia variants are common where malaria was; Peter's milk drinking (−13910T, selection).
6. **Testing and risk (Ch 8).** Chloe is a carrier, Ben tested negative: their risk now, in natural frequencies; what a negative result does not rule out.
7. **Choices (Ch 9).** Thomas and Sarah consider another child: options and considerations; could exa-cel help Lily later? Somatic, not inherited.
Format: `.quiz` boxes or a "step" callout with collapsible hint and answer (Decision B).

## 5. Discussion (model answer, Decision D)
A genetic counselor's summary: diagnosis and inheritance; risks for each relative (Jack 2/3; Thomas's and Sarah's siblings 1/2 → Emma, Mark, Helen; Chloe/Ben results); options for Thomas and Sarah, presented neutrally; treatment and future therapies; cascade testing offer to relatives; the unexplained diabetes on Paul's side flagged for separate follow-up (A2).

## Activity (Decision C)
**Counseling role-play** in threes: counselor, family member (Sarah), observer. Counselor explains Lily's result and the 1/4 chance using a natural frequency; observer checks: plain words? no pressure? options listed? Swap roles. No personal family information.

## 6. Final quiz (15 items, interleaved)
Mixed across Ch 0–9, 1–2 per chapter, new items (not repeats), each option with feedback. IDs q10-1 … q10-15. Order interleaved (not chapter order).

## Summary + Where next
Short wrap-up of the course. Then separate pages (Decision B on placement):
- **Completion page:** learner types their name (stored only in the browser, nothing sent); print button; text "You completed the course" — clearly not a certificate or credential.
- **Where next?:** free resources (TODO(verify) URLs): NHGRI Talking Glossary; MedlinePlus Genetics; Learn.Genetics (Utah); DNA Learning Center; GeneReviews (advanced); pointer to the optional Advanced track A1–A2.

## Decisions for Sufyan
- **A. Pedigree builder.** Guided build: the history is revealed step by step and the learner picks the right symbol or line at each step (keyboard-friendly), then marks known carriers; or a free-form drag-and-drop builder (harder to use, less accessible).
- **B. Completion and Where next.** Separate unnumbered pages after Ch 10 (before the advanced part); or sections at the end of Ch 10.
- **C. Template.** Case format + objectives + role-play activity, no misconception/In depth boxes; or keep the full standard template.
- **D. Discussion style.** A clinic letter addressed to Thomas and Sarah (how counselors actually summarize); or a third-person case summary.

## Facts to verify before writing
- TDT presentation age and signs (first 2 years; pallor, poor growth, feeding problems).
- β⁰/β⁰ lab findings: microcytic hypochromic anemia; HbA absent; HbF predominant, HbA2 variable.
- Cascade testing definition (testing relatives of a person with a known variant).
- Where-next resource URLs and that each is free.
- All numbers reused from earlier chapters (already logged).
