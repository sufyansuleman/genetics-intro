"""Figure A2.3: what a polygenic score can and cannot separate.

a: two normal curves with equal spread, their means ln(2.36) SD apart (odds ratio per SD for type 2 diabetes in
European ancestry, Huerta-Chagoya et al. 2026). b: share of BMI variation explained, Smit et al. (2025),
Supplementary Table 7 (PGS_LC and the older PGS_Khera). c: obesity by score, Smit et al. (2025), results.
Group names are those of the study.
"""
import math

import a2_common as h
import kit as k

S7 = ("https://static-content.springer.com/esm/art%3A10.1038%2Fs41591-025-03827-z/MediaObjects/"
      "41591_2025_3827_MOESM3_ESM.xlsx")
OR_SD, CUT = 2.36, 1.645
SHIFT = math.log(OR_SD)
# row label, study, population code in Table S7
ROWS = [("UK Biobank, European-like", "UKB", "EUR"), ("BioMe, European-like", "BioMe", "EUR"),
        ("BioMe, East Asian-like", "BioMe", "EAS"), ("BioMe, South Asian-like", "BioMe", "SAS"),
        ("BioMe, American-like", "BioMe", "AMR"), ("BioMe, African-like", "BioMe", "AFR"),
        ("Uganda, African-like", "Uganda", "AFR")]
# obesity (BMI of 30 or more) in 340,224 UK Biobank participants of European-like ancestry
OBESITY = [("lowest 1% of scores", 1.7), ("all 340,224 people", 24.1), ("highest 1% of scores", 69.5)]


def download(raw):
    import openpyxl
    wb = openpyxl.load_workbook(h.fetch(S7, raw / "smit3.xlsx"), read_only=True)
    ws = wb["T7 Testing"]
    ws.reset_dimensions()
    t = {(r[0], r[4], r[5]): r[1:4] for r in ws.iter_rows(values_only=True) if r[0] in ("PGS_LC", "PGS_Khera")}
    rows = []
    for label, study, pop in ROWS:
        for score in ("PGS_LC", "PGS_Khera"):
            rows.append(["b", label, score, *t[score, study, pop]])
    tail = 1 - h.Phi(CUT - SHIFT)
    rows += [["a", "unaffected above 1.645 SD (%)", "", f"{100 * (1 - h.Phi(CUT)):.1f}", "", ""],
             ["a", "later patients above 1.645 SD (%)", "", f"{100 * tail:.1f}", "", ""],
             ["a", "difference of means (SD)", "", f"{SHIFT:.3f}", "", ""],
             ["a", "area under the ROC curve", "", f"{h.Phi(SHIFT / math.sqrt(2)):.3f}", "", ""]]
    rows += [["c", label, "PGS_LC", v, "", ""] for label, v in OBESITY]
    h.write("a2-prs.csv",
            ["a: calculated from an odds ratio of 2.36 per SD (huertachagoya2026), equal normal curves",
             "b: smit2025 Supplementary Table 7, percent of BMI variation explained with 95% CI",
             "c: smit2025, percent with obesity (BMI 30 or more), UK Biobank; read 2026-12-24"],
            ["panel", "group", "score", "value", "ci_low", "ci_high"], rows)


# ------------------------------------------------------------- a
AX0, AX1, ABASE, AH = 24.0, 416.0, 96.0, 72.0


def XA(v):
    return AX0 + (AX1 - AX0) * (v + 3.8) / 8.6


def YA(v, mean):
    return ABASE - AH * h.phi(v - mean)


def curve_points(mean, lo, hi):
    return [(XA(lo + (hi - lo) * i / 200), YA(lo + (hi - lo) * i / 200, mean)) for i in range(201)]


