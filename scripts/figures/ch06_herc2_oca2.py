"""Figure 6.5: a, the variant rs12913832 between HERC2 and OCA2 and the DNA loop it controls;
b, eye color by genotype.

a: positions from Ensembl (GRCh38, both genes on the reverse strand); loop after visser2012, drawn like the
enhancer loop of Figure 2.6. Cells, proteins and pigment grains are schematic.
b: Sturm et al. (2008), Am J Hum Genet 82:424, Table 4, summed over the second variant (typed in below).
"""
import json

import ch06_common as h
import kit as k
from ch02_common import DNA_EDGE, PROT_EDGE, tube

REST = "https://rest.ensembl.org/lookup/symbol/homo_sapiens/{}?expand=1;content-type=application/json"
VARIANT = 28_120_472
LEFT, SPAN = 28_130_000, 40_000  # drawn window; coordinates run backward
EYES = [("T/T", 2, 24, 147), ("T/C", 74, 399, 590), ("C/C", 1394, 524, 14)]  # blue, green or hazel, brown
BLUE_EYE, GREEN_EYE, BROWN_EYE = k.tint(k.LIGHTBLUE, 0.35), k.tint(k.GREEN, 0.55), "#8A5A2B"
MELANIN = "#6B4423"


def download(raw):
    rows = []
    for gene in ("HERC2", "OCA2"):
        d = json.loads(h.fetch(REST.format(gene), raw / f"{gene}.json").read_text(encoding="utf-8"))
        rows.append([gene, "gene", d["start"], d["end"]])
        t = next(t for t in d["Transcript"] if t["is_canonical"])
        rows += [[gene, "exon", e["start"], e["end"]] for e in t["Exon"]
                 if e["end"] > LEFT - SPAN and e["start"] < LEFT]
    rows.append(["rs12913832", "variant", VARIANT, VARIANT])
    h.write("ch06-herc2-oca2.csv", ["Ensembl REST, GRCh38, chromosome 15, read 2026-12-24; canonical transcripts"],
            ["name", "feature", "start", "end"], rows)
    h.write("ch06-eye-color.csv", ["Sturm et al. 2008, Table 4, summed over the second variant; people"],
            ["genotype", "blue", "green_or_hazel", "brown"], EYES)


def enhancer_fill(c):
    return c.hatch(k.shade(k.BLUE, 0.2), 45, 3.0, 0.6, k.tint(k.BLUE, 0.75))


def variant_mark(c, x, y, r=3.2):
    with c.group("variant"):
        c.path(k.pts([(x, y - r), (x + r, y), (x, y + r), (x - r, y)], True), fill=k.ORANGE, stroke=k.INK,
               width=k.LW)


