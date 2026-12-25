import mpmath as mp

mp.mp.dps = 30

# 1. Exact determinants (discriminants) of E8(-1), U, and K3 lattice 2*E8(-1) (+) 3*U
E8_pos = mp.matrix([
    [ 2, -1,  0,  0,  0,  0,  0,  0],
    [-1,  2, -1,  0,  0,  0,  0,  0],
    [ 0, -1,  2, -1,  0,  0,  0, -1],
    [ 0,  0, -1,  2, -1,  0,  0,  0],
    [ 0,  0,  0, -1,  2, -1,  0,  0],
    [ 0,  0,  0,  0, -1,  2, -1,  0],
    [ 0,  0,  0,  0,  0, -1,  2,  0],
    [ 0,  0, -1,  0,  0,  0,  0,  2],
])
E8_neg = -E8_pos
U = mp.matrix([[0, 1], [1, 0]])

det_E8_pos = mp.det(E8_pos)
det_E8_neg = mp.det(E8_neg)
det_U = mp.det(U)
det_K3 = (det_E8_neg**2) * (det_U**3)

print("1. Lattice discriminants:")
print(f"   det(E_8)       = {mp.nstr(det_E8_pos, 10)}")
print(f"   det(E_8(-1))   = {mp.nstr(det_E8_neg, 10)}")
print(f"   det(U)         = {mp.nstr(det_U, 10)}")
print(f"   det(Lambda_K3) = {mp.nstr(det_K3, 10)}")

# 2. Prime-order symplectic automorphisms of K3 in unimodular Lambda_24
print("\n2. Invariant sublattice Lambda_24^G and orthogonal complement S_G:")
for p, r_inv, r_orth, disc, note in [
    (2, 16, 8,  2**8, "E_8(2)"),
    (3, 12, 12, 3**6, "K_12 (Coxeter-Todd)"),
    (5, 8,  16, 5**4, "rank-16, disc 5^4"),
    (7, 6,  18, 7**3, "rank-18, disc 7^3"),
]:
    print(f"   G = Z/{p}Z: ranks ({r_inv}, {r_orth}), |det(Lambda_24^G)| = |det(S_G)| = {disc} ({note})")

# 3. Prime factorization of N_4 = 196560 and divisibility by (k + 2)
N4 = 196560
n, factors, d = N4, {}, 2
while d * d <= n:
    while n % d == 0:
        factors[d] = factors.get(d, 0) + 1
        n //= d
    d += 1
if n > 1:
    factors[n] = factors.get(n, 0) + 1

divisors = [i for i in range(1, N4 + 1) if N4 % i == 0]
print("\n3. Factorization of 196560:", factors, "| total divisors:", len(divisors))

print("\n4. Divisibility of 196560 by (k + 2) for k = 1..24:")
div_ks = [k for k in range(1, 25) if N4 % (k + 2) == 0]
nondiv_ks = [k for k in range(1, 25) if N4 % (k + 2) != 0]
for k in div_ks:
    m = k + 2
    print(f"   k={k:2d} (k+2={m:2d}): 196560/{m:2d} = {N4 // m:5d}, c = {mp.nstr(mp.mpf(3*k)/m, 6)}")
print("   Non-dividing k in 1..24:", nondiv_ks)
