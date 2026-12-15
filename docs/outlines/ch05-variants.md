# Ch 5 outline — Variants: typos in the instructions

Status: **approved 2026-12-07** (A: name codon 39 nonsense; B: six sections; C: achondroplasia, Real). ~40 min. Model: Ch 1, Ch 3–4.
Coverage addition (docs/coverage-matrix.md, concept 12): causes of variants (replication errors, UV, chemicals; repair; de novo rate).
Case thread: Lily's *HBB* variant is named here (Decision A).

## Introduction (≤100 words, Real)
In 1949, Linus Pauling and colleagues compared hemoglobin from people with and without sickle cell anemia. The two proteins moved differently in an electric field: the disease came from a change in one protein. They called it "a molecular disease" [Pauling 1949]. A few years later, Vernon Ingram showed that the difference was a single amino acid out of nearly 150 in each β-globin chain [Ingram 1957]. Question: how can one changed building block, and one changed DNA letter, cause a lifelong disease?

## Review (2 items, from Ch 2 and Ch 4)
1. GAA and GAG both code for glutamate. A change from one to the other alters the protein how? (Not at all; redundancy, Ch 2 q2-5.)
2. Lily's parents are both carriers. Chance their next child is affected? (1/4; Ch 3–4 retrieval.)

## Learning objectives
1. Use the terms variant, mutation and SNP correctly, and explain why most variants are harmless.
2. Classify a single-letter change as silent, missense or nonsense, and predict its effect on the protein.
3. Explain why insertions and deletions can cause a frameshift, and why some do not.
4. Describe how new variants arise: copying errors, UV light and chemicals, and how cells repair DNA.
5. Distinguish inherited (germline), de novo and somatic variants, and say which can be passed on.

## Core concept sections
| Section | Content (≤250 words) | Diagram |
|---|---|---|
| What a variant is | **Variant** = any difference from a reference sequence; "mutation" = the event that creates one (current clinical usage prefers "variant"; ACMG/AMP 2015, TODO(verify)). **SNP/SNV**: a single-letter variant; a common one is a SNP. Each genome differs from the reference at ~4–5 million sites (1000 Genomes 2015, TODO(verify)); almost all are harmless | Text-scale bar or simple figure (optional; reuse Ch 0 numbers) |
| Single-letter changes | **Silent** (same amino acid), **missense** (different amino acid), **nonsense** (stop codon → short protein). Sentence analogy THE CAT ATE THE RAT. Sickle cell = missense: GAG → GTG, glutamate → valine (legacy "position 6"; HGVS c.20A>T p.(Glu7Val), detail in In depth). Lily's variant = nonsense: CAG → TAG | SVG: sentence analogy side by side (normal / silent / missense / nonsense / frameshift) |
| Insertions, deletions and frameshifts | Adding or removing letters. Not a multiple of 3 → **frameshift**: every codon after the change is misread, usually soon hitting a stop. Multiple of 3 → **in-frame**: one amino acid lost or gained. *CFTR* F508del: three letters deleted, one phenylalanine missing, the rest intact | Frameshift row of the same SVG; codon-ruler illustration |
| One gene, two diseases | *HBB* variants cause two different conditions. Sickle cell: protein made, but changed shape → sticky hemoglobin, sickled cells. β-thalassemia: too little or no β-globin; hundreds of different variants (TODO(verify) count, HbVar/IthaGenes). Lily: homozygous for codon 39 nonsense (β⁰) | SVG: normal / sickle / β⁰ — protein made? shape? amount? |
| Where new variants come from | Copying errors during replication (Ch 1); damage from UV light and chemicals such as those in tobacco smoke; repair enzymes fix most damage. Each child carries ~60–70 new variants not in either parent (TODO(verify), e.g. Jónsson 2017), more with older fathers | Mermaid: damage/error → repair → (fixed | variant) |
| Inherited, de novo or somatic | **Germline** variant: in egg or sperm, in every cell of the child, can be passed on. **De novo**: new in an egg, sperm or early embryo, so a child can have a variant neither parent has. **Somatic**: arises in a body cell, affects only its descendants (e.g. skin cancer), not passed on | SVG flowchart (spec Diagram 2) |

## Explore
**"Edit the gene"** (new, `components/edit-gene.js`, reuses `genetic-code.js`): a 21-letter coding sequence (start…stop) with a live protein translation; the learner substitutes, inserts or deletes a letter; label updates to silent / missense / nonsense / frameshift / in-frame. Presets: silent; sickle-like missense (GAG→GTG); nonsense (CAG→TAG); frameshift producing an early stop; in-frame deletion. Fallback SVG.