# ------------------------------------------------------------- map to scale
def gene_map(c):
    rows = h.read("ch06-herc2-oca2.csv")
    x0, x1, y = 22.0, 412.0, 50.0
    X = lambda pos: x0 + (x1 - x0) * (LEFT - pos) / SPAN
    genes = {r["name"]: (int(r["start"]), int(r["end"])) for r in rows if r["feature"] == "gene"}
    var = int(next(r["start"] for r in rows if r["feature"] == "variant"))
    herc_end, oca_start = X(genes["HERC2"][0]), X(genes["OCA2"][1])
    with c.group("map"):
        c.line(x0, y, x1, y, stroke=k.GRAY, width=k.LW)
        with c.group("genes"):
            c.rect(x0, y - 3, herc_end - x0, 6, fill=k.tint(k.BLUE, 0.6), stroke=DNA_EDGE, width=k.LW_THIN)
            c.rect(oca_start, y - 3, x1 - oca_start, 6, fill=k.tint(k.BLUE, 0.6), stroke=DNA_EDGE, width=k.LW_THIN)
            for r in rows:
                if r["feature"] == "exon":
                    a, b = X(int(r["end"])), X(int(r["start"]))
                    if a >= x0 and b <= x1:
                        c.rect(a, y - 7, max(b - a, 1.4), 14, fill=k.BLUE, stroke=DNA_EDGE, width=k.LW_THIN)
        with c.group("enhancer"):
            c.rect(X(var) - 11, y - 7, 22, 14, fill=enhancer_fill(c), stroke=DNA_EDGE)
        variant_mark(c, X(var), y)
        # direction of reading at the start of OCA2
        c.path(k.pts([(oca_start, y - 7), (oca_start, y - 15), (oca_start + 13, y - 15)]), width=k.LW)
        c.path(k.pts([(oca_start + 18, y - 15), (oca_start + 12, y - 18), (oca_start + 12, y - 12)], True),
               stroke="none", fill=k.INK)
        c.text(x0, y - 13, "end of")
        c.text(x0 + 28.5, y - 13, "HERC2", italic=True)
        c.text(oca_start + 24, y - 12, "start of")
        c.text(oca_start + 54.5, y - 12, "OCA2", italic=True)
        c.text(X(var), 16, "enhancer with the variant rs12913832", anchor="middle")
        c.leader([(X(var), 20), (X(var), y - 7)], dot=False)
        for end, gene_x, label, yy in ((X(var), herc_end, "9,400 bases", y + 15),
                                        (X(var), oca_start, "20,800 bases", y + 28)):
            c.bracket(end, yy, gene_x, yy)
            w = 58
            mid = (end + gene_x) / 2
            c.rect(mid - w / 2, yy - 5, w, 10, fill=k.WHITE)
            c.text(mid, yy + 3, label, size=k.FS_SMALL, anchor="middle")
        c.scalebar(360, y + 20, (x1 - x0) * 5000 / SPAN, "5,000 bases")


# ------------------------------------------------------------- two pigment cells
def factor(c, x, y, shape):
    fill = k.tint(k.GREEN, 0.3 if shape == 0 else 0.6)
    if shape == 0:
        c.circle(x, y, 5.6, fill=fill, stroke=PROT_EDGE)
    elif shape == 1:
        c.rect(x - 5.2, y - 5.2, 10.4, 10.4, fill=fill, stroke=PROT_EDGE, rx=2.4)
    else:
        c.path(k.pts([(x, y - 6.2), (x + 6.5, y + 5), (x - 6.5, y + 5)], True), fill=fill, stroke=PROT_EDGE,
               stroke_linejoin="round")


def polymerase(c, x, y):
    with c.group("polymerase"):
        c.ellipse(x, y - 1, 10, 8.5, fill=k.LIGHTGRAY, stroke=k.GRAY)


def rna(c, x, y, angle, gid="rna"):
    with c.group(gid, transform=f"translate({k.num(x)} {k.num(y)}) rotate({angle})"):
        tube(c, "M0 0 C4 -5 8 5 12 0 C16 -5 19 3 22 0", k.ORANGE, 1.5)
        c.circle(0, 0, 2.0, fill=k.ORANGE, stroke=k.shade(k.ORANGE, 0.4), width=k.LW_THIN)


def cell_body(c, ox):
    with c.group("pigment-cell"):
        c.path(k.smooth([(ox + 8, 148), (ox + 24, 108), (ox + 100, 98), (ox + 186, 104), (ox + 204, 140),
                         (ox + 197, 198), (ox + 140, 222), (ox + 52, 219), (ox + 12, 194)], closed=True),
               fill="#F7F1EA", stroke=k.shade("#C9A98A", 0.25), width=1.1)
        c.path(k.smooth([(ox + 18, 148), (ox + 36, 117), (ox + 92, 111), (ox + 150, 118), (ox + 164, 150),
                         (ox + 148, 186), (ox + 88, 196), (ox + 34, 186)], closed=True),
               fill=k.tint(k.BLUE, 0.93), stroke=k.shade(k.BLUE, 0.2), width=0.9)