def panel_a(c):
    c.panel(3, 11, "a")
    for mean, fill, op in ((0.0, k.LIGHTGRAY, 0.55), (SHIFT, k.tint(k.ORANGE, 0.6), 0.45)):
        c.path(k.pts(curve_points(mean, -3.8, 4.8) + [(XA(4.8), ABASE), (XA(-3.8), ABASE)], True), stroke="none",
               fill=fill, fill_opacity=op)
    for mean, fill in ((0.0, k.MIDGRAY), (SHIFT, c.hatch(k.shade(k.ORANGE, 0.15), 45, 3.2, 0.6))):
        c.path(k.pts(curve_points(mean, CUT, 4.8) + [(XA(4.8), ABASE), (XA(CUT), ABASE)], True), stroke="none",
               fill=fill)
    c.path(k.pts(curve_points(0.0, -3.8, 4.8)), stroke=k.GRAY, width=k.LW_DATA)
    c.path(k.pts(curve_points(SHIFT, -3.8, 4.8)), stroke=k.shade(k.ORANGE, 0.1), width=k.LW_DATA,
           stroke_dasharray="5 2")
    c.line(AX0, ABASE, AX1, ABASE, stroke=k.GRAY, width=k.LW_THIN)
    for v in range(-3, 5):
        c.line(XA(v), ABASE, XA(v), ABASE + 3, stroke=k.GRAY, width=k.LW_THIN)
        c.text(XA(v), ABASE + 11.5, str(v).replace("-", "−"), size=k.FS_SMALL, anchor="middle")
    c.text((AX0 + AX1) / 2, ABASE + 23, "polygenic score (standard deviations from the mean of unaffected people)",
           anchor="middle")
    c.line(XA(CUT), ABASE, XA(CUT), 16, stroke=k.INK, width=k.LW, stroke_dasharray="3 2")
    c.text(XA(CUT) + 4, 20, "cut at 1.645", size=k.FS_SMALL)
    c.text(XA(-1.15), YA(-1.15, 0) - 8, "unaffected", size=k.FS_SMALL, anchor="end")
    c.text(XA(SHIFT), YA(SHIFT, SHIFT) - 6, "later patients", size=k.FS_SMALL, anchor="middle")
    c.text(XA(3.0), 58, "above the cut", size=k.FS_SMALL)
    c.text(XA(3.0), 68, "5% of unaffected (gray)", size=k.FS_SMALL)
    c.text(XA(3.0), 78, "22% of patients (hatched)", size=k.FS_SMALL)
    c.leader([(XA(3.0) - 3, 66), (XA(2.15), ABASE - 4)], dot=False)


# ------------------------------------------------------------- b
BX0, BX1 = 156.0, 410.0


def XB(v):
    return BX0 + (BX1 - BX0) * v / 20


def panel_b(c, rows):
    top, pitch = 156.0, 17.0
    c.panel(3, 137, "b")
    t = {(r["group"], r["score"]): [float(r[n]) for n in ("value", "ci_low", "ci_high")]
         for r in rows if r["panel"] == "b"}
    with c.group("key"):
        c.circle(BX0 + 4, 134, 2.8, fill=k.BLUE)
        c.text(BX0 + 11, 137, "newer score", size=k.FS_SMALL)
        c.circle(BX0 + 84, 134, 2.6, fill=k.WHITE, stroke=k.INK, width=k.LW)
        c.text(BX0 + 91, 137, "older score, from 339,224 people", size=k.FS_SMALL)
    bottom = top + pitch * len(ROWS) - 6
    for i, (label, _, _) in enumerate(ROWS):
        y = top + pitch * i
        if i % 2 == 0:
            c.rect(14, y - 8, BX1 - 14, pitch, fill=k.PALE)
        c.text(BX0 - 8, y + 3.5, label, size=k.FS_SMALL, anchor="end")
        for score, dy, color in (("PGS_LC", -3.0, k.BLUE), ("PGS_Khera", 3.6, k.INK)):
            v, lo, hi = t[label, score]
            h.hbar(c, XB(lo), XB(hi), y + dy, color=color, cap=1.8)
            if score == "PGS_LC":
                c.circle(XB(v), y + dy, 2.8, fill=k.BLUE)
            else:
                c.circle(XB(v), y + dy, 2.4, fill=k.WHITE, stroke=k.INK, width=k.LW)
    h.axes(c, BX0, bottom + 3, BX1, top - 9, XB, None, xticks=range(0, 21, 5), xfmt=lambda v: f"{v}%")
    c.text((BX0 + BX1) / 2, bottom + 26, "variation in body mass index explained by the score", anchor="middle")


# ------------------------------------------------------------- c
def panel_c(c):
    top, pitch = 318.0, 15.0
    c.panel(3, 311, "c")
    w = lambda v: (BX1 - BX0 - 26) * v / 100
    for i, (label, v) in enumerate(OBESITY):
        y = top + pitch * i
        c.text(BX0 - 8, y + 8, label, size=k.FS_SMALL, anchor="end")
        c.rect(BX0, y, w(v), 11, fill=k.MIDGRAY if i == 1 else k.BLUE, stroke=k.INK, width=k.LW_THIN)
        c.text(BX0 + w(v) + 4, y + 8.5, f"{v}%", size=k.FS_SMALL)
    bottom = top + pitch * 3
    h.axes(c, BX0, bottom, BX0 + w(100), top - 4, lambda v: BX0 + w(v), None, xticks=range(0, 101, 25),
           xfmt=lambda v: f"{v}%")
    c.text(BX0 + w(50), bottom + 23, "people with obesity", anchor="middle")


def main():
    h.args(download)
    rows = h.read("a2-prs.csv")
    c = k.Canvas(k.FULL, 12 * k.CM + 50)
    panel_a(c)
    panel_b(c, rows)
    panel_c(c)
    c.save("assets/svg/a2-prs.svg")


if __name__ == "__main__":
    main()
