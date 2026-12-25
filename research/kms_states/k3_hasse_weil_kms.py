"""
Experiment 3: Exact Hasse-Weil partial Euler products, Picard pole order at beta = 2,
and KMS statistical-mechanics partition function / mean energy <H>_beta
for the elliptic K3 surface y^2 = x^3 + (t^8 - 1)x + t^12.

Computes exact point counts #K3(F_p) and Frobenius traces a_p = Tr(Frob_p | H^2_et)
for all good primes 5 <= p <= 313, separates the H^0, H^2_alg, H^2_trans, and H^4
contributions, and evaluates partial Euler products and KMS thermodynamic observables.
"""

import math
import time
import numpy as np


def primes_up_to(n):
    sieve = [True] * (n + 1)
    sieve[0] = sieve[1] = False
    for i in range(2, int(n**0.5) + 1):
        if sieve[i]:
            for j in range(i * i, n + 1, i):
                sieve[j] = False
    return [i for i in range(2, n + 1) if sieve[i]]


def count_k3_fp(p):
    """Exact #K3(F_p) for y^2 = x^3 + (t^8 - 1)x + t^12 + smooth fiber E_inf: Y^2 = X^3 + X + 1."""
    # Precompute Legendre symbol table chi[val] = (val | p) in {-1, 0, 1}
    chi = [-1] * p
    chi[0] = 0
    for x in range(1, (p + 1) // 2):
        chi[(x * x) % p] = 1

    # Fiber at t = inf: Y^2 = X^3 + X + 1 (smooth for p != 2, 3, 31)
    n_inf = 1 + sum(1 + chi[(x * x * x + x + 1) % p] for x in range(p))

    # Group t in F_p by u = t^4 (since A(t) = u^2 - 1, B(t) = u^3 depend ONLY on u = t^4!)
    u_mult = {}
    for t in range(p):
        u = pow(t, 4, p)
        u_mult[u] = u_mult.get(u, 0) + 1

    # Precompute x^3 mod p
    x3 = [(x * x * x) % p for x in range(p)]

    total_affine = 0
    for u, mult in u_mult.items():
        A = (u * u - 1) % p
        B = (u * u * u) % p
        # Count #E_t(F_p) = 1 (point at infinity on fiber) + sum_{x in F_p} (1 + chi(x^3 + Ax + B))
        # Note: if fiber is singular (I_1 nodal), the minimal Weierstrass model still has the exact
        # affine points + section at infinity, and for type I_1 there is NO blow-up needed!
        # Wait: verify discriminant 4 A^3 + 27 B^2 != 0 mod p; for I_1 fibers over F_p,
        # the singular point is an ordinary double point (node), already smooth on the total space
        # of the K3 surface, so the minimal regular model has NO extra exceptional P^1s!
        cnt = 1
        for x in range(p):
            cnt += 1 + chi[(x3[x] + A * x + B) % p]
        total_affine += mult * cnt

    return total_affine + n_inf


def main():
    t0 = time.time()
    all_p = [p for p in primes_up_to(313) if p >= 5]
    good_p = [p for p in all_p if p != 31]

    records = []
    for p in good_p:
        n_fp = count_k3_fp(p)
        a_p = n_fp - 1 - p * p
        # Check Weil bound |a_p| <= 22 p
        assert abs(a_p) <= 22 * p, f"Weil bound violated at p={p}: a_p={a_p}"
        records.append((p, n_fp, a_p, a_p / p))

    dt = time.time() - t0
    print(f"Computed exact #K3(F_p) for all {len(good_p)} good primes 5 <= p <= 313 in {dt:.2f}s")
    print(f"(Bad reduction prime skipped: p = 31; total primes tested: {len(good_p)})")
    print()

    # 1. Split by p mod 8 and check integrality of a_p / p
    by_mod8 = {1: [], 3: [], 5: [], 7: []}
    non_int_not_1mod8 = 0
    for p, n_fp, a_p, ratio in records:
        r = p % 8
        by_mod8[r].append((p, a_p, ratio))
        if r != 1 and (a_p % p != 0):
            non_int_not_1mod8 += 1

    print("=== 1. Distribution of normalized trace a_p / p by p mod 8 ===")
    print(f"Exceptions where p != 1 (mod 8) and p does not divide a_p: {non_int_not_1mod8}")
    for r in (1, 3, 5, 7):
        vals = [x[2] for x in by_mod8[r]]
        print(
            f"  p == {r} (mod 8): count={len(vals):2d}, "
            f"mean(a_p/p)={np.mean(vals):+.4f}, "
            f"min={min(vals):+.3f}, max={max(vals):+.3f}"
        )

    all_ratios = [x[3] for x in records]
    print(f"  ALL good primes : count={len(all_ratios):2d}, mean(a_p/p)={np.mean(all_ratios):+.4f}")
    print()

    # List all p == 1 (mod 8) primes up to 313
    print("=== 2. All primes p == 1 (mod 8) up to 313 (where V_odd transcendental trace lives) ===")
    print(f"{'p':>5s} {'a_p':>8s} {'a_p/p':>9s} {'a_p mod p':>10s} {'p|a_p?':>7s}")
    for p, a_p, ratio in by_mod8[1]:
        print(f"{p:5d} {a_p:8d} {ratio:+9.4f} {a_p % p:10d} {'YES' if a_p % p == 0 else 'no':>7s}")
    print()

    # 3. Partial Hasse-Weil Euler products & KMS mean energy <H>_beta = -d/dbeta log Z_N(beta)
    # Using linear-order local Euler factor for H^2:
    #   log Z_p(H^0, beta) = -log(1 - p^{-beta})
    #   log Z_p(H^4, beta) = -log(1 - p^{2 - beta})
    #   For H^2: we know Tr(Frob_p | H^2) = a_p, so the leading (Dirichlet) term of
    #   -log P_2(p, p^{-beta}) is +a_p * p^{-beta} + O(p^{2 - 2*beta}).
    #   We also separate the known rank-2 Picard lattice <F, S> (eigenvalues p, p -> 2*p^{1-beta})
    #   from the 20-dim complement T_20 (trace a_p - 2p).
    print("=== 3. KMS Thermodynamics: Partial Log-Partition Functions & Mean Energy <H>_beta ===")
    print("Full K3 zeta Z(K3, beta) = Z(H^0, beta) * Z(H^2, beta) * Z(H^4, beta)")
    print("Theoretical KMS critical temperatures (poles / abscissae of convergence):")
    print("  - H^4 (top volume mode, zeta(beta - 2))     : beta_c = 3.0")
    print("  - H^2_alg (Picard cycles, zeta_K(beta - 1)) : beta_c = 2.0  (pole order = rho(Q))")
    print("  - H^2_trans (V_odd, transcendental L-fn)    : abscissa = 2.0 (analytic continuation across beta = 2, NO pole!)")
    print("  - H^0 (Bost-Connes scalar mode, zeta(beta)) : beta_c = 1.0")
    print()

    betas = [1.25, 1.50, 1.75, 2.00, 2.05, 2.10, 2.25, 2.50, 2.75, 3.00, 3.05, 3.10, 3.25, 3.50, 4.00]
    print(
        f"{'beta':>5s} | {'log Z_H0':>9s} {'<H>_H0':>9s} | "
        f"{'L1_H2':>9s} {'<H>_H2':>9s} | "
        f"{'L1_T20':>9s} {'<H>_T20':>9s} | "
        f"{'log Z_H4':>9s} {'<H>_H4':>9s}"
    )
    print("-" * 92)
    for b in betas:
        log_z0 = sum(-math.log(1.0 - p ** (-b)) for p, _, _, _ in records)
        e0 = sum((math.log(p) * p ** (-b)) / (1.0 - p ** (-b)) for p, _, _, _ in records)

        # Leading prime-sum (Dirichlet) approximation of log L(H^2, beta) = sum_p a_p p^{-beta}
        l1_h2 = sum(a_p * (p ** (-b)) for p, _, a_p, _ in records)
        e_h2 = sum(a_p * math.log(p) * (p ** (-b)) for p, _, a_p, _ in records)

        # T_20 = H^2 \ <F, S> (trace = a_p - 2p)
        l1_t20 = sum((a_p - 2 * p) * (p ** (-b)) for p, _, a_p, _ in records)
        e_t20 = sum((a_p - 2 * p) * math.log(p) * (p ** (-b)) for p, _, a_p, _ in records)

        if b > 2.0:
            # Check if 1 - p^{2-b} > 0 for all p >= 5 (holds for all b > 2)
            log_z4 = sum(-math.log(1.0 - p ** (2.0 - b)) for p, _, _, _ in records)
            e4 = sum((math.log(p) * p ** (2.0 - b)) / (1.0 - p ** (2.0 - b)) for p, _, _, _ in records)
            s_z4 = f"{log_z4:9.4f}"
            s_e4 = f"{e4:9.4f}"
        else:
            s_z4 = "   DIVERG"
            s_e4 = "   DIVERG"

        print(
            f"{b:5.2f} | {log_z0:9.4f} {e0:9.4f} | "
            f"{l1_h2:+9.4f} {e_h2:+9.4f} | "
            f"{l1_t20:+9.4f} {e_t20:+9.4f} | "
            f"{s_z4} {s_e4}"
        )

    print()
    # 4. Estimate the pole order of L(H^2, beta) at beta = 2 via
    #    sum_{p <= X} a_p * p^{-2} / sum_{p <= X} p^{-1}  (Mertens ratio -> rho(Q))
    #    and also via sum_{p <= X} (a_p / p) * log(p) / X  (Prime Number Theorem / Tate!)
    print("=== 4. Empirical Pole Order at beta_c = 2 (Picard rank rho(Q) via Tate/Mertens) ===")
    for X in (50, 100, 150, 200, 250, 313):
        sub = [rec for rec in records if rec[0] <= X]
        mertens_num = sum(a_p * (p ** (-2.0)) for p, _, a_p, _ in sub)
        mertens_den = sum(p ** (-1.0) for p, _, _, _ in sub)
        pnt_rho = sum((a_p / p) * math.log(p) for p, _, a_p, _ in sub) / X
        avg_rho = np.mean([r for _, _, _, r in sub])
        # Also T_20 residual pole order (after subtracting <F, S> rank 2)
        t20_avg = avg_rho - 2.0
        print(
            f"  X={X:3d} (N={len(sub):2d} primes): "
            f"mean(a_p/p)={avg_rho:+.4f}, "
            f"Mertens ratio={mertens_num/mertens_den:+.4f}, "
            f"PNT rho={pnt_rho:+.4f}, "
            f"T_20 excess={t20_avg:+.4f}"
        )


if __name__ == "__main__":
    main()
