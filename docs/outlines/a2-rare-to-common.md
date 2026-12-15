# A2 outline — From rare to common: the genetics of complex disorders

Status: **approved 2026-12-09** (A: HNF1A; B: all three widgets; C: include MC4R; D: all three In depth topics). Optional advanced chapter. ~50 min. Grade 11–12 allowed; terms defined on first use.
Banner: "Optional advanced chapter — you'll need Chapters 3–6 first." (A1 helpful, not required.)
Case thread: the diabetes on Paul's side (Paul, his mother, Oliver 17), left unexplained in Ch 10 (Decision A).
Overlap to avoid: Ch 6 already teaches bell curves from many genes, heritability as a population statistic (silventoinen2003), GWAS and polygenic scores in its In depth (yengo2022, wood2014, martin2019 2.5×/4.9× ancestry drop), and the "gene for X" myth. A2 goes one level deeper and refers back.

## Introduction (≤100 words, Real)
MODY (maturity-onset diabetes of the young) is a form of diabetes caused by a single gene. In the UK, Shields 2010 estimated that more than 80% of MODY had not been diagnosed by a genetic test; many people are treated for years as if they had type 1 or type 2 diabetes. A correct genetic diagnosis can change treatment. Question: how can the same disease, diabetes, be caused by one gene in one family and by thousands of variants in another?

## Review (2 items)
1. Why do many genes produce a bell curve? (Ch 6.)
2. What does a polygenic score add up? (Ch 6 In depth.)

## Learning objectives
1. Explain why common variants usually have small effects and rare variants can have large ones.
2. Place conditions on the frequency–effect spectrum (monogenic, oligogenic, polygenic).
3. Read a simplified Manhattan plot and explain why a GWAS hit is often not the causal gene.
4. Explain what polygenic scores can and cannot predict.
5. Compare a monogenic and a polygenic form of the same trait (diabetes; obesity), and explain why the diagnosis matters.

## Core concept sections
| Section | Content (≤250 words) | Diagram |
|---|---|---|
| Rare and strong, common and weak | Natural selection keeps variants with large harmful effects rare; common variants usually have tiny effects. The empty corners: common + large (selected against, few exceptions such as lactase/sickle under selection, Ch 7); rare + small (exist but hard to detect) | SVG frequency–effect chart |
| Finding common variants: GWAS | Manhattan plot in plain words; why very large samples are needed (tiny effects, many tests; genome-wide significance 5 × 10⁻⁸, TODO(verify)); a hit marks a region, often not the causal gene (LD, regulatory DNA; *FTO* example TODO(verify) Claussnitzer 2015) | SVG simplified Manhattan plot |
| Polygenic scores | Adding up thousands of small effects; risk vs certainty; most affected people are not in the high-score tail; transfer across ancestries poor (Ch 6, martin2019); environment still matters (TODO(verify) e.g. Khera 2016 lifestyle × PRS for coronary disease) | Widget 3 |
| Diabetes at both ends | MODY (single gene, dominant, young onset; *HNF1A*, *GCK*) vs type 2 diabetes (polygenic + lifestyle; TODO(verify) number of loci, e.g. Mahajan 2018/Suzuki 2024). Why the diagnosis changes treatment: *HNF1A*-MODY often responds to sulfonylurea tablets instead of insulin; *GCK*-MODY usually needs no treatment (TODO(verify) Pearson 2003; Stride 2014) | SVG side-by-side panel |
| Obesity at both ends | *MC4R* rare variants with strong effects on appetite (Farooqi 2003: 29/500 = 5.8% in a severe early-obesity cohort, codominant) vs polygenic BMI (TODO(verify) Yengo 2018 ~700 loci; enriched in brain/CNS genes, Locke 2015); food environment matters for both | SVG side-by-side panel |

## Explore (Decision B)
1. **"Place it on the map"** (`components/freq-effect-map.js`): keyboard version of the spec's drag task: select an example (*HBB* thalassemia, HD, *GCK*-MODY, *MC4R*, T2D GWAS SNP, BMI GWAS SNP, lactase persistence), then select its region; feedback.
2. **"Monogenic or polygenic?"** (`components/mono-or-poly.js`): 4 fictional patient profiles (age of onset, family pattern, weight, treatment response) → choose likely cause and test to order; feedback.
3. **Polygenic score explorer** (`components/prs-explorer.js`): simulated population (seeded), score distribution, threshold slider for "high score" tail; shows share of cases inside vs outside the tail; learner's marker. Illustrative liability-threshold model, stated as simulated.

## Activity
**Sort the cards.** Cards with real conditions and variants (from the map list plus a few from earlier chapters) placed on a large paper frequency–effect chart in groups; justify placements; compare with the widget. No hazards.

## Self-assessment (4 items)
Why common variants have small effects; what a GWAS hit marks; what a high polygenic score means; one clue pointing to MODY rather than type 2 diabetes.

## Common misconceptions (3, spec)
1. "A disease is either genetic or lifestyle." 2. "A polygenic score tells you whether you'll get the disease." 3. "A GWAS hit is the cause."

## In depth (spec "Go deeper")
Heritability vs SNP-heritability and "missing heritability" (TODO(verify) height: Yengo 2022 common SNPs capture most of SNP-heritability); genetic correlation between traits (TODO(verify) a cross-trait example, e.g. Brainstorm 2018 for psychiatric disorders); Mendelian randomization in one paragraph (genes as a natural experiment; example TODO(verify), e.g. LDL cholesterol and coronary disease).

## Practice cases
1. **(Hypothetical)** Oliver (17) has high blood sugar; Paul and his mother developed diabetes young (Decision A). Reason through why his doctor suggests MODY testing; what result would change; what it means for relatives (1/2 each).
2. **(Real)** Farooqi 2003 *MC4R* cohort: what distinguishes these patients; why "commonest monogenic form of obesity" still means rare overall.
3. **(Real)** Shields 2010: MODY in the UK — regional variation in diagnosis rates (5.3 vs 48.9 per million); what explains it (awareness and testing, not genes).

## Summary / Looking ahead
Course end: back to Where next?

## Decisions for Sufyan
- **A. MODY gene for Paul's family.** *HNF1A* (Paul has been on insulin for years; a genetic diagnosis may let him switch to tablets; shows "diagnosis changes treatment") or *GCK* (mild, stable raised blood sugar from birth, usually no treatment; Oliver's high reading found by chance).
- **B. Widgets.** All three from the spec (keyboard versions), or two (map + polygenic score explorer; turn "Monogenic or polygenic?" into a practice case).
- **C. Obesity bridge.** Include *MC4R* vs polygenic BMI (spec), or keep the chapter to diabetes only (shorter).
- **D. In depth.** All three spec topics (SNP-heritability, genetic correlation, Mendelian randomization), or Mendelian randomization only, at more depth.

## Facts to verify before writing
- Shields 2010 (logged in hooks); Farooqi 2003 (logged in hooks).
- Genome-wide significance 5 × 10⁻⁸; *FTO* locus acts via *IRX3/IRX5* (Claussnitzer 2015).
- HNF1A-MODY sulfonylurea sensitivity (Pearson 2003 Lancet); GCK-MODY no treatment (Stride 2014 Diabetologia); MODY dominant, young onset.
- T2D GWAS loci count (latest large GWAS); BMI loci (Yengo 2018), CNS enrichment (Locke 2015).
- PRS + lifestyle (Khera 2016 NEJM); most cases outside top PRS tail (a cited example or the simulation, labeled).
- SNP-heritability of height (Yengo 2022); a genetic correlation example; an MR example.
