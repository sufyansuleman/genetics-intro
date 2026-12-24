"""Figure 3.5 a, b: nondisjunction in meiosis I and in meiosis II, one chromosome pair (schematic).

Crossing over is left out, so that sister chromatids are identical.
"""
import math

import kit as k
from ch03_common import color, kinetochore, rod

W, LEN, CEN = 5.0, 26.0, 10.0
c = k.Canvas(k.FULL, 9.2 * k.CM)


def single(x, y, parent):
    rod(c, x, y - LEN / 2, W, LEN, CEN, parent, edge=0.8)
    kinetochore(c, x, y - LEN / 2 + CEN, W * 1.2, parent)


def copied(x, y, parent):
    for dx in (-W * 0.55, W * 0.55):
        rod(c, x + dx, y - LEN / 2, W, LEN, CEN, parent, edge=0.8)
    c.circle(x, y - LEN / 2 + CEN, 2.2, fill=k.shade(color(parent), 0.25))


def cell(x, y, r):
    c.circle(x, y, r, fill="#F7F1EA", stroke=k.shade("#C9A98A", 0.25), width=1.0)


def arrow(x1, y1, x2, y2, fail=False):
    a = math.atan2(y2 - y1, x2 - x1)
    col = k.ORANGE if fail else k.GRAY
    c.line(x1, y1, x2 - 4 * math.cos(a), y2 - 4 * math.sin(a), stroke=col, width=2.0 if fail else k.LW,
           stroke_dasharray="4 2" if fail else None)
    c.path(k.pts([(x2, y2), (x2 - 6 * math.cos(a - 0.45), y2 - 6 * math.sin(a - 0.45)),
                  (x2 - 6 * math.cos(a + 0.45), y2 - 6 * math.sin(a + 0.45))], True), stroke="none", fill=col)


Y0, Y1, Y2 = 45.0, 120.0, 202.0


def panel(ox, letter, first, second, gametes, fail):
    """first: contents of the two cells; gametes: contents of the four gametes; fail: 1 or 2."""
    c.panel(ox + 2, 11, letter)
    mid = ox + 108
    cell(mid, Y0, 30)
    copied(mid - 10, Y0, "mother")
    copied(mid + 10, Y0, "father")
    mids = (mid - 52, mid + 52)
    for i, x in enumerate(mids):
        arrow(mid + (-22 if i == 0 else 22), Y0 + 24, x + (8 if i == 0 else -8), Y1 - 31, fail == 1)
        cell(x, Y1, 29)
        for j, p in enumerate(first[i]):
            copied(x + (j - (len(first[i]) - 1) / 2) * 20, Y1, p)
        for h in (0, 1):
            gx = x + (-26 if h == 0 else 26)
            arrow(x + (-13 if h == 0 else 13), Y1 + 28, gx + (3 if h == 0 else -3), Y2 - 27,
                  fail == 2 and i == second)
            cell(gx, Y2, 23)
            got = gametes[2 * i + h]
            for j, p in enumerate(got):
                single(gx + (j - (len(got) - 1) / 2) * 12, Y2, p)
            label = {2: "one too many", 0: "none", 1: "one"}[len(got)]
            if label == "one too many":
                c.lines(gx, Y2 + 35, ["one too", "many"], anchor="middle", size=k.FS_SMALL)
            else:
                c.text(gx, Y2 + 35, label, anchor="middle", size=k.FS_SMALL)


both = ["mother", "father"]
with c.group("error-in-meiosis-I"):
    panel(0, "a", [both, []], None, [both, both, [], []], 1)
    c.text(108 + 46, Y0 - 4, "error in", size=k.FS_SMALL)
    c.text(108 + 46, Y0 + 6, "meiosis I", size=k.FS_SMALL)
with c.group("error-in-meiosis-II"):
    panel(209, "b", [["mother"], ["father"]], 0, [["mother", "mother"], [], ["father"], ["father"]], 2)
    c.lines(209 + 146, Y0 - 4, ["error in", "meiosis II"], size=k.FS_SMALL)
c.line(212.6, 20, 212.6, 236, stroke=k.LIGHTGRAY, width=k.LW_THIN)
c.line(143, 252, 165, 252, stroke=k.ORANGE, width=2.0, stroke_dasharray="4 2")
c.text(171, 255, "division that fails", size=k.FS_SMALL)
c.save("assets/svg/ch03-nondisjunction.svg")
