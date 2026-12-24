"""Figure A2.2: the FTO region on chromosome 16 and the variant rs1421085.

a: BMI association, Yengo et al. (2018), GWAS Catalog GCST006900 (GRCh37). P is stored as 0 near the peak, so
-log10 P is calculated from effect / standard error for every variant. r2 with rs1421085: Ensembl LD service,
1000 Genomes CEU. b: genes and exons from Ensembl GRCh37 (canonical transcripts).
c: schematic after Claussnitzer et al. (2015), N Engl J Med 373:895.
"""
import json
import math

import a2_common as h
import kit as k
from ch02_common import DNA_EDGE, PROT_EDGE, tube

BASE = "https://ftp.ebi.ac.uk/pub/databases/gwas/summary_statistics/GCST006001-GCST007000/GCST006900/"
FILE = "Meta-analysis_Locke_et_al+UKBiobank_2018_UPDATED.txt.gz"
REST = "https://grch37.rest.ensembl.org/"
JSON = "content-type=application/json"
LEAD, LO, HI = "rs1421085", 53_500_000, 55_100_000
GENES = ("FTO", "IRX3", "IRX5")
NOTE = ["a: Yengo et al. 2018, GWAS Catalog GCST006900, chromosome 16 53.5-55.1 million bases (GRCh37);",
        "minus_log10_p calculated from BETA/SE; r2 with rs1421085 from Ensembl REST, 1000GENOMES phase 3 CEU",
        "(empty = not returned, that is r2 below 0.05 or not computed). Read 2026-12-24."]


def download(raw):
    import numpy as np
    import pandas as pd
    d = pd.read_csv(h.fetch(BASE + FILE, raw / FILE), sep=r"\s+")
    d = d[(d.CHR == 16) & (d.POS >= LO) & (d.POS <= HI)].sort_values("POS")
    ld = json.loads(h.fetch(f"{REST}ld/human/{LEAD}/1000GENOMES:phase_3:CEU?window_size=500;{JSON}",
                            raw / "ld.json").read_text())
    r2 = {x["variation2"]: float(x["r2"]) for x in ld}
    r2[LEAD] = 1.0
    z = np.abs(d.BETA / d.SE).to_numpy()
    y = [-(math.log(math.erfc(v / math.sqrt(2))) if v < 30
           else -v * v / 2 - math.log(v) - 0.5 * math.log(math.pi / 2)) / math.log(10) for v in z]
    h.write("a2-fto-points.csv", NOTE, ["rsid", "position", "minus_log10_p", "r2"],
            [[s, p, f"{v:.2f}", f"{r2[s]:.3f}" if s in r2 else ""] for s, p, v in zip(d.SNP, d.POS, y)])
    rows = []
    for gene in GENES:
        g = json.loads(h.fetch(f"{REST}lookup/symbol/homo_sapiens/{gene}?expand=1;{JSON}",
                               raw / f"{gene}.json").read_text())
        t = next(t for t in g["Transcript"] if t["is_canonical"])
        rows.append([gene, "gene", g["start"], g["end"], g["strand"]])
        rows += [[gene, "exon", e["start"], e["end"], g["strand"]] for e in t["Exon"]]
    h.write("a2-fto-genes.csv", ["Ensembl REST, GRCh37, chromosome 16, canonical transcripts, read 2026-12-24"],
            ["gene", "feature", "start", "end", "strand"], rows)


# plot area shared by panels a and b
X0, X1 = 44.0, 416.0
TOP, BOTTOM, YMAX = 16.0, 150.0, 500
VAR = 53_800_954


def X(pos):
    return X0 + (X1 - X0) * (pos - LO) / (HI - LO)


def Y(v):
    return BOTTOM - (BOTTOM - TOP) * v / YMAX


BINS = [(0.0, "#D3E5F1"), (0.2, "#A6CBE3"), (0.4, "#6FAAD2"), (0.6, "#2E86C1"), (0.8, "#004A7C")]
EDGE = "#2B5F80"


def point(c, x, y, r2):
    if r2 is None:
        c.circle(x, y, 1.9, fill=k.LIGHTGRAY, stroke=k.INK, width=0.5)
        return
    col = [f for lo, f in BINS if r2 >= lo][-1]
    if r2 >= 0.8:
        h.diamond(c, x, y, 2.7, fill=col, stroke=k.INK, width=0.35)
    else:
        c.circle(x, y, 1.55, fill=col, stroke=EDGE, width=0.35)


