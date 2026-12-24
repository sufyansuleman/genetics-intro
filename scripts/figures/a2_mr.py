"""Figure A2.5: Mendelian randomization for LDL and HDL cholesterol and heart attack.

a: the three assumptions (diagram). b, c: Voight et al. (2012), Lancet 380:572, Tables 1 and 2, values typed in
below: effect of the modelled allele on cholesterol (mmol/L) and observed change in heart attack risk (%) with
95% CI. The LPA variant (Table 1) is left out because it acts through another particle.
"""
import a2_common as h
import kit as k
from ch02_common import PROT_EDGE

# gene, rsid, effect on LDL, change in risk, low, high
LDL = [("SORT1", "rs646776", 0.20, 16, 12, 19), ("LDLR", "rs6511720", 0.23, 23, 17, 30),
       ("PCSK9", "rs11206510", 0.05, 13, 9, 16), ("APOB", "rs562338", 0.14, 8, 4, 12),
       ("ABCG8", "rs6544713", 0.13, 8, 4, 11), ("HNF1A", "rs7953249", 0.07, 5, 3, 9),
       ("APOE", "rs10402271", 0.12, 4, 1, 7), ("HMGCR", "rs3846663", 0.06, 4, 1, 7),
       ("TIMD4", "rs1501908", 0.06, 3, 0, 6)]
# gene, rsid, effect on HDL, change in risk, low, high, changes only HDL
HDL = [("LPL", "rs17482753", 0.08, -12, -16, -7, False), ("TRIB1", "rs17321515", 0.02, -7, -9, -4, False),
       ("APOA1", "rs6589566", 0.05, -10, -15, -5, False), ("GALNT2", "rs4846914", 0.02, -3, -6, -1, False),
       ("ANGPTL4", "rs2967605", 0.05, -5, -10, -1, False), ("CETP", "rs3764261", 0.10, -4, -7, 0, False),
       ("LIPG", "rs61755018", 0.14, -6, -18, 9, True), ("MLXIPL", "rs17145738", 0.03, -1, -4, 3, False),
       ("ABCA1", "rs3890182", 0.03, -1, -5, 4, False), ("MMAB", "rs2338104", 0.03, 0, -3, 3, True),
       ("TTC39B", "rs471364", 0.03, 0, -5, 5, True), ("LCAT", "rs2271293", 0.03, 4, -1, 8, True),
       ("FADS1", "rs174547", 0.03, 3, -1, 6, False), ("LIPC", "rs1800588", 0.05, 4, 0, 7, False),
       ("HNF4A", "rs16988929", 0.01, 31, 12, 54, True)]
# small sideways shifts (mmol/L) so that variants with equal values stay visible
SHIFT = {"HMGCR": -0.0022, "TIMD4": 0.0022, "MMAB": -0.0028, "TTC39B": 0.0028, "MLXIPL": -0.0014,
         "ABCA1": 0.0017, "FADS1": 0.0025, "LCAT": -0.0015}


# ------------------------------------------------------------- a
def number(c, x, y, n):
    c.circle(x, y, 6, fill=k.WHITE, stroke=k.INK, width=k.LW)
    c.text(x, y + 2.9, str(n), size=k.FS_SMALL, anchor="middle")


def arrow(c, a, b, color=k.INK, dash=None, width=k.LW_DATA):
    dx, dy = b[0] - a[0], b[1] - a[1]
    d = (dx * dx + dy * dy) ** 0.5
    ux, uy = dx / d, dy / d
    base = (b[0] - 6 * ux, b[1] - 6 * uy)
    c.line(*a, *base, stroke=color, width=width, stroke_dasharray=dash)
    c.path(k.pts([b, (base[0] - 2.6 * uy, base[1] + 2.6 * ux), (base[0] + 2.6 * uy, base[1] - 2.6 * ux)], True),
           stroke="none", fill=color)


def cross(c, x, y, r=4):
    c.line(x - r, y - r, x + r, y + r, width=1.6)
    c.line(x - r, y + r, x + r, y - r, width=1.6)


def diagram(c):
    c.panel(3, 11, "a")
    y = 56.0
    with c.group("variant-on-dna"):
        k.dna_helix(c, 16, y, 52, 7, 34, horizontal=True, rungs=False)
        h.diamond(c, 42, y, 4.2, fill=k.ORANGE, stroke=k.INK, width=k.LW)
        c.text(42, y + 22, "variant", anchor="middle")
    with c.group("ldl-particle"):
        c.circle(212, y, 12, fill=k.tint(k.AMBER, 0.55), stroke=k.shade(k.AMBER, 0.35), width=k.LW)
        c.path(k.smooth([(201, y - 3), (207, y - 8), (213, y - 2), (219, y - 6), (223, y - 1)]),
               stroke=PROT_EDGE, width=2.2)
        c.text(212, y + 24, "LDL cholesterol", anchor="middle")
    with c.group("heart"):
        c.path("M374 67 C360 57 358 50 362 45.5 C366 41 372 43 374 48 C376 43 382 41 386 45.5 "
               "C390 50 388 57 374 67 Z", fill=k.LIGHTGRAY, stroke=k.INK, width=k.LW)
        c.text(374, y + 24, "heart attack", anchor="middle")
    with c.group("shared-causes"):
        c.rect(255, 8, 76, 16, fill=k.WHITE, stroke=k.INK, width=k.LW, rx=3)
        c.text(293, 19, "shared causes", size=k.FS_SMALL, anchor="middle")
    arrow(c, (73, y), (196, y))
    number(c, 134, y, 1)
    arrow(c, (228, y), (354, y))
    arrow(c, (272, 24), (224, y - 8), color=k.GRAY, width=k.LW)
    arrow(c, (314, 24), (362, 43), color=k.GRAY, width=k.LW)
    with c.group("forbidden-paths"):
        arrow(c, (254, 13), (56, y - 9), color=k.INK, dash="3.5 2.5", width=k.LW)
        cross(c, 160, 29.8)
        number(c, 176, 27, 2)
        c.path(f"M56 {y + 10} C130 {y + 58} 290 {y + 58} 356 {y + 10}", stroke=k.INK, width=k.LW,
               stroke_dasharray="3.5 2.5")
        c.path(k.pts([(360, y + 7), (351.6, y + 9.4), (355.4, y + 14.6)], True), stroke="none", fill=k.INK)
        cross(c, 195, y + 46)
        number(c, 212, y + 46, 3)


