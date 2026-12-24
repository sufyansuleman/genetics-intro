"""Figure 9.3: a, a developing red cell before and after exa-cel; b, hemoglobin after the infusion.

a: schematic. Gene order on chromosome 11 from Chapter 2 (HBG2, HBG1, HBB).
b: FDA advisory committee briefing document BLA125787 (fda.gov/media/173415/download), Studies 121 and 131,
severe sickle cell disease, full analysis set. Baseline means from Table 10 (total Hb 9.1, SD 1.6, n 43; HbF
0.5, SD 0.4, n 43; SE = SD / sqrt(n)). Later means and SE bar lengths digitized from the bitmap inside
Figure 11 (701 x 407 pixels, enlarged 3 times; marker centres), about +-0.1 g/dL; read 2026-12-24.
Patient numbers as printed under Figure 11. No SE is given where n is 1.
"""
import math

import ch09_common as h
import kit as k
from ch04_common import rich

MONTH = [0, 1, 2, 3, 4, 5, 6, 9, 12, 15, 18, 21, 24, 27, 30, 33, 36, 42, 48]
HB = [9.1, 9.6, 11.1, 11.9, 12.4, 12.5, 12.5, 12.9, 13.0, 13.4, 13.3, 13.4, 13.1, 13.4, 13.4, 13.5, 11.1, 13.0, 11.8]
HBF = [0.5, 0.4, 2.7, 4.5, 5.5, 5.6, 5.5, 5.5, 5.6, 5.7, 5.6, 5.5, 5.5, 5.3, 5.3, 5.6, 4.7, 5.4, 5.0]
HB_SE = [0.24, 0.30, 0.24, 0.27, 0.27, 0.30, 0.32, 0.37, 0.30, 0.34, 0.41, 0.44, 0.48, 0.60, 0.95, 1.52, 0.37, "", ""]
HBF_SE = [0.06, 0.29, 0.27, 0.24, 0.27, 0.27, 0.28, 0.30, 0.20, 0.27, 0.29, 0.23, 0.30, 0.44, 0.45, 0.75, 0.28, "", ""]
N_HB = [43, 42, 43, 43, 41, 41, 38, 34, 31, 29, 27, 16, 17, 10, 7, 4, 2, 1, 1]
N_HBF = N_HB[:5] + [40] + N_HB[6:]


def data():
    h.write("ch09-exacel-hb.csv",
            ["FDA briefing document BLA125787: baseline from Table 10, later values digitized from Figure 11"
             " (about +-0.1 g/dL); g/dL, SE; read 2026-12-24"],
            ["month", "total_hb", "total_hb_se", "n_total_hb", "hbf", "hbf_se", "n_hbf"],
            list(zip(MONTH, HB, HB_SE, N_HB, HBF, HBF_SE, N_HBF)))


# ------------------------------------------------------------------ a: the cell
ALPHA, GAMMA, BETA = k.tint(k.GREEN, 0.3), k.tint(k.GREEN, 0.75), k.tint(k.GREEN, 0.52)


def subunit(c, x, y, kind, out=(1, -1), r=5.6):
    c.circle(x, y, r, fill={"α": ALPHA, "γ": GAMMA, "β": BETA}[kind], stroke=h.PROT_EDGE, width=k.LW_THIN)
    c.text(x, y + 2.7, kind, size=k.FS_SMALL, anchor="middle")
    if kind == "β":  # the chain that carries the sickle change
        c.circle(x + out[0] * r * 0.75, y + out[1] * r * 0.75, 2.2, fill=k.ORANGE, stroke=k.INK, width=k.LW_THIN)


def hemoglobin(c, x, y, other):
    with c.group("hbf" if other == "γ" else "hbs"):
        for dx, dy, kind in ((-5.3, -5.3, "α"), (5.3, -5.3, other), (-5.3, 5.3, other), (5.3, 5.3, "α")):
            subunit(c, x + dx, y + dy, kind, (1 if dx > 0 else -1, 1 if dy > 0 else -1))


def dna(c, x1, x2, y):
    with c.group("dna"):
        h.tube(c, f"M{k.num(x1)} {y} L{k.num(x2)} {y}", k.BLUE, 1.8, h.DNA_EDGE)


