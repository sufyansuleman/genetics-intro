"""Figure 2.2: HBB to scale (gene, first RNA copy, mRNA) and the two splice patterns of CALCA.

Positions from NCBI records NG_059281.1 and NM_000518.5 (HBB), NM_001741.3 and NM_001033953.3 (CALCA),
checked against the records on 2026-12-24.
"""
import kit as k
from ch02_common import arrow

GENE = 1608  # bp
EXONS = [(0, 142), (272, 495), (1345, 1608)]  # exons within the gene, 0-based half open
UTR = [(0, 50), (1474, 1608)]  # untranslated parts within the gene
MRNA = [(0, 142), (142, 365), (365, 628)]
MRNA_CODING = (50, 494)

X0, WIDTH = 62.0, 352.0
S = WIDTH / GENE
H = 16.0
BLUE_UTR, ORANGE_UTR = k.tint(k.BLUE, 0.6), k.tint(k.ORANGE, 0.6)


def segments(a, b, coding):
    """Split (a, b) at the coding limits into (start, end, is_coding)."""
    cuts = [a] + [p for p in coding if a < p < b] + [b]
    return [(s, e, coding[0] <= s < coding[1]) for s, e in zip(cuts, cuts[1:])]


def exon(c, start, end, coding, y, dark, light, x0=X0):
    for s, e, cod in segments(start, end, coding):
        h = H if cod else H / 2
        c.rect(x0 + s * S, y - h / 2, (e - s) * S, h, fill=dark if cod else light,
               stroke=k.shade(dark, 0.25), width=k.LW_THIN)


def panel_a(c):
    c.panel(4, 12, "a")
    y1, y2, y3 = 46.0, 101.0, 154.0
    coding_gene = (50, 1474)
    c.text(4, y1 + 3, "DNA")
    c.lines(4, y2 - 2, ["first RNA", "copy"])
    c.text(4, y3 + 3, "mRNA")
    # gene
    with c.group("hbb-gene"):
        c.line(X0 - 14, y1, X0 + WIDTH + 8, y1, stroke=k.BLUE, width=1.6)
        for a, b in EXONS:
            exon(c, a, b, coding_gene, y1, k.BLUE, BLUE_UTR)
    with c.group("promoter"):
        c.path(k.pts([(X0, y1 - 9), (X0, y1 - 29), (X0 + 9, y1 - 29)]), stroke=k.INK, width=k.LW_DATA)
        arrow(c, [(X0 + 8, y1 - 29), (X0 + 17, y1 - 29)], stroke=k.INK)
        c.text(X0 + 21, y1 - 26, "promoter")
    for i, (a, b) in enumerate(EXONS):
        xm = X0 + (a + b) / 2 * S
        c.text(xm, y1 - 13, f"exon {i + 1}", anchor="middle")
        c.text(xm, y1 + 19, f"{b - a}", anchor="middle", size=k.FS_SMALL)
    for i, (a, b, n) in enumerate(((142, 272, "intron 1"), (495, 1345, "intron 2"))):
        xm = X0 + (a + b) / 2 * S
        if i:
            c.text(xm, y1 - 6, f"{n}, {b - a} bp", anchor="middle", size=k.FS_SMALL, fill=k.GRAY)
        else:
            c.text(xm, y1 - 13, n, anchor="middle", size=k.FS_SMALL, fill=k.GRAY)
            c.text(xm, y1 + 19, f"{b - a}", anchor="middle", size=k.FS_SMALL, fill=k.GRAY)
    c.scalebar(X0 + WIDTH - 200 * S, 12, 200 * S, "200 bp")
    arrow(c, [(30, y1 + 9), (30, y2 - 17)])
    c.text(35, (y1 + y2) / 2, "transcription", size=k.FS_SMALL, fill=k.GRAY)
    # first RNA copy
    with c.group("first-rna-copy"):
        c.line(X0, y2, X0 + WIDTH, y2, stroke=k.ORANGE, width=1.6)
        for a, b in EXONS:
            exon(c, a, b, coding_gene, y2, k.ORANGE, ORANGE_UTR)
    with c.group("splicing-guides"):
        for (a, b), (m0, m1) in zip(EXONS, MRNA):
            for gx, mx in ((a, m0), (b, m1)):
                c.line(X0 + gx * S, y2 + H / 2 + 1, X0 + mx * S, y3 - H / 2 - 1, stroke=k.MIDGRAY, width=k.LW_THIN)
    arrow(c, [(30, y2 + 16), (30, y3 - 9)])
    c.text(35, (y2 + y3) / 2 + 8, "splicing", size=k.FS_SMALL, fill=k.GRAY)
    # mRNA
    end = X0 + 628 * S
    with c.group("mrna"):
        for a, b in MRNA:
            exon(c, a, b, MRNA_CODING, y3, k.ORANGE, ORANGE_UTR)
        c.line(X0 - 5, y3, X0, y3, stroke=k.ORANGE, width=1.6)
        c.circle(X0 - 8, y3, 3.6, fill=k.ORANGE, stroke=k.shade(k.ORANGE, 0.4))
        c.line(end, y3, end + 6, y3, stroke=k.ORANGE, width=1.6)
        c.text(end + 7, y3 + 3, "AAAA…", mono=True, fill=k.shade(k.ORANGE, 0.25))
    c.text(X0 - 8, y3 + 21, "cap", anchor="middle")
    c.text(end + 36, y3 + 3, "poly-A tail")
    for pos, anchor, rows, tx in ((50, "start", ["start codon", "at letter 51"], X0 + 20),
                                  (494, "start", ["stop codon ends", "at letter 494"], X0 + 494 * S - 4)):
        xx = X0 + pos * S
        c.leader([(tx + 2, y3 + 18), (xx, y3 + 9)])
        c.lines(tx, y3 + 27, rows, size=k.FS_SMALL, anchor=anchor)
    c.text(end + 112, y3 + 3, "628 letters", size=k.FS_SMALL, fill=k.GRAY)
    # key
    ky = 195.0
    with c.group("key"):
        kx = X0 + 160
        c.rect(kx, ky - 11, 16, 12, fill=k.BLUE)
        c.rect(kx + 17, ky - 11, 16, 12, fill=k.ORANGE)
        c.text(kx + 38, ky - 2, "coding")
        c.rect(kx + 82, ky - 8, 16, 6, fill=BLUE_UTR)
        c.rect(kx + 99, ky - 8, 16, 6, fill=ORANGE_UTR)
        c.text(kx + 120, ky - 2, "untranslated")


