# Ch 6 outline — Many genes plus environment

Status: **approved 2026-12-07** (A: family eye case; B: epigenetics as own short section; C: myths as planned). ~40 min. Model: Ch 1, Ch 3–5.
Coverage addition (docs/coverage-matrix.md, concept 11): one gene–gene interaction example (*HERC2* controls *OCA2* expression).
Case thread: Jack's blue eyes (*HERC2/OCA2*); Oliver (tall) and Grace (short) as siblings who differ in height.
Resolves the Ch 5 Looking-ahead `TODO verify Dutch height claim`.

## Introduction (≤100 words, Real)
Around 1860, Dutch men were among the shorter men in Europe (TODO(verify) starting height, e.g. ~165 cm for conscripts). Today young Dutch men average about 184 cm and young women about 171 cm, among the tallest people in the world [Schönbeck 2013; NCD-RisC 2016]. That took about 150 years, only five or six generations: far too fast for the gene pool to have changed much. Question: if height is "in the genes", what changed?

## Review (2 items, from Ch 3 and Ch 5)
1. Thomas and Sarah are both carriers. Lily has thalassemia. Could their next child be unaffected? What chance? (3/4; Ch 3 retrieval.)
2. True or false: most variants in a person's genome harm them. (False; Ch 5 misconception.)

## Learning objectives
1. Distinguish single-gene (monogenic) traits from traits shaped by many genes (polygenic).
2. Explain why many genes of small effect produce continuous variation and a bell-shaped curve.
3. Give examples of the environment changing a trait, including a single-gene condition (PKU).
4. Say what heritability measures, and what it does not.
5. Explain why eye color and earlobes are not simple one-gene traits, using *HERC2/OCA2* as an example of one gene controlling another.
6. Describe epigenetic marks in one or two sentences, without overstating what they do.

## Core concept sections
| Section | Content (≤250 words) | Diagram |
|---|---|---|
| One gene or many? | Lily's condition: one gene, clear categories (affected / carrier / not). Most traits are **polygenic**: many genes, each with a small effect, plus the environment. Spectrum: mostly one gene (β-thalassemia, Huntington) → many genes + environment (height, type 2 diabetes) → mostly environment (the language you speak). **Multifactorial** defined | SVG: spectrum bar with examples |
| Why many genes make a bell curve | One gene, two alleles → 3 groups (Ch 3 Punnett). Add genes: more possible totals, middle values most common (dice analogy: sum of many dice). **Continuous variation**; **normal distribution** defined in words. Oliver (tall) and Grace (short) are siblings: each child gets a different shuffle (Ch 3 crossing over), so siblings can differ a lot | Widget tie-in; static SVG: 1, 2, 10 genes histograms |
| The environment matters too | Dutch: better food, cleaner water, fewer childhood infections (TODO(verify) wording from Schönbeck/NCD-RisC). Same genes, different conditions → different heights. Single-gene example: **PKU**, an enzyme deficiency; a low-phenylalanine diet from birth (found by newborn screening) prevents intellectual disability. Genes and environment work together, not "nature vs nurture" | Mermaid or small SVG: PKU gene + diet → outcome |
| What heritability means | **Heritability** = the share of the *differences* between people in a group that comes from genetic differences, in that group and setting. Twin studies: identical vs non-identical twins. Height heritability ~0.8 in affluent Western cohorts [Silventoinen 2003]. It does **not** say how much of one person's height is "from genes", and high heritability does not mean a trait can't change (the Dutch) | SVG: identical vs non-identical twin comparison (simple) |
| Eye color, earlobes and other "one-gene" traits | Textbook story: brown dominant over blue. Reality: most of the blue/brown difference comes from one variant in *HERC2* that acts as a switch for the nearby *OCA2* gene (gene–gene interaction); other genes give greens, hazels, shades (TODO(verify) Sturm 2008, Eiberg 2008, White & Rabbitt 2013). Jack has blue eyes because he inherited the blue-associated allele from both parents (Margaret → Thomas; Anne → Sarah). Earlobes: a GWAS found 49 regions (TODO(verify) Shaffer 2017); tongue rolling is not single-gene either (TODO(verify) twin data) | SVG: *HERC2* switch → *OCA2* → pigment amount (reuses Ch 2 style) |
| Epigenetics: switches on top of DNA | Every cell has the same DNA, but liver and skin cells use different genes (Ch 2). Chemical marks on DNA and its packaging help set which genes are on: **epigenetic** marks. They change the use of genes, not the letters. Some respond to the environment. Honest limits: in humans, evidence that such marks pass to grandchildren is weak; most are reset in eggs and sperm (TODO(verify) source) | none (text) |

## Explore
**"Build a height"** (spec, `components/height-sim.js`): slider for number of genes (1, 2, 5, 10, 50, 100), each with two alleles adding +1 or 0 cm-units; simulate 1,000 people; histogram changes from 3 bars to a bell curve. Second slider: environment (nutrition: poor / average / good) shifts the mean and adds spread. Readout: mean, tallest, shortest. Fallback SVG: histograms for 1, 10, 100 genes.

