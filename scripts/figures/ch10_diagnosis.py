"""Figure 10.2: how the diagnosis is made. a blood count, b hemoglobin fractions, c DNA traces.

``--check`` downloads NM_000518.5 from NCBI and compares the drawn letters with it.
"""
import argparse
import math
import tempfile
import urllib.request

import kit as k
from ch05_common import CDS, CHANGE_EDGE, PROT_EDGE, codons
from ch06_common import AGENT, axes, read, write, ylabel

SEQ = "TGGACCCAGAGGTTC"      # letters 112 to 126 of the coding sequence, codons 38 to 42
FIRST, CHANGED = 112, 118    # c.118C>T
assert CDS[FIRST - 1:FIRST - 1 + len(SEQ)] == SEQ and CDS[CHANGED - 1] == "C"
assert codons(CDS, 40, 40) == ["CAG"]

p = argparse.ArgumentParser()
p.add_argument("--check", action="store_true")
if p.parse_args().check:
    url = ("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=nuccore&id=NM_000518.5"
           "&rettype=fasta_cds_na&retmode=text")
    with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": AGENT}), timeout=40) as r:
        ref = "".join(r.read().decode().split("\n")[1:])
    assert ref[FIRST - 1:FIRST - 1 + len(SEQ)] == SEQ, "letters differ from NM_000518.5"
    print("letters 112 to 126 agree with NM_000518.5")

# ------------------------------------------------------------------ data files
write("ch10-blood-count.csv",
      ["Sources: reference interval (2.5th to 97.5th percentile, 7 to 9 months) Hamid 2021 table 3; severe "
       "beta-thalassemia limits Galanello 2010; carriers mean and SD, age 3 to 58 years, Gorakshakar 2009; "
       "girl IV-4 illustrative value of an invented case"],
      ["group", "mcv", "mcv_low", "mcv_high", "hb", "hb_low", "hb_high"],
      [["reference", "", 71.2, 84.4, "", 10.0, 13.1], ["severe", "", 50, 70, "", "", 7],
       ["carriers", 62.84, 57.02, 68.66, 11.60, 9.85, 13.35], ["girl", 62, "", "", 5.8, "", ""]])
write("ch10-hemoglobin-fractions.csv",
      ["Sources: percent of hemoglobin; no variant and carrier HbF and HbA2 from Gorakshakar 2009 (HbA by "
       "subtraction); girl IV-4 illustrative values of an invented case"],
      ["group", "hbf", "hba", "hba2"],
      [["no variant", 1.0, 96.4, 2.6], ["carrier", 1.2, 93.8, 5.0], ["girl IV-4, illustrative", 95, 0, 5]])

c = k.Canvas(k.FULL, 344)


def sub2(x, y, before, after="", anchor="start", weight=None):
    """Text with HbA2 written with a lowered 2 (both sizes at least 8 pt)."""
    a = f' text-anchor="{anchor}"' if anchor != "start" else ""
    c.add(f'<text x="{k.num(x)}" y="{k.num(y)}" font-family="{k.SANS}" font-size="9" fill="{k.INK}"{a} '
          f'xml:space="preserve">{before}<tspan dy="2" font-size="8">2</tspan>'
          f'<tspan dy="-2">{after or "&#8203;"}</tspan></text>')


# ------------------------------------------------------------------ a: blood count
bc = {r["group"]: r for r in read("ch10-blood-count.csv")}
X0, X1, Y0, Y1 = 32, 196, 152, 18


def px(v):
    return X0 + (v - 45) / 45 * (X1 - X0)


def py(v):
    return Y0 - (v - 4) / 11 * (Y0 - Y1)


def val(g, key):
    return float(bc[g][key])


c.panel(2, 11, "a")
with c.group("boxes"):
    r = "reference"
    c.rect(px(val(r, "mcv_low")), py(val(r, "hb_high")), px(val(r, "mcv_high")) - px(val(r, "mcv_low")),
           py(val(r, "hb_low")) - py(val(r, "hb_high")), fill=k.LIGHTGRAY)
    s = "severe"
    c.rect(px(val(s, "mcv_low")), py(val(s, "hb_high")), px(val(s, "mcv_high")) - px(val(s, "mcv_low")),
           Y0 - py(val(s, "hb_high")), fill=c.hatch(k.MIDGRAY, gap=4, width=0.4), stroke=k.GRAY,
           width=k.LW_THIN)
