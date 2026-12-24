"""Figure 5.4: DNA damage, nucleotide excision repair, and a new variant at a CpG site. Schematic.

After Chatterjee and Walker 2017; drawn by us.
"""
import math

import kit as k
from ch05_common import P3, P5, PROT_EDGE, arrow, letter, octagon, tube

STEP = 9.0
NEW = k.LIGHTBLUE
EDGE = k.shade(k.ORANGE, 0.5)


def strand(c, x0, x1, y, color=k.BLUE, w=2.0):
    tube(c, f"M{k.num(x0)} {k.num(y)} L{k.num(x1)} {k.num(y)}", color, w)


def ends(c, x0, x1, y, five_left):
    a, b = (P5, P3) if five_left else (P3, P5)
    c.text(x0 - 3, y + 3, a, anchor="end", size=k.FS_SMALL, weight="bold")
    c.text(x1 + 3, y + 3, b, size=k.FS_SMALL, weight="bold")


def duplex(c, x, y, top, bottom, mark=(), labels=False, newtop=False, newbot=False, pad=3.0, pairs=True):
    """Flat duplex, top strand 5' to 3' to the right; x is the left end. mark = (strand, index) of changes."""
    n = len(top)
    x1 = x + pad * 2 + STEP * n
    xs = [x + pad + STEP * (i + 0.5) for i in range(n)]
    strand(c, x, x1, y, NEW if newtop else k.BLUE)
    strand(c, x, x1, y + 27, NEW if newbot else k.BLUE)
    for i, xx in enumerate(xs):
        a, b = top[i], bottom[i]
        if pairs and a != " " and b != " " and k.complement(a) == b:
            c.line(xx, y + 12.6, xx, y + 14.4, stroke=k.BLUE, width=0.9)
        for s, ch, yy in ((0, a, y + 11), (1, b, y + 23)):
            if ch != " ":
                letter(c, xx, yy, ch, (s, i) in mark, box=7.2)
    if labels:
        ends(c, x, x1, y, True)
        ends(c, x, x1, y + 27, False)
    return xs, x1


def panel_a(c):
    c.panel(2, 11, "a")
    with c.group("panel-a"):
        hy, r = 34.0, 13.0
        k.dna_helix(c, 24, hy, 290, r, 52, horizontal=True)
        k.dna_helix(c, 332, hy, 74, r, 52, horizontal=True, phase=(308 % 52) / 52 * 360)
        for x, a, b in ((24, P5, P3), (406, P3, P5)):
            anchor, dx = ("end", -3) if x == 24 else ("start", 3)
            c.text(x + dx, hy - 7, a, anchor=anchor, size=k.FS_SMALL, weight="bold")
            c.text(x + dx, hy + 13, b, anchor=anchor, size=k.FS_SMALL, weight="bold")
        centers = (58.0, 164.0, 268.0, 372.0)
        spots = (64.0, 152.0, 252.0, 323.0)
        for i, sx in enumerate(spots):
            if i < 3:
                c.circle(sx, hy, r + 4.5, stroke=k.ORANGE, width=1.5)
            else:
                c.path(f"M{sx - 3} {hy - 17} l6 9 l-6 8 l6 9 l-6 8", stroke=k.ORANGE, width=1.5)
            top = hy + (r + 4.5 if i < 3 else 19)
            c.leader([(sx, top), (centers[i], 66)], dot=False)
        # magnified views
        y = 74.0
        w = 4 * STEP + 6
        for i, cx in enumerate(centers):
            x = cx - w / 2
            with c.group(f"damage-{i + 1}"):
                if i == 0:
                    duplex(c, x, y, "AGCT", "TTGA", mark=((0, 1), (1, 1)), labels=True)
                elif i == 1:
                    xs, _ = duplex(c, x, y, "CA T", "GTCA", labels=True)
                    c.rect(xs[2] - 3.8, y + 2.6, 7.6, 10.4, stroke=k.ORANGE, width=1.0, stroke_dasharray="2 1.4")
                elif i == 2:
                    xs, _ = duplex(c, x, y, "GTTC", "CAAG", labels=True)
                    c.rect(xs[1] - 4.6, y + 2.6, STEP + 9.2, 10.6, fill=k.tint(k.ORANGE, 0.55), stroke=EDGE,
                           width=1.1, rx=4)
                    for xx, ch in ((xs[1], "T"), (xs[2], "T")):
                        letter(c, xx, y + 11, ch)
                else:
                    xl, _ = duplex(c, x - 5, y, "AG", "TC", pad=2)
                    xr, x1 = duplex(c, x + 2 * STEP + 9, y, "CT", "GA", pad=2)
                    ends(c, x - 5, x1, y, True)
                    ends(c, x - 5, x1, y + 27, False)
        for cx, what, how in zip(centers, ("mismatch G·T", "base missing", "two T fused by UV", "both strands broken"),
                                 (("mismatch repair",), ("base excision", "repair"), ("nucleotide", "excision repair"),
                                  ("homologous", "recombination", "or end joining"))):
            c.text(cx, 115, what, anchor="middle", size=k.FS_SMALL)
            c.lines(cx, 128, how, size=k.FS_SMALL, anchor="middle", weight="bold")


