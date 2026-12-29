"""
Experiment 19 — Bridge F1 (Clean Test — Zero Parameter Fitting):
Explicit Jacobi-identity decomposition of the Pre-Bridge 0 K3 lattice theta series
Theta_{<v>}(tau) (v = P - S - 2F, |v^2| = 4) and all four U(1)_4 character numerators,
verified across modular parameters tau (including tau = 0.3i and hexagonal tau = exp(2*pi*i/3)),
together with Jacobi's abstruse identity, the odd-even derivative lock
d_z theta_1(0 | tau) = pi * theta_2 * theta_3 * theta_4 = 2*pi * eta(tau)^3,
and the half-period even-to-odd transition theta_3 -> theta_1 (point vortex zero).
"""

import cmath
import math
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from pathlib import Path


def theta1(z, tau, N=80):
    q_half = cmath.exp(1j * math.pi * tau)  # q^(1/2) = exp(i*pi*tau)
    q = q_half * q_half
    s = 0j
    for n in range(N):
        term = ((-1) ** n) * (q_half ** ((n + 0.5) ** 2)) * cmath.sin((2 * n + 1) * math.pi * z)
        s += term
    return 2.0 * s


def theta1_dz0(tau, N=80):
    """Exact analytic derivative d/dz theta_1(z | tau) at z = 0."""
    q_half = cmath.exp(1j * math.pi * tau)
    s = 0j
    for n in range(N):
        s += ((-1) ** n) * (2 * n + 1) * (q_half ** ((n + 0.5) ** 2))
    return 2.0 * math.pi * s


def theta2(z, tau, N=80):
    q_half = cmath.exp(1j * math.pi * tau)
    s = 0j
    for n in range(N):
        s += (q_half ** ((n + 0.5) ** 2)) * cmath.cos((2 * n + 1) * math.pi * z)
    return 2.0 * s


def theta3(z, tau, N=80):
    q_half = cmath.exp(1j * math.pi * tau)
    s = 1.0 + 0j
    for n in range(1, N + 1):
        s += 2.0 * (q_half ** (n * n)) * cmath.cos(2 * n * math.pi * z)
    return s


def theta4(z, tau, N=80):
    q_half = cmath.exp(1j * math.pi * tau)
    s = 1.0 + 0j
    for n in range(1, N + 1):
        s += 2.0 * ((-1) ** n) * (q_half ** (n * n)) * cmath.cos(2 * n * math.pi * z)
    return s


def dedekind_eta(tau, N=400):
    q = cmath.exp(2j * math.pi * tau)
    prod = 1.0 + 0j
    for n in range(1, N + 1):
        prod *= (1.0 - q ** n)
    return cmath.exp(1j * math.pi * tau / 12.0) * prod


def lattice_theta_v(tau, N=80):
    """Pre-Bridge 0 lattice theta series Theta_{<v>}(tau) = sum_{n in Z} q^{2 n^2}, |v^2| = 4."""
    q = cmath.exp(2j * math.pi * tau)
    s = 1.0 + 0j
    for n in range(1, N + 1):
        s += 2.0 * (q ** (2 * n * n))
    return s


def u14_theta_a(a, tau, N=80):
    """U(1)_4 character numerator theta_a(tau) = sum_{n in Z} q^{2 (n + a/4)^2} for a = 0,1,2,3."""
    q = cmath.exp(2j * math.pi * tau)
    s = 0j
    for n in range(-N, N + 1):
        exp_val = 2.0 * ((n + a / 4.0) ** 2)
        s += q ** exp_val
    return s


