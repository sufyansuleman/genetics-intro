"""Figure 1.3: structural formulas of the A-T and G-C pairs, the DNA ladder and the double helix.

Ring atoms follow PubChem (CID 190 adenine, 135398634 guanine, 1135 thymine, 597 cytosine). The pairing
partners and two or three hydrogen bonds were checked against the crystal structure PDB 1BNA.
"""
import math

import kit

BOND = 16.0  # pt per ring bond (about 0.138 nm)
PUR, PYR = kit.tint(kit.BLUE, 0.68), kit.tint(kit.BLUE, 0.87)
DONORS = {"AT": {"N6": "pu", "N3": "py"}, "GC": {"N4": "py", "N1": "pu", "N2": "pu"}}


def toward(p, q, d):
    u = math.dist(p, q)
    return (p[0] + (q[0] - p[0]) / u * d, p[1] + (q[1] - p[1]) / u * d)


def add_hydrogens(pair, pu, py):
    """Place each donor hydrogen on the line to its acceptor; amino groups get their second H."""
    bonds = []
    for a, b in kit.HBONDS[pair]:
        donor_is_pu = DONORS[pair].get(a) == "pu"
        d_mol, d, a_mol, acc = (pu, a, py, b) if donor_is_pu else (py, b, pu, a)
        n, t = d_mol[0][d][0], a_mol[0][acc][0]
        h = toward(n, t, 0.8)
        ring_h = {"N1": "H1", "N3": "H3"}.get(d)
        name = ring_h or "Ha" + d
        d_mol[0][name] = (h, "H")
        if not ring_h:
            d_mol[1].append((d, name, 1, None))
            carbon = next(x for x, y, *_ in d_mol[1] if y == d)
            cx, cy = d_mol[0][carbon][0]
            # second H opposite the sum of the other two bonds
            u1, u2 = toward((0, 0), (cx - n[0], cy - n[1]), 1), toward((0, 0), (h[0] - n[0], h[1] - n[1]), 1)
            far = (n[0] - (u1[0] + u2[0]), n[1] - (u1[1] + u2[1]))
            d_mol[0]["Hb" + d] = (toward(n, far, 0.8), "H")
            d_mol[1].append((d, "Hb" + d, 1, None))
        bonds.append((h, t))
    return bonds


def sugar_stub(c, x, y, side):
    """Deoxyribose and phosphate hanging from C1' at (x, y); side -1 left, +1 right."""
    r = 8.0
    cx, cy = x + side * 0.55 * r, y + 0.84 * r
    base = math.atan2(y - cy, x - cx)
    p = [(cx + r * math.cos(base + k * 2 * math.pi / 5), cy + r * math.sin(base + k * 2 * math.pi / 5))
         for k in range(5)]
    px, py_ = cx + side * 15, cy + 4
    with c.group("sugar-phosphate"):
        c.line(cx + side * 5, cy + 1, px, py_, width=kit.LW_THIN)
        c.path(kit.pts(p, True), fill=kit.LIGHTGRAY, width=kit.LW)
        c.circle(px, py_, 5.2, fill=kit.WHITE, stroke=kit.INK, width=kit.LW)
        c.text(px, py_ + 2.9, "P", size=kit.FS_SMALL, anchor="middle")
    return (cx, cy), (px, py_)


def formula(c, pair, names, ox, oy):
    pu, py = kit.base_pair(pair)
    hb = add_hydrogens(pair, pu, py)
    xy = lambda p: (ox + p[0] * BOND, oy - p[1] * BOND)
    with c.group(f"pair-{pair}"):
        with c.group("purine"):
            a = kit.draw_base(c, pu, ox, oy, BOND, PUR)
        with c.group("pyrimidine"):
            b = kit.draw_base(c, py, ox, oy, BOND, PYR)
        with c.group("hydrogen-bonds"):
            for h, t in hb:
                p, q = xy(h), xy(t)
                c.line(*toward(p, q, 5), *toward(q, p, 5.5), stroke=kit.INK, width=1.0, stroke_dasharray="2 2")
        stubs = [sugar_stub(c, *a["R"], -1), sugar_stub(c, *b["R"], 1)]
    for mol, name in ((a, names[0]), (b, names[1])):
        ring = [mol[k] for k in ("N1", "C2", "N3", "C4", "C5", "C6")]
        xs = [p[0] for p in ring]
        c.text(sum(xs) / 6 - (8 if mol is a else 0), 11, name, size=kit.FS_LARGE, anchor="middle")
    return a, b, stubs


