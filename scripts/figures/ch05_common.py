"""Helpers shared by the Chapter 5 figure scripts: HBB sequences, changed letters, stop sign, arrows.

Sequence source: NCBI RefSeq NM_000518.5 and NG_059281.1 (HBB).
"""
import itertools
import math

import kit as k
from ch02_common import P3, P5, arrow, tube

PROT_EDGE = k.shade(k.GREEN, 0.35)
CHANGE_EDGE = k.shade(k.ORANGE, 0.5)

# coding sequence of HBB, codons 1 to 147 (start codon to the last codon before the stop)
CDS = (
    "ATGGTGCATCTGACTCCTGAGGAGAAGTCTGCCGTTACTGCCCTGTGGGGCAAGGTGAACGTGGATGAAGTTGGTGGTGAGGCCCTGGGCAG"
    "GCTGCTGGTGGTCTACCCTTGGACCCAGAGGTTCTTTGAGTCCTTTGGGGATCTGTCCACTCCTGATGCTGTTATGGGCAACCCTAAGGTGA"
    "AGGCTCATGGCAAGAAAGTGCTCGGTGCCTTTAGTGATGGCCTGGCTCACCTGGACAACCTCAAGGGCACCTTTGCCACACTGAGTGAGCTG"
    "CACTGTGACAAGCTGCACGTGGATCCTGAGAACTTCAGGCTCCTGGGCAACGTGCTGGTCTGTGTGCTGGCCCATCACTTTGGCAAAGAATT"
    "CACCCCACCAGTGCAGGCTGCCTATCAGAAAGTGGTGGCTGGTGTGGCTAATGCCCTGGCCCACAAGTATCAC"
)
# intron 1 (130 letters)
INTRON1 = (
    "GTTGGTATCAAGGTTACAAGACAGGTTTAAGGAGACCAATAGAAACTGGGCATGTGGAGACAGAGAAGACTCTTGGGTTTCTGATAGGCACT"
    "GACTCTCTCTGCCTATTGGTCTATTTTCCCACCCTTAG"
)

AA3 = dict(zip("ARNDCQEGHILKMFPSTWYV", "Ala Arg Asn Asp Cys Gln Glu Gly His Ile Leu Lys Met Phe Pro Ser Thr Trp Tyr Val".split()))
CODE = dict(zip(("".join(p) for p in itertools.product("TCAG", repeat=3)),
                "FFLLSSSSYY**CC*WLLLLPPPPHHQQRRRRIIIMTTTTNNKKSSRRVVVVAAAADDEEGGGG"))


def codons(seq, first=1, last=None):
    """Codons first..last (numbered from 1) of a sequence."""
    last = last or len(seq) // 3
    return [seq[3 * i:3 * i + 3] for i in range(first - 1, last)]


def translate(seq):
    """One-letter protein up to the first stop codon."""
    out = ""
    for c in codons(seq):
        if CODE[c] == "*":
            break
        out += CODE[c]
    return out


def changed_box(c, x, baseline, width=6.4):
    """Orange box with a dark outline behind a changed letter; write the letter in white on top."""
    c.rect(x - width / 2, baseline - 8.4, width, 11, fill=k.ORANGE, stroke=CHANGE_EDGE, width=k.LW, rx=1.5)


def letter(c, x, y, s, changed=False, fill=k.INK, size=k.FS, box=6.4):
    """One monospace sequence letter centered on x."""
    if changed:
        changed_box(c, x, y, box)
    c.text(x, y, s, mono=True, anchor="middle", size=size, weight="bold", fill=k.WHITE if changed else fill)


def octagon(c, x, y, r, label="stop", fill=k.WHITE):
    """Open stop sign."""
    pts = [(x + r * math.cos(math.radians(22.5 + 45 * i)), y + r * math.sin(math.radians(22.5 + 45 * i)))
           for i in range(8)]
    c.path(k.pts(pts, True), fill=fill, stroke=k.INK, width=1.0)
    if label:
        c.text(x, y + 2.8, label, size=k.FS_SMALL, anchor="middle")
