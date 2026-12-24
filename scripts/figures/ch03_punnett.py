"""Figure 3.6: Punnett square for two carriers, and binomial chances for 4 and for 20 children."""
import math

import kit as k
from ch03_common import kinetochore, rod

c = k.Canvas(k.FULL, 8.0 * k.CM)


def mini(x, y, parent, allele, label=True):
    """Short chromosome rod with its allele band; A has a black band, a has an open band."""
    rod(c, x, y - 12, 6.5, 24, 8, parent, edge=0.9)
    c.rect(x - 3.25, y + 2.5, 6.5, 4, fill=k.INK if allele == "A" else k.WHITE, stroke=k.INK, width=0.7)
    if label:
        c.text(x + 7, y + 7.5, allele, italic=True, size=k.FS_LARGE)


# ------------------------------------------------------------- a: Punnett square
c.panel(2, 11, "a")
X0, Y0, S = 46.0, 64.0, 60.0
with c.group("gametes-mother"):
    c.text(X0 + S, 13, "eggs", anchor="middle")
    for i, g in enumerate("Aa"):
        mini(X0 + S * (i + 0.5) - 4, 38, "mother", g)
with c.group("gametes-father"):
    c.text(12, Y0 + S, "sperm", anchor="middle", transform=f"rotate(-90 12 {Y0 + S})")
    for i, g in enumerate("Aa"):
        mini(26, Y0 + S * (i + 0.5), "father", g)
with c.group("square"):
    for r, f in enumerate("Aa"):
        for col, m in enumerate("Aa"):
            x, y = X0 + S * col, Y0 + S * r
            c.rect(x, y, S, S, fill="#D9D9D9" if m + f == "aa" else k.WHITE, stroke=k.GRAY, width=k.LW)
            mini(x + S / 2 - 8, y + 22, "mother", m, label=False)
            mini(x + S / 2 + 8, y + 22, "father", f, label=False)
            geno = "".join(sorted(m + f))  # capital first
            c.text(x + S / 2, y + 50, geno, italic=True, size=k.FS_LARGE, anchor="middle")
c.text(X0 + S, Y0 + 2 * S + 15, "each box has a chance of 1 in 4", anchor="middle", size=k.FS_SMALL)

# ------------------------------------------------------------- b, c: binomial


def binom(n, x, p=0.25):
    return math.comb(n, x) * p ** x * (1 - p) ** (n - x)


XA, XB, YMAX = 236.0, 410.0, 45.0


def px(share):
    return XA + (XB - XA) * share / 100


def bars(n, y0, height, width, letter, ytop, values):
    probs = [100 * binom(n, i) for i in range(n + 1)]
    py = lambda v: y0 - height * v / YMAX
    c.panel(178, ytop, letter)
    with c.group(f"bars-{n}-children"):
        c.text(XB + 8, ytop, f"{n} children", anchor="end")
        c.line(XA - 16, y0, XB + 9, y0, stroke=k.GRAY, width=k.LW_THIN)
        c.line(XA - 16, y0, XA - 16, py(YMAX), stroke=k.GRAY, width=k.LW_THIN)
        for v in (0, 20, 40):
            c.line(XA - 19, py(v), XA - 16, py(v), stroke=k.GRAY, width=k.LW_THIN)
            c.text(XA - 21, py(v) + 3, str(v), anchor="end", size=k.FS_SMALL)
        for i, v in enumerate(probs):
            x = px(100 * i / n)
            c.rect(x - width / 2, py(v), width, height * v / YMAX, fill="#6E6E6E")
            if values:
                c.text(x, py(v) - 3, f"{v:.1f}%", anchor="middle", size=k.FS_SMALL)
        for t in (0, 25, 50, 75, 100):
            c.line(px(t), y0, px(t), y0 + 3, stroke=k.GRAY, width=k.LW_THIN)
            c.text(px(t), y0 + 12, f"{t}%", anchor="middle", size=k.FS_SMALL)
    return probs


b = bars(4, 93.0, 70.0, 14.0, "b", 11, True)
cc = bars(20, 190.0, 66.0, 6.5, "c", 120, False)
print("4 children", [round(v, 1) for v in b])
print("20 children", [round(v, 1) for v in cc], "13 or more", sum(cc[13:]))
c.add(f'<text x="{k.num((XA + XB) / 2)}" y="216" font-family="{k.SANS}" font-size="{k.FS}" fill="{k.INK}" '
      'text-anchor="middle">share of the children who are <tspan font-style="italic">aa</tspan></text>')
c.text(195, 108, "share of families (%)", anchor="middle", transform="rotate(-90 195 108)")
c.save("assets/svg/ch03-punnett.svg")
