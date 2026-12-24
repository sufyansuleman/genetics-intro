"""Figure 6.1: a-c, number of "tall" alleles in a model (binomial, p = 1/2); d, measured adult heights.

Data for d: NHANES 2017-2018 (CDC/NCHS), files DEMO_J and BMX_J, ages 20-79, survey weights WTMEC2YR.
Needs pandas only for --download.
"""
import math

import ch06_common as h
import kit as k

URL = "https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/{}.xpt"
BIN = 2  # cm


def download(raw):
    import numpy as np
    import pandas as pd
    d = pd.read_sas(h.fetch(URL.format("DEMO_J"), raw / "DEMO_J.XPT"), format="xport")
    b = pd.read_sas(h.fetch(URL.format("BMX_J"), raw / "BMX_J.XPT"), format="xport")
    m = d[["SEQN", "RIAGENDR", "RIDAGEYR", "WTMEC2YR"]].merge(b[["SEQN", "BMXHT"]], on="SEQN").dropna()
    m = m[(m.RIDAGEYR >= 20) & (m.RIDAGEYR <= 79) & (m.WTMEC2YR > 0)]
    stats, bins = [], []
    for code, sex in ((2, "women"), (1, "men")):
        g = m[m.RIAGENDR == code]
        x, w = g.BMXHT.to_numpy(), g.WTMEC2YR.to_numpy() / g.WTMEC2YR.sum()
        mean = float((w * x).sum())
        sd = math.sqrt(float((w * (x - mean) ** 2).sum()))
        stats.append([sex, len(g), f"{mean:.3f}", f"{sd:.3f}", f"{w[abs(x - mean) <= sd].sum():.4f}",
                      f"{w[abs(x - mean) <= 2 * sd].sum():.4f}"])
        low = (np.floor(x / BIN) * BIN).astype(int)
        for v in range(low.min(), low.max() + 1, BIN):
            bins.append([sex, v, int((low == v).sum()), f"{100 * w[low == v].sum():.4f}"])
    note = ["NHANES 2017-2018, DEMO_J and BMX_J, ages 20-79, weighted by WTMEC2YR; CDC/NCHS, read 2026-12-24"]
    h.write("ch06-nhanes-stats.csv", note, ["sex", "n", "mean_cm", "sd_cm", "share_1sd", "share_2sd"], stats)
    h.write("ch06-nhanes-bins.csv", note, ["sex", "bin_from_cm", "n", "weighted_percent"], bins)


def binomial(c, x0, x1, genes, letter, lx, first):
    n = 2 * genes
    share = [100 * math.comb(n, i) / 2 ** n for i in range(n + 1)]
    y0, y1 = 112.0, 26.0
    py = lambda v: y0 - (y0 - y1) * v / 50
    slot = (x1 - x0) / (n + 1)
    px = lambda i: x0 + slot * (i + 0.5)
    c.panel(lx, 11, letter)
    c.text(lx + 11, 11, "1 gene" if genes == 1 else f"{genes} genes", size=k.FS_LARGE)
    step = 1 if n <= 4 else 5
    h.axes(c, x0, y0, x1, y1, px, py, xticks=range(0, n + 1, step), yticks=range(0, 51, 10) if first else (),
           yfmt=str)
    if not first:
        for v in range(0, 51, 10):
            c.line(x0 - 3, py(v), x0, py(v), stroke=k.GRAY, width=k.LW_THIN)
    with c.group(f"bars-{genes}-genes"):
        bw = slot * (0.62 if n <= 4 else 0.74)
        for i, s in enumerate(share):
            c.rect(px(i) - bw / 2, py(s), bw, y0 - py(s), fill=k.tint(k.GRAY, 0.45), stroke=k.shade(k.GRAY, 0.2),
                   width=k.LW_THIN)
    if genes == 1:
        for i in range(3):
            c.text(px(i), py(share[i]) - 3.5, f"{share[i]:.0f}%", size=k.FS_SMALL, anchor="middle")
    else:
        mid = genes
        c.text(px(mid), py(share[mid]) - 3.5, f"{share[mid]:.1f}%", size=k.FS_SMALL, anchor="middle")


