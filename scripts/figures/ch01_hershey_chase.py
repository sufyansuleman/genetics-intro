"""Figure 1.7: blender experiment, our reading of Hershey and Chase (1952), Fig. 1, about +-1."""
import csv
import sys

import kit as k

# label, symbol, minutes, percent
SERIES = [
    ("35S outside cells", (0, 0.33, 0.67, 1.5, 2, 4, 8), (5, 42, 58, 72, 76, 78, 80)),
    ("32P outside cells", (0, 2, 4, 8), (15, 29, 33, 35)),
    ("infected bacteria able to yield phage", (0, 0.33, 0.67, 1.5, 2, 4, 8), (100, 108, 99, 111, 86, 94, 94)),
]
for name, t, v in SERIES:
    if len(t) != len(v):
        sys.exit(f"{name}: {len(t)} time points but {len(v)} values")
(k.ROOT / "data/figures").mkdir(parents=True, exist_ok=True)
with open(k.ROOT / "data/figures/ch01-hershey-chase.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["series", "minutes", "percent"])
    w.writerows((name, a, b) for name, t, v in SERIES for a, b in zip(t, v))

c = k.Canvas(k.NARROW, 198)
X0, X1, Y0, Y1 = 36, 245, 166, 10


def px(m):
    return X0 + 6 + (X1 - X0 - 6) * m / 8


def py(v):
    return Y0 - (Y0 - Y1) * v / 120


with c.group("axes"):
    c.line(X0, Y1, X0, Y0, stroke=k.GRAY, width=k.LW_THIN)
    c.line(X0, Y0, X1, Y0, stroke=k.GRAY, width=k.LW_THIN)
    for v in range(0, 121, 20):
        c.line(X0 - 3, py(v), X0, py(v), stroke=k.GRAY, width=k.LW_THIN)
        c.text(X0 - 5, py(v) + 3, str(v), anchor="end", size=k.FS_SMALL)
    for m in range(9):
        c.line(px(m), Y0, px(m), Y0 + 3, stroke=k.GRAY, width=k.LW_THIN)
        c.text(px(m), Y0 + 12, str(m), anchor="middle", size=k.FS_SMALL)
    c.text((X0 + X1) / 2, Y0 + 25, "minutes in the blender", anchor="middle")
    c.text(11, (Y0 + Y1) / 2, "percent", anchor="middle", transform=f"rotate(-90 11 {(Y0 + Y1) / 2})")

STYLE = [  # line color, dash, marker
    (k.GREEN, None, "filled"),
    (k.BLUE, None, "open"),
    (k.GRAY, "4 2.5", "square"),
]
for (name, t, v), (col, dash, mark) in zip(SERIES, STYLE):
    with c.group("series"):
        p = [(px(a), py(b)) for a, b in zip(t, v)]
        c.path(k.pts(p), stroke=col, width=k.LW_DATA, stroke_dasharray=dash)
        for x, y in p:
            if mark == "square":
                c.rect(x - 2.6, y - 2.6, 5.2, 5.2, fill=col)
            else:
                c.circle(x, y, 2.8, fill=col if mark == "filled" else k.WHITE, stroke=col, width=1.0)


def isotope(x, y, mass, element, rest, color):
    """Label with a superscript mass number."""
    c.add(f'<text x="{x}" y="{y}" font-family="{k.SANS}" font-size="{k.FS}" fill="{color}">'
          f'<tspan font-size="6" dy="-3">{mass}</tspan><tspan dy="3">{element} {rest}</tspan></text>')


with c.group("labels"):
    c.text(px(8), py(120) + 3, "infected bacteria still producing phages", anchor="end", size=k.FS_SMALL)
    isotope(px(3), py(67), 35, "S", "(protein) outside cells", k.shade(k.GREEN, 0.25))
    isotope(px(3), py(20), 32, "P", "(DNA) outside cells", k.BLUE)

c.save("assets/svg/ch01-hershey-chase.svg")
