"""
Experiment 7 (Direction 1 — Clean Test, Zero Free Parameters):
Borcherds Products, Kudla-Millson Generating Series, and the Weil Representation
for the Elliptic K3 Surface X: y^2 = x^3 + (t^8 - 1)x + t^12.

Tests cleanly without parameter fitting:
1. Exact discriminant group A_M = M^v / M ~= Z/4Z and finite quadratic form q_M
   for M = <F, S, P> (Gram det = 4, sig = (1, 2)), and its Nikulin orthogonal
   complement T_M = M^perp in the unimodular K3 lattice Lambda_K3 (sig = (2, 17)).
2. Exact Weil representation rho_{T_M}(S), rho_{T_M}(T) on C[Z/4Z]:
   - Unitarity, Mp(2, Z) relations rho(S)^2 = -i*C, (rho(S) rho(T))^3 = rho(S)^2.
   - Exact comparison against the U(1)_4 (bosonic Laughlin nu=1/4) modular matrices
     from Experiment 6B.
3. Exact Borcherds multiplicative lift on Sh(SO(2, 18)) (even unimodular lattice
   L_{2,18} = U^2 + E_8(-1)^2, signature (2, 18)):
   - Exact q-expansions of E_4(tau), E_6(tau), Delta(tau), j(tau), E_10(tau) = E_4*E_6.
   - Construction of the unique weight -8 weakly holomorphic modular forms
     f_{Z(1)}(tau) = E_4 / Delta = q^{-1} + c_1(0) + O(q)
     f_{Z(2)}(tau) = (j - 1008) * E_4 / Delta = q^{-2} + 0*q^{-1} + c_2(0) + O(q)
     whose Borcherds products have pure Noether-Lefschetz divisors [Z(1)] and [Z(2)].
   - Exact residue / Serre duality verification against Kudla-Millson generating
     series E_10(tau) (dim S_10(SL(2,Z)) = 0 => zero obstruction):
     const_term(f_{Z(d)} * E_10) == 0 for d = 1, 2, 3!
"""

import cmath
import math
from fractions import Fraction
import numpy as np


def poly_mul(a, b, n_terms):
    res = [0] * n_terms
    for i in range(min(len(a), n_terms)):
        ai = a[i]
        if ai == 0:
            continue
        for j in range(min(len(b), n_terms - i)):
            res[i + j] += ai * b[j]
    return res


def poly_inv(a, n_terms):
    """Exact integer power series inverse for a[0] == 1."""
    assert a[0] == 1
    inv = [0] * n_terms
    inv[0] = 1
    for n in range(1, n_terms):
        s = 0
        for k in range(1, min(len(a), n + 1)):
            s += a[k] * inv[n - k]
        inv[n] = -s
    return inv


