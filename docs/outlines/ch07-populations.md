# Ch 7 outline — Populations, history and ancestry

Status: **approved 2026-12-08** (A: name European −13910T for Peter; B: both widgets; C: variegate porphyria; D: race/ancestry as planned). ~40 min. Model: Ch 1, Ch 3–6.
Spec flags this chapter as sensitive (race, ancestry, evolution): review gate after Ch 7. Evolution is presented as established science through its mechanisms, with medical examples; factual, respectful, no polemics.
Coverage (docs/coverage-matrix.md): concepts 15, 17, 18, 19 (variation → evolution; selection; populations over generations).
Case thread: Peter's lactase persistence; the family's *HBB* variant as a Mediterranean variant (Ch 5).

## Introduction (≤100 words, Real)
Most babies can digest lactose, the sugar in milk. In most of the world, the ability fades after childhood. But most adults in northern Europe, and in some herding peoples of Africa and the Middle East, keep it for life (TODO(verify) frequencies, Itan 2010). The variants that let adults digest milk arose separately in Europe, Arabia and East Africa [Tishkoff 2007; Enattah 2008]. Question: why did the same ability become common in some places and stay rare in others?

## Review (2 items, from Ch 5 and Ch 6)
1. One copy of the sickle cell variant protects against what? (Severe malaria; Ch 5 misconception.)
2. Heritability describes differences within a group. Does a difference in average height between two countries show a genetic difference? (No; Ch 6.)

## Learning objectives
1. Define allele frequency and calculate it from a simple count.
2. Name four forces that change allele frequencies: mutation, natural selection, genetic drift and migration.
3. Explain lactase persistence and malaria resistance as examples of natural selection, including heterozygote advantage.
4. Explain why chance changes allele frequencies faster in small populations, and what a founder effect is.
5. Explain why most human genetic variation lies within populations, and what ancestry tests can and cannot tell you.

## Core concept sections
| Section | Content (≤250 words) | Diagram |
|---|---|---|
| Allele frequency | A **population**'s gene pool; **allele frequency** = share of all copies of a gene in a group that are a given allele. Worked count: 100 people, 200 copies. Frequencies differ between places; that is why some conditions are common in some regions. Populations change when allele frequencies change over generations: that is **evolution** | SVG: jar of 20 beads → frequency |
| Four forces of change | **Mutation** makes new alleles (Ch 5); **natural selection** favors alleles that help survival and having children; **genetic drift** is chance; **migration** (gene flow) moves alleles between groups. One line each, then the next three sections take them in turn | Mermaid: four forces → allele frequency |
| Natural selection: milk | Lactase persistence: a switch (enhancer) near *LCT*, inside *MCM6*, keeps the gene on in adults (reuse Ch 6 "switch" idea). Where people herded cattle and drank fresh milk, persistence helped; the variants rose in frequency. Different variants in Europe, Arabia and East Africa: the same solution found more than once. Peter carries a persistence allele (decision A) | SVG: three regions, three variants, same effect |
| Malaria and hemoglobin | Malaria is caused by a parasite carried by mosquitoes. Carriers of sickle cell or β-thalassemia variants are protected from severe malaria (taylor2012 reused for sickle; thal protection TODO(verify)). Two copies cause disease; one copy helps → **heterozygote advantage** keeps the variant common where malaria was common. Map overlap: historical malaria and *HBB* variants (Mediterranean, Africa, Middle East, South Asia) [Weatherall & Clegg 2001]. Why Lily's variant is common in Sardinia | Widget 2 + SVG/fallback |
| Chance: drift and founders | **Genetic drift**: in each generation, which alleles get passed on is partly luck (Ch 3 coin tosses). In small groups luck matters more: alleles can vanish or take over. **Founder effect**: a small group starts a new population; its alleles, by chance, set the new group's frequencies. Example: variegate porphyria in South Africa (decision C) | Widget 1 (drift) |
| Migration, ancestry and "race" | Humans arose in Africa and spread around the world (TODO(verify) source/date); migration mixes gene pools. Variation is gradual across geography, not split into separate groups; most variation is within populations, not between them (TODO(verify) Lewontin 1972 / Rosenberg 2002 figures). Ancestry tests compare your DNA with reference groups: results are estimates, depend on the reference panels, and differ between companies | SVG: gradual clines vs boxes |

## Explore
1. **Drift simulator** (new, `components/drift-sim.js`): population size (10, 50, 500), starting frequency, 100 generations, 5 replicate lines. Small populations lose or fix alleles quickly.
2. **Malaria and *HBB*** (new, `components/malaria-sim.js`): toggle malaria on/off; deterministic selection model with illustrative fitness values (AA slightly lower survival with malaria, AS highest, SS very low). Frequency settles at a balance with malaria, falls slowly without. Fallback SVGs for both. (Decision B.)

## Activity
**Bag of alleles.** Each group gets a bag with 10 beads (or paper slips): 5 of one color, 5 of another. Draw 10 times with replacement to make the "next generation", refill the bag to match, repeat for 10 generations; record the count. Compare groups: does any color vanish? Repeat with 50 beads if time allows. Hazard note: beads are a choking risk for young children; use paper slips if needed. No sweets (allergies).

