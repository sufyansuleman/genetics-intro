# Ch 9 outline — Editing life: the future and its questions

Status: **approved 2026-12-08** (A: Thomas and Sarah; B: secular + Catholic, Islamic, Jewish quotes; C: US + UK + Europe; D: base editing, 2025 infant). ~40 min. Model: Ch 1, Ch 3–8.
Spec handling: ethics presented neutrally; secular and religious perspectives quoted from published sources; sensitive passages flagged for Sufyan.
Case thread: Lily (8 months, TDT) and whether gene editing could one day treat her; Thomas and Sarah (both carriers) think about another child (they already have Jack and Lily) (Decision A).
Overlap to avoid: Ch 8 already lists reproductive options neutrally and names gene therapy (kattamis2022, locatelli2022/2024). Ch 9 adds *how* editing works and the *questions*, not the list again.

## Introduction (≤100 words, Real)
November 2018: He Jiankui announced that twin girls had been born from embryos he had edited with CRISPR, aiming to make them resistant to HIV. Scientists around the world condemned it; in December 2019 a court in Shenzhen sentenced him to three years in prison. Question: if we *can* change the DNA of future children, *should* we, and who decides?

## Review (2 items)
1. Lily has two copies of a nonsense variant in *HBB*. What happens to the protein? (Ch 5: shortened/none.)
2. Which cells pass DNA to children? (Ch 3: egg and sperm.)

## Learning objectives
1. Describe how CRISPR-Cas9 finds and cuts a DNA sequence and how the cell repairs the cut.
2. Distinguish somatic from germline editing and explain why the difference matters.
3. Describe an approved CRISPR therapy (exa-cel) and how it works.
4. Explain why the 2018 germline editing was condemned and what rules now apply.
5. Describe risks to genetic privacy and the laws that limit genetic discrimination.
6. Compare arguments from different ethical and religious perspectives without judging them.

## Core concept sections
| Section | Content (≤250 words) | Diagram |
|---|---|---|
| CRISPR: find and cut | Bacterial defense origin (one sentence); **guide RNA** matches ~20 bases next to a short "PAM" signal; **Cas9** cuts both strands; cell repairs: quick repair often adds/deletes letters (gene switched off) or, with a template, copies a new sequence. Jinek 2012; Nobel 2020 (Charpentier, Doudna) | Mermaid flowchart (spec): guide finds match → Cas9 cuts → repair → result |
| Somatic or germline? | **Somatic** editing changes body cells of one person; not inherited. **Germline** editing (egg, sperm, embryo) changes every cell and is passed on. Links Ch 3 | SVG: two family trees, edit stays in one person vs passes down |
| Editing blood cells: exa-cel | Stem cells taken from the patient, edited outside the body to switch off a *BCL11A* "enhancer" so the red cells make **fetal hemoglobin** again; chemotherapy; cells returned. MHRA Nov 2023, FDA Dec 2023 (SCD) / Jan 2024 (TDT), initially age 12+. Results (Frangoul 2024 SCD; Locatelli 2024 TDT). Costs and access (TODO(verify) list price). Lily: not yet eligible at 8 months | SVG: out-of-body editing loop (collect → edit → chemo → return) |
| The 2018 edited babies | What He did (*CCR5*, HIV), why condemned: no medical need (other ways to avoid passing HIV), unknown off-target effects, **mosaicism**, consent problems, secrecy. Response: Third International Summit 2023 ("remains unacceptable at this time"), WHO 2021 governance; Oviedo Convention Art 13 bans heritable changes in ratifying countries | none |
| Your DNA, your privacy | DTC tests and genealogy databases; relatives share DNA, so one person's upload reveals others. **Forensic genealogy**: Golden State Killer identified 2018 via GEDmatch. Erlich 2018: a database of ~1.3 M could identify ~60% of US people of European ancestry through a third cousin or closer. Database opt-in rules changed afterward (TODO(verify)) | none |
| Genetic discrimination laws | Decision C. US GINA 2008 (health insurance and employment; not life, disability or long-term care insurance); UK Code on Genetic Testing and Insurance; Europe: Oviedo Art 11, EU Charter Art 21 | Table: law, what it covers, gaps |

## Perspectives (box, Decision B)
Short neutral quotes, each attributed, from: one secular bioethics body (Nuffield Council 2018 or the 2023 Summit statement) and published religious statements (e.g. Catholic: *Dignitas Personae* 2008 on gene therapy; Islamic: a published fatwa or scholarly council statement; Jewish: a published rabbinic or academic source). Framed as "examples of how some people reason", never "what X believe". Flag to Sufyan before publishing.

