"""Figure 9.5: a, surname recovery from Y-chromosome repeat profiles; b, how a relative is reached.

Gymrek et al. 2013, Science 339:321 (numbers as listed in docs/upgrade/ch09.md): a test set of 911 Y-STR
haplotypes carrying 521 surnames; right surname about 12%, wrong 5%, unknown 83%. In the second experiment,
nearly 50 people in 3 families, two to seven meioses from the person searched. The pedigree in b is schematic
and is not one of the families of the study. No names.
"""
import ch09_common as h
import kit as k
from ch04_common import arrow, numeral, person

RESULTS = [("right surname", 12), ("wrong surname", 5), ("no answer", 83)]


def data():
    h.write("ch09-surnames.csv",
            ["gymrek2013 (doi 10.1126/science.1229566), 911 haplotypes, 521 surnames; percent, as listed in"
             " docs/upgrade/ch09.md"],
            ["outcome", "percent"], RESULTS)


def bars(c):
    x0, w = 90.0, 135.0
    top = 30.0
    fills = (k.BLUE, c.hatch(k.shade(k.ORANGE, 0.15), 45, 2.6, 0.45, k.tint(k.ORANGE, 0.75)), k.LIGHTGRAY)
    c.text(18, 11, "surname search")
    with c.group("bar-chart"):
        for i, ((name, v), fill) in enumerate(zip(RESULTS, fills)):
            y = top + 17 * i
            c.text(x0 - 6, y + 8, name, anchor="end")
            c.rect(x0, y, w * v / 100, 11, fill=fill, stroke=k.INK, width=k.LW_THIN)
            c.text(x0 + w * v / 100 + 4, y + 8.5, f"{v}%")
        c.line(x0, top - 4, x0, top + 49, stroke=k.GRAY, width=k.LW_THIN)
    c.text(x0, top + 61, "911 test profiles, 521 surnames", size=k.FS_SMALL)


def pedigree(c):
    y1, y2, y3 = 130.0, 168.0, 206.0
    s = 12.0
    tested, other = 63.0, 187.0
    with c.group("pedigree"):
        k.pedigree_mating(c, 108, 142, y1, children=(80, 170), child_y=y2, size=s)
        k.pedigree_mating(c, 46, 80, y2, children=(tested,), child_y=y3, size=s)
        k.pedigree_mating(c, 170, 204, y2, children=(other,), child_y=y3, size=s)
        person(c, 108, y1, "M", size=s)
        person(c, 142, y1, "F", size=s)
        person(c, 80, y2, "M", size=s)
        person(c, 46, y2, "F", size=s)
        person(c, 170, y2, "M", size=s)
        person(c, 204, y2, "F", size=s)
        person(c, tested, y3, "M", size=s)
        arrow(c, tested, y3, letter="", size=s)
        person(c, other, y3, "M", size=s)
        with c.group("never-tested"):
            c.rect(other - s / 2, y3 - s / 2, s, s, fill=c.hatch(k.INK, 45, 3.0, 0.5, k.WHITE), stroke=k.INK)
    with c.group("path"):
        h.arrow(c, [(tested, y3 + 10), (tested + 12, y3 + 22), (125, y3 + 25), (other - 12, y3 + 22),
                    (other, y3 + 10)], stroke=k.shade(k.ORANGE, 0.1), width=1.2, dash="3 2")
    with c.group("labels"):
        c.text(125, y3 + 39, "4 meioses apart in this example", anchor="middle")
        c.text(tested - 20, y3 + 8, "tested", anchor="end")
        c.text(other + 10, y3 + 3, "never tested")
    c.text(125, 264, "in the study, 2 to 7 meioses apart", anchor="middle")
    c.text(125, 275, "nearly 50 people in 3 families exposed", anchor="middle")


def main():
    h.args()
    data()
    c = k.Canvas(k.NARROW, 281)
    c.panel(3, 11, "a")
    bars(c)
    c.panel(3, 112, "b")
    pedigree(c)
    c.save("assets/svg/ch09-privacy.svg")


if __name__ == "__main__":
    main()
