"""Figure 1.5: three cell types with the same DNA but different genes in use (drawing, no data)."""
import math
import random

import kit as k

c = k.Canvas(k.FULL, 228)
MID = (71, 212.6, 354)
MEMBRANE = k.shade("#C9A98A", 0.25)
CYTO = "#F7F1EA"


def nucleus(x, y, rx, ry, angle=0):
    """Nucleus with the same chromatin drawing in every cell."""
    with c.group("nucleus", transform=f"translate({k.num(x)} {k.num(y)}) rotate({angle})"):
        c.ellipse(0, 0, rx, ry, fill=k.tint(k.BLUE, 0.86), stroke=k.shade(k.BLUE, 0.2), width=1.0)
        rng = random.Random(7)
        for _ in range(6):
            a, d = rng.uniform(0, 6.28), rng.uniform(0.1, 0.5)
            px, py = d * rx * math.cos(a), d * ry * math.sin(a)
            p = [(px, py)]
            for _ in range(4):
                px += rng.uniform(-0.3, 0.3) * rx
                py += rng.uniform(-0.3, 0.3) * ry
                px, py = max(-0.68 * rx, min(0.68 * rx, px)), max(-0.68 * ry, min(0.68 * ry, py))
                p.append((px, py))
            c.path(k.smooth(p), stroke=k.BLUE, width=0.8)


# ------------------------------------------------------------- skin keratinocyte
def keratinocyte(x, y):
    rng = random.Random(3)
    ring = [(x + (41 + rng.uniform(-3, 3)) * math.cos(a), y + (37 + rng.uniform(-3, 3)) * math.sin(a))
            for a in (math.radians(d) for d in range(0, 360, 36))]
    with c.group("keratinocyte"):
        for i in range(30):  # spiny contacts with neighbor cells
            a = 2 * math.pi * i / 30
            c.line(x + 37 * math.cos(a), y + 33 * math.sin(a), x + 47 * math.cos(a), y + 43 * math.sin(a),
                   stroke=MEMBRANE, width=1.3)
        c.path(k.smooth(ring, True), stroke=MEMBRANE, width=1.1, fill=CYTO)
        for i in range(22):  # keratin filament bundles from the nucleus to the membrane
            a = 2 * math.pi * i / 22 + rng.uniform(-0.1, 0.1)
            p = [(x + r * math.cos(a + da), y + r * 0.9 * math.sin(a + da))
                 for r, da in ((20, 0), (28, rng.uniform(-0.2, 0.2)), (36, rng.uniform(-0.1, 0.1)))]
            c.path(k.smooth(p), stroke=k.shade(k.GREEN, 0.1), width=0.9)
    nucleus(x, y, 18, 15)


# ------------------------------------------------------------- heart muscle cell
def heart_cell(x, y):
    d = (f"M{x - 62} {y - 14} L{x - 20} {y - 18} C{x - 2} {y - 20} {x + 14} {y - 24} {x + 30} {y - 36} "
         f"L{x + 46} {y - 30} L{x + 43} {y - 24} L{x + 50} {y - 21} C{x + 42} {y - 16} {x + 40} {y - 12} {x + 44} {y - 9} "
         f"L{x + 62} {y - 8} L{x + 58} {y - 1} L{x + 64} {y + 5} L{x + 59} {y + 11} L{x + 62} {y + 17} "
         f"C{x + 30} {y + 20} {x - 20} {y + 18} {x - 60} {y + 22} L{x - 57} {y + 13} L{x - 64} {y + 7} "
         f"L{x - 58} {y - 1} L{x - 65} {y - 7} Z")
    with c.group("heart-muscle-cell"):
        c.path(d, stroke="none", fill=k.tint(k.PINK, 0.78))
        with c.group("striations", clip_path=c.clip(d)):
            for yy in range(-40, 26, 7):  # myofibrils
                c.line(x - 66, y + yy, x + 66, y + yy + 2, stroke=k.WHITE, width=0.8)
            for xx in range(-62, 66, 7):
                c.line(x + xx, y - 40, x + xx, y + 24, stroke=k.shade(k.PINK, 0.3), width=2.0)
        c.path(d, stroke=k.shade(k.PINK, 0.4), width=1.1, stroke_linejoin="round")
        for ends in (((-62, -14), (-65, -7), (-58, -1), (-64, 7), (-57, 13), (-60, 22)),
                     ((62, -8), (58, -1), (64, 5), (59, 11), (62, 17)),
                     ((30, -36), (46, -30), (43, -24), (50, -21))):  # intercalated discs
            c.path(k.pts([(x + a, y + b) for a, b in ends]), stroke=k.shade(k.PINK, 0.6), width=2.6,
                   stroke_linejoin="round")
    nucleus(x - 4, y + 1, 19, 11)


