"""Figure A2.4: the same kind of variant in four settings.

Mirshahi et al. (2022), Am J Hum Genet 109:2018 (CC BY 4.0), Results: HNF1A, diabetes by age 40; GCK, mild
hyperglycemia. Values typed in below; HNF1A carriers per group from the same paper.
"""
import a2_common as h
import kit as k

# row label, HNF1A (value, low, high, carriers), GCK (value, low, high)
ROWS = [("referred patients", (98, 97, 99, 661), (97, 96, 98)),
        ("their relatives", (86, 83, 89, 622), (96, 94, 98)),
        ("US health system", (49, 25, 78, 14), (89, 71, 98)),
        ("UK Biobank", (32, 17, 55, 22), (96, 90, 99))]
X0, X1 = 84.0, 210.0
TOP, PITCH = 52.0, 32.0


def X(v):
    return X0 + (X1 - X0) * v / 100


def main():
    h.args()
    h.write("a2-setting.csv",
            ["Mirshahi et al. 2022, percent of carriers affected with 95% CI; HNF1A diabetes by age 40,",
             "GCK mildly raised blood sugar; carriers are HNF1A carriers; read 2026-12-24"],
            ["group", "gene", "percent", "ci_low", "ci_high", "carriers"],
            [[g, "HNF1A", *a] for g, a, _ in ROWS] + [[g, "GCK", *b, ""] for g, _, b in ROWS])
    c = k.Canvas(k.NARROW, 7 * k.CM)

    def gene(x, y, name, rest):
        c.add(f'<text x="{k.num(x)}" y="{k.num(y)}" font-family="{k.SANS}" font-size="{k.FS_SMALL}" '
              f'fill="{k.INK}"><tspan font-style="italic">{name}</tspan>{rest}</text>')

    with c.group("key"):
        c.circle(8, 8.5, 2.9, fill=k.BLUE)
        gene(15, 11.5, "HNF1A", ", diabetes by age 40")
        c.circle(8, 20.5, 2.7, fill=k.WHITE, stroke=k.INK, width=k.LW)
        gene(15, 23.5, "GCK", ", mildly raised blood sugar")
    gene(218, 25, "HNF1A", "")
    c.text(218, 35, "people", size=k.FS_SMALL)
    bottom = TOP + PITCH * 3 + 15
    for i, (label, a, b) in enumerate(ROWS):
        y = TOP + PITCH * i
        if i % 2 == 0:
            c.rect(4, y - 14, k.NARROW - 8, 29, fill=k.PALE)
        c.text(X0 - 6, y + 3, label, size=k.FS_SMALL, anchor="end")
        with c.group(f"row-{i + 1}"):
            h.hbar(c, X(a[1]), X(a[2]), y - 4.5, color=k.BLUE, width=k.LW_DATA)
            c.circle(X(a[0]), y - 4.5, 2.9, fill=k.BLUE)
            h.hbar(c, X(b[1]), X(b[2]), y + 4.5, color=k.INK)
            c.circle(X(b[0]), y + 4.5, 2.6, fill=k.WHITE, stroke=k.INK, width=k.LW)
        c.text(242, y - 1.5, f"{a[3]:,}", size=k.FS_SMALL, anchor="end")
    h.axes(c, X0, bottom, X1, TOP - 15, X, None, xticks=range(0, 101, 25), xfmt=lambda v: f"{v}%")
    c.text((X0 + X1) / 2, bottom + 24, "people with a variant who are affected", anchor="middle")
    c.save("assets/svg/a2-setting.svg")


if __name__ == "__main__":
    main()
