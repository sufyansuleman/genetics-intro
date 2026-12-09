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
| 3 | O allele recessive (A and B "inherited codominantly over O"; O allele encodes an enzyme with no function); "Blood group O is the most common phenotype in most populations" | Dean 2005 NBK2267, full text supplied by Sufyan `[@dean2005]` | 2026-12-07 |
| 3 | ~90% of 1,004 junior high students linked dominance to trait frequency | Yamanoi et al. 2020, J-STAGE abstract read directly `[@yamanoi2020]` | 2026-12-03 |
| 3 | 2^23 = 8,388,608 combinations per parent | Arithmetic; Britannica | 2026-12-03 |
| 3 | Carriers of β-thalassemia usually asymptomatic or mild anemia | Standard (thalassemia trait) | 2026-12-03 |
| 4 | Royal disease = hemophilia B, *F9* variant (splice-site, truncated factor IX), found in Russian royal remains 2009 | Rogaev et al. 2009 (Europe PMC record) `[@rogaev2009]`; variant notation not used in text | 2026-12-07 |
| 4 | Leopold affected; hemophilia in descendants in German, Spanish, Russian royal families | Retief et al. 2013, full text (Afrikaans) read: Leopold affected (1853–1884) `[@retief2013]` | 2026-12-07 |
| 4 | Victoria pedigree individuals: Alice, Beatrice carriers; Friedrich, Leopold of Battenberg, Alexei, Rupert, Alfonso affected; Alix, Alice of Albany, Victoria Eugenie carriers | Retief et al. 2013 full text: Alice and Beatrice carriers; Frederik (1870–1873) affected; Alexandra → Aleksei affected; Leopold's daughter Alice carrier → Rupert affected; Beatrice's sons Leopold and Maurice affected; Victoria Eugenia carrier → Alfonso affected | 2026-12-07 |
| 4 | Standard pedigree symbols (NSGC) | Bennett et al. 2008; 2022 update on sex and gender `[@bennett2008; @bennett2022]` | 2026-12-07 |
| 4 | First-cousin couples: +1.7–2.8 percentage points above background; US background 3–4% major birth defects in 1st year (Wilcox & Marks 1999, CDC); about twice the risk in Bradford | Bennett et al. 2002 full text (Table II, Table III, Summary) `[@bennett2002]`; Sheridan et al. 2013 `[@sheridan2013]` | 2026-12-07 |
| 4 | First cousins share ~1/8 of DNA by descent; children F = 1/16 | Bennett et al. 2002 full text p. 100 | 2026-12-07 |
| 4 | HD linked to chromosome 4 marker 1983; Venezuelan family included | Gusella et al. 1983; Chao et al. 2018 (full text): mapping used "in part" Venezuelan families `[@gusella1983; @chao2018]` | 2026-12-07 |
| 4 | *HTT* identified 1993 | HDCRG 1993 `[@hdcrg1993]` | 2026-12-07 |
| 4 | Students use male/female imbalance as argument for sex linkage | Timm et al. 2022 (full text read via Europe PMC) `[@timm2022]` | 2026-12-07 |
| 4 | X-linked hypophosphatemia = X-linked dominant; LHON = mitochondrial | Standard textbook examples | 2026-12-07 |
| 4 | Royal hemophilia wrongly cited as harm of inbreeding; X-linked spread independent of cousin marriages | Bennett et al. 2002 full text p. 112 `[@bennett2002]` | 2026-12-07 |
| 4 | F9 IVS3-3A>G; Alexandra and putative Anastasia heterozygous carriers; Alexei hemizygous; severe hemophilia B | Rogaev et al. 2009 full text `[@rogaev2009]` | 2026-12-07 |
| 5 | Pauling et al. 1949: sickle Hb differs electrophoretically, "molecular disease" | Ingram 1957 full text credits Pauling et al. with "molecular disease" and cites them for HbS having fewer carboxyl (charged) groups `[@pauling1949; @ingram1957]` | 2026-12-07 |
| 5 | Ingram 1957: of nearly 300 amino acids per half-molecule, one glutamic acid replaced by valine; charge change explains low solubility | Ingram 1957 full text (PDF supplied by Sufyan) `[@ingram1957]` | 2026-12-07 |
| 5 | β-globin 146 amino acids | Baserga & Benz 1988 abstract (146 codons) `[@baserga1988]` | 2026-12-07 |
| 5 | Sickle: GAG→GTG = c.20A>T p.(Glu7Val); legacy position 6 | ClinVar 15333 (hooks-and-cases); codon derived from HBB coding sequence ATG GTG CAC CTG ACT CCT GAG (c.19–21 = GAG) | 2026-12-07 |
| 5 | Typical genome differs from reference at 4.1–5.0 million sites | 1000 Genomes 2015 full text `[@kgp2015]` | 2026-12-07 |
| 5 | ACMG/AMP recommend replacing "mutation" and "polymorphism" with "variant" | Richards et al. 2015 full text (PMC4544753) `[@richards2015]` | 2026-12-07 |
| 5 | Codon 39 CAG→UAG nonsense, β⁰, Sardinia | Trecartin et al. 1981 abstract `[@trecartin1981]` | 2026-12-07 |
| 5 | Codon 39 in 95.4% of 494 Sardinian carriers | Rosatelli et al. 1987 abstract `[@rosatelli1987]` | 2026-12-07 |
| 5 | Codon 39 mRNA reduced; prototype NMD-sensitive | Baserga & Benz 1988; Inácio et al. 2004 abstracts `[@baserga1988; @inacio2004]` | 2026-12-07 |
| 5 | >200 β-thalassemia variants known (2010) | Cao & Galanello 2010 abstract `[@cao2010]` | 2026-12-07 |
| 5 | ~60 de novo SNVs per child (63.2 per trio) | Kong et al. 2012 full text `[@kong2012]` | 2026-12-07 |
| 5 | Paternal +1.51/yr (95% CI 1.45–1.57); maternal +0.37/yr | Jónsson et al. 2017 abstract `[@jonsson2017]` | 2026-12-07 |
| 5 | Sickle trait vs severe malaria OR 0.09 (95% CI 0.06–0.12) | Taylor et al. 2012 meta-analysis abstract `[@taylor2012]` | 2026-12-07 |
| 5 | Achondroplasia: FGFR3 recurrent Gly→Arg; >90% sporadic; paternal age | Rousseau et al. 1994 abstract `[@rousseau1994]` | 2026-12-07 |
| 5 | UV fuses neighboring bases; tobacco-smoke chemicals bind DNA; repair enzymes | Standard textbook (qualitative, uncited) | 2026-12-07 |
| 5 | CFTR F508del in-frame, protein misfolds and is degraded | ClinVar 7105 (hooks-and-cases); degradation standard | 2026-12-07 |
| 6 | Dutch mean height rising since 1858; 2009 survey: 183.8 cm (young men), 170.7 cm (young women); stopped after ~150 y | Schönbeck et al. 2013 abstract `[@schonbeck2013]` | 2026-12-07 |
| 6 | Dutch among tallest; height gains linked to nutrition and disease risk | NCD-RisC 2016 `[@ncdrisc2016]` (no 19th-century starting height used: unverified) | 2026-12-07 |
| 6 | PKU: *PAH*; untreated → severe ID; early low-Phe diet prevents most complications; IQ normal range if early and continued | Blau 2010 `[@blau2010]`; van Spronsen 2021 `[@vanspronsen2021]` abstracts | 2026-12-07 |
| 6 | Height heritability 0.87–0.93 men (AE), 0.68–0.84 women (ACE); 30,111 pairs, 8 countries; NL 184/171, Italy 177/163 cm | Silventoinen 2003 abstract `[@silventoinen2003]` | 2026-12-07 |
| 6 | rs12913832 in *HERC2* regulates *OCA2* (enhancer, chromatin loop); blue allele reduces expression | Eiberg 2008 `[@eiberg2008]`; Visser 2012 `[@visser2012]` abstracts | 2026-12-07 |
| 6 | rs12913832 explains ~2/3 of eye-color variation (R² = 0.68) | Sturm 2008 abstract `[@sturm2008]` | 2026-12-07 |
| 6 | Earlobe attachment: 49 loci, 74,660 people | Shaffer 2017 abstract `[@shaffer2017]` | 2026-12-07 |
| 6 | No evidence for genetic basis of tongue rolling | Martin 1975, title only (no abstract; twin details not cited) `[@martin1975]` | 2026-12-07 |
| 6 | Height GWAS: 5.4 M people; 12,111 SNPs; ~40% variance (European), ~10–20% other ancestries | Yengo 2022 abstract `[@yengo2022]` | 2026-12-07 |
| 6 | Per-variant height effects typically <1 mm | Wood 2014 full text (PMC4250049) `[@wood2014]` | 2026-12-07 |
| 6 | PGS accuracy 2.5× lower East Asian, 4.9× lower African (17 traits, UKB) | Martin 2019 full text (PMC6563838) `[@martin2019]` | 2026-12-07 |
| 6 | Extensive epigenetic reprogramming in germ cells and early embryo; human transgenerational inheritance controversial, confounded | Horsthemke 2018 full text (PMC6065375) `[@horsthemke2018]` | 2026-12-07 |
| 6 | Genetic essentialism; overweighting of weak genetic explanations | Dar-Nimrod & Heine 2011 abstract `[@darnimrod2011]` | 2026-12-07 |
| 7 | ~65% of adults worldwide downregulate lactase; persistence common in European ancestry and some African, Middle Eastern, South Asian groups; dominant | Itan 2010 full text + abstract `[@itan2010]` | 2026-12-08 |
| 7 | East African variants (−14010C, −13915G, −13907G) on different haplotypes from European −13910T; sweep ~7,000 y; convergent evolution | Tishkoff 2007 abstract `[@tishkoff2007]` | 2026-12-08 |
| 7 | Saudi −13915G allele arose independently; perhaps camel milk | Enattah 2008 abstract `[@enattah2008]` | 2026-12-08 |
| 7 | −13910 region is an enhancer; T allele increases lactase promoter activity | Lewinsky 2005 abstract `[@lewinsky2005]`. *MCM6* intron location not stated in chapter (unverified) | 2026-12-08 |
| 7 | Signatures of strong recent positive selection at *LCT* | Bersaglieri 2004 abstract `[@bersaglieri2004]` | 2026-12-08 |
| 7 | Five lactase persistence variants known; convergent | Ségurel & Bon 2017 abstract `[@segurel2017]` | 2026-12-08 |
| 7 | Cyprus β-thal carriers ~12% (earlier 15–18%); first population-wide premarital prevention program; haemoglobinopathies prevalent in former malaria regions (Mediterranean, Middle East, Africa) | Kountouris 2016 full text (PMC4873807) `[@kountouris2016]` | 2026-12-08 |
| 7 | Haldane 1948 thalassemia–malaria hypothesis; worldwide malaria–hemoglobinopathy association | De Sanctis 2017 full text (PMC5333734) `[@desanctis2017]`. Taylor 2012 does not cover β-thal | 2026-12-08 |
| 7 | VP: R59W in 43/45 patients, 26/27 families; founder 17th-century Dutch immigrant; prevalence much higher in South Africa | Meissner 1996 abstract `[@meissner1996]` | 2026-12-08 |
| 7 | 93–95% of variation within populations; 3–5% among major groups (52 populations) | Rosenberg 2002 abstract `[@rosenberg2002]` | 2026-12-08 |
| 7 | Dispersal of modern humans out of Africa (no date given in chapter) | Nielsen 2017 abstract `[@nielsen2017]` | 2026-12-08 |
| 7 | Concerns about scientific validity of ancestry inference | Royal 2010 abstract `[@royal2010]`; "depends on reference groups" is a logical consequence of the method, full text not read | 2026-12-08 |
| 7 | ASHG 2018 rejects linking genetics to racial supremacy | Title only `[@ashg2018]` (full text blocked) | 2026-12-08 |
| 7 | Teaching human genetic variation could reduce racial bias | Donovan 2019, title only `[@donovan2019]` | 2026-12-08 |
| 8 | Cyprus program from 1973 (education, screening, counseling, antenatal diagnosis); expected 1 in 135 births; 1978: 23 vs 71; 1979: 18 vs 77 | Angastiniotis & Hadjiminas 1981 abstract `[@angastiniotis1981]` | 2026-12-08 |
| 8 | Cyprus affected births now "less than five" a year from expected 30–50 | Kountouris 2016 full text `[@kountouris2016]` | 2026-12-08 |
| 8 | Abacavir: 1,956 patients, 19 countries; HLA-B*5701 5.6%; immunologically confirmed HSR 0% vs 2.7%; NPV 100% | Mallal 2008 abstract `[@mallal2008]` | 2026-12-08 |
| 8 | Five ACMG classification categories | Richards 2015 `[@richards2015]` (logged Ch 5) | 2026-12-08 |
| 8 | 7.7% of unique VUS reclassified; 91.2% downgraded (one lab, hereditary cancer, 2006–2016) | Mersch 2018 abstract `[@mersch2018]` | 2026-12-08 |
| 8 | NSGC definition of genetic counseling; three components | Resta 2006 abstract `[@resta2006]`. "Non-directive" term not used (not in abstract) | 2026-12-08 |
| 8 | Transfusion + chelation transformed thalassemia major into a chronic disease with prolonged life expectancy; HSCT curative for suitable patients | Kattamis 2022 abstract `[@kattamis2022]` | 2026-12-08 |
| 8 | Beti-cel 20/22 (91%) transfusion independent; exa-cel 32/35 (91%) | Locatelli 2022, 2024 abstracts `[@locatelli2022; @locatelli2024]`. Approval dates left to Ch 9 | 2026-12-08 |
| 8 | Background 3–4% + 2–3 points for first cousins | Bennett 2002 (logged Ch 4) `[@bennett2002]` | 2026-12-08 |
| 9 | He Jiankui revealed 25 Nov 2018; twins; CCR5/HIV; edits not Δ32; mosaics; critique: risk/benefit (no need, sperm washing), flawed consent, unclear approval, secrecy | Greely 2019 PMC full text `[@greely2019]` | 2026-12-08 |
| 9 | Three-year sentence (30 Dec 2019); court acknowledged a third child | MIT Technology Review page opened `[@mittr2019]`. Fine (3 M yuan) not used: snippet only | 2026-12-08 |
| 9 | CRISPR-Cas9 programmable cutting, bacterial immunity; Nobel 2020 wording | Jinek 2012 abstract `[@jinek2012]`; Nobel press release `[@nobel2020]` | 2026-12-08 |
| 9 | Exa-cel: ex vivo, autologous HSPCs, erythroid-specific BCL11A enhancer, busulfan; 29/30 VOC-free ≥12 mo (44 dosed) | Frangoul 2024 abstract `[@frangoul2024]` | 2026-12-08 |
| 9 | Exa-cel TDT 32/35 transfusion independent | Locatelli 2024 abstract `[@locatelli2024]` | 2026-12-08 |
| 9 | MHRA 15 Nov 2023 (announced 16 Nov), 12+; FDA SCD 8 Dec 2023, 12+; FDA TDT 16 Jan 2024, 12+ | MHRA release; FDA release; FDA SBRA PDF `[@mhra2023; @fda2023casgevy; @fda2024casgevy]`. Later age expansions (2026) not used | 2026-12-08 |
| 9 | "Heritable human genome editing remains unacceptable at this time" | Royal Society summit statement, 8 Mar 2023 `[@summit2023]` | 2026-12-08 |
| 9 | Oviedo Art 11 and 13 wording; EU Charter Art 21 "genetic features" | Treaty texts `[@oviedo1997; @eucharter2000]` | 2026-12-08 |
| 9 | Golden State Killer arrest 24 Apr 2018 via free online genealogy database | Guerrini 2018 abstract `[@guerrini2018]`. GEDmatch not named (MyHeritage role disputed) | 2026-12-08 |
| 9 | ~60% of searches for European-descent US individuals find ≥3rd cousin; 1.28 M database | Erlich 2018 abstract `[@erlich2018]` | 2026-12-08 |
| 9 | Sites changed to opt-in for police searches (2019) | PBS/AP 2019 page `[@pbs2019]` | 2026-12-08 |
| 9 | GINA: health insurance and employment; not life or long-term care | NHGRI glossary `[@nhgri_gina]`. Disability insurance not mentioned, so not claimed | 2026-12-08 |
| 9 | UK Code: predictive results not used except Huntington, life cover > £500,000 | Code PDF `[@ukcode2018]` | 2026-12-08 |
| 9 | Base editing infant, CPS1 deficiency (~50% early mortality), developed within 6 months of birth, LNP, doses ~7 and 8 months, 7-week outcomes, no serious adverse events | Musunuru 2025 abstract + PMC full text `[@musunuru2025]` | 2026-12-08 |
| 9 | Perspectives quotes: Nuffield principles; Dignitas Personae §26; Ghaly and Loike & Flaum paraphrased, not quoted (Sufyan, 2026-12-08) | Pages opened `[@nuffield2018; @dignitas2008; @ghaly2019; @loike2022]` | 2026-12-08 |
| 10 | TDT presents between 6 and 24 months; feeding problems; infants fail to thrive and become progressively pale; microcytic anemia; in β⁰ homozygotes HbA absent and HbF 92–95% | Galanello & Origa 2010 PMC full text `[@galanello2010]` | 2026-12-09 |
| 10 | De novo count (about 60 per child) reused in final quiz | Kong 2012 (logged Ch 5) | 2026-12-09 |
| 10 | Where-next resources: MedlinePlus Genetics, Learn.Genetics (University of Utah), DNA Learning Center (CSHL), yourgenome (Wellcome Genome Campus), GeneReviews (NCBI Bookshelf) | Pages opened (HTTP 200, owner names on page). genome.gov blocks curl; glossary URL taken from the Ch 9 check | 2026-12-09 |
