"""Rational-only certificates for the proposed plate and every ellipse."""

from fractions import Fraction as F
from math import comb


def ellipse(q, N=20):
    # F(q) and (1-q^2) F'(q)-q F(q) before the area factor.
    h = d = F(0)
    c = F(1)
    for j in range(N):
        nxt = c * F(2 * j + 1, 2 * j + 2)
        h += c * (3 * c + q * nxt) * q ** (2 * j)
        d -= 3 * c * nxt * q ** (2 * j + 1)
        if j:
            d -= c * c * (1 + F(1, 2 * j - 1) - F(1, 2 * j + 2)) * q ** (2 * j)
        else:
            d += F(1, 2)
        c = nxt
    rest = q ** (2 * N) / (1 - q * q)
    return h, h + 4 * rest, d - 5 * rest, d


def check_ellipse(low=F(296459, 10**6), high=F(296460, 10**6)):
    assert 0 < low < high < 1
    left = ellipse(low)
    right = ellipse(high)
    assert left[2] > 0 and right[3] < 0
    lo, hi = F("10.39665"), F("10.39668")
    assert lo**2 * (1 - low**2) * right[1] ** 2 < 32**2
    assert hi**2 * (1 - low**2) * left[0] ** 2 > 32**2
    print("ellipse derivative bracket", float(low), float(high))
    print("all ellipses above", float(lo), "trial below", float(hi))


def product(p, q):
    r = [F(0)] * (len(p) + len(q) - 1)
    for j, a in enumerate(p):
        for k, b in enumerate(q):
            r[j + k] += a * b
    return r


def avg(p):
    return sum(a * F(comb(j, j // 2), 2**j) for j, a in enumerate(p) if not j % 2)


def plate(N=16, a=F(29, 100), b=F(-1, 60), c=F(1, 500)):
    # u=cos(2 theta); h=1+r(u)
    r = [-b, a - 3 * c, 2 * b, 4 * c]
    # radius h+h'' is decreasing on [-1,1]
    t = [1 + 15 * b, -3 * a + 105 * c, -30 * b, -140 * c]
    assert 3 * t[3] < 0 and (2 * t[2]) ** 2 < 12 * t[3] * t[1] and sum(t) > 0
    area = 1 - (3 * a * a + 15 * b * b + 35 * c * c) / 2
    assert area > 0 and abs(a) + abs(b) + abs(c) < F(1, 3)
    assert N % 2 == 0
    p = [F(3), F(-1)]
    lower = F(0)
    for j in range(N):
        lower += (-1) ** j * avg(p)
        p = product(p, r)
    # Exact omitted term = (3-u) r^N/(1+r) >= 0
    upper = lower + 6 * F(1, 3) ** N
    return area, lower, upper


def check_plate(**params):
    area, lower, upper = plate(**params)
    assert lower > 0
    assert F("10.39573") ** 2 * area * lower**2 > 32**2
    assert F("10.39571") ** 2 * area * upper**2 < 32**2
    print("area/pi", area)
    print("projection bound between 10.39571 and 10.39573")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    check_ellipse()
    check_plate()
    c2 = (1 + F(17, 24)) ** 2 * (F(5, 3) * F(7, 24) + F(3, 5) * F(17, 24))
    assert c2 == F(68921, 25920) and 16**2 > F("9.81209") ** 2 * c2
    for name, trial in [
        ("bracket", lambda: check_ellipse(F(296457, 10**6), F(296459, 10**6))),
        ("short series", lambda: check_plate(N=4)),
        ("wrong sign", lambda: check_plate(b=F(1, 60))),
        ("wrong radius", lambda: check_plate(a=F(2, 5))),
    ]:
        try:
            trial()
        except AssertionError:
            print("rejected", name)
        else:
            raise RuntimeError(name)
