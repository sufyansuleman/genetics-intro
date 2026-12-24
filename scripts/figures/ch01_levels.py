"""Figure 1.1: one zoom from a lymphocyte to a single base pair, with a logarithmic length scale."""
import math

import kit

NUC_PT_UM = 24.0  # panel b, pt per micrometer
C_PT_NM = 2.0  # panel c
D_PT_NM = 20.0  # panel d
E_PT_NM = 80.0  # panel e
VIEW = "#F6F6F6"


def cone(c, source, target, shaded=True):
    """Gray wedge from two points on the source to two points on the target."""
    (a, b), (p, q) = source, target
    if shaded:
        c.path(kit.pts([a, p, q, b], True), stroke="none", fill="#BDBDBD", fill_opacity=0.22)
    c.line(*a, *p, stroke=kit.MIDGRAY, width=kit.LW_THIN)
    c.line(*b, *q, stroke=kit.MIDGRAY, width=kit.LW_THIN)


def view(c, x, y, w, h):
    c.rect(x, y, w, h, fill=VIEW, stroke=kit.LIGHTGRAY, width=kit.LW_THIN, rx=8)


def thread(rng, cx, cy, rmax, start, steps, step=1.5, rmin=0.0):
    """A chromatin thread: a smooth looping walk that is steered back inside its region."""
    (x, y), h, bend = start, rng.uniform(0, 2 * math.pi), rng.uniform(-0.4, 0.4)
    out = [(x, y)]
    for _ in range(steps):
        bend = max(-0.62, min(0.62, 0.86 * bend + rng.uniform(-0.24, 0.24)))
        d = math.hypot(x - cx, y - cy)
        inward = math.atan2(cy - y, cx - x)
        goal = inward if d > rmax * 0.86 else inward + math.pi if d < rmin * 1.1 else None
        if goal is not None:
            off = math.atan2(math.sin(goal - h), math.cos(goal - h))
            bend = max(-0.62, min(0.62, off * 0.6))
        h += bend
        x, y = x + step * math.cos(h), y + step * math.sin(h)
        out.append((x, y))
    return out


def rim_thread(rng, cx, cy, r0, r1, a0, sweep, n=70):
    """A wavy chromatin thread that lies along the nuclear rim, between radii r0 and r1."""
    waves = [(rng.uniform(1.2, 5), rng.uniform(0, 6.3), rng.uniform(0.5, 1)) for _ in range(6)]
    f = lambda u, k: sum(w * math.sin(2 * math.pi * q * u + s) for q, s, w in waves[k:k + 3]) / 2.0
    out = []
    for i in range(n):
        u = i / (n - 1)
        rr = (r0 + r1) / 2 + max(-1, min(1, f(u, 0))) * (r1 - r0) / 2
        a = a0 + sweep * u + 0.09 * f(u, 3)
        out.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    return out


def panel_a(c):
    x, y, r = 66.0, 82.0, 59.5  # 7 um across at 17 pt per um
    mitos = [(135, 0.76, 45), (168, 0.77, 82), (101, 0.77, 8), (205, 0.79, -55), (62, 0.8, -28)]
    nx, ny, nr = kit.cell(c, x, y, r, nucleus=0.72, shift=(0.13, -0.13), mitochondria=mitos)
    with c.group("nuclear-chromatin"):
        rnd = kit.rng(4)
        for i in range(22):
            c.path(kit.smooth(rim_thread(rnd, nx, ny, nr * 0.66, nr * 0.94, 2 * math.pi * i / 22, 0.75)),
                   stroke=kit.tint(kit.BLUE, 0.45), width=0.7, stroke_linecap="round")
    c.text(nx, ny + 3, "nucleus", size=kit.FS, anchor="middle")
    mx, my = x + r * 0.76 * math.cos(math.radians(135)), y + r * 0.76 * math.sin(math.radians(135))
    c.text(2, 154, "mitochondrion", size=kit.FS)
    c.leader([(20, 146), (mx - 4, my + 2)])
    dx, dy = x + r * 0.77 * math.cos(math.radians(101)), y + r * 0.77 * math.sin(math.radians(101))
    c.text(48, 166, "mitochondrial DNA", size=kit.FS)
    c.leader([(dx + 8, 156), (dx + 1.8, dy + 0.5)])
    c.scalebar(104, 138, 2 * 17.0, "2 µm")
    return nx, ny, nr