def variant_mark(c, x, y, r=3.4):
    with c.group("variant"):
        h.diamond(c, x, y, r, fill=k.ORANGE, stroke=k.INK, width=k.LW)


def regional(c):
    rows = h.read("a2-fto-points.csv")
    c.panel(3, 11, "a")
    h.axes(c, X0, BOTTOM, X1, TOP, None, Y, yticks=range(0, YMAX + 1, 100))
    h.ylabel(c, 12, (TOP + BOTTOM) / 2, "−log₁₀ P for body mass index")
    pts = []
    for r in rows:
        r2 = float(r["r2"]) if r["r2"] else None
        v = float(r["minus_log10_p"])
        # a strong variant without an r2 value (three alleles) is shown as "no value", not as low r2
        if r2 is None and v <= 100:
            r2 = 0.0
        pts.append((r2 if r2 is not None else -1, X(int(r["position"])), Y(v), r2))
    with c.group("points"):
        for _, x, y, r2 in sorted(pts, key=lambda p: (p[0], -p[2])):
            point(c, x, y, r2)
    line = Y(-math.log10(5e-8))
    c.line(X0, line, X1, line, stroke=k.INK, width=k.LW_THIN, stroke_dasharray="3.5 2.2")
    c.text(X1, line - 4, "P = 5 × 10⁻⁸", size=k.FS_SMALL, anchor="end")
    with c.group("key"):
        x, y = 236.0, 24.0
        c.text(x, y, "r² with rs1421085", size=k.FS_SMALL)
        for i, (r2, s) in enumerate(((0.9, "0.8 to 1"), (0.7, "0.6 to 0.8"), (0.5, "0.4 to 0.6"),
                                     (0.3, "0.2 to 0.4"), (0.1, "below 0.2"), (None, "no value"))):
            col, row = divmod(i, 3)
            xx, yy = x + 4 + 64 * col, y + 12 + 11 * row
            point(c, xx, yy - 2.8, r2)
            c.text(xx + 7, yy, s, size=k.FS_SMALL)


def genes(c):
    rows = h.read("a2-fto-genes.csv")
    y = 215.0
    c.panel(3, 171, "b")
    with c.group("arcs"):
        targets = {r["gene"]: int(r["start" if r["strand"] == "1" else "end"]) for r in rows if r["feature"] == "gene"}
        for gene, label, top, lx in (("IRX3", "520,000 bases", 187.0, None), ("IRX5", "1.16 million bases", 167.0, None)):
            a, b = X(VAR), X(targets[gene])
            ctrl = y - 8 - (y - 8 - top) / 0.75
            c.path(f"M{k.num(a)} {y - 8} C{k.num(a + 8)} {k.num(ctrl)} {k.num(b - 8)} {k.num(ctrl)} "
                   f"{k.num(b)} {y - 8}", stroke=k.INK, width=k.LW)
            c.path(k.pts([(b, y - 7), (b - 2.8, y - 13.5), (b + 2.8, y - 13.5)], True), stroke="none", fill=k.INK)
            c.text((a + b) / 2, top - 3, label, size=k.FS_SMALL, anchor="middle")
    with c.group("genes"):
        c.line(X0, y, X1, y, stroke=k.GRAY, width=k.LW_THIN)
        for r in rows:
            a, b = X(int(r["start"])), X(int(r["end"]))
            if r["feature"] == "gene":
                c.rect(a, y - 2.5, b - a, 5, fill=k.tint(k.BLUE, 0.6), stroke=DNA_EDGE, width=k.LW_THIN)
            else:
                c.rect(a, y - 6, max(b - a, 0.9), 12, fill=k.BLUE)
        # arrowheads along each gene body point in the direction of reading
        for r in rows:
            if r["feature"] != "gene":
                continue
            a, b, s = X(int(r["start"])), X(int(r["end"])), int(r["strand"])
            start = a if s == 1 else b
            c.path(k.pts([(start, y + 6), (start, y + 11), (start + 8 * s, y + 11)]), width=k.LW)
            c.path(k.pts([(start + 12 * s, y + 11), (start + 7 * s, y + 8.6), (start + 7 * s, y + 13.4)], True),
                   stroke="none", fill=k.INK)
            c.text((a + b) / 2, y + 24, r["gene"], italic=True, anchor="middle")
    variant_mark(c, X(VAR), y - 3)
    c.text(X(VAR) - 6, y - 12, "rs1421085", size=k.FS_SMALL, anchor="end")
    # position axis
    ya = 247.0
    with c.group("position-axis"):
        c.line(X0, ya, X1, ya, stroke=k.GRAY, width=k.LW_THIN)
        for i in range(9):
            pos = LO + 200_000 * i
            c.line(X(pos), ya, X(pos), ya + 3, stroke=k.GRAY, width=k.LW_THIN)
            c.text(X(pos), ya + 11.5, f"{pos / 1e6:.1f}", size=k.FS_SMALL, anchor="middle")
        c.text((X0 + X1) / 2, ya + 23, "position on chromosome 16 (million bases, GRCh37)", anchor="middle")


