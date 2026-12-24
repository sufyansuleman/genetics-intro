"""Figure 1.2: true-to-scale ideogram of the 24 human chromosome types (UCSC hg38 cytoBand)."""
import csv

import kit

MB = 0.475  # pt per million base pairs
W, GAP = 9.0, 3.0  # chromosome width, space within a pair
X0, STEP = 52.0, 31.0  # left edge of the first column, column spacing
ROW_CEN = (68.0, 188.0)  # centromere height of the two rows
LABEL_Y = (150.0, 243.0)


def load():
    with open(kit.ROOT / "data/figures/ch01-cytoband.tsv", encoding="utf-8") as f:
        rows = list(csv.DictReader((l for l in f if not l.startswith("#")), delimiter="\t"))
    chroms = {}
    for r in rows:
        chroms.setdefault(r["chrom"][3:], []).append((int(r["start"]) / 1e6, int(r["end"]) / 1e6, r["name"], r["stain"]))
    return chroms


def draw(c, chroms, name, x, cen_y, parent):
    bands = chroms[name]
    length = max(b[1] for b in bands)
    cen = next(b[0] for b in bands if b[2].startswith("q") and b[3] == "acen")
    top = cen_y - cen * MB
    kit.chromosome(c, x, top, W, length * MB, cen * MB, parent,
                   bands=[(s * MB, e * MB, st) for s, e, _, st in bands], edge=1.0)
    return top, top + cen * MB, top + length * MB


def main():
    chroms = load()
    c = kit.Canvas(kit.FULL, 255.1)
    pair_w = 2 * W + GAP
    centers = [X0 + i * STEP + pair_w / 2 for i in range(12)]

    def pair(name_m, name_f, cx, row):
        with c.group(f"pair-{name_m}{name_f}"):
            a = draw(c, chroms, name_m, cx - (W + GAP) / 2, ROW_CEN[row], "mother")
            draw(c, chroms, name_f, cx + (W + GAP) / 2, ROW_CEN[row], "father")
        return a

    for row, names in enumerate((range(1, 13), range(13, 23))):
        for i, n in enumerate(names):
            top, cen, bot = pair(str(n), str(n), centers[i], row)
            c.text(centers[i], LABEL_Y[row], str(n), size=kit.FS_LARGE, anchor="middle")
            if n == 1:
                first = (top, cen, bot)

    # sex chromosomes: the two most common combinations
    xx, xy = centers[10], centers[11]
    pair("X", "X", xx, 1)
    pair("X", "Y", xy, 1)
    c.text(xx, LABEL_Y[1], "XX", size=kit.FS_LARGE, anchor="middle")
    c.text(xy, LABEL_Y[1], "XY", size=kit.FS_LARGE, anchor="middle")
    c.text((xx + xy) / 2, LABEL_Y[1], "or", size=kit.FS, anchor="middle", fill=kit.GRAY)
    c.text((xx + xy) / 2, LABEL_Y[1] + 10.5, "sex chromosomes", size=kit.FS, anchor="middle")
    mid = (centers[0] + centers[9]) / 2
    c.text(mid, LABEL_Y[1] + 10.5, "autosomes 1–22", size=kit.FS, anchor="middle")

    split = (centers[9] + centers[10]) / 2
    c.line(split, 178, split, LABEL_Y[1] + 1, stroke=kit.LIGHTGRAY, width=kit.LW_THIN)

    # parts of chromosome 1
    top, cen, bot = first
    left = centers[0] - pair_w / 2
    with c.group("chromosome-1-labels"):
        for text, ty, tx, yy in (("telomere", top + 3, left + W / 2 - 1.5, top + 1.5),
                                 ("short arm", (top + cen) / 2, left - 0.5, (top + cen) / 2),
                                 ("centromere", cen, left + 2.5, cen),
                                 ("long arm", (cen + bot) / 2, left - 0.5, (cen + bot) / 2),
                                 ("telomere", bot - 2, left + W / 2 - 1.5, bot - 1.2)):
            c.text(2, ty + 3, text, size=kit.FS)
            c.leader([(50 if text == "centromere" else 44, ty), (tx, yy)])

    c.scalebar(6, 190, 50 * MB, "", vertical=True)
    c.lines(12, 199, ["50 million", "base pairs"], size=kit.FS_SMALL)

    with c.group("legend"):
        for i, (parent, text) in enumerate((("mother", "left of a pair, from the mother"),
                                            ("father", "right of a pair, from the father"))):
            y = 7 + i * 13
            kit.chromosome(c, 278, y - 4, 6, 11, 5, parent, fill=kit.WHITE, edge=1.3)
            c.text(286, y + 4.5, text, size=kit.FS)
    c.save("assets/svg/ch01-karyotype.svg")


if __name__ == "__main__":
    main()
