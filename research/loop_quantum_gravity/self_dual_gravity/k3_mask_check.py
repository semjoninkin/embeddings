# k3_mask_check.py
# Run: python3 k3_mask_check.py
# Only numpy is needed. SageMath is not required.
#
# Python version of the script sage_k3_mask_check.sage.
# What the script checks:
#   1. It builds the elliptic surface in Weierstrass form
#      y^2 = x^3 + f(t) x + g(t) and checks the conditions under which it is a K3 surface.
#   2. It sets up the Picard (Neron-Severi) lattice of this elliptic K3
#      with a section and computes its rank and discriminant.
#   3. It models the choice of different "gauge sections" as the choice of different
#      bases in the lattice of periods (the homology H_1 of the fiber) and shows
#      how the monodromy matrix changes when going around a singular fiber.
#
# Limitation: the change of period basis is a model of a change of trivialization.
# It is not a computation of the Plebanski connection on K3 itself.

from fractions import Fraction
import numpy as np

# ---------------------------------------------------------------
# Auxiliary operations with polynomials.
# A polynomial is stored as a list of coefficients, starting from the highest degree.
# ---------------------------------------------------------------

def trim(p):
    p = list(p)
    while len(p) > 1 and p[0] == 0:
        p.pop(0)
    return p

def degree(p):
    p = trim(p)
    return -1 if p == [0] else len(p) - 1

def add(a, b):
    n = max(len(a), len(b))
    a = [0] * (n - len(a)) + list(a)
    b = [0] * (n - len(b)) + list(b)
    return trim([x + y for x, y in zip(a, b)])

def scale(a, c):
    return trim([c * x for x in a])

def mul(a, b):
    res = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            res[i + j] += x * y
    return trim(res)

def power(a, k):
    res = [1]
    for _ in range(k):
        res = mul(res, a)
    return res

def divmod_poly(a, b):
    a = [Fraction(x) for x in trim(a)]
    b = [Fraction(x) for x in trim(b)]
    q = [Fraction(0)] * max(1, len(a) - len(b) + 1)
    while degree(a) >= degree(b) and a != [0]:
        c = a[0] / b[0]
        shift = degree(a) - degree(b)
        q[len(q) - 1 - shift] = c
        sub = [c * x for x in b] + [Fraction(0)] * shift
        a = trim(add(a, scale(sub, -1)))
    return trim(q), trim(a)

def derivative(p):
    n = degree(p)
    return trim([p[i] * (n - i) for i in range(n)]) if n > 0 else [0]

def monic(p):
    p = [Fraction(x) for x in trim(p)]
    return trim([x / p[0] for x in p])

def gcd_poly(a, b):
    a, b = trim(a), trim(b)
    while b != [0]:
        _, r = divmod_poly(a, b)
        a, b = b, r
    return monic(a)

def divides(fac, p):
    return divmod_poly(p, fac)[1] == [0]

def valuation(p, fac):
    # How many times the irreducible factor fac divides p
    v = 0
    while p != [0] and divides(fac, p):
        p = divmod_poly(p, fac)[0]
        v += 1
    return v

def square_free_decomposition(p):
    # Returns a list of (factor, multiplicity): p = product of factor^multiplicity,
    # the factors are pairwise coprime and have no multiple roots.
    p = monic(p)
    result = []
    c = gcd_poly(p, derivative(p))
    w, _ = divmod_poly(p, c)
    i = 1
    while degree(w) > 0:
        y = gcd_poly(w, c)
        fac, _ = divmod_poly(w, y)
        if degree(fac) > 0:
            result.append((fac, i))
        w = y
        c, _ = divmod_poly(c, y)
        i += 1
    return result

def show(p):
    p = trim(p)
    n = degree(p)
    terms = []
    for i, c in enumerate(p):
        if c == 0:
            continue
        k = n - i
        c = Fraction(c)
        cs = str(c.numerator) if c.denominator == 1 else str(c)
        if k == 0:
            terms.append(cs)
        else:
            var = "t" if k == 1 else "t^%d" % k
            terms.append(var if c == 1 else ("-" + var if c == -1 else cs + "*" + var))
    s = " + ".join(terms).replace("+ -", "- ")
    return s if s else "0"

# ---------------------------------------------------------------
# Step 1. Elliptic surface in Weierstrass form
# ---------------------------------------------------------------
# For an elliptic K3 surface one needs deg f <= 8 and deg g <= 12,
# and the discriminant must have degree exactly 24.
f = [1, 0, 0, 0, 0, 0, 0, 0, -1]          # t^8 - 1
g = [1] + [0] * 12                         # t^12

# Discriminant of the Weierstrass curve: Delta = -16 (4 f^3 + 27 g^2)
Delta = scale(add(scale(power(f, 3), 4), scale(power(g, 2), 27)), -16)

print("=== 1. Elliptic surface ===")
print("f(t) =", show(f), "; degree", degree(f))
print("g(t) =", show(g), "; degree", degree(g))
print("Delta(t) =", show(Delta))
print("Delta(t) has degree", degree(Delta))

k3_degrees = degree(f) <= 8 and degree(g) <= 12 and degree(Delta) == 24

# Minimality: there is no point where ord(f) >= 4 and ord(g) >= 6 at the same time.
common = gcd_poly(f, g)
if degree(common) == 0:
    minimal = True
else:
    minimal = all(valuation(f, fac) < 4 or valuation(g, fac) < 6
                  for fac, _ in square_free_decomposition(common))

print("Degree conditions for K3 satisfied:", k3_degrees)
print("Fibration is minimal (no non-minimal fibers):", minimal)
print("This is an elliptic K3 surface:", k3_degrees and minimal)

