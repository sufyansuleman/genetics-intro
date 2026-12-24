"""Figure 6.7: two genome-wide association studies of height (GIANT), real data.

a: Lango Allen et al. (2010), GWAS Catalog GCST000817 (no positions; matched by SNP name to file b).
b: Yengo et al. (2022), GCST90245992, European ancestry without 23andMe, GRCh37.
--download keeps one SNP per 0.2 mm cell of the drawn plot in data/figures/ch06-gwas-points.csv and counts
significant SNPs and one-million-base windows from all SNPs. The points are drawn as one 600 dpi image;
axes, labels and the threshold line are vector. Needs numpy and Pillow (pandas for --download).
"""
import base64
import io
import math

import numpy as np
from PIL import Image, ImageDraw

import ch06_common as h
import kit as k

BASE = "https://ftp.ebi.ac.uk/pub/databases/gwas/summary_statistics/"
URL_A = BASE + "GCST000001-GCST001000/GCST000817/GIANT_HEIGHT_LangoAllen2010_publicrelease_HapMapCeuFreq.txt.gz"
URL_B = BASE + "GCST90245001-GCST90246000/GCST90245992/GCST90245992_buildGRCh37.tsv"
P_LINE = 5e-8
# GRCh37 chromosome lengths (bp), chromosomes 1-22
LENGTHS = [249250621, 243199373, 198022430, 191154276, 180915260, 171115067, 159138663, 146364022, 141213431,
           135534747, 135006516, 133851895, 115169878, 107349540, 102531392, 90354753, 81195210, 78077248,
           59128983, 63025520, 48129895, 51304566]
GAP = 8e6  # space between chromosomes, bp
OFFSET = [sum(LENGTHS[:i]) + GAP * i for i in range(22)]
TOTAL = OFFSET[-1] + LENGTHS[-1]
# plot areas in pt: left, right, then bottom, top and largest value of each panel
X0, X1 = 38.0, 420.0
PANELS = {"a": (138.0, 24.0, 60), "b": (308.0, 180.0, 100)}
CELL = 0.2 / 25.4 * 72  # 0.2 mm in pt
# nearest genes of two well-known signals (GRCh37)
GENES = [("ZBTB38", 3, 141_100_000), ("GDF5", 20, 34_020_000)]


def xpos(chrom, bp):
    return X0 + 2 + (X1 - X0 - 4) * (np.asarray(OFFSET)[np.asarray(chrom) - 1] + bp) / TOTAL


def ypos(panel, v):
    y0, y1, top = PANELS[panel]
    return y0 - (y0 - y1) * np.minimum(v, top) / top


def minus_log10(p, beta, se):
    """-log10 P; values stored as 0 are recalculated from effect / standard error."""
    out = np.empty(len(p))
    small = p < 1e-300
    out[~small] = -np.log10(p[~small])
    z = np.abs(beta[small] / se[small])
    out[small] = (z * z / 2 + np.log(z) + 0.5 * math.log(2 * math.pi) - math.log(2)) / math.log(10)
    return out


def download(raw):
    import pandas as pd
    b = pd.read_csv(h.fetch(URL_B, raw / "b.tsv"), sep="\t",
                    usecols=["chromosome", "base_pair_location", "beta", "standard_error", "p_value", "variant_id", "n"])
    b = b[b.chromosome.astype(str).isin([str(i) for i in range(1, 23)])].copy()
    b["chromosome"] = b.chromosome.astype(int)
    b["y"] = minus_log10(b.p_value.to_numpy(float), b.beta.to_numpy(float), b.standard_error.to_numpy(float))
    a = pd.read_csv(h.fetch(URL_A, raw / "a.txt.gz"), sep=r"\s+", usecols=["MarkerName", "p", "N"])
    n_a, n_file = int(a.N.max()), len(a)
    a = a.dropna(subset=["p"]).merge(b[["variant_id", "chromosome", "base_pair_location"]],
                                     left_on="MarkerName", right_on="variant_id")
    a = a.drop_duplicates("MarkerName")
    a["y"] = -np.log10(a.p.to_numpy(float))
    stats, points = [], []
    for panel, d, sig in (("a", a, a.p < P_LINE), ("b", b, b.y > -math.log10(P_LINE))):
        win = d.chromosome.to_numpy() * 1000 + d.base_pair_location.to_numpy() // 1_000_000
        n_max = n_a if panel == "a" else int(b.n.max())
        stats.append([panel, len(d), n_file if panel == "a" else len(b), n_max, int(sig.sum()), len(np.unique(win)),
                      len(np.unique(win[sig.to_numpy()])), int((d.y > PANELS[panel][2]).sum()), f"{d.y.max():.1f}"])
        x = xpos(d.chromosome.to_numpy(), d.base_pair_location.to_numpy())
        over = d.y.to_numpy() > PANELS[panel][2]
        key = (np.round(x / CELL).astype(np.int64) * 100000
               + np.where(over, 99999, np.round(ypos(panel, d.y.to_numpy()) / CELL).astype(np.int64)))
        order = np.argsort(-d.y.to_numpy(), kind="stable")  # keep the strongest SNP of each cell
        keep = order[np.unique(key[order], return_index=True)[1]]
        t = d.iloc[np.sort(keep)]
        points += [[panel, c, round(p / 1000), f"{v:.2f}"] for c, p, v in
                   zip(t.chromosome, t.base_pair_location, t.y)]
    note = ["GIANT height: GCST000817 (a) and GCST90245992 (b), GWAS Catalog, read 2026-12-24",
            "one SNP kept per 0.2 mm cell of the drawn plot; counts in ch06-gwas-stats.csv use all SNPs"]
    h.write("ch06-gwas-points.csv", note, ["panel", "chromosome", "position_kb", "minus_log10_p"], points)
    h.write("ch06-gwas-stats.csv", note[:1],
            ["panel", "snps_plotted", "snps_in_file", "largest_n", "snps_below_5e-8", "windows_1Mb",
             "windows_with_signal", "snps_above_axis", "largest_minus_log10_p"], stats)


