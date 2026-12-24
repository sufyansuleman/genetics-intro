"""Figure A1 penetrance: one example family, and measured penetrance from clinics and populations.

a is a made-up family (FAMILY in components/penetrance-sim.js, affected as in assets/fallback).
b: quarrell2007, abstract (36 to 39 repeats, 176 samples). mcgurk2023, full text (PMC10502871):
clinic "about 50" for MYBPC3 is quoted there from earlier work and has no interval; 17 of 65 has its
exact (Clopper-Pearson) 95% interval computed here; population values are "by late adulthood".
"""
import csv

import kit as k
from ch04_common import H, numeral, rich
from ch08_common import exact_ci

# ---------------------------------------------------------------- a
SLOT = {"i1": (2.5, "M", 0), "i2": (3.5, "F", 0), "ii5": (0, "M", 1), "ii1": (1, "F", 1), "ii4": (2, "F", 1),
        "ii2": (3, "M", 1), "ii3": (4, "M", 1), "ii6": (5, "F", 1), "iii1": (-0.5, "M", 2),
        "iii2": (0.5, "F", 2), "iii3": (1.5, "F", 2), "iii4": (4, "M", 2), "iii5": (5, "F", 2)}
MATINGS = [("i1", "i2", ("ii1", "ii4", "ii2", "ii3")), ("ii5", "ii1", ("iii1", "iii2", "iii3")),
           ("ii3", "ii6", ("iii4", "iii5"))]
AFFECTED = ("i1", "ii1", "iii1", "iii3")
SILENT = ("ii4", "ii3", "iii4")
Y = (22, 62, 102)


def px_(n):
    return 56 + 38 * SLOT[n][0]


def symbol(c, x, y, sex, state):
    k.pedigree_symbol(c, x, y, sex, "affected" if state == "affected" else "unaffected", False, 2 * H)
    if state == "silent":
        c.line(x, y - H, x, y + H, width=1.2)


def family(c):
    with c.group("lines"):
        for a, b, kids in MATINGS:
            gen = SLOT[a][2]
            y, by = Y[gen], Y[gen] + 21
            c.line(px_(a) + H, y, px_(b) - H, y)
            m = (px_(a) + px_(b)) / 2
            xs = [px_(n) for n in kids]
            c.line(m, y, m, by)
            c.line(min(xs), by, max(xs), by)
            for n in kids:
                c.line(px_(n), by, px_(n), Y[gen + 1] - H)
    with c.group("people"):
        for n, (_, sex, gen) in SLOT.items():
            state = "affected" if n in AFFECTED else "silent" if n in SILENT else "none"
            with c.group(n):
                symbol(c, px_(n), Y[gen], sex, state)
    for g, y in zip(("I", "II", "III"), Y):
        numeral(c, y, g, x=14)
    with c.group("key"):
        for i, (state, label) in enumerate((("affected", "affected"), ("silent", "has the variant, no symptoms"),
                                            ("none", "variant not found"))):
            y = 42 + 20 * i
            symbol(c, 284, y, "M", state)
            c.text(297, y + 3, label, size=k.FS_SMALL)


# ---------------------------------------------------------------- b
# group heading (pieces for rich), rows of (label, value, low, high, printed, setting)
low17, high17 = exact_ci(17, 65)
GROUPS = [
    ([("Huntington disease, ", False), ("HTT", True), (" with 36 to 39 repeats", False)],
     [("by age 65", 63.9, 55.5, 73.2, "64 (56 to 73)", "clinic")]),
    ([("Hypertrophic cardiomyopathy, ", False), ("MYBPC3", True), (" p.Arg502Trp", False)],
     [("by age 45", 50.0, None, None, "about 50", "clinic"),
      ("by late adulthood", 6.4, 4.6, 9.0, "6.4 (4.6 to 9.0)", "population")]),
    ([("Hypertrophic cardiomyopathy, all rare variants", False)],
     [("relatives with a variant (17 of 65)", 100 * 17 / 65, 100 * low17, 100 * high17,
       f"{100 * 17 / 65:.0f} ({100 * low17:.0f} to {100 * high17:.0f})", "clinic"),
      ("pathogenic variants", 22.5, 17.5, 28.8, "23 (18 to 29)", "population"),
      ("variants of uncertain significance", 0.55, 0.45, 0.68, "0.55 (0.45 to 0.68)", "population")]),
]
X0, X1, VX = 172.0, 342.0, 354.0


def px(v):
    return X0 + (X1 - X0) * v / 100


def mark(c, x, y, setting):
    c.circle(x, y, 3.3, fill=k.INK if setting == "clinic" else k.WHITE, stroke=k.INK, width=1.0)


def penetrance(c):
    c.panel(2, 137, "b")
    with c.group("key"):
        mark(c, X0 + 4, 134, "clinic")
        c.text(X0 + 12, 137, "clinic or family", size=k.FS_SMALL)
        mark(c, X0 + 92, 134, "population")
        c.text(X0 + 100, 137, "population", size=k.FS_SMALL)
    c.text(VX, 137, "% (95% CI)", size=k.FS_SMALL)
    y = 154
    ys = []
    with c.group("rows"):
        for head, rows in GROUPS:
            rich(c, 14, y, head, size=k.FS_SMALL, weight="bold")
            y += 13.5
            for label, v, lo, hi, printed, setting in rows:
                c.text(24, y, label, size=k.FS_SMALL)
                my = y - 2.9
                c.line(X0, my, X1, my, stroke=k.LIGHTGRAY, width=k.LW_THIN, stroke_dasharray="1 2")
                if lo is not None:
                    c.line(px(lo), my, px(hi), my, width=k.LW_DATA)
                    if px(hi) - px(lo) > 8:
                        for e in (lo, hi):
                            c.line(px(e), my - 3.2, px(e), my + 3.2, width=k.LW_DATA)
                mark(c, px(v), my, setting)
                c.text(VX, y, printed, size=k.FS_SMALL)
                ys.append(y)
                y += 13.5
            y += 3.5
    base = y - 9
    with c.group("axis"):
        c.line(X0, base, X1, base, stroke=k.GRAY, width=k.LW_THIN)
        for v in range(0, 101, 20):
            c.line(px(v), base, px(v), base + 3, stroke=k.GRAY, width=k.LW_THIN)
            c.text(px(v), base + 12, str(v), size=k.FS_SMALL, anchor="middle")
        c.text((X0 + X1) / 2, base + 24, "penetrance (%)", anchor="middle")


def write_csv():
    with open(k.ROOT / "data/figures/a1-penetrance.csv", "w", encoding="utf-8", newline="") as f:
        f.write("# Penetrance with 95% CI. quarrell2007 (abstract, doi:10.1136/jmg.2006.045120); "
                "mcgurk2023 (PMC10502871).\n# Interval of 17/65 is exact binomial, computed. "
                "The clinic value for MYBPC3 is approximate and has no interval.\n")
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["group", "row", "setting", "percent", "ci_low", "ci_high"])
        for head, rows in GROUPS:
            for label, v, lo, hi, _, setting in rows:
                w.writerow(["".join(s for s, _ in head), label, setting, round(v, 2),
                            "" if lo is None else round(lo, 2), "" if hi is None else round(hi, 2)])


def main():
    write_csv()
    c = k.Canvas(k.FULL, 11 * k.CM)
    c.panel(2, 11, "a")
    family(c)
    c.line(2, 123, k.FULL - 2, 123, stroke=k.LIGHTGRAY, width=k.LW_THIN)
    penetrance(c)
    c.save("assets/svg/a1-penetrance.svg")


if __name__ == "__main__":
    main()
