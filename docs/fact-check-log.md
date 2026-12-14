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
| A1 | Venezuelan kindreds 18,149 people, 10 generations; repeat length main factor in onset age; remaining variance ~40% other genes, ~60% environment | Wexler 2004 abstract `[@wexler2004]`. Earlier "60% explained by repeat" reading was wrong | 2026-12-09 |
| A1 | 1983 marker on chromosome 4 linked to HD in families | Gusella 1983 abstract `[@gusella1983]`. Venezuelan samples in the 1983 study NOT claimed (abstract silent) | 2026-12-09 |
| A1 | CAG repeat expanded on HD chromosomes in all 75 families | HDCRG 1993 abstract `[@hdcrg1993]` | 2026-12-09 |
| A1 | HTT 36–39 reduced penetrance; ≥40 full penetrance; expansion far more common in paternal transmission | GeneReviews HD abstract (PMID 20301482) `[@gr_hd]`; Bean 2014 abstract agrees. ≤26 / 27–35 ranges NOT used (full text behind CAPTCHA) | 2026-12-09 |
| A1 | FMR1 full mutation >200, premutation 55–200 | GeneReviews FMR1 abstract `[@gr_fmr1]`. Normal/intermediate ranges not used | 2026-12-09 |
| A1 | Achondroplasia ~80% de novo; sib recurrence very low but above population (gonadal mosaicism) | GeneReviews achondroplasia abstract `[@gr_achon]` | 2026-12-09 |
| A1 | FGFR3 achondroplasia variant constitutively activates the receptor | Naski 1996 abstract `[@naski1996]` | 2026-12-09 |
| A1 | COL1A1 null → haploinsufficiency, mildest (type I) OI; glycine substitutions → dominant-negative, more severe | Wang 2026 World J Pediatr PMC full text `[@wang2026]` | 2026-12-09 |
| A1 | OI parental mosaicism up to 16% | GeneReviews OI abstract `[@gr_oi]` | 2026-12-09 |
| A1 | 22q11.2 deletion ~3 Mb; de novo >90% | GeneReviews 22q11.2 abstract `[@gr_22q]`. Birth prevalence not used | 2026-12-09 |
| A1 | Down syndrome: most cases trisomy 21; error usually in egg; risk rises with maternal age | MedlinePlus `[@medlineplus_down]` | 2026-12-09 |
| A1 | PWS paternal deletion (~70%); AS maternal UBE3A; heteroplasmy severity | MedlinePlus pages `[@medlineplus_pws; @medlineplus_as; @medlineplus_mito]` | 2026-12-09 |
| A1 | ACMG codes PVS1, PS2, PS3, PM2, PP1, PP3, BA1, BS2, BS3 wording; 1 very strong + ≥1 strong = pathogenic | Richards 2015 PMC full text `[@richards2015]` | 2026-12-09 |
| A1 | gnomAD v4.0: 807,162 individuals; ClinVar definition | gnomAD news page `[@gnomad2023]`; Landrum 2014 `[@landrum2014]` | 2026-12-09 |
| A1 | HCM variants misclassified as pathogenic in patients of African or unspecified ancestry; reclassified benign; more common in Black Americans; simulation | Manrai 2016 abstract `[@manrai2016]` | 2026-12-09 |
| A1 | Fictional detective variants named by gene and type only: every made-up HGVS tried (SCN1A, MYH7, CFTR, LDLR) already had a ClinVar record | ClinVar esearch 2026-12-09 | 2026-12-09 |
| A2 | >80% of MODY not diagnosed by molecular testing (assuming minimum prevalence 108/million); confirmed MODY 5.3/million N. Ireland vs 48.9/million SW England; HNF1A 52%, GCK 32% | Shields 2010 abstract `[@shields2010]` | 2026-12-09 |
| A2 | MODY: autosomal dominant, onset before 25, no β-cell autoimmunity | Urakami 2019 abstract `[@urakami2019]` | 2026-12-09 |
| A2 | HNF1A-MODY: 5.2-fold greater response to gliclazide than metformin (n=36 crossover) | Pearson 2003 abstract `[@pearson2003]` | 2026-12-09 |
| A2 | 34 of 43 insulin-treated HNF1A patients stopped insulin after genetic diagnosis | Shepherd 2009 Diabet Med abstract `[@shepherd2009]` (journal corrected from Diabetes Care) | 2026-12-09 |
| A2 | GCK-MODY mild fasting hyperglycemia from birth; HbA1c unchanged after stopping treatment in 16 | Stride 2014 abstract `[@stride2014]` | 2026-12-09 |
| A2 | T2D GWAS: 2,535,601 people; 1,289 signals at 611 loci | Suzuki 2024 abstract `[@suzuki2024]` | 2026-12-09 |
| A2 | 5 × 10⁻⁸ is the standard GWAS threshold | Fadista 2016 abstract `[@fadista2016]` (Pe'er 2008 abstract does not state it) | 2026-12-09 |
| A2 | FTO rs1421085 doubles IRX3 and IRX5 expression; obesity SNPs associated with IRX3, not FTO, expression in brain | Claussnitzer 2015; Smemo 2014 abstracts `[@claussnitzer2015; @smemo2014]` | 2026-12-09 |
| A2 | MC4R: 29/500 (5.8%) severe childhood obesity; codominant; homozygotes more severe; hyperphagia; commonest monogenic obesity | Farooqi 2003 abstract `[@farooqi2003]` | 2026-12-09 |
| A2 | BMI: ~700,000 people, 941 SNPs (P < 1 × 10⁻⁸), ~6.0% of variance (HRS) | Yengo 2018 abstract `[@yengo2018]` | 2026-12-09 |
| A2 | 97 BMI loci; CNS role | Locke 2015 abstract `[@locke2015]` | 2026-12-09 |
| A2 | High genetic risk + favorable lifestyle: 46% lower relative risk of coronary events | Khera 2016 abstract `[@khera2016]` | 2026-12-09 |
| A2 | Top 2.5% of CAD PRS: 10-year odds 1:7; contributed 7% of cases | Hingorani 2023 abstract `[@hingorani2023]` | 2026-12-09 |
| A2 | Height: 12,111 SNPs, 5.4 M people; ~40% of variance in Europeans, ~10–20% other ancestries; nearly all common SNP-heritability | Yengo 2022 abstract `[@yengo2022]` | 2026-12-09 |
| A2 | Psychiatric disorders share common-variant risk; neurological more distinct (25 disorders) | Brainstorm 2018 abstract `[@brainstorm2018]` | 2026-12-09 |
| A2 | MR definition; LDL-lowering variants: 54.5% lower CHD risk per mmol/L, ~3× statin effect per unit | Davies 2018; Ference 2012 abstracts `[@davies2018; @ference2012]` | 2026-12-09 |
| 0 | Audit 2026-12-10: 99.6% counts SNVs + indels + SVs (≥50 nt); ~5 M SNVs vs ~25,000 SVs covering >20 M nt per person vs reference | NHGRI Human Genomic Variation fact sheet (last updated 2023-02-01), read in full `[@nhgri_variation]` | 2026-12-10 |
| 0 | Nurk 2022: gapless for all chromosomes except Y (CHM13) — "complete sequence of a human genome" wording OK | PubMed 35357919 abstract `[@nurk2022]` | 2026-12-10 |
| 0 | β-thalassemia carriers (thalassemia minor) usually have no symptoms | Galanello & Origa 2010, PubMed 20492708 abstract `[@galanello2010]` | 2026-12-10 |
| 1 | Audit 2026-12-10: BNID 109953 nucleus 5–10 µm (Li & Xie 2011); BNID 109546 *small lymphocyte* ~7 µm, large liver cells 50–100 µm (Marguerat & Bähler 2012) — text now says lymphocyte, notes nucleus fills a small cell | BioNumbers pages read 2026-12-10 `[@bionumbers_nucleus; @bionumbers_lymphocyte]` | 2026-12-10 |
| 1 | Helix ~2 nm wide (phosphates 10 Å from axis) | Watson & Crick 1953 `[@watson1953]` | 2026-12-10 |
| 1 | "Different cells contain different genes" is the most common, persistent incorrect idea (GCA Q1, eye-color gene) | Smith & Knight 2012 full text, PMC3338261 `[@smith2012]` | 2026-12-10 |
| 2 | Audit 2026-12-10: FDA approval letter for Humulin-R dated 28 Oct 1982; animal insulin "usually porcine or bovine" | FDA History Office (Junod 2007, archived) `[@fda_humulin]` | 2026-12-10 |
| 2 | Goeddel 1979: A and B chains expressed separately as β-gal fusions, then combined — text corrected | PubMed 85300 abstract `[@goeddel1979]` | 2026-12-10 |
| 2 | 19,442 protein-coding genes (GENCODE human release 50) | gencodegenes.org stats `[@gencode_stats]` | 2026-12-10 |
| 2 | Exons ≈ 1% of the genome | MedlinePlus Genetics `[@medlineplus_exome]` | 2026-12-10 |
| 2 | Adult HbA > 95% | MedlinePlus hemoglobin electrophoresis (review date 2026-02-27) `[@medlineplus_hbelectro]` | 2026-12-10 |
| 3 | Audit 2026-12-10: Mendel "after eight years' pursuit"; 253 hybrids → 7,324 seeds; 556 seeds from 15 *self-fertilized* RrYy plants (pc3-2 wording corrected) | MendelWeb English translation `[@mendel1866]` | 2026-12-10 |
| 3 | HD 3–7 per 100,000 European ancestry | MedlinePlus Genetics `[@medlineplus_hd]` | 2026-12-10 |
| 3 | Yamanoi 2020: n = 1004, ~90% | J-STAGE English abstract `[@yamanoi2020]` | 2026-12-10 |
| 3 | SBEI, 0.8 kb Ac/Ds-like insertion, John Innes Institute | PubMed 2153053 `[@bhattacharyya1990]` | 2026-12-10 |
| 4 | Audit 2026-12-10: Bradford first-cousin parents 2,013/11,396 (18%); consanguinity RR 2.19 (95% CI 1.67–2.85) | Sheridan 2013, PubMed 23830354 abstract `[@sheridan2013]` | 2026-12-10 |
| 4 | Timm 2022: n = 89 German secondary students; imbalance used as an argument for sex linkage; beginners used superficial features more (text reworded from "many … main argument") | PMC9250373 full text `[@timm2022]` | 2026-12-10 |
| 4 | Venezuelan families "crucial for the original mapping of the HD gene defect" | Chao 2018, PMC5965898 full text `[@chao2018]` | 2026-12-10 |
| 5 | Audit 2026-12-10: typical genome differs from reference at 4.1–5.0 M sites | 1000 Genomes 2015 full text PMC4750478 `[@kgp2015]` | 2026-12-10 |
| 5 | +1.51/yr paternal (95% CI 1.45–1.57), +0.37/yr maternal (0.32–0.43) | Jónsson 2017, PubMed 28959963 `[@jonsson2017]` | 2026-12-10 |
| 5 | HbAS OR 0.09 (0.06–0.12) severe malaria | Taylor 2012, PubMed 22445352 `[@taylor2012]` | 2026-12-10 |
| 5 | Sardinia 494 carriers, codon 39 = 95.4% | Rosatelli 1987, PubMed 3031299 `[@rosatelli1987]` | 2026-12-10 |
| 5 | Achondroplasia G380R; >90% sporadic; increased paternal age | Rousseau 1994, PubMed 8078586 `[@rousseau1994]` | 2026-12-10 |
| 5 | F508del most common CF variant; protein breaks down after synthesis | MedlinePlus Genetics *CFTR* `[@medlineplus_cftr]` | 2026-12-10 |
| 5 | Edit-gene widget sequence corrected to RefSeq NM_000518.5 (codon 3 CAT); excerpt stop codon disclosed | NCBI RefSeq CDS | 2026-12-10 |
| 6 | Audit: height gains linked to childhood nutrition and infections | NCD-RisC 2016 full text (PMC4961475) `[@ncdrisc2016]` | 2026-12-11 |
| 6 | Audit: Wood 2014 gives effects "from minute (<1mm)"; text changed from "typically ~1 mm or less" to "many less than a millimeter" | Wood 2014 full text (PMC4250049) `[@wood2014]` | 2026-12-11 |
| 6 | Audit: Martin 2019 "2.5-fold lower", "4.9-fold lower", 17 traits re-confirmed via Europe PMC full-text index (PMC page CAPTCHA-gated) | `[@martin2019]` | 2026-12-11 |
| 6 | Audit: Sturm 2008 R² = 0.68 is in European individuals; ancestry now stated | Sturm 2008 abstract (PMID 18252222) `[@sturm2008]` | 2026-12-11 |
| 7 | Audit: −13910 lies ~14 kb upstream of *LCT* ("−13,910 upstream the lactase gene") | Lewinsky 2005 abstract (PMID 16301215) `[@lewinsky2005]` | 2026-12-11 |
| 7 | Audit: VP founder is "probably" a 17th-century Dutch immigrant; R59W 43/45 patients, 26/27 families | Meissner 1996 abstract (PMID 8673113) `[@meissner1996]` | 2026-12-11 |
| 7 | Audit: 52 populations, 1,056 people; 93–95% within, 3–5% between major groups | Rosenberg 2002 abstract (PMID 12493913) `[@rosenberg2002]` | 2026-12-11 |
| 7 | Audit: Donovan 2019 title confirms teaching claim | Crossref 10.1002/sce.21506 `[@donovan2019]` | 2026-12-11 |
| 8 | Audit: Angastiniotis 1978 figure is a single year (23 vs 71); text changed from "By 1978" | Angastiniotis 1981 abstract `[@angastiniotis1981]` | 2026-12-11 |
| 8 | Audit: only HSCT called curative; gene-therapy caption softened to transfusion independence in trials | Kattamis 2022; Locatelli 2022, 2024 abstracts | 2026-12-11 |
| 8 | Audit: beti-cel phase 3 enrolled non-β⁰/β⁰ genotypes only (relevant to Lily, β⁰/β⁰) | Locatelli 2022 abstract `[@locatelli2022]` | 2026-12-11 |
| 9 | Audit: exa-cel target is the erythroid enhancer region of *BCL11A* (inside the gene); SCD endpoint is severe VOCs (29/30, 97%, 95% CI 83–100) | Frangoul 2024 abstract `[@frangoul2024]` | 2026-12-11 |
| 9 | Audit: Dignitas Personae, 2023 summit and Oviedo quotes re-fetched; verbatim | Source pages `[@dignitas2008; @summit2023; @oviedo1997]` | 2026-12-11 |
| 10 | Audit: wording aligned with Ch 6–9 audits (no "sleep"; β-thal malaria protection "thought to be"; Ben "almost certainly not a carrier"; carriers "usually healthy") | Ch 6–9 audits | 2026-12-14 |
| A1 | Audit: ClinVar VCV000015333 = HBB c.20A>T p.Glu7Val, Pathogenic, multiple submitters, no conflicts | ClinVar esummary | 2026-12-14 |
| A1 | Audit: BS2 + BS3 = Benign under ACMG combining rules; detective case 5 and pca1-1 Variant C evidence changed to BS2 + BP4 (likely benign) | Richards 2015 `[@richards2015]` | 2026-12-14 |
| A2 | Audit: Hingorani 2023 CAD figures are at age 50 and modeled 10-year odds (1:7; 7% of cases); text now says "50-year-olds" and "would be expected to" | Hingorani 2023 abstract (Europe PMC) `[@hingorani2023]` | 2026-12-14 |
| A2 | Audit: re-fetched Shields 2010, Claussnitzer 2015, Pearson 2003, Farooqi 2003 abstracts; figures unchanged | PubMed | 2026-12-14 |
| 0 | Second audit: NHGRI SV letters (>20 M) exceed the 0.4% implied by 99.6%; In depth now says estimates depend on how inserted/deleted stretches are counted | NHGRI fact sheet `[@nhgri_variation]` | 2026-12-14 |
| 1 | Second audit: removed "large liver cells 50–100 µm" (hepatocytes are typically 20–30 µm; clause not needed); insulin now "made by bacteria or yeast" (much current insulin is yeast-made) | Histology standard; Ch 2 opening unchanged | 2026-12-14 |
| 2 | Second audit: "Twenty kinds … make up nearly all human proteins" (selenocysteine is a rare 21st) | Standard biochemistry | 2026-12-14 |
| 3 | Second audit: pc3-3 Q3 "might" not "could"; answer notes carriers usually show small red cells on a blood count and a DNA test confirms | Galanello 2010 `[@galanello2010]` | 2026-12-14 |
| 5 | Second audit: Lily "cannot make the main adult form of hemoglobin, HbA" (HbA2 still made); pc5-3 adds FGFR3 selfish spermatogonial selection | Galanello 2010; Goriely & Wilkie 2012 `[@goriely2012]` (DOI checked via Crossref) | 2026-12-14 |
| 6 | Second audit: typo "A a study" fixed; Martin 2019 2.5×/4.9× kept (published full text; 2×/4.5× are press-release/preprint figures) | `[@martin2019]` | 2026-12-14 |
| 7 | Second audit: hemoglobin disorders are common in regions "where malaria is or was common" (malaria remains endemic in much of Africa); ROH wording | WHO malaria burden (general) | 2026-12-14 |
| 9, 10 | Second audit: GINA gaps now "life, disability or long-term care insurance" (also teacher guide, you-decide widget) | NHGRI GINA page `[@nhgri_gina]` | 2026-12-14 |
| A1 | Second audit: FMR1 premutation expands to a full mutation on maternal transmission | GeneReviews FMR1 `[@gr_fmr1]` | 2026-12-14 |
| A1 | Second audit: CAG activity counts re-verified by script (21 / 38 / 43) | Chapter text | 2026-12-14 |
| A2 | Second audit: Shields 2010 regional figures confirmed (Northern Ireland 5.3, South West 48.9 per million) | Shields 2010 abstract `[@shields2010]` | 2026-12-14 |
| Gloss. | Second audit: corrected mosaic, gene therapy, penetrance, premutation, non-identical twins, sickle cell anemia, pathogenic, imprinting, type 2 diabetes, germline, somatic to match chapter text and field usage | Chapters; Richards 2015 | 2026-12-14 |
