"""Figure 9.1: a, Cas9 and its guide find a site in the BCL11A erythroid enhancer; b, the cut; c, two repairs.

Sequence and positions: see ch09_common.py. Shares under c: about 80% of alleles edited at this site
(FDA advisory committee briefing document BLA125787, mean 80%, n = 10, SD 6%); 19% of alleles modified by
template copying at HBB (Dever et al. 2016). The two lost letters and the new letters in c are examples.
"""
import ch09_common as h
import kit as k
from ch04_common import rich

STEP = 11.4
SITE = [("protospacer", "2", 60495264, 60495283, -1), ("PAM", "2", 60495261, 60495263, -1),
        ("cut between", "2", 60495266, 60495267, -1), ("GATA1 motif TGATAA", "2", 60495265, 60495270, 1)]


def data():
    h.write("ch09-target.csv",
            ["Guide sgRNA-1617 (Cancellieri 2023, doi 10.1038/s41588-022-01257-y) placed on GRCh38 with Ensembl REST,"
             " read 2026-12-24; strand is that of the chromosome"],
            ["feature", "chromosome", "start", "end", "strand", "sequence"],
            [[*r, s] for r, s in zip(SITE, (h.SPACER, h.PAM, "", "TGATAA"))])


def x_of(i, x0=22.0, step=STEP):
    return x0 + step * (i + 0.5)


def cas9(c, x1, x2):
    """Outline whose sides run between two letter columns."""
    w = x2 - x1
    d = (f"M{k.num(x1)} 56 C{k.num(x1)} 26 {k.num(x1 + 60)} 14 {k.num(x1 + w * 0.52)} 14 "
         f"C{k.num(x2 - 50)} 14 {k.num(x2)} 30 {k.num(x2)} 56 L{k.num(x2)} 98 "
         f"C{k.num(x2)} 128 {k.num(x2 - 60)} 135 {k.num(x1 + w * 0.5)} 136 "
         f"C{k.num(x1 + 60)} 136 {k.num(x1)} 128 {k.num(x1)} 98 Z")
    with c.group("cas9"):
        c.path(d, fill=k.tint(k.GREEN, 0.9), stroke=h.PROT_EDGE, width=1.1)


def find(c):
    n = len(h.TOP)
    xs = [x_of(i) for i in range(n)]
    a, b = h.N0, h.N0 + 20          # opened stretch
    closed_top, open_top, bottom = 74.0, 49.0, 104.0
    guide = 86.0
    left, right = xs[a] - STEP / 2, xs[b - 1] + STEP / 2
    cas9(c, xs[a - 2] - STEP / 2, xs[b + 3] + STEP / 2)
    seed = xs[b - 10] - STEP / 2
    with c.group("seed"):
        c.rect(seed, guide - 11, right - seed, bottom - guide + 15, fill=k.LIGHTGRAY, rx=2)
    # backbones
    h.backbone(c, [(xs[0] - 6, closed_top - 10), (left - 8, closed_top - 10), (left + 8, open_top - 10),
                   (right - 6, open_top - 10), (right + 3, closed_top - 10), (xs[-1] + 6, closed_top - 10)])
    h.backbone(c, [(xs[0] - 6, bottom + 5), (xs[-1] + 6, bottom + 5)])
    # guide RNA with a schematic of its scaffold
    end = right - 0.5
    with c.group("guide-rna"):
        h.tube(c, f"M{k.num(left)} {guide - 8} L{k.num(end - 3)} {guide - 8} "
                  f"C{k.num(end + 3)} {guide - 8} {k.num(end)} 112 {k.num(end)} 122 "
                  f"C{k.num(end)} 133 {k.num(end + 22)} 127 {k.num(end + 30)} 140 "
                  f"C{k.num(end + 40)} 156 {k.num(end + 58)} 140 {k.num(end + 45)} 132 "
                  f"C{k.num(end + 36)} 127 {k.num(end + 58)} 116 {k.num(end + 66)} 128", k.ORANGE, 2.0, h.RNA_EDGE)
    opened = list(range(a, b))
    h.letters(c, [xs[i] for i in opened], open_top, h.TOP[a:b])
    outside = [i for i in range(n) if i not in opened]
    for i in outside:
        h.letters(c, [xs[i]], closed_top, h.TOP[i])
    h.letters(c, [xs[i] for i in opened], guide, h.SPACER.replace("T", "U"), fill=k.shade(k.ORANGE, 0.35))
    h.letters(c, xs, bottom, h.comp(h.TOP))
    h.rungs(c, [xs[i] for i in opened], guide + 2.5, bottom - 8.5, stroke=k.GRAY)
    h.rungs(c, [xs[i] for i in outside], closed_top + 4, bottom - 10)
    with c.group("pam-box"):
        c.rect(xs[b] - STEP / 2, closed_top - 8, 3 * STEP, 10.5, stroke=k.INK, width=1.1)
    with c.group("labels"):
        c.text(xs[0] - 11, closed_top + 3, "5′", anchor="end")
        c.text(xs[-1] + 11, closed_top + 3, "3′")
        c.text(xs[0] - 11, bottom + 3, "3′", anchor="end")
        c.text(xs[-1] + 11, bottom + 3, "5′")
        c.text(xs[a] + 74, 30, "Cas9 protein", anchor="middle")
        c.text(xs[b + 1], 62, "PAM", anchor="middle", weight="bold")
        c.text((seed + right) / 2, 122, "seed", anchor="middle")
        c.text(end - 8, 150, "guide RNA", anchor="end")


