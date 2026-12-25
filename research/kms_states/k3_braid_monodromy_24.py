"""
Geometry of the 24 singular I_1 fibers of the discriminant D(t) = 31 t^24 - 12 t^16 + 12 t^8 - 4
and the exact monodromy in SL(2, Z) via the braid group B_3 + the action of the braid group B_24
on the elliptic K3 y^2 = x^3 + (t^8 - 1)x + t^12.

Method:
1. Find the 24 roots of D(t) in C as the 8th roots of the 3 roots of the cubic 31 u^3 - 12 u^2 + 12 u - 4 = 0.
2. Base point t_0 = 0 (smooth fiber y^2 = x^3 - x with real roots e = [-1, 0, 1]).
3. For each of the 24 roots t_k, construct a lasso loop gamma_k from t_0, traversed counter-clockwise.
4. Along the loop, continuously track the 3 roots x^3 + (t^8 - 1)x + t^12 = 0.
   At each crossing of the real parts of two adjacent roots, record a generator
   of the braid group B_3 (sigma_1 or sigma_2, to the power +1 or -1 according to the sign of the imaginary part).
5. Via the standard representation B_3 -> SL(2, Z):
     sigma_1 -> [[1, 1], [0, 1]],  sigma_2 -> [[1, 0], [-1, 1]]
   obtain the exact monodromy matrix M_k in SL(2, Z), free of quadrature and branch errors.
6. Check:
   - all 24 matrices are nontrivial (M_k != I), have det = 1, tr = 2 (parabolic, type I_1);
   - the global relation M_24 ... M_2 M_1 = I (smooth fiber at t = inf);
   - the action of the 8-fold symmetry t -> zeta_8 t by sectors;
   - the action of a generator of the braid group B_24 (Hurwitz move) and preservation of the global product.
"""

import numpy as np

S1 = np.array([[1, 1], [0, 1]], dtype=np.int64)
S1_INV = np.array([[1, -1], [0, 1]], dtype=np.int64)
S2 = np.array([[1, 0], [-1, 1]], dtype=np.int64)
S2_INV = np.array([[1, 0], [1, 1]], dtype=np.int64)


def cubic_roots_at(t, prev_roots):
    A = t**8 - 1.0
    B = t**12
    roots = np.roots([1.0, 0.0, A, B])
    perms = [(0, 1, 2), (0, 2, 1), (1, 0, 2), (1, 2, 0), (2, 0, 1), (2, 1, 0)]
    best_p = min(perms, key=lambda p: sum(abs(roots[p[i]] - prev_roots[i]) for i in range(3)))
    return np.array([roots[best_p[i]] for i in range(3)], dtype=np.complex128)


def make_lasso_path(t_target, all_roots, r_loop=0.025, n_ray=300, n_circle=300):
    ang = np.angle(t_target)
    dist = abs(t_target)
    u = t_target / dist
    bump = 0.0
    for r in all_roots:
        if abs(r - t_target) < 1e-6:
            continue
        proj = np.real(r * np.conj(u))
        perp = np.imag(r * np.conj(u))
        if 0.0 < proj < dist and abs(perp) < 0.08:
            bump = 0.12 if perp <= 0 else -0.12
            break

    s = np.linspace(0.0, 1.0, n_ray)
    end_pt = t_target - r_loop * u
    ray_out = s * end_pt + 1j * bump * np.sin(np.pi * s) * u
    phi = np.linspace(ang + np.pi, ang + 3.0 * np.pi, n_circle)
    circle = t_target + r_loop * np.exp(1j * phi)
    ray_back = ray_out[::-1]
    return np.concatenate([ray_out, circle[1:], ray_back[1:]])


