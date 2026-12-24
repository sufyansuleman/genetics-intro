"""Figure A1 variant ladder: variant sizes from 1 to 46.7 million letters, and one stretch gained or lost.

Sizes: HBB c.20A>T and CFTR F508del (by definition 1 and 3 letters); HTT 20 to 45 repeats of 3
letters (an example); FMR1 more than 200 repeats (gr_fmr1); CDH3 1.8 kb (saeidian2019); PMP22 about
1.5 million (chance1993); 22q11.2 2.54 million (gr_22q); chromosome 21 46,709,983 (Ensembl GRCh38).
The method bars are rough, schematic ranges, with the names used in Chapter 8. Microarray: 400 kb or
more (miller2010). Karyotype: about 5 to 10 million and more (doi:10.3390/genes13122246); the 22q11.2
deletion is not seen on G-banded chromosomes (gr_22q).
"""
import csv
import math

import kit as k
from ch04_common import head, rich
from ch08_common import EDGE

VARIANTS = [  # id, letters, label rows (pieces)
    ("hbb", 1, [[("HBB", True)], [("c.20A>T", False)], [("1 letter", False)]]),
    ("cftr", 3, [[("CFTR", True)], [("F508del", False)], [("3 letters", False)]]),
    ("htt", 75, [[("HTT", True), (" repeat", False)], [("20 to 45", False)], [("+75 letters", False)]]),
    ("fmr1", 600, [[("FMR1", True), (" repeat", False)], [("over 200", False)], [("600+ letters", False)]]),
    ("cdh3", 1800, [[("CDH3", True)], [("deletion", False)], [("1,800 letters", False)]]),
    ("pmp22", 1.5e6, [[("PMP22", True)], [("duplication", False)], [("1.5 million", False)]]),
    ("22q", 2.54e6, [[("22q11.2", False)], [("deletion", False)], [("2.54 million", False)]]),
    ("chr21", 46709983, [[("chromosome 21", False)], [("extra copy", False)], [("46.7 million", False)]]),
]
# method, [(from, to, level)], level 2 usually found, 1 sometimes
METHODS = [
    ("exome", [(1, 50, 2), (1000, 1e8, 1)]),
    ("genome, short reads", [(1, 50, 2), (50, 1000, 1), (1000, 1e8, 2)]),
    ("repeat test", [(20, 3000, 2)]),
    ("microarray", [(4e5, 1e8, 2)]),
    ("karyotype", [(5e6, 1e7, 1), (1e7, 1e8, 2)]),
]
X0, X1, AXIS = 98.0, 412.0, 102.0
COL = [29 + 52.6 * i for i in range(8)]
CHR = k.tint(k.MIDGRAY, 0.55)


def px(v):
    return X0 + (X1 - X0) * math.log10(v) / 8


def box(c, x, y, w, h, fill, stroke=EDGE, **a):
    c.rect(x, y, w, h, fill=fill, stroke=stroke, width=0.7, **a)


def capsule(c, x, y, w, h, cen, fill=CHR):
    """Vertical chromosome with a waist at y + cen."""
    r, cy, q = w / 2, y + cen, w * 0.24
    n = k.num
    d = (f"M{n(x - r)} {n(y + r)} A{n(r)} {n(r)} 0 0 1 {n(x + r)} {n(y + r)} "
         f"L{n(x + r)} {n(cy - 3)} L{n(x + r - q)} {n(cy)} L{n(x + r)} {n(cy + 3)} "
         f"L{n(x + r)} {n(y + h - r)} A{n(r)} {n(r)} 0 0 1 {n(x - r)} {n(y + h - r)} "
         f"L{n(x - r)} {n(cy + 3)} L{n(x - r + q)} {n(cy)} L{n(x - r)} {n(cy - 3)} Z")
    c.path(d, fill=fill, width=k.LW_THIN)


