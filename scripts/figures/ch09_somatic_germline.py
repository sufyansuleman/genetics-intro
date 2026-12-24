"""Figure 9.2: two invented families, a, somatic editing and b, germline editing. Schematic.

The families are the same as in the first version of the figure. An edit in body cells stays with one person.
An edit made in an embryo can be inherited, so only some of the later generations carry it.
"""
import ch09_common as h
import kit as k
from ch04_common import S, numeral, person

ROWS = (48.0, 112.0, 176.0)


def edited_fill(c):
    return c.hatch(k.INK, 45, 3.2, 0.55, k.tint(k.BLUE, 0.35))


def symbol(c, x, y, sex, edited=False):
    person(c, x, y, sex)
    if edited:
        half = S / 2
        with c.group("edited"):
            if sex == "M":
                c.rect(x - half, y - half, S, S, fill=edited_fill(c), stroke=k.INK)
            else:
                c.circle(x, y, half, fill=edited_fill(c), stroke=k.INK)


def family(c, couple, kids, y1, y2):
    k.pedigree_mating(c, couple[0], couple[1], y1, children=kids, child_y=y2, size=S)


def somatic(c, ox):
    y1, y2, y3 = ROWS
    with c.group("somatic"):
        family(c, (ox + 66, ox + 126), (ox + 66,), y1, y2)
        family(c, (ox + 66, ox + 130), (ox + 74, ox + 122), y2, y3)
        symbol(c, ox + 66, y1, "M")
        symbol(c, ox + 126, y1, "F")
        symbol(c, ox + 66, y2, "F", edited=True)
        symbol(c, ox + 130, y2, "M")
        symbol(c, ox + 74, y3, "F")
        symbol(c, ox + 122, y3, "M")


def germline(c, ox):
    y1, y2, y3 = ROWS
    with c.group("germline"):
        family(c, (ox + 66, ox + 126), (ox + 40, ox + 100), y1, y2)
        family(c, (ox + 100, ox + 160), (ox + 106, ox + 154), y2, y3)
        symbol(c, ox + 66, y1, "F", edited=True)
        symbol(c, ox + 126, y1, "M")
        symbol(c, ox + 40, y2, "M", edited=True)
        symbol(c, ox + 100, y2, "F", edited=True)
        symbol(c, ox + 160, y2, "M")
        symbol(c, ox + 106, y3, "F", edited=True)
        symbol(c, ox + 154, y3, "M")
        c.text(ox + 66, y1 - 15, "edited as an embryo", anchor="middle")


def key(c, y):
    with c.group("key"):
        symbol(c, 110, y, "M", edited=True)
        c.text(122, y + 3, "carries the edit")
        symbol(c, 224, y, "M")
        c.text(236, y + 3, "does not carry it")
        c.text(k.FULL - 4, y + 3, "schematic", anchor="end", italic=True, fill=k.GRAY)


def main():
    h.args()
    c = k.Canvas(k.FULL, 222)
    c.panel(3, 11, "a")
    c.panel(216, 11, "b")
    c.text(18, 11, "somatic editing", size=k.FS_LARGE)
    c.text(231, 11, "germline editing", size=k.FS_LARGE)
    for y, s in zip(ROWS, ("I", "II", "III")):
        numeral(c, y, s)
    somatic(c, 2)
    germline(c, 213)
    c.line(212, 24, 212, 190, stroke=k.LIGHTGRAY, width=k.LW_THIN)
    key(c, 207)
    c.save("assets/svg/ch09-somatic-germline.svg")


if __name__ == "__main__":
    main()
