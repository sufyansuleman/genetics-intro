# Case bible — integrative case study

Internal reference for the hypothetical family in Ch 10 (integrative case study) and its revisits in A1–A2.
Ch 10 and A1–A2 are checked against this file. The family is hypothetical; first names only, no surname.
Status: **Pedigree approved 2026-12-07**; Ch 10 written 2026-12-09 and checked against this file (4 generations; Chloe and Ben both John's grandchildren). Genotype tables come after the structure is approved.

## 1. Pedigree

Standard pedigree numbering (generation in Roman numerals, individual left to right).
Four generations are needed: the consanguineous loop requires the shared great-grandparents.
Living generations are II–IV; Generation I is deceased and appears only as the shared ancestors in the Ch 10 pedigree.

- **I-1 + I-2** (great-grandparents, deceased; shared ancestors)
  - **II-1 Peter** + II-2 Margaret
    - **III-1 Thomas** + **III-4 Sarah** ← first-cousin marriage
      - IV-1 Lily (affected)
      - IV-2 Jack
    - III-2 Emma + III-3 Paul
      - IV-3 Oliver
      - IV-4 Grace
  - **II-3 John** + II-4 Anne
    - **III-4 Sarah** (married to Thomas, above)
    - III-5 Mark + III-6 Laura
      - **IV-5 Chloe** ← engaged to Ben (first cousins)
    - III-7 Helen + III-8 David
      - **IV-6 Ben**

The SVG pedigree for Ch 10 is drawn from this list and the cast table.

## 2. Cast

| ID | Name | Relationship | Age | Case role (chapter tools it draws on) |
|---|---|---|---|---|
| I-1, I-2 | (unnamed) | Peter and John's parents | deceased | Common ancestors; source of the shared *HBB* variant |
| II-1 | Peter | Grandfather | 80 | Drinks milk with no trouble → lactase persistence (Ch 7) |
| II-2 | Margaret | Grandmother | 77 | Blue eyes, nobody else in II–III has them (Ch 6) |
| II-3 | John | Peter's brother | 76 | *HBB* carrier (unknown to him) |
| II-4 | Anne | John's wife, unrelated | 74 | Carries a blue-eye allele, which is how Sarah gets one |
| III-1 | Thomas | Peter & Margaret's son | 34 | Carrier; Lily's father. Ch 9 (pc9-3, You decide): he and Sarah consider another child |
| III-2 | Emma | Thomas's sister | 38 | Oliver & Grace's mother; average height |
| III-3 | Paul | Emma's husband, unrelated | 40 | Average height; **source of the diabetes thread** (§4) |
| III-4 | Sarah | John's daughter; Thomas's first cousin and wife | 31 | Carrier; Lily's mother |
| III-5 | Mark | Sarah's brother | 45 | Chloe's father; carrier status unknown (prior 1/2) |
| III-6 | Laura | Mark's wife, unrelated | 44 | — |
| III-7 | Helen | Sarah's sister | 47 | Ben's mother; carrier status unknown (prior 1/2) |
| III-8 | David | Helen's husband, unrelated | 50 | — |
| IV-1 | Lily | Thomas & Sarah's daughter | 8 months | Transfusion-dependent β-thalassemia (Ch 3–5, 8, 9, A1); family first introduced in Ch 3. Ch 9: too young for exa-cel as first approved (12+) |
| IV-2 | Jack | Thomas & Sarah's son | 6 | Unaffected; carrier probability 2/3 (Ch 4); **blue eyes** (Ch 6) |
| IV-3 | Oliver | Emma & Paul's son | 17 | Tall (Ch 6); MODY question (A2) |
| IV-4 | Grace | Emma & Paul's daughter | 14 | Short (Ch 6) |
| IV-5 | Chloe | Mark's daughter | 19 | Engaged to Ben; asks about testing (Ch 8–9) |
| IV-6 | Ben | Helen's son | 23 | Chloe's first cousin and fiancé |

## 3. Why this structure (design notes)

- **Chloe and Ben are both John's grandchildren.** That makes them first cousins, as the spec requires, and puts both on the side of the family that carries the variant. Each has a prior carrier probability of 1/2 × 1/2 = **1/4** (assuming the spouses who married in are non-carriers). The chance that both are carriers is 1/16, and the chance a pregnancy is affected is 1/64. All three numbers can be worked out from Ch 3–4 tools, which makes a clean Ch 8 exercise.
- **Oliver and Grace are on Peter's side, through Emma.** Their father Paul is unrelated, which keeps the height and diabetes threads separate from the consanguinity thread.
- **Jack is the blue-eyed grandchild.** Lily is 8 months old, and eye color is not settled at that age.
- **Diabetes thread:** it comes in through Paul's side as an autosomal dominant pattern (Paul, his mother, and Oliver) and appears in the Ch 10 family history without explanation; A2 resolves it.

## 4. Genetic threads (to be filled after approval)

| Thread | Gene / locus | Draws on chapters | Proposed choice |
|---|---|---|---|
| Thalassemia | *HBB* | 3–5, 8, 10, A1 | One specific β⁰ variant, homozygous in Lily. Candidate: codon 39 nonsense, `c.118C>T p.(Gln40Ter)`. A nonsense variant ties Ch 5 (nonsense; Go-deeper NMD) to A1 classification. TODO(verify) |
| Eye color | *HERC2/OCA2* (rs12913832) | 6 | Margaret homozygous for the blue-associated allele; Thomas and Anne carry it, so Sarah does too; Jack homozygous. Thomas and Sarah brown-eyed. Ch 6 uses "brown-/blue-associated allele" (Eiberg 2008, Sturm 2008) |
| Lactase persistence | *MCM6* enhancer upstream of *LCT* | 7 | **Decided 2026-12-08:** Peter carries the European −13910T persistence allele (rs4988235). Other independent alleles (Arabian −13915G; East African) used to teach convergent selection |
| Height | polygenic | 6 | No genotypes; Oliver and Grace illustrate segregation of many alleles + environment |
| Early-onset diabetes | *HNF1A* (MODY) | 10, A2 | **Decided 2026-12-09: *HNF1A*.** Paul has been treated with insulin for years; genetic diagnosis may allow sulfonylurea tablets. Paul, his mother and Oliver carry it |

## 5. Open questions for Sufyan

1. Is it OK to have **4 generations** in the formal pedigree, with the case text describing three living generations?
2. Chloe and Ben as **both John's grandchildren**?
3. ~~*HBB* variant~~ **Decided 2026-12-07:** codon 39 nonsense, CAG→TAG, `c.118C>T p.(Gln40Ter)`, named from Ch 5.
4. MODY gene: ***HNF1A*** (shows that the diagnosis changes treatment, e.g. sulfonylureas instead of insulin) or ***GCK*** (mild and stable, often needs no treatment, often found by chance)?
