# Ch 4 outline — Family trees: reading the evidence

Status: **approved 2026-12-07** (A: pedigree as drawn; B: short core section; C: fictional family; D: XLD/mito in In depth only). ~40 min. Model: Ch 1, Ch 3.
Uses: Ch 3 tools (alleles, Punnett, per-pregnancy chance). Introduces the full case-family pedigree (case bible §1).

## Introduction (≤100 words, Real)
Queen Victoria's youngest son, Leopold, had hemophilia, a condition in which blood does not clot properly. Through her daughters, it reached the royal families of Spain, Germany and Russia; Tsarevich Alexei, heir to the Russian throne, was among those affected. In 2009, DNA from the remains of the Russian royal family identified the cause: a variant in *F9*, the gene for clotting factor IX (hemophilia B) [@rogaev2009]. Victoria and her daughters were healthy. Question: how could a condition pass silently through healthy women, and how can a family tree reveal who carried it?

## Review (2 items, from Ch 3)
1. *Aa* × *Aa*: chance of an *aa* child? (1/4.) Retrieval of the Punnett square.
2. A dominant allele is one that… (shows its effect with one copy; distractor "is the most common", the Ch 3 misconception).

## Learning objectives
1. Read and draw a pedigree using standard symbols.
2. Recognize autosomal recessive, autosomal dominant and X-linked recessive patterns.
3. Explain why X-linked recessive conditions mostly affect males and are never passed from father to son.
4. Calculate the chance that an unaffected sibling of an affected child is a carrier (2/3).
5. Explain why a marriage between relatives raises the chance of a recessive condition.

## Core concept sections
| Section | Content (≤250 words) | Diagram |
|---|---|---|
| Drawing a family tree | **Pedigree**: square = male, circle = female, filled = affected, half-filled or dot = carrier, line between partners, children below, Roman numerals for generations, arrow for the **proband** (the person who brought the family to attention). Double line = partners who are related. Standard symbols (NSGC, TODO(verify) Bennett et al. 2008/2022) | SVG legend of symbols |
| Autosomal recessive | Unaffected parents can have an affected child; often appears in one sibship and "skips" generations; both sexes equally. Lily's family as the worked example: Thomas and Sarah unaffected, Lily affected | SVG: Lily's nuclear family (II–IV, partial) |
| Autosomal dominant | Appears in every generation; an affected person usually has an affected parent; each child of an affected parent has a 1/2 chance; both sexes; can pass father to son. Example: Huntington disease (Ch 3) | SVG: 3-generation dominant pedigree |
| X-linked recessive | Males have one X, so one copy of the variant is enough; females usually need two. Carrier mothers pass it to half their sons; affected fathers pass it to all daughters (carriers) and no sons. Hemophilia as the example | SVG: simplified Victoria pedigree (Victoria → Alice, Beatrice, Leopold → selected grandchildren) |
| The healthy sibling's chances | Jack (Lily's brother) is unaffected. Of the four Punnett boxes, *bb* is ruled out; of the three left, two are carriers → **2/3**, not 1/2. Conditional probability in plain words: new information removes possibilities | Punnett square with the *bb* box crossed out |
| Related parents | Thomas and Sarah are first cousins. A rare variant in a shared grandparent can reach both through different children. First cousins share about 1/8 of their DNA from common ancestors; the chance of a recessive condition rises, though most children of cousins are healthy (TODO(verify) absolute risk figure, e.g. Bennett et al. 2002). Non-stigmatizing: cousin marriage is common in many parts of the world | SVG: full four-generation case pedigree (case bible §1), loop highlighted |

## Explore
1. **"Pedigree detective"** (new, `components/pedigree-detective.js`): 5 pedigrees of increasing difficulty; learner chooses AR / AD / XLR; feedback names the clue (e.g. "affected father, affected son: rules out X-linked"). Pedigrees drawn in SVG from a small JSON description.
2. **"The healthy sibling's chances"** (new, `components/sibling-chance.js`): step-by-step reveal; Punnett square → cross out *bb* → 2 of 3 boxes highlighted. Fallback SVG.

## Activity
**Draw Lily's family tree** from a written description of the family (who married whom, who is affected, ages). Learners use the standard symbols, then mark who must be a carrier and who might be. Answer: the case pedigree. Deliberately not the learner's own family (privacy: adoption, donor conception, unknown relatives).

## Self-assessment (4 items)
1. What does a half-filled circle mean? (Female carrier.)
2. A condition appears in every generation and an affected father has an affected son. Which pattern fits? (AD; XLR ruled out by father-to-son.)
3. Why are boys more often affected by hemophilia? (One X.)
4. Jack's chance of being a carrier? (2/3; distractor 1/2.)

## Common misconception
**"If mostly boys are affected, it must be X-linked."** In a small family, a sex imbalance can arise by chance; some autosomal conditions show differently in males and females. The decisive clue is father-to-son transmission, which rules out X-linkage. (TODO: education-literature source if one exists; otherwise no citation.)

## In depth
**Conditional probability and Bayes.** Why 2/3: the Punnett square gives prior chances; the observation "unaffected" removes one outcome; renormalize. Extend in words: if Jack later had a carrier test, the 2/3 becomes 0 or 1. One-line formula, a worked table.

## Practice cases
1. **(Real)** The royal hemophilia pedigree: given a simplified tree, which of Victoria's daughters must have been carriers, and what is the evidence? (Alice, Beatrice: affected sons and carrier daughters; TODO(verify) with a peer-reviewed source.)
2. **(Real)** Huntington disease in the Lake Maracaibo families of Venezuela: a very large family with many affected members helped locate the gene on chromosome 4 in 1983 (Gusella et al. 1983, TODO(verify)). Questions: which pattern? What chance does each child of an affected parent have?
3. **(Hypothetical)** Thomas and Sarah, first cousins: trace how one variant from their shared grandparents (I-1 or I-2) could reach both. What is the prior chance that Sarah's sister Helen is a carrier? (1/2.)

## Summary
Pedigree symbols; three patterns and their clues; no father-to-son for X-linked; unaffected sibling 2/3; related parents raise recessive risk.

## Looking ahead
Lily's variant is one changed letter in *HBB*. Ch 5 asks what kinds of changes happen in DNA, starting with the first disease traced to a single protein change: sickle cell anemia.

## Decisions for Sufyan
- **A. Pedigree.** This chapter introduces the full four-generation family tree (case bible §1): Thomas and Sarah first cousins; Chloe and Ben both John's grandchildren. Approve as drawn?
- **B. Consanguinity.** A short, neutral core section ("Related parents") plus practice case 3. OK, or keep it only as a practice case? It is a sensitive topic.
- **C. Activity.** Draw the fictional family from a description (recommended, avoids privacy issues), or the learner's own family for a harmless trait?
- **D. Scope.** X-linked dominant and mitochondrial inheritance left out of core (one sentence in In depth). OK?

## Facts to verify before writing
- Rogaev et al. 2009: *F9* variant, hemophilia B, Alexei; notation of the variant (keep out of the opening if uncertain).
- Victoria's carrier daughters (Alice, Beatrice), Leopold affected; peer-reviewed or medical-genetics source.
- NSGC standardized pedigree nomenclature (Bennett et al. 2008; 2022 update).
- First-cousin absolute risk increase (Bennett et al. 2002, J Genet Couns).
- First cousins share ~1/8 of DNA (coefficient of relationship).
- Gusella et al. 1983, HD mapped to chromosome 4 using Venezuelan kindred.
