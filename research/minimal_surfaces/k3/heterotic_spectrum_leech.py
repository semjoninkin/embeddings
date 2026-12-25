"""
Method.
1. The Leech lattice is built through the extended binary Golay code [24, 12, 8].
   A vector x/sqrt(8) belongs to the lattice if the integer coordinates x_i
   are all of the same parity m (0 or 1), their sum is congruent to 4m modulo 8,
   and the positions where x_i is congruent to m + 2 modulo 4 form a Golay codeword.
   All vectors with squared length at most 4 are found by enumeration.
   Roots are the vectors with squared length 2. For comparison, the lattice E8 + E8
   is built in the same way.
2. Left (bosonic) sector: L0_L = N_L + p_L^2 / 2 - 1.
   Right (supersymmetric) sector, NS sector: L0_R = N_R + p_R^2 / 2 - 1/2,
   with the GSO condition; R sector: L0_R = N_R + p_R^2 / 2.
   Units: alpha' = 2. The space-time momentum is taken to be zero.
3. The mass shell means L0 = 0. The states of levels N = 0 and N = 1
   are enumerated in both sectors. Physical states are obtained
   as the tensor product of right and left states of equal mass.
4. Massless vector bosons: the right polarization psi^mu_{-1/2}|0>
   tensored with a left state with L0_L = 0.
   These are the oscillators alpha^i_{-1}|0> and the states |p> with p^2 = 2 (roots).
5. The geometry of compactification on K3 (gauge bundle, cohomology)
   is not included in this calculation. The calculation concerns the lattice part.
"""

from itertools import combinations, product

import numpy as np


def golay_code():
    residues = {(i * i) % 23 for i in range(1, 23)}
    base = np.zeros(23, dtype=np.int8)
    for i in residues:
        base[i] = 1
    rows = [np.concatenate([np.roll(base, shift), [np.roll(base, shift).sum() % 2]])
            for shift in range(23)]
    basis = []
    for row in rows:
        v = row.copy()
        for b in basis:
            piv = np.flatnonzero(b)[0]
            if v[piv]:
                v ^= b
        if v.any():
            basis.append(v)
    words = set()
    for coeffs in product([0, 1], repeat=len(basis)):
        w = np.zeros(24, dtype=np.int8)
        for c, b in zip(coeffs, basis):
            if c:
                w ^= b
        words.add(tuple(int(x) for x in w))
    code = np.array(sorted(words), dtype=np.int8)
    return code, len(basis)


def in_leech(x, code_set):
    x = np.asarray(x, dtype=int)
    parity = x % 2
    if not (np.all(parity == 0) or np.all(parity == 1)):
        return False
    m = int(parity[0])
    if int(x.sum()) % 8 != (4 * m) % 8:
        return False
    support = tuple(int(v) for v in ((x % 4) == ((m + 2) % 4)))
    return support in code_set


