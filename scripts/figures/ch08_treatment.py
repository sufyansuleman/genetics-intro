"""Figure 8.5: where the iron of transfused blood goes, and survival of the heart by year of birth.

a is a schematic (galanello2010). b: borgnapignatti2004, legend of Figure 3, seven Italian centers.
"""
import math

import ch06_common as h
import kit as k
from ch08_common import arrow

COHORTS = [("1960–64", 30, "30"), ("1965–69", 20, "20"), ("1970–74", 6.3, "6.3"), ("1975–79", 2.5, "2.5")]
RED = "#B03A2E"
IRON = "#3A2A20"
CHELATOR = k.GREEN


def iron(c, x, y, r=2.2):
    c.circle(x, y, r, fill=IRON)


def red_cell(c, x, y, r=8.0):
    c.circle(x, y, r, fill=k.tint(RED, 0.3), stroke=k.shade(RED, 0.3), width=k.LW_THIN)
    c.circle(x, y, r * 0.45, fill=k.tint(RED, 0.55))


def claw(c, x, y, r=8.0, holding=True):
    """Chelator: an open claw holding one iron atom."""
    a = math.radians(50)
    dx, dy = r * math.cos(a), r * math.sin(a)
    d = f"M{k.num(x + dx)} {k.num(y - dy)} A{r} {r} 0 1 0 {k.num(x + dx)} {k.num(y + dy)}"
    c.path(d, stroke=k.shade(CHELATOR, 0.35), width=5.2, stroke_linecap="round")
    c.path(d, stroke=k.tint(CHELATOR, 0.25), width=3.4, stroke_linecap="round")
    if holding:
        iron(c, x, y, 3.0)


def panel_a(c):
    c.panel(2, 11, "a")
    with c.group("blood-bag"):
        c.path("M27 26 v-5 q0 -4 5 -4 q5 0 5 4 v5", stroke=k.GRAY, width=1.0)
        c.rect(13, 26, 38, 54, fill=k.WHITE, stroke=k.INK, rx=8)
        c.path("M16 42 H48 V70 q0 7 -7 7 H23 q-7 0 -7 -7 Z", stroke="none", fill=k.tint(RED, 0.25))
        c.rect(22, 31, 20, 7, fill=k.PALE, stroke=k.GRAY, width=k.LW_THIN)
        c.path("M32 80 C32 100 52 100 56 84 C60 68 58 63 68 63", stroke=k.shade(RED, 0.15), width=2.4)
        c.text(32, 112, "donor blood", size=k.FS_SMALL, anchor="middle")
    with c.group("blood-vessel"):
        c.rect(68, 50, 100, 26, fill=k.tint(RED, 0.9))
        for y in (50, 76):
            c.line(68, y, 168, y, stroke=k.shade(RED, 0.2), width=1.4)
        for x, y in ((82, 62), (102, 66), (120, 59), (139, 65), (157, 60)):
            red_cell(c, x, y)
        c.text(118, 42, "red cells in the blood", size=k.FS_SMALL, anchor="middle")
        arrow(c, [(170, 63), (187, 63)])
    with c.group("spleen"):
        c.path(k.smooth([(190, 56), (204, 33), (236, 30), (262, 46), (262, 76), (240, 96), (206, 93), (192, 80)],
                        True), stroke=k.shade(k.PINK, 0.35), width=1.0, fill=k.tint(k.PINK, 0.8))
        c.text(226, 23, "spleen", size=k.FS_SMALL, anchor="middle")
    with c.group("large-cell"):
        c.path(k.smooth([(203, 50), (217, 56), (228, 43), (246, 50), (251, 66), (244, 82), (227, 85), (215, 72),
                         (200, 77), (207, 66), (198, 59)], True), stroke=k.GRAY, width=1.0, fill=k.WHITE)
        c.ellipse(236, 70, 9, 8, fill=k.tint(k.BLUE, 0.7), stroke=k.shade(k.BLUE, 0.2), width=k.LW_THIN)
        # an old, shrunken red cell being taken up
        c.path(k.smooth([(201, 62), (206, 57), (213, 59), (214, 65), (209, 69), (203, 67)], True),
               stroke=k.shade(RED, 0.45), width=0.9, fill=k.shade(RED, 0.1))
        for x, y in ((229, 54), (237, 57), (233, 62)):
            iron(c, x, y)
        c.lines(224, 110, ["a large cell takes up", "old red cells"], size=k.FS_SMALL, anchor="middle")
    with c.group("released-iron"):
        for x, y in ((267, 62), (274, 57), (276, 67), (283, 61), (271, 71)):
            iron(c, x, y)
        c.text(274, 48, "iron", size=k.FS_SMALL, anchor="middle")
        arrow(c, [(284, 54), (303, 43)])
        arrow(c, [(287, 67), (308, 87)])
    with c.group("liver"):
        c.path("M306 30 C322 19 362 18 378 27 C381 34 366 47 350 51 C340 53 334 63 321 61 C309 59 302 42 306 30 Z",
               stroke=k.shade("#9C6B4F", 0.3), width=1.0, fill=k.tint("#9C6B4F", 0.55))
        for x, y in ((317, 36), (330, 30), (338, 40), (352, 32), (324, 49), (363, 29), (347, 43)):
            iron(c, x, y)
        c.text(385, 38, "liver", size=k.FS_SMALL)
    with c.group("heart"):
        c.path("M331 121 C318 110 308 100 311 89 C314 79 327 79 331 88 C335 79 350 77 353 88 C356 101 343 111 331 121 Z",
               stroke=k.shade(RED, 0.35), width=1.0, fill=k.tint(RED, 0.55))
        for x, y in ((319, 92), (326, 101), (339, 91), (345, 98), (333, 109)):
            iron(c, x, y)
        c.text(362, 96, "heart", size=k.FS_SMALL)
    with c.group("no-route-out"):
        c.path("M272 79 V124", stroke=k.GRAY, width=2.0)
        c.line(264, 125, 280, 125, stroke=k.GRAY, width=2.4)
        c.text(272, 137, "no route out", size=k.FS_SMALL, fill=k.GRAY, anchor="middle", weight="bold")
    with c.group("chelator"):
        arrow(c, [(339, 120), (347, 134)])
        claw(c, 352, 147)
        c.text(367, 150, "chelator", size=k.FS_SMALL, fill=k.shade(k.GREEN, 0.35), weight="bold")
        c.line(338, 150, 237, 150, width=1.0)
        arrow(c, [(212, 150), (178, 150)], width=1.0)
        claw(c, 224, 150)
        c.text(246, 171, "both leave the body", size=k.FS_SMALL, anchor="middle")
    with c.group("way-out"):
        c.path("M160 140 C163 146 169 150 169 155 C169 160 165 163 160 163 C155 163 151 160 151 155 "
               "C151 150 157 146 160 140 Z", stroke=k.shade(k.AMBER, 0.35), width=1.0, fill=k.tint(k.AMBER, 0.55))
        c.text(145, 155, "in urine and stool", size=k.FS_SMALL, anchor="end")


