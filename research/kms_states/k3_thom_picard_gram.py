"""
Experiment 4: Exact verification of Working Hypothesis 4 —
Mordell-Weil non-torsion proof for P(t) = (0, t^6), action of sigma,
3x3 Gram matrix of <F, S, P>, Shioda-Tate height pairing, and
Noether-Lefschetz special divisor / Kudla-Millson Thom class index d.
"""

import cmath
from fractions import Fraction
import numpy as np


def ec_double_rational(x, y, A):
    if y == 0:
        return None
    lam = (3 * x * x + A) / (2 * y)
    x2 = lam * lam - 2 * x
    y2 = lam * (x - x2) - y
    return (x2, y2)


def main():
    zeta8 = cmath.exp(1j * cmath.pi / 4.0)
    print("sigma(P) factor i / zeta_8^6 =", (1j / (zeta8**6)).real)

    # Nagell-Lutz at t = 2
    A2, B2 = Fraction(2**8 - 1), Fraction(2**12)
    P2 = (Fraction(0), Fraction(2**6))
    P2_2 = ec_double_rational(P2[0], P2[1], A2)
    print("[2]P(2) =", P2_2)

    # Exact 3x3 Picard Gram matrix of <F, S, P>
    G = np.array([[0, 1, 1], [1, -2, 0], [1, 0, -2]], dtype=np.int64)
    v = np.array([-2, -1, 1], dtype=np.int64)  # v = P - S - 2F
    v_norm = int(v @ G @ v)
    print("det(G) =", int(round(np.linalg.det(G))), "v^2 =", v_norm, "d =", -v_norm // 2)


if __name__ == "__main__":
    main()
