"""Figure 7.4: malaria parasites by sickle cell trait (allison1954); model of the sickle cell allele (hedrick2012)."""
import kit as k
from ch07_common import DATA, axes, italic_text, read, vtext, wilson

rows = read(DATA / "ch07-malaria.csv")
trait, none, five = [(int(r["count"]), int(r["of"])) for r in rows]
W_AA, W_AS, W_SS = 0.88, 1.0, 0.11  # fitness of no copy, one copy, two copies


def run(q, w_aa, generations=100):
    out = [q]
    for _ in range(generations):
        p = 1 - q
        mean = p * p * w_aa + 2 * p * q * W_AS + q * q * W_SS
        q = (q * q * W_SS + p * q * W_AS) / mean
        out.append(q)
    return out


balance = (1 - W_AA) / ((1 - W_AA) + (1 - W_SS))
with_m = run(0.01, W_AA)
without = run(balance, 1.0)
measured = five[0] / five[1]
print("balance", round(balance, 4), "with", {g: round(with_m[g], 3) for g in (10, 20, 40, 100)})
print("removed", {g: round(without[g], 3) for g in (5, 10, 20, 100)}, "measured", round(measured, 3))
for n, (x, of) in (("trait", trait), ("none", none)):
    print(n, round(x / of, 3), [round(v, 3) for v in wilson(x, of)])

c = k.Canvas(k.FULL, 7.0 * k.CM)

# ------------------------------------------------------------- a: parasites
c.panel(2, 11, "a")
X0, X1, Y0, Y1 = 40.0, 136.0, 150.0, 24.0


def pa(v):
    return Y0 - (Y0 - Y1) * v / 60


axes(c, X0, X1, Y0, Y1, [], [(v, str(v)) for v in range(0, 61, 10)], None, pa)
vtext(c, 12, (Y0 + Y1) / 2, "children with malaria parasites (%)")
for x, (n, of), label, fill in ((64.0, trait, ["sickle cell", "trait"], k.ORANGE),
                                (112.0, none, ["no sickle", "cell trait"], k.INK)):
    lo, hi = wilson(n, of)
    share = 100 * n / of
    with c.group("estimate"):
        c.line(x, pa(100 * lo), x, pa(100 * hi), width=k.LW_DATA)
        for v in (lo, hi):
            c.line(x - 4, pa(100 * v), x + 4, pa(100 * v), width=k.LW_DATA)
        c.circle(x, pa(share), 3.4, fill=fill)
        c.text(x + 7, pa(share) + 3, f"{share:.0f}%", size=k.FS_SMALL)
    c.lines(x, Y0 + 12, label, size=k.FS_SMALL, anchor="middle")
    c.text(x, Y0 + 34, f"{n} of {of}", size=k.FS_SMALL, anchor="middle")

# ------------------------------------------------------------- b: model
c.panel(160, 11, "b")
X0, X1, Y0, Y1 = 198.0, 388.0, 150.0, 24.0
XM = 405.0  # column of the measured value


def px(g):
    return X0 + (X1 - X0) * g / 100


def py(v):
    return Y0 - (Y0 - Y1) * v / 0.20


axes(c, X0, X1, Y0, Y1, [(g, str(g)) for g in range(0, 101, 20)],
     [(v / 100, f"{v / 100:.2f}") for v in range(0, 21, 5)], px, py)
vtext(c, 166, (Y0 + Y1) / 2, "frequency of the sickle cell allele")
c.text((X0 + X1) / 2, Y0 + 27, "generations", anchor="middle")
with c.group("balance"):
    c.line(X0, py(balance), X1, py(balance), stroke=k.MIDGRAY, width=k.LW_THIN, stroke_dasharray="1.5 2")
with c.group("model"):
    c.path(k.pts([(px(g), py(v)) for g, v in enumerate(with_m)]), stroke=k.ORANGE, width=1.4)
    c.path(k.pts([(px(g), py(v)) for g, v in enumerate(without)]), stroke=k.BLUE, width=1.4, stroke_dasharray="4 2.4")
c.text(px(60), py(balance) - 7, f"with malaria, balance {balance:.2f}", anchor="middle")
c.text(px(33), py(without[33]) - 9, "malaria removed at the balance")
with c.group("measured"):
    c.circle(XM, py(measured), 3.4, fill=k.GRAY)
    c.lines(XM, py(measured) + 16, [f"{measured:.2f}", "measured"], size=k.FS_SMALL, anchor="middle")
c.save("assets/svg/ch07-malaria.svg")
