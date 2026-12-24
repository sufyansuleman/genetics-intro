"""Figure 6.6: the liability threshold model, calculated (no observed data).

Prevalence 5%; correlation in liability between first-degree relatives = half the heritability of 0.72
(willemsen2015). The relatives' curve is the exact distribution under a bivariate normal model.
"""
from statistics import NormalDist

import ch06_common as h
import kit as k

K, H2 = 0.05, 0.72
T = NormalDist().inv_cdf(1 - K)
R = H2 / 2
PATIENT_MEAN = h.phi(T) / K
MEAN = R * PATIENT_MEAN
SD = (1 - R * R * PATIENT_MEAN * (PATIENT_MEAN - T)) ** 0.5


def general(v):
    return h.phi(v)


def relatives(v):
    """Density of the liability of a first-degree relative of an affected person."""
    return h.phi(v) * h.Phi((R * v - T) / (1 - R * R) ** 0.5) / K


def area(f, a, b, n=4000):
    step = (b - a) / n
    return sum(f(a + step * (i + 0.5)) for i in range(n)) * step


def main():
    h.args(None)
    share = {f.__name__: area(f, T, 9.0) for f in (general, relatives)}
    assert abs(area(relatives, -9, 9) - 1) < 1e-6
    print(f"threshold {T:.3f}, patients {PATIENT_MEAN:.3f}, relatives mean {MEAN:.3f} SD {SD:.3f}, shares {share}")
    c = k.Canvas(k.NARROW, 9 * k.CM)
    x0, x1, lo, hi = 14.0, 248.0, -3.0, 4.0
    px = lambda v: x0 + (x1 - x0) * (v - lo) / (hi - lo)
    scale = 190.0  # pt per unit of density
    for f, letter, top, base, name, color in ((general, "a", 11, 108.0, ["general population"], k.GRAY),
                                               (relatives, "b", 126, 222.0, ["first-degree relatives", "of a patient"],
                                                k.BLUE)):
        c.panel(3, top, letter)
        c.lines(14, top, name, size=k.FS)
        curve = [(px(lo + (hi - lo) * i / 280), base - scale * f(lo + (hi - lo) * i / 280)) for i in range(281)]
        tail = [(px(T), base)] + [(px(v), base - scale * f(v)) for v in
                                  [T + (hi - T) * i / 100 for i in range(101)]] + [(px(hi), base)]
        with c.group(f"curve-{letter}"):
            c.path(k.pts(curve + [(px(hi), base), (px(lo), base)], True), stroke="none", fill=k.tint(color, 0.85))
            c.path(k.pts(tail, True), stroke="none", fill=k.tint(k.ORANGE, 0.25))
            c.path(k.pts(curve), stroke=k.shade(color, 0.25), width=1.1, stroke_linejoin="round")
            c.line(x0, base, x1, base, stroke=k.GRAY, width=k.LW_THIN)
        tx = px(2.75)
        c.text(tx, base - 36, f"ill {100 * share[f.__name__]:.0f}%", anchor="middle", size=k.FS)
        c.leader([(tx, base - 33), (px(2.02), base - 6)], stroke=k.INK)
    with c.group("threshold"):
        c.line(px(T), 30, px(T), 222, stroke=k.INK, width=k.LW, stroke_dasharray="4 2.5")
        c.text(px(T), 24, "threshold", anchor="middle", size=k.FS)
    for v in range(-3, 5):
        c.line(px(v), 222, px(v), 225, stroke=k.GRAY, width=k.LW_THIN)
        c.text(px(v), 234, str(v).replace("-", "−"), size=k.FS_SMALL, anchor="middle")
    c.text((x0 + x1) / 2, 248, "liability (standard deviations)", anchor="middle")
    c.save("assets/svg/ch06-liability.svg")


if __name__ == "__main__":
    main()
