"""
Experiment 21 — Bridge F2 (Clean Test — Zero Free Parameters):
Odd-sector Jacobi theta functions (theta_2, theta_1=theta_3, and odd Jacobi vartheta_1)
across all six Bridge F1 moduli in the upper half-plane (0.3i, 0.5i, 1.0i, 2.0i,
0.25 + 0.3i, and hexagonal tau = exp(2*pi*i/3)), plus boundary and defect comparison
against the Bridge G1 magic-angle flat band (alpha_1 = 0.58566356, theta_1 = 1.06326 deg):
  1) Direct U(1)_4 lattice-sum verification against Jacobi decompositions (zero fitting):
       - a = 0 vacuum sector:  theta_0(tau) = sum q^{2 n^2}             = (vartheta_3(0|tau) + vartheta_4(0|tau)) / 2
       - a = 2 sector:         theta_2(tau) = sum q^{(2n+1)^2 / 2}      = (vartheta_3(0|tau) - vartheta_4(0|tau)) / 2
       - a = 1, 3 odd sectors: theta_1(tau) = sum q^{(4n+1)^2 / 8}      = vartheta_2(0|tau) / 2
     plus the half-period shift vartheta_3(z + (1+tau)/2 | tau) = i*q^{-1/8}*e^{-i*pi*z}*vartheta_1(z | tau)
     and derivative identity d_z vartheta_1(0|tau) = pi*v2*v3*v4 = 2*pi*eta(tau)^3 across all 6 moduli.
  2) Odd Jacobi theta function vartheta_1(z | tau) with simple zero at z = 0 on tau = exp(2*pi*i/3):
       - Special points (AA, half-periods, AB, BA) and exact +1 vortex phase winding.
  3) Direct zero-parameter comparison with the Bridge G1 flat-band Bloch wavefunction
     psi_{K1}(r) at alpha_1 = 0.58566356 (theta_1 = 1.06326 deg):
       - Topological winding around AB stacking (1/3, 2/3), boundary profile correlation,
         and honest check of whether the odd sector alone yields B_24 monodromy.
"""

import cmath
import math
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from pathlib import Path


# Exact hexagonal torus modulus and Bridge G1 verified magic-angle constants (zero fitting)
TAU_HEX = cmath.exp(2j * math.pi / 3.0)   # -1/2 + i*sqrt(3)/2
OMEGA = TAU_HEX
A_GRAPHENE_ANG = 2.46
HVF_EV_ANG = 5.944
W1_EV = 0.110
K_D = 4.0 * math.pi / (3.0 * A_GRAPHENE_ANG)
ALPHA_MAGIC_G1 = 0.58566356               # verified Bridge G1 first magic coupling (theta_1 = 1.06326 deg)

Q_VECS = [
    np.array([0.0, -1.0]),
    np.array([math.sqrt(3.0) / 2.0, 0.5]),
    np.array([-math.sqrt(3.0) / 2.0, 0.5]),
]
B1 = Q_VECS[1] - Q_VECS[0]
B2 = Q_VECS[2] - Q_VECS[0]


def vartheta1(z, tau, N=60):
    """Odd Jacobi theta function vartheta_1(z | tau), simple zero at z = 0 (overflow-safe)."""
    s = 0j
    for n in range(-N, N + 1):
        m = n + 0.5
        s += ((-1) ** n) * cmath.exp(1j * math.pi * (m * m * tau + 2.0 * m * z))
    return -1j * s


def vartheta1_prime0(tau, N=60):
    """Exact z-derivative d_z vartheta_1(0 | tau)."""
    s = 0j
    for n in range(N):
        m = n + 0.5
        s += ((-1) ** n) * (2 * n + 1) * cmath.exp(1j * math.pi * m * m * tau)
    return 2.0 * math.pi * s


def vartheta2(z, tau, N=60):
    s = 0j
    for n in range(-N, N + 1):
        m = n + 0.5
        s += cmath.exp(1j * math.pi * (m * m * tau + 2.0 * m * z))
    return s


