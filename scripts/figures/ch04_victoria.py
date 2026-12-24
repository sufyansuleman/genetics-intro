"""Figure 4.4: hemophilia in Queen Victoria's family, sibships after Retief et al. (2013).

Maurice of Battenberg is affected in Retief et al. but his status is disputed elsewhere, hence the "?".
Women are drawn as carriers only if a descendant was affected or DNA showed it. Retief et al. also
count Beatriz of Spain, without such evidence, so she is drawn with an open symbol.
"""
import kit as k
from ch04_common import H, S, counted, numeral, person

c = k.Canvas(k.FULL, 284)
Y1, Y2, Y3, Y4 = 17, 78, 148, 226
A, C, N = "affected", "carrier", "unaffected"

# (x, sex, status, name, number of people in the symbol)
I = [(176, "M", N, "Albert", 1), (208, "F", C, "Victoria", 1)]
II = [(90, "M", N, "", 1), (114, "F", C, "Alice", 1), (150, "F", N, "", 3), (178, "M", N, "", 3),
      (228, "M", A, "Leopold", 1), (264, "F", N, "", 1), (318, "F", C, "Beatrice", 1), (356, "M", N, "", 1)]
ALICE = [(22, "F", N, "", 3), (43, "M", N, "", 1), (70, "M", A, "Friedrich", 1),
         (102, "F", C, "Irene", 1), (126, "M", N, "", 1), (154, "F", C, "Alix", 1), (178, "M", N, "", 1)]
LEOPOLD = [(204, "M", N, "", 1), (229, "F", C, "Alice", 1), (253, "M", N, "", 1)]
BEATRICE = [(283, "M", A, "Leopold", 1), (317, "M", A, "Maurice", 1), (342, "M", N, "", 1),
            (372, "F", C, "Victoria|Eugenie", 1), (412, "M", N, "", 1)]
IRENE = [(82, "M", A, "", 1), (101, "M", A, "", 1), (120, "M", N, "", 1)]
ALIX = [(150, "M", A, "Alexei", 1), (174, "F", C, "", 1), (195, "F", N, "", 3)]
ALICE_A = [(229, "M", A, "Rupert", 1), (253, "M", A, "", 1), (273, "F", N, "", 1)]
VE = [(294, "M", A, "Alfonso", 1), (328, "M", A, "Gonzalo", 1), (351, "M", A, "", 1),
      (378, "M", N, "", 2), (404, "F", N, "", 2)]


def tally(rows, partners=()):
    """(daughters, sons) of a sibship, leaving out the partners who married in."""
    kids = [r for r in rows if r[0] not in partners]
    return tuple(sum(r[4] for r in kids if r[1] == s) for s in "FM")


# sibship sizes must match Retief et al. 2013
assert tally(II, (90, 264, 356)) == (5, 4)        # Victoria's children
assert tally(ALICE, (126, 178)) == (5, 2)
assert tally(LEOPOLD, (253,)) == (1, 1)
assert tally(BEATRICE, (412,)) == (1, 3)
assert tally(IRENE) == (0, 3)
assert tally(ALIX) == (4, 1)
assert tally(ALICE_A) == (1, 2)
assert tally(VE) == (2, 5)


def mating(x1, x2, y, kids=(), child_y=None, double=False, bar=None):
    """Relationship line, line of descent from its middle and sibship line."""
    for dy in ((-1.5, 1.5) if double else (0,)):
        c.line(x1 + H, y + dy, x2 - H, y + dy)
    if kids:
        mx = (x1 + x2) / 2
        xs = [r[0] for r in kids]
        c.line(mx, y + (1.5 if double else 0), mx, bar)
        c.line(min(xs + [mx]), bar, max(xs + [mx]), bar)
        for x in xs:
            c.line(x, bar, x, child_y - H)


for y, s in zip((Y1, Y2, Y3, Y4), ("I", "II", "III", "IV")):
    numeral(c, y, s)
with c.group("lines"):
    mating(176, 208, Y1, [II[1], II[2], II[3], II[4], II[6]], Y2, bar=47)
    mating(90, 114, Y2, [ALICE[i] for i in (0, 1, 2, 3, 5)], Y3, bar=115)
    mating(228, 264, Y2, LEOPOLD[:2], Y3, bar=115)
    mating(318, 356, Y2, BEATRICE[:4], Y3, bar=115)
    mating(102, 126, Y3, IRENE, Y4, bar=196)
    mating(154, 178, Y3, ALIX, Y4, bar=196)
    mating(229, 253, Y3, ALICE_A, Y4, bar=196)
    mating(372, 412, Y3, VE, Y4, bar=196)

with c.group("people"):
    for y, rows in ((Y1, I), (Y2, II), (Y3, ALICE + LEOPOLD + BEATRICE), (Y4, IRENE + ALIX + ALICE_A + VE)):
        for x, sex, status, name, n in rows:
            if n > 1:
                counted(c, x, y, sex, n)
            else:
                person(c, x, y, sex, status)
            if name:
                c.lines(x, y + H + 9.5, name.split("|"), size=k.FS_SMALL, anchor="middle")
    c.text(317, Y3 + 3, "?", size=k.FS, anchor="middle", fill=k.WHITE, weight="bold")

with c.group("key"):
    c.line(3, 250, k.FULL - 3, 250, stroke=k.LIGHTGRAY, width=k.LW_THIN)
    y = 263
    person(c, 14, y, "M", A, size=11)
    person(c, 28, y, "F", A, size=11)
    c.text(38, y + 3, "with hemophilia")
    person(c, 130, y, "F", C, size=11)
    c.text(140, y + 3, "carrier")
    person(c, 190, y, "M", size=11)
    person(c, 204, y, "F", size=11)
    c.text(214, y + 3, "no hemophilia and no known carrier status")
    y = 277
    counted(c, 14, y, "M", 3, size=11)
    c.text(24, y + 3, "three brothers or sisters")
    person(c, 152, y, "M", A, size=11)
    c.text(152, y + 3, "?", size=k.FS_SMALL, anchor="middle", fill=k.WHITE, weight="bold")
    c.text(162, y + 3, "sources disagree")
c.save("assets/svg/ch04-victoria.svg")
