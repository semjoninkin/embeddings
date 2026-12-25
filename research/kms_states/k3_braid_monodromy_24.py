"""
Geometry of the 24 singular I_1 fibers of the discriminant D(t) = 31 t^24 - 12 t^16 + 12 t^8 - 4
and the exact monodromy in SL(2, Z) via the braid group B_3 + the action of the braid group B_24
on the elliptic K3 y^2 = x^3 + (t^8 - 1)x + t^12.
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
    rot = np.exp(-1j * 0.0137)
    roots = np.array([-1.0 + 0j, 0.0 + 0j, 1.0 + 0j], dtype=np.complex128)
    order = list(np.argsort(np.real(rot * roots)))
    M = np.eye(2, dtype=np.int64)
    for t in path[1:]:
        new_roots = cubic_roots_at(t, roots)
        z_old, z_new = rot * roots, rot * new_roots
        cur = list(order)
        changed = True
        while changed:
            changed = False
            for pos in range(2):
                a, b = cur[pos], cur[pos + 1]
                if z_new[a].real > z_new[b].real:
                    dx0 = z_old[b].real - z_old[a].real
                    dx1 = z_new[a].real - z_new[b].real
                    frac = dx0 / (dx0 + dx1) if (dx0 + dx1) > 0 else 0.5
                    im_diff = (1 - frac) * (z_old[a].imag - z_old[b].imag) + frac * (z_new[a].imag - z_new[b].imag)
                    if pos == 0:
                        M = (S1 if im_diff > 0 else S1_INV) @ M
                    else:
                        M = (S2 if im_diff > 0 else S2_INV) @ M
                    cur[pos], cur[pos + 1] = b, a
                    changed = True
        order, roots = cur, new_roots
    return M


def main():
    u_roots = np.roots([31.0, -12.0, 12.0, -4.0])
    t_roots = []
    for u in u_roots:
        r, th0 = abs(u) ** (1.0 / 8.0), np.angle(u) / 8.0
        for k in range(8):
            t_roots.append(r * np.exp(1j * (th0 + 2.0 * np.pi * k / 8.0)))
    t_roots = np.array(t_roots, dtype=np.complex128)
    t_roots = t_roots[np.argsort(np.mod(np.angle(t_roots), 2.0 * np.pi))]

    mats = [braid_monodromy_along(make_lasso_path(tk, t_roots)) for tk in t_roots]
    prod = np.eye(2, dtype=np.int64)
    for M in mats:
        prod = prod @ M
    print("Global product M_1 ... M_24 =", prod.tolist())


if __name__ == "__main__":
    main()
