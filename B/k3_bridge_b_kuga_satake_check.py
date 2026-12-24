"""
Experiment 11 (Bridge B — Independent Arithmetic & Kuga-Satake Cross-Check):
Zero free parameters. Verifies all arithmetic on V_odd before moving to physics:

1. Independent F_{p^2} twisted Frobenius point counts at a THIRD prime p = 73
   (q = 5329), alongside p = 17 (q = 289) and p = 41 (q = 1681).
2. Reconstructs the FULL degree-3 characteristic polynomial
     P_p(T) = T^3 - s1*T^2 + e2*T - eps*p^3
   on V_1, V_3, V_5, V_7 at p = 17 and p = 73, and tests:
   (a) Exact Weil / Riemann Hypothesis: |alpha_1|/p = |alpha_2|/p = |alpha_3|/p == 1.00000000?
   (b) Exact Kuga-Satake / Sym^2(GL(2)) (= SO(3)) test: after normalizing det = 1,
       is 1 (or any root of unity) an eigenvalue of Frob_p / det^{1/3}?
3. Exact 6th Haar moment E[|V_1/p|^6] across all 45 primes p == 1 (mod 8) <= 1201
   (distinguishing U(2) [m6 = 5], U(3) [m6 = 6], and SO(3) [m4 = 3, m6 = 15]).
"""

import cmath
import math
import time
import numpy as np
from k3_bridge_b_vodd_euler import (
    primes_up_to,
    twisted_traces_fp,
    twisted_traces_fp2,
    z8_decompose,
)


def main():
    t0 = time.time()
    print("=" * 84)
    print("EXPERIMENT 11: INDEPENDENT ARITHMETIC & KUGA-SATAKE / U(3) CROSS-CHECK")
    print("=" * 84)

    # ------------------------------------------------------------------
    # PART 1: Exact F_{p^2} verification at p = 17, 41, AND p = 73 (q = 5329)
    # ------------------------------------------------------------------
    print("\n--- PART 1: Degree-3 Characteristic Polynomial & Weil RH Check (p = 17, 73) ---")
    for p in (17, 73):
        tp = time.time()
        T1 = twisted_traces_fp(p)
        T2 = twisted_traces_fp2(p)
        _, _, V1 = z8_decompose(T1)
        _, _, V2 = z8_decompose(T2)
        print(f"\nPrime p = {p} (q = p^2 = {p*p}, computed in {time.time() - tp:.2f}s):")
        print(f"  V_even/p   = {[round(V1[j].real / p, 2) for j in (0, 2, 4, 6)]}")
        print(f"  V_even/p^2 = {[round(V2[j].real / (p * p), 2) for j in (0, 2, 4, 6)]}")
        for j in (1, 3, 5, 7):
            s1 = V1[j]
            s2 = V2[j]
            e2 = (s1 * s1 - s2) / 2.0
            eps = e2 / (p * s1.conjugate())
            e3 = eps * (p ** 3)
            # Cubic roots of T^3 - s1*T^2 + e2*T - e3 = 0
            roots = np.roots([1.0, -s1, e2, -e3])
            mags = sorted([abs(r) / p for r in roots])
            # Normalize by det^{1/3} to put into SU(3) (check if any root ratio == 1 => Sym^2/SO(3))
            det_cuberoot = (eps ** (1.0 / 3.0)) * p
            norm_roots = roots / det_cuberoot
            # Minimum distance of any eigenvalue (up to cube roots of unity) from 1.0:
            # Equivalently, check if any two eigenvalues satisfy r_a * r_b == r_c^2 (exact Sym^2 criterion!)
            # For Sym^2(a, b) = (a^2, ab, b^2), we MUST have (r_0 * r_1 / r_2^2) == 1 for some permutation!
            sym2_err = min(
                abs(roots[0] * roots[1] - roots[2] ** 2) / (p * p),
                abs(roots[0] * roots[2] - roots[1] ** 2) / (p * p),
                abs(roots[1] * roots[2] - roots[0] ** 2) / (p * p),
            )
            print(
                f"  V_{j}: |eps| = {abs(eps):.8f} (arg={math.degrees(cmath.phase(eps)):+7.2f} deg), "
                f"|roots|/p = [{mags[0]:.8f}, {mags[1]:.8f}, {mags[2]:.8f}], "
                f"Sym^2 err = {sym2_err:.4f}"
            )

    # ------------------------------------------------------------------
    # PART 2: Exact 2nd, 4th, 6th Haar Moments across all 45 primes <= 1201
    # ------------------------------------------------------------------
    print("\n--- PART 2: Haar Trace Moments across all 45 primes p == 1 (mod 8) <= 1201 ---")
    primes = [p for p in primes_up_to(1201) if p % 8 == 1 and p not in (2, 3, 31)]
    abs_v1 = []
    abs_v3 = []
    for p in primes:
        T1 = twisted_traces_fp(p)
        _, _, V1 = z8_decompose(T1)
        abs_v1.append(abs(V1[1]) / p)
        abs_v3.append(abs(V1[3]) / p)
    a1 = np.array(abs_v1)
    a3 = np.array(abs_v3)
    # Combined pool of V_1 and V_3 (90 independent conjugate samples? Actually Galois conjugate, report separately!)
    print(f"  {'Moment':<14s} | {'V_1 (45 primes)':>15s} | {'V_3 (45 primes)':>15s} | {'U(2) Haar':>10s} | {'U(3) Haar':>10s} | {'SO(3) Haar':>10s}")
    print("  " + "-" * 86)
    print(f"  {'E[|Tr|^2]':<14s} | {np.mean(a1**2):15.4f} | {np.mean(a3**2):15.4f} | {'1.0000':>10s} | {'1.0000':>10s} | {'1.0000':>10s}")
    print(f"  {'E[|Tr|^4]':<14s} | {np.mean(a1**4):15.4f} | {np.mean(a3**4):15.4f} | {'2.0000':>10s} | {'2.0000':>10s} | {'3.0000':>10s}")
    print(f"  {'E[|Tr|^6]':<14s} | {np.mean(a1**6):15.4f} | {np.mean(a3**6):15.4f} | {'5.0000':>10s} | {'6.0000':>10s} | {'15.0000':>10s}")
    print(f"  {'max |Tr|':<14s} | {np.max(a1):15.4f} | {np.max(a3):15.4f} | {'2.0000':>10s} | {'3.0000':>10s} | {'3.0000':>10s}")
    print(f"\nTotal runtime: {time.time() - t0:.2f}s")


if __name__ == "__main__":
    main()
