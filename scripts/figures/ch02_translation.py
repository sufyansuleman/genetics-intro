"""Figure 2.4: translation of HBB mRNA (NM_000518.5) at the start, during elongation and at the stop codon."""
import kit as k
from ch02_common import P3, P5, PROT_EDGE, arrow, tube

DX, GAP = 7.2, 3.0  # letter and codon spacing
STEP = 3 * DX + GAP
Y_MRNA, Y_CODON, Y_ANTI = 181.0, 176.5, 161.5
AA_R = 9.3
LARGE, SMALL, EDGE = "#E9E9E9", "#D9D9D9", "#8A8A8A"


def mono(c, x, y, s):
    c.text(x, y, s, mono=True, anchor="middle", size=k.FS, weight="bold")


def ribosome(c, mid):
    with c.group("large-subunit"):
        c.path(k.smooth([(mid - 40, 132), (mid - 36, 86), (mid - 16, 58), (mid + 14, 56), (mid + 36, 82),
                         (mid + 42, 130), (mid + 30, 162), (mid, 165.5), (mid - 28, 162)], True), stroke=EDGE, fill=LARGE)
    with c.group("small-subunit"):
        c.path(k.smooth([(mid - 40, 190), (mid - 26, 182), (mid, 181.5), (mid + 26, 182), (mid + 42, 190),
                         (mid + 22, 201), (mid - 22, 201)], True), stroke=EDGE, fill=SMALL)


def mrna(c, x0, codons, left, right):
    """Backbone from left to right with codons starting at x0; returns the codon centers."""
    centers = [x0 + DX + STEP * i for i in range(len(codons))]  # x0 = first letter
    with c.group("mrna"):
        tube(c, f"M{left} {Y_MRNA} L{right} {Y_MRNA}", k.ORANGE, 2.4)
        for cx, codon in zip(centers, codons):
            for j, b in enumerate(codon):
                mono(c, cx + DX * (j - 1), Y_CODON, b)
    with c.group("ends"):
        c.text(left - 2, Y_MRNA + 13, P5, weight="bold")
        c.text(right + 2, Y_MRNA + 13, P3, weight="bold", anchor="end")
    return centers


def trna(c, cx, anticodon, codon):
    """L-shaped tRNA standing on its codon; returns the end of the arm that carries the amino acid."""
    pairs = {("U", "A"), ("A", "U"), ("G", "C"), ("C", "G")}
    assert all((a, b) in pairs for a, b in zip(anticodon, codon)), (anticodon, codon)
    with c.group("trna"):
        tube(c, f"M{k.num(cx)} 150 L{k.num(cx)} 131 Q{k.num(cx)} 126 {k.num(cx - 5)} 126 L{k.num(cx - 12)} 126",
             k.tint(k.ORANGE, 0.45), 6.0, edge=k.shade(k.ORANGE, 0.2))
        c.rect(cx - 11.5, 151, 23, 13, fill=k.tint(k.ORANGE, 0.7), stroke=k.shade(k.ORANGE, 0.2),
               width=k.LW_THIN, rx=3)
        for j, b in enumerate(anticodon):
            mono(c, cx + DX * (j - 1), Y_ANTI, b)
            c.line(cx + DX * (j - 1), 165, cx + DX * (j - 1), 168.5, stroke=k.INK, width=1.0)
    return (cx - 12, 123)


def chain(c, points, names):
    with c.group("amino-acid-chain"):
        c.path(k.pts(points), stroke=PROT_EDGE, width=1.6)
        for (x, y), name in zip(points, names):
            r = AA_R if name else 4.6
            c.circle(x, y, r, fill=k.tint(k.GREEN, 0.6), stroke=PROT_EDGE, width=k.LW)
            if name:
                c.text(x, y + 2.9, name, size=k.FS_SMALL, anchor="middle")


def title(c, x, letter, word):
    c.panel(x, 12, letter)
    c.text(x + 11, 12, word, size=k.FS_LARGE)


