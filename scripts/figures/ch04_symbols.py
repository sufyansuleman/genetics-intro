"""Figure 4.1: pedigree symbols."""
import kit as k
from ch04_common import S, arrow, numeral, person


def pair(c, x, y, **kw):
    person(c, x - 10, y, "M", **kw)
    person(c, x + 10, y, "F", **kw)


def draw(rel):
    c = k.Canvas(k.FULL, 268)
    c.panel(3, 11, "a")
    cols = [53 + i * 106.4 for i in range(4)]
    items = [(["man or boy"], lambda x, y: person(c, x, y, "M")),
             (["woman or girl"], lambda x, y: person(c, x, y, "F")),
             (["another gender,", "or not known"], lambda x, y: person(c, x, y, "U"))]

    def brothers(x, y):
        person(c, x, y, "M")
        c.text(x, y + 3, "3", anchor="middle")

    items += [(["three brothers"], brothers),
              (["affected"], lambda x, y: pair(c, x, y, status="affected")),
              (["carrier"], lambda x, y: pair(c, x, y, status="carrier")),
              (["has a dominant variant", "but no symptoms yet"], lambda x, y: pair(c, x, y, status="obligate")),
              (["has died"], lambda x, y: pair(c, x, y, dead=True))]
    with c.group("people"):
        for i, (label, fn) in enumerate(items):
            x, y = cols[i % 4], 26 + 52 * (i // 4)
            with c.group("item"):
                fn(x, y)
                c.lines(x, y + 21, label, anchor="middle")
    c.line(3, 124, k.FULL - 3, 124, stroke=k.LIGHTGRAY, width=k.LW_THIN)

    # b: the lines of a pedigree
    c.panel(3, 139, "b")
    y1, y2 = 160, 210
    with c.group("small-family"):
        numeral(c, y1, "I", x=12)
        numeral(c, y2, "II", x=12)
        person(c, 92, y1, "M")
        person(c, 132, y1, "F")
        k.pedigree_mating(c, 92, 132, y1, children=(82, 142), child_y=y2, size=S)
        person(c, 82, y2, "F")
        person(c, 142, y2, "M")
        person(c, 184, y2, "F")
        k.pedigree_mating(c, 142, 184, y2, consanguineous=True, size=S)
    with c.group("leaders"):
        c.text(160, 143, "relationship line")
        c.leader([(157, 140), (112, 140), (112, 160)])
        c.text(160, 178, "line of descent")
        c.leader([(157, 175), (112, 175)])
        c.text(33, 188, "sibship")
        c.text(33, 198, "line")
        c.leader([(67, 185), (96, 185)])
        c.text(163, 236, "double line, partners", anchor="middle")
        c.text(163, 246, "who are related", anchor="middle")
        c.leader([(163, 227), (163, 212)])

    # c: the two arrows
    c.line(248, 132, 248, 262, stroke=k.LIGHTGRAY, width=k.LW_THIN)
    c.panel(257, 139, "c")
    with c.group("proband"):
        person(c, 292, 158, "F", "affected")
        arrow(c, 292, 158, "P")
        c.text(312, 158, "proband, the affected")
        c.text(312, 168, "person first studied")
    with c.group("consultand"):
        person(c, 292, 200, "M")
        arrow(c, 292, 200, "")
        c.text(312, 200, "consultand, the person")
        c.text(312, 210, "who asks for advice")
    with c.group("older-carrier"):
        c.line(262, 229, k.FULL - 6, 229, stroke=k.LIGHTGRAY, width=k.LW_THIN)
        person(c, 292, 246, "F")
        c.circle(292, 246, 2, fill=k.INK)
        c.text(312, 244, "older symbol for", size=k.FS_SMALL)
        c.text(312, 254, "a carrier", size=k.FS_SMALL)
    c.save(rel)


draw("assets/svg/ch04-symbols.svg")
