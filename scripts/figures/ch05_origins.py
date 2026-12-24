"""Figure 5.6: cell lineages of an inherited, a de novo and a somatic variant. Schematic."""
import kit as k
from ch05_common import CHANGE_EDGE, arrow

CX = (70.0, 212.6, 355.0)
CELL_FILL = k.PALE
AMBER_EDGE = k.shade(k.AMBER, 0.2)


def nucleus(c, x, y, has, r=3.0):
    if has:
        c.circle(x, y, r + 0.3, fill=k.ORANGE, stroke=CHANGE_EDGE, width=1.0)
    else:
        c.circle(x, y, r, fill=k.WHITE, stroke=k.GRAY, width=k.LW)


def cell(c, x, y, has, r=6.5, extra=0):
    c.circle(x, y, r, fill=CELL_FILL, stroke=k.GRAY, width=k.LW)
    nucleus(c, x, y, has)
    for dx, dy in ((-4.6, -3.2), (4.6, 3.2))[:extra]:
        c.circle(x + dx, y + dy, 1.4, fill=k.INK)


def egg(c, x, y):
    c.circle(x, y, 11, fill=CELL_FILL, stroke=k.BLUE, width=1.8)
    nucleus(c, x, y, False)


def sperm(c, x, y, has):
    c.path(f"M{k.num(x)} {y - 6} c-4 -3 3 -5 0 -8 c-3 -3 1 -4 0 -6", stroke=AMBER_EDGE, width=1.0)
    c.ellipse(x, y, 5, 6.5, fill=CELL_FILL, stroke=k.AMBER, width=1.5)
    nucleus(c, x, y, has, 2.4)


def edge(c, x0, y0, x1, y1):
    c.line(x0, y0, x1, y1, stroke=k.MIDGRAY, width=k.LW)


def column(c, i, key, title):
    cx = CX[i]
    father = key == "a"                      # father's body cells
    sperms = {"a": (1, 0, 1, 0), "b": (0, 0, 1, 0), "c": (0, 0, 0, 0)}[key]
    child = key != "c"
    with c.group(f"tree-{key}"):
        c.panel(cx - 66, 12, key)
        c.text(cx - 54, 12, title, size=k.FS_LARGE, weight="bold")
        with c.group("parents"):
            c.text(cx - 34, 30, "father", anchor="middle", size=k.FS_SMALL)
            c.text(cx + 36, 30, "mother", anchor="middle", size=k.FS_SMALL)
            for j in range(3):
                cell(c, cx - 50 + 16 * j, 42, father)
            sx = [cx - 55 + 14 * j for j in range(4)]
            for x, has in zip(sx, sperms):
                sperm(c, x, 75, has)
            c.text(cx - 34, 95, "sperm", anchor="middle", size=k.FS_SMALL)
            egg(c, cx + 36, 66)
            c.text(cx + 36, 90, "egg", anchor="middle", size=k.FS_SMALL)
            arrow(c, [(sx[2] + 2, 83), (cx - 8, 107)], curve=False, width=1.0, head=4.5)
            arrow(c, [(cx + 29, 76), (cx + 8, 107)], curve=False, width=1.0, head=4.5)
        with c.group("embryo"):
            y1, y2, y3 = 140, 166, 202
            for x in (cx - 24, cx + 16):
                edge(c, cx, 115, x, y1)
            for x in (cx - 44, cx - 12):
                edge(c, cx - 24, y1, x, y2)
                for xx in (x - 8, x + 8):
                    edge(c, x, y2, xx, y3)
            gx = cx + 42
            edge(c, cx + 16, y1, gx, y2 + 4)
            c.rect(cx + 19, 154, 46, 79, stroke=k.INK, width=1.0, rx=8, stroke_dasharray="1 2.6", stroke_linecap="round")
            gam = [(gx - 11, 201), (gx + 11, 201), (gx - 11, 219), (gx + 11, 219)]
            for x, y in gam[:2]:
                edge(c, gx, y2 + 4, x, y)
            cell(c, cx, 115, child, r=9)
            c.text(cx + 13, 113, "fertilized", size=k.FS_SMALL)
            c.text(cx + 13, 123, "egg", size=k.FS_SMALL)
            for x in (cx - 24, cx + 16):
                cell(c, x, y1, child)
            for x in (cx - 44, cx - 12):
                cell(c, x, y2, child)
            body = [cx - 52, cx - 36, cx - 20, cx - 4]
            for x in body:
                cell(c, x, y3, child)
            cell(c, gx, y2 + 4, child)
            for n, (x, y) in enumerate(gam):
                cell(c, x, y, child and n in (0, 3))
            c.text(gx, 244, "eggs or sperm", anchor="middle", size=k.FS_SMALL)
        if key != "c":
            c.text(cx - 28, 219, "body cells", anchor="middle", size=k.FS_SMALL)
        else:
            somatic(c, cx)
        with c.group("next-generation"):
            gx = cx + 42
            arrow(c, [(gx, 249), (gx, 283)], curve=False, width=1.2, head=5.5, stroke=k.INK)
            if key == "c":
                for d in (-5, 5):
                    c.line(gx - 5, 266 - d, gx + 5, 266 + d, stroke=k.INK, width=1.8)
            c.text(gx + 22, 295, "cannot be passed on" if key == "c" else "can be passed on",
                   anchor="end", size=k.FS, weight="bold")


def somatic(c, cx):
    """One skin cell gains the variant; its clone collects more."""
    with c.group("clone"):
        x = cx - 52
        c.text(x + 15, 219, "one skin cell", size=k.FS_SMALL)
        c.text(x + 15, 229, "gains it", size=k.FS_SMALL)
        for xx in (cx - 58, cx - 36):
            edge(c, x, 202, xx, 242)
        for xx, yy in ((cx - 63, 268), (cx - 47, 268)):
            edge(c, cx - 58, 242, xx, yy)
        for xx in (cx - 30, cx - 14):
            edge(c, cx - 36, 242, xx, 268)
        cell(c, x, 202, True)
        cell(c, cx - 58, 242, True, r=7)
        cell(c, cx - 36, 242, True, r=7, extra=1)
        cell(c, cx - 63, 268, True, r=7)
        cell(c, cx - 47, 268, True, r=7)
        cell(c, cx - 30, 268, True, r=7, extra=1)
        cell(c, cx - 14, 268, True, r=7, extra=2)
        c.text(cx - 38, 288, "its clone", size=k.FS_SMALL, anchor="middle")


def main():
    c = k.Canvas(k.FULL, 330)
    for i, (key, title) in enumerate((("a", "inherited"), ("b", "de novo"), ("c", "somatic"))):
        column(c, i, key, title)
    for x in (141.3, 283.8):
        c.line(x, 4, x, 300, stroke=k.LIGHTGRAY, width=k.LW_THIN)
    with c.group("key"):
        y = 317
        cell(c, 40, y, True)
        c.text(50, y + 3, "carries the variant", size=k.FS_SMALL)
        cell(c, 170, y, False)
        c.text(180, y + 3, "does not carry it", size=k.FS_SMALL)
        cell(c, 298, y, True, r=7, extra=2)
        c.text(309, y + 3, "black dots, more variants", size=k.FS_SMALL)
    c.save("assets/svg/ch05-origins.svg")


if __name__ == "__main__":
    main()
