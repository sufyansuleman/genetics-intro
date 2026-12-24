"""Figure 6.3: a, chromosomes shared by the two kinds of twins (schematic); b, c, height in eight countries.

b and c: Silventoinen et al. (2003), Twin Research 6:399, Table 3 (correlations) and Table 4 (ACE model,
variance of men's height in cm2); values typed in below from the published PDF, read 2026-12-24.
"""
import ch06_common as h
import kit as k

COUNTRIES = ["Australia", "Denmark", "Finland", "Italy", "Netherlands", "Norway", "Sweden", "UK"]
R = {("men", "identical"): [0.87, 0.89, 0.92, 0.94, 0.89, 0.87, 0.89, None],
     ("men", "non-identical"): [0.42, 0.47, 0.53, 0.57, 0.47, 0.49, 0.56, None],
     ("women", "identical"): [0.84, 0.89, 0.87, 0.94, 0.90, 0.89, 0.89, 0.88],
     ("women", "non-identical"): [0.49, 0.55, 0.53, 0.49, 0.49, 0.49, 0.49, 0.56]}
# men: genetic, shared environment, individual environment
VAR = [(40.26, 0.00, 6.30), (37.20, 1.90, 5.00), (34.28, 6.98, 3.77), (37.48, 12.90, 3.29),
       (38.71, 5.49, 5.66), (33.32, 4.47, 5.47), (29.80, 4.10, 5.00)]


def export():
    rows = [[country, sex, kind, R[sex, kind][i]] for i, country in enumerate(COUNTRIES)
            for sex, kind in R if R[sex, kind][i] is not None]
    note = ["Silventoinen et al. 2003, Twin Research 6:399, Tables 3 and 4"]
    h.write("ch06-twin-correlations.csv", note, ["country", "sex", "twins", "correlation"], rows)
    h.write("ch06-twin-variances.csv", note, ["country", "genetic_cm2", "shared_cm2", "individual_cm2"],
            [[c, *(f"{v:.2f}" for v in row)] for c, row in zip(COUNTRIES, VAR)])


# ------------------------------------------------------------- a: chromosomes
W, TOP, LEN, CEN = 8.5, 40.0, 70.0, 27.0
SHADES = {"mother": (k.tint(k.BLUE, 0.15), k.tint(k.BLUE, 0.72)), "father": (k.AMBER, k.tint(k.AMBER, 0.68))}


def segments(start, cuts):
    """(from, to, copy) along the chromosome (0 to 1) for a strand that changes copy at each cut."""
    edges = [0.0, *cuts, 1.0]
    return [(a, b, (start + i) % 2) for i, (a, b) in enumerate(zip(edges, edges[1:]))]


def shared(s, t):
    """Stretches where two mosaics carry the same copy, and their total share."""
    cuts = sorted({v for seg in s + t for v in seg[:2]})
    out = []
    for a, b in zip(cuts, cuts[1:]):
        mid = (a + b) / 2
        if next(c for lo, hi, c in s if lo <= mid < hi) == next(c for lo, hi, c in t if lo <= mid < hi):
            if out and abs(out[-1][1] - a) < 1e-9:
                out[-1][1] = b
            else:
                out.append([a, b])
    return out, sum(b - a for a, b in out)


def mosaic(c, x, parent, segs):
    d = k.chromosome_outline(x, TOP, W, LEN, CEN)
    with c.group(f"chromosome-{parent}"):
        with c.group(clip_path=c.clip(d)):
            for a, b, copy in segs:
                c.rect(x - W / 2, TOP + a * LEN, W, (b - a) * LEN, fill=SHADES[parent][copy])
            if parent == "father":
                c.rect(x - W / 2, TOP, W, LEN, fill=c.hatch(k.shade(k.AMBER, 0.4), 45, 2.6, 0.3))
        c.path(d, stroke=k.shade(k.BLUE if parent == "mother" else k.AMBER, 0.25), width=k.LW)


# twins: (mother's mosaic, father's mosaic) for each twin
IDENTICAL = (segments(0, [0.62]), segments(1, [0.24, 0.80]))
TWIN1 = (segments(0, [0.62]), segments(1, [0.24, 0.80]))
TWIN2 = (segments(0, [0.20]), segments(0, [0.50]))


def pairs(c, x0, twins, title):
    """Mother's chromosomes of both twins side by side, then the father's, with shared stretches in gray."""
    c.text(x0 + 72, 24, title, anchor="middle", size=k.FS_LARGE)
    total = 0.0
    for j, parent in enumerate(("mother", "father")):
        xa = x0 + 10 + 82 * j
        a, b = twins[0][j], twins[1][j]
        same, share = shared(a, b)
        total += share / 2
        with c.group(f"{parent}-copies"):
            mosaic(c, xa, parent, a)
            mosaic(c, xa + 40, parent, b)
            with c.group("shared-stretches"):
                for lo, hi in same:
                    c.rect(xa + 17, TOP + lo * LEN, 6, (hi - lo) * LEN, fill=k.MIDGRAY, stroke=k.GRAY, width=k.LW_THIN)
        for i, x in enumerate((xa, xa + 40)):
            c.text(x, TOP + LEN + 11, f"twin {i + 1}", size=k.FS_SMALL, anchor="middle")
        c.text(xa + 20, TOP + LEN + 23, f"from the {parent}", size=k.FS_SMALL, anchor="middle")
    return total


