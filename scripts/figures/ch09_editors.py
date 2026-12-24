"""Figure 9.4: a, Cas9, b, a base editor and c, a prime editor on the same stretch of DNA; measured ranges below.

The DNA is the BCL11A enhancer site of Figure 9.1 (ch09_common.py). The edits drawn in b and c are examples of
what each tool can do, not published edits at this site. Schematic; no reagents or methods.

Ranges: Komor et al. 2016 (base editor, window of about five letters, 15 to 75% of cellular DNA changed, indels
at or below 1%; abstract); Anzalone et al. 2019 (prime editor PE3, typically 20 to 50% with 1 to 10% indels, in
HEK293T cells); FDA briefing document BLA125787 (Cas9 end joining at this site, mean 80% of alleles); Dever et
al. 2016 (Cas9 template copying at HBB, 19% of alleles).
"""
import re
import ch09_common as h
import kit as k
from ch04_common import rich

STEP, LO, HI = 8.4, h.N0 + 2, h.N0 + 23     # protospacer letters 3 to 20 and the PAM
SEQ = h.TOP[LO:HI]
TOPY, GUIDEY, BOTY = 56.0, 70.0, 85.0
NICK = 15                                    # 3 letters from the PAM
SPEND = 18                                   # end of the protospacer
X0, RIGHT = 20.0, 244.0                       # DNA of the editor; right-hand column
RANGES = [("Cas9 end joining, BCL11A site", 80, 80, "", ""),
          ("Cas9 template copy, HBB", 19, 19, "", ""),
          ("base editor, four cell lines", 15, 75, 0, 1),
          ("prime editor, HEK293T cells", 20, 50, 1, 10)]


def data():
    h.write("ch09-editors.csv",
            ["percent of alleles or cellular DNA from fda_exacel_bla (80), dever2016 (19), komor2016 and anzalone2019,"
             " as listed in docs/upgrade/ch09.md; different cells and sites"],
            ["editor", "intended_low", "intended_high", "indels_low", "indels_high"], RANGES)


def xs(x0):
    return [x0 + STEP * (i + 0.5) for i in range(len(SEQ))]


def strand(c, x0, y, i1, i2, gid="strand"):
    """Backbone from letter index i1 to i2 (not included), with a little room at a nick."""
    a = x0 + STEP * i1 + (2.5 if i1 else 0)
    b = x0 + STEP * i2 - (2.5 if i2 < len(SEQ) else 0)
    h.backbone(c, [(a, y), (b, y)], w=1.6, gid=gid)


def letters(c, x0, y, seq, first=0, marked=()):
    p = xs(x0)[first:first + len(seq)]
    h.letters(c, p, y, seq, marked=marked, size=k.FS_SMALL)


def protein(c, x, y, rx, ry, gid, fill):
    with c.group(gid):
        c.ellipse(x, y, rx, ry, fill=fill, stroke=h.PROT_EDGE)


def bound(c, x0, top_nick, bottom_nick, top=SEQ, marked=(), guide_tail=""):
    """The editor on the DNA: displaced strand, guide RNA and the strand it pairs with."""
    for y, nick, gid in ((TOPY - 10, top_nick, "top-strand"), (BOTY + 5, bottom_nick, "bottom-strand")):
        for i1, i2 in (((0, NICK), (NICK, len(SEQ))) if nick else ((0, len(SEQ)),)):
            strand(c, x0, y, i1, i2, gid)
    letters(c, x0, TOPY, top, marked=marked)
    letters(c, x0, BOTY, h.comp(SEQ))
    h.rungs(c, xs(x0)[:SPEND], GUIDEY + 3, BOTY - 8, stroke=k.GRAY)
    with c.group("guide-rna"):
        h.tube(c, f"M{k.num(x0 + 1)} {GUIDEY} L{k.num(x0 + SPEND * STEP)} {GUIDEY} {guide_tail}",
               k.ORANGE, 1.6, h.RNA_EDGE)


