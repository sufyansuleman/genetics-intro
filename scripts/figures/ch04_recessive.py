"""Figure 4.2: part of the case family with an autosomal recessive condition (docs/case-bible.md)."""
import kit as k
from ch04_common import H, S, arrow, head, numeral, person as symbol

c = k.Canvas(k.NARROW, 214)
Y = (20, 76, 132)
for y, s in zip(Y, ("II", "III", "IV")):
    numeral(c, y, s)


def person(x, y, sex, label, status="unaffected"):
    with c.group(label):
        symbol(c, x, y, sex, status)
        c.text(x, y + H + 10, label, anchor="middle")


X = {"II-1": 42, "II-2": 92, "II-3": 168, "II-4": 218, "III-5": 96, "III-6": 164, "IV-3": 108, "IV-4": 152}
with c.group("lines"):
    k.pedigree_mating(c, X["II-1"], X["II-2"], Y[0], children=(X["III-5"],), child_y=Y[1], size=S)
    k.pedigree_mating(c, X["II-3"], X["II-4"], Y[0], children=(X["III-6"],), child_y=Y[1], size=S)
    k.pedigree_mating(c, X["III-5"], X["III-6"], Y[1], consanguineous=True,
                      children=(X["IV-3"], X["IV-4"]), child_y=Y[2], size=S)
person(X["II-1"], Y[0], "F", "II-1")
person(X["II-2"], Y[0], "M", "II-2")
person(X["II-3"], Y[0], "M", "II-3")
person(X["II-4"], Y[0], "F", "II-4")
person(X["III-5"], Y[1], "F", "III-5", "carrier")
person(X["III-6"], Y[1], "M", "III-6", "carrier")
person(X["IV-3"], Y[2], "M", "IV-3")
person(X["IV-4"], Y[2], "F", "IV-4", "affected")
arrow(c, X["IV-4"], Y[2], "P")

with c.group("key"):
    c.line(3, 166, k.NARROW - 3, 166, stroke=k.LIGHTGRAY, width=k.LW_THIN)
    symbol(c, 22, 180, "F", "affected", size=S * 0.8)
    c.text(34, 183, "affected")
    symbol(c, 104, 180, "F", "carrier", size=S * 0.8)
    c.text(116, 183, "carrier")
    head(c, (194, 176), (184, 184))
    c.text(182, 186, "P", anchor="end", weight="bold")
    c.text(200, 183, "proband")
    k.pedigree_mating(c, 10, 34, 200, consanguineous=True, size=0)
    c.text(40, 203, "partners who are related")
c.save("assets/svg/ch04-recessive.svg")
