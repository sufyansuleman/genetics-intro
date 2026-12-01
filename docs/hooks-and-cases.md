# Chapter hooks and practice cases — sources

Status: draft for review. Checked: 2026-12-01.

Method note: PubMed/ClinVar/dbSNP records were read through NCBI E-utilities; web pages through direct fetch. Items marked `TODO(verify)` could not be confirmed from a page I opened. All cases in the spec are Real, so there are no Hypothetical entries.

## Ch 0 — Hook
### Hook (Real)
- **Claim as it will be used:** Any two people's genomes are about 99.9% identical when only single-nucleotide differences are counted, and about 99.6% identical when larger variants are included; one copy of the genome is about 3.1 billion base pairs.
- **Source:** NHGRI, "Human Genomic Variation" fact sheet, https://www.genome.gov/about-genomics/educational-resources/fact-sheets/human-genomic-variation. Genome length: Nurk et al. 2022, "The complete sequence of a human genome", Science, doi:10.1126/science.abj6987, PMID 35357919.
- **Notes:** NHGRI wording: "~99.9% identical" (SNVs only, a simplification) and "on average, ~99.6% identical and ~0.4% different" (with larger variants). NHGRI gives genome length as "~3 billion nucleotides" per copy (~6 billion diploid), not as 3.1. Nurk et al. report a 3.055 billion bp T2T-CHM13 genome, which rounds to 3.1. Use "about 3.1 billion" with the Nurk citation, or "about 3 billion" with NHGRI.

## Ch 1 — Hook and case
### Hook (Real)
- **Claim as it will be used:** The DNA in one human cell would stretch about 2 m, yet it is packed into a nucleus a few micrometers across.
- **Source:** Science Focus, "How long is your DNA?", https://www.sciencefocus.com/the-human-body/how-long-is-your-dna (popular source).
- **Notes:** The page says about 2 m if stretched out, packed into "just 6 microns across". The 2 m figure is for the diploid genome (about 1 m per copy at 0.34 nm/bp; my arithmetic, not from a source). `TODO(verify)`: no authoritative text (e.g., Alberts, Molecular Biology of the Cell) could be opened for nucleus diameter; NCBI Bookshelf was blocked. Typical nuclei are often quoted as roughly 5-10 micrometers; confirm before use.
### Practice case: Chargaff's rules (Real)
- **Claim as it will be used:** Chargaff showed that in DNA from many species, adenine equals thymine and guanine equals cytosine in amount, while the A+T to G+C ratio varies between species.
- **Source:** Chargaff E 1950, "Chemical specificity of nucleic acids and mechanism of their enzymatic degradation", Experientia 6:201-209, doi:10.1007/BF02173653, PMID 15421335. Also Chargaff, Zamenhof, Green 1950, "Composition of human desoxypentose nucleic acid", Nature 165:756, doi:10.1038/165756b0, PMID 15416834. Later data: Chargaff, Lipshitz, Green 1952, J Biol Chem (cited via Wikipedia "Chargaff's rules").
- **Notes:** I confirmed the citations but could not read the abstracts or text, so `TODO(verify)` which paper first states the A=T, G=C regularity explicitly. The rules were assembled over 1949-1952; "c. 1950-1952" is the safe wording.

