"""
Experiment 6B (Clean Test — Zero Parameter Fitting):
Exact 4-dimensional unitary modular SL(2, Z) representation for the bosonic
Laughlin nu = 1/4 FQH state (U(1)_4 Chern-Simons, c = 1, even lattice Lambda = <v>
with |v^2| = 4 from Experiment 4) vs. our exact 24-fiber K3 monodromy generators
U = [[1, 0], [1, 1]] and T^{-1} = [[1, -1], [0, 1]] from Experiment 2.
"""

import cmath
import math
import numpy as np


def main():
    m = 4       # discriminant of even lattice <v> (v^2 = -4) => nu = 1/4 bosonic Laughlin
    c = 1.0     # chiral central charge of U(1)_4

    # 1. Exact 4x4 modular S, T_bare (pure spins h_a = a^2/8), and T_framed (with -c/24 Dedekind eta shift)
    S = np.zeros((m, m), dtype=np.complex128)
    T_bare = np.zeros((m, m), dtype=np.complex128)
    T_framed = np.zeros((m, m), dtype=np.complex128)
    for a in range(m):
        T_bare[a, a] = cmath.exp(2j * math.pi * (a * a / (2.0 * m)))
        T_framed[a, a] = cmath.exp(2j * math.pi * (a * a / (2.0 * m) - c / 24.0))
        for b in range(m):
            S[a, b] = (1.0 / math.sqrt(m)) * cmath.exp(-2j * math.pi * a * b / m)

    I4 = np.eye(m, dtype=np.complex128)
    C = np.array([[1, 0, 0, 0], [0, 0, 0, 1], [0, 0, 1, 0], [0, 1, 0, 0]], dtype=np.complex128)

    print("=== 1. Exact U(1)_4 (bosonic Laughlin nu = 1/4, c = 1) Modular Data ===")
    print(f"Unitarity ||S^dag S - I||                  = {np.linalg.norm(S.conj().T @ S - I4):.3e}")
    print(f"Unitarity ||T_framed^dag T_framed - I||    = {np.linalg.norm(T_framed.conj().T @ T_framed - I4):.3e}")
    print(f"Charge conjugation ||S^2 - C||             = {np.linalg.norm(S @ S - C):.3e}")
    phase_c8 = cmath.exp(2j * math.pi * c / 8.0)
    print(f"Bare relation   ||(S T_bare)^3 - e^(2pi i c/8) S^2|| = {np.linalg.norm(np.linalg.matrix_power(S @ T_bare, 3) - phase_c8 * C):.3e}")
    print(f"Framed relation ||(S T_framed)^3 - S^2||             = {np.linalg.norm(np.linalg.matrix_power(S @ T_framed, 3) - C):.3e}")
    print("Topological spins h_a = a^2 / 8 mod 1:", [f"{a}: {a*a}/8" for a in range(m)])

    verlinde_ok = True
    for a in range(m):
        for b in range(m):
            for cc in range(m):
                val = sum(S[a, d] * S[b, d] * S[cc, d].conjugate() / S[0, d] for d in range(m))
                expected = 1.0 if (a + b) % m == cc else 0.0
                if abs(val - expected) > 1e-12:
                    verlinde_ok = False
    print(f"Verlinde fusion rules N_{{ab}}^c == delta_{{a+b, c mod 4}} (Z/4Z anyons): {verlinde_ok}")
    print()

    # 2. Exact image of K3 monodromy generators U = S^-1 T^-1 S and T^-1 (Experiment 2)
    print("=== 2. Exact Image of K3 Monodromy (U, T^{-1}) in U(1)_4 Modular Rep ===")
    for label, Tmat in [("Framed (with -c/24 Dedekind eta shift)", T_framed),
                        ("Bare   (pure anyon spins h_a = a^2/8) ", T_bare)]:
        rho_Tinv = Tmat.conj().T
        rho_U = S.conj().T @ rho_Tinv @ S
        rho_UTinv = rho_U @ rho_Tinv
        print(f"  -- {label} --")
        for k, desc in [(3, "6 fibers  (quarter K3)"),
                        (6, "12 fibers (half K3 = dP_9)"),
                        (12, "24 fibers (FULL K3, chi = 24)")]:
            P = np.linalg.matrix_power(rho_UTinv, k)
            is_I = np.linalg.norm(P - P[0, 0] * I4) < 1e-11
            is_C = np.linalg.norm(P - P[0, 0] * C) < 1e-11
            mat_type = "I4" if is_I else ("C " if is_C else "other")
            ang = math.degrees(cmath.phase(P[0, 0]))
            print(f"    (U T^-1)^{k:2d} [{desc:29s}]: {P[0,0].real:+.6f}{P[0,0].imag:+.6f}i * {mat_type}  (phase = {ang:+.1f} deg)")
    print()

    # 3. Hurwitz braid move sigma_1 in B_24 inside U(4) (framed rep)
    M1 = S.conj().T @ T_framed.conj().T @ S
    M2 = T_framed.conj().T
    M1_new = M1 @ M2 @ M1.conj().T
    M2_new = M1
    prod_after = M1_new @ M2_new @ np.linalg.matrix_power(M1 @ M2, 11)
    print("=== 3. Hurwitz Braid Move sigma_1 in B_24 inside U(4) ===")
    print(f"  ||M1' M2' - M1 M2||        = {np.linalg.norm((M1_new @ M2_new) - (M1 @ M2)):.3e}")
    print(f"  ||Global 24-product - I4|| = {np.linalg.norm(prod_after - I4):.3e}")
    print()

    # 4. Exact q-expansion of the 4 U(1)_4 torus character numerators vs Experiment 5 Theta_<v>(q)
    print("=== 4. Torus Character Numerators vs Experiment 5 Lattice Theta Series ===")
    for a in range(m):
        terms = {}
        for n in range(-4, 5):
            num = (4 * n + a) ** 2
            if num <= 144:
                terms[num] = terms.get(num, 0) + 1
        s = " + ".join(f"{coef}*q^({num}/8)" if num % 8 != 0 else f"{coef}*q^{num//8}"
                       for num, coef in sorted(terms.items())[:5])
        print(f"  a = {a} (spin h_{a} = {a*a}/8): theta_{a}(q) = {s} + ...")


if __name__ == "__main__":
    main()
