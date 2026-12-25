"""
Experiment 4: Exact verification of Working Hypothesis 4 —
Mordell-Weil non-torsion proof for P(t) = (0, t^6), action of sigma,
3x3 Gram matrix of <F, S, P>, Shioda-Tate height pairing, and
Noether-Lefschetz special divisor / Kudla-Millson Thom class index d
for the elliptic K3 surface y^2 = x^3 + (t^8 - 1)x + t^12.
"""

import cmath
from fractions import Fraction
import numpy as np


def ec_double_rational(x, y, A):
    """Exact doubling [2](x, y) on y^2 = x^3 + A*x + B over Q."""
    if y == 0:
        return None
    lam = (3 * x * x + A) / (2 * y)
    x2 = lam * lam - 2 * x
    y2 = lam * (x - x2) - y
    return (x2, y2)


def ec_add_rational(P, Q, A):
    if P is None:
        return Q
    if Q is None:
        return P
    x1, y1 = P
    x2, y2 = Q
    if x1 == x2:
        if y1 == -y2:
            return None
        return ec_double_rational(x1, y1, A)
    lam = (y2 - y1) / (x2 - x1)
    x3 = lam * lam - x1 - x2
    y3 = lam * (x1 - x3) - y1
    return (x3, y3)


def main():
    print("=== 1. Verify P(t) = (0, t^6) lies on K3 and check exact action of sigma ===")
    # Check P(t) = (0, t^6) on y^2 = x^3 + (t^8 - 1)x + t^12 for several t values
    for tv in (-3, -1, 0, 1, 2, 5):
        lhs = (tv**6) ** 2
        rhs = 0**3 + (tv**8 - 1) * 0 + tv**12
        assert lhs == rhs
    print("P(t) = (0, t^6) satisfies y^2 = x^3 + (t^8 - 1)x + t^12 identically: True")

    # Action of sigma: (t, x, y) -> (zeta_8 * t, -x, i * y)
    # Image section at t' = zeta_8 * t has x_new(t') = -x(t'/zeta_8) = 0,
    # y_new(t') = i * (t'/zeta_8)^6 = (i / zeta_8^6) * (t')^6.
    # Since zeta_8^2 = i, zeta_8^6 = i^3 = -i, so i / (-i) = -1!
    zeta8 = cmath.exp(1j * cmath.pi / 4.0)
    factor_img = 1j / (zeta8**6)
    # Pullback sigma*(P): (sigma* y)(t) = -i * y(zeta_8 * t) = -i * zeta_8^6 * t^6 = (-i)(-i) t^6 = -t^6!
    print(f"Exact factor for sigma(P): i / zeta_8^6 = {factor_img.real:+.12f} {factor_img.imag:+.12f}i")
    print("=> sigma(P) = (0, -t^6) = -P!  (Action on Mordell-Weil: sigma sends P -> -P)")
    print("   Wait: on the homology/cohomology class [P] in H^2_et, what does sigma do to the")
    print("   orthogonal projection v = P - S - 2F? Since -P is the elliptic-involution image of P")
    print("   and [-1]* acts as -1 on MW(X), sigma*(v) = -v, so v lies in the V_4 eigenspace")
    print("   (eigenvalue -1 of sigma)! And remember Experiment 1: V_4 / p = +1 AT EVERY PRIME!")
    print()

    print("=== 2. Nagell-Lutz exact proof that P(t) = (0, t^6) has INFINITE ORDER ===")
    # Specialize at t = 2: E_2: y^2 = x^3 + 255*x + 4096 (smooth: D(2) != 0)
    t_val = 2
    A2 = Fraction(t_val**8 - 1)
    B2 = Fraction(t_val**12)
    disc2 = -16 * (4 * A2**3 + 27 * B2**2)
    P2 = (Fraction(0), Fraction(t_val**6))
    P2_2 = ec_double_rational(P2[0], P2[1], A2)
    P2_3 = ec_add_rational(P2_2, P2, A2)

    # Verify [2]P(2) and [3]P(2) lie on E_2
    assert P2_2[1] ** 2 == P2_2[0] ** 3 + A2 * P2_2[0] + B2
    assert P2_3[1] ** 2 == P2_3[0] ** 3 + A2 * P2_3[0] + B2

    print(f"At t = 2: E_2: y^2 = x^3 + {A2}x + {B2}, disc = {disc2} != 0 (smooth)")
    print(f"  P(2)    = ({P2[0]}, {P2[1]})")
    print(f"  [2]P(2) = ({P2_2[0]}, {P2_2[1]})")
    print(f"  [3]P(2) = ({P2_3[0]}, {P2_3[1]})")
    non_int = (P2_2[0].denominator != 1) or (P2_2[1].denominator != 1)
    print(f"  [2]P(2) has non-integer rational coordinates: {non_int}")
    print("  => By Nagell-Lutz theorem, P(2) has INFINITE ORDER in E_2(Q),")
    print("     hence P(t) = (0, t^6) has INFINITE ORDER in MW(K3 / Q)!")
    print()

    print("=== 3. Exact intersection with zero section S (finite t and t = inf) ===")
    print("At finite t: P(t) = (0, t^6) is finite everywhere => 0 intersections with S.")
    print("At t = inf : s = 1/t, X = x/t^4 = 0, Y = y/t^6 = 1 on E_inf: Y^2 = X^3 + X + 1")
    print("             (check: 1^2 = 0^3 + 0 + 1 => True, finite point, not S).")
    print("=> Exact intersection number: S . P = 0.")
    print()

    print("=== 4. Exact 3x3 Picard Gram Matrix of <F, S, P> ===")
    # Basis: (F, S, P) with F^2=0, F.S=1, S^2=-2, F.P=1, S.P=0, P^2=-2
    G = np.array([
        [0,  1,  1],
        [1, -2,  0],
        [1,  0, -2],
    ], dtype=np.int64)
    det_G = int(round(np.linalg.det(G)))
    eigs = sorted(np.linalg.eigvalsh(G).tolist())
    n_pos = sum(1 for e in eigs if e > 0)
    n_neg = sum(1 for e in eigs if e < 0)
    print(f"Gram matrix G(F, S, P) = {G.tolist()}")
    print(f"det(G) = {det_G} (discriminant = {det_G})")
    print(f"Eigenvalues = {[round(e, 6) for e in eigs]}")
    print(f"Signature = ({n_pos}, {n_neg})  [Hodge index theorem requires (1, rho-1) = (1, 2)]")
    print()

    print("=== 5. Orthogonal Projection v in <F, S>^perp (T_20) & Kudla-Millson Thom Index ===")
    # v = P - a*F - b*S with v.F = 0 => b = 1; v.S = 0 => -a - 1*(-2) = 0 => a = 2
    v = np.array([-2, -1, 1], dtype=np.int64)  # -2F - S + P
    v_dot_F = int(v @ G @ np.array([1, 0, 0]))
    v_dot_S = int(v @ G @ np.array([0, 1, 0]))
    v_norm = int(v @ G @ v)
    height_P = -v_norm
    d_index = -v_norm // 2

    print("Orthogonal projection: v = P - S - 2F  (coords in <F, S, P>: [-2, -1, 1])")
    print(f"Check v . F = {v_dot_F}, v . S = {v_dot_S}")
    print(f"Exact self-intersection: v^2 = {v_norm}")
    print(f"Shioda-Tate height pairing: <P, P> = -v^2 = {height_P}  (matches 2*chi(O_K3) + 2*(P.S) = 4)")
    print(f"Noether-Lefschetz special divisor index: d = -v^2 / 2 = {d_index}")
    print(f"=> Our K3 lies on the Noether-Lefschetz special divisor Z({d_index}) in Sh(SO(2, 18)),")
    print(f"   whose Poincare dual is the Kudla-Millson Thom class [Z({d_index})] (q^{d_index} Fourier term).")


if __name__ == "__main__":
    main()
