"""Figure 4.5: X-inactivation (schematic) and clotting factor levels in carriers (Plug et al. 2006)."""
import csv
import math

import kit as k
from ch04_common import head

# median and range as given in the abstract; 272 = 546 responders - 274 carriers
ROWS = [("carriers", 274, 0.60, 0.05, 2.19), ("not carriers", 546 - 274, 1.02, 0.45, 3.28)]
with open(k.ROOT / "data/figures/ch04-factor-levels.csv", "w", newline="", encoding="utf-8") as f:
    f.write("# Plug et al. 2006, Blood 108:52, abstract; clotting factor level in IU/mL; range, not a confidence interval\n")
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["group", "n", "median", "min", "max"])
    w.writerows(ROWS)

c = k.Canvas(k.FULL, 258)
MOTHER, FATHER = k.tint(k.BLUE, 0.35), k.tint(k.AMBER, 0.25)


def xchrom(x, y, parent, length=12, w=3.8):
    """Small X chromosome; the mother's carries the variant (orange band, dark outline)."""
    top = y - length / 2
    k.chromosome(c, x, top, w, length, length * 0.42, parent,
                 fill=MOTHER if parent == "mother" else FATHER, edge=0.7)
    if parent == "mother":
        c.rect(x - w / 2 - 0.4, top + length * 0.66, w + 0.8, 2.2, fill=k.ORANGE, stroke=k.INK, width=0.5)


def body(x, y, parent):
    """Inactive X as a small dark compact body with a rim in the color of its origin."""
    c.ellipse(x, y, 3.2, 2.7, fill="#3A3A3A", stroke=k.BLUE if parent == "mother" else k.AMBER, width=1.1)


# cell positions of a 16-cell embryo, rows of 3, 5, 5 and 3
CELLS = [(dx, dy) for dy, n in ((-31.5, 3), (-10.5, 5), (10.5, 5), (31.5, 3))
         for dx in [22 * (i - (n - 1) / 2) for i in range(n)]]
# the X that stays active in each cell (fixed, irregular pattern)
ACTIVE = "mffmfmmfmffmmfmf"

c.panel(3, 11, "a")
CY = 68
for cx, choose, gid in ((66, False, "before"), (207, True, "after")):
    with c.group(f"embryo-{gid}"):
        c.ellipse(cx, CY, 59, 48, stroke=k.GRAY, width=k.LW_THIN)
        for (dx, dy), a in zip(CELLS, ACTIVE):
            x, y = cx + dx, CY + dy
            c.circle(x, y, 10.6, fill="#F7F1EA", stroke=k.GRAY, width=k.LW_THIN)
            if not choose:
                xchrom(x - 3.8, y, "mother")
                xchrom(x + 3.8, y, "father")
            elif a == "m":
                xchrom(x - 2.8, y, "mother")
                body(x + 4.6, y + 1.5, "father")
            else:
                body(x - 4.4, y + 1.5, "mother")
                xchrom(x + 3, y, "father")
head(c, (141, CY), (131, CY))
head(c, (283, CY), (273, CY))
c.lines(66, 128, ["early embryo,", "both X active"], anchor="middle")
c.lines(207, 128, ["each cell switches", "one X off at random"], anchor="middle")
c.lines(355, 128, ["later, patches of cells", "keep the same choice"], anchor="middle")

# tissue: hexagonal cells in patches grown around a few founder cells
R, rnd = 8.0, k.rng(5)
x0, y0 = 297, 25
FOUNDERS = [(300, 30, 0), (335, 42, 1), (375, 26, 0), (410, 52, 1), (310, 75, 1), (355, 72, 0),
            (390, 95, 0), (330, 108, 1), (415, 108, 1), (295, 110, 0), (372, 56, 1)]
with c.group("tissue"):
    for row in range(8):
        for col in range(9):
            x = x0 + col * math.sqrt(3) * R + (row % 2) * math.sqrt(3) * R / 2
            y = y0 + row * 1.5 * R
            if x > 418:
                continue
            kind = min(FOUNDERS, key=lambda f: math.hypot(f[0] - x, f[1] - y))[2]
            d = k.pts([(x + R * math.sin(math.radians(a)), y + R * math.cos(math.radians(a)))
                       for a in range(0, 360, 60)], True)
            c.path(d, fill=MOTHER if kind else FATHER, stroke=k.GRAY, width=k.LW_THIN)
            if kind:
                c.path(d, fill=c.hatch(k.INK, 45, 3.2, 0.3), stroke="none")

with c.group("key"):
    y = 157
    xchrom(12, y, "mother")
    c.text(19, y + 3, "X from the mother, here with the variant")
    xchrom(204, y, "father")
    c.text(211, y + 3, "X from the father")
    body(299, y, "mother")
    c.text(306, y + 3, "switched-off X")
    y = 171
    for x, kind, label in ((12, 0, "uses the X with the working gene"), (204, 1, "uses the X with the variant")):
        d = k.pts([(x + 6 * math.sin(math.radians(a)), y + 6 * math.cos(math.radians(a))) for a in range(0, 360, 60)], True)
        c.path(d, fill=MOTHER if kind else FATHER, stroke=k.GRAY, width=k.LW_THIN)
        if kind:
            c.path(d, fill=c.hatch(k.INK, 45, 3.2, 0.3), stroke="none")
        c.text(x + 10, y + 3, label)
c.line(3, 182, k.FULL - 3, 182, stroke=k.LIGHTGRAY, width=k.LW_THIN)

# b: data
c.panel(3, 195, "b")
X0, X1, LO, HI = 112, 414, 0.03, 4.0


def px(v):
    return X0 + (X1 - X0) * math.log(v / LO) / math.log(HI / LO)


AXIS = 231
with c.group("axis"):
    c.line(X0, AXIS, X1, AXIS, stroke=k.GRAY, width=k.LW_THIN)
    for v in (0.03, 0.1, 0.3, 1, 3):
        c.line(px(v), AXIS, px(v), AXIS + 3, stroke=k.GRAY, width=k.LW_THIN)
        c.text(px(v), AXIS + 12, f"{v:g}", size=k.FS_SMALL, anchor="middle")
    c.text((X0 + X1) / 2, AXIS + 24, "clotting factor level (IU/mL, log scale)", anchor="middle")
with c.group("data"):
    for i, (name, n, med, lo, hi) in enumerate(ROWS):
        y = 203 + 19 * i
        c.text(102, y + 3, f"{name}, n = {n}", anchor="end")
        c.line(px(lo), y, px(hi), y, width=k.LW_DATA)
        for v in (lo, hi):
            c.line(px(v), y - 3, px(v), y + 3, width=k.LW_DATA)
        c.circle(px(med), y, 3, fill=k.INK)
        c.text(px(med), y - 5, f"{med:.2f} ({lo:.2f} to {hi:.2f})", size=k.FS_SMALL, anchor="middle")
c.save("assets/svg/ch04-x-inactivation.svg")
