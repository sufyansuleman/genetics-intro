"""Figure 1.4: replication fork, polymerase site with proofreading, two products."""
import kit as k
from ch01_strands import NEW, OLD, arrow, strand

c = k.Canvas(k.FULL, 340)
ENZ, ENZ_EDGE = k.tint(k.GREEN, 0.55), k.shade(k.GREEN, 0.2)
P5, P3 = "5′", "3′"


def end(x, y, s, anchor="middle"):
    c.text(x, y, s, anchor=anchor, weight="bold", size=k.FS_SMALL)


def teeth(x0, x1, y, dy, color, step=7):
    x = x0 + 3
    while x < x1 - 1:
        c.line(x, y, x, y + dy, stroke=color, width=1.6)
        x += step


# ------------------------------------------------------------- a: the fork
c.panel(4, 12, "a")
AX, YU, YL = 82, 34, 130          # helix axis, upper and lower template
NU, NL = 47, 117                  # leading and lagging new strands
FX, R, PITCH = 300, 15, 48        # fork, helix radius and pitch
dy = R * 0.94

with c.group("enzymes"):
    c.ellipse(230, 41, 17, 19, fill=ENZ, stroke=ENZ_EDGE)    # polymerase, leading
    c.ellipse(196, 123, 17, 19, fill=ENZ, stroke=ENZ_EDGE)   # polymerase, lagging

with c.group("parent-helix"):
    k.dna_helix(c, FX, AX, 2 * PITCH, R, PITCH, horizontal=True, color=OLD, phase=110)

with c.group("templates"):
    up = f"M24 {YU} L246 {YU} C274 {YU} 278 {k.num(AX - dy)} {FX} {k.num(AX - dy)}"
    lo = f"M24 {YL} L246 {YL} C274 {YL} 278 {k.num(AX + dy)} {FX} {k.num(AX + dy)}"
    teeth(24, 246, YU, 5.5, OLD)
    teeth(24, 246, YL, -5.5, OLD)
    strand(c, up)
    strand(c, lo)

with c.group("leading-strand"):
    teeth(31, 232, NU, -5.5, NEW)
    strand(c, f"M31 {NU} L232 {NU}", new=True)

with c.group("lagging-strand"):
    # (3' end, 5' end); the piece nearest the fork is the newest and still growing
    for x0, x1 in ((31, 92), (108, 170), (196, 245)):
        teeth(x0, x1, NL, 5.5, NEW)
        strand(c, f"M{x0} {NL} L{x1} {NL}", new=True)

with c.group("helicase"):
    c.path(k.smooth([(284, 63), (298, 68), (305, 82), (298, 96), (284, 101), (291, 82)], True),
           stroke=ENZ_EDGE, fill=ENZ, fill_opacity="0.9")

with c.group("ends"):
    end(16, YU + 3, P3)
    end(16, YL + 3, P5)
    end(FX + 2 * PITCH + 9, AX - dy + 3, P5)
    end(FX + 2 * PITCH + 9, AX + dy + 3, P3)
    end(31, NU + 13, P5, "start")
    end(232, NU + 14, P3)
    for x0, x1 in ((31, 92), (108, 170), (196, 245)):
        end(x0, NL - 6, P3, "start")
        end(x1, NL - 6, P5, "end")

with c.group("growth"):
    arrow(c, 112, NU + 10, 160, NU + 10)
    for x0, x1 in ((31, 92), (108, 170), (196, 245)):
        m = (x0 + x1) / 2
        arrow(c, m + 12, NL - 9, m - 12, NL - 9)

with c.group("labels"):
    c.text(136, NU + 24, "leading strand (one piece)", anchor="middle")
    c.text(138, NL - 19, "lagging strand (Okazaki fragments)", anchor="middle")
    c.text(221, YL + 21, "newest piece", anchor="middle")
    c.text(FX + 52, AX - 27, "parent DNA", anchor="middle")
    c.text(FX + 42, 22, "fork moves", anchor="middle")
    arrow(c, FX + 20, 28, FX + 64, 28, color=k.GRAY)
    c.text(258, 14, "DNA polymerase")
    c.leader([(256, 11), (244, 30)])
    c.text(268, YL + 17, "DNA polymerase")
    c.leader([(266, YL + 14), (210, 130)])
    c.text(310, AX + 34, "helicase (enzyme that")
    c.text(310, AX + 44, "opens the helix)")
    c.leader([(308, AX + 30), (298, 94)])

