"""Figure 3.4: one crossover and its four products; genetic maps of chromosome 1 (Bherer et al. 2017)."""
import csv

import kit as k
from ch03_common import color, kinetochore, paint, rod

with open(k.ROOT / "data/figures/ch03-chr1-map.csv", encoding="utf-8") as f:
    DATA = [(int(r["position_bp"]) / 1e6, float(r["female_cM"]), float(r["male_cM"]))
            for r in csv.DictReader(x for x in f if not x.startswith("#"))]
CEN_MB = 125.0  # GRCh37 centromere of chromosome 1 (UCSC hg19 cytoBand, p arm / q arm boundary)

c = k.Canvas(k.FULL, 11.6 * k.CM)

# ------------------------------------------------------------- a: chromatids
c.panel(2, 11, "a")
W, LEN, CEN = 8.0, 112.0, 36.0
TOP = 24.0
XB = (34.0, 48.0)  # outer and inner chromatid of the mother's chromosome
XA = (68.0, 82.0)  # inner and outer chromatid of the father's chromosome
GENES = (0.56, 0.66, 0.89)  # A and B close together, C beyond the crossover
CROSS = 0.775


def tick(x, y):
    c.rect(x - W / 2, y - 1.2, W, 2.4, fill=k.INK)


def letters(x, y, s, anchor="middle"):
    c.text(x, y + 3, s, italic=True, size=k.FS_LARGE, anchor=anchor)


def piece(points, parent):
    """A part of a chromatid arm along the given center line, width W."""
    left = [(x - W / 2, y) for x, y in points]
    right = [(x + W / 2, y) for x, y in points]
    paint(c, k.pts(left + right[::-1], True), parent, edge=0.01)
    for side in (left, right):
        c.path(k.pts(side), stroke=color(parent), width=1.0, stroke_linejoin="round")


with c.group("copied-pair"):
    rod(c, XB[0], TOP, W, LEN, CEN, "mother")
    rod(c, XA[1], TOP, W, LEN, CEN, "father")
    y0, y1, yb = TOP + (CROSS - 0.085) * LEN, TOP + (CROSS + 0.075) * LEN, TOP + LEN
    for x, par, other, x2 in ((XA[0], "father", "mother", XB[1]), (XB[1], "mother", "father", XA[0])):
        with c.group(f"inner-chromatid-{par}"):
            d = k.chromosome_outline(x, TOP, W, LEN, CEN)
            with c.group(clip_path=c.clip(k.pts([(x - W, TOP - 4), (x + W, TOP - 4), (x + W, y0), (x - W, y0)], True))):
                paint(c, d, par)
            mid = ((x + x2) / 2, (y0 + y1) / 2)
            piece([(x, y0), mid], par)
            # below the crossover the chromatid continues in the other chromosome's material
            piece([mid, (x2, y1), (x2, yb - 3)], other)
            c.path(f"M{k.num(x2 - W / 2)} {k.num(yb - 3.2)} Q{k.num(x2)} {k.num(yb + 3)} {k.num(x2 + W / 2)} {k.num(yb - 3.2)}",
                   fill=k.tint(color(other), 0.6), stroke=color(other), width=1.0)
    for pair, par in ((XB, "mother"), (XA, "father")):
        c.line(pair[0], TOP + CEN, pair[1], TOP + CEN, stroke=k.shade(color(par), 0.2), width=2.2)
        for x in pair:
            kinetochore(c, x, TOP + CEN, W, par)
    for g, up, low in zip(GENES, "ABC", "abc"):
        y = TOP + g * LEN
        for x in ((*XB, *XA) if g < CROSS else (XB[0], XA[1])):
            tick(x, y)
        letters(XB[0] - W / 2 - 3, y, up, "end")
        letters(XA[1] + W / 2 + 3, y, low, "start")
    for x, s in ((XB[1], "c"), (XA[0], "C")):
        tick(x, TOP + GENES[2] * LEN)