# ------------------------------------------------------------- b and c
TOP, BOTTOM, LOW, HIGH = 136.0, 288.0, -20, 55


def Y(v):
    return BOTTOM - (BOTTOM - TOP) * (v - LOW) / (HIGH - LOW)


def scatter(c, x0, x1, xmax, ticks, rows, label, yaxis):
    X = lambda v: x0 + (x1 - x0) * v / xmax
    h.axes(c, x0, BOTTOM, x1, TOP, X, Y, xticks=ticks, yticks=range(-20, 51, 10) if yaxis else (),
           xfmt=lambda v: f"{v:g}", yfmt=lambda v: str(v).replace("-", "−"))
    if not yaxis:
        for v in range(-20, 51, 10):
            c.line(x0 - 3, Y(v), x0, Y(v), stroke=k.GRAY, width=k.LW_THIN)
    c.line(x0, Y(0), x1, Y(0), stroke=k.GRAY, width=k.LW_THIN, stroke_dasharray="3 2")
    c.text((x0 + x1) / 2, BOTTOM + 24, label, anchor="middle")
    at = {}
    with c.group("variants"):
        for r in sorted(rows, key=lambda r: len(r) > 6 and r[6]):
            gene, x, v, lo, hi = r[0], r[2] + SHIFT.get(r[0], 0), r[3], r[4], r[5]
            filled = len(r) == 6 or r[6]
            h.vbar(c, X(x), Y(lo), Y(hi), color=k.INK, width=k.LW_THIN, cap=1.6)
            c.circle(X(x), Y(v), 2.7, fill=(k.BLUE if len(r) > 6 else k.AMBER) if filled else k.WHITE, stroke=k.INK, width=k.LW_THIN)
            at[gene] = (X(x), Y(v))
    return X, at


def genes(c, X, at, places):
    """Gene names at (value on x, change on y, anchor), with a leader where the name is not beside its point."""
    for gene, (x, v, anchor, lead) in places.items():
        tx, ty = X(x), Y(v)
        c.text(tx, ty, gene, size=k.FS_SMALL, anchor=anchor, italic=True)
        if lead:
            px, py = at[gene]
            start = (tx, ty + 2) if ty < py else (tx, ty - 7.5)
            c.leader([start, (px, py - 3.5 if ty < py else py + 3.5)], dot=False)


def main():
    h.args()
    h.write("a2-mr.csv",
            ["Voight et al. 2012, Tables 1 (LDL) and 2 (HDL); effect of the modelled allele in mmol/L, change in",
             "heart attack risk in percent with 95% CI; read 2026-12-24. LPA (LDL table) is not plotted."],
            ["trait", "gene", "rsid", "effect_mmol_l", "change_pct", "ci_low", "ci_high", "only_this_lipid"],
            [["LDL", *r, ""] for r in LDL] + [["HDL", *r[:6], "yes" if r[6] else "no"] for r in HDL])
    c = k.Canvas(k.FULL, 318)
    diagram(c)
    c.panel(3, 130, "b")
    X, at = scatter(c, 46.0, 222.0, 0.25, (0, 0.05, 0.1, 0.15, 0.2, 0.25), LDL,
                    "effect on LDL cholesterol (mmol/L)", True)
    h.ylabel(c, 12, (TOP + BOTTOM) / 2, "change in heart attack risk (%)")
    with c.group("names-ldl"):
        genes(c, X, at, {"SORT1": (0.208, 13, "start", False), "LDLR": (0.222, 26, "end", False),
                         "PCSK9": (0.05, 22, "middle", True), "APOB": (0.152, 3, "start", True),
                         "ABCG8": (0.128, 19, "middle", True), "HNF1A": (0.082, 14, "middle", True),
                         "APOE": (0.12, -7, "middle", True), "HMGCR": (0.035, -7, "middle", True),
                         "TIMD4": (0.072, -13, "middle", True)})
    c.panel(236, 130, "c")
    X, at = scatter(c, 260.0, 416.0, 0.16, (0, 0.04, 0.08, 0.12, 0.16), HDL,
                    "effect on HDL cholesterol (mmol/L)", False)
    with c.group("names-hdl"):
        genes(c, X, at, {"HNF4A": (0.017, 30, "start", False), "LCAT": (0.047, 22, "middle", True),
                         "MMAB": (0.068, 16, "middle", True), "TTC39B": (0.09, 10, "middle", True),
                         "LIPG": (0.133, -14, "end", False)})
    with c.group("key"):
        x, y = 318.0, 140.0
        c.circle(x, y - 3, 2.7, fill=k.BLUE, stroke=k.INK, width=k.LW_THIN)
        c.text(x + 7, y, "changes only HDL", size=k.FS_SMALL)
        c.circle(x, y + 9, 2.7, fill=k.WHITE, stroke=k.INK, width=k.LW_THIN)
        c.text(x + 7, y + 12, "also changes other fats", size=k.FS_SMALL)
    c.save("assets/svg/a2-mr.svg")


if __name__ == "__main__":
    main()