with c.group("key"):
    strand(c, "M32 162 L56 162")
    c.text(61, 165, "original strand (template)")
    strand(c, "M196 162 L220 162", new=True)
    c.text(225, 165, "new strand")

# ------------------------------------------------------------- b: polymerase site
c.panel(4, 184, "b")
TEMPLATE, NEWSEQ = "TACGGATC", "ATGCCTAG"
for t, n in zip(TEMPLATE, NEWSEQ):
    assert k.complement(t) == n
STEP, X0 = 17, 30


def box(x, y, b, new):
    c.rect(x - 6.5, y, 13, 13, fill=k.tint(NEW, 0.6) if new else k.tint(k.BLUE, 0.8),
           stroke=NEW if new else OLD, width=k.LW_THIN, rx=1.5)
    c.text(x, y + 9.6, b, anchor="middle", mono=True, size=k.FS)


def site(y, wrong):
    xs = [X0 + STEP * i + 6.5 for i in range(8)]
    c.ellipse(xs[5] - 4, y + 23, 29, 29, fill=k.tint(k.GREEN, 0.72), stroke=ENZ_EDGE)
    strand(c, f"M{X0} {y + 5} L{xs[-1] + 8} {y + 5}")
    for x, b in zip(xs, TEMPLATE):
        box(x, y + 7, b, False)
    for x, b in zip(xs[:5], NEWSEQ):
        box(x, y + 27, b, True)
        c.line(x - 2, y + 21, x - 2, y + 26, stroke=k.GRAY, width=0.7, stroke_dasharray="1.5 1")
        c.line(x + 2, y + 21, x + 2, y + 26, stroke=k.GRAY, width=0.7, stroke_dasharray="1.5 1")
    strand(c, f"M{X0} {y + 43} L{xs[4] + 8} {y + 43}", new=True)
    end(X0 - 8, y + 8, P3)
    end(xs[-1] + 16, y + 8, P5)
    end(X0 - 8, y + 46, P5)
    end(xs[4] + 13, y + 52, P3)
    bx, by = xs[5] + 24, y + 48
    if not wrong:
        box(bx, by, NEWSEQ[5], True)
        arrow(c, bx - 6, by - 1, xs[5] + 4, y + 39)
    else:
        box(bx, by, "C", True)
        arrow(c, xs[5] - 1, y + 36, bx - 9, by + 5, color=k.ORANGE)
        for s in (1, -1):    # cross: the two bases do not pair
            c.line(xs[5] - 3, y + 24.5 - 3 * s, xs[5] + 3, y + 24.5 + 3 * s, stroke=k.ORANGE, width=1.4)


with c.group("site-match"):
    c.text(22, 193, "matching nucleotide is added")
    site(200, False)
with c.group("site-proofreading"):
    c.text(22, 268, "mismatched nucleotide is removed")
    site(275, True)

# ------------------------------------------------------------- c: products
c.panel(230, 184, "c")


def duplex(y, top_new):
    x0, x1 = 258, 400
    teeth(x0, x1, y, 8, NEW if top_new else OLD)
    teeth(x0, x1, y + 16, -8, OLD if top_new else NEW)
    strand(c, f"M{x0} {y} L{x1} {y}", new=top_new)
    strand(c, f"M{x0} {y + 16} L{x1} {y + 16}", new=not top_new)
    end(x0 - 9, y + 3, P3)
    end(x1 + 9, y + 3, P5)
    end(x0 - 9, y + 19, P5)
    end(x1 + 9, y + 19, P3)


with c.group("products"):
    c.text(329, 205, "from the upper template", anchor="middle")
    duplex(214, False)
    c.text(329, 279, "from the lower template", anchor="middle")
    duplex(288, True)

c.save("assets/svg/ch01-replication.svg")
