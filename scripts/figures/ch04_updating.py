"""Figure 4.7: updating the chance of being a carrier with new information."""
from fractions import Fraction

import kit as k
from ch04_common import rich


def posterior(sons):
    """Chance that the daughter of a known carrier is a carrier, given only unaffected sons."""
    carrier = Fraction(1, 2) * Fraction(1, 2) ** sons
    return carrier / (carrier + Fraction(1, 2))


P = [posterior(n) for n in range(6)]
assert [str(p) for p in P] == ["1/2", "1/3", "1/5", "1/9", "1/17", "1/33"]

c = k.Canvas(k.FULL, 172)
c.panel(3, 11, "a")
X, Y, W = 41, 42, 52
rich(c, X + W, 14, [("one parent, ", False), ("Bb", True)], anchor="middle")
c.add(f'<g transform="rotate(-90 14 {Y + W})">')
rich(c, 14, Y + W, [("other parent, ", False), ("Bb", True)], anchor="middle")
c.add("</g>")
for i, a in enumerate(("B", "b")):
    c.text(X + W * (i + 0.5), Y - 6, a, size=k.FS_LARGE, italic=True, anchor="middle")
    c.text(X - 9, Y + W * (i + 0.5) + 3, a, size=k.FS_LARGE, italic=True, anchor="middle")
with c.group("punnett"):
    for r, row in enumerate((("BB", "Bb"), ("Bb", "bb"))):
        for i, g in enumerate(row):
            x, y = X + W * i, Y + W * r
            out = g == "bb"
            c.rect(x, y, W, W, fill=k.LIGHTGRAY if out else k.tint(k.BLUE, 0.85) if g == "Bb" else k.WHITE,
                   stroke=k.INK)
            c.text(x + W / 2, y + 23, g, size=k.FS_LARGE, italic=True, anchor="middle")
            for j, s in enumerate({"BB": ["not a", "carrier"], "Bb": ["carrier"], "bb": ["affected,", "ruled out"]}[g]):
                c.text(x + W / 2, y + 36 + 9.5 * j, s, size=k.FS_SMALL, anchor="middle")
            if out:
                c.line(x, y, x + W, y + W, stroke=k.GRAY)
                c.line(x, y + W, x + W, y, stroke=k.GRAY)
                # keep the words readable above the cross
                c.rect(x + 5, y + 13, W - 10, 36, fill=k.LIGHTGRAY)
                c.text(x + W / 2, y + 23, g, size=k.FS_LARGE, italic=True, anchor="middle")
                for j, s in enumerate(["affected,", "ruled out"]):
                    c.text(x + W / 2, y + 36 + 9.5 * j, s, size=k.FS_SMALL, anchor="middle")

c.panel(172, 11, "b")
X0, X1, Y0, Y1 = 224, 404, 138, 22


def px(n):
    return X0 + 10 + (X1 - X0 - 14) * n / 5


def py(p):
    return Y0 - (Y0 - Y1) * float(p) / 0.5


with c.group("axes"):
    c.line(X0, Y1 - 4, X0, Y0, stroke=k.GRAY, width=k.LW_THIN)
    c.line(X0, Y0, X1, Y0, stroke=k.GRAY, width=k.LW_THIN)
    for i in range(6):
        v = i / 10
        c.line(X0 - 3, py(v), X0, py(v), stroke=k.GRAY, width=k.LW_THIN)
        c.text(X0 - 6, py(v) + 3, f"{v:g}", size=k.FS_SMALL, anchor="end")
    for n in range(6):
        c.line(px(n), Y0, px(n), Y0 + 3, stroke=k.GRAY, width=k.LW_THIN)
        c.text(px(n), Y0 + 13, str(n), size=k.FS_SMALL, anchor="middle")
    c.text((X0 + X1) / 2, Y0 + 27, "number of unaffected sons", anchor="middle")
    for x, s in ((186, "chance that she"), (196, "is a carrier")):
        c.text(x, (Y0 + Y1) / 2, s, anchor="middle", transform=f"rotate(-90 {x} {(Y0 + Y1) / 2})")
with c.group("data"):
    c.path(k.pts([(px(n), py(p)) for n, p in enumerate(P)]), stroke=k.BLUE, width=k.LW_DATA)
    for n, p in enumerate(P):
        c.circle(px(n), py(p), 2.8, fill=k.INK)
        c.text(px(n) + 3, py(p) - 6, str(p))
c.save("assets/svg/ch04-updating.svg")
