"""Figure 8.1: what each way of reading DNA can find, and how often the cause is found.

a is a schematic. The gene is HBB to scale (NM_000518.5 and NG_059281.1); the surroundings are not to
scale. The marks summarize the limits given in Table 8.2 of the chapter plan (wojcik2024, steyaert2025,
miller2010) and are a typical judgment, not a measurement. b: clark2018, abstract.
"""
import ch06_common as h
import kit as k
from ch04_common import rich
from ch08_common import EDGE

GX, GW, BP = 130.0, 140.0, 1608
EXONS = [(0, 142), (272, 495), (1345, 1608)]
EX = [(GX + GW * a / BP, GX + GW * b / BP) for a, b in EXONS]
X0, X1 = 86.0, 330.0                  # surroundings shown
YG = 60.0                             # the DNA
BREAK = 104.0                         # exchange point
REP = (279.0, 311.0)                  # grown repeat
MARKS = [345 + 16 * i for i in range(5)]
ROWS = [126, 148, 170, 192, 214]
# found (2), sometimes (1), missed (0) for variants 1 to 5
FOUND = {"Sanger": (2, 0, 0, 0, 0), "exome": (2, 0, 0, 1, 0), "short": (2, 2, 1, 2, 1),
         "long": (2, 2, 2, 2, 2), "microarray": (0, 0, 0, 2, 0)}
YIELD = [("microarray", 10, 8, 12), ("exome", 36, 33, 40), ("genome", 41, 34, 48)]


def num_tag(c, x, y, n):
    c.circle(x, y - 2.9, 5.6, fill=k.WHITE, stroke=k.INK, width=k.LW_THIN)
    c.text(x, y, str(n), size=k.FS_SMALL, anchor="middle", weight="bold")


def variants(c):
    with c.group("dna"):
        c.line(X0, YG, X1, YG, stroke=k.GRAY, width=1.6)
        for a, b in EX:
            c.rect(a, YG - 7, b - a, 14, fill=k.BLUE, stroke=k.shade(k.BLUE, 0.35), width=k.LW_THIN)
        rich(c, 8, YG - 2, [("HBB", True), (" gene and", False)], size=k.FS_SMALL)
        c.text(8, YG + 8, "its surroundings", size=k.FS_SMALL)
    with c.group("variant-exon-letter"):
        x = (EX[1][0] + EX[1][1]) / 2
        c.rect(x - 1.8, YG - 9, 3.6, 18, fill=k.ORANGE, stroke=EDGE, width=0.8)
        num_tag(c, 112, 25, 1)
        c.lines(121, 25, ["one letter", "in an exon"], size=k.FS_SMALL)
        c.leader([(150, 37), (x, YG - 10)])
    with c.group("variant-intron-letter"):
        x = EX[1][1] + 0.45 * (EX[2][0] - EX[1][1])
        c.rect(x - 1.8, YG - 9, 3.6, 18, fill=k.ORANGE, stroke=EDGE, width=0.8)
        num_tag(c, 190, 25, 2)
        c.lines(199, 25, ["one letter deep", "in an intron"], size=k.FS_SMALL)
        c.leader([(212, 37), (x, YG - 10)])
    with c.group("variant-repeat"):
        for i in range(6):
            c.rect(REP[0] + i * 5.4, YG - 5, 4.6, 10, fill=k.ORANGE, stroke=EDGE, width=0.8)
        num_tag(c, 290, 25, 3)
        c.lines(299, 25, ["a repeat that", "has grown"], size=k.FS_SMALL)
        c.leader([(299, 37), (295, YG - 6)])
    with c.group("variant-exchange"):
        # the piece left of the break comes from another chromosome
        c.rect(X0, YG - 3, BREAK - X0, 6, fill=k.ORANGE, stroke=EDGE, width=0.8)
        c.path(f"M{BREAK} {YG - 9} l3.5 6 l-7 6 l3.5 6", stroke=k.INK, width=1.0)
        num_tag(c, 22, 14, 5)
        c.lines(31, 14, ["two chromosome", "arms exchanged"], size=k.FS_SMALL)
        c.leader([(70, 27), (93, YG - 4)])
    with c.group("variant-loss"):
        y = YG + 15
        c.rect(112, y - 2.5, 164, 5, fill=k.ORANGE, stroke=EDGE, width=0.8)
        for x in (112, 276):
            c.line(x, y - 6, x, y + 6, stroke=EDGE, width=1.0)
        num_tag(c, 119, y + 17, 4)
        c.text(128, y + 17, "a lost stretch with the whole gene", size=k.FS_SMALL)


def read_bar(c, a, b, y, h_=5.0):
    c.rect(a, y - h_ / 2, b - a, h_, fill=k.MIDGRAY, stroke=k.GRAY, width=k.LW_THIN)