## Activity
**Dice heights.** Each learner rolls one die 20 times and tallies the results; then rolls five dice 20 times and tallies the sums. Pool results as a class or in groups. Compare the two shapes: flat vs bell. One die = one gene; five dice = five genes. No hazards (no measuring classmates, to avoid body-image comparisons).

## Self-assessment (4 items)
1. Which is most likely to be polygenic: Huntington disease, sickle cell anemia, adult height? (Height.)
2. Why do more genes give a smoother, bell-shaped spread? (More combinations; middle totals most likely.)
3. Height heritability is about 0.8. Does that mean 80% of your height comes from your genes? (No; it describes differences in a population.)
4. Two brown-eyed parents have a blue-eyed child. Possible? (Yes; both carry the blue-associated *HERC2* allele.)

## Common misconception
**"There is a gene for X"** (intelligence, height, a disease). For most traits, thousands of variants each have a tiny effect; even the strongest single height variants change height by about a millimeter or less (TODO(verify) Yengo 2022). "Gene for" headlines usually mean "a variant linked to a small change in risk". Education-literature source TODO(find) (genetic essentialism / determinism, e.g. Dar-Nimrod & Heine 2011).

## In depth
1. **GWAS in one picture.** Compare DNA of many people at millions of SNPs; find positions where one allele is more common in, say, taller people. Manhattan plot sketch (SVG). Height GWAS of 5.4 million people found ~12,000 independent signals (TODO(verify) Yengo 2022).
2. **Polygenic scores and their limits.** Adding up many small effects gives a score; it predicts groups better than individuals, and works worse in people whose ancestry differs from the study (most GWAS are of European ancestry) (TODO(verify) Martin 2019; Yengo 2022 numbers).
3. **Heritability is a population statistic**, can differ between countries and over time (link to Silventoinen's men vs women).
Signpost: A2, same disease from one gene in one family and many genes in another.

## Practice cases
1. **(Real)** Twin study of height [Silventoinen 2003]: 30,111 twin pairs, heritability 0.87–0.93 (men), 0.68–0.84 (women). What does the number mean? Why might it be lower in women? Does it mean height can't change? (Population differences; more shared-environment effect; no, the Dutch.)
2. **(Real)** PKU: a baby is found by newborn screening to have PKU. With a special diet the child develops normally. Is PKU genetic or environmental? (Both: single gene, outcome depends on diet.) (TODO(verify) source.)
3. **(Hypothetical)** Thomas and Sarah both have brown eyes; Jack has blue eyes. Using the simple *HERC2* model, what were Jack's chances, and what are the chances for their next child? (Both carry one blue-associated allele: 1/4.) Why is the simple model only a first approximation? (Other genes give hazel, green and shades; rare exceptions.)

## Summary
Single-gene vs polygenic; many small effects → bell curve; environment shifts traits (Dutch, PKU); heritability describes differences in a population, not destiny; eye color and earlobes are not simple traits; epigenetic marks change gene use, not letters.

## Looking ahead
Peter drinks milk without trouble; many adults in the world cannot. Why does that differ between populations? Ch 7: variation between populations, lactase persistence, and why "race" is a poor genetic category.

## Decisions for Sufyan
- **A. Practice case 3 (blue-eyed parents, brown-eyed child).** It touches on paternity worries. Keep it as the spec has it, framed only around biology (no mention of paternity), or replace with a family case (Thomas and Sarah, both brown-eyed, have blue-eyed Jack: what are the chances for their next child?).
- **B. Epigenetics.** A short core section (as above, ~200 words), or a paragraph inside "The environment matters too"?
- **C. Myth-busters.** Spec lists three. Plan: "the gene for X" as the Common misconception box; eye color and earlobes inside a core section. OK?

## Facts to verify before writing
- Dutch height: 19th-century starting height (conscripts ~1860); 183.8 / 170.7 cm (Schönbeck 2013, logged); NCD-RisC 2016; stated causes of the increase.
- Silventoinen 2003 (logged).
- *HERC2* rs12913832 regulates *OCA2* expression; share of blue/brown variation explained; blue-eyed parents with brown-eyed child possible (Eiberg 2008; Sturm 2008; White & Rabbitt 2013 review).
- Earlobe attachment GWAS: 49 loci (Shaffer et al. 2017 AJHG).
- Tongue rolling not single-gene (twin data, e.g. Martin 1975; McDonald's "Myths of human genetics" as a secondary source).
- PKU: *PAH*, newborn screening, low-phenylalanine diet prevents intellectual disability (GeneReviews / review).
- Height GWAS: Yengo 2022 Nature (5.4 million people; 12,111 SNPs; variance explained; ancestry transfer); typical per-variant effect size.
- Polygenic score transfer across ancestries (Martin et al. 2019 Nat Genet).
- Epigenetics: reprogramming in germ cells; weak evidence for transgenerational inheritance in humans (a review, e.g. Horsthemke 2018 Nat Commun).
- Education literature: genetic essentialism / "gene for" misconception.