def enumerate_short(code_set, max_norm_sq=4.0):
    """All lattice vectors with 0 < x.x <= max_norm_sq.
    The coordinates x are integers, and the lattice vector equals x/sqrt(8).

    Even coordinates: the only nonzero values are +-2 and +-4, with the sum
    of squares at most 32. The positions of coordinates congruent to 2 modulo 4
    must form a Golay codeword, so the codewords are enumerated.
    Odd coordinates: all +-1, or one coordinate +-3 and the rest +-1.
    The set of signs is given by a Golay codeword."""
    limit = int(round(max_norm_sq * 8))
    found = set()
    code = [np.array(w, dtype=int) for w in code_set]

    for w in code:
        supp = np.flatnonzero(w)
        k = len(supp)
        if k == 0 or 4 * k > limit:
            continue
        for signs in product([-2, 2], repeat=k):
            x = np.zeros(24, dtype=int)
            x[supp] = signs
            if in_leech(x, code_set):
                found.add(tuple(int(v) for v in x))

    # Coordinates +-4 are congruent to 0 modulo 4 and do not belong to the support.
    # Two such coordinates give the sum of squares 32.
    if 32 <= limit:
        for i, j in combinations(range(24), 2):
            for si, sj in product([-4, 4], repeat=2):
                x = np.zeros(24, dtype=int)
                x[i], x[j] = si, sj
                if in_leech(x, code_set):
                    found.add(tuple(int(v) for v in x))

    # One coordinate +-4 and coordinates +-2 on a codeword.
    if 16 <= limit:
        for w in code:
            supp = np.flatnonzero(w)
            if len(supp) == 0 or 16 + 4 * len(supp) > limit:
                continue
            for i in range(24):
                if i in supp:
                    continue
                for s4 in (-4, 4):
                    for signs in product([-2, 2], repeat=len(supp)):
                        x = np.zeros(24, dtype=int)
                        x[supp] = signs
                        x[i] = s4
                        if in_leech(x, code_set):
                            found.add(tuple(int(v) for v in x))

    # Odd coordinates.
    for w in code:
        base = np.where(w == 1, -1, 1)
        if 24 <= limit and in_leech(base, code_set):
            found.add(tuple(int(v) for v in base))
        if 32 <= limit:
            for i in range(24):
                x = base.copy()
                x[i] = -3 * base[i]
                if in_leech(x, code_set):
                    found.add(tuple(int(v) for v in x))
                y = base.copy()
                y[i] = 3 * base[i]
                if in_leech(y, code_set):
                    found.add(tuple(int(v) for v in y))

    V = np.array(sorted(found), dtype=np.int64)
    norms = (V ** 2).sum(axis=1) / 8.0
    return V, norms


def e8_roots():
    roots = []
    for i, j in combinations(range(8), 2):
        for si, sj in product([-1, 1], repeat=2):
            v = np.zeros(8)
            v[i], v[j] = si, sj
            roots.append(v)
    for signs in product([-1, 1], repeat=8):
        if signs.count(-1) % 2 == 0:
            roots.append(np.array(signs) / 2.0)
    R = np.array(roots)
    return R


