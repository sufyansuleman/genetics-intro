"""Figure 7.6: F_ST against distance, and heterozygosity against distance from East Africa."""
import numpy as np

import kit as k
from ch07_common import axes, read, vtext

pairs = read(k.ROOT / "data/figures" / "ch07-distance-pairs.csv")
samples = read(k.ROOT / "data/figures" / "ch07-distance-samples.csv")
D = np.array([float(r["thousand_km"]) for r in pairs])
F = np.array([float(r["fst"]) for r in pairs])
d = np.array([float(r["thousand_km_from_east_africa"]) for r in samples])
H = np.array([float(r["heterozygosity"]) for r in samples])
fits = []
for x, y in ((D, F), (d, H)):
    slope, start = np.polyfit(x, y, 1)
    fits.append((start, slope))
    print(f"n={len(x)} intercept {start:.4f} slope {slope:.5f} per 1000 km R2 {np.corrcoef(x, y)[0, 1] ** 2:.3f}")
print("F_ST", F.min(), F.max(), "D", D.max(), "H", H.min(), H.max(), "d", d.max())

c = k.Canvas(k.FULL, 8.0 * k.CM)
Y0, Y1 = 190.0, 22.0


def panel(letter, at, X0, X1, x, y, fit, xmax, xstep, ylo, yhi, yticks, radius, fill, opacity, group):
    c.panel(at, 11, letter)

    def px(v):
        return X0 + (X1 - X0) * v / xmax

    def py(v):
        return Y0 - (Y0 - Y1) * (v - ylo) / (yhi - ylo)

    axes(c, X0, X1, Y0, Y1, [(v, str(v)) for v in range(0, xmax + 1, xstep)], [(v, f"{v:.2f}" if yhi < 0.5 else f"{v:.1f}")
                                                                               for v in yticks], px, py)
    with c.group(group, fill_opacity=opacity):
        for a, b in zip(x, y):
            c.circle(px(a), py(b), radius, fill=fill)
    with c.group("regression"):
        c.line(px(x.min()), py(fit[0] + fit[1] * x.min()), px(x.max()), py(fit[0] + fit[1] * x.max()), width=1.2)
    return px, py


xmax = int(np.ceil(D.max() / 5) * 5)
panel("a", 2, 38.0, 205.0, D, F, fits[0], xmax, 5, 0.0, 0.25, [0, 0.05, 0.10, 0.15, 0.20, 0.25], 1.3, k.GRAY, 0.55,
      "pairs")
c.add(f'<text x="11" y="106" transform="rotate(-90 11 106)" text-anchor="middle" font-family="{k.SANS}" '
      f'font-size="{k.FS}" fill="{k.INK}" xml:space="preserve"><tspan font-style="italic">F</tspan>'
      f'<tspan font-size="8" dy="2">ST</tspan><tspan dy="-2"> between two samples</tspan></text>')
c.text(121.5, Y0 + 27, "distance over land (1,000 km)", anchor="middle")
xmax = int(np.ceil(d.max() / 5) * 5)
panel("b", 218, 254.0, 420.0, d, H, fits[1], xmax, 5, 0.45, 0.80, [0.5, 0.6, 0.7, 0.8], 2.4, k.INK, 1.0, "samples")
vtext(c, 224, 106, "heterozygosity")
c.lines(337, Y0 + 27, ["distance from East Africa (1,000 km)"], anchor="middle")
c.save("assets/svg/ch07-distance.svg")
