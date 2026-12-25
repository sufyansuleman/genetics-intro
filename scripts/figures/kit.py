"""Drawing kit for the book figures: clean, grouped SVG, standard library only.

1 user unit = 1 pt. Page widths: FULL = 425.2 (15 cm), NARROW = 255.1 (9 cm). y points down.
"""
import math
import random
from contextlib import contextmanager
from pathlib import Path
from xml.sax.saxutils import escape, quoteattr

ROOT = Path(__file__).resolve().parents[2]
FULL, NARROW = 425.2, 255.1
CM = 72 / 2.54

# palette of the brief
BLUE, ORANGE, GREEN, AMBER = "#0072B2", "#D55E00", "#009E73", "#E69F00"
LIGHTBLUE, PINK = "#56B4E9", "#CC79A7"
INK, GRAY, MIDGRAY, LIGHTGRAY, PALE, WHITE = "#1A1A1A", "#6E6E6E", "#A8A8A8", "#D6D6D6", "#F2F2F2", "#FFFFFF"

# line weights and text sizes (pt)
LW, LW_DATA, LW_THIN = 0.75, 1.0, 0.5
FS_SMALL, FS, FS_LARGE, FS_PANEL = 8.0, 8.5, 9.0, 10.0
SANS = "Arial, Helvetica, sans-serif"
MONO = "DejaVu Sans Mono, Consolas, monospace"


def tint(color, f):
    """Mix a hex color with white; f=0 gives the color, f=1 gives white."""
    r, g, b = (int(color[i:i + 2], 16) for i in (1, 3, 5))
    return "#%02X%02X%02X" % tuple(round(v + (255 - v) * f) for v in (r, g, b))


def shade(color, f):
    """Mix a hex color with black; f=0 gives the color, f=1 gives black."""
    r, g, b = (int(color[i:i + 2], 16) for i in (1, 3, 5))
    return "#%02X%02X%02X" % tuple(round(v * (1 - f)) for v in (r, g, b))


def num(v):
    """Format a coordinate with two decimals and no trailing zeros."""
    s = f"{v:.2f}".rstrip("0").rstrip(".")
    return "0" if s in ("-0", "") else s


def pts(points, closed=False):
    """Path data for a polyline or polygon."""
    d = "M" + " L".join(f"{num(x)} {num(y)}" for x, y in points)
    return d + (" Z" if closed else "")


def smooth(points, closed=False):
    """Path data for a smooth Catmull-Rom curve through the points."""
    p = list(points)
    n = len(p)
    q = [p[-1]] + p + [p[0], p[1]] if closed else [p[0]] + p + [p[-1]]
    d = f"M{num(p[0][0])} {num(p[0][1])}"
    for i in range(1, (n + 1) if closed else n):
        a, b, c, e = q[i - 1], q[i], q[i + 1], q[i + 2]
        d += " C{} {} {} {} {} {}".format(
            num(b[0] + (c[0] - a[0]) / 6), num(b[1] + (c[1] - a[1]) / 6),
            num(c[0] - (e[0] - b[0]) / 6), num(c[1] - (e[1] - b[1]) / 6), num(c[0]), num(c[1]))
    return d + (" Z" if closed else "")


