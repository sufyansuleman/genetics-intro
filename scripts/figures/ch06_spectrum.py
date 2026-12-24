"""Figure 0.3: traits ordered by what differences between people mainly come from (schematic, no data)."""
import kit as k

c = k.Canvas(k.FULL, 160)
X0, X1, TOP, BOT = 10, 415, 108, 154
RED = "#B03A2E"
X_THAL, X_HEIGHT, X_DIAB, X_LANG = 52, 178, 262, 372

# ------------------------------------------------------------- the two wedges
with c.group("wedge-genes"):
    c.path(k.pts([(X0, TOP), (X1 - 4, BOT), (X0, BOT)], True), stroke=k.shade(k.BLUE, 0.3), fill=k.BLUE)
    c.text(X0 + 8, BOT - 8, "differences between genes", size=9, fill=k.WHITE, weight="bold")
with c.group("wedge-environments"):
    tri = [(X0 + 4, TOP), (X1, TOP), (X1, BOT)]
    c.path(k.pts(tri, True), stroke=k.GRAY, fill=k.LIGHTGRAY)
    slope = (BOT - TOP) / (X1 - X0 - 4)
    row, y = 0, TOP + 3.5
    while y < BOT:
        x = X0 + 8 + (row % 2) * 4
        while x < X1 - 2:
            in_text = x > 232 and y < TOP + 17
            if y < TOP + slope * (x - X0 - 4) - 2 and not in_text:
                c.circle(x, y, 1.0, fill=k.GRAY)
            x += 8
        y += 5.5
        row += 1
    c.text(X1 - 7, TOP + 12, "differences between environments", size=9, anchor="end", weight="bold")


def label(x, name):
    c.text(x, 80, name, anchor="middle", size=9)
    c.leader([(x, 85), (x, TOP)])


# ------------------------------------------------------------- red blood cells
with c.group("red-blood-cells"):
    c.circle(X_THAL - 17, 46, 16, fill=k.tint(RED, 0.2), stroke=k.shade(RED, 0.3), width=1.0)
    c.circle(X_THAL - 17, 46, 7.5, fill=k.tint(RED, 0.5))
    c.circle(X_THAL + 18, 52, 13, fill=k.tint(RED, 0.72), stroke=k.shade(RED, 0.1), width=1.0)
    c.circle(X_THAL + 18, 52, 8.5, fill=k.tint(RED, 0.92))
    c.circle(X_THAL + 18, 52, 2.8, fill=k.tint(RED, 0.6))
label(X_THAL, "β-thalassemia")

# ------------------------------------------------------------- adults of different height
SKIN = "#8A8A8A"


def person(x, h, foot=66):
    s = h / 50
    with c.group("person", transform=f"translate({k.num(x)} {foot}) scale({k.num(s)})"):
        c.circle(0, -45, 5, fill=SKIN)
        c.path("M-3.5 -38.5 L3.5 -38.5 Q8 -38.5 8 -33 L8 -20 Q8 -18.5 6.5 -18.5 Q5 -18.5 5 -20 L5 -32 L4.5 -32 "
               "L4.5 -1.5 Q4.5 0 2.7 0 Q1 0 1 -1.5 L0.6 -19 L-0.6 -19 L-1 -1.5 Q-1 0 -2.7 0 Q-4.5 0 -4.5 -1.5 "
               "L-4.5 -32 L-5 -32 L-5 -20 Q-5 -18.5 -6.5 -18.5 Q-8 -18.5 -8 -20 L-8 -33 Q-8 -38.5 -3.5 -38.5 Z",
               stroke="none", fill=SKIN)


with c.group("adults"):
    for dx, h in ((-20, 50), (0, 58), (20, 54)):
        person(X_HEIGHT + dx, h)
    c.line(X_HEIGHT - 31, 66.4, X_HEIGHT + 31, 66.4, stroke=k.GRAY, width=k.LW_THIN)
label(X_HEIGHT, "height")

# ------------------------------------------------------------- blood drop with sugar
with c.group("blood-drop"):
    x = X_DIAB - 6
    c.path(f"M{x} 14 C{x + 6} 27 {x + 18} 37 {x + 18} 49 C{x + 18} 59 {x + 10} 67 {x} 67 "
           f"C{x - 10} 67 {x - 18} 59 {x - 18} 49 C{x - 18} 37 {x - 6} 27 {x} 14 Z",
           stroke=k.shade(RED, 0.3), width=1.0, fill=k.tint(RED, 0.15))

    def crystal(px, py, s=8):
        edge = k.shade(k.GRAY, 0.3)
        c.path(k.pts([(px, py), (px + 3, py - 3), (px + s + 3, py - 3), (px + s, py)], True), stroke=edge,
               width=k.LW_THIN, fill=k.PALE)
        c.path(k.pts([(px + s, py), (px + s + 3, py - 3), (px + s + 3, py + s - 3), (px + s, py + s)], True),
               stroke=edge, width=k.LW_THIN, fill=k.LIGHTGRAY)
        c.rect(px, py, s, s, fill=k.WHITE, stroke=edge, width=k.LW_THIN)

    crystal(x - 9, 46)
    crystal(x + 2, 52, 7)
    crystal(x + 16, 24, 7)
    crystal(x + 23, 36, 6)
label(X_DIAB, "type 2 diabetes")

# ------------------------------------------------------------- speech bubble
with c.group("speech-bubble"):
    x = X_LANG
    c.path(f"M{x - 22} 20 L{x + 22} 20 Q{x + 31} 20 {x + 31} 29 L{x + 31} 46 Q{x + 31} 55 {x + 22} 55 "
           f"L{x - 6} 55 L{x - 20} 67 L{x - 16} 55 L{x - 22} 55 Q{x - 31} 55 {x - 31} 46 L{x - 31} 29 "
           f"Q{x - 31} 20 {x - 22} 20 Z", stroke=k.INK, width=1.0, fill=k.WHITE, stroke_linejoin="round")
    c.text(x, 41, "hello", size=9, anchor="middle")
label(X_LANG, "first language")

c.save("assets/svg/ch06-spectrum.svg")