def icon(c, key, x, y):
    """Small drawing of one variant, centered at (x, y)."""
    if key == "hbb":
        for dx, base, fill in ((-17, "A", k.WHITE), (6, "T", k.tint(k.ORANGE, 0.45))):
            box(c, x + dx, y - 6, 11, 12, fill, EDGE if base == "T" else k.INK)
            c.text(x + dx + 5.5, y + 3, base, size=k.FS, anchor="middle", weight="bold")
        head(c, (x + 4, y), (x - 4, y), 3.5)
    elif key == "cftr":
        for i, base in enumerate("CTT"):
            box(c, x - 16.5 + 11 * i, y - 6, 11, 12, k.WHITE, EDGE, stroke_dasharray="2 1.5")
            c.text(x - 11 + 11 * i, y + 3, base, size=k.FS_SMALL, anchor="middle")
    elif key == "htt":
        for row, count in ((-7, 4), (3, 9)):
            for i in range(count):
                box(c, x - 22 + 5 * i, y + row, 4, 6, k.tint(k.ORANGE, 0.2))
    elif key == "fmr1":
        for row in range(3):
            for i in range(9):
                box(c, x - 22 + 5 * i, y - 10 + 7.5 * row, 4, 5.5, k.tint(k.ORANGE, 0.2))
    elif key == "cdh3":
        c.line(x - 22, y, x - 9, y, stroke=k.GRAY, width=1.5)
        c.line(x + 9, y, x + 22, y, stroke=k.GRAY, width=1.5)
        box(c, x - 9, y - 5, 18, 10, k.WHITE, EDGE, stroke_dasharray="2 1.5")
        for dx in (-20, 11):
            box(c, x + dx, y - 5, 9, 10, k.BLUE, k.shade(k.BLUE, 0.4))
    elif key == "pmp22":
        c.line(x - 22, y, x + 22, y, stroke=k.GRAY, width=1.5)
        box(c, x - 13, y - 5, 12, 10, k.BLUE, k.shade(k.BLUE, 0.4))
        box(c, x + 1, y - 5, 12, 10, k.ORANGE)
    elif key == "22q":
        capsule(c, x - 6, y - 13, 8, 26, 8)
        capsule(c, x + 6, y - 13, 8, 26, 8)
        box(c, x + 2, y - 2.5, 8, 4, k.WHITE, EDGE, stroke_dasharray="2 1.2")
    else:
        for i in range(3):
            capsule(c, x - 11 + 11 * i, y - 12, 7, 24, 7, k.ORANGE if i == 2 else CHR)


def panel_a(c):
    c.panel(2, 11, "a")
    for (key, v, rows), cx in zip(VARIANTS, COL):
        with c.group(key):
            icon(c, key, cx, 27)
            for i, row in enumerate(rows):
                rich(c, cx, 51 + 9.6 * i, row if not (key == "chr21" and i == 0) else [("chr. 21", False)],
                     size=k.FS_SMALL, anchor="middle")
            c.leader([(cx, 75), (px(v), AXIS - 5)], dot=False)
    with c.group("axis"):
        c.line(X0, AXIS, X1, AXIS, stroke=k.GRAY, width=k.LW_THIN)
        ticks = (["1"], ["10"], ["100"], ["1,000"], ["10,000"], ["100,000"], ["1", "million"],
                 ["10", "million"], ["100", "million"])
        for e, rows in enumerate(ticks):
            x = px(10 ** e)
            c.line(x, AXIS, x, AXIS + 3, stroke=k.GRAY, width=k.LW_THIN)
            c.lines(x, AXIS + 15, rows, size=k.FS_SMALL, leading=1.1, anchor="middle")
        c.text(8, AXIS + 15, "size in DNA letters", size=k.FS_SMALL)
    with c.group("variant-marks"):
        for _, v, _ in VARIANTS:
            x = px(v)
            c.path(k.pts([(x, AXIS - 6), (x + 3.6, AXIS), (x, AXIS + 6), (x - 3.6, AXIS)], True),
                   fill=k.ORANGE, stroke=EDGE, width=0.8)


def bar(c, a, b, y, level):
    fill = k.GRAY if level == 2 else c.hatch(k.GRAY, 45, 2.6, 0.55, k.WHITE)
    c.rect(a, y - 3.5, b - a, 7, fill=fill, stroke=k.GRAY, width=k.LW_THIN)


def methods(c):
    with c.group("methods"):
        for i, (name, spans) in enumerate(METHODS):
            y = 141 + 11.3 * i
            c.text(8, y + 3, "repeat test, repeats only" if name == "repeat test" else name, size=k.FS_SMALL)
            c.line(X0, y, X1, y, stroke=k.LIGHTGRAY, width=k.LW_THIN)
            for a, b, level in spans:
                bar(c, px(a), px(b), y, level)
        bar(c, 230, 246, 198, 2)
        c.text(250, 201, "usually found", size=k.FS_SMALL)
        bar(c, 322, 338, 198, 1)
        c.text(342, 201, "sometimes found", size=k.FS_SMALL)


