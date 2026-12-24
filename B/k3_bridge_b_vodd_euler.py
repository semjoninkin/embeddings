"""
Experiment 10 (Bridge B — Clean Test, Zero Free Parameters):
Exact Algebraic Field of a_p(V_1) in Z[zeta_8] across all 45 primes p == 1 (mod 8) <= 1201,
PLUS Exact Local Euler Factors det(1 - T * Frob_p | V_1) from Exact F_{p^2} Point Counts
at p = 17 (q = 289) and p = 41 (q = 1681).

Falsifiable tests:
1. Check whether a_p(V_1) = c0 + c1*zeta_8 + c2*i + c3*zeta_8^3 lies in Z[zeta_8]
   with exact integers c0..c3, and whether it drops to a subfield (Z[i] or Z[sqrt(2)])
   or generates the full cyclotomic field Q(zeta_8).
2. Compute exact Tr(Frob_{p^2} | V_j) over F_{p^2} for p = 17 and p = 41.
   If dim(V_1) == 2, then det(Frob_p | V_1) = (s1^2 - s2)/2 MUST satisfy
   |det(Frob_p | V_1)| / p^2 == 1.000000000 and chi(p) = det / p^2 must be a root of unity!
"""

import cmath
import math
import time
import numpy as np


def primes_up_to(n):
    sieve = [True] * (n + 1)
    sieve[0] = sieve[1] = False
    for i in range(2, int(math.isqrt(n)) + 1):
        if sieve[i]:
            for j in range(i * i, n + 1, i):
                sieve[j] = False
    return [i for i in range(2, n + 1) if sieve[i]]


