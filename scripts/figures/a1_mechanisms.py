"""Figure A1.3: what one changed gene copy can do, and how strongly genes are constrained.

a to d are schematic (wang2026, naski1996); nothing is to scale. Each shows the two gene copies and the
protein made from them. e: observed / expected loss-of-function variants with the 90% interval, gnomAD v4
API, 24 December 2026. Run with --download to rebuild data/figures/a1-constraint.csv.
"""
import json
import math
import sys
import urllib.request

import ch06_common as h
import kit as k
from ch04_common import rich
from ch08_common import EDGE, arrow

GE = k.shade(k.GREEN, 0.4)
ALPHA1, ALPHA2 = k.GREEN, k.tint(k.GREEN, 0.55)
GENES = [("SCN1A", "dominant"), ("COL1A1", "dominant"), ("HTT", "dominant"), ("FGFR3", "dominant"),
         ("MYH7", "dominant"), ("BRCA1", "dominant"), ("PAH", "recessive"), ("CFTR", "recessive"),
         ("HBB", "recessive")]
FIELDS = ["oe_lof", "oe_lof_lower", "oe_lof_upper", "obs_lof", "exp_lof"]


def download():
    rows = []
    for gene, mode in GENES:
        q = ('{gene(gene_symbol:"%s",reference_genome:GRCh38){gnomad_constraint{%s}}}' % (gene, " ".join(FIELDS)))
        req = urllib.request.Request("https://gnomad.broadinstitute.org/api", json.dumps({"query": q}).encode(),
                                     {"Content-Type": "application/json", "User-Agent": h.AGENT})
        with urllib.request.urlopen(req) as r:
            d = json.load(r)["data"]["gene"]["gnomad_constraint"]
        rows.append([gene, mode] + [round(d[f], 6) for f in FIELDS])
    h.write("a1-constraint.csv",
            ["Loss-of-function constraint, gnomAD v4 API (gnomad.broadinstitute.org/api, GRCh38), 24 December 2026.",
             "oe_lof_lower and oe_lof_upper bound the 90% interval. inheritance = usual inheritance of the disease."],
            ["gene", "inheritance"] + FIELDS, rows)


def mark(c, x, y, w=3.6, hh=15):
    """Orange variant mark with a dark outline."""
    c.rect(x - w / 2, y - hh / 2, w, hh, fill=k.ORANGE, stroke=EDGE, width=0.8)


def copies(c, x, y1, y2, frac):
    """Two gene copies; the second carries the variant at the fraction frac of its length."""
    for i, y in enumerate((y1, y2)):
        with c.group("gene-copy"):
            c.line(x, y, x + 46, y, stroke=k.BLUE, width=1.6)
            for a, b in ((0, 9), (18, 29), (37, 46)):
                c.rect(x + a, y - 4.5, b - a, 9, fill=k.BLUE, stroke=k.shade(k.BLUE, 0.35), width=k.LW_THIN)
            if i:
                mark(c, x + 46 * frac, y)
            c.text(x + 23, y + 17, "changed copy" if i else "normal copy", size=k.FS_SMALL, anchor="middle")


def head(c, x, y, letter, words, gene):
    c.panel(x, y, letter)
    rich(c, x + 12, y, [(words + ", ", False), (gene, True)], size=k.FS_LARGE)


def chain(c, x, y, label, missing=False, r=9.0):
    """A globin chain as a rounded blob; dashed and empty if it is not made."""
    pts = [(x + r * f * math.cos(a), y + r * 0.82 * f * math.sin(a))
           for a, f in ((i * math.pi / 4, 1.12 if i % 2 else 0.92) for i in range(8))]
    d = k.smooth(pts, closed=True)
    if missing:
        c.path(d, stroke=k.GRAY, width=k.LW, fill=k.WHITE, stroke_dasharray="2.2 1.6")
    else:
        c.path(d, stroke=GE, width=k.LW, fill=ALPHA2 if label == "α" else k.tint(k.GREEN, 0.2))
    c.text(x, y + 3, label, size=k.FS, anchor="middle", fill=k.GRAY if missing else k.INK)


def panel_a(c, x, y):
    head(c, x + 2, y + 11, "a", "Loss of function", "HBB")
    y1, y2 = y + 42, y + 86
    copies(c, x + 10, y1, y2, 0.5)
    arrow(c, [(x + 61, y1), (x + 76, y1)])
    arrow(c, [(x + 61, y2), (x + 76, y2)])
    with c.group("beta-chains"):
        for dx in (89, 110):
            chain(c, x + dx, y1, "β")
            chain(c, x + dx, y2, "β", missing=True)
        c.text(x + 99.5, y2 + 20, "no β chains", size=k.FS_SMALL, anchor="middle")
    arrow(c, [(x + 123, y1 + 4), (x + 143, y1 + 14)])
    with c.group("hemoglobin"):
        cx, cy = x + 170, y + 62
        for dx, dy, s in ((-8.5, -7.5, "α"), (8.5, -7.5, "β"), (-8.5, 7.5, "β"), (8.5, 7.5, "α")):
            chain(c, cx + dx, cy + dy, s, r=9.4)
        c.lines(cx, cy + 27, ["hemoglobin is", "still made"], size=k.FS_SMALL, anchor="middle")
        c.text(cx, cy - 21, "α from other genes", size=k.FS_SMALL, anchor="middle")


