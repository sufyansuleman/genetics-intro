"""Figure 4.8: the hypothetical case family over four generations (docs/case-bible.md)."""
import kit as k
from ch04_common import H, S, arrow, numeral, person

c = k.Canvas(k.FULL, 284)
Y = {"I": 22, "II": 82, "III": 144, "IV": 214}
P = {"I-1": (228, "M"), "I-2": (268, "F"),
     "II-1": (132, "F"), "II-2": (176, "M"), "II-3": (298, "M"), "II-4": (340, "F"),
     "III-1": (34, "M"), "III-2": (76, "F"), "III-3": (130, "M"), "III-4": (174, "F"),
     "III-5": (232, "F"), "III-6": (290, "M"), "III-7": (356, "F"), "III-8": (400, "M"),
     "IV-1": (55, "M"), "IV-2": (152, "F"), "IV-3": (238, "M"), "IV-4": (286, "F"),
     "IV-5": (356, "M"), "IV-6": (400, "F")}
BAR = {"II": 53, "III": 114, "IV": 182}


def x(n):
    return P[n][0]


def mid(a, b):
    return (x(a) + x(b)) / 2


def y_of(n):
    return Y[n.split("-")[0]]


MATINGS = [("I-1", "I-2", ("II-2", "II-3"), False), ("II-1", "II-2", ("III-2", "III-3", "III-5"), False),
           ("II-3", "II-4", ("III-6", "III-7"), False), ("III-1", "III-2", ("IV-1",), False),
           ("III-3", "III-4", ("IV-2",), False), ("III-5", "III-6", ("IV-3", "IV-4"), True),
           ("III-7", "III-8", ("IV-5", "IV-6"), False)]

with c.group("shared-path", opacity=0.35):
    by2, by3, by4 = BAR["II"], BAR["III"], BAR["IV"]
    m1 = mid("I-1", "I-2")
    paths = []
    for top, parents, child, down in (("II-2", ("II-1", "II-2"), "III-5", True),
                                      ("II-3", ("II-3", "II-4"), "III-6", True)):
        m = mid(*parents)
        paths.append(k.pts([(m1, Y["I"]), (m1, by2), (x(top), by2), (x(top), Y["II"]), (m, Y["II"]),
                            (m, by3), (x(child), by3), (x(child), Y["III"])]))
    m = mid("III-5", "III-6")
    paths.append(k.pts([(x("III-5"), Y["III"]), (x("III-6"), Y["III"])]))
    paths.append(k.pts([(m, Y["III"]), (m, by4), (x("IV-4"), by4), (x("IV-4"), Y["IV"])]))
    c.path(" ".join(paths), stroke=k.LIGHTBLUE, width=10, stroke_linecap="round", stroke_linejoin="round")

with c.group("lines"):
    for a, b, kids, double in MATINGS:
        y = y_of(a)
        for dy in ((-1.5, 1.5) if double else (0,)):
            c.line(x(a) + H, y + dy, x(b) - H, y + dy)
        gen = y_of(kids[0])
        by = BAR[kids[0].split("-")[0]]
        m = mid(a, b)
        xs = [x(n) for n in kids]
        c.line(m, y + (1.5 if double else 0), m, by)
        c.line(min(xs + [m]), by, max(xs + [m]), by)
        for xx in xs:
            c.line(xx, by, xx, gen - H)
    # engaged cousins: a solid double line
    for dy in (-1.5, 1.5):
        c.line(x("IV-1") + H, Y["IV"] + dy, x("IV-2") - H, Y["IV"] + dy)
    c.text(mid("IV-1", "IV-2"), Y["IV"] - 6, "engaged", anchor="middle")

with c.group("people"):
    for n, (xx, sex) in P.items():
        status = "carrier" if n in ("III-5", "III-6") else "affected" if n == "IV-4" else "unaffected"
        with c.group(n):
            person(c, xx, y_of(n), sex, status, dead=n.startswith("I-"))
            c.text(xx, y_of(n) + H + 11, n, anchor="middle")
    arrow(c, x("IV-4"), Y["IV"], "P")
for g, y in Y.items():
    numeral(c, y, g)

with c.group("key"):
    c.line(3, 244, k.FULL - 3, 244, stroke=k.LIGHTGRAY, width=k.LW_THIN)
    y = 257
    person(c, 14, y, "M", "affected", size=11)
    person(c, 28, y, "F", "affected", size=11)
    c.text(38, y + 3, "affected")
    person(c, 104, y, "M", "carrier", size=11)
    person(c, 118, y, "F", "carrier", size=11)
    c.text(128, y + 3, "carrier")
    person(c, 196, y, "M", dead=True, size=11)
    c.text(207, y + 3, "has died")
    c.path("M286 257 L308 257", stroke=k.LIGHTBLUE, width=10, stroke_linecap="round", opacity=0.35)
    c.text(318, y + 3, "path of the shared variant")
    y = 273
    for dy in (-1.5, 1.5):
        c.line(8, y + dy, 34, y + dy)
    c.text(38, y + 3, "partners who are related")
    arrow(c, 204, y - 4, "P", size=8)
    c.text(207, y + 3, "proband")
c.save("assets/svg/ch04-case-pedigree.svg")
