"""Figure 4.6: mitochondrial inheritance (schematic) and vision loss in LHON (Lopez Sanchez et al. 2021)."""
import csv
import math

import kit as k
from ch04_common import H, S, head, numeral, person

# vision loss / people with a variant; affected mothers: table 4, all carriers: table 2
ROWS = [("all with a variant", "men", 462, 2633), ("all with a variant", "women", 158, 2935),
        ("children of affected mothers", "sons", 49, 132), ("children of affected mothers", "daughters", 44, 149)]


def cdf(x, n, p):
    """P(X <= x) for a binomial variable."""
    lp, lq, lg = math.log(p), math.log1p(-p), math.lgamma(n + 1)
    return math.fsum(math.exp(lg - math.lgamma(i + 1) - math.lgamma(n - i + 1) + i * lp + (n - i) * lq)
                     for i in range(x + 1))


def exact_ci(x, n, alpha=0.05):
    """Clopper-Pearson interval by bisection."""
    def solve(count, target):
        lo, hi = 1e-12, 1 - 1e-12
        for _ in range(60):
            m = (lo + hi) / 2
            lo, hi = (m, hi) if cdf(count, n, m) > target else (lo, m)
        return (lo + hi) / 2
    return solve(x - 1, 1 - alpha / 2), solve(x, alpha / 2)


DATA = []
for group, who, x, n in ROWS:
    lo, hi = exact_ci(x, n)
    DATA.append((group, who, x, n, round(100 * x / n, 1), round(100 * lo, 1), round(100 * hi, 1)))
    print(group, who, DATA[-1][4:])
assert [d[4:] for d in DATA] == [(17.5, 16.1, 19.1), (5.4, 4.6, 6.3), (37.1, 28.9, 46.0), (29.5, 22.3, 37.5)]
# the family with two variants (QLD01) supplies 15/24 sons and 27/32 daughters of these children
assert (15 + 27, round(100 * (49 - 15) / (132 - 24)), round(100 * (44 - 27) / (149 - 32))) == (42, 31, 15)
with open(k.ROOT / "data/figures/ch04-lhon.csv", "w", newline="", encoding="utf-8") as f:
    f.write("# Lopez Sanchez et al. 2021, Am J Hum Genet 108:2159, tables 2 and 4; percent, exact 95% CI\n")
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["group", "who", "vision_loss", "total", "percent", "ci_low", "ci_high"])
    w.writerows(DATA)

c = k.Canvas(k.FULL, 300)

# a: pedigree
c.panel(3, 11, "a")
Y1, Y2, Y3 = 28, 80, 132


def couple(x1, x2, y, kids, cy, bar):
    c.line(x1 + H, y, x2 - H, y)
    m = (x1 + x2) / 2
    c.line(m, y, m, bar)
    c.line(min(kids + [m]), bar, max(kids + [m]), bar)
    for x in kids:
        c.line(x, bar, x, cy - H)


with c.group("pedigree"):
    for y, s in zip((Y1, Y2, Y3), ("I", "II", "III")):
        numeral(c, y, s)
    couple(86, 114, Y1, [30, 56, 128, 180], Y2, 54)
    couple(56, 80, Y2, [56, 82], Y3, 107)
    couple(128, 154, Y2, [115, 141, 167], Y3, 107)
    for x, y, sex, status in ((86, Y1, "F", "affected"), (114, Y1, "M", "unaffected"),
                              (30, Y2, "F", "affected"), (56, Y2, "M", "affected"), (80, Y2, "F", "unaffected"),
                              (128, Y2, "F", "obligate"), (154, Y2, "M", "unaffected"), (180, Y2, "M", "obligate"),
                              (56, Y3, "M", "unaffected"), (82, Y3, "F", "unaffected"),
                              (115, Y3, "F", "obligate"), (141, Y3, "M", "affected"), (167, Y3, "M", "obligate")):
        person(c, x, y, sex, status)
