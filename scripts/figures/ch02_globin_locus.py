"""Figure 2.6: the beta-globin genes to scale and their chromatin in two cell types.

Gene start and end positions on chromosome 11 (GRCh38, minus strand) from NCBI Gene, read 2026-12-24.
The control region lies about 50 kb from HBB (cao2010); its drawn width is schematic.
"""
import kit as k
from ch02_common import DNA_EDGE, P3, P5, PROT_EDGE, arrow, tube

GENES = [("HBE1", 5269945, 5268345), ("HBG2", 5254781, 5253188), ("HBG1", 5249857, 5248269),
         ("HBD", 5234483, 5232838), ("HBB", 5227071, 5225464)]
LEFT, X0, S = 5281500, 24.0, 380.0 / 57500  # coordinates run backward
LCR = (5279500, 5272500)


def X(pos):
    return X0 + (LEFT - pos) * S


def lcr_fill(c):
    return c.hatch(k.shade(k.BLUE, 0.2), 45, 3.0, 0.6, k.tint(k.BLUE, 0.75))


def panel_a(c):
    c.panel(4, 12, "a")
    y = 46.0
    with c.group("beta-globin-locus"):
        tube(c, f"M{X0 - 8} {y} L{X(5223500)} {y}", k.BLUE, 1.4)
        c.rect(X(LCR[0]), y - 8, X(LCR[1]) - X(LCR[0]), 16, fill=lcr_fill(c), stroke=DNA_EDGE)
        for name, a, b in GENES:
            c.rect(X(a), y - 8, X(b) - X(a), 16, fill=k.BLUE, stroke=DNA_EDGE)
            c.text((X(a) + X(b)) / 2, y + 21, name, italic=True, anchor="middle")
    c.text(X0 - 14, y + 3, P5, weight="bold", anchor="middle")
    c.text(X(5223500) + 8, y + 3, P3, weight="bold", anchor="middle")
    c.lines((X(LCR[0]) + X(LCR[1])) / 2, y + 21, ["locus control", "region"], anchor="middle")
    a, b = X((LCR[0] + LCR[1]) / 2), X(GENES[-1][1])
    c.bracket(a, 27, b, 27)
    c.rect((a + b) / 2 - 29, 22, 58, 10, fill=k.WHITE)
    c.text((a + b) / 2, 30, "about 50 kb", size=k.FS_SMALL, anchor="middle")
    c.scalebar(358, 9, 10000 * S, "")
    c.text(354, 12, "10 kb", size=k.FS_SMALL, anchor="end")


def factor(c, x, y, shape):
    fill, edge = k.tint(k.GREEN, 0.3), PROT_EDGE
    if shape == 0:
        c.circle(x, y, 7.2, fill=fill, stroke=edge)
    elif shape == 1:
        c.rect(x - 6.8, y - 6.8, 13.6, 13.6, fill=k.tint(k.GREEN, 0.6), stroke=edge, rx=3)
    else:
        c.path(k.pts([(x, y - 8), (x + 8.5, y + 6.5), (x - 8.5, y + 6.5)], True), fill=fill, stroke=edge,
               stroke_linejoin="round")


def panel_b(c):
    c.panel(4, 87, "b")
    c.text(16, 87, "developing red blood cell", size=k.FS_LARGE)
    top, bot = 141.0, 164.0  # control region and promoter, brought together
    with c.group("dna-loop"):
        tube(c, f"M8 {top} L92 {top}", k.BLUE, 2.0)
        tube(c, f"M140 {top} C178 {top} 206 130 199 116 C192 101 164 106 140 108 C110 110 66 96 46 114 "
                f"C28 132 36 {bot} 72 {bot} L92 {bot}", k.BLUE, 2.0)
        tube(c, f"M92 {bot} L272 {bot}", k.BLUE, 2.0)
    with c.group("control-region"):
        c.rect(92, top - 5.5, 48, 11, fill=lcr_fill(c), stroke=DNA_EDGE)
    with c.group("hbb-gene"):
        c.rect(142, bot - 5.5, 90, 11, fill=k.BLUE, stroke=DNA_EDGE)
        c.rect(94, bot - 4, 46, 8, fill=k.tint(k.BLUE, 0.45), stroke=DNA_EDGE, width=k.LW_THIN)
    with c.group("transcription-factors"):
        for i, x in enumerate((101, 118, 134)):
            factor(c, x, (top + bot) / 2 + 0.3, i)
    with c.group("polymerase-and-rna"):
        c.ellipse(166, bot - 1, 13, 11, fill=k.LIGHTGRAY, stroke=k.GRAY)
        tube(c, f"M170 {bot - 7} C176 146 192 154 204 140", k.ORANGE, 1.8)
        c.circle(204, 140, 2.6, fill=k.ORANGE, stroke=k.shade(k.ORANGE, 0.4), width=k.LW_THIN)
    for x, y, a in ((226, bot, 0), (254, bot, 0), (24, top, 0), (62, top, 0), (190, 110, 25)):
        k.nucleosome(c, x, y, 7.5, a)
    with c.group("closed-genes"):
        for x, y, a in ((97, 103, -10), (110, 108, 15), (121, 101, -20), (133, 108, 10), (110, 98, 5),
                        (126, 112, -5)):
            k.nucleosome(c, x, y, 7.5, a)
    with c.group("labels"):
        c.text(146, 89, "HBG", italic=True)
        c.text(167, 89, "genes, closed")
        c.leader([(146, 92), (131, 101)])
        c.text(216, 108, "open chromatin")
        c.leader([(230, 112), (254, bot - 8)])
        c.leader([(214, 107), (196, 108)])
        c.text(66, 127, "control region")
        c.leader([(100, 131), (108, top - 4)])
        c.text(8, 191, "HBB", italic=True)
        c.text(30, 191, "promoter")
        c.leader([(46, 182), (100, bot + 2)])
        c.text(75, 191, "transcription factors")
        c.leader([(112, 182), (118, 160)])
        c.text(225, 191, "HBB", italic=True)
        c.leader([(228, 182), (214, bot + 5)])
        c.text(228, 135, "RNA")
        c.leader([(227, 134), (207, 140)])
        c.text(182, 191, "polymerase", anchor="middle")
        c.leader([(178, 182), (168, bot + 8)])


def panel_c(c):
    c.panel(290, 87, "c")
    c.text(302, 87, "pancreatic beta cell", size=k.FS_LARGE)
    cols, rows = 6, 4
    pos = []
    rnd = k.rng(5)
    for j in range(rows):
        for i in range(cols):
            ii = i if j % 2 == 0 else cols - 1 - i
            pos.append((316 + 17.5 * ii + (6 if j % 2 else 0) + rnd.uniform(-1.5, 1.5),
                        119 + 14 * j + rnd.uniform(-2, 2), rnd.uniform(-22, 22)))
    with c.group("packed-chromatin"):
        line = [(x, y) for x, y, _ in pos]
        tube(c, k.smooth([(294, 108)] + line + [(420, 176)]), k.BLUE, 2.0)
        for x, y, a in pos:
            k.nucleosome(c, x, y, 9.5, a)
    c.text(358, 191, "packed, nothing bound", anchor="middle")


def main():
    c = k.Canvas(k.FULL, 198.4)
    panel_a(c)
    panel_b(c)
    panel_c(c)
    c.line(281, 94, 281, 190, stroke=k.LIGHTGRAY, width=k.LW_THIN)
    c.save("assets/svg/ch02-globin-locus.svg")


if __name__ == "__main__":
    main()