class Canvas:
    """An SVG page in points with grouped elements; save() writes the file."""

    def __init__(self, width, height):
        self.w, self.h = width, height
        self.body, self.defs, self._depth, self._ids = [], {}, 1, 0

    def add(self, s):
        """Append raw SVG at the current group depth."""
        self.body.append("  " * self._depth + s)

    def uid(self, stem):
        """Return a new unique id."""
        self._ids += 1
        if stem[0].isdigit():  # an XML name cannot start with a digit
            stem = "v" + stem
        return f"{stem}-{self._ids}"

    def el(self, tag, **a):
        """Write one empty element; underscores in names become hyphens."""
        self.add(f"<{tag}{self._attr(a)}/>")

    def _attr(self, a):
        out = ""
        for k, v in a.items():
            if v is None:
                continue
            k = k.rstrip("_").replace("_", "-")
            out += f" {k}={quoteattr(num(v) if isinstance(v, (int, float)) else str(v))}"
        return out

    @contextmanager
    def group(self, gid=None, **a):
        """Open a named group (Inkscape shows the id)."""
        if gid:
            a = {"id": self.uid(gid), **a}
        self.add(f"<g{self._attr(a)}>")
        self._depth += 1
        try:
            yield
        finally:
            self._depth -= 1
            self.add("</g>")

    def path(self, d, stroke=INK, width=LW, fill="none", **a):
        """Draw a path."""
        self.el("path", d=d, fill=fill, stroke=stroke, stroke_width=width if stroke != "none" else None, **a)

    def line(self, x1, y1, x2, y2, stroke=INK, width=LW, **a):
        """Draw a straight line."""
        self.el("line", x1=x1, y1=y1, x2=x2, y2=y2, stroke=stroke, stroke_width=width, **a)

    def rect(self, x, y, w, h, fill="none", stroke="none", width=LW, **a):
        """Draw a rectangle."""
        self.el("rect", x=x, y=y, width=w, height=h, fill=fill, stroke=stroke,
                stroke_width=width if stroke != "none" else None, **a)

    def circle(self, x, y, r, fill="none", stroke="none", width=LW, **a):
        """Draw a circle."""
        self.el("circle", cx=x, cy=y, r=r, fill=fill, stroke=stroke,
                stroke_width=width if stroke != "none" else None, **a)

    def ellipse(self, x, y, rx, ry, fill="none", stroke="none", width=LW, **a):
        """Draw an ellipse."""
        self.el("ellipse", cx=x, cy=y, rx=rx, ry=ry, fill=fill, stroke=stroke,
                stroke_width=width if stroke != "none" else None, **a)

    def text(self, x, y, s, size=FS, anchor="start", fill=INK, weight=None, italic=False, mono=False, **a):
        """Write real text; y is the baseline."""
        attr = self._attr(dict(x=x, y=y, font_family=MONO if mono else SANS, font_size=size, fill=fill,
                               text_anchor=None if anchor == "start" else anchor, font_weight=weight,
                               font_style="italic" if italic else None, **a))
        self.add(f"<text{attr}>{escape(s)}</text>")

    def lines(self, x, y, rows, size=FS, leading=1.18, **a):
        """Write several rows of text, top baseline at y."""
        for i, s in enumerate(rows):
            self.text(x, y + i * size * leading, s, size=size, **a)

    def panel(self, x, y, letter):
        """Bold lower-case panel letter, baseline at y."""
        self.text(x, y, letter, size=FS_PANEL, weight="bold")

    def leader(self, points, dot=True, stroke=GRAY):
        """Thin gray leader line from a label to its target (last point)."""
        self.path(pts(points), stroke=stroke, width=LW_THIN)
        if dot:
            self.circle(*points[-1], 1.1, fill=stroke)

    def scalebar(self, x, y, length, label, vertical=False):
        """Scale bar with end ticks and label, starting at (x, y)."""
        with self.group("scalebar"):
            if vertical:
                self.line(x, y, x, y + length, width=LW_DATA)
                for yy in (y, y + length):
                    self.line(x - 2.5, yy, x + 2.5, yy, width=LW)
                self.text(x + 5, y + length / 2 + 3, label, size=FS_SMALL)
            else:
                self.line(x, y, x + length, y, width=LW_DATA)
                for xx in (x, x + length):
                    self.line(xx, y - 2.5, xx, y + 2.5, width=LW)
                self.text(x + length / 2, y + 10, label, size=FS_SMALL, anchor="middle")

    def bracket(self, x1, y1, x2, y2, tick=3):
        """Dimension line with end ticks perpendicular to it."""
        d = math.hypot(x2 - x1, y2 - y1)
        nx, ny = -(y2 - y1) / d * tick, (x2 - x1) / d * tick
        self.line(x1, y1, x2, y2, stroke=GRAY, width=LW_THIN)
        for x, y in ((x1, y1), (x2, y2)):
            self.line(x - nx, y - ny, x + nx, y + ny, stroke=GRAY, width=LW_THIN)

    def hatch(self, color=INK, angle=45, gap=2.5, width=0.5, background=None):
        """Return url() of a line hatching pattern."""
        pid = f"hatch-{color[1:]}-{angle}-{int(gap * 10)}-{(background or 'none').lstrip('#')}"
        if pid not in self.defs:
            bg = f'<rect width="{num(gap)}" height="{num(gap)}" fill="{background}"/>' if background else ""
            self.defs[pid] = (f'<pattern id="{pid}" patternUnits="userSpaceOnUse" width="{num(gap)}" height="{num(gap)}" '
                              f'patternTransform="rotate({angle})">{bg}<line x1="0" y1="0" x2="0" y2="{num(gap)}" '
                              f'stroke="{color}" stroke-width="{num(2 * width)}"/></pattern>')
        return f"url(#{pid})"

    def clip(self, d):
        """Return url() of a clip path with outline d."""
        cid = self.uid("clip")
        self.defs[cid] = f'<clipPath id="{cid}"><path d="{d}"/></clipPath>'
        return f"url(#{cid})"

    def svg(self):
        """Return the document as a string."""
        head = (f'<?xml version="1.0" encoding="UTF-8"?>\n<svg xmlns="http://www.w3.org/2000/svg" '
                f'viewBox="0 0 {num(self.w)} {num(self.h)}" width="{num(self.w)}pt" height="{num(self.h)}pt">\n')
        defs = "  <defs>\n" + "".join(f"    {v}\n" for v in self.defs.values()) + "  </defs>\n" if self.defs else ""
        return head + defs + "\n".join(self.body) + "\n</svg>\n"

    def save(self, rel):
        """Write the SVG below the project root."""
        p = ROOT / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(self.svg(), encoding="utf-8", newline="\n")
        print(f"wrote {p} ({self.w / CM:.1f} x {self.h / CM:.1f} cm)")