def panel_b(c):
    c.panel(2, 188, "b")
    c.text(14, 188, "estimated chance of having died from heart disease by the age of 20 (%)", size=k.FS_SMALL)
    x0, x1, y0, y1 = 40.0, 415.0, 254.0, 200.0
    py = lambda v: y0 - (y0 - y1) * v / 32
    px = lambda i: x0 + (x1 - x0) * (i + 0.5) / 4
    with c.group("axes"):
        c.line(x0, y1 - 2, x0, y0, stroke=k.GRAY, width=k.LW_THIN)
        c.line(x0, y0, x1, y0, stroke=k.GRAY, width=k.LW_THIN)
        for v in (0, 10, 20, 30):
            c.line(x0 - 3, py(v), x0, py(v), stroke=k.GRAY, width=k.LW_THIN)
            c.text(x0 - 5, py(v) + 3, str(v), size=k.FS_SMALL, anchor="end")
        for i, (cohort, _, _) in enumerate(COHORTS):
            c.line(px(i), y0, px(i), y0 + 3, stroke=k.GRAY, width=k.LW_THIN)
            c.text(px(i), y0 + 13, cohort, size=k.FS_SMALL, anchor="middle")
        c.text((x0 + x1) / 2, y0 + 26, "year of birth", anchor="middle")
    with c.group("estimates"):
        for i, (_, v, label) in enumerate(COHORTS):
            c.circle(px(i), py(v), 3.4, fill=k.BLUE, stroke=k.shade(k.BLUE, 0.4), width=k.LW_THIN)
            c.text(px(i) + 8, py(v) + 3, label)


def main():
    h.write("ch08-iron-cohorts.csv",
            ["Estimated chance (percent) of having died from heart disease by age 20 by birth cohort, seven Italian "
             "centers. borgnapignatti2004, Haematologica 89:1187-1193, legend of Figure 3."],
            ["born", "percent"], [(a, b) for a, b, _ in COHORTS])
    c = k.Canvas(k.FULL, 10 * k.CM)
    panel_a(c)
    c.line(2, 175, k.FULL - 2, 175, stroke=k.LIGHTGRAY, width=k.LW_THIN)
    panel_b(c)
    c.save("assets/svg/ch08-thal-treatment.svg")


if __name__ == "__main__":
    main()