def enhancer(c, x, y, w):
    with c.group("enhancer"):
        c.rect(x, y - 5, w, 10, fill=c.hatch(k.shade(k.BLUE, 0.2), 45, 3.0, 0.6, k.tint(k.BLUE, 0.75)),
               stroke=DNA_EDGE)


def rna(c, x, y, angle):
    with c.group("rna", transform=f"translate({k.num(x)} {k.num(y)}) rotate({angle})"):
        tube(c, "M0 0 C4 -5 8 5 12 0 C16 -5 19 3 22 0", k.ORANGE, 1.5)
        c.circle(0, 0, 2.0, fill=k.ORANGE, stroke=k.shade(k.ORANGE, 0.4), width=k.LW_THIN)


def allele_row(c, y, letter, bound, n_rna):
    """One row of panel c: DNA with the enhancer and the two genes, and the RNAs they give."""
    with c.group(f"allele-{letter}"):
        c.text(14, y + 3, f"allele {letter}", size=k.FS_LARGE)
        tube(c, f"M62 {y} L404 {y}", k.BLUE, 1.8)
        # break marks: the genes lie far from the enhancer
        for x in (200.0,):
            c.rect(x - 4, y - 5, 8, 10, fill=k.WHITE)
            c.line(x - 6, y + 5, x - 1, y - 5, stroke=k.INK, width=k.LW)
            c.line(x + 1, y + 5, x + 6, y - 5, stroke=k.INK, width=k.LW)
        enhancer(c, 92, y, 56)
        variant_mark(c, 120, y)
        c.text(120, y + 17, letter, size=k.FS, anchor="middle", weight="bold", mono=True)
        for name, x in (("IRX3", 232), ("IRX5", 326)):
            c.rect(x, y - 4.5, 44, 9, fill=k.BLUE, stroke=DNA_EDGE)
            c.text(x + 22, y + 17, name, italic=True, size=k.FS_SMALL, anchor="middle")
            spots = ((x + 4, y - 14, -12), (x + 30, y - 22, 14), (x + 10, y - 29, 8), (x + 38, y - 11, -20))
            for sx, sy, a in spots[:n_rna]:
                rna(c, sx, sy, a)
        if bound:
            c.path(k.smooth([(103, y - 6), (101, y - 17), (113, y - 24), (133, y - 23), (141, y - 14), (136, y - 6),
                             (120, y - 9)], closed=True), fill=k.tint(k.GREEN, 0.4), stroke=PROT_EDGE, width=k.LW)
            c.text(147, y - 17, "ARID5B", size=k.FS_SMALL)
        else:
            c.text(120, y - 12, "ARID5B cannot bind", size=k.FS_SMALL, anchor="middle")


def cells(c):
    c.panel(3, 291, "c")
    allele_row(c, 320.0, "T", True, 2)
    allele_row(c, 379.0, "C", False, 4)
    c.text(120, 292, "enhancer", size=k.FS_SMALL, anchor="middle")
    c.leader([(98, 295), (96, 317)], dot=False)
    c.text(398, 292, "RNA", size=k.FS_SMALL, anchor="end")


def main():
    h.args(download)
    c = k.Canvas(k.FULL, 402)
    regional(c)
    genes(c)
    cells(c)
    c.save("assets/svg/a2-fto-region.svg")


if __name__ == "__main__":
    main()