# ---------------------------------------------------------------- DNA and RNA

def dna_helix(c, x, y, length, radius, pitch, horizontal=False, rungs=True, tube=None,
              color=BLUE, phase=0.0, offset=140.0, bp_turn=10):
    """Right-handed double helix along +y (or +x) from (x, y), with major and minor grooves."""
    tube = tube or radius * 0.24
    off = math.radians(offset)
    k = 2 * math.pi / pitch

    def point(s, strand):
        t = k * s + math.radians(phase) + (off if strand else 0)
        return radius * math.sin(t), radius * math.cos(t)  # (across, depth)

    def xy(s, a):
        # up the page for the vertical helix; a rotation (not a mirror) for the horizontal one
        return (x + s, y + a) if horizontal else (x + a, y + length - s)

    runs = []  # (front?, strand, [points])
    for strand in (0, 1):
        n = max(int(length * 2), 60)
        cur, front = [], None
        for i in range(n + 1):
            s = length * i / n
            a, z = point(s, strand)
            f = z >= 0
            if front is not None and f != front:
                cur.append(xy(s, a))
                runs.append((front, strand, cur))
                cur = []
            front = f
            cur.append(xy(s, a))
        runs.append((front, strand, cur))
    # let the front runs reach slightly past each turn so that no seam shows
    for j, (front, strand, p) in enumerate(runs):
        if front:
            before = runs[j - 1][2][-4:-1] if j and runs[j - 1][1] == strand else []
            after = runs[j + 1][2][1:4] if j + 1 < len(runs) and runs[j + 1][1] == strand else []
            runs[j] = (front, strand, before + p + after)

    def draw(front):
        fill = color if front else tint(color, 0.45)
        edge = shade(color, 0.4) if front else shade(tint(color, 0.3), 0.15)
        for f, _, p in runs:
            if f != front or len(p) < 2:
                continue
            c.path(pts(p), stroke=edge, width=tube + 1.0, stroke_linejoin="round")
            c.path(pts(p), stroke=fill, width=tube, stroke_linejoin="round", stroke_linecap="butt")

    with c.group("dna-helix"):
        with c.group("back-strands"):
            draw(False)
        if rungs:
            with c.group("base-pairs"):
                step = pitch / bp_turn
                w = min(step * 0.42, 3.0)
                for i in range(int(length / step)):
                    s = step * (i + 0.5)
                    a0, a1 = point(s, 0)[0], point(s, 1)[0]
                    big = i % 3 != 1  # which strand holds the larger base
                    m = a0 + (a1 - a0) * (0.6 if big else 0.4)
                    c.line(*xy(s, a0), *xy(s, m), stroke=shade(color, 0.05) if big else tint(color, 0.5), width=w)
                    c.line(*xy(s, m), *xy(s, a1), stroke=tint(color, 0.5) if big else shade(color, 0.05), width=w)
        with c.group("front-strands"):
            draw(True)


def complement(b, rna=False):
    """Partner base of b."""
    return {"A": "U" if rna else "T", "T": "A", "U": "A", "G": "C", "C": "G"}[b]


