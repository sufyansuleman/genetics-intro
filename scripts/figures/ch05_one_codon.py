"""Figure 5.1: seven versions of codon 7 of HBB (NM_000518.5), with codons 5 to 12."""
import kit as k
from ch05_common import (AA3, CDS, P3, P5, PROT_EDGE, changed_box, codons, letter, octagon, translate)

X0, PITCH, DX = 116.0, 30.0, 6.2  # center of codon 5, codon spacing, letter spacing
ROW0, ROW = 31.0, 42.0
RIGHT = 360.0
AA_R = 10.2
FIRST, LAST = 5, 12
BLUE = k.shade(k.BLUE, 0.1)


def edit(pos, ref, alt):
    assert CDS[pos - 1] == ref
    return CDS[:pos - 1] + alt + CDS[pos:]


# downstream of codon 147: the last part of the coding sequence is not needed, both short variants stop early
FRAME = edit(20, "A", "")
INFRAME = CDS[:21] + CDS[24:]
assert CDS[21:24] == "GAG"

ROWS = [  # letter, kind, DNA name, sequence, chain length with Met, right label
    ("a", "Reference", "", CDS, 147, "typical"),
    ("b", "Silent", "c.21G>A", edit(21, "G", "A"), 147, "same protein"),
    ("c", "Missense", "c.20A>T", edit(20, "A", "T"), 147, "sickle cell"),
    ("d", "Missense", "c.19G>A", edit(19, "G", "A"), 147, "hemoglobin C"),
    ("e", "Nonsense", "c.19G>T", edit(19, "G", "T"), 6, "β-thalassemia"),
    ("f", "Frameshift", "c.20del, A lost", FRAME, 18, "β-thalassemia"),
    ("g", "In-frame", "c.22_24del", INFRAME, 146, "hemoglobin Leiden"),
]
for _, _, _, s, n, _ in ROWS:
    assert len(translate(s)) == n, (s[:36], len(translate(s)), n)
assert translate(CDS)[4:12] == "TPEEKSAV"


def disc(c, x, y, aa, changed):
    if changed:
        c.circle(x, y, AA_R, fill=c.hatch(PROT_EDGE, 45, 2.6, 0.55, k.tint(k.GREEN, 0.7)), stroke=k.INK, width=1.1)
        c.rect(x - 8, y - 5.2, 16, 10.4, fill=k.WHITE, rx=3)
    else:
        c.circle(x, y, AA_R, fill=k.tint(k.GREEN, 0.6), stroke=PROT_EDGE, width=k.LW)
    c.text(x, y + 2.9, aa, size=k.FS_SMALL, anchor="middle")


def row(c, i, key, kind, name, seq, length, label):
    y = ROW0 + ROW * i
    yd, ya = y + 9, y + 24
    with c.group(f"row-{key}"):
        c.panel(2, yd, key)
        c.text(15, yd, kind, size=k.FS_LARGE)
        if name:
            c.text(15, yd + 11.5, name, size=k.FS_SMALL, fill=k.GRAY)
        cols = codons(seq, FIRST, LAST)
        cells = [(j, cod) for j, cod in enumerate(cols)]
        if key == "g":  # codon 8 is gone: keep the later codons under their reference numbers
            ref_after = codons(seq, 8, 11)
            cells = [(j, cols[j]) for j in range(3)] + [(4 + j, cod) for j, cod in enumerate(ref_after)]
        ref = codons(CDS, FIRST, LAST)
        protein = translate(seq)
        stopped = False
        for j, cod in cells:
            x = X0 + PITCH * j
            num = j + FIRST  # codon number in the reference
            for m, b in enumerate(cod):
                ch = key in "bcde" and b != ref[j][m]
                letter(c, x + DX * (m - 1), yd, b, ch, fill=BLUE)
            index = num - 1 if not (key == "g" and num > 8) else num - 2
            if stopped:
                continue
            if index >= len(protein):
                octagon(c, x, ya, 11.2)
                stopped = True
                continue
            aa = AA3[protein[index]]
            orig = AA3[translate(CDS)[num - 1]]
            disc(c, x, ya, aa, aa != orig if key != "g" else False)
        if key == "f":  # place of the lost A, between the first and second letter of codon 7
            x = X0 + PITCH * 2 - DX / 2
            c.path(k.pts([(x - 3.6, yd - 12), (x + 3.6, yd - 12), (x, yd - 7)], True), fill=k.ORANGE,
                   stroke=k.shade(k.ORANGE, 0.5), width=k.LW)
        if key == "g":
            x = X0 + PITCH * 3
            c.rect(x - 11, yd - 8.5, 22, 11.5, stroke=k.ORANGE, width=1.0, stroke_dasharray="2.4 1.6", rx=2)
            c.circle(x, ya, AA_R, stroke=k.ORANGE, width=1.0, stroke_dasharray="2.4 1.6")
        c.text(RIGHT, yd + 2, str(length), size=k.FS_LARGE, anchor="middle", weight="bold")
        c.text(RIGHT - 9, yd + 14, label, size=k.FS_SMALL)


def main():
    c = k.Canvas(k.FULL, ROW0 + ROW * 7 - 4)
    c.text(15, 12, "Codon number", size=k.FS_SMALL, fill=k.GRAY)
    for j in range(LAST - FIRST + 1):
        c.text(X0 + PITCH * j, 12, str(j + FIRST), size=k.FS, anchor="middle",
               weight="bold" if j + FIRST == 7 else None)
    c.text(RIGHT - 9, 12, "Amino acids", size=k.FS_SMALL, fill=k.GRAY)
    c.line(2, 18, k.FULL - 2, 18, stroke=k.MIDGRAY, width=k.LW_THIN)
    with c.group("codon-7"):
        c.rect(X0 + PITCH * 2 - 14, 20, 28, ROW * 7 + 9, fill=k.PALE)
    for i, r in enumerate(ROWS):
        row(c, i, *r)
    yd = ROW0 + 9
    c.text(X0 - 17, yd, P5, anchor="end", weight="bold", size=k.FS_SMALL)
    c.text(X0 + PITCH * 7 + 13, yd, P3, weight="bold", size=k.FS_SMALL)
    for i in range(1, 7):
        y = ROW0 + ROW * i - 5
        c.line(2, y, k.FULL - 2, y, stroke=k.LIGHTGRAY, width=k.LW_THIN)
    c.save("assets/svg/ch05-one-codon.svg")


if __name__ == "__main__":
    main()