axes(c, X0, Y0, X1, Y1, px, py, xticks=(50, 60, 70, 80, 90), yticks=(4, 6, 8, 10, 12, 14))
c.text((X0 + X1) / 2, Y0 + 23, "mean cell volume (fL)", anchor="middle")
ylabel(c, 9, (Y0 + Y1) / 2, "hemoglobin (g/dL)")
with c.group("carriers"):
    cx, cy = px(val("carriers", "mcv")), py(val("carriers", "hb"))
    c.line(px(val("carriers", "mcv_low")), cy, px(val("carriers", "mcv_high")), cy, width=k.LW_DATA)
    c.line(cx, py(val("carriers", "hb_low")), cx, py(val("carriers", "hb_high")), width=k.LW_DATA)
    c.circle(cx, cy, 3.4, fill=k.WHITE, stroke=k.INK, width=k.LW_DATA)
    c.text(cx, 22, "carriers, mean ± SD", size=k.FS_SMALL, anchor="middle")
    c.text(cx, 31.5, "age 3 to 58 years", size=k.FS_SMALL, anchor="middle")
mx = (px(71.2) + px(84.4)) / 2
c.text(mx, 90, "reference interval", size=k.FS_SMALL, anchor="middle")
c.text(mx, 99.5, "age 7 to 9 months", size=k.FS_SMALL, anchor="middle")
c.text((px(50) + px(70)) / 2, py(7) - 4, "severe β-thalassemia", size=k.FS_SMALL, anchor="middle")
with c.group("girl"):
    gx, gy = px(val("girl", "mcv")), py(val("girl", "hb"))
    c.leader([(px(70) + 4, gy), (gx + 6, gy)], dot=False)
    c.circle(gx, gy, 3.8, fill=k.ORANGE, stroke=CHANGE_EDGE, width=1.2)
    c.text(px(70) + 7, gy + 3, "girl IV-4,", size=k.FS_SMALL)
    c.text(px(70) + 7, gy + 13, "illustrative", size=k.FS_SMALL)

# ------------------------------------------------------------------ b: hemoglobin fractions
c.panel(214, 11, "b")
BX, BW, BH = 222, 196, 17
FILL = {"hbf": k.tint(k.GREEN, 0.45), "hba": k.tint(k.GREEN, 0.8), "hba2": k.shade(k.GREEN, 0.25)}
for i, row in enumerate(read("ch10-hemoglobin-fractions.csv")):
    top = 24 + i * 50
    f = {n: float(row[n]) for n in ("hbf", "hba", "hba2")}
    with c.group("bar"):
        c.text(BX, top - 4, row["group"], weight="bold")
        xx = BX
        for n in ("hbf", "hba", "hba2"):
            w = BW * f[n] / 100
            if w:
                c.rect(xx, top, w, BH, fill=FILL[n], stroke=PROT_EDGE, width=k.LW_THIN)
            xx += w
        ty = top + BH + 12
        if f["hba"]:
            c.text(BX + BW / 2, top + 12, f"HbA {f['hba']:.1f}%", anchor="middle")
            lx = BX + BW * f["hbf"] / 200
            c.leader([(lx, top + BH + 4), (lx, top + BH)], dot=False)
            c.text(BX, ty, f"HbF {f['hbf']:.1f}%")
        else:
            c.text(BX + BW / 2, top + 12, f"HbF {f['hbf']:.0f}%", anchor="middle")
            c.text(BX, ty, "no HbA")
        lx = BX + BW * (1 - f["hba2"] / 200)
        c.leader([(lx, top + BH + 4), (lx, top + BH)], dot=False)
        sub2(BX + BW, ty, "HbA", f" {f['hba2']:.1f}%" if f["hba"] else f" {f['hba2']:.0f}%", anchor="end")
c.text(BX + BW / 2, 174, "share of all hemoglobin", size=k.FS_SMALL, anchor="middle")

# ------------------------------------------------------------------ c: sequence traces
STEP, TX = 22.4, 84


def bx(i):
    return TX + STEP * (i + 0.5)