def panel_b(c, src):
    nx, ny, nr = src
    x, y, r = 210.0, 82.0, 60.0  # 5 um across
    on = lambda cx, cy, rr, deg: (cx + rr * math.cos(math.radians(deg)), cy - rr * math.sin(math.radians(deg)))
    cone(c, [on(nx, ny, nr, 45), on(nx, ny, nr, -45)], [on(x, y, r, 122), on(x, y, r, -122)])
    rnd = kit.rng(11)
    with c.group("nucleus"):
        c.circle(x, y, r, fill=kit.tint(kit.BLUE, 0.93), stroke=kit.shade(kit.BLUE, 0.2), width=1.1)
        c.circle(x, y, r - 3, stroke=kit.shade(kit.BLUE, 0.1), width=0.6)
        for a in (20, 75, 128, 196, 250, 318):  # nuclear pores
            px, py = x + (r - 1.5) * math.cos(math.radians(a)), y + (r - 1.5) * math.sin(math.radians(a))
            c.circle(px, py, 2.3, fill=kit.WHITE, stroke=kit.shade(kit.BLUE, 0.2), width=0.6)
        tx, ty, tr = x + 13, y - 8, 23  # territory of one chromosome
        with c.group("chromatin-other"):
            for i in range(34):  # dense at the rim
                c.path(kit.smooth(rim_thread(rnd, x, y, r * 0.74, r - 5, 2 * math.pi * i / 34, 0.7)),
                       stroke="#8F8F8F", width=0.7, stroke_linecap="round")
            for sx, sy in ((-22, -14), (-14, 20), (16, 26), (-30, 6), (2, -32), (26, 16)):  # open center
                c.path(kit.smooth(thread(rnd, x + sx, y + sy, 12, (x + sx, y + sy), 70, 1.5)),
                       stroke=kit.MIDGRAY, width=0.7, stroke_linecap="round")
        with c.group("chromatin-one-chromosome"):
            walk = thread(rnd, tx, ty, tr - 3, (tx - 8, ty + 4), 300, 1.6)
            c.path(kit.smooth(walk), stroke=kit.BLUE, width=1.0, stroke_linecap="round")
    c.text(x + 10, 154, "one chromosome", size=kit.FS)
    c.scalebar(x - 62, 148, NUC_PT_UM, "1 µm")
    low = max(walk, key=lambda q: q[1])
    c.leader([(x + 28, 146), low])
    return max(walk, key=lambda q: q[0] - q[1])  # point enlarged in panel c


def panel_c(c, src):
    vx, vy, vw, vh = 292.0, 14.0, 130.0, 140.0
    s = 5.0
    box = src
    cone(c, [(box[0], box[1] - s), (box[0], box[1] + s)], [(vx, vy + 3), (vx, vy + vh - 3)])
    c.rect(box[0] - s, box[1] - s, 2 * s, 2 * s, stroke=kit.INK, width=kit.LW)
    view(c, vx, vy, vw, vh)
    r = 11
    h = r * 0.62
    turns = [8, -6, 42, 112, 178, 196, 128, 14]  # direction of each nucleosome, degrees
    gaps = [11, 13, 12, 11, 17, 11, 14]  # linker lengths, irregular on purpose
    unit = lambda deg: (math.cos(math.radians(deg)), math.sin(math.radians(deg)))

    def rot(x, y, deg, px, py):
        ca, sa = unit(deg)
        return (x + px * ca - py * sa, y + px * sa + py * ca)

    nuc, ends = [], []
    x, y = 316.0, 40.0
    for i, a in enumerate(turns):
        if i:
            u = unit((turns[i - 1] + a) / 2 - 8)
            entry = (ends[-1][1][0] + u[0] * gaps[i - 1], ends[-1][1][1] + u[1] * gaps[i - 1])
            back = rot(0, 0, a, -r, h * 0.75)
            x, y = entry[0] - back[0], entry[1] - back[1]
        nuc.append((x, y, a))
        ends.append((rot(x, y, a, -r, h * 0.75), rot(x, y, a, r, -h * 0.65)))
    dna = r * 0.36
    with c.group("linker-dna"):
        fmt = lambda *q: "M{} {} C{} {} {} {} {} {}".format(*(kit.num(v) for p in q for v in p))
        e0, t0 = ends[0][0], unit(turns[0] + 24)
        segs = [fmt((vx + 4, 30), (vx + 10, 33), (e0[0] - t0[0] * 8, e0[1] - t0[1] * 8), e0)]
        for i in range(len(nuc) - 1):
            a, b = ends[i][1], ends[i + 1][0]
            t, s = unit(turns[i] - 24), unit(turns[i + 1] + 24)
            k = math.dist(a, b) * 0.42
            segs.append(fmt(a, (a[0] + t[0] * k, a[1] + t[1] * k), (b[0] - s[0] * k, b[1] - s[1] * k), b))
        e1, t1 = ends[-1][1], unit(turns[-1] - 24)
        tail = (vx + vw - 18, vy + vh - 12)
        segs.append(fmt(e1, (e1[0] + t1[0] * 14, e1[1] + t1[1] * 14), (tail[0] - 16, tail[1] - 8), tail))
        for d in segs:
            c.path(d, stroke=kit.shade(kit.BLUE, 0.4), width=dna + 0.8)
            c.path(d, stroke=kit.BLUE, width=dna)
    print("nucleosomes:", [(round(x), round(y)) for x, y, _ in nuc])
    for x, y, a in nuc:
        kit.nucleosome(c, x, y, r, a)
    c.text(294, 70, "nucleosome", size=kit.FS)
    c.leader([(312, 61), (316, 50)])
    c.text(391, 108, "linker", size=kit.FS)
    c.text(391, 118, "DNA", size=kit.FS)
    lx, ly = (ends[3][1][0] + ends[4][0][0]) / 2 + 3, (ends[3][1][1] + ends[4][0][1]) / 2 + 2
    c.leader([(396, 99), (lx, ly)])
    c.scalebar(vx + 12, vy + vh - 14, 20 * C_PT_NM, "20 nm")
    # the piece of linker DNA that panel d enlarges
    a, b = ends[-1][1], (404, 140)
    return (vx + vw - 22, vy + vh - 12)


