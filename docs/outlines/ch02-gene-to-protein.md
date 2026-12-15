# Ch 2 outline — From gene to protein

Status: **outline for review**. ~35 min. Model: Ch 1.
Coverage additions: gene regulation as core content (ASHG concept 10), not an optional widget.

## Introduction (≤100 words, Real)
Since the early 1980s, much of the insulin used by people with diabetes has been made by bacteria carrying the human insulin gene. A bacterium and a human last shared an ancestor billions of years ago (or drop this clause), yet the bacterium reads the human instructions correctly. Question: what does it mean to "read" a gene, and why can such different organisms read the same one?
Facts: Humulin, FDA approval Oct 1982 (TODO(verify) from FDA or Lilly source).

## Review (2 items, from Ch 0–1)
1. Base pairing: partner of a short strand.
2. Do heart cells carry the eye-color gene? (Spaced retrieval of the Ch 1 misconception.)

## Learning objectives
1. Define a gene and a protein, and explain how they are related.
2. Describe transcription (DNA → RNA) and translation (RNA → protein).
3. Use a codon table to translate a short sequence.
4. Explain why the genetic code is described as nearly universal.
5. Explain how cells with the same genome become different by switching genes on and off.

## Core concept sections
| Section | Content (≤250 words) | Diagram |
|---|---|---|
| What a gene is | A gene is a DNA sequence that encodes a product, usually a protein. Proteins do most of the work in cells (enzymes, structure, transport, signals). Number of protein-coding genes ≈ 20,000 (TODO(verify): GENCODE/Ensembl); they make up a small share of the genome (TODO(verify) %) | Simple figure: a chromosome segment with gene boxes separated by non-coding DNA |
| From DNA to RNA: transcription | RNA vs DNA: single strand, ribose, **U** instead of T. One DNA strand is the template; messenger RNA (**mRNA**) carries a copy of the gene out of the nucleus | Mermaid central dogma: DNA → (transcription) → mRNA → (translation) → protein |
| From RNA to protein: translation | The ribosome reads mRNA three letters at a time; each **codon** specifies one **amino acid**; the chain folds into a protein. Start codon AUG; stop codons | SVG: ribosome moving along mRNA, growing amino-acid chain |
| The genetic code | 64 codons, 20 amino acids, 3 stops; redundancy; nearly universal across life (exceptions, e.g. mitochondria, mentioned in one sentence), which is why bacteria can make human insulin | SVG codon table (standard grid; wheel optional) |
| Switching genes on and off | Not every gene is used in every cell. Regulatory DNA and proteins (**transcription factors**) control which genes are transcribed, when and how much. Example: developing red blood cells switch from fetal γ-globin to adult β-globin around birth (TODO(verify)); this switch reappears in Ch 9 (Casgevy) | SVG: three cell types with different genes lit, plus a timeline of the fetal-to-adult globin switch |

## Explore
1. **"Secret message decoder"**: the learner translates a DNA sequence codon by codon using the codon table; the one-letter amino-acid codes spell **GENETICS** (G, E, N, T, I, C, S are all valid codes). The sequence starts with ATG (M), and the widget explains that M is the start signal.
2. **"Switch genes on"** (now core): choose a cell type (developing red blood cell, pancreatic β cell, rod cell in the retina, muscle cell) to see which genes are switched on: *HBB*, *INS*, *RHO*, a muscle myosin gene, plus a gene used in every cell (e.g. *ACTB*) (TODO(verify) gene choices).

## Activity
**Paper translation.** Print a codon table and a strip of DNA; transcribe it to mRNA, then translate it into a short word. No hazards; can be a group race.

## Self-assessment (4 items)
1. Which base does RNA use in place of thymine? (U.)
2. How many bases make one codon? (3.)
3. A variant changes GAA to GAG. Both code for glutamate. What happens to the protein? (Nothing; redundancy; preview of Ch 5 "silent".)
4. Misconception (spec §2.2): different cell types contain different genes? (No; different genes are used.)

## Common misconception
**"Every gene is about a disease."** Many genes are named after the disease through which they were discovered (*CFTR*, *BRCA1*), but every gene has a normal job. Disease results when a variant disrupts that job.

## In depth
**Same function, different sequence; redundancy of the code.** Proteins with the same function can differ in sequence: e.g. pig insulin differs from human insulin by one amino acid and was used to treat diabetes for decades (TODO(verify)). Redundancy: most amino acids have several codons, often differing only in the third letter.

## Practice cases
1. **(Real)** Hemoglobin: adult hemoglobin is made of two α-globin and two β-globin chains. α-globin is encoded by *HBA1* and *HBA2* on chromosome 16, β-globin by *HBB* on chromosome 11 (verified, docs/hooks-and-cases.md). Questions: how many genes are needed? Why do developing red blood cells make hemoglobin but skin cells do not?
2. **(Hypothetical)** Transcribe and translate a 12-letter DNA sequence; identify the start codon and the stop codon.
3. **(Real)** Why can a bacterium make human insulin from the human gene? (Shared genetic code.) In depth extension: scientists used a copy of the gene without introns, because bacteria cannot remove them (introns introduced in one sentence; TODO(verify) history).

## Summary
Gene → mRNA → protein; codons and the genetic code; near-universal code; regulation explains different cell types.

## Looking ahead
How are genes passed from parents to children? A monk counting pea plants in the 1860s found the rules before anyone knew what a gene was (Ch 3 opening).

## Facts to verify before writing
- Humulin FDA approval date; recombinant insulin production in bacteria.
- Number of human protein-coding genes; % of genome that is coding.
- Fetal-to-adult globin switch timing.
- Pig vs human insulin difference (one amino acid, position B30).
- Gene choices for the Switch-genes-on widget.
- Mitochondrial code exceptions (one sentence).
- History of the insulin construct: separate A- and B-chain synthetic genes in 1978–79 vs cDNA (keep it simple or leave out).
