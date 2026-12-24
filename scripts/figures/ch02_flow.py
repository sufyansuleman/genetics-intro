"""Figure 2.1: from the HBB gene to hemoglobin in one developing red blood cell (schematic, not to scale)."""
import math

import kit as k
from ch02_common import DNA_EDGE, PROT_EDGE, RNA_EDGE, arrow, tube

NX, NY, NR = 100.0, 130.0, 90.0
ALPHA, BETA = k.tint(k.GREEN, 0.55), k.shade(k.GREEN, 0.1)


def rna(c, d, w=2.2):
    tube(c, d, k.ORANGE, w, edge=RNA_EDGE)


def cap(c, x, y):
    c.circle(x, y, 3.0, fill=k.ORANGE, stroke=RNA_EDGE, width=k.LW)


def stage(c, x, y, s, anchor="middle"):
    c.text(x, y, s, anchor=anchor, weight="bold", size=k.FS)


def cell(c):
    with c.group("cell"):
        c.ellipse(163, 128, 159, 124, fill="#F9F1EF", stroke=k.shade("#C9A98A", 0.25), width=1.2)
    with c.group("nucleus"):
        c.circle(NX, NY, NR, fill=k.tint(k.BLUE, 0.92), stroke=k.shade(k.BLUE, 0.2), width=1.1)
        c.circle(NX, NY, NR - 3.5, stroke=k.shade(k.BLUE, 0.2), width=0.6)
    with c.group("nuclear-pore"):
        px, py = NX + math.sqrt(NR ** 2 - 42 ** 2) - 1, NY + 42
        c.circle(px - 0.5, py, 8, fill=k.tint(k.BLUE, 0.92))
        for dy in (-8.5, 8.5):
            c.ellipse(px - 1 + (1.5 if dy < 0 else -3.5), py + dy, 4.5, 3, fill=k.MIDGRAY, stroke=k.GRAY, width=k.LW_THIN)
    return px, py


def transcription(c):
    with c.group("chromosome-loop"):
        loop = [(18, 122), (23, 101), (33, 85), (48, 75), (64, 76), (69, 89), (58, 99), (43, 101), (37, 111), (50, 116)]
        tube(c, k.smooth(loop), k.BLUE, 1.6, edge=DNA_EDGE)
        for x, y, turn in ((24, 100, -68), (45, 77, -24), (67, 84, 68), (53, 100, 170)):
            k.nucleosome(c, x, y, 6.5, turn)
    k.dna_helix(c, 50, 116, 112, 8.5, 34, horizontal=True, tube=2.6)
    with c.group("rna-polymerase"):
        c.ellipse(119, 116, 15, 15, fill=k.LIGHTGRAY, stroke=k.GRAY, fill_opacity="0.93")
    with c.group("growing-rna"):
        rna(c, "M119 112 C120 96 104 90 112 78 C120 66 138 74 140 60")
        cap(c, 140, 60)
    stage(c, 106, 56, "transcription")


def splicing(c):
    with c.group("unspliced-rna"):
        cap(c, 30, 160)
        tube(c, "M33 160 L58 160", k.ORANGE, 5, edge=RNA_EDGE)
        c.path("M58 160 C62 156 48 134 68 135 C90 136 72 156 78 160", stroke=k.ORANGE, width=1.3)
        tube(c, "M78 160 L104 160", k.ORANGE, 5, edge=RNA_EDGE)
    stage(c, 67, 176, "splicing")
    arrow(c, [(98, 171), (112, 182), (128, 181)])


def export(c, px, py):
    with c.group("mrna-leaving-the-nucleus"):
        rna(c, f"M134 {py + 8} C150 {py + 8} 160 {py} {k.num(px)} {py} L{k.num(px + 22)} {py}", 3.0)
        cap(c, px + 24, py)
        c.text(134, py + 22, "AAAA", size=k.FS_SMALL, mono=True, anchor="middle", fill=RNA_EDGE)
    stage(c, px + 16, py + 22, "export")
    arrow(c, [(px + 30, py - 2), (219, 158), (206, 122)])