def panel_d(c, src):
    bx, by = src
    vx, vy, vw, vh = 214.0, 196.0, 208.0, 104.0
    x0, ym = 227.0, 238.0
    length, pitch, radius, tube = 182.0, 3.4 * D_PT_NM, 16.5, 7.0
    cone(c, [(bx - 6, by), (bx + 6, by)], [(vx + 8, vy), (vx + vw - 8, vy)])
    c.rect(bx - 6, by - 5, 12, 10, stroke=kit.INK, width=kit.LW)
    view(c, vx, vy, vw, vh)
    kit.dna_helix(c, x0, ym, length, radius, pitch, horizontal=True, tube=tube)
    xa, xb = x0 + 56, x0 + 56 + pitch
    c.bracket(xa, ym + 30, xb, ym + 30)
    c.text((xa + xb) / 2, ym + 42, "3.4 nm, one turn", size=kit.FS, anchor="middle")
    c.scalebar(vx + vw - 52, ym + 45, 2 * D_PT_NM, "2 nm")
    c.text(x0 + length / 2, vy + 13, "double helix, 2 nm wide", size=kit.FS, anchor="middle")
    return (x0 + 2.5 * pitch / 10 + pitch / 10, ym)  # one base pair near the left end


def panel_e(c, src):
    px, py = src
    vx, vy, vw, vh = 4.0, 182.0, 180.0, 141.0
    cone(c, [(px, py - 20), (px, py + 20)], [(vx + vw, vy + 6), (vx + vw, vy + vh - 6)], shaded=False)
    c.rect(px - 3.5, py - 20, 7, 40, stroke=kit.INK, width=kit.LW)
    view(c, vx, vy, vw, vh)
    pur, pyr = kit.tint(kit.BLUE, 0.6), kit.tint(kit.BLUE, 0.83)
    bond = kit.BOND_NM * E_PT_NM
    pu, pym = kit.base_pair("AT")
    ox, oy = 78.0, 241.0
    at = lambda mol, n: (ox + mol[0][n][0][0] * bond, oy - mol[0][n][0][1] * bond)
    edge = kit.shade(kit.BLUE, 0.3)
    with c.group("base-pair-face-view"):
        for a, b in kit.HBONDS["AT"]:
            p, q = at(pu, a), at(pym, b)
            c.line(*p, *q, width=0.9, stroke_dasharray="1.8 1.6")
            for end in (p, q):
                c.circle(*end, 1.6, fill=edge)
        for mol, fill, extra in ((pu, pur, ("C6", "N6")), (pym, pyr, ("C4", "O4"))):
            c.line(*at(mol, extra[0]), *at(mol, extra[1]), stroke=edge, width=kit.LW)
            for ring in mol[2]:
                c.path(kit.pts([at(mol, n) for n in ring], True), stroke=edge, fill=fill, stroke_linejoin="round")
        for mol, name, side in ((pu, "A", -1), (pym, "T", 1)):
            ring = [at(mol, n) for n in ("N1", "C2", "N3", "C4", "C5", "C6")]
            c.text(sum(p[0] for p in ring) / 6, sum(p[1] for p in ring) / 6 + 3.2, name, size=kit.FS_LARGE,
                   anchor="middle", weight="bold")
            r_ = at(mol, "R")
            n_ = at(mol, "N9" if side < 0 else "N1")
            sx, sy = r_[0] + side * 3, r_[1] + 4
            c.line(*n_, sx, sy, width=kit.LW)
            c.circle(sx, sy, 5, fill=kit.LIGHTGRAY, stroke=kit.INK, width=kit.LW)
    c.text(ox + 8, 195, "base pair, face on", size=kit.FS, anchor="middle")
    # two neighboring pairs seen from the side
    left, width = 36.0, 84.0
    ys = (278.0, 278.0 + 0.34 * E_PT_NM)
    with c.group("base-pairs-side-view"):
        for xx in (left - 3, left + width + 3):
            c.line(xx, ys[0] - 7, xx, ys[1] + 7, stroke=kit.MIDGRAY, width=3)
        for yy in ys:
            c.rect(left, yy - 3.5, width * 0.58, 7, fill=pur, stroke=edge, width=kit.LW)
            c.rect(left + width * 0.58, yy - 3.5, width * 0.42, 7, fill=pyr, stroke=edge, width=kit.LW)
            for xx in (left - 3, left + width + 3):
                c.circle(xx, yy, 4, fill=kit.LIGHTGRAY, stroke=kit.INK, width=kit.LW)
    c.text(ox, 265, "two pairs, side on", size=kit.FS, anchor="middle")
    xr = left + width + 14
    c.bracket(xr, ys[0], xr, ys[1])
    c.text(xr + 6, sum(ys) / 2 + 3, "0.34 nm", size=kit.FS)
    c.scalebar(136, 238, 0.5 * E_PT_NM, "0.5 nm")


