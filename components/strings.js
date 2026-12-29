// All learner-facing UI strings for widgets and quizzes (spec rule 8).
// Keep this file valid JSON after the "export const strings =" prefix:
// the quiz Lua filter reads it directly, and the ES modules import it.
export const strings =
{
  "editGene": {
    "title": "Edit the gene",
    "intro": "These are the first 11 codons of the human HBB gene, which holds the instructions for β-globin. A stop codon has been added to end the excerpt. Select a letter, then type A, C, G or T to change it. The protein updates as you edit.",
    "help": "Use the left and right arrow keys to move between letters. Type A, C, G or T to change the selected letter. Press Delete to remove it, or Insert to add a letter after it.",
    "sequenceLabel": "DNA coding sequence, in codons",
    "proteinLabel": "Amino-acid chain",
    "chainNone": "No protein",
    "codonLabel": "Codon {n}",
    "letterLabel": "Letter {pos}, {base}, in codon {codon}",
    "letterChanged": "differs from the reference",
    "aaLabel": "Codon {n}: {name}",
    "aaStop": "Codon {n}: stop",
    "aaAfter": "Codon {n}: after the stop, not read",
    "aaIncomplete": "Letters {n}: incomplete codon, not read",
    "stop": "STOP",
    "none": "–",
    "incomplete": "Incomplete codon",
    "key": "Orange box with a dark outline: differs from the reference. Dashed gray: not read, because it comes after the stop.",
    "insertLetter": "Letter to add",
    "insertBtn": "Insert letter after",
    "deleteBtn": "Delete letter",
    "resetBtn": "Reset",
    "presetsLegend": "Try an example",
    "presets": {
      "silent": "Silent",
      "sickle": "Sickle cell (missense)",
      "nonsense": "Nonsense",
      "frameshift": "Frameshift",
      "inframe": "In-frame deletion"
    },
    "selected": "Selected: letter {pos}.",
    "summary": "The protein has {n} {unit}. The reference has {ref}.",
    "aminoAcidOne": "amino acid",
    "aminoAcidMany": "amino acids",
    "narration": {
      "subst": "Letter {pos} changed from {from} to {to}.",
      "same": "Letter {pos} is already {to}.",
      "insert": "Added {base} after letter {pos}.",
      "delete": "Deleted letter {pos}, {base}.",
      "reset": "Sequence reset to the reference.",
      "preset": "Example loaded: {name}.",
      "cannotDelete": "The sequence needs at least one codon, so no more letters can be deleted.",
      "cannotInsert": "The sequence is as long as this tool allows."
    },
    "labels": {
      "unchanged": "No change",
      "silent": "Silent",
      "missense": "Missense",
      "nonsense": "Nonsense",
      "frameshift": "Frameshift",
      "inFrameIns": "In-frame insertion",
      "inFrameDel": "In-frame deletion",
      "several": "Several changes",
      "startLost": "Start codon lost",
      "stopLost": "Stop codon lost"
    },
    "explain": {
      "unchanged": "This is the reference sequence. The protein has {n} amino acids.",
      "silent": "The DNA changed, but the codon still spells the same amino acid, so the protein is the same.",
      "missense": "One amino acid changed: {from} → {to} at position {pos}. The protein is the same length.",
      "nonsense": "A codon changed into a stop codon, so the protein ends after {n} amino acids instead of {ref}.",
      "frameshiftStop": "The number of letters added or removed is not a multiple of 3. The reading frame shifts, every codon after the change is different, and the protein ends after {n} amino acids at the first new stop (the reference has {ref}).",
      "frameshiftNoStop": "The number of letters added or removed is not a multiple of 3. The reading frame shifts and every codon after the change is different. No stop codon appears in the part shown.",
      "inFrameIns": "The number of letters added is a multiple of 3, so the reading frame stays in step. The protein gains {n} {unit}.",
      "inFrameDel": "The number of letters removed is a multiple of 3, so the reading frame stays in step. The protein loses {n} {unit}.",
      "several": "More than one change affects the protein. Reset and try one change at a time to see each type.",
      "startLost": "The first codon is no longer ATG, so there is no start signal and no protein is made.",
      "stopLost": "The stop codon changed, so nothing stops the protein here and it runs on."
    },
    "fallbackAlt": "Two rows of codons for the start of HBB. Reference: ATG GTG CAC CTG ACT CCT GAG GAG AAG TCT GCC TAA, giving Met Val His Leu Thr Pro Glu Glu Lys Ser Ala then stop. Sickle cell variant: the seventh codon GAG becomes GTG, so the seventh amino acid changes from Glu to Val. All other codons are the same."
  },
  "quiz": {
    "question": "Question",
    "correct": "Correct",
    "incorrect": "Not quite",
    "tryAgain": "Try again",
    "instructions": "Choose one answer."
  },
  "boxes": {
    "activity": "Activity",
    "safety": "Safety",
    "practiceCase": "Practice case",
    "real": "Real",
    "hypothetical": "Hypothetical",
    "answer": "Answer",
    "conceptQuestion": "Concept question",
    "problem": "Problem",
    "dataInterpretation": "Data interpretation"
  },
  "punnett": {
    "title": "Punnett square builder",
    "parent1": "Parent 1 genotype",
    "parent2": "Parent 2 genotype",
    "gametes": "Gametes",
    "gridCaption": "Possible children (each box is equally likely)",
    "genotypeRatio": "Genotype ratio",
    "phenotypeRatio": "Phenotype ratio",
    "dominantPhenotype": "Dominant trait shown",
    "recessivePhenotype": "Recessive trait shown",
    "dominantShort": "Dominant",
    "recessiveShort": "Recessive",
    "alleleNote": "A is the dominant allele and a is the recessive allele.",
    "describe": "Parent 1 is {p1} and parent 2 is {p2}. Each child gets one allele from each parent. The four equally likely outcomes are {cells}.",
    "chance": "Chance of showing the recessive trait: {pct}%",
    "genotypes": { "AA": "AA", "Aa": "Aa", "aa": "aa" },
    "parentGroup": "Choose a genotype for {who}"
  },
  "howSimilar": {
    "title": "How similar are we?",
    "question": "How much of your DNA do you think you share with a stranger?",
    "sliderLabel": "Your guess, percent of DNA shared",
    "reveal": "Reveal",
    "guessValue": "Your guess: {guess}%",
    "scaleCaption": "Your guess and the real range, on a scale from 0% to 100%",
    "guessMarker": "Your guess",
    "single": "About 99.9%: single-letter differences only",
    "larger": "About 99.6%: counting larger variants too",
    "source": "Source: NHGRI, Human Genomic Variation fact sheet.",
    "below": "Your guess of {guess}% is lower than the real range.",
    "within": "Your guess of {guess}% is inside the real range.",
    "above": "Your guess of {guess}% is higher than the real range.",
    "scaleDesc": "Scale from 0 to 100 percent. Your guess is at {guess} percent. The real range is from about 99.6 to about 99.9 percent.",
    "revealed": "Revealed. {verdict} Two real figures: about 99.9 percent counting single-letter differences only, and about 99.6 percent counting larger variants too.",
    "calcTitle": "What a small percentage looks like",
    "toggleLegend": "Choose which figure to explore",
    "optSingle": "99.9% (single letters)",
    "optLarger": "99.6% (larger variants too)",
    "calcSingle": "About 1 letter in 1,300 differs. In a genome of about 3 billion letters, that is more than 2 million letters.",
    "calcLarger": "0.4% of about 3 billion letters is about 12 million letters.",
    "perThousandSingle": "Fewer than 1 in 1,000 letters differ (0.1% is rounded)",
    "perThousandLarger": "4 in 1,000 letters differ",
    "bigNumSingle": "More than 2 million",
    "bigNumLarger": "About 12 million",
    "bigNumUnit": "letters differ between two people",
    "gridCaption": "A block of 1,000 letters. Large squares with a dark outline are letters that differ. Small gray dots are letters that match.",
    "gridDesc": "A grid of 1,000 letters. {n} of every 1,000 differ.",
    "gridKeyDiff": "Differs",
    "gridKeySame": "Matches",
    "takeaway": "A tiny percentage of about 3 billion letters is still millions of letters."
  },
  "zoom": {
    "title": "Zoom into you",
    "legend": "Zoom level",
    "sliderLabel": "Zoom level, from the whole body to base pairs",
    "prev": "Zoom out",
    "next": "Zoom in",
    "prevLabel": "Previous level, zoom out",
    "nextLabel": "Next level, zoom in",
    "position": "Level {n} of {total}: {name}",
    "drawingLabel": "Schematic drawing of {name}. {alt}",
    "levels": [
      {
        "name": "Body",
        "size": "About the height of a person (meters)",
        "comparison": "A meter is 100 centimeters.",
        "alt": "A simple stick figure of a person."
      },
      {
        "name": "Organ (heart)",
        "size": "Centimeters",
        "comparison": "A centimeter is 10 millimeters.",
        "alt": "A simple heart shape."
      },
      {
        "name": "Cell (small white blood cell)",
        "size": "About 7 micrometers (µm) across",
        "comparison": "A thousand micrometers make one millimeter.",
        "alt": "A round cell with a lobed nucleus inside."
      },
      {
        "name": "Nucleus",
        "size": "About 5–10 µm across",
        "comparison": "A micrometer is one thousandth of a millimeter.",
        "alt": "A circle with coiled threads inside."
      },
      {
        "name": "Chromosome",
        "size": "Visible under a light microscope only when tightly packed before cell division",
        "comparison": "A thousand nanometers make one micrometer.",
        "alt": "An X-shaped chromosome with a pinched center."
      },
      {
        "name": "DNA double helix",
        "size": "About 2 nanometers (nm) wide",
        "comparison": "A nanometer is one thousandth of a micrometer.",
        "alt": "Two twisting strands joined by rungs, with a bracket showing the width."
      },
      {
        "name": "Base pairs",
        "size": "About 0.34 nm apart",
        "comparison": "Less than one nanometer separates one base pair from the next.",
        "alt": "Three rungs of paired letters: A with T, G with C, T with A, with a bracket showing the spacing."
      }
    ]
  },
  "completeStrand": {
    "title": "Complete the strand",
    "presetLegend": "Choose a template strand",
    "presetLabel": "Template {seq}",
    "inputLegend": "Type the partner strand",
    "inputLabel": "Partner strand, letters A, T, G and C only",
    "hint": "Type one letter under each template letter. Use only A, T, G and C.",
    "showAnswer": "Show answer",
    "gridLabel": "Template strand and your partner strand",
    "key": "Key: ✓ and a solid green border mean a correct pair. = marks the two bonds of an A–T pair and ≡ the three bonds of a G–C pair. ✗ and a dashed orange border mean a wrong pair.",
    "rule": "A pairs with T, G pairs with C.",
    "cellEmpty": "Position {n}: template {t}, partner not typed yet.",
    "cellOk": "Position {n}: template {t}, partner {g}, correct.",
    "cellBad": "Position {n}: template {t}, partner {g}, wrong. {rule}",
    "errors": "{n} wrong.",
    "sofar": "{ok} of {total} correct so far.",
    "done": "Every pair is correct.",
    "shown": "Answer shown.",
    "onlyLetters": "Only the letters A, T, G and C are accepted.",
    "newStrand": "New template: {seq}. Type the partner strand."
  },
  "decoder": {
    "title": "Secret message decoder",
    "intro": "A short stretch of DNA hides a message. Transcribe it into mRNA, then read it three letters at a time.",
    "dnaLegend": "DNA coding strand",
    "dnaLabel": "DNA coding strand in codons: {codons}",
    "step1Legend": "Step 1: Transcribe the DNA into mRNA",
    "step1Hint": "Replace every T with U. Type the mRNA using the letters A, C, G and U, or press Transcribe.",
    "mrnaLabel": "mRNA, letters A, C, G and U only",
    "transcribe": "Transcribe",
    "step1Ok": "Correct. The mRNA is {codons}.",
    "step1Bad": "Not yet. In mRNA every T becomes U and the other letters stay the same.",
    "step1Prog": "{n} of {total} letters typed.",
    "onlyLetters": "Only the letters A, C, G and U are accepted.",
    "step2Legend": "Step 2: Read the codons",
    "currentCodon": "Codon {n} of {total}: {codon}",
    "pickLegend": "Which amino acid does {codon} code for?",
    "pickLabel": "{one}, {name}",
    "stopLabel": "Stop, no amino acid",
    "stopBtn": "Stop",
    "hint": "Hint",
    "hintMsg": "Hint: use the row for first base {b1} and the column for second base {b2}. Then find third base {b3} inside that box.",
    "revealAll": "Reveal all",
    "reset": "Start over",
    "correct": "Correct. {codon} codes for {name}.",
    "correctStop": "Correct. {codon} is a stop codon, so the message ends here.",
    "wrong": "Not quite. {codon} does not code for {name}. Try again or press Hint.",
    "wrongStop": "Not quite. Stop is not an amino acid. Try again or press Hint.",
    "revealed": "All codons revealed.",
    "tableCaption": "Standard genetic code. Find the first base in the rows, the second base in the columns and the third base inside the box.",
    "firstBase": "First base",
    "secondBase": "Second base",
    "thirdBase": "Third base",
    "startTag": "start",
    "stopTag": "stop",
    "tableCell": "{codon}: {name}",
    "tableStart": "{codon}: methionine, also the start signal",
    "tableStop": "{codon}: stop",
    "tableKey": "Key: a box marked ▶ start is the start signal AUG (methionine). A box marked ■ stop ends the message. ▼ and ▶ beside a base letter show the hint.",
    "messageLegend": "Decoded message",
    "messageLabel": "Decoded message so far: {msg}",
    "blank": "blank",
    "startSignal": "start signal (methionine)",
    "stopSignal": "stop",
    "finalMsg": "Message complete: M is the start signal (methionine), then the message reads GENETICS.",
    "step1Locked": "Finish step 1 first."
  },
  "switchGenes": {
    "title": "Which genes are switched on?",
    "legend": "Choose a cell type",
    "panelLabel": "Gene panel for {cell}",
    "on": "on",
    "off": "off",
    "geneState": "{gene}, {desc}: {state}",
    "note": "Every cell type carries all five genes. Only the genes in use differ.",
    "announce": "{cell}: genes on are {genes}. Genes off are {others}.",
    "cells": {
      "rbc": "Developing red blood cell",
      "beta": "Pancreatic beta cell",
      "rod": "Rod cell in the retina",
      "heart": "Heart muscle cell"
    },
    "genes": {
      "HBB": "beta-globin, part of hemoglobin",
      "INS": "insulin",
      "RHO": "rhodopsin, a light-sensitive protein",
      "MYH7": "a heart muscle myosin",
      "ACTB": "beta-actin, used by almost every cell"
    },
    "key": "Key: on = filled box, thick outline and the word “on”. off = empty box, thin outline and the word “off”."
  },
  "babySim": {
    "title": "Make 100 babies",
    "parent1": "Parent 1 genotype",
    "parent2": "Parent 2 genotype",
    "count": "Number of babies",
    "make": "Make babies",
    "again": "Run again",
    "chartTitle": "Babies by genotype: observed and expected",
    "chartDesc": "Bar chart. Solid bars show how many babies had each genotype. Dashed outline boxes with a diamond marker show the expected count.",
    "observed": "Observed (solid bar)",
    "expected": "Expected (dashed box, diamond)",
    "phenotypeTitle": "How the babies look",
    "dominantShort": "Dominant",
    "recessiveShort": "Recessive",
    "phenotypeLine": "{dom} show the dominant trait. {rec} show the recessive trait. Expected: {edom} and {erec}.",
    "empty": "Choose the parents, then press Make babies.",
    "summary": "Out of {n} babies: {aa1} AA, {aa2} Aa, {aa3} aa. Expected: {e1}, {e2}, {e3}.",
    "describe": "Parent 1 is {p1} and parent 2 is {p2}. Each baby gets one random allele from each parent.",
    "note": "Real results bounce around the expected numbers. More babies means a closer match, in proportion.",
    "genotypes": { "AA": "AA", "Aa": "Aa", "aa": "aa" },
    "counts": { "10": "10", "100": "100", "1000": "1,000" }
  },
  "heightSim": {
    "title": "Build a height",
    "intro": "Each gene has two copies. Each copy is either a \u201ctall\u201d version or not, with equal chance. Pick how many genes affect height, then look at 1,000 simulated people.",
    "genesLegend": "Genes",
    "genesLabel": "Number of genes affecting height",
    "envLegend": "Nutrition and health",
    "env": { "poor": "Poor", "average": "Average", "good": "Good" },
    "newSample": "New sample",
    "chartTitle": "Heights of 1,000 simulated people",
    "chartDesc": "Histogram. The horizontal axis is height in centimeters from 140 to 200, in bins of 2 centimeters. The vertical axis is the number of people. A dashed orange line marks the mean.",
    "xAxis": "Height (cm)",
    "yAxis": "Number of people",
    "key": "Blue bars: number of people in each 2 cm bin. Dashed orange line: mean height.",
    "geneOne": "gene",
    "geneMany": "genes",
    "readout": "{n} {genes}, {env} nutrition and health. Out of {people} people: mean {mean} cm, shortest {min} cm, tallest {max} cm.",
    "note": "The total genetic spread is kept about the same whatever the number of genes. The size of the environment effect is illustrative, not real data. Everyone also gets a small random personal difference that is not genetic."
  },
  "driftSim": {
    "title": "Genetic drift simulator",
    "intro": "Each generation, every allele copy in the next generation is drawn by chance from the previous generation. Pick a population size and a starting frequency, then watch five separate populations.",
    "sizeLegend": "Population size",
    "sizeLabel": "Number of people",
    "sizeOption": "{n} people ({copies} copies)",
    "startLegend": "Starting frequency",
    "startLabel": "Starting allele frequency",
    "runAgain": "Run again",
    "chartTitle": "Allele frequency over 100 generations in five populations",
    "chartDesc": "Line chart. The horizontal axis is generation, from 0 to 100. The vertical axis is allele frequency, from 0 to 1. Five lines, each in a different color and dash pattern, start at the same frequency and wander by chance. Each line ends with a label: lost (0), fixed (1) or its final frequency.",
    "xAxis": "Generation",
    "yAxis": "Allele frequency",
    "lost": "lost",
    "fixed": "fixed",
    "key": "Five populations of the same size, each starting at the same frequency. Each line has its own color and dash pattern and a number at its right-hand end. Lost means the frequency reached 0; fixed means it reached 1.",
    "readout": "{n} people ({copies} allele copies), starting frequency {start}. After 100 generations: {lost} of 5 lines lost the allele (0), {fixed} fixed it (1), {mixed} still mixed.",
    "note": "Only chance acts here. There is no selection, mutation or migration."
  },
  "malariaSim": {
    "title": "Malaria and the sickle cell allele",
    "intro": "The sickle cell allele S of the HBB gene and the usual allele A. Pick whether malaria is present, then follow the frequency of S over 100 generations.",
    "malariaLegend": "Malaria",
    "present": "Malaria present",
    "absent": "Malaria absent",
    "startLegend": "Starting frequency of S",
    "startLow": "0.01 (rare)",
    "startBalance": "At the balance value",
    "chartTitle": "Frequency of the sickle cell allele over 100 generations",
    "chartDesc": "Line chart. The horizontal axis is generation, from 0 to 100. The vertical axis is the frequency of allele S, from 0 to 0.3. A dashed horizontal line marks the balance value. With malaria, the frequency rises toward that line. Without malaria, it stays low or falls.",
    "xAxis": "Generation",
    "yAxis": "Frequency of S",
    "balance": "balance",
    "key": "Solid line: frequency of S. Dashed horizontal line: the balance value with malaria, s / (s + t), where s is the survival cost to AA and t is the cost to SS.",
    "readout": "{malaria}. Frequency of S at generation 100: {freq}. Carriers (AS) at generation 100: {carriers} of people.",
    "note": "Fitness values (0.88, 1 and 0.11) are published estimates for a region with malaria and without modern treatment. The value of 0.88 rests on an assumed death rate."
  },
  "siblingChance": {
    "title": "The healthy sibling's chances",
    "back": "Back",
    "next": "Next",
    "stepOf": "Step {n} of {total}",
    "parentTop": "Parent 2 (Bb) gives",
    "parentSide": "Parent 1 (Bb) gives",
    "gridCaption": "Possible children of two carriers (each box is equally likely)",
    "tagAffected": "Affected",
    "tagRuledOut": "Ruled out",
    "tagCarrier": "Carrier",
    "tagNotCarrier": "Not a carrier",
    "tagOpen": "Possible",
    "steps": [
      "Both parents are carriers (Bb). Each child: 1/4 BB, 1/2 Bb, 1/4 bb.",
      "The brother is unaffected, so he cannot be bb. The bb box is crossed out.",
      "Of the 3 possibilities left, 2 are carriers: his chance of being a carrier is 2/3, not 1/2."
    ],
    "answer": "The brother's chance of being a carrier: 2/3"
  },
  "pedigreeDetective": {
    "title": "Pedigree detective",
    "puzzleOf": "Puzzle {n} of {total}",
    "prompt": "Which inheritance pattern fits this family?",
    "previous": "Previous puzzle",
    "next": "Next puzzle",
    "correct": "Correct.",
    "incorrect": "Not this one.",
    "choose": "Choose an answer to see why it fits or does not fit.",
    "key": "Square = male. Circle = female. Black = affected.",
    "options": {
      "ar": "Autosomal recessive",
      "ad": "Autosomal dominant",
      "xlr": "X-linked recessive"
    },
    "puzzles": [
      {
        "answer": "ar",
        "alt": "Pedigree. Generation I: an unaffected couple. Generation II: four children, a son, an affected daughter, an unaffected daughter and a son. Only the one daughter is affected.",
        "clue": "Two unaffected parents have an affected child, so both must carry a hidden (recessive) allele.",
        "feedback": {
          "ar": "Correct. Two unaffected parents have an affected child, so both must carry a hidden (recessive) allele.",
          "ad": "A dominant allele usually shows. If it were dominant, at least one parent of the affected daughter would usually be affected too. Both parents are unaffected, so dominant inheritance is unlikely.",
          "xlr": "An affected daughter needs an affected father, because he must pass her an X that carries the allele. Her father is unaffected, so this cannot be X-linked recessive."
        }
      },
      {
        "answer": "ad",
        "alt": "Pedigree with three generations. Generation I: an affected father and an unaffected mother. Generation II: an unaffected son and an affected daughter, who has an unaffected husband. Generation III: their children, an affected son, an affected daughter and an unaffected daughter.",
        "clue": "Appears in every generation, and every affected person has an affected parent.",
        "feedback": {
          "ad": "Correct. It appears in every generation, and every affected person has an affected parent.",
          "ar": "A recessive condition needs two carrier parents, so it often skips generations. Here it appears in every generation, and the people who marry in would all have to be carriers. A dominant pattern explains this more simply.",
          "xlr": "The affected daughter in generation III has an unaffected father. An X-linked recessive daughter needs an affected father, so this cannot be X-linked recessive."
        }
      },
      {
        "answer": "xlr",
        "alt": "Pedigree with three generations. Generation I: an affected father and an unaffected mother. Generation II: an unaffected son, and an unaffected daughter with an unaffected husband. Generation III: five children, with two affected sons, one unaffected son and two unaffected daughters.",
        "clue": "Only males are affected, and the condition passes from an affected grandfather through his unaffected daughter to her sons.",
        "feedback": {
          "xlr": "Correct. Only males are affected, and the condition passes from an affected grandfather through his unaffected daughter to her sons.",
          "ar": "An autosomal recessive condition affects sons and daughters about equally. Here only males are affected. It would also need the husband who married in to be a carrier.",
          "ad": "A dominant allele usually shows. The grandfather's daughter is unaffected, yet her sons are affected. A dominant allele rarely skips a generation like this, and only males are affected."
        }
      },
      {
        "answer": "ad",
        "alt": "Pedigree with three generations. Generation I: an affected father and an unaffected mother. Generation II: an unaffected daughter, and an affected son with an unaffected wife. Generation III: the couple's children, two affected sons and an unaffected daughter.",
        "clue": "Appears in every generation, and an affected father has an affected son.",
        "feedback": {
          "ad": "Correct. It appears in every generation, and an affected father has an affected son.",
          "ar": "A recessive condition needs two carrier parents. Here it appears in every generation, and both people who married in would have to be carriers. A dominant pattern explains this more simply.",
          "xlr": "Mostly males are affected here, but an affected father passes it to his son. A father gives his son a Y, not an X, so this cannot be X-linked."
        }
      },
      {
        "answer": "ar",
        "alt": "Pedigree with four generations. Generation I: an unaffected couple. Generation II: two of their children, each with an unaffected partner. Generation III: one child from each family, a first-cousin couple joined by a double line, both unaffected. Generation IV: their three children, an affected son, an affected daughter and an unaffected son.",
        "clue": "Unaffected, related parents have affected children of both sexes. Related parents are more likely to carry the same rare recessive allele.",
        "feedback": {
          "ar": "Correct. Unaffected, related parents have affected children of both sexes. Related parents are more likely to carry the same rare recessive allele.",
          "ad": "A dominant allele usually shows. Both parents of the affected children are unaffected, so dominant inheritance is unlikely. Related parents point to a recessive allele.",
          "xlr": "The affected daughter has an unaffected father. An X-linked recessive daughter needs an affected father, so this cannot be X-linked recessive."
        }
      }
    ]
  }
,
  "readReport": {
    "title": "Read the report",
    "intro": "This is a made-up carrier-test report. Select each section to see what it means in plain language.",
    "lab": "Example Genetics Laboratory (fictional)",
    "banner": "FICTIONAL – FOR LEARNING",
    "reportTitle": "Carrier screening report",
    "patient": "Woman, age 29 (fictional)",
    "watermark": "FICTIONAL – FOR LEARNING",
    "opened": "Opened: {label}.",
    "closed": "Closed: {label}.",
    "ready": "Select a section of the report to read its explanation.",
    "note": "This report is invented for teaching. It is not a real person's result.",
    "sections": [
      {
        "id": "test",
        "label": "Patient and test",
        "line": "Carrier screening, HBB gene, sequencing of the whole gene and a check for large deletions",
        "explain": "She was tested because her brother has β-thalassemia, so the family history suggests she might carry a variant. A carrier screen looks in a healthy person for one copy of a variant that causes a recessive condition. The test reads the whole HBB gene, which holds the instructions for β-globin. It includes the introns and the promoter, because variants there can also cause disease."
      },
      {
        "id": "result",
        "label": "Result",
        "line": "Heterozygous for HBB c.118C>T p.(Gln40Ter)",
        "explain": "Heterozygous means that she has one changed copy of HBB and one usual copy. The rest is the variant's standard name (Chapter 5). In the DNA, the C at position 118 became a T. In the protein, the glutamine (Gln) at position 40 became Ter, which means a stop signal: the codon CAG changed to TAG, so the protein chain ends too early. The report's numbering counts from the start of the coding sequence, so it differs by one from the older codon 39 name."
      },
      {
        "id": "class",
        "label": "Classification",
        "line": "Pathogenic",
        "explain": "Laboratories sort variants into five categories: pathogenic, likely pathogenic, uncertain significance, likely benign and benign. Pathogenic means the evidence is strong that the variant causes disease. Here, a stop signal early in HBB is a well-known cause of β-thalassemia. A variant of uncertain significance would mean there is not yet enough evidence either way."
      },
      {
        "id": "interp",
        "label": "Interpretation",
        "line": "This individual is a carrier of β-thalassemia. Carriers are usually healthy.",
        "explain": "A carrier has one copy of the variant and one usual copy. The usual copy makes enough β-globin, so carriers are usually healthy, though some have mild anemia. The importance of being a carrier is for the next generation: she can pass the variant to a child."
      },
      {
        "id": "limits",
        "label": "Limitations",
        "line": "This test does not detect all possible variants. A negative result reduces but does not remove the chance of being a carrier.",
        "explain": "No test finds everything. If this test had found nothing, the chance of being a carrier would be lower but not zero. That leftover chance is called the residual risk. The same is true for her partner, because a negative result would lower his chance but not erase it."
      },
      {
        "id": "rec",
        "label": "Recommendation",
        "line": "Genetic counseling is recommended. Carrier testing of the partner is recommended.",
        "explain": "A child can have β-thalassemia only if both parents pass on a changed copy. If both parents are carriers, each pregnancy has a 1 in 4 chance of an affected child. So the partner's result matters as much as hers. A genetic counselor can explain the result and the options, and does not tell anyone what to choose."
      }
    ]
  },
  "riskIcons": {
    "title": "Risk in numbers",
    "intro": "Each icon is one child or one pregnancy. Shaded icons are those with a condition. Choose a situation to see the numbers as a picture.",
    "legend": "Situation",
    "keyNone": "Not shaded: not affected",
    "note": "Numbers are rounded. Background figure from Bennett et al. 2002.",
    "status": "{sentence} {count}",
    "countOne": "Shaded: {n} of {total}.",
    "countTwo": "Shaded: {n} of {total} ({a} background and {b} extra).",
    "chartDesc": "A grid of {total} icons with {n} shaded.",
    "scenarios": [
      {
        "id": "any",
        "label": "Any couple",
        "range": "about 3 to 4 in 100",
        "total": 100,
        "base": 3,
        "extra": 0,
        "sentence": "Out of 100 children of any couple, about 3 to 4 have a serious birth defect or genetic condition.",
        "keyBase": "Shaded: serious birth defect or genetic condition"
      },
      {
        "id": "before",
        "label": "Before testing",
        "range": "about 20 in 1,000",
        "total": 1000,
        "base": 20,
        "extra": 0,
        "sentence": "She has a brother with β-thalassemia, and about 12% of people in her partner's population are carriers. Out of 1,000 pregnancies of couples like them, about 20 would be affected.",
        "keyBase": "Shaded: pregnancy with β-thalassemia"
      },
      {
        "id": "she",
        "label": "She is a carrier",
        "range": "about 30 in 1,000",
        "total": 1000,
        "base": 30,
        "extra": 0,
        "sentence": "Her test shows that she is a carrier, and her partner has not been tested. Out of 1,000 such pregnancies, about 30 would be affected.",
        "keyBase": "Shaded: pregnancy with β-thalassemia"
      },
      {
        "id": "both",
        "label": "Both are carriers",
        "range": "250 in 1,000",
        "total": 1000,
        "base": 250,
        "extra": 0,
        "sentence": "If both are carriers, each pregnancy has a 1 in 4 chance of β-thalassemia. Out of 1,000 such pregnancies, about 250 would be affected.",
        "keyBase": "Shaded: pregnancy with β-thalassemia"
      },
      {
        "id": "partner",
        "label": "Her partner has no variant",
        "range": "very unlikely",
        "total": 1000,
        "base": 0,
        "extra": 0,
        "sentence": "Her partner's test finds no variant. A child with β-thalassemia is now very unlikely. Each child has a 1 in 2 chance of being a carrier like her, and carriers are usually healthy. A very small chance remains that the test missed a variant.",
        "keyBase": "Shaded: child with β-thalassemia (almost none here)"
      }
    ]
  },
  "youDecide": {
    "title": "You decide",
    "intro": "Four real-world situations. For each one, pick the choice you lean toward. Then read what people say for and against it. You can change your choice at any time. There are no right or wrong answers and no scores.",
    "scenarioLabel": "Scenarios",
    "choiceLegend": "What would you do?",
    "choiceNote": "Choice {n}",
    "prev": "Previous",
    "next": "Next",
    "seen": "seen",
    "current": "current",
    "stepLabel": "Scenario {n} of {total}: {title}",
    "forHead": "Arguments people make for this choice",
    "concernHead": "Concerns people raise",
    "goodHead": "Good to know",
    "pickPrompt": "Pick a choice to see the arguments and concerns.",
    "liveScenario": "Scenario {n} of {total}: {title}. Pick one of three choices.",
    "liveChoice": "Scenario {n}: {title}. Choice {c} shown: {label}. Arguments and concerns are listed below.",
    "allSeen": "You have now seen all four scenarios.",
    "reflectHead": "Reflect",
    "reflect": "Which scenario was hardest for you to decide? What information or values made it hard?",
    "note": "This activity is not graded. People weigh these questions differently, and that is normal.",
    "scenarios": [
      {
        "id": "s1",
        "title": "Choosing embryos",
        "situation": "Two partners are both carriers of β-thalassemia. Their first child has the condition. They are thinking about having another child.",
        "choices": [
          {
            "label": "IVF with embryo testing",
            "for": [
              "They can choose an embryo that will not have thalassemia.",
              "They avoid having to make a decision later in pregnancy."
            ],
            "concerns": [
              "IVF is expensive, involves medical procedures and does not always work.",
              "Some people believe an embryo deserves protection from the start, so they object to embryos being left unused."
            ]
          },
          {
            "label": "Get pregnant and test during pregnancy",
            "for": [
              "They learn early whether the baby is affected and can prepare or decide.",
              "No IVF is needed."
            ],
            "concerns": [
              "The tests carry a small risk of miscarriage.",
              "If the baby is affected, they face a very hard decision."
            ]
          },
          {
            "label": "Get pregnant without testing",
            "for": [
              "Some families accept whatever child they have, often for personal or religious reasons.",
              "Treatments for thalassemia keep improving."
            ],
            "concerns": [
              "There is a 1 in 4 chance the child will have thalassemia."
            ]
          }
        ],
        "good": "Every option here is legal in many countries and chosen by real families. Genetic counselors support the couple's own choice."
      },
      {
        "id": "s2",
        "title": "Editing blood cells",
        "situation": "A 13-year-old has severe sickle cell disease with painful crises. Doctors offer exa-cel, a therapy that edits the person's own blood stem cells.",
        "choices": [
          {
            "label": "Have exa-cel",
            "for": [
              "In a trial, 29 of 30 patients followed long enough had no severe pain crises for at least a year.",
              "The edit is in body cells only, so it is not passed to children."
            ],
            "concerns": [
              "It needs strong chemotherapy, which has serious side effects.",
              "It is very expensive."
            ]
          },
          {
            "label": "Wait for more long-term results",
            "for": [
              "Long-term effects are not yet known."
            ],
            "concerns": [
              "Crises and organ damage can continue while waiting."
            ]
          },
          {
            "label": "Keep current treatment",
            "for": [
              "Current treatments are familiar, and their effects are known."
            ],
            "concerns": [
              "They manage the disease but do not stop it."
            ]
          }
        ],
        "good": "This is somatic editing. It changes one person's blood cells, not their eggs or sperm."
      },
      {
        "id": "s3",
        "title": "Sharing your DNA",
        "situation": "You took a DNA test for fun. A genealogy website offers to find your relatives if you upload your results, and police may search the site.",
        "choices": [
          {
            "label": "Upload and allow police searches",
            "for": [
              "Police have used genealogy sites to identify suspects in old crimes.",
              "You may find relatives you never knew."
            ],
            "concerns": [
              "Your DNA also says things about your relatives, who did not agree to share it."
            ]
          },
          {
            "label": "Upload but opt out of police searches",
            "for": [
              "You can find relatives while limiting police use."
            ],
            "concerns": [
              "Your relatives' DNA is still partly visible through yours.",
              "Site rules can change."
            ]
          },
          {
            "label": "Do not upload",
            "for": [
              "You keep the most control over your data."
            ],
            "concerns": [
              "Your relatives may upload theirs anyway."
            ]
          }
        ],
        "good": "Researchers estimated that about 60% of searches for people of European descent in the US would find a third cousin or closer in a database of 1.28 million people."
      },
      {
        "id": "s4",
        "title": "An employer asks",
        "situation": "A company in the US offers you a job, then asks you to take a genetic test \"to plan health benefits\".",
        "choices": [
          {
            "label": "Take the test",
            "for": [
              "You want the job and think the result is harmless."
            ],
            "concerns": [
              "The result could be used against you or your relatives."
            ]
          },
          {
            "label": "Refuse",
            "for": [
              "Your genetic information is private."
            ],
            "concerns": [
              "You may worry about how the employer will react."
            ]
          },
          {
            "label": "Ask for advice first",
            "for": [
              "Get to know your rights before deciding."
            ],
            "concerns": [
              "It takes time."
            ]
          }
        ],
        "good": "In the US, the Genetic Information Nondiscrimination Act (GINA, 2008) protects people from genetic discrimination in health insurance and employment. It does not cover life, disability or long-term care insurance. In most cases, a US employer may not even ask for a genetic test."
      }
    ]
  },
  "courseName": "Similar Yet Different: Human Genetics for Students and Researchers",
  "casePedigree": {
    "title": "Build the family tree",
    "intro": "Build the family tree of the girl (IV-4) one step at a time. Read the family history, then answer the question. The drawing grows when you choose the right answer.",
    "stepOf": "Step {n} of {total}",
    "historyHeading": "Family history",
    "startOver": "Start over",
    "next": "Next step",
    "questionLabel": "Question",
    "wrong": "Not quite.",
    "tryAgain": "Try again.",
    "addedPrefix": "Added to the drawing:",
    "started": "Started over. {step}.",
    "newStep": "{step}. Read the family history, then answer the question.",
    "done": "The family tree is complete. Use it to answer the guided questions below.",
    "chartTitle": "The case family",
    "chartEmpty": "The drawing is empty. Answer step 1 to add the girl (IV-4).",
    "noteDiabetes": "early diabetes",
    "noteTested": "tested: no variant",
    "engaged": "engaged",
    "steps": [
      {
        "text": "The girl (IV-4) is 8 months old. She is pale and tired and has thalassemia. She is the reason the family came to the clinic.",
        "question": "How do we draw her?",
        "added": "the girl (IV-4)",
        "options": [
          {
            "label": "Filled circle with an arrow",
            "correct": true,
            "feedback": "Yes. A circle means female, and it is filled because she is affected. The arrow marks the proband, the person who brought the family to the clinic."
          },
          {
            "label": "Empty circle",
            "correct": false,
            "feedback": "An empty symbol means unaffected. She has the condition."
          },
          {
            "label": "Filled square",
            "correct": false,
            "feedback": "Squares are for males."
          }
        ],
        "alt": "A pedigree with one person, IV-4, a filled circle with an arrow marking her as the proband."
      },
      {
        "text": "Her parents (III-5 and III-6) are healthy. They are first cousins. She has a brother (IV-3), who is 6 and healthy.",
        "question": "How do we join her parents?",
        "added": "her parents (III-5 and III-6) and her brother (IV-3)",
        "options": [
          {
            "label": "A double line",
            "correct": true,
            "feedback": "Yes. A double line shows that partners are blood relatives."
          },
          {
            "label": "A single line",
            "correct": false,
            "feedback": "A single line is used for partners who are not related."
          },
          {
            "label": "A dashed line",
            "correct": false,
            "feedback": "A dashed line does not show that partners are related. Use a double line."
          }
        ],
        "alt": "Generation IV now has IV-3, a healthy boy, and IV-4. Their parents, III-5 and III-6, are in generation III, joined by a double line because they are first cousins."
      },
      {
        "text": "Her father's parents are II-3 and II-4. Her mother's parents are II-1 and II-2. II-2 and II-3 are brothers. Their parents (I-1 and I-2) died many years ago.",
        "question": "How do we show that I-1 and I-2 have died?",
        "added": "generations I and II: her grandparents (II-1 to II-4) and the deceased parents of II-2 and II-3 (I-1 and I-2)",
        "options": [
          {
            "label": "A diagonal line through each symbol",
            "correct": true,
            "feedback": "Yes. A diagonal line through a symbol shows that the person has died."
          },
          {
            "label": "Filled symbols",
            "correct": false,
            "feedback": "Filling means affected, not deceased."
          },
          {
            "label": "Leave them out",
            "correct": false,
            "feedback": "They are needed. They are the link between her parents."
          }
        ],
        "alt": "Generations I and II are added. Generation I has a deceased couple, I-1 and I-2, each symbol crossed by a diagonal line. Generation II has their sons II-2 and II-3 with their wives II-1 and II-4. II-3 and II-4 are the parents of III-6. II-1 and II-2 are the parents of III-5."
      },
      {
        "text": "Her father's sister (III-7) is married to III-8, and their children are IV-5 and IV-6. Her mother's brother (III-3) is married to III-4, and their daughter is IV-2. Her mother's sister (III-2) is married to III-1, and their son is IV-1. IV-1 and IV-2 are engaged. III-8 and his mother both developed diabetes at a young age. IV-5 was recently found to have high blood sugar.",
        "question": "Is III-8 a blood relative of the girl (IV-4)?",
        "added": "III-1 to III-4, III-7, III-8, IV-1, IV-2, IV-5 and IV-6, with a note \"early diabetes\" under III-8 and IV-5",
        "options": [
          {
            "label": "No, he married into the family",
            "correct": true,
            "feedback": "Right. III-8 is related to her only by marriage, so his diabetes did not come down her side of the family."
          },
          {
            "label": "Yes, he is her uncle by blood",
            "correct": false,
            "feedback": "III-8 is married to her father's sister (III-7). He is her uncle by marriage."
          },
          {
            "label": "Yes, through II-3",
            "correct": false,
            "feedback": "II-3 is the father of III-7, not of III-8."
          }
        ],
        "alt": "The tree now has four generations. Generation III also has III-1 and III-2, III-3 and III-4, and III-7 and III-8. Generation IV also has IV-1, IV-2, IV-5 and IV-6. IV-1 and IV-2 are joined by a double line labeled engaged. The notes \"early diabetes\" are under III-8 and IV-5."
      },
      {
        "text": "The girl (IV-4) has two copies of the thalassemia variant.",
        "question": "From this family tree alone, who MUST be a carrier?",
        "added": "carrier symbols for her parents (III-5 and III-6)",
        "options": [
          {
            "label": "Her parents (III-5 and III-6)",
            "correct": true,
            "feedback": "Yes. She got one variant copy from each parent, so both parents must carry it. They are obligate carriers."
          },
          {
            "label": "II-2 and II-3",
            "correct": false,
            "feedback": "One of each pair of grandparents probably passed it on, but we cannot tell which one."
          },
          {
            "label": "Everyone in generation III",
            "correct": false,
            "feedback": "III-2, III-3 and III-7 each have a 1 in 2 chance, but none must be a carrier."
          }
        ],
        "alt": "The left half of the symbols for III-5 and III-6 is now filled to show that they are carriers."
      },
      {
        "text": "The two engaged cousins (IV-1 and IV-2) had carrier tests, which are explained later in this chapter. IV-2 is a carrier. IV-1's test found no variant. Both agreed to share their results with the clinic for the family tree.",
        "question": "How do we show IV-2's result?",
        "added": "a carrier symbol for IV-2 and the note \"tested: no variant\" under IV-1",
        "options": [
          {
            "label": "Fill the left half of her symbol",
            "correct": true,
            "feedback": "Yes. A half-filled symbol marks a carrier, a healthy person with one copy of the variant."
          },
          {
            "label": "Fill her symbol",
            "correct": false,
            "feedback": "Filling means affected. She is healthy."
          },
          {
            "label": "No change",
            "correct": false,
            "feedback": "Her test result is useful information for the family tree."
          }
        ],
        "alt": "The finished tree. The left half of the symbol for IV-2 is filled, and the note \"tested: no variant\" is under IV-1."
      }
    ]
  },
  "variantDetective": {
    "title": "Variant detective",
    "intro": "A DNA variant is a place where a person's DNA differs from the usual sequence. Most variants are harmless. When a lab finds one, it weighs several kinds of evidence and sorts the variant into one of five tiers. Work through five cases. Reveal the evidence one piece at a time, then choose a tier.",
    "tiersSummary": "What the five tiers mean",
    "tierDefs": [
      "Pathogenic: the variant causes the condition.",
      "Likely pathogenic: the evidence strongly points to the variant causing the condition, but is not complete.",
      "Uncertain significance: there is not enough evidence to say.",
      "Likely benign: the evidence strongly points to the variant being harmless.",
      "Benign: the variant does not cause the condition."
    ],
    "prev": "Previous case",
    "next": "Next case",
    "casesLabel": "Cases",
    "caseStep": "Case {n} of {total}: {name}",
    "caseButton": "Case {n}: {name}",
    "realBanner": "Real variant",
    "fictionBanner": "Fictional variant, for learning",
    "geneLabel": "Gene",
    "variantLabel": "Variant",
    "personLabel": "Tested",
    "evidenceLegend": "Evidence",
    "evidenceLabels": [
      "Population frequency",
      "Predicted effect",
      "Family",
      "New (de novo)?",
      "Lab and other evidence"
    ],
    "show": "Show",
    "hide": "Hide",
    "hidden": "Not shown yet.",
    "seen": "{k} of {total} pieces of evidence shown.",
    "tierLegend": "Your classification",
    "tiers": [
      {
        "id": "pathogenic",
        "label": "Pathogenic"
      },
      {
        "id": "likelyPathogenic",
        "label": "Likely pathogenic"
      },
      {
        "id": "uncertain",
        "label": "Uncertain significance"
      },
      {
        "id": "likelyBenign",
        "label": "Likely benign"
      },
      {
        "id": "benign",
        "label": "Benign"
      }
    ],
    "pickPrompt": "Choose a tier when you are ready. You can pick again at any time.",
    "correct": "Correct: {tier}.",
    "carriedPrefix": "Evidence that carried the decision:",
    "noneCarried": "No single piece of evidence settled it.",
    "whyPrefix": "Why:",
    "wrong": "Not quite. {tier} does not fit the evidence. {seen} Look again and try another tier.",
    "liveCase": "Case {n} of {total}: {name}. {banner}.",
    "liveShow": "Shown: {label}. {text}",
    "liveHide": "Hidden: {label}.",
    "note": "Not scored. Variant classification follows guidelines from the American College of Medical Genetics and Genomics; this is a simplified version.",
    "cases": [
      {
        "id": "c1",
        "gene": "HBB",
        "variant": "c.118C>T p.(Gln40Ter)",
        "real": true,
        "name": "Person 1",
        "detail": "8 months, transfusion-dependent β-thalassemia",
        "evidence": [
          "Rare in large population databases, though more common in some Mediterranean populations.",
          "Changes a codon to a stop codon, so no β-globin is made.",
          "This person has two copies and is affected. Both parents have one copy and are healthy carriers.",
          "No. This person inherited one copy from each parent.",
          "This person's red cells make no adult hemoglobin. The variant has been found in many people with β-thalassemia worldwide."
        ],
        "answer": "pathogenic",
        "carried": [
          1,
          4
        ],
        "key": "A variant that stops the protein being made, in a gene where loss of the protein causes the disease, plus a long record in affected people."
      },
      {
        "id": "c2",
        "gene": "LDLR",
        "variant": "Missense variant (fictional)",
        "real": false,
        "name": "Person 2",
        "detail": "45, high cholesterol in the family",
        "evidence": [
          "Found in about 20 in 100 people in a large population database.",
          "Computer tools predict little effect on the protein.",
          "Found in both relatives with and without high cholesterol.",
          "No, inherited.",
          "No laboratory test."
        ],
        "answer": "benign",
        "carried": [
          0
        ],
        "key": "Far too common: a variant carried by 20 in 100 people cannot cause a rare, serious dominant condition."
      },
      {
        "id": "c3",
        "gene": "SCN1A",
        "variant": "Missense variant (fictional)",
        "real": false,
        "name": "Person 3",
        "detail": "2, severe epilepsy that began in the first year",
        "evidence": [
          "Not found in any large population database.",
          "Changes an amino acid that is the same in many species; computer tools predict damage.",
          "Neither parent has the variant; parentage confirmed.",
          "Yes, new in this person.",
          "No laboratory test yet."
        ],
        "answer": "likelyPathogenic",
        "carried": [
          0,
          1,
          3
        ],
        "key": "A new (de novo) variant, absent from the population, in a gene that matches the condition. Strong, but without lab evidence it stays \"likely\"."
      },
      {
        "id": "c4",
        "gene": "MYH7",
        "variant": "Missense variant (fictional)",
        "real": false,
        "name": "Person 4",
        "detail": "30, thickened heart muscle",
        "evidence": [
          "Very rare: found in 2 of more than 100,000 people.",
          "Computer tools disagree about its effect.",
          "No relatives available for testing.",
          "Unknown.",
          "No laboratory test."
        ],
        "answer": "uncertain",
        "carried": [],
        "key": "Not enough evidence either way. It should not be used to make medical decisions, and it may be reclassified later."
      },
      {
        "id": "c5",
        "gene": "CFTR",
        "variant": "Missense variant (fictional)",
        "real": false,
        "name": "Person 5",
        "detail": "25, healthy, carrier screening",
        "evidence": [
          "Found in about 1 in 300 people.",
          "Computer tools predict little effect on the protein.",
          "Several healthy adults in the database have two copies.",
          "No, inherited.",
          "No laboratory test."
        ],
        "answer": "likelyBenign",
        "carried": [
          1,
          2
        ],
        "key": "Healthy adults with two copies of a variant in a gene for an early-onset recessive disease point strongly away from disease. Without a lab test, it stays \"likely\"."
      }
    ],
    "fallback": {
      "title": "Variant detective: five cases and their tiers",
      "desc": "Table of five cases. Case 1, real variant: HBB, Person 1. Case 2, fictional: LDLR, Person 2. Case 3, fictional: SCN1A, Person 3. Case 4, fictional: MYH7, Person 4. Case 5, fictional: CFTR, Person 5. Each row gives the key evidence and the tier."
    }
  },
  "penetranceSim": {
    "title": "Penetrance simulator",
    "intro": "Some people who carry a disease-causing variant never develop the condition. In this family, one copy of the variant is enough to cause the condition (an autosomal dominant pattern). Move the slider to set the penetrance, then select New family to see how chance plays out.",
    "sliderLabel": "Penetrance",
    "sliderValue": "{p}%",
    "newFamily": "New family",
    "chartTitle": "Three-generation family with a dominant variant",
    "chartDesc": "Family tree with 13 people in three generations. The variant is passed down from the founder in generation I. Seven people carry it: {carriers} of them have the condition (filled symbols), the others carry it without the condition (vertical line through the symbol). Six people do not carry it (plain symbols).",
    "key": "Filled: has the variant and the condition. A vertical line marks a person who has the variant but no symptoms. Plain: no variant.",
    "live": "Penetrance {p}%: {a} of the {n} people with the variant in this family have the condition.",
    "liveNew": "New family. Penetrance {p}%: {a} of the {n} people with the variant in this family have the condition.",
    "note": "Penetrance is the share of people with a variant who develop the condition by a given age. In a single family the count varies by chance.",
    "fallback": {
      "title": "Penetrance at 50 percent: one example family",
      "desc": "Family tree with 13 people in three generations. Seven carry an autosomal dominant variant. At 50 percent penetrance, {a} of the 7 people with the variant have the condition (filled symbols) and a vertical line marks a person who has the variant but no symptoms."
    }
  },
  "freqEffectMap": {
    "title": "Frequency and effect map",
    "intro": "Genetic variants differ in two ways: how common they are in the population, and how strongly they affect a trait or disease. The chart below sorts them into regions. Select a variant from the list, then select the region of the chart where you think it belongs. You can select a variant again to move it.",
    "itemsLegend": "Variants to place",
    "chartLegend": "Chart regions",
    "xAxis": "How common the variant is",
    "xLow": "Rare",
    "xHigh": "Common",
    "yAxis": "Size of effect",
    "yHigh": "Large",
    "yLow": "Small",
    "regions": [
      {
        "id": "rareLarge",
        "label": "Rare, large effect (Mendelian)"
      },
      {
        "id": "low",
        "label": "Low frequency, intermediate effect"
      },
      {
        "id": "commonSmall",
        "label": "Common, small effect (found by GWAS)"
      },
      {
        "id": "commonLarge",
        "label": "Common, large effect (rare exceptions)"
      }
    ],
    "emptyNote": "Rare variants with small effects exist, but studies are too small to detect them.",
    "items": [
      {
        "id": "hbb",
        "name": "HBB thalassemia variant",
        "italic": "HBB",
        "ok": [
          "rareLarge"
        ],
        "right": "HBB thalassemia variants are rare, and two copies cause serious anemia.",
        "wrong": "HBB thalassemia variants are rare, and two copies have a large effect: serious anemia."
      },
      {
        "id": "htt",
        "name": "Huntington disease (HTT expansion)",
        "italic": "HTT",
        "ok": [
          "rareLarge"
        ],
        "right": "An expanded repeat in HTT is rare, and one copy causes Huntington disease.",
        "wrong": "An expanded repeat in HTT is rare, and one copy has a very large effect: Huntington disease."
      },
      {
        "id": "hnf1a",
        "name": "HNF1A MODY variant",
        "italic": "HNF1A",
        "ok": [
          "rareLarge"
        ],
        "right": "HNF1A variants that cause MODY are rare, and one copy is enough to cause diabetes.",
        "wrong": "HNF1A variants that cause MODY are rare, and one copy is enough to cause diabetes. That is a large effect."
      },
      {
        "id": "mc4r",
        "name": "MC4R variant",
        "italic": "MC4R",
        "ok": [
          "rareLarge",
          "low"
        ],
        "right": "MC4R variants are rare and have a strong effect on appetite; one copy has a smaller effect than two, so it sits between the Mendelian and intermediate regions.",
        "wrong": "MC4R variants are rare and have a strong effect on appetite, so they cannot be common with a small effect. The best fit is rare with a large or intermediate effect."
      },
      {
        "id": "t2d",
        "name": "A type 2 diabetes GWAS variant",
        "italic": "",
        "ok": [
          "commonSmall"
        ],
        "right": "GWAS variants are common, and each one raises the risk of type 2 diabetes only slightly.",
        "wrong": "A GWAS variant is carried by many people, and each one changes the risk of type 2 diabetes only slightly."
      },
      {
        "id": "bmi",
        "name": "A BMI GWAS variant",
        "italic": "",
        "ok": [
          "commonSmall"
        ],
        "right": "GWAS variants are common, and each one shifts BMI only slightly.",
        "wrong": "A GWAS variant is carried by many people, and each one shifts BMI only slightly."
      },
      {
        "id": "lct",
        "name": "Lactase persistence (−13910T)",
        "italic": "",
        "ok": [
          "commonLarge"
        ],
        "right": "A strong effect that became common because natural selection favored it in dairying populations (Chapter 7).",
        "wrong": "This variant is common in some populations and has a strong effect: it lets adults digest milk sugar. It is a rare exception to the usual pattern."
      }
    ],
    "selectPrompt": "Select a variant, then select a region of the chart.",
    "selected": "{item} selected. Now select a region of the chart.",
    "needItem": "First select a variant from the list, then select a region.",
    "correct": "Correct. {item} is in \"{region}\". {text}",
    "wrong": "Not quite. {item} is not in \"{region}\". {text}",
    "progress": "{k} of {n} placed correctly.",
    "allDone": "All {n} placed correctly.",
    "statusPlaced": "placed in {region}: correct",
    "statusWrong": "placed in {region}: try again",
    "statusNone": "not placed",
    "markOk": "correct",
    "markWrong": "not correct",
    "reset": "Start over",
    "liveReset": "Start over. No variants placed. Select a variant, then select a region of the chart.",
    "key": "A check mark and a solid outline mean the placement is correct. A cross and a dashed outline mean it is not.",
    "note": "Each variant is drawn from real studies, but the regions are a simplification. Real variants fall along a smooth range.",
    "fallback": {
      "title": "Frequency and effect map with seven variants placed",
      "desc": "Chart with how common a variant is on the horizontal axis, from rare to common, and the size of its effect on the vertical axis, from small to large. Top left, rare with a large effect: HBB thalassemia, Huntington disease (HTT) and HNF1A MODY. Middle, low frequency with an intermediate effect: MC4R. Bottom right, common with a small effect, found by GWAS: a type 2 diabetes variant and a BMI variant. Top right, common with a large effect, a rare exception: lactase persistence. The bottom left corner is empty because studies are too small to detect rare variants with small effects."
    }
  },
  "monoOrPoly": {
    "title": "Monogenic or polygenic?",
    "banner": "Fictional patients, for learning",
    "intro": "Monogenic means mainly caused by variants in one gene. Polygenic means influenced by many common variants, each with a small effect, together with the environment. Read each profile, choose which is more likely, then choose a next step.",
    "casesLabel": "Profiles",
    "caseButton": "Profile {n}: {name}",
    "caseStep": "Profile {n} of {total}: {name}, age {age}",
    "prev": "Previous profile",
    "next": "Next profile",
    "q1": "More likely: monogenic or polygenic?",
    "q1Options": [
      {
        "id": "mono",
        "label": "Monogenic"
      },
      {
        "id": "poly",
        "label": "Polygenic"
      }
    ],
    "q2": "Which next step?",
    "q2Locked": "Answer the first question to see the next-step choices.",
    "right": "Correct.",
    "notQuite": "Not quite.",
    "answerIs": "The more likely answer is {answer}.",
    "livePick": "Profile {n}: {name}. Choose monogenic or polygenic.",
    "liveStart": "Profile 1 of {total}. Choose monogenic or polygenic.",
    "liveQ2": "Next, choose a next step.",
    "note": "These are teaching examples. Real care decisions depend on a full medical assessment.",
    "profiles": [
      {
        "name": "Patient 1",
        "age": 24,
        "text": "Diabetes diagnosed at 21, at a healthy weight. Her mother and grandfather were both diagnosed with diabetes in their twenties. Tests for the antibodies of type 1 diabetes are negative.",
        "answer": "mono",
        "why": "Young onset, diabetes in every generation, healthy weight and negative antibodies point to MODY.",
        "steps": [
          {
            "label": "Start insulin and no further tests",
            "ok": false,
            "fb": "Treatment might change if MODY is confirmed: some types respond to tablets."
          },
          {
            "label": "Genetic test for MODY genes",
            "ok": true,
            "fb": "A result can confirm the cause, guide treatment, and tell relatives their own chances."
          },
          {
            "label": "Lifestyle advice only",
            "ok": false,
            "fb": "Lifestyle matters, but this pattern suggests a single-gene cause worth testing."
          }
        ]
      },
      {
        "name": "Patient 2",
        "age": 56,
        "text": "Diabetes diagnosed at 53. He has a high body weight and exercises rarely. Two of his brothers were diagnosed in their fifties.",
        "answer": "poly",
        "why": "Later onset, higher weight and a common pattern in the family fit type 2 diabetes, influenced by many variants plus lifestyle.",
        "steps": [
          {
            "label": "Genetic test for MODY genes",
            "ok": false,
            "fb": "Nothing here suggests a single-gene cause."
          },
          {
            "label": "Standard type 2 diabetes care, including lifestyle support",
            "ok": true,
            "fb": "This is the usual care, and lifestyle support helps whatever the genetic background."
          },
          {
            "label": "Polygenic score test",
            "ok": false,
            "fb": "A score would not change his treatment now that he has diabetes."
          }
        ]
      },
      {
        "name": "Patient 3",
        "age": 4,
        "text": "He has had severe obesity since infancy, with constant hunger.",
        "answer": "mono",
        "why": "Severe obesity from very early childhood with intense hunger can point to a single-gene cause, such as variants in MC4R.",
        "steps": [
          {
            "label": "No action until age 10",
            "ok": false,
            "fb": "Early testing can explain the cause and guide care."
          },
          {
            "label": "Advise the parents to give smaller meals only",
            "ok": false,
            "fb": "Diet matters, but a genetic cause should be checked first; it changes advice and support."
          },
          {
            "label": "Genetic test for monogenic obesity genes",
            "ok": true,
            "fb": "A result can find or rule out a single-gene cause, and it guides care and support."
          }
        ]
      },
      {
        "name": "Patient 4",
        "age": 15,
        "text": "Her weight has risen steadily since age 10. Several relatives have a high body weight.",
        "answer": "poly",
        "why": "Gradual weight gain in later childhood, with a family pattern, usually reflects many common variants plus the environment.",
        "steps": [
          {
            "label": "Support with food, activity and sleep, from the family doctor",
            "ok": true,
            "fb": "Support for the whole family helps, and no special test is needed first."
          },
          {
            "label": "Genetic test for MC4R",
            "ok": false,
            "fb": "Testing is usually kept for severe obesity starting in early childhood."
          },
          {
            "label": "Polygenic score test",
            "ok": false,
            "fb": "A score would add little to her care."
          }
        ]
      }
    ],
    "fallback": {
      "title": "Monogenic or polygenic: four fictional patients and their answers",
      "desc": "Four fictional patients. Patient 1, 24, young-onset diabetes in every generation: monogenic, next step a genetic test for MODY genes. Patient 2, 56, later-onset diabetes with a high body weight: polygenic, next step standard type 2 diabetes care. Patient 3, 4, severe obesity since infancy: monogenic, next step a genetic test for monogenic obesity genes. Patient 4, 15, gradual weight gain with a family pattern: polygenic, next step support with food, activity and sleep."
    }
  },
  "prsExplorer": {
    "title": "Polygenic score explorer",
    "banner": "Simulated population, for learning",
    "intro": "A polygenic score adds up the small effects of many common variants into one number. Here, 10,000 simulated people each have a score. The score accounts for 30% of the differences in the underlying tendency to develop a condition; chance, environment and other factors account for the rest. The condition develops in the 10% of people with the highest tendency. Choose a high-score group to see how well the score sorts people.",
    "popSummary": "{n} people. {c} developed the condition ({p}%).",
    "cutLegend": "High-score group",
    "cutButton": "Top {k}%",
    "cutLabel": "High-score group: the top {k}% of scores",
    "readoutA": "Of people in the top {k}% of scores, {a}% developed the condition.",
    "readoutB": "Of all people with the condition, {b}% were in the top {k}%.",
    "pick": "Pick a random person",
    "liveCut": "High-score group: top {k}%. Of people in it, {a}% developed the condition. Of all people with the condition, {b}% were in it.",
    "livePerson": "Random person: their score is higher than {p}% of people. {dev} {high}",
    "devYes": "They developed the condition.",
    "devNo": "They did not develop the condition.",
    "inHigh": "They are in the top {k}%.",
    "outHigh": "They are not in the top {k}%.",
    "note": "Many people with the condition are not in the high-score group, and many people in it never develop the condition.",
    "xAxis": "Polygenic score (higher = more risk variants)",
    "yAxis": "Number of people",
    "legendNo": "Did not develop the condition",
    "legendYes": "Developed the condition (striped)",
    "highLabel": "High-score group",
    "personLabel": "Random person",
    "chartTitle": "Histogram of simulated polygenic scores",
    "chartDesc": "Histogram of 10,000 simulated polygenic scores in 40 bars, bell-shaped. Each bar is split into people who developed the condition (striped, vermillion) and people who did not (light blue). The top {k}% of scores is shaded. Of people in the shaded group, {a}% developed the condition. Of all people with the condition, {b}% are in the shaded group.",
    "fallback": {
      "title": "Polygenic score explorer at the top 5 percent",
      "desc": "Histogram of 10,000 simulated polygenic scores, split into people who developed the condition and people who did not. The top 5 percent of scores is shaded. {a} percent of people in the top 5 percent developed the condition. {b} percent of all people with the condition were in the top 5 percent."
    }
  }
}
;