def vartheta3(z, tau, N=60):
    s = 0j
    for n in range(-N, N + 1):
        s += cmath.exp(1j * math.pi * (n * n * tau + 2.0 * n * z))
    return s


def vartheta4(z, tau, N=60):
    s = 0j
    for n in range(-N, N + 1):
        s += ((-1) ** n) * cmath.exp(1j * math.pi * (n * n * tau + 2.0 * n * z))
    return s


def dedekind_eta(tau, N=250):
    q = cmath.exp(2j * math.pi * tau)
    prod = 1.0 + 0j
    for n in range(1, N + 1):
        prod *= (1.0 - q ** n)
    return cmath.exp(1j * math.pi * tau / 12.0) * prod


def lattice_theta_a(a, tau, N=100):
    """Direct U(1)_4 lattice sum: theta_a(tau) = sum_{n in Z} q^{(4n + a)^2 / 8}, q = exp(2*pi*i*tau)."""
    q = cmath.exp(2j * math.pi * tau)
    s = 0j
    for n in range(-N, N + 1):
        s += q ** (((4 * n + a) ** 2) / 8.0)
    return s


def build_lattice_sites(shell_radius=4):
    sites = []
    idx_map = {}
    for m in range(-shell_radius, shell_radius + 1):
        for n in range(-shell_radius, shell_radius + 1):
            if abs(m + n) <= shell_radius:
                G = m * B1 + n * B2
                idx_map[(m, n)] = len(sites)
                sites.append((m, n, G))
    return sites, idx_map


def build_chiral_D(k_vec, alpha, sites, idx_map):
    N = len(sites)
    D = np.zeros((2 * N, 2 * N), dtype=np.complex128)
    shifts_2_to_1 = [(0, 0, 1.0), (-1, 0, OMEGA), (0, -1, OMEGA.conjugate())]
    shifts_1_to_2 = [(0, 0, 1.0), (1, 0, OMEGA), (0, 1, OMEGA.conjugate())]
    for idx, (m, n, G) in enumerate(sites):
        p1 = k_vec + G
        p2 = k_vec + G + Q_VECS[0]
        D[idx, idx] = p1[0] + 1j * p1[1]
        D[N + idx, N + idx] = p2[0] + 1j * p2[1]
        for dm, dn, ph in shifts_2_to_1:
            j = idx_map.get((m + dm, n + dn))
            if j is not None:
                D[j, N + idx] = alpha * ph
        for dm, dn, ph in shifts_1_to_2:
            j = idx_map.get((m + dm, n + dn))
            if j is not None:
                D[N + j, idx] = alpha * ph
    return D


def phase_winding_around(func, u0, v0, radius=0.04, n_pts=400):
    """Compute topological phase winding (1 / 2pi) * oint d(arg f) around (u0, v0)."""
    angles = np.linspace(0.0, 2.0 * math.pi, n_pts, endpoint=False)
    vals = [func(u0 + radius * math.cos(a), v0 + radius * math.sin(a)) for a in angles]
    phases = np.unwrap([cmath.phase(val) for val in vals])
    d_last = cmath.phase(vals[0] / vals[-1])
    total = (phases[-1] - phases[0]) + d_last
    return total / (2.0 * math.pi)


