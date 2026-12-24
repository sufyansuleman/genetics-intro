"""Shared pieces of the Chapter 3 figures: chromatids made of blue (mother) and amber (father) pieces."""
import kit as k



def color(parent):
    return k.BLUE if parent == "mother" else k.AMBER


def paint(c, d, parent, edge=1.0, hatch_gap=2.6):
    """Fill a shape in the chromosome style of kit.chromosome (amber is hatched)."""
    c.path(d, stroke="none", fill=k.tint(color(parent), 0.6))
    if parent == "father":
        c.path(d, stroke="none", fill=c.hatch(k.shade(k.AMBER, 0.2), 45, hatch_gap, 0.35))
    c.path(d, stroke=color(parent), width=edge)


def rod(c, x, top, w, length, cen, parent, tip=None, cross=0.66, edge=1.0):
    """One chromatid; below the fraction `cross` of its length it takes the color of `tip`."""
    d = k.chromosome_outline(x, top, w, length, cen)
    clip = c.clip(d)
    with c.group(f"chromatid-{parent}"):
        with c.group(clip_path=clip):
            for par, y0, y1 in ((parent, 0, cross if tip else 1), (tip, cross, 1)):
                if par is None:
                    continue
                ya, yb = top + y0 * length, top + y1 * length
                c.rect(x - w, ya, 2 * w, yb - ya, fill=k.tint(color(par), 0.6))
                if par == "father":
                    c.rect(x - w, ya, 2 * w, yb - ya, fill=c.hatch(k.shade(k.AMBER, 0.2), 45, 2.6, 0.35))
        c.path(d, stroke=color(parent), width=edge)
        if tip:  # outline of the exchanged piece in its own color
            with c.group(clip_path=c.clip(k.pts([(x - w, top + cross * length), (x + w, top + cross * length),
                                                  (x + w, top + length + 2), (x - w, top + length + 2)], True))):
                c.path(d, stroke=color(tip), width=edge)


def kinetochore(c, x, y, w, parent):
    c.circle(x, y, w * 0.28, fill=k.shade(color(parent), 0.2))