def scale_axis(c):
    x0, step, y = 24.0, 34.0, 368.0
    pos = lambda metres: x0 + (1 - math.log10(metres)) * step
    with c.group("log-scale"):
        c.line(pos(10), y, pos(1e-10), y, stroke=kit.GRAY, width=kit.LW)
        names = ["10 m", "1 m", "10 cm", "1 cm", "1 mm", "100 µm", "10 µm", "1 µm", "100 nm", "10 nm", "1 nm", "0.1 nm"]
        for i, name in enumerate(names):
            xx = x0 + i * step
            c.line(xx, y, xx, y + 4, stroke=kit.GRAY, width=kit.LW)
            c.text(xx, y + 14, name, size=kit.FS_SMALL, anchor="middle", fill=kit.GRAY)
        c.text(kit.FULL / 2, y + 26, "length (each step is 10 times shorter)", size=kit.FS_SMALL,
               anchor="middle", fill=kit.GRAY)
    marks = [(2.1, ["DNA of one cell,", "unrolled, 2.1 m"], 45), (0.085, ["DNA of chromosome 1,", "unrolled, 8.5 cm"], 128),
             (7e-6, ["cell", "7 µm"], None), (11e-9, ["nucleosome", "11 nm"], 291),
             (2e-9, ["double helix", "2 nm"], 346), (0.34e-9, ["base-pair step", "0.34 nm"], 399)]
    with c.group("log-scale-objects"):
        for value, rows, lx in marks:
            xx = pos(value)
            lx = lx or xx
            c.lines(lx, 339, rows, size=kit.FS_SMALL, anchor="middle")
            c.path(kit.pts([(lx, 352), (lx, 356), (xx, 362), (xx, y)]), stroke=kit.GRAY, width=kit.LW_THIN)
            c.circle(xx, y, 2.4, fill=kit.BLUE)


def main():
    c = kit.Canvas(kit.FULL, 14 * kit.CM)
    nucleus = panel_a(c)
    territory = panel_b(c, nucleus)
    linker = panel_c(c, territory)
    pair = panel_d(c, linker)
    panel_e(c, pair)
    scale_axis(c)
    for x, y, letter in ((2, 11, "a"), (140, 11, "b"), (281, 11, "c"), (202, 192, "d"), (8, 196, "e")):
        c.panel(x, y, letter)
    c.save("assets/svg/ch01-levels.svg")


if __name__ == "__main__":
    main()
