"""Shared pieces of the Chapter 9 figures: the BCL11A target site, strands of letters and data files.

Target site: the 20 letters of guide sgRNA-1617 (Cancellieri et al. 2023, Nat Genet 55:34, Methods; the site
of the approved therapy, see the FDA briefing document), located on GRCh38 with Ensembl REST (read 2026-12-24):
chromosome 2, protospacer 60,495,264-60,495,283 on the reverse strand, PAM AGG at 60,495,261-60,495,263,
in intron 2 of BCL11A (canonical transcript). Flanking letters are the same reference sequence.
"""
import kit as k
from ch02_common import DNA_EDGE, PROT_EDGE, RNA_EDGE, arrow, tube  # noqa: F401
from ch06_common import args, axes, read, write, ylabel  # noqa: F401

LEFT_FLANK, SPACER, PAM, RIGHT_FLANK = "GCAAG", "CTAACAGTTGCTTTTATCAC", "AGG", "CTCCA"
TOP = LEFT_FLANK + SPACER + PAM + RIGHT_FLANK   # protospacer strand, 5' to 3'
N0 = len(LEFT_FLANK)                            # index of protospacer position 1 in TOP
CUT = N0 + 17                                   # the cut lies before this index, 3 letters from the PAM
MOTIF = (N0 + 13, N0 + 19)                      # TTATCA here, TGATAA on the other strand
assert TOP[CUT:N0 + 20] == "CAC" and TOP[slice(*MOTIF)] == "TTATCA"


def comp(s, rna=False):
    """Partner letters in the same left-to-right order."""
    return "".join(k.complement(b, rna) for b in s)


def changed(c, x, y, s, step, size=k.FS):
    """A changed letter: orange box with a dark outline; (x, y) is the letter center on its baseline."""
    with c.group("changed-letter"):
        w = min(step - 1.0, 9.0)
        c.rect(x - w / 2, y - size * 0.86, w, size * 1.12, fill=k.tint(k.ORANGE, 0.55), stroke=k.INK, width=k.LW)
        c.text(x, y, s, size=size, anchor="middle", mono=True, weight="bold")


def letters(c, xs, y, seq, marked=(), size=k.FS, fill=k.INK):
    """One letter per x position; indices in marked are drawn as changed letters."""
    step = xs[1] - xs[0] if len(xs) > 1 else 10
    with c.group("sequence"):
        for i, (x, b) in enumerate(zip(xs, seq)):
            if b == " ":
                continue
            if i in marked:
                changed(c, x, y, b, step, size)
            else:
                c.text(x, y, b, size=size, anchor="middle", mono=True, fill=fill)


def backbone(c, points, color=k.BLUE, w=2.0, gid="strand"):
    """Strand backbone as an outlined line through the points."""
    edge = DNA_EDGE if color == k.BLUE else RNA_EDGE
    with c.group(gid):
        tube(c, k.pts(points), color, w, edge)


def rungs(c, xs, y1, y2, stroke=k.MIDGRAY):
    """Short base-pair ticks between two rows of letters."""
    with c.group("base-pairs"):
        for x in xs:
            c.line(x, y1, x, y2, stroke=stroke, width=k.LW)
