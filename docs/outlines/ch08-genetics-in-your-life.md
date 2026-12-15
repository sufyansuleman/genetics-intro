# Ch 8 outline — Genetics in your life

Status: **approved 2026-12-08** (A: Cyprus opening; B: only Chloe a carrier; C: full neutral options list; D: abacavir/HLA-B*57:01). ~40 min. Model: Ch 1, Ch 3–7.
Spec handling: non-judgmental; facts and options; respect personal and religious choice.
Case thread: Chloe and Ben (first cousins, engaged) ask about carrier testing; Lily's treatment.
Overlap to avoid: Ch 6 already teaches PKU biology and newborn screening (pc6-2); Ch 4 already gives the related-parents numbers (bennett2002, sheridan2013); Ch 7 In depth already mentions Cyprus's premarital program.

## Introduction (≤100 words, Real) — see Decision A
Option 1 (spec): PKU heel-prick test (Guthrie & Susi 1963), already met in Ch 6, now told from the test's side: one drop of blood on a card, now used to screen every newborn for many conditions (TODO(verify) number of conditions, e.g. UK 9, US RUSP ~35 core).
Option 2: Cyprus 1970s: thalassemia was so common that ~1 in 135 births was expected to be affected; within a few years of a prevention program, far fewer affected babies were born (23 vs 71 expected in 1978) [Angastiniotis & Hadjiminas 1981]. Question: how can a test change a whole country's future?

## Review (2 items, from Ch 4 and Ch 7)
1. Chloe's father Mark has a 1/2 chance of being a carrier. What is Chloe's chance? (1/4; Ch 4.)
2. Why are thalassemia variants common in Cyprus? (Former malaria; heterozygote advantage; Ch 7.)

## Learning objectives
1. Name the main kinds of genetic test and what each is for.
2. Interpret a result as positive, negative or a variant of uncertain significance (VUS).
3. Describe what genetic counselors do and why counseling is non-directive.
4. Calculate and explain a related couple's chance of an affected child, before and after carrier testing, using natural frequencies.
5. Describe the main treatments for transfusion-dependent β-thalassemia.

## Core concept sections
| Section | Content (≤250 words) | Diagram |
|---|---|---|
| Kinds of genetic test | Table: diagnostic, carrier, prenatal, newborn screening, predictive (e.g. Huntington, Ch 4), pharmacogenetic, direct-to-consumer — who, when, why. **Screening** vs **diagnostic** test defined. Pharmacogenetics example: *HLA-B\*57:01* and abacavir (TODO(verify) Mallal 2008) | Table (markdown) |
| Reading a result | **Positive** (a disease-causing variant found), **negative** (none found — but not "no risk"), **variant of uncertain significance** (VUS): not enough evidence yet; may be reclassified (link A1, ACMG 5 tiers, richards2015). Reports name the gene, the variant in HGVS (Ch 5), zygosity, classification | Widget 1 "Read the report" |
| Genetic counseling | Counselors explain tests and results, risks, options; support decisions; **non-directive**: they do not tell people what to choose (TODO(verify) NSGC definition, Resta 2006). Family history, pedigree (Ch 4) | none |
| Carrier testing for Chloe and Ben | Before testing: each 1/4 → both 1/16 → affected pregnancy 1/64 (Ch 4 tools). In 1,000 such couples' pregnancies, ~16 affected. After testing: results change everything (Decision B). Natural frequencies vs percentages. General related-couple numbers recapped briefly from Ch 4 (background 3–4%, +2–3 points) | Widget 2 "Risk in 100 people" (icon array) |
| Options for carrier couples | Listed neutrally: accept the chance; prenatal diagnosis (CVS, amniocentesis); preimplantation genetic testing with IVF; donor egg or sperm; adoption; not having children. Personal, cultural and religious values differ; no option is "right" (Decision C on depth). Ch 9 returns to ethics | none |
| Living with thalassemia | Lily: regular blood transfusions (every 2–5 weeks, TODO(verify)), iron builds up → **iron chelation** medicine; **stem cell (bone marrow) transplant** from a matched donor can cure; **gene therapy** approved recently (TODO(verify) betibeglogene 2019 EU/2022 US; exa-cel 2023), signpost Ch 9 | Mermaid: transfusion → iron overload → chelation; cure options |

## Explore
1. **"Read the report"** (new, `components/read-report.js`): mock carrier report for Chloe, large diagonal watermark **FICTIONAL – FOR LEARNING**; clickable sections (patient/test, gene and method, result `HBB c.118C>T p.(Gln40Ter)` heterozygous, classification Pathogenic, interpretation, limitations, recommendation for partner testing). Each click reveals a plain-language explanation. Fallback: annotated static SVG.
2. **"Risk in 100"** (new, `components/risk-icons.js`): icon array of 100 (or 1,000) pregnancies; buttons: any couple (background ~3%), first cousins (~5–6%), Chloe & Ben before testing (1/64 ≈ 1.6% added for thalassemia), both carriers (25%). Natural-frequency sentence updates. Fallback SVG.