def sigma_k(n, k):
    s = 0
    for d in range(1, int(math.isqrt(n)) + 1):
        if n % d == 0:
            s += d ** k
            if d * d != n:
                s += (n // d) ** k
    return s


def main():
    print("=" * 78)
    print("EXPERIMENT 7: BORCHERDS PRODUCTS, KUDLA-MILLSON THETA & WEIL REP ON K3")
    print("=" * 78)

    # ------------------------------------------------------------------
    # PART 1: Exact Gram matrix of M = <F, S, P> and discriminant form
    # ------------------------------------------------------------------
    print("\n--- PART 1: Exact Discriminant Group A_M = M^v/M and Nikulin Glueing ---")
    # Basis (F, S, P): F^2=0, F.S=1, F.P=1, S^2=-2, S.P=0, P^2=-2
    G = np.array([[0, 1, 1], [1, -2, 0], [1, 0, -2]], dtype=int)
    det_G = int(round(np.linalg.det(G)))
    eigs = np.linalg.eigvalsh(G)
    sig = (int(np.sum(eigs > 1e-9)), int(np.sum(eigs < -1e-9)))
    print(f"Gram matrix G_M = {G.tolist()}")
    print(f"det(G_M) = {det_G}, signature = {sig}")

    # Exact inverse using Fraction
    # G^{-1} = (1/4) * [[4, 2, 2], [2, -1, 1], [2, 1, -1]]
    G_inv = [
        [Fraction(1, 1), Fraction(1, 2), Fraction(1, 2)],
        [Fraction(1, 2), Fraction(-1, 4), Fraction(1, 4)],
        [Fraction(1, 2), Fraction(1, 4), Fraction(-1, 4)],
    ]
    # Verify G * G_inv == I_3 exactly
    prod = [
        [sum(Fraction(int(G[i, k])) * G_inv[k][j] for k in range(3)) for j in range(3)]
        for i in range(3)
    ]
    assert prod == [[Fraction(1 if i == j else 0) for j in range(3)] for i in range(3)]
    print("Exact Fraction check G_M * G_M^{-1} == I_3: True")

    # Orthogonal generator v = P - S - 2F -> coords (-2, -1, 1)
    v = np.array([-2, -1, 1], dtype=int)
    v_sq = int(v @ G @ v)
    print(f"v = P - S - 2F, v^2 = {v_sq}, generator of A_M = v/4 (order 4)")

    print("Finite quadratic forms (mod 1):")
    print("  a in Z/4Z | q_M(a) [M = <F,S,P>] | q_{T_M}(a) = -q_M(a) [T_M = M^perp in K3]")
    q_M = []
    q_TM = []
    for a in range(4):
        qm = Fraction(a * a * v_sq, 2 * 16)  # (a/4)^2 * v^2 / 2 = -a^2/8
        qm_mod1 = qm - math.floor(qm)
        qtm = -qm
        qtm_mod1 = qtm - math.floor(qtm)
        q_M.append(qm_mod1)
        q_TM.append(qtm_mod1)
        print(f"      {a}     |       {str(qm_mod1):>8s}       |                  {str(qtm_mod1):>8s}")

    # ------------------------------------------------------------------
    # PART 2: Exact Weil representation rho_{T_M} vs Experiment 6B U(1)_4
    # ------------------------------------------------------------------
    print("\n--- PART 2: Exact Weil Representation rho_{T_M} vs U(1)_4 (Exp 6B) ---")
    # T_M = M^perp in Lambda_K3 has signature (b+, b-) = (2, 17), b+ - b- = -15
    b_plus, b_minus = 2, 17
    sig_diff = b_plus - b_minus  # -15 === 1 (mod 8)
    m = 4

    rho_T = np.diag([cmath.exp(2j * math.pi * float(q_TM[a])) for a in range(m)])
    # Borcherds Weil rep S-matrix: (1/sqrt(|A|)) * e^{-2*pi*i*(b+ - b-)/8} * e^{-2*pi*i*B(a,b)}
    # where B(a,b) = q_{T_M}(a+b) - q_{T_M}(a) - q_{T_M}(b) = a*b/4 mod 1
    sig_phase = cmath.exp(-2j * math.pi * sig_diff / 8.0)  # e^{+15*2pi*i/8} = e^{-i*pi/4}
    rho_S = np.zeros((m, m), dtype=np.complex128)
    for a in range(m):
        for b in range(m):
            B_ab = (a * b) / 4.0
            rho_S[a, b] = (1.0 / math.sqrt(m)) * sig_phase * cmath.exp(-2j * math.pi * B_ab)

    # Charge conjugation C_{a,b} = delta_{a, -b mod 4}
    C = np.zeros((m, m), dtype=np.complex128)
    for a in range(m):
        C[a, (-a) % m] = 1.0

    err_S_unit = np.linalg.norm(rho_S.conj().T @ rho_S - np.eye(m))
    err_T_unit = np.linalg.norm(rho_T.conj().T @ rho_T - np.eye(m))
    # In Mp(2, Z), rho_L(S)^2 = e^{-2*pi*i*(b+ - b-)/4} * C
    Z_expected = cmath.exp(-2j * math.pi * sig_diff / 4.0) * C  # -i * C
    err_S2 = np.linalg.norm(rho_S @ rho_S - Z_expected)
    err_ST3 = np.linalg.norm(np.linalg.matrix_power(rho_S @ rho_T, 3) - rho_S @ rho_S)

    print(f"Signature of T_M = ({b_plus}, {b_minus}), b+ - b- = {sig_diff} (=== {sig_diff % 8} mod 8)")
    print(f"||rho_S^dagger rho_S - I|| = {err_S_unit:.3e}")
    print(f"||rho_T^dagger rho_T - I|| = {err_T_unit:.3e}")
    print(f"||rho_S^2 - (-i * C)||     = {err_S2:.3e}   [exact Mp(2, Z) center Z]")
    print(f"||(rho_S rho_T)^3 - rho_S^2|| = {err_ST3:.3e}   [exact Mp(2, Z) relation]")

    # Compare directly with Experiment 6B U(1)_4 (bare) matrices
    S_u14 = np.array(
        [[(1.0 / math.sqrt(m)) * cmath.exp(-2j * math.pi * a * b / m) for b in range(m)] for a in range(m)],
        dtype=np.complex128,
    )
    T_u14_bare = np.diag([cmath.exp(2j * math.pi * (a * a / (2.0 * m))) for a in range(m)])

    err_T_match = np.linalg.norm(rho_T - T_u14_bare)
    err_S_match = np.linalg.norm(rho_S - sig_phase * S_u14)
    print(f"Exact match rho_T == T_bare^{{U(1)_4}}:               error = {err_T_match:.3e}")
    print(f"Exact match rho_S == e^(-i*pi/4) * S^{{U(1)_4}}:      error = {err_S_match:.3e}")

    # ------------------------------------------------------------------
    # PART 3: Exact Borcherds Lift & Kudla-Millson Series on Sh(SO(2, 18))
    # ------------------------------------------------------------------
    print("\n--- PART 3: Exact Borcherds Lift & Kudla-Millson Modularity on Sh(SO(2,18)) ---")
    N = 12
    E4 = [1] + [240 * sigma_k(n, 3) for n in range(1, N)]
    E6 = [1] + [-504 * sigma_k(n, 5) for n in range(1, N)]
    E10 = poly_mul(E4, E6, N)

    # Delta(q) = q * prod_{n>=1} (1 - q^n)^24; let delta_bar(q) = Delta(q)/q = 1 - 24q + 252q^2 - ...
    delta_bar = [1] + [0] * (N - 1)
    for k in range(1, N):
        # Multiply by (1 - q^k)^24 via 24 steps of (1 - q^k)
        for _ in range(24):
            for idx in range(N - 1, k - 1, -1):
                delta_bar[idx] -= delta_bar[idx - k]
    inv_delta_bar = poly_inv(delta_bar, N)

    # E4 / Delta = q^{-1} * (E4 * inv_delta_bar)
    # Index p corresponds to q^{p - 1}
    f_Z1 = poly_mul(E4, inv_delta_bar, N)
    # j(tau) = E4^3 / Delta = q^{-1} * (E4^3 * inv_delta_bar)
    E4_3 = poly_mul(poly_mul(E4, E4, N), E4, N)
    j_series = poly_mul(E4_3, inv_delta_bar, N)

    print("Exact modular building blocks:")
    print(f"  E_4(q)  = 1 + {E4[1]} q + {E4[2]} q^2 + {E4[3]} q^3 + ...")
    print(f"  E_6(q)  = 1 + {E6[1]} q + {E6[2]} q^2 + {E6[3]} q^3 + ...")
    print(f"  E_10(q) = 1 + {E10[1]} q + {E10[2]} q^2 + {E10[3]} q^3 + {E10[4]} q^4 + ...")
    print(f"  j(q)    = q^-1 + {j_series[1]} + {j_series[2]} q + {j_series[3]} q^2 + ...")

    # f_{Z(1)} = E4 / Delta = q^-1 + c_1(0) + c_1(1) q + ...
    print("\nWeight -8 weakly holomorphic Borcherds inputs on L_{2,18} (dim S_10 = 0 => zero obstruction):")
    print(f"  f_{{Z(1)}}(q) = E_4 / Delta = q^-1 + {f_Z1[1]} + {f_Z1[2]} q + {f_Z1[3]} q^2 + ...")

    # f_{Z(2)} = (j - (744 + 264)) * E_4 / Delta = (j - 1008) * f_{Z(1)}
    # In q^{-2} shifted indexing (index p -> q^{p - 2}):
    j_times_fZ1 = poly_mul(j_series, f_Z1, N)  # index p -> q^{p - 2}
    # Subtract 1008 * f_Z1 (shifted by +1 in index since f_Z1 starts at q^-1)
    c_kill = j_times_fZ1[1]  # should be 744 + 264 = 1008
    f_Z2 = [j_times_fZ1[p] - (c_kill * f_Z1[p - 1] if p >= 1 else 0) for p in range(N)]
    print(f"  j * (E_4/Delta) has q^-1 coeff = {c_kill} (744 + 264 = {744 + 264})")
    print(f"  f_{{Z(2)}}(q) = (j - {c_kill}) * E_4 / Delta")
    print(f"              = {f_Z2[0]} q^-2 + {f_Z2[1]} q^-1 + {f_Z2[2]} + {f_Z2[3]} q + {f_Z2[4]} q^2 + ...")

    # Also build f_{Z(3)} = q^-3 + 0*q^-2 + 0*q^-1 + c_3(0) + O(q)
    # Using j * f_{Z(2)} (starts at q^-3) minus multiples of f_{Z(2)} and f_{Z(1)}
    j_times_fZ2 = poly_mul(j_series, f_Z2, N)  # index p -> q^{p - 3}
    a2 = j_times_fZ2[1]
    a1 = j_times_fZ2[2] - a2 * f_Z2[1]
    f_Z3 = [
        j_times_fZ2[p]
        - (a2 * f_Z2[p - 1] if p >= 1 else 0)
        - (a1 * f_Z1[p - 2] if p >= 2 else 0)
        for p in range(N)
    ]
    print(f"  f_{{Z(3)}}(q) = q^-3 + {f_Z3[1]} q^-2 + {f_Z3[2]} q^-1 + {f_Z3[3]} + {f_Z3[4]} q + ...")

    # Exact Serre duality / Kudla-Millson check:
    # Constant term of f_{Z(d)}(tau) * E_10(tau) MUST be 0 => c_d(0) == -E_10[d]!
    print("\n--- EXACT SERRE DUALITY / BORCHERDS WEIGHT vs KUDLA-MILLSON E_10(q) ---")
    checks = [
        (1, f_Z1[1], E10[1], "Z(1)  [v^2 = -2]"),
        (2, f_Z2[2], E10[2], "Z(2)  [v^2 = -4, OUR K3 SECTION P(t) = (0, t^6)!]"),
        (3, f_Z3[3], E10[3], "Z(3)  [v^2 = -6]"),
    ]
    for d, c0, e10_d, label in checks:
        residue = c0 + e10_d  # coeff of q^0 in (q^-d + c0 + O(q)) * (1 + ... + e10_d q^d + ...)
        weight_k = Fraction(c0, 2)
        ratio = Fraction(c0, f_Z1[1])
        print(f"  d = {d} ({label}):")
        print(f"    Borcherds input const term c_{d}(0) = +{c0}")
        print(f"    Kudla-Millson E_10 coeff a_{d}      = {e10_d}")
        print(f"    Exact residue c_{d}(0) + a_{d}      = {residue}   (EXACT ZERO: {residue == 0})")
        print(f"    Borcherds product weight k = c_{d}(0)/2 = {weight_k},  deg(Z({d}))/deg(Z(1)) = {ratio}")


if __name__ == "__main__":
    main()
