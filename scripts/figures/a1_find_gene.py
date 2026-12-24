"""Figure A1.1: from four exomes to one gene, Miller syndrome.

a: the families (schematic pedigrees). b: candidate genes, ng2010 (PMC2847889), Table 1; the value 1 for
two variants in kindreds 1+2 and 1+2+3 is after CDC27 was removed by hand (table footnote). c: the DHODH
variants of six kindreds, ng2010 Table 4; protein length from UniProt Q02127.
"""
import math

import ch06_common as h
import kit as k
from ch04_common import rich
from ch08_common import EDGE, arrow

GREEN_EDGE = k.shade(k.GREEN, 0.35)
XB = [78, 158, 238, 318]                     # columns of panel b
# (label, exomes used, width of the label in pt)
COLS = [("sibling A", [1], 33), ("both siblings", [1, 2], 49), ("+ patient 2", [3], 42), ("+ patient 3", [4], 42)]
# (database filter, variants needed, counts in the four columns)
COUNTS = [("before", 1, (4670, 3940, 3099, 2654)), ("before", 2, (2863, 2362, 1810, 1525)),
          ("after", 1, (456, 228, 26, 8)), ("after", 2, (31, 9, 1, 1))]
# (kindred, DNA change, protein change, amino acid, kind)
VARIANTS = [(1, "c.454G>A", "p.G152R", 152, "missense"), (1, "c.605G>C", "p.G202A", 202, "missense"),
            (2, "c.403C>T", "p.R135C", 135, "missense"), (2, "c.1036C>T", "p.R346W", 346, "missense"),
            (3, "c.595C>T", "p.R199C", 199, "missense"), (3, "c.611delT", "p.L204PfsX8", 204, "frameshift"),
            (4, "c.605G>A", "p.G202D", 202, "missense"), (4, "c.730C>T", "p.R244W", 244, "missense"),
            (5, "c.56G>A", "p.G19E", 19, "missense"), (5, "c.1036C>T", "p.R346W", 346, "missense"),
            (6, "c.851C>T", "p.T284I", 284, "missense"), (6, "c.1175A>G", "p.D392G", 392, "missense")]
LENGTH = 395


def tag(c, x, y, n):
    """Circled number of an exome, centered on (x, y)."""
    c.circle(x, y, 5.6, fill=k.WHITE, stroke=k.INK, width=k.LW_THIN)
    c.text(x, y + 2.9, str(n), size=k.FS_SMALL, anchor="middle", weight="bold")


def family(c, x, name, children):
    """Two healthy parents and affected children at the offsets given; exome numbers below."""
    y0, y1 = 24.0, 55.0
    with c.group("family"):
        c.text(x, 11, name, anchor="middle")
        kids = [x + dx for dx, _ in children]
        k.pedigree_mating(c, x - 20, x + 20, y0, children=kids, child_y=y1, size=14)
        k.pedigree_symbol(c, x - 20, y0, "M", size=14)
        k.pedigree_symbol(c, x + 20, y0, "F", size=14)
        for xx, (_, n) in zip(kids, children):
            k.pedigree_symbol(c, xx, y1, "U", "affected", size=12)
            arrow(c, [(xx, y1 + 20), (xx, y1 + 9.5)])
            tag(c, xx, y1 + 26.5, n)


def panel_a(c):
    c.panel(2, 11, "a")
    family(c, 80, "family 1", [(-12, 1), (12, 2)])
    family(c, 190, "family 2", [(0, 3)])
    family(c, 300, "family 3", [(0, 4)])
    with c.group("key"):
        k.pedigree_symbol(c, 353, 24, "U", "affected", size=10)
        c.text(362, 27, "affected", size=k.FS_SMALL)
        k.pedigree_symbol(c, 353, 41, "U", size=10)
        c.text(362, 40, "sex not", size=k.FS_SMALL)
        c.text(362, 49, "shown", size=k.FS_SMALL)
        tag(c, 353, 65, 1)
        c.text(362, 68, "exome read", size=k.FS_SMALL)


