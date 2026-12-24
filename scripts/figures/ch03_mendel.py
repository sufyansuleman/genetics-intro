"""Figure 3.2: Mendel's crosses for seed shape, and the counts from ten single plants.

Counts from Mendel 1866 (English translation, mendelweb.org, read 2026-12-24).
"""
import csv
import math

import kit as k

PLANTS = [(45, 12), (27, 8), (24, 7), (19, 10), (32, 11), (26, 6), (88, 24), (22, 10), (28, 6), (25, 7)]
EXTREMES = [(43, 2), (14, 15)]
with open(k.ROOT / "data/figures/ch03-mendel-plants.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["plant", "round", "wrinkled", "set", "source"])
    w.writerows([(i + 1, r, s, "ten listed plants", "Mendel 1866, Expt. 1") for i, (r, s) in enumerate(PLANTS)])
    w.writerows([("", r, s, "extreme", "Mendel 1866, Expt. 1") for r, s in EXTREMES])

c = k.Canvas(k.FULL, 13.9 * k.CM)
EDGE = "#4A4A4A"


def round_seed(x, y, r=9.0):
    c.circle(x, y, r, fill="#BEBEBE", stroke=EDGE, width=k.LW)
    c.path(f"M{k.num(x - r * 0.62)} {k.num(y - r * 0.1)} C{k.num(x - r * 0.6)} {k.num(y - r * 0.55)} "
           f"{k.num(x - r * 0.3)} {k.num(y - r * 0.7)} {k.num(x)} {k.num(y - r * 0.72)}",
           stroke=k.WHITE, width=1.4, stroke_linecap="round")
    c.ellipse(x + r * 0.2, y + r * 0.62, r * 0.3, r * 0.13, fill="#6E6E6E")  # hilum


def wrinkled_seed(x, y, r=9.0):
    """Shrunken dry pea: smaller dented outline, curved folds, soft shading and a hilum."""
    q = r * 0.93
    at = lambda pts_: [(x + q * a, y + q * b) for a, b in pts_]
    outline = k.smooth(at([(0.02, -0.93), (0.42, -0.9), (0.72, -0.66), (0.78, -0.36), (0.96, -0.04), (0.9, 0.42),
                           (0.62, 0.74), (0.3, 0.8), (0.0, 0.96), (-0.45, 0.88), (-0.76, 0.6), (-0.82, 0.28),
                           (-0.98, -0.08), (-0.86, -0.52), (-0.54, -0.82), (-0.26, -0.82)]), True)
    c.path(outline, fill="#B4B4B4", stroke="none")
    with c.group("seed-shading", clip_path=c.clip(outline)):
        c.ellipse(x + q * 0.35, y + q * 0.45, q * 0.85, q * 0.65, fill="#8E8E8E", fill_opacity=0.35)
        c.ellipse(x - q * 0.35, y - q * 0.42, q * 0.5, q * 0.36, fill=k.WHITE, fill_opacity=0.45)
    for fold in (((-0.8, -0.3), (-0.38, -0.34), (-0.12, -0.6), (0.3, -0.7)),
                 ((0.82, -0.28), (0.42, -0.2), (0.2, 0.08), (0.28, 0.4)),
                 ((-0.82, 0.3), (-0.46, 0.16), (-0.14, 0.2), (0.06, -0.06)),
                 ((0.72, 0.56), (0.42, 0.5), (0.2, 0.62))):
        c.path(k.smooth(at(fold)), stroke="#5E5E5E", width=0.65, stroke_linecap="round")
    c.path(outline, stroke=EDGE, width=k.LW)
    c.ellipse(x - q * 0.08, y + q * 0.66, q * 0.3, q * 0.13, fill="#6E6E6E")  # hilum


def seed(x, y, round_=True, r=9.0):
    (round_seed if round_ else wrinkled_seed)(x, y, r)


def pod(x, y, kinds, r=9.0, step=21.0):
    """Open pea pod centered on (x, y) with seeds; kinds is a string of R (round) and w (wrinkled)."""
    half = step * len(kinds) / 2 + r * 0.6
    with c.group("pea-pod"):
        d = (f"M{k.num(x - half - 7)} {k.num(y - 3)} C{k.num(x - half * 0.6)} {k.num(y - r * 2.1)} "
             f"{k.num(x + half * 0.6)} {k.num(y - r * 2.1)} {k.num(x + half + 7)} {k.num(y - 5)} "
             f"C{k.num(x + half * 0.6)} {k.num(y + r * 2.1)} {k.num(x - half * 0.6)} {k.num(y + r * 2.1)} "
             f"{k.num(x - half - 7)} {k.num(y - 3)} Z")
        c.path(d, fill="#E4E4E4", stroke=EDGE, width=1.0)
        c.path(f"M{k.num(x + half + 7)} {k.num(y - 5)} q6 -2 8 -8", stroke=EDGE, width=1.0, stroke_linecap="round")
        for i, s in enumerate(kinds):
            seed(x + step * (i - (len(kinds) - 1) / 2), y, s == "R", r)


def arrow(x1, y1, x2, y2):
    a = math.atan2(y2 - y1, x2 - x1)
    c.line(x1, y1, x2 - 4 * math.cos(a), y2 - 4 * math.sin(a), stroke=k.GRAY, width=k.LW)
    c.path(k.pts([(x2, y2), (x2 - 6 * math.cos(a - 0.42), y2 - 6 * math.sin(a - 0.42)),
                  (x2 - 6 * math.cos(a + 0.42), y2 - 6 * math.sin(a + 0.42))], True), stroke="none", fill=k.GRAY)


# ------------------------------------------------------------- a: the cross
c.panel(2, 11, "a")
MID = 236.0
with c.group("parents"):
    c.text(16, 27, "parents")
    c.text(16, 37, "(true-breeding)", size=k.FS_SMALL)
    seed(MID - 38, 25)
    seed(MID + 38, 25, False)
    c.text(MID, 29, "×", size=12, anchor="middle")
    c.text(MID - 53, 28, "RR", italic=True, size=k.FS_LARGE, anchor="end")
    c.text(MID + 53, 28, "rr", italic=True, size=k.FS_LARGE)
arrow(MID, 37, MID, 58)
with c.group("first-generation"):
    c.text(16, 74, "first generation")
    seed(MID, 71)
    c.text(MID + 16, 74, "Rr", italic=True, size=k.FS_LARGE)
    c.text(MID - 16, 74, "all round", anchor="end", size=k.FS_SMALL)
arrow(MID, 83, MID, 110)
c.text(MID + 8, 99, "self-pollination", size=k.FS_SMALL)
with c.group("second-generation"):
    c.text(16, 130, "second generation")
    c.text(16, 140, "3 round to 1 wrinkled", size=k.FS_SMALL)
    pod(MID, 128, "RRRw", r=9.0, step=28)
    for i, g in enumerate(("RR", "Rr", "Rr", "rr")):
        c.text(MID + 28 * (i - 1.5), 155, g, italic=True, size=k.FS_LARGE, anchor="middle")
# third generation
x3 = MID - 14
c.path(k.pts([(MID - 49, 160), (MID - 49, 165), (MID + 21, 165), (MID + 21, 160)]), stroke=k.GRAY, width=k.LW_THIN)
c.line(x3, 165, x3, 171, stroke=k.GRAY, width=k.LW_THIN)
arrow(x3 - 4, 171, 170, 191)
arrow(x3 + 4, 171, 306, 191)
with c.group("third-generation"):
    c.text(16, 182, "third generation")
    c.text(16, 192, "565 plants grown from", size=k.FS_SMALL)
    c.text(16, 201.5, "round second-", size=k.FS_SMALL)
    c.text(16, 211, "generation seeds", size=k.FS_SMALL)
    pod(155, 208, "RRRR")
    pod(321, 208, "RRwR")
    c.text(155, 236, "193 plants had only round seeds", anchor="middle")
    c.text(321, 236, "372 plants had both kinds", anchor="middle")

# ------------------------------------------------------------- b: single plants
c.panel(2, 256, "b")
X0, X1, Y0, Y1 = 46.0, 306.0, 362.0, 258.0
XMAX, YMAX = 120, 60


def px(n):
    return X0 + (X1 - X0) * n / XMAX


def py(v):
    return Y0 - (Y0 - Y1) * v / YMAX


def quantile(n, q):
    total = 0.0
    for i in range(n + 1):
        total += math.comb(n, i) * 0.25 ** i * 0.75 ** (n - i)
        if total >= q:
            return i
    return n


ns = range(10, XMAX + 1)
upper = [(px(n), py(100 * quantile(n, 0.975) / n)) for n in ns]
lower = [(px(n), py(100 * quantile(n, 0.025) / n)) for n in ns]
with c.group("binomial-range"):
    c.path(k.pts(upper + lower[::-1], True), stroke="none", fill="#DCDCDC")
with c.group("axes"):
    c.line(X0, Y1 - 3, X0, Y0, stroke=k.GRAY, width=k.LW_THIN)
    c.line(X0, Y0, X1, Y0, stroke=k.GRAY, width=k.LW_THIN)
    for v in range(0, YMAX + 1, 10):
        c.line(X0 - 3, py(v), X0, py(v), stroke=k.GRAY, width=k.LW_THIN)
        c.text(X0 - 5, py(v) + 3, str(v), anchor="end", size=k.FS_SMALL)
    for n in range(0, XMAX + 1, 20):
        c.line(px(n), Y0, px(n), Y0 + 3, stroke=k.GRAY, width=k.LW_THIN)
        c.text(px(n), Y0 + 12, str(n), anchor="middle", size=k.FS_SMALL)
    c.text((X0 + X1) / 2, Y0 + 25, "number of seeds counted on one plant", anchor="middle")
    c.text(16, (Y0 + Y1) / 2, "wrinkled seeds (%)", anchor="middle", transform=f"rotate(-90 16 {(Y0 + Y1) / 2})")
c.line(X0, py(25), X1, py(25), stroke=k.INK, width=k.LW_DATA, stroke_dasharray="4 2.5")
with c.group("plants"):
    for r, s in PLANTS:
        c.circle(px(r + s), py(100 * s / (r + s)), 2.8, fill=k.BLUE)
with c.group("extremes"):
    for (r, s), dx, dy in zip(EXTREMES, (8, 8), (3, 1)):
        x, y = px(r + s), py(100 * s / (r + s))
        c.circle(x, y, 3.0, fill=k.WHITE, stroke=k.BLUE, width=1.3)
        c.text(x + dx, y + dy, f"{r} round, {s} wrinkled", size=k.FS_SMALL)
with c.group("key"):
    c.circle(322, 283, 2.8, fill=k.BLUE)
    c.text(331, 286, "ten listed plants", size=k.FS_SMALL)
    c.circle(322, 298, 3.0, fill=k.WHITE, stroke=k.BLUE, width=1.3)
    c.text(331, 301, "two extreme plants", size=k.FS_SMALL)
    c.line(314, 313, 327, 313, width=k.LW_DATA, stroke_dasharray="4 2.5")
    c.text(331, 316, "25% expected", size=k.FS_SMALL)
    c.rect(315, 324, 12, 9, fill="#DCDCDC")
    c.text(331, 331, "95% of chance", size=k.FS_SMALL)
    c.text(331, 340.5, "results (binomial)", size=k.FS_SMALL)
c.save("assets/svg/ch03-mendel-cross.svg")