def gene(c, x, y, w, on):
    fill = k.BLUE if on else k.tint(k.BLUE, 0.7)
    c.rect(x, y - 4.5, w, 9, fill=fill, stroke=h.DNA_EDGE)
    if not on:
        c.rect(x, y - 4.5, w, 9, fill=c.hatch(k.shade(k.BLUE, 0.2), 45, 3.2, 0.45), stroke=h.DNA_EDGE)


def transcribe(c, x, y):
    """Bent arrow at the start of a gene that is read."""
    with c.group("transcription"):
        h.arrow(c, [(x, y - 5), (x, y - 13), (x + 12, y - 13)], curve=False, head=4.5, stroke=k.INK, width=k.LW)


def rna(c, x, y):
    with c.group("rna", transform=f"translate({k.num(x)} {k.num(y)})"):
        h.tube(c, "M0 0 C4 -5 8 5 12 0 C16 -5 20 3 24 -1", k.ORANGE, 1.5, h.RNA_EDGE)


def bcl11a(c, x, y):
    with c.group("bcl11a-protein"):
        c.path(k.pts([(x - 8, y), (x - 4, y - 7), (x + 4, y - 7), (x + 8, y), (x + 4, y + 7), (x - 4, y + 7)], True),
               fill=k.tint(k.GREEN, 0.15), stroke=h.PROT_EDGE)


def gata1(c, x, y):
    with c.group("gata1-protein"):
        c.ellipse(x, y, 10, 7, fill=k.tint(k.GREEN, 0.45), stroke=h.PROT_EDGE)


def cell(c, ox, after):
    X = lambda v: ox + v
    with c.group("cell-after" if after else "cell-before"):
        c.path(k.smooth([(X(3), 110), (X(16), 46), (X(64), 27), (X(140), 26), (X(192), 46), (X(205), 112),
                         (X(192), 196), (X(140), 214), (X(66), 214), (X(16), 196)], closed=True),
               fill="#F7F1EA", stroke=k.shade("#C9A98A", 0.25), width=1.1)
        c.path(k.smooth([(X(10), 92), (X(30), 46), (X(100), 35), (X(176), 46), (X(198), 92), (X(180), 148),
                         (X(104), 162), (X(28), 148)], closed=True),
               fill=k.tint(k.BLUE, 0.93), stroke=k.shade(k.BLUE, 0.2), width=0.9)
        # BCL11A locus
        y = 74
        dna(c, X(24), X(184), y)
        c.rect(X(36), y - 4.5, 34, 9, fill=c.hatch(k.shade(k.BLUE, 0.2), 45, 3.0, 0.6, k.tint(k.BLUE, 0.75)),
               stroke=h.DNA_EDGE)
        gene(c, X(108), y, 58, True)
        rich(c, X(137), y + 15, [("BCL11A", True)], size=k.FS_SMALL, anchor="middle")
        c.text(X(53), y + 15, "enhancer", size=k.FS_SMALL, anchor="middle")
        if after:
            h.changed(c, X(53), y + 2.6, "–", 11)
            c.text(X(53), y - 20, "GATA1 site", size=k.FS_SMALL, anchor="middle")
            c.text(X(53), y - 11, "disrupted", size=k.FS_SMALL, anchor="middle")
            c.text(X(137), y - 14, "little BCL11A protein", size=k.FS_SMALL, anchor="middle")
        else:
            gata1(c, X(53), y - 7)
            c.text(X(53), y - 18, "GATA1", size=k.FS_SMALL, anchor="middle")
            transcribe(c, X(108), y)
            rna(c, X(132), y - 16)
        # globin genes
        y = 130
        dna(c, X(18), X(192), y)
        for gx, name in ((38, "HBG2"), (90, "HBG1"), (150, "HBB")):
            on = after or name == "HBB"
            gene(c, X(gx), y, 30, on)
            rich(c, X(gx + 15), y + 15, [(name, True)], size=k.FS_SMALL, anchor="middle")
            if on:
                transcribe(c, X(gx), y)
                rna(c, X(gx + 9), y - 21)
            if not after and name != "HBB":
                bcl11a(c, X(gx - 7), y - 3)
        if not after:
            c.text(X(78), 103, "BCL11A protein", size=k.FS_SMALL, anchor="middle")
            c.leader([(X(52), 107), (X(32), 121)], stroke=k.INK)
            c.leader([(X(80), 107), (X(83), 120)], stroke=k.INK)
        # hemoglobin in the cytoplasm
        if after:
            for i, (dx, dy, kind) in enumerate(((38, 178, "γ"), (58, 199, "γ"), (86, 176, "β"), (108, 196, "γ"),
                                                (134, 175, "γ"), (151, 199, "β"), (174, 177, "γ"))):
                hemoglobin(c, X(dx), dy, kind)
        else:
            for dx, dy in ((52, 182), (86, 193), (120, 181), (156, 188)):
                hemoglobin(c, X(dx), dy, "β")