## Explore
1. **"You decide"** (new, `components/you-decide.js`): 4 scenarios from the spec (embryo screening; editing a sick child's blood cells; uploading DNA to a genealogy site; an employer asking for a test). Each: 2–3 choices → shows arguments people actually make on each side (sourced to the chapter's citations), and the law where relevant (GINA). Not graded; ends with a reflection prompt. One persistent live region. Fallback: static SVG listing the four scenarios and their key arguments.

## Activity
**Ethics walk (agree/disagree line).** Statements read aloud ("Parents should be allowed to edit embryos to prevent a serious disease"; "Police should be allowed to search genealogy databases"); learners stand along a line from agree to disagree and explain why, then move if persuaded. Ground rule: respect other views; no one has to share personal or family information. No hazards.

## Self-assessment (4 items)
1. What does the guide RNA do? (Finds the matching DNA sequence.)
2. Exa-cel edits which cells? Is the change passed to children? (Blood stem cells; no, somatic.)
3. Why was the 2018 editing condemned? (No medical need, safety unknown, consent, secrecy.)
4. Does GINA protect against life insurance discrimination in the US? (No.)

## Common misconception
**"Gene editing can fix any genetic condition."** Many conditions involve many genes plus environment (Ch 6); editing must reach the right cells; it can miss or cut the wrong place; exa-cel needs chemotherapy and is very expensive. Sources: Ch 6 citations, Frangoul 2024/Locatelli 2024 safety, price source.

## In depth (Decision D)
Option 1: **Beyond cutting: base editing.** Changes one letter without cutting both strands; 2025 first personalized base-editing treatment for an infant with CPS1 deficiency (Musunuru et al. 2025 NEJM), made in about 6 months.
Option 2: **Why germline editing is risky** in more detail: mosaicism, off-target cuts, large deletions, unknown effects of *CCR5* changes.

## Practice cases
1. **(Real)** Exa-cel: somatic or germline? Why does that matter for the patient's future children? (Spec.) Could Lily get it today? (Age limit; matched donor transplant as alternative, Ch 8.)
2. **(Real)** Golden State Killer: whose privacy was involved when a distant relative uploaded DNA? Benefits and risks.
3. **(Hypothetical)** A couple who are both carriers (Decision A): list options (from Ch 8) and the considerations each raises (medical, financial, ethical, religious, emotional); would germline editing add anything that PGT does not? (Usually no: PGT can choose unaffected embryos.)

## Summary
CRISPR finds and cuts; somatic vs germline; exa-cel; the 2018 case and current rules; privacy and genealogy; discrimination laws; reasoned disagreement.

## Looking ahead
Ch 10: put every tool together for one family.

## Decisions for Sufyan
- **A. Carrier couple case.** Thomas and Sarah (both carriers, Lily's parents) thinking about another child; or a generic couple.
- **B. Perspectives.** Secular body plus Catholic, Islamic and Jewish published sources quoted; or secular plus a general statement that religious traditions differ (fewer sensitive quotes).
- **C. Discrimination laws scope.** US + UK + Europe; or US GINA only.
- **D. In depth.** Base editing and the 2025 infant case; or the technical risks of germline editing.

## Facts to verify before writing
- He Jiankui: announcement date (Nov 2018), aim (*CCR5*, HIV), twins (and reported third child), sentence (30 Dec 2019; 3 years; 3 million yuan). Opened-page source (Nature/Science news or Greely 2019 J Law Biosci).
- CRISPR: Jinek 2012 Science; guide ~20 nt; PAM NGG; NHEJ/HDR; Nobel 2020.
- Exa-cel: MHRA 15 Nov 2023; FDA 8 Dec 2023 (SCD), 16 Jan 2024 (TDT, still TODO from hooks); *BCL11A* enhancer; Frangoul 2021, 2024 NEJM results; Locatelli 2024; US list price ($2.2 M?).
- Third International Summit 2023 statement wording; WHO 2021 governance framework; Oviedo Convention Arts 11, 13.
- Golden State Killer via GEDmatch (2018); Erlich et al. 2018 Science numbers; GEDmatch opt-in change 2019.
- GINA 2008 scope; UK Code on Genetic Testing and Insurance (2018); EU Charter Art 21.
- Religious and secular quotes (Decision B).
- Musunuru et al. 2025 NEJM (baby KJ, CPS1) if Decision D option 1.