STYLE = {"A": (k.INK, None), "C": (k.shade(k.GRAY, 0.2), "3.5 2"), "G": (k.GRAY, "1 1.6"),
         "T": (k.GRAY, "5 1.6 1 1.6")}
i_ch = CHANGED - FIRST
ROWS = [("reference", [{"C": 1.0}]), ("one copy", [{"C": 0.5, "T": 0.5}]), ("two copies", [{"T": 1.0}])]
peaks = []
c.panel(2, 190, "c")
c.text(TX + STEP * len(SEQ), 190, "drawn for teaching, not a real recording", size=k.FS_SMALL, anchor="end",
       fill=k.GRAY)
for i in (0, i_ch, len(SEQ) - 1):
    c.text(bx(i), 201, str(FIRST + i), size=k.FS_SMALL, anchor="middle")


def bell(x, base_y, h):
    return k.pts([(x + d / 4, base_y - h * math.exp(-(d / 4) ** 2 / (2 * 3.6 ** 2))) for d in range(-44, 45)])


for r, (name, (var,)) in enumerate(ROWS):
    top = 205 + r * 34
    base = top + 30
    with c.group("trace"):
        c.text(8, top + 10, name, weight="bold")
        if r:
            c.text(8, top + 20, "of the variant", size=k.FS_SMALL)
        c.line(TX, base, TX + STEP * len(SEQ), base, stroke=k.LIGHTGRAY, width=k.LW_THIN)
        for i, b in enumerate(SEQ):
            calls = var if i == i_ch else {b: 1.0}
            # the T is drawn first so that the C peak stays visible on top of it
            for letter, h in sorted(calls.items(), reverse=True):
                j = sorted(calls).index(letter)
                # two peaks at one position are set slightly apart, as in real traces
                off = 0 if len(calls) == 1 else (-2.4 if j == 0 else 2.4)
                changed = i == i_ch and letter == "T"
                d = bell(bx(i) + off, base, 19 * h)
                if changed:
                    c.path(d, stroke=CHANGE_EDGE, width=2.6, stroke_linejoin="round")
                    c.path(d, stroke=k.ORANGE, width=1.3, stroke_linejoin="round")
                else:
                    color, dash = STYLE[letter]
                    c.path(d, stroke=color, width=k.LW_DATA, stroke_dasharray=dash)
                lx = bx(i) + (0 if len(calls) == 1 else (-4.5 if j == 0 else 4.5))
                if changed:
                    c.text(lx, top + 8, letter, size=k.FS_LARGE, anchor="middle", mono=True, weight="bold",
                           fill=k.ORANGE, stroke=CHANGE_EDGE, stroke_width=0.35)
                else:
                    c.text(lx, top + 8, letter, size=k.FS_LARGE, anchor="middle", mono=True)
                peaks.append([name, FIRST + i, letter, h])
write("ch10-traces.csv",
      ["Source: letters 112 to 126 of the HBB coding sequence, NCBI RefSeq NM_000518.5, variant c.118C>T; "
       "peak heights are drawn for teaching, not recorded"],
      ["trace", "position", "letter", "relative_height"], peaks)

with c.group("codon-frame"):
    for n, codon in enumerate(codons(SEQ)):
        a, b = TX + STEP * 3 * n + 3, TX + STEP * 3 * (n + 1) - 3
        mx = (a + b) / 2
        c.path(k.pts([(a, 306), (a, 309), (b, 309), (b, 306)]), stroke=k.GRAY, width=k.LW_THIN)
        c.text(mx, 319, codon, size=k.FS_LARGE, anchor="middle", mono=True)
        c.text(mx, 329, f"codon {38 + n}", size=k.FS_SMALL, anchor="middle")
        if 38 + n == 40:
            c.add(f'<text x="{k.num(mx)}" y="340" font-family="{k.SANS}" font-size="9" fill="{k.INK}" '
                  f'text-anchor="middle" xml:space="preserve"><tspan font-family="{k.MONO}" font-weight="bold" '
                  f'fill="{CHANGE_EDGE}">TAG</tspan> stop</text>')
    c.text(8, 319, "reference codons", size=k.FS_SMALL)
    c.text(8, 340, "with the variant", size=k.FS_SMALL)
c.save("assets/svg/ch10-diagnosis.svg")