def panel_b(c):
    c.panel(2, 169, "b")
    c.text(14, 169, "nucleotide excision repair", size=k.FS_LARGE)
    y = 205.0
    w, x0s = 82.0, (15.0, 122.0, 229.0, 336.0)
    n = 9
    pitch = w / n
    top, bot = "CAGTTGCAT", "GTCAACGTA"
    xs0 = [pitch * (i + 0.5) for i in range(n)]
    cut0, cut1 = pitch * 1, pitch * 8  # the two cuts on the damaged strand

    def bulge(x, i):
        return -7.0 * math.exp(-(((x - pitch * 4) / (pitch * 1.6)) ** 2))

    def top_path(x, a, b, lift):
        pts = [(x + a + (b - a) * j / 30, y + lift(a + (b - a) * j / 30, 0)) for j in range(31)]
        tube(c, k.pts(pts), k.BLUE, 2.0)

    def bottom(x, lift=lambda a, i: 0.0, show=range(n)):
        strand(c, x, x + w, y + 27)
        for i in range(n):
            letter(c, x + xs0[i], y + 23, bot[i], size=k.FS_SMALL)

    flat = lambda a, i: 0.0
    open_up = lambda a, i: 1.6 * bulge(a, i)
    for step, x in enumerate(x0s):
        with c.group(f"step-{step + 1}"):
            if step == 1:
                c.ellipse(x + cut0 + 4, y + 7, 13, 21, fill=k.LIGHTGRAY, stroke=k.GRAY)
                c.ellipse(x + cut1 - 4, y + 7, 13, 21, fill=k.LIGHTGRAY, stroke=k.GRAY)
            bottom(x)
            if step == 0:
                top_path(x, 0, w, bulge)
                lift = bulge
            elif step == 1:
                top_path(x, 0, w, open_up)
                lift = open_up
            elif step == 2:
                top_path(x, 0, cut0, flat)
                top_path(x, cut1, w, flat)
                piece = [(x + cut0 + (cut1 - cut0) * j / 30, y - 16 - 6 * math.sin(math.pi * j / 30))
                         for j in range(31)]
                tube(c, k.pts(piece), k.BLUE, 2.0)
                for i in range(1, 8):
                    yy = y - 16 - 6 * math.sin(math.pi * (xs0[i] - cut0) / (cut1 - cut0))
                    letter(c, x + xs0[i], yy + 11, top[i], i in (3, 4), box=7.0, size=k.FS_SMALL)
                lift = flat
            else:
                top_path(x, 0, cut0, flat)
                top_path(x, cut1, w, flat)
                strand(c, x + cut0, x + pitch * 6.1, y, NEW)
                c.path(f"M{k.num(x + pitch * 6.2)} {y} L{k.num(x + cut1)} {y}", stroke=k.MIDGRAY, width=0.8,
                       stroke_dasharray="2 1.6")
                c.ellipse(x + pitch * 6.7, y - 1, 9, 8, fill=k.tint(k.GREEN, 0.45), stroke=PROT_EDGE)
                arrow(c, [(x + pitch * 4.2, y - 9), (x + pitch * 6.6, y - 13), (x + pitch * 8, y - 11)],
                      stroke=k.INK, width=0.9, head=4)
                lift = flat
            for i in range(n):
                if step == 2 and 1 <= i <= 7:
                    continue
                if step == 3 and i > 5:
                    continue
                yy = y + 11 + lift(xs0[i], 0)
                letter(c, x + xs0[i], yy, top[i], step < 2 and i in (3, 4), box=7.0, size=k.FS_SMALL)
            if step == 1:
                for cx in (cut0, cut1):
                    xx = x + cx
                    yy = y + open_up(cx, 0)
                    c.line(xx - 2.5, yy - 9, xx + 2.5, yy + 7, stroke=k.ORANGE, width=1.8)
            if step == 0:
                ends(c, x, x + w, y, True)
                ends(c, x, x + w, y + 27, False)
    for x in x0s[:3]:
        arrow(c, [(x + w + 8, y + 14), (x + w + 22, y + 14)], curve=False)
    for x, rows in zip(x0s, (("fused T bend", "the helix"), ("proteins open it", "and cut twice"),
                             ("the short piece", "leaves"), ("polymerase fills,", "ligase seals"))):
        c.lines(x + w / 2, y + 43, rows, size=k.FS_SMALL, anchor="middle")