## Activity
**Mutate a message.** In pairs: write a sentence of three-letter words. Partner draws a card (substitute / insert / delete one letter) and applies it; the writer reads the result in three-letter blocks from the start. Classify each result. No hazards.

## Self-assessment (4 items)
1. CTT → CTC (both leucine): which type? (Silent.)
2. Why does deleting one letter usually do more harm than deleting three? (Frameshift vs in-frame; *CFTR* F508del distractor.)
3. A smoker develops a lung tumor with a variant in its cells. Can it be passed to their children? (No; somatic.)
4. A child has a dominant condition; neither parent has the variant. Most likely explanation? (De novo.)

## Common misconception
**"All mutations are bad."** Most variants have no effect; a few are helpful (lactase persistence, Ch 7; sickle carriers' protection against severe malaria, TODO(verify) source). Whether a variant harms depends on where it is and what it changes. Education-literature source TODO(find).

## In depth
**Short proteins and the cell's quality control.** A premature stop codon is copied into mRNA as normal (transcription is unaffected); the problem arises in translation. Cells often detect such mRNAs and destroy them (**nonsense-mediated decay**), so no protein at all is made (TODO(verify) for codon 39, β⁰). Second part: numbering — why the sickle variant is "position 6" in older papers and p.(Glu7Val) today (the starting methionine). Third part, short: somatic variants accumulate with age and drive cancer. Signpost: A1 on how geneticists decide whether a variant causes disease.

## Practice cases
1. **(Real)** Sickle cell: the β-globin codon reads GAG; the sickle allele has GTG. Use the codon table: what amino acid change? What type? Why does one amino acid matter? (Glu→Val, missense; valine makes hemoglobin molecules stick together when oxygen is low.)
2. **(Real)** β-thalassemia in Sardinia: most cases come from one nonsense variant, codon 39 CAG → TAG (Trecartin 1981; TODO(verify) frequency). What is the effect on the protein? Why is a person with two copies unable to make β-globin? Lily carries two copies of this variant.
3. **(Hypothetical)** A baby is born with achondroplasia-like features [or a generic dominant condition]; both parents are unaffected and test negative for the variant. Germline inherited, de novo or somatic? What is the chance for a sibling? (De novo; low, but not zero because of germline mosaicism — In depth one sentence, TODO(verify) wording.)

## Summary
Variants are differences, mostly harmless; silent / missense / nonsense; frameshift vs in-frame; one gene can cause two diseases; variants arise from copying errors and damage; germline vs de novo vs somatic.

## Looking ahead
Lily's condition depends on one gene. Most traits, like height, depend on many genes and the environment: the Dutch became the tallest people in the world in about 150 years, far too fast for their genes to have changed (Ch 6 opening).

## Decisions for Sufyan
- **A. Lily's variant.** Name it as the codon 39 nonsense variant (CAG → TAG; HGVS c.118C>T p.(Gln40Ter)), common in Sardinia and around the Mediterranean? Ties Ch 5 (nonsense), In depth (no protein) and A1. Alternative: keep it unnamed ("a variant that stops β-globin being made").
- **B. Scope.** Six core sections (~2,700 words, like Ch 4). The "causes" section is the coverage addition. OK?
- **C. Practice case 3.** Use achondroplasia (real, ~80% de novo, TODO(verify)) as a Real case, or keep a generic Hypothetical?

## Facts to verify before writing
- Pauling et al. 1949 (electrophoresis, "molecular disease"); Ingram 1956/1957 (single amino acid, Glu→Val); β-globin length (146 amino acids).
- GAG → GTG for the sickle codon; c.20A>T p.(Glu7Val) (ClinVar 15333, done); legacy numbering explanation.
- Codon 39 CAG → TAG, β⁰, frequency in Sardinia (Trecartin 1981; HbVar/IthaGenes); NMD for this variant.
- Number of known β-thalassemia variants (HbVar / IthaGenes).
- Variants per genome vs reference (1000 Genomes 2015: 4.1–5.0 million sites).
- De novo variants per child, paternal age effect (Jónsson et al. 2017 Nature).
- UV (pyrimidine dimers) and tobacco smoke as mutagens; repair (qualitative).
- Sickle carrier protection against severe malaria (Allison 1954; recent review).
- "Variant" vs "mutation" terminology (ACMG/AMP 2015, Richards et al.).
- Achondroplasia: *FGFR3*, ~80% de novo (GeneReviews).
- Education literature on "mutations are always harmful".
