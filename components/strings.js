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
    "handsOn": "Hands-on",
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
  }
}
;