def panel_a(c, px):
    title(c, px + 3, "a", "start")
    cx0 = px + 45
    ribosome(c, cx0 + STEP / 2)
    centers = mrna(c, cx0 - DX, ["AUG", "GUG", "CAU"], px + 7, px + 126)
    x, y = trna(c, centers[0], "UAC", "AUG")
    chain(c, [(x, y - 9)], ["Met"])
    c.text(centers[0] - 19, Y_ANTI, P3, anchor="middle", weight="bold", size=k.FS_SMALL)
    c.text(centers[0] + 17, Y_ANTI, P5, anchor="middle", weight="bold", size=k.FS_SMALL)
    with c.group("labels"):
        c.text(px + 4, 36, "large subunit")
        c.leader([(px + 30, 40), (px + 46, 70)])
        c.text(px + 137, 93, "tRNA", anchor="end")
        c.leader([(px + 114, 96), (centers[0] + 4, 137)])
        c.text(px + 137, 214, "small subunit", anchor="end")
        c.leader([(px + 90, 206), (px + 78, 192)])
        c.text(px + 4, 214, "mRNA")
        c.leader([(px + 16, 205), (px + 18, Y_MRNA + 2)])
        c.text(px + 4, 75, "amino")
        c.text(px + 4, 85, "acid")
        c.leader([(px + 22, 89), (x - 6, y - 15)])


def panel_b(c, px):
    title(c, px + 3, "b", "extend")
    codons = ["AUG", "GUG", "CAU", "CUG", "ACU"]
    x0 = px + 9
    p = x0 + DX + 2 * STEP
    ribosome(c, p + STEP / 2)
    centers = mrna(c, x0, codons, px + 4, px + 137)
    x, y = trna(c, centers[2], "GUA", "CAU")
    a, b = trna(c, centers[3], "GAC", "CUG")
    chain(c, [(x, y - 9), (x - 9, y - 27), (x - 3, y - 47)], ["His", "Val", "Met"])
    chain(c, [(a + 1, b - 9)], ["Leu"])
    with c.group("peptide-bond-next"):
        arrow(c, [(x + 2, y - 20), (x + 13, y - 27), (a + 1, b - 20)], stroke=k.INK, width=k.LW)


def panel_c(c, px):
    title(c, px + 3, "c", "stop")
    x0 = px + 30
    p = x0 + DX + STEP
    ribosome(c, p + STEP / 2)
    centers = mrna(c, x0, ["UAU", "CAC", "UAA"], px + 7, px + 134)
    trna(c, centers[1], "GUG", "CAC")
    ux = centers[2]
    with c.group("release-factor"):
        c.path(k.smooth([(ux - 10, 168), (ux - 12, 140), (ux - 8, 119), (ux + 6, 115), (ux + 14, 134),
                         (ux + 11, 168), (ux, 163)], True), stroke=PROT_EDGE, fill=k.tint(k.GREEN, 0.35))
    cx = centers[1]
    pts = [(cx - 14, 103), (cx - 22, 86), (cx - 14, 69), (cx - 4, 57), (cx - 6, 45), (cx + 4, 37), (cx + 15, 40)]
    chain(c, pts, ["His", "Tyr", "", "", "", "", ""])
    with c.group("labels"):
        c.text(px + 138, 27, "finished chain", anchor="end")
        c.leader([(px + 92, 31), (cx + 15, 40)])
        c.text(px + 138, 214, "release factor", anchor="end")
        c.leader([(px + 112, 205), (ux + 5, 150)])


def main():
    c = k.Canvas(k.FULL, 220)
    panel_a(c, 0)
    panel_b(c, 142)
    panel_c(c, 284)
    for x in (141.5, 283.5):
        c.line(x, 22, x, 206, stroke=k.LIGHTGRAY, width=k.LW_THIN)
    c.save("assets/svg/ch02-translation.svg")


if __name__ == "__main__":
    main()
