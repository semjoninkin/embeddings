"""
Real Frobenius traces on the étale cohomology H^2 of the elliptic K3 surface
y^2 = x^3 + (t^8 - 1)x + t^12 over finite fields F_p.

Method:
1. In the Weierstrass model y^2 = x^3 + A(t)x + B(t) with A(t) = t^8 - 1, B(t) = t^12:
   - Discriminant over F_p (p > 3): D(t) = 4 A(t)^3 + 27 B(t)^2 = 31 t^24 - 12 t^16 + 12 t^8 - 4.
   - The fiber over t = infinity is given in the coordinates s = 1/t, X = x/t^4, Y = y/t^6:
     Y^2 = X^3 + X + 1, and its discriminant equals -16 * 31.
   - If p > 3, p != 31 and the polynomial D(t) has no multiple roots in F_p-bar
     (that is, gcd(D, D') = 1 in F_p[t]), then all singular fibers have type I_1,
     the Weierstrass model is already smooth over F_p (no blow-ups are required),
     and the number of points #K3(F_p) is computed exactly.
2. Point count:
   #K3(F_p) = #E_inf(F_p) + sum_{t in F_p} #E_t(F_p),
   where #E(F_p) = 1 + p + sum_{x in F_p} ( (x^3 + a x + b) / p ) (the Legendre symbol).
3. Lefschetz trace formula for a smooth K3 (b0=1, b1=0, b2=22, b3=0, b4=1):
   #K3(F_p) = 1 + Tr(Frob_p | H^2_et) + p^2
   => Tr(Frob_p | H^2_et) = #K3(F_p) - 1 - p^2.
4. The fiber class F and the zero section S are defined over Q, so on the 2-dimensional
   sublattice <F, S> in H^2_et the Frobenius acts by multiplication by p (contribution 2p).
   On the orthogonal complement T (of dimension 20, containing the transcendental part):
   Tr(Frob_p | T) = Tr(Frob_p | H^2_et) - 2p.
   Weil conjectures: |Tr(Frob_p | H^2_et)| <= 22 p, |Tr(Frob_p | T)| <= 20 p.
"""

import numpy as np


def poly_mod(p_coeffs, mod):
    res = [c % mod for c in p_coeffs]
    while len(res) > 1 and res[-1] == 0:
        res.pop()
    return res


def poly_deriv(p_coeffs, mod):
    if len(p_coeffs) <= 1:
        return [0]
    res = [(i * p_coeffs[i]) % mod for i in range(1, len(p_coeffs))]
    return poly_mod(res, mod)


def poly_gcd(a, b, mod):
    a = poly_mod(a, mod)
    b = poly_mod(b, mod)
    while not (len(b) == 1 and b[0] == 0):
        # polynomial remainder a mod b over F_mod
        rem = list(a)
        inv_lead = pow(b[-1], -1, mod)
        deg_b = len(b) - 1
        while len(rem) - 1 >= deg_b and not (len(rem) == 1 and rem[0] == 0):
            factor = (rem[-1] * inv_lead) % mod
            shift = len(rem) - 1 - deg_b
            for i in range(deg_b + 1):
                rem[shift + i] = (rem[shift + i] - factor * b[i]) % mod
            rem = poly_mod(rem, mod)
        a, b = b, rem
    return a


def is_good_prime(p):
    if p <= 3 or p == 31:
        return False
    # D(t) = -4 + 12 t^8 - 12 t^16 + 31 t^24
    D = [0] * 25
    D[0] = -4
    D[8] = 12
    D[16] = -12
    D[24] = 31
    D = poly_mod(D, p)
    if len(D) - 1 != 24:
        return False
    Dp = poly_deriv(D, p)
    g = poly_gcd(D, Dp, p)
    return len(g) == 1 and g[0] != 0


def legendre_table(p):
    leg = np.zeros(p, dtype=np.int64)
    # 0 -> 0, non-zero squares -> +1, non-squares -> -1
    leg[1:] = -1
    x = np.arange(1, p, dtype=np.int64)
    sq = (x * x) % p
    leg[sq] = 1
    return leg


def count_k3_points(p):
    leg = legendre_table(p)
    x = np.arange(p, dtype=np.int64)
    x3 = (x * x % p) * x % p

    # Fiber at infinity: Y^2 = X^3 + X + 1
    rhs_inf = (x3 + x + 1) % p
    pts_inf = 1 + p + int(np.sum(leg[rhs_inf]))

    # Affine fibers t in F_p: y^2 = x^3 + (t^8 - 1)x + t^12
    t = np.arange(p, dtype=np.int64)
    t4 = np.array([pow(int(ti), 4, p) for ti in t], dtype=np.int64)
    t8 = (t4 * t4) % p
    t12 = (t8 * t4) % p
    A = (t8 - 1) % p
    B = t12

    # Vectorized over (t, x): rhs[i, j] = (x3[j] + A[i]*x[j] + B[i]) % p
    rhs = (x3[None, :] + (A[:, None] * x[None, :]) % p + B[:, None]) % p
    pts_affine = p * (1 + p) + int(np.sum(leg[rhs]))

    return pts_inf + pts_affine, pts_inf


def small_primes(limit):
    primes = []
    for n in range(5, limit + 1):
        if all(n % d != 0 for d in range(2, int(n**0.5) + 1)):
            primes.append(n)
    return primes


def main():
    primes = small_primes(97)
    bad_primes = [p for p in primes if not is_good_prime(p)]
    good_primes = [p for p in primes if is_good_prime(p)]

    print("=== Elliptic K3: y^2 = x^3 + (t^8 - 1)x + t^12 ===")
    print(f"Checked primes p from 5 to 97: {len(primes)} in total")
    print(f"Primes of bad reduction (p=31 or multiple roots of D(t)): {bad_primes}")
    print(f"Primes of good reduction (smooth Weierstrass model): {len(good_primes)}")
    print()

    header = (
        f"{'p':>3} | {'#K3(F_p)':>9} | {'Tr(H^2)':>9} | {'Tr(H^2)/p':>10} | "
        f"{'Tr(T_20)':>9} | {'Tr(T_20)/p':>10} | {'|Tr(T)|<=20p':>12}"
    )
    print(header)
    print("-" * len(header))

    norm_T = []
    for p in good_primes:
        pts, pts_inf = count_k3_points(p)
        tr_h2 = pts - 1 - p * p
        tr_t20 = tr_h2 - 2 * p
        ok = abs(tr_t20) <= 20 * p
        norm_T.append(tr_t20 / p)
        print(
            f"{p:>3} | {pts:>9} | {tr_h2:>9} | {tr_h2 / p:>10.4f} | "
            f"{tr_t20:>9} | {tr_t20 / p:>10.4f} | {str(ok):>12}"
        )

    print()
    print("=== Summary of the normalized trace Tr(Frob_p | T_20) / p ===")
    arr = np.array(norm_T)
    print(f"Min: {arr.min():.4f}, Max: {arr.max():.4f}, Mean: {arr.mean():.4f}")
    print("Note: if the K3 has additional algebraic cycles over F_p (Picard rank > 2),")
    print("then some of the eigenvalues on T_20 are also equal to ±p.")
    print("Local Euler factor (linear term): 1 - Tr(Frob_p | H^2) * p^(-s) + ...")


if __name__ == "__main__":
    main()
