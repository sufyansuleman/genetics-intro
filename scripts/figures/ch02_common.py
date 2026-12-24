"""Small helpers shared by the Chapter 2 figure scripts (kit.py is not edited)."""
import math

import kit as k

P5, P3 = "5′", "3′"
RNA_EDGE = k.shade(k.ORANGE, 0.3)
DNA_EDGE = k.shade(k.BLUE, 0.3)
PROT_EDGE = k.shade(k.GREEN, 0.35)


def arrow(c, points, stroke=k.GRAY, width=1.1, head=5.0, curve=True, dash=None):
    """Line or smooth curve through the points with a filled head at the last one."""
    (x0, y0), (x1, y1) = points[-2], points[-1]
    a = math.atan2(y1 - y0, x1 - x0)
    base = (x1 - head * math.cos(a), y1 - head * math.sin(a))
    body = list(points[:-1]) + [base]
    d = k.smooth(body) if curve and len(body) > 2 else k.pts(body)
    c.path(d, stroke=stroke, width=width, stroke_dasharray=dash)
    s = head * 0.48
    nx, ny = -math.sin(a) * s, math.cos(a) * s
    c.path(k.pts([(x1, y1), (base[0] + nx, base[1] + ny), (base[0] - nx, base[1] - ny)], True),
           stroke="none", fill=stroke)


def tube(c, d, color, w, edge=None):
    """Thick colored line with a darker outline."""
    c.path(d, stroke=edge or k.shade(color, 0.35), width=w + 1.2, stroke_linecap="round", stroke_linejoin="round")
    c.path(d, stroke=color, width=w, stroke_linecap="round", stroke_linejoin="round")
