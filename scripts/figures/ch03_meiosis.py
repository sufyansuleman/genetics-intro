"""Figure 3.3: meiosis in sperm and egg with two chromosome pairs, and fertilization (schematic).

Each chromatid is (parent, parent of the exchanged tip or None). Long blue goes with short amber.
"""
import math

import kit as k
from ch03_common import color, kinetochore, rod

W = 3.4
SIZE = {"L": (24.0, 10.0), "S": (14.0, 6.0)}  # length, centromere position
TIP = 0.64
# chromatids
BL, BLx = ("L", "mother", None), ("L", "mother", "father")
AL, ALx = ("L", "father", None), ("L", "father", "mother")
BS, BSx = ("S", "mother", None), ("S", "mother", "father")
AS, ASx = ("S", "father", None), ("S", "father", "mother")

c = k.Canvas(k.FULL, 15.8 * k.CM)


def chromatid(x, y, ct, angle=90):
    """Chromatid centered on (x, y); angle 90 lays it flat with the centromere to the left."""
    size, parent, tip = ct
    length, cen = SIZE[size]
    with c.group(f"chromatid-{size}", transform=f"translate({k.num(x)} {k.num(y)}) rotate({k.num(-angle)})"):
        rod(c, 0, -length / 2, W, length, cen, parent, tip=tip, cross=TIP, edge=0.7)


def centro(x, y, ct):
    """Page position of the centromere of a flat chromatid centered on (x, y)."""
    length, cen = SIZE[ct[0]]
    return x - length / 2 + cen, y


def single(x, y, ct):
    chromatid(x, y, ct)
    kinetochore(c, *centro(x, y, ct), W * 1.5, ct[1])


def copied(x, y, pair):
    """Chromosome of two sister chromatids held together at the centromere."""
    chromatid(x, y - W * 0.62, pair[0])
    chromatid(x, y + W * 0.62, pair[1])
    cx, cy = centro(x, y, pair[0])
    c.circle(cx, cy, 1.9, fill=k.shade(color(pair[0][1]), 0.25))


def membrane(x, y, rx, ry):
    c.ellipse(x, y, rx, ry, fill="#F7F1EA", stroke=k.shade("#C9A98A", 0.25), width=1.0)


def spindle(x, y, ry, targets):
    """Two poles at the top and bottom and fibers to (x, y, side) targets; side -1 is up."""
    for tx, ty, side in targets:
        px, py = x, y + side * ry
        c.path(f"M{k.num(px)} {k.num(py)} Q{k.num((px + tx) / 2 + (tx - px) * 0.25)} {k.num((py + ty) / 2)} "
               f"{k.num(tx)} {k.num(ty)}", stroke=k.MIDGRAY, width=k.LW_THIN)
    for side in (-1, 1):
        c.circle(x, y + side * ry, 2.0, fill=k.GRAY)


def arrow(x1, y1, x2, y2):
    a = math.atan2(y2 - y1, x2 - x1)
    c.line(x1, y1, x2 - 3 * math.cos(a), y2 - 3 * math.sin(a), stroke=k.GRAY, width=k.LW)
    c.path(k.pts([(x2, y2), (x2 - 4.5 * math.cos(a - 0.45), y2 - 4.5 * math.sin(a - 0.45)),
                  (x2 - 4.5 * math.cos(a + 0.45), y2 - 4.5 * math.sin(a + 0.45))], True), stroke="none", fill=k.GRAY)


def four_loose(x, y):
    single(x - 8, y - 9, BL)
    single(x + 9, y - 1, AS)
    single(x - 6, y + 4, AL)
    single(x + 5, y + 13, BS)


def four_copied(x, y):
    copied(x - 5, y - 13, (BL, BL))
    copied(x + 10, y - 2, (AS, AS))
    copied(x - 8, y + 6, (AL, AL))
    copied(x + 4, y + 17, (BS, BS))


def paired(x, y, ry):
    """Metaphase I: homologs one above the other, inner chromatids with exchanged tips."""
    xl, xs = x - 8, x + 14
    spindle(x, y, ry, [(*centro(xl, y - 8, BL), -1), (*centro(xl, y + 8, AL), 1),
                       (*centro(xs, y - 8, AS), -1), (*centro(xs, y + 8, BS), 1)])
    copied(xl, y - 5.2, (BL, BLx))
    copied(xl, y + 5.2, (ALx, AL))
    copied(xs, y - 5.2, (AS, ASx))
    copied(xs, y + 5.2, (BSx, BS))


UP = [(BL, BLx), (AS, ASx)]     # long blue with short amber
DOWN = [(ALx, AL), (BSx, BS)]


