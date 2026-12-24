"""Figure 5.2: a false splice site in intron 1 of HBB, c.93-21G>A (NG_059281.1; Busslinger 1981)."""
import kit as k
from ch05_common import CDS, INTRON1, P3, P5, arrow, codons, letter, octagon, translate, tube

assert len(INTRON1) == 130 and INTRON1[-21] == "G"
VAR = INTRON1[:-21] + "A" + INTRON1[-20:]
KEPT = INTRON1[-19:]
assert VAR[-22:-19] == "TAG" and KEPT == "TCTATTTTCCCACCCTTAG"
MUTANT = CDS[:92] + KEPT + CDS[92:]
assert len(translate(MUTANT)) == 36  # 35 amino acids after the first Met

S = 1.9                  # pt per nucleotide in the gene map
FLANK = 40               # exon letters shown on each side
GX = (k.FULL - (130 + 2 * FLANK) * S) / 2
I0, I1 = GX + FLANK * S, GX + (FLANK + 130) * S  # intron start and end
X1 = I1 + FLANK * S
FALSE = I1 - 19 * S      # start of the retained letters
EXON_FILL, EXON_EDGE = k.tint(k.BLUE, 0.55), k.shade(k.BLUE, 0.25)


def exon(c, x0, x1, y, h, broken, fill=EXON_FILL, edge=EXON_EDGE):
    """Exon box with one zigzag (cut off) end; broken is 'left' or 'right'."""
    t, b = y - h / 2, y + h / 2
    zz = [(0, t), (3, t + h / 4), (0, y), (3, b - h / 4), (0, b)]
    if broken == "left":
        p = [(x1, t), (x1, b)] + [(x0 + dx, yy) for dx, yy in reversed(zz)]
    else:
        p = [(x0, b), (x0, t)] + [(x1 - dx, yy) for dx, yy in zz]
    c.path(k.pts(p, True), fill=fill, stroke=edge, width=k.LW)


def panel_a(c):
    y = 24.0
    with c.group("panel-a"):
        c.panel(2, 11, "a")
        with c.group("gene-map"):
            c.line(I0, y, I1, y, stroke=k.BLUE, width=2.4)
            exon(c, GX, I0, y, 15, "left")
            exon(c, I1, X1, y, 15, "right")
            c.text((GX + I0) / 2, y - 12, "exon 1", anchor="middle")
            c.text((I0 + I1) / 2, y - 7, "intron 1, 130 letters", anchor="middle")
            c.text((I1 + X1) / 2, y - 12, "exon 2", anchor="middle")
            c.text(GX - 4, y + 3, P5, anchor="end", weight="bold")
            c.text(X1 + 4, y + 3, P3, weight="bold")
        # the last 30 intron letters, enlarged
        step, x0 = 7.6, 98.0
        xs = [x0 + step * i for i in range(30)]
        ex = [x0 + step * 30 + 6 + step * i for i in range(4)]
        a, b = I1 - 30 * S, I1
        with c.group("zoom"):
            c.path(k.pts([(a, y + 3), (b, y + 3)]), stroke=k.INK, width=1.0)
            c.line(a, y + 1, a, y + 8, stroke=k.GRAY, width=k.LW_THIN)
            c.line(b, y + 1, b, y + 8, stroke=k.GRAY, width=k.LW_THIN)
            c.line(a, y + 8, xs[0] - 4, 45, stroke=k.GRAY, width=k.LW_THIN)
            c.line(b, y + 8, xs[-1] + 4, 45, stroke=k.GRAY, width=k.LW_THIN)
        for name, seq, yy, hit in (("reference", INTRON1[-30:], 59, False), ("variant", VAR[-30:], 82, True)):
            with c.group(name):
                c.text(12, yy, name)
                c.rect(ex[0] - 4.6, yy - 9.5, step * 4 + 2.4, 13, fill=EXON_FILL, stroke=EXON_EDGE, width=k.LW)
                for i, (xx, s) in enumerate(zip(xs, seq)):
                    letter(c, xx, yy, s, hit and i == 30 - 21)
                for xx, s in zip(ex, CDS[92:96]):
                    letter(c, xx, yy, s)
                sites = [28] + ([30 - 21] if hit else [])
                for i in sites:  # the AG dinucleotides
                    c.line(xs[i] - 3.4, yy + 5.5, xs[i + 1] + 3.4, yy + 5.5, stroke=k.INK, width=1.6)
                c.text(xs[0] - 7, yy, "…", anchor="end")
        c.text(xs[9], 97, "c.93-21G>A", anchor="middle", size=k.FS_SMALL)
        c.text(xs[28] + 4, 97, "normal AG", anchor="middle", size=k.FS_SMALL)