def plain_tail(x0):
    end = x0 + len(SEQ) * STEP + 3
    return (f"L{k.num(end - 8)} {GUIDEY} Q{k.num(end)} {GUIDEY} {k.num(end)} {GUIDEY + 8} L{k.num(end)} 93 "
            f"Q{k.num(end)} 99 {k.num(end + 6)} 99 "
            f"C{k.num(end + 12)} 99 {k.num(end + 11)} 93 {k.num(end + 19)} 95")


def editor(c, x0, gid, top=33):
    """Body of the editor around the whole stretch."""
    with c.group(gid):
        c.rect(x0 - 8, top, STEP * len(SEQ) + 18, 103 - top, fill=k.tint(k.GREEN, 0.9), stroke=h.PROT_EDGE, rx=17)


def heading(c, letter, name, does):
    c.panel(3, 11, letter)
    c.text(18, 11, name, size=k.FS_LARGE, weight="bold")
    c.text(96, 11, does)


def note(c, rows):
    for i, t in enumerate(rows):
        c.text(RIGHT, 52 + 12 * i, t)


def cas9_panel(c, x0):
    mid = x0 + STEP * len(SEQ) / 2
    heading(c, "a", "Cas9", "cuts both strands")
    editor(c, x0, "cas9")
    bound(c, x0, True, True, guide_tail=plain_tail(x0))
    h.arrow(c, [(218, 70), (238, 70)], curve=False, head=4)
    lost = SEQ[:NICK - 1] + "––" + SEQ[NICK + 1:]
    new = SEQ[:NICK - 2] + "GCGT" + SEQ[NICK + 2:]
    for y, label, top, marked in ((40.0, "end joining", lost, (NICK - 1, NICK)),
                                  (81.0, "template copy", new, tuple(range(NICK - 2, NICK + 2)))):
        c.text(RIGHT + STEP * len(SEQ) / 2, y - 14, label, anchor="middle")
        with c.group("product"):
            strand(c, RIGHT, y - 9, 0, len(SEQ))
            strand(c, RIGHT, y + 16, 0, len(SEQ))
            letters(c, RIGHT, y, top, marked=marked)
            letters(c, RIGHT, y + 11, "".join("–" if b == "–" else k.complement(b) for b in top), marked=marked)


def base_panel(c, x0):
    mid = x0 + STEP * len(SEQ) / 2
    heading(c, "b", "base editor", "nicks one strand")
    editor(c, x0, "cas9-nickase")
    w1, w2 = x0 + STEP, x0 + 6 * STEP            # protospacer letters 4 to 8
    protein(c, (w1 + w2) / 2, 31, 24, 10, "deaminase", k.LIGHTGRAY)
    with c.group("window"):
        c.rect(w1, TOPY - 8.5, w2 - w1, 11.5, fill=k.tint(k.AMBER, 0.55))
    bound(c, x0, False, True, top=SEQ[:2] + "T" + SEQ[3:], marked=(2,), guide_tail=plain_tail(x0))
    c.text((w1 + w2) / 2 + 30, 29, "deaminase")
    note(c, ("works in a window of about five letters", "one C is changed and read as T"))


