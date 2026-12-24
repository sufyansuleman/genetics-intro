"""Shared helpers for the Chapter 8 figure scripts (kit.py is not edited)."""
import math

import kit as k

EDGE = k.shade(k.ORANGE, 0.55)      # dark outline of a variant
PLACENTA_EDGE = k.shade(k.BLUE, 0.6)


def arrow(c, points, stroke=k.INK, width=k.LW, head=4.0, curve=False):
    """Line or smooth curve ending in a filled arrow head."""
    (x0, y0), (x1, y1) = points[-2], points[-1]
    d = math.dist((x0, y0), (x1, y1))
    ux, uy = (x1 - x0) / d, (y1 - y0) / d
    bx, by = x1 - ux * head, y1 - uy * head
    body = list(points[:-1]) + [(bx, by)]
    c.path(k.smooth(body) if curve else k.pts(body), stroke=stroke, width=width)
    c.path(k.pts([(x1, y1), (bx - uy * head * 0.45, by + ux * head * 0.45),
                  (bx + uy * head * 0.45, by - ux * head * 0.45)], True), stroke="none", fill=stroke)


def _cdf(x, n, p):
    """Binomial P(X <= x)."""
    return sum(math.exp(math.lgamma(n + 1) - math.lgamma(i + 1) - math.lgamma(n - i + 1)
                        + i * math.log(p) + (n - i) * math.log1p(-p)) for i in range(x + 1))


def _solve(f):
    """Root of a decreasing function on (0, 1)."""
    lo, hi = 1e-12, 1 - 1e-12
    for _ in range(100):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if f(mid) > 0 else (lo, mid)
    return lo


def exact_ci(x, n, level=0.95):
    """Clopper-Pearson interval for x successes in n."""
    a = (1 - level) / 2
    low = 0.0 if x == 0 else _solve(lambda p: _cdf(x - 1, n, p) - (1 - a))
    high = 1.0 if x == n else _solve(lambda p: _cdf(x, n, p) - a)
    return low, high