## Ch 2 — Hook and case
### Hook (Real)
- **Claim as it will be used:** Humulin, human insulin made by recombinant DNA technology in E. coli, was approved by the FDA in October 1982, the first recombinant DNA drug.
- **Source:** FDA History Office, "Humulin" page (fda.gov/oc/history/makinghistory/humulin.html, via web archive); Endocrine Reviews 2021, https://academic.oup.com/edrv/article/42/3/374/6042201 (both seen as search results; pages did not load in my fetches).
- **Notes:** Search-result summaries state approval letter dated October 28, 1982 (Eli Lilly, Humulin-R), and E. coli production. `TODO(verify)`: I could not open the FDA page; confirm the date and agency wording there. Nuance: Humulin was the first approved recombinant therapeutic, not the first protein made in E. coli.
### Practice case: Hemoglobin A subunits (Real)
- **Claim as it will be used:** Adult hemoglobin A is a tetramer of two alpha-globin and two beta-globin chains (α2β2); alpha-globin is encoded by HBA1 and HBA2 on chromosome 16, beta-globin by HBB on chromosome 11.
- **Source:** MedlinePlus Genetics, HBB (https://medlineplus.gov/genetics/gene/hbb/) and HBA1 (https://medlineplus.gov/genetics/gene/hba1/).
- **Notes:** HBB page: four subunits, "two beta-globin and two alpha-globin"; chromosome 11. HBA1 page: HBA1 and the nearly identical HBA2 encode alpha-globin; HBA1 on chromosome 16. The name "α2β2" is not printed on the pages; it follows from the subunit counts.

## Ch 3 — Hook and case
### Hook (Real)
- **Claim as it will be used:** Gregor Mendel presented his pea experiments to the Natural History Society of Brno in 1865 and published them in 1866.
- **Source:** Wikipedia, "Experiments on Plant Hybridization" (secondary); Mendel's paper in English at https://www-archiv.fdm.uni-hamburg.de/b-online/e08_mend/mendel.htm.
- **Notes:** Read at the meetings of February 8 and March 8, 1865 (Hamburg page, confirmed); published in Verhandlungen des naturforschenden Vereines in Brünn, vol. 4, 1866 (Wikipedia). `TODO(verify)`: primary bibliographic confirmation of 1866 volume and pages. Brno is the modern spelling of Brünn.
### Practice case: Round vs wrinkled seeds (Real)
- **Claim as it will be used:** In the F2 generation Mendel counted 5,474 round and 1,850 wrinkled seeds (7,324 total from 253 plants), a ratio of about 2.96:1, close to 3:1.
- **Source:** Mendel 1866 (English translation, Druery/Bateson 1901 tradition), https://www-archiv.fdm.uni-hamburg.de/b-online/e08_mend/mendel.htm.
- **Notes:** Counts read from the page text, which I could not check against the printed translation; the page's OCR renders the ratio as "2.96:1". Mendel's term was "angular wrinkled".

## Ch 4 — Hook and case
### Hook (Real)
- **Claim as it will be used:** The "royal disease" in Queen Victoria's descendants was hemophilia B, caused by a mutation in F9 (factor IX) found in the remains of Tsarevich Alexei Romanov (Rogaev et al. 2009).
- **Source:** Rogaev EI et al. 2009, "Genotype analysis identifies the cause of the 'royal disease'", Science 326:817, doi:10.1126/science.1180660, PMID 19815722.
- **Notes:** Abstract: mutation in F9, predicted to alter RNA splicing and give a truncated factor IX; "the severe form of hemophilia, also known as hemophilia B or Christmas disease". The variant notation "IVS3-3A>G" (intron 3, three bases upstream of exon 4; a new splice acceptor) appeared only in a search-result summary quoting the paper's figure, not in text I opened: `TODO(verify)` against the full paper. Alexei was hemizygous; a sister (Anastasia or Maria, uncertain) was a heterozygous carrier; Alexandra was inferred carrier.
### Practice case: Which of Victoria's daughters were carriers (Real)
- **Claim as it will be used:** Of Queen Victoria's daughters, Alice and Beatrice were carriers; each is inferred from affected sons, and each passed the variant on to daughters.
- **Source:** Wikipedia, "Haemophilia in European royalty" (secondary); Hektoen International, "Royal blood: Queen Victoria and the legacy of hemophilia in European royalty", https://hekint.org/2020/02/10/royal-blood-queen-victoria-and-the-legacy-of-hemophilia-in-european-royalty/ (secondary).
- **Notes:** Alice: affected son Frederick (1870-1873); carrier daughters Irene and Alix. Beatrice: affected son Leopold (1889-1922) (Wikipedia also lists other sons; Hektoen says "at least one of three sons"); carrier daughter Victoria Eugenie. "Obligate carrier" is imprecise for a woman with a single affected son; Alice qualifies by affected son plus carrier daughters with affected sons, Beatrice by more than one affected son (Wikipedia: two or three). `TODO(verify)`: use a medical-genetics or peer-reviewed pedigree source; none was opened. Victoria herself is presumed a carrier or de novo case (Leopold's disease and no known family history); not checked.

## Ch 5 — Hook and cases
### Hook (Real)
- **Claim as it will be used:** In 1949 Pauling, Itano, Singer and Wells showed that sickle cell hemoglobin differs from normal hemoglobin (a "molecular disease"); in 1956-1957 Ingram identified a single amino-acid substitution, valine for glutamic acid.
- **Source:** Pauling L, Itano HA, Singer SJ, Wells IC 1949, "Sickle cell anemia, a molecular disease", Science 110:543-548, doi:10.1126/science.110.2865.543, PMID 15395398. Ingram VM 1956, Nature 178:792-794, doi:10.1038/178792a0, PMID 13369537; Ingram VM 1957, "Gene mutations in human haemoglobin: the chemical difference between normal and sickle cell haemoglobin", Nature 180:326-328, doi:10.1038/180326a0, PMID 13464827.
- **Notes:** Ingram PubMed records have no abstract. The valine-for-glutamic-acid result came from a History of Medicine catalogue summary in search results; `TODO(verify)` against the paper or an authoritative review. Ingram's 1956 letter had the peptide-fingerprint method and partly misinterpreted evidence; 1957 corrected it.
### Practice case: Sickle variant in current HGVS (Real)
- **Claim as it will be used:** The sickle variant is NM_000518.5(HBB):c.20A>T p.(Glu7Val); older literature calls it Glu6Val (codon 6) because numbering started after the initiator methionine.
- **Source:** ClinVar VCV000015333, https://www.ncbi.nlm.nih.gov/clinvar/variation/15333/ (read via E-utilities: title "NM_000518.5(HBB):c.20A>T (p.Glu7Val)", Pathogenic). Legacy name: MedlinePlus HBB page ("glutamic acid is replaced with ... valine at position 6", Glu6Val, E6V).
- **Notes:** HGVS notation confirmed exactly as in the spec. The GAG>GTG codon change was inferred from c.20A>T (middle base of the codon), not read from a source: `TODO(verify)`.
### Practice case: β-thalassemia codon 39 nonsense (Real)
- **Claim as it will be used:** The codon 39 nonsense variant (CAG to TAG), HGVS NM_000518.5(HBB):c.118C>T p.(Gln40Ter), gives β0-thalassemia (no beta-globin) and is the dominant variant in Sardinia.
- **Source:** ClinVar VCV000015402, https://www.ncbi.nlm.nih.gov/clinvar/variation/15402/ ("NM_000518.5(HBB):c.118C>T (p.Gln40Ter)", Pathogenic). Trecartin RF et al. 1981, "β zero thalassemia in Sardinia is caused by a nonsense mutation", J Clin Invest 68:1012-1017, doi:10.1172/jci110323, PMID 6457059.
- **Notes:** Trecartin abstract: thalassemia in Sardinia is "predominantly the beta zero type"; codon 39 CAG to UAG (amber). "Codon 39" is legacy numbering; ClinVar/HGVS uses 40 (Met counted). `TODO(verify)`: a Sardinian frequency of codon 39 (a search summary said 95.7% of β-thalassemia chromosomes; not opened) and Mediterranean distribution; check HbVar or IthaGenes. A "β0" label for this variant was not checked on HbVar/IthaGenes pages.
### Practice case: CFTR F508del is not a frameshift (Real)
- **Claim as it will be used:** The common CFTR variant F508del is an in-frame 3-bp deletion removing one phenylalanine, not a frameshift or nonsense variant.
- **Source:** ClinVar VCV000007105, https://www.ncbi.nlm.nih.gov/clinvar/variation/7105/ ("NM_000492.3(CFTR):c.1521_1523del (p.Phe508del)", Pathogenic).
- **Notes:** c.1521_1523del is three nucleotides, so the reading frame is preserved. Correction to the spec below. For a real CFTR frameshift or nonsense example, pick and verify one separately (none checked here).

## Ch 6 — Hook and case
### Hook (Real)
- **Claim as it will be used:** Dutch height has risen for about 150 years; Dutch young adults born around the end of the 20th century average 183.8 cm (men) and 170.7 cm (women), among the tallest in the world.
- **Source:** Schönbeck Y et al. 2013, "The world's tallest nation has stopped growing taller: the height of Dutch children from 1955 to 2009", Pediatr Res, doi:10.1038/pr.2012.189, PMID 23222908. Also NCD-RisC 2016, "A century of trends in adult human height", eLife 5:e13410, doi:10.7554/eLife.13410, PMID 27458798.
- **Notes:** Schönbeck: records show mean height increased since 1858; trend "stopped ... after a period of 150 y"; mean final height 183.8 cm (SD 7.1) boys, 170.7 cm (SD 6.3) girls in the 2009 study (n = 5,811 boys, 6,194 girls). NCD-RisC: Dutch men born in the last quarter of the 20th century exceeded 182.5 cm on average. `TODO(verify)`: the 19th-century starting height (a search snippet quoted ~163 cm for conscripts; not opened) and the 21 cm / 140 y figure.
### Practice case: Twin-study heritability of height (Real)
- **Claim as it will be used:** In 30,111 complete twin pairs from eight countries, heritability of adult height was 0.87-0.93 in men and 0.68-0.84 in women (ACE model); under AE it was 0.89-0.93.
- **Source:** Silventoinen K et al. 2003, "Heritability of adult body height: a comparative study of twin cohorts in eight countries", Twin Res, doi:10.1375/136905203770326402, PMID 14624724.
- **Notes:** Affluent western societies (not global); height self-reported in seven of eight populations. Women's lower estimate reflects a larger shared-environment component. Population-specific, not a universal constant.

## Ch 7 — Hook and cases
### Hook (Real)
- **Claim as it will be used:** Lactase persistence has arisen independently several times: European -13910C>T (rs4988235), Arabian -13915T>G (rs41380347) and East African variants (-14010G>C, -13915T>G, -13907C>G).
- **Source:** Tishkoff SA et al. 2007, Nat Genet, doi:10.1038/ng1946, PMID 17159977. Enattah NS et al. 2008, Am J Hum Genet, doi:10.1016/j.ajhg.2007.09.012, PMID 18179885. Frequencies: Itan Y et al. 2010, BMC Evol Biol 10:36, doi:10.1186/1471-2148-10-36, PMID 20144208.
- **Notes:** Tishkoff: three SNPs in 470 Tanzanians, Kenyans and Sudanese; independent haplotype backgrounds from European C/T-13910. Enattah: Saudi compound allele T/G-13915 with T/C-3712, divergent haplotype from the European allele; European and East African G-13907 share an ancestral background. Both rsIDs are MCM6 SNVs on chr2 (dbSNP, checked). Itan: persistence common in Europeans and some African, Middle Eastern and South Asian groups, rare or absent elsewhere. `TODO(verify)`: actual worldwide frequency numbers (e.g., northern Europe above 90%); no numeric source was opened.
### Practice case: β-thalassemia carrier frequency, Cyprus vs non-endemic (Real)
- **Claim as it will be used:** About 12% of Cypriots are β-thalassemia carriers (earlier estimates 15-18%), among the highest in the world.
- **Source:** Kountouris P et al. 2016, "The molecular spectrum and distribution of haemoglobinopathies in Cyprus: a 20-year retrospective study", Sci Rep 6:26371, doi:10.1038/srep26371, PMID 27199182.
- **Notes:** Paper text: carrier rate "recently estimated to be around 12%", earlier "15-18%"; carriers falling over 25 years. `TODO(verify)`: a non-endemic comparison figure (e.g., UK/northern Europe) was not found; check Weatherall and Clegg 2001 (Bull WHO, PMID 11545326), which I found but whose frequency tables I did not read.
### Practice case: Founder effect, variegate porphyria in South African (Afrikaner) families (Real)
- **Claim as it will be used:** Variegate porphyria is unusually common in South Africa because of the R59W variant in PPOX, traced to a 17th-century Dutch immigrant founder.
- **Source:** Meissner PN et al. 1996, "A R59W mutation in human protoporphyrinogen oxidase results in decreased enzyme activity and is prevalent in South Africans with variegate porphyria", Nat Genet 13:95-97, doi:10.1038/ng0596-95, PMID 8673113. Corroboration: Groenewald JZ et al. 1998, Am J Hum Genet, doi:10.1086/301833, PMID 9545403.
- **Notes:** R59W (C to T, codon 59) in 43 of 45 patients from 26 of 27 families; absent in 34 unaffected relatives. Abstract says "probably due to a founder effect with patients descending from a 17th century Dutch immigrant". `TODO(verify)`: carrier prevalence among Afrikaners (not opened). Penetrance is low (Hift 2004, Br J Dermatol: acute attack in 4% of carriers in one family).

## Ch 8 — Hook and case
### Hook (Real)
- **Claim as it will be used:** Guthrie and Susi's 1963 bacterial inhibition assay made population-wide newborn screening for phenylketonuria practical, so that treatment can start early.
- **Source:** Guthrie R, Susi A 1963, "A simple phenylalanine method for detecting phenylketonuria in large populations of newborn infants", Pediatrics 32:318-343, PMID 14063511.
- **Notes:** PubMed record has no abstract. `TODO(verify)`: source for "dietary phenylalanine restriction prevents intellectual disability" (use NIH consensus statement or MedlinePlus PKU page); not opened here.
### Practice case: Cyprus thalassemia prevention programme (Real)
- **Claim as it will be used:** A prevention programme (public education, population screening, genetic counseling, antenatal diagnosis) has operated in Cyprus since 1973; by 1978-1979 far fewer homozygotes were born than expected.
- **Source:** Angastiniotis MA, Hadjiminas MG 1981, "Prevention of thalassaemia in Cyprus", Lancet, doi:10.1016/s0140-6736(81)91682-2, PMID 6109998 (abstract). Kountouris et al. 2016 (above).
- **Notes:** Lancet 1981: expected rate 1 in 135 births; in 1978, 23 homozygotes born vs 71 expected; in 1979, 18 vs 77 (possibly incomplete ascertainment). Kountouris 2016: annual births fell to fewer than five from an expected 30-50 under the premarital-screening programme. Spec date "~1970s/1980" is imprecise: programme started 1973 (Lancet). `TODO(verify)`: mandatory premarital screening/church requirement date (a search snippet gave 1972 start and 1978 full government funding; not opened).

## Ch 9 — Hook and case
### Hook (Real)
- **Claim as it will be used:** In November 2018 He Jiankui announced the birth of twin girls whose embryos had been CRISPR-edited; in December 2019 a Shenzhen court sentenced him to three years in prison and a 3 million yuan fine.
- **Source:** NPR, 30 Dec 2019, https://www.npr.org/2019/12/30/792340177/chinese-researcher-who-created-gene-edited-babies-sentenced-to-3-years-in-prison (headline and search summary; page timed out on fetch). Same report by PBS, CBS, Bloomberg, Scientific American (search results).
- **Notes:** Search results: sentence of three years, fine of 3 million yuan, Nanshan District People's Court, Shenzhen, 30 Dec 2019; charge reported as illegal medical practice; collaborators Zhang Renli (2 years) and Qin Jinzhou (18 months, suspended). `TODO(verify)`: opened-page confirmation of sentence and of the November 2018 announcement date (not retrieved).
### Practice case: Exa-cel (Casgevy) approvals (Real)
- **Claim as it will be used:** Casgevy (exagamglogene autotemcel) is a somatic, ex vivo CRISPR-Cas9 therapy that edits the erythroid-specific BCL11A enhancer in the patient's own blood stem cells to raise fetal hemoglobin; the MHRA authorized it on 15 November 2023, the FDA approved it for sickle cell disease on 8 December 2023 and for transfusion-dependent β-thalassemia on 16 January 2024, initially for age 12 and over.
- **Source:** MHRA press release, https://www.gov.uk/government/news/mhra-authorises-world-first-gene-therapy-that-aims-to-cure-sickle-cell-disease-and-transfusion-dependent-thalassemia. FDA press announcement, 8 Dec 2023, https://www.fda.gov/news-events/press-announcements/fda-approves-first-gene-therapies-treat-patients-sickle-cell-disease. FDA product page, https://www.fda.gov/vaccines-blood-biologics/casgevy. Mechanism: Frangoul H et al. 2021, N Engl J Med, doi:10.1056/NEJMoa2031054, PMID 33283989.
- **Notes:** MHRA: authorized 15 Nov 2023, release dated 16 Nov 2023, age 12+, ex vivo (page does not mention BCL11A). FDA Dec 8 2023: age 12+, edited outside the body, returned to patient (page does not mention BCL11A). FDA product page lists an approval letter dated January 16, 2024 but does not map it to TDT; the TDT mapping rests on AABB and drugs.com search results (`TODO(verify)`). BCL11A erythroid-specific enhancer and autologous cells: Frangoul 2021 abstract (trial of this product). Later label expansions (FDA letters in 2026, age 2+; MHRA age 5+) appear in search results and the FDA page; not needed for the chapter.

## Ch A1 — Hook and case
### Hook (Real)
- **Claim as it will be used:** Huntington's disease was mapped to chromosome 4 in 1983 using DNA from large Venezuelan families near Lake Maracaibo, and the gene (a CAG repeat expansion in IT15/HTT) was identified in 1993.
- **Source:** Gusella JF et al. 1983, "A polymorphic DNA marker genetically linked to Huntington's disease", Nature, doi:10.1038/306234a0, PMID 6316146. Huntington's Disease Collaborative Research Group 1993, Cell, doi:10.1016/0092-8674(93)90585-e, PMID 8458085. Venezuelan kindreds: Wexler NS et al. 2004, PNAS, doi:10.1073/pnas.0308679101, PMID 14993615.
- **Notes:** 1993 abstract: a (CAG)n repeat expanded and unstable on HD chromosomes in all 75 families examined. Wexler 2004: the Venezuelan kindreds comprise 18,149 individuals over 10 generations, 83 kindreds. The 1983 Nature paper's abstract and its explicit use of the Venezuelan families were not read: `TODO(verify)` that the 1983 marker study used the Maracaibo families (the link between the Venezuelan kindreds and the 1983 paper is commonly stated but I did not confirm it in an opened source).
### Practice case: A ClinVar entry for learners (Real)
- **Claim as it will be used:** The HBB sickle variant has a ClinVar record students can read.
- **Source:** https://www.ncbi.nlm.nih.gov/clinvar/variation/15333/ (VCV000015333).
- **Notes:** Title "NM_000518.5(HBB):c.20A>T (p.Glu7Val)", germline classification Pathogenic. Many conditions are listed, because one variant has many associated phenotypes.

## Ch A2 — Hook and case
### Hook (Real)
- **Claim as it will be used:** MODY is frequently misdiagnosed as type 1 or type 2 diabetes; in the UK the minimum prevalence is about 108 cases per million, implying more than 80% of MODY is not diagnosed by molecular testing.
- **Source:** Shields BM et al. 2010, "Maturity-onset diabetes of the young (MODY): how many cases are we missing?", Diabetologia, doi:10.1007/s00125-010-1799-4, PMID 20499044.
- **Notes:** 2,072 probands and 1,280 relatives referred 1996-2009; MODY confirmed in 1,177 (35%); HNF1A 52%, GCK 32% of confirmed probands; regional variation 5.3 per million (Northern Ireland) to 48.9 per million (South West England). "Not diagnosed by molecular testing" is not the same as "misdiagnosed", so phrase it accordingly.
### Practice case: MC4R deficiency in severe early-onset obesity (Real)
- **Claim as it will be used:** In a cohort of 500 probands with severe childhood obesity, 29 (5.8%) carried MC4R mutations (23 heterozygous, 6 homozygous).
- **Source:** Farooqi IS et al. 2003, "Clinical spectrum of obesity and mutations in the melanocortin 4 receptor gene", N Engl J Med, doi:10.1056/NEJMoa022050, PMID 12646665.
- **Notes:** This is a prevalence in a selected severe-obesity referral cohort, not in the general population. Abstract calls MC4R deficiency "the commonest monogenic form of obesity"; inheritance is codominant, homozygotes more severe.

## Corrections to the spec

1. **F508del is not a frameshift.** ClinVar: c.1521_1523del, p.Phe508del, an in-frame 3-bp deletion. Use another CFTR variant (e.g., a nonsense such as W1282X, unverified here) if a frameshift or nonsense example is wanted.
2. **Ch 0: "~3.1 billion bp".** NHGRI's fact sheet says "~3 billion nucleotides" per copy; 3.1 comes from the T2T-CHM13 assembly (3.055 billion, Nurk 2022).
3. **Ch 1: 2 m** is the diploid figure (two copies); the nucleus "6 microns" value comes from a popular source.
4. **Ch 4: "obligate carrier"** is imprecise for Alice and Beatrice; the evidence is affected sons (and carrier daughters), from secondary sources. Also the Romanov sister carrier is uncertain (Anastasia or Maria).
5. **Ch 5: sickle numbering.** Current HGVS p.Glu7Val; legacy name Glu6Val. HGVS counts the initiator Met.
6. **Ch 8: Cyprus programme start** is 1973 (Lancet 1981), not "~1970s/1980" as a single date.
7. **Ch 9: MHRA** authorization was 15 Nov 2023 (announced 16 Nov); the FDA TDT letter is dated 16 Jan 2024 but the mapping to TDT was not confirmed on the FDA page.
8. **Ch 6:** Dutch "150 years" is Schönbeck's wording (records since 1858); the NCD-RisC paper covers only 1896-1996 cohorts.
