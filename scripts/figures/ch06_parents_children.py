"""Figure 6.4: adult height of 934 children against the mean height of their parents (Galton 1886).

Data: GaltonFamilies in the R package HistData (Galton's family records), public Rdatasets copy.
Women's heights (mothers and daughters) are multiplied by 1.08, as Galton did. Needs numpy.
"""
import csv

import numpy as np

import ch06_common as h
import kit as k

URL = "https://vincentarelbundock.github.io/Rdatasets/csv/HistData/GaltonFamilies.csv"
# groups by the mean height of the parents, cm
EDGES = [0, 170, 172.5, 175, 177.5, 180, 1000]


def download(raw):
    with open(h.fetch(URL, raw / "galton.csv"), encoding="utf-8", newline="") as f:
        rows = []
        for r in csv.DictReader(f):
            mid = (float(r["father"]) + 1.08 * float(r["mother"])) / 2
            assert abs(mid - float(r["midparentHeight"])) < 0.01
            child = float(r["childHeight"]) * (1.08 if r["gender"] == "female" else 1.0)
            rows.append([r["family"], f"{2.54 * mid:.3f}", f"{2.54 * child:.3f}"])
    h.write("ch06-galton.csv", ["Galton family records (HistData GaltonFamilies), read 2026-12-24; cm",
                                "midparent = (father + 1.08 x mother) / 2; daughters x 1.08"],
            ["family", "midparent_cm", "child_cm"], rows)


def fit(x, y):
    slope, icept = np.polyfit(x, y, 1)
    return float(slope), float(icept)


def main():
    h.args(download)
    rows = h.read("ch06-galton.csv")
    fam = np.array([r["family"] for r in rows])
    x = np.array([float(r["midparent_cm"]) for r in rows])
    y = np.array([float(r["child_cm"]) for r in rows])
    slope, icept = fit(x, y)
    # 95% confidence interval: resample whole families
    names = np.unique(fam)
    members = [np.flatnonzero(fam == n) for n in names]
    rnd = np.random.default_rng(1)
    boot = []
    for _ in range(4000):
        i = np.concatenate([members[j] for j in rnd.integers(0, len(names), len(names))])
        boot.append(fit(x[i], y[i])[0])
    lo, hi = np.percentile(boot, [2.5, 97.5])
    print(f"n = {len(x)}, families = {len(names)}, slope = {slope:.3f} (95% CI {lo:.3f} to {hi:.3f})")
    print(f"mean parents {x.mean():.2f}, mean children {y.mean():.2f}")

    c = k.Canvas(k.NARROW, 9 * k.CM)
    x0, x1, y0, y1 = 40.0, 246.0, 222.0, 16.0
    px = lambda v: x0 + (x1 - x0) * (v - 150) / 52
    py = lambda v: y0 - (y0 - y1) * (v - 150) / 52
    assert x.min() > 150 and x.max() < 200 and y.min() > 150 and y.max() < 202
    with c.group("children"):
        for a, b in zip(x, y):
            c.circle(px(a), py(b), 1.5, fill=k.BLUE, fill_opacity=0.28)
    with c.group("line-of-equal-height"):
        c.line(px(150), py(150), px(202), py(202), stroke=k.INK, width=k.LW, stroke_dasharray="4 2.5")
    lx = (155.0, 197.0)
    with c.group("regression-line"):
        c.line(px(lx[0]), py(icept + slope * lx[0]), px(lx[1]), py(icept + slope * lx[1]), stroke=k.ORANGE,
               width=1.6)
    with c.group("group-means"):
        for a, b in zip(EDGES, EDGES[1:]):
            m = (x >= a) & (x < b)
            print(f"group {a} to {b}: n = {m.sum()}, parents {x[m].mean():.1f}, children {y[m].mean():.1f}")
            c.circle(px(x[m].mean()), py(y[m].mean()), 3.4, fill=k.INK, stroke=k.WHITE, width=0.8)
    h.axes(c, x0, y0, x1, y1, px, py, xticks=range(150, 201, 10), yticks=range(150, 201, 10))
    c.text((x0 + x1) / 2, y0 + 25, "mean height of the parents (cm)", anchor="middle")
    h.ylabel(c, 11, (y0 + y1) / 2, "height of the adult child (cm)")
    # key in the empty upper left and lower right corners
    with c.group("key"):
        c.line(48, 24, 66, 24, stroke=k.INK, width=k.LW, stroke_dasharray="4 2.5")
        c.text(70, 27, "equal height", size=k.FS_SMALL)
        c.line(48, 36, 66, 36, stroke=k.ORANGE, width=1.6)
        c.text(70, 39, f"regression, slope {slope:.2f}", size=k.FS_SMALL)
        c.circle(57, 48, 3.4, fill=k.INK)
        c.text(70, 51, "group mean", size=k.FS_SMALL)
        c.circle(57, 60, 1.5, fill=k.BLUE, fill_opacity=0.6)
        c.text(70, 63, "one child", size=k.FS_SMALL)
    c.save("assets/svg/ch06-parents-children.svg")


if __name__ == "__main__":
    main()