def cells(c):
    c.text(106, 16, "before treatment", size=k.FS_LARGE, anchor="middle")
    c.text(322, 16, "after treatment", size=k.FS_LARGE, anchor="middle")
    cell(c, 2, False)
    cell(c, 218, True)
    y = 232
    with c.group("key"):
        hemoglobin(c, 30, y, "γ")
        c.text(46, y + 3, "fetal hemoglobin, two α and two γ chains")
        hemoglobin(c, 222, y, "β")
        c.text(238, y + 3, "sickle hemoglobin, two α and two changed β")


# ------------------------------------------------------------------ b: hemoglobin over time
X0, Y0, TOP = 56.0, 380.0, 266.0
BLUE_F = k.LIGHTBLUE


def px(m):
    return X0 + 8 + (m * 14.0 if m <= 6 else 84.0 + (m - 6) * 6.3)


def py(v):
    return Y0 - (Y0 - TOP) * v / 16.0


def marker(c, x, y, square):
    if square:
        c.rect(x - 2.6, y - 2.6, 5.2, 5.2, fill=BLUE_F, stroke=k.shade(BLUE_F, 0.35), width=k.LW_THIN)
    else:
        c.circle(x, y, 2.9, fill=k.BLUE, stroke=k.shade(k.BLUE, 0.35), width=k.LW_THIN)


def series(c, rows, ses, square):
    color = k.shade(BLUE_F, 0.15) if square else k.BLUE
    with c.group("hbf" if square else "total-hb"):
        for m, v, se in zip(MONTH, rows, ses):
            if se == "":
                continue
            x = px(m)
            c.line(x, py(v - se), x, py(v + se), stroke=color, width=k.LW)
            for yy in (py(v - se), py(v + se)):
                c.line(x - 2.4, yy, x + 2.4, yy, stroke=color, width=k.LW)
        c.path(k.pts([(px(m), py(v)) for m, v in zip(MONTH, rows)]), stroke=color, width=k.LW_DATA)
        for m, v in zip(MONTH, rows):
            marker(c, px(m), py(v), square)


def plot(c):
    h.axes(c, X0, Y0, 416, TOP, px, py, yticks=(0, 4, 8, 12, 16))
    with c.group("x-ticks"):
        for m in MONTH:
            c.line(px(m), Y0, px(m), Y0 + 3, stroke=k.GRAY, width=k.LW_THIN)
            c.text(px(m), Y0 + 12, "BL" if m == 0 else str(m), size=k.FS_SMALL, anchor="middle")
    c.text((px(0) + px(48)) / 2, Y0 + 25, "months after infusion", anchor="middle")
    h.ylabel(c, 26, (Y0 + TOP) / 2, "hemoglobin (g/dL)")
    c.line(px(6), Y0, px(6), TOP, stroke=k.MIDGRAY, width=k.LW_THIN, stroke_dasharray="1.5 2")
    series(c, HB, HB_SE, False)
    series(c, HBF, HBF_SE, True)
    with c.group("legend"):
        for y, square, s in ((py(10.0), False, "total hemoglobin"), (py(7.6), True, "fetal hemoglobin")):
            x = px(30) - 6
            c.line(x, y, x + 18, y, stroke=k.shade(BLUE_F, 0.15) if square else k.BLUE, width=k.LW_DATA)
            marker(c, x + 9, y, square)
            c.text(x + 23, y + 3, s)
    with c.group("patient-numbers"):
        c.text(6, Y0 + 39, "number of patients")
        for y, square, ns in ((Y0 + 51, False, N_HB), (Y0 + 62, True, N_HBF)):
            marker(c, 36, y - 3, square)
            for m, n in zip(MONTH, ns):
                c.text(px(m), y, str(n), size=k.FS_SMALL, anchor="middle")


def main():
    h.args()
    data()
    c = k.Canvas(k.FULL, 448)
    c.panel(3, 16, "a")
    cells(c)
    c.panel(3, 258, "b")
    plot(c)
    c.save("assets/svg/ch09-exacel.svg")


if __name__ == "__main__":
    main()