def dna_ladder(c, x, y, seq="AGTCAG", pitch=22, width=104, ends=True, letter_size=FS):
    """Antiparallel DNA ladder, left strand 5' to 3' downwards; returns the row centers."""
    base_h, sugar_r, phos_r = pitch * 0.66, 6.6, 4.6
    xl, xr = x + sugar_r + 1, x + width - sugar_r - 1
    x0, x1 = xl + sugar_r + 2, xr - sugar_r - 2
    gap = 9.0
    big_w = (x1 - x0 - gap) * 0.58
    small_w = (x1 - x0 - gap) - big_w
    rows = [y + pitch * (i + 0.5) for i in range(len(seq))]

    def sugar(cx, cy, up):
        s = -1 if up else 1
        p = [(cx + sugar_r * math.sin(math.radians(a)), cy + s * sugar_r * math.cos(math.radians(a)))
             for a in range(0, 360, 72)]
        c.path(pts(p, True), stroke=INK, width=LW_THIN, fill=LIGHTGRAY)

    with c.group("dna-ladder"):
        for i, (base, cy) in enumerate(zip(seq, rows)):
            big = base in "AG"
            wl, wr = (big_w, small_w) if big else (small_w, big_w)
            with c.group(f"pair-{base}{complement(base)}"):
                c.line(xl + 5, cy, x0, cy, width=LW_THIN)
                c.line(x1, cy, xr - 5, cy, width=LW_THIN)
                for bx, bw, b in ((x0, wl, base), (x1 - wr, wr, complement(base))):
                    is_big = b in "AG"
                    c.rect(bx, cy - base_h / 2, bw, base_h, fill=tint(BLUE, 0.45 if is_big else 0.78),
                           stroke=shade(BLUE, 0.25), width=LW_THIN, rx=2)
                    c.text(bx + bw / 2, cy + letter_size * 0.36, b, size=letter_size, anchor="middle", weight="bold")
                n = 3 if base in "GC" else 2
                for j in range(n):
                    yy = cy + (j - (n - 1) / 2) * 3.4
                    c.line(x0 + wl + 0.8, yy, x0 + wl + gap - 0.8, yy, width=0.9, stroke_dasharray="1.6 1.2")
        # backbones: phosphate between neighboring sugars
        for side, cx, up in (("left", xl, True), ("right", xr, False)):
            with c.group(f"backbone-{side}"):
                s = -1 if up else 1
                units = [(cx + 8 * s, cy + s * pitch / 2, cy) for cy in rows]  # phosphate x, y, own sugar y
                for i, (qx, py, cy) in enumerate(units):
                    c.line(qx, py, cx, cy, width=LW_THIN)
                    if 0 <= i + s < len(rows):
                        c.line(qx, py, cx, rows[i + s], width=LW_THIN)
                for qx, py, cy in units:
                    sugar(cx, cy, up)
                    c.circle(qx, py, phos_r, fill=WHITE, stroke=INK, width=LW_THIN)
                    c.text(qx, py + 2.85, "P", size=FS_SMALL, anchor="middle")
        if ends:
            top, bot = rows[0] - pitch / 2 - phos_r - 3, rows[-1] + pitch / 2 + phos_r + 9
            c.text(xl - 4, top, "5′", anchor="middle", weight="bold")
            c.text(xr, top + 3, "3′", anchor="middle", weight="bold")
            c.text(xl, bot - 3, "3′", anchor="middle", weight="bold")
            c.text(xr + 4, bot, "5′", anchor="middle", weight="bold")
    return rows


def rna_strand(c, x, y, seq, step=11, amp=0, color=ORANGE, letters=True):
    """Single RNA strand, 5' to 3' from left to right, bases hanging below."""
    def yy(px):
        return y + amp * math.sin((px - x) / 30)
    n = len(seq)
    with c.group("rna"):
        for i, b in enumerate(seq):
            bx = x + step * (i + 0.5)
            c.rect(bx - step * 0.32, yy(bx), step * 0.64, 12, fill=tint(color, 0.7), stroke=color, width=LW_THIN, rx=1.5)
            if letters:
                c.text(bx, yy(bx) + 9, b, size=FS_SMALL, anchor="middle", mono=True)
        c.path(pts([(x + i, yy(x + i)) for i in range(int(step * n) + 1)]), stroke=color, width=3,
               stroke_linecap="round")
        c.text(x - 4, yy(x) + 3, "5′", anchor="end")
        c.text(x + step * n + 4, yy(x + step * n) + 3, "3′")


# ---------------------------------------------------------------- structural formulas

def _hexagon():
    """Ring vertices in bond-length units, y up, at 0, 60, ... 300 degrees."""
    return [(math.cos(math.radians(a)), math.sin(math.radians(a))) for a in range(0, 360, 60)]


def _out(p, center, length=1.0):
    """Point at the given distance from p, pointing away from center."""
    d = math.hypot(p[0] - center[0], p[1] - center[1])
    return (p[0] + (p[0] - center[0]) / d * length, p[1] + (p[1] - center[1]) / d * length)