def chrom17(c, x, copies):
    """Chromosome 17 with 0, 1 or 2 copies of the stretch with PMP22 on its short arm."""
    y, w = 224.0, 10.0
    capsule(c, x, y + (4 if copies == 0 else 0), w, 44 + {0: -4, 1: 0, 2: 5}[copies], {0: 11, 1: 15, 2: 20}[copies])
    if copies == 0:
        box(c, x - w / 2 - 2, y + 7.5, w + 4, 2.2, k.ORANGE)
        return
    box(c, x - w / 2, y + 6, w, 5, k.BLUE, k.shade(k.BLUE, 0.4))
    if copies == 2:
        box(c, x - w / 2, y + 11.8, w, 5, k.ORANGE)


def panel_b(c):
    c.line(2, 208, k.FULL - 2, 208, stroke=k.LIGHTGRAY, width=k.LW_THIN)
    c.panel(2, 221, "b")
    box(c, 34, 213.5, 12, 7, k.BLUE, k.shade(k.BLUE, 0.4))
    rich(c, 50, 220, [("stretch with ", False), ("PMP22", True), (", on chromosome 17", False)], size=k.FS_SMALL)
    cases = (("1 copy", 0, ["pressure palsies", "(HNPP)"]),
             ("2 copies", 1, ["typical"]),
             ("3 copies", 2, ["Charcot-Marie-", "Tooth type 1A"]))
    for i, (count, n, cond) in enumerate(cases):
        x = 42 + 80 * i
        with c.group(f"pair-{i + 1}"):
            chrom17(c, x - 9, 1)
            chrom17(c, x + 9, n)
            c.text(x, 283, count, size=k.FS_SMALL, anchor="middle", weight="bold")
            c.lines(x, 294, cond, size=k.FS_SMALL, anchor="middle")


def repeat(c, x, y):
    c.rect(x, y - 4, 9, 8, fill=c.hatch(k.INK, 45, 2.4, 0.4, k.WHITE), stroke=k.INK, width=k.LW_THIN)


def gene(c, x, y):
    box(c, x, y - 4, 16, 8, k.BLUE, k.shade(k.BLUE, 0.4))


def inset(c):
    with c.group("unequal-crossover"):
        c.line(262, 214, 262, 308, stroke=k.LIGHTGRAY, width=k.LW_THIN)
        c.text(270, 221, "unequal crossover between repeats", size=k.FS_SMALL, weight="bold")
        t, b = 235.0, 249.0
        c.line(272, t, 396, t, width=1.2)
        c.line(292, b, 418, b, stroke=k.GRAY, width=1.2)
        repeat(c, 297, t)
        gene(c, 312, t)
        repeat(c, 334, t)
        repeat(c, 334, b)
        gene(c, 349, b)
        repeat(c, 371, b)
        for y0, y1 in ((t, b), (b, t)):
            c.line(335, y0, 342, y1, width=1.2)
        head(c, (338.5, 267), (338.5, 256), 4)
        y = 278.0
        c.line(272, y, 366, y, width=1.2)
        repeat(c, 277, y)
        gene(c, 290, y)
        repeat(c, 310, y)
        gene(c, 323, y)
        repeat(c, 343, y)
        c.text(372, y + 3, "duplication", size=k.FS_SMALL)
        y = 298.0
        c.line(272, y, 366, y, width=1.2)
        repeat(c, 310, y)
        c.text(372, y + 3, "deletion", size=k.FS_SMALL)


def write_csv():
    with open(k.ROOT / "data/figures/a1-variant-ladder.csv", "w", encoding="utf-8", newline="") as f:
        f.write("# Variant sizes in DNA letters and rough, schematic method ranges. Sources in "
                "scripts/figures/a1_variant_ladder.py.\n# level 2 usually found, 1 sometimes found\n")
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["kind", "name", "letters_from", "letters_to", "level"])
        for key, v, _ in VARIANTS:
            w.writerow(["variant", key, int(v), int(v), ""])
        for name, spans in METHODS:
            for a, b, level in spans:
                w.writerow(["method", name, int(a), int(b), level])


def main():
    write_csv()
    c = k.Canvas(k.FULL, 11 * k.CM)
    panel_a(c)
    methods(c)
    panel_b(c)
    inset(c)
    c.save("assets/svg/a1-variant-ladder.svg")


if __name__ == "__main__":
    main()