def prime_panel(c, x0):
    mid = x0 + STEP * len(SEQ) / 2
    heading(c, "c", "prime editor", "nicks one strand")
    editor(c, x0, "cas9-nickase", top=24)
    p = xs(x0)
    first, new_y, tail_y = 8, 37.0, 19.0
    rt_x = p[18]
    protein(c, rt_x, 33, 21, 17, "reverse-transcriptase", k.tint(k.GREEN, 0.6))
    # lower strand whole; upper strand nicked, its free end lifted onto the guide tail
    strand(c, x0, BOTY + 5, 0, len(SEQ), "bottom-strand")
    letters(c, x0, BOTY, h.comp(SEQ))
    with c.group("top-strand"):
        xf = x0 + STEP * first
        h.backbone(c, [(x0, TOPY - 10), (xf - 7, TOPY - 10), (xf - 1, new_y + 4), (x0 + STEP * 19, new_y + 4)],
                   w=1.6, gid="nicked-strand-with-new-letters")
        strand(c, x0, TOPY - 10, NICK, len(SEQ))
    letters(c, x0, TOPY, SEQ[:first - 1])
    letters(c, x0, TOPY, SEQ[NICK:], first=NICK)
    letters(c, x0, new_y - 3, SEQ[first:NICK], first=first)
    letters(c, x0, new_y - 3, "GCGT", first=NICK, marked=(0, 1, 2, 3))
    h.rungs(c, p[:SPEND], GUIDEY + 3, BOTY - 8, stroke=k.GRAY)
    end = x0 + STEP * len(SEQ) + 2.5
    with c.group("guide-rna"):
        h.tube(c, f"M{k.num(x0 + 1)} {GUIDEY} L{k.num(x0 + SPEND * STEP)} {GUIDEY} "
                  f"C{k.num(end + 2)} {GUIDEY} {k.num(end + 2)} 66 {k.num(end + 2)} 50 "
                  f"C{k.num(end + 2)} 28 {k.num(end - 2)} {tail_y} {k.num(end - 12)} {tail_y} "
                  f"L{k.num(xf)} {tail_y}", k.ORANGE, 1.6, h.RNA_EDGE)
    note(c, ("a tail on the guide carries the new letters",
             "reverse transcriptase copies them", "into the nicked strand"))


def chart(c, top):
    x0, w = 160.0, 190.0
    X = lambda v: x0 + w * v / 100
    hatch = c.hatch(k.shade(k.ORANGE, 0.15), 45, 2.6, 0.45, k.tint(k.ORANGE, 0.75))
    with c.group("chart"):
        for v in (0, 25, 50, 75, 100):
            c.line(X(v), top, X(v), top + 90, stroke=k.LIGHTGRAY, width=k.LW_THIN)
            c.text(X(v), top + 101, str(v), size=k.FS_SMALL, anchor="middle")
        c.text(X(50), top + 113, "percent of alleles or of cellular DNA", anchor="middle")
        for i, (name, lo, hi, ilo, ihi) in enumerate(RANGES):
            y = top + 3 + 22 * i
            rich(c, x0 - 8, y + 9, [(p, p in ("HBB", "BCL11A")) for p in re.split("(HBB|BCL11A)", name) if p],
                 anchor="end")
            with c.group("intended"):
                if lo == hi:
                    c.path(k.pts([(X(lo), y - 0.5), (X(lo) + 4, y + 4), (X(lo), y + 8.5), (X(lo) - 4, y + 4)], True),
                           stroke=k.INK, width=k.LW_THIN, fill=k.GRAY)
                    label = "about 80" if lo == 80 else str(lo)
                else:
                    c.rect(X(lo), y, X(hi) - X(lo), 8, fill=k.GRAY, stroke=k.INK, width=k.LW_THIN)
                    label = f"{lo}–{hi}"
                c.text(x0 + w + 10, y + 7, label + "%")
            if ihi != "":
                with c.group("indels"):
                    c.rect(X(ilo), y + 10, X(ihi) - X(ilo), 8, fill=hatch, stroke=k.INK, width=k.LW_THIN)
                    c.text(x0 + w + 10, y + 17, f"indels {ilo}–{ihi}%" if ilo else f"indels up to {ihi}%")
    with c.group("key"):
        y = top + 118
        c.rect(x0, y, 14, 8, fill=k.GRAY, stroke=k.INK, width=k.LW_THIN)
        c.text(x0 + 19, y + 7, "intended edit")
        c.rect(x0 + 100, y, 14, 8, fill=hatch, stroke=k.INK, width=k.LW_THIN)
        c.text(x0 + 119, y + 7, "unwanted indels")


def main():
    h.args()
    data()
    c = k.Canvas(k.FULL, 450)
    for i, panel in enumerate((cas9_panel, base_panel, prime_panel)):
        with c.group("panel", transform=f"translate(0 {107 * i})"):
            panel(c, X0)
    chart(c, 322)
    c.save("assets/svg/ch09-editors.svg")


if __name__ == "__main__":
    main()