def base_atoms(base):
    """Atoms, bonds (with order and ring center) and rings of A, G, T or C in bond-length units, y up."""
    h = _hexagon()
    o = (0.0, 0.0)
    atoms, bonds = {}, []

    def sub(name, frm, label, center=o, length=0.82, order=1, ring=None):
        atoms[name] = (_out(atoms[frm][0], center, length), label)
        bonds.append((frm, name, order, ring))

    if base in "AG":  # purine, pairing face to the right
        for name, i in (("N1", 0), ("C6", 1), ("C5", 2), ("C4", 3), ("N3", 4), ("C2", 5)):
            atoms[name] = (h[i], name[0])
        # regular pentagon on the C4-C5 edge
        r5 = 1 / (2 * math.sin(math.pi / 5))
        a5 = 1 / (2 * math.tan(math.pi / 5))
        mid = ((h[2][0] + h[3][0]) / 2, (h[2][1] + h[3][1]) / 2)
        u = math.hypot(*mid)
        cen = (mid[0] * (u + a5) / u, mid[1] * (u + a5) / u)
        a_c5 = math.atan2(h[2][1] - cen[1], h[2][0] - cen[0])
        for name, k in (("N7", 1), ("C8", 2), ("N9", 3)):
            a = a_c5 + k * 2 * math.pi / 5
            atoms[name] = ((cen[0] + r5 * math.cos(a), cen[1] + r5 * math.sin(a)), name[0])
        six = [("N1", "C2", 1), ("C2", "N3", 2), ("N3", "C4", 1), ("C4", "C5", 2), ("C5", "C6", 1),
               ("C6", "N1", 2 if base == "A" else 1)]
        bonds += [(a, b, n, o) for a, b, n in six]
        bonds += [(a, b, n, cen) for a, b, n in (("C5", "N7", 1), ("N7", "C8", 2), ("C8", "N9", 1), ("N9", "C4", 1))]
        sub("R", "N9", "", center=cen, length=1.05)
        sub("H8", "C8", "H", center=cen)
        if base == "A":
            sub("N6", "C6", "N")
            sub("H2", "C2", "H")
        else:
            sub("O6", "C6", "O", length=0.95, order=2)
            sub("H1", "N1", "H")
            sub("N2", "C2", "N")
    else:  # pyrimidine, pairing face to the left
        for name, i in (("C6", 0), ("C5", 1), ("C4", 2), ("N3", 3), ("C2", 4), ("N1", 5)):
            atoms[name] = (h[i], name[0])
        bonds += [(a, b, n, o) for a, b, n in
                  (("N1", "C2", 1), ("C2", "N3", 1), ("N3", "C4", 1 if base == "T" else 2),
                   ("C4", "C5", 1), ("C5", "C6", 2), ("C6", "N1", 1))]
        sub("O2", "C2", "O", length=0.95, order=2)
        sub("R", "N1", "", length=1.05)
        sub("H6", "C6", "H")
        if base == "T":
            sub("O4", "C4", "O", length=0.95, order=2)
            sub("H3", "N3", "H")
            sub("Me", "C5", "CH3", length=1.0)
        else:
            sub("N4", "C4", "N")
            sub("H5", "C5", "H")
    ring_names = [["N1", "C2", "N3", "C4", "C5", "C6"]]
    if base in "AG":
        ring_names = [["N1", "C6", "C5", "C4", "N3", "C2"], ["C4", "C5", "N7", "C8", "N9"]]
    return atoms, bonds, ring_names


HBONDS = {"AT": [("N6", "O4"), ("N1", "N3")], "GC": [("O6", "N4"), ("N1", "N3"), ("N2", "O2")]}
BOND_NM = 0.138  # approximate ring bond length used to scale the formulas
HBOND_UNITS = 2.9 / 1.38  # donor to acceptor, about 0.29 nm
C1_UNITS = 10.5 / 1.38  # sugar C1' to sugar C1', about 1.05 nm


def base_pair(pair):
    """Fit the pyrimidine to the purine; return both bases, placed with the two C1' atoms on a level line."""
    pu, py = base_atoms(pair[0]), base_atoms(pair[1])

    def move(p, t):
        a, dx, dy = t
        return (p[0] * math.cos(a) - p[1] * math.sin(a) + dx, p[0] * math.sin(a) + p[1] * math.cos(a) + dy)

    def cost(t):
        s = 0.0
        for d, acc in HBONDS[pair]:
            p, q = pu[0][d][0], move(py[0][acc][0], t)
            s += (math.dist(p, q) - HBOND_UNITS) ** 2 + 0.15 * (p[1] - q[1]) ** 2
        r = move(py[0]["R"][0], t)
        s += 2 * (math.dist(pu[0]["R"][0], r) - C1_UNITS) ** 2
        return s

    t, step = [0.0, 4.0, 0.0], [0.3, 0.5, 0.5]
    while max(step) > 1e-4:
        improved = False
        for i in range(3):
            for sgn in (1, -1):
                u = list(t)
                u[i] += sgn * step[i]
                if cost(u) < cost(t):
                    t, improved = u, True
        if not improved:
            step = [v / 2 for v in step]
    py = ({k: (move(p, t), lab) for k, (p, lab) in py[0].items()},
          [(a, b, n, None if r is None else move(r, t)) for a, b, n, r in py[1]], py[2])
    # level the C1'-C1' line and center it on the origin
    r1, r2 = pu[0]["R"][0], py[0]["R"][0]
    a = -math.atan2(r2[1] - r1[1], r2[0] - r1[0])
    m = ((r1[0] + r2[0]) / 2, (r1[1] + r2[1]) / 2)
    lev = (a, 0, 0)

    def level(mol):
        fix = lambda p: move((p[0] - m[0], p[1] - m[1]), lev)
        return ({k: (fix(p), lab) for k, (p, lab) in mol[0].items()},
                [(i, j, n, None if r is None else fix(r)) for i, j, n, r in mol[1]], mol[2])

    return level(pu), level(py)


