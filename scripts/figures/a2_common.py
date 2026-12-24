"""Shared helpers for the advanced chapter A2 figure scripts (kit.py is not edited).

Each script draws from a small file in data/figures/. Run it with ``--download`` to rebuild that file from the
public source. Raw downloads are kept in --raw DIR (default: a folder in the system temporary directory),
never in the project.
"""
import argparse
import math
import tempfile
from pathlib import Path

import kit as k
from ch06_common import Phi, axes, fetch, phi, read, write, ylabel  # noqa: F401  (re-exported)


def args(download=None):
    """Read the command line; call download(raw_dir) first if asked for."""
    p = argparse.ArgumentParser()
    p.add_argument("--download", action="store_true", help="rebuild the small data file")
    p.add_argument("--raw", type=Path, default=Path(tempfile.gettempdir()) / "a2-raw")
    a = p.parse_args()
    if a.download and download:
        a.raw.mkdir(parents=True, exist_ok=True)
        download(a.raw)


def vbar(c, x, lo, hi, color=k.INK, width=k.LW, cap=2.2):
    """Vertical confidence interval with end ticks (y positions lo and hi)."""
    c.line(x, lo, x, hi, stroke=color, width=width)
    for y in (lo, hi):
        c.line(x - cap, y, x + cap, y, stroke=color, width=width)


def hbar(c, lo, hi, y, color=k.INK, width=k.LW, cap=2.2):
    """Horizontal confidence interval with end ticks (x positions lo and hi)."""
    c.line(lo, y, hi, y, stroke=color, width=width)
    for x in (lo, hi):
        c.line(x, y - cap, x, y + cap, stroke=color, width=width)


def diamond(c, x, y, r, **a):
    c.path(k.pts([(x, y - r), (x + r, y), (x, y + r), (x - r, y)], True), **a)


def triangle(c, x, y, r, **a):
    c.path(k.pts([(x, y - 1.2 * r), (x + 1.1 * r, y + 0.75 * r), (x - 1.1 * r, y + 0.75 * r)], True), **a)


def log_map(lo, hi, a, b):
    """Function that maps a value on a log axis from lo..hi to positions a..b."""
    return lambda v: a + (b - a) * (math.log10(v) - math.log10(lo)) / (math.log10(hi) - math.log10(lo))
