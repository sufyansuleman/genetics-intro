// All learner-facing UI strings for widgets and quizzes (spec rule 8).
// Keep this file valid JSON after the "export const strings =" prefix:
// the quiz Lua filter reads it directly, and the ES modules import it.
export const strings =
{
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
    "workedAnswer": "Worked answer"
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
    "calcSingle": "0.1% of about 3 billion letters is about 3 million letters.",
    "calcLarger": "0.4% of about 3 billion letters is about 12 million letters.",
    "perThousandSingle": "1 in 1,000 letters differs",
    "perThousandLarger": "4 in 1,000 letters differ",
    "bigNumSingle": "About 3 million",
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
        "name": "Cell (white blood cell)",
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
  }
}
;