def draw_base(c, mol, x, y, bond, fill, letters=True, size=FS):
    """Draw one base from base_atoms/base_pair with (x, y) as origin and bond length in pt."""
    atoms, bonds, rings = mol
    at = {k: (x + p[0] * bond, y - p[1] * bond) for k, (p, _) in atoms.items()}
    for ring in rings:
        c.path(pts([at[k] for k in ring], True), stroke="none", fill=fill)
    pad = size * 0.56
    for a, b, order, ring in bonds:
        if not letters and (b.startswith("H")):
            continue
        p, q = at[a], at[b]
        d = math.dist(p, q)
        ux, uy = (q[0] - p[0]) / d, (q[1] - p[1]) / d
        sa = pad if letters and atoms[a][1] else 0
        sb = pad if letters and atoms[b][1] else 0
        p1, q1 = (p[0] + ux * sa, p[1] + uy * sa), (q[0] - ux * sb, q[1] - uy * sb)
        nx, ny = -uy, ux
        off = bond * 0.15
        if order == 2 and ring is not None:  # second line inside the ring
            rc = (x + ring[0] * bond, y - ring[1] * bond)
            if (rc[0] - p[0]) * nx + (rc[1] - p[1]) * ny < 0:
                nx, ny = -nx, -ny
            c.line(*p1, *q1)
            trim = bond * 0.08
            c.line(p1[0] + nx * off + ux * trim, p1[1] + ny * off + uy * trim,
                   q1[0] + nx * off - ux * trim, q1[1] + ny * off - uy * trim)
        elif order == 2:
            for s in (0.5, -0.5):
                c.line(p1[0] + nx * off * s, p1[1] + ny * off * s, q1[0] + nx * off * s, q1[1] + ny * off * s)
        else:
            c.line(*p1, *q1)
    if letters:
        for k, (p, lab) in atoms.items():
            if lab == "CH3":
                px, py_ = at[k]
                c.text(px - 3, py_ + size * 0.36, "CH", size=size)
                c.text(px + size * 1.47 - 3, py_ + size * 0.36 + 2.0, "3", size=6.5)
            elif lab:
                c.text(at[k][0], at[k][1] + size * 0.36, lab, size=size, anchor="middle")
    return at


# ---------------------------------------------------------------- chromosomes, chromatin

def chromosome_outline(x, top, w, length, cen, waist=0.45, stalk=None):
    """Path of one chromatid: rounded ends, pinched at the centromere (cen = distance from top)."""
    r = w / 2
    r_t, r_b = min(r, cen * 0.6), min(r, (length - cen) * 0.6)
    h = max(min(r * 1.1, cen - r_t, length - cen - r_b), 0.5)
    L, R, c_y, b = x - r, x + r, top + cen, top + length
    n = r * waist
    f = lambda *v: " ".join(num(i) for i in v)
    return (f"M{f(L, top + r_t)} C{f(L, top - r_t / 3, R, top - r_t / 3, R, top + r_t)} L{f(R, c_y - h)} "
            f"C{f(R, c_y - h / 2, x + n, c_y - h / 4, x + n, c_y)} C{f(x + n, c_y + h / 4, R, c_y + h / 2, R, c_y + h)} "
            f"L{f(R, b - r_b)} C{f(R, b + r_b / 3, L, b + r_b / 3, L, b - r_b)} L{f(L, c_y + h)} "
            f"C{f(L, c_y + h / 2, x - n, c_y + h / 4, x - n, c_y)} C{f(x - n, c_y - h / 4, L, c_y - h / 2, L, c_y - h)} Z")


STAIN = {"gneg": WHITE, "gpos25": "#CFCFCF", "gpos50": "#A6A6A6", "gpos75": "#787878", "gpos100": "#474747"}


