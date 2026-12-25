"""
Check of the passage of geometric chirality (the Dirac index) into the fermion
spectrum through external gauge representations.

Continuation of the calculation from k3_dirac_index_chirality.py.

Method.
1. Elliptic K3: y^2 = x^3 + (t^8 - 1) x + t^12.
   The Dirac index on K3 equals 2. Zero modes of the spin operator:
   left h^0(S+) = 2, right h^0(S-) = 0.
2. The space of fermion states is built as the tensor product
   of the space of zero modes with a representation R of an external gauge group.
   The groups u(1), su(2), su(3) act on the fermion fields and are not embedded
   in the connection on K3.
       number of left modes  = h^0(S+) * dim R,
       number of right modes = h^0(S-) * dim R.
3. For each group it is checked whether the difference of left and right
   modes is preserved in the full spectrum. If the difference is nonzero, "chiral" is printed,
   otherwise "non-chiral".
4. Number of generations according to the request: the dimension of the space of left modes,
   divided by the number of components of the representation, that is,
   (h^0(S+) * dim R) / dim R.
5. In addition, for each representation it is indicated whether it is complex,
   that is, whether it differs from its conjugate. This property of the representation
   does not by itself change the count above.

Limitation. Here the representation multiplies the multiplicity of both chiralities
equally. A compactification with a gauge bundle on K3, in which
left and right fermions may transform in different representations,
is not included in this calculation.
"""

import numpy as np


def main():
    print("=== 1. Elliptic K3 and zero modes ===")
    print("y^2 = x^3 + (t^8 - 1) x + t^12")
    c1_sq = 0
    c2 = 24
    index = (2 * c2 - c1_sq) / 24
    left0 = 1 + 1   # h^{0,0} + h^{0,2}
    right0 = 0      # h^{0,1}
    print("Dirac index:", index)
    print("Left zero modes h^0(S+):", left0)
    print("Right zero modes h^0(S-):", right0)
    print("Difference:", left0 - right0)

    # Representations: name, dimension, whether complex
    representations = [
        ("u(1)", "charge +1", 1, True),
        ("u(1)", "charge 0", 1, False),
        ("u(1)", "charge -1", 1, True),
        ("su(2)", "singlet 1", 1, False),
        ("su(2)", "fundamental 2", 2, False),
        ("su(2)", "adjoint 3", 3, False),
        ("su(3)", "singlet 1", 1, False),
        ("su(3)", "fundamental 3", 3, True),
        ("su(3)", "antifundamental 3*", 3, True),
        ("su(3)", "adjoint 8", 8, False),
    ]

    print("\n=== 2. Tensor product of zero modes with representations ===")
    header = (f"{'group':<7} | {'representation':<24} | {'dim R':>5} | {'left':>6} | "
              f"{'right':>6} | {'difference':>8} | {'generations':>9} | {'complex':>11} | result")
    print(header)
    print("-" * len(header))
    rows = []
    for group, rep, dim, is_complex in representations:
        left = left0 * dim
        right = right0 * dim
        diff = left - right
        generations = left / dim
        verdict = "chiral" if diff != 0 else "non-chiral"
        rows.append((group, rep, dim, left, right, diff, generations, is_complex, verdict))
        print(f"{group:<7} | {rep:<24} | {dim:>5} | {left:>6} | {right:>6} | {diff:>8} | "
              f"{generations:>9g} | {'yes' if is_complex else 'no':>11} | {verdict}")

    print("\n=== 3. Summary by group ===")
    for group in ("u(1)", "su(2)", "su(3)"):
        sub = [r for r in rows if r[0] == group]
        verdicts = sorted({r[8] for r in sub})
        gens = sorted({r[6] for r in sub})
        print(f"{group}: representations {len(sub)}; result in the full spectrum: {', '.join(verdicts)}; "
              f"number of generations: {', '.join(f'{x:g}' for x in gens)}")

    print("\n=== 4. Matrix check ===")
    # The index as the trace of the chirality operator on the zero modes,
    # tensored with the identity matrix of the representation.
    gamma = np.diag([1.0] * left0 + [-1.0] * right0)
    for group, rep, dim, is_complex in representations:
        full = np.kron(gamma, np.eye(dim))
        eig = np.linalg.eigvalsh(full)
        left = int(np.sum(eig > 0))
        right = int(np.sum(eig < 0))
        print(f"{group}, {rep}: dimension {full.shape[0]}, left {left}, right {right}, "
              f"trace of the chirality operator {np.trace(full):g}")

    print("\n=== Summary ===")
    all_chiral = all(r[8] == "chiral" for r in rows)
    print("The asymmetry is preserved in all checked representations:", all_chiral)
    print("The difference equals 2 * dim R and is not cancelled in any case.")
    print("The number of generations by the formula from the request equals", left0, "for each representation.")
    print("This number equals the Dirac index and does not depend on the group.")
    print("Three generations were not obtained.")


if __name__ == "__main__":
    main()