def panel_b(c):
    c.panel(4, 212, "b")
    y = 260.0
    # (number, x, width); introns shortened, block widths not to scale
    blocks = [(1, 14, 26), (2, 62, 26), (3, 110, 30), (4, 164, 38), (5, 226, 30), (6, 278, 34)]
    fill = {1: k.tint(k.BLUE, 0.55), 2: k.tint(k.BLUE, 0.55), 3: k.tint(k.BLUE, 0.55), 4: k.tint(k.BLUE, 0.85),
            5: k.BLUE, 6: k.BLUE}
    X = {n: (x, x + w) for n, x, w in blocks}
    with c.group("calca-gene"):
        c.line(6, y, 320, y, stroke=k.BLUE, width=1.6)
        for n in range(1, 6):  # shortened introns
            xm = (X[n][1] + X[n + 1][0]) / 2
            c.rect(xm - 3, y - 3, 6, 6, fill=k.WHITE)
            for dx in (-2.5, 2.5):
                c.line(xm + dx - 2, y + 4.5, xm + dx + 2, y - 4.5, stroke=k.BLUE, width=k.LW)
        for n, x, w in blocks:
            c.rect(x, y - 9, w, 18, fill=fill[n], stroke=k.shade(k.BLUE, 0.3))
            c.text(x + w / 2, y + 3.2, str(n), anchor="middle", weight="bold",
                   size=k.FS_LARGE, fill=k.WHITE if n > 4 else k.INK)
    c.text(322, y + 3, "CALCA", italic=True)

    def splice(pairs, up, dash=None):
        s = -1 if up else 1
        for a, b in pairs:
            x1, x2 = X[a][1], X[b][0]
            c.path(k.pts([(x1, y + s * 9), ((x1 + x2) / 2, y + s * (21 if b - a == 1 else 29)), (x2, y + s * 9)]),
                   stroke=k.ORANGE, width=k.LW_DATA, stroke_dasharray=dash)

    with c.group("splicing-thyroid"):
        splice([(1, 2), (2, 3), (3, 4)], True)
        c.text(14, y - 35, "thyroid cell, exons 1, 2, 3, 4")
    with c.group("splicing-nerve"):
        splice([(1, 2), (2, 3), (3, 5), (5, 6)], False)
        c.text(14, y + 45, "nerve cell, exons 1, 2, 3, 5, 6")

    def protein(x, py, total, first, last, gid):
        u = 0.66  # pt per amino acid
        with c.group(gid):
            c.rect(x, py - 5.5, total * u, 11, fill=k.tint(k.GREEN, 0.65), stroke=k.shade(k.GREEN, 0.35),
                   width=k.LW_THIN, rx=3)
            c.rect(x + (first - 1) * u, py - 5.5, (last - first + 1) * u, 11, fill=k.shade(k.GREEN, 0.15),
                   stroke=k.shade(k.GREEN, 0.5), width=k.LW_THIN)
    
    px = 322.0
    top, bot = y - 41, y + 41
    protein(px, top, 141, 85, 116, "protein-calcitonin")
    c.text(422, top - 11, "calcitonin, 32 amino acids", anchor="end", size=k.FS_SMALL)
    arrow(c, [(176, top - 2), (px - 6, top)], curve=False)
    protein(px, bot, 128, 83, 119, "protein-cgrp")
    c.text(422, bot + 17, "CGRP, 37 amino acids", anchor="end", size=k.FS_SMALL)
    arrow(c, [(176, bot + 1), (px - 6, bot)], curve=False)


def main():
    c = k.Canvas(k.FULL, 325)
    panel_a(c)
    panel_b(c)
    c.save("assets/svg/ch02-gene-parts.svg")


if __name__ == "__main__":
    main()