def panel_b(c):
    y = 165.0
    with c.group("panel-b"):
        c.panel(2, 116, "b")
        c.text(14, 116, "in cultured cells", size=k.FS_SMALL, fill=k.GRAY)
        with c.group("pre-mrna"):
            tube(c, f"M{k.num(I0)} {y} L{k.num(I1)} {y}", k.ORANGE, 2.4)
            for x0, x1, side in ((GX, I0, "left"), (I1, X1, "right")):
                exon(c, x0, x1, y, 15, side, k.tint(k.ORANGE, 0.6), k.shade(k.ORANGE, 0.25))
            c.text(GX - 4, y + 3, P5, anchor="end", weight="bold")
            c.text(X1 + 4, y + 3, P3, weight="bold")
            c.line(FALSE, y - 6, FALSE, y + 6, stroke=k.INK, width=1.6)
        top = y - 8
        with c.group("arcs"):
            c.path(f"M{k.num(I0)} {top} C{k.num(I0 + 40)} {top - 56} {k.num(I1 - 40)} {top - 56} {k.num(I1)} {top}",
                   stroke=k.INK, width=0.9)
            c.path(f"M{k.num(I0)} {top} C{k.num(I0 + 45)} {top - 29} {k.num(FALSE - 45)} {top - 29} {k.num(FALSE)} {top}",
                   stroke=k.INK, width=3.6)
        c.text((I0 + I1) / 2, top - 46, "normal site, about 10%", anchor="middle")
        c.text((I0 + FALSE) / 2, top - 6, "false site, about 90%", anchor="middle", weight="bold")
        c.text(FALSE, y + 18, "false AG", anchor="end", size=k.FS_SMALL)
        c.text(I1 - 6, y + 18, "normal AG", size=k.FS_SMALL)


def panel_c(c):
    step, gap = 6.5, 4.0
    with c.group("panel-c"):
        c.panel(2, 197, "c")
        rows = [("reference", CDS, 213), ("variant", MUTANT, 251)]
        for name, seq, y in rows:
            cods = [s.replace("T", "U") for s in codons(seq, 28, 33 if name == "reference" else 37)]
            x = 78.0
            pos = []
            for cod in cods:
                pos.append([x + step * m for m in range(3)])
                x += 3 * step + gap
            flat = [p for cp in pos for p in cp]
            flat = flat[:11] + [p + 4.0 for p in flat[11:]]  # room for the exon joint
            pos = [flat[i:i + 3] for i in range(0, len(flat), 3)]
            with c.group(f"mrna-{name}"):
                c.text(12, y, name)
                if name == "variant":  # the 19 intron letters, from the third letter of codon 31
                    first = 3 * 3 + 2
                    c.rect(flat[first] - 3.6, y - 10, flat[first + 18] - flat[first] + 7.2, 14,
                           fill=k.tint(k.ORANGE, 0.68))
                    c.bracket(flat[first] - 3, y + 10, flat[first + 18] + 3, y + 10)
                    c.text((flat[first] + flat[first + 18]) / 2, y + 22, "19 letters from the intron",
                           anchor="middle", size=k.FS_SMALL)
                tube(c, f"M{k.num(flat[0] - 5)} {y + 4.5} L{k.num(flat[-1] + 5)} {y + 4.5}", k.ORANGE, 2.0)
                for cp, cod in zip(pos, cods):
                    for xx, s in zip(cp, cod):
                        letter(c, xx, y, s)
                c.text(flat[0] - 9, y + 8, P5, anchor="end", weight="bold", size=k.FS_SMALL)
                c.text(flat[-1] + 8, y + 8, P3, weight="bold", size=k.FS_SMALL)
                join = (flat[10] + flat[11]) / 2  # exon 1 ends after the second letter of codon 31
                c.line(join, y - 13, join, y + 8, stroke=k.INK, width=1.0, stroke_dasharray="2.2 1.4")
                if name == "reference":
                    c.text(join - 4, y - 16, "exon 1", anchor="end", size=k.FS_SMALL)
                    c.text(join + 4, y - 16, "exon 2", size=k.FS_SMALL)
                else:
                    assert cods[-1] == "UAG"
                    octagon(c, pos[-1][1] + 36, y, 11)


def main():
    c = k.Canvas(k.FULL, 278)
    panel_a(c)
    panel_b(c)
    panel_c(c)
    c.save("assets/svg/ch05-splicing.svg")


if __name__ == "__main__":
    main()
