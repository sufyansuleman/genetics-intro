"""Shared helpers for the Chapter 6 figure scripts (kit.py is not edited).

Each figure script draws from the small files in data/figures/. Run a script with
``--download`` to rebuild its small file from the public source; raw downloads are kept in
--raw DIR (default: a folder in the system temporary directory), never in the project.
"""
import argparse
import csv
import math
import tempfile
import urllib.request
from pathlib import Path

import kit as k

DATA = k.ROOT / "data/figures"
AGENT = "research-client"


def args(download=None):
    """Read the command line; call download(raw_dir) first if asked for."""
    p = argparse.ArgumentParser()
    p.add_argument("--download", action="store_true", help="rebuild the small data file")
    p.add_argument("--raw", type=Path, default=Path(tempfile.gettempdir()) / "ch06-raw")
    a = p.parse_args()
    if a.download and download:
        a.raw.mkdir(parents=True, exist_ok=True)
        download(a.raw)


def fetch(url, path):
    """Download url to path unless the file is already there."""
    if not path.exists():
        req = urllib.request.Request(url, headers={"User-Agent": AGENT})
        part = path.with_name(path.name + ".part")
        with urllib.request.urlopen(req) as r, open(part, "wb") as f:
            while block := r.read(1 << 20):
                f.write(block)
        part.replace(path)
    return path


def read(name):
    """Rows of a small data file as dictionaries; lines starting with # are notes."""
    with open(DATA / name, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(x for x in f if not x.startswith("#")))


def write(name, note, header, rows):
    """Write a small data file with a note on its source at the top."""
    with open(DATA / name, "w", encoding="utf-8", newline="") as f:
        for s in note:
            f.write(f"# {s}\n")
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)
    print(f"wrote {DATA / name} ({len(rows)} rows)")


def phi(x):
    """Standard normal density."""
    return math.exp(-x * x / 2) / math.sqrt(2 * math.pi)


def Phi(x):
    """Standard normal cumulative distribution."""
    return 0.5 * (1 + math.erf(x / math.sqrt(2)))


def axes(c, x0, y0, x1, y1, px, py, xticks=(), yticks=(), xfmt=str, yfmt=str):
    """Left and bottom axis with ticks; (x0, y0) is the origin, (x1, y1) the far ends."""
    with c.group("axes"):
        c.line(x0, y1, x0, y0, stroke=k.GRAY, width=k.LW_THIN)
        c.line(x0, y0, x1, y0, stroke=k.GRAY, width=k.LW_THIN)
        for v in yticks:
            c.line(x0 - 3, py(v), x0, py(v), stroke=k.GRAY, width=k.LW_THIN)
            c.text(x0 - 5, py(v) + 2.9, yfmt(v), size=k.FS_SMALL, anchor="end")
        for v in xticks:
            c.line(px(v), y0, px(v), y0 + 3, stroke=k.GRAY, width=k.LW_THIN)
            c.text(px(v), y0 + 11.5, xfmt(v), size=k.FS_SMALL, anchor="middle")


def ylabel(c, x, y, s, size=k.FS):
    """Axis label read from bottom to top, centered at (x, y)."""
    c.text(x, y, s, size=size, anchor="middle", transform=f"rotate(-90 {k.num(x)} {k.num(y)})")
