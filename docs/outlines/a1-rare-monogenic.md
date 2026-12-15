# A1 outline — When one variant is enough: rare and monogenic disorders

Status: **approved 2026-12-09** (A: full scope; B: fictional variants, labeled; C: HD 36–39 for penetrance; D: Manrai 2016 as a Real practice case, replacing the HD practice case). Optional advanced chapter. ~50 min. Reading level may rise to grade 11–12; every term still defined on first use.
Banner (spec): "Optional advanced chapter — you'll need Chapters 3–6 first."
Case thread: Lily's sequencing (revisits Ch 10).
Overlap to avoid: Ch 5 already did variant types (missense, nonsense, frameshift), de novo vs somatic, and an achondroplasia practice case (pc5-?, rousseau1994); Ch 4 In depth already covers mitochondrial inheritance (maternal) and names reduced penetrance; Ch 8 names the five ACMG classes and VUS reclassification (richards2015, mersch2018). A1 goes *one level deeper* on each and refers back rather than re-teaching.

## Introduction (≤100 words, Real)
Lake Maracaibo, Venezuela: very large families with many members affected by Huntington disease. Their blood samples helped place the gene on chromosome 4 in 1983 (Gusella 1983) and find it in 1993: a stretch of repeated CAG that is longer than usual (HD Collaborative Research Group 1993). Wexler 2004: >18,000 people in the kindreds. Question: how do geneticists prove that one variant is enough to cause a disease?

## Review (2 items)
1. Huntington disease in a parent: chance for each child (1/2; Ch 4).
2. What is a de novo variant? (Ch 5.)

## Learning objectives
1. Classify a variant on the 5-tier scale from the kinds of evidence used.
2. Explain loss of function, gain of function, haploinsufficiency and dominant negative, and link each to dominant or recessive inheritance.
3. Explain penetrance and expressivity with examples.
4. Explain how a dominant condition can appear in a child of unaffected parents, and why it can occasionally recur (germline mosaicism).
5. Describe variants larger than one letter: repeat expansions (with anticipation), copy-number variants and aneuploidy.

## Core concept sections
| Section | Content (≤250 words, grade 11–12) | Diagram |
|---|---|---|
| Is this variant the cause? | Evidence types: population frequency (gnomAD), predicted effect, segregation in the family, de novo status, functional tests. Combined into 5 tiers (richards2015). Ch 8 link | Mermaid: evidence → classification |
| How variants break genes | Protein-machine analogy. Loss of function (recessive usually: one working copy enough, e.g. *HBB*); haploinsufficiency (one copy not enough → dominant); gain of function (e.g. *FGFR3* achondroplasia, Ch 5); dominant negative (faulty part jams the machine, e.g. collagen in osteogenesis imperfecta, TODO(verify)) | SVG 4-panel machine analogy |
| Same variant, different outcomes | **Penetrance** (share of carriers who are affected; e.g. *BRCA1* breast cancer by age 80, TODO(verify) Kuchenbaecker 2017); **expressivity** (how severe; e.g. variable signs in the same family, TODO(verify) example: neurofibromatosis type 1). Modifiers, environment, chance | Widget 2 |
| When the parents are unaffected | De novo dominant (achondroplasia ~80% de novo, older fathers, Ch 5 link); **germline mosaicism**: a parent with the variant in some eggs/sperm only, so a "de novo" condition can recur in a sibling (TODO(verify) recurrence ~1%); **somatic mosaicism** | none |
| Beyond single letters | Ladder of sizes: SNV → small indel → repeat expansion → CNV/microdeletion (22q11.2 deletion, TODO(verify) frequency) → whole chromosome (trisomy 21, nondisjunction, maternal age). Repeat expansions: HD thresholds (TODO(verify) ≤26 / 27–35 / 36–39 / ≥40), **anticipation** (often larger through fathers in HD); Fragile X (*FMR1*, CGG; premutation/full mutation thresholds TODO(verify)) | SVG variant-size ladder |

