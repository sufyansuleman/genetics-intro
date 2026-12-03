// Standard genetic code (NCBI translation table 1). Shared by the decoder widget and the codon-table figure.
//   import {CODE, translate} from "../components/genetic-code.js"
export const BASES = ["U", "C", "A", "G"];

// Amino acids for codons in UCAG order (first base slowest, third base fastest); "*" = stop.
const TABLE1 = "FFLLSSSSYY**CC*WLLLLPPPPHHQQRRRRIIIMTTTTNNKKSSRRVVVVAAAADDEEGGGG";

export const AMINO_ACIDS = {
  A: ["Ala", "alanine"], R: ["Arg", "arginine"], N: ["Asn", "asparagine"], D: ["Asp", "aspartic acid"],
  C: ["Cys", "cysteine"], Q: ["Gln", "glutamine"], E: ["Glu", "glutamic acid"], G: ["Gly", "glycine"],
  H: ["His", "histidine"], I: ["Ile", "isoleucine"], L: ["Leu", "leucine"], K: ["Lys", "lysine"],
  M: ["Met", "methionine"], F: ["Phe", "phenylalanine"], P: ["Pro", "proline"], S: ["Ser", "serine"],
  T: ["Thr", "threonine"], W: ["Trp", "tryptophan"], Y: ["Tyr", "tyrosine"], V: ["Val", "valine"],
};

export const CODE = {};
let i = 0;
for (const a of BASES) for (const b of BASES) for (const c of BASES) {
  const one = TABLE1[i++];
  CODE[a + b + c] = one === "*"
    ? { three: "Stop", one: "*", name: "stop" }
    : { three: AMINO_ACIDS[one][0], one, name: AMINO_ACIDS[one][1] };
}

export const isStop = (codon) => CODE[codon]?.one === "*";

// Translate an mRNA string (A, C, G, U; spaces ignored) from its first codon until a stop codon.
export function translate(rna) {
  const s = rna.toUpperCase().replace(/T/g, "U").replace(/[^ACGU]/g, "");
  let protein = "", stopped = false;
  for (let p = 0; p + 3 <= s.length; p += 3) {
    const aa = CODE[s.slice(p, p + 3)];
    if (aa.one === "*") { stopped = true; break; }
    protein += aa.one;
  }
  return { protein, stopped };
}
