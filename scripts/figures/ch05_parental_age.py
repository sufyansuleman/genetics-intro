"""Figure 5.5: new variants from each parent against that parent's age, 390 children.

Data: Halldorsson et al. 2019 (Science 363, eaau1043), tidied file dnm_by_age_tidy_Halldorsson.tsv from
github.com/mccoy-lab/hgv_modules (CC BY 4.0). data/figures/ch05-parental-age.csv keeps only the four columns used.
"""
import csv

import kit as k

W, H = 11 * k.CM, 8.5 * k.CM
X0, X1, Y0, Y1 = 42.0, W - 46.0, H - 34.0, 12.0
AX, AY = (15, 60), (0, 120)


def fit(x, y):
    """Least squares line: intercept, slope, standard error of the slope."""
    n = len(x)
    mx, my = sum(x) / n, sum(y) / n
    sxx = sum((a - mx) ** 2 for a in x)
    b = sum((a - mx) * (v - my) for a, v in zip(x, y)) / sxx
    a0 = my - b * mx
    s2 = sum((v - a0 - b * a) ** 2 for a, v in zip(x, y)) / (n - 2)
    return a0, b, (s2 / sxx) ** 0.5


def px(a):
    return X0 + (a - AX[0]) / (AX[1] - AX[0]) * (X1 - X0)


def py(v):
    return Y0 - (v - AY[0]) / (AY[1] - AY[0]) * (Y0 - Y1)


def main():
    with open(k.ROOT / "data/figures/ch05-parental-age.csv", newline="") as f:
        rows = [{key: int(v) for key, v in r.items()} for r in csv.DictReader(f)]
    assert len(rows) == 390
    c = k.Canvas(W, H)
    with c.group("axes"):
        c.line(X0, Y0, X1, Y0, stroke=k.GRAY, width=k.LW_THIN)
        c.line(X0, Y0, X0, Y1, stroke=k.GRAY, width=k.LW_THIN)
        for a in range(20, 61, 10):
            c.line(px(a), Y0, px(a), Y0 + 3, stroke=k.GRAY, width=k.LW_THIN)
            c.text(px(a), Y0 + 13, str(a), anchor="middle")
        for v in range(0, 121, 20):
            c.line(X0 - 3, py(v), X0, py(v), stroke=k.GRAY, width=k.LW_THIN)
            c.text(X0 - 6, py(v) + 3, str(v), anchor="end")
        c.text((X0 + X1) / 2, H - 6, "Age of that parent at the birth (years)", size=k.FS_LARGE, anchor="middle")
        c.text(0, 0, "New variants from that parent", size=k.FS_LARGE, anchor="middle",
               transform=f"translate(11 {k.num((Y0 + Y1) / 2)}) rotate(-90)")
    series = (("fathers", "father_age", "paternal_variants", k.AMBER, True),
              ("mothers", "mother_age", "maternal_variants", k.BLUE, False))
    for name, age, count, color, filled in series:
        x, y = [r[age] for r in rows], [r[count] for r in rows]
        assert AX[0] <= min(x) and max(x) <= AX[1] and max(y) <= AY[1]
        a0, b, se = fit(x, y)
        print(f"{name}: slope {b:.3f} (95% CI {b - 1.966 * se:.3f} to {b + 1.966 * se:.3f}), "
              f"at 20/30/40 {a0 + 20 * b:.1f}/{a0 + 30 * b:.1f}/{a0 + 40 * b:.1f}, total {sum(y)}")
        with c.group(f"points-{name}"):
            for a, v in zip(x, y):
                if filled:
                    c.circle(px(a), py(v), 1.7, fill=color, fill_opacity=0.75)
                else:
                    c.circle(px(a), py(v), 1.6, stroke=color, width=0.6, stroke_opacity=0.8)
        lo, hi = min(x), max(x)
        with c.group(f"line-{name}"):
            dash = None if filled else "5 2.5"
            ends = (px(lo), py(a0 + b * lo), px(hi), py(a0 + b * hi))
            c.line(*ends, stroke=k.WHITE, width=3.6)
            c.line(*ends, stroke=k.shade(color, 0.3), width=1.6, stroke_dasharray=dash)
            c.text(px(hi) + 5, py(a0 + b * hi) + 3, name, size=k.FS_LARGE, weight="bold")
    c.save("assets/svg/ch05-parental-age.svg")


if __name__ == "__main__":
    main()