def grains(c, ox, spots):
    with c.group("pigment-grains"):
        for x, y, a in spots:
            with c.group(transform=f"translate({k.num(ox + x)} {k.num(y)}) rotate({a})"):
                c.ellipse(0, 0, 4.6, 3.1, fill=MELANIN, stroke=k.shade(MELANIN, 0.35), width=k.LW_THIN)


def promoter_label(c, x):
    c.text(x, 232, "OCA2", italic=True, size=k.FS_SMALL)
    c.text(x + 26, 232, "promoter", size=k.FS_SMALL)


def brown_cell(c, ox):
    cell_body(c, ox)
    top, bot = 141.0, 163.0
    X = lambda v: ox + v
    with c.group("dna-loop"):
        tube(c, f"M{X(20)} {top} L{X(52)} {top}", k.BLUE, 1.8)
        tube(c, f"M{X(86)} {top} C{X(108)} {top} {X(128)} 130 {X(122)} 122 C{X(116)} 113 {X(94)} 120 {X(78)} 122 "
                f"C{X(58)} 124 {X(36)} 116 {X(27)} 130 C{X(17)} 146 {X(22)} {bot} {X(52)} {bot}", k.BLUE, 1.8)
        tube(c, f"M{X(52)} {bot} L{X(156)} {bot}", k.BLUE, 1.8)
    with c.group("enhancer"):
        c.rect(X(52), top - 4.5, 34, 9, fill=enhancer_fill(c), stroke=DNA_EDGE)
    variant_mark(c, X(69), top)
    with c.group("oca2-gene"):
        c.rect(X(54), bot - 3.5, 30, 7, fill=k.tint(k.BLUE, 0.45), stroke=DNA_EDGE, width=k.LW_THIN)
        c.rect(X(86), bot - 4.5, 58, 9, fill=k.BLUE, stroke=DNA_EDGE)
    with c.group("transcription-factors"):
        for i, x in enumerate((57, 69, 81)):
            factor(c, X(x), (top + bot) / 2 + 0.2, i)
    polymerase(c, X(98), bot)
    for x, y, a in ((112, 148, -25), (142, 141, -10), (126, 181, 20), (163, 172, 25)):
        rna(c, X(x), y, a)
    grains(c, ox, [(178, 122, 20), (190, 133, -30), (176, 139, 50), (187, 149, 10), (194, 161, -15),
                   (179, 160, 70), (188, 176, 35), (176, 188, -40), (189, 190, 15), (168, 199, 25),
                   (154, 207, -10), (138, 211, 40), (121, 207, -35), (104, 213, 10), (88, 207, 55),
                   (70, 210, -20), (54, 206, 30), (38, 199, -45), (172, 112, -10), (158, 196, 60),
                   (179, 204, -25), (125, 200, 15), (22, 186, 40)])
    with c.group("labels"):
        for name, x, tx, ty in (("HLTF", 57, 14, 106), ("LEF1", 69, 50, 106), ("MITF", 81, 86, 106)):
            c.text(X(tx), 96, name, size=k.FS_SMALL, anchor="start")
        c.leader([(X(24), 99), (X(55), 148)], stroke=k.INK)
        c.leader([(X(60), 99), (X(69), 147)], stroke=k.INK)
        c.leader([(X(96), 99), (X(83), 150)], stroke=k.INK)
        c.text(X(139), 232, "polymerase", size=k.FS_SMALL, anchor="middle")
        c.leader([(X(124), 224), (X(100), bot + 6)])
        promoter_label(c, X(30))
        c.leader([(X(62), 224), (X(62), bot + 4)])