def primitive_root_fp(p):
    factors, m, d = [], p - 1, 2
    while d * d <= m:
        if m % d == 0:
            factors.append(d)
            while m % d == 0:
                m //= d
        d += 1
    if m > 1:
        factors.append(m)
    g = 2
    while True:
        if all(pow(g, (p - 1) // q, p) != 1 for q in factors):
            return g
        g += 1


def twisted_traces_fp(p):
    g = primitive_root_fp(p)
    chi = np.full(p, -1, dtype=np.int64)
    chi[0] = 0
    xs = np.arange(1, (p + 1) // 2, dtype=np.int64)
    chi[(xs * xs) % p] = 1
    x = np.arange(p, dtype=np.int64)
    x3 = (x * x % p) * x % p
    n_inf_even = 1 + p + int(np.sum(chi[(x3 + x + 1) % p]))
    n_inf_odd = 2 * (p + 1) - n_inf_even

    u_vals = np.power(np.arange(p, dtype=np.int64), 4) % p
    uniq_u, counts_u = np.unique(u_vals, return_counts=True)
    u2 = (uniq_u * uniq_u) % p
    u3 = (u2 * uniq_u) % p

    traces_H2 = []
    g_inv = pow(g, p - 2, p)
    w = 1
    for k in range(8):
        a_vec = (w * ((w * u2 - 1) % p)) % p
        b_vec = (pow(w, 3, p) * u3) % p
        rhs = (x3[None, :] + a_vec[:, None] * x[None, :] + b_vec[:, None]) % p
        pts = int(np.sum(counts_u * (1 + p + np.sum(chi[rhs], axis=1))))
        traces_H2.append(pts + (n_inf_even if k % 2 == 0 else n_inf_odd) - 1 - p * p)
        w = (w * g_inv) % p
    return traces_H2


def twisted_traces_fp2(p):
    """
    Exact vectorized twisted Frobenius traces Tr(sigma^k o Frob_{p^2} | H^2_et)
    over F_{p^2} = F_p[alpha] / (alpha^2 - d), where d is a non-square in F_p.
    Uses exact multiplication table in F_{p^2} via log/exp of a primitive root g in F_{p^2}^*.
    IMPORTANT: to align zeta_8 consistently between F_p and F_{p^2}, we choose
    the primitive root g_2 of F_{p^2}^* so that g_2^{(p^2 - 1)/8} == g_1^{(p - 1)/8} in F_p!
    """
    q = p * p
    # Find non-square d in F_p
    d = 2
    while pow(d, (p - 1) // 2, p) == 1:
        d += 1

    def mul_fq(a, b):
        return ((a[0] * b[0] + d * a[1] * b[1]) % p, (a[0] * b[1] + a[1] * b[0]) % p)

    def pow_fq(a, e):
        res = (1, 0)
        base = a
        while e > 0:
            if e & 1:
                res = mul_fq(res, base)
            base = mul_fq(base, base)
            e >>= 1
        return res

    # Prime factors of q - 1 = p^2 - 1
    factors, m, fac = [], q - 1, 2
    while fac * fac <= m:
        if m % fac == 0:
            factors.append(fac)
            while m % fac == 0:
                m //= fac
        fac += 1
    if m > 1:
        factors.append(m)

    # Target zeta_8 in F_p from primitive_root_fp(p)
    g1 = primitive_root_fp(p)
    zeta8_fp = pow(g1, (p - 1) // 8, p)

    # Find primitive root g2 in F_{p^2}^* with g2^{(q-1)/8} == (zeta8_fp, 0)
    g2 = None
    for a0 in range(p):
        for a1 in range(1, p):
            cand = (a0, a1)
            if all(pow_fq(cand, (q - 1) // f) != (1, 0) for f in factors):
                if pow_fq(cand, (q - 1) // 8) == (zeta8_fp, 0):
                    g2 = cand
                    break
        if g2 is not None:
            break
    assert g2 is not None, "Failed to find aligned primitive root in F_{p^2}"

    # Build integer index 0..q-1: idx = a0 + p * a1
    # Build exp_tbl[e] = idx(g2^e), log_tbl[idx] = e (for idx != 0), chi_fq[idx] in {-1, 0, 1}
    exp_tbl = np.empty(q - 1, dtype=np.int64)
    log_tbl = np.full(q, -1, dtype=np.int64)
    chi_fq = np.full(q, -1, dtype=np.int64)
    chi_fq[0] = 0
    cur = (1, 0)
    for e in range(q - 1):
        idx = cur[0] + p * cur[1]
        exp_tbl[e] = idx
        log_tbl[idx] = e
        if e % 2 == 0:
            chi_fq[idx] = 1
        cur = mul_fq(cur, g2)

    # Represent elements of F_{p^2} as (a0, a1) arrays of length q
    a0_all = np.arange(q, dtype=np.int64) % p
    a1_all = np.arange(q, dtype=np.int64) // p

    def fq_mul_arr(x0, x1, y0, y1):
        return (x0 * y0 + d * x1 * y1) % p, (x0 * y1 + x1 * y0) % p

    # x^3 in F_{p^2}
    x2_0, x2_1 = fq_mul_arr(a0_all, a1_all, a0_all, a1_all)
    x3_0, x3_1 = fq_mul_arr(x2_0, x2_1, a0_all, a1_all)

    # Fiber at infinity: Y^2 = X^3 + X + 1 over F_q
    inf_0 = (x3_0 + a0_all + 1) % p
    inf_1 = (x3_1 + a1_all) % p
    n_inf_even = 1 + q + int(np.sum(chi_fq[inf_0 + p * inf_1]))
    n_inf_odd = 2 * (q + 1) - n_inf_even

    # Group T in F_q by u = T^4 (in F_q)
    u4_0, u4_1 = fq_mul_arr(x2_0, x2_1, x2_0, x2_1)
    u4_idx = u4_0 + p * u4_1
    uniq_u, counts_u = np.unique(u4_idx, return_counts=True)
    u0, u1 = uniq_u % p, uniq_u // p
    u2_0, u2_1 = fq_mul_arr(u0, u1, u0, u1)
    u3_0, u3_1 = fq_mul_arr(u2_0, u2_1, u0, u1)

    traces_H2 = []
    for k in range(8):
        # w = g2^{-k} in F_q^*
        w_idx = exp_tbl[(-k) % (q - 1)]
        w0, w1 = int(w_idx % p), int(w_idx // p)
        w3_idx = exp_tbl[(-3 * k) % (q - 1)]
        w3_0, w3_1 = int(w3_idx % p), int(w3_idx // p)

        # a_vec = w * (w * u2 - 1)
        wu2_0, wu2_1 = fq_mul_arr(w0, w1, u2_0, u2_1)
        wu2m1_0, wu2m1_1 = (wu2_0 - 1) % p, wu2_1
        av0, av1 = fq_mul_arr(w0, w1, wu2m1_0, wu2m1_1)

        # b_vec = w^3 * u3
        bv0, bv1 = fq_mul_arr(w3_0, w3_1, u3_0, u3_1)

        # Broadcast (len(uniq_u), q): rhs = x3 + a_vec * x + b_vec
        # ax = (av0 * x0 + d * av1 * x1, av0 * x1 + av1 * x0)
        r0 = (x3_0[None, :] + av0[:, None] * a0_all[None, :] + d * av1[:, None] * a1_all[None, :] + bv0[:, None]) % p
        r1 = (x3_1[None, :] + av0[:, None] * a1_all[None, :] + av1[:, None] * a0_all[None, :] + bv1[:, None]) % p
        pts = int(np.sum(counts_u * (1 + q + np.sum(chi_fq[r0 + p * r1], axis=1))))
        tr_H2 = pts + (n_inf_even if k % 2 == 0 else n_inf_odd) - 1 - q * q
        traces_H2.append(tr_H2)

    return traces_H2


def z8_decompose(traces_H2):
    """Exact decomposition of Tr(Frob | V_1) = c0 + c1*zeta_8 + c2*i + c3*zeta_8^3."""
    T = traces_H2
    c0_num = T[0] - T[4]
    c1_num = T[7] - T[3]
    c2_num = T[6] - T[2]
    c3_num = T[5] - T[1]
    all_div8 = all(x % 8 == 0 for x in (c0_num, c1_num, c2_num, c3_num))
    c = (c0_num // 8, c1_num // 8, c2_num // 8, c3_num // 8)
    z8 = cmath.exp(2j * math.pi / 8.0)
    V = [sum((z8 ** (-k * j)) * T[k] for k in range(8)) / 8.0 for j in range(8)]
    return all_div8, c, V


def main():
    t0 = time.time()
    print("=" * 84)
    print("EXPERIMENT 10 (BRIDGE B): ALGEBRAIC FIELD OF a_p(V_1) & LOCAL EULER FACTORS")
    print("=" * 84)

    # ------------------------------------------------------------------
    # PART A: Exact Z[zeta_8] coordinates across all 45 primes p <= 1201
    # ------------------------------------------------------------------
    primes = [p for p in primes_up_to(1201) if p % 8 == 1 and p not in (2, 3, 31)]
    all_int_ok = 0
    in_zi = 0
    in_zsqrt2 = 0
    full_z8 = 0

    print("\n--- PART A: Exact Z[zeta_8] Coordinates a_p(V_1) = c0 + c1*z8 + c2*i + c3*z8^3 ---")
    print(f"{'p':>5s} | {'c0':>5s} {'c1':>5s} {'c2':>5s} {'c3':>5s} | {'int?':>5s} | {'Tr(Vodd)=4*c0':>13s} | {'|V1|/p':>7s}")
    print("-" * 72)

    fp_cache = {}
    for idx, p in enumerate(primes):
        T = twisted_traces_fp(p)
        ok, c, V = z8_decompose(T)
        fp_cache[p] = (T, c, V)
        if ok:
            all_int_ok += 1
        c0, c1, c2, c3 = c
        if c1 == 0 and c3 == 0:
            in_zi += 1
        if c2 == 0 and c1 == -c3:
            in_zsqrt2 += 1
        if not (c1 == 0 and c3 == 0) and not (c2 == 0 and c1 == -c3):
            full_z8 += 1
        if idx < 15 or p in (353, 617, 673, 1201):
            print(f"{p:5d} | {c0:5d} {c1:5d} {c2:5d} {c3:5d} | {str(ok):>5s} | {4*c0:13d} | {abs(V[1])/p:7.4f}")

    print("-" * 72)
    print(f"Exact Z[zeta_8] integrality across all {len(primes)} primes: {all_int_ok} / {len(primes)}")
    print(f"Primes landing in Z[i] only (c1=c3=0):            {in_zi} / {len(primes)}")
    print(f"Primes landing in Z[sqrt(2)] only (c2=0,c1=-c3):  {in_zsqrt2} / {len(primes)}")
    print(f"Primes genuinely generating full Q(zeta_8):       {full_z8} / {len(primes)}")

    # ------------------------------------------------------------------
    # PART B: Exact F_{p^2} Point Counts & Local Euler Factors (p = 17, 41)
    # ------------------------------------------------------------------
    print("\n--- PART B: Exact F_{p^2} Twisted Traces & Local Euler Factor Test (dim V_1 == 2?) ---")
    for p in (17, 41):
        tp = time.time()
        T1, c1_coords, V1_all = fp_cache[p]
        T2 = twisted_traces_fp2(p)
        ok2, c2_coords, V2_all = z8_decompose(T2)

        s1 = V1_all[1]
        s2 = V2_all[1]
        # If dim(V_1) == 2: det(Frob_p | V_1) = (s1^2 - s2) / 2
        det_v1 = (s1 * s1 - s2) / 2.0
        chi_p = det_v1 / (p * p)
        chi_abs = abs(chi_p)
        chi_angle_deg = math.degrees(cmath.phase(chi_p))

        print(f"\nPrime p = {p} (q = p^2 = {p*p}, computed in {time.time()-tp:.2f}s):")
        print(f"  Tr(Frob_p   | H^2) = {T1[0]},   V_even/p   = {[round(V1_all[j].real/p, 2) for j in (0,2,4,6)]}")
        print(f"  Tr(Frob_p^2 | H^2) = {T2[0]},  V_even/p^2 = {[round(V2_all[j].real/(p*p), 2) for j in (0,2,4,6)]}")
        print(f"  s1 = Tr(Frob_p   | V_1) = {s1.real:+.6f} {s1.imag:+.6f}i   [Z[z8]: {c1_coords}]")
        print(f"  s2 = Tr(Frob_p^2 | V_1) = {s2.real:+.6f} {s2.imag:+.6f}i   [Z[z8]: {c2_coords}, int={ok2}]")
        print(f"  If dim(V_1)=2 => det(Frob_p | V_1) = (s1^2 - s2)/2 = {det_v1.real:+.4f} {det_v1.imag:+.4f}i")
        print(f"  chi(p) = det / p^2 = {chi_p.real:+.6f} {chi_p.imag:+.6f}i")
        print(f"  |chi(p)| = {chi_abs:.8f}   (EXACT 1.00000000 iff dim(V_1) == 2!),   arg = {chi_angle_deg:+.4f} deg")

        # Also check eigenvalues alpha_1, alpha_2 of T^2 - s1*T + det_v1 = 0
        disc = cmath.sqrt(s1 * s1 - 4.0 * det_v1)
        a1 = (s1 + disc) / 2.0
        a2 = (s1 - disc) / 2.0
        print(f"  Roots |alpha_1|/p = {abs(a1)/p:.8f}, |alpha_2|/p = {abs(a2)/p:.8f}  (Weil bound = 1.00000000)")

    print(f"\nTotal runtime: {time.time() - t0:.2f}s")


if __name__ == "__main__":
    main()
