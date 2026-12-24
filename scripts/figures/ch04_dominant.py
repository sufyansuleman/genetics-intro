"""Figure 4.3: the family with short fingers described by Farabee (1905), Table III."""
import csv

import kit as k
from ch04_common import numeral

# (generation, family number in Table III, parent's number in the previous generation, children)
# a = affected, n = not affected; M, F
FAMILIES = [("II", 1, 1, "Mn Ma Mn Mn Mn Fa Fa Fa"),
            ("III", 2, 2, "Fn Fa Fn Mn Fa Ma Fn Fa Fa Mn Fa Ma"),
            ("IV", 3, 2, "Fn Ma Ma Fa"), ("IV", 4, 6, "Fa Fa"), ("IV", 5, 8, "Fn Fn Fa Mn Fa"),
            ("IV", 6, 11, "Fn Ma Fn"), ("IV", 7, 12, "Fn Fa"),
            ("V", 8, 2, "Ma Fn Fa Mn Ma Fn Fa Fa Ma Fa"), ("V", 9, 3, "Fn Mn Mn Fa Mn"),
            ("V", 10, 5, "Mn Fn Mn Ma Mn Fa Fa"), ("V", 11, 6, "Fa Ma Ma Fn Mn Mn"),
            ("V", 12, 9, "Mn"), ("V", 13, 13, "Fn Ma"), ("V", 14, 16, "Mn Ma")]
FOUNDER = "Fa"

# data file
people = [dict(generation="I", number=1, family="", parent="", sex="F", status="affected")]
count = {}
for gen, fam, parent, kids in FAMILIES:
    for code in kids.split():
        count[gen] = count.get(gen, 0) + 1
        people.append(dict(generation=gen, number=count[gen], family=fam, parent=parent, sex=code[0],
                           status="affected" if code[1] == "a" else "not affected"))
for n in (9, 10, 11):
    people.append(dict(generation="II", number=n, family=1, parent=1, sex="unknown", status="unknown"))
with open(k.ROOT / "data/figures/ch04-farabee.csv", "w", newline="", encoding="utf-8") as f:
    f.write("# Farabee 1905, Papers of the Peabody Museum 3(3), Table III (p. 74); three of unknown sex from Table V\n")
    w = csv.DictWriter(f, fieldnames=list(people[0]), lineterminator="\n")
    w.writeheader()
    w.writerows(people)


# checks against the totals printed in the source
def n(**kw):
    return sum(all(p[a] == b for a, b in kw.items()) for p in people if p["generation"] != "I")


assert (n(status="affected"), n(status="not affected")) == (36, 33)
assert (n(sex="F", status="affected"), n(sex="F", status="not affected")) == (22, 15)
assert (n(sex="M", status="affected"), n(sex="M", status="not affected")) == (14, 18)
per_gen = {g: (n(generation=g, status="affected"), n(generation=g, status="not affected")) for g in ("II", "III", "IV", "V")}
assert per_gen == {"II": (4, 4), "III": (7, 5), "IV": (9, 7), "V": (16, 17)}, per_gen
print("totals", per_gen)

S = 3 * k.CM / 10
H = S / 2
X0, XEND = 15.0, 390.0
ROW = {"I": 16, "II": 60, "III": 106, "IV": 154, "V": 204}
SP5, GAP5 = 9.25, 4.0
kids = {(g, fam): (parent, codes.split()) for g, fam, parent, codes in FAMILIES}

# place generations IV and V together so that each sibship sits under its parent
iv_groups = [kids[("IV", f)][1] for f in (3, 4, 5, 6, 7)]
v_of = {parent: codes.split() for g, f, parent, codes in FAMILIES if g == "V"}
xiv, xv, sib_v = {}, [], {}
num, right_v, prev = 0, X0 - GAP5, X0 - 12
for gi, group in enumerate(iv_groups):
    for j, _ in enumerate(group):
        num += 1
        x = prev + ((13.5 if num in v_of else 10.5) if j else 14.0)
        if num in v_of:
            half = (len(v_of[num]) - 1) * SP5 / 2 + H
            x = max(x, right_v + GAP5 + half)
            sib_v[num] = [x - half + H + i * SP5 for i in range(len(v_of[num]))]
            right_v = x + half
        elif num + 1 in v_of:  # leave room so that the next parent is not far from this sibling
            half = (len(v_of[num + 1]) - 1) * SP5 / 2 + H
            x = max(x, right_v + GAP5 + half - 14)
        xiv[num] = x
        prev = x
assert max(right_v, prev + H) <= XEND, (right_v, prev)


