"""Figure 5.3: one gene, two diseases. HBB sickle cell variant and codon 40 stop, from DNA to red cells.

Schematic. Fiber after Bishop et al. 2023 (14 strands, about 20 nm wide), drawn by us.
"""
import math
import random

import kit as k
from ch05_common import CDS, P3, P5, PROT_EDGE, codons, letter, tube

assert codons(CDS, 6, 8) == ["CCT", "GAG", "GAG"] and codons(CDS, 39, 41) == ["ACC", "CAG", "AGG"]

H = 420
CX = (71.0, 212.6, 354.0)
ALPHA, BETA = k.tint(k.GREEN, 0.68), k.shade(k.GREEN, 0.12)
CELL, CELL_EDGE = k.tint(k.PINK, 0.35), k.shade(k.PINK, 0.35)
STEP, GAP = 7.0, 4.0


def level(c, y, key, text):
    c.panel(2, y, key)
    c.text(14, y, text, size=k.FS_LARGE)


def nucleic(c, cx, cods, number, hit):
    """Double-stranded DNA and the mRNA made from it, three codons; hit = changed letters in the middle codon."""
    x0 = cx - (9 * STEP + 2 * GAP) / 2
    xs = [x0 + STEP * (i + 0.5) + GAP * (i // 3) for i in range(9)]
    seq = "".join(cods)
    left, right = xs[0] - 4.5, xs[-1] + 4.5
    c.text(xs[4], 48, f"codon {number}", anchor="middle", size=k.FS_SMALL)
    with c.group("dna"):
        for y in (52, 80):
            tube(c, f"M{k.num(left)} {y} L{k.num(right)} {y}", k.BLUE, 2.0)
        for x in xs:
            c.line(x, 64.6, x, 67.6, stroke=k.BLUE, width=0.9)
        for i, (x, b) in enumerate(zip(xs, seq)):
            letter(c, x, 63, b, i in hit, box=6.2)
            letter(c, x, 76, k.complement(b), i in hit, box=6.2)
        for y, a, b in ((55, P5, P3), (82, P3, P5)):
            c.text(left - 2, y, a, anchor="end", size=k.FS_SMALL, weight="bold")
            c.text(right + 2, y, b, size=k.FS_SMALL, weight="bold")
    return xs, left, right


def mrna_letters(c, xs, cods, hit):
    for i, (x, b) in enumerate(zip(xs, "".join(cods).replace("T", "U"))):
        letter(c, x, 101, b, i in hit, box=6.2)


def mrna_line(c, x0, x1):
    tube(c, f"M{k.num(x0)} 106 L{k.num(x1)} 106", k.ORANGE, 2.0)
    c.text(x0 - 2, 109, P5, anchor="end", size=k.FS_SMALL, weight="bold")


def level_a(c):
    level(c, 29, "a", "DNA and mRNA")
    for col, (mid, number, hit) in enumerate((("GAG", 7, ()), ("GTG", 7, (4,)), ("TAG", 40, (3,)))):
        cods = ["CCT", mid, "GAG"] if number == 7 else ["ACC", mid, "AGG"]
        cx = CX[col] - (20 if col == 2 else 0)
        xs, left, right = nucleic(c, cx, cods, number, hit)
        with c.group("mrna"):
            if col < 2:
                mrna_line(c, left, right)
                c.text(right + 2, 109, P3, size=k.FS_SMALL, weight="bold")
            else:
                c.ellipse(xs[4], 97.5, 17, 12.5, fill=k.LIGHTGRAY, stroke=k.GRAY)
                c.ellipse(xs[4], 113, 19, 6, fill=k.LIGHTGRAY, stroke=k.GRAY)
                mrna_line(c, left, right)
                for px, py, a in ((right + 9, 102, -28), (right + 22, 111, 22), (right + 33, 100, 48),
                                  (right + 41, 113, -15)):
                    dx, dy = 4.5 * math.cos(math.radians(a)), 4.5 * math.sin(math.radians(a))
                    tube(c, f"M{k.num(px - dx)} {k.num(py - dy)} L{k.num(px + dx)} {k.num(py + dy)}", k.ORANGE, 2.0)
                c.text(xs[4] - 23, 127, "ribosome stops", anchor="middle", size=k.FS_SMALL)
                c.text(right + 24, 127, "mRNA cut up", anchor="middle", size=k.FS_SMALL)
            mrna_letters(c, xs, cods, hit)


def subunit(c, x, y, name, r=15.0, rot=0.0, knob=None):
    pts = [(x + r * (1.0 + 0.09 * math.sin(3 * a + rot)) * math.cos(a),
            y + r * (1.0 + 0.09 * math.sin(3 * a + rot)) * math.sin(a))
           for a in [2 * math.pi * i / 12 for i in range(12)]]
    if knob is not None:  # valine side chain on the surface
        a = math.radians(knob)
        c.circle(x + (r + 2.6) * math.cos(a), y + (r + 2.6) * math.sin(a), 4.6, fill=k.ORANGE,
                 stroke=k.shade(k.ORANGE, 0.5), width=1.0)
    beta = name == "β"
    c.path(k.smooth(pts, True), fill=BETA if beta else ALPHA, stroke=PROT_EDGE, width=k.LW)
    c.text(x, y + 3.2, name, size=k.FS_LARGE, anchor="middle", fill=k.WHITE if beta else k.INK, weight="bold")


def tetramer(c, x, y, knob=False):
    with c.group("hemoglobin"):
        subunit(c, x - 13, y - 12, "α", rot=0.3)
        subunit(c, x + 13, y + 12, "α", rot=2.1)
        subunit(c, x + 13, y - 12, "β", rot=1.2, knob=-35 if knob else None)
        subunit(c, x - 13, y + 12, "β", rot=4.0, knob=145 if knob else None)


def level_b(c):
    level(c, 143, "b", "hemoglobin")
    y = 177
    tetramer(c, CX[0], y)
    tetramer(c, CX[1], y, knob=True)
    c.text(CX[1] + 44, y - 25, "Val")
    c.leader([(CX[1] + 42, y - 27), (CX[1] + 29, y - 23)], dot=False)
    with c.group("free-alpha-chains"):
        for dx, dy, rot in ((-23, -8, 0.2), (-4, -16, 1.4), (16, -7, 2.6), (-12, 9, 3.3), (8, 10, 4.4)):
            subunit(c, CX[2] - 10 + dx, y + dy, "α", r=12.5, rot=rot)
        c.text(CX[2] + 24, y + 12, "no β chains", size=k.FS_SMALL)


def mini(c, x, y, angle):
    """Small hemoglobin molecule of four subunits."""
    for i, (dx, dy) in enumerate(((-3, -3), (3, -3), (3, 3), (-3, 3))):
        a = math.radians(angle)
        c.circle(x + dx * math.cos(a) - dy * math.sin(a), y + dx * math.sin(a) + dy * math.cos(a), 3.6,
                 fill=ALPHA if i % 2 == 0 else BETA, stroke=PROT_EDGE, width=k.LW_THIN)


def fiber(c, x0, x1, y):
    """Twisted bundle of hemoglobin molecules, 20 nm (32 pt) wide: the 10 outer of its 14 strands."""
    beads = []
    for s in range(10):
        n = 0
        while x0 + 7.6 * n + (s % 2) * 3.8 <= x1:
            x = x0 + 7.6 * n + (s % 2) * 3.8
            th = 2 * math.pi * s / 10 + (x - x0) * 2 * math.pi / 210
            beads.append((math.cos(th), x, y + 11.7 * math.sin(th), s))
            n += 1
    with c.group("fiber"):
        for z, x, yy, s in sorted(beads):
            if z < -0.25:
                continue
            base = BETA if s % 2 else k.tint(k.GREEN, 0.45)
            c.circle(x, yy, 4.4, fill=k.tint(base, 0.35 * (1 - z)), stroke=PROT_EDGE, width=k.LW_THIN)


def close_up(c, x, y):
    """Valine of one molecule in the pocket of the next."""
    r = 31
    ring = f"M{x - r} {y} a{r} {r} 0 1 0 {2 * r} 0 a{r} {r} 0 1 0 {-2 * r} 0 Z"
    with c.group("close-up"):
        c.path(ring, fill=k.WHITE, stroke="none")
        with c.group(clip_path=c.clip(ring)):
            c.path(k.smooth([(x - 40, y - 34), (x - 14, y - 24), (x - 7, y - 4), (x - 13, y + 22), (x - 40, y + 34)])
                   + " Z", fill=BETA, stroke=PROT_EDGE)
            # neighbor with a notch
            c.path(f"M{x + 40} {y - 34} L{x + 12} {y - 25} C{x + 1} {y - 20} {x} {y - 12} {x + 2} {y - 8} "
                   f"C{x + 14} {y - 10} {x + 14} {y + 8} {x + 2} {y + 6} C{x} {y + 14} {x + 3} {y + 22} "
                   f"{x + 12} {y + 26} L{x + 40} {y + 34} Z", fill=k.tint(k.GREEN, 0.45), stroke=PROT_EDGE, width=k.LW)
            c.path(f"M{x - 9} {y - 5} L{x + 3} {y - 5} C{x + 12} {y - 6} {x + 12} {y + 4} {x + 3} {y + 3} "
                   f"L{x - 9} {y + 3} Z", fill=k.ORANGE, stroke=k.shade(k.ORANGE, 0.5), width=k.LW)
        c.path(ring, stroke=k.GRAY, width=k.LW)


def level_c(c):
    level(c, 216, "c", "how the molecules gather")
    with c.group("separate-molecules"):
        for dx, dy, a in ((-38, 243, 10), (-10, 232, 40), (24, 248, -20), (-27, 271, 65), (6, 265, 5),
                          (37, 275, 30), (-3, 291, -35), (-39, 298, 20), (27, 298, 55)):
            mini(c, CX[0] + dx, dy, a)
        c.text(CX[0], 322, "stay apart in low oxygen", anchor="middle", size=k.FS_SMALL)
    x = CX[1]
    fiber(c, x - 52, x + 52, 243)
    c.text(x, 220, "fiber in low oxygen", anchor="middle", size=k.FS_SMALL)
    c.scalebar(x + 61, 227, 32, "20 nm", vertical=True)
    c.line(x - 8, 259, x - 22, 278, stroke=k.GRAY, width=k.LW_THIN)
    c.line(x + 8, 259, x + 22, 278, stroke=k.GRAY, width=k.LW_THIN)
    close_up(c, x, 298)
    c.text(x - 38, 293, "Val", anchor="end")
    c.leader([(x - 37, 291), (x - 3, 297)])
    c.text(x + 38, 303, "pocket")
    c.leader([(x + 36, 300), (x + 10, 298)])
    x = CX[2]
    rng = random.Random(3)
    with c.group("marrow-cell"):
        c.circle(x - 4, 264, 44, fill=k.tint(k.PINK, 0.82), stroke=CELL_EDGE, width=1.0)
        c.circle(x + 8, 254, 20, fill=k.tint(k.BLUE, 0.72), stroke=k.shade(k.BLUE, 0.2), width=k.LW)
        for gx, gy in ((-27, 254), (-22, 283), (8, 290), (-8, 231), (24, 280)):
            for _ in range(7):
                c.circle(x + gx + rng.uniform(-5, 5), gy + rng.uniform(-4, 4), 3.3, fill=ALPHA,
                         stroke=PROT_EDGE, width=k.LW_THIN)
        c.text(x - 4, 322, "bone marrow cell", anchor="middle", size=k.FS_SMALL)
        c.text(x + 48, 232, "α clumps", anchor="middle", size=k.FS_SMALL)
        c.leader([(x + 48, 236), (x + 27, 279)])


def disc(c, x, y, r, fill, pale, edge=CELL_EDGE):
    c.circle(x, y, r, fill=fill, stroke=edge, width=k.LW)
    c.circle(x, y, r * 0.5, fill=pale)


def sickle(c, x, y, angle):
    with c.group("sickle-cell", transform=f"translate({k.num(x)} {k.num(y)}) rotate({angle})"):
        c.path("M-27 4 C-17 -15 17 -15 27 4 C13 -3 -13 -3 -27 4 Z", fill=CELL, stroke=CELL_EDGE, width=k.LW)
        for d in ("M-19 0 C-8 -9 8 -9 19 0", "M-13 -2.5 C-5 -6.5 5 -6.5 13 -2.5"):
            c.path(d, stroke=PROT_EDGE, width=1.0)


def level_d(c):
    level(c, 345, "d", "red blood cells")
    for x, y in ((-36, 379), (0, 368), (36, 381), (-8, 395)):
        disc(c, CX[0] + x, y, 14.5, CELL, k.tint(k.PINK, 0.62))
    sickle(c, CX[1] - 30, 372, -20)
    sickle(c, CX[1] + 29, 378, 28)
    sickle(c, CX[1] - 3, 397, -5)
    for x, y in ((-20, 373), (16, 388)):
        disc(c, CX[2] + x, y, 10.5, k.tint(k.PINK, 0.72), k.tint(k.PINK, 0.92))
    for i, s in enumerate(("disc shaped", "stiff and curved", "small, pale and few")):
        c.text(CX[i], 416, s, anchor="middle", size=k.FS_SMALL)


def main():
    c = k.Canvas(k.FULL, H)
    for x, s in zip(CX, ("Typical", "Sickle cell variant", "Codon 40 stop")):
        c.text(x, 12, s, anchor="middle", size=k.FS_LARGE, weight="bold")
    for y in (18, 132, 204, 332):
        c.line(2, y, k.FULL - 2, y, stroke=k.LIGHTGRAY, width=k.LW_THIN)
    level_a(c)
    level_b(c)
    level_c(c)
    level_d(c)
    c.save("assets/svg/ch05-hbb-two-diseases.svg")


if __name__ == "__main__":
    main()
