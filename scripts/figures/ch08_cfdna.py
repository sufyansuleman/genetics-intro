"""Figure 8.2: DNA from the placenta in the mother's blood, and the value of a positive screening result.

a is a schematic (10% of the pieces from the placenta). b: norton2015, Figure 1 and results. The curves
are calculated from sensitivity and specificity; the points and exact 95% intervals are recomputed here.
"""
import math

import ch06_common as h
import kit as k
from ch08_common import PLACENTA_EDGE, arrow, exact_ci

# counts from norton2015
TP, FP, FN, TN = 38, 9, 0, 15794                  # cell-free DNA, all women
OLD_TP, OLD_POS = 30, 884                         # older screen, all women
SENS, SPEC = TP / (TP + FN), TN / (TN + FP)
N = TP + FP + FN + TN
OLD_SENS = OLD_TP / (TP + FN)
OLD_SPEC = 1 - (OLD_POS - OLD_TP) / (N - TP - FN)
# (name, key, true positives, positives, how common as 1 in x)
POINTS = [("all women", "cfdna-all", TP, TP + FP, round(N / TP)),
          ("under 35 years", "cfdna-under35", 19, 25, 631),
          ("older screen negative", "cfdna-screen-negative", 8, 16, 1870),
          ("older screen, all women", "older-screen-all", OLD_TP, OLD_POS, round(N / TP))]

MOTHER = "#8DA0B3"                                 # gray-blue
MOTHER_CELL, BLOOD = "#E3E9EF", "#FBEDEA"
RED = "#B03A2E"


def ppv(p, sens, spec):
    return p * sens / (p * sens + (1 - p) * (1 - spec))


def piece(c, x, y, angle, placenta, length=9.0):
    a = math.radians(angle)
    dx, dy = math.cos(a) * length / 2, math.sin(a) * length / 2
    if placenta:
        c.line(x - dx, y - dy, x + dx, y + dy, stroke=PLACENTA_EDGE, width=4.0, stroke_linecap="round")
        c.line(x - dx, y - dy, x + dx, y + dy, stroke=k.LIGHTBLUE, width=2.0, stroke_linecap="round")
    else:
        c.line(x - dx, y - dy, x + dx, y + dy, stroke=MOTHER, width=2.0, stroke_linecap="round")


def panel_a(c):
    c.panel(2, 11, "a")
    top, bot = 62.0, 134.0
    r = k.rng(3)
    with c.group("vessel"):
        c.rect(10, top, 405, bot - top, fill=BLOOD)
        for y0, xs in ((bot, range(10, 415, 45)), (top - 11, range(190, 415, 45))):
            for x in xs:
                c.rect(x, y0, 45, 11, fill=MOTHER_CELL, stroke=MOTHER, width=k.LW, rx=5)
                c.ellipse(x + 22.5, y0 + 5.5, 8, 3.4, fill=MOTHER)
    with c.group("placenta"):
        body = [(10, 24), (188, 24), (188, 51), (176, 56), (168, 62), (166, 96), (156, 104), (146, 96), (144, 62),
                (124, 56), (116, 62), (114, 108), (102, 118), (90, 108), (88, 62), (70, 56), (62, 62), (60, 92),
                (49, 100), (38, 92), (36, 62), (10, 56)]
        c.path(k.pts(body, True), stroke=PLACENTA_EDGE, width=1.0, fill=k.tint(k.BLUE, 0.88),
               stroke_linejoin="round")
        for x, y in ((30, 40), (58, 37), (88, 43), (118, 36), (148, 42), (174, 37), (49, 74), (49, 90), (102, 76),
                     (102, 96), (155, 74), (155, 90)):
            c.ellipse(x, y, 7, 5, fill=k.LIGHTBLUE, stroke=PLACENTA_EDGE, width=0.9)
    with c.group("red-cells"):
        for x, y in ((24, 112), (75, 124), (136, 119), (205, 82), (262, 118), (322, 76), (388, 108), (226, 122),
                     (357, 124)):
            c.circle(x, y, 7.5, fill=k.tint(RED, 0.55), stroke=k.tint(RED, 0.3), width=k.LW_THIN)
            c.circle(x, y, 3.2, fill=k.tint(RED, 0.72))
    placental = [(74, 90), (131, 100), (189, 108), (300, 96)]
    mother = [(20, 80), (24, 126), (50, 114), (72, 108), (99, 127), (123, 88), (134, 72), (158, 118), (178, 76),
              (182, 126), (189, 92), (208, 101), (206, 125), (223, 70), (232, 97), (245, 110), (246, 80),
              (258, 95), (268, 72), (281, 106), (284, 124), (287, 81), (305, 119), (310, 70), (322, 103),
              (336, 90), (339, 125), (343, 71), (354, 103), (366, 84), (374, 122), (379, 68), (388, 90),
              (401, 74), (403, 124), (404, 95)]
    assert len(placental) * 10 == len(placental) + len(mother)
    with c.group("dna-from-mother"):
        for x, y in mother:
            piece(c, x, y, r.uniform(0, 180), False)
    with c.group("dna-from-placenta"):
        for x, y in placental:
            piece(c, x, y, r.uniform(-60, 60), True)
    with c.group("labels"):
        c.text(96, 20, "placenta", anchor="middle")
        c.text(412, 46, "blood vessel of the mother", anchor="end")
        piece(c, 208, 17, 0, True)
        c.text(218, 20, "DNA from the placenta", size=k.FS_SMALL)
        piece(c, 208, 30, 0, False)
        c.text(218, 33, "DNA from the mother's own cells", size=k.FS_SMALL)