def panel_c(c):
    c.panel(2, 278, "c")
    c.text(14, 278, "a new variant at a CpG site", size=k.FS_LARGE)
    y = 312.0

    def methyl(x, yy, ty):
        c.circle(x, ty, 6.5, fill=k.LIGHTGRAY, stroke=k.GRAY, width=k.LW_THIN)
        c.text(x, ty + 2.8, "Me", size=k.FS_SMALL, anchor="middle")
        c.line(x, ty + (6.5 if ty < yy else -6.5), x, yy, stroke=k.GRAY, width=k.LW_THIN)

    with c.group("start"):
        xs, x1 = duplex(c, 22, y, "ACGT", "TGCA", labels=True)
        methyl(xs[1], y + 2.5, y - 11)
        methyl(xs[2], y + 24.5, y + 39)
        c.lines(43, y + 58, ["methylated", "C-G pair"], size=k.FS_SMALL, anchor="middle")
    arrow(c, [(78, y + 14), (108, y + 14)], curve=False)
    c.text(93, y + 9, "C to T", anchor="middle", size=k.FS_SMALL)
    with c.group("mismatch"):
        xs, x1 = duplex(c, 122, y, "ATGT", "TGCA", mark=((0, 1),))
        c.lines(143, y + 44, ["T now", "faces G"], size=k.FS_SMALL, anchor="middle")
    with c.group("repaired"):
        arrow(c, [(168, y + 4), (190, y - 14), (212, y - 16)])
        duplex(c, 224, y - 29, "ACGT", "TGCA")
        c.lines(274, y - 22, ["repaired,", "C-G again"], size=k.FS_SMALL)
    with c.group("copied-first"):
        arrow(c, [(168, y + 24), (184, y + 45), (202, y + 50)])
        c.text(160, y + 68, "copied first", size=k.FS_SMALL)
        for yy, top, bot, newtop, mark, note in (
                (y + 27, "ATGT", "TACA", False, ((0, 1), (1, 1)), ("new variant", "T-A")),
                (y + 66, "ACGT", "TGCA", True, (), ("unchanged", "C-G"))):
            duplex(c, 224, yy, top, bot, mark=mark, newtop=newtop, newbot=not newtop)
            c.lines(274, yy + 11, note, size=k.FS_SMALL, weight="bold" if mark else None)
    with c.group("key"):
        strand(c, 340, 356, y + 44)
        c.text(361, y + 47, "old strand", size=k.FS_SMALL)
        strand(c, 340, 356, y + 58, NEW)
        c.text(361, y + 61, "new strand", size=k.FS_SMALL)


def main():
    c = k.Canvas(k.FULL, 410)
    panel_a(c)
    for yy in (156, 265):
        c.line(2, yy, k.FULL - 2, yy, stroke=k.LIGHTGRAY, width=k.LW_THIN)
    panel_b(c)
    panel_c(c)
    c.save("assets/svg/ch05-repair.svg")


if __name__ == "__main__":
    main()