def panel_a(c):
    c.panel(3, 11, "a")
    s1 = pairs(c, 34.0, (IDENTICAL, IDENTICAL), "identical twins")
    s2 = pairs(c, 236.0, (TWIN1, TWIN2), "non-identical twins")
    assert s1 == 1 and 0.45 < s2 <= 0.53, (s1, s2)
    c.line(213, 30, 213, 130, stroke=k.LIGHTGRAY, width=k.LW_THIN)
    c.rect(156, 140, 6, 9, fill=k.MIDGRAY, stroke=k.GRAY, width=k.LW_THIN)
    c.text(167, 147.5, "same stretch in both twins", size=k.FS_SMALL)


# ------------------------------------------------------------- b, c
ROW0, ROWH = 190.0, 13.5


def row(i):
    return ROW0 + ROWH * i


def dots(c, x0, x1, sex):
    px = lambda v: x0 + (x1 - x0) * v
    c.text((x0 + x1) / 2, ROW0 - 13, sex, anchor="middle", size=k.FS_LARGE)
    base = row(len(COUNTRIES) - 1) + 8
    with c.group(f"correlations-{sex}"):
        for i in range(len(COUNTRIES)):
            y = row(i)
            c.line(x0, y, x1, y, stroke=k.PALE, width=k.LW)
            a, b = R[sex, "identical"][i], R[sex, "non-identical"][i]
            if a is None:
                c.rect((x0 + x1) / 2 - 24, y - 5, 48, 10, fill=k.WHITE)
                c.text((x0 + x1) / 2, y + 2.8, "no data", size=k.FS_SMALL, anchor="middle", fill=k.GRAY)
                continue
            c.line(px(b) + 2.9, y, px(a) - 2.9, y, stroke=k.GRAY, width=k.LW)
            c.circle(px(a), y, 2.9, fill=k.INK, stroke=k.INK)
            c.circle(px(b), y, 2.6, fill=k.WHITE, stroke=k.INK, width=1.0)
        h.axes(c, x0, base, x1, base, px, None, xticks=(0, 0.5, 1), xfmt=lambda v: f"{v:g}")
    c.text((x0 + x1) / 2, base + 23, "twin correlation", anchor="middle")


def bars(c, x0, x1):
    top = 60.0
    px = lambda v: x0 + (x1 - x0) * v / top
    c.text((x0 + x1) / 2, ROW0 - 13, "men", anchor="middle", size=k.FS_LARGE)
    base = row(len(COUNTRIES) - 1) + 8
    fills = [k.BLUE, c.hatch(k.shade(k.ORANGE, 0.1), 45, 2.8, 0.55, k.tint(k.ORANGE, 0.7)), k.LIGHTGRAY]
    with c.group("variance-bars"):
        for i, parts in enumerate(VAR):
            x = x0
            for v, fill in zip(parts, fills):
                w = px(v) - x0
                if w > 0:
                    c.rect(x, row(i) - 4.6, w, 9.2, fill=fill, stroke=k.INK, width=k.LW_THIN)
                x += w
        c.text((x0 + x1) / 2, row(7) + 2.8, "no data", size=k.FS_SMALL, anchor="middle", fill=k.GRAY)
        h.axes(c, x0, base, x1, base, px, None, xticks=(0, 20, 40, 60))
    c.text((x0 + x1) / 2, base + 23, "variance of height (cm²)", anchor="middle")
    return fills


def main():
    h.args(None)
    export()
    c = k.Canvas(k.FULL, 12 * k.CM)
    panel_a(c)
    c.panel(3, 164, "b")
    c.panel(285, 164, "c")
    for i, name in enumerate(COUNTRIES):
        c.text(60, row(i) + 2.8, name, anchor="end", size=k.FS_SMALL)
    dots(c, 70, 160, "men")
    dots(c, 182, 272, "women")
    fills = bars(c, 297, 417)
    y = 330.0
    with c.group("legend-b"):
        c.circle(72, y, 2.9, fill=k.INK, stroke=k.INK)
        c.text(79, y + 2.8, "identical", size=k.FS_SMALL)
        c.circle(130, y, 2.6, fill=k.WHITE, stroke=k.INK, width=1.0)
        c.text(137, y + 2.8, "non-identical", size=k.FS_SMALL)
    with c.group("legend-c"):
        for x, name, fill in zip((215, 271, 371), ("genetic", "shared environment", "individual"), fills):
            c.rect(x, y - 4, 10, 8, fill=fill, stroke=k.INK, width=k.LW_THIN)
            c.text(x + 13, y + 2.8, name, size=k.FS_SMALL)
    c.save("assets/svg/ch06-twins.svg")


if __name__ == "__main__":
    main()
