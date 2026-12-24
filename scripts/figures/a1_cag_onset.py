"""Figure A1 CAG: age at onset of Huntington disease by repeat length, from a published model.

Formulas and fitted range (41 to 56 repeats; 36 to 40 are extrapolations) from langbehn2010, full
text (PMC3048807). The model was fitted to 2,913 people (langbehn2004). Onset age has a logistic
distribution with mean M and standard deviation S, so its scale is S * sqrt(3) / pi.
"""
import csv
import math

import kit as k

W, HT = k.FULL, 7 * k.CM
TOP, BASE = 18.0, HT - 32
BAND = k.tint(k.BLUE, 0.82)
DASH = "4 2.5"


def mean(n):
    return 21.54 + math.exp(9.556 - 0.1460 * n)


def sd(n):
    return math.sqrt(35.55 + math.exp(17.72 - 0.3269 * n))


def share(n, age):
    return 1 / (1 + math.exp(-(age - mean(n)) * math.pi / (math.sqrt(3) * sd(n))))


def age_at(n, p):
    return mean(n) + math.log(p / (1 - p)) * sd(n) * math.sqrt(3) / math.pi


def axes(c, x0, x1, xr, xt, yr, yt, xlabel, ylabel):
    px = lambda v: x0 + (x1 - x0) * (v - xr[0]) / (xr[1] - xr[0])
    py = lambda v: BASE - (BASE - TOP) * (v - yr[0]) / (yr[1] - yr[0])
    with c.group("axes"):
        c.line(x0, BASE, x1, BASE, stroke=k.GRAY, width=k.LW_THIN)
        c.line(x0, BASE, x0, TOP, stroke=k.GRAY, width=k.LW_THIN)
        for v in xt:
            c.line(px(v), BASE, px(v), BASE + 3, stroke=k.GRAY, width=k.LW_THIN)
            c.text(px(v), BASE + 12, str(v), size=k.FS_SMALL, anchor="middle")
        for v in yt:
            c.line(x0 - 3, py(v), x0, py(v), stroke=k.GRAY, width=k.LW_THIN)
            c.text(x0 - 5, py(v) + 2.8, str(v), size=k.FS_SMALL, anchor="end")
        c.text((x0 + x1) / 2, BASE + 26, xlabel, anchor="middle")
        x, y = x0 - 22, (TOP + BASE) / 2
        c.text(x, y, ylabel, anchor="middle", transform=f"rotate(-90 {k.num(x)} {k.num(y)})")
    return px, py


def mean_panel(c):
    px, py = axes(c, 36, 196, (36, 56), range(36, 57, 4), (0, 120), range(0, 121, 20),
                  "CAG repeats", "age at onset (years)")
    ns = [36 + i / 4 for i in range(81)]
    with c.group("band"):
        c.path(k.pts([(px(n), py(mean(n) + sd(n))) for n in ns]
                     + [(px(n), py(mean(n) - sd(n))) for n in reversed(ns)], True), stroke="none", fill=BAND)
    with c.group("mean"):
        c.path(k.pts([(px(n), py(mean(n))) for n in ns if n <= 41]), stroke=k.BLUE, width=1.4,
               stroke_dasharray=DASH)
        c.path(k.pts([(px(n), py(mean(n))) for n in ns if n >= 41]), stroke=k.BLUE, width=1.4)
        for n in (40, 42, 44, 46, 50):
            c.circle(px(n), py(mean(n)), 2.4, fill=k.BLUE, stroke=k.shade(k.BLUE, 0.4), width=k.LW_THIN)
            c.text(px(n) + 2.5, py(mean(n)) - 4.5, f"{mean(n):.0f}", size=k.FS_SMALL)
    with c.group("labels"):
        c.text(px(43.2), py(108), "dashed, extrapolated", size=k.FS_SMALL)
        c.leader([(px(43), py(105)), (px(38.3), py(mean(38.3)))], dot=False)
        c.text(px(44.6), py(86), "mean", size=k.FS_SMALL)
        c.line(px(44.6) - 18, py(86) - 2.8, px(44.6) - 4, py(86) - 2.8, stroke=k.BLUE, width=1.4)
        c.rect(px(44.6) - 18, py(73) - 7, 14, 8, fill=BAND, stroke=k.GRAY, width=k.LW_THIN)
        c.text(px(44.6), py(73), "mean ± 1 SD", size=k.FS_SMALL)


def share_panel(c):
    px, py = axes(c, 254, 416, (20, 90), range(20, 91, 10), (0, 100), range(0, 101, 20),
                  "age (years)", "share with symptoms (%)")
    ages = [20 + i / 2 for i in range(141)]
    level = {38: 0.6, 40: 0.6, 42: 0.6, 44: 0.6, 46: 0.6}
    with c.group("curves"):
        for n in (38, 40, 42, 44, 46):
            c.path(k.pts([(px(a), py(100 * share(n, a))) for a in ages]), stroke=k.BLUE, width=1.2,
                   stroke_dasharray=DASH if n < 41 else None)
    with c.group("curve-labels"):
        for n, p in level.items():
            x, y = px(age_at(n, p)), py(100 * p)
            c.rect(x - 5.6, y - 5, 11.2, 10, fill=k.WHITE)
            c.text(x, y + 2.9, str(n), size=k.FS_SMALL, anchor="middle", weight="bold")
    with c.group("note"):
        c.text(416, py(17), "numbers are", size=k.FS_SMALL, anchor="end")
        c.text(416, py(7), "CAG repeats", size=k.FS_SMALL, anchor="end")


def write_csv():
    with open(k.ROOT / "data/figures/a1-cag-onset.csv", "w", encoding="utf-8", newline="") as f:
        f.write("# Model of langbehn2010 (PMC3048807): mean = 21.54 + exp(9.556 - 0.1460 CAG), "
                "SD = sqrt(35.55 + exp(17.72 - 0.3269 CAG)), logistic.\n"
                "# Fitted for 41 to 56 repeats. 36 to 40 are extrapolations. Ages in years, shares in percent.\n")
        w = csv.writer(f, lineterminator="\n")
        ages = [30, 40, 50, 60, 65, 70, 80]
        w.writerow(["cag", "extrapolated", "mean_age", "sd"] + [f"share_by_{a}" for a in ages])
        for n in range(36, 57):
            w.writerow([n, int(n < 41), round(mean(n), 1), round(sd(n), 1)]
                       + [round(100 * share(n, a), 1) for a in ages])


def main():
    write_csv()
    c = k.Canvas(W, HT)
    c.panel(2, 11, "a")
    c.panel(214, 11, "b")
    mean_panel(c)
    share_panel(c)
    c.save("assets/svg/a1-cag-onset.svg")
    for n in (40, 42, 44, 46, 50):
        print(n, round(mean(n), 1), round(sd(n), 1), [round(100 * share(n, a), 1) for a in (50, 60, 65, 70)])


if __name__ == "__main__":
    main()