def chromosome(c, x, top, w, length, cen, parent="mother", bands=(), chromatids=1, fill=None, edge=1.1):
    """One or two chromatids; bands = (start, end, stain) in pt from the top; blue mother, amber father."""
    color = BLUE if parent == "mother" else AMBER
    xs = [x] if chromatids == 1 else [x - w * 0.55, x + w * 0.55]
    with c.group(f"chromosome-{parent}"):
        for xx in xs:
            d = chromosome_outline(xx, top, w, length, cen)
            clip = c.clip(d)
            with c.group(clip_path=clip):
                if bands:
                    c.rect(xx - w / 2, top, w, length, fill=WHITE)
                    for start, end, stain in bands:
                        if stain == "gvar":
                            f = c.hatch(GRAY, 45, 1.8, 0.3, WHITE)
                        elif stain == "stalk":
                            f = c.hatch(GRAY, 0, 1.4, 0.25, WHITE)
                        elif stain == "acen":
                            f = "#8C8C8C"
                        else:
                            f = STAIN[stain]
                        c.rect(xx - w / 2, top + start, w, end - start, fill=f)
                else:
                    c.rect(xx - w / 2, top, w, length, fill=fill or tint(color, 0.6))
                    if parent == "father" and fill is None:
                        c.rect(xx - w / 2, top, w, length, fill=c.hatch(shade(AMBER, 0.2), 45, 2.6, 0.35))
            c.path(d, stroke=color, width=edge)
        if chromatids == 2:
            c.circle(x, top + cen, w * 0.28, fill=shade(color, 0.2))


def nucleosome(c, x, y, r=11, angle=0):
    """Histone core (green) with DNA wrapped about 1.7 turns; returns the DNA entry and exit points."""
    a = math.radians(angle)

    def rot(px, py):
        return (x + px * math.cos(a) - py * math.sin(a), y + px * math.sin(a) + py * math.cos(a))

    w, h, ry = r, r * 0.62, r * 0.28
    dna = max(r * 0.36, 2.0)
    with c.group("nucleosome", transform=f"translate({num(x)} {num(y)}) rotate({num(angle)})"):
        c.path(f"M{num(-w)} {num(-h)} L{num(-w)} {num(h)} A{num(w)} {num(ry)} 0 0 0 {num(w)} {num(h)} "
               f"L{num(w)} {num(-h)} Z", stroke=shade(GREEN, 0.35), width=LW_THIN, fill=tint(GREEN, 0.3))
        c.ellipse(0, -h, w, ry, fill=tint(GREEN, 0.62), stroke=shade(GREEN, 0.35), width=LW_THIN)
        for y0, y1 in ((h * 0.75, h * 0.1), (h * 0.0, -h * 0.65)):
            d = f"M{num(-w)} {num(y0)} C{num(-w * 0.45)} {num(y0 + ry)} {num(w * 0.45)} {num(y1 + ry)} {num(w)} {num(y1)}"
            c.path(d, stroke=shade(BLUE, 0.4), width=dna + 0.8)
            c.path(d, stroke=BLUE, width=dna)
    return rot(-w, h * 0.75), rot(w, -h * 0.65)


# ---------------------------------------------------------------- cells

def mitochondrion(c, x, y, rx=13, ry=7, angle=0, dna=True):
    """Mitochondrion with folded inner membrane and one small circle of DNA."""
    with c.group("mitochondrion", transform=f"translate({num(x)} {num(y)}) rotate({num(angle)})"):
        c.ellipse(0, 0, rx, ry, fill=tint(PINK, 0.72), stroke=shade(PINK, 0.3))
        ix, iy = rx - 1.8, ry - 1.8
        c.ellipse(0, 0, ix, iy, fill=tint(PINK, 0.88), stroke=shade(PINK, 0.3), width=LW_THIN)
        for i, fx in enumerate((-0.55, -0.15, 0.6)):
            edge = iy * math.sqrt(1 - fx * fx)
            s = -1 if i % 2 == 0 else 1
            c.path(f"M{num(fx * ix)} {num(s * edge)} q{num(1.2)} {num(-s * edge * 1.1)} 0 {num(-s * edge * 1.15)}",
                   stroke=shade(PINK, 0.3), width=LW_THIN)
        if dna:
            c.circle(ix * 0.24, iy * 0.05, min(iy * 0.42, 2.4), stroke=BLUE, width=0.9)