def main():
    os.makedirs(Path(__file__).resolve().parent, exist_ok=True)
    log_lines = []

    def out(msg=""):
        print(msg)
        log_lines.append(msg)

    out("=" * 78)
    out("BRIDGE F1: THETA SERIES FROM JACOBI IDENTITIES — VACUUM CHARACTER DECOMPOSITION")
    out("Zero free parameters; Pre-Bridge 0 lattice <v> (v = P - S - 2F, |v^2| = 4)")
    out("=" * 78)

    test_taus = [
        ("0.3i (high-T KMS)", 0.3j),
        ("0.5i", 0.5j),
        ("1.0i (self-dual)", 1.0j),
        ("2.0i (low-T)", 2.0j),
        ("0.25 + 0.3i (complex)", 0.25 + 0.3j),
        ("exp(2pi i/3) (hexagonal)", cmath.exp(2j * math.pi / 3.0)),
    ]

    out("\n[1] Exact Jacobi Decomposition of Theta_{<v>}(tau) and all U(1)_4 numerators:")
    header = (
        f"{'tau':24s} | {'|Theta_<v>|':>11s} | {'err(Theta-avg)':>14s} | "
        f"{'err(th0-Theta)':>14s} | {'err(th2-diff)':>14s} | {'err(th1-th2/2)':>14s}"
    )
    out(header)
    out("-" * len(header))

    max_err_decomp = 0.0
    for label, tau in test_taus:
        th_v = lattice_theta_v(tau)
        t2 = theta2(0.0, tau)
        t3 = theta3(0.0, tau)
        t4 = theta4(0.0, tau)
        t3_4tau = theta3(0.0, 4.0 * tau)

        jacobi_avg = 0.5 * (t3 + t4)
        jacobi_diff = 0.5 * (t3 - t4)

        u0 = u14_theta_a(0, tau)
        u1 = u14_theta_a(1, tau)
        u2 = u14_theta_a(2, tau)
        u3 = u14_theta_a(3, tau)

        e_avg = abs(th_v - jacobi_avg) / max(1.0, abs(th_v))
        e_4tau = abs(th_v - t3_4tau) / max(1.0, abs(th_v))
        e_u0 = abs(u0 - th_v) / max(1.0, abs(th_v))
        e_u2 = abs(u2 - jacobi_diff) / max(1.0, abs(u2))
        e_u1 = max(abs(u1 - 0.5 * t2), abs(u3 - 0.5 * t2)) / max(1.0, abs(u1))
        max_err_decomp = max(max_err_decomp, e_avg, e_4tau, e_u0, e_u2, e_u1)

        out(
            f"{label:24s} | {abs(th_v):11.6f} | {e_avg:14.3e} | "
            f"{e_u0:14.3e} | {e_u2:14.3e} | {e_u1:14.3e}"
        )

    out(f"Max relative error across all moduli & all four U(1)_4 sectors: {max_err_decomp:.3e}")

    out("\n[2] Classical Jacobi Identities & Even-to-Odd Lock (theta_2, theta_3, theta_4 <-> theta_1):")
    header2 = (
        f"{'tau':24s} | {'err(th3^4-th2^4-th4^4)':>22s} | "
        f"{'err(th1p - pi*t2t3t4)':>21s} | {'err(th1p - 2pi*eta^3)':>21s} | {'err(half-shift t3->t1)':>22s}"
    )
    out(header2)
    out("-" * len(header2))

    z_probe = 0.17 + 0.09j
    max_err_id = 0.0
    for label, tau in test_taus:
        t2 = theta2(0.0, tau)
        t3 = theta3(0.0, tau)
        t4 = theta4(0.0, tau)
        t1p = theta1_dz0(tau)
        eta = dedekind_eta(tau)

        e_abstruse = abs(t3 ** 4 - t2 ** 4 - t4 ** 4) / max(1.0, abs(t3 ** 4))
        e_prod = abs(t1p - math.pi * t2 * t3 * t4) / max(1.0, abs(t1p))
        e_eta = abs(t1p - 2.0 * math.pi * (eta ** 3)) / max(1.0, abs(t1p))

        # Exact half-period shift converting even theta_3 into odd theta_1:
        # theta_3(z + (1 + tau)/2 | tau) = i * q^(-1/8) * exp(-i*pi*z) * theta_1(z | tau)
        q_m18 = cmath.exp(-1j * math.pi * tau / 4.0)  # q^(-1/8) = exp(-i*pi*tau/4)
        lhs = theta3(z_probe + 0.5 * (1.0 + tau), tau)
        rhs = 1j * q_m18 * cmath.exp(-1j * math.pi * z_probe) * theta1(z_probe, tau)
        e_shift = abs(lhs - rhs) / max(1.0, abs(lhs))

        max_err_id = max(max_err_id, e_abstruse, e_prod, e_eta, e_shift)
        out(
            f"{label:24s} | {e_abstruse:22.3e} | "
            f"{e_prod:21.3e} | {e_eta:21.3e} | {e_shift:22.3e}"
        )

    out(f"Max relative error across all Jacobi identities & even->odd shift: {max_err_id:.3e}")

    out("\n[3] High-T Modular S-Duality Check at tau = 0.3i (S: tau -> -1/tau = 3.3333i):")
    tau0 = 0.3j
    tau_s = -1.0 / tau0
    # S-transformation of odd theta_1(z | tau):
    # theta_1(z/tau | -1/tau) = -i * sqrt(-i*tau) * exp(i*pi*z^2/tau) * theta_1(z | tau)
    lhs_s1 = theta1(z_probe / tau0, tau_s)
    rhs_s1 = -1j * cmath.sqrt(-1j * tau0) * cmath.exp(1j * math.pi * (z_probe ** 2) / tau0) * theta1(z_probe, tau0)
    err_s1 = abs(lhs_s1 - rhs_s1) / abs(lhs_s1)

    # S-transformation of U(1)_4 vacuum character chi_0(tau) = Theta_{<v>}(tau) / eta(tau):
    chi_tau0 = np.array([u14_theta_a(a, tau0) / dedekind_eta(tau0) for a in range(4)])
    chi_taus = np.array([u14_theta_a(a, tau_s) / dedekind_eta(tau_s) for a in range(4)])
    S_u14 = np.array([[0.5 * cmath.exp(-2j * math.pi * a * b / 4.0) for b in range(4)] for a in range(4)])
    err_s_chi = np.linalg.norm(chi_tau0 - S_u14 @ chi_taus) / np.linalg.norm(chi_tau0)

    # Winding number of theta_1(z | 0.3i) around z = 0 on a small circle of radius r = 0.05:
    r = 0.05
    phis = np.linspace(0.0, 2.0 * math.pi, 400, endpoint=False)
    vals = np.array([theta1(r * cmath.exp(1j * ph), tau0) for ph in phis])
    dphase = np.angle(vals[1:] / vals[:-1])
    dphase = np.append(dphase, np.angle(vals[0] / vals[-1]))
    winding_03i = float(np.sum(dphase) / (2.0 * math.pi))

    out(f"  |q(0.3i)| = {abs(cmath.exp(2j*math.pi*tau0)):.6f}, |q(-1/0.3i)| = {abs(cmath.exp(2j*math.pi*tau_s)):.3e}")
    out(f"  Theta_<v>(0.3i) = {lattice_theta_v(tau0).real:.12f}")
    out(f"  (theta_3(0|0.3i) + theta_4(0|0.3i))/2 = {(0.5*(theta3(0, tau0)+theta4(0, tau0))).real:.12f}")
    out(f"  S-duality error on odd theta_1(z | 0.3i): {err_s1:.3e}")
    out(f"  S-duality error on U(1)_4 character vector chi_a(0.3i): {err_s_chi:.3e}")
    out(f"  Topological phase winding of theta_1(z | 0.3i) around z = 0: {winding_03i:+.12f} (exact +1)")

    # --- 4-panel figure ---
    fig, axes = plt.subplots(2, 2, figsize=(13.5, 9.6), dpi=160)

    # Panel A: Theta_{<v>}(iy) vs (theta_3 + theta_4)/2 and residual
    ys = np.linspace(0.18, 2.2, 160)
    tv_vals = np.array([lattice_theta_v(1j * y).real for y in ys])
    avg_vals = np.array([(0.5 * (theta3(0.0, 1j * y) + theta4(0.0, 1j * y))).real for y in ys])
    rel_res = np.maximum(np.abs(tv_vals - avg_vals) / np.maximum(1.0, np.abs(tv_vals)), 1e-17)

    ax = axes[0, 0]
    ax.plot(ys, tv_vals, color="#1f77b4", lw=2.5, label="Theta_<v>(iy)  [Pre-Bridge 0]")
    ax.plot(ys, avg_vals, "--", color="#d62728", lw=1.8, label="(theta_3(0|iy) + theta_4(0|iy)) / 2")
    ax.axvline(0.3, color="#2ca02c", ls=":", lw=1.5, label="tau = 0.3i")
    ax.axvline(1.0, color="#7f7f7f", ls="--", lw=1.1, label="tau = i (self-dual)")
    ax.set_xlabel("Im(tau) = y  (tau = i y)")
    ax.set_ylabel("Value")
    ax.set_title("A. Vacuum Theta Series vs Jacobi Decomposition")
    ax.legend(fontsize=8.5, loc="upper right")
    ax.grid(alpha=0.25)

    ax_in = ax.inset_axes([0.45, 0.22, 0.50, 0.34])
    ax_in.semilogy(ys, rel_res, color="#9467bd", lw=1.3)
    ax_in.set_title("Rel. residual", fontsize=8)
    ax_in.set_ylim(1e-17, 1e-13)
    ax_in.tick_params(labelsize=7)
    ax_in.grid(alpha=0.25)

    # Panel B: All four U(1)_4 numerators and Dedekind eta(iy)
    ax = axes[0, 1]
    t0_arr = tv_vals
    t2_arr = np.array([u14_theta_a(2, 1j * y).real for y in ys])
    t1_arr = np.array([u14_theta_a(1, 1j * y).real for y in ys])
    eta_arr = np.array([dedekind_eta(1j * y).real for y in ys])
    ax.plot(ys, t0_arr, lw=2.2, color="#1f77b4", label="theta_0 = (theta_3 + theta_4)/2  (vacuum)")
    ax.plot(ys, t1_arr, lw=2.0, color="#ff7f0e", label="theta_1 = theta_3 = theta_2/2  (a = 1, 3)")
    ax.plot(ys, t2_arr, lw=2.0, color="#2ca02c", label="theta_2 = (theta_3 - theta_4)/2  (a = 2)")
    ax.plot(ys, eta_arr, lw=1.8, ls="--", color="#d62728", label="eta(iy) = (d_z theta_1(0) / 2pi)^(1/3)")
    ax.axvline(0.3, color="#2ca02c", ls=":", lw=1.3)
    ax.set_xlabel("Im(tau) = y  (tau = i y)")
    ax.set_ylabel("Value")
    ax.set_title("B. Complete U(1)_4 Character Building Blocks")
    ax.legend(fontsize=8.3, loc="upper right")
    ax.grid(alpha=0.25)

    # Panel C: 2D phase & zero map of odd theta_1(z | 0.3i) on the torus
    ax = axes[1, 0]
    nx, ny = 120, 120
    ux = np.linspace(-0.5, 0.5, nx)
    vy = np.linspace(-0.15, 0.15, ny)  # Im(tau) = 0.3 -> half-period 0.15
    X, Y = np.meshgrid(ux, vy)
    Z_grid = X + 1j * Y
    T1_grid = np.zeros_like(Z_grid, dtype=np.complex128)
    for i in range(ny):
        for j in range(nx):
            T1_grid[i, j] = theta1(Z_grid[i, j], tau0, N=35)
    phase = np.angle(T1_grid)
    mag = np.abs(T1_grid)
    im = ax.pcolormesh(X, Y, phase, cmap="twilight", shading="auto", vmin=-math.pi, vmax=math.pi)
    ax.contour(X, Y, mag, levels=8, colors="white", linewidths=0.7, alpha=0.85)
    ax.plot(0.0, 0.0, "ko", ms=6, mfc="yellow", label="Simple zero z = 0 (winding +1)")
    ax.set_xlabel("Re(z)")
    ax.set_ylabel("Im(z)")
    ax.set_title("C. Odd theta_1(z | 0.3i): Phase & |theta_1| Contours on Torus")
    ax.legend(fontsize=8.5, loc="upper right")
    cbar = fig.colorbar(im, ax=ax, fraction=0.046, pad=0.04)
    cbar.set_label("arg theta_1(z | 0.3i) [rad]")

    # Panel D: Even-to-odd transition along half-period path z(s) = s * (1 + tau)/2
    ax = axes[1, 1]
    ss = np.linspace(0.0, 1.0, 150)
    for lbl, t_val, col in [
        ("tau = 0.3i", 0.3j, "#1f77b4"),
        ("tau = 1.0i", 1.0j, "#d62728"),
        ("tau = exp(2pi i/3)", cmath.exp(2j * math.pi / 3.0), "#2ca02c"),
    ]:
        t3_path = np.array([abs(theta3(s * 0.5 * (1.0 + t_val), t_val)) / abs(theta3(0.0, t_val)) for s in ss])
        ax.plot(ss, t3_path, lw=2.1, color=col, label=lbl)
    ax.axhline(0.0, color="k", lw=0.8, ls=":")
    ax.set_xlabel("Half-period path parameter s  (z = s (1 + tau)/2)")
    ax.set_ylabel("|theta_3(z | tau)| / |theta_3(0 | tau)|")
    ax.set_title("D. Even -> Odd Transition: Vacuum theta_3 Hits Simple Zero at s = 1")
    ax.legend(fontsize=8.5, loc="upper right")
    ax.grid(alpha=0.25)

    plt.tight_layout()
    png_path = Path(__file__).resolve().parent / "bridge_f1_jacobi_theta.png"
    plt.savefig(png_path, dpi=160)
    plt.close()
    out(f"\nSaved figure: {png_path}")

    log_path = Path(__file__).resolve().parent / "bridge_f1_jacobi_theta_run.txt"
    with open(log_path, "w", encoding="utf-8") as f:
        f.write("\n".join(log_lines) + "\n")
    out(f"Saved log: {log_path}")


if __name__ == "__main__":
    main()
