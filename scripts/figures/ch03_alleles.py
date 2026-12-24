"""Figure 3.1: ABO alleles on the chromosome 9 pair, and six genotypes with their red blood cells.

Positions are GRCh38: chromosome length and centromere from data/figures/ch01-cytoband.tsv (UCSC),
ABO 9:133,233,278-133,276,024 from the Ensembl REST lookup (read 2026-12-24).
"""
import csv

import kit as k

ABO = (133233278, 133276024)

with open(k.ROOT / "data/figures/ch01-cytoband.tsv", encoding="utf-8") as f:
    bands = [r for r in csv.DictReader((x for x in f if not x.startswith("#")), delimiter="\t") if r["chrom"] == "chr9"]
LENGTH = max(int(r["end"]) for r in bands)
CEN = next(int(r["start"]) for r in bands if r["name"].startswith("q") and r["stain"] == "acen")
pos = sum(ABO) / 2 / LENGTH
print(f"ABO at {sum(ABO) / 2e6:.1f} of {LENGTH / 1e6:.1f} Mb, {100 * pos:.1f}% of the length")

c = k.Canvas(k.FULL, 7.6 * k.CM)

# ------------------------------------------------------------- a: the pair
c.panel(2, 11, "a")
c.text(47, 14, "chromosome 9", anchor="middle")
TOP, LEN, W = 24.0, 165.0, 11.0
XM, XF = 36.0, 58.0
for x, parent, allele, side in ((XM, "mother", "A", -1), (XF, "father", "O", 1)):
    k.chromosome(c, x, TOP, W, LEN, CEN / LENGTH * LEN, parent, edge=1.1)
    y = TOP + pos * LEN
    c.rect(x - W / 2, y - 1.6, W, 3.2, fill=k.INK)
    c.text(x + side * (W / 2 + 5), y + 3, allele, size=k.FS_LARGE, anchor="middle", italic=True)
c.lines(XM, TOP + LEN + 13, ["from the", "mother"], size=k.FS_SMALL, anchor="end")
c.lines(XF, TOP + LEN + 13, ["from the", "father"], size=k.FS_SMALL)
y = TOP + pos * LEN
c.text(84, y - 17, "ABO", size=k.FS_LARGE, italic=True)
c.text(84, y - 7, "gene", size=k.FS_LARGE)
c.leader([(83, y - 14), (XF + W / 2 - 1, y - 0.5)], stroke=k.INK)
cy = TOP + CEN / LENGTH * LEN
c.text(77, cy + 3, "centromere", size=k.FS_SMALL)
c.leader([(75, cy), (XF + 3, cy)])

# ------------------------------------------------------------- b: six genotypes
c.panel(128, 11, "b")


def red_cell(cx, cy, hw=17.0):
    """Red blood cell seen from the side: thick rim, thin middle."""
    d = (f"M{k.num(cx - hw)} {k.num(cy)} "
         f"C{k.num(cx - hw)} {k.num(cy - 10)} {k.num(cx - hw * 0.55)} {k.num(cy - 10)} {k.num(cx - hw * 0.35)} {k.num(cy - 7)} "
         f"C{k.num(cx - hw * 0.15)} {k.num(cy - 4)} {k.num(cx + hw * 0.15)} {k.num(cy - 4)} {k.num(cx + hw * 0.35)} {k.num(cy - 7)} "
         f"C{k.num(cx + hw * 0.55)} {k.num(cy - 10)} {k.num(cx + hw)} {k.num(cy - 10)} {k.num(cx + hw)} {k.num(cy)} "
         f"C{k.num(cx + hw)} {k.num(cy + 10)} {k.num(cx + hw * 0.55)} {k.num(cy + 10)} {k.num(cx + hw * 0.35)} {k.num(cy + 7)} "
         f"C{k.num(cx + hw * 0.15)} {k.num(cy + 4)} {k.num(cx - hw * 0.15)} {k.num(cy + 4)} {k.num(cx - hw * 0.35)} {k.num(cy + 7)} "
         f"C{k.num(cx - hw * 0.55)} {k.num(cy + 10)} {k.num(cx - hw)} {k.num(cy + 10)} {k.num(cx - hw)} {k.num(cy)} Z")
    c.path(d, fill="#E8B4A8", stroke="#8E3B2C", width=k.LW)


def antigen(kind, x, y, ang):
    """A antigen: filled triangle. B antigen: open circle. Both on a short stalk pointing outwards."""
    import math
    dx, dy = math.cos(ang), math.sin(ang)
    hx, hy = x + 6.5 * dx, y + 6.5 * dy
    c.line(x, y, hx, hy, width=k.LW)
    if kind == "A":
        tri = [(hx + 4.3 * dx, hy + 4.3 * dy), (hx - 3.3 * dy, hy + 3.3 * dx), (hx + 3.3 * dy, hy - 3.3 * dx)]
        c.path(k.pts(tri, True), fill=k.INK, stroke=k.INK, width=0.5)
    else:
        c.circle(hx + 2.4 * dx, hy + 2.4 * dy, 2.7, fill=k.WHITE, stroke=k.INK, width=0.9)


# surface points of the cell with the outward direction
import math
SPOTS = [(-11, -9.0, -1.83), (11, -9.0, -1.31), (-11, 9.0, 1.83), (11, 9.0, 1.31)]
GENO = [("AA", "A", "homozygous"), ("AO", "A", "heterozygous"), ("BB", "B", "homozygous"),
        ("BO", "B", "heterozygous"), ("AB", "AB", "heterozygous"), ("OO", "O", "homozygous")]
for i, (g, group, zyg) in enumerate(GENO):
    cx = 154 + i * 49.6
    with c.group(f"genotype-{g}"):
        for allele, parent, dx, side in ((g[0], "mother", -5.5, -1), (g[1], "father", 5.5, 1)):
            k.chromosome(c, cx + dx, 24, 7, 44, 14, parent, edge=1.0)
            c.rect(cx + dx - 3.5, 56, 7, 2.8, fill=k.INK)
            c.text(cx + dx + side * 8.5, 60.5, allele, anchor="middle", italic=True, size=k.FS_LARGE)
        c.text(cx, 84, g, anchor="middle", italic=True, size=k.FS_LARGE)
        red_cell(cx, 116)
        kinds = {"A": "AAAA", "B": "BBBB", "AB": "ABBA", "O": ""}[group]
        for kind, (sx, sy, ang) in zip(kinds, SPOTS):
            antigen(kind, cx + sx, 116 + sy, ang)
        c.text(cx, 153, f"group {group}", anchor="middle")
        c.text(cx, 165, zyg, anchor="middle", size=k.FS_SMALL)
with c.group("antigen-key"):
    antigen("A", 190, 196, -math.pi / 2)
    c.text(198, 194, "A antigen")
    antigen("B", 268, 196, -math.pi / 2)
    c.text(276, 194, "B antigen")
    c.text(330, 194, "red blood cell, side view", size=k.FS_SMALL, fill=k.GRAY)

c.save("assets/svg/ch03-alleles.svg")