def anaphase1(x, y, ry, up_y, down_y):
    xl, xs = x - 8, x + 14
    spindle(x, y, ry, [(*centro(xl, up_y, BL), -1), (*centro(xs, up_y, AS), -1),
                       (*centro(xl, down_y, AL), 1), (*centro(xs, down_y, BS), 1)])
    for (long_, short), yy in ((UP, up_y), (DOWN, down_y)):
        copied(xl, yy, long_)
        copied(xs, yy, short)


def two_copied(x, y, pairs):
    copied(x - 1, y - 6, pairs[0])
    copied(x + 3, y + 6, pairs[1])


def anaphase2(x, y, ry, pairs, gap=9):
    """Sister chromatids pulled apart in one cell."""
    xl, xs = x - 7, x + 13
    ups, downs = (pairs[0][0], pairs[1][0]), (pairs[0][1], pairs[1][1])
    spindle(x, y, ry, [(*centro(xl, y - gap, ups[0]), -1), (*centro(xs, y - gap, ups[1]), -1),
                       (*centro(xl, y + gap, downs[0]), 1), (*centro(xs, y + gap, downs[1]), 1)])
    for side, cts in ((-1, ups), (1, downs)):
        single(xl, y + side * gap, cts[0])
        single(xs, y + side * gap, cts[1])


def contents(x, y, cts):
    single(x - 1, y - 4, cts[0])
    single(x + 1, y + 4, cts[1])


def sperm(x, y, cts):
    c.path(f"M{k.num(x + 14)} {k.num(y)} c6 -6 10 6 16 0 s8 4 11 0", stroke=k.shade("#C9A98A", 0.35), width=1.2,
           stroke_linecap="round")
    membrane(x, y, 15.5, 12)
    contents(x, y, cts)


# the four products: one per sister chromatid
GAMETES = [(BL, AS), (BLx, ASx), (ALx, BSx), (AL, BS)]

# columns
X = [25, 79, 141, 207, 267, 324, 386]
HEAD = ["before", "DNA copied", "pairs line up", "pulled apart", "two cells", "pulled apart"]

# ------------------------------------------------------------- a: sperm
c.panel(2, 11, "a")
for x0, x1, lab in ((114, 293, "meiosis I"), (299, 410, "meiosis II")):
    c.path(k.pts([(x0, 24), (x0, 19), (x1, 19), (x1, 24)]), stroke=k.GRAY, width=k.LW_THIN)
    c.text((x0 + x1) / 2, 14, lab, anchor="middle")
for x, lab in zip(X, HEAD + [None]):
    if lab:
        c.text(x, 36, lab, anchor="middle", size=k.FS_SMALL)
c.text(X[6], 36, "four sperm", anchor="middle", size=k.FS_SMALL)
Y = 112.0
YS = [57, 93, 131, 167]
membrane(X[0], Y, 24, 24)
four_loose(X[0], Y)
membrane(X[1], Y, 26, 28)
four_copied(X[1], Y)
membrane(X[2], Y, 29, 33)
paired(X[2], Y, 31)
membrane(X[3], Y, 29, 46)
anaphase1(X[3], Y, 43, Y - 22, Y + 22)
for yy, pairs in ((74, UP), (150, DOWN)):
    membrane(X[4], yy, 23, 23)
    two_copied(X[4], yy, pairs)
    membrane(X[5], yy, 25, 35)
    anaphase2(X[5], yy, 32, pairs, gap=14)
for yy, g in zip(YS, GAMETES):
    sperm(X[6] - 6, yy, g)
for x0, x1 in ((49.5, 52.5), (105.5, 111.5), (170.5, 177.5)):
    arrow(x0, Y, x1, Y)
for yy in (74, 150):
    s_ = 1 if yy > Y else -1
    arrow(X[3] + 25, Y + s_ * 20, X[4] - 20, yy - s_ * 12)
    arrow(X[4] + 23.5, yy, X[5] - 25.5, yy)
    arrow(X[5] + 23, yy - 12, X[6] - 24, yy - 17)
    arrow(X[5] + 23, yy + 12, X[6] - 24, yy + 17)
c.text(2, 191, "chromosomes per cell", size=k.FS_SMALL)
for x, n in ((X[0], None), (X[1], 4), (X[2], 4), (X[4], 2), (X[6] - 6, 2)):
    if n:
        c.text(x, 201, str(n), anchor="middle", size=k.FS_LARGE)
c.text(X[0], 201, "4", anchor="middle", size=k.FS_LARGE)

# ------------------------------------------------------------- b: egg
c.panel(2, 219, "b")
Y = 282.0


PR = 9.0  # polar bodies: about a third of the egg's diameter (egg radius 25)