def ribosome(c, x, y, n, rnd):
    """Ribosome on the mRNA at (x, y) with a chain of n residues."""
    with c.group("ribosome"):
        c.ellipse(x, y + 7, 12, 6, fill=k.LIGHTGRAY, stroke=k.GRAY, width=k.LW_THIN)
        c.ellipse(x, y - 9, 13.5, 11, fill="#E4E4E4", stroke=k.GRAY, width=k.LW_THIN)
    pts = [(x, y - 9)]
    for i in range(1, n):
        pts.append((x + 5.5 * math.sin(i * 1.15), y - 9 - 5.0 * i))
    k.protein_chain(c, pts, r=2.7)


def translation(c):
    y = 108.0
    with c.group("translated-mrna"):
        rna(c, f"M194 {y} L290 {y}", 2.2)
        cap(c, 193, y)
        c.text(292, y + 3, "AAAA", size=k.FS_SMALL, mono=True, fill=RNA_EDGE)
    rnd = k.rng(2)
    for x, n in ((209, 4), (240, 7), (273, 11)):
        ribosome(c, x, y, n, rnd)
    stage(c, 244, 134, "translation")


def globin(c, cx, cy, fill, r, seed, width=6.0):
    """A folded globin chain as a compact tube."""
    u = [(-0.75, 0.55), (-0.85, -0.2), (-0.35, -0.75), (0.1, -0.2), (-0.35, 0.15), (-0.1, 0.75), (0.5, 0.65),
         (0.8, 0.1), (0.35, -0.05), (0.2, -0.65), (0.75, -0.65)]
    a = seed * math.pi / 2
    p = [(cx + r * (x * math.cos(a) - y * math.sin(a)), cy + r * (x * math.sin(a) + y * math.cos(a))) for x, y in u]
    tube(c, k.smooth(p), fill, width, edge=PROT_EDGE)


def products(c):
    with c.group("folded-beta-globin"):
        globin(c, 376, 54, BETA, 25, 0)
        c.text(376, 93, "β-globin", anchor="middle")
    with c.group("hemoglobin"):
        hx, hy = 377.0, 172.0
        for dx, dy, fill, name, seed in ((-17, -17, ALPHA, "α", 1), (17, -17, BETA, "β", 2),
                                         (-17, 17, BETA, "β", 3), (17, 17, ALPHA, "α", 0)):
            c.circle(hx + dx, hy + dy, 17.5, fill=k.tint(fill, 0.55), stroke=PROT_EDGE, width=k.LW_THIN)
            globin(c, hx + dx, hy + dy, fill, 13, seed, 4.0)
            c.circle(hx + dx, hy + dy, 7, fill=k.WHITE, stroke=PROT_EDGE, width=k.LW_THIN)
            c.text(hx + dx, hy + dy + 3, name, size=k.FS_LARGE, anchor="middle", weight="bold")
        c.text(hx, 221, "hemoglobin", anchor="middle")
    arrow(c, [(284, 55), (320, 40), (346, 46)])
    stage(c, 318, 29, "folding")
    arrow(c, [(377, 101), (377, 132)])


def main():
    c = k.Canvas(k.FULL, 255.1)
    px, py = cell(c)
    transcription(c)
    splicing(c)
    export(c, px, py)
    translation(c)
    products(c)
    with c.group("labels"):
        c.text(NX, 33, "nucleus", anchor="middle")
        c.text(256, 215, "cytoplasm", anchor="middle")
        c.text(6, 30, "chromosome")
        c.leader([(26, 34), (44, 72)])
        c.text(149, 102, "DNA", anchor="start")
        c.leader([(154, 105), (148, 110)])
        c.text(147, 70, "RNA")
        c.text(298, 126, "mRNA", anchor="middle")
    c.save("assets/svg/ch02-dna-rna-protein.svg")


if __name__ == "__main__":
    main()