def points_image(data):
    """One transparent 600 dpi image with the points of both panels; returns (png, x, y, w, h) in pt."""
    ix, iy = X0, 18.0
    w, hh = X1 - X0, PANELS["b"][0] + 1 - iy
    scale, ss = 600 / 72, 3
    size = (round(w * scale), round(hh * scale))
    im = Image.new("RGBA", (size[0] * ss, size[1] * ss), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    s = scale * ss
    colors = [k.BLUE, "#8A8A8A"]
    r = 0.75
    for panel, chrom, x, y, over in data:
        u, v = (x - ix) * s, (y - iy) * s
        col = colors[(chrom + 1) % 2]
        if over:  # triangle at the top for a value beyond the axis
            t = 1.7
            d.polygon([(u, v - t * s), (u - t * s, v + 0.8 * t * s), (u + t * s, v + 0.8 * t * s)], fill=col)
        else:
            d.ellipse([u - r * s, v - r * s, u + r * s, v + r * s], fill=col)
    im = im.resize(size, Image.LANCZOS)
    # few colors keep the file small
    a = np.array(im)
    a[..., 3] = (np.round(a[..., 3] / 51) * 51).astype(np.uint8)
    blue = a[..., 2].astype(int) - a[..., 0].astype(int) > 60
    for mask, col in ((blue, k.BLUE), (~blue, colors[1])):
        a[mask, :3] = [int(col[i:i + 2], 16) for i in (1, 3, 5)]
    a[a[..., 3] == 0] = 0
    buf = io.BytesIO()
    Image.fromarray(a, "RGBA").quantize(16, method=Image.FASTOCTREE).save(buf, "PNG", optimize=True, dpi=(600, 600))
    return buf.getvalue(), ix, iy, size[0] / scale, size[1] / scale


def main():
    h.args(download)
    rows = h.read("ch06-gwas-points.csv")
    stats = {r["panel"]: r for r in h.read("ch06-gwas-stats.csv")}
    data, peaks = [], {}
    for r in rows:
        panel, chrom, bp, v = r["panel"], int(r["chromosome"]), int(r["position_kb"]) * 1000, float(r["minus_log10_p"])
        data.append((panel, chrom, float(xpos(chrom, bp)), float(ypos(panel, v)), v > PANELS[panel][2]))
        for gene, gc, gp in GENES:
            if chrom == gc and abs(bp - gp) < 500_000 and v > peaks.get((panel, gene), (0,))[0]:
                peaks[panel, gene] = (v, data[-1][2], data[-1][3])
    for key, (v, x, y) in peaks.items():
        print(key, "-log10 P =", v)
    c = k.Canvas(k.FULL, 12 * k.CM)
    png, ix, iy, w, hh = points_image(data)
    with c.group("points"):
        c.add(f'<image x="{k.num(ix)}" y="{k.num(iy)}" width="{k.num(w)}" height="{k.num(hh)}" '
              f'preserveAspectRatio="none" href="data:image/png;base64,{base64.b64encode(png).decode()}"/>')
    for panel, year, ptop in (("a", 2010, 11), ("b", 2022, 167)):
        y0, y1, top = PANELS[panel]
        c.panel(3, ptop, panel)
        n = {"a": 133653, "b": 1597374}[panel]  # sample sizes of the two publications
        c.text(14, ptop, f"{n:,} people, {year}", size=k.FS_LARGE)
        h.axes(c, X0, y0, X1, y1, None, lambda v: float(ypos(panel, v)), yticks=range(0, top + 1, 20 if top > 60 else 10))
        with c.group(f"chromosome-labels-{panel}"):
            for i in range(22):
                if i + 1 in (13, 15, 17, 19, 21):
                    continue
                c.text(float(xpos(i + 1, LENGTHS[i] / 2)), y0 + 10.5, str(i + 1), size=k.FS_SMALL, anchor="middle")
        line = float(ypos(panel, -math.log10(P_LINE)))
        c.line(X0, line, X1, line, stroke=k.INK, width=k.LW, stroke_dasharray="3.5 2.2")
        h.ylabel(c, 12, (y0 + y1) / 2, "strength of evidence, −log₁₀ P")
    c.text((X0 + X1) / 2, PANELS["b"][0] + 23, "chromosome", anchor="middle")
    # threshold label and gene names
    for panel in "ab":
        for gene, _, _ in GENES:
            v, x, y = peaks[panel, gene]
            tx, ty = LABELS[panel, gene]
            c.text(tx, ty, gene, italic=True, size=k.FS_SMALL, anchor="middle")
            c.leader([(tx, ty + 2.5), (x, y - 2.2)], dot=False, stroke=k.INK)
    c.save("assets/svg/ch06-gwas.svg")
    size = (k.ROOT / "assets/svg/ch06-gwas.svg").stat().st_size
    print(f"{size / 1e6:.2f} MB")


# label positions (center x, baseline y), chosen in free space above each signal
LABELS = {("a", "ZBTB38"): (112.0, 36.0), ("a", "GDF5"): (385.0, 36.0),
          ("b", "ZBTB38"): (140.0, 172.0), ("b", "GDF5"): (385.0, 172.0)}


if __name__ == "__main__":
    main()
