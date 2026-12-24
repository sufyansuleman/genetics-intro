"""Figure 7.2: LCT, MCM6 and the five persistence variants (Ensembl); variant frequencies on a map (UCL GLAD).

Coastlines from Natural Earth (public domain).
"""
import math

import kit as k
from ch07_common import DATA, italic_text, read

GENES = read(DATA / "ch07-lactase-genes.csv")
SEQ = read(DATA / "ch07-lactase-seq.csv")
SAMPLES = read(DATA / "ch07-lactase-samples.csv")
LAND = read(DATA / "ch07-land.csv")
EDGE = k.shade(k.BLUE, 0.3)

c = k.Canvas(k.FULL, 418.0)

# ------------------------------------------------------------- a: genes and sequence
c.panel(2, 11, "a")
HI, LO = 135880000, 135784000  # coordinates run backward so that LCT reads left to right
XA, XB, Y = 14.0, 418.0, 46.0


def gx(pos):
    return XA + (XB - XA) * (HI - pos) / (HI - LO)


with c.group("gene-map"):
    c.line(XA, Y, XB, Y, stroke=k.GRAY, width=k.LW_DATA)
    for name in ("MCM6", "LCT"):
        exons = [g for g in GENES if g["gene"] == name]
        start, end = int(exons[0]["tx_start"]), int(exons[0]["tx_end"])
        with c.group(f"gene-{name}"):
            for g in exons:
                a, b = gx(int(g["exon_end"])), gx(int(g["exon_start"]))
                c.rect(a, Y - 6, max(b - a, 0.9), 12, fill=k.BLUE)
            x = gx(end) + 9
            while x < gx(start) - 5:  # direction of reading, between exons
                if all(not gx(int(g["exon_end"])) - 4 < x < gx(int(g["exon_start"])) + 4 for g in exons):
                    c.path(k.pts([(x - 1.6, Y - 2.6), (x + 1.4, Y), (x - 1.6, Y + 2.6)]), stroke=k.GRAY,
                           width=k.LW_THIN)
                x += 9
            c.text(40 if name == "MCM6" else (gx(end) + gx(start)) / 2, Y + 19, name, italic=True, anchor="middle")
    ENH = gx(int(next(v for v in SEQ if v["name"] == "-13910")["position"]))
    PRO = gx(int(next(g for g in GENES if g["gene"] == "LCT")["tx_end"]))
    c.rect(ENH - 1.6, Y - 9, 3.2, 18, fill=k.ORANGE, stroke=k.INK, width=0.6)
    # enhancer to promoter
    c.path(f"M{k.num(ENH)} {k.num(Y - 11)} C{k.num(ENH + 8)} 19 {k.num(PRO - 8)} 19 {k.num(PRO)} {k.num(Y - 12)}",
           stroke=k.INK, width=k.LW_DATA)
    c.path(k.pts([(PRO + 0.4, Y - 7), (PRO - 4.4, Y - 13.5), (PRO + 1.8, Y - 15)], True), stroke="none", fill=k.INK)
    c.text(ENH - 5, 31, "enhancer", anchor="end")
    italic_text(c, PRO + 5, 31, [("LCT", True), (" promoter", False)])
    c.scalebar(355, 12, 10000 * (XB - XA) / (HI - LO), "")
    c.text(351, 15, "10 kb", size=k.FS_SMALL, anchor="end")

SEQUENCE = SEQ[0]["sequence"]
STEP, SX = 5.95, 34.0
ROW_Y = (109.0, 146.0)
BOX = (14.0, 77.0, 397.0, 79.0)
with c.group("zoom"):
    c.path(k.pts([(ENH - 1.6, Y + 9), (BOX[0], BOX[1])]), stroke=k.GRAY, width=k.LW_THIN)
    c.path(k.pts([(ENH + 1.6, Y + 9), (BOX[0] + BOX[2], BOX[1])]), stroke=k.GRAY, width=k.LW_THIN)
    c.rect(*BOX, stroke=k.GRAY, width=k.LW_THIN, rx=3)
    italic_text(c, BOX[0] + BOX[2] - 8, 90, [("120 letters of ", False), ("MCM6", True), (" intron 13", False)],
                size=k.FS_SMALL, anchor="end")

LABEL_COL = {"-14010": 4.0, "-14009": 14.0, "-13915": 36.0, "-13910": 47.0, "-13907": 58.0}
marked = {int(v["index"]): v for v in SEQ}
with c.group("sequence"):
    for i, base in enumerate(SEQUENCE):
        row, col = divmod(i, 60)
        x, y = SX + STEP * col, ROW_Y[row]
        if i in marked:
            c.rect(x - 3.1, y - 8.6, 6.2, 11.4, fill=k.tint(k.ORANGE, 0.45), stroke=k.INK, width=0.6)
        c.text(x, y, base, mono=True, anchor="middle", size=k.FS_SMALL)
    for i, v in marked.items():
        row, col = divmod(i, 60)
        x, y = SX + STEP * col, ROW_Y[row]
        lx = SX + STEP * LABEL_COL[v["name"]]
        c.leader([(lx, y - 16), (x, y - 9.4)], dot=False)
        c.text(lx, y - 19, f"{v['name'].replace('-', '−')} {v['new']}", anchor="middle", size=k.FS_SMALL)
    c.text(SX - 9, ROW_Y[0], "5′", anchor="end", weight="bold", size=k.FS_SMALL)
    c.text(SX + STEP * 59 + 9, ROW_Y[1], "3′", weight="bold", size=k.FS_SMALL)

