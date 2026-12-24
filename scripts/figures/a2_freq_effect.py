"""Figure A2.1: frequency and odds ratio of variants for type 2 diabetes.

Small circles: the 1,289 signals of Suzuki et al. (2024), Supplementary Table 4 (CC BY 4.0), multi-ancestry,
fixed-effects odds ratio per risk allele. Named points: values typed in below from the papers. Curves: smallest
odds ratio found half of the time at P = 5e-8, OR = exp(5.45 x sqrt(2 / (p (1 - p) N))), N = effective sample.
"""
import math

import a2_common as h
import kit as k

S4 = ("https://static-content.springer.com/esm/art%3A10.1038%2Fs41586-024-07019-6/MediaObjects/"
      "41586_2024_7019_MOESM3_ESM.xlsx")
# effective sample sizes: WTCCC 4/(1/1924 + 1/2938), and Suzuki et al. Supplementary Table 2, total
N2007, N2024 = 4650.5, 1246658
# name, kind, frequency of the risk allele (%), odds ratio, 95% CI low, high, source
NAMED = [
    ("TCF7L2", "variant", 22.9, 1.307, 1.299, 1.316, "suzuki2024 Table S4, rs7903146"),
    ("CCND2", "variant", 98.2, 1.590, 1.547, 1.635, "suzuki2024 Table S4, rs76895963"),
    ("PAX4", "variant", 2.94, 1.388, 1.358, 1.420, "suzuki2024 Table S4, rs2233580"),
    ("HNF1A", "variant", 0.18, 5.48, 2.83, 10.61, "estrada2014 abstract, p.E508K, 0.36% of controls carry it"),
    # carriers / (2 x people)
    ("GIGYF1", "burden", 100 * 64 / (2 * 184972), 6.10, 3.51, 10.61,
     "zhao2021, 64 carriers among 184,972 (Supplementary Data 6)"),
    ("MODY genes", "burden", 100 * 16 / (2 * 38566), 21.0, 12.5, 35.2,
     "goodrich2021 Table 1, 16 carriers among 38,566 (UK Biobank)"),
    ("TBC1D4", "two copies", 17.0, 10.3, None, None, "moltke2014 abstract, no interval given there"),
]


def download(raw):
    import openpyxl
    wb = openpyxl.load_workbook(h.fetch(S4, raw / "suz3.xlsx"), read_only=True)
    ws = wb["ST4"]
    ws.reset_dimensions()
    sig = []
    for r in ws.iter_rows(values_only=True):
        if len(r) > 10 and str(r[4]).startswith(("rs", "chr")) or len(r) > 10 and ":" in str(r[4]):
            sig.append(["signal", r[4], "signal", f"{100 * float(r[8]):.3f}", str(r[10]).split()[0], "", "",
                        "suzuki2024 Table S4"])
    assert len(sig) == 1289, len(sig)
    rows = sig + [["named", n, kind, f"{p:.4g}", o, lo or "", hi or "", src]
                  for n, kind, p, o, lo, hi, src in NAMED]
    h.write("a2-freq-effect.csv",
            ["Type 2 diabetes; frequency of the risk allele in percent, odds ratio per allele "
             "(TBC1D4: two copies); read 2026-12-24"],
            ["set", "name", "kind", "risk_allele_frequency_pct", "odds_ratio", "ci_low", "ci_high", "source"], rows)


X0, X1, TOP, BOTTOM = 40.0, 414.0, 16.0, 276.0
FMIN, FMAX, ORMAX = 0.005, 100.0, 40.0
X = h.log_map(FMIN, FMAX, X0, X1)
Y = h.log_map(1.0, ORMAX, BOTTOM, TOP)
MARK = dict(fill=k.ORANGE, stroke=k.INK, width=k.LW_THIN)


def curve(c, n, dash):
    points = []
    for i in range(601):
        f = FMIN * (99.0 / FMIN) ** (i / 600)
        p = f / 100
        o = math.exp(5.45 * math.sqrt(2 / (p * (1 - p) * n)))
        if o <= ORMAX:
            points.append((X(f), Y(o)))
    c.path(k.pts(points), stroke=k.GRAY, width=1.2, stroke_dasharray=dash)


def mark(c, kind, x, y):
    if kind == "burden":
        h.triangle(c, x, y, 3.6, **MARK)
    elif kind == "two copies":
        h.diamond(c, x, y, 4.4, **MARK)
    else:
        c.circle(x, y, 3.3, **MARK)