def tracks(c):
    y_s, y_e, y_sr, y_l, y_m = ROWS
    for y, rows in zip(ROWS, (["Sanger"], ["exome"], ["genome,", "short reads"], ["genome,", "long reads"],
                              ["microarray"])):
        c.lines(8, y + 3 - 4.7 * (len(rows) - 1), rows, size=k.FS_SMALL)
    for y in ROWS[:-1]:
        c.line(8, y + 11, k.FULL - 6, y + 11, stroke=k.LIGHTGRAY, width=k.LW_THIN)
    with c.group("track-sanger"):
        c.line(X0, y_s, X1, y_s, stroke=k.LIGHTGRAY, width=k.LW_THIN)
        read_bar(c, EX[1][0] - 3, EX[1][1] + 3, y_s, 8)
    with c.group("track-exome"):
        c.line(X0, y_e, X1, y_e, stroke=k.LIGHTGRAY, width=k.LW_THIN)
        for a, b in EX:
            read_bar(c, a - 2.5, b + 2.5, y_e, 8)
    with c.group("track-short-reads"):
        for row, off in enumerate((0, 7, 3.5)):
            x = X0 + off
            while x < X1 - 5:
                b = min(x + 11, X1)
                if b < REP[0] - 1 or x > REP[1] + 1:
                    read_bar(c, x, b, y_sr - 6 + 6 * row, 3.2)
                x += 14
    with c.group("track-long-reads"):
        for row, spans in enumerate((((X0, 184), (192, X1)), ((X0 + 8, 132), (140, 262), (270, X1 - 2)),
                                     ((110, 236), (246, X1)))):
            for a, b in spans:
                read_bar(c, a, b, y_l - 6 + 6 * row, 3.2)
    with c.group("track-microarray"):
        c.line(X0, y_m, X1, y_m, stroke=k.LIGHTGRAY, width=k.LW_THIN)
        x = X0 + 4
        while x < X1:
            c.circle(x, y_m, 2.4, fill=k.MIDGRAY, stroke=k.GRAY, width=k.LW_THIN)
            x += 13


def mark(c, x, y, v, r=4.6):
    if v == 2:
        c.circle(x, y, r, fill=k.INK, stroke=k.INK)
    else:
        c.circle(x, y, r, fill=k.WHITE, stroke=k.INK)
        if v == 1:
            c.path(f"M{k.num(x)} {k.num(y - r)} A{r} {r} 0 0 0 {k.num(x)} {k.num(y + r)} Z", stroke=k.INK, fill=k.INK)


def marks(c):
    with c.group("marks"):
        c.text(MARKS[2], 97, "variant", size=k.FS_SMALL, anchor="middle")
        for i, x in enumerate(MARKS):
            num_tag(c, x, 111, i + 1)
        for y, key in zip(ROWS, FOUND):
            for x, v in zip(MARKS, FOUND[key]):
                mark(c, x, y, v)
    with c.group("mark-key"):
        for x, v, s in ((236, 2, "found"), (298, 1, "sometimes"), (372, 0, "missed")):
            mark(c, x, 236, v)
            c.text(x + 8, 239, s, size=k.FS_SMALL)


def yields(c):
    x0, x1 = 86.0, 370.0
    px = lambda v: x0 + (x1 - x0) * v / 50
    base = 307.0
    c.panel(2, 254, "b")
    with c.group("axes"):
        c.line(x0, base, x1, base, stroke=k.GRAY, width=k.LW_THIN)
        for v in range(0, 51, 10):
            c.line(px(v), base, px(v), base + 3, stroke=k.GRAY, width=k.LW_THIN)
            c.text(px(v), base + 12, str(v), size=k.FS_SMALL, anchor="middle")
        c.text((x0 + x1) / 2, base + 27, "children in whom the cause was found (%)", anchor="middle")
    with c.group("yield"):
        for i, (name, v, lo, hi) in enumerate(YIELD):
            y = 263 + 16 * i
            c.text(x0 - 7, y + 3, name, size=k.FS_SMALL, anchor="end")
            c.line(px(lo), y, px(hi), y, stroke=k.INK, width=k.LW_DATA)
            for e in (lo, hi):
                c.line(px(e), y - 3, px(e), y + 3, stroke=k.INK, width=k.LW_DATA)
            c.circle(px(v), y, 3.2, fill=k.BLUE, stroke=k.shade(k.BLUE, 0.4), width=k.LW_THIN)
            c.text(px(hi) + 6, y + 3, f"{v}", size=k.FS_SMALL)


def main():
    h.write("ch08-yield.csv",
            ["Diagnostic yield in children with suspected genetic disease, clark2018, abstract "
             "(doi:10.1038/s41525-018-0053-8). Different studies tested different children."],
            ["test", "yield_percent", "ci_low", "ci_high"], YIELD)
    h.write("ch08-methods-marks.csv",
            ["Schematic judgment for Figure 8.1a, from Table 8.2 of docs/upgrade/ch08.md. 2 found, 1 sometimes, 0 missed."],
            ["method", "exon_letter", "deep_intron_letter", "grown_repeat", "lost_gene", "exchanged_arms"],
            [(m, *v) for m, v in FOUND.items()])
    c = k.Canvas(k.FULL, 12 * k.CM)
    c.panel(2, 11, "a")
    with c.group("shift", transform="translate(0 2)"):
        variants(c)
    tracks(c)
    marks(c)
    c.line(2, 245, k.FULL - 2, 245, stroke=k.LIGHTGRAY, width=k.LW_THIN)
    yields(c)
    c.save("assets/svg/ch08-methods.svg")


if __name__ == "__main__":
    main()
