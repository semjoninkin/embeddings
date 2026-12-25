"""
Method.
The K3 periods act as a background modulating the left sector.

1. The elliptic K3 is given by the equation y^2 = x^3 + (t^8 - 1) x + t^12.
   The periods of the holomorphic 2-form Omega = dt ^ dx/(2y) are computed in the same way
   as in the script plebanski_connection_section_k3.py: the fiber periods dx/y
   are integrated along three paths in the base. This gives a 3 x 2 matrix.
   These periods are taken as the moduli of the compactification.

2. The Leech lattice is built through the extended Golay code [24, 12, 8],
   as in heterotic_spectrum_leech.py.

3. Left bosonic sector:
       L0_L = N_L + p^2 / 2 - 1 + delta_K3.
   The right supersymmetric sector remains unshifted:
       NS: L0_R = N_R + p^2 / 2 - 1/2,  R: L0_R = N_R + p^2 / 2.
   The shift delta_K3 is checked in several variants built
   from the period matrix. Separately, the shift that would be
   needed for the minimal vectors of the Leech lattice with p^2 = 4 to become
   massless is computed.

4. The roots of E8 x E8 are sought not among the lattice vectors but among the states
   whose weight p^2 / 2 is compensated by the contribution of the K3 periods so
   that the state lands on the mass shell L0_L = 0.
   The resulting number is compared with the 240 roots of each E8 and with the 480
   roots of E8 x E8.

Limitation. The formula by which the K3 periods should enter the mass
operator is not fixed by theory for this setup. Therefore the shift variants
below are chosen for checking and are marked as such. Fitting the shift to
the desired result is separately labeled as a fit.
"""

from itertools import combinations, product

import numpy as np


# ---------------------------------------------------------------
# Elliptic K3 and periods
# ---------------------------------------------------------------
def f(t):
    return t**8 - 1


def g(t):
    return t**12


def discriminant(t):
    return -16 * (4 * f(t)**3 + 27 * g(t)**2)


def fiber_roots(t):
    return np.roots([1.0, 0.0, f(t), g(t)])


def agm_period_integral(e_from, e_to, e_other, n=4000):
    u = (np.arange(n) + 0.5) * (np.pi / 2) / n
    x = e_from + (e_to - e_from) * np.sin(u)**2
    integrand = 2.0 / np.sqrt((e_from - e_to) * (x - e_other) + 0j)
    return np.sum(integrand) * (np.pi / 2) / n


def fiber_periods(t):
    e = fiber_roots(t)
    e = e[np.argsort(e.real)]
    return np.array([
        agm_period_integral(e[0], e[1], e[2]),
        agm_period_integral(e[1], e[2], e[0]),
    ])


def two_form_period(t_start, t_end, which, n=600):
    s = (np.arange(n) + 0.5) / n
    ts = t_start + (t_end - t_start) * s
    vals = np.array([2 * fiber_periods(complex(t))[which] for t in ts])
    return np.sum(vals) * (t_end - t_start) / n


def period_matrix():
    delta_coeffs = np.polynomial.polynomial.polyadd(
        4 * np.polynomial.polynomial.polypow(np.array([-1] + [0] * 7 + [1], dtype=float), 3),
        27 * np.polynomial.polynomial.polypow(np.array([0] * 12 + [1], dtype=float), 2))
    delta_coeffs = -16 * delta_coeffs
    singular = np.roots(delta_coeffs[::-1])
    real_sing = sorted({round(z.real, 10) for z in singular if abs(z.imag) < 1e-8})
    paths = list(zip(real_sing[:-1], real_sing[1:]))
    paths += [(0.0, 0.5), (0.5j, 0.0)]
    rows = []
    for a, b in paths:
        rows.append([two_form_period(complex(a), complex(b), 0),
                     two_form_period(complex(a), complex(b), 1)])
    return np.array(rows), len(singular)


# ---------------------------------------------------------------
# Leech lattice
# ---------------------------------------------------------------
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
    return np.array(sorted(words), dtype=np.int8), len(basis)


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