def cell(c, x, y, r, nucleus=0.7, shift=(0.12, -0.08), mitochondria=(), fill=None):
    """Round cell in section with nucleus and mitochondria given as (angle, distance/r, turn)."""
    nx, ny = x + shift[0] * r, y + shift[1] * r
    with c.group("cell"):
        c.circle(x, y, r, fill=fill or "#F7F1EA", stroke=shade("#C9A98A", 0.25), width=1.1)
        c.circle(nx, ny, r * nucleus, fill=tint(BLUE, 0.86), stroke=shade(BLUE, 0.2), width=1.0)
        for ang, dist, turn in mitochondria:
            a = math.radians(ang)
            mitochondrion(c, x + r * dist * math.cos(a), y + r * dist * math.sin(a), r * 0.14, r * 0.078, turn)
    return nx, ny, r * nucleus


def chromatin_walk(rng, cx, cy, radius, start, steps, step=3.2, turn=1.1, rim=0.0):
    """Random smooth walk inside a circle, used for chromatin threads."""
    x, y = start
    h = rng.uniform(0, 2 * math.pi)
    out = [(x, y)]
    for _ in range(steps):
        h += rng.uniform(-turn, turn)
        nx, ny = x + step * math.cos(h), y + step * math.sin(h)
        d = math.hypot(nx - cx, ny - cy)
        if d > radius or d < radius * rim:
            back = math.atan2(cy - y, cx - x) + (math.pi if d < radius * rim else 0)
            h = back + rng.uniform(-0.8, 0.8)
            nx, ny = x + step * math.cos(h), y + step * math.sin(h)
        x, y = nx, ny
        out.append((x, y))
    return out


# ---------------------------------------------------------------- protein, pedigree, gene model

def protein_chain(c, points, r=4.0, labels=None, color=GREEN):
    """Protein as a chain of residues at the given points, with optional labels."""
    with c.group("protein"):
        c.path(smooth(points), stroke=shade(color, 0.3), width=LW_DATA)
        for i, (x, y) in enumerate(points):
            c.circle(x, y, r, fill=tint(color, 0.45), stroke=shade(color, 0.3), width=LW_THIN)
            if labels:
                c.text(x, y + 2.8, labels[i], size=FS_SMALL, anchor="middle")


def pedigree_symbol(c, x, y, sex="F", status="unaffected", dead=False, size=16):
    """Square M, circle F, diamond U; status unaffected, affected, carrier (half) or obligate (vertical line)."""
    h = size / 2
    if sex == "M":
        d = pts([(x - h, y - h), (x + h, y - h), (x + h, y + h), (x - h, y + h)], True)
    elif sex == "U":
        k = h * 1.2
        d = pts([(x, y - k), (x + k, y), (x, y + k), (x - k, y)], True)
    else:
        d = f"M{num(x - h)} {num(y)} a{num(h)} {num(h)} 0 1 0 {num(size)} 0 a{num(h)} {num(h)} 0 1 0 {num(-size)} 0 Z"
    with c.group("person"):
        c.path(d, fill=INK if status == "affected" else WHITE)
        if status == "carrier":
            with c.group(clip_path=c.clip(d)):
                c.rect(x - size, y - size, size, 2 * size, fill=INK)  # left half
            c.path(d)
        if status == "obligate":
            c.line(x, y - h, x, y + h)
        if dead:
            c.line(x - h * 1.35, y + h * 1.35, x + h * 1.35, y - h * 1.35)


def pedigree_mating(c, x1, x2, y, consanguineous=False, children=(), child_y=None, size=16):
    """Relationship line (double if consanguineous) with sibship lines down to children at x positions."""
    with c.group("mating"):
        for dy in ((-1.5, 1.5) if consanguineous else (0,)):
            c.line(x1 + size / 2, y + dy, x2 - size / 2, y + dy)
        if children:
            mx, bar = (x1 + x2) / 2, (y + child_y) / 2
            c.line(mx, y + (1.5 if consanguineous else 0), mx, bar)
            c.line(min(*children, mx), bar, max(*children, mx), bar)
            for xx in children:
                c.line(xx, bar, xx, child_y - size / 2)


def gene_model(c, x, y, exons, length, width, utr=(), height=12, color=BLUE):
    """Gene drawn to scale: exons as (start, end) in bp, untranslated parts thinner, introns as a line."""
    k = width / length
    with c.group("gene-model"):
        c.line(x, y, x + width, y, stroke=GRAY, width=LW_DATA)
        for start, end in exons:
            c.rect(x + start * k, y - height / 2, max((end - start) * k, 0.6), height, fill=color)
        for start, end in utr:
            c.rect(x + start * k, y - height / 2, (end - start) * k, height, fill=WHITE)
            c.rect(x + start * k, y - height / 4, (end - start) * k, height / 2, fill=tint(color, 0.45))


def rng(seed=1):
    """Seeded random generator so that figures are reproducible."""
    return random.Random(seed)
