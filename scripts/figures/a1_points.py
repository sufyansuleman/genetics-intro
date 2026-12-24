"""Figure A1.2: a variant classified with points.

a: the evidence for MYH7 p.Arg663His (ClinGen Evidence Repository CA011552, published 2026-06-04: PS4,
PP1_Strong, PM1, PM2) on the point scale of tavtigian2020 (PMC8011844, Tables 2 and 3). The point ranges
are whole numbers, so each zone boundary is drawn halfway between two of them.
b: the points of the four strengths.
"""
import ch06_common as h
import kit as k
from ch04_common import rich

LO, HI = -12, 13
X0, X1 = 14.0, 411.0
UNIT = (X1 - X0) / (HI - LO)
# (name rows, low edge, high edge, tint)
ZONES = [(["Benign"], -12, -6.5, k.tint(k.BLUE, 0.72)), (["Likely benign"], -6.5, -0.5, k.tint(k.BLUE, 0.86)),
         (["Uncertain"], -0.5, 5.5, k.PALE), (["Likely", "pathogenic"], 5.5, 9.5, k.tint(k.ORANGE, 0.86)),
         (["Pathogenic"], 9.5, 13, k.tint(k.ORANGE, 0.72))]
# (code, points, what it means)
EVIDENCE = [("PS4", 4, "many patients"), ("PP1", 4, "inherited with the disease"),
            ("PM1", 2, "region where disease variants cluster"), ("PM2", 2, "very rare")]
STRENGTHS = [("supporting", 1), ("moderate", 2), ("strong", 4), ("very strong", 8)]
BLOCK, BLOCK_EDGE = "#4A4A4A", k.INK
ROW, BH = 62.0, 17.0


def px(v):
    return X0 + (v - LO) * UNIT


def signed(v):
    return f"+{v}" if v > 0 else str(v).replace("-", "−")


def block(c, x, y, w, label, height=BH):
    c.rect(x + 0.6, y, w - 1.2, height, fill=BLOCK, stroke=BLOCK_EDGE, width=k.LW)
    if label:
        c.text(x + w / 2, y + height / 2 + 2.9, label, size=k.FS_SMALL, anchor="middle", fill=k.WHITE)


def scale(c):
    top, bottom = 33.0, 128.0
    c.panel(2, 11, "a")
    with c.group("zones"):
        for rows, a, b, fill in ZONES:
            c.rect(px(a), top, px(b) - px(a), bottom - top, fill=fill)
            for i, s in enumerate(rows):
                c.text(px((a + b) / 2), 29 - 9.5 * (len(rows) - 1 - i), s, size=k.FS_SMALL, anchor="middle")
    with c.group("axis"):
        c.line(px(LO), bottom, px(HI), bottom, stroke=k.GRAY, width=k.LW_THIN)
        for v in range(LO, HI + 1):
            c.line(px(v), bottom, px(v), bottom + (4 if v % 4 == 0 else 2), stroke=k.GRAY, width=k.LW_THIN)
            if v % 4 == 0:
                c.text(px(v), bottom + 13, signed(v) if v else "0", size=k.FS_SMALL, anchor="middle")
        c.text(px(0), bottom + 25, "points", anchor="middle")
        c.text(px(0) - 24, bottom + 25, "← toward benign", size=k.FS_SMALL, anchor="end")
        c.text(px(0) + 24, bottom + 25, "toward pathogenic →", size=k.FS_SMALL)
    with c.group("variant"):
        rich(c, px(0) - 12, ROW + 11.5, [("MYH7", True), (" p.Arg663His", False)], size=k.FS_LARGE, anchor="end")
        c.line(px(0), ROW - 5, px(0), ROW + BH + 5, stroke=k.INK, width=k.LW)
    start = 0
    with c.group("evidence"):
        for code, p, _ in EVIDENCE:
            block(c, px(start), ROW, p * UNIT, f"{code} {signed(p)}" if p > 2 else code)
            if p <= 2:
                c.text(px(start + p / 2), ROW - 4, signed(p), size=k.FS_SMALL, anchor="middle")
            start += p
    with c.group("sum"):
        x, y = px(start), 43.0
        c.line(x, y + 5, x, ROW, stroke=k.INK, width=k.LW_THIN)
        c.path(k.pts([(x, y - 5.5), (x + 5.5, y), (x, y + 5.5), (x - 5.5, y)], True), fill=k.INK, stroke=k.INK)
        c.text(x - 9, y + 3, f"sum {signed(start)}", anchor="end", weight="bold")
    with c.group("meanings"):
        b = ROW + BH
        near, far = b + 14, b + 36
        for points, rows, x, y in (
                ([(px(2), b), (px(2), near - 8)], ["many patients"], px(2), near),
                ([(px(6), b), (px(6), near - 8)], ["inherited with", "the disease"], px(6), near),
                ([(px(9), b), (px(9), far - 8)], ["region where disease", "variants cluster"], px(8.2), far),
                ([(px(11), b), (px(11), near - 8)], ["very rare"], px(11.3), near)):
            c.leader(points, dot=False)
            for i, s in enumerate(rows):
                c.text(x, y + 9.4 * i, s, size=k.FS_SMALL, anchor="middle")
    return start


def strengths(c):
    y = 176.0
    c.panel(2, y - 1, "b")
    x = 46.0
    with c.group("strengths"):
        for name, p in STRENGTHS:
            block(c, x, y - 8, p * UNIT, "", 11)
            c.text(x + p * UNIT / 2, y + 14, f"{name} {p}", size=k.FS_SMALL, anchor="middle")
            x += p * UNIT + 44


def main():
    h.write("a1-points.csv",
            ["Evidence for MYH7 NM_000257.4:c.1988G>A p.Arg663His, ClinGen Evidence Repository CA011552",
             "(published 2026-06-04, classified Pathogenic). Points from tavtigian2020, doi:10.1002/humu.24088."],
            ["code", "points", "meaning"], EVIDENCE)
    c = k.Canvas(k.FULL, 7 * k.CM)
    total = scale(c)
    assert total == 12
    strengths(c)
    c.save("assets/svg/a1-points.svg")


if __name__ == "__main__":
    main()
