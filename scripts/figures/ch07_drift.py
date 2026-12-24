"""Figure 7.5: Buri's flies (buri1956), their heterozygosity and a simulation of drift.

Simulation: numpy default_rng(SEED).binomial(2N, p) for each population and generation.
"""
import numpy as np

import kit as k
from ch07_common import DATA, axes, read, vtext

SEED = 1
count = np.zeros((20, 33))
for r in read(DATA / "ch07-drift-buri.csv"):
    count[int(r["generation"]), int(r["copies"])] = int(r["populations"])
assert (count.sum(1) == 107).all()
freq = np.arange(33) / 32
het = (count * 2 * freq * (1 - freq)).sum(1) / 107
mean = (count * freq).sum(1) / 107
print("het", np.round(het, 3).tolist())
print("lost", int(count[19, 0]), "fixed", int(count[19, 32]), "mean freq", round(float(mean[19]), 3))
fit = (het[19] / het[0]) ** (1 / 19)
print("N that fits the end value", round(1 / (2 * (1 - fit)), 2),
      "model 16:", round(0.5 * (31 / 32) ** 19, 3), "model 9:", round(0.5 * (17 / 18) ** 19, 3))

c = k.Canvas(k.FULL, 9.0 * k.CM)

# ------------------------------------------------------------- a: histograms
c.panel(2, 11, "a")
X0, BW, TOP, STEP, UNIT = 27.0, 4.6, 45.0, 9.3, 0.27
with c.group("histograms"):
    for g in range(20):
        base = TOP + STEP * g
        with c.group(f"generation-{g}"):
            c.line(X0, base, X0 + 33 * BW, base, stroke=k.LIGHTGRAY, width=k.LW_THIN)
            for i in range(33):
                if count[g, i]:
                    h = count[g, i] * UNIT
                    end = i in (0, 32)
                    c.rect(X0 + i * BW + 0.4, base - h, BW - 0.8, h, fill=k.ORANGE if end else k.BLUE)
        if g in (0, 5, 10, 15, 19):
            c.text(X0 - 4, base + 1, str(g), anchor="end", size=k.FS_SMALL)
BOT = TOP + STEP * 19
for i in (0, 8, 16, 24, 32):
    x = X0 + (i + 0.5) * BW
    c.line(x, BOT, x, BOT + 3, stroke=k.GRAY, width=k.LW_THIN)
    c.text(x, BOT + 12, str(i), anchor="middle", size=k.FS_SMALL)
c.text(X0 + 16.5 * BW, BOT + 25, "copies of the allele among 32", anchor="middle")
vtext(c, 9, TOP + STEP * 9.5, "generation")
c.text(X0 + 3.5, BOT + 25, "lost", anchor="middle", size=k.FS_SMALL)
c.text(X0 + 32.5 * BW, BOT + 25, "fixed", anchor="middle", size=k.FS_SMALL)
c.text(X0 + 20 * BW, TOP - 24, "107 populations", size=k.FS_SMALL)
c.leader([(X0 + 19.6 * BW, TOP - 27), (X0 + 17.2 * BW, TOP - 27)])
# scale bar of the bar height
sx, sy = X0 + 33 * BW + 5, BOT
c.scalebar(sx, sy - 30 * UNIT, 30 * UNIT, "30", vertical=True)

# ------------------------------------------------------------- b: heterozygosity
c.panel(212, 11, "b")
X0, X1, Y0, Y1 = 248.0, 410.0, 100.0, 20.0


def px(g):
    return X0 + (X1 - X0) * g / 20


def py(v):
    return Y0 - (Y0 - Y1) * v / 0.5


axes(c, X0, X1, Y0, Y1, [(g, str(g)) for g in (0, 5, 10, 15, 20)],
     [(v / 10, f"{v / 10:.1f}") for v in range(6)], px, py)
vtext(c, 219, (Y0 + Y1) / 2, "heterozygosity")
c.text((X0 + X1) / 2, Y0 + 24, "generation", anchor="middle")
with c.group("model"):
    for n, dash, color in ((16, "4 2.4", k.GRAY), (9, None, k.INK)):
        c.path(k.pts([(px(t), py(0.5 * (1 - 1 / (2 * n)) ** t)) for t in np.arange(0, 19.01, 0.5)]),
               stroke=color, width=k.LW_DATA, stroke_dasharray=dash)
with c.group("flies"):
    for g in range(20):
        c.circle(px(g), py(het[g]), 2.3, fill=k.BLUE)
c.text(px(20), py(0.5 * (31 / 32) ** 19) - 7, "16 flies", anchor="end", size=k.FS_SMALL)
c.text(px(20), py(0.5 * (17 / 18) ** 19) + 12, "about 9 flies", anchor="end", size=k.FS_SMALL)

# ------------------------------------------------------------- c: simulation
c.panel(212, 140, "c")
rng = np.random.default_rng(SEED)
for j, n in enumerate((10, 500)):
    p = np.full(5, 0.5)
    path = [p]
    for _ in range(100):
        p = rng.binomial(2 * n, p) / (2 * n)
        path.append(p)
    path = np.array(path)
    print(f"N={n}: final", np.round(np.sort(path[-1]), 3).tolist(), "lost", int((path[-1] == 0).sum()),
          "fixed", int((path[-1] == 1).sum()), "expected SD", round(float(np.sqrt(0.25 * (1 - (1 - 1 / (2 * n)) ** 100))), 3))
    X0, X1, Y0, Y1 = (248.0, 320.0, 224.0, 158.0) if j == 0 else (338.0, 410.0, 224.0, 158.0)

    def qx(g):
        return X0 + (X1 - X0) * g / 100

    def qy(v):
        return Y0 - (Y0 - Y1) * v

    axes(c, X0, X1, Y0, Y1, [(0, "0"), (50, "50"), (100, "100")],
         [(0, "0"), (0.5, "0.5"), (1, "1")] if j == 0 else [(0, ""), (0.5, ""), (1, "")], qx, qy)
    c.text((X0 + X1) / 2, Y1 - 8, f"{n} people", anchor="middle")
    with c.group(f"paths-{n}"):
        for i in range(5):
            c.path(k.pts([(qx(g), qy(path[g, i])) for g in range(101)]), stroke=k.BLUE, width=0.8,
                   stroke_opacity=0.85, stroke_linejoin="round")
vtext(c, 219, 191, "allele frequency")
c.text(329, 248, "generation", anchor="middle")
c.save("assets/svg/ch07-drift.svg")
