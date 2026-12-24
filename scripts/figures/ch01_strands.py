"""Shared helpers for Figures 1.4 and 1.6: original/heavy and new/light DNA strands."""
import math

import kit as k

OLD = k.shade(k.BLUE, 0.3)
NEW = k.LIGHTBLUE


def strand(c, d, new=False, w=3.4):
    """Original (heavy) strand: dark solid. New (light) strand: light blue, striped."""
    if not new:
        c.path(d, stroke=OLD, width=w)
    else:
        c.path(d, stroke=NEW, width=w)
        c.path(d, stroke=k.WHITE, width=w * 0.55, stroke_dasharray="1.2 2.6")


def arrow(c, x1, y1, x2, y2, color=k.INK, width=k.LW_DATA, head=4.5):
    """Straight arrow with a filled head at (x2, y2)."""
    a = math.atan2(y2 - y1, x2 - x1)
    bx, by = x2 - head * math.cos(a), y2 - head * math.sin(a)
    nx, ny = -math.sin(a) * head * 0.45, math.cos(a) * head * 0.45
    c.line(x1, y1, bx, by, stroke=color, width=width)
    c.path(k.pts([(x2, y2), (bx + nx, by + ny), (bx - nx, by - ny)], True), stroke="none", fill=color)