def helix(c, x, y, length, kind="normal", amp=3.2, width=2.2, kink=None):
    """Triple helix of two alpha-1 and one alpha-2 chain; kind sets which alpha-1 chains are changed.

    kind: 'normal', 'ghost' (missing) or a tuple (first changed, second changed)."""
    changed = kind if isinstance(kind, tuple) else (False, False)
    bend = any(changed)
    ks = length * 0.55

    def pt(s, phase):
        yy = y + amp * math.sin(2 * math.pi * s / 26 + phase)
        if bend:  # a kink: the helix turns upwards and back at the changed glycine
            d = s - ks
            yy += -0.16 * max(0, 9 - abs(d)) * 3.0 if abs(d) < 9 else 0
        return x + s, yy

    if kind == "ghost":
        c.rect(x, y - amp - 1, length, 2 * amp + 2, fill=k.WHITE, stroke=k.GRAY, width=k.LW_THIN, rx=amp + 1,
               stroke_dasharray="2.2 1.6")
        return
    n = int(length)
    with c.group("triple-helix"):
        for i, color in enumerate((ALPHA1, ALPHA2, ALPHA1)):
            d = k.pts([pt(length * j / n, 2 * math.pi * i / 3) for j in range(n + 1)])
            c.path(d, stroke=GE, width=width + 0.8, stroke_linecap="round", stroke_linejoin="round")
            c.path(d, stroke=color, width=width, stroke_linecap="round", stroke_linejoin="round")
        marks = [i for i, flag in zip((0, 2), changed) if flag]
        for i in marks:
            px, py = pt(ks + (-3 if i == 0 else 3), 2 * math.pi * i / 3)
            c.circle(px, py, 2.6, fill=k.ORANGE, stroke=EDGE, width=0.8)


def alpha1(c, x, y, missing=False):
    """One alpha-1 chain as a wavy line."""
    d = k.pts([(x + s, y + 2.6 * math.sin(2 * math.pi * s / 17)) for s in range(41)])
    if missing:
        c.path(d, stroke=k.GRAY, width=1.0, stroke_dasharray="2.2 1.6")
    else:
        c.path(d, stroke=GE, width=3.0, stroke_linecap="round")
        c.path(d, stroke=ALPHA1, width=2.2, stroke_linecap="round")


def panel_b(c, x, y):
    head(c, x + 2, y + 11, "b", "Haploinsufficiency", "COL1A1")
    y1, y2 = y + 42, y + 86
    copies(c, x + 10, y1, y2, 0.3)
    c.text(x + 33, y2 + 26, "early stop", size=k.FS_SMALL, anchor="middle")
    arrow(c, [(x + 61, y1), (x + 71, y1)])
    arrow(c, [(x + 61, y2), (x + 71, y2)])
    with c.group("alpha1-chains"):
        alpha1(c, x + 75, y1 - 4)
        alpha1(c, x + 75, y1 + 5)
        c.text(x + 95, y1 - 13, "α1 chains", size=k.FS_SMALL, anchor="middle")
        alpha1(c, x + 75, y2, missing=True)
        c.text(x + 95, y2 + 17, "no α1 chains", size=k.FS_SMALL, anchor="middle")
    arrow(c, [(x + 119, y1 + 5), (x + 132, y1 + 13)])
    with c.group("fiber"):
        x0 = x + 136
        for row in range(8):
            helix(c, x0 + (8 if row % 2 else 0), y + 35 + 9.4 * row, 58, "normal" if row % 2 == 0 else "ghost",
                  amp=2.0, width=1.5)
        c.lines(x0 + 33, y + 115, ["bone fiber with half", "the triple helices"], size=k.FS_SMALL,
                anchor="middle")


def receptor(c, x, ym, changed):
    """Receptor: three outer loops, a segment across the membrane and an inner kinase part."""
    with c.group("receptor"):
        c.line(x, ym - 26, x, ym + 22, stroke=GE, width=3.0)
        for i in range(3):
            c.ellipse(x, ym - 30 + 8.6 * i, 5.0, 4.3, fill=k.tint(k.GREEN, 0.35), stroke=GE, width=k.LW)
        c.ellipse(x, ym + 25, 6.5, 8.5, fill=k.GREEN, stroke=GE, width=k.LW)
        if changed:
            mark(c, x, ym, 7.0, 6.0)