# ------------------------------------------------------------- b: map
LON0, LON1, LAT0, LAT1 = -22.0, 145.0, -37.0, 68.0
MX, MY, KX, KY = 2.0, 162.0, 421.0 / (LON1 - LON0), 2.42


def proj(lon, lat):
    return MX + (lon - LON0) * KX, MY + (LAT1 - lat) * KY


rings = {}
for r in LAND:
    rings.setdefault(r["ring"], []).append(proj(float(r["lon"]), float(r["lat"])))
clip = c.clip(k.pts([proj(LON0, LAT1), proj(LON1, LAT1), proj(LON1, LAT0), proj(LON0, LAT0)], True))
with c.group("land", clip_path=clip):
    c.path(" ".join(k.pts(p, True) for p in rings.values()), stroke="#BDBDBD", width=k.LW_THIN, fill="#EBEBEB",
           fill_rule="evenodd")

c.rect(0, 160, 13, 13, fill=k.WHITE)
c.panel(2, 170, "b")

NONE = "#B4B4B4"


def dots(background, ink):
    pid = "dots-" + background[1:]
    c.defs[pid] = (f'<pattern id="{pid}" patternUnits="userSpaceOnUse" width="3" height="3"><rect width="3" height="3" '
                   f'fill="{background}"/><circle cx="1.5" cy="1.5" r="0.8" fill="{ink}"/></pattern>')
    return f"url(#{pid})"


FILLS = [("−13910 T", ("f13910",), k.BLUE),
         ("−13915 G", ("f13915",), c.hatch(k.ORANGE, 45, 2.6, 0.8, k.tint(k.ORANGE, 0.65))),
         ("−14010 C", ("f14010",), c.hatch(k.shade(k.GREEN, 0.15), 0, 2.4, 0.7, k.tint(k.GREEN, 0.6))),
         ("−13907 G or −14009 G", ("f13907", "f14009"), dots(k.tint(k.PINK, 0.55), k.shade(k.PINK, 0.55)))]
R = 7.0
TRUE = [proj(float(s["lon"]), float(s["lat"])) for s in SAMPLES]
P = [[x + 0.01 * i, y + 0.013 * (i % 5)] for i, (x, y) in enumerate(TRUE)]
LEGEND = (196.0, 334.0, 144.0, 78.0)
for step in range(900):  # push circles apart, keep them near their sampling place
    for i in range(len(P)):
        for j in range(i + 1, len(P)):
            dx, dy = P[j][0] - P[i][0], P[j][1] - P[i][1]
            d = math.hypot(dx, dy) or 0.01
            gap = 2 * R + 1.2
            if d < gap:
                s = 0.25 * (gap - d) / d
                P[i][0] -= dx * s
                P[i][1] -= dy * s
                P[j][0] += dx * s
                P[j][1] += dy * s
    if step < 600:
        for p, t in zip(P, TRUE):
            p[0] += 0.02 * (t[0] - p[0])
            p[1] += 0.02 * (t[1] - p[1])
    for p in P:
        p[0] = min(max(p[0], R + 2), k.FULL - R - 2)
        p[1] = min(max(p[1], MY + R), MY + (LAT1 - LAT0) * KY - R)


def pie(x, y, shares, outline_dash):
    c.circle(x, y, R, fill=NONE)
    a = 0.0
    for share, fill in shares:
        if share <= 0.001:
            continue
        b = a + 2 * math.pi * share
        p0 = (x + R * math.sin(a), y - R * math.cos(a))
        p1 = (x + R * math.sin(b), y - R * math.cos(b))
        c.path(f"M{k.num(x)} {k.num(y)} L{k.num(p0[0])} {k.num(p0[1])} A{R} {R} 0 {int(share > 0.5)} 1 "
               f"{k.num(p1[0])} {k.num(p1[1])} Z", stroke=k.WHITE, width=0.4, fill=fill)
        a = b
    c.circle(x, y, R, stroke=k.INK, width=0.6, stroke_dasharray=outline_dash)


with c.group("samples"):
    with c.group("leaders"):
        for (x, y), (tx, ty) in zip(P, TRUE):
            if math.hypot(x - tx, y - ty) > 3.5:
                c.leader([(x, y), (tx, ty)], stroke=k.INK)
    for s, (x, y) in zip(SAMPLES, P):
        shares = [(sum(float(s[n] or 0) for n in cols), fill) for _, cols, fill in FILLS]
        assert sum(v for v, _ in shares) <= 1.001
        with c.group("sample"):
            pie(x, y, shares, None if s["typed_all_regions"] == "1" else "1.8 1.4")
with c.group("key"):
    x, y = LEGEND[0], LEGEND[1]
    c.rect(x, y, LEGEND[2], LEGEND[3], fill=k.WHITE)
    entries = [(n, f) for n, _, f in FILLS] + [("none of the five", NONE)]
    for i, (name, fill) in enumerate(entries):
        yy = y + 6 + 12 * i
        c.rect(x + 4, yy - 4, 9, 9, fill=fill, stroke=k.INK, width=0.5)
        c.text(x + 18, yy + 3.5, name, size=k.FS_SMALL)
    yy = y + 6 + 12 * len(entries)
    c.circle(x + 8.5, yy + 0.5, 4.8, fill=NONE, stroke=k.INK, width=0.7, stroke_dasharray="1.8 1.4")
    c.text(x + 18, yy + 3.5, "only some variants tested", size=k.FS_SMALL)
for s, (x, y), t in zip(SAMPLES, P, TRUE):
    print(f"{s['country']:20} {s['population']:35} moved {math.hypot(x - t[0], y - t[1]):5.1f}")
c.save("assets/svg/ch07-lactase.svg")
