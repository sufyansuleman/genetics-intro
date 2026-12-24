"""Shared helpers of the Chapter 7 figures: small data files, axes and intervals."""
import csv
import math

import kit as k

DATA = k.ROOT / "data/figures"


def write(path, header, rows, note=()):
    """Write a small csv with '#' comment lines on top."""
    with open(path, "w", newline="", encoding="utf-8") as f:
        for s in note:
            f.write(f"# {s}\n")
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)


def read(path):
    """Read a csv written by write()."""
    with open(path, encoding="utf-8") as f:
        return list(csv.DictReader(x for x in f if not x.startswith("#")))


def wilson(x, n, z=1.959964):
    """Wilson 95% interval of a proportion."""
    p, d = x / n, 1 + z * z / n
    mid = (p + z * z / (2 * n)) / d
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return mid - half, mid + half


def axes(c, x0, x1, y0, y1, xticks, yticks, px, py):
    """Left and bottom axis; ticks are (value, label). y0 is the bottom."""
    with c.group("axes"):
        c.line(x0, y1, x0, y0, stroke=k.GRAY, width=k.LW_THIN)
        c.line(x0, y0, x1, y0, stroke=k.GRAY, width=k.LW_THIN)
        for v, s in yticks:
            c.line(x0 - 3, py(v), x0, py(v), stroke=k.GRAY, width=k.LW_THIN)
            c.text(x0 - 5, py(v) + 3, s, anchor="end", size=k.FS_SMALL)
        for v, s in xticks:
            c.line(px(v), y0, px(v), y0 + 3, stroke=k.GRAY, width=k.LW_THIN)
            c.text(px(v), y0 + 12, s, anchor="middle", size=k.FS_SMALL)


def vtext(c, x, y, s, size=k.FS):
    """Text turned a quarter to the left, centered on (x, y)."""
    c.text(x, y, s, size=size, anchor="middle", transform=f"rotate(-90 {k.num(x)} {k.num(y)})")


def italic_text(c, x, y, parts, size=k.FS, anchor="start"):
    """One line made of (text, italic) parts."""
    spans = "".join(f'<tspan font-style="italic">{s}</tspan>' if it else f"<tspan>{s}</tspan>" for s, it in parts)
    a = "" if anchor == "start" else f' text-anchor="{anchor}"'
    c.add(f'<text x="{k.num(x)}" y="{k.num(y)}" font-family="{k.SANS}" font-size="{k.num(size)}" fill="{k.INK}"{a} '
          f'xml:space="preserve">{spans}</text>')