## Self-assessment (4 items)
1. In a group of 50 people, 10 copies of an allele out of 100: frequency? (0.1.)
2. Why does the sickle cell variant stay common where malaria is common, although two copies cause disease? (Heterozygote advantage.)
3. Which population is most affected by drift: 20, 2,000 or 2 million people? (20.)
4. "Most genetic differences between people are differences between continents." True? (False.)

## Common misconception
**"Races are separate genetic groups."** Human variation changes gradually across geography; there are no sharp genetic borders; most variation is found within any population. Ancestry is a real and useful idea; "race" categories are social and historical, and a poor guide to anyone's genes (TODO(verify) ASHG 2018 statement; Rosenberg 2002; NASEM 2023 report on population descriptors). Education source: TODO(find) (e.g. Donovan et al. on race essentialism in genetics teaching).

## In depth
1. **Hardy–Weinberg.** With allele frequencies p and q, expected genotype frequencies p², 2pq, q² under random mating. Use: from the frequency of a recessive condition, estimate the carrier frequency. Worked example with Cyprus numbers (carrier ~12%, so q ≈ 0.06 and affected births ≈ 1 in 280 without prevention, TODO compute and phrase carefully).
2. **F_ST in plain words**: a measure of how much of the variation lies between groups rather than within them; for humans it is low (TODO(verify) ~0.1–0.15).
3. **Runs of homozygosity**: long stretches where both copies are identical; more common in children of related parents (Ch 4) and in small or isolated populations. Lily's two *HBB* copies come from one ancestor (Ch 4 link).

## Practice cases
1. **(Real)** *HBB* carrier frequencies: Cyprus ~12% [Kountouris 2016] vs a non-endemic region (TODO(verify) figure, e.g. UK or northern Europe from Weatherall & Clegg 2001 or Modell & Darlison 2008). Explain the difference.
2. **(Real)** Founder effect: variegate porphyria in South Africa; R59W in *PPOX* found in 43 of 45 patients from 26 of 27 families, traced to a 17th-century Dutch immigrant [Meissner 1996]. Why is it common there and rare in the Netherlands? (Decision C.)
3. **(Hypothetical)** Peter is lactase persistent; Margaret is not. Persistence is dominant. Thomas digests milk as an adult. What can you say about Thomas's genotype, and what chance does each of his children have of inheriting Peter's persistence allele from him? (Ch 3 retrieval; depends on Peter's genotype: if heterozygous, ...)

## Summary
Allele frequency; four forces; selection (milk, malaria, heterozygote advantage); drift and founders; humans vary gradually, most variation within groups; ancestry estimates are estimates.

## Looking ahead
Chloe and Ben, who are cousins, are engaged. Both may carry the family's *HBB* variant. What tests could they take, and what would the results mean? Ch 8: genetics in your life.

## Decisions for Sufyan
- **A. Peter's lactase allele.** The family has Western names, so the European −13910T allele fits best. Name it (and use it in pc7-3), or keep it unnamed ("a persistence allele") so the family's background stays open?
- **B. Interactives.** Spec has two (drift + malaria). Build both, or drift only with a static malaria figure to keep scope down?
- **C. Founder-effect case.** Variegate porphyria in South Africa (sources partly verified), or another well-known example (e.g. Ellis–van Creveld syndrome in the Old Order Amish; "Finnish disease heritage")? Ashkenazi examples avoided to keep the chapter from singling out one religious group; say if you'd rather include them.
- **D. Race and ancestry section.** Plan: one core section plus the misconception box; wording follows ASHG 2018 and NASEM 2023 guidance (use "ancestry" and "population", explain "race" as a social category). OK, or do you want it lighter/heavier?

## Facts to verify before writing
- Lactase persistence: worldwide and regional frequencies (Itan 2010; Ségurel & Bon 2017 review); allele names and the enhancer mechanism (Tishkoff 2007; Enattah 2008; Olds & Sibley 2003 or Lewinsky 2005).
- Selection strength for lactase persistence (Bersaglieri 2004; Tishkoff 2007) — qualitative only.
- Malaria–*HBB* overlap (Weatherall & Clegg 2001; Piel 2010 sickle map); β-thalassemia carrier protection against malaria (e.g. Taylor 2012 also covers α/β-thal?).
- Cyprus carrier ~12% (Kountouris 2016, logged); a non-endemic comparator.
- Variegate porphyria R59W founder (Meissner 1996; Groenewald 1998).
- Out-of-Africa timing (e.g. ~60,000–70,000 years ago for dispersal; a review).
- Share of variation within vs between populations (Lewontin 1972 ~85%; Rosenberg 2002 93–95%); F_ST for humans.
- ASHG 2018 statement on genetics and race; NASEM 2023 "Using Population Descriptors in Genetics and Genomics Research".
- Ancestry tests: results differ by company and reference panel (a peer-reviewed source, e.g. Royal et al. 2010 AJHG).
- Education literature on race essentialism in genetics teaching (Donovan et al. 2019 or similar).
