"""Figure 2.3: RNA polymerase at the start of the HBB coding sequence (NM_000518.5, letters 51 to 62)."""
import kit as k
from ch02_common import DNA_EDGE, P3, P5, PROT_EDGE, arrow, tube

CODING = "ATGGTGCATCTG"  # 5' to 3'
TEMPLATE = "".join(k.complement(b) for b in CODING)  # written 3' to 5'
RNA = CODING[:9].replace("T", "U")
assert TEMPLATE == "TACCACGTAGAC" and RNA == "AUGGUGCAU"

X0, DX = 62.0, 13.6
Y_TOP, Y_RNA, Y_TPL = 56.0, 108.0, 142.0
Y_SHUT = 104.0  # coding strand where the helix is closed
xs = [X0 + DX * i for i in range(12)]


def letter(c, x, y, s):
    c.text(x, y, s, mono=True, anchor="middle", size=k.FS_LARGE, weight="bold")


def tick(c, x, y0, y1):
    c.line(x, y0, x, y1, stroke=k.GRAY, width=1.0)


def main():
    c = k.Canvas(k.NARROW, 205)
    with c.group("rna-polymerase"):
        c.path(k.smooth([(46, 92), (62, 42), (112, 25), (172, 34), (207, 70), (236, 118), (222, 170), (150, 182),
                         (80, 176), (42, 140)], True), stroke=k.GRAY, width=1.1, fill=k.PALE)
    end = xs[-1] + DX / 2 + 4
    left = xs[0] - DX / 2 - 2
    # closed helix on both sides
    with c.group("closed-dna"):
        x = 14.0
        while x < left - 20:
            tick(c, x + 4, Y_SHUT + 2, Y_TPL - 2)
            x += 9
        x = end + 4
        while x < 244:
            tick(c, x, Y_SHUT + 2, Y_TPL - 2)
            x += 9
    # RNA, with its earlier part leaving the enzyme
    with c.group("rna"):
        tube(c, f"M{xs[-4] + 5} {Y_RNA - 9} L{xs[0] - 5} {Y_RNA - 9} C44 {Y_RNA - 9} 46 74 24 66", k.ORANGE, 2.6)
        for x, b in zip(xs, RNA):
            letter(c, x, Y_RNA + 3, b)
            tick(c, x, Y_RNA + 6, Y_TPL - 17)
    with c.group("coding-strand"):
        a, b = xs[9], xs[10] + 3
        tube(c, f"M14 {Y_SHUT} L{left - 22} {Y_SHUT} C{left - 6} {Y_SHUT} {left - 16} {Y_TOP} {xs[0]} {Y_TOP} "
                f"L{a} {Y_TOP} C{a + 11} {Y_TOP} {b - 11} {Y_SHUT} {b} {Y_SHUT} L244 {Y_SHUT}", k.BLUE, 2.6)
        ys = [Y_TOP + 13] * 10 + [Y_SHUT + 12, Y_SHUT + 12]
        for i, (x, s) in enumerate(zip(xs, CODING)):
            letter(c, x, ys[i], s)
    with c.group("template-strand"):
        tube(c, f"M14 {Y_TPL} L244 {Y_TPL}", k.BLUE, 2.6)
        for i, (x, s) in enumerate(zip(xs, TEMPLATE)):
            letter(c, x, Y_TPL - 6, s)
            if i > 9:
                tick(c, x, Y_SHUT + 15, Y_TPL - 16)
    with c.group("ends"):
        for x, y, s in ((8, Y_SHUT + 3, P5), (251, Y_SHUT + 3, P3), (8, Y_TPL + 3, P3), (251, Y_TPL + 3, P5),
                        (18, 66, P5), (xs[8] + 13, Y_RNA - 6, P3)):
            c.text(x, y, s, anchor="middle", weight="bold")
    with c.group("labels"):
        c.text(14, 14, "coding strand")
        c.leader([(48, 18), (xs[1], Y_TOP - 2)])
        c.text(245, 14, "RNA polymerase", anchor="end")
        c.leader([(200, 19), (178, 40)])
        c.text(4, 44, "RNA")
        c.leader([(14, 48), (31, 68)])
        c.text(14, 197, "template strand")
        c.leader([(46, 188), (52, Y_TPL + 2)])
        arrow(c, [(128, 194), (158, 194)], stroke=k.INK)
        c.text(163, 197, "transcription")
    c.save("assets/svg/ch02-transcription.svg")


if __name__ == "__main__":
    main()
