"""Figure 2.7: a, GTEx v8 median expression as a heat map; b, share of fetal hemoglobin by age (bard1975)."""
import csv
import math

import kit as k

TISSUES = [("Whole_Blood", ["whole", "blood"]), ("Pancreas", ["pancreas"]), ("Liver", ["liver"]),
           ("Heart_Left_Ventricle", ["heart, left", "ventricle"]),
           ("Skin_Sun_Exposed_Lower_leg", ["skin,", "lower leg"]), ("Brain_Cortex", ["brain", "cortex"])]
GENES = "HBB INS ALB MYH7 KRT1 GFAP ACTB".split()
# light to dark orange (the RNA color); position in log10(TPM) from -2 to 5.5
STOPS = ["#FFFFFF", "#FBE3D3", "#F2B48C", "#E5814A", "#D55E00", "#A34700", "#5E2900"]
LO, HI = -2.0, 5.5


def rows(name):
    with open(k.ROOT / "data/figures" / name, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def color(v):
    f = (math.log10(max(v, 10 ** LO)) - LO) / (HI - LO) * (len(STOPS) - 1)
    i = min(int(f), len(STOPS) - 2)
    a, b = STOPS[i], STOPS[i + 1]
    t = f - i
    return "#%02X%02X%02X" % tuple(round(int(a[j:j + 2], 16) * (1 - t) + int(b[j:j + 2], 16) * t) for j in (1, 3, 5))


def label(v):
    if v >= 100:
        return f"{v:,.0f}"
    if v >= 10:
        return f"{v:.1f}"
    if v >= 1:
        return f"{v:.1f}"
    return "0.0" if v == 0 else f"{v:.2f}"


def heatmap(c):
    d = {(r["gene"], r["tissue"]): r for r in rows("ch02-gtex.csv")}
    x0, y0, w, h = 52.0, 32.0, 53.0, 17.0
    c.panel(4, 11, "a")
    for j, (t, name) in enumerate(TISSUES):
        for i, s in enumerate(name):
            c.text(x0 + w * (j + 0.5), y0 - 6 - 10 * (len(name) - 1 - i), s, anchor="middle")
    for i, g in enumerate(GENES):
        y = y0 + h * i
        c.text(x0 - 5, y + h / 2 + 3, g, italic=True, anchor="end")
        with c.group(f"row-{g}"):
            for j, (t, _) in enumerate(TISSUES):
                v = float(d[g, t]["median_tpm"])
                c.rect(x0 + w * j, y, w, h, fill=color(v), stroke=k.WHITE, width=1.0)
                c.text(x0 + w * (j + 0.5), y + h / 2 + 3, label(v), anchor="middle",
                       fill=k.WHITE if v >= 300 else k.INK)
    c.rect(x0, y0, w * len(TISSUES), h * len(GENES), stroke=k.GRAY, width=k.LW_THIN)
    # color key
    kx, ky, kh = x0 + w * len(TISSUES) + 12, y0 + 12, h * len(GENES) - 12
    c.text(kx + 4, y0 + 4, "TPM", anchor="middle")
    steps = 60
    with c.group("color-key"):
        for s in range(steps):
            v = 10 ** (LO + (HI - LO) * (s + 0.5) / steps)
            c.rect(kx, ky + kh - (s + 1) * kh / steps, 8, kh / steps + 0.4, fill=color(v))
        c.rect(kx, ky, 8, kh, stroke=k.GRAY, width=k.LW_THIN)
        for e, name in ((-2, "0.01"), (0, "1"), (2, "100"), (4, "10⁴")):
            yy = ky + kh - (e - LO) / (HI - LO) * kh
            c.line(kx + 8, yy, kx + 11, yy, stroke=k.GRAY, width=k.LW_THIN)
            c.text(kx + 13, yy + 3, name, size=k.FS_SMALL)


def switch(c):
    data = rows("ch02-fetal-hb.csv")
    top, base = 172.0, 254.0
    x0 = 52.0
    wk = 9.0  # pt per week
    brk = x0 + 33.5 * wk
    pos = lambda w: x0 + w * wk if w <= 32 else brk + 16 + (w - 48) * wk
    y = lambda p: base - p / 75 * (base - top)
    c.panel(4, 166, "b")
    with c.group("axes"):
        c.line(x0, top, x0, base, stroke=k.GRAY, width=k.LW_THIN)
        c.line(x0, base, brk - 3, base, stroke=k.GRAY, width=k.LW_THIN)
        c.line(brk + 5, base, pos(52), base, stroke=k.GRAY, width=k.LW_THIN)
        for dx in (-3, 5):
            c.line(brk + dx - 2, base + 4, brk + dx + 2, base - 4, stroke=k.GRAY, width=k.LW)
        for p in range(0, 71, 10):
            c.line(x0 - 3, y(p), x0, y(p), stroke=k.GRAY, width=k.LW_THIN)
            if p % 20 == 0:
                c.text(x0 - 5, y(p) + 3, str(p), size=k.FS_SMALL, anchor="end")
        for w in list(range(0, 33, 4)) + [48, 52]:
            c.line(pos(w), base, pos(w), base + 3, stroke=k.GRAY, width=k.LW_THIN)
            c.text(pos(w), base + 12, str(w), size=k.FS_SMALL, anchor="middle")
        mid = (top + base) / 2
        for xx, s in ((12, "fetal hemoglobin, % of"), (23, "hemoglobin being made")):
            c.text(xx, mid, s, anchor="middle", transform=f"rotate(-90 {xx} {mid})")
        c.text((x0 + pos(52)) / 2, base + 25, "age after birth (weeks)", anchor="middle")
    for r in data:
        a, b, p, sd = float(r["week_from"]), float(r["week_to"]), float(r["percent_fetal"]), float(r["sd"])
        xm = (pos(a) + pos(b)) / 2
        with c.group("point"):
            lo, hi = y(max(p - sd, 0)), y(p + sd)
            c.line(xm, lo, xm, hi, stroke=k.INK, width=k.LW)
            for yy in (lo, hi):
                c.line(xm - 3, yy, xm + 3, yy, stroke=k.INK, width=k.LW)
            c.circle(xm, y(p), 3, fill=k.GREEN, stroke=k.shade(k.GREEN, 0.4), width=k.LW)
            c.text(xm, hi - 4, f"n = {r['n']}", size=k.FS_SMALL, anchor="middle", fill=k.GRAY)


def main():
    c = k.Canvas(k.FULL, 283.46)
    heatmap(c)
    switch(c)
    c.save("assets/svg/ch02-regulation.svg")


if __name__ == "__main__":
    main()
