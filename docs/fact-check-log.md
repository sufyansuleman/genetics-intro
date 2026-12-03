# Fact-check log

Every number and factual claim in learner-facing text. Sources are in `references.bib` or `docs/hooks-and-cases.md`.

| Ch | Claim | Source | Checked |
|---|---|---|---|
| 0 | Two people ~99.9% identical (SNVs only), ~99.6% including structural variants | NHGRI Human Genomic Variation fact sheet `[@nhgri_variation]` | 2026-12-01 |
| 0 | One genome copy ≈ 3 billion letters | NHGRI fact sheet (“~3 billion nucleotides”) | 2026-12-01 |
| 0 | 0.1% / 0.4% of 3 billion ≈ 3 / 12 million letters | Arithmetic from the above | 2026-12-01 |
| 0 | First complete, gap-free human genome sequence published 2022 | Nurk et al. 2022 `[@nurk2022]` | 2026-12-01 |
| 0 | β-thalassemia: both *HBB* copies carry variants reducing β-globin; β-globin is a hemoglobin chain | ClinVar *HBB* records; HbA = α2β2 (docs/hooks-and-cases.md, Ch 2) | 2026-12-01 |
| 0 | Height: very many genes of small effect plus childhood nutrition/health (qualitative) | To cite in Ch 6 (Silventoinen 2003; GWAS source TBD) | qualitative only |
| 0, 1 | Most cells hold ~2 m of DNA | Calculation: ~6 billion letters (NHGRI, two copies) × 0.34 nm per bp (Watson & Crick 1953) ≈ 2.0 m | 2026-12-01 |
| 1 | Nucleus 5–10 µm across | BioNumbers BNID 109953 `[@bionumbers_nucleus]` | 2026-12-01 |
| 1 | White blood cell (lymphocyte) ~7 µm | BioNumbers BNID 109546 `[@bionumbers_lymphocyte]` | 2026-12-01 |
| 1 | 0.34 nm (3.4 Å) between base pairs | Watson & Crick 1953 `[@watson1953]` | 2026-12-01 |
| 1 | Helix ~2 nm wide | Derived: Watson & Crick 1953 give 10 Å from axis to phosphorus | 2026-12-01 |
| 1 | 46 chromosomes, 23 pairs; 22 autosome pairs + sex chromosomes | Standard (spec §2.3) | 2026-12-01 |
| 1 | Franklin & Gosling X-ray paper in same Nature issue (171:740) | `[@franklin1953]` | 2026-12-01 |
| 1 | Chargaff: roughly equal A/T and G/C | Chargaff 1950 Experientia 6:201 `[@chargaff1950]` (approximate equality) | 2026-12-01 |
| 1 | Semiconservative replication; ^15^N/^14^N density result after 1 and 2 generations | Meselson & Stahl 1958 PNAS 44:671 `[@meselson1958]` | 2026-12-01 |
| 1 | Mature red blood cells lack a nucleus | Standard textbook fact | 2026-12-01 |
| 1 | Strawberry protocol (2 tsp detergent, 1 tsp salt, ½ cup water; equal volume cold alcohol) and safety | NHGRI teaching tool; USDA ARS `[@nhgri_strawberry; @usda_strawberry]` | 2026-12-01 |
| 1 | Heart-cell misconception persists after instruction | Smith & Knight 2012 `[@smith2012]`; spec §2.2 | 2026-12-01 |
| 2 | FDA approved recombinant human insulin (Humulin) October 1982 (letter 28 Oct 1982) | FDA History Office `[@fda_humulin]` | 2026-12-02 |
| 2 | First bacterial human insulin from chemically synthesized A- and B-chain genes in *E. coli* | Goeddel et al. 1979 PNAS `[@goeddel1979]` | 2026-12-02 |
| 2 | Pig and cattle insulin used before 1982 | FDA/Smithsonian summaries (search 2026-12-02) | 2026-12-02 |
| 2 | ~19,400 human protein-coding genes | GENCODE release 47 (19,433) `[@gencode_stats]` | 2026-12-02 |
| 2 | Protein-coding share of genome: stated only as "a small fraction" | No figure used | 2026-12-02 |
| 2 | Vertebrate mitochondria read some codons differently (UGA = Trp, AUA = Met, AGA/AGG stop) | NCBI Genetic Codes, table 2 `[@ncbi_geneticcodes]` | 2026-12-02 |
| 2 | Fetal γ- to adult β-globin switch around birth; HbA >95% in adults | Sankaran & Orkin 2013 `[@sankaran2013]` | 2026-12-02 |
| 2 | Pig vs human insulin differ only at B30 (Ala vs Thr) | Morihara et al. 1979 Nature `[@morihara1979]` | 2026-12-02 |
| 2 | Genetic code facts (64 codons, 3 stops, AUG start, GAA/GAG = Glu, GGN = Gly) | Standard code, NCBI table 1; checked programmatically in components/genetic-code.js | 2026-12-02 |
| 2 | CFTR = chloride channel; BRCA1 = DNA repair | Standard (gene names per HGNC) | 2026-12-02 |
| 2 | HBA1/HBA2 on chr 16, HBB on chr 11; HbA = α2β2 | docs/hooks-and-cases.md (Ch 2) | 2026-12-01 |
| 3 | Mendel read his paper 8 Feb and 8 Mar 1865 in Brno; published 1866, Verh. naturf. Ver. Brünn 4:3–47 | Hamburg English translation; volume/pages from secondary indexes `[@mendel1866]` | 2026-12-03 |
| 3 | "after eight years' pursuit" (Mendel's own words) | Mendel 1866, introduction (English translation) | 2026-12-03 |
| 3 | F2 seed shape: 253 plants, 7,324 seeds, 5,474 round : 1,850 wrinkled, 2.96:1 | Mendel 1866 (translation) | 2026-12-03 |
| 3 | Dihybrid F2: 556 seeds from 15 plants; 315/108/101/32 | Mendel 1866 (translation) | 2026-12-03 |
| 3 | Chi-square 0.26 (1 df), p ≈ 0.61 for 5,474/1,850 vs 3:1 | Calculation | 2026-12-03 |
| 3 | Wrinkled pea = transposon-like insertion in SBEI gene; less starch, more sugar, water uptake, wrinkles on drying | Bhattacharyya et al. 1990 (Crossref metadata verified); mechanism from John Innes Centre summary `[@bhattacharyya1990]` | 2026-12-03 |
| 3 | Huntington disease autosomal dominant; 3–7 per 100,000 European ancestry | MedlinePlus Genetics `[@medlineplus_hd]` | 2026-12-03 |
| 3 | O allele recessive; O most common group in most populations | Dean 2005 NBK2267 (page blocked; quotes via search summary) `[@dean2005]` | 2026-12-03, recheck |
| 3 | ~90% of 1,004 junior high students linked dominance to trait frequency | Yamanoi et al. 2020, J-STAGE abstract read directly `[@yamanoi2020]` | 2026-12-03 |
| 3 | 2^23 = 8,388,608 combinations per parent | Arithmetic; Britannica | 2026-12-03 |
| 3 | Carriers of β-thalassemia usually asymptomatic or mild anemia | Standard (thalassemia trait) | 2026-12-03 |