def fill(total, fixed, sp, lo=X0 + H, hi=XEND - H):
    """Positions 1..total; fixed ones are given, the others spread between them."""
    x = dict(fixed)
    keys = sorted(x)
    for a, b in zip(keys, keys[1:]):
        step = (x[b] - x[a]) / (b - a)
        assert step >= S + 1, (a, b, step)
        for i in range(a + 1, b):
            x[i] = x[a] + step * (i - a)
    for i in range(keys[0] - 1, 0, -1):
        x[i] = x[i + 1] - sp
    for i in range(keys[-1] + 1, total + 1):
        x[i] = x[i - 1] + sp
    return x


start, mid = 0, {}
for f, par in zip((3, 4, 5, 6, 7), (2, 6, 8, 11, 12)):
    m = len(kids[("IV", f)][1])
    xs = [xiv[start + i + 1] for i in range(m)]
    mid[par] = (xs[0] + xs[-1]) / 2
    start += m
if mid[12] - mid[11] < 14:
    mid[12] = mid[11] + 14
xiii = fill(12, mid, 17.0)
xii = fill(9, {2: (xiii[1] + xiii[12]) / 2 - 22}, 22.0)
xi = (xii[1] + xii[9]) / 2

c = k.Canvas(k.FULL, 250)


def symbol(x, y, code):
    k.pedigree_symbol(c, x, y, code[0], "affected" if code[1] == "a" else "unaffected", size=S)


def number(x, y, label, parent):
    if parent:  # beside the line of descent
        c.text(x - 1.6, y + H + 7, str(label), size=7, anchor="end")
    else:
        c.text(x, y + H + 7.5, str(label), size=7, anchor="middle")


def sibship(px, py, xs, cy, by):
    with c.group("sibship"):
        c.line(px, py + H, px, by)
        c.line(min(px, *xs), by, max(px, *xs), by)
        for x in xs:
            c.line(x, by, x, cy - H)


parents = {"I": {1}, "II": {2}, "III": {2, 6, 8, 11, 12}, "IV": set(v_of), "V": set()}
XS = {"I": {1: xi}, "II": xii, "III": xiii, "IV": xiv}
for g in ("I", "II", "III", "IV", "V"):
    numeral(c, ROW[g], g)

with c.group("lines"):
    sibship(xi, ROW["I"], [xii[i] for i in range(1, 10)], ROW["II"], ROW["II"] - 17)
    sibship(xii[2], ROW["II"], [xiii[i] for i in range(1, 13)], ROW["III"], ROW["III"] - 17)
    start = 0
    for f, par in zip((3, 4, 5, 6, 7), (2, 6, 8, 11, 12)):
        m = len(kids[("IV", f)][1])
        sibship(xiii[par], ROW["III"], [xiv[start + i + 1] for i in range(m)], ROW["IV"], ROW["IV"] - 18)
        start += m
    for par, xs in sib_v.items():
        sibship(xiv[par], ROW["IV"], xs, ROW["V"], ROW["V"] - 19)

with c.group("people"):
    symbol(xi, ROW["I"], FOUNDER)
    number(xi, ROW["I"], 1, True)
    counter = {}
    for gen, fam, parent, codes in FAMILIES:
        for i, code in enumerate(codes.split()):
            counter[gen] = counter.get(gen, 0) + 1
            m = counter[gen]
            x = sib_v[parent][i] if gen == "V" else XS[gen][m]
            symbol(x, ROW[gen], code)
            number(x, ROW[gen], m, m in parents[gen])
    x = xii[9]
    k.pedigree_symbol(c, x, ROW["II"], "U", size=11)
    c.text(x, ROW["II"] + 2.5, "3", size=7, anchor="middle")
    c.text(x + 9, ROW["II"] + 3, "?", size=k.FS)
    c.text(x, ROW["II"] + 15, "9–11", size=7, anchor="middle")

with c.group("counts"):
    cx = 400
    c.lines(cx, ROW["I"] - 2, ["affected /", "not affected"], size=k.FS_SMALL, anchor="middle")
    for g, (a, b) in per_gen.items():
        c.text(cx + 9, ROW[g] + 3, f"{a} / {b}", anchor="middle")

with c.group("key"):
    y = 236
    c.line(3, y - 11, k.FULL - 3, y - 11, stroke=k.LIGHTGRAY, width=k.LW_THIN)
    for x, code, label in ((70, "Fa", "affected woman"), (170, "Ma", "affected man")):
        symbol(x, y, code)
        c.text(x + 9, y + 3, label)
    symbol(262, y, "Fn")
    symbol(274, y, "Mn")
    c.text(283, y + 3, "not affected")
c.save("assets/svg/ch04-dominant.svg")
