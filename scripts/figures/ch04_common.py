"""Helpers shared by the Chapter 4 figure scripts (pedigree numerals, arrows, keys, rich text)."""
from xml.sax.saxutils import escape

import kit as k

S = 5 * k.CM / 10      # pedigree symbol, 5 mm
H = S / 2


def rich(c, x, y, parts, size=k.FS, anchor="start", fill=k.INK, weight=None):
    """One text element from (string, italic) pieces."""
    body = "".join(f'<tspan font-style="italic">{escape(s)}</tspan>' if it else escape(s) for s, it in parts)
    a = f' text-anchor="{anchor}"' if anchor != "start" else ""
    w = f' font-weight="{weight}"' if weight else ""
    c.add(f'<text x="{k.num(x)}" y="{k.num(y)}" font-family="{k.SANS}" font-size="{k.num(size)}" '
          f'fill="{fill}"{a}{w} xml:space="preserve">{body}</text>')


def numeral(c, y, s, x=2):
    """Bold generation numeral, vertically centered on the row."""
    c.text(x, y + 3.2, s, size=k.FS_LARGE, weight="bold")


def head(c, tip, tail, size=4.2):
    """Line with a filled arrow head at tip."""
    (x1, y1), (x0, y0) = tip, tail
    d = ((x1 - x0) ** 2 + (y1 - y0) ** 2) ** 0.5
    ux, uy = (x1 - x0) / d, (y1 - y0) / d
    bx, by = x1 - ux * size, y1 - uy * size
    c.line(x0, y0, bx, by)
    c.path(k.pts([(x1, y1), (bx - uy * size * 0.45, by + ux * size * 0.45),
                  (bx + uy * size * 0.45, by - ux * size * 0.45)], True), stroke="none", fill=k.INK)


def person(c, x, y, sex="F", status="unaffected", dead=False, size=S):
    """kit.pedigree_symbol with the carrier half on the LEFT (the kit fills the right half)."""
    if status != "carrier":
        k.pedigree_symbol(c, x, y, sex, status, dead, size)
        return
    h = size / 2
    if sex == "M":
        d = k.pts([(x - h, y - h), (x + h, y - h), (x + h, y + h), (x - h, y + h)], True)
    else:
        d = (f"M{k.num(x - h)} {k.num(y)} a{k.num(h)} {k.num(h)} 0 1 0 {k.num(size)} 0 "
             f"a{k.num(h)} {k.num(h)} 0 1 0 {k.num(-size)} 0 Z")
    with c.group("person"):
        c.path(d, fill=k.WHITE)
        with c.group(clip_path=c.clip(d)):
            c.rect(x - h, y - size, h, 2 * size, fill=k.INK)
        c.path(d)
        if dead:
            c.line(x - h * 1.35, y + h * 1.35, x + h * 1.35, y - h * 1.35)


def arrow(c, x, y, letter="P", size=S):
    """Proband (with P) or consultand (without) arrow, from the lower left of a symbol."""
    h = size / 2
    tip = (x - h - 1.2, y + h * 0.45)
    tail = (tip[0] - 10, tip[1] + 6.5)
    with c.group("arrow"):
        head(c, tip, tail)
        if letter:
            c.text(tail[0] - 1.5, tail[1] + 3, letter, size=k.FS, anchor="end", weight="bold")


def counted(c, x, y, sex, n, size=S):
    """Symbol that stands for n people."""
    person(c, x, y, sex, size=size)
    c.text(x, y + 3, str(n), size=k.FS, anchor="middle")
