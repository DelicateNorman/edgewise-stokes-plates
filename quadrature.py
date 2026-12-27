"""Numerical cross-check from a semiaxis integral and a boundary curve."""

from mpmath import mp


def axes(q):
    a = mp.sqrt((1 + q) / (1 - q))
    return a, 1 / a


def ell(q):
    a, b = axes(q)

    # Ellipsoid translation integral in the flat limit, with s=t^2.
    def integrand(t):
        return (
            2
            * (1 + a * a / (a * a + t * t))
            / mp.sqrt((a * a + t * t) * (b * b + t * t))
        )

    return 16 * mp.pi / mp.quad(integrand, [0, 1, mp.inf])


def curve(t):
    return 1 + mp.mpf("0.29") * mp.cos(2 * t) - mp.cos(4 * t) / 60 + mp.cos(6 * t) / 500


def verify(digits):
    mp.dps = digits
    q = mp.findroot(lambda v: mp.diff(ell, v), (mp.mpf(".29"), mp.mpf(".30")))
    assert abs(ell(0) - mp.mpf(32) / 3) < mp.mpf("1e-24")
    a, b = axes(q)
    assert abs(
        ell(q)
        - 32
        / mp.quad(
            lambda t: (3 - mp.cos(2 * t))
            / mp.sqrt((a * mp.cos(t)) ** 2 + (b * mp.sin(t)) ** 2),
            [0, mp.pi / 2],
        )
        * (mp.pi / 2)
    ) < mp.mpf("1e-24")
    area = mp.quad(lambda t: curve(t) ** 2 - mp.diff(curve, t) ** 2, [0, mp.pi])
    m = mp.quad(lambda t: (3 - mp.cos(2 * t)) / curve(t), [0, mp.pi]) / mp.pi
    upper = 32 / (m * mp.sqrt(area / mp.pi))
    print(digits, *[mp.nstr(x, 23) for x in (q, ell(q), upper, ell(q) - upper)])


if __name__ == "__main__":
    verify(32)
    verify(64)