def panel_a(c):
    c.panel(2, 11, "a")
    with c.group("panel-a"):
        out = []
        for pair, names, ox in (("AT", ("adenine (A)", "thymine (T)"), 108),
                                ("GC", ("guanine (G)", "cytosine (C)"), 320)):
            a, b, stubs = formula(c, pair, names, ox, 79)
            out.append(stubs)
            y = 128
            c.bracket(a["R"][0], y, b["R"][0], y)
            for px, py_ in (a["R"], b["R"]):
                c.line(px, py_ + 2, px, y - 4, stroke=kit.MIDGRAY, width=kit.LW_THIN, stroke_dasharray="1.5 2")
            c.text(ox, y + 10, "equal width", size=kit.FS_SMALL, anchor="middle", fill=kit.GRAY)
        # one label for each part of the stubs
        (s, p), _ = out[0]
        c.leader([(s[0] + 13, s[1] + 17), (s[0] + 2, s[1] + 2)])
        c.text(s[0] + 15, s[1] + 20, "sugar", size=kit.FS_SMALL)
        c.text(p[0] - 3, p[1] + 16, "phosphate", size=kit.FS_SMALL, anchor="middle")
        # key to the shading
        for x, fill, text in ((178, PUR, "purine"), (222, PYR, "pyrimidine")):
            c.rect(x, 135, 8, 8, fill=fill, stroke=kit.shade(kit.BLUE, 0.2), width=kit.LW_THIN)
            c.text(x + 11, 142, text, size=kit.FS_SMALL)


def panel_b(c):
    c.panel(2, 160, "b")
    x, y, pitch, w = 68.0, 166.0, 19.6, 106
    rows = kit.dna_ladder(c, x, y, "AGTCAG", pitch=pitch, width=w, letter_size=kit.FS)
    cy, xl = rows[-1], x + 7.6
    box = xl + 8.6 + (w - 2 * 16.2 - 9) * 0.58 + 2.5
    with c.group("nucleotide-outline"):
        top = cy - pitch / 2 - 6.5
        c.path(kit.pts([(xl - 14, top), (xl - 2, top), (xl + 8, cy - 8.6), (box, cy - 8.6), (box, cy + 8.6),
                        (xl - 14, cy + 8.6)], True), stroke=kit.ORANGE, width=1.2, stroke_linejoin="round")
    c.text(2, cy - 27, "nucleotide", size=kit.FS, fill=kit.shade(kit.ORANGE, 0.1), weight="bold")
    c.leader([(36, cy - 24), (xl - 14, top + 2)], dot=False, stroke=kit.ORANGE)
    for text, ly, path in (("phosphate", cy - 11, [(46, cy - 11), (xl - 11, cy - pitch / 2)]),
                           ("sugar", cy + 1, [(29, cy + 1), (xl - 2, cy + 1)])):
        c.text(2, ly + 3, text, size=kit.FS)
        c.leader(path)
    c.text(xl + 46, cy + 22, "base", size=kit.FS)
    c.leader([(xl + 44, cy + 19), (xl + 34, cy + 5)])


def panel_c(c):
    c.panel(203, 160, "c")
    cx, top, length, radius, pitch = 318.0, 164.0, 122.0, 27.0, 100.0
    bottom = top + length
    kit.dna_helix(c, cx, top, length, radius, pitch, tube=7.0)
    y = lambda s: bottom - s
    for name, ang in (("major groove", 110), ("minor groove", 290)):
        s = ang / 360 * pitch
        c.text(217, y(s) + 3, name, size=kit.FS)
        c.leader([(273, y(s)), (cx - 4, y(s))])
    # one turn
    xr = cx + radius + 10
    y0, y1 = y(12), y(12 + pitch)
    c.bracket(xr, y0, xr, y1)
    for yy in (y0, y1):
        c.line(cx + radius * 0.75, yy, xr - 4, yy, stroke=kit.MIDGRAY, width=kit.LW_THIN, stroke_dasharray="1.5 2")
    c.lines(xr + 6, (y0 + y1) / 2 - 7, ["3.4 nm", "one turn,", "10 base pairs"], size=kit.FS)
    # step between neighboring pairs
    step = pitch / 10
    s0 = step * 10.5
    ya, yb = y(s0), y(s0 + step)
    xs = xr + 24
    c.bracket(xs, ya, xs, yb, tick=2.5)
    for yy, s in ((ya, s0), (yb, s0 + step)):
        right = max(radius * math.sin(2 * math.pi * s / pitch), radius * math.sin(2 * math.pi * s / pitch + math.radians(140)))
        c.line(cx + right + 5, yy, xs - 3, yy, stroke=kit.MIDGRAY, width=kit.LW_THIN, stroke_dasharray="1.5 2")
    c.text(xs + 6, (ya + yb) / 2 + 3, "0.34 nm", size=kit.FS)
    # width
    yw = bottom + 9
    c.bracket(cx - radius - 3.5, yw, cx + radius + 3.5, yw, tick=2.5)
    c.text(cx + radius + 9, yw + 1.5, "2 nm", size=kit.FS)


def main():
    c = kit.Canvas(kit.FULL, 10.6 * kit.CM)
    panel_a(c)
    panel_b(c)
    panel_c(c)
    c.save("assets/svg/ch01-base-pairing.svg")


if __name__ == "__main__":
    main()