def leech_short_vectors(code_set):
    found = set()
    code = [np.array(w, dtype=int) for w in code_set]
    for w in code:
        supp = np.flatnonzero(w)
        k = len(supp)
        if k == 0 or 4 * k > 32:
            continue
        for signs in product([-2, 2], repeat=k):
            x = np.zeros(24, dtype=int)
            x[supp] = signs
            if in_leech(x, code_set):
                found.add(tuple(int(v) for v in x))
    for i, j in combinations(range(24), 2):
        for si, sj in product([-4, 4], repeat=2):
            x = np.zeros(24, dtype=int)
            x[i], x[j] = si, sj
            if in_leech(x, code_set):
                found.add(tuple(int(v) for v in x))
    for w in code:
        supp = np.flatnonzero(w)
        if len(supp) == 0 or 16 + 4 * len(supp) > 32:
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
    for w in code:
        base = np.where(w == 1, -1, 1)
        if in_leech(base, code_set):
            found.add(tuple(int(v) for v in base))
        for i in range(24):
            for factor in (-3, 3):
                x = base.copy()
                x[i] = factor * base[i]
                if in_leech(x, code_set):
                    found.add(tuple(int(v) for v in x))
    V = np.array(sorted(found), dtype=np.int64)
    return V, (V ** 2).sum(axis=1) / 8.0


def e8_roots_count():
    roots = set()
    for i, j in combinations(range(8), 2):
        for si, sj in product([-1, 1], repeat=2):
            v = [0.0] * 8
            v[i], v[j] = si, sj
            roots.add(tuple(v))
    for signs in product([-1, 1], repeat=8):
        if signs.count(-1) % 2 == 0:
            roots.add(tuple(s / 2 for s in signs))
    return len(roots)


def left_level(N, p2, delta):
    return N + p2 / 2 - 1 + delta


