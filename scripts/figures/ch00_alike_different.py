"""Figure 0.2: a, real sequence around the start of PCSK9; b, three classes of variant.

a: Ensembl GRCh38, 1:55039325-55040624, forward strand (data/figures/ch00-pcsk9-sequence.txt).
b: NHGRI, Human Genomic Variation fact sheet.
"""
import re

import kit as k

seq = (k.ROOT / "data/figures/ch00-pcsk9-sequence.txt").read_text().strip()
START, VAR = 55039325, 55039974  # first position; rs11591147 (G>T)
CTG = 556  # first letter of the CTG repeat
assert len(seq) == 1300 and set(seq) <= set("ACGT")
assert VAR - START + 1 == 650 and seq[649] == "G"
assert re.match("(CTG){7}(?!CTG)", seq[CTG - 1:]) and seq[CTG - 4:CTG - 1] != "CTG"

c = k.Canvas(k.FULL, 326)
NCOL, ADV, PITCH, X0, Y0 = 65, 4.85, 10.1, 14, 19
LETTER = "#3F5A73"  # gray-blue
MARGIN = X0 + NCOL * ADV + 10


def cx(col):
    """Center of letter column col (0-based)."""
    return X0 + ADV * (col + 0.5)


def base_y(row):
    return Y0 + PITCH * row


c.panel(2, 10, "a")
vr, vc = divmod(649, NCOL)
with c.group("sequence"):
    for r in range(20):
        row = seq[r * NCOL:(r + 1) * NCOL]
        if r == vr:  # the variant letter is drawn separately
            row = row[:vc] + row[vc + 1:]
        cols = [i for i in range(NCOL) if not (r == vr and i == vc)]
        c.text(" ".join(k.num(cx(i)) for i in cols), base_y(r), row, size=8, anchor="middle",
               fill=LETTER, mono=True)

with c.group("variant-letter"):
    x, y = cx(vc), base_y(vr)
    c.leader([(x + 2.9, y - 3), (MARGIN, y - 3)], dot=False, stroke=k.INK)
    c.rect(x - 2.9, y - 7.9, 5.8, 10, fill=k.ORANGE, stroke=k.INK, width=1.0)
    c.text(x, y, "G", size=8, anchor="middle", fill=k.WHITE, weight="bold", mono=True)
    c.text(MARGIN + 3, y, "G or T", size=9, weight="bold")

with c.group("ctg-repeat"):
    r, col = divmod(CTG - 1, NCOL)
    x1, x2, y = cx(col) - ADV / 2, cx(col + 20) + ADV / 2, base_y(r) + 1.8
    c.line(x1, y, x2, y, stroke=k.INK, width=1.2)
    for i in range(8):  # ticks between the repeats
        c.line(x1 + 3 * ADV * i, y - 1.8, x1 + 3 * ADV * i, y, stroke=k.INK, width=k.LW_THIN)
    c.leader([(x2, y), (MARGIN - 6, y), (MARGIN, y - 12)], dot=False, stroke=k.INK)
    c.lines(MARGIN + 3, base_y(r) - 2 * 9.8 - 9, ["About 1 in 7", "copies has an", "extra CTG here"], size=8.5,
            leading=1.15)

# ------------------------------------------------------------- b: number and letters
BX, BW, BH = 14, 372, 17
SNV, INDEL, SV = k.tint(k.LIGHTBLUE, 0.45), k.BLUE, k.shade(k.BLUE, 0.45)
HATCH = c.hatch(k.WHITE, 45, 3.2, 0.55, k.BLUE)
EDGE = k.shade(k.BLUE, 0.45)

c.panel(2, 230, "b")
with c.group("key"):
    for x, fill, name in ((BX, SNV, "single letters"), (110, HATCH, "small insertions and deletions"),
                          (272, SV, "structural variants")):
        c.rect(x, 222, 14, 9, fill=fill, stroke=EDGE, width=k.LW_THIN)
        c.text(x + 18, 230, name)


def bar(y, title, parts):
    total = sum(parts)
    c.text(BX, y - 5, title, size=9)
    x, edges = BX, []
    for value, fill in zip(parts, (SNV, HATCH, SV)):
        w = BW * value / total
        c.rect(x, y, w, BH, fill=fill, stroke=EDGE, width=k.LW_THIN)
        edges.append((x, w))
        x += w
    return edges


with c.group("number-of-variants"):
    y = 255
    e = bar(y, "Number of variants, 5.6 million in all", (5_000_000, 600_000, 25_000))
    c.text(e[0][0] + e[0][1] / 2, y + 12, "5,000,000", anchor="middle")
    x, w = e[1]
    c.leader([(x + w / 2, y), (x + w / 2, y - 7)], dot=False)
    c.text(x + w / 2, y - 9, "600,000", anchor="middle")
    x, w = e[2]
    c.line(x + w / 2, y - 2, x + w / 2, y + BH + 2, stroke=SV, width=1.4)
    c.leader([(x + w / 2, y + BH / 2), (x + w + 5, y + BH / 2)], dot=False)
    c.text(x + w + 7, y + 12, "25,000")

with c.group("letters-involved"):
    y = 302
    e = bar(y, "Letters involved, 27 million in all", (5, 2, 20))
    c.text(e[0][0] + e[0][1] / 2, y + 12, "5 million", anchor="middle")
    x, w = e[1]
    c.text(x + w / 2, y + BH + 10, "2 million", anchor="middle")
    c.leader([(x + w / 2, y + BH), (x + w / 2, y + BH + 3)], dot=False)
    x, w = e[2]
    c.text(x + w / 2, y + 12, "more than 20 million", anchor="middle", fill=k.WHITE)

c.h = 332
c.save("assets/svg/ch00-alike-different.svg")