# ------------------------------------------------------------- rod cell
def rod_cell(x, y):
    """Vertical rod: outer segment, cilium, inner segment, nucleus, synaptic end."""
    edge = k.shade(k.AMBER, 0.45)
    fill = k.tint(k.AMBER, 0.8)
    with c.group("rod-cell"):
        c.rect(x - 11, y - 52, 22, 36, fill=fill, stroke=edge, width=1.0, rx=5)
        for i in range(11):
            c.ellipse(x, y - 49 + 3 * i, 8.5, 1.1, stroke=edge, width=k.LW_THIN, fill=k.tint(k.AMBER, 0.45))
        c.rect(x - 2, y - 16, 4, 6, fill=fill, stroke=edge, width=k.LW_THIN)
        c.path(f"M{x - 3} {y - 10} C{x - 14} {y - 6} {x - 9} {y + 10} {x - 3} {y + 14} L{x + 3} {y + 14} "
               f"C{x + 9} {y + 10} {x + 14} {y - 6} {x + 3} {y - 10} Z", stroke=edge, width=1.0, fill=fill)
        for dx in (-4.5, 0, 4.5):
            c.ellipse(x + dx, y, 1.7, 6, fill=k.tint(k.PINK, 0.6), stroke=k.shade(k.PINK, 0.3), width=k.LW_THIN)
        c.path(f"M{x} {y + 13} L{x} {y + 46}", stroke=edge, width=4.5)
        c.path(f"M{x} {y + 13} L{x} {y + 46}", stroke=fill, width=2.8)
        c.path(f"M{x - 2} {y + 43} C{x - 11} {y + 47} {x - 9} {y + 54} {x} {y + 52} C{x + 9} {y + 54} {x + 11} {y + 47} "
               f"{x + 2} {y + 43} Z", stroke=edge, width=1.0, fill=fill)
    nucleus(x, y + 26, 10, 12)


CY = 66
keratinocyte(MID[0], CY)
heart_cell(MID[1], CY + 4)
rod_cell(MID[2], CY - 3)

for x, name in zip(MID, ("skin cell (keratinocyte)", "heart muscle cell", "rod cell of the eye")):
    c.text(x, 133, name, anchor="middle", size=k.FS_LARGE)

# ------------------------------------------------------------- the same four genes
GENES = (("skin", "keratin"), ("heart", "myosin"), ("light-", "sensitive", "protein"), ("used in", "all cells"))
USE = ((0, 3), (1, 3), (2, 3))  # genes in use in each cell
GW, GS, GY = 24, 34, 164


def rna(x):
    p = [(x + 4.5 * math.sin(i / 1.6), GY - 0.9 * i) for i in range(17)]
    c.path(k.smooth(p), stroke=k.ORANGE, width=1.6, stroke_linecap="round")


for x, used in zip(MID, USE):
    with c.group("chromosome-stretch"):
        c.line(x - 68, GY + 6, x + 68, GY + 6, stroke=k.BLUE, width=3, stroke_linecap="round")
        for i, rows in enumerate(GENES):
            gx = x + (i - 1.5) * GS
            on = i in used
            c.rect(gx - GW / 2, GY, GW, 12, fill=k.BLUE if on else k.WHITE, stroke=k.shade(k.BLUE, 0.3),
                   width=1.0, rx=2)
            if on:
                rna(gx)
            c.lines(gx, GY + 23, rows, size=k.FS_SMALL, leading=1.1, anchor="middle")

with c.group("key"):
    y = 214
    c.rect(52, y, 20, 10, fill=k.BLUE, stroke=k.shade(k.BLUE, 0.3), width=1.0, rx=2)
    c.text(77, y + 8, "gene in use")
    c.rect(150, y, 20, 10, fill=k.WHITE, stroke=k.shade(k.BLUE, 0.3), width=1.0, rx=2)
    c.text(175, y + 8, "gene not in use")
    c.path(k.smooth([(266 + i * 1.5, y + 5 + 3.5 * math.sin(i / 1.6)) for i in range(15)]),
           stroke=k.ORANGE, width=1.6)
    c.text(292, y + 8, "RNA copy of a gene")

c.save("assets/svg/ch01-same-genome.svg")