def blue_cell(c, ox):
    cell_body(c, ox)
    y = 156.0
    X = lambda v: ox + v
    with c.group("dna-open"):
        tube(c, f"M{X(20)} {y - 8} C{X(34)} {y - 22} {X(52)} {y - 22} {X(68)} {y - 14} "
                f"C{X(84)} {y - 6} {X(86)} {y + 4} {X(98)} {y + 6} L{X(156)} {y + 6}", k.BLUE, 1.8)
    ey = y - 20.0
    with c.group("enhancer"):
        c.rect(X(29), ey - 4.5, 34, 9, fill=enhancer_fill(c), stroke=DNA_EDGE)
    variant_mark(c, X(46), ey)
    with c.group("oca2-gene"):
        c.rect(X(94), y + 2.5, 20, 7, fill=k.tint(k.BLUE, 0.45), stroke=DNA_EDGE, width=k.LW_THIN)
        c.rect(X(116), y + 1.5, 36, 9, fill=k.BLUE, stroke=DNA_EDGE)
    with c.group("transcription-factors"):
        factor(c, X(96), y - 22, 1)
        factor(c, X(113), y - 27, 2)
    polymerase(c, X(125), y + 6)
    rna(c, X(133), y - 12, -30)
    grains(c, ox, [(183, 134, 20), (188, 172, -30), (120, 209, 50), (56, 207, 10)])
    with c.group("labels"):
        c.text(X(108), 96, "less HLTF, LEF1 and MITF", size=k.FS_SMALL, anchor="middle")
        c.leader([(X(108), 99), (X(112), y - 34)], stroke=k.INK)
        promoter_label(c, X(66))
        c.leader([(X(98), 224), (X(103), y + 10)])


def cells(c):
    c.text(108, 244, "brown-associated allele (T)", anchor="middle", size=k.FS_LARGE)
    c.text(316, 244, "blue-associated allele (C)", anchor="middle", size=k.FS_LARGE)
    brown_cell(c, 2)
    blue_cell(c, 212)


# ------------------------------------------------------------- b: eye color
def eye_color(c):
    data = h.read("ch06-eye-color.csv")
    x0, w = 74.0, 276.0
    top = 279.0
    c.panel(3, 263, "b")
    for x, fill, s in ((74, BLUE_EYE, "B  blue"), (138, GREEN_EYE, "G  green or hazel"), (248, BROWN_EYE, "Br  brown")):
        c.rect(x, 256, 10, 8, fill=fill, stroke=k.INK, width=k.LW_THIN)
        c.text(x + 14, 263, s, size=k.FS_SMALL)
    c.text(14, 263, "genotype", size=k.FS_SMALL)
    c.text(w + x0 + 58, 273, "people", size=k.FS_SMALL, anchor="middle")
    for i, r in enumerate(data):
        n = [int(r["blue"]), int(r["green_or_hazel"]), int(r["brown"])]
        total = sum(n)
        y = top + 18 * i
        c.text(34, y + 9.5, r["genotype"], anchor="middle")
        x = x0
        with c.group(f"bar-{r['genotype'].replace('/', '')}"):
            for letter, v, fill in zip(("B", "G", "Br"), n, (BLUE_EYE, GREEN_EYE, BROWN_EYE)):
                seg = w * v / total
                pct = 100 * v / total
                s = f"{letter} {pct:.0f}%" if pct >= 1 else f"{letter} {pct:.1f}%"
                c.rect(x, y, seg, 13, fill=fill, stroke=k.INK, width=k.LW_THIN)
                if seg > 28 or (seg > 18 and letter == "B"):
                    c.text(x + seg / 2, y + 9.4, s, size=k.FS_SMALL, anchor="middle",
                           fill=k.WHITE if fill == BROWN_EYE else k.INK)
                elif letter == "B":
                    c.text(x - 4, y + 9.4, s, size=k.FS_SMALL, anchor="end")
                else:
                    c.text(x0 + w + 4, y + 9.4, s, size=k.FS_SMALL)
                x += seg
        c.text(x0 + w + 70, y + 9.4, f"{total:,}", size=k.FS_SMALL, anchor="end")


def main():
    h.args(download)
    c = k.Canvas(k.FULL, 334)
    c.panel(3, 11, "a")
    gene_map(c)
    cells(c)
    eye_color(c)
    c.save("assets/svg/ch06-herc2-oca2.svg")


if __name__ == "__main__":
    main()
