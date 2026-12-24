"""Figure 8.3: a fictional laboratory report of a carrier test, with its six parts explained in the margin.

Variant names follow NM_000518.5 (HBB); parts of a report as in richards2015. The wording of the six parts
follows components/strings.js "readReport", with the test line and the limitations made more exact.
"""
import kit as k
from ch04_common import rich

L, R = 8.0, 291.0          # the document
TX = 30.0                  # text in the document
MX = 303.0                 # margin notes
HBB = ("HBB", True)


def body(c, x, y, rows, size=k.FS_SMALL, **a):
    """Rows of rich text; each row is a list of (text, italic) pieces."""
    for i, row in enumerate(rows):
        rich(c, x, y + 10.0 * i, row, size=size, **a)


def part(c, y, letter, title, note):
    """Heading of one part, its letter, and the explanation in the margin."""
    c.text(14, y, letter, size=k.FS_PANEL, weight="bold")
    c.text(TX, y, title, size=k.FS_LARGE, weight="bold")
    c.line(R, y - 3, MX - 4, y - 3, stroke=k.GRAY, width=k.LW_THIN, stroke_dasharray="2 1.5")
    body(c, MX, y, note, size=k.FS_SMALL, fill=k.GRAY)


def rule(c, y):
    c.line(TX, y, R - 8, y, stroke=k.LIGHTGRAY, width=k.LW_THIN)


def t(*rows):
    return [[(s, False)] for s in rows]


def main():
    c = k.Canvas(k.FULL, 13 * k.CM)
    with c.group("banner"):
        c.rect(L, 3, R - L, 17, fill=k.tint(k.ORANGE, 0.85), stroke=k.ORANGE, width=k.LW_THIN)
        c.text((L + R) / 2, 15, "FICTIONAL – FOR LEARNING", size=k.FS_LARGE, anchor="middle", weight="bold")
    with c.group("document"):
        c.rect(L, 3, R - L, 362, stroke=k.GRAY, width=k.LW_THIN)
        c.text(TX, 31, "Example Genetics Laboratory (fictional)", size=k.FS_SMALL, fill=k.GRAY)
        c.text(TX, 44, "Carrier screening report", size=k.FS_PANEL, weight="bold")
        c.text(R - 8, 44, "Woman, age 29 (fictional)", size=k.FS_SMALL, anchor="end")
        c.line(TX, 49, R - 8, 49, stroke=k.INK, width=k.LW)
    with c.group("part-test"):
        part(c, 61, "a", "Patient and test", t("She was tested", "because her brother", "has β-thalassemia."))
        body(c, TX, 72, [[("Carrier screening", False)],
                         [("Sequencing of the whole ", False), HBB, (" gene, including introns", False)],
                         [("and promoter, and a check for large deletions", False)]])
    rule(c, 97)
    with c.group("part-result"):
        part(c, 109, "b", "Result", t("The standard name of", "the variant. She has", "one changed copy and", "one usual copy."))
        table = [("gene", [HBB]), ("reference sequence", [("NM_000518.5", False)]),
                 ("variant in the DNA", [("c.118C>T", False)]), ("change in the protein", [("p.(Gln40Ter)", False)]),
                 ("exon", [("2", False)]), ("copies", [("one (heterozygous)", False)]),
                 ("condition", [("β-thalassemia", False)]), ("inheritance", [("autosomal recessive", False)]),
                 ("class", [("pathogenic", False)])]
        with c.group("result-table"):
            top, row, split = 114.0, 10.8, 137.0
            end = top + row * len(table)
            c.rect(TX, top, split - TX, end - top, fill=k.PALE)
            c.rect(TX, top, R - 8 - TX, end - top, stroke=k.MIDGRAY, width=k.LW_THIN)
            c.line(split, top, split, end, stroke=k.MIDGRAY, width=k.LW_THIN)
            for i, (name, value) in enumerate(table):
                y = top + row * i
                if i:
                    c.line(TX, y, R - 8, y, stroke=k.LIGHTGRAY, width=k.LW_THIN)
                c.text(TX + 5, y + 8.3, name, size=k.FS_SMALL)
                rich(c, split + 6, y + 8.3, value, size=k.FS_SMALL)
    with c.group("part-class"):
        part(c, 225, "c", "Classification", t("One of five classes,", "pathogenic to benign"))
        body(c, TX, 236, t("Pathogenic. The evidence that it causes disease is strong."))
    rule(c, 242)
    with c.group("part-interpretation"):
        part(c, 254, "d", "Interpretation", t("What the result", "means for her"))
        body(c, TX, 265, t("This individual is a carrier of β-thalassemia.", "Carriers are usually healthy."))
    rule(c, 280)
    with c.group("part-limitations"):
        part(c, 292, "e", "Limitations", t("What the method", "cannot find, and", "what that means"))
        body(c, TX, 303, t("This test does not read other genes or distant control regions.",
                           "It can miss some rearranged DNA. A negative result reduces",
                           "but does not remove the chance of being a carrier."))
    rule(c, 328)
    with c.group("part-recommendation"):
        part(c, 340, "f", "Recommendation", t("A counselor explains", "the choices and does", "not make them"))
        body(c, TX, 351, t("Genetic counseling is recommended.", "Carrier testing of the partner is recommended."))
    c.save("assets/svg/ch08-report.svg")


if __name__ == "__main__":
    main()
