"""Figure 2.5: the standard genetic code; all 64 codons are checked against NCBI translation table 1."""
import kit as k

B = "UCAG"
# NCBI translation table 1, codons in the order first/second/third base = T, C, A, G
NCBI = "FFLLSSSSYY**CC*WLLLLPPPPHHQQRRRRIIIMTTTTNNKKSSRRVVVVAAAADDEEGGGG"
NAMES = dict(zip("FLSY*CWPHQRIMTNKVADEG",
                 "Phe Leu Ser Tyr stop Cys Trp Pro His Gln Arg Ile Met Thr Asn Lys Val Ala Asp Glu Gly".split()))
# table as printed: one entry per codon, grouped by (first, second) base
BOXES = {
    "UU": "Phe Phe Leu Leu", "UC": "Ser Ser Ser Ser", "UA": "Tyr Tyr stop stop", "UG": "Cys Cys stop Trp",
    "CU": "Leu Leu Leu Leu", "CC": "Pro Pro Pro Pro", "CA": "His His Gln Gln", "CG": "Arg Arg Arg Arg",
    "AU": "Ile Ile Ile Met", "AC": "Thr Thr Thr Thr", "AA": "Asn Asn Lys Lys", "AG": "Ser Ser Arg Arg",
    "GU": "Val Val Val Val", "GC": "Ala Ala Ala Ala", "GA": "Asp Asp Glu Glu", "GG": "Gly Gly Gly Gly"}
CODE = {pair + third: aa for pair, row in BOXES.items() for third, aa in zip(B, row.split())}
ONE = {v: key for key, v in NAMES.items()}
CHARGED = {"Asp", "Glu", "Lys", "Arg"}


def check():
    codons = [a + b + d for a in B for b in B for d in B]
    ref = {c: NAMES[aa] for c, aa in zip(codons, NCBI)}
    assert len(CODE) == 64 and ref == CODE, [c for c in codons if ref[c] != CODE.get(c)]
    print("64 codons agree with the standard code")


def main():
    check()
    c = k.Canvas(k.FULL, 318)
    x0, y0, cw, rh, line = 40.0, 34.0, 88.0, 60.0, 13.6
    c.text(x0 + 2 * cw, 11, "second base", size=k.FS_LARGE, anchor="middle", weight="bold")
    c.text(10, y0 + 2 * rh, "first base", size=k.FS_LARGE, anchor="middle", weight="bold",
           transform=f"rotate(-90 10 {y0 + 2 * rh})")
    c.lines(x0 + 4 * cw + 19, 16, ["third", "base"], size=k.FS_LARGE, anchor="middle", weight="bold")
    for j, b in enumerate(B):
        c.text(x0 + cw * (j + 0.5), 27, b, size=k.FS_LARGE, anchor="middle", weight="bold", mono=True)
    for i, a in enumerate(B):
        c.text(x0 - 10, y0 + rh * (i + 0.5) + 3.2, a, size=k.FS_LARGE, anchor="middle", weight="bold", mono=True)
        for j, b in enumerate(B):
            x, y = x0 + cw * j, y0 + rh * i
            with c.group(f"box-{a}{b}"):
                for n, third in enumerate(B):
                    codon = a + b + third
                    aa = CODE[codon]
                    ty = y + 13.4 + n * line
                    if aa in CHARGED:
                        c.rect(x + 1, ty - 10, cw - 2, line, fill=k.LIGHTGRAY)
                    if aa == "stop":
                        c.rect(x + 3, ty - 9.8, cw - 6, line - 0.8, fill=k.tint(k.ORANGE, 0.9), stroke=k.ORANGE,
                               width=1.0, stroke_dasharray="3 2", rx=2)
                    if codon == "AUG":
                        c.rect(x + 3, ty - 9.8, cw - 6, line - 0.8, fill=k.tint(k.GREEN, 0.88), stroke=k.GREEN,
                               width=1.2, rx=2)
                    bold = "bold" if aa == "stop" or codon == "AUG" else None
                    c.text(x + 10, ty, codon, size=k.FS, mono=True, weight=bold)
                    if aa != "stop":
                        c.text(x + 40, ty, ONE[aa], size=k.FS, anchor="middle", weight=bold)
                    c.text(x + 49, ty, aa, size=k.FS, weight=bold)
                    if aa == "stop":
                        c.rect(x + 73, ty - 6.3, 6, 6, fill=k.INK)
                    if codon == "AUG":
                        c.path(k.pts([(x + 73, ty - 7), (x + 80, ty - 3.3), (x + 73, ty + 0.4)], True),
                               stroke="none", fill=k.INK)
        for n, third in enumerate(B):
            c.text(x0 + 4 * cw + 19, y0 + rh * i + 13.4 + n * line, third, size=k.FS, anchor="middle", mono=True)
    with c.group("grid"):
        for i in range(5):
            c.line(x0, y0 + rh * i, x0 + 4 * cw, y0 + rh * i, stroke=k.GRAY, width=k.LW)
            c.line(x0 + cw * i, y0, x0 + cw * i, y0 + 4 * rh, stroke=k.GRAY, width=k.LW)
    # key
    ky = y0 + 4 * rh + 24
    with c.group("key"):
        c.rect(x0, ky - 9, 22, 12, fill=k.tint(k.GREEN, 0.88), stroke=k.GREEN, width=1.2, rx=2)
        c.path(k.pts([(x0 + 8, ky - 6.5), (x0 + 15, ky - 3), (x0 + 8, ky + 0.5)], True), stroke="none", fill=k.INK)
        c.text(x0 + 28, ky, "start codon", size=k.FS)
        c.rect(x0 + 106, ky - 9, 22, 12, fill=k.tint(k.ORANGE, 0.9), stroke=k.ORANGE, width=1.0,
               stroke_dasharray="3 2", rx=2)
        c.rect(x0 + 114, ky - 6, 6, 6, fill=k.INK)
        c.text(x0 + 134, ky, "stop codon", size=k.FS)
        c.rect(x0 + 212, ky - 9, 22, 12, fill=k.LIGHTGRAY)
        c.text(x0 + 240, ky, "electrically charged amino acid", size=k.FS)
    c.save("assets/svg/ch02-codon-table.svg")


if __name__ == "__main__":
    main()