def main():
    np.set_printoptions(precision=6, suppress=True, linewidth=120)
    print("=== 1. Elliptic K3 and the period matrix ===")
    print("y^2 = x^3 + (t^8 - 1) x + t^12")
    P, n_sing = period_matrix()
    print("Number of roots of the discriminant:", n_sing)
    print("Period matrix of the holomorphic 2-form, shape", P.shape)
    print(P)
    absP = np.abs(P)
    print("Absolute values of the entries of the period matrix:")
    print(absP)

    code, dim = golay_code()
    code_set = {tuple(int(x) for x in w) for w in code}
    V, norms = leech_short_vectors(code_set)
    counts = {0.0: 1}
    for n in norms:
        key = round(float(n), 9)
        counts[key] = counts.get(key, 0) + 1
    print("\n=== 2. Leech lattice ===")
    print("Golay code: dimension", dim, ", words", len(code))
    for key in sorted(counts):
        print(f"  squared length {key:g}: {counts[key]} vectors")
    roots = counts.get(2.0, 0)
    minimal = counts.get(4.0, 0)
    print("Roots of the Leech lattice:", roots)

    e8 = e8_roots_count()
    print("\n=== 3. For comparison: E8 x E8 ===")
    print("Roots of one E8:", e8)
    print("Roots of E8 x E8:", 2 * e8)

    # Shifts from the periods.
    # Normalization of the periods: ratios of absolute values and the ratio to the matrix norm.
    singular_values = np.linalg.svd(P, compute_uv=False)
    ratios = {
        "|P[1,0]| / |P[0,0]|": absP[1, 0] / absP[0, 0],
        "|P[1,1]| / |P[0,1]|": absP[1, 1] / absP[0, 1],
        "|P[2,0]| / |P[0,0]|": absP[2, 0] / absP[0, 0],
        "|P[2,1]| / |P[0,1]|": absP[2, 1] / absP[0, 1],
        "second singular value / first": singular_values[1] / singular_values[0],
    }
    print("\n=== 4. Quantities built from the period matrix ===")
    print("Singular values of the period matrix:", singular_values)
    for name, value in ratios.items():
        print(f"  {name}: {value:.6f}")

    required = 1 - 4 / 2  # so that N_L = 0, p^2 = 4 gives L0_L = 0
    print("\nShift needed for the state with N_L = 0 and p^2 = 4")
    print("to land on the shell L0_L = 0:", required)

    variants = [("no shift", 0.0)]
    for name, value in ratios.items():
        variants.append((f"delta = -({name})", -float(value)))
        variants.append((f"delta = +({name})", float(value)))
    variants.append(("fit: delta = -1", float(required)))

    print("\n=== 5. Left sector with the K3 contribution: L0_L = N_L + p^2/2 - 1 + delta_K3 ===")
    print(f"{'variant':<48} | {'delta':>9} | {'L0 at N=0, p^2=4':>18} | {'L0 at N=1, p^2=0':>18} | {'massless vectors':>17}")
    results = []
    for name, delta in variants:
        L_min = left_level(0, 4.0, delta)
        L_osc = left_level(1, 0.0, delta)
        massless = 0
        parts = []
        # oscillators at p = 0
        if abs(L_osc) < 1e-9:
            massless += 24
            parts.append(("oscillators alpha^i_{-1}|0>", 24))
        # lattice states at N = 0
        for p2, mult in sorted(counts.items()):
            if p2 == 0:
                continue
            if abs(left_level(0, p2, delta)) < 1e-9:
                massless += mult
                parts.append((f"lattice states with p^2 = {p2:g}", mult))
        # lattice states at N = 1: 24 oscillators for each vector
        for p2, mult in sorted(counts.items()):
            if p2 == 0:
                continue
            if abs(left_level(1, p2, delta)) < 1e-9:
                massless += 24 * mult
                parts.append((f"oscillators and lattice, p^2 = {p2:g}", 24 * mult))
        results.append((name, delta, massless, parts))
        print(f"{name:<48} | {delta:>9.6f} | {L_min:>18.6f} | {L_osc:>18.6f} | {massless:>17}")

    print("\n=== 6. Right supersymmetric sector, no shift ===")
    print("NS: N_R = 1/2, p^2 = 0: L0_R =", 0.5 - 0.5, ", multiplicity 8")
    print("R:  N_R = 0,   p^2 = 0: L0_R =", 0.0, ", multiplicity 8")
    for p2, mult in sorted(counts.items()):
        if p2:
            print(f"NS: N_R = 1/2, p^2 = {p2:g}: L0_R = {0.5 + p2/2 - 0.5:g}, multiplicity {8 * mult}")
            print(f"R:  N_R = 0,   p^2 = {p2:g}: L0_R = {p2/2:g}, multiplicity {8 * mult}")

    print("\n=== 7. States with nonzero multiplicity on the shell L0_L = 0 ===")
    for name, delta, massless, parts in results:
        print(f"{name}, delta = {delta:.6f}: total {massless}")
        if not parts:
            print("    no massless states")
        for label, mult in parts:
            print(f"    {label}: {mult}")

    print("\n=== 8. Attempt to obtain the roots of E8 x E8 by compensating the weight with the periods ===")
    fitted = [r for r in results if r[0].startswith("fit")][0]
    fitted_lattice = sum(m for label, m in fitted[3] if label.startswith("lattice states"))
    print("With the fitted shift delta = -1, the minimal vectors")
    print("of the Leech lattice with p^2 = 4 land on the shell. Their number:", fitted_lattice)
    print("This is neither 240 nor 480.")
    period_variants = [r for r in results if not r[0].startswith("fit") and r[0] != "no shift"]
    compensated = [r for r in period_variants
                   if any(label.startswith("lattice states") for label, _ in r[3])]
    print("Number of shifts from the periods for which the lattice states with p^2 = 4")
    print("land on the shell:", len(compensated))

    print("\n=== 9. Agreement with E8 x E8 ===")
    any_match = False
    for name, delta, massless, parts in results:
        lattice_states = sum(m for label, m in parts if label.startswith("lattice states"))
        match = lattice_states in (e8, 2 * e8) or massless == 496
        any_match = any_match or match
        print(f"{name:<48}: lattice states {lattice_states:>7}, total {massless:>7}, agreement with E8 x E8: {'yes' if match else 'no'}")

    print("\n=== Summary ===")
    print("Roots in the Leech lattice itself:", roots)
    print("Minimal vectors with squared length 4:", minimal)
    base = [r for r in results if r[0] == "no shift"][0]
    print("Massless vector bosons without the K3 contribution:", base[2])
    print("Massless lattice states with the fitted shift -1:", fitted_lattice)
    print("Agreement with E8 x E8 in at least one variant:", "yes" if any_match else "no")
    print("No shift built from ratios of the periods equals the required shift -1.")
    print("There is no splitting into E8 x E8 among the states obtained.")


if __name__ == "__main__":
    main()
