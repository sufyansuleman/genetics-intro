"""Figure 7.3: how a haplotype is trimmed (schematic) and linkage disequilibrium around -13910T (CEU, Ensembl)."""
import kit as k
from ch07_common import DATA, axes, italic_text, read, vtext

LD = [(-int(r["offset_bp"]) / 1000, float(r["r2"]), r["variant"]) for r in read(DATA / "ch07-ld.csv")]
GENES = [(r["gene"], int(r["start"]), int(r["end"])) for r in read(DATA / "ch07-ld-genes.csv")]
SITE = 135851076
high = [(x, r2, v) for x, r2, v in LD if r2 >= 0.8]
print(len(LD), "variants;", len(high), "with r2 >= 0.8, from", min(high)[0], "to", max(high)[0], "kb (negative = upstream)")
print([(v, x, r2) for x, r2, v in high])

c = k.Canvas(k.FULL, 9.0 * k.CM)

# ------------------------------------------------------------- a: schematic
c.panel(2, 11, "a")
X0, L, H, GAP = 8.0, 104.0, 4.2, 1.5
VAR = X0 + 0.55 * L


def pattern(i):
    """Eight gray chromosome patterns."""
    return [k.LIGHTGRAY, "#8F8F8F", c.hatch(k.GRAY, 45, 2.4, 0.4, k.WHITE), c.hatch(k.GRAY, 90, 2.0, 0.4, k.WHITE),
            "#BDBDBD", c.hatch(k.GRAY, -45, 2.4, 0.4, k.PALE), k.WHITE,
            c.hatch(k.GRAY, 45, 3.4, 0.9, k.LIGHTGRAY)][i]


def chromosome(y, pieces, variant):
    """pieces = [(from, to, fill)] as fractions of the length."""
    for a, b, fill in pieces:
        c.rect(X0 + a * L, y, (b - a) * L, H, fill=fill)
    c.rect(X0, y, L, H, stroke=k.GRAY, width=k.LW_THIN)
    if variant:
        c.rect(VAR - 1.6, y - 0.5, 3.2, H + 1, fill=k.ORANGE, stroke=k.INK, width=0.6)


def arrow(y):
    x = X0 + L / 2
    c.line(x, y, x, y + 7, stroke=k.GRAY, width=k.LW)
    c.path(k.pts([(x, y + 10), (x - 3, y + 5), (x + 3, y + 5)], True), stroke="none", fill=k.GRAY)


# for each later row: chromosome -> (start, end) of the blue stretch that came with the variant
ROWS = [{2: (0.0, 1.0)},
        {0: (0.06, 0.94), 2: (0.0, 1.0), 3: (0.0, 0.88), 5: (0.14, 1.0)},
        {0: (0.15, 0.89), 1: (0.08, 0.86), 2: (0.0, 0.92), 3: (0.11, 0.84), 5: (0.2, 0.96), 6: (0.05, 0.8)},
        {0: (0.44, 0.71), 1: (0.34, 0.62), 2: (0.49, 0.83), 3: (0.41, 0.58), 4: (0.52, 0.74), 5: (0.28, 0.66),
         6: (0.47, 0.64)}]
LABELS = [["a new variant"], ["it spreads"], ["common, on", "a long shared", "segment"],
          ["much later,", "crossing over", "has trimmed it"]]
y = 22.0
for n, (row, label) in enumerate(zip(ROWS, LABELS)):
    with c.group(f"time-{n + 1}"):
        for i in range(8):
            yy = y + i * (H + GAP)
            if i in row:
                a, b = row[i]
                pieces = [(a, b, k.BLUE)]
                if a > 0:
                    pieces.append((0, a, pattern((i + 3 + n) % 8)))
                if b < 1:
                    pieces.append((b, 1, pattern((i + 5 + 2 * n) % 8)))
            else:
                pieces = [(0, 1, pattern(i))]
            chromosome(yy, pieces, i in row)
        mid = y + 4 * (H + GAP)
        c.lines(X0 + L + 9, mid - (len(label) - 1) * 5 + 2, label, size=k.FS_SMALL, leading=1.25)
    y += 8 * (H + GAP) + 13
    if n < 3:
        arrow(y - 12.5)
c.leader([(X0 + L + 7, 22 + 4 * (H + GAP) - 1), (VAR + 2, 22 + 2 * (H + GAP) + 2)], dot=False)

# ------------------------------------------------------------- b: linkage disequilibrium
c.panel(188, 11, "b")
X0, X1, Y0, Y1 = 218.0, 418.0, 182.0, 36.0


def px(kb):
    return X0 + (X1 - X0) * (kb + 250) / 500


def py(v):
    return Y0 - (Y0 - Y1) * v


axes(c, X0, X1, Y0, Y1, [(v, f"{v}".replace("-", "−")) for v in range(-200, 201, 100)],
     [(v / 10, f"{v / 10:.1f}") for v in range(0, 11, 2)], px, py)
italic_text(c, 195, (Y0 + Y1) / 2, [], anchor="middle")
c.add(f'<g transform="rotate(-90 195 {k.num((Y0 + Y1) / 2)})">')
italic_text(c, 195, (Y0 + Y1) / 2, [("r", True), ("² with −13910T", False)], anchor="middle")
c.add("</g>")
c.line(X0, py(0.8), X1, py(0.8), stroke=k.MIDGRAY, width=k.LW_THIN, stroke_dasharray="1.5 2")
with c.group("variants"):
    for x, r2, v in LD:
        if abs(x) <= 250:
            strong = r2 >= 0.8
            c.circle(px(x), py(r2), 2.0 if strong else 1.5, fill=k.BLUE if strong else "none",
                     stroke=k.BLUE, width=0.6)
with c.group("labels"):
    xx, yy = px(0), py(1.0)
    c.path(k.pts([(xx, yy - 4), (xx + 3.4, yy), (xx, yy + 4), (xx - 3.4, yy)], True), fill=k.ORANGE, stroke=k.INK,
           width=0.8)
    c.leader([(xx + 22, 24), (xx + 2, yy - 4)], dot=False)
    c.text(xx + 24, 27, "−13910T", size=k.FS_SMALL)
    near = next((x, r2) for x, r2, v in LD if v == "rs182549")
    c.leader([(xx - 26, 24), (px(near[0]) - 1, py(near[1]) - 2)], dot=False)
    italic_text(c, xx - 28, 27, [("−22018, ", False), ("r", True), ("² = 1", False)], size=k.FS_SMALL, anchor="end")
c.text((X0 + X1) / 2, Y0 + 24, "distance from −13910 (kb)", anchor="middle")
with c.group("genes"):
    lo, hi = SITE - 250000, SITE + 250000
    place = {"DARS1": 0, "MCM6": 1, "LCT": 0, "UBXN4": 1, "R3HDM1": 0}
    for name, start, end in GENES:
        a, b = max(px(-(end - SITE) / 1000), X0), min(px(-(start - SITE) / 1000), X1)
        if b <= a:
            continue
        yy = 216 + 17 * place[name]
        c.rect(a, yy, b - a, 5, fill=k.tint(k.BLUE, 0.4), stroke=k.shade(k.BLUE, 0.2), width=k.LW_THIN)
        c.text((a + b) / 2, yy + 13.5, name, italic=True, anchor="middle", size=k.FS_SMALL)
    c.text(X0 - 7, 228, "genes", anchor="end", size=k.FS_SMALL)
c.save("assets/svg/ch07-haplotype.svg")
