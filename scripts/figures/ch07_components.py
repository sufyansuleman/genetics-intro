"""Figure 7.7: the first two principal components of 783 microsatellites, two samples."""
import math

import kit as k
from ch07_common import read, vtext

path = k.ROOT / "data/figures" / "ch07-components.csv"
rows = read(path)
share = {}
for line in open(path, encoding="utf-8"):
    if line.startswith("# share_"):
        t = line.split()
        share[t[1][-1]] = (float(t[2]), float(t[3]))
FAR = 5 * math.ceil(max(float(r["thousand_km_from_east_africa"]) for r in rows) / 5)
A = [(float(r["a1"]), float(r["a2"]), float(r["thousand_km_from_east_africa"])) for r in rows]
B = [(float(r["b1"]), float(r["b2"]), float(r["thousand_km_from_east_africa"])) for r in rows if r["b1"]]
everything = A + B
XLO, XHI = math.floor(min(p[0] for p in everything)), math.ceil(max(p[0] for p in everything))
YLO, YHI = math.floor(min(p[1] for p in everything)), math.ceil(max(p[1] for p in everything))
print(len(A), len(B), share, "range", XLO, XHI, YLO, YHI)
STOPS = ["#D6E8F7", "#56B4E9", "#0072B2", "#00365A"]


def color(v):
    f = v / FAR * (len(STOPS) - 1)
    i = min(int(f), len(STOPS) - 2)
    a, b, t = STOPS[i], STOPS[i + 1], f - i
    return "#%02X%02X%02X" % tuple(round(int(a[j:j + 2], 16) * (1 - t) + int(b[j:j + 2], 16) * t) for j in (1, 3, 5))


WIDTH = 168.0
S = WIDTH / (XHI - XLO)  # one scale for both axes and both panels
HEIGHT = (YHI - YLO) * S
TOP = 22.0
c = k.Canvas(k.FULL, TOP + HEIGHT + 34)
for letter, at, X0, data, key in (("a", 2, 30.0, A, "a"), ("b", 204, 228.0, B, "b")):
    c.panel(at, 11, letter)
    c.text(X0 + WIDTH / 2, 11, f"{len(data):,} people", anchor="middle")
    Y0 = TOP + HEIGHT
    with c.group("axes"):
        c.line(X0, TOP, X0, Y0, stroke=k.GRAY, width=k.LW_THIN)
        c.line(X0, Y0, X0 + WIDTH, Y0, stroke=k.GRAY, width=k.LW_THIN)
        for v in range(-10, 20, 5):
            if XLO <= v <= XHI:
                x = X0 + (v - XLO) * S
                c.line(x, Y0, x, Y0 + 3, stroke=k.GRAY, width=k.LW_THIN)
                c.text(x, Y0 + 12, str(v).replace("-", "−"), anchor="middle", size=k.FS_SMALL)
            if YLO <= v <= YHI:
                y = Y0 - (v - YLO) * S
                c.line(X0 - 3, y, X0, y, stroke=k.GRAY, width=k.LW_THIN)
                c.text(X0 - 5, y + 3, str(v).replace("-", "−"), anchor="end", size=k.FS_SMALL)
    with c.group(f"people-{key}"):
        # mixed order, so that no group of people hides another
        for x, y, far in sorted(data, key=lambda p: math.sin(1000 * p[0] + 77 * p[1])):
            c.circle(X0 + (x - XLO) * S, Y0 - (y - YLO) * S, 1.7, fill=color(far), stroke="#00365A", width=0.3)
    c.text(X0 + WIDTH / 2, Y0 + 26, f"component 1 ({100 * share[key][0]:.1f}%)", anchor="middle")
    vtext(c, X0 - 21, TOP + HEIGHT / 2, f"component 2 ({100 * share[key][1]:.1f}%)")
# color key
KX, KY, KH = 402.0, TOP + 22, HEIGHT - 30
with c.group("color-key"):
    for i in range(50):
        c.rect(KX, KY + i * KH / 50, 7, KH / 50 + 0.3, fill=color(FAR * (i + 0.5) / 50))
    c.rect(KX, KY, 7, KH, stroke=k.GRAY, width=k.LW_THIN)
    for v in range(0, FAR + 1, 5):
        y = KY + KH * v / FAR
        c.line(KX + 7, y, KX + 10, y, stroke=k.GRAY, width=k.LW_THIN)
        c.text(KX + 12, y + 3, str(v), size=k.FS_SMALL)
    c.lines(KX + 22, KY - 20, ["1,000 km from", "East Africa"], size=k.FS_SMALL, anchor="end")
c.save("assets/svg/ch07-components.svg")