def counts(c):
    """100 and 105 counted pieces of chromosome 21, five to a column."""
    x0, pitch = 86.0, 11.5
    c.text(x0, 163, "pieces from chromosome 21, counted")
    for row, (name, total, y) in enumerate((("two copies", 100, 170), ("three copies", 105, 195))):
        with c.group(f"count-{total}"):
            c.text(x0 - 6, y + 12, name, size=k.FS_SMALL, anchor="end")
            for i in range(total):
                x = x0 + pitch * (i // 5)
                yy = y + 2 + 4.6 * (i % 5)
                if i < 90:
                    c.line(x + 1.5, yy, x + 8.5, yy, stroke=MOTHER, width=2.0, stroke_linecap="round")
                else:
                    piece(c, x + 5, yy, 0, True, 7)
            c.text(x0 + pitch * 21 + 6, y + 14, str(total), weight="bold")
    x = x0 + pitch * 20
    c.path(k.pts([(x + 1, 191), (x + 1, 188), (x + 10, 188), (x + 10, 191)]), stroke=k.INK, width=k.LW_THIN)
    c.text(x0 + pitch * 21 + 6, 192, "5 more", size=k.FS_SMALL)


def panel_b(c):
    c.panel(2, 232, "b")
    x0, x1, y0, y1 = 48.0, 404.0, 334.0, 234.0
    px = lambda p: x0 + (x1 - x0) * (math.log10(p) + 4) / 2
    py = lambda v: y0 - (y0 - y1) * v
    with c.group("axes"):
        c.line(x0, y1 - 4, x0, y0, stroke=k.GRAY, width=k.LW_THIN)
        c.line(x0, y0, x1, y0, stroke=k.GRAY, width=k.LW_THIN)
        for v in (0, 25, 50, 75, 100):
            c.line(x0 - 3, py(v / 100), x0, py(v / 100), stroke=k.GRAY, width=k.LW_THIN)
            c.text(x0 - 5, py(v / 100) + 3, str(v), size=k.FS_SMALL, anchor="end")
        for i in range(2):
            for m in range(2, 10):
                x = px(m * 10 ** (i - 4))
                c.line(x, y0, x, y0 + 1.8, stroke=k.GRAY, width=k.LW_THIN)
        for p, s in ((1e-4, "1 in 10,000"), (1e-3, "1 in 1,000"), (1e-2, "1 in 100")):
            c.line(px(p), y0, px(p), y0 + 3.5, stroke=k.GRAY, width=k.LW_THIN)
            c.text(px(p), y0 + 13, s, size=k.FS_SMALL, anchor="middle")
        c.text((x0 + x1) / 2, y0 + 27, "how common the condition is", anchor="middle")
        h.ylabel(c, 12, (y0 + y1) / 2, "positive results")
        h.ylabel(c, 23, (y0 + y1) / 2, "that are true (%)")
    grid = [10 ** (-4 + i / 60) for i in range(121)]
    with c.group("curve-cell-free-dna"):
        c.path(k.pts([(px(p), py(ppv(p, SENS, SPEC))) for p in grid]), stroke=k.BLUE, width=1.6)
        c.text(x1, py(0.81), "cell-free DNA", size=k.FS_SMALL, anchor="end", fill=k.shade(k.BLUE, 0.2),
               weight="bold")
    with c.group("curve-older-screen"):
        c.path(k.pts([(px(p), py(ppv(p, OLD_SENS, OLD_SPEC))) for p in grid]), stroke=k.GRAY, width=1.3,
               stroke_dasharray="5 3")
        c.text(px(1 / 140), py(0.16), "older screen", size=k.FS_SMALL, fill=k.GRAY, weight="bold",
               anchor="middle")
    rows = []
    for name, key, x, n, one_in in POINTS:
        v, (lo, hi), X = x / n, exact_ci(x, n), px(1 / one_in)
        rows.append((key, x, n, one_in, f"{100 * v:.1f}", f"{100 * lo:.1f}", f"{100 * hi:.1f}"))
        old = key == "older-screen-all"
        color = k.GRAY if old else k.INK
        with c.group(f"point-{key}"):
            c.line(X, py(lo), X, py(hi), stroke=color, width=k.LW_DATA)
            for e in (lo, hi):
                c.line(X - 3, py(e), X + 3, py(e), stroke=color, width=k.LW_DATA)
            Y = py(v)
            if key == "cfdna-all":
                c.circle(X, Y, 3.5, fill=k.BLUE, stroke=k.INK)
            elif key == "cfdna-under35":
                c.rect(X - 3.2, Y - 3.2, 6.4, 6.4, fill=k.WHITE, stroke=k.INK, width=1.1)
            elif key == "cfdna-screen-negative":
                c.path(k.pts([(X, Y - 4.4), (X + 4, Y + 2.8), (X - 4, Y + 2.8)], True), fill=k.AMBER, stroke=k.INK)
            else:
                c.path(k.pts([(X, Y - 4.2), (X + 4.2, Y), (X, Y + 4.2), (X - 4.2, Y)], True), fill=k.WHITE,
                       stroke=k.INK, width=1.1)
    X = {key: (px(1 / one_in), py(x / n)) for _, key, x, n, one_in in POINTS}
    with c.group("point-labels"):
        ax, ay = X["cfdna-all"]
        c.text(ax - 9, ay - 14, "all women", size=k.FS_SMALL, anchor="end")
        c.leader([(ax - 7, ay - 14), (ax - 3, ay - 3)], dot=False)
        ux, uy = X["cfdna-under35"]
        c.text(ux + 12, uy + 20, "under 35 years", size=k.FS_SMALL)
        c.leader([(ux + 11, uy + 15), (ux + 3, uy + 4)], dot=False)
        sx, sy = X["cfdna-screen-negative"]
        c.text(sx - 14, sy - 17, "older screen negative", size=k.FS_SMALL, anchor="end")
        c.leader([(sx - 12, sy - 17), (sx - 4, sy - 4)], dot=False)
        ox, oy = X["older-screen-all"]
        c.text(ox - 24, oy - 24, "older screen, all women", size=k.FS_SMALL, anchor="end")
        c.leader([(ox - 22, oy - 23), (ox - 5, oy - 3)], dot=False)
    return rows


def main():
    c = k.Canvas(k.FULL, 13 * k.CM)
    panel_a(c)
    counts(c)
    c.line(2, 219, k.FULL - 2, 219, stroke=k.LIGHTGRAY, width=k.LW_THIN)
    rows = panel_b(c)
    c.save("assets/svg/ch08-cfdna.svg")
    h.write("ch08-cfdna-points.csv",
            ["Cell-free DNA and older screen for an extra chromosome 21, norton2015 (doi:10.1056/NEJMoa1407349), "
             "Figure 1 and results. ppv and exact (Clopper-Pearson) 95% interval in percent, recomputed."],
            ["group", "true_positive", "all_positive", "one_in", "ppv", "ci_low", "ci_high"], rows)
    h.write("ch08-cfdna-curves.csv",
            ["Calculated predictive value from sensitivity and specificity (norton2015 counts)."],
            ["test", "sensitivity", "specificity"],
            [("cell-free DNA", f"{SENS:.4f}", f"{SPEC:.5f}"), ("older screen", f"{OLD_SENS:.4f}", f"{OLD_SPEC:.4f}")])
    for r in rows:
        print(r)
    print(f"sens {SENS:.4f} spec {SPEC:.5f} old {OLD_SENS:.4f} {OLD_SPEC:.4f}")
    for p in (100, 417, 631, 1870, 10000):
        print(p, f"{100 * ppv(1 / p, SENS, SPEC):.1f}", f"{100 * ppv(1 / p, OLD_SENS, OLD_SPEC):.1f}")


if __name__ == "__main__":
    main()