def heights(c):
    stats = {r["sex"]: r for r in h.read("ch06-nhanes-stats.csv")}
    bins = h.read("ch06-nhanes-bins.csv")
    x0, x1, y0, y1 = 40.0, 418.0, 280.0, 164.0
    lo, hi, top = 136, 200, 14
    px = lambda v: x0 + (x1 - x0) * (v - lo) / (hi - lo)
    py = lambda v: y0 - (y0 - y1) * v / top
    c.panel(3, 154, "d")
    c.text(14, 154, "measured heights", size=k.FS_LARGE)
    style = {"women": (k.LIGHTBLUE, k.shade(k.LIGHTBLUE, 0.45), "3.2 1.8"),
             "men": (k.BLUE, k.shade(k.BLUE, 0.3), None)}
    for sex in ("men", "women"):
        fill, edge, dash = style[sex]
        rows = [(int(r["bin_from_cm"]), float(r["weighted_percent"])) for r in bins if r["sex"] == sex]
        outline = [(px(rows[0][0]), y0)]
        for v, s in rows:
            outline += [(px(v), py(s)), (px(v + BIN), py(s))]
        outline.append((px(rows[-1][0] + BIN), y0))
        with c.group(f"histogram-{sex}"):
            c.path(k.pts(outline, True), stroke="none", fill=fill, fill_opacity=0.38)
            c.path(k.pts(outline), stroke=edge, width=k.LW, stroke_dasharray=dash, stroke_linejoin="round")
    for sex in ("men", "women"):
        fill, edge, dash = style[sex]
        r = stats[sex]
        mean, sd = float(r["mean_cm"]), float(r["sd_cm"])
        curve = [(px(v / 4), py(100 * BIN * h.phi((v / 4 - mean) / sd) / sd)) for v in range(lo * 4, hi * 4 + 1)]
        with c.group(f"normal-curve-{sex}"):
            c.path(k.pts(curve), stroke=k.INK, width=1.1, stroke_dasharray=dash)
    h.axes(c, x0, y0, x1, y1, px, py, xticks=range(140, 201, 10), yticks=range(0, top + 1, 4))
    c.text((x0 + x1) / 2, y0 + 25, "height (cm)", anchor="middle")
    h.ylabel(c, 14, (y0 + y1) / 2, "people in each 2 cm (%)")
    for sex, x, anchor in (("women", 46, "start"), ("men", 418, "end")):
        r = stats[sex]
        fill, edge, dash = style[sex]
        rows = [sex, f"n = {int(r['n']):,}", f"mean {float(r['mean_cm']):.1f} cm", f"SD {float(r['sd_cm']):.1f} cm"]
        for i, s in enumerate(rows):
            c.text(x, 174 + 10.2 * i, s, size=k.FS if i == 0 else k.FS_SMALL, weight="bold" if i == 0 else None,
                   anchor=anchor)
        sx = x if anchor == "start" else x - 24
        c.rect(sx, 213, 24, 8, fill=fill, fill_opacity=0.38)
        c.line(sx, 213, sx + 24, 213, stroke=edge, width=k.LW, stroke_dasharray=dash)
        c.line(sx, 217, sx + 24, 217, stroke=k.INK, width=1.1, stroke_dasharray=dash)


def main():
    h.args(download)
    c = k.Canvas(k.FULL, 11 * k.CM)
    binomial(c, 40.0, 118.0, 1, "a", 3, True)
    binomial(c, 136.0, 232.0, 2, "b", 130, False)
    binomial(c, 250.0, 418.0, 10, "c", 244, False)
    h.ylabel(c, 14, 69, "share of people (%)")
    c.text((40 + 418) / 2, 137, "number of “tall” alleles", anchor="middle")
    heights(c)
    c.save("assets/svg/ch06-bell-curves.svg")


if __name__ == "__main__":
    main()
