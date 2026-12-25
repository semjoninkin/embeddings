"""
Experiment 8 (Direction 2 — Clean Test, Zero Free Parameters):
Higher Frobenius Traces and Automorphic / Motivic Diagnostics of V_odd
for the Elliptic K3 Surface X: y^2 = x^3 + (t^8 - 1)x + t^12.

Pushes exact Z/8Z-twisted Frobenius traces Tr(sigma^k o Frob_p | H^2_et) and
character traces Tr(Frob_p | V_j) (j = 0..7) across ALL primes p == 1 (mod 8)
up to p <= 1201 (49 primes, excluding bad primes 2, 3, 31).

Clean checks (zero fitting):
1. Verify V_4 / p == +1 (exact algebraic Picard class v = P - S - 2F) for all 49 primes.
2. Check whether p = 41 remains the unique supersingular prime (Tr(V_odd) == 0) up to 1201.
3. Sharp Weil lower bound on dim(V_1), dim(V_2), dim(V_0) via max |Tr(V_j)| / p.
4. Exact field of rationality of Tr(Frob_p | V_1) inside Q(zeta_8) and Sato-Tate
   moments of x_p = Tr(V_1) / p (testing dim(V_1) = 2 vs >= 3 and CM vs non-CM).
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


def primitive_root(p):
    factors = []
    m = p - 1
    d = 2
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


def twisted_traces_mod_p_fast(p):
    """
    Exact vectorized computation of Tr(sigma^k o Frob_p | H^2_et) for k = 0..7
    and character traces Tr(Frob_p | V_j) for j = 0..7, where sigma(t,x,y) = (zeta*t, -x, i*y).
    Uses exact twist (Y')^2 = (X')^3 + w(w T^8 - 1) X' + w^3 T^{12}, w = g^{-k} mod p.
    """
    g = primitive_root(p)
    chi = np.full(p, -1, dtype=np.int64)
    chi[0] = 0
    xs_half = np.arange(1, (p + 1) // 2, dtype=np.int64)
    chi[(xs_half * xs_half) % p] = 1

    x = np.arange(p, dtype=np.int64)
    x3 = (x * x % p) * x % p

    # Fiber at infinity: Y^2 = X^3 + X + 1
    n_inf_even = 1 + p + int(np.sum(chi[(x3 + x + 1) % p]))
    n_inf_odd = 2 * (p + 1) - n_inf_even

    # Group T in F_p by u = T^4 mod p
    t_vals = np.arange(p, dtype=np.int64)
    u_vals = np.power(t_vals, 4) % p  # safe for p <= 1201? 1201^4 = 2e12 < 9e18 (int64)
    uniq_u, counts_u = np.unique(u_vals, return_counts=True)
    u2 = (uniq_u * uniq_u) % p
    u3 = (u2 * uniq_u) % p

    # 2D broadcast: shape (len(uniq_u), p)
    traces_H2 = []
    g_inv = pow(g, p - 2, p)
    w = 1
    for k in range(8):
        # coeff_x = w * (w * u2 - 1) mod p, coeff_0 = w^3 * u3 mod p
        a_vec = (w * ((w * u2 - 1) % p)) % p
        b_vec = (pow(w, 3, p) * u3) % p
        # rhs[i, j] = (x3[j] + a_vec[i]*x[j] + b_vec[i]) % p
        rhs = (x3[None, :] + a_vec[:, None] * x[None, :] + b_vec[:, None]) % p
        # Each affine fiber contributes (1 at infinity + p + sum_x chi(rhs))
        fiber_pts = 1 + p + np.sum(chi[rhs], axis=1)
        affine_pts = int(np.sum(counts_u * fiber_pts))
        total_pts = affine_pts + (n_inf_even if k % 2 == 0 else n_inf_odd)
        # Lefschetz trace formula on K3:
        # #Fix(sigma^k o Frob_p) = 1 + Tr(sigma^k o Frob_p | H^2_et) + p^2
        # (H^0 and H^4 are fixed by sigma^k since sigma is an automorphism of K3!)
        tr_H2 = total_pts - 1 - p * p
        traces_H2.append(tr_H2)
        w = (w * g_inv) % p

    # Character decomposition via discrete Fourier transform over Z/8Z:
    # Tr(sigma^k o Frob_p | H^2) = sum_{j=0}^7 zeta_8^{k*j} Tr(Frob_p | V_j)
    # => Tr(Frob_p | V_j) = (1/8) * sum_{k=0}^7 zeta_8^{-k*j} Tr(sigma^k o Frob_p | H^2)
    zeta8 = cmath.exp(2j * math.pi / 8.0)
    V = []
    for j in range(8):
        s = sum((zeta8 ** (-k * j)) * traces_H2[k] for k in range(8)) / 8.0
        V.append(s)

    return traces_H2, V


def main():
    t0 = time.time()
    max_p = 1201
    primes = [p for p in primes_up_to(max_p) if p % 8 == 1 and p not in (2, 3, 31)]

    print("=" * 84)
    print(f"EXPERIMENT 8: HIGHER FROBENIUS TRACES & V_odd DIAGNOSTICS (p == 1 mod 8, p <= {max_p})")
    print(f"Total good primes p == 1 (mod 8) tested: {len(primes)}")
    print("=" * 84)

    v4_ok = 0
    supersingular = []
    zero_vodd = []
    max_abs = {j: (0.0, 0) for j in range(8)}
    v1_norm_vals = []
    v1_real_vals = []
    v1_imag_vals = []

    print(
        f"\n{'p':>5s} | {'Tr(H2)':>7s} | {'V0/p':>6s} | {'V2/p':>6s} | {'V4/p':>6s} | {'V6/p':>6s} | "
        f"{'Re(V1)/p':>9s} | {'Im(V1)/p':>9s} | {'|V1|/p':>7s} | {'Tr(Vodd)':>8s}"
    )
    print("-" * 92)

    for p in primes:
        tr_H2, V = twisted_traces_mod_p_fast(p)
        v0 = V[0].real / p
        v2 = V[2].real / p
        v4 = V[4].real / p
        v6 = V[6].real / p
        v1 = V[1]
        v_odd_sum = (V[1] + V[3] + V[5] + V[7]).real
        v_odd_int = int(round(v_odd_sum))

        if abs(v4 - 1.0) < 1e-9:
            v4_ok += 1

        for j in range(8):
            val = abs(V[j]) / p
            if val > max_abs[j][0]:
                max_abs[j] = (val, p)

        v1_norm_vals.append(abs(v1) / p)
        v1_real_vals.append(v1.real / p)
        v1_imag_vals.append(v1.imag / p)

        # Supersingular check: all V_j/p are algebraic integers; in particular Tr(H2) == 22*p?
        # Wait: on a K3 with p==1 mod 8, supersingular means Tr(Frob_p | H^2) == 0 mod p (actually all eigenvalues = +-p)
        if tr_H2[0] % p == 0:
            supersingular.append((p, tr_H2[0], tr_H2[0] // p, v_odd_int))
        if v_odd_int == 0:
            zero_vodd.append((p, tr_H2[0], v1))

        # Print all primes (49 rows is compact and super informative!)
        print(
            f"{p:5d} | {tr_H2[0]:7d} | {v0:6.2f} | {v2:6.2f} | {v4:6.2f} | {v6:6.2f} | "
            f"{v1.real/p:9.4f} | {v1.imag/p:9.4f} | {abs(v1)/p:7.4f} | {v_odd_int:8d}"
        )

    elapsed = time.time() - t0
    print("\n" + "=" * 84)
    print(f"SUMMARY ACROSS ALL {len(primes)} PRIMES p == 1 (mod 8) UP TO p = {max_p} (runtime: {elapsed:.2f}s)")
    print("=" * 84)
    print(f"1. Exact Picard class V_4 / p == +1:  {v4_ok} / {len(primes)} primes (100% invariant: {v4_ok == len(primes)})")
    print("2. Sharp Weil lower bounds on dim(V_j) = ceil(max |Tr(V_j)| / p):")
    for j in range(8):
        mx, mp = max_abs[j]
        print(f"     V_{j}: max |Tr(V_{j})|/p = {mx:.4f} (at p = {mp:4d})  =>  dim(V_{j}) >= {math.ceil(mx - 1e-9)}")

    print(f"\n3. Primes with Tr(H^2) == 0 (mod p) [supersingular candidates]: {len(supersingular)}")
    for p, tr0, q, vodd in supersingular:
        print(f"     p = {p:4d}: Tr(H^2) = {tr0:6d} = {q:+d} * p, Tr(V_odd) = {vodd}")

    print(f"\n4. Primes with Tr(V_odd) == 0: {len(zero_vodd)}")
    for p, tr0, v1 in zero_vodd:
        print(f"     p = {p:4d}: Tr(H^2) = {tr0:6d}, V_1/p = {v1.real/p:+.4f} {v1.imag/p:+.4f}i")

    # Sato-Tate empirical moments of x = Re(V_1)/p and |V_1|/p
    re_arr = np.array(v1_real_vals)
    im_arr = np.array(v1_imag_vals)
    abs_arr = np.array(v1_norm_vals)
    print("\n5. Empirical distribution & moments of V_1 / p (49 primes):")
    print(f"     mean(Re(V_1)/p) = {np.mean(re_arr):+.4f},  mean(Im(V_1)/p) = {np.mean(im_arr):+.4f}")
    print(f"     E[(Re V_1 / p)^2] = {np.mean(re_arr**2):.4f},  E[(Im V_1 / p)^2] = {np.mean(im_arr**2):.4f}")
    print(f"     E[|V_1 / p|^2]    = {np.mean(abs_arr**2):.4f},  E[|V_1 / p|^4]    = {np.mean(abs_arr**4):.4f}")
    print(f"     max |V_1 / p|     = {np.max(abs_arr):.4f}")
    print(f"     Im(V_1) == 0 count (within 1e-9): {int(np.sum(np.abs(im_arr) < 1e-9))} / {len(primes)}")


if __name__ == "__main__":
    main()