Delta_decomposition = square_free_decomposition(Delta)
print("Factorization of the discriminant by root multiplicities:")
for fac, n in Delta_decomposition:
    print("  (", show(fac), ")^", n, sep="")

# Numerical check: number of distinct roots of the discriminant
roots = np.roots([float(c) for c in Delta])
distinct = len({(round(r.real, 6), round(r.imag, 6)) for r in roots})
print("Number of distinct roots of the discriminant (numerical):", distinct)

# ---------------------------------------------------------------
# Step 2. Kodaira types of singular fibers and monodromy
# ---------------------------------------------------------------
# For a fiber of type I_n the discriminant has a zero of order n,
# while f and g do not vanish at this point.
# Monodromy around a fiber I_n in the standard basis: [[1, n], [0, 1]].

def kodaira_and_monodromy(fac, n):
    vf = valuation(f, fac) if divides(fac, f) else 0
    vg = valuation(g, fac) if divides(fac, g) else 0
    if vf == 0 and vg == 0:
        return "I_%d" % n, np.array([[1, n], [0, 1]], dtype=int)
    return "additive fiber (ord f = %d, ord g = %d)" % (vf, vg), None

print()
print("=== 2. Singular fibers and monodromy in the standard basis ===")
fibers = []
total_euler = 0
reducible_contribution = 0
for fac, n in Delta_decomposition:
    kind, M = kodaira_and_monodromy(fac, n)
    count = degree(fac)
    fibers.append((fac, n, count, kind, M))
    print("Factor:", show(fac), "| multiplicity:", n, "| number of fibers:", count,
          "| type:", kind)
    if M is not None:
        print("   monodromy:", M.tolist())
        total_euler += n * count
        reducible_contribution += (n - 1) * count

# The Euler characteristic for fibers I_n equals the sum of n; for K3 it equals 24.
print("Total Euler characteristic of the singular fibers:", total_euler)
print("Agrees with the Euler characteristic of K3 (24):", total_euler == 24)

# ---------------------------------------------------------------
# Step 3. Picard lattice
# ---------------------------------------------------------------
# By the Shioda-Tate formula:
#   rank NS = 2 + sum (m_v - 1) + rank of the Mordell-Weil group.
# For a fiber I_n the number of components equals n.
# The rank of the Mordell-Weil group is not computed here and is taken to be 0;
# this is a lower bound for the rank.
rank_lower = 2 + reducible_contribution

print()
print("=== 3. Picard lattice ===")
print("Contribution of the zero section and the fiber: 2")
print("Contribution of the components of reducible fibers:", reducible_contribution)
print("Lower bound for the rank of the Picard lattice (without Mordell-Weil):", rank_lower)

# Trivial lattice generated by the zero section O and the fiber F.
# On an elliptic K3: O^2 = -2, F^2 = 0, O.F = 1.
T = np.array([[-2, 1],
              [1, 0]], dtype=int)
T_det = int(round(np.linalg.det(T)))
print("Intersection matrix of the lattice generated by the section and the fiber:")
print(T)
print("Rank of this lattice:", np.linalg.matrix_rank(T))
print("Discriminant of this lattice:", T_det)

if rank_lower == 2:
    print("There are no reducible fibers, so with Mordell-Weil rank zero")
    print("the rank of the Picard lattice equals 2, and the discriminant equals", T_det)
else:
    print("There are reducible fibers, so the full Picard lattice is larger.")
    print("Its discriminant is not computed in this script.")

# ---------------------------------------------------------------
# Step 4. Different gauge sections as different bases of periods
# ---------------------------------------------------------------
# A change of basis in H_1 of the fiber is given by a matrix P in SL(2, Z).
# The monodromy matrix changes by conjugation: M -> P^(-1) M P.
# For a matrix in SL(2, Z) the inverse matrix is integral.

def inverse_sl2(P):
    return np.array([[P[1, 1], -P[0, 1]],
                     [-P[1, 0], P[0, 0]]], dtype=int)

S = np.array([[1, 1], [0, 1]], dtype=int)
Tm = np.array([[0, -1], [1, 0]], dtype=int)
sections = {
    "standard basis": np.array([[1, 0], [0, 1]], dtype=int),
    "section S": S,
    "section T": Tm,
    "section ST": S @ Tm,
}

def det2(A):
    return int(A[0, 0] * A[1, 1] - A[0, 1] * A[1, 0])

print()
print("=== 4. Monodromy for different choices of section (basis) ===")
all_invariants_equal = True
for fac, n, count, kind, M in fibers:
    if M is None:
        continue
    print()
    print("Fiber of type", kind, "over the roots", show(fac))
    invariants = set()
    for name, P in sections.items():
        assert det2(P) == 1
        M_new = inverse_sl2(P) @ M @ P
        tr = int(np.trace(M_new))
        dt = det2(M_new)
        invariants.add((tr, dt))
        print("  ", name, ": P =", P.tolist(),
              "-> monodromy", M_new.tolist(),
              "| trace =", tr, "| determinant =", dt)
    all_invariants_equal = all_invariants_equal and len(invariants) == 1

# ---------------------------------------------------------------
# Step 5. Summary
# ---------------------------------------------------------------
print()
print("=== 5. Summary ===")
print("Lower bound for the rank of the Picard lattice:", rank_lower)
print("Discriminant of the lattice of the section and the fiber:", T_det)
print("The trace and determinant of the monodromy are the same in all four bases:",
      all_invariants_equal)
print("The monodromy matrix depends on the choice of basis (section),")
print("but its trace and determinant are the same for any choice.")
print("Hence different sections change the expression of the holonomy, but not its")
print("conjugacy invariants.")