## Activity
**Draw the risk.** On a 10 × 10 grid, shade the number of squares for three scenarios given on a card (e.g. 3 in 100; 6 in 100; 25 in 100). Compare: which feels bigger as a percentage and as a picture? Discuss in pairs how you would explain each to a friend. No hazards. (No personal family data.)

## Self-assessment (4 items)
1. Which test checks a healthy person for one copy of a recessive variant? (Carrier test.)
2. A report says "variant of uncertain significance". What does it mean? (Not enough evidence; don't act on it as if pathogenic.)
3. A negative carrier test for common variants: is the chance of being a carrier now zero? (No; residual risk.)
4. What does a genetic counselor *not* do? (Tell you which option to choose.)

## Common misconception
**"Cousin marriage always means sick children."** In natural frequencies: of 100 children of unrelated parents, about 3–4 have a serious birth defect or genetic condition; of 100 children of first cousins, about 2–3 more (Bennett 2002, Ch 4). Most children of cousins are healthy. Carrier testing can give a couple their own risk. Education source: Ch 4's bennett2002; TODO(find) a public-understanding source.

## In depth
**When a good test gives mostly false alarms.** Sensitivity, specificity, positive predictive value, with a worked natural-frequency example (e.g. a screen with 99% sensitivity and 99% specificity for a condition in 1 in 10,000 newborns: of 1,000,000 babies, 100 affected → 99 flagged; 999,900 unaffected → ~9,999 false positives; PPV ≈ 1%). Why screening results are always followed by a diagnostic test. Numbers illustrative (stated as such).

## Practice cases
1. **(Real)** Cyprus: expected ~1 in 135 births affected; prevention program from 1973 (education, screening, counseling, prenatal diagnosis); 1978: 23 born vs 71 expected; 1979: 18 vs 77 [Angastiniotis 1981]; later fewer than 5 per year vs 30–50 expected [Kountouris 2016, TODO(verify) wording]. Questions: what did the program change; did it change the carrier rate (link pc7-1); why must such programs be voluntary and respectful?
2. **(Hypothetical)** Chloe and Ben: compute 1/4, 1/16, 1/64; express "in 1,000 couples like them"; then results scenario (Decision B).
3. **(Real)** Pharmacogenetics: abacavir hypersensitivity and *HLA-B\*57:01* screening (Mallal 2008 PREDICT-1, TODO(verify) numbers). Questions: why test before prescribing; is this test about disease risk?

## Summary
Kinds of tests; positive/negative/VUS; non-directive counseling; risk before and after carrier testing in natural frequencies; options; treatments for thalassemia.

## Looking ahead
Gene therapy for thalassemia already exists. Some therapies now use CRISPR to edit a patient's own blood stem cells. In 2018, a researcher went further and edited embryos. Ch 9: editing life, and the questions it raises.

## Decisions for Sufyan
- **A. Opening.** PKU heel prick (spec; but Ch 6 already covered PKU) or Cyprus prevention program (new to the reader, sets up carrier testing)?
- **B. Chloe and Ben's results.** (1) Chloe is a carrier, Ben is not: their risk falls to about background; shows the value of testing. (2) Both are carriers: 1 in 4 per pregnancy; leads into options and Ch 9 (Ch 9's hypothetical "couple who are both carriers" could then be them). (3) Leave results open (learners work through both scenarios).
- **C. Reproductive options.** List all options neutrally, including prenatal diagnosis and the possibility of ending a pregnancy, in one short factual paragraph; or name prenatal diagnosis without mentioning termination and leave that to Ch 9's ethics?
- **D. Pharmacogenetics case.** Abacavir/*HLA-B\*57:01* (strong evidence, HIV medicine) or clopidogrel/*CYP2C19* (heart medicine, more familiar but evidence more debated)?

## Facts to verify before writing
- Guthrie & Susi 1963 (logged); number of conditions in newborn screening (UK NHS 9 conditions; US RUSP core panel count).
- Angastiniotis & Hadjiminas 1981 numbers (logged from abstract); Kountouris 2016 "fewer than five" wording; Cyprus program start 1973; premarital screening requirement date.
- NSGC definition of genetic counseling (Resta et al. 2006 J Genet Couns); non-directiveness.
- VUS definition and reclassification (Richards 2015; a VUS reclassification study, e.g. Mersch 2018 JAMA: most reclassified VUS downgraded to benign).
- Residual carrier risk after a negative carrier test (qualitative; ACOG or a review).
- TDT treatment: transfusion interval, iron chelation, HSCT cure, gene therapy approvals (betibeglogene autotemcel: EMA 2019, FDA 2022; exagamglogene autotemcel: UK MHRA Nov 2023, FDA Jan 2024 for TDT) — Taher et al. 2018 Lancet or Kattamis 2022 Lancet.
- Abacavir *HLA-B\*57:01* (Mallal et al. 2008 NEJM PREDICT-1: screening eliminated immunologically confirmed hypersensitivity; NPV 100%).
- Related-couple numbers (bennett2002, logged in Ch 4).
- CVS and amniocentesis timing (qualitative; ACOG).
