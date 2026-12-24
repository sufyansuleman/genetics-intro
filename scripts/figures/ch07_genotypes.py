"""Figure 7.1: ten people, the Hardy-Weinberg square, observed and expected genotype counts (sample GBR)."""
import kit as k
from ch03_common import rod
from ch07_common import DATA, axes, italic_text, read

r = read(DATA / "ch07-genotypes.csv")[0]
OBS = [int(r[g]) for g in ("TT", "CT", "CC")]
N = sum(OBS)
p = (2 * OBS[0] + OBS[1]) / (2 * N)
q = 1 - p
EXP = [p * p * N, 2 * p * q * N, q * q * N]
print(f"N={N} T copies={2 * OBS[0] + OBS[1]} of {2 * N} p={p:.4f} expected " + " ".join(f"{e:.2f}" for e in EXP))
chi = sum((o - e) ** 2 / e for o, e in zip(OBS, EXP))
print(f"chi-square {chi:.2f}; ten people in these proportions " + " ".join(f"{10 * o / N:.2f}" for o in OBS))

c = k.Canvas(k.FULL, 7.0 * k.CM)
T_FILL, C_FILL = k.ORANGE, k.WHITE


def mark(x, y, t, w=8.0):
    c.rect(x - w / 2, y - 2.6, w, 5.2, fill=T_FILL if t else C_FILL, stroke=k.INK, width=0.8)


# ------------------------------------------------------------- a: ten people
c.panel(2, 11, "a")
W, LEN = 6.0, 54.0
CEN, LOCUS = 93.0 / 242.2 * LEN, 135.85 / 242.2 * LEN  # chromosome 2 to scale
PEOPLE = [("T", "T")] * 5 + [("T", "C"), ("C", "T"), ("T", "C"), ("C", "T"), ("C", "C")]
for i, (m, f) in enumerate(PEOPLE):
    x, y = 17 + (i % 5) * 29.5, 20 + (i // 5) * 72
    with c.group(f"person-{i + 1}"):
        for xx, parent, allele in ((x - 5, "mother", m), (x + 5, "father", f)):
            rod(c, xx, y, W, LEN, CEN, parent, edge=0.8)
            mark(xx, y + LOCUS, allele == "T")
        c.text(x, y + LEN + 12, "CT" if m != f else m + f, italic=True, anchor="middle")
with c.group("key"):
    y = 170
    for x, parent, s in ((12, "mother", "from mother"), (84, "father", "from father")):
        rod(c, x, y - 8, W, 17, 8, parent, edge=0.8)
        c.text(x + 7, y + 4, s, size=k.FS_SMALL)
    y = 190
    mark(12, y, True)
    italic_text(c, 19, y + 3, [("T", True)], size=k.FS_SMALL)
    mark(84, y, False)
    italic_text(c, 91, y + 3, [("C", True)], size=k.FS_SMALL)

# ------------------------------------------------------------- b: the square
c.panel(160, 11, "b")
X, Y, S = 196.0, 48.0, 104.0
c.text(X + S / 2, 16, "one copy", anchor="middle", size=k.FS_SMALL)
for x, a, v in ((X + S * p / 2, "T", p), (X + S * (p + q / 2), "C", q)):
    italic_text(c, x, 30, [(a, True)], anchor="middle")
    c.text(x, 41, f"{v:.2f}", anchor="middle", size=k.FS_SMALL)
for y, a, v in ((Y + S * p / 2, "T", p), (Y + S * (p + q / 2), "C", q)):
    italic_text(c, X - 12, y - 2, [(a, True)], anchor="middle")
    c.text(X - 12, y + 9, f"{v:.2f}", anchor="middle", size=k.FS_SMALL)
c.text(168, Y + S / 2, "other copy", anchor="middle", size=k.FS_SMALL, transform=f"rotate(-90 168 {Y + S / 2})")
with c.group("square"):
    cells = [(0, 0, p, p, "TT", "p²", p * p, k.tint(k.ORANGE, 0.55)),
             (p, 0, q, p, "CT", "pq", p * q, k.tint(k.ORANGE, 0.80)),
             (0, p, p, q, "CT", "pq", p * q, k.tint(k.ORANGE, 0.80)),
             (p, p, q, q, "CC", "q²", q * q, k.WHITE)]
    for x0, y0, w, h, g, letters, area, fill in cells:
        x, y, w, h = X + x0 * S, Y + y0 * S, w * S, h * S
        c.rect(x, y, w, h, fill=fill, stroke=k.INK)
        cx, cy = x + w / 2, y + h / 2
        rows = [(g, True), (letters, True), (f"{area:.2f}", False)]
        for j, (s, it) in enumerate(rows):
            c.text(cx, cy - 6 + 9.2 * j, s, italic=it, anchor="middle", size=k.FS_SMALL)

# ------------------------------------------------------------- c: observed and expected
c.panel(308, 11, "c")
X0, X1, Y0, Y1 = 352.0, 423.0, 140.0, 24.0


def py(v):
    return Y0 - (Y0 - Y1) * v / 50


axes(c, X0, X1, Y0, Y1, [], [(v, str(v)) for v in range(0, 51, 10)], None, py)
c.text(322, (Y0 + Y1) / 2, "people", anchor="middle", transform=f"rotate(-90 322 {(Y0 + Y1) / 2})")
with c.group("bars"):
    for i, (g, o, e) in enumerate(zip(("TT", "CT", "CC"), OBS, EXP)):
        x = X0 + 12 + i * 23
        c.rect(x - 8.5, py(o), 8.5, Y0 - py(o), fill=k.BLUE, stroke=k.BLUE, width=0.8)
        c.rect(x, py(e), 8.5, Y0 - py(e), fill=k.WHITE, stroke=k.BLUE, width=0.8)
        c.text(x, Y0 + 12, g, italic=True, anchor="middle", size=k.FS_SMALL)
        c.text(x, 169, str(o), anchor="middle", size=k.FS_SMALL)
        c.text(x, 186, f"{e:.1f}", anchor="middle", size=k.FS_SMALL)
for y, fill, s in ((169, k.BLUE, "observed"), (186, k.WHITE, "expected")):
    c.rect(308, y - 7, 7.5, 7.5, fill=fill, stroke=k.BLUE, width=0.8)
    c.text(318, y, s, size=k.FS_SMALL)
c.save("assets/svg/ch07-genotypes.svg")
