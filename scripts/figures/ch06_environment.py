"""Figure 6.2: a, mean height at age 18 by year of birth; b, BMI difference per FTO allele by activity.

a: NCD Risk Factor Collaboration (2016), eLife 5:e13410, country file from ncdrisc.org.
b: Kilpelainen et al. (2011), PLoS Med 8:e1001116, Table 2 (published estimates, typed in below).
"""
import csv

import ch06_common as h
import kit as k

URL = "https://ncdrisc.org/downloads/height/NCD_RisC_eLife_2016_height_age18_countries.csv"
COUNTRIES = [("Netherlands", k.BLUE), ("Italy", k.ORANGE), ("South Korea", k.GREEN)]
# group, estimate, 95% CI, number of adults (kilpelainen2011)
FTO = [("inactive", 0.46, 0.37, 0.55, 54611), ("active", 0.32, 0.29, 0.36, 163555)]


def download(raw):
    path = h.fetch(URL, raw / "ncd.csv")
    with open(path, encoding="utf-8-sig", errors="replace", newline="") as f:
        rows = [[r[0], r[2], r[3], f"{float(r[4]):.2f}", f"{float(r[5]):.2f}", f"{float(r[6]):.2f}"]
                for r in csv.reader(f) if r[0] in dict(COUNTRIES)]
    h.write("ch06-height-birth-year.csv",
            ["Mean height at age 18 by year of birth with 95% uncertainty interval, cm", f"{URL} read 2026-12-24"],
            ["country", "sex", "year_of_birth", "mean_cm", "lower_cm", "upper_cm"], rows)


def trends(c):
    data = h.read("ch06-height-birth-year.csv")
    x0, x1, y0, y1 = 36.0, 206.0, 170.0, 20.0
    px = lambda v: x0 + (x1 - x0) * (v - 1896) / 100
    py = lambda v: y0 - (y0 - y1) * (v - 138) / (186 - 138)
    c.panel(3, 11, "a")
    ends = []
    for country, color in COUNTRIES:
        for sex, dash in (("Men", None), ("Women", "3.5 2")):
            rows = [r for r in data if r["country"] == country and r["sex"] == sex]
            assert len(rows) == 101
            xs = [px(int(r["year_of_birth"])) for r in rows]
            band = ([(x, py(float(r["upper_cm"]))) for x, r in zip(xs, rows)]
                    + [(x, py(float(r["lower_cm"]))) for x, r in zip(xs, rows)][::-1])
            line = [(x, py(float(r["mean_cm"]))) for x, r in zip(xs, rows)]
            with c.group(f"{country.replace(' ', '-')}-{sex}"):
                c.path(k.pts(band, True), stroke="none", fill=color, fill_opacity=0.18)
                c.path(k.pts(line), stroke=color, width=1.2, stroke_dasharray=dash, stroke_linejoin="round")
            ends.append([line[-1][1], f"{country}, {sex.lower()}", color])
    # labels at the line ends, pushed apart so that they do not touch
    ends.sort()
    for i in range(1, len(ends)):
        ends[i].append(max(ends[i][0], (ends[i - 1][3] if len(ends[i - 1]) > 3 else ends[i - 1][0]) + 9.6))
    for e in ends:
        true, name, color = e[:3]
        y = e[3] if len(e) > 3 else true
        c.line(x1 + 1.5, true, x1 + 7, y, stroke=color, width=k.LW)
        c.text(x1 + 9, y + 2.9, name, size=k.FS_SMALL)
    h.axes(c, x0, y0, x1, y1, px, py, xticks=range(1896, 1997, 20), yticks=range(140, 186, 10))
    c.text((x0 + x1) / 2, y0 + 24, "year of birth", anchor="middle")
    h.ylabel(c, 11, (y0 + y1) / 2, "mean height at age 18 (cm)")


def fto(c):
    x0, x1, y0, y1 = 354.0, 422.0, 156.0, 24.0
    py = lambda v: y0 - (y0 - y1) * v / 0.6
    c.panel(307, 11, "b")
    h.axes(c, x0, y0, x1, y1, None, py, yticks=[0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6], yfmt=lambda v: f"{v:g}")
    for x, (name, est, lo, hi, n) in zip((371.0, 405.0), FTO):
        with c.group(f"estimate-{name}"):
            c.line(x, py(lo), x, py(hi), width=k.LW_DATA)
            for v in (lo, hi):
                c.line(x - 4, py(v), x + 4, py(v), width=k.LW_DATA)
            c.circle(x, py(est), 3.2, fill=k.INK)
            c.text(x + 5.5, py(est) + 2.9, f"{est:.2f}", size=k.FS_SMALL)
        c.text(x, y0 + 12, name, anchor="middle", size=k.FS_SMALL)
        c.text(x, y0 + 22, f"{n:,}", anchor="middle", size=k.FS_SMALL, fill=k.GRAY)
    mid = (y0 + y1) / 2
    h.ylabel(c, 311, mid, "BMI difference per copy of")
    with c.group("turned-label", transform=f"rotate(-90 322 {k.num(mid)})"):
        c.add(f'<text x="322" y="{k.num(mid)}" font-family="{k.SANS}" font-size="{k.FS}" fill="{k.INK}" '
              f'text-anchor="middle">the <tspan font-style="italic">FTO</tspan> allele (kg/m²)</text>')


def main():
    h.args(download)
    c = k.Canvas(k.FULL, 7 * k.CM)
    trends(c)
    fto(c)
    c.save("assets/svg/ch06-environment.svg")


if __name__ == "__main__":
    main()