def braid_monodromy_along(path):
    # Track 3 roots ordered by Re(z) at each step; detect adjacent transpositions
    # Tilt projection axis slightly by exp(-i * 0.0137) so no 3 roots share a projection simultaneously
    rot = np.exp(-1j * 0.0137)
    roots = np.array([-1.0 + 0j, 0.0 + 0j, 1.0 + 0j], dtype=np.complex128)
    # Current order of indices [0,1,2] sorted by Re(rot * root)
    order = list(np.argsort(np.real(rot * roots)))
    M = np.eye(2, dtype=np.int64)
    word = []

    for t in path[1:]:
        new_roots = cubic_roots_at(t, roots)
        # Check pairwise crossings in Re(rot * z)
        z_old = rot * roots
        z_new = rot * new_roots
        # Bubble-sort new order from old order to catch each transposition in sequence
        cur = list(order)
        changed = True
        while changed:
            changed = False
            for pos in range(2):
                a, b = cur[pos], cur[pos + 1]
                if z_new[a].real > z_new[b].real:
                    # a moved from left of b to right of b
                    # Linear interpolation parameter s where Re(z_a(s)) == Re(z_b(s))
                    dx0 = z_old[b].real - z_old[a].real
                    dx1 = z_new[a].real - z_new[b].real
                    frac = dx0 / (dx0 + dx1) if (dx0 + dx1) > 0 else 0.5
                    im_diff = (1 - frac) * (z_old[a].imag - z_old[b].imag) + frac * (z_new[a].imag - z_new[b].imag)
                    # Standard convention: strand moving left->right OVER the other (im_diff > 0) = sigma_{pos+1}
                    if pos == 0:
                        if im_diff > 0:
                            M = S1 @ M
                            word.append("s1")
                        else:
                            M = S1_INV @ M
                            word.append("s1^-1")
                    else:
                        if im_diff > 0:
                            M = S2 @ M
                            word.append("s2")
                        else:
                            M = S2_INV @ M
                            word.append("s2^-1")
                    cur[pos], cur[pos + 1] = b, a
                    changed = True
        order = cur
        roots = new_roots

    return M, word