with c.group("pedigree-key"):
    for y, status, label in ((153, "affected", "variant, lost sight"), (167, "obligate", "variant, sees well"),
                             (181, "unaffected", "no variant")):
        person(c, 22, y, "M", status, size=10)
        person(c, 35, y, "F", status, size=10)
        c.text(45, y + 3, label)

# b: how shares differ between eggs
c.panel(206, 11, "b")


def ring(x, y, variant):
    if variant:
        c.circle(x, y, 2.9, stroke=k.INK, width=2.6)
    c.circle(x, y, 2.9, stroke=k.ORANGE if variant else k.BLUE, width=1.4)


def filled_cell(x, y, r, total, orange, seed):
    """Cell with rings on a sunflower pattern; a seeded draw picks which carry the variant."""
    which = set(k.rng(seed).sample(range(total), orange))
    c.circle(x, y, r, fill="#F7F1EA", stroke=k.GRAY, width=k.LW)
    for i in range(total):
        rr = (r - 5) * math.sqrt((i + 0.5) / total)
        a = i * 2.39996
        ring(x + rr * math.cos(a), y + rr * math.sin(a), i in which)


with c.group("cells"):
    filled_cell(246, 83, 34, 20, 8, 3)
    c.lines(246, 130, ["mother’s cell,", "8 of 20 copies"], anchor="middle")
    for j, (y, n) in enumerate(((28, 1), (82, 4), (136, 7))):
        filled_cell(336, y, 19, 10, n, 7 + j)
        head(c, (314, y + (1 - j) * 3), (283, 83 + (j - 1) * 14))
        c.text(336, y + 29.5, f"egg, {n} of 10", anchor="middle")
        head(c, (385, y), (360, y))
        with c.group("child"):
            c.circle(402, y - 8, 6, fill=k.LIGHTGRAY, stroke=k.GRAY, width=k.LW)
            c.path(f"M391 {y + 14} C391 {y - 4} 413 {y - 4} 413 {y + 14} Z", fill=k.LIGHTGRAY, stroke=k.GRAY)
        c.text(402, y + 24, "child", anchor="middle")
    ring(216, 179, True)
    c.text(223, 182, "DNA with the variant")
    ring(327, 179, False)
    c.text(334, 182, "DNA without it")
c.line(3, 190, k.FULL - 3, 190, stroke=k.LIGHTGRAY, width=k.LW_THIN)

# c: data
c.panel(3, 204, "c")
X0, X1 = 92, 290


def px(v):
    return X0 + (X1 - X0) * v / 50


AXIS = 276
with c.group("axis"):
    c.line(X0, AXIS, X1, AXIS, stroke=k.GRAY, width=k.LW_THIN)
    for v in range(0, 51, 10):
        c.line(px(v), AXIS, px(v), AXIS + 3, stroke=k.GRAY, width=k.LW_THIN)
        c.text(px(v), AXIS + 11, str(v), size=k.FS_SMALL, anchor="middle")
    c.text((X0 + X1) / 2, AXIS + 21, "share with vision loss (%), with 95% CI", anchor="middle")
with c.group("data"):
    c.text(20, 205, "all people with a variant", weight="bold")
    c.text(20, 244, "children of affected mothers", weight="bold")
    for y, (group, who, x, n, p, lo, hi) in zip((217, 228, 256, 267), DATA):
        c.text(X0 - 8, y + 3, who, anchor="end")
        c.line(px(lo), y, px(hi), y, width=k.LW_DATA)
        for v in (lo, hi):
            c.line(px(v), y - 3, px(v), y + 3, width=k.LW_DATA)
        c.circle(px(p), y, 2.6, fill=k.INK)
        c.text(300, y + 3, f"{p:.1f} ({lo:.1f}–{hi:.1f})")
        c.text(k.FULL - 4, y + 3, f"{x:,}/{n:,}", anchor="end")
c.save("assets/svg/ch04-mitochondrial.svg")
