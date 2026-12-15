# Ch 3 outline — Inheritance: the rules of the game

Status: **approved 2026-12-03** (A: keep all core; B: family introduced here; C: as proposed). ~40 min. Model: Ch 1.
Coverage additions (docs/coverage-matrix.md, concepts 4, 5, 13): meiosis made explicit; independent assortment in the core path; crossing over / recombination as the reason siblings differ.

## Introduction (≤100 words, Real)
In 1865 a monk named Gregor Mendel stood before the Natural History Society of Brno and described eight years of work with pea plants. He had crossed plants, counted their offspring by the thousand, and found that traits came back in fixed ratios. Nobody in the room knew what DNA or a gene was. Question: how could counting peas reveal rules that still predict the chances for a human family today?
Facts: read Feb 8 and Mar 8 1865; published 1866 (hooks-and-cases, TODO(verify) primary citation). "Eight years" TODO(verify) (Mendel states his experiments ran ~1856–1863) or drop.

## Review (2 items, from Ch 1–2)
1. How many chromosomes does a body cell have, and how are they organized? (46, 23 pairs; one of each pair from each parent.) Sets up "genes come in pairs".
2. Two versions of a gene differ by one letter. What can that change? (The codon, possibly the amino acid, the protein.) Sets up "allele".

## Learning objectives
1. Use the terms allele, genotype, phenotype, homozygous and heterozygous correctly.
2. Explain dominant and recessive with Mendel's pea crosses.
3. Describe how meiosis gives each egg or sperm one copy of each chromosome.
4. Explain why siblings differ: independent assortment and crossing over.
5. Use a Punnett square and simple probability to predict offspring, and explain why each pregnancy is independent.

## Core concept sections
| Section | Content (≤250 words) | Diagram |
|---|---|---|
| Genes come in pairs: alleles | Two copies of each autosomal gene, one per parent (link to 23 pairs). **Allele** = a version of a gene (link to Ch 2 sequence). **Genotype** (e.g. *Aa*) vs **phenotype**; **homozygous** / **heterozygous**. Convention: capital = dominant allele; in human genetics real allele names are used later (Ch 5) | SVG: a chromosome pair with one gene locus marked, alleles in two colors, labeled genotype |
| Mendel's peas: dominant and recessive | True-breeding round × wrinkled → all round (F1); F1 × F1 → ~3 round : 1 wrinkled (F2). **Dominant**: shows with one copy; **recessive**: needs two. Molecular view in one sentence: often one working copy makes enough protein | Mermaid TB: P → F1 → F2 with counts |
| Making eggs and sperm: meiosis | **Meiosis** halves 46 → 23: each **gamete** gets one chromosome from each pair, so one allele of each gene (Mendel's segregation). **Fertilization** restores 46. Contrast with ordinary cell division (Ch 1 replication) in one line | SVG: one chromosome pair, simplified meiosis → 4 gametes → fertilization |
| Why siblings differ: shuffling and crossing over | **Independent assortment**: each pair sorts on its own; 2²³ ≈ 8.4 million chromosome combinations per parent. **Crossing over** (recombination): partner chromosomes swap segments before they separate, so each chromosome passed on is a new mix of grandparents' DNA. Result: apart from identical twins, no two siblings get the same set | SVG: two-color chromosome pair before/after a crossover |
| Predicting chances: Punnett squares | Punnett square for *Aa* × *Aa*: 1 *AA* : 2 *Aa* : 1 *aa*, so 1/4 chance of the recessive phenotype. Probability rules in plain words: chances are per pregnancy; independent events multiply (1/4 × 1/4 for two affected children) | Static Punnett square (reuse widget fallback) |

## Explore
1. **Punnett square builder** (exists as demo, `components/punnett.js`): pick both parents' genotypes; grid, genotype and phenotype ratios.
2. **"Make 100 babies"** (new, `components/baby-sim.js`): choose parent genotypes and n (10, 100, 1,000); random gametes; observed vs expected bar chart that converges as n grows. Seeded "re-run" button. Fallback SVG.

## Activity
**Coin babies** (spec): one coin per parent (heads = *A*, tails = *a*); make 20 babies, tally *AA*/*Aa*/*aa*, pool class results and compare with 1:2:1. Safety note as in the demo.

## Self-assessment (4 items)
1. Define heterozygous (option with genotype *Aa*).
2. *Aa* × *aa*: chance of an *aa* child? (1/2.)
3. Misconception (spec): a couple's first child has a recessive condition; is the next child safe? (No; still 1/4 each pregnancy.)
4. Why are siblings (not identical twins) genetically different? (Assortment + crossing over; distractor: "because of mutations only".)

## Common misconception
**"Dominant means stronger or more common."** Dominance describes how two alleles interact in one person, not how frequent an allele is. Examples: Huntington disease is caused by a dominant allele and is rare; blood group O is recessive yet common in many populations (TODO(verify) both; cite education literature on this misconception, TODO(find source)).

## In depth
**Mendel's wrinkled pea, explained 125 years later.** The wrinkled allele carries an inserted piece of DNA that disrupts a starch-branching enzyme gene (*SBE1*); seeds make less starch, hold more sugar and water, and wrinkle as they dry (Bhattacharyya et al. 1990, Cell; TODO(verify)). Ties Ch 2 (gene → protein) to Ch 3 (recessive = no working copy). Short second part: how close is 2.96:1 to 3:1? Expected vs observed counts, chi-square in words (spec's Go deeper), no formula beyond one line.

## Practice cases
1. **(Real)** Mendel's seed shape: 5,474 round, 1,850 wrinkled (hooks-and-cases). Compute the ratio; compare with 3:1; why is it not exact?
2. **(Real)** Mendel's two-trait cross: round/yellow × wrinkled/green F2 counts 315 : 108 : 101 : 32 (TODO(verify)). Compare with 9:3:3:1; what does this show about independent assortment?
3. **(Hypothetical — introduces the case family, see Decision B)** Thomas and Sarah are both healthy. Their baby daughter Lily is diagnosed with β-thalassemia, a recessive condition. What are Thomas's and Sarah's genotypes? What is the chance their next child is affected? Answer: both carriers (*Aa*); 1/4 each pregnancy.

## Summary
Alleles in pairs; dominant/recessive; meiosis gives one copy per gamete; assortment and crossing over make siblings different; Punnett squares give per-pregnancy chances.

## Looking ahead
Lily's diagnosis raises a family question: who else might carry the allele? Ch 4 reads the evidence in family trees, starting with Queen Victoria's descendants.

## Decisions for Sufyan
- **A. Scope.** Three coverage additions make the core ~2,500 words (Ch 2: 2,256). OK, or move crossing over to In depth?
- **B. Case family.** Lily and her parents have not appeared in Ch 0–2, though the case bible lists Lily from Ch 1. Introduce them here (practice case 3 + Looking ahead), or go back and seed them in Ch 0–2?
- **C. Misconception choice.** Spec has two; the callout takes "dominant = common", the "next child is safe" one becomes quiz item 3.

## Facts to verify before writing
- Mendel 1865 talks / 1866 publication (primary citation); duration of experiments.
- F2 dihybrid counts 315/108/101/32.
- *SBE1* insertion as the basis of wrinkled seeds (Bhattacharyya 1990).
- Huntington disease dominant and rare; blood group O recessive and common.
- Education literature on the "dominant = common" misconception.
- 2²³ ≈ 8.4 million (arithmetic); crossing over qualitative only (no per-meiosis numbers).