def main():
    u_roots = np.roots([31.0, -12.0, 12.0, -4.0])
    print("=== 1. Roots of the cubic P(u) = 31 u^3 - 12 u^2 + 12 u - 4 ===")
    for i, u in enumerate(u_roots):
        print(f"u_{i+1} = {u.real:+.6f} {u.imag:+.6f}i   (|u| = {abs(u):.6f}, |u|^(1/8) = {abs(u)**(1/8):.6f})")

    t_roots = []
    for u in u_roots:
        r = abs(u) ** (1.0 / 8.0)
        th0 = np.angle(u) / 8.0
        for k in range(8):
            t_roots.append(r * np.exp(1j * (th0 + 2.0 * np.pi * k / 8.0)))
    t_roots = np.array(t_roots, dtype=np.complex128)
    angles = np.mod(np.angle(t_roots), 2.0 * np.pi)
    order = np.argsort(angles)
    t_roots = t_roots[order]
    angles = angles[order]

    zeta8 = np.exp(2j * np.pi / 8.0)
    sym_err = max(np.min(np.abs(t_roots - zeta8 * z)) for z in t_roots)
    radii = sorted(set(round(float(abs(z)), 5) for z in t_roots))
    print(f"\nTotal roots of D(t): {len(t_roots)}")
    print(f"Two concentric rings of radii: {radii} (inner: 8 points, outer: 16 points)")
    print(f"Error of the 8-fold rotational symmetry t -> zeta_8 t: {sym_err:.2e}")

    print("\n=== 2. Exact monodromy M_k in SL(2, Z) via the braids B_3 ===")
    mats = []
    all_I1_nontriv = True
    for idx, tk in enumerate(t_roots):
        path = make_lasso_path(tk, t_roots)
        M, word = braid_monodromy_along(path)
        det = int(M[0, 0] * M[1, 1] - M[0, 1] * M[1, 0])
        tr = int(M[0, 0] + M[1, 1])
        nontriv = not np.array_equal(M, np.eye(2, dtype=np.int64))
        if not (det == 1 and tr == 2 and nontriv):
            all_I1_nontriv = False
        mats.append(M)
        if idx < 6:
            print(
                f"k={idx+1:2d} | |t|={abs(tk):.4f}, arg={np.degrees(angles[idx]):6.2f} deg | "
                f"M = [[{M[0,0]:2d},{M[0,1]:2d}],[{M[1,0]:2d},{M[1,1]:2d}]] | det={det}, tr={tr}"
            )

    print(f"... (first 6 of 24 shown)")
    print(f"All 24 matrices are nontrivial (M != I), det=1, tr=2 (type I_1): {all_I1_nontriv}")

    uniq = []
    for M in mats:
        tM = (int(M[0, 0]), int(M[0, 1]), int(M[1, 0]), int(M[1, 1]))
        if tM not in uniq:
            uniq.append(tM)
    print(f"Number of distinct matrices among the 24: {len(uniq)}")
    for uM in uniq:
        print(f"  [[{uM[0]:2d}, {uM[1]:2d}], [{uM[2]:2d}, {uM[3]:2d}]]")

    # Check global product
    prod_left = np.eye(2, dtype=np.int64)
    prod_right = np.eye(2, dtype=np.int64)
    for M in mats:
        prod_left = M @ prod_left
        prod_right = prod_right @ M
    print("\n=== 3. Global monodromy relation (smooth fiber at t = inf) ===")
    print("Product M_24 ... M_1:", prod_left.tolist())
    print("Product M_1 ... M_24:", prod_right.tolist())
    print("M_24 ... M_1 == I:", np.array_equal(prod_left, np.eye(2, dtype=np.int64)))
    print("M_1 ... M_24 == I:", np.array_equal(prod_right, np.eye(2, dtype=np.int64)))

    # Periodicity across the 8 sectors (3 roots per 45-deg sector)
    period3 = all(np.array_equal(mats[i], mats[i % 3]) for i in range(24))
    period6 = all(np.array_equal(mats[i], mats[i % 6]) for i in range(24))
    print(f"\nPeriodicity by 3 (45 deg sector): {period3}")
    print(f"Periodicity by 6 (90 deg sector): {period6}")

    # Check if generated subgroup is full SL(2, Z):
    # S = [[0,-1],[1,0]] and T = [[1,1],[0,1]] generate SL(2, Z).
    # Notice if [[1,1],[0,1]] and [[1,0],[-1,1]] (or inverses) are in the set, they generate all of SL(2, Z)!
    has_T = any(np.array_equal(M, S1) or np.array_equal(M, S1_INV) for M in mats)
    has_U = any(np.array_equal(M, S2) or np.array_equal(M, S2_INV) for M in mats)
    print(f"Contain the standard generators of SL(2, Z) (T and U): {has_T and has_U}")

    # Hurwitz braid move (generator sigma_1 of B_24)
    M0, M1 = mats[0], mats[1]
    M0_inv = np.array([[M0[1, 1], -M0[0, 1]], [-M0[1, 0], M0[0, 0]]], dtype=np.int64)
    new_M0 = M0 @ M1 @ M0_inv
    new_M1 = M0
    mats_braid = [new_M0, new_M1] + mats[2:]
    prod_braid = np.eye(2, dtype=np.int64)
    for M in mats_braid:
        prod_braid = prod_braid @ M
    print("\n=== 4. Action of a generator of the braid group B_24 (Hurwitz move on M_1, M_2) ===")
    print(f"Before the move: M_1 = {M0.tolist()}, M_2 = {M1.tolist()}")
    print(f"After the move:  M_1' = {new_M0.tolist()}, M_2' = {new_M1.tolist()}")
    print("Global product M_1 ... M_24 is preserved (= I):", np.array_equal(prod_braid, np.eye(2, dtype=np.int64)))


if __name__ == "__main__":
    main()
