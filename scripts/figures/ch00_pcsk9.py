"""Figure 0.4: risk in carriers of PCSK9 variants and in users of a PCSK9-blocking drug.

Data in data/figures/ch00-pcsk9.csv, checked against the published abstracts.
"""
import csv
import math

import kit as k

with open(k.ROOT / "data/figures/ch00-pcsk9.csv", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))

c = k.Canvas(k.FULL, 237)
PX0, PX1, LO, HI = 180, 344, 0.02, 1.5
LDL_X = 388


def px(v):
    return PX0 + (PX1 - PX0) * math.log(v / LO) / math.log(HI / LO)


def circle(x, y):
    c.circle(x, y, 3.4, fill=k.BLUE, stroke=k.shade(k.BLUE, 0.3), width=k.LW_THIN)


def square(x, y):
    c.rect(x - 2.2, y - 2.2, 4.4, 4.4, fill=k.GREEN, stroke=k.shade(k.GREEN, 0.3), width=k.LW_THIN)


GROUPS = (("off", "Gene switched off", circle), ("mild", "Milder variant (letter T in Figure 0.2a)", circle),
          ("drug", "Drug that blocks the PCSK9 protein", square))

c.lines(LDL_X, 10, ["Change in LDL", "cholesterol"], size=8.5, anchor="middle")
c.text(px(1) - 5, 34, "← lower risk", anchor="end")
c.text(px(1) + 5, 34, "higher →")

y = 34
ys = []
for gid, title, mark in GROUPS:
    with c.group(f"group-{gid}"):
        mark(8, y - 3)
        c.text(16, y, title, size=9, weight="bold")
        for r in [r for r in rows if r["group"] == gid]:
            y += 15
            c.text(16, y, f"{r['label']}, {r['year']}" if gid != "drug" else r["label"], size=8)
            x, a, b = (px(float(r[n])) for n in ("estimate", "low", "high"))
            color = k.shade(k.GREEN if gid == "drug" else k.BLUE, 0.25)
            c.line(a, y - 3, b, y - 3, stroke=color, width=k.LW_DATA)
            for xx in (a, b):
                c.line(xx, y - 5.8, xx, y - 0.2, stroke=color, width=k.LW_DATA)
            mark(x, y - 3)
            if gid == "drug":  # narrow ranges stay visible on top of the square
                c.line(a, y - 3, b, y - 3, stroke=k.INK, width=k.LW_THIN)
            c.text(LDL_X, y, r["ldl_change"], size=8.5, anchor="middle")
        y += 22

AX = 199
with c.group("axis"):
    c.line(px(1), 39, px(1), AX, stroke=k.GRAY, width=k.LW, stroke_dasharray="3 2")
    c.line(PX0, AX, PX1, AX, stroke=k.GRAY, width=k.LW_THIN)
    for v, lab in ((0.02, "0.02"), (0.05, "0.05"), (0.1, "0.1"), (0.2, "0.2"), (0.5, "0.5"), (1, "1")):
        c.line(px(v), AX, px(v), AX + 3, stroke=k.GRAY, width=k.LW_THIN)
        c.text(px(v), AX + 12, lab, size=8, anchor="middle")
    mid = (PX0 + PX1) / 2
    c.text(mid, AX + 24, "Risk compared with people without the variant or drug", anchor="middle")
    c.text(mid, AX + 35, "(1 means the same risk, 0.5 means half the risk)", anchor="middle")

c.save("assets/svg/ch00-pcsk9.svg")
