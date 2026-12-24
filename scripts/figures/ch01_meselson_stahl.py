"""Figure 1.6: predictions of three replication models and the share of intermediate-density DNA.

Points are our reading of the published traces (Meselson and Stahl 1958, Fig. 4), error about 0.06.
"""
import csv

import kit as k
from ch01_strands import NEW, OLD, strand

c = k.Canvas(k.FULL, 310)

# (generation, share of intermediate density, error or None, source)
DATA = [(0.0, 0.0, None, "reported single species"), (0.3, 0.34, 0.06, "read from trace"),
        (0.7, 0.75, 0.06, "read from trace"), (1.0, 1.0, None, "reported single species"),
        (1.5, 0.65, 0.06, "read from trace"), (1.9, 0.48, 0.06, "read from trace"),
        (2.5, 0.41, 0.06, "read from trace"), (3.0, 0.28, 0.06, "read from trace"),
        (4.1, 0.14, 0.06, "read from trace")]
(k.ROOT / "data/figures").mkdir(parents=True, exist_ok=True)
with open(k.ROOT / "data/figures/ch01-meselson-stahl.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["generation", "share_intermediate", "reading_error", "source"])
    w.writerows([(g, s, "" if e is None else e, src) for g, s, e, src in DATA])

# ------------------------------------------------------------- a: the three models
c.panel(4, 12, "a")
LEN = 36


def molecule(x, y, a, b):
    """Duplex; a and b list the segments of each strand, H heavy (original) or L light (new)."""
    n = len(a)
    for i in range(1, 9):
        xx = x + LEN * (i - 0.5) / 8
        c.line(xx, y, xx, y + 5, stroke=k.GRAY, width=0.6)
    for yy, segs in ((y, a), (y + 5, b)):
        for i, s in enumerate(segs):
            strand(c, f"M{k.num(x + LEN * i / n)} {yy} L{k.num(x + LEN * (i + 1) / n)} {yy}", new=s == "L", w=2.8)


# density tube: light at the top, heavy at the bottom
LEVEL = {"light": 6, "mid": 18, "heavy": 30}


def tube(x, y, bands):
    """bands = (level offset, share of the DNA)."""
    c.rect(x, y, 16, 36, fill=k.PALE, stroke=k.GRAY, width=k.LW_THIN, rx=3)
    for off, share in bands:
        t = 1.2 + 5 * share
        c.rect(x + 1.5, y + off - t / 2, 13, t, fill=k.INK)


HH, LL, HL = ("H", "H"), ("L", "L"), ("H", "L")
H, M, L = LEVEL["heavy"], LEVEL["mid"], LEVEL["light"]
MODELS = [
    ("conservative", [[HH], [HH, LL], [HH, LL, LL, LL]], [[(H, 1)], [(H, .5), (L, .5)], [(H, .25), (L, .75)]]),
    ("semiconservative", [[HH], [HL, HL], [HL, LL, HL, LL]], [[(H, 1)], [(M, 1)], [(M, .5), (L, .5)]]),
    ("dispersive", [[HH], [("HLHL", "LHLH"), ("LHLH", "HLHL")],
                    [("HLLLHLLL", "LLHLLLHL"), ("LHLLLHLL", "LLLHLLLH"),
                     ("LLHLLLHL", "HLLLHLLL"), ("LLLHLLLH", "LHLLLHLL")]],
     [[(H, 1)], [(M, 1)], [((M + L) / 2, 1)]]),
]
COLS = (92, 188, 284)
for i, x in enumerate(COLS):
    c.text(x + 29, 14, f"generation {i}", anchor="middle")
for r, (name, mols, bands) in enumerate(MODELS):
    top = 20 + r * 49
    with c.group(f"model-{name}"):
        c.text(8, top + 24, name)
        for x, ms, bs in zip(COLS, mols, bands):
            y0 = top + 22 - (len(ms) * 11 - 6) / 2
            for j, m in enumerate(ms):
                molecule(x, y0 + 11 * j, *[tuple(s) for s in m])
            tube(x + 43, top + 4, bs)
    if r < 2:
        c.line(8, top + 46, 350, top + 46, stroke=k.LIGHTGRAY, width=k.LW_THIN)

with c.group("band-key"):
    top = 20 + 49
    for lab, off in (("light", L), ("intermediate", M), ("heavy", H)):
        c.line(346, top + 4 + off, 355, top + 4 + off, stroke=k.GRAY, width=k.LW_THIN)
        c.text(358, top + 7 + off, lab)
    c.text(358, top - 2, "density")
with c.group("strand-key"):
    strand(c, "M92 172 L114 172", w=2.8)
    c.text(119, 175, "heavy strand (original)")
    strand(c, "M236 172 L258 172", new=True, w=2.8)
    c.text(263, 175, "light strand (new)")

# ------------------------------------------------------------- b: data
c.panel(4, 188, "b")
X0, X1, Y0, Y1 = 48, 290, 278, 193   # y0 = share 0, y1 = share 1


def px(g):
    return X0 + 6 + (X1 - X0 - 6) * g / 4.5


def py(s):
    return Y0 - (Y0 - Y1) * s


with c.group("axes"):
    c.line(X0, Y1 - 4, X0, Y0 + 6, stroke=k.GRAY, width=k.LW_THIN)
    c.line(X0, Y0 + 6, X1, Y0 + 6, stroke=k.GRAY, width=k.LW_THIN)
    for s in (0, 0.25, 0.5, 0.75, 1):
        c.line(X0 - 3, py(s), X0, py(s), stroke=k.GRAY, width=k.LW_THIN)
        c.text(X0 - 6, py(s) + 3, f"{s:g}", anchor="end", size=k.FS_SMALL)
    for g in range(5):
        c.line(px(g), Y0 + 6, px(g), Y0 + 9, stroke=k.GRAY, width=k.LW_THIN)
        c.text(px(g), Y0 + 18, str(g), anchor="middle", size=k.FS_SMALL)
    c.text((X0 + X1) / 2, Y0 + 29, "generations in light medium", anchor="middle")
    for x, row in ((11, "share of"), (21, "intermediate DNA")):
        c.text(x, (Y0 + Y1) / 2, row, anchor="middle", transform=f"rotate(-90 {x} {(Y0 + Y1) / 2})")

with c.group("predictions"):
    semi = [(g / 50, 2 * (2 ** (g / 50) - 1) / 2 ** (g / 50)) for g in range(51)]
    semi += [(g / 50, 2 / 2 ** (g / 50)) for g in range(50, 226)]
    c.path(k.pts([(px(g), py(s)) for g, s in semi]), stroke=k.BLUE, width=k.LW_DATA)
    c.path(k.pts([(px(0), py(0)), (px(4.5), py(0))]), stroke=k.ORANGE, width=k.LW_DATA, stroke_dasharray="4 2.5")

with c.group("observations"):
    for g, s, e, _ in DATA:
        x, y = px(g), py(s)
        if e is None:
            c.path(k.pts([(x, y - 4), (x + 4, y), (x, y + 4), (x - 4, y)], True), fill=k.WHITE, width=1.0)
        else:
            c.line(x, py(s - e), x, py(s + e), width=k.LW)
            for v in (s - e, s + e):
                c.line(x - 2.2, py(v), x + 2.2, py(v), width=k.LW)
            c.circle(x, y, 2.4, fill=k.INK)

with c.group("data-key"):
    c.circle(310, 206, 2.4, fill=k.INK)
    c.line(310, 201, 310, 211, width=k.LW)
    c.text(321, 209, "read from the traces")
    c.path("M310 221 L314 225 L310 229 L306 225 Z", fill=k.WHITE, width=1.0)
    c.text(321, 228, "only one kind reported")
    c.line(300, 244, 318, 244, stroke=k.BLUE, width=k.LW_DATA)
    c.text(321, 247, "semiconservative")
    c.text(321, 257, "prediction")
    c.line(300, 270, 318, 270, stroke=k.ORANGE, width=k.LW_DATA, stroke_dasharray="4 2.5")
    c.text(321, 273, "conservative")
    c.text(321, 283, "prediction")

c.save("assets/svg/ch01-meselson-stahl.svg")