def cut(c, y):
    """Both strands cut, blunt ends."""
    gap = 18.0
    n = len(h.TOP)
    xs = [x_of(i, 13) + (gap if i >= h.CUT else 0) for i in range(n)]
    mid = xs[h.CUT - 1] + (STEP + gap) / 2
    top, bot = y, y + 17
    for lo, hi in ((0, h.CUT), (h.CUT, n)):
        x1, x2 = xs[lo] - STEP / 2 - (1 if lo == 0 else 0), xs[hi - 1] + STEP / 2
        h.backbone(c, [(x1, top - 10), (x2, top - 10)])
        h.backbone(c, [(x1, bot + 5), (x2, bot + 5)])
    h.letters(c, xs, top, h.TOP)
    h.letters(c, xs, bot, h.comp(h.TOP))
    h.rungs(c, xs, top + 3, bot - 9)
    with c.group("cut-marks"):
        yy = top - 13
        c.path(k.pts([(mid - 4, yy - 6), (mid + 4, yy - 6), (mid, yy + 2)], True), stroke="none", fill=k.INK)
    with c.group("labels"):
        c.text(mid, top - 27, "cut", anchor="middle")
        pam = xs[h.N0 + 20] - STEP / 2
        c.rect(pam, top - 8, 3 * STEP, 11, stroke=k.INK, width=1.1)
        c.text(pam + 1.5 * STEP, bot + 19, "PAM", anchor="middle", weight="bold")
        x1, x2 = xs[h.CUT] - STEP / 2 + 1, pam - 1
        c.bracket(x1, top - 15, x2, top - 15)
        c.text((x1 + x2) / 2 + 3, top - 22, "3 letters", anchor="middle")
        m1, m2 = xs[h.MOTIF[0]] - STEP / 2 + 1, xs[h.MOTIF[1] - 1] + STEP / 2 - 1
        yy = bot + 12
        c.path(k.pts([(m1, yy - 3), (m1, yy), (m2, yy), (m2, yy - 3)]), stroke=k.INK, width=k.LW)
        c.text((m1 + m2) / 2, yy + 11, "GATA1 site", anchor="middle")


def share(c, x, y, value, label):
    """Short bar on a 0 to 100% frame."""
    w = 120.0
    with c.group("share-bar"):
        c.rect(x, y, w, 7, fill=k.PALE, stroke=k.GRAY, width=k.LW_THIN)
        c.rect(x, y, w * value / 100, 7, fill=k.GRAY)
        c.text(x + w + 6, y + 6.5, label, weight="bold")


def repair(c, y):
    step = 11.4
    lo, hi = h.N0 + 9, h.N0 + 23
    seq = h.TOP[lo:hi]
    cut_at = h.CUT - lo

    def duplex(x0, yy, top, marked=(), bmarked=(), bottom=None):
        xs = [x0 + step * (i + 0.5) for i in range(len(top))]
        h.backbone(c, [(x0 - 1, yy - 10), (xs[-1] + step / 2 + 1, yy - 10)])
        h.backbone(c, [(x0 - 1, yy + 20), (xs[-1] + step / 2 + 1, yy + 20)])
        bottom = bottom or h.comp(top.replace("–", "A"))
        h.letters(c, xs, yy, top, marked=marked)
        h.letters(c, xs, yy + 15, bottom, marked=bmarked)
        h.rungs(c, xs, yy + 3, yy + 7)
        return xs

    # end joining: two letters lost
    left = 22.0
    with c.group("end-joining"):
        lost = (cut_at - 1, cut_at)
        top = "".join("–" if i in lost else b for i, b in enumerate(seq))
        bot = "".join("–" if i in lost else h.comp(b) for i, b in enumerate(seq))
        c.text(left, y - 43, "end joining", size=k.FS_LARGE, weight="bold")
        c.text(left, y - 31, "2 letters lost")
        duplex(left, y + 6, top, marked=lost, bmarked=lost, bottom=bot)
        share(c, left, y + 42, 80, "about 80%")
        c.text(left, y + 61, "of alleles edited at this site")

    # homology-directed repair: new letters copied from a template
    left = 219.0
    new = {cut_at - 2: "G", cut_at - 1: "C", cut_at: "G", cut_at + 1: "T"}
    top = "".join(new.get(i, b) for i, b in enumerate(seq))
    with c.group("homology-directed-repair"):
        c.text(left, y - 43, "homology-directed repair", size=k.FS_LARGE, weight="bold")
        c.text(left, y - 31, "new letters copied from a template")
        xs = [left + step * (i + 0.5) for i in range(len(seq))]
        with c.group("template"):
            h.backbone(c, [(left - 1, y - 22), (xs[-1] + step / 2 + 1, y - 22)])
            h.letters(c, xs, y - 11, top, marked=tuple(new))
        duplex(left, y + 16, top, marked=tuple(new), bmarked=tuple(new))
        mid = (xs[cut_at - 1] + xs[cut_at]) / 2
        h.arrow(c, [(mid, y - 7), (mid, y + 4)], curve=False, head=4)
        c.text(left + step * len(seq) + 6, y - 11, "template")
        share(c, left, y + 46, 19, "19%")
        rich(c, left, y + 65, [("of alleles, measured at ", False), ("HBB", True)])


def main():
    h.args()
    data()
    c = k.Canvas(k.FULL, 374)
    c.panel(3, 11, "a")
    find(c)
    c.panel(3, 172, "b")
    cut(c, 197)
    c.panel(3, 261, "c")
    repair(c, 298)
    c.save("assets/svg/ch09-crispr-steps.svg")


if __name__ == "__main__":
    main()