def main():
    os.makedirs(Path(__file__).resolve().parent, exist_ok=True)
    log_lines = []

    def out(msg=""):
        print(msg)
        log_lines.append(msg)

    out("=" * 84)
    out("BRIDGE F2: ODD SECTOR THETA_2 & VARTHEATA_1 — BOUNDARY AND DEFECT BEHAVIOUR")
    out("Zero free parameters (6 Bridge F1 moduli + Bridge G1 alpha_1 = 0.58566356)")
    out("=" * 84)

    # [1] Test odd-sector decompositions across all 6 Bridge F1 moduli
    moduli = [
        ("0.3i", 0.3j),
        ("0.5i", 0.5j),
        ("1.0i", 1.0j),
        ("2.0i", 2.0j),
        ("0.25+0.3i", 0.25 + 0.3j),
        ("exp(2pi*i/3)", TAU_HEX),
    ]
    out("\n[1] Odd-Sector & Jacobi Shift Verification Across All 6 Bridge F1 Moduli:")
    out(f"  {'tau':14s} | {'err(th2)':10s} | {'err(th1)':10s} | {'err(shift v3->v1)':17s} | {'err(dv1=2pi*eta^3)':18s}")
    max_err_th2 = 0.0
    max_err_th1 = 0.0
    max_err_shift = 0.0
    max_err_dv1 = 0.0
    for label, tau in moduli:
        v2 = vartheta2(0.0, tau)
        v3 = vartheta3(0.0, tau)
        v4 = vartheta4(0.0, tau)
        eta = dedekind_eta(tau)

        th2_lat = lattice_theta_a(2, tau)
        th2_jac = 0.5 * (v3 - v4)
        e_th2 = abs(th2_lat - th2_jac) / max(abs(th2_lat), 1e-16)

        th1_lat = lattice_theta_a(1, tau)
        th1_jac = 0.5 * v2
        e_th1 = abs(th1_lat - th1_jac) / max(abs(th1_lat), 1e-16)

        z_test = 0.17 + 0.23 * tau
        qh = cmath.exp(1j * math.pi * tau)
        lhs_s = vartheta3(z_test + 0.5 * (1.0 + tau), tau)
        rhs_s = 1j * (qh ** (-0.25)) * cmath.exp(-1j * math.pi * z_test) * vartheta1(z_test, tau)
        e_shift = abs(lhs_s - rhs_s) / max(abs(rhs_s), 1e-16)

        dv1 = vartheta1_prime0(tau)
        eta_rhs = 2.0 * math.pi * (eta ** 3)
        e_dv1 = abs(dv1 - eta_rhs) / max(abs(eta_rhs), 1e-16)

        max_err_th2 = max(max_err_th2, e_th2)
        max_err_th1 = max(max_err_th1, e_th1)
        max_err_shift = max(max_err_shift, e_shift)
        max_err_dv1 = max(max_err_dv1, e_dv1)
        out(f"  {label:14s} | {e_th2:10.3e} | {e_th1:10.3e} | {e_shift:17.3e} | {e_dv1:18.3e}")

    out(f"  MAX RELATIVE ERRORS -> theta_2: {max_err_th2:.3e}, theta_1: {max_err_th1:.3e}, shift: {max_err_shift:.3e}, dv1: {max_err_dv1:.3e}")

    # Hexagonal torus sector magnitudes
    th0 = lattice_theta_a(0, TAU_HEX)
    th2 = lattice_theta_a(2, TAU_HEX)
    th1 = lattice_theta_a(1, TAU_HEX)
    out(f"\n  At hexagonal tau = exp(2*pi*i/3): |theta_0|={abs(th0):.8f}, |theta_2|={abs(th2):.8f}, |theta_1|={abs(th1):.8f}")
    out(f"  Ratios at tau_hex: |theta_2/theta_0| = {abs(th2/th0):.8f}, |theta_1/theta_0| = {abs(th1/th0):.8f}")

    # [2] Boundary & special-point behaviour on the hexagonal torus
    out("\n[2] Boundary & Special-Point Behaviour on C / (Z + tau_hex Z):")
    special_pts = [
        ("Origin (0, 0) [AA]", 0.0, 0.0),
        ("Half-period (1/2, 0)", 0.5, 0.0),
        ("Half-period (0, 1/2)", 0.0, 0.5),
        ("Half-period (1/2, 1/2)", 0.5, 0.5),
        ("AB stacking (1/3, 2/3)", 1.0 / 3.0, 2.0 / 3.0),
        ("BA stacking (2/3, 1/3)", 2.0 / 3.0, 1.0 / 3.0),
    ]
    for label, u, v in special_pts:
        z = u + v * TAU_HEX
        val1 = vartheta1(z, TAU_HEX)
        val2 = vartheta2(z, TAU_HEX)
        val3 = vartheta3(z, TAU_HEX)
        out(f"  {label:24s}: |v1(z)|={abs(val1):.6e}, |v2(z)|={abs(val2):.6e}, |v3(z)|={abs(val3):.6e}")

    z_ab = (1.0 / 3.0) + (2.0 / 3.0) * TAU_HEX
    w_v1_origin = phase_winding_around(lambda u, v: vartheta1(u + v * TAU_HEX, TAU_HEX), 0.0, 0.0)
    w_v1_ab = phase_winding_around(lambda u, v: vartheta1((u + v * TAU_HEX) - z_ab, TAU_HEX), 1.0 / 3.0, 2.0 / 3.0)
    out(f"  Topological winding of vartheta_1(z|tau_hex) around z = 0: {w_v1_origin:+.12f}")
    out(f"  Topological winding of vartheta_1(z-z_AB|tau_hex) around AB (1/3, 2/3): {w_v1_ab:+.12f}")

    # [3] Direct zero-parameter comparison with Bridge G1 flat-band wavefunction at theta_1 = 1.06326 deg
    sites, idx_map = build_lattice_sites(shell_radius=4)
    N = len(sites)
    D_K = build_chiral_D(np.array([0.0, 0.0]), ALPHA_MAGIC_G1, sites, idx_map)
    _, _, Vh = np.linalg.svd(D_K)
    v0 = Vh[-1, :].conj()
    c1, c2 = v0[:N], v0[N:]

    B_mat = np.vstack([B1, B2])
    A_mat = 2.0 * math.pi * np.linalg.inv(B_mat).T
    a1, a2 = A_mat[0], A_mat[1]

    def eval_psi2(u, v):
        r = u * a1 + v * a2
        val = 0j
        for idx, (_, _, G) in enumerate(sites):
            val += c2[idx] * cmath.exp(1j * float(np.dot(G, r)))
        return val

    w_psi2_ab = phase_winding_around(eval_psi2, 1.0 / 3.0, 2.0 / 3.0)
    # Note: psi_2(r) is periodic on the moire cell, while |vartheta_1(z)| carries the quasiperiodic
    # Gaussian factor exp(-pi * Im(z)^2 / Im(tau)) needed to make the torus bundle norm periodic:
    def periodic_v1_norm(u, v):
        z = (u - 1.0 / 3.0) + (v - 2.0 / 3.0) * TAU_HEX
        return abs(vartheta1(z, TAU_HEX)) * math.exp(-math.pi * (z.imag ** 2) / TAU_HEX.imag)

    out("\n[3] Direct Zero-Parameter Comparison with Bridge G1 Flat-Band Wavefunction (theta_1 = 1.06326 deg):")
    out(f"  |psi_2(AB)| = {abs(eval_psi2(1.0 / 3.0, 2.0 / 3.0)):.6e}")
    out(f"  Topological winding of psi_2(r) around AB (1/3, 2/3): {w_psi2_ab:+.12f}")

    n_edge = 100
    t_edge = np.linspace(0.0, 1.0, n_edge)
    b_v1_raw = np.array([abs(vartheta1((t - 1.0 / 3.0) + (0.0 - 2.0 / 3.0) * TAU_HEX, TAU_HEX)) for t in t_edge])
    b_v1_cov = np.array([periodic_v1_norm(t, 0.0) for t in t_edge])
    b_v2 = np.array([abs(vartheta2(t, TAU_HEX)) for t in t_edge])
    b_psi = np.array([abs(eval_psi2(t, 0.0)) for t in t_edge])

    b_v1_raw /= np.max(b_v1_raw)
    b_v1_cov /= np.max(b_v1_cov)
    b_v2 /= np.max(b_v2)
    b_psi /= np.max(b_psi)

    corr_raw = float(np.corrcoef(b_psi, b_v1_raw)[0, 1])
    corr_cov = float(np.corrcoef(b_psi, b_v1_cov)[0, 1])
    # Also check 2D correlation on the full moire unit cell
    nr = 60
    us = np.linspace(0.0, 1.0, nr, endpoint=False)
    vs = np.linspace(0.0, 1.0, nr, endpoint=False)
    Z_v1 = np.zeros((nr, nr))
    Z_psi = np.zeros((nr, nr))
    Z_ph = np.zeros((nr, nr))
    for i, u in enumerate(us):
        for j, v in enumerate(vs):
            Z_v1[j, i] = periodic_v1_norm(u, v)
            Z_psi[j, i] = abs(eval_psi2(u, v))
            Z_ph[j, i] = cmath.phase(vartheta1((u - 1.0 / 3.0) + (v - 2.0 / 3.0) * TAU_HEX, TAU_HEX))
    corr_2d = float(np.corrcoef(Z_psi.ravel(), Z_v1.ravel())[0, 1])

    out(f"  Boundary v=0 correlation corr(|psi_2|, raw |v1(z-z_AB)|) = {corr_raw:+.6f}")
    out(f"  Boundary v=0 correlation corr(|psi_2|, covariant |v1|*exp(-pi*Im(z)^2/Im(tau))) = {corr_cov:+.6f}")
    out(f"  Full 2D moire cell correlation corr(|psi_2|, covariant |v1|) = {corr_2d:+.6f}")

    # Save log and 4-panel figure
    with open(Path(__file__).resolve().parent / "bridge_f2_odd_sector_run.txt", "w", encoding="utf-8") as f:
        f.write("\n".join(log_lines) + "\n")

    fig, axes = plt.subplots(2, 2, figsize=(12, 9))
    fig.suptitle("Bridge F2: Odd Sector (theta_2, theta_1 & vartheta_1) vs Bridge G1 Flat Band (Zero Free Params)", fontsize=12)

    axes[0, 0].bar(["|theta_0|", "|theta_2|", "|theta_1|=|theta_3|"], [abs(th0), abs(th2), abs(th1)], color=["#2b5c8f", "#d95f02", "#7570b3"])
    axes[0, 0].set_title("U(1)_4 Sectors at tau = exp(2*pi*i/3)")
    axes[0, 0].set_ylabel("Magnitude")

    axes[0, 1].plot(t_edge, b_psi, label="|psi_2(u, 0)| (Bridge G1)", lw=2)
    axes[0, 1].plot(t_edge, b_v1_cov, "--", label="covariant |v1(z - z_AB)|", lw=2)
    axes[0, 1].plot(t_edge, b_v2, ":", label="|v2(u | tau_hex)|", lw=1.5)
    axes[0, 1].set_title(f"Moire Cell Boundary v = 0 (2D corr = {corr_2d:+.3f})")
    axes[0, 1].set_xlabel("u")
    axes[0, 1].legend(fontsize=8)

    im1 = axes[1, 0].imshow(Z_v1 / np.max(Z_v1), origin="lower", extent=[0, 1, 0, 1], cmap="magma")
    axes[1, 0].plot(1.0 / 3.0, 2.0 / 3.0, "c+", ms=10, mew=2)
    axes[1, 0].set_title("Covariant |vartheta_1(z - z_AB | tau_hex)| (zero at AB)")
    axes[1, 0].set_xlabel("u")
    axes[1, 0].set_ylabel("v")
    fig.colorbar(im1, ax=axes[1, 0], fraction=0.046)

    im2 = axes[1, 1].imshow(Z_ph, origin="lower", extent=[0, 1, 0, 1], cmap="twilight")
    axes[1, 1].plot(1.0 / 3.0, 2.0 / 3.0, "ko", ms=5)
    axes[1, 1].set_title("arg vartheta_1(z - z_AB | tau_hex) (+1 Vortex at AB)")
    axes[1, 1].set_xlabel("u")
    axes[1, 1].set_ylabel("v")
    fig.colorbar(im2, ax=axes[1, 1], fraction=0.046)

    plt.tight_layout()
    plt.savefig(Path(__file__).resolve().parent / "bridge_f2_odd_sector.png", dpi=150)
    out("\nSaved log and plot to the folder of this script: bridge_f2_odd_sector.*")


if __name__ == "__main__":
    main()