def panel_b(c):
    top, base = 108.0, 241.0
    lo, hi = math.log10(0.6), math.log10(9000)
    py = lambda v: base - (math.log10(v) - lo) / (hi - lo) * (base - top)
    c.panel(2, 107, "b")
    with c.group("axes"):
        for v in (1, 10, 100, 1000):
            c.line(46, py(v), 338, py(v), stroke=k.LIGHTGRAY, width=k.LW_THIN)
            c.text(41, py(v) + 2.9, f"{v:,}", size=k.FS_SMALL, anchor="end")
        c.line(46, top, 46, base, stroke=k.GRAY, width=k.LW_THIN)
        c.line(46, base, 338, base, stroke=k.GRAY, width=k.LW_THIN)
        c.text(13, (top + base) / 2, "candidate genes", anchor="middle",
               transform=f"rotate(-90 13 {k.num((top + base) / 2)})")
        for x, (name, tags, w) in zip(XB, COLS):
            c.line(x, base, x, base + 3, stroke=k.GRAY, width=k.LW_THIN)
            left = x - (w + 3 + 12.5 * len(tags)) / 2
            c.text(left, base + 14, name, size=k.FS_SMALL)
            for i, n in enumerate(tags):
                tag(c, left + w + 9 + 12.5 * i, base + 11.2, n)
    for when, need, vals in COUNTS:
        after = when == "after"
        line = k.BLUE if after else k.GRAY
        if need == 2:
            fill, edge = (k.BLUE, k.shade(k.BLUE, 0.3)) if after else (k.GRAY, k.GRAY)
        else:
            line = k.LIGHTBLUE if after else k.GRAY
            fill, edge = k.WHITE, k.shade(k.LIGHTBLUE, 0.3) if after else k.GRAY
        with c.group(f"counts-{when}-{need}"):
            p = [(x, py(v)) for x, v in zip(XB, vals)]
            c.path(k.pts(p), stroke=line, width=1.4 if after else k.LW_DATA)
            for (x, y), v in zip(p, vals):
                c.circle(x, y, 3.2, fill=fill, stroke=edge, width=1.1)
                above = need == 1 or v == 1
                c.text(x + (13 if v == 456 else 0), y - 6 if above else y + 11.5, f"{v:,}", size=k.FS_SMALL, anchor="middle",
                       fill=k.INK if after else k.GRAY)
    with c.group("line-labels"):
        c.lines(345, py(4100) - 1, ["before comparison", "with databases"], size=k.FS_SMALL, fill=k.GRAY)
        c.lines(345, py(40), ["after comparison", "with databases"], size=k.FS_SMALL)
        for y, fill, rows in ((py(5.5), k.WHITE, ["one variant in a", "gene is enough"]),
                              (py(0.95), k.INK, ["two variants in a", "gene are needed"])):
            c.circle(349, y - 2.9, 3.2, fill=fill, stroke=k.INK, width=1.1)
            c.lines(357, y, rows, size=k.FS_SMALL)


def panel_c(c):
    x0, w, y = 24.0, 372.0, 318.0
    px = lambda a: x0 + w * a / LENGTH
    c.panel(2, 273, "c")
    with c.group("protein"):
        c.rect(x0, y - 6, w, 12, fill=k.tint(k.GREEN, 0.45), stroke=GREEN_EDGE, width=k.LW, rx=2)
        c.text(x0 - 4, y + 3, "1", size=k.FS_SMALL, anchor="end")
        c.text(x0 + w + 4, y + 3, str(LENGTH), size=k.FS_SMALL)
        c.text(x0, y + 19, "DHODH protein, amino acids", size=k.FS_SMALL)
    uniq = {}
    for _, dna, prot, pos, kind in VARIANTS:
        uniq[dna] = (pos, kind)
    # head positions are spread where variants lie close together; stems point to the true site
    head = {19: px(19), 135: px(135) - 4, 152: px(152) - 1, 199: px(199) - 9, 202: px(202), 204: px(204) + 10,
            244: px(244) + 4, 284: px(284), 346: px(346), 392: px(392)}
    seen = {}
    hatch = c.hatch(EDGE, 45, 2.2, 0.45, k.tint(k.ORANGE, 0.55))
    with c.group("variants"):
        for dna, (pos, kind) in sorted(uniq.items(), key=lambda v: v[1][0]):
            n = seen.get(pos, 0)
            seen[pos] = n + 1
            x, yy = head[pos], 292 - 9.5 * n
            if n == 0:
                c.path(k.pts([(x, yy + 4.2), (x, 302), (px(pos), y - 6)]), stroke=k.INK, width=k.LW_THIN)
            c.circle(x, yy, 4.3, fill=hatch if kind == "frameshift" else k.ORANGE, stroke=EDGE, width=1.0)
        for pos, x in head.items():
            top = 292 - 9.5 * (seen[pos] - 1) - 7.5
            c.text(x, top, str(pos), size=k.FS_SMALL, anchor="middle")
    with c.group("key"):
        c.circle(228, 334, 4.3, fill=k.ORANGE, stroke=EDGE, width=1.0)
        c.text(236, 337, "one amino acid changed", size=k.FS_SMALL)
        c.circle(346, 334, 4.3, fill=hatch, stroke=EDGE, width=1.0)
        c.text(354, 337, "frameshift", size=k.FS_SMALL)


def main():
    h.write("a1-find-gene.csv",
            ["Candidate genes for Miller syndrome, ng2010 (doi:10.1038/ng.499, PMC2847889), Table 1.",
             "after = not in dbSNP129 or HapMap 8. The value 1 in the last two columns is after CDC27 was",
             "removed by hand as a false positive (table footnote)."],
            ["database_comparison", "variants_needed", "sibling_A", "both_siblings", "plus_patient_2",
             "plus_patient_3"], [(w, n, *v) for w, n, v in COUNTS])
    h.write("a1-dhodh.csv",
            ["DHODH variants, ng2010 Table 4. Protein length 395 amino acids, UniProt Q02127."],
            ["kindred", "dna_change", "protein_change", "amino_acid", "kind"], VARIANTS)
    assert len({v[1] for v in VARIANTS}) == 11
    c = k.Canvas(k.FULL, 12 * k.CM)
    panel_a(c)
    panel_b(c)
    panel_c(c)
    c.save("assets/svg/a1-find-gene.svg")


if __name__ == "__main__":
    main()