def panel_c(c, x, y):
    head(c, x + 2, y + 11, "c", "Gain of function", "FGFR3")
    y1, y2 = y + 45, y + 89
    copies(c, x + 10, y1, y2, 0.7)
    ym = y + 70
    with c.group("membrane"):
        c.rect(x + 68, ym - 6, 140, 12, fill=k.tint(k.AMBER, 0.72))
        for yy in (ym - 6, ym + 6):
            c.line(x + 68, yy, x + 208, yy, stroke=k.shade(k.AMBER, 0.25), width=k.LW)
    receptor(c, x + 85, ym, False)
    receptor(c, x + 143, ym, True)
    receptor(c, x + 156, ym, True)
    with c.group("labels"):
        c.lines(x + 87, y + 116, ["normal,", "not active"], size=k.FS_SMALL, anchor="middle")
        c.lines(x + 182, y + 27, ["no growth", "factor"], size=k.FS_SMALL, anchor="middle")
        c.rect(x + 144, ym - 45, 11, 9, fill=k.WHITE, stroke=k.GRAY, width=k.LW_THIN, rx=4,
               stroke_dasharray="2 1.4")
        c.leader([(x + 163, y + 30), (x + 156, ym - 41)], dot=False)
        arrow(c, [(x + 149.5, ym + 36), (x + 149.5, ym + 49)], width=1.4, head=5)
        c.lines(x + 156, ym + 46, ["signal"], size=k.FS_SMALL)
        c.text(x + 207, ym + 16, "membrane", size=k.FS_SMALL, anchor="end")


def panel_d(c, x, y):
    head(c, x + 2, y + 11, "d", "Dominant negative", "COL1A1")
    y1, y2 = y + 45, y + 89
    copies(c, x + 10, y1, y2, 0.7)
    c.text(x + 33, y2 + 26, "glycine replaced", size=k.FS_SMALL, anchor="middle")
    arrow(c, [(x + 61, y1), (x + 77, y1 + 14)])
    arrow(c, [(x + 61, y2), (x + 77, y2 - 14)])
    for i, kind in enumerate(("normal", (True, False), (False, True), (True, True))):
        yy = y + 37 + 22 * i
        helix(c, x + 82, yy, 80, kind)
        c.text(x + 168, yy + 3, "normal" if kind == "normal" else "kinked", size=k.FS_SMALL,
               weight="bold" if kind == "normal" else None)
    with c.group("chain-key"):
        for dx, color, s in ((88, ALPHA1, "α1 chain"), (143, ALPHA2, "α2 chain")):
            c.line(x + dx, y + 123, x + dx + 12, y + 123, stroke=GE, width=3.0)
            c.line(x + dx, y + 123, x + dx + 12, y + 123, stroke=color, width=2.2)
            c.text(x + dx + 16, y + 126, s, size=k.FS_SMALL)


def panel_e(c, top):
    rows = h.read("a1-constraint.csv")
    x0, x1, step = 56.0, 256.0, 12.4
    px = lambda v: x0 + (x1 - x0) * v / 3
    base = top + 19 + step * len(rows)
    c.panel(2, top + 9, "e")
    c.text(301, top + 9, "observed ÷ expected", size=k.FS_SMALL, anchor="middle")
    c.text(x1 + 163, top + 9, "usual inheritance", size=k.FS_SMALL, anchor="end")
    with c.group("axes"):
        c.line(x0, base, x1, base, stroke=k.GRAY, width=k.LW_THIN)
        for i in range(7):
            v = i / 2
            c.line(px(v), base, px(v), base + 3, stroke=k.GRAY, width=k.LW_THIN)
            c.text(px(v), base + 12, f"{v:g}", size=k.FS_SMALL, anchor="middle")
        c.line(px(1), top + 14, px(1), base, stroke=k.GRAY, width=k.LW, stroke_dasharray="3 2")
        c.text((x0 + x1) / 2, base + 22, "loss-of-function variants, observed ÷ expected", anchor="middle")
    for i, r in enumerate(rows):
        y = top + 21 + step * i
        v, lo, hi = (float(r[f]) for f in FIELDS[:3])
        with c.group(f"gene-{r['gene']}"):
            rich(c, x0 - 8, y + 3, [(r["gene"], True)], size=k.FS_SMALL, anchor="end")
            c.line(px(lo), y, px(hi), y, stroke=k.INK, width=k.LW_DATA)
            for e in (lo, hi):
                c.line(px(e), y - 3, px(e), y + 3, stroke=k.INK, width=k.LW_DATA)
            c.circle(px(v), y, 2.8, fill=k.GREEN, stroke=k.INK, width=k.LW_THIN)
            c.text(301, y + 3, f"{v:.2f} ({lo:.2f}–{hi:.2f})", size=k.FS_SMALL, anchor="middle")
            c.text(x1 + 163, y + 3, r["inheritance"], size=k.FS_SMALL, anchor="end")


def main():
    if "--download" in sys.argv:
        download()
    c = k.Canvas(k.FULL, 15 * k.CM)
    panel_a(c, 0, 0)
    panel_b(c, 214, 0)
    panel_c(c, 0, 134)
    panel_d(c, 214, 134)
    c.line(2, 267, k.FULL - 2, 267, stroke=k.LIGHTGRAY, width=k.LW_THIN)
    panel_e(c, 267.5)
    c.save("assets/svg/a1-mechanisms.svg")


if __name__ == "__main__":
    main()
