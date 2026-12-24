"""Figure 8.4: the chance of an affected pregnancy before and after each test, as 1,000 squares. Calculation.

Carrier rate in the partner's population 12%. A woman with an affected brother and unaffected parents is a
carrier with chance 2/3. The seven-variant test finds 97.8% of carriers (kountouris2016).
"""
import ch06_common as h
import kit as k
from ch08_common import EDGE

RATE, FOUND = 0.12, 0.978
RESIDUAL = RATE * (1 - FOUND) / (RATE * (1 - FOUND) + 1 - RATE)
CASES = [("before testing", 2 / 3 * RATE / 4, ["before testing"]),
         ("she is a carrier", RATE / 4, ["she is a carrier"]),
         ("both are carriers", 1 / 4, ["both are carriers"]),
         ("she is a carrier, his test is negative", RESIDUAL / 4, ["she is a carrier,", "his test is negative"])]
COLS, ROWS, PITCH, SIDE = 25, 40, 3.7, 3.0


def main():
    c = k.Canvas(k.FULL, 7 * k.CM)
    width = PITCH * COLS
    gap = (k.FULL - 12 - 4 * width) / 3
    out = []
    for i, ((name, p, label), letter) in enumerate(zip(CASES, "abcd")):
        x, top = 6 + i * (width + gap), 38.0
        n = max(round(1000 * p), 1)
        out.append((letter, name, f"{p:.6f}", f"{1000 * p:.2f}", n))
        c.panel(x, 11, letter)
        c.lines(x + 11, 11, label, size=k.FS_SMALL)
        count = f"about {n} of 1,000" if letter == "d" else f"{n} of 1,000"
        c.text(x, 33, count, size=k.FS, weight="bold")
        with c.group(f"grid-{letter}-not-affected"):
            for j in range(n, COLS * ROWS):
                c.rect(x + (j % COLS) * PITCH, top + (j // COLS) * PITCH, SIDE, SIDE, fill=k.LIGHTGRAY)
        with c.group(f"grid-{letter}-affected"):
            for j in range(n):
                c.rect(x + (j % COLS) * PITCH + 0.2, top + (j // COLS) * PITCH + 0.2, SIDE - 0.4, SIDE - 0.4,
                       fill=k.ORANGE, stroke=EDGE, width=0.6)
    with c.group("key"):
        y = 193.0
        c.rect(132, y - 6, 6, 6, fill=k.ORANGE, stroke=EDGE, width=0.8)
        c.text(142, y, "affected pregnancy", size=k.FS_SMALL)
        c.rect(236, y - 6, 6, 6, fill=k.LIGHTGRAY)
        c.text(246, y, "not affected", size=k.FS_SMALL)
    c.save("assets/svg/ch08-risk.svg")
    h.write("ch08-risk.csv",
            ["Calculated chance that a pregnancy is affected with beta-thalassemia. Carrier rate 0.12; her brother "
             "is affected; seven-variant test sensitivity 0.978 (kountouris2016), no false positives."],
            ["panel", "situation", "chance", "per_1000", "squares"], out)
    print(out, RESIDUAL)


if __name__ == "__main__":
    main()