def main():
    code, dim = golay_code()
    code_set = {tuple(int(x) for x in w) for w in code}
    weights = {}
    for w in code:
        weights[int(w.sum())] = weights.get(int(w.sum()), 0) + 1
    print("Extended Golay code: dimension", dim, ", words", len(code))
    print("Weight distribution:", dict(sorted(weights.items())))

    V, norms = enumerate_short(code_set, 4.0)
    counts = {}
    for n in norms:
        key = round(float(n), 9)
        counts[key] = counts.get(key, 0) + 1
    print("\n=== Vectors of the Leech lattice with squared length at most 4 ===")
    for key in sorted(counts):
        print(f"squared length {key:g}: {counts[key]} vectors")

    roots_leech = int(counts.get(2.0, 0))
    minimal_leech = int(counts.get(4.0, 0))
    print("\nNumber of roots of the Leech lattice (squared length 2):", roots_leech)
    print("Number of minimal vectors of the Leech lattice (squared length 4):", minimal_leech)
    print("Matches the known number 196560:", minimal_leech == 196560)

    R8 = e8_roots()
    n_e8 = len(np.unique(R8, axis=0))
    print("\n=== For comparison: the lattice E8 + E8 ===")
    print("Roots of one E8:", n_e8)
    print("Roots of E8 + E8:", 2 * n_e8)
    print("Dimension of the algebra E8 + E8: 2 * (240 + 8) =", 2 * (n_e8 + 8))

    print("\n=== Splitting of the roots of the Leech lattice into two E8 ===")
    if roots_leech == 0:
        print("The Leech lattice has no roots, so there is no splitting of its roots into two E8.")
    else:
        print("Roots found:", roots_leech)

    # Mass operators
    print("\n=== Mass operator, left bosonic sector: L0_L = N_L + p^2/2 - 1 ===")
    print(f"{'N_L':>4} | {'p^2':>5} | {'L0_L':>7} | {'multiplicity':>10} | on shell")
    left_shell = []
    lattice_mult = {0.0: 1}
    lattice_mult.update(counts)
    for N in (0, 1):
        for p2 in sorted(lattice_mult):
            L = N + p2 / 2 - 1
            mult_lattice = lattice_mult[p2]
            if N == 0:
                osc = 1
            else:
                osc = 24  # alpha^i_{-1}
            mult = mult_lattice * osc
            on = abs(L) < 1e-12
            if on:
                left_shell.append((N, p2, mult))
            if mult_lattice or on:
                print(f"{N:>4} | {p2:>5g} | {L:>7g} | {mult:>10} | {'yes' if on else 'no'}")

    print("\n=== Mass operator, right supersymmetric NS sector: L0_R = N_R + p^2/2 - 1/2 ===")
    print("N_R is counted with half-integer modes; GSO keeps an odd number of fermionic modes.")
    print(f"{'N_R':>5} | {'p^2':>5} | {'L0_R':>7} | {'GSO':>5} | {'multiplicity':>10} | on shell")
    right_shell = []
    for NR, gso, osc, label in [(0.0, False, 1, "NS vacuum"),
                                (0.5, True, 8, "psi^mu_{-1/2}, 8 transverse directions"),
                                (1.0, False, None, "two fermionic modes, excluded by GSO")]:
        for p2 in sorted(lattice_mult):
            L = NR + p2 / 2 - 0.5
            if osc is None:
                mult = 0
            else:
                mult = lattice_mult[p2] * osc
            on = abs(L) < 1e-12 and gso
            if on:
                right_shell.append(("NS", NR, p2, mult, label))
            print(f"{NR:>5g} | {p2:>5g} | {L:>7g} | {'yes' if gso else 'no':>5} | {mult:>10} | {'yes' if on else 'no'}")

    print("\n=== Right R sector: L0_R = N_R + p^2/2 ===")
    print(f"{'N_R':>5} | {'p^2':>5} | {'L0_R':>7} | {'multiplicity':>10} | on shell")
    for NR in (0, 1):
        for p2 in sorted(lattice_mult):
            L = NR + p2 / 2
            mult = lattice_mult[p2] * (8 if NR == 0 else 0)
            on = abs(L) < 1e-12
            if on:
                right_shell.append(("R", NR, p2, mult, "R ground-state spinor"))
            print(f"{NR:>5} | {p2:>5g} | {L:>7g} | {mult:>10} | {'yes' if on else 'no'}")

    print("\n=== States on the mass shell L0 = 0 ===")
    print("Left sector:")
    for N, p2, mult in left_shell:
        print(f"  N_L = {N}, p^2 = {p2:g}, multiplicity {mult}")
    print("Right sector:")
    for sector, NR, p2, mult, label in right_shell:
        print(f"  {sector}: N_R = {NR:g}, p^2 = {p2:g}, multiplicity {mult}, {label}")

    print("\n=== Tensor product and massless states ===")
    left_total = sum(m for _, _, m in left_shell)
    for sector, NR, p2, mult, label in right_shell:
        print(f"  right {sector}, {label}: {mult} x left {left_total} = {mult * left_total}")

    cartan = 24
    vector_bosons = cartan + roots_leech
    print("\n=== Massless vector bosons ===")
    print("Oscillator states alpha^i_{-1}|0>, i = 1..24:", cartan)
    print("States from the roots of the Leech lattice:", roots_leech)
    print("Total massless vector bosons of the internal sector:", vector_bosons)
    print("For E8 x E8 there would be 16 oscillator states + 240 root states = 496.")
    print("E8 x E8 obtained:", vector_bosons == 496 and roots_leech == 240)

    print("\n=== Levels with nonzero multiplicity ===")
    print("Leech lattice, number of vectors by squared length:")
    print("  squared length 0: 1")
    for key in sorted(counts):
        if counts[key]:
            print(f"  squared length {key:g}: {counts[key]}")
    print("Left states on the shell:", left_shell)
    print("Right states on the shell:", [(s, nr, p, m) for s, nr, p, m, _ in right_shell])

    print("\n=== Summary ===")
    print(f"Roots of the Leech lattice: {roots_leech}.")
    print("Splitting into two E8: absent, since there are no roots.")
    print(f"Massless vector bosons of the internal sector: {vector_bosons}, that is, the 24 generators of u(1)^24.")
    print("E8 x E8 is not obtained from the roots of the Leech lattice.")
    print("Compactification on K3 is not included in the calculation.")


if __name__ == "__main__":
    main()