def main():
    h.args(download)
    rows = h.read("a2-freq-effect.csv")
    c = k.Canvas(k.FULL, 11 * k.CM)
    h.axes(c, X0, BOTTOM, X1, TOP, X, Y, xticks=(0.01, 0.1, 1, 10, 100),
           yticks=(1, 1.2, 1.5, 2, 3, 5, 10, 20, 40), xfmt=lambda v: f"{v:g}%", yfmt=lambda v: f"{v:g}")
    with c.group("minor-ticks"):
        for d in (0.001, 0.01, 0.1, 1, 10):
            for m in range(2, 10):
                if FMIN <= d * m <= FMAX:
                    c.line(X(d * m), BOTTOM, X(d * m), BOTTOM + 1.8, stroke=k.GRAY, width=k.LW_THIN)
    c.text((X0 + X1) / 2, BOTTOM + 25, "frequency of the risk allele (log scale)", anchor="middle")
    h.ylabel(c, 11, (TOP + BOTTOM) / 2, "odds ratio for type 2 diabetes (log scale)")
    with c.group("signals"):
        for r in rows:
            if r["set"] == "signal":
                c.circle(X(float(r["risk_allele_frequency_pct"])), Y(float(r["odds_ratio"])), 1.3, fill=k.BLUE,
                         fill_opacity=0.4)
    with c.group("curves"):
        curve(c, N2007, "5 2.5")
        curve(c, N2024, "1.5 2")
    named = {r["name"]: r for r in rows if r["set"] == "named"}
    with c.group("named"):
        for name, r in named.items():
            x = X(float(r["risk_allele_frequency_pct"]))
            y = Y(float(r["odds_ratio"]))
            if r["ci_low"]:
                h.vbar(c, x, Y(float(r["ci_low"])), Y(float(r["ci_high"])), color=k.INK)
            mark(c, r["kind"], x, y)
    with c.group("labels"):
        def at(name):
            r = named[name]
            return X(float(r["risk_allele_frequency_pct"])), Y(float(r["odds_ratio"]))

        def lab(x, y, gene, rest, anchor="start"):
            c.add(f'<text x="{k.num(x)}" y="{k.num(y)}" font-family="{k.SANS}" font-size="{k.FS_SMALL}" '
                  f'fill="{k.INK}" text-anchor="{anchor}"><tspan font-style="italic">{gene}</tspan>{rest}</text>')

        x, y = at("MODY genes")
        c.text(x + 8, y + 3, "MODY genes", size=k.FS_SMALL)
        x, y = at("GIGYF1")
        lab(x + 8, y - 2, "GIGYF1", "")
        c.text(x + 8, y + 8, "loss of function", size=k.FS_SMALL)
        x, y = at("HNF1A")
        lab(x + 6, y + 24, "HNF1A", "")
        c.text(x + 6, y + 34, "p.E508K", size=k.FS_SMALL)
        x, y = at("TBC1D4")
        lab(x + 6, y - 9, "TBC1D4", ", two copies", "end")
        for gene, tx, ty in (("PAX4", 0, -36), ("TCF7L2", 0, -52), ("CCND2", -22, -24)):
            x, y = at(gene)
            lab(x + tx, y + ty, gene, "", "middle")
            c.leader([(x + tx, y + ty + 3), (x, y - 6)], dot=False)
        c.text(X(0.21), Y(17), "sample of 2007", size=k.FS_SMALL, fill=k.INK)
        c.text(X(0.0056), Y(1.17), "sample of 2024", size=k.FS_SMALL, fill=k.INK)
    with c.group("key"):
        kx, ky = 262.0, 24.0
        items = [("signal", "signal from the 2024 study"), ("variant", "named variant"),
                 ("burden", "rare variants in a gene, pooled"), ("two copies", "effect of two copies")]
        for i, (kind, s) in enumerate(items):
            yy = ky + 12 * i
            if kind == "signal":
                c.circle(kx, yy - 3, 1.5, fill=k.BLUE, fill_opacity=0.6)
            else:
                mark(c, kind, kx, yy - 3)
            c.text(kx + 9, yy, s, size=k.FS_SMALL)
    c.save("assets/svg/a2-freq-effect-chart.svg")


if __name__ == "__main__":
    main()