c.text(sum(XB) / 2, TOP + LEN + 14, "mother's", anchor="middle", size=k.FS_SMALL)
c.text(sum(XA) / 2, TOP + LEN + 14, "father's", anchor="middle", size=k.FS_SMALL)
c.text(104, TOP + CEN + 3, "centromere", size=k.FS_SMALL)
c.leader([(102, TOP + CEN), (XA[1] + 2, TOP + CEN)])
c.text(104, TOP + CROSS * LEN - 8, "crossover", size=k.FS_SMALL)
c.leader([(102, TOP + CROSS * LEN - 11), (61, TOP + CROSS * LEN - 1)])

# the four products
TP = 186.0
c.path(k.pts([(58, 168), (58, 178)]), stroke=k.GRAY, width=k.LW)
c.path(k.pts([(58, 182), (54.5, 175.5), (61.5, 175.5)], True), stroke="none", fill=k.GRAY)
c.text(68, 178, "after both divisions", size=k.FS_SMALL)
PRODUCTS = [("mother", None, "ABC"), ("mother", "father", "ABc"), ("father", "mother", "abC"), ("father", None, "abc")]
for i, (par, tip, genes) in enumerate(PRODUCTS):
    x = 24 + i * 37
    with c.group(f"product-{genes}"):
        rod(c, x, TP, W, LEN, CEN, par, tip=tip, cross=CROSS)
        kinetochore(c, x, TP + CEN, W, par)
        for g, s in zip(GENES, genes):
            tick(x, TP + g * LEN)
            letters(x + W / 2 + 6, TP + g * LEN, s)
    c.text(x + 3, TP + LEN + 13, "new mix" if tip else "unchanged", anchor="middle", size=k.FS_SMALL)

# ------------------------------------------------------------- b: maps of chromosome 1
c.panel(184, 11, "b")
X0, X1, Y0, Y1 = 224.0, 412.0, 270.0, 30.0
XMAX, YMAX = 250.0, 350.0


def px(mb):
    return X0 + (X1 - X0) * mb / XMAX


def py(cm):
    return Y0 - (Y0 - Y1) * cm / YMAX


with c.group("axes"):
    c.line(X0, Y1 - 4, X0, Y0, stroke=k.GRAY, width=k.LW_THIN)
    c.line(X0, Y0, X1, Y0, stroke=k.GRAY, width=k.LW_THIN)
    for v in range(0, 351, 50):
        c.line(X0 - 3, py(v), X0, py(v), stroke=k.GRAY, width=k.LW_THIN)
        c.text(X0 - 5, py(v) + 3, str(v), anchor="end", size=k.FS_SMALL)
    for mb in (0, 50, 100, 150, 200, 249):
        c.line(px(mb), Y0, px(mb), Y0 + 3, stroke=k.GRAY, width=k.LW_THIN)
        c.text(px(mb), Y0 + 12, str(mb), anchor="middle", size=k.FS_SMALL)
    c.text(197, (Y0 + Y1) / 2, "genetic distance from the left end (cM)", anchor="middle",
           transform=f"rotate(-90 197 {(Y0 + Y1) / 2})")
MOTHER, DAD = k.BLUE, k.shade(k.AMBER, 0.25)
c.path(k.pts([(px(x), py(f)) for x, f, _ in DATA]), stroke=MOTHER, width=1.4, stroke_linejoin="round")
c.path(k.pts([(px(x), py(m)) for x, _, m in DATA]), stroke=DAD, width=1.4, stroke_linejoin="round",
       stroke_dasharray="4 2")
c.text(px(DATA[-1][0]), py(DATA[-1][1]) - 7, f"mothers, {DATA[-1][1]:.0f} cM", anchor="end")
c.text(px(DATA[-1][0]), py(105), f"fathers, {DATA[-1][2]:.0f} cM", anchor="end")
with c.group("ideogram"):
    cy = Y0 + 24
    with c.group("turned", transform=f"translate({k.num(px(0))} {k.num(cy)}) rotate(-90)"):
        c.path(k.chromosome_outline(0, 0, 9, px(249.25) - px(0), px(CEN_MB) - px(0)), fill=k.LIGHTGRAY, stroke=k.GRAY,
               width=k.LW)
c.text(px(CEN_MB), cy + 16, "centromere", size=k.FS_SMALL, anchor="middle")
c.text((X0 + X1) / 2, cy + 30, "position on chromosome 1 (million base pairs)", anchor="middle")
c.save("assets/svg/ch03-crossing-over.svg")
