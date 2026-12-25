"""
Twisted Frobenius traces Tr(sigma^k o Frob_p | H^2_et) for the automorphism of order 8
on the elliptic K3 surface y^2 = x^3 + (t^8 - 1)x + t^12.

Method:
1. Automorphism of order 8:
   sigma: (t, x, y) -> (zeta_8 * t, -x, i * y), where i = zeta_8^2.
   Check: (i y)^2 = -y^2, (-x)^3 + ((zeta_8 t)^8 - 1)(-x) + (zeta_8 t)^12
             = -x^3 - (t^8 - 1)x - t^12 = -(x^3 + (t^8 - 1)x + t^12).
   On the fiber t = inf (Y^2 = X^3 + X + 1, where X = x/t^4, Y = y/t^6):
   sigma^k: (X, Y) -> (X, (-1)^k Y).
2. For a prime p = 1 (mod 8), the field F_p contains a primitive root zeta_8.
   Let g be a primitive root modulo p, alpha = g^(-k) mod p.
   The fixed-point equation Frob_p(P) = sigma^(-k)(P), by the substitution
   t = c u, x = c^4 X_tilde, y = c^2 Y_tilde (c^8 = alpha, c^(p-1) = zeta_8^(-k))
   is reduced to counting F_p-points on the twisted surface:
     Y_1^2 = X_1^3 + alpha * (alpha * u^8 - 1) * X_1 + alpha^3 * u^12   (u in F_p),
   and on the fiber t = inf:
     alpha * Y_tilde^2 = X^3 + X + 1.
3. By the Grothendieck-Lefschetz trace formula:
   Tr(sigma^k o Frob_p | H^2_et) = #Fix(sigma^k o Frob_p) - 1 - p^2.
4. Decomposition by characters chi_m(sigma) = zeta_8^m (m = 0, ..., 7):
   Tr(Frob_p | V_m) = (1/8) * sum_{k=0}^7 zeta_8^(-m k) * Tr(sigma^k o Frob_p | H^2_et).
"""

import numpy as np


def primitive_root(p):
    # Find a generator g of F_p^*
    phi = p - 1
    factors = []
    n = phi
    d = 2
    while d * d <= n:
        if n % d == 0:
            factors.append(d)
            while n % d == 0:
                n //= d
        d += 1
    if n > 1:
        factors.append(n)
    for g in range(2, p):
        if all(pow(g, phi // f, p) != 1 for f in factors):
            return g
    raise RuntimeError(f"No primitive root for {p}")


def legendre_table(p):
    leg = np.zeros(p, dtype=np.int64)
    leg[1:] = -1
    x = np.arange(1, p, dtype=np.int64)
    leg[(x * x) % p] = 1
    return leg


def count_twisted_points(p, k, g, leg):
    alpha = pow(g, (-k) % (p - 1), p)
    x = np.arange(p, dtype=np.int64)
    x3 = (x * x % p) * x % p

    # Fiber at infinity: alpha * Y^2 = X^3 + X + 1
    # Number of solutions for Y is 1 + legendre(alpha^-1 * (X^3 + X + 1)) = 1 + legendre(alpha) * legendre(X^3 + X + 1)
    rhs_inf = (x3 + x + 1) % p
    leg_alpha = int(leg[alpha])
    pts_inf = 1 + p + leg_alpha * int(np.sum(leg[rhs_inf]))

    # Affine fibers u in F_p:
    # Y_1^2 = X_1^3 + alpha * (alpha * u^8 - 1) * X_1 + alpha^3 * u^12
    u = np.arange(p, dtype=np.int64)
    u4 = np.array([pow(int(ui), 4, p) for ui in u], dtype=np.int64)
    u8 = (u4 * u4) % p
    u12 = (u8 * u4) % p

    A = (alpha * ((alpha * u8 - 1) % p)) % p
    B = (pow(alpha, 3, p) * u12) % p

    rhs = (x3[None, :] + (A[:, None] * x[None, :]) % p + B[:, None]) % p
    pts_affine = p * (1 + p) + int(np.sum(leg[rhs]))
    return pts_inf + pts_affine


def primes_1_mod_8(limit):
    res = []
    for n in range(17, limit + 1, 8):
        if all(n % d != 0 for d in range(2, int(n**0.5) + 1)):
            res.append(n)
    return res


def main():
    primes = primes_1_mod_8(200)
    zeta8 = np.exp(2j * np.pi / 8)

    print("=== Twisted Frobenius traces for the Z/8Z symmetry on K3 ===")
    print("Equation: y^2 = x^3 + (t^8 - 1)x + t^12")
    print(f"Primes p = 1 (mod 8) up to 200: {primes}")
    print()

    print("--- 1. Traces Tr(sigma^k o Frob_p | H^2_et) for k = 0..7 ---")
    hdr = f"{'p':>3} | " + " | ".join(f"k={k:>2}" for k in range(8))
    print(hdr)
    print("-" * len(hdr))

    all_traces = {}
    for p in primes:
        g = primitive_root(p)
        leg = legendre_table(p)
        trs = []
        for k in range(8):
            pts = count_twisted_points(p, k, g, leg)
            trs.append(pts - 1 - p * p)
        all_traces[p] = trs
        row = f"{p:>3} | " + " | ".join(f"{v:>4}" for v in trs)
        print(row)

    print()
    print("--- 2. Decomposition of the trace into rational character blocks of Z/8Z ---")
    print("V_0 (trivial, m=0), V_4 (sign, m=4),")
    print("V_{2,6} = V_2 + V_6 (order 4, m=2,6),")
    print("V_{odd} = V_1 + V_3 + V_5 + V_7 (characters of exact order 8, m=1,3,5,7).")
    print()
    hdr2 = (
        f"{'p':>3} | {'Tr(V_0)':>8} | {'V_0/p':>7} | "
        f"{'Tr(V_4)':>8} | {'V_4/p':>7} | "
        f"{'Tr(V_2,6)':>9} | {'V_2,6/p':>8} | "
        f"{'Tr(V_odd)':>9} | {'V_odd/p':>8} | {'sum=Tr':>6}"
    )
    print(hdr2)
    print("-" * len(hdr2))

    for p in primes:
        trs = np.array(all_traces[p], dtype=np.complex128)
        eig = []
        for m in range(8):
            val = np.sum(trs * (zeta8 ** (-m * np.arange(8)))) / 8.0
            eig.append(val)
        v0 = eig[0].real
        v4 = eig[4].real
        v26 = (eig[2] + eig[6]).real
        vodd = (eig[1] + eig[3] + eig[5] + eig[7]).real
        tot = v0 + v4 + v26 + vodd
        ok = abs(tot - all_traces[p][0]) < 1e-6
        print(
            f"{p:>3} | {v0:>8.1f} | {v0/p:>7.3f} | "
            f"{v4:>8.1f} | {v4/p:>7.3f} | "
            f"{v26:>9.1f} | {v26/p:>8.3f} | "
            f"{vodd:>9.1f} | {vodd/p:>8.3f} | {str(ok):>6}"
        )


if __name__ == "__main__":
    main()