## Explore
1. **"Variant detective"** (`components/variant-detective.js`, data `data/variant-cases.json`): 5 case cards, Lily's *HBB* `c.118C>T` (real) + 4 fictional variants (Decision B). Learner reveals evidence chips (frequency, predicted effect, segregation, de novo, functional test), picks one of 5 tiers; feedback names the evidence that carried the decision. Fallback SVG.
2. **Penetrance simulator** (`components/penetrance-sim.js`): slider 10–100%; a 3-generation pedigree where every carrier is marked (dot) and some carriers are affected (filled); seeded re-roll; live sentence "x of y carriers are affected". Fallback SVG at 50%.

## Activity
**Count the repeats.** Printed DNA sequences (6 people); count CAG repeats; classify using the *HTT* ranges; discuss what "reduced penetrance" means for the 36–39 range. No hazards; all sequences fictional.

## Self-assessment (4 items)
Evidence that a variant is benign (common in the population); dominant negative definition; penetrance vs expressivity; why a "de novo" condition can recur.

## Common misconceptions (2, spec)
1. "Pathogenic means you will definitely get the disease." (Penetrance.)
2. "If neither parent has it, it can't be genetic." (De novo, recessive carriers, mosaicism, reduced penetrance.)

## In depth (two boxes, spec "Go deeper")
1. **The ACMG/AMP codes and public databases:** PVS1, PS3, PM2, PP1, BA1 etc. at a glance (richards2015); ClinVar and gnomAD (TODO(verify) gnomAD current size); why VUS are more common in under-studied ancestries (TODO(verify) Manrai 2016 NEJM, hypertrophic cardiomyopathy variants misclassified in Black Americans).
2. **Imprinting and mitochondrial heteroplasmy:** Prader–Willi / Angelman (15q11–q13; paternal vs maternal copy); heteroplasmy (mixture of mitochondrial DNA; severity depends on proportion). Links Ch 4 In depth.

## Practice cases
1. **(Hypothetical)** Lily's sequencing panel found her *HBB* variant plus three other rare variants (fictional): classify each from given evidence (Decision B).
2. **(Real)** ClinVar record for the sickle variant `NM_000518.5(HBB):c.20A>T (p.Glu7Val)`, VCV000015333: read it — classification, why many conditions are listed, review status.
3. **(Real)** Huntington disease: a parent with 42 repeats; anticipation; what predictive testing can and cannot say (link Ch 8).

## Summary / Looking ahead
A2: from one variant to thousands — the diabetes on Paul's side.

## Decisions for Sufyan
- **A. Scope.** Full spec scope as above (5 core sections + 2 In depth boxes, long); or trim (merge penetrance into "How variants break genes", drop the imprinting/mitochondrial box since Ch 4 touched mitochondria).
- **B. Variants in the detective and case 1.** Fictional variants in real genes, clearly labeled fictional (spec); or only real ClinVar variants (more checking, real accession numbers).
- **C. Penetrance example.** *BRCA1* (well-known, numbers from a large cohort; cancer is a sensitive topic) or a non-cancer example (e.g. HD 36–39 repeats, already in the chapter).
- **D. Ancestry and VUS.** Include Manrai 2016 (real misclassification harming Black Americans) as a Real practice case or keep it a short In depth point.

## Facts to verify before writing
- Gusella 1983 used the Venezuelan kindred (abstract); HDCRG 1993; Wexler 2004 numbers (logged).
- *HTT* CAG ranges; paternal anticipation; *FMR1* CGG ranges.
- Achondroplasia ~80% de novo, paternal age (rousseau1994 logged? check), *FGFR3* gain of function.
- Germline mosaicism recurrence risk figure (e.g. for OI or achondroplasia).
- Dominant negative example (collagen, OI).
- 22q11.2 deletion birth prevalence; trisomy 21 and maternal age.
- Penetrance numbers (Decision C).
- gnomAD size; ACMG codes (richards2015); Manrai 2016.
- Lily's *HBB* `c.118C>T` ClinVar classification; VCV000015333 title (logged).
- Prader–Willi/Angelman parent of origin; heteroplasmy threshold (qualitative).