def mini(x, y, ct):
    """Simplified chromatid for a polar body."""
    size, parent, tip = ct
    length = 9.0 if size == "L" else 5.5
    for par, x0, x1 in ((parent, 0, TIP if tip else 1), (tip, TIP, 1)):
        if par:
            c.line(x - length / 2 + x0 * length, y, x - length / 2 + x1 * length, y, stroke=color(par), width=1.6)


def polar(x, y, pairs=None, singles=None):
    membrane(x, y, PR, PR)
    if pairs:  # two copied chromosomes
        for yy, (a_, b_) in zip((y - 3.3, y + 3.3), pairs):
            mini(x, yy - 1.0, a_)
            mini(x, yy + 1.0, b_)
            c.circle(x - 1.2, yy, 1.1, fill=k.shade(color(a_[1]), 0.25))
    else:
        for yy, ct in zip((y - 2.5, y + 2.5), singles):
            mini(x, yy, ct)


membrane(X[0], Y, 23, 24)
four_loose(X[0], Y)
membrane(X[1] + 1, Y, 25, 29)
four_copied(X[1], Y)
membrane(X[2], Y, 27, 33)
paired(X[2], Y, 31)
# meiosis I: spindle near the edge of the cell
membrane(X[3], Y, 27, 40)
anaphase1(X[3], Y - 10, 28, Y - 22, Y + 4)
# later steps: the egg cell stays level, the first polar body sits above it
YE = Y + 8
membrane(X[4], YE, 23, 28)
two_copied(X[4], YE, DOWN)
polar(X[4], YE - 39, pairs=UP)
membrane(X[5], YE, 24, 34)
anaphase2(X[5], YE - 10, 23, DOWN, gap=10)
polar(X[5], YE - 46, pairs=UP)
egg = (DOWN[0][1], DOWN[1][1])
membrane(X[6] - 6, YE, 25, 25)
contents(X[6] - 6, YE, egg)
polar(X[6] - 19, YE - 39, pairs=UP)
polar(X[6] + 12, YE - 36, singles=(DOWN[0][0], DOWN[1][0]))
c.text(X[6] - 6, YE + 40, "egg", anchor="middle")
c.text(X[4] - 4, Y - 62, "first polar body", size=k.FS_SMALL, anchor="end")
c.leader([(X[4] - 16, Y - 58), (X[4] - 6, YE - 44)])
c.text(k.FULL - 2, Y - 62, "second polar body", size=k.FS_SMALL, anchor="end")
c.leader([(X[6] + 15, Y - 58), (X[6] + 13, YE - 44)])
for x0, x1 in ((48.5, 53.5), (106.5, 113.5), (168.5, 179.5)):
    arrow(x0, Y, x1, Y)
arrow(X[3] + 27.5, YE, X[4] - 23.5, YE)
arrow(X[3] + 24, Y - 24, X[4] - 10.5, YE - 39)
arrow(X[4] + 23.5, YE, X[5] - 24.5, YE)
arrow(X[5] + 24.5, YE, X[6] - 31.5, YE)
# time bar
with c.group("time-bar"):
    TY = 348.0
    for x0, x1, dash in ((2, 148, None), (152, 194, "3 2"), (198, 292, None), (296, 412, None)):
        c.line(x0, TY, x1, TY, stroke=k.INK, width=1.4, stroke_dasharray=dash)
        for xx in (x0, x1):
            c.line(xx, TY - 3, xx, TY + 3, width=k.LW)
    c.text(75, TY + 13, "before birth", anchor="middle", size=k.FS_SMALL)
    c.lines(173, TY + 13, ["pause of 11", "to 50 years"], anchor="middle", size=k.FS_SMALL)
    c.text(245, TY + 13, "around ovulation", anchor="middle", size=k.FS_SMALL)
    c.text(354, TY + 13, "when a sperm enters", anchor="middle", size=k.FS_SMALL)

# ------------------------------------------------------------- c: fertilization
c.panel(2, 381, "c")
Y = 412.0
membrane(112, Y, 30, 30)
contents(112, Y, egg)
c.text(72, Y + 3, "egg", anchor="end")
c.text(156, Y + 4, "+", size=14, anchor="middle")
sperm(186, Y, GAMETES[0])
c.text(208, Y + 20, "sperm", anchor="middle")
arrow(238, Y, 270, Y)
membrane(310, Y, 31, 31)
single(309, Y - 14, egg[0])
single(311, Y - 5, GAMETES[0][0])
single(309, Y + 6, egg[1])
single(311, Y + 15, GAMETES[0][1])
c.lines(348, Y - 3, ["first cell of the child", "4 chromosomes,", "two pairs"], size=k.FS_SMALL)
c.save("assets/svg/ch03-meiosis.svg")
